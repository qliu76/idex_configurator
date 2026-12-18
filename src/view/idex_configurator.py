import csv
import logging
import math
import time
from datetime import datetime, timedelta

import numpy as np
import PySide6.QtCore as qtc
from PySide6.QtWidgets import QCheckBox, QMenu, QMessageBox

from model import WorkFlow
from shared import Worker

from .sub_ui.cfp_config import cfp_config
from .sub_ui.rheopump_cfg import rheopump_config
from .update_UI import Update_UI

log = logging.getLogger(__name__)

# ruff: noqa: BLE001, RUF015

pressure_unit_list: dict = {
    "PSI": 1.0,
    "Bar": 0.0689476,
    "mBar": 68.9476,
    "kPa": 6.89476,
}


class IdexConfigurator(Update_UI, WorkFlow):
    """
    main class include the GUI interface, and the functions to run processes.
    """

    def __init__(self) -> None:
        super().__init__()

        log.info("start IdexConfigurator class")
        self.data_list = {}
        self.logging_uv = {}
        self.is_stand_alone = {}

        self.ui.pressure_unit_cb.addItems(list(pressure_unit_list.keys()))

        self.ui.connect_btn.clicked.connect(self.connect_hardware)
        self.data_send.connect(self.send_data_to_plot)
        self.msg_box.connect(self.show_msg)
        self.pump_status.connect(self.show_pump_status)
        self.cfp_status.connect(self.show_cfp_status)
        self.ui.valve_list_combo.currentTextChanged.connect(self.get_valve_pos)
        self.sequence_generated.connect(self.get_seq_list)
        self.sequence_num.connect(self.listview_update)
        self.status_update.connect(self.status_bar_update)
        self.ui.run_method_btn.clicked.connect(self.generate_single_run)
        self.ui.run_sequce_btn.clicked.connect(self.generate_from_list_run)
        self.ui.run_btn.clicked.connect(self.generate_quick_run)
        self.ui.stop_btn.clicked.connect(self.stop_current_run)
        self.ui.stop_run_btn.clicked.connect(self.stop_current_run)
        self.run_status.connect(self.run_start_sig)
        self.data_generated.connect(self.live_plot_window.rt_plot.plot_update)
        self.step_start.connect(self.live_plot_window.rt_plot.draw_vline)
        self.delete_vline.connect(self.live_plot_window.rt_plot.delete_vlines)
        self.disconnect_sig.connect(self.disconnect_system)
        self.ui.live_plot_chb.stateChanged.connect(self.open_plot_window)
        self.ui.history_plot_chb.stateChanged.connect(self.open_history_window)
        self.live_plot_window.close_plot.connect(self.check_live_plot_window)
        self.history_plot_window.close_plot.connect(
            self.check_history_plot_window
        )
        self.ui.disconnect_btn.clicked.connect(
            lambda: self.disconnect_system(True)
        )
        self.live_plot_window.ui.left_y_cb.currentTextChanged.connect(
            self.set_live_plot_config
        )
        self.live_plot_window.ui.right_y_cb.currentTextChanged.connect(
            self.set_live_plot_config
        )
        self.live_plot_window.ui.show_right_yaxis_chb.stateChanged.connect(
            self.set_live_plot_config
        )
        self.inter_change.connect(self.change_timer1_interval)
        self.log_name.connect(self.show_filename)
        self.start_log_timer.connect(self.start_system_log)

        self.timer1_sig.connect(self.start_timer)
        self.timer2_sig.connect(self.start_timer)
        self.plot_timer_sig.connect(self.start_timer)
        self.log_timer_sig.connect(self.start_timer)
        self.start_fast_log_sig.connect(self.start_timer)
        self.uv_status_timer_sig.connect(self.start_timer)

        self.live_plot_window.ui.left_y_cb.currentIndexChanged.connect(
            self.set_y1_list
        )
        self.live_plot_window.ui.right_y_cb.currentIndexChanged.connect(
            self.set_y2_list
        )
        self.ui.log_system_data_btn.clicked.connect(self.start_log_system_data)
        self.start_system_logging.connect(self.log_system_data)
        self.ui.zero_uv_btn.clicked.connect(
            lambda: self.balance_uv(self.ui.uv_cb_2.currentText())
        )
        self.ui.zero_pressure_btn.clicked.connect(self.set_zero_pressure)
        self.update_pv.connect(self.update_svm_status)
        self.uvs_window.ui.uv_list_cb.currentIndexChanged.connect(
            self.choose_uvs_led
        )
        self.uvs_window.ui.led_off_btn.clicked.connect(self.turn_off_uvs_led)
        self.uvs_window.ui.led_on_btn.clicked.connect(self.turn_on_uvs_led)
        self.uvs_window.ui.set_current_btn.clicked.connect(self.set_uvs_uv)
        self.uv_status_change.connect(self.choose_uvs_led)
        self.ui.setup_uv_btn.clicked.connect(self.open_uv_setup_window)

        self.ui.pressure_unit_cb.currentIndexChanged.connect(
            self.change_p_unit
        )

        self.timer1 = qtc.QTimer(timeout=self.data_update, interval=self.inter)
        self.running_timer_list.append(0)

        self.timer2 = qtc.QTimer(
            timeout=self.icon_update_status, interval=1000
        )
        self.running_timer_list.append(1)

        self.plot_timer = qtc.QTimer(
            timeout=self.start_live_plot, interval=self.inter
        )

        self.log_timer = qtc.QTimer(timeout=self.system_log, interval=1000)

        self.uv_log_timer = qtc.QTimer(timeout=self.start_uv_log, interval=1)

        self.uv_status_timer = qtc.QTimer(
            timeout=self.update_uvs_status, interval=1000
        )
        self.timer_sig_list = [
            self.timer1_sig,
            self.timer2_sig,
            self.plot_timer_sig,
            self.log_timer_sig,
            self.start_fast_log_sig,
            self.uv_status_timer_sig,
        ]

    def get_valve_pos(self) -> None:
        """
        get total positions of a valve and add the list to the combobox
        """
        try:
            if self.ui.valve_list_combo.count() == 0:
                return
            valve_name = self.ui.valve_list_combo.currentText()
            if not valve_name.endswith("OFF"):
                pos_num = self.valves[valve_name]["Total_pos"] + 1
                pos_list = [f"{i}" for i in range(1, pos_num)]
                self.ui.cb_valve_pos.clear()
                self.ui.cb_valve_pos.addItems(pos_list)
            else:
                self.ui.cb_valve_pos.clear()
                self.ui.cb_valve_pos.addItem("")
        except Exception as e:
            log.error(e)

    def show_pump_status(self, pump_num: int, status: str) -> None:
        """
        show pump status on the pump icon in the graphic view

        Args:
            pump_num (int): pump number in self.liquid_pump_list
            status (str): status to display
        """
        pump_name = self.liquid_pump_list[pump_num].split("-")[0]
        self.items[pump_name].set_status(status)

    def show_cfp_status(self, cfp_num: int, status: str) -> None:
        """
        show continuous flow pump status on the pump icon in the graphic view

        Args:
            cfp_num (int): pump number in self.cfp_list
            status (str): status to display
        """
        cfp_name = self.cfp_list[cfp_num].split("-")[0]
        self.items[cfp_name].set_status(status)

    def disconnect_system(self, discon: bool) -> None:
        """
        to disconnect system when needed

        Args:
            discon (bool): whether to disconnect the hardware
        """
        if discon:
            self.Conn_Flag = False
            self.stop_run = True
            try:
                self.live_plot_window.close()
                if hasattr(IdexConfigurator, "i2c_window"):
                    self.i2c_window.close()
                self.uvs_window.close()
                if hasattr(IdexConfigurator, "cfp_window"):
                    self.cfp_window.close()
            except Exception as e:
                log.error(e)
            # for vac_pump in self.running_degassers.values():
            #     self.stop_vacuum_pump(vac_pump)
            for cfp in self.running_cfps.values():
                com_port_num = self.components_com[cfp]
                self.queue_function(com_port_num, cfp.pump_stop)
            for svm_boards in self.running_svms.values():
                com_port_num = self.components_com[svm_boards]
                self.queue_function(com_port_num, svm_boards.solenoid_open, 0)
            for uv in self.running_uvs.values():
                com_port_num = self.components_com[uv]
                self.queue_function(com_port_num, uv.set_led_state, 0)
            for suv in self.running_suvs.values():
                com_port_num = self.components_com[suv]
                self.queue_function(com_port_num, suv.set_led_state, 0)
            self.threadpool.clear()
            for num in self.running_timer_list:
                self.timer_sig_list[num].emit(num, False)
            self.ui.live_plot_chb.setVisible(False)
            self.ui.disconnect_btn.setDisabled(True)
            self.ui.connect_btn.setDisabled(False)
            self.btn_status_connected()
            self.set_items_pic()
            self.disconnect_sys()
            self.ui.method_step_Lw.clear()
            self.ui.log_system_data_btn.setEnabled(False)
            self.ui.statusBar.showMessage("System disconnected")

    def closeEvent(self, event) -> None:
        """
        Event when the UI is closing
        """
        num = self.threadpool.activeThreadCount()
        if num == 0:
            close = QMessageBox.question(
                self,
                "QUIT",
                "Are you sure that you want to quit?",
                QMessageBox.Yes | QMessageBox.No,
            )
        else:
            close = QMessageBox.question(
                self,
                "QUIT",
                (
                    f"Still {num} threads are running! "
                    + "Are you sure that you want to quit?"
                ),
                QMessageBox.Yes | QMessageBox.No,
            )

        if close == QMessageBox.Yes:
            try:
                if hasattr(IdexConfigurator, "i2c_window"):
                    self.i2c_window.close()
                self.history_plot_window.close()
            except Exception as e:
                log.error(e)
            if self.Conn_Flag:
                try:
                    self.live_plot_window.close()
                    self.uvs_window.close()
                    if hasattr(IdexConfigurator, "cfp_window"):
                        self.cfp_window.close()
                except Exception as e:
                    log.error(e)
                self.disconnect_system(True)
                self.stop_run = True
                # for vac_pump in self.running_degassers.values():
                #     self.stop_vacuum_pump(vac_pump)
            for num in self.running_timer_list:
                self.timer_sig_list[num].emit(num, False)
            self.threadpool.clear()
            log.warning("Program closed")
            event.accept()
        else:
            event.ignore()

    def valve_initial_position(self) -> None:
        """
        move valve to the initial position when connect hardware
        """
        time.sleep(1)
        for i, valve in enumerate(self.valve_list):
            valve_name = valve.split("-")[0]
            pos = self.get_valve_position(self.running_valves[valve])
            if pos:
                if pos >= 0:
                    self.items[valve_name].set_status(f"At Position {pos}")
                else:
                    self.items[valve_name].set_status("Valve disconnected")

    def connect_hardware(self) -> None:
        """
        connect hardware
        start threading to update data, IDEX items status and
        """
        log.info("Connecting hardware")
        for i, com_name in enumerate(self.com_ports_list):
            if i > 2:
                break
            self.com_ports[com_name]["COM_port"] = self.comboxes[
                i
            ].currentText()
        try:
            if self.connect_system():
                self.set_items_pic()
                self.save_json()
                self.initilize_method_dev()
                log.info("hardware connected")
                self.ui.statusBar.showMessage("System connected")
                self.Conn_Flag = True
                self.create_data_lists(
                    len(self.PS200_list),
                    len(self.uv_list),
                    len(self.degasser_list),
                    len(self.suv_list),
                    len(self.scale_list),
                    len(self.ai_list),
                )

                self.ui.connect_btn.setDisabled(True)
                self.ui.disconnect_btn.setDisabled(False)
                signal_list = []
                for signal in self.signal_list:
                    signal_list.extend(signal)
                if len(signal_list) > 0:
                    self.ui.live_plot_chb.setVisible(True)
                    self.status1.show()
                    self.vline1.show()
                else:
                    self.ui.live_plot_chb.setVisible(False)
                self.btn_status_ready()
                self.ui.log_system_data_btn.setEnabled(True)
                if len(self.uv_list + self.suv_list + self.ai_list) != 0:
                    self.status2.show()
                    self.vline2.show()
                    self.ui.zero_uv_btn.setVisible(True)
                    self.ui.zero_uv_btn.setDisabled(False)
                    self.ui.setup_uv_btn.setVisible(True)
                    self.ui.setup_uv_btn.setDisabled(False)
                if len(self.PS200_list) != 0:
                    self.ui.zero_pressure_btn.setVisible(True)
                    self.ui.zero_pressure_btn.setDisabled(False)
                    self.ui.pressure_unit_fr.setVisible(True)

                self.valve_initial_position()
                for i, pump in enumerate(self.liquid_pump_list):
                    pump_step = int(self.liquid_pumps[pump]["Steps"][1:])
                    direction = self.liquid_pumps[pump]["Steps"][0]
                    pump_volume = self.liquid_pumps[pump]["Volume"]
                    status = self.queue_function(
                        self.components_com[self.running_pumps[pump]],
                        self.running_pumps[pump].get_pump_status,
                        False,
                    )[2]
                    if status == 0:
                        if direction == "+":
                            at_volume = 0
                        else:
                            at_volume = pump_volume
                        self.pump_status.emit(
                            i, f"At Home: 0\nVolume: {at_volume} uL"
                        )
                        continue
                    pos = self.get_liquid_pump_position(
                        self.running_pumps[pump]
                    )
                    if pos:
                        if pos >= 0:
                            if direction == "+":
                                pos_volume = round(
                                    pos / pump_step * pump_volume, 1
                                )
                            else:
                                pos_volume = round(
                                    (pump_step - pos)
                                    / pump_step
                                    * pump_volume,
                                    1,
                                )
                            self.pump_status.emit(
                                i,
                                f"At {pos}\nvolume: {pos_volume} uL",
                            )
                        else:
                            self.pump_status.emit(i, "Need Home Pump")
                    else:
                        if self.check_liquid_pump_home_state(
                            self.running_pumps[pump]
                        ):
                            pos = 0
                            if direction == "+":
                                pos_volume = round(
                                    pos / pump_step * pump_volume, 1
                                )
                            else:
                                pos_volume = round(
                                    (pump_step - pos)
                                    / pump_step
                                    * pump_volume,
                                    1,
                                )
                            self.pump_status.emit(
                                i,
                                f"At {pos}\nvolume: {pos_volume} uL",
                            )
                        else:
                            self.pump_status.emit(
                                i, "ERROR!\nCannot get position"
                            )
                for i, cfp in enumerate(self.cfp_list):
                    self.cfp_status.emit(i, "Pump stopped")
                for trigger in self.trigger_list:
                    self.items[trigger].set_status("Connected")
                self.update_svm_status()
                self.get_black_uv()
                self.get_black_suv()
                self.update_led_set_window()
                self.update_method()

                self.timer1_sig.emit(0, True)

                self.timer2_sig.emit(1, True)
            else:
                self.msg_box.emit(
                    "Connect Failed",
                    "Please verify the COM ports and try again!",
                )
        except Exception as e:
            self.popup_info.emit("Error", e)

    def open_uv_setup_window(self) -> None:
        """
        open the setup UV window
        """
        self.uv_status_timer_sig.emit(5, True)
        self.running_timer_list.append(5)
        self.uvs_window.show()
        self.uvs_window.activateWindow()
        self.uvs_window.raise_()
        self.choose_uvs_led()

    def update_led_set_window(self) -> None:
        """
        update LED setting window
        """
        try:
            self.uvs_window.uv_name_list = self.uv_list + self.suv_list
            self.uvs_window.ui.uv_list_cb.clear()
            self.uvs_window.ui.uv_list_cb.addItems(
                self.uvs_window.uv_name_list
            )
            if len(self.uvs_window.uv_name_list) > 0:
                self.uvs_window.ui.uv_list_cb.setCurrentIndex(0)
        except Exception as e:
            log.error(e)

    def icon_update_status(self) -> None:
        """
        update status on the IDEX item icons
        """
        try:
            if not self.Conn_Flag:
                return
            for i, sensor in enumerate(self.PS200_list):
                if len(self.pressure_data[i]) > 0:
                    pressure = self.pressure_data[i][-1]
                    sensor_name = sensor.split("-")[0]
                    self.items[sensor_name].set_status(
                        f"{pressure} {self.p_unit}"
                    )
            for i, analog_input in enumerate(self.ai_list):
                if len(self.analog_data[i]) > 0:
                    unit = self.ais[analog_input]["Status"]
                    analog = self.analog_data[i][-1]
                    analog_name = analog_input.split("-")[0]
                    self.items[analog_name].set_status(f"{analog} {unit}")
            for i, vac_pump in enumerate(self.degasser_list):
                vac_pump_name = vac_pump.split("-")[0]
                status = self.get_vacuum_pump_status(
                    self.running_degassers[vac_pump]
                )
                if status == 0:
                    self.items[vac_pump_name].set_status("Vacuum Pump\nis OFF")
                elif status is None:
                    self.items[vac_pump_name].set_status(
                        "Vacuum Pump\nis disconnected"
                    )
                else:
                    if len(self.vacuum_level_data[i]) > 0:
                        vac = self.vacuum_level_data[i][-1]
                        rpm = self.vacuum_rpm_data[i][-1]
                        self.items[vac_pump_name].set_status(
                            f"{vac} mmHg\nat {rpm} RPM"
                        )
            if self.valve_moved:
                for i, valve in enumerate(self.valve_list):
                    valve_name = valve.split("-")[0]
                    if (
                        self.wait_for_valve_move(self.running_valves[valve])
                        == 0
                    ):
                        self.items[valve_name].set_status("Valve disconnected")
                        break
                    pos = self.get_valve_position(self.running_valves[valve])

                    target = self.valve_pos[i]
                    if pos == self.valve_pos[i]:
                        self.items[valve_name].set_status(f"At Position {pos}")
                    elif np.isnan(pos):
                        self.items[valve_name].set_status("Valve disconnected")
                    else:
                        self.move_valve(
                            self.running_valves[valve], target, "default"
                        )
                        time.sleep(0.5)
                        pos1 = self.get_valve_position(
                            self.running_valves[valve]
                        )
                        if pos1 != target:
                            self.items[valve_name].set_status("Position Error")
                            self.stop_run = True
                            home_valve_q = QMessageBox.question(
                                self,
                                "Valve Movement Error. Run stopped!",
                                "Home the sampling valve?",
                                QMessageBox.Yes | QMessageBox.No,
                            )
                            if home_valve_q == QMessageBox.Yes:
                                log.info(f"Home {valve}")
                                result = self.home_valve(
                                    self.running_valves[valve]
                                )
                                if result == 1:
                                    self.log_and_show(f"{valve} homed.")
                                else:
                                    self.log_and_show(
                                        f"{valve} homing failed. "
                                        "Please power cycle the device."
                                    )
                self.valve_moved = False
            if self.pump_moving:
                all_stopping = len(self.liquid_pump_list)
                for i, pump in enumerate(self.liquid_pump_list):
                    pump_step = int(self.liquid_pumps[pump]["Steps"][1:])
                    direction = self.liquid_pumps[pump]["Steps"][0]
                    pump_volume = self.liquid_pumps[pump]["Volume"]
                    status = self.queue_function(
                        self.components_com[self.running_pumps[pump]],
                        self.running_pumps[pump].get_pump_status,
                        False,
                    )
                    if len(status) == 1:
                        self.pump_status.emit(
                            i,
                            "Pump Error",
                        )
                        continue
                    if status[2] == 0:
                        if direction == "+":
                            at_volume = 0
                        else:
                            at_volume = pump_volume
                        self.pump_status.emit(
                            i,
                            f"At Home: 0\nVolume: {at_volume} uL",
                        )
                        continue
                    if status[0] == 0:
                        all_stopping -= 1
                        running_mode = "Stopped"
                    elif status[0] == 1:
                        running_mode = "Dispensing"
                    elif status[0] == 2:
                        running_mode = "Aspirating"
                    pos = self.get_liquid_pump_position(
                        self.running_pumps[pump]
                    )
                    if pos:
                        if pos >= 0:
                            if direction == "+":
                                pos_volume = round(
                                    pos / pump_step * pump_volume, 1
                                )
                            else:
                                pos_volume = round(
                                    (pump_step - pos)
                                    / pump_step
                                    * pump_volume,
                                    1,
                                )
                            self.pump_status.emit(
                                i,
                                running_mode
                                + f": At {pos}\nvolume: {pos_volume} uL",
                            )
                        else:
                            self.pump_status.emit(i, "Position Error")
                    else:
                        if self.check_liquid_pump_home_state(
                            self.running_pumps[pump]
                        ):
                            pos = 0
                            if direction == "+":
                                pos_volume = round(
                                    pos / pump_step * pump_volume, 1
                                )
                            else:
                                pos_volume = round(
                                    (pump_step - pos)
                                    / pump_step
                                    * pump_volume,
                                    1,
                                )
                            self.pump_status.emit(
                                i,
                                f"At {pos}\nvolume: {pos_volume} uL",
                            )
                        else:
                            self.pump_status.emit(i, "ERROR")
                            log.error("Error to get pump position!")
                if all_stopping == 0:
                    self.pump_moving = False

            for i, uv in enumerate(self.uv_list):
                status = self.queue_function(
                    self.components_com[self.running_uvs[uv]],
                    self.running_uvs[uv].get_high_res_adc,
                )
                uv_name = uv.split("-")[0]
                if status == -1:
                    self.items[uv_name].set_status("UV is disconnected")
                elif not self.uv_status[i]:
                    self.items[uv_name].set_status("UV is OFF")
                else:
                    self.items[uv_name].set_status(f"{status} counts")
            for i, suv in enumerate(self.suv_list):
                status = self.queue_function(
                    self.components_com[self.running_suvs[suv]],
                    self.running_suvs[suv].uv_get,
                    False,
                )[1]
                suv_name = suv.split("-")[0]
                if status == -1:
                    self.items[suv_name].set_status("UV is disconnected")
                elif not self.suv_status[i]:
                    self.items[suv_name].set_status("UV is OFF")
                else:
                    self.items[suv_name].set_status(f"{status} counts")
                if self.suv_fast_log[suv]:
                    group_data = self.running_suvs[suv].uv_ring_buffer_get(
                        20, False
                    )
                    for data in group_data:
                        self.data_list[suv_name][0].append(
                            self.data_list[suv_name][0][0]
                            + timedelta(milliseconds=data[2] * 10)
                        )
                        self.data_list[suv_name][1].append(data[1])
            for i, scale in enumerate(self.scale_list):
                if len(self.scale_data[i]) > 0:
                    weight = self.scale_data[i][-1]
                    scale_name = scale.split("-")[0]
                    self.items[scale_name].set_status(f"{weight} gram")
            if self.disable_zero_uv_button:
                self.ui.zero_uv_btn.setDisabled(True)
            else:
                self.ui.zero_uv_btn.setDisabled(False)
            if not self.uvs_window.isVisible():
                self.uv_status_timer.stop()
                self.uv_status_timer_sig.emit(5, False)
                if 5 in self.running_timer_list:
                    self.running_timer_list.remove(5)
            if not self.live_plot_window.isVisible():
                self.plot_timer_sig.emit(2, False)
                if 2 in self.running_timer_list:
                    self.running_timer_list.remove(2)
        except Exception as e:
            log.error(e)

    def initiate_live_plot(self) -> None:
        """
        initiate live plot, setting ps200 and uv plot
        """
        self.live_plot_window.rt_plot.rt_plot_fig.y1_list = self.y1_name_list
        self.live_plot_window.rt_plot.rt_plot_fig.y2_list = self.y2_name_list
        self.live_plot_window.rt_plot.rt_plot_fig.canvas.clear()
        self.live_plot_window.rt_plot.rt_plot_fig.initialization()

    def open_plot_window(self) -> None:
        """
        open live plot window
        """
        signal_title = [
            f"Pressure ({self.p_unit})",
            "UV (mAu)",
            "Vacuum level (mmHg)",
            "Vacuum (RPM)",
            "SUV (mAu)",
            "Weight (gram)",
            "Analog (unit)",
        ]
        self.send_data = [[]]
        self.signal_name_list = []
        signal_data_list = [
            self.pressure_data,
            self.uv_data,
            self.vacuum_level_data,
            self.vacuum_rpm_data,
            self.suv_data,
            self.scale_data,
            self.analog_data,
        ]
        if self.ui.live_plot_chb.isChecked():
            self.live_plot_window.show()
            self.live_plot_window.activateWindow()
            self.live_plot_window.raise_()
            self.live_plot_window.item_list = ["None"]
            for i, signal in enumerate(self.signal_list):
                if len(signal) > 0:
                    self.live_plot_window.item_list.append(signal_title[i])
                    self.send_data.append(signal_data_list[i])
                    self.signal_name_list.append(self.signal_list[i])
            self.live_plot_window.update_combox()
            self.live_plot_window.ui.left_y_cb.setCurrentIndex(1)
            self.live_plot_window.ui.right_y_cb.setCurrentIndex(1)
            self.plot_timer_sig.emit(2, True)
            self.running_timer_list.append(2)
        else:
            self.plot_timer_sig.emit(2, False)
            if 2 in self.running_timer_list:
                self.running_timer_list.remove(2)
            self.live_plot_window.hide()

    def open_history_window(self) -> None:
        """
        open history data plot window
        """
        if self.ui.history_plot_chb.isChecked():
            self.history_plot_window.show()
            self.history_plot_window.activateWindow()
            self.history_plot_window.raise_()
            self.history_plot_window.folder_path = self.RESULTS_PATH
            head_tail = (
                (self.history_plot_window.folder_path)
                .replace("\\", "/")
                .split("/")[-3:]
            )
            dir = "\\".join(head_tail)
            self.history_plot_window.ui.folder_name.setText(f"{dir}\\")
            self.history_plot_window.show_folder()

        else:
            self.history_plot_window.hide()

    def check_live_plot_window(self, closed: bool) -> None:
        """
        if closed, uncheck the checkbox

        Args:
            closed (bool): True if the window is closed
        """
        if closed:
            self.plot_timer_sig.emit(2, False)
            if 2 in self.running_timer_list:
                self.running_timer_list.remove(2)
            self.ui.live_plot_chb.setChecked(False)

    def check_history_plot_window(self, closed: bool) -> None:
        """
        if closed, uncheck the checkbox

        Args:
            closed (bool): True if the window is closed
        """
        if closed:
            self.ui.history_plot_chb.setChecked(False)

    def start_live_plot(self) -> None:
        """
        start plot time and send data to plot
        """
        self.y1_data_list = []
        self.y2_data_list = []
        data_list = self.send_data[self.y1_choice[0]]
        for i, data in enumerate(data_list):
            if self.y1_choice[1][i]:
                self.y1_data_list.append(data)
        data_list = self.send_data[self.y2_choice[0]]
        for i, data in enumerate(data_list):
            if self.y2_choice[1][i]:
                self.y2_data_list.append(data)

        self.data_generated.emit(
            np.array(self.time_save),
            np.array(self.y1_data_list),
            np.array(self.y2_data_list),
        )

    def set_live_plot_config(self) -> None:
        """
        set live plot config
        """
        y1_name_list = []
        y2_name_list = []
        y1_choice: list = [0, []]
        y2_choice: list = [0, []]
        plot_win = self.live_plot_window.ui

        y1_cb_choice = plot_win.left_y_cb.currentIndex()
        if y1_cb_choice > 0:
            title = self.live_plot_window.item_list[y1_cb_choice]
            self.live_plot_window.rt_plot.rt_plot_fig.y_axis.setLabel(title)
            y1_choice[0] = y1_cb_choice
            title1_set = set()
            for i, chbox in enumerate(self.y1_chb_list):
                if chbox.isChecked():
                    y1_choice[1].append(True)
                    y1_name_list.append(
                        self.signal_name_list[y1_cb_choice - 1][i]
                    )
                    if title == "Analog (unit)":
                        title1_set.add(self.analog_unit[i])
                else:
                    y1_choice[1].append(False)
            if len(title1_set) == 1:
                self.live_plot_window.rt_plot.rt_plot_fig.y_axis.setLabel(
                    list(title1_set)[0]
                )

        if plot_win.show_right_yaxis_chb.isChecked():
            y2_cb_choice = plot_win.right_y_cb.currentIndex()
            if y2_cb_choice > 0:
                title2 = self.live_plot_window.item_list[y2_cb_choice]
                y2_choice[0] = y2_cb_choice
                title2_set = set()
                for i, chbox in enumerate(self.y2_chb_list):
                    if chbox.isChecked():
                        if len(y1_name_list) > 0:
                            y2_choice[1].append(True)
                            y2_name_list.append(
                                self.signal_name_list[y2_cb_choice - 1][i]
                            )
                            if title2 == "Analog (unit)":
                                title2_set.add(self.analog_unit[i])
                        else:
                            QMessageBox.information(
                                self.live_plot_window,
                                "No data for Left Y-axis",
                                "Choose data for Left Y-axis",
                            )
                            plot_win.right_y_cb.setCurrentIndex(0)
                            return
                    else:
                        y2_choice[1].append(False)

        self.y1_name_list = y1_name_list
        self.y2_name_list = y2_name_list
        self.y1_choice: list = y1_choice
        self.y2_choice: list = y2_choice

        self.initiate_live_plot()
        if self.live_plot_window.ui.show_right_yaxis_chb.isChecked():
            y2_cb_choice = self.live_plot_window.ui.right_y_cb.currentIndex()
            if y2_cb_choice > 0:
                self.live_plot_window.rt_plot.rt_plot_fig.ax2.setLabel(
                    self.live_plot_window.item_list[y2_cb_choice],
                    **{"font-size": "20px", "color": "red"},
                )
            if len(title2_set) == 1:
                self.live_plot_window.rt_plot.rt_plot_fig.ax2.setLabel(
                    list(title2_set)[0],
                    **{"font-size": "20px", "color": "red"},
                )

    def uv_high_logging(self, uv_name: str, sig: str) -> None:
        """
        start/stop uv high speed logging (every 0.1 second)

        Args:
            sig (str): start or stop
        """
        if uv_name in self.PS200_list:
            uv_detector = self.running_ps200s[uv_name]
            uv_index = self.PS200_list.index(uv_name)
            if self.ps200_type[uv_index] == "PS200":
                uv_type = [0]
        elif uv_name in self.ai_list:
            uv_detector = self.running_ais[uv_name]
            uv_index = self.ai_list.index(uv_name)
            uv_type = [1]
        elif uv_name in self.running_uvs:
            uv_detector = self.running_uvs[uv_name]
            uv_index = self.uv_list.index(uv_name)
            self.is_stand_alone[uv_name] = False
            uv_type = [2]
        else:
            uv_detector = self.running_suvs[uv_name]
            uv_index = self.suv_list.index(uv_name)
            self.is_stand_alone[uv_name] = True
            uv_type = [3]
        if sig == "Start":
            if uv_name in self.logging_uv:
                QMessageBox.information(
                    self,
                    "Already logging",
                    f"{uv_name} is already logging!",
                )
                return
            log.info(f"start {uv_name} high frequency logging")
            self.data_list[uv_name] = [[], []]
            self.logging_uv[uv_name] = uv_detector
            if uv_type[0] == 3:
                self.wait_for_led_on(uv_name)
                if not self.suv_status[uv_index]:
                    self.set_uv_state(uv_name, 1)
                self.suv_fast_log[uv_name] = True
                self.data_list[uv_name][0].append(datetime.now())
                uv_detector.ring_buffer_timer_set(50)
                uv_detector.ring_buffer_set_enable(1)
                uv_detector.uv_ring_buffer_enable(1)
                if len(self.logging_uv.keys()) == 1:
                    self.status2.setText("Fast logging now...")
                    self.status2.setStyleSheet("border: 0; color: red;")
                return
            if uv_type[0] == 2 and not self.uv_status[uv_index]:
                self.set_uv_state(uv_name, 1)
            if len(self.logging_uv.keys()) == 1:
                self.status2.setText("Fast logging now...")
                self.status2.setStyleSheet("border: 0; color: red;")
                self.pause_timer_during_high_speed(True)
                time.sleep(1)
                self.start_uv_log()
                self.start_fast_log_sig.emit(4, True)
        else:
            log.info(f"stop {uv_name} high frequency logging")
            if not self.stop_run:
                if uv_name in self.uv_list:
                    self.start_uv_log()
                self.start_fast_log_sig.emit(4, False)
            if uv_name in self.suv_list:
                time.sleep(1)
                uv_detector.uv_ring_buffer_enable(0)
                uv_detector.ring_buffer_set_enable(0)
                self.suv_fast_log[uv_name] = False
            if uv_name not in (self.PS200_list + self.ai_list):
                self.set_uv_state(uv_name, 0)
            if not self.stop_run:
                self.save_uv_log_data(uv_index, uv_name)
            time.sleep(0.5)
            del self.data_list[uv_name]
            del self.logging_uv[uv_name]
            if len(self.logging_uv.keys()) == 0:
                self.pause_timer_during_high_speed(False)
                self.status2.setText("No Fast Logging")
                self.status2.setStyleSheet("border: 0; color: green;")
                self.data_list.clear()

    def start_timer(self, num: int, sig: bool) -> None:
        """
        start uv log timer

        Args:
            sig (bool): signal to start/stop uv log timer
        """
        timer = [
            self.timer1,
            self.timer2,
            self.plot_timer,
            self.log_timer,
            self.uv_log_timer,
            self.uv_status_timer,
        ]
        if sig:
            timer[num].start()
        else:
            timer[num].stop()

    def start_uv_log(self) -> None:
        """
        to start UV log

        """
        if self.stop_run:
            for uv_name in self.logging_uv:
                log.error(f"Stopping {uv_name} logging")
                self.uv_high_logging(uv_name, "End")
            self.start_fast_log_sig.emit(4, False)
            return
        time_stamp = datetime.now()
        for uv_name in self.logging_uv:
            if uv_name in self.PS200_list:
                ps200_obj = self.running_ps200s[uv_name]
                ps200_com_num = self.components_com[ps200_obj]
                try:
                    pdata = self.queue_function(
                        ps200_com_num, ps200_obj.get_pressure
                    )
                    if not pdata:
                        uv_sig = 0
                    else:
                        uv_sig = pdata
                except Exception as e:
                    log.error(e)
                    uv_sig = 0
            elif uv_name in self.ai_list:
                ai_obj = self.running_ais[uv_name]
                try:
                    if self.analog_type[uv_name] == "ads1115":
                        ai_com_num = self.components_com[ai_obj]
                        uv_sig = self.queue_function(
                            ai_com_num,
                            ai_obj.get_adc,
                            int(self.ais[uv_name]["Channel"]),
                        )
                    elif self.analog_type[uv_name] == "ni":
                        uv_sig = self.get_ni_data(uv_name)
                    if not uv_sig:
                        uv_sig = 0
                except Exception as e:
                    log.error(e)
                    uv_sig = 0
            elif uv_name in self.uv_list:
                uv_sig = self.queue_function(
                    self.components_com[self.running_uvs[uv_name]],
                    self.logging_uv[uv_name].get_high_res_adc,
                )
            self.data_list[uv_name][0].append(time_stamp)
            self.data_list[uv_name][1].append(uv_sig)

    def save_uv_log_data(self, uv_index, uv_name) -> None:
        """
        save uv data
        """
        if uv_name in self.PS200_list:
            field_names = [
                "Date/Time",
                "Time [sec]",
                f"Pressure [{self.p_unit}]",
            ]
        elif uv_name in self.ai_list:
            ai_index = self.ai_list.index(uv_name)
            field_names = [
                "Date/Time",
                "Time [sec]",
                "Voltage [v]",
                self.analog_unit[ai_index],
                "Slope",
                "Intercept",
            ]
        else:
            field_names = [
                "Date/Time",
                "Time [sec]",
                "UV Absorbance [mAu]",
                "UV Raw ADC",
                "Dark ADC",
                "Zero UV ADC",
            ]
        try:
            if uv_name in self.PS200_list:
                self.filename_generate(self.file_name + "_Pressure")
            elif uv_name in self.ai_list:
                self.filename_generate(self.file_name + "_Analog")
            elif self.is_stand_alone[uv_name]:
                black_uv = self.black_suv[uv_index]
                zero_uv = self.zero_suv[uv_index]
                del self.data_list[uv_name][0][0]
                self.filename_generate(self.file_name + "_SUV")
                log.info(f"black uv is {black_uv}, zero uv is {zero_uv}")
            else:
                black_uv = self.black_uv[uv_index]
                zero_uv = self.zero_uv[uv_index]
                self.filename_generate(self.file_name + "_UV")
                log.info(f"black uv is {black_uv}, zero uv is {zero_uv}")

            with open(self.DATA_PATH, "a", newline="") as file:
                writer = csv.writer(file, delimiter=",")
                writer.writerow(field_names)
                first_time = self.data_list[uv_name][0][0]
                for index, data_time in enumerate(self.data_list[uv_name][0]):
                    time_data = round(
                        ((data_time) - first_time).total_seconds(), 4
                    )
                    if uv_name in self.PS200_list:
                        uv_data = round(self.data_list[uv_name][1][index], 4)
                        saved_data = [data_time, time_data, uv_data]
                    elif uv_name in self.ai_list:
                        uv_data = round(
                            self.data_list[uv_name][1][index]
                            * self.cali_param_ais[uv_index][0]
                            + self.cali_param_ais[uv_index][1],
                            2,
                        )
                        saved_data = [
                            data_time,
                            time_data,
                            self.data_list[uv_name][1][index],
                            uv_data,
                            self.cali_param_ais[uv_index][0],
                            self.cali_param_ais[uv_index][1],
                        ]
                    else:
                        if self.data_list[uv_name][1][index] < black_uv + 10:
                            uv_raw_data = black_uv + 10
                        else:
                            uv_raw_data = self.data_list[uv_name][1][index]
                        uv_data = round(
                            1000
                            * math.log10(
                                (zero_uv - black_uv) / (uv_raw_data - black_uv)
                            ),
                            3,
                        )
                        saved_data = [
                            data_time,
                            time_data,
                            uv_data,
                            uv_raw_data,
                            black_uv,
                            zero_uv,
                        ]
                    writer.writerow(saved_data)
        except Exception as e:
            log.error(e)
            log.error("Data not saved")

    def start_log_system_data(self) -> None:
        """
        start log system data
        """
        choice = self.ui.log_system_data_btn.text()
        if choice == "Log System Data":
            self.data_converted = False
            self.start_time2 = time.time()
            self.logging_worker = Worker(self.log_system_data, True)
            self.threadpool.start(self.logging_worker)
        else:
            self.log_system_data(False)

    def log_system_data(self, bool: bool) -> None:
        """
        log system data when the button is clicked
        """
        if not bool:
            self.ui.log_system_data_btn.setText("Log System Data")
            self.turn_logging("Stop", 1.0)
            return
        if self.system_logging:
            QMessageBox.information(
                self,
                "System Logging",
                "System is already logging",
            )
            return

        self.ui.log_system_data_btn.setText("Stop Logging")
        setup_name = self.config_file_path.replace("\\", "/").split("/")[-2]
        self.filename_generate(f"{setup_name}_System_Data")
        if self.ui.system_log_speed_le.text() == "":
            speed = 1.0
        else:
            try:
                speed = float(self.ui.system_log_speed_le.text())
            except ValueError:
                speed = 1.0
        # self.data_converted = True
        self.turn_logging("Start", speed)

    def turn_logging(self, sig: str, freq: float) -> None:
        """
        function to start/stop logging

        Parameters
        ----------
        sig : str
            "Start":start logging
            "Stop": stop logging
        freq: float
            logging frequence (sec/sample)
        """
        if sig == "Start":
            self.system_logging = True
            freq_time = int(freq * 1000)
            log.info("start logging")
            self.status1.setText("System logging now...")
            self.status1.setStyleSheet("border: 0; color: red;")
            if freq_time < self.inter:
                self.inter_change.emit(freq_time)
            # self.log_flag = True
            self.fieldname = ["Date/Time", "Time [sec]"]
            for name in self.PS200_list:
                self.fieldname.append(f"{name} [{self.p_unit}]")
            for name in self.uv_list:
                self.fieldname.append(f"{name} raw [counts]")
                self.fieldname.append(f"{name} [mAu]")
            for name in self.degasser_list:
                self.fieldname.append(f"{name} [mmHg]")
            for name in self.degasser_list:
                self.fieldname.append(f"{name} [RPM]")
            for name in self.suv_list:
                self.fieldname.append(f"{name} raw [counts]")
                self.fieldname.append(f"{name} [mAu]")
            for name in self.scale_list:
                self.fieldname.append(f"{name} [gram]")
            for name in self.ai_list:
                ai_index = self.ai_list.index(name)
                self.fieldname.append(f"{name} [{self.analog_unit[ai_index]}]")
            while not self.data_converted:
                time.sleep(0.01)
            self.data_converted = False
            self.system_log()
            self.start_log_timer.emit(freq_time)

        else:
            # self.log_flag = False
            self.system_logging = False
            self.status1.setText("System not Logging")
            self.status1.setStyleSheet("border: 0; color: green;")
            log.info("stop logging")
            self.inter_change.emit(self.inter)
            self.start_log_timer.emit(0)

    def start_system_log(self, freq: float) -> None:
        """
        to start log

        Args:
            sig (bool): to start logging
        """
        if freq > 0:
            self.log_timer.setInterval(freq)
            self.log_timer_sig.emit(3, True)
            self.running_timer_list.append(3)
        else:
            self.log_timer_sig.emit(3, False)
            if 3 in self.running_timer_list:
                self.running_timer_list.remove(3)

    def system_log(self) -> None:
        """
        system logging
        """
        to_save_data = {}
        data = [datetime.now(), self.time_save[-1]]
        for pressure in self.pressure_data:
            raw_data = pressure[-1]
            if np.isnan(raw_data):
                raw_data = ""
            data.append(raw_data)
        for uv_raw_sig in self.uv_raw_data:
            data.append(uv_raw_sig[-1])
        for uv_sig in self.uv_data:
            data.append(uv_sig[-1])
        for vac_level in self.vacuum_level_data:
            raw_data = vac_level[-1]
            if np.isnan(raw_data):
                raw_data = ""
            data.append(raw_data)
        for vac_rpm in self.vacuum_rpm_data:
            raw_data = vac_rpm[-1]
            if np.isnan(raw_data):
                raw_data = ""
            data.append(raw_data)
        for suv_raw_sig in self.suv_raw_data:
            data.append(suv_raw_sig[-1])
        for suv_sig in self.suv_data:
            data.append(suv_sig[-1])
        for weight in self.scale_data:
            data.append(weight[-1])
        for analog in self.analog_data:
            data.append(analog[-1])

        for i, save_data in enumerate(data):
            to_save_data[self.fieldname[i]] = save_data

        self.save_data(self.DATA_PATH, to_save_data, self.fieldname)

    def change_timer1_interval(self, inter_time: float) -> None:
        """
        change timer1 interval

        Args:
            inter_time (float): time
        """
        self.timer1.setInterval(inter_time)
        self.timer2.setInterval(inter_time)

    def stop_current_run(self) -> None:
        """
        turn stop_run signal to True and stop the current run
        """
        self.stop_run = True
        if self.log_timer.isActive():
            stop_logging = QMessageBox.question(
                self,
                "Still Logging",
                "Do you want to stop logging",
                QMessageBox.Yes | QMessageBox.No,
            )
            if stop_logging == QMessageBox.Yes:
                self.status1.setText("System not Logging")
                self.status1.setStyleSheet("border: 0; color: green;")
                self.log_timer_sig.emit(3, False)
                if 3 in self.running_timer_list:
                    self.running_timer_list.remove(3)

                # self.start_log_timer.emit(0)
        if self.uv_log_timer.isActive():
            self.start_fast_log_sig.emit(4, False)
            self.status2.setText("No Fast Logging")
            self.status2.setStyleSheet("border: 0; color: green;")
            self.data_list.clear()
            self.logging_uv.clear()
            self.is_stand_alone.clear()
        self.msg_box.emit("Wait", "Please wait for current step to finish!")

    def set_y1_list(self) -> None:
        """
        set y1 checkbox list in live_plot window
        """
        plot_ui = self.live_plot_window.ui
        if plot_ui.left_y_cb.currentIndex() < 1:
            plot_ui.frame_5.setVisible(False)
            self.live_plot_window.ui.show_right_yaxis_chb.setChecked(False)
        else:
            plot_ui.frame_5.setVisible(True)
            num = plot_ui.left_y_cb.currentIndex() - 1
            item_length = len(self.signal_name_list[num])
            for chk in self.y1_chb_list:
                plot_ui.verticalLayout_6.removeWidget(chk)
                chk.deleteLater()
            self.y1_chb_list.clear()
            self.y1_chb_list = [
                f"{plot_ui}.y1_chb{i}" for i in range(item_length)
            ]
            for i, item in enumerate(self.signal_name_list[num]):
                self.y1_chb_list[i] = QCheckBox(plot_ui.frame_5)
                self.y1_chb_list[i].setText(f"{item}")
                plot_ui.verticalLayout_6.addWidget(self.y1_chb_list[i])
                self.y1_chb_list[i].setChecked(True)
                self.y1_chb_list[i].stateChanged.connect(
                    self.set_live_plot_config
                )

    def set_y2_list(self) -> None:
        """
        set y2 checkbox list in live_plot window
        """
        plot_ui = self.live_plot_window.ui
        if plot_ui.right_y_cb.currentIndex() < 1:
            plot_ui.frame_7.setVisible(False)
        else:
            plot_ui.frame_7.setVisible(True)
            num = plot_ui.right_y_cb.currentIndex() - 1
            item_length = len(self.signal_name_list[num])
            for chk in self.y2_chb_list:
                plot_ui.verticalLayout_5.removeWidget(chk)
                chk.deleteLater()
            self.y2_chb_list.clear()
            self.y2_chb_list = [
                f"{plot_ui}.y2_chb{i}" for i in range(item_length)
            ]
            for i, item in enumerate(self.signal_name_list[num]):
                self.y2_chb_list[i] = QCheckBox(plot_ui.frame_7)
                self.y2_chb_list[i].setText(f"{item}")
                plot_ui.verticalLayout_5.addWidget(self.y2_chb_list[i])
                self.y2_chb_list[i].setChecked(True)
                self.y2_chb_list[i].stateChanged.connect(
                    self.set_live_plot_config
                )

    def choose_uvs_led(self) -> None:
        """
        set self.chosen_uv
        """
        if len(self.uvs_window.uv_name_list) == 0:
            return
        self.chosen_uv_name = self.uvs_window.uv_name_list[
            self.uvs_window.ui.uv_list_cb.currentIndex()
        ]

        if self.chosen_uv_name in self.uv_list:
            index = self.uv_list.index(self.chosen_uv_name)
            if self.uv_status[index]:
                self.uvs_window.ui.led_off_btn.setDisabled(False)
                self.uvs_window.ui.led_on_btn.setDisabled(True)
            else:
                self.uvs_window.ui.led_off_btn.setDisabled(True)
                self.uvs_window.ui.led_on_btn.setDisabled(False)
        else:
            index = self.suv_list.index(self.chosen_uv_name)
            if self.suv_status[index]:
                self.uvs_window.ui.led_off_btn.setDisabled(False)
                self.uvs_window.ui.led_on_btn.setDisabled(True)
            else:
                self.uvs_window.ui.led_off_btn.setDisabled(True)
                self.uvs_window.ui.led_on_btn.setDisabled(False)

    def turn_off_uvs_led(self) -> None:
        """
        turn off led
        """
        self.set_uv_state(self.chosen_uv_name, 0)
        self.uvs_window.ui.led_off_btn.setDisabled(True)
        self.uvs_window.ui.led_on_btn.setDisabled(False)

    def turn_on_uvs_led(self) -> None:
        """
        turn on Led
        """
        self.set_uv_state(self.chosen_uv_name, 1)
        self.uvs_window.ui.led_off_btn.setDisabled(False)
        self.uvs_window.ui.led_on_btn.setDisabled(True)

    def set_uvs_uv(self) -> None:
        """
        set uv current
        """
        try:
            float(self.uvs_window.ui.current_le.text())
        except ValueError:
            QMessageBox.information(
                self,
                "Float number only",
                "Please input float number",
            )
            return
        new_current = float(self.uvs_window.ui.current_le.text())
        self.turn_off_uvs_led()
        self.set_uv_current(new_current, self.chosen_uv_name)
        self.turn_on_uvs_led()

    def update_uvs_status(self) -> None:
        """
        update data list

        Args:
            data (list): _description_
        """
        if self.chosen_uv_name in self.uv_list:
            index = self.uv_list.index(self.chosen_uv_name)
            led_on_off = self.uv_status[index]
        else:
            index = self.suv_list.index(self.chosen_uv_name)
            led_on_off = self.suv_status[index]
        if not led_on_off:
            self.uvs_window.ui.current_lbl.setText("Turn on LED")
            self.uvs_window.ui.voltage_lbl.setText("Turn on LED")
            self.uvs_window.ui.adc_lbl.setText("Turn on LED")
            return
        data = self.get_uv_status(self.chosen_uv_name)
        if len(data) != 3:
            return
        self.uvs_window.ui.current_lbl.setText(str(data[0]))
        self.uvs_window.ui.voltage_lbl.setText(str(data[1]))
        self.uvs_window.ui.adc_lbl.setText(str(data[2]))

    def pause_timer_during_high_speed(self, pause: bool):
        """
        pause Qtimer during high speed logging
        """
        if pause:
            log.info("stop running timers")
            for num in self.running_timer_list:
                self.timer_sig_list[num].emit(num, False)
        else:
            log.info("restart running timers")
            for num in self.running_timer_list:
                self.timer_sig_list[num].emit(num, True)

    def change_p_unit(self) -> None:
        """
        change pressure unit
        """
        self.p_unit = self.ui.pressure_unit_cb.currentText()
        self.plot_p_conversion = (
            pressure_unit_list[self.p_unit] / self.pressure_conversion
        )
        self.pressure_conversion = pressure_unit_list[self.p_unit]
        self.conversion_change = True
        if not self.live_plot_window.isVisible():
            return
        self.live_plot_window.item_list[1] = f"Pressure ({self.p_unit})"
        self.live_plot_window.ui.left_y_cb.setItemText(
            1, f"Pressure ({self.p_unit})"
        )
        self.live_plot_window.ui.right_y_cb.setItemText(
            1, f"Pressure ({self.p_unit})"
        )
        self.set_live_plot_config()

    def show_pump_context_menu(self, pos):
        # if not self.Conn_Flag:
        #     return
        try:
            menu = QMenu()
            pos1 = self.ui.system_view.mapToScene(pos)
            number_per_row = (self.ui.system_view.width() - 10) // 220
            row = pos1.y() // 220
            column = pos1.x() // 220
            part_index = int(row * number_per_row + column)
            part_name = self.item_list[part_index]
            if part_name in self.cfp_list:
                action1 = menu.addAction("Change pumps setting")
                action1.triggered.connect(
                    lambda: self.config_cfp_pump(part_name)
                )
                menu.exec(self.ui.system_view.mapToGlobal(pos))
            elif part_name in self.liquid_pump_list:
                action1 = menu.addAction("Change pump setting")
                action1.triggered.connect(self.config_liquid_pump)
                menu.exec(self.ui.system_view.mapToGlobal(pos))
        except Exception as e:
            log.error(e)

    def config_liquid_pump(self):

        log.info("start pump config window")
        try:
            self.rheopump_window = rheopump_config()
            self.rheopump_window.setWindowFlags(
                self.rheopump_window.windowFlags()
                | qtc.Qt.WindowType.WindowStaysOnTopHint
            )
            self.rheopump_window.show()
            self.rheopump_window.activateWindow()
            self.rheopump_window.raise_()
            self.rheopump_window.ui.pump_list_cb.addItems(
                self.liquid_pump_list
            )
            self.rheopump_window.ui.pump_list_cb.currentIndexChanged.connect(
                self.get_and_show_current_settings
            )
            self.rheopump_window.ui.get_setting_btn.clicked.connect(
                self.get_and_show_current_settings
            )
            self.rheopump_window.ui.pump_list_cb.setCurrentText(
                self.liquid_pump_list[0]
            )
            self.rheopump_window.ui.set_setting_btn.clicked.connect(
                self.set_pump_setting
            )
            self.rheopump_window.show_setting(self.get_pump_setting())
        except Exception as e:
            log.error(e)

    def get_and_show_current_settings(self) -> None:

        self.rheopump_window.show_setting(self.get_pump_setting())

    def get_pump_setting(self):
        try:
            pump_current_setting = []
            pump_select = self.rheopump_window.ui.pump_list_cb.currentText()
            rheo_pump = self.running_pumps[pump_select]
            com_port_num = self.components_com[rheo_pump]
            pump_current_setting.append(
                self.queue_function(com_port_num, rheo_pump.get_pump_volume)
            )
            pump_current_setting.append(
                self.queue_function(com_port_num, rheo_pump.get_pump_stroke)
            )
            pump_current_setting += self.queue_function(
                com_port_num, rheo_pump.get_pump_setting
            )
            return pump_current_setting
        except Exception as e:
            log.error(e)

    def set_pump_setting(self):
        try:
            old_setting = self.get_pump_setting()
            new_setting = self.rheopump_window.get_new_setting()
            pump_select = self.rheopump_window.ui.pump_list_cb.currentText()
            rheo_pump = self.running_pumps[pump_select]
            com_port_num = self.components_com[rheo_pump]
            function_list = [
                rheo_pump.set_pump_volume,
                rheo_pump.set_pump_stroke,
                rheo_pump.set_sensor_position,
                rheo_pump.set_pump_current,
                rheo_pump.set_pump_step_mode,
            ]
            for i, value in enumerate(new_setting):
                if value == 0:
                    continue
                if i == 2:
                    value -= 1
                if old_setting[i] == value:
                    continue
                self.queue_function(com_port_num, function_list[i], value)
        except Exception as e:
            log.error(e)

    def config_cfp_pump(self, pump_name):
        log.info("start cfp config window")
        try:
            self.cfp_window = cfp_config(pump_name)
            self.cfp_window.show()
            self.cfp_window.activateWindow()
            # self.cfp_window.raise_()
            self.cfp_window.ui.cfp_list_cb.addItems(self.cfp_list)
            self.cfp_window.ui.cfp_list_cb.currentIndexChanged.connect(
                self.show_cfp_setting
            )
            self.cfp_window.ui.cfp_list_cb.setCurrentText(pump_name)
            self.cfp_window.ui.get_setting_btn.clicked.connect(
                self.show_cfp_setting
            )
            self.cfp_window.ui.set_setting_btn.clicked.connect(
                self.set_cfp_setting
            )
            self.show_cfp_setting()
        except Exception as e:
            log.error(e)

    def show_cfp_setting(self):
        try:
            cfp = self.cfp_window.ui.cfp_list_cb.currentText()
            cfp_pump = self.running_cfps[cfp]
            com_port_num = self.components_com[cfp_pump]
            fast_speed = self.queue_function(
                com_port_num, cfp_pump.get_pump_fast_speed
            )
            pump1_overlap = self.queue_function(
                com_port_num, cfp_pump.get_pump_overlap1
            )
            pump2_overlap = self.queue_function(
                com_port_num, cfp_pump.get_pump_overlap2
            )

            self.cfp_window.ui.fast_speed_lbl.setText(str(fast_speed))
            self.cfp_window.ui.pump1_overlap_lbl.setText(str(pump1_overlap))
            self.cfp_window.ui.pump2_overlap_lbl.setText(str(pump2_overlap))
        except Exception as e:
            log.errir(e)

    def set_cfp_setting(self):
        try:
            cfp = self.cfp_window.ui.cfp_list_cb.currentText()
            cfp_pump = self.running_cfps[cfp]
            com_port_num = self.components_com[cfp_pump]
            new_fast_speed = self.cfp_window.ui.fast_speed_le.text()
            pump_overlap1 = self.cfp_window.ui.pump1_overlap_le.text()
            pump_overlap2 = self.cfp_window.ui.pump2_overlap_le.text()
            if new_fast_speed != "":
                self.queue_function(
                    com_port_num,
                    cfp_pump.set_pump_fast_speed,
                    int(new_fast_speed),
                )
            if pump_overlap1 != "":
                self.queue_function(
                    com_port_num,
                    cfp_pump.set_pump_overlap1,
                    int(pump_overlap1),
                )
            if pump_overlap2 != "":
                self.queue_function(
                    com_port_num,
                    cfp_pump.set_pump_overlap2,
                    int(pump_overlap2),
                )
            time.sleep(1)
            self.show_cfp_setting()
        except Exception as e:
            log.error(e)
