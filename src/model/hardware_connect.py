"""Module providing system hardware configuration"""

import logging

from ihslibrary.cc import DPP
from ihslibrary.idex import IdexDegasser, IdexPressure, IdexSVM, IdexUV
from ihslibrary.rheolink import RheoPump, RheoValve
from ihslibrary.thirdparty import mt_ag, relay
from ihslibrary.usbi2c import ADS1115, PS200, SIB, AdapterBase

from .system_para import SystemPara

log = logging.getLogger("instrument")

# ruff: noqa: BLE001


class SystemHardware(SystemPara):
    """
    class for connected hardware configuration
    include a pressure sensor, an SVM board, a SIB board,
    a 2.5ml liquid pump, a 12/13 valve, 2 degasser with control
    of 1 degasser vacuum pump
    """

    def __init__(self) -> None:
        log.info("start SystemHardware")
        super().__init__()
        self.data_flag: list = []
        self.suv_fast_log: dict = {}

    def connect_system(self) -> bool:
        """
        connect system through COM port com1
        Returns
        -------
        Boolean
            True if components connect successfully,
            False if not connect successfully
        """
        self.running_valves: dict = {}
        self.running_pumps: dict = {}
        self.running_degassers: dict = {}
        self.running_suvs: dict = {}
        self.running_cfps: dict = {}
        self.running_ps200s: dict = {}
        self.running_triggers: dict = {}
        self.running_scales: dict = {}
        self.running_svms: dict = {}
        self.com_control: dict = {}
        self.i2c_com = []
        self.serial_com = []
        self.components_com = {}
        # initialize dictionary to store COM port objects
        for com in self.com_ports_list:
            if self.com_ports[com]["Is_I2C"] is True:
                com_obj = AdapterBase(port=self.com_ports[com]["COM_port"])
                com_obj.close()
                self.com_control[com] = com_obj
                self.i2c_com.append(com_obj)
            else:
                self.com_control[com] = self.com_ports[com]["COM_port"]
        avail_com = list(self.com_control.keys())
        valve_comp = [
            self.running_valves,
            self.valves,
            self.valve_list,
            RheoValve,
            [lambda x: x.valve_home()],
        ]
        pump_comp = [
            self.running_pumps,
            self.liquid_pumps,
            self.liquid_pump_list,
            RheoPump,
            [],
        ]
        degasser_comp = [
            self.running_degassers,
            self.degassers,
            self.degasser_list,
            IdexDegasser,
            [lambda x: x.pump_start()],
        ]
        ps200_comp = [
            self.running_ps200s,
            self.PS200s,
            self.PS200_list,
            [PS200, IdexPressure],
            [],
        ]
        suv_comp = [
            self.running_suvs,
            self.suvs,
            self.suv_list,
            IdexUV,
            [lambda x: x.set_led_state(0)],
        ]
        cfp_comp = [
            self.running_cfps,
            self.cfps,
            self.cfp_list,
            DPP,
            [],
        ]
        trigger_comp = [
            self.running_triggers,
            self.triggers,
            self.trigger_list,
            relay.RelayControlSeries,
            [],
        ]
        scale_comp = [
            self.running_scales,
            self.scales,
            self.scale_list,
            mt_ag.Mt_Ag,
            [],
        ]
        svm_comp = [
            self.running_svms,
            self.svms,
            self.svm_list,
            IdexSVM,
            [lambda x: x.solenoid_open(0)],
        ]

        dual_connect = [
            valve_comp,
            pump_comp,
            degasser_comp,
            suv_comp,
            svm_comp,
        ]
        for comp in dual_connect:
            for j, component in enumerate(comp[2]):
                try:
                    com_name = comp[1][component]["COM"]
                    if com_name in avail_com:
                        serial_main_1 = self.com_control[com_name]
                        i2c = self.com_ports[com_name]["Is_I2C"]
                    else:
                        address = comp[1][component]["Address"]
                        if address:
                            i2c = True
                            serial_main_1 = AdapterBase(port=com_name)
                        else:
                            i2c = False
                            serial_main_1 = com_name
                    if i2c:
                        comp_obj = comp[3](
                            serial_controller=serial_main_1,
                            device_address=comp[1][component]["Address"],
                            is_i2c=True,
                        )
                        self.i2c_com.append(comp_obj)
                    else:
                        comp_obj = comp[3](port=serial_main_1)
                        self.serial_com.append(comp_obj)
                    comp[0][component] = comp_obj
                    self.components_com[comp_obj] = self.com_ports_list.index(
                        com_name
                    )
                    for func in comp[4]:
                        func(comp_obj)
                except Exception as e:
                    log.error(e)
                    del comp[2][j]
        for svm_board in self.svm_list:
            self.svms[svm_board]["Status"] = [0 for _ in range(10)]
        self.suv_status = []
        for suv in self.suv_list:
            self.suv_fast_log[suv] = False
            self.suv_status.append(False)
            if "Wait for Trigger 1" not in self.suvs[suv]:
                self.suvs[suv]["Wait for Trigger 1"] = False
                self.save_json()
            if self.suvs[suv]["Wait for Trigger 1"]:
                self.running_suvs[suv].trigger_set_enable(1, 1)
            else:
                self.running_suvs[suv].trigger_set_enable(1, 0)

        i2c_connect = [ps200_comp, cfp_comp]
        for index, comp in enumerate(i2c_connect):
            for j, component in enumerate(comp[2]):
                try:
                    com_name = comp[1][component]["COM"]
                    if com_name in avail_com:
                        serial_main_1 = self.com_control[com_name]
                        i2c = self.com_ports[com_name]["Is_I2C"]
                    else:
                        i2c = True
                        serial_main_1 = AdapterBase(port=com_name)
                    if i2c:
                        if index == 0:
                            if comp[1][component]["is PS200"]:
                                module = comp[3][0]
                            else:
                                module = comp[3][1]
                            comp_obj = module(
                                serial_controller=serial_main_1,
                                device_address=comp[1][component]["Address"],
                                pressure_unit="psi",
                            )
                            self.zero_pressure.append(0)
                        else:
                            comp_obj = comp[3](
                                serial_controller=serial_main_1,
                                device_address=comp[1][component]["Address"],
                                is_i2c=True,
                            )
                        self.i2c_com.append(comp_obj)
                    else:
                        del comp[2][j]
                        log.error(f"{comp[2][j]} I2C Address not set")
                        continue
                    comp[0][component] = comp_obj
                    self.components_com[comp_obj] = self.com_ports_list.index(
                        com_name
                    )
                    for func in comp[4]:
                        func(comp_obj)
                except Exception as e:
                    log.error(e)
                    del comp[2][j]
        self.ps_limit = []
        for ps_sensor in self.PS200_list:
            self.ps_limit.append(self.PS200s[ps_sensor]["Limit"])

        uart_connect = [trigger_comp, scale_comp]
        for comp in uart_connect:
            for j, component in enumerate(comp[2]):
                try:
                    com_name = comp[1][component]["COM"]
                    if com_name in avail_com:
                        comp_obj = comp[3](port=self.com_control[com_name])
                    else:
                        comp_obj = comp[3](port=com_name)
                    self.serial_com.append(comp_obj)
                    comp[0][component] = comp_obj
                    self.components_com[comp_obj] = self.com_ports_list.index(
                        com_name
                    )
                    for func in comp[4]:
                        func(comp_obj)
                except Exception as e:
                    log.error(e)
                    del comp[2][j]

        self.running_ais = {}
        self.analog_unit = []
        self.cali_param_ais = []
        for i, analog_input in enumerate(self.ai_list):
            try:
                if "Address" in self.ais[analog_input]:
                    i2c = True
                    com_name = self.ais[analog_input]["COM"]
                    if com_name in avail_com:
                        serial_main_1 = self.com_control[com_name]
                else:
                    i2c = False

                if i2c:
                    analog_obj = ADS1115(
                        serial_main=serial_main_1,
                        device_address=self.ais[analog_input]["Address"],
                    )
                    self.i2c_com.append(analog_obj)
                    self.components_com[analog_obj] = (
                        self.com_ports_list.index(com_name)
                    )
                else:
                    analog_obj = analog_input
                self.analog_unit.append(
                    analog_input + f" [{self.ais[analog_input]['Status']}]"
                )
                self.cali_param_ais.append(
                    [
                        self.ais[analog_input]["Slope"],
                        self.ais[analog_input]["Intercept"],
                    ]
                )
                self.running_ais[self.ai_list[i]] = analog_obj
            except Exception as e:
                log.error(e)
                del self.ai_list[i]

        self.running_uvs = {}
        self.uv_status = []
        for i, uv_detector in enumerate(self.uv_list):
            try:
                com_name = self.uvs[uv_detector]["COM"]
                if com_name in avail_com:
                    serial_main_1 = self.com_control[com_name]
                    i2c = self.com_ports[com_name]["Is_I2C"]
                else:
                    serial_main_1 = AdapterBase(port=com_name)
                    i2c = True

                if i2c:
                    uv_obj = SIB(
                        serial_controller=serial_main_1,
                    )
                    self.running_uvs[self.uv_list[i]] = uv_obj
                    self.components_com[uv_obj] = self.com_ports_list.index(
                        com_name
                    )
                    self.i2c_com.append(uv_obj)
                    self.uv_status.append(False)
                    uv_obj.set_led_state(0)
                else:
                    del self.uv_list[i]
                    log.error("SIB I2C Address not set")
            except Exception as e:
                del self.uv_list[i]
                log.error(e)

        for _ in range(len(self.com_ports_list)):
            self.data_flag.append(False)
        return True

    def disconnect_sys(self) -> None:
        """
        disconnect the hardware!
        """
        for connection in self.i2c_com + self.serial_com:
            connection._ser.close()
        log.info("system disconnected")


if __name__ == "__main__":
    test = SystemHardware()
    print("connect")
    test.connect_system()
    # test.degasser.change_device_address(9)
