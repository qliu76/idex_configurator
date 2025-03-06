import logging
import time

from .hardware_connect import SystemHardware
from .system_para import SystemPara
import PySide6.QtCore as qtc
import numpy as np
import typing

log = logging.getLogger("instrument")


class Hardware(SystemHardware, SystemPara):
    """
    Class to define the communication to the hardware to
    eliminate multiple visits on the same COM port at the same time

    Parameters
    ----------
    SystemHardware : class
        inherited from System hardware configuration class
    SystemPara : class
        inherited from System parameter configuration class
    """

    # define signals
    data_generated = qtc.Signal(
        np.ndarray,
        list,
        list,
    )  # data signals (time, pressure, flowrate) to send for plotting
    delete_vline = qtc.Signal(bool)  # signal to delete vlines
    run_status = qtc.Signal(bool)
    status_update = qtc.Signal(str)
    # signal to send to main UI status bar to identfy which step is running,
    # showing in main statusbar
    msg_box = qtc.Signal(str, str)
    # signal for opening a message box (title, message)
    step_start = qtc.Signal(bool)  # signal to start a step, draw vline
    data_send = qtc.Signal(list)  # data collected and send to plot
    pump_status = qtc.Signal(int, str)
    # pump status signal (pump number, status)

    def __init__(self) -> None:
        super(Hardware, self).__init__()
        log.info("start Hardware module")
        self.data_flag: bool = False
        self.valve_moved = False
        self.stop_run: bool = False  # flag for stopping run
        # self.pump_run: bool = False

    def get_data(self) -> list:
        """
        get the pressure data and UV data

        Returns:
            list: list of pressure list and UV list
        """
        try:
            data: list = [[], []]
            if len(self.PS200_list) > 0:
                for ps200_name in self.PS200_list:
                    ps200_obj = self.running_ps200s[ps200_name]
                    data[0].append(
                        round(self.queue_function(ps200_obj.get_pressure), 2)
                    )
            if len(self.uv_list) > 0:
                for uv_name in self.uv_list:
                    uv_obj = self.running_uvs[uv_name]
                    data[1].append(
                        self.queue_function(uv_obj.get_high_res_adc)
                    )
            return data
        except Exception as e:
            self.popup_info.emit("Error", f"get data error {e}")
            log.error(e)

    def queue_function(self, func, *args, **kwargs) -> typing.Any:
        """
        queue function for running function need to visit COM port

        Args:
            func (function): function to wrap

        Returns:
            typing.Any: return result from executing func function
        """
        while self.data_flag is True:
            time.sleep(0.01)
        # set a flag to show that one command is accessing the hardware
        self.data_flag = True

        def wrapper():
            try:
                result = func(*args, **kwargs)
                self.data_flag = False
                return result
            except Exception as e:
                log.error(e)

        return wrapper()

    def run_liquid_pump(
        self,
        liquid_pump: object,
        pump_num: int,
        bool: bool,
        flow: float,
        volume: float,
    ) -> None:
        """
        run liquid pump

        Args:
            liquid_pump (object): liquid pump object defined as value
                                    of self.running_pumps dictionary
            pump_num (int): index of pump in self.liquid_pump_list
            bool (bool): aspirating(True) or dispensing(False)
            flow (float): flow rate in ul/min
            volume (float): volume in ul/min
        """
        if bool:
            self.pump_status.emit(pump_num, f"Aspirating at {flow} uL/min")
        else:
            self.pump_status.emit(pump_num, f"Dispensing at {flow} uL/min")
        run_time: int = int(volume / flow * 60)
        if bool:
            self.queue_function(
                liquid_pump.pump_aspirate, int(flow * 1000), int(volume * 1000)
            )
        else:
            self.queue_function(
                liquid_pump.pump_dispense, int(flow * 1000), int(volume * 1000)
            )
        time1 = time.time()
        for i in range(run_time + 1):
            if self.stop_run:
                self.queue_function(liquid_pump.pump_stop)
                break
            (
                time.sleep(time1 + i + 1 - time.time())
                if time1 + i + 1 - time.time() > 0
                else time.sleep(0)
            )
        pos = self.get_liquid_pump_position(liquid_pump)
        self.pump_status.emit(pump_num, f"Stopped at {pos}")

    def stop_liquid_pump(self, pump_num: int, liquid_pump: object) -> None:
        """
        stop liuqid pump

        Args:
            pump_num (int): index of pump in self.liquid_pump_list
            liquid_pump (object): liquid pump object defined as value
                                    of self.running_pumps dictionary
        """
        self.queue_function(liquid_pump.pump_stop)
        self.pump_status.emit(pump_num, "Pump Stopped")

    def get_liquid_pump_position(self, liquid_pump: object) -> int:
        """
        get the pump position

        Args:
            liquid_pump (object): liquid pump object defined as value
                                    of self.running_pumps dictionary

        Returns:
            int: pump position in steps
        """
        pos = self.queue_function(liquid_pump.get_pump_position)
        return pos

    def home_liquid_pump(self, pump_num: int, liquid_pump: object) -> None:
        """
        home liquid pump

        Args:
            pump_num (int): index of pump in self.liquid_pump_list
            liquid_pump (object): liquid pump object defined as value
                                    of self.running_pumps dictionary
        """
        self.pump_status.emit(pump_num, "Homing Pump")
        self.queue_function(liquid_pump.pump_home)

    def start_vacuum_pump(self, vac_pump: object, vac_level: int) -> None:
        """
        start vacuum pump at set point

        Args:
            vac_pump (object): vacuum pump object defined as value
                                    of self.running_degassers dictionary
            vac_level (int): vacuum level in mmHg.  If vac_level is 0,
                                stop the vacuum pump
        """
        if vac_level == 0:
            self.queue_function(vac_pump.pump_stop)
        else:
            self.queue_function(vac_pump.set_setpoint, vac_level)
            self.queue_function(vac_pump.pump_start)

    def stop_vacuum_pump(self, vac_pump: object) -> None:
        """
        stop the vacuum pump

        Args:
            vac_pump (object): vacuum pump object defined as value
                                    of self.running_degassers dictionary
        """
        self.queue_function(vac_pump.pump_stop)

    def get_vacuum_level(self, vac_pump: object) -> int:
        """
        get the vacuum level in mmHg

        Args:
            vac_pump (object): vacuum pump object defined as value
                                    of self.running_degassers dictionary

        Returns:
            int: vacuum level in mmHg
        """
        return self.queue_function(vac_pump.get_average_vacuum)

    def get_vacuum_rpm(self, vac_pump: object) -> int:
        """
        get the average rpm of the vacuum pump

        Args:
            vac_pump (object): vacuum pump object defined as value
                                    of self.running_degassers dictionary

        Returns:
            int: average RPM of the vacuum pump
        """
        return self.queue_function(vac_pump.get_average_rpm)

    def move_valve(self, valve: object, position: int) -> None:
        """
        move valve to position

        Args:
            valve (object): valve object defined as value
                            of self.running_valves dictionary
            position (int): new valve position
        """
        self.queue_function(valve.valve_position, position)
        self.valve_moved = True

    def home_valve(self, valve: object) -> None:
        """
        Home valve

        Args:
            valve (object): valve object defined as value
                            of self.running_valves dictionary
        """
        self.queue_function(valve.valve_home)

    def get_valve_position(self, valve: object) -> int:
        """
        get valve current position

        Args:
            valve (object): valve object defined as value
                            of self.running_valves dictionary

        Returns:
            int: current valve position
        """
        return self.queue_function(valve.get_valve_status)

    def get_vacuum_pump_status(self, vac_pump: object) -> int:
        """
        get vacuum pump status, whether it is off or on

        Args:
            vac_pump (object): vacuum pump object defined as value
                                of self.running_degassers dictionary

        Returns:
            int: vacuum pump status, 0 means off, 1 means on
        """
        return self.queue_function(vac_pump.get_system_state)[0]

    def set_uv_state(self, uv: object, state: int) -> None:
        """
        set UV detector state

        Args:
            uv (object): UV detector object defined as value
                        of self.running_uvs dictionary
            state (int): 1: turn LED on
                         0: turn LED off
        """
        self.queue_function(uv.set_led_state, state)
        for key, val in self.running_uvs:
            if val == uv:
                name = key
                break
        uv_index = self.uv_list.index(name)
        if state == 1:
            self.uv_status[uv_index] = True
        else:
            self.uv_status[uv_index] = False
