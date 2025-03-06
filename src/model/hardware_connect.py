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
        Returns
        -------
        Boolean
            True if components connect successfully,
            False if not connect successfully
        """
        self.com_control: dict = {}
        # initialize dictionary to store COM port objects
        for com in self.com_ports_list:
            if self.com_ports[com]["Is_I2C"] is True:
                com_obj = i2cadapter.I2CAdapter(
                    port=self.com_ports[com]["COM_port"]
                )
                com_obj._ser.close()
                self.com_control[com] = com_obj
            else:
                self.com_control[com] = self.com_ports[com]["COM_port"]

        self.running_valves = {}
        for i, valve in enumerate(self.valves):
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
                        self.running_valves[
                            self.valve_list[i]
                        ] = valve_obj
                        break

            except Exception as e:
                log.error(e)
                raise SystemExit(
                    "Unable to initialize valve, make sure"
                    " that devices are connected and powered on"
                )

        self.running_pumps = {}
        for i, pump in enumerate(self.liquid_pumps):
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
                        else:
                            pump_obj = htrs.PumpHTRS(port=serial_main_1)
                        self.running_pumps[self.liquid_pump_list[i]] = (
                            pump_obj
                        )
                        break

            except Exception as e:
                log.error(e)
                raise SystemExit(
                    "Unable to initialize sampling pump, make sure "
                    "that devices are connected and powered on"
                )

        self.running_degassers = {}
        for i, vacuum_pump in enumerate(self.degassers):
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
                        self.running_degassers[
                            self.degasser_list[i]
                        ] = degasser_obj
                        break
            except Exception as e:
                log.error(e)
                raise SystemExit(
                    "Unable to initialize vacuum pump, make sure "
                    "that devices are connected and powered on"
                )

        self.running_ps200s = {}
        for i, pressure_sensor in enumerate(self.PS200s):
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
                            self.running_ps200s[
                                self.PS200_list[i]
                            ] = pressure_obj
                            break
                        else:
                            raise SystemExit("PS200 I2C Address not set")
            except Exception as e:
                log.error(e)
                raise SystemExit(
                    "Unable to initialize vacuum pump, make sure "
                    "that devices are connected and powered on"
                )

        self.running_uvs = {}
        self.uv_status = []
        for i, uv_detector in enumerate(self.uvs):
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
                            self.running_uvs[
                                self.uv_list[i]
                            ] = uv_obj
                            self.uv_status.append(False)
                            break
                        else:
                            raise SystemExit("SIB I2C Address not set")
            except Exception as e:
                log.error(e)
                raise SystemExit(
                    "Unable to initialize vacuum pump, make sure "
                    "that devices are connected and powered on"
                )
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
