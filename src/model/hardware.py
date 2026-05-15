import logging
import time

import nidaqmx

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
    )  # data signals (time, y1 data, y2 data)
    # to send for plotting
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
    cfp_status = qtc.Signal(int, str)
    # continuous flow pump status (cfp number, status)
    inter_change = qtc.Signal(float)  # signal to change timer1 interval time
    start_log_timer = qtc.Signal(float)  # signal to start logging timer

    timer1_sig = qtc.Signal(int, bool)
    timer2_sig = qtc.Signal(int, bool)
    plot_timer_sig = qtc.Signal(int, bool)
    log_timer_sig = qtc.Signal(int, bool)
    start_fast_log_sig = qtc.Signal(int, bool)
    uv_status_timer_sig = qtc.Signal(int, bool)

    start_system_logging = qtc.Signal(bool)
    update_pv = qtc.Signal(bool)
    uv_status_change = qtc.Signal()

    def __init__(self) -> None:
        super(Hardware, self).__init__()
        log.info("start Hardware module")
        self.valve_moved: bool = False
        self.pump_moving: bool = False
        self.stop_run: bool = False  # flag for stopping run
        self.y1_choice: list = [0, []]
        self.y2_choice: list = [0, []]
        self.ni_running = False

    def get_data(self) -> list:
        """
        get the pressure data and UV data

        Returns:
            list: list of pressure list and UV list
        """

        data: list = [[], [], [], [], [], [], []]
        if len(self.PS200_list) > 0:
            for i, ps200_name in enumerate(self.PS200_list):
                ps200_obj = self.running_ps200s[ps200_name]
                ps200_com_num = self.components_com[ps200_obj]
                try:
                    if ps200_obj:
                        pdata = self.queue_function(
                            ps200_com_num, ps200_obj.get_pressure
                        )
                    else:
                        pdata = None
                    if pdata:
                        p_data = round(
                            pdata - self.zero_pressure[i],
                            2,
                        )
                        if p_data > self.ps_limit[i] - self.zero_pressure[i]:
                            self.stop_run = True
                        pdata *= self.pressure_conversion
                    else:
                        p_data = np.nan
                except Exception as e:
                    log.error(e)
                    p_data = np.nan
                data[0].append(p_data)
        if len(self.uv_list) > 0:
            for uv_name in self.uv_list:
                uv_obj = self.running_uvs[uv_name]
                uv_com_num = self.components_com[uv_obj]
                try:
                    if uv_obj:
                        uv_data = self.queue_function(
                            uv_com_num, uv_obj.get_high_res_adc
                        )
                except Exception as e:
                    log.error(e)
                    uv_data = np.nan
                data[1].append(uv_data)
        if len(self.degasser_list) > 0:
            for degasser_name in self.degasser_list:
                degasser_obj = self.running_degassers[degasser_name]
                degasser_com_num = self.components_com[degasser_obj]
                try:
                    if degasser_obj:
                        dg_vac_raw = self.queue_function(
                            degasser_com_num, degasser_obj.get_average_vacuum
                        )
                    else:
                        dg_vac_raw = None
                    if dg_vac_raw:
                        dg_vac = dg_vac_raw
                    else:
                        dg_vac = np.nan
                    # dg_vac = self.get_vacuum_level(degasser_obj)
                except Exception as e:
                    log.error(e)
                    dg_vac = np.nan
                data[2].append(dg_vac)
                try:
                    if degasser_obj:
                        dg_vac_raw = self.queue_function(
                            degasser_com_num, degasser_obj.get_average_rpm
                        )
                    else:
                        dg_vac_raw = None
                    if dg_vac_raw:
                        dg_rpm = dg_vac_raw
                    else:
                        dg_rpm = np.nan
                    # dg_rpm = self.get_vacuum_rpm(degasser_obj)
                except Exception as e:
                    log.error(e)
                    dg_rpm = np.nan
                data[3].append(dg_rpm)
        if len(self.suv_list) > 0:
            for suv_name in self.suv_list:
                suv_obj = self.running_suvs[suv_name]
                suv_com_num = self.components_com[suv_obj]
                try:
                    if suv_obj:
                        suv_data = self.queue_function(
                            suv_com_num, suv_obj.uv_get, False
                        )[1]
                except Exception as e:
                    log.error(e)
                    suv_data = np.nan
                data[4].append(suv_data)
        if len(self.scale_list) > 0:
            for scale_name in self.scale_list:
                scale_obj = self.running_scales[scale_name]
                scale_com_num = self.components_com[scale_obj]
                try:
                    if scale_obj:
                        scale_data = self.queue_function(
                            scale_com_num, scale_obj.get_weight_data
                        )
                        if not scale_data:
                            scale_data = None
                except Exception as e:
                    log.error(e)
                    scale_data = None
                data[5].append(scale_data)
        if len(self.ai_list) > 0:
            for i, analog_input in enumerate(self.ai_list):
                analog_obj = self.running_ais[analog_input]
                try:
                    if self.analog_type[analog_input] == "ads":
                        analog_obj_com_num = self.components_com[analog_obj]
                        ai_data = self.queue_function(
                            analog_obj_com_num,
                            analog_obj.get_adc,
                            int(self.ais[analog_input]["Channel"]),
                        )
                    elif self.analog_type[analog_input] == "ni":
                        ai_data = self.get_ni_data(analog_input)
                    if (
                        self.cali_param_ais[i][0] == 1
                        and self.cali_param_ais[i][1] == 0
                    ):
                        round_num = 5
                    else:
                        round_num = 2
                    ai_data = (
                        ai_data * self.cali_param_ais[i][0]
                        + self.cali_param_ais[i][1]
                    )
                    if ai_data:
                        ai_data = round(ai_data, round_num)
                    else:
                        ai_data = np.nan
                except Exception as e:
                    log.error(e)
                    ai_data = np.nan
                data[6].append(ai_data)

        return data

    def queue_function(self, com_num, func, *args, **kwargs) -> typing.Any:
        """
        queue function for running function need to visit COM port

        Args:
            com_num (int): index in self.com_ports_list
            func (function): function to wrap

        Returns:
            typing.Any: return result from executing func function
        """
        while self.data_flag[com_num] is True:
            time.sleep(0.01)
        # set a flag to show that one command is accessing the hardware
        self.data_flag[com_num] = True

        def wrapper():
            try:
                result = func(*args, **kwargs)
                self.data_flag[com_num] = False
                if result:
                    return result
                else:
                    return None
            except Exception as e:
                self.data_flag[com_num] = False
                log.error(e)
                return None

        return wrapper()

    def set_zero_pressure(self) -> None:
        """
        set zero pressure for PS transducers
        """
        for i, ps200_name in enumerate(self.PS200_list):
            ps200_obj = self.running_ps200s[ps200_name]
            ps200_com_num = self.components_com[ps200_obj]
            try:
                if ps200_obj:
                    pdata = self.queue_function(
                        ps200_com_num, ps200_obj.get_pressure
                    )
                if pdata:
                    p_data = round(pdata, 2)
                    self.zero_pressure[i] = p_data
            except Exception as e:
                log.error(e)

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
        try:
            pump_name = self.liquid_pump_list[pump_num]
            com_port_num = self.components_com[liquid_pump]
            if liquid_pump is None:
                return
            if bool:
                action = "Aspirating"
                data = self.queue_function(
                    com_port_num,
                    liquid_pump.pump_aspirate,
                    int(flow * 1000),
                    int(volume * 1000),
                )
            else:
                action = "Dispensing"
                data = self.queue_function(
                    com_port_num,
                    liquid_pump.pump_dispense,
                    int(flow * 1000),
                    int(volume * 1000),
                )
            log.info(f"{action} {pump_name} for {volume}uL at {flow}uL/min")
            self.pump_moving = True
            if data != 1:
                log.error(f"{pump_name} command failed")
                self.msg_box.emit(
                    "Pump Error", "Pump command failed. Please check pump."
                )
                self.stop_run = True
                return
            if not self.liquid_pumps[pump_name]["Status"]:
                return
            # self.pump_moving = False
            self.pump_status.emit(pump_num, f"{action} {flow}uL")
            self.wait_for_pump_move(liquid_pump)
            pos = self.get_liquid_pump_position(liquid_pump)
            pump_step = int(self.liquid_pumps[pump_name]["Steps"][1:])
            direction = self.liquid_pumps[pump_name]["Steps"][0]
            pump_volume = self.liquid_pumps[pump_name]["Volume"]
            if pos:
                if pos >= 0:
                    if direction == "+":
                        pos_volume = round(pos / pump_step * pump_volume, 1)
                    else:
                        pos_volume = round(
                            (pump_step - pos) / pump_step * pump_volume, 1
                        )
                    self.pump_status.emit(
                        pump_num,
                        f"{action}: At {pos}\nvolume: {pos_volume} uL",
                    )
                    time.sleep(self.liquid_pumps[pump_name]["Post-wait(sec)"])
                    return 1
                else:
                    self.pump_status.emit(pump_num, "Home Pump")
                    return 1
            else:
                self.pump_status.emit(pump_num, "ERROR")
                return 0
        except Exception as e:
            log.error(e)

    def stop_liquid_pump(self, pump_num: int, liquid_pump: object) -> None:
        """
        stop liuqid pump

        Args:
            pump_num (int): index of pump in self.liquid_pump_list
            liquid_pump (object): liquid pump object defined as value
                                    of self.running_pumps dictionary
        """
        try:
            if liquid_pump:
                com_port_num = self.components_com[liquid_pump]
                self.queue_function(com_port_num, liquid_pump.pump_stop)
                log.info(f"{self.liquid_pump_list[pump_num]} stopped")
                self.pump_status.emit(pump_num, "Pump Stopped")
                return 1
            else:
                return 0
        except Exception as e:
            log.error(e)

    def get_liquid_pump_position(self, liquid_pump: object) -> int:
        """
        get the pump position

        Args:
            liquid_pump (object): liquid pump object defined as value
                                    of self.running_pumps dictionary

        Returns:
            int: pump position in steps
        """
        try:
            if liquid_pump:
                com_port_num = self.components_com[liquid_pump]
                pos = self.queue_function(
                    com_port_num, liquid_pump.get_pump_position, False
                )
                return pos
            else:
                return None
        except Exception as e:
            log.error(e)
            return None

    def check_liquid_pump_home_state(self, liquid_pump: object) -> bool:
        """
        check whether liquid pump at home state or not

        Args:
            liquid_pump (object): liquid pump object defined as value
                                    of self.running_pumps dictionary

        Returns:
            bool: at home state (True) or not (False)
        """
        try:
            if liquid_pump:
                com_port_num = self.components_com[liquid_pump]
                pos = self.queue_function(
                    com_port_num, liquid_pump.get_pump_status, False
                )[2]
                if pos == 0:
                    return True
                else:
                    return False
            else:
                return None
        except Exception as e:
            log.error(e)
            return None

    def home_liquid_pump(self, pump_num: int, liquid_pump: object) -> None:
        """
        home liquid pump

        Args:
            pump_num (int): index of pump in self.liquid_pump_list
            liquid_pump (object): liquid pump object defined as value
                                    of self.running_pumps dictionary
        """
        try:
            if liquid_pump:
                com_port_num = self.components_com[liquid_pump]
                self.pump_status.emit(pump_num, "Homing Pump")
                pump_total_volume = self.liquid_pumps[
                    self.liquid_pump_list[pump_num]
                ]["Volume"]
                direction = self.liquid_pumps[self.liquid_pump_list[pump_num]][
                    "Steps"
                ][0]
                flowrate = int(pump_total_volume * 1000)
                self.queue_function(
                    com_port_num,
                    liquid_pump.pump_home,
                    flowrate,
                )
                log.info(f"Homeing {self.liquid_pump_list[pump_num]}")
                self.wait_for_pump_move(liquid_pump)
                status = self.check_liquid_pump_home_state(liquid_pump)
                if status:
                    if direction == "+":
                        pump_total_volume = 0
                    self.pump_status.emit(
                        pump_num, f"Pump Homed!\nAt pos {pump_total_volume} uL"
                    )
                    log.info(f"{self.liquid_pump_list[pump_num]} is homed")
                    return 1
                else:
                    self.pump_status.emit(pump_num, "Error!\nPump not Homed")
                    return 0
        except Exception as e:
            log.error(e)

    def wait_for_pump_move(self, pump: object) -> None:
        """
        wait for pump move

        Args:
            pump (object): pump object
        """
        try:
            if pump:
                com_port_num = self.components_com[pump]
                success = False
                failed = False
                while not success and not failed and not self.stop_run:
                    time.sleep(1)
                    status = self.queue_function(
                        com_port_num, pump.get_pump_status, False
                    )[0]
                    failed = status == -1
                    success = status == 0
                if self.stop_run:
                    self.queue_function(com_port_num, pump.pump_stop)
                if failed:
                    log.error("Could not Communicate with pump")
                    return 0
                else:
                    return 1
            else:
                return 0
        except Exception as e:
            log.error(e)
            return 0

    def start_vacuum_pump(self, vac_pump: object, vac_level: int) -> None:
        """
        start vacuum pump at set point

        Args:
            vac_pump (object): vacuum pump object defined as value
                                    of self.running_degassers dictionary
            vac_level (int): vacuum level in mmHg.  If vac_level is 0,
                                stop the vacuum pump
        """
        try:
            if vac_pump:
                com_port_num = self.components_com[vac_pump]
                if vac_level == 0:
                    self.queue_function(com_port_num, vac_pump.pump_stop)
                    log.info("vacuum pump is stopped")
                    return 1
                else:
                    self.queue_function(
                        com_port_num, vac_pump.set_setpoint, vac_level
                    )
                    self.queue_function(com_port_num, vac_pump.pump_start)
                    log.info(f"vacuum pump is set at {vac_level}mmHg")
                    return 1
        except Exception as e:
            log.error(e)

    def stop_vacuum_pump(self, vac_pump: object) -> None:
        """
        stop the vacuum pump

        Args:
            vac_pump (object): vacuum pump object defined as value
                                    of self.running_degassers dictionary
        """
        try:
            if vac_pump:
                com_port_num = self.components_com[vac_pump]
                self.queue_function(com_port_num, vac_pump.pump_stop)
                log.info("vacuum pump is stopped")
                return 1
        except Exception as e:
            log.error(e)

    def get_vacuum_level(self, vac_pump: object) -> int:
        """
        get the vacuum level in mmHg

        Args:
            vac_pump (object): vacuum pump object defined as value
                                    of self.running_degassers dictionary

        Returns:
            int: vacuum level in mmHg
        """
        try:
            if vac_pump:
                com_port_num = self.components_com[vac_pump]
                return self.queue_function(
                    com_port_num, vac_pump.get_average_vacuum
                )
            else:
                return None
        except Exception as e:
            log.error(e)
            return None

    def get_vacuum_rpm(self, vac_pump: object) -> int:
        """
        get the average rpm of the vacuum pump

        Args:
            vac_pump (object): vacuum pump object defined as value
                                    of self.running_degassers dictionary

        Returns:
            int: average RPM of the vacuum pump
        """
        try:
            if vac_pump:
                com_port_num = self.components_com[vac_pump]
                return self.queue_function(
                    com_port_num, vac_pump.get_average_rpm
                )
            else:
                return None
        except Exception as e:
            log.error(e)
            return None

    def move_valve(
        self, valve: object, position: int, mode: str = "default"
    ) -> None:
        """
        move valve to position

        Args:
            valve (object): valve object defined as value
                            of self.running_valves dictionary
            position (int): new valve position
            mode (str): "default", "CW" or "CCW"
        """
        try:
            if valve:
                com_port_num = self.components_com[valve]
                for i, value in enumerate(self.running_valves.values()):
                    if value == valve:
                        num = i
                        self.valves[self.valve_list[i]]["Status"] = position
                        self.save_json()
                        break
                self.valve_pos[num] = position
                if (
                    "Wait for valve move"
                    not in self.valves[self.valve_list[num]].keys()
                ):
                    self.valves[self.valve_list[num]][
                        "Wait for valve move"
                    ] = True
                    self.save_json()
                to_wait = self.valves[self.valve_list[num]][
                    "Wait for valve move"
                ]
                if mode == "default":
                    data = self.queue_function(
                        com_port_num, valve.valve_position, position, to_wait
                    )
                elif mode == "CW":
                    data = self.queue_function(
                        com_port_num,
                        valve.valve_position_cw,
                        position,
                        to_wait,
                    )
                elif mode == "CCW":
                    data = self.queue_function(
                        com_port_num,
                        valve.valve_position_ccw,
                        position,
                        to_wait,
                    )
                else:
                    log.error(f"Invalid mode: {mode}")
                    return 0
                if data == 1:
                    log.info(
                        f"{self.valve_list[num]} moved to position "
                        f"{position} by {mode} direction"
                    )
                    self.valve_moved = True
                    return 1
                else:
                    return 0
                # self.queue_function(valve.valve_position, position)
        except Exception as e:
            log.error(e)

    def wait_for_valve_move(self, valve: object) -> None:
        """
        wait for pump move

        Args:
            pump (object): pump object
        """
        try:
            if valve:
                com_port_num = self.components_com[valve]
                status = self.queue_function(
                    com_port_num, valve._wait_for_valve_move
                )
                return status
            else:
                return 0
        except Exception as e:
            log.error(e)
            return 0

    def home_valve(self, valve: object) -> None:
        """
        Home valve

        Args:
            valve (object): valve object defined as value
                            of self.running_valves dictionary
        """
        try:
            if valve:
                com_port_num = self.components_com[valve]
                log.info("Home valve")
                self.queue_function(com_port_num, valve.valve_home)
                return 1
            else:
                return 0
        except Exception as e:
            log.error(e)

    def get_valve_position(self, valve: object) -> int:
        """
        get valve current position

        Args:
            valve (object): valve object defined as value
                            of self.running_valves dictionary

        Returns:
            int: current valve position
        """
        try:
            if valve:
                com_port_num = self.components_com[valve]
                current_pos = self.queue_function(
                    com_port_num, valve.get_valve_status
                )
                if current_pos:
                    return current_pos[0]
                else:
                    return -1
            else:
                return -1
        except Exception as e:
            log.error(e)

    def get_vacuum_pump_status(self, vac_pump: object) -> int:
        """
        get vacuum pump status, whether it is off or on

        Args:
            vac_pump (object): vacuum pump object defined as value
                                of self.running_degassers dictionary

        Returns:
            int: vacuum pump status, 0 means off, 1 means on
        """
        try:
            if vac_pump:
                com_port_num = self.components_com[vac_pump]
                status = self.queue_function(
                    com_port_num, vac_pump.get_system_state
                )
            else:
                status = None
            if status:
                return status[0]
            else:
                return None
        except Exception as e:
            log.error(e)
            return None

    def set_uv_state(self, uv_name: str, state: int) -> None:
        """
        set UV detector state

        Args:
            uv (object): UV detector object defined as value
                        of self.running_uvs dictionary
            state (int): 1: turn LED on
                         0: turn LED off
        """
        try:
            log.info(f"setting {uv_name} state to {state}")
            if uv_name in self.uv_list:
                uv = self.running_uvs[uv_name]
                com_port_num = self.components_com[uv]
                self.queue_function(com_port_num, uv.set_led_state, state)
                uv_index = self.uv_list.index(uv_name)
                if state == 1:
                    self.uv_status[uv_index] = True
                else:
                    self.uv_status[uv_index] = False
            else:
                uv = self.running_suvs[uv_name]
                com_port_num = self.components_com[uv]
                self.queue_function(com_port_num, uv.set_led_state, state)
                suv_index = self.suv_list.index(uv_name)
                if state == 1:
                    self.suv_status[suv_index] = True
                else:
                    self.suv_status[suv_index] = False
            all_false = all(
                x is False for x in (self.suv_status + self.uv_status)
            )
            if all_false:
                self.disable_zero_uv_button = True
            else:
                self.disable_zero_uv_button = False
            self.uv_status_change.emit()
            return 1
        except Exception as e:
            log.error(e)
            return 0

    def balance_uv(self, uv_name: str) -> None:
        """
        balance UV

        Args:
            uv_name (str): uv name
        """
        try:
            if uv_name in self.running_uvs:
                uv = self.running_uvs[uv_name]
                com_port_num = self.components_com[uv]
                uv_num = self.uv_list.index(uv_name)
                if not self.uv_status[uv_num]:
                    self.set_uv_state(uv_name, 1)
                sum = 0
                for _ in range(5):
                    uv_level = self.queue_function(
                        com_port_num, uv.get_high_res_adc
                    )
                    sum += uv_level
                    time.sleep(0.2)
                uv_level = round(sum / 5)
                self.zero_uv[uv_num] = uv_level
                self.uvs[self.uv_list[uv_num]]["Status"] = uv_level
                log.info(f"balanced {self.uv_list[uv_num]}")
            else:
                uv = self.running_suvs[uv_name]
                com_port_num = self.components_com[uv]
                uv_num = self.suv_list.index(uv_name)
                if not self.suv_status[uv_num]:
                    self.set_uv_state(uv_name, 1)
                sum = 0
                for _ in range(5):
                    suv_level = self.queue_function(
                        com_port_num, uv.uv_get, False
                    )[1]
                    sum += suv_level
                    time.sleep(0.2)
                suv_level = round(sum / 5)
                self.zero_suv[uv_num] = suv_level
                self.suvs[self.suv_list[uv_num]]["Status"] = suv_level
                log.info(f"stand alone balanced {self.suv_list[uv_num]}")
            self.save_json()
            return 1
        except Exception as e:
            log.error(e)
            return 0

    def get_black_uv(self) -> None:
        """
        get uv ready with no power
        """
        try:
            self.black_uv = []
            for uv in self.running_uvs.values():
                com_port_num = self.components_com[uv]
                uv_level = self.queue_function(
                    com_port_num, uv.get_high_res_adc
                )
                if uv_level > 50:
                    black = 50
                else:
                    black = uv_level
                self.black_uv.append(black)
                log.info(f"black uv is {self.black_uv[-1]}")
                return 1
        except Exception as e:
            log.error(e)
            return 0

    def get_black_suv(self) -> None:
        """
        get uv ready with no power
        """
        try:
            self.black_suv = []
            for suv in self.running_suvs.values():
                com_port_num = self.components_com[suv]
                uv_level = self.queue_function(com_port_num, suv.uv_get, False)
                if uv_level[1] > 50:
                    black = 50
                else:
                    black = uv_level[1]
                self.black_suv.append(black)
                log.info(f"stand alone black suv is {self.black_suv[-1]}")
                return 1
        except Exception as e:
            log.error(e)
            return 0

    def set_uv_current(self, new_current: float, uv_name: str) -> None:
        """
        set UV current

        Args:
            uv_name (str): uv name
        """
        try:
            if uv_name in self.running_uvs:
                uv = self.running_uvs[uv_name]
                com_port_num = self.components_com[uv]
                uv_num = self.uv_list.index(uv_name)
                self.queue_function(
                    com_port_num, uv.set_led_current, new_current
                )
                log.info(
                    f"set {self.uv_list[uv_num]} current at {new_current} mA"
                )
            else:
                uv = self.running_suvs[uv_name]
                com_port_num = self.components_com[uv]
                uv_num = self.suv_list.index(uv_name)
                self.queue_function(
                    com_port_num, uv.set_led_current, new_current
                )
                log.info(
                    f"set {self.suv_list[uv_num]} current at {new_current} mA"
                )
            return 1
        except Exception as e:
            log.error(e)
            return 0

    def get_uv_status(self, uv_name: str) -> list[float, float, float]:
        """
        get uv status

        Args:
            uv_name (str): uv name

        Returns:
            list: output, include[current, voltage, ADC]
        """
        try:
            if uv_name in self.running_uvs:
                uv = self.running_uvs[uv_name]
                com_port_num = self.components_com[uv]
                current = self.queue_function(com_port_num, uv.get_led_current)
                voltage = self.queue_function(
                    com_port_num, uv.get_high_res_voltage
                )
                adc = self.queue_function(com_port_num, uv.get_high_res_adc)

            else:
                uv = self.running_suvs[uv_name]
                com_port_num = self.components_com[uv]
                current = self.queue_function(com_port_num, uv.get_led_current)
                [voltage, adc, _] = self.queue_function(
                    com_port_num, uv.uv_get, False
                )
            return current, voltage, adc

        except Exception as e:
            log.error(e)

    def run_cfp(self, cfp_num: int, cfp: object, flowrate: float) -> None:
        """
        run continuous flow pump at flowrate (ul/min)

        Args:
            cfp (object): continuous pump
            flowrate (float): float rate in uL/min
        """
        try:
            if cfp:
                com_port_num = self.components_com[cfp]
                if flowrate > 0:
                    self.queue_function(
                        com_port_num, cfp.pump_flow, int(flowrate * 1000)
                    )
                    self.cfp_status.emit(
                        cfp_num, f"Running at {flowrate} uL/min"
                    )
                else:
                    self.queue_function(com_port_num, cfp.pump_stop)
                    self.cfp_status.emit(cfp_num, "Pump Stopped")
                return 1
            else:
                return 0
        except Exception as e:
            log.error(e)

    def start_trigger(self, trigger: object, action: str) -> None:
        """
        start trigger

        Args:
            trigger_num (int): trigger number
            trigger (object): trigger object
            action(str): action ("Trigger", "ON", "OFF")
        """
        try:
            log.info("start trigger")
            if action != "OFF":
                trigger.relay_on()
            if action == "Trigger":
                time.sleep(1)
            if action != "ON":
                trigger.relay_off()
            return 1
        except Exception as e:
            log.error(e)
            return 0

    def svm_operation(self, svm_name: str, action: str, cha: int) -> None:
        """
        operation of svm solenoid valve

        Args:
            svm (str): svm board name
            action (str): open or close
            cha (int): channel nnumber
        """
        try:
            log.info(f"{action} {svm_name} channel {cha}")
            svm_obj = self.running_svms[svm_name]
            com_port_num = self.components_com[svm_obj]
            if action == "energize":
                result = self.queue_function(
                    com_port_num, svm_obj.solenoid_activate, cha
                )
                if result == 1:
                    self.svms[svm_name]["Status"][cha - 1] = 1
            else:
                result = self.queue_function(
                    com_port_num, svm_obj.solenoid_deactivate, cha
                )
                if result == 1:
                    self.svms[svm_name]["Status"][cha - 1] = 0
            self.update_pv.emit(True)
            self.save_json()
            return 1
        except Exception as e:
            log.error(e)
            return 0

    def wait_for_led_on(self, suv_name: str) -> None:
        """
        wait until LED is on. used for trigger application.

        Args:
            suv_name (str): name of the suv
        """
        if suv_name in self.running_suvs:
            if not self.suvs[suv_name]["Wait for Trigger 1"]:
                return
            suv = self.running_suvs[suv_name]
            com_port_num = self.components_com[suv]
            uv_index = self.suv_list.index(suv_name)
            on_time = self.queue_function(com_port_num, suv.get_led_state)
            while on_time == 0:
                time.sleep(0.1)
                on_time = self.queue_function(com_port_num, suv.get_led_state)
            time.sleep(1)
            self.set_uv_state(suv_name, 1)
            self.suv_status[uv_index] = True

    def get_ni_data(self, ai_name: str) -> float:
        """
        get data from NI device

        Args:
            chaai_obj(str): nidaqmx Task object
        """
        try:
            if self.ni_running:
                time.sleep(0.001)
            self.ni_running = True
            with nidaqmx.Task() as task:
                channel_name = self.ais[ai_name]["Channel"]
                task.ai_channels.add_ai_voltage_chan(channel_name)
                raw_data = task.read()
                if not raw_data:
                    raw_data = 0
            self.ni_running = False
            # log.info(raw_data)
            return raw_data
        except Exception as e:
            log.error(e)
            return 0
