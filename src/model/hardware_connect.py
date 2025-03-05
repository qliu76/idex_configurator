"""Module providing system hardware configuration"""

import logging

from ihslibrary import htrs, i2cadapter, idexdegasser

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

    def connect_system(self) -> bool:
        """
        connect system through COM port com1
        Parameters
        ----------
        com1 : str
            COM port for main communication
        com2 : str
            COM port for USB trigger

        Returns
        -------
        Boolean
            True if components connect successfully,
            False if not connect successfully
        """
        self.com_control = {}
        for com in self.com_ports_list:
            if self.com_ports[com]["Is_I2C"] is True:
                com_obj = i2cadapter.I2CAdapter(
                    port=self.com_ports[com]["COM_port"]
                )
                com_obj._ser.close()
                self.com_control[com] = com_obj
            else:
                self.com_control[com] = self.com_ports[com]["COM_port"]

        erro_connect = False
        if not erro_connect:
            self.running_valves = {}
            self.running_valves_name = []
            for valve in self.valves:
                try:
                    for name in list(self.com_control.keys()):
                        if self.valves[valve]["COM"] == name:
                            serial_main_1 = self.com_control[name]
                            i2c = self.com_ports[name]["Is_I2C"]
                            if i2c:
                                valve_obj = htrs.ValveHTRS(
                                    serial_main=serial_main_1,
                                    device_address=self.valves[valve][
                                        "Address"
                                    ],
                                    is_i2c=True,
                                )
                            else:
                                valve_obj = htrs.ValveHTRS(port=serial_main_1)
                            valve_obj.valve_home()
                            self.running_valves_name.append(
                                self.valves[valve]["Name"]
                            )
                            self.running_valves[
                                self.running_valves_name[-1]
                            ] = valve_obj

                except Exception as e:
                    log.error(e)
                    erro_connect = True
                    raise SystemExit(
                        "Unable to initialize sample valve, make sure"
                        " that devices are connected and powered on"
                    )
        if not erro_connect:
            self.running_pumps = {}
            self.running_pumps_name = []
            for pump in self.liquid_pumps:
                try:
                    for name in list(self.com_control.keys()):
                        if self.liquid_pumps[pump]["COM"] == (name):
                            serial_main_1 = self.com_control[name]
                            i2c = self.com_ports[name]["Is_I2C"]
                            if i2c:
                                pump_obj = htrs.PumpHTRS(
                                    serial_main=serial_main_1,
                                    device_address=self.liquid_pumps[pump][
                                        "Address"
                                    ],
                                    is_i2c=True,
                                )
                                # print(pump["COM"])
                            else:
                                pump_obj = htrs.PumpHTRS(port=serial_main_1)
                                # print(pump["Name"])
                            self.running_pumps_name.append(
                                self.liquid_pumps[pump]["Name"]
                            )
                            self.running_pumps[self.running_pumps_name[-1]] = (
                                pump_obj
                            )

                except Exception as e:
                    log.error(e)
                    erro_connect = True
                    raise SystemExit(
                        "Unable to initialize sampling pump, make sure "
                        "that devices are connected and powered on"
                    )

        if not erro_connect:
            self.running_degassers = {}
            self.running_degassers_name = []
            for vacuum_pump in self.degassers:
                try:
                    for name in list(self.com_control.keys()):
                        if self.degassers[vacuum_pump]["COM"] == name:
                            serial_main_1 = self.com_control[name]
                            i2c = self.com_ports[name]["Is_I2C"]
                            if i2c:
                                degasser_obj = idexdegasser.IdexDegasser(
                                    is_i2c=True,
                                    serial_controller=serial_main_1,
                                    device_address=self.degassers[vacuum_pump][
                                        "Address"
                                    ],
                                )
                            else:
                                degasser_obj = idexdegasser.IdexDegasser(
                                    port=serial_main_1
                                )
                            degasser_obj.pump_start()
                            self.running_degassers_name.append(
                                self.degassers[vacuum_pump]["Name"]
                            )
                            self.running_degassers[
                                self.running_degassers_name[-1]
                            ] = degasser_obj
                except Exception as e:
                    log.error(e)
                    erro_connect = True
                    raise SystemExit(
                        "Unable to initialize vacuum pump, make sure "
                        "that devices are connected and powered on"
                    )
        if not erro_connect:
            self.running_ps200s = {}
            self.running_ps200s_name = []
            for pressure_sensor in self.PS200s:
                try:
                    for name in list(self.com_control.keys()):
                        if self.PS200s[pressure_sensor]["COM"] == name:
                            serial_main_1 = self.com_control[name]
                            i2c = self.com_ports[name]["Is_I2C"]
                            if i2c:
                                pressure_obj = i2cadapter.PS200(
                                    serial_main=serial_main_1,
                                    device_address=self.PS200s[
                                        pressure_sensor
                                    ]["Address"],
                                    pressure_unit="psi",
                                )
                                self.running_ps200s_name.append(
                                    self.PS200s[pressure_sensor]["Name"]
                                )
                                self.running_ps200s[
                                    self.running_ps200s_name[-1]
                                ] = pressure_obj
                            else:
                                raise SystemExit("PS200 I2C Address not set")
                except Exception as e:
                    log.error(e)
                    erro_connect = True
                    raise SystemExit(
                        "Unable to initialize vacuum pump, make sure "
                        "that devices are connected and powered on"
                    )
        if not erro_connect:
            self.running_uvs = {}
            self.running_uvs_name = []
            self.uv_status = []
            for uv_detector in self.uvs:
                try:
                    for name in list(self.com_control.keys()):
                        if self.uvs[uv_detector]["COM"] == name:
                            serial_main_1 = self.com_control[name]
                            i2c = self.com_ports[name]["Is_I2C"]
                            if i2c:
                                uv_obj = i2cadapter.SIB(
                                    serial_main=serial_main_1,
                                    # device_address=self.uvs[
                                    #     uv_detector
                                    # ]["Address"],
                                )
                                self.running_uvs_name.append(
                                    self.uvs[uv_detector]["Name"]
                                )
                                self.running_uvs[
                                    self.running_uvs_name[-1]
                                ] = uv_obj
                                self.uv_status.append(False)
                            else:
                                raise SystemExit("SIB I2C Address not set")
                except Exception as e:
                    log.error(e)
                    erro_connect = True
                    raise SystemExit(
                        "Unable to initialize vacuum pump, make sure "
                        "that devices are connected and powered on"
                    )
        if erro_connect:
            return False
        else:
            return True

    def disconnect_sys(self) -> None:
        """
        disconnect the hardware!
        """
        for connection in self.com_control:
            self.com_control[connection]._ser.close()
        log.info("system disconnected")


if __name__ == "__main__":
    test = SystemHardware()
    print("connect")
    test.connect_system()
    # test.degasser.change_device_address(9)
