import logging
import time

# from datetime import datetime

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
        self.ui.live_plot_chb.checkStateChanged.connect(self.open_plot_window)

    def initilize_method_dev(self) -> None:
        """
        initialize the UI for method devlopment
        """
        self.ui.pump_list_combo.addItems(self.liquid_pump_list)
        self.ui.valve_list_combo.addItems(self.valve_list)
        self.ui.vacuum_list_combo.addItems(self.degasser_list)
        self.ui.uv_cb.addItems(self.uv_list)
        self.ui.uv_action_cb.addItems(["Turn ON", "Turn OFF"])
        if len(self.liquid_pump_list) == 0:
            self.ui.frame_84.setVisible(False)
            self.ui.frame_85.setVisible(False)
        if len(self.degasser_list) == 0:
            self.ui.frame_86.setVisible(False)
        if len(self.valve_list) == 0:
            self.ui.frame_89.setVisible(False)
        if len(self.uv_list) == 0:
            self.ui.frame_90.setVisible(False)

    def get_vavle_pos(self) -> None:
        """
        get total positions of a valve and add the list to the combobox
        """
        valve_name = self.ui.valve_list_combo.currentText()
        pos_num = self.valves[valve_name]["Total_pos"] + 1
        pos_list = [f"position{i}" for i in range(1, pos_num)]
        self.ui.cb_valve_pos.addItems(pos_list)

    def show_pump_status(self, pump_num: int, status: str) -> None:
        """
        show pump status on the pump icon in the graphic view

        Args:
            pump_num (int): pump number in self.liquid_pump_list
            status (str): status to display
        """
        self.items[self.liquid_pump_list[pump_num]].set_status(status)

    def disconnect_system(self, discon: bool) -> None:
        """
        to disconnect system when needed

        Args:
            discon (bool): whether to disconnect the hardware
        """
        if discon:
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
            if self.Conn_Flag:
                self.stop_run = True
                try:
                    self.live_plot_window.close()
                    self.i2c_window.close()
                except Exception:
                    pass
                for vac_pump in self.running_degassers.values():
                    self.stop_vacuum_pump(vac_pump)
            time.sleep(1)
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
                    len(self.uv_list))
                self.initilize_method_dev()
                self.initiate_live_plot()
                self.ui.connect_btn.setDisabled(True)
                self.ui.disconnect_btn.setDisabled(False)
                if len(self.PS200_list) + len(self.uv_list) == 0:
                    self.ui.live_plot_chb.setVisible(False)

                self.ui.label_25.setText(f"{self.project_name}\\")
                self.ui.project_name_le.setText(self.project_name)
                self.btn_status_ready()
                for i, pump in enumerate(self.liquid_pump_list):
                    pos = self.get_liquid_pump_position(
                        self.running_pumps[pump]
                    )
                    if not pos:
                        self.home_liquid_pump(i, self.running_pumps[pump])
                    pos = self.get_liquid_pump_position(
                        self.running_pumps[pump]
                    )
                    self.pump_status.emit(i, f"Pump stopped at {pos}")

                self.inter = 500
                self.timer1 = qtc.QTimer(
                    timeout=self.data_update, interval=self.inter
                )
                self.timer1.start()
                self.valve_moved = True

                self.timer2 = qtc.QTimer(
                    timeout=self.icon_update_status, interval=1000
                )
                self.timer2.start()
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
        for i, sensor in enumerate(self.PS200_list):
            pressure = self.pressure_data[i][-1]
            self.items[sensor].set_status(f"{pressure} psi")
        for i, vac_pump in enumerate(self.degasser_list):
            if (
                self.get_vacuum_pump_status(self.running_degassers[vac_pump])
                == 0
            ):
                self.items[vac_pump].set_status("Pump is OFF")
            else:
                vac = self.get_vacuum_level(self.running_degassers[vac_pump])
                rpm = self.get_vacuum_rpm(self.running_degassers[vac_pump])
                self.items[vac_pump].set_status(f"{vac} mmHg at {rpm} RPM")
        if self.valve_moved:
            for i, valve in enumerate(self.valve_list):
                pos = self.get_valve_position(self.running_valves[valve])
                self.items[valve].set_status(f"At Position {pos}")
            self.valve_moved = False

    def initiate_live_plot(self) -> None:
        """
        initiate live plot, setting ps200 and uv plot
        """
        if len(self.PS200_list) + len(self.uv_list) != 0:
            self.live_plot_window.rt_plot.rt_plot_fig.p_list = self.PS200_list
            self.live_plot_window.rt_plot.rt_plot_fig.uv_list = self.uv_list
            self.live_plot_window.rt_plot.rt_plot_fig.initialization()

    def open_plot_window(self) -> None:
        """
        open live plot window
        """
        if self.ui.live_plot_chb.isChecked():
            self.live_plot_window.show()
        else:
            self.live_plot_window.hide()
