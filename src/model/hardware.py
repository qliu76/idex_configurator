import logging
import time

from .hardware_connect import SystemHardware
from .system_para import SystemPara
import PySide6.QtCore as qtc
import numpy as np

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
    # signal for starting a function run (such as priming, titler run, etc,
    # each comprising of a sequence of actions)
    status_update = qtc.Signal(str)
    # signal to send to main UI status bar to identfy which step is running,
    # showing in main statusbar
    msg_box = qtc.Signal(str, str)
    # signal for opening a message box (title, message)
    step_start = qtc.Signal(bool)  # signal to start a step, draw vline
    data_send = qtc.Signal(list)  # data collected and send to plot
    saturateuv = qtc.Signal(float)
    testuv = qtc.Signal(float)
    effi = qtc.Signal(float)
    vacuum_status = qtc.Signal(list)
    # signal for degasser status [vacuum level, rpm]
    save_data_sig = qtc.Signal(bool)
    set_flowrate = qtc.Signal(str, str)
    stop_pump_sig = qtc.Signal()
    system_status = qtc.Signal(float, float)
    pump_status = qtc.Signal(int, str)

    def __init__(self) -> None:
        super(Hardware, self).__init__()
        log.info("start Hardware module")
        self.data_flag: bool = False
        self.valve_moved = False
        self.stop_run: bool = False  # flag for stopping run
        # self.pump_run: bool = False

    def get_data(self) -> list:
        """
        get the vacuum data and UV data

        Returns:
            list: list of vacuum and UV
        """
        try:
            data = [[], []]
            if len(self.running_ps200s_name) > 0:
                for ps200_name in self.running_ps200s_name:
                    ps200 = self.running_ps200s[ps200_name]
                    data[0].append(
                        round(self.queue_function(ps200.get_pressure), 2)
                    )
            if len(self.running_uvs_name) > 0:
                for uv_name in self.running_uvs_name:
                    uv = self.running_uvs[uv_name]
                    data[1].append(
                        self.queue_function(uv.get_high_res_adc)
                    )
            return data
        except Exception as e:
            self.popup_info.emit("Error", f"get data error {e}")

    def queue_function(self, func, *args, **kwargs):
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

    def run_liquid_pump(self, liquid_pump, pump_num, bool, flow, volume):
        if bool:
            self.pump_status.emit(
                pump_num, f"Aspirating at {flow} uL/min"
            )
        else:
            self.pump_status.emit(
                pump_num, f"Dispensing at {flow} uL/min"
            )
        run_time = int(volume / flow * 60)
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

    def stop_liquid_pump(self, pump_num, liquid_pump):
        self.queue_function(liquid_pump.pump_stop)
        self.pump_status.emit(pump_num, "Pump Stopped")

    def get_liquid_pump_position(self, liquid_pump):
        pos = self.queue_function(liquid_pump.get_pump_position)
        return pos

    def home_liquid_pump(self, pump_num, liquid_pump):
        self.pump_status.emit(pump_num, "Homing Pump")
        self.queue_function(liquid_pump.pump_home)

    def start_vacuum_pump(self, vac_pump, vac_level):
        if vac_level == 0:
            self.queue_function(vac_pump.pump_stop)
        else:
            self.queue_function(vac_pump.set_setpoint, vac_level)
            self.queue_function(vac_pump.pump_start)

    def stop_vacuum_pump(self, vac_pump):
        self.queue_function(vac_pump.pump_stop)

    def get_vacuum_level(self, vac_pump):
        return self.queue_function(vac_pump.get_average_vacuum)

    def get_vacuum_rpm(self, vac_pump):
        return self.queue_function(vac_pump.get_average_rpm)

    def move_valve(self, valve, position):
        self.queue_function(valve.valve_position, position)
        self.valve_moved = True

    def home_valve(self, valve):
        self.queue_function(valve.valve_home)

    def get_valve_position(self, valve):
        return self.queue_function(valve.get_valve_status)

    def get_vacuum_pump_status(self, vac_pump):
        return self.queue_function(vac_pump.get_system_state)[0]

    def set_uv_state(self, uv, state):
        self.queue_function(uv.set_led_state, state)
        for key, val in self.running_uvs:
            if val == uv:
                name = key
                break
        uv_index = self.running_uvs_name.index(name)
        if state == 1:
            self.uv_status[uv_index] = True
        else:
            self.uv_status[uv_index] = False
