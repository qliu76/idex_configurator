"""Module providing system hardware configuration"""

import logging

from ihslibrary.idex import IdexDegasser, IdexSVM, IdexUV
from ihslibrary.usbi2c import PS200, ADS1115, AdapterBase, SIB
from ihslibrary.cc import DPP
from ihslibrary.rheolink import RheoPump, RheoValve
from ihslibrary.thirdparty import relay, mt_ag

from .system_para import SystemPara

log = logging.getLogger("instrument")


class SystemHardware(SystemPara):
    """
    class for connected hardware configuration
    include a pressure sensor, an SVM board, a SIB board,
    a 2.5ml liquid pump, a 12/13 valve, 2 degasser with control
    of 1 degasser vacuum pump
    """

    def __init__(self) -> None:
        log.info("start SystemHardware")
        super(SystemHardware, self).__init__()
        self.data_flag: list = []

    def connect_system(self) -> bool:
        """
        connect system through COM port com1
        Returns
        -------
        Boolean
            True if components connect successfully,
            False if not connect successfully
        """
        self.com_control: dict = {}
        self.i2c_com = []
        self.serial_com = []
        self.components_com = {}
        # initialize dictionary to store COM port objects
        for com in self.com_ports_list:
            if self.com_ports[com]["Is_I2C"] is True:
                com_obj = AdapterBase(
                    port=self.com_ports[com]["COM_port"]
                )
                com_obj.close()
                self.com_control[com] = com_obj
                self.i2c_com.append(com_obj)
            else:
                self.com_control[com] = self.com_ports[com]["COM_port"]
        avail_com = list(self.com_control.keys())
        self.running_valves = {}
        for i, valve in enumerate(self.valve_list):
            try:
                com_name = self.valves[valve]["COM"]
                if com_name in avail_com:
                    serial_main_1 = self.com_control[com_name]
                    i2c = self.com_ports[com_name]["Is_I2C"]
                else:
                    address = self.valves[valve]["Address"]
                    if address:
                        i2c = True
                        serial_main_1 = AdapterBase(port=com_name)
                    else:
                        i2c = False
                        serial_main_1 = com_name
                if i2c:
                    valve_obj = RheoValve(
                        serial_controller=serial_main_1,
                        device_address=self.valves[valve]["Address"],
                        is_i2c=True,
                    )
                else:
                    valve_obj = RheoValve(port=serial_main_1)
                    self.serial_com.append(valve_obj)
                valve_obj.valve_home()
                self.running_valves[self.valve_list[i]] = valve_obj
                self.components_com[valve_obj] = self.com_ports_list.index(
                    com_name
                )

            except Exception as e:
                del self.valve_list[i]
                log.error(e)

        self.running_pumps = {}
        for i, pump in enumerate(self.liquid_pump_list):
            try:
                com_name = self.liquid_pumps[pump]["COM"]
                if com_name in avail_com:
                    serial_main_1 = self.com_control[com_name]
                    i2c = self.com_ports[com_name]["Is_I2C"]
                else:
                    serial_main_1 = com_name
                    address = self.liquid_pumps[pump]["Address"]
                    if address:
                        i2c = True
                        serial_main_1 = AdapterBase(port=com_name)
                    else:
                        i2c = False
                        serial_main_1 = com_name
                if i2c:
                    pump_obj = RheoPump(
                        serial_controller=serial_main_1,
                        device_address=self.liquid_pumps[pump]["Address"],
                        is_i2c=True,
                    )
                else:
                    pump_obj = RheoPump(port=serial_main_1)
                    self.serial_com.append(pump_obj)
                self.running_pumps[self.liquid_pump_list[i]] = pump_obj
                self.components_com[pump_obj] = self.com_ports_list.index(
                    com_name
                )

            except Exception as e:
                del self.liquid_pump_list[i]
                log.error(e)

        self.running_degassers = {}

        for i, vacuum_pump in enumerate(self.degasser_list):
            try:
                com_name = self.degassers[vacuum_pump]["COM"]
                if com_name in avail_com:
                    serial_main_1 = self.com_control[com_name]
                    i2c = self.com_ports[com_name]["Is_I2C"]
                else:
                    serial_main_1 = com_name
                    address = self.degassers[vacuum_pump]["Address"]
                    if address:
                        i2c = True
                        serial_main_1 = AdapterBase(port=com_name)
                    else:
                        i2c = False
                        serial_main_1 = com_name
                if i2c:
                    degasser_obj = IdexDegasser(
                        is_i2c=True,
                        serial_controller=serial_main_1,
                        device_address=int(
                            self.degassers[vacuum_pump]["Address"]
                        ),
                    )
                else:
                    degasser_obj = IdexDegasser(
                        port=serial_main_1
                    )
                    self.serial_com.append(degasser_obj)
                degasser_obj.pump_start()
                self.running_degassers[self.degasser_list[i]] = degasser_obj
                self.components_com[degasser_obj] = self.com_ports_list.index(
                    com_name
                )
            except Exception as e:
                log.error(e)
                del self.degasser_list[i]

        self.running_ps200s = {}
        self.ps200_type = []
        self.cali_param_ps200s = []
        for i, pressure_sensor in enumerate(self.PS200_list):
            try:
                com_name = self.PS200s[pressure_sensor]["COM"]
                if com_name in avail_com:
                    serial_main_1 = self.com_control[com_name]
                    i2c = self.com_ports[com_name]["Is_I2C"]
                else:
                    serial_main_1 = AdapterBase(port=com_name)
                    i2c = True
                if i2c:
                    if self.PS200s[pressure_sensor]["Status"]:
                        pressure_obj = ADS1115(
                            serial_main=serial_main_1,
                            device_address=self.PS200s[pressure_sensor][
                                "Address"
                            ],
                        )
                        self.ps200_type.append(
                            self.PS200s[pressure_sensor]["Channel"]
                        )
                        self.cali_param_ps200s.append(
                            [
                                self.PS200s[pressure_sensor]["Slope"],
                                self.PS200s[pressure_sensor]["Intercept"],
                            ]
                        )
                        self.running_ps200s[self.PS200_list[i]] = pressure_obj
                        self.components_com[pressure_obj] = (
                            self.com_ports_list.index(com_name)
                        )
                    else:
                        pressure_obj = PS200(
                            serial_controller=serial_main_1,
                            device_address=self.PS200s[pressure_sensor][
                                "Address"
                            ],
                            pressure_unit="psi",
                        )
                        self.ps200_type.append("PS200")
                        self.running_ps200s[self.PS200_list[i]] = pressure_obj
                        self.components_com[pressure_obj] = (
                            self.com_ports_list.index(com_name)
                        )
                        self.cali_param_ps200s.append([])
                else:
                    del self.PS200_list[i]
                    log.error("PS200 I2C Address not set")
            except Exception as e:
                log.error(e)
                del self.PS200_list[i]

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
                        # device_address=self.uvs[
                        #     uv_detector
                        # ]["Address"],
                    )
                    self.running_uvs[self.uv_list[i]] = uv_obj
                    self.components_com[uv_obj] = self.com_ports_list.index(
                        com_name
                    )
                    self.uv_status.append(False)
                    uv_obj.set_led_state(0)
                else:
                    del self.uv_list[i]
                    log.error("SIB I2C Address not set")
            except Exception as e:
                del self.uv_list[i]
                log.error(e)

        self.running_suvs = {}
        self.suv_status = []
        for i, suv in enumerate(self.suv_list):
            try:
                com_name = self.suvs[suv]["COM"]
                if com_name in avail_com:
                    serial_main_1 = self.com_control[com_name]
                    i2c = self.com_ports[com_name]["Is_I2C"]
                else:
                    serial_main_1 = AdapterBase(port=com_name)
                    i2c = True

                if i2c:
                    suv_obj = IdexUV(
                        is_i2c=True,
                        serial_controller=serial_main_1,
                        device_address=self.suvs[suv]["Address"],
                    )
                else:
                    suv_obj = IdexUV(
                        is_i2c=False,
                        port=serial_main_1,
                    )
                    self.serial_com.append(suv_obj)
                self.running_suvs[self.suv_list[i]] = suv_obj
                self.components_com[suv_obj] = self.com_ports_list.index(
                    com_name
                )
                self.suv_status.append(False)
                suv_obj.set_led_state(0)
                if "Wait for Trigger 1" not in self.suvs[suv].keys():
                    self.suvs[suv]["Wait for Trigger 1"] = False
                    self.save_json()
                if self.suvs[suv]["Wait for Trigger 1"]:
                    suv_obj.trigger_set_enable(1, 1)
                else:
                    suv_obj.trigger_set_enable(1, 0)
                # log.error("IDEX UV I2C Address not set")
            except Exception as e:
                del self.suv_list[i]
                log.error(e)

        self.running_cfps = {}
        for i, cfp in enumerate(self.cfp_list):
            try:
                com_name = self.cfps[cfp]["COM"]
                if com_name in avail_com:
                    serial_main_1 = self.com_control[com_name]
                    i2c = self.com_ports[com_name]["Is_I2C"]
                else:
                    serial_main_1 = AdapterBase(port=com_name)
                    i2c = True

                if i2c:
                    cfp_obj = DPP(
                        serial_main=serial_main_1,
                        device_address=self.cfps[cfp]["Address"],
                        is_i2c=True,
                    )
                    self.running_cfps[self.cfp_list[i]] = cfp_obj
                    self.components_com[cfp_obj] = self.com_ports_list.index(
                        com_name
                    )
                else:
                    del self.cfp_list[i]
                    log.error("CC board I2C Address not set")
            except Exception as e:
                log.error(e)
                del self.cfp_list[i]

        self.running_triggers = {}
        for i, trigger in enumerate(self.trigger_list):
            try:
                com_name = self.triggers[trigger]["COM"]
                if com_name in avail_com:
                    trigger_obj = relay.RelayControlSeries(
                        port=self.com_control[com_name]
                    )
                else:
                    trigger_obj = relay.RelayControlSeries(port=com_name)
                    self.serial_com.append(trigger_obj)
                self.running_triggers[self.trigger_list[i]] = trigger_obj
                self.components_com[trigger_obj] = self.com_ports_list.index(
                    com_name
                )
            except Exception as e:
                log.error(e)
                del self.trigger_list[i]

        self.running_scales = {}
        for i, scale in enumerate(self.scale_list):
            try:
                com_name = self.scales[scale]["COM"]
                if com_name in avail_com:
                    scale_obj = mt_ag.Mt_Ag(
                        port=self.com_control[com_name]
                    )
                else:
                    scale_obj = mt_ag.Mt_Ag(port=com_name)
                    self.serial_com.append(scale_obj)
                self.running_scales[self.scale_list[i]] = scale_obj
                self.components_com[scale_obj] = self.com_ports_list.index(
                    com_name
                )
            except Exception as e:
                log.error(e)
                del self.scale_list[i]

        self.running_svms = {}
        for i, svm_board in enumerate(self.svm_list):
            try:
                com_name = self.svms[svm_board]["COM"]
                if com_name in avail_com:
                    serial_main_1 = self.com_control[com_name]
                    i2c = self.com_ports[com_name]["Is_I2C"]
                else:
                    address = self.svms[svm_board]["Address"]
                    if address:
                        i2c = True
                        serial_main_1 = AdapterBase(port=com_name)
                    else:
                        i2c = False
                        serial_main_1 = com_name

                if i2c:
                    svm_obj = IdexSVM(
                        is_i2c=True,
                        serial_controller=serial_main_1,
                        device_address=self.svms[svm_board]["Address"],
                    )
                else:
                    svm_obj = IdexSVM(port=serial_main_1)
                    self.serial_com.append(svm_obj)
                svm_obj.solenoid_open(0)
                self.svms[svm_board]["Status"] = [0 for _ in range(10)]
                self.running_svms[self.svm_list[i]] = svm_obj
                self.components_com[svm_obj] = self.com_ports_list.index(
                    com_name
                )
            except Exception as e:
                log.error(e)
                del self.svm_list[i]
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
