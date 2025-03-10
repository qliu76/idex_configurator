import logging
import numpy as np

import PySide6.QtCore as qtc
from PySide6.QtWidgets import QMessageBox

from model import WorkFlow

from .update_UI import Update_UI


log = logging.getLogger(__name__)


class IdexConfigurator(Update_UI, WorkFlow):
    """
    main class include the GUI interface, and the functions to run processes.
    """

    def __init__(self) -> None:
        super(IdexConfigurator, self).__init__()

        log.info("start IdexConfigurator class")

        self.ui.connect_btn.clicked.connect(self.connect_hardware)
        self.data_send.connect(self.send_data_to_plot)
        self.msg_box.connect(self.show_msg)
        self.pump_status.connect(self.show_pump_status)
        self.cfp_status.connect(self.show_cfp_status)
        self.ui.valve_list_combo.currentTextChanged.connect(self.get_vavle_pos)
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
        self.disconncet_sig.connect(self.disconnect_system)
        self.ui.live_plot_chb.stateChanged.connect(self.open_plot_window)
        self.live_plot_window.close_plot.connect(self.check_live_plot_window)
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

    def get_vavle_pos(self) -> None:
        """
        get total positions of a valve and add the list to the combobox
        """
        valve_name = self.ui.valve_list_combo.currentText()
        pos_num = self.valves[valve_name]["Total_pos"] + 1
        pos_list = [f"{i}" for i in range(1, pos_num)]
        self.ui.cb_valve_pos.addItems(pos_list)

    def show_pump_status(self, pump_num: int, status: str) -> None:
        """
        show pump status on the pump icon in the graphic view

        Args:
            pump_num (int): pump number in self.liquid_pump_list
            status (str): status to display
        """
        self.items[self.liquid_pump_list[pump_num]].set_status(status)

    def show_cfp_status(self, cfp_num: int, status: str) -> None:
        """
        show continuous flow pump status on the pump icon in the graphic view

        Args:
            cfp_num (int): pump number in self.cfp_list
            status (str): status to display
        """
        self.items[self.cfp_list[cfp_num]].set_status(status)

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
                self.i2c_window.close()
            except Exception:
                pass
            for vac_pump in self.running_degassers.values():
                self.stop_vacuum_pump(vac_pump)
            for cfp in self.running_cfps.values():
                self.queue_function(cfp.pump_stop)
            self.threadpool.clear()
            for timer in self.timer_list:
                timer.stop()
            self.ui.live_plot_chb.setVisible(False)
            self.ui.disconnect_btn.setDisabled(True)
            self.ui.connect_btn.setDisabled(False)
            self.btn_status_connected()
            self.set_items_pic()
            self.disconnect_sys()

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
            self.i2c_window.close()
            if self.Conn_Flag:
                self.stop_run = True
                try:
                    self.live_plot_window.close()
                except Exception:
                    pass
                for vac_pump in self.running_degassers.values():
                    self.stop_vacuum_pump(vac_pump)
            for timer in self.timer_list:
                timer.stop()
            self.threadpool.clear()
            log.warning("Program closed")
            event.accept()
        else:
            event.ignore()

    def connect_hardware(self) -> None:
        """
        connect hardware
        start threading to update data, IDEX items status and
        """
        log.info("Connecting hardware")
        for i, com_name in enumerate(self.com_ports_list):
            self.com_ports[com_name]["COM_port"] = self.comboxes[
                i
            ].currentText()
        try:
            if self.connect_system():
                self.save_json()
                log.info("hardware connected")
                self.ui.statusBar.showMessage("System connected")
                self.Conn_Flag = True
                self.create_data_lists(
                    len(self.PS200_list),
                    len(self.uv_list),
                    len(self.degasser_list),
                )
                # self.initiate_live_plot()
                self.ui.connect_btn.setDisabled(True)
                self.ui.disconnect_btn.setDisabled(False)
                if len(self.signal_list) > 0:
                    self.ui.live_plot_chb.setVisible(True)

                self.ui.label_25.setText(f"{self.project_name}\\")
                self.ui.project_name_le.setText(self.project_name)
                self.btn_status_ready()
                for i, pump in enumerate(self.liquid_pump_list):
                    pos = self.get_liquid_pump_position(
                        self.running_pumps[pump]
                    )
                    self.pump_status.emit(i, f"Pump stopped at {pos}")
                for i, cfp in enumerate(self.cfp_list):
                    self.cfp_status.emit(i, "Pump stopped")
                self.get_black_uv()
                self.inter = 500
                self.timer1 = qtc.QTimer(
                    timeout=self.data_update, interval=self.inter
                )
                self.timer_list.append(self.timer1)
                self.timer1.start()
                self.valve_moved = True
                self.timer2 = qtc.QTimer(
                    timeout=self.icon_update_status, interval=1000
                )
                self.timer_list.append(self.timer2)
                self.timer2.start()

                self.plot_timer = qtc.QTimer(
                    timeout=self.start_live_plot, interval=self.inter
                )
                self.timer_list.append(self.plot_timer)
            else:
                self.msg_box.emit(
                    "Connect Failed",
                    "Please verify the COM ports and try again!",
                )
        except Exception as e:
            self.popup_info.emit("Error", e)

    def icon_update_status(self) -> None:
        """
        update status on the IDEX item icons
        """
        try:
            for i, sensor in enumerate(self.PS200_list):
                if len(self.pressure_data[i]) > 0:
                    pressure = self.pressure_data[i][-1]
                    self.items[sensor].set_status(f"{pressure} psi")
            for i, vac_pump in enumerate(self.degasser_list):
                if (
                    self.get_vacuum_pump_status(
                        self.running_degassers[vac_pump]
                    )
                    == 0
                ):
                    self.items[vac_pump].set_status("Vacuum Pump is OFF")
                else:
                    if len(self.vacuum_level_data[i]) > 0:
                        vac = self.vacuum_level_data[i][-1]
                        rpm = self.vacuum_rpm_data[i][-1]
                        self.items[vac_pump].set_status(
                            f"{vac} mmHg at {rpm} RPM"
                        )
            if self.valve_moved:
                for i, valve in enumerate(self.valve_list):
                    pos = self.get_valve_position(self.running_valves[valve])
                    target = self.valve_pos[i]
                    if pos == self.valve_pos[i]:
                        self.items[valve].set_status(f"At Position {pos}")
                    else:
                        self.move_valve(self.running_valves[valve], target)
                        pos1 = self.get_valve_position(
                            self.running_valves[valve]
                        )
                        if pos1 != target:
                            self.items[valve].set_status("Position Error")
                self.valve_moved = False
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
            "Pressure (psi)",
            "UV (mAu)",
            "Vacuum level (mmHg)",
            "Vacuum (RPM)",
        ]
        self.send_data = [[]]
        self.signal_name_list = []
        signal_data_list = [
            self.pressure_data,
            self.uv_data,
            self.vacuum_level_data,
            self.vacuum_rpm_data,
        ]
        if self.ui.live_plot_chb.isChecked():
            self.live_plot_window.show()
            self.plot_window_opened += 1
            # if self.plot_window_opened == 1:
            self.live_plot_window.item_list = ["None"]
            for i, signal in enumerate(self.signal_list):
                if len(signal) > 0:
                    self.live_plot_window.item_list.append(signal_title[i])
                    self.send_data.append(signal_data_list[i])
                    self.signal_name_list.append(self.signal_list[i])
            self.live_plot_window.update_combox()
            self.live_plot_window.ui.left_y_cb.setCurrentIndex(1)
            self.live_plot_window.ui.right_y_cb.setCurrentIndex(1)
            for chb in self.y1_chb_list:
                chb.stateChanged.connect(self.set_live_plot_config)
            for chb in self.y2_chb_list:
                chb.stateChanged.connect(self.set_live_plot_config)
            self.plot_timer.start()
        else:
            self.plot_timer.stop()
            self.live_plot_window.hide()

    def check_live_plot_window(self, closed: bool) -> None:
        """
        if closed, uncheck the checkbox

        Args:
            closed (bool): True if the window is closed
        """
        if closed:
            self.plot_timer.stop()
            self.ui.live_plot_chb.setChecked(False)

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
            self.live_plot_window.rt_plot.rt_plot_fig.y_axis.setLabel(
                self.live_plot_window.item_list[y1_cb_choice]
            )
            y1_choice[0] = y1_cb_choice
            for i, chbox in enumerate(self.y1_chb_list):
                if chbox.isChecked():
                    y1_choice[1].append(True)
                    y1_name_list.append(self.signal_list[y1_cb_choice - 1][i])
                else:
                    y1_choice[1].append(False)

        if plot_win.show_right_yaxis_chb.isChecked():
            y2_cb_choice = plot_win.right_y_cb.currentIndex()
            if y2_cb_choice > 0:
                y2_choice[0] = y2_cb_choice
                for i, chbox in enumerate(self.y2_chb_list):
                    if chbox.isChecked():
                        if len(y1_name_list) > 0:
                            y2_choice[1].append(True)
                            y2_name_list.append(
                                self.signal_list[y2_cb_choice - 1][i]
                            )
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
                    **{"font-size": "20px", "color": "black"},
                )
