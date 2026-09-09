import json
import logging
import math
import os
import time

import PySide6.QtCore as qtc
import serial.tools.list_ports as ps
from PySide6.QtGui import QCursor, QIcon
from PySide6.QtWidgets import (
    QFileDialog,
    QGraphicsScene,
    QInputDialog,
    QLabel,
    QLineEdit,
    QListWidgetItem,
    QMainWindow,
    QMenu,
    QMessageBox,
    QToolTip,
)

from model import SystemPara
from shared import VLine, idex_item

from .idex_configurator_ui import Ui_MainWindow
from .sub_ui.cfp_config import cfp_config
from .sub_ui.history_data_plot import plot_history_data
from .sub_ui.i2c_search import search_i2c
from .sub_ui.import_list import import_method_w
from .sub_ui.led_config import led_config
from .sub_ui.live_plot import plot_data_live

log = logging.getLogger(__name__)

# ruff: noqa: BLE001, N999, RUF100
# flake8: noqa: E203

pump_action: dict = {"Aspirate": 1, "Dispense": 2}
loggings: dict = {
    "Start": 1,
    "End": 2,
}
invalid_char = [
    "~",
    "!",
    "@",
    "#",
    ":",
    "?",
    "=",
    "-",
    "/",
    "\\",
    '"',
    "|",
    "*",
    "+",
    " ",
]
valve_mode: list = ["default", "CW", "CCW"]


class Update_UI(QMainWindow, SystemPara):
    """
    class include the GUI interface, and the functions to run processes.
    """

    savedata = qtc.Signal(bool)
    sequence_generated = qtc.Signal(int, list, list, bool, bool, list, list)
    disconnect_sig = qtc.Signal(bool)

    def __init__(self) -> None:
        """
        initiate a GUI and set default configuration
        """
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowFlags(self.windowFlags() | qtc.Qt.CustomizeWindowHint)
        self.setWindowFlag(qtc.Qt.WindowMaximizeButtonHint, True)
        self.setWindowIcon(QIcon(self.icon_file_path))
        self.setWindowTitle("IDEX Configurator -V2.10")
        self.ui.tabWidget.setTabVisible(1, False)
        self.ui.tabWidget.setTabVisible(2, False)
        self.ui.tabWidget.setTabVisible(3, False)
        self.ui.tabWidget.setTabVisible(4, False)
        self.ui.live_plot_chb.setVisible(False)

        self.draw_scene: object = QGraphicsScene(self)
        self.draw_scene.setSceneRect(0, 0, 450, 700)
        self.ui.system_view.setScene(self.draw_scene)
        self.ui.system_view.setAlignment(
            qtc.Qt.AlignmentFlag.AlignTop | qtc.Qt.AlignmentFlag.AlignLeft
        )
        self.show_icon_side()
        self.ui.system_view.setContextMenuPolicy(qtc.Qt.CustomContextMenu)
        self.ui.system_view.customContextMenuRequested.connect(
            self.show_pump_context_menu
        )
        self.set_items: list = [
            "COM_port",
            "valve",
            "liquid_pump",
            "degasser",
            "PS_sensor",
            "SIB UV detector",
            "Continuous Flow Pump",
            "Trigger Relay",
            "SVM board",
            "Stand-alone UV",
            "Mettler Todler Scale",
            "Analog Input",
        ]
        self.com_ports_list = []
        self.chosen_sequence = ""
        self.ui.set_item_list_cb.addItems(self.set_items)
        self.ui.log_system_data_btn.setDisabled(True)

        self.ui.set_item_list_cb.currentIndexChanged.connect(self.frame_change)
        self.ui.set_item_list_cb.setCurrentIndex(1)
        self.ui.set_item_list_cb.setCurrentIndex(0)
        self.ui.set_up_system_btn.clicked.connect(self.config_system)
        self.ui.change_system_btn.clicked.connect(self.open_existing_system)
        self.ui.load_system_btn.clicked.connect(self.load_system)
        self.ui.load_existing_system_btn.clicked.connect(
            self.open_existing_system
        )
        self.ui.save_config_btn.clicked.connect(self.save_configuration)
        self.ui.save_as_btn.clicked.connect(self.save_as_configuration)
        self.ui.archive_btn.clicked.connect(self.archive_method)
        self.ui.import_btn.clicked.connect(self.import_method)
        self.ui.items_list.currentTextChanged.connect(self.show_modify_item)
        self.ui.add_component.clicked.connect(self.add_item)
        self.ui.auto_arrange_btn.clicked.connect(self.auto_arrange_icons)

        self.ui.tabWidget.currentChanged.connect(self.show_icon_side)
        self.frame_change()

        self.import_method_window = import_method_w(self.system_config_path)
        self.ui.modify_item_btn.clicked.connect(self.modify_item)
        self.ui.delete_item_btn.clicked.connect(self.delete_item)
        self.import_method_window.update_sig.connect(self.update_after_import)

        self.ui.add_wait_btn.clicked.connect(self.add_wait_to_list)
        self.ui.add_pump_btn.clicked.connect(self.add_pump_run_to_list)
        self.ui.add_home_pump_btn.clicked.connect(self.add_home_pump_to_list)
        self.ui.add_logging_btn.clicked.connect(
            self.add_logging_action_to_list
        )
        self.ui.add_uv_log_btn.clicked.connect(
            self.add_uv_logging_action_to_list
        )
        self.ui.add_valve_btn.clicked.connect(self.add_moving_valve_to_list)
        self.ui.add_degasser_btn.clicked.connect(self.add_degasser_to_list)
        self.ui.add_uv_btn.clicked.connect(self.add_uv_to_list)
        self.ui.add_balance_uv_btn.clicked.connect(self.add_balance_uv_to_list)
        self.ui.add_cfp_btn.clicked.connect(self.add_cfp_action_to_list)
        self.ui.add_trigger_btn.clicked.connect(
            self.add_trigger_action_to_list
        )
        self.ui.add_svm_btn.clicked.connect(self.add_svm_action_to_list)
        self.ui.add_high_method_btn.clicked.connect(self.add_method_to_list)
        self.ui.del_step_btn.clicked.connect(self.del_fr_list)
        self.ui.save_method_btn.clicked.connect(self.save_method)
        self.ui.avail_method_lw.itemSelectionChanged.connect(self.method_step)
        self.ui.avail_method_lw_4.currentItemChanged.connect(
            self.show_run_method_step
        )
        self.ui.save_current_method_btn.clicked.connect(
            self.save_current_method
        )
        self.ui.delete_method_btn.clicked.connect(self.delete_method)
        self.ui.set_project_name_btn.clicked.connect(self.set_folder)
        self.ui.add_to_sequence_btn.clicked.connect(self.add_to_run_list)
        self.ui.del_from_sequence_btn.clicked.connect(
            self.delete_from_full_run
        )
        self.ui.find_i2c_btn.clicked.connect(self.open_i2c_window)

        self.ui.pump_combo.addItems(list(pump_action.keys()))
        self.ui.system_logging_cb.addItems(list(loggings.keys()))
        self.ui.uv_log_cb.addItems(list(loggings.keys()))
        self.ui.valve_mode_cb.addItems(valve_mode)
        self.ui.valve_mode_cb.setCurrentIndex(0)

        self.btn_status_ready()
        self.live_plot_window = plot_data_live([], [])
        self.history_plot_window = plot_history_data()

        self.ui.connect_btn.setDisabled(False)
        self.ui.disconnect_btn.setDisabled(True)
        self.popup_info.connect(self.show_msg)
        self.ui.sequence_step_lw.currentItemChanged.connect(self.show_method)
        self.ui.sequence_step_lw.itemSelectionChanged.connect(self.show_method)
        self.ui.save_as_seq_btn.clicked.connect(
            lambda: self.save_sequence(True)
        )
        self.ui.save_seq_btn.clicked.connect(lambda: self.save_sequence(False))
        self.ui.avail_seq_lw.itemSelectionChanged.connect(
            self.show_sequence_list
        )
        self.ui.clear_seq_btn.clicked.connect(self.clear_sequence)
        self.ui.clear_method_btn.clicked.connect(self.clear_method_lw)
        self.ui.del_seq_btn.clicked.connect(self.delete_sequence)
        self.ui.run_system_btn.clicked.connect(self.start_connect_system)
        self.ui.com_refresh_btn.clicked.connect(self.scan_com_port)

        # self.ui.modify_i2c_chb.stateChanged.connect(self.show_extra_paras)

        self.ui.method_step_Lw.setContextMenuPolicy(qtc.Qt.CustomContextMenu)
        self.ui.method_step_Lw.customContextMenuRequested.connect(
            self.show_context_menu
        )

        self.ui.add_to_method_lw.itemClicked.connect(self.show_tooltip)
        self.ui.lineEdit.textChanged.connect(
            lambda: self.filename_verify("self.ui.lineEdit")
        )

        self.ui.statusBar.showMessage("Choose what to do")
        self.i2c_window = search_i2c()
        self.uvs_window = led_config([])
        self.cfp_window = cfp_config(None)

        self.y1_chb_list = []
        self.y2_chb_list = []
        self.ui.system_logging_cb.currentIndexChanged.connect(
            self.hide_log_frequence
        )

        self.status1 = QLabel("System not Logging")
        self.status1.setStyleSheet(
            'border: 0; \
            font:  75 10pt "Arial"; \
            color:  green;'
        )
        self.status2 = QLabel("No Fast Logging")
        self.status2.setStyleSheet(
            'border: 0; \
            font:  75 10pt "Arial"; \
            color:  green;'
        )
        self.vline1 = VLine()
        self.ui.statusBar.addPermanentWidget(self.vline1)
        self.ui.statusBar.addPermanentWidget(self.status1)
        self.vline2 = VLine()
        self.ui.statusBar.addPermanentWidget(self.vline2)
        self.ui.statusBar.addPermanentWidget(self.status2)
        self.status1.setVisible(False)
        self.vline1.setVisible(False)
        self.status2.setVisible(False)
        self.vline2.setVisible(False)
        self.ui.zero_pressure_btn.setVisible(False)
        self.ui.pressure_unit_fr.setVisible(False)
        self.ui.zero_uv_btn.setVisible(False)
        self.ui.setup_uv_btn.setVisible(False)

        self.copy_items = []

    def hide_log_frequence(self) -> None:
        """
        hide the logging frequence frame
        """
        if self.ui.system_logging_cb.currentIndex() == 0:
            self.ui.label_42.setVisible(True)
            self.ui.system_log_speed_le.setVisible(True)
            self.ui.label_41.setVisible(True)
        else:
            self.ui.label_42.setVisible(False)
            self.ui.system_log_speed_le.setVisible(False)
            self.ui.label_41.setVisible(False)

    def open_i2c_window(self) -> None:
        """
        to open the search i2c window
        """
        self.i2c_window.show()

    def clear_method_lw(self) -> None:
        """
        clear the method develop list widget and deselect from
        available methods list
        """
        try:
            # self.ui.avail_method_lw.clearSelection()
            self.ui.avail_method_lw.selectionModel().clear()
            self.ui.avail_method_lw.selectionModel().clear()
            self.ui.method_step_Lw.clear()
        except Exception as e:
            log.error(e)

    def btn_status_connected(self) -> None:
        """
        buttons state when the system is connected
        """
        self.ui.frame_10.setEnabled(False)
        self.ui.frame_26.setEnabled(True)
        self.ui.run_btn.setEnabled(False)
        self.ui.stop_btn.setEnabled(False)

    def btn_status_ready(self) -> None:
        """
        Button status setting to enabled
        """
        self.ui.frame_10.setEnabled(True)
        self.ui.frame_26.setEnabled(False)
        self.ui.frame_75.setEnabled(True)
        self.ui.frame_30.setEnabled(True)
        self.ui.frame_17.setEnabled(True)
        self.ui.frame_100.setEnabled(True)
        self.ui.frame.setEnabled(True)
        self.ui.stop_run_btn.setEnabled(False)

        self.ui.frame_94.setEnabled(True)
        self.ui.frame_80.setEnabled(True)
        self.ui.frame_77.setEnabled(True)
        self.ui.method_step_Lw.setEnabled(True)
        self.ui.run_btn.setEnabled(True)
        self.ui.stop_btn.setEnabled(False)

    def btn_status_running(self) -> None:
        """
        Button status setting to disabled
        """
        self.ui.frame_10.setEnabled(True)
        self.ui.frame_75.setEnabled(False)
        self.ui.frame_30.setEnabled(False)
        self.ui.frame_17.setEnabled(False)
        self.ui.frame_100.setEnabled(True)
        self.ui.frame.setEnabled(False)
        self.ui.stop_run_btn.setEnabled(True)

        self.ui.frame_94.setEnabled(False)
        self.ui.frame_80.setEnabled(False)
        self.ui.frame_77.setEnabled(False)
        self.ui.method_step_Lw.setEnabled(False)
        self.ui.run_btn.setEnabled(False)
        self.ui.stop_btn.setEnabled(True)

    def frame_change(self) -> None:
        """
        based on which item to add, hide other item configuraiton
        frames
        """
        frames = [
            self.ui.com_fr_2,
            self.ui.valve_fr,
            self.ui.pump_fr,
            self.ui.degasser_fr,
            self.ui.ps200_fr,
            self.ui.uv_fr,
            self.ui.cfp_fr,
            self.ui.trigger_fr,
            self.ui.svm_fr,
            self.ui.suv_fr,
            self.ui.mt_fr,
            self.ui.analog_fr,
        ]
        num = self.ui.set_item_list_cb.currentIndex()
        self.ui.label_19.setVisible(True)
        self.ui.i2c_address_le.setVisible(True)
        if num == 0:
            self.ui.com_fr.setVisible(False)
        else:
            self.ui.com_fr.setVisible(True)
            self.update_com_combox()
        for i, frame in enumerate(frames):
            if i == num:
                frame.setVisible(True)
                if i in [5, 7, 10]:
                    self.ui.label_19.setVisible(False)
                    self.ui.i2c_address_le.setVisible(False)
                else:
                    self.ui.label_19.setVisible(True)
                    self.ui.i2c_address_le.setVisible(True)
                if i == 9:
                    self.ui.i2c_address_le.setText("34")
            else:
                frame.setVisible(False)

    def update_com_combox(self) -> None:
        """
        update the com port list in com_set_cb
        """
        self.ui.com_set_cb.clear()
        self.ui.com_set_cb.addItems(self.com_ports_list)
        self.ui.com_set_cb.setCurrentIndex(0)

    def show_icon_side(self) -> None:
        """
        whether to show the graphic view of item icons
        if tab in in first and third, hide the view
        """
        if self.ui.tabWidget.currentIndex() == 0:
            self.ui.frame_24.setHidden(True)
        else:
            self.ui.frame_24.setHidden(False)

    def hide_modify_frame(
        self,
        bool1: bool,
        bool2: bool,
        bool3: bool,
        bool4: bool,
        bool5: bool,
        bool6: bool,
    ) -> None:
        """
        whether to hide/show item modify frame

        Args:
            bool1 (bool): whether to show modify_com_fr
            bool2 (bool): whether to show modify_i2c_fr
            bool3 (bool): whether to show modify_extra1_fr
            bool4 (bool): whether to show modify_extra2_fr
            bool5 (bool): whether to show modify_extra3_fr
            bool6 (bool): whether to show check_i2c_fr
        """
        self.ui.modify_com_fr.setVisible(bool1)
        self.ui.modify_i2c_fr.setVisible(bool2)
        self.ui.modify_extra1_fr.setVisible(bool3)
        self.ui.modify_extra2_fr.setVisible(bool4)
        self.ui.modify_extra3_fr.setVisible(bool5)
        self.ui.check_i2c_fr.setVisible(bool6)

    def show_extra_paras(self) -> None:
        """
        whether to show extra parameters frame in modify item
        based on the state of modify_i2c_chb
        """
        item = self.ui.items_list.currentItem().text()
        if item in self.ai_list:
            self.ui.modify_extra1_fr.setVisible(True)
            self.ui.modify_extra2_fr.setVisible(True)
            self.ui.modify_extra3_fr.setVisible(True)
            self.modify_item_bool = [
                True,
                True,
                True,
                True,
                True,
                True,
            ]
            self.ui.extra_name1_lbl.setText("Channel")
            self.ui.extra_name2_lbl.setText("Slope")
            self.ui.extra_name3_lbl.setText("Intercept")
            if "Channel" in self.ais[item]:
                self.ui.extra1_le.setText(str(self.PS200s[item]["Channel"]))
                self.ui.extra2_le.setText(str(self.PS200s[item]["Slope"]))
                self.ui.extra3_le.setText(str(self.PS200s[item]["Intercept"]))
            else:
                self.ui.extra1_le.setText("0")
                self.ui.extra2_le.setText("1.0")
                self.ui.extra3_le.setText("0.0")
        if item in self.PS200_list:
            self.ui.modify_extra1_fr.setVisible(True)
            self.modify_item_bool = [
                True,
                True,
                True,
                True,
                False,
                False,
            ]
            self.ui.extra_name1_lbl.setText("Limit")
            if "Limit" in self.PS200s[item]:
                self.ui.extra1_le.setText(str(self.PS200s[item]["Limit"]))
            else:
                self.ui.extra1_le.setText("250")

    def show_modify_item(self) -> None:
        """
        Find item from items_list and show the modification options
        """
        if not self.ui.items_list.currentItem():
            self.ui.items_list.setCurrentRow(0)
        item_name = self.ui.items_list.currentItem().text()
        self.ui.modify_com_cb.clear()
        self.ui.modify_com_cb.addItems(self.com_ports_list)
        self.ui.name_lbl.setText("Name")
        for item in self.com_ports_list:
            if item_name == item:
                self.modify_num = 0
                self.modify_item_bool = [
                    False,
                    False,
                    False,
                    False,
                    False,
                    True,
                ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.name_lbl.setText("COM_port")
                self.ui.modify_name_le.setText(
                    self.com_ports[item]["COM_port"]
                )
                self.ui.modify_i2c_chb.setText("Is I2C")
                self.ui.modify_i2c_chb.setChecked(
                    self.com_ports[item]["Is_I2C"]
                )
                return
        for item in self.valve_list:
            if item_name == item:
                self.modify_num = 1
                self.modify_item_bool = [True, True, True, False, False, True]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.valves[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(self.valves[item]["COM"])
                self.ui.modify_i2c_le.setText(
                    str(self.valves[item]["Address"])
                )
                self.ui.extra_name1_lbl.setText("Total_pos")
                self.ui.extra1_le.setText(str(self.valves[item]["Total_pos"]))
                self.ui.modify_i2c_chb.setText("Wait for valve move")
                if "Wait for valve move" not in self.valves[item]:
                    self.valves[item]["Wait for valve move"] = True
                if self.valves[item]["Wait for valve move"]:
                    self.ui.modify_i2c_chb.setChecked(True)
                else:
                    self.ui.modify_i2c_chb.setChecked(False)
                return
        for item in self.liquid_pump_list:
            if item_name == item:
                self.modify_num = 2
                self.modify_item_bool = [True, True, True, True, True, True]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.liquid_pumps[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(
                    self.liquid_pumps[item]["COM"]
                )
                self.ui.modify_i2c_le.setText(
                    str(self.liquid_pumps[item]["Address"])
                )
                self.ui.extra_name1_lbl.setText(
                    "Steps(+ for Home at top, - for Home at bottom):"
                )
                self.ui.extra1_le.setText(
                    str(self.liquid_pumps[item]["Steps"])
                )
                self.ui.extra_name2_lbl.setText("Volume")
                self.ui.extra2_le.setText(
                    str(self.liquid_pumps[item]["Volume"])
                )
                self.ui.extra_name3_lbl.setText("Post-wait(sec)")
                self.ui.extra3_le.setText(
                    str(self.liquid_pumps[item]["Post-wait(sec)"])
                )
                self.ui.modify_i2c_chb.setText("With pump wait time")
                if self.liquid_pumps[item]["Status"]:
                    self.ui.modify_i2c_chb.setChecked(True)
                else:
                    self.ui.modify_i2c_chb.setChecked(False)
                return
        for item in self.degasser_list:
            if item_name == item:
                self.modify_num = 3
                self.modify_item_bool = [
                    True,
                    True,
                    False,
                    False,
                    False,
                    False,
                ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.degassers[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(
                    self.degassers[item]["COM"]
                )
                self.ui.modify_i2c_le.setText(
                    str(self.degassers[item]["Address"])
                )
                return
        for item in self.PS200_list:
            if item_name == item:
                self.modify_num = 4
                self.modify_item_bool = [
                    True,
                    True,
                    True,
                    False,
                    False,
                    True,
                ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.PS200s[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(self.PS200s[item]["COM"])
                self.ui.modify_i2c_le.setText(
                    str(self.PS200s[item]["Address"])
                )
                self.ui.extra_name1_lbl.setText("Limit")
                self.ui.extra1_le.setText(str(self.PS200s[item]["Limit"]))
                self.ui.modify_i2c_chb.setText("is PS200")
                if "is PS200" not in self.PS200s[item]:
                    self.PS200s[item]["is PS200"] = True
                if self.PS200s[item]["is PS200"]:
                    self.ui.modify_i2c_chb.setChecked(True)
                else:
                    self.ui.modify_i2c_chb.setChecked(False)
                return
        for item in self.uv_list:
            if item_name == item:
                self.modify_num = 5
                self.modify_item_bool = [
                    True,
                    False,
                    False,
                    False,
                    False,
                    False,
                ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.uvs[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(self.uvs[item]["COM"])
                return
        for item in self.cfp_list:
            if item_name == item:
                self.modify_num = 6
                self.modify_item_bool = [
                    True,
                    True,
                    False,
                    False,
                    False,
                    False,
                ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.cfps[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(self.cfps[item]["COM"])
                self.ui.modify_i2c_le.setText(str(self.cfps[item]["Address"]))
                return
        for item in self.trigger_list:
            if item_name == item:
                self.modify_num = 7
                self.modify_item_bool = [
                    True,
                    False,
                    False,
                    False,
                    False,
                    False,
                ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.triggers[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(
                    self.triggers[item]["COM"]
                )
                return
        for item in self.svm_list:
            if item_name == item:
                self.modify_num = 8
                self.modify_item_bool = [
                    True,
                    True,
                    False,
                    False,
                    False,
                    False,
                ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.svms[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(self.svms[item]["COM"])
                self.ui.modify_i2c_le.setText(str(self.svms[item]["Address"]))
                return
        for item in self.suv_list:
            if item_name == item:
                self.modify_num = 9
                self.modify_item_bool = [
                    True,
                    True,
                    False,
                    False,
                    False,
                    True,
                ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.suvs[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(self.suvs[item]["COM"])
                self.ui.modify_i2c_le.setText(str(self.suvs[item]["Address"]))
                self.ui.modify_i2c_chb.setText("Wait for Trigger 1")
                if "Wait for Trigger 1" not in self.suvs[item]:
                    self.suvs[item]["Wait for Trigger 1"] = False
                    self.save_json()
                if self.suvs[item]["Wait for Trigger 1"]:
                    self.ui.modify_i2c_chb.setChecked(True)
                else:
                    self.ui.modify_i2c_chb.setChecked(False)
                return
        for item in self.scale_list:
            if item_name == item:
                self.modify_num = 10
                self.modify_item_bool = [
                    True,
                    False,
                    False,
                    False,
                    False,
                    False,
                ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.scales[item]["Name"])
                self.ui.modify_com_cb.setCurrentText(self.scales[item]["COM"])
                return
        for item in self.ai_list:
            if item_name == item:
                self.modify_num = 11
                if self.analog_type[item] == "ads":
                    self.modify_item_bool = [
                        True,
                        True,
                        True,
                        True,
                        True,
                        False,
                    ]
                    self.ui.modify_i2c_le.setText(
                        str(self.ais[item]["Address"])
                    )
                    self.ui.modify_com_cb.setCurrentText(self.ais[item]["COM"])
                else:
                    self.modify_item_bool = [
                        False,
                        False,
                        True,
                        True,
                        True,
                        False,
                    ]
                self.hide_modify_frame(*self.modify_item_bool)
                self.ui.modify_name_le.setText(self.ais[item]["Name"])
                self.ui.extra_name1_lbl.setText("Channel")
                self.ui.extra1_le.setText(str(self.ais[item]["Channel"]))
                self.ui.extra_name2_lbl.setText("Slope")
                self.ui.extra2_le.setText(str(self.ais[item]["Slope"]))
                self.ui.extra_name3_lbl.setText("Intercept")
                self.ui.extra3_le.setText(str(self.ais[item]["Intercept"]))
                return

    def open_file(self, filename: str) -> None:
        """
        open a configuration json file (filename) and method file
        and show all the items in the graphic view

        Args:
            filename (str): _description_
        """
        self.draw_scene.clear()
        self.ui.tabWidget.setTabVisible(1, True)
        self.ui.tabWidget.setTabVisible(2, False)
        self.ui.tabWidget.setTabVisible(3, False)
        self.ui.tabWidget.setTabVisible(4, False)
        self.ui.tabWidget.setCurrentIndex(1)
        self.ui.json_file_name.setText(filename.split("/")[-1])
        self.read_json()
        if self.project_name == "":
            self.project_name = "Default"
            self.save_json()
        self.RESULTS_PATH = os.path.join(
            self.RESULT_PATH, self.project_name
        ).replace("\\", "/")
        os.makedirs(self.RESULTS_PATH, exist_ok=True)
        self.history_plot_window.folder_path = self.RESULTS_PATH
        self.ui.project_name_le.setText(self.project_name)
        dir = self.RESULTS_PATH.replace("\\", "/").split("/")[-2:]
        dir = "\\".join(dir)
        self.ui.label_25.setText(f"{dir}\\")
        self.read_method_json()
        self.show_all_items()
        self.set_items_pic()

    def open_existing_system(self) -> None:
        """
        open an existing configured system json files
        """
        try:
            if self.Conn_Flag:
                self.disconnect_sig.emit(True)
            if not self.config_file_path:
                self.config_file_path = self.system_config_path
            else:
                self.config_file_path = os.path.dirname(self.config_file_path)
            existing_folder = QFileDialog.getExistingDirectory(
                self.ui.load_system_btn,
                "Open folder",
                self.config_file_path,
            )
            if existing_folder:
                self.ui.tabWidget.setCurrentIndex(1)
                self.config_file_path = os.path.join(
                    existing_folder, "config.json"
                )
                self.method_file_path = os.path.join(
                    existing_folder, "methods.json"
                )
                self.RESULT_PATH = os.path.join(existing_folder, "Results")
                if not os.path.exists(self.config_file_path):
                    os.makedirs(self.RESULT_PATH, exist_ok=True)
                    self.blank_json()
                self.open_file(self.config_file_path)
        except Exception as e:
            log.error(e)

    def config_system(self) -> None:
        """
        configure a new system and create blank json files
        """
        self.empty_config = True
        if self.Conn_Flag:
            self.disconnect_sig.emit(True)
        new_folder = QFileDialog.getExistingDirectory(
            self.ui.set_up_system_btn,
            "Create a new folder",
            self.system_config_path,
        )
        new_folder = new_folder.replace("/", "\\")
        if new_folder:
            config_file_path = os.path.join(new_folder, "config.json")
            if os.path.exists(config_file_path):
                over_write = QMessageBox.question(
                    self,
                    "QUIT",
                    "Config Exist! Do you want to over write it?",
                    QMessageBox.Yes | QMessageBox.No,
                )
                if over_write == QMessageBox.No:
                    self.config_system()
                    return

            self.config_file_path = config_file_path
            self.method_file_path = os.path.join(new_folder, "methods.json")
            self.RESULT_PATH = os.path.join(new_folder, "Results")
            os.makedirs(self.RESULT_PATH, exist_ok=True)
            self.blank_json()

            self.open_file(self.config_file_path)

    def show_all_items(self) -> None:
        """
        show all the items in the items_list widget
        """
        self.ui.items_list.clear()
        if len(self.com_ports_list) > 0:
            self.ui.items_list.addItems(self.com_ports_list)
        if len(self.item_list) > 0:
            self.ui.items_list.addItems(self.item_list)
        item_len = self.ui.items_list.count()
        if item_len > 0:
            self.ui.items_list.setCurrentRow(item_len - 1)
            self.ui.items_list.setCurrentRow(0)

    def load_system(self) -> None:
        """
        load system configuration and ready to run
        """
        try:
            if self.Conn_Flag:
                self.disconnect_sig.emit(True)
            new_folder = QFileDialog.getExistingDirectory(
                self.ui.load_system_btn,
                "Open a Configured System Folder",
                self.system_config_path,
            )
            if new_folder:
                self.config_file_path = os.path.join(new_folder, "config.json")
                self.method_file_path = os.path.join(
                    new_folder, "methods.json"
                )
                self.RESULT_PATH = os.path.join(new_folder, "Results")
                self.read_json()
                if self.project_name == "":
                    self.project_name = "Default"
                    self.save_json()
                self.RESULTS_PATH = os.path.join(
                    self.RESULT_PATH, self.project_name
                ).replace("\\", "/")
                os.makedirs(self.RESULTS_PATH, exist_ok=True)
                self.history_plot_window.folder_path = self.RESULTS_PATH
                self.ui.project_name_le.setText(self.project_name)
                dir = self.RESULTS_PATH.replace("\\", "/").split("/")[-2:]
                dir = "\\".join(dir)
                self.ui.label_25.setText(f"{dir}\\")
                self.start_connect_system()
        except Exception as e:
            log.error(e)

    def start_connect_system(self) -> None:
        """
        start connect system
        """
        self.read_json()
        system_name = (
            self.config_file_path.replace("///", "/")
            .split("/")[-1]
            .split(".")[0]
        )
        self.ui.configure_lbl.setText(system_name)
        log.info(f"{system_name} loaded!")
        self.show_all_items()
        self.draw_scene.clear()
        self.set_items_pic()
        self.ui.tabWidget.setTabVisible(1, False)
        self.ui.tabWidget.setTabVisible(2, True)
        self.ui.tabWidget.setTabVisible(3, True)
        self.ui.tabWidget.setTabVisible(4, True)
        self.ui.tabWidget.setCurrentIndex(2)
        self.get_com_port()
        self.update_method()
        self.update_sequence()
        self.btn_status_connected()
        self.initilize_method_dev()

    def set_items_pic(self) -> None:
        """
        set the pictures of each item type
        self.items: dictionary
                    key: item name
                    value: icon object in the graphic view
        """
        width = self.ui.system_view.width()
        column_num = (width - 10) // 220
        row_num = math.ceil(len(self.all_items) / column_num)
        self.draw_scene.setSceneRect(
            0, 0, 10 + column_num * 220, 10 + row_num * 220
        )
        self.draw_scene.clear()
        pic = [
            self.APP_DIR + "//src//view//valve.png",
            self.APP_DIR + "//src//view//liquid_pump.png",
            self.APP_DIR + "//src//view//vacuum_pump.png",
            self.APP_DIR + "//src//view//sensor.png",
            self.APP_DIR + "//src//view//detector.png",
            self.APP_DIR + "//src//view//CC_pump.png",
            self.APP_DIR + "//src//view//trigger.png",
            self.APP_DIR + "//src//view//pv.png",
            self.APP_DIR + "//src//view//stand_alone.png",
            self.APP_DIR + "//src//view//mt.png",
            self.APP_DIR + "//src//view//analog.png",
        ]
        self.items: dict = {}
        for i, item in enumerate(self.all_items):
            for count, name in enumerate(item.keys()):
                if self.Conn_Flag:
                    status = str(item[name]["Status"])
                else:
                    status = "Not Connected"
                name_obj = idex_item(
                    pic[i],
                    item[name]["Name"],
                    status,
                    self.draw_scene,
                )
                name_obj.set_position(
                    item[name]["Position"][0], item[name]["Position"][1]
                )
                self.items[name] = name_obj
        width = self.ui.system_view.width()
        column_num = (width - 10) // 220
        row_num = math.ceil(len(self.items) / column_num)
        self.draw_scene.setSceneRect(
            0, 0, 10 + column_num * 220, 10 + row_num * 220
        )

    def auto_arrange_icons(self) -> None:
        """
        auto arrange the icons and save the configurations
        """
        width = self.ui.system_view.width()
        column_num = (width - 10) // 220
        for i, item in enumerate(self.items):
            column, row = divmod(i, column_num)
            self.items[item].set_position(10 + row * 220, 10 + column * 220)
        row_num = math.ceil(len(self.items) / column_num)
        self.draw_scene.setSceneRect(0, 0, column_num * 220, row_num * 220)
        self.save_configuration()

    def save_configuration(self) -> None:
        """
        get all item positions and save the configuration json file
        """
        self.get_items_position()
        self.save_json()

    def save_as_configuration(self) -> None:
        """
        save current configuration as another file, and open the file
        """
        json_list = []
        for folder_name in os.listdir(self.system_config_path):
            if os.path.isdir(
                os.path.join(self.system_config_path, folder_name)
            ):
                json_list.append(folder_name)
        new_folder = QFileDialog.getExistingDirectory(
            self.ui.set_up_system_btn,
            "Save as a new folder",
            os.path.dirname(os.path.dirname(self.config_file_path)),
        )
        if new_folder and new_folder not in json_list:
            self.config_file_path = os.path.join(new_folder, "config.json")
            self.method_file_path = os.path.join(new_folder, "methods.json")
            self.RESULT_PATH = os.path.join(new_folder, "Results")
            os.makedirs(self.RESULT_PATH, exist_ok=True)
            self.save_configuration()
            self.list_methods = {}
            self.list_sequences = {}
            self.save_method_json()
            self.open_file(self.config_file_path)

    def get_items_position(self) -> None:
        """
        get the position of all items
        """
        for i, item in enumerate(self.all_items):
            for name in item:
                pos = self.items[name].get_position()
                self.all_items[i][name]["Position"] = [pos[0], pos[1]]

    def add_item(self) -> None:
        """
        add an idex item to the system
        """
        chosen_num = self.ui.set_item_list_cb.currentIndex()
        self.added_item = False
        num_items = len(self.item_list)
        column, row = divmod(num_items, 2)
        try:
            match chosen_num:
                case 0:
                    self.add_com()
                case 1:
                    self.add_valve(row, column)
                case 2:
                    self.add_liquid_pump(row, column)
                case 3:
                    self.add_degasser(row, column)
                case 4:
                    self.add_ps200(row, column)
                case 5:
                    self.add_uv(row, column)
                case 6:
                    self.add_cfp(row, column)
                case 7:
                    self.add_trigger(row, column)
                case 8:
                    self.add_svm(row, column)
                case 9:
                    self.add_suv(row, column)
                case 10:
                    self.add_scale(row, column)
                case 11:
                    self.add_analog_input(row, column)
            if self.added_item:
                self.save_json()
                self.open_file(self.config_file_path)
        except Exception as e:
            log.error(e)

    def add_com(self) -> None:
        """
        add a com port
        """
        if len(self.com_ports_list) > 3:
            self.show_msg(
                "Only 3 COM ports allowed",
                "Change COM in Config file directly",
            )
            return
        missing_info = True
        name = self.ui.com_port_name_le.text()
        if name:
            missing_info = False
        if "-" in name:
            self.show_msg("No - allowed in name", "_ is allowed")
            return
        if name in self.com_ports_list:
            self.show_msg("Name already exist", "Give another name")
            missing_info = True
        if self.ui.is_i2c_chk.isChecked():
            is_i2c = True
        else:
            is_i2c = False
        if not missing_info:
            self.com_ports[name] = {"COM_port": "COM1", "Is_I2C": is_i2c}
            self.added_item = True
        else:
            self.show_msg("Need a name!", "Please add a name")

    def add_valve(self, row: int, column: int) -> None:
        """
        add a valve and put in the graphic view based on row, column position

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.valve_name_le.text()
            if name:
                if name in self.valve_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "Valve name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            total_pos = self.ui.valve_pos_le.text()
            i2c_address = self.ui.i2c_address_le.text()
            if total_pos:
                if not total_pos.isdigit():
                    self.show_msg(
                        "Total Positions should be number",
                        "Please only input a number",
                    )
                    return
            else:
                self.show_msg(
                    "Total Positions missing",
                    "Please input a number",
                )
                return
            if i2c_address:
                if not i2c_address.isdigit():
                    self.show_msg(
                        "I2C address should be number",
                        "Please only input a number",
                    )
                    return
                else:
                    i2c_address = int(i2c_address)
            else:
                i2c_address = None
            com_port = self.ui.com_set_cb.currentText()
            self.valves[name] = {
                "COM": com_port,
                "Address": i2c_address,
                "Name": name,
                "Total_pos": int(total_pos),
                "Status": 1,
                "Position": [10 + row * 220, 10 + column * 220],
                "Wait for valve move": True,
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_liquid_pump(self, row: int, column: int) -> None:
        """
        add a liquid pump

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.pump_name_le.text()
            if name:
                if name in self.liquid_pump_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "Liquid pump name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            steps = self.ui.pump_step_le.text()
            if steps:
                if steps[0] not in ["+", "-"]:
                    self.show_msg(
                        "Steps should start with + or -",
                        "Add + for Home at top, - for Home at bottom",
                    )
                    return
                if not steps[1:].isdigit():
                    self.show_msg(
                        "Steps should be number",
                        "Please only input a number",
                    )
                    return
            else:
                self.show_msg(
                    "Steps missing",
                    "Please input a number",
                )
                return
            volume = self.ui.pump_vol_le.text()
            if volume:
                if not volume.isdigit():
                    self.show_msg(
                        "Volume should be number",
                        "Please only input a number",
                    )
                    return
            else:
                self.show_msg(
                    "Volume missing",
                    "Please input a number",
                )
                return
            com_port = self.ui.com_set_cb.currentText()
            i2c_address = self.ui.i2c_address_le.text()
            if i2c_address:
                if not i2c_address.isdigit():
                    self.show_msg(
                        "I2C address should be number",
                        "Please only input a number",
                    )
                    return
                else:
                    i2c_address = int(i2c_address)
            else:
                i2c_address = None
            self.liquid_pumps[name] = {
                "COM": com_port,
                "Address": i2c_address,
                "Name": name,
                "Status": True,
                "Position": [10 + row * 220, 10 + column * 220],
                "Volume": int(volume),
                "Steps": steps,
                "Post-wait(sec)": 1.0,
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_degasser(self, row: int, column: int) -> None:
        """
        add a degasser

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.degasser_name_le.text()
            if name:
                if name in self.degasser_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "Valve name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            com_port = self.ui.com_set_cb.currentText()
            i2c_address = self.ui.i2c_address_le.text()
            if i2c_address:
                if not i2c_address.isdigit():
                    self.show_msg(
                        "I2C address should be number",
                        "Please only input a number",
                    )
                    return
                else:
                    i2c_address = int(i2c_address)
            else:
                i2c_address = None

            self.degassers[name] = {
                "COM": com_port,
                "Address": i2c_address,
                "Name": name,
                "Status": None,
                "Position": [10 + row * 220, 10 + column * 220],
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_ps200(self, row: int, column: int) -> None:
        """
        add a ps200 pressure transducer

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.ps200_name_le.text()
            if name:
                if name in self.PS200_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "Valve name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            com_port = self.ui.com_set_cb.currentText()
            i2c_address = self.ui.i2c_address_le.text()
            if i2c_address:
                if not i2c_address.isdigit():
                    self.show_msg(
                        "I2C address should be number",
                        "Please only input a number",
                    )
                    return
            else:
                self.show_msg(
                    "I2C address missing",
                    "Please input a number",
                )
                return
            pressure_limit = self.ui.ps_limit_le.text()
            if pressure_limit.isdigit():
                pressure_limit = int(pressure_limit)
            else:
                self.show_msg(
                    "Pressure Limit should be an integer",
                    "Please input an integer",
                )

            self.PS200s[name] = {
                "COM": com_port,
                "Address": int(i2c_address),
                "Name": name,
                "Status": False,
                "Limit": pressure_limit,
                "Position": [10 + row * 220, 10 + column * 220],
                "is PS200": True,
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_analog_input(self, row: int, column: int) -> None:
        """
        add a ps200 pressure transducer

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.analog_name_le.text()
            if name:
                if name in self.ai_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "Valve name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return

            unit = self.ui.analog_unit_le.text()
            channel = self.ui.analog_channel_le.text()
            self.analog_type[name] = "ni"
            self.ais[name] = {
                "Name": name,
                "Status": unit,
                "Position": [10 + row * 220, 10 + column * 220],
                "Channel": channel,
                "Slope": 1.0,
                "Intercept": 0.0,
            }
            if channel.isdigit():
                channel = int(channel)
                self.analog_type[name] = "ads"
                com_port = self.ui.com_set_cb.currentText()
                i2c_address = self.ui.i2c_address_le.text()
                if not i2c_address.isdigit():
                    self.show_msg(
                        "I2C address should be number",
                        "Please only input a number",
                    )
                    return
                self.ais[name]["Address"] = int(i2c_address)
                self.ais[name]["COM"] = com_port
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_uv(self, row: int, column: int) -> None:
        """
        add a UV detector

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.uv_name_le.text()
            if name:
                if name in self.uv_list + self.suv_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "UV detector name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            com_port = self.ui.com_set_cb.currentText()
            # i2c_address = self.ui.i2c_address_le.text()
            # if i2c_address:
            #     if not i2c_address.isdigit():
            #         self.show_msg(
            #             "I2C address should be number",
            #             "Please only input a number",
            #         )
            #         return
            # else:
            #     self.show_msg(
            #         "I2C address missing",
            #         "Please input a number",
            #     )
            #     return

            self.uvs[name] = {
                "COM": com_port,
                # "Address": None,  # int(i2c_address),
                "Name": name,
                "Status": 40000,
                "Position": [10 + row * 220, 10 + column * 220],
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_suv(self, row: int, column: int) -> None:
        """
        add a Stand alone UV detector

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.suv_name_le.text()
            if name:
                if name in self.suv_list + self.uv_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "Stand alone UV detector name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            com_port = self.ui.com_set_cb.currentText()
            i2c_address = self.ui.i2c_address_le.text()
            if i2c_address:
                if not i2c_address.isdigit():
                    self.show_msg(
                        "I2C address should be number",
                        "Please only input a number",
                    )
                    return
            else:
                self.show_msg(
                    "I2C address missing",
                    "Please input a number",
                )
                return

            self.suvs[name] = {
                "COM": com_port,
                "Address": int(i2c_address),
                "Name": name,
                "Status": 40000,
                "Position": [10 + row * 220, 10 + column * 220],
                "Wait for Trigger 1": False,
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_cfp(self, row: int, column: int) -> None:
        """
        add a continuous flow pump

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.cfp_name_le.text()
            if name:
                if name in self.cfp_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "CFP name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            com_port = self.ui.com_set_cb.currentText()
            i2c_address = self.ui.i2c_address_le.text()
            if i2c_address:
                if not i2c_address.isdigit():
                    self.show_msg(
                        "I2C address should be number",
                        "Please only input a number",
                    )
                    return
            else:
                self.show_msg(
                    "I2C address missing",
                    "Please input a number",
                )
                return

            self.cfps[name] = {
                "COM": com_port,
                "Address": int(i2c_address),
                "Name": name,
                "Status": "",
                "Position": [10 + row * 220, 10 + column * 220],
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_trigger(self, row: int, column: int) -> None:
        """
        add a trigger

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.trigger_name_le.text()
            if name:
                if name in self.trigger_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "Trigger relay name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            com_port = self.ui.com_set_cb.currentText()
            # i2c_address = self.ui.i2c_address_le.text()
            # if i2c_address:
            #     if not i2c_address.isdigit():
            #         self.show_msg(
            #             "I2C address should be number",
            #             "Please only input a number",
            #         )
            #         return
            # else:
            #     self.show_msg(
            #         "I2C address missing",
            #         "Please input a number",
            #     )
            #     return

            self.triggers[name] = {
                "COM": com_port,
                # "Address": None,
                "Name": name,
                "Status": "",
                "Position": [10 + row * 220, 10 + column * 220],
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_scale(self, row: int, column: int) -> None:
        """
        add a trigger

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.mt_scale_le.text()
            if name:
                if name in self.scale_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "Scale name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            com_port = self.ui.com_set_cb.currentText()
            self.scales[name] = {
                "COM": com_port,
                # "Address": None,
                "Name": name,
                "Status": "",
                "Position": [10 + row * 220, 10 + column * 220],
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def add_svm(self, row: int, column: int) -> None:
        """
        add a svm board

        Args:
            row (int): row number of position
            column (int): column number of position
        """
        try:
            name = self.ui.svm_name_le.text()
            if name:
                if name in self.svm_list:
                    self.show_msg("Name already exist", "Give another name")
                    return
            else:
                self.show_msg(
                    "SVM Board name is missing",
                    "Please give a name",
                )
                return
            if "-" in name:
                self.show_msg("No - allowed in name", "_ is allowed")
                return
            i2c_address = self.ui.i2c_address_le.text()
            if i2c_address:
                if not i2c_address.isdigit():
                    self.show_msg(
                        "I2C address should be number",
                        "Please only input a number",
                    )
                    return
                else:
                    i2c_address = int(i2c_address)
            else:
                i2c_address = None
            com_port = self.ui.com_set_cb.currentText()
            self.svms[name] = {
                "COM": com_port,
                "Address": i2c_address,
                "Name": name,
                "Status": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                "Position": [10 + row * 220, 10 + column * 220],
            }
            self.added_item = True
        except Exception as e:
            log.error(e)

    def modify_item(self) -> None:
        """
        modify an item and save it
        """
        row = self.ui.items_list.currentRow()
        item_name = self.ui.items_list.currentItem().text()
        paras = {
            self.ui.name_lbl.text(): self.ui.modify_name_le.text(),
            "COM": self.ui.modify_com_cb.currentText(),
            "Address": self.ui.modify_i2c_le.text(),
            self.ui.extra_name1_lbl.text(): self.ui.extra1_le.text(),
            self.ui.extra_name2_lbl.text(): self.ui.extra2_le.text(),
            self.ui.extra_name3_lbl.text(): self.ui.extra3_le.text(),
            "Is_I2C": self.ui.modify_i2c_chb.isChecked(),
        }
        variable = [True, *self.modify_item_bool]
        all = [self.com_ports, *self.all_items]
        for name in all[self.modify_num]:
            if item_name != name:
                continue
            for index, (key, value) in enumerate(paras.items()):
                if not variable[index]:
                    continue
                if index == 2:
                    all[self.modify_num][name][key] = int(value)
                elif index == 3:
                    if name in self.liquid_pump_list:
                        all[self.modify_num][name][key[0:5]] = str(value)
                    elif (
                        name in self.ai_list and self.analog_type[name] == "ni"
                    ):
                        all[self.modify_num][name][key] = str(value)
                    else:
                        all[self.modify_num][name][key] = int(value)
                elif index in [4, 5]:
                    all[self.modify_num][name][key] = float(value)
                elif index == 6 and name in self.valve_list:
                    all[self.modify_num][name]["Wait for valve move"] = (
                        self.ui.modify_i2c_chb.isChecked()
                    )
                elif index == 6 and name in self.PS200_list:
                    all[self.modify_num][name]["is PS200"] = (
                        self.ui.modify_i2c_chb.isChecked()
                    )
                elif index == 6 and name in self.suv_list:
                    all[self.modify_num][name]["Wait for Trigger 1"] = (
                        self.ui.modify_i2c_chb.isChecked()
                    )
                elif index == 6 and name in self.liquid_pump_list:
                    all[self.modify_num][name]["Status"] = (
                        self.ui.modify_i2c_chb.isChecked()
                    )
                else:
                    all[self.modify_num][name][key] = value
            if "Name" in all[self.modify_num][name]:
                new_name = all[self.modify_num][name]["Name"]
                if new_name != name:
                    all[self.modify_num][new_name] = all[self.modify_num][name]
                    if name in self.analog_type:
                        self.analog_type[new_name] = self.analog_type[name]
                        del self.analog_type[name]
                    del all[self.modify_num][name]
            break
        self.save_json()
        self.open_file(self.config_file_path)
        item_name = self.ui.items_list.setCurrentRow(row)

    def delete_item(self) -> None:
        """
        delete an item
        """
        try:
            row = self.ui.items_list.currentRow()
            item_name = self.ui.items_list.currentItem().text()
            all = [self.com_ports, *self.all_items]
            for name in all[self.modify_num]:
                if item_name == name:
                    del all[self.modify_num][name]
                    break
            self.save_json()
            self.open_file(self.config_file_path)
            item_name = self.ui.items_list.setCurrentRow(row - 1)
            self.auto_arrange_icons()

        except Exception as e:
            log.error(e)

    def scan_com_port(self) -> None:
        """
        scan com port and generate com port list

        """
        self.get_com_ports = []
        ports = ps.comports()
        for port, desc, hwid in sorted(ports):
            self.get_com_ports.append(port)
        for i, com_name in enumerate(self.com_ports_list):
            self.comboxes[i].clear()
            self.comboxes[i].addItems(self.get_com_ports)
            if self.com_ports[com_name]["COM_port"] not in self.get_com_ports:
                self.com_ports[com_name]["COM_port"] = self.get_com_ports[0]
            self.comboxes[i].setCurrentText(
                self.com_ports[com_name]["COM_port"]
            )

    def get_com_port(self) -> None:
        """
        Get available COM port and add to drop down list
        """
        frames = [
            self.ui.com_sel_fram,
            self.ui.com_sel_fram_2,
            self.ui.com_sel_fram_3,
        ]
        self.comboxes = [
            self.ui.com_cb,
            self.ui.com_cb_2,
            self.ui.com_cb_3,
        ]
        lables = [
            self.ui.label_10,
            self.ui.label_11,
            self.ui.label_16,
        ]
        self.scan_com_port()
        for frame in frames:
            frame.setVisible(False)
        for i, com_name in enumerate(self.com_ports_list):
            frames[i].setVisible(True)
            lables[i].setText(com_name)

    @qtc.Slot(str, str)
    def show_msg(self, title: str, msg: str) -> None:
        """
        Show a message box.

        Parameters
        ----------
        title : str
            title of the message box
        msg : str
            message body of the message box
        """
        log.error(msg)
        QMessageBox.information(self, title, msg)

    def add_wait_to_list(self) -> None:
        """
        add a wait command to the method step
        """
        if self.ui.wait_time_input.text().replace(".", "").isdigit():
            item = QListWidgetItem()
            item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )
            item.setText(f"Wait for {self.ui.wait_time_input.text()} minutes")
            self.ui.method_step_Lw.addItem(item)
        else:
            QMessageBox.information(
                self,
                "Numbers only",
                "Please put numbers only!",
            )

    def add_logging_action_to_list(self) -> None:
        """
        add a logging command to the method step
        """
        item = QListWidgetItem()
        item.setFlags(
            qtc.Qt.ItemIsSelectable
            | qtc.Qt.ItemIsEditable
            | qtc.Qt.ItemIsDragEnabled
            | qtc.Qt.ItemIsUserCheckable
            | qtc.Qt.ItemIsEnabled
        )
        if self.ui.system_logging_cb.currentIndex() == 0:
            if self.ui.system_log_speed_le.text().replace(".", "").isdigit():
                item.setText(
                    "System logging "
                    + f"{self.ui.system_logging_cb.currentText()}"
                    + f" at {self.ui.system_log_speed_le.text()} "
                    + "sec/sample"
                )
            else:
                QMessageBox.information(
                    self,
                    "Numbers only",
                    "Please put numbers only for logging speed!",
                )
                return
        else:
            item.setText(
                "System logging " + self.ui.system_logging_cb.currentText()
            )
        self.ui.method_step_Lw.addItem(item)

    def add_uv_logging_action_to_list(self) -> None:
        """
        add a Fast logging command to the method step
        """
        item = QListWidgetItem()
        item.setFlags(
            qtc.Qt.ItemIsSelectable
            | qtc.Qt.ItemIsEditable
            | qtc.Qt.ItemIsDragEnabled
            | qtc.Qt.ItemIsUserCheckable
            | qtc.Qt.ItemIsEnabled
        )
        item.setText(
            "Fast logging "
            + f"{self.ui.uv_cb_3.currentText()} "
            + self.ui.uv_log_cb.currentText()
        )
        self.ui.method_step_Lw.addItem(item)

    def add_moving_valve_to_list(self) -> None:
        """
        add a valve movement command to the method step
        """
        item = QListWidgetItem()
        item.setFlags(
            qtc.Qt.ItemIsSelectable
            | qtc.Qt.ItemIsEditable
            | qtc.Qt.ItemIsDragEnabled
            | qtc.Qt.ItemIsUserCheckable
            | qtc.Qt.ItemIsEnabled
        )
        item.setText(
            f"Move {self.ui.valve_list_combo.currentText()} "
            + f"to position {self.ui.cb_valve_pos.currentText()} "
            + f"{self.ui.valve_mode_cb.currentText()}"
        )
        self.ui.method_step_Lw.addItem(item)

    def add_pump_run_to_list(self) -> None:
        """
        add a pump command to the method step
        """
        if (
            self.ui.flow_rate_input.text().replace(".", "").isdigit()
            and self.ui.volume_input.text().replace(".", "").isdigit()
        ):
            pump_act = self.ui.pump_combo.currentText()
            pump_name = self.ui.pump_list_combo.currentText()
            max_volume = self.liquid_pumps[pump_name]["Volume"]
            if (
                float(self.ui.flow_rate_input.text()) > 5000
                or float(self.ui.volume_input.text()) > max_volume
            ):
                QMessageBox.information(
                    self,
                    "Number out of range",
                    "flow rate should be less than 5000uL/min,"
                    + f"volume should be less than {max_volume}uL",
                )
            else:
                item = QListWidgetItem()
                item.setText(
                    f"{pump_act} "
                    + f"{pump_name} at "
                    + f"{self.ui.flow_rate_input.text()} uL/min for "
                    + f"{self.ui.volume_input.text()} uL"
                )
                item.setFlags(
                    qtc.Qt.ItemIsSelectable
                    | qtc.Qt.ItemIsEditable
                    | qtc.Qt.ItemIsDragEnabled
                    | qtc.Qt.ItemIsUserCheckable
                    | qtc.Qt.ItemIsEnabled
                )
                self.ui.method_step_Lw.addItem(item)
        else:
            QMessageBox.information(
                self,
                "Numbers only",
                "Please put numbers only!",
            )

    def add_home_pump_to_list(self) -> None:
        """
        add a pump command to the method step
        """
        pump_name = self.ui.pump_list_combo_2.currentText()
        if pump_name:
            item = QListWidgetItem()
            item.setText(f"Home {pump_name}")
            item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )
            self.ui.method_step_Lw.addItem(item)

    def add_degasser_to_list(self) -> None:
        """
        add a degasser command to the method step
        """
        vac_pump_name = self.ui.vacuum_list_combo.currentText()
        if self.ui.vac_level_le.text().replace(".", "").isdigit():
            item = QListWidgetItem()
            item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )
            item.setText(
                f"Set {vac_pump_name} at {self.ui.vac_level_le.text()} mmHg"
            )
            self.ui.method_step_Lw.addItem(item)
        else:
            QMessageBox.information(
                self,
                "Numbers only",
                "Please put numbers only!",
            )

    def add_uv_to_list(self) -> None:
        """
        add a UV command to the method step
        """
        uv_name = self.ui.uv_cb.currentText()
        uv_action_txt = self.ui.uv_action_cb.currentText()
        if uv_name and uv_action_txt:
            item = QListWidgetItem()
            item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )
            item.setText(f"{uv_action_txt} {uv_name}")
            self.ui.method_step_Lw.addItem(item)
        else:
            QMessageBox.information(
                self,
                "Numbers only",
                "Please put numbers only!",
            )

    def add_balance_uv_to_list(self) -> None:
        """
        add a UV command to the method step
        """
        uv_name = self.ui.uv_cb.currentText()
        if uv_name:
            item = QListWidgetItem()
            item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )
            item.setText(f"Balance {uv_name}")
            self.ui.method_step_Lw.addItem(item)
        else:
            QMessageBox.information(
                self,
                "Numbers only",
                "Please put numbers only!",
            )

    def add_cfp_action_to_list(self) -> None:
        """
        add a continuous flow pump command to the method step
        """
        if self.ui.cfp_flow_rate_le.text().replace(".", "").isdigit():
            flowrate = self.ui.cfp_flow_rate_le.text()
            cfp_name = self.ui.cfp_cb.currentText()
            item = QListWidgetItem()
            item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )
            item.setText(f"Run CFP {cfp_name} at {flowrate} uL/min")
            self.ui.method_step_Lw.addItem(item)
        else:
            QMessageBox.information(
                self,
                "Numbers only for flow rate",
                "Please put numbers only!",
            )

    def add_trigger_action_to_list(self) -> None:
        """
        add a trigger command to the method step
        """
        trigger_name = self.ui.trigger_cb.currentText()
        trigger_action = self.ui.trigger_action_cb.currentText()
        item = QListWidgetItem()
        item.setFlags(
            qtc.Qt.ItemIsSelectable
            | qtc.Qt.ItemIsEditable
            | qtc.Qt.ItemIsDragEnabled
            | qtc.Qt.ItemIsUserCheckable
            | qtc.Qt.ItemIsEnabled
        )
        item.setText(f"Trigger Send {trigger_name} {trigger_action} signal")
        self.ui.method_step_Lw.addItem(item)

    def add_svm_action_to_list(self) -> None:
        svm_name = self.ui.svm_list_cb.currentText()
        svm_action = self.ui.svm_action_cb.currentText()
        svm_ch = self.ui.svm_channel_cb.currentText()
        item = QListWidgetItem()
        item.setFlags(
            qtc.Qt.ItemIsSelectable
            | qtc.Qt.ItemIsEditable
            | qtc.Qt.ItemIsDragEnabled
            | qtc.Qt.ItemIsUserCheckable
            | qtc.Qt.ItemIsEnabled
        )
        item.setText(f"SVM {svm_name} {svm_action} channel {svm_ch}")
        self.ui.method_step_Lw.addItem(item)

    def add_method_to_list(self) -> None:
        """
        add a method to a sequence run list
        """
        highlighted_method = self.ui.add_to_method_lw.currentItem()
        highlighted_txt = highlighted_method.text()
        steps = self.list_methods[highlighted_txt]
        for step in steps:
            item = QListWidgetItem()
            item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )

            item.setText(f"{step}")
            self.ui.method_step_Lw.addItem(item)

    def del_fr_list(self) -> None:
        """
        delete a method from the sequence list
        """
        if self.ui.method_step_Lw.count() > 1:
            selected_items = self.ui.method_step_Lw.selectedItems()
            for cur_row in selected_items:
                self.ui.method_step_Lw.setCurrentItem(cur_row)
                cur_row_num = self.ui.method_step_Lw.currentRow()
                self.ui.method_step_Lw.takeItem(cur_row_num)
                self.ui.method_step_Lw.setCurrentRow(cur_row_num)
        else:
            self.del_all()

    def del_all(self) -> None:
        """
        clear the method list
        """
        self.ui.method_step_Lw.clear()

    def delete_sequence(self) -> None:
        """
        delete a sequence list
        """
        highlighted_seq = self.ui.avail_seq_lw.currentItem()
        highlighted_num = self.ui.avail_seq_lw.currentRow()
        if highlighted_seq:
            chosen_seq = highlighted_seq.text()
            if chosen_seq in self.list_sequences:
                self.list_sequences.pop(chosen_seq)
                self.save_method_json()
                self.update_sequence()
                if self.ui.avail_seq_lw.count() > highlighted_num:
                    self.ui.avail_seq_lw.setCurrentRow(highlighted_num)
                elif self.ui.avail_seq_lw.count() > 0:
                    self.ui.avail_seq_lw.setCurrentRow(0)
            else:
                self.update_sequence()
            self.show_sequence_list()

    def save_method(self) -> None:
        """
        save the method steps in method.json file
        """
        valid_step = True
        txt_data = []
        for x in range(self.ui.method_step_Lw.count()):
            step = self.ui.method_step_Lw.item(x).text()
            if self.step_check(step, x + 1):
                txt_data.append(step)
            else:
                self.ui.method_step_Lw.setCurrentRow(x)
                valid_step = False
                break
        if valid_step:
            name_default = ""
            name_ok = False
            while not name_ok:
                name_ok = True
                filename, _ = QInputDialog.getText(
                    None,
                    "Method Name",
                    "method name",
                    QLineEdit.Normal,
                    name_default,
                )
                name_default = filename
                for i, char in enumerate(filename):
                    if char in invalid_char:
                        name_ok = False
                        name_default = name_default.replace(char, "_")
                        break
                if not name_ok:
                    self.show_msg(
                        "Name Error",
                        f"NO {invalid_char} ALLOWED!  USE _ instead",
                    )

            if filename:
                method = {filename: txt_data}
                self.list_methods.update(method)
                self.save_method_json()
                self.update_method()
                highlighted_method = (
                    self.ui.avail_method_lw.findItems(
                        filename, qtc.Qt.MatchExactly
                    )
                )[0]
                self.ui.avail_method_lw.setCurrentItem(highlighted_method)
                self.method_step()

    def update_method(self) -> None:
        """
        update method list
        """
        if not self.running:
            self.read_method_json()
            self.ui.avail_method_lw.clear()
            self.ui.avail_method_lw_4.clear()
            self.ui.add_to_method_lw.clear()

            for key in sorted(self.list_methods):
                self.ui.avail_method_lw.addItem(key)
                self.ui.avail_method_lw_4.addItem(key)
                self.ui.add_to_method_lw.addItem(key)

    def update_sequence(self) -> None:
        """
        update sequence list
        """
        if not self.running:
            self.read_method_json()
            self.ui.avail_seq_lw.clear()

            for key in sorted(self.list_sequences):
                self.ui.avail_seq_lw.addItem(key)

    def method_step(self) -> None:
        """
        display method steps on GUI
        """
        self.ui.method_step_Lw.clear()
        highlighted_method = self.ui.avail_method_lw.currentItem()
        if highlighted_method:
            highlighted_txt = highlighted_method.text()

            if self.ui.avail_method_lw.count() != len(self.list_methods):
                self.update_method()

            if highlighted_txt in self.list_methods:
                highlighted_method = (
                    self.ui.avail_method_lw.findItems(
                        highlighted_txt, qtc.Qt.MatchExactly
                    )
                )[0]
                self.ui.avail_method_lw.setCurrentItem(highlighted_method)
            else:
                self.ui.avail_method_lw.setCurrentRow(0)
            if self.ui.avail_method_lw.count() > 0:
                highlighted_method = (
                    self.ui.avail_method_lw.currentItem().text()
                )
                steps = self.list_methods[highlighted_method]
                for step in steps:
                    item = QListWidgetItem()
                    item.setFlags(
                        qtc.Qt.ItemIsSelectable
                        | qtc.Qt.ItemIsEditable
                        | qtc.Qt.ItemIsDragEnabled
                        | qtc.Qt.ItemIsUserCheckable
                        | qtc.Qt.ItemIsEnabled
                    )
                    item.setText(f"{step}")
                    self.ui.method_step_Lw.addItem(item)

            self.ui.save_current_method_btn.setDisabled(False)
            self.ui.del_step_btn.setDisabled(False)
            self.ui.delete_method_btn.setDisabled(False)

    def show_run_method_step(self) -> None:
        """
        show method steps into the method list GUI
        """
        self.ui.frame_19.setVisible(False)
        self.ui.method_step_Lw_2.clear()
        if self.ui.avail_method_lw_4.currentItem():
            highlighted_method = self.ui.avail_method_lw_4.currentItem().text()
            steps = self.list_methods[highlighted_method]

            for step in steps:
                self.ui.method_step_Lw_2.addItem(step)
                if "logging" in step and self.ui.frame_19.isHidden():
                    self.ui.frame_19.setVisible(True)

    def save_current_method(self) -> None:
        """
        save steps in to the current highlighted method
        """
        valid_step = True
        row_number = self.ui.avail_method_lw.currentRow()
        highlighted_method = self.ui.avail_method_lw.currentItem()
        if highlighted_method:
            txt_data = []
            for x in range(self.ui.method_step_Lw.count()):
                step = self.ui.method_step_Lw.item(x).text()
                if self.step_check(step, x + 1):
                    txt_data.append(step)
                else:
                    valid_step = False
                    self.ui.method_step_Lw.setCurrentRow(x)
                    break
            if valid_step:
                method = {highlighted_method.text(): txt_data}
                self.list_methods.update(method)
                self.save_method_json()
                self.update_method()
                self.ui.avail_method_lw.setCurrentRow(row_number)
        else:
            self.save_method()

    def save_sequence(self, new: bool) -> None:
        """
        save method lists into a sequence
        """
        method_list = []
        length = self.ui.sequence_step_lw.count()
        for i in range(length):
            step = self.ui.sequence_step_lw.item(i).text()
            method_list.append(step)
            try:
                method_name = step.split(" ")[0]
                if len(step) > 2:
                    times = step.split(" ")[2]
                    if method_name not in self.list_methods:
                        QMessageBox.information(
                            self,
                            "Invalid method",
                            "Method not found!",
                        )
                        return
                    if not times.isnumeric():
                        QMessageBox.information(
                            self,
                            "Invalid number",
                            "run time needs to be a number!",
                        )
                        return
            except Exception as e:
                log.error(e)

        if new:
            self.chosen_sequence = ""
        if self.chosen_sequence != "":
            name_default = self.chosen_sequence
        else:
            name_default = " "
            name_ok = False
            while not name_ok:
                name_ok = True
                filename, _ = QInputDialog.getText(
                    None,
                    "Sequence Name",
                    "Sequence name",
                    QLineEdit.Normal,
                    name_default,
                )
                name_default = filename
                for i, char in enumerate(filename):
                    if char in invalid_char:
                        name_ok = False
                        name_default = name_default.replace(char, "_")
                if not name_ok:
                    self.show_msg(
                        "Name Error",
                        f"NO {invalid_char} ALLOWED!  USE _ instead",
                    )

        if name_default:
            seq = {name_default: method_list}
            self.list_sequences.update(seq)
            self.save_method_json()
            self.update_sequence()
            highlighted_method = (
                self.ui.avail_seq_lw.findItems(
                    name_default, qtc.Qt.MatchExactly
                )
            )[0]
            self.ui.avail_seq_lw.setCurrentItem(highlighted_method)
        else:
            QMessageBox.information(
                self,
                "Sequence name",
                "Need a name for the sequence!",
            )

    def step_check(self, step_line: str, num: int) -> bool:
        """
        check the step whether it meets certain format

        Parameters
        ----------
        step_line : str
            the step command
        num : int
            step number
        """
        words = step_line.split()
        if step_line.startswith(("Aspirate", "Dispense")):
            if "at" not in words or "uL/min" not in words or "uL" not in words:
                self.show_msg("Error", f"Check step {num}, missing words")
                return False
            index = words.index("at")
            pump = " ".join(words[1:index])
            if pump not in self.liquid_pump_list:
                self.show_msg("Pump name not found", f"Check step {num}")
                return False
            if not words[words.index("uL/min") - 1].isnumeric():
                self.show_msg(
                    "Check number", f"Check Flow Rate number in step {num}!"
                )
                return False
            if not words[words.index("uL") - 1].replace(".", "").isnumeric():
                self.show_msg(
                    "Check number", f"Check Volume number in step {num}!"
                )
                return False
            return True
        elif step_line.startswith("Home"):
            pump = " ".join(words[1:])
            if pump not in self.liquid_pump_list:
                self.show_msg("Pump name not found", f"Check step {num}")
                return False
            return True
        elif step_line.startswith("Wait"):
            if "for" not in words:
                self.show_msg("Error", f"Check step {num}, missing words")
                return False
            if not words[words.index("for") + 1].replace(".", "").isdigit():
                self.show_msg(
                    "Check number", f"Check wait time number in step {num}!"
                )
                return False
            if words[-1] not in [
                "minutes",
                "minute",
                "min",
                "mins",
                "seconds",
                "sec",
                "second",
                "secs",
            ]:
                self.show_msg("Check time", f"Check time unit in step {num}!")
                return False
            return True
        elif step_line.startswith("Move"):
            if "to" not in words or "position" not in words:
                self.show_msg("Error", f"Check step {num}, missing words")
                return False
            index = words.index("to")
            sel_valve_name = " ".join(words[1:index])
            pos_num = self.valves[sel_valve_name]["Total_pos"] + 1
            port_list = [f"{i}" for i in range(1, pos_num)]
            index = words.index("position")
            port = words[index + 1]
            if port not in port_list:
                self.show_msg(
                    "Port Not in list", f"Check step {num}, port not in list"
                )
                return False
            if len(words[index:]) > 2:  # noqa: SIM102
                if words[-1] not in valve_mode:
                    self.show_msg(
                        "valve direction missing",
                        f"Check step {num}, missing words",
                    )
                    return False
            return True
        elif step_line.startswith("System logging"):
            on_off = words[words.index("logging") + 1]
            if on_off in ["Start", "End"]:
                if on_off == "Start":
                    index1 = words.index("at")
                    index2 = words.index("sec/sample")
                    speed = " ".join(words[index1 + 1 : index2])
                    if not speed.replace(".", "").isnumeric():
                        self.show_msg(
                            "Check number",
                            f"Check Volume number in step {num}!",
                        )
                        return False
                return True
            else:
                self.show_msg("Check logging step", f"Check step {num} text")
                return False
        elif step_line.startswith("Fast logging"):
            uv_sel_name = " ".join(words[2:-1])
            if uv_sel_name not in (
                self.uv_list + self.suv_list + self.PS200_list + self.ai_list
            ):
                self.show_msg("Name not found", f"Check step {num}")
                return False
            on_off = words[-1]
            if on_off in ["Start", "End"]:
                return True
            else:
                self.show_msg("Check logging step", f"Check step {num} text")
                return False
        elif step_line.startswith("Set"):
            if "at" not in words:
                self.show_msg("Error", f"Check step {num}, missing words")
                return False
            index = words.index("at")
            vac_pump_sel_name = " ".join(words[1:index])
            if vac_pump_sel_name not in self.degasser_list:
                self.show_msg("Degasser name not found", f"Check step {num}")
                return False
            if not words[words.index("mmHg") - 1].isnumeric():
                self.show_msg(
                    "Check number", f"Check Flow Rate number in step {num}!"
                )
                return False
            return True
        elif step_line.startswith("Turn"):
            action_word = words[1]
            uv_sel_name = " ".join(words[2:])
            if action_word not in ["ON", "OFF"]:
                self.show_msg("Missing on/off action", f"Check step {num}")
                return False
            if uv_sel_name not in self.uv_list + self.suv_list:
                self.show_msg(
                    "UV detector name not found", f"Check step {num}"
                )
                return False
            return True
        elif step_line.startswith("Balance"):
            uv_sel_name = " ".join(words[1:])
            if uv_sel_name not in self.uv_list + self.suv_list:
                self.show_msg(
                    "UV detector name not found", f"Check step {num}"
                )
                return False
            return True
        elif step_line.startswith("Run"):
            if "CFP" not in words or "at" not in words:
                self.show_msg("Error", f"Check step {num}, missing words")
                return False
            name_index = words.index("CFP")
            flowrate_index = words.index("at")
            cfp_sel_name = " ".join(words[name_index + 1 : flowrate_index])
            flowrate = " ".join(words[flowrate_index + 1 : -1])
            if cfp_sel_name not in self.cfp_list:
                self.show_msg("CFP name not found", f"Check step {num}")
                return False
            if not flowrate.isnumeric():
                self.show_msg(
                    "Check number", f"Check Flow Rate number in step {num}!"
                )
                return False
            return True
        elif "Trigger" in words:
            trigger_name = " ".join(words[2:-2])
            if trigger_name not in self.trigger_list:
                self.show_msg(
                    "Trigger name not exist",
                    f"Check step {num}! Trigger name not exist",
                )
                return False
            trigger_action = words[-2]
            if trigger_action not in ["Trigger", "ON", "OFF"]:
                self.show_msg(
                    "Trigger action not recognized",
                    f"Check step {num}! Trigger action not recognized",
                )
                return False
            return True
        elif "SVM" in words:
            svm_name = words[1]
            svm_action = words[2]
            svm_cha = words[-1]
            if svm_name not in self.svm_list:
                self.show_msg(
                    "Cannot operate offline component",
                    f"Check step {num}! Component is offline",
                )
                return False
            if svm_action not in ["energize", "de-energize"]:
                self.show_msg(
                    "Third word should be an action",
                    f"Check step {num}!",
                )
                return False
            if not svm_cha.isnumeric():
                self.show_msg(
                    "channel should be an integer",
                    f"Check step {num}!",
                )
                return False
            if not (int(svm_cha) > 0 & int(svm_cha) < 11):
                self.show_msg(
                    "channel should be an integer between 1 and 10",
                    f"Check step {num}!",
                )
                return False
            return True
        else:
            self.show_msg("Check step", f"Please check step {num} text")
            return False

    def delete_method(self) -> None:
        """
        delete the highlighted method
        """
        highlighted_method = self.ui.avail_method_lw.currentItem()
        highlighted_num = self.ui.avail_method_lw.currentRow()
        if highlighted_method:
            chosen_method = highlighted_method.text()
            if chosen_method in self.list_methods:
                delete_item = True
                for key, seq in self.list_sequences.items():
                    for line in seq:
                        if chosen_method == line:
                            del_method = QMessageBox.question(
                                self,
                                f"Method in Sequences {key}",
                                "Are you sure that you want to delete?",
                                QMessageBox.Yes | QMessageBox.No,
                            )
                            if del_method == QMessageBox.No:
                                delete_item = False
                            break
                    if not delete_item:
                        break
                if delete_item:
                    self.list_methods.pop(chosen_method)
                    for seq in self.list_sequences:
                        if chosen_method in self.list_sequences[seq]:
                            self.list_sequences[seq] = [
                                line
                                for line in self.list_sequences[seq]
                                if line != chosen_method
                            ]
                    self.save_method_json()
                    self.update_method()
                    if self.ui.avail_method_lw.count() > highlighted_num:
                        self.ui.avail_method_lw.setCurrentRow(highlighted_num)
                    elif self.ui.avail_method_lw.count() > 0:
                        self.ui.avail_method_lw.setCurrentRow(0)
            else:
                self.update_method()
            self.method_step()

    def show_method(self) -> None:
        """
        match method from two listwidgets
        """
        if self.ui.sequence_step_lw.currentItem():
            chosen_method = self.ui.sequence_step_lw.currentItem().text()
            chosen_method = chosen_method.split(" ")[0]
            item = self.ui.avail_method_lw_4.findItems(
                chosen_method, qtc.Qt.MatchExactly
            )[0]
            self.ui.avail_method_lw_4.setCurrentItem(item)

    def show_sequence_list(self) -> None:
        """
        match sequence from two listwidgets
        """
        self.ui.sequence_step_lw.clear()
        highlighted_seq = self.ui.avail_seq_lw.currentItem()
        if highlighted_seq:
            self.chosen_sequence = highlighted_seq.text()
            if self.ui.avail_seq_lw.count() != len(self.list_sequences):
                self.update_sequence()
            if self.chosen_sequence in self.list_sequences:
                highlighted_seq = (
                    self.ui.avail_seq_lw.findItems(
                        self.chosen_sequence, qtc.Qt.MatchExactly
                    )
                )[0]
                self.ui.avail_seq_lw.setCurrentItem(highlighted_seq)
            else:
                self.ui.avail_seq_lw.setCurrentItem(-1)
            methods = self.list_sequences[self.chosen_sequence]
            for method in methods:
                item = QListWidgetItem()
                item.setFlags(
                    qtc.Qt.ItemIsSelectable
                    | qtc.Qt.ItemIsEditable
                    | qtc.Qt.ItemIsDragEnabled
                    | qtc.Qt.ItemIsUserCheckable
                    | qtc.Qt.ItemIsEnabled
                )
                item.setText(f"{method}")
                self.ui.sequence_step_lw.addItem(item)
            self.ui.sequence_step_lw.setCurrentRow(0)

    @qtc.Slot(list)
    def listview_update(self, position: list) -> None:
        """
        update the highlighted item on method/step listwidgets

        Parameters
        ----------
        position : list
            [cycle number, method number, step number, is_full_run]
        """
        if position[3]:
            self.ui.sequence_step_lw.clearSelection()
            self.ui.sequence_step_lw.setCurrentRow(position[1])
            self.ui.method_step_Lw_2.clearSelection()
            self.ui.method_step_Lw_2.setCurrentRow(position[2])
            method = self.ui.avail_method_lw_4.currentItem().text()
            self.ui.statusBar.showMessage(
                f"Running method: {method}-{position[6]} time: "
                + f"(step{position[2] + 1}/{self.ui.method_step_Lw_2.count()})"
                + f" for cycle {position[0] + 1}"
            )
        else:
            if position[4]:
                self.ui.method_step_Lw.clearSelection()
                self.ui.method_step_Lw.setCurrentRow(position[5][0])
                method = "quick method"
                total_steps = position[5][1]
            else:
                self.ui.method_step_Lw_2.clearSelection()
                self.ui.method_step_Lw_2.setCurrentRow(position[2])
                method = self.ui.avail_method_lw_4.currentItem().text()
                total_steps = self.ui.method_step_Lw_2.count()
            self.ui.statusBar.showMessage(
                f"Running method: {method}: "
                + f"(step{position[2] + 1}/{total_steps}) "
            )

    def generate_quick_run(self) -> None:
        """
        generate a quick run based on selections
        """
        self.log_file = False
        seqlist = []
        log.info("Start single method run ")
        self.file_name = "Quick_Test"
        unsorted_selected_index = self.ui.method_step_Lw.selectedIndexes()
        selected_index = sorted(unsorted_selected_index, key=lambda x: x.row())
        selected_num = [index.row() for index in selected_index]
        selected_item = [index.data() for index in selected_index]
        if len(selected_num) > 0:
            log_file = False
            for x, step in enumerate(selected_item):
                if self.step_check(step, selected_num[x] + 1):
                    seqlist.append(step)
                    if "logging" in step:
                        log_file = True
                        if "System" in step:
                            self.system_log_sig = True
                else:
                    self.ui.method_step_Lw.setCurrentItem(step)
                    return
            if log_file:
                self.filename_generate(self.file_name)
            self.sequence_generated.emit(
                1, [["quick"]], [[seqlist]], False, True, selected_num, [1]
            )
            self.ui.avail_seq_lw.selectionModel().clear()
            self.ui.avail_seq_lw.selectionModel().clear()
        else:
            QMessageBox.information(
                self, "No line is chosen", "Please choose line to run!"
            )

    def generate_single_run(self) -> None:
        """
        function to generate a single method run
        """
        self.log_file = False
        seqlist = []
        log.info("Start single method run ")
        if self.ui.method_step_Lw_2.count() > 0:
            method_index = self.ui.avail_method_lw_4.currentIndex()
            method = self.ui.avail_method_lw_4.currentItem().text()
            log_file = False
            for x in range(self.ui.method_step_Lw_2.count()):
                step = self.ui.method_step_Lw_2.item(x).text()
                if self.step_check(step, x + 1):
                    seqlist.append(step)
                    if "logging" in step:
                        log_file = True
                        if "System" in step:
                            self.system_log_sig = True
                else:
                    self.ui.method_step_Lw_2.setCurrentRow(x)
                    return
            if log_file:
                self.file_name = self.ui.lineEdit.text()
                if not self.file_name:
                    QMessageBox.information(
                        self,
                        "No File name",
                        "Please add a file name to save data!",
                    )
                    log_file = False
                else:
                    self.filename_generate(self.file_name)
                    self.sequence_generated.emit(
                        1, [[method]], [[seqlist]], False, False, [], [1]
                    )
            else:
                self.sequence_generated.emit(
                    1, [[method]], [[seqlist]], False, False, [], [1]
                )
            self.ui.avail_seq_lw.selectionModel().clear()
            self.ui.avail_seq_lw.selectionModel().clear()
            self.ui.avail_method_lw_4.setCurrentIndex(method_index)

        else:
            QMessageBox.information(
                self, "No method is chosen", "Please choose a method to run!"
            )

    def generate_from_list_run(self) -> None:
        """
        function to generate a sequence run
        """
        try:
            runlist = []
            seqlist = []
            method_run_times = []
            log.info("Start sequence run")
            self.log_file = False
            count_num = 0
            if not self.ui.avail_seq_lw.currentItem():
                QMessageBox.information(
                    self,
                    "No Sequence is chosen",
                    "Please add a sequence list to run!",
                )
                return
            if self.ui.sequence_step_lw.count() > 0:
                runlist.append([])
                seqlist.append([])
                cycle_num = int(self.ui.run_times.text())
                for x in range(self.ui.sequence_step_lw.count()):
                    method_name = (
                        self.ui.sequence_step_lw.item(x).text().split(" ")
                    )
                    method = method_name[0]
                    if len(method_name) > 3:
                        method_run_times.append(int(method_name[2]))
                    else:
                        method_run_times.append(1)
                    runlist[count_num].append(method)
                    if method not in self.list_methods:
                        QMessageBox.information(
                            self,
                            "Method Error",
                            "Method Error! Not in Method list",
                        )
                        return
                    else:
                        for num, step in enumerate(self.list_methods[method]):
                            if not self.step_check(step, num + 1):
                                self.show_msg(
                                    "Check Method",
                                    f"Check step {num + 1} of {method}",
                                )
                                self.ui.sequence_step_lw.setCurrentRow(x)
                                self.ui.method_step_Lw.setCurrentRow(num)
                                break
                            if "logging" in step:
                                self.log_file = True
                                if "System" in step:
                                    self.system_log_sig = True
                        seqlist[count_num].append(self.list_methods[method])
                count_num += 1
            if self.log_file:
                self.running_list_name = (
                    self.ui.avail_seq_lw.currentItem().text()
                )
                # self.filename_generate(self.running_list_name)
            self.sequence_generated.emit(
                cycle_num, runlist, seqlist, True, False, [], method_run_times
            )
        except Exception as e:
            log.error(e)

    @qtc.Slot(str)
    def status_bar_update(self, status_update: str) -> None:
        """
        stats bar update with the message of status_update

        Parameters
        ----------
        status_update : str
            message need to be shown
        """
        self.ui.statusBar.showMessage(status_update)

    @qtc.Slot(bool)
    def run_start_sig(self, sig: bool) -> None:
        """
        change status of buttons if a run starts/ends

        Parameters
        ----------
        sig : bool
            True: a run starts
            False: a run ends
        """
        if sig:
            self.btn_status_running()
            self.start_time2 = time.time()
            self.running = True

        else:
            self.btn_status_ready()
            # self.start_logging_on_off(False)
            self.running = False

    def add_to_run_list(self) -> None:
        """
        add a method to full run list
        """
        for item in self.ui.avail_method_lw_4.selectedItems():
            highlighted_method = item.text()
            method_item = QListWidgetItem()
            method_item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )
            method_item.setText(f"{highlighted_method} - 1 times")
            self.ui.sequence_step_lw.addItem(method_item)
        # self.ui.run_list_lw.addItem(highlighted_method)

    def delete_from_full_run(self, num) -> None:
        """
        delete a method from full run list
        """
        if self.ui.sequence_step_lw.count() > 1:
            selected_items = self.ui.sequence_step_lw.selectedItems()
            for cur_row in selected_items:
                self.ui.sequence_step_lw.setCurrentItem(cur_row)
                cur_row_num = self.ui.sequence_step_lw.currentRow()
                self.ui.sequence_step_lw.takeItem(cur_row_num)

    def set_folder(self) -> None:
        """
        set folder to selected folder
        """
        select_folder = QFileDialog.getExistingDirectory(
            self.ui.set_project_name_btn, "Select folder", self.RESULT_PATH
        )
        if select_folder:
            head_tail = (select_folder).split("/")
            self.project_name = f"{head_tail[-1]}"
            self.ui.project_name_le.setText(self.project_name)
            self.RESULTS_PATH = select_folder
            dir = self.RESULTS_PATH.replace("\\", "/").split("/")[-2:]
            dir = "\\".join(dir)
            self.ui.label_25.setText(f"{dir}\\")
            os.makedirs(self.RESULTS_PATH, exist_ok=True)
            self.history_plot_window.folder_path = self.RESULTS_PATH
        self.save_json()

    def show_filename(self, file_name: str) -> None:
        """
        generate a file name for saving data.  If a number is
        giving, check whether it exists.  if it exists, add 1 to counter
        and add to file name.  behind the counter, it also add the datetime

        Parameters
        ----------
        file_name : str
            given a file name
        """
        self.ui.lineEdit.setText(file_name)
        if file_name != "":
            self.ui.label_24.setText(self.filename_last)
        else:
            self.ui.label_24.setText("-data.csv")
        log.info(f"data saved in {self.run_filename}")

    def initilize_method_dev(self) -> None:
        """
        initialize the UI for method devlopment
        """
        try:
            self.ui.method_step_Lw.clear()
            self.ui.pump_list_combo.clear()
            self.ui.pump_list_combo.addItems(self.liquid_pump_list)
            self.ui.pump_list_combo_2.clear()
            self.ui.pump_list_combo_2.addItems(self.liquid_pump_list)
            self.ui.valve_list_combo.clear()
            self.ui.valve_list_combo.addItems(self.valve_list)
            self.ui.vacuum_list_combo.clear()
            self.ui.vacuum_list_combo.addItems(self.degasser_list)
            self.ui.uv_cb.clear()
            self.ui.uv_cb.addItems(self.uv_list + self.suv_list)
            self.ui.uv_cb_2.clear()
            self.ui.uv_cb_2.addItems(self.uv_list + self.suv_list)
            self.ui.uv_cb_3.clear()
            self.ui.uv_cb_3.addItems(
                self.uv_list + self.suv_list + self.PS200_list + self.ai_list
            )
            self.ui.cfp_cb.clear()
            self.ui.cfp_cb.addItems(self.cfp_list)
            self.ui.uv_action_cb.clear()
            self.ui.uv_action_cb.addItems(["Turn ON", "Turn OFF"])
            self.ui.trigger_cb.clear()
            self.ui.trigger_cb.addItems(self.trigger_list)
            self.ui.trigger_action_cb.clear()
            self.ui.trigger_action_cb.addItems(["Trigger", "ON", "OFF"])
            self.ui.svm_list_cb.clear()
            self.ui.svm_list_cb.addItems(self.svm_list)
            self.ui.svm_action_cb.clear()
            self.ui.svm_action_cb.addItems(["energize", "de-energize"])
            self.ui.svm_channel_cb.clear()
            self.ui.svm_channel_cb.addItems([f"{i}" for i in range(1, 11)])
            if len(self.liquid_pump_list) == 0:
                self.ui.frame_35.setVisible(False)
                self.ui.line_21.setVisible(False)
            else:
                self.ui.frame_35.setVisible(True)
                self.ui.line_21.setVisible(True)
            if len(self.degasser_list) == 0:
                self.ui.frame_86.setVisible(False)
                self.ui.line_8.setVisible(False)
            else:
                self.ui.frame_86.setVisible(True)
                self.ui.line_8.setVisible(True)
            if len(self.valve_list) == 0:
                self.ui.frame_45.setVisible(False)
                self.ui.line_2.setVisible(False)
            else:
                self.ui.frame_45.setVisible(True)
                self.ui.line_2.setVisible(True)
            if len(self.uv_list + self.suv_list) == 0:
                self.ui.frame_34.setVisible(False)
                self.ui.line_4.setVisible(False)
            else:
                self.ui.frame_34.setVisible(True)
                self.ui.line_4.setVisible(True)
            if len(self.cfp_list) == 0:
                self.ui.line_20.setVisible(False)
                self.ui.frame_38.setVisible(False)
            else:
                self.ui.line_20.setVisible(True)
                self.ui.frame_38.setVisible(True)
            if len(self.trigger_list) == 0:
                self.ui.line_22.setVisible(False)
                self.ui.frame_42.setVisible(False)
            else:
                self.ui.line_22.setVisible(True)
                self.ui.frame_42.setVisible(True)
            if len(self.svm_list) == 0:
                self.ui.line_25.setVisible(False)
                self.ui.frame_41.setVisible(False)
            else:
                self.ui.line_25.setVisible(True)
                self.ui.frame_41.setVisible(True)
            if (
                len(
                    [
                        signal
                        for sig_list in self.signal_list
                        for signal in sig_list
                    ]
                )
                == 0
            ):
                self.ui.line_3.setVisible(False)
                self.ui.frame_40.setVisible(False)
                self.ui.log_system_data_btn.setVisible(False)
            else:
                self.ui.line_3.setVisible(True)
                self.ui.frame_40.setVisible(True)
                self.ui.log_system_data_btn.setVisible(True)
        except Exception as e:
            log.error(e)

    def show_tooltip(self) -> None:
        """
        showing method steps when a method is highlighted
        """
        text = ""
        highlighted_txt = self.ui.add_to_method_lw.currentItem().text()
        steps = self.list_methods[highlighted_txt]
        for step in steps:
            text += f"{step}\n"
        QToolTip.showText(QCursor.pos(), text, msecShowTime=10000)
        self.ui.add_to_method_lw.setToolTip(text)

    def filename_verify(self, line_edit: str) -> bool:
        """
        check the file name is correct

        Args:
            name (str): name to check
        """
        name = eval(line_edit).text()
        for char in name:
            if char == " ":
                self.show_msg("Name Error", "NO SPACE ALLOWED!  USE _ instead")
                eval(line_edit).setText(name[:-1])
                return
            elif char == "-":
                self.show_msg("Name Error", "NO - ALLOWED!  USE _ instead")
                eval(line_edit).setText(name[:-1])
                return
            elif char in invalid_char:
                self.show_msg(
                    "Name Error", f"NO {invalid_char} ALLOWED!  USE _ instead"
                )
                eval(line_edit).setText(name[:-1])
                return

    def clear_sequence(self) -> None:
        """
        clear sequence build listwidget
        """
        # self.ui.avail_seq_lw.clearSelection()
        self.ui.avail_seq_lw.selectionModel().clear()
        self.ui.avail_seq_lw.selectionModel().clear()
        self.ui.sequence_step_lw.clear()
        self.chosen_sequence = ""

    def archive_method(self) -> None:
        """
        move the method to archive method file
        """
        highlighted_method = self.ui.avail_method_lw.currentItem()
        highlighted_num = self.ui.avail_method_lw.currentRow()
        if highlighted_method:
            chosen_method = highlighted_method.text()
            if chosen_method in self.list_methods:
                delete_item = True
                for key, seq in self.list_sequences.items():
                    for line in seq:
                        if chosen_method == line:
                            del_method = QMessageBox.question(
                                self,
                                f"Method in Sequences {key}",
                                "Are you sure that you want to archive it?",
                                QMessageBox.Yes | QMessageBox.No,
                            )
                            if del_method == QMessageBox.No:
                                delete_item = False
                            break
                    if not delete_item:
                        break
                if delete_item:
                    archive_file = self.method_file_path.replace(
                        "methods", "methods_archive"
                    )
                    if not os.path.isfile(archive_file):
                        data = {}
                        data["method"] = {}
                        with open(archive_file, "w", encoding="utf-8") as f:
                            json.dump(data, f, indent=2)
                    with open(archive_file, "r", encoding="utf-8") as f:
                        method_conf = json.load(f)["method"]
                    method = self.list_methods[chosen_method]
                    method_conf.update({chosen_method: method})
                    with open(archive_file, "w", encoding="utf-8") as f:
                        data = {}
                        data["method"] = method_conf
                        json.dump(data, f, indent=2)
                    self.list_methods.pop(chosen_method)
                    for seq in self.list_sequences:
                        if chosen_method in self.list_sequences[seq]:
                            self.list_sequences[seq] = [
                                line
                                for line in self.list_sequences[seq]
                                if line != chosen_method
                            ]
                    self.save_method_json()
                    self.update_method()
                    if self.ui.avail_method_lw.count() > highlighted_num:
                        self.ui.avail_method_lw.setCurrentRow(highlighted_num)
                    elif self.ui.avail_method_lw.count() > 0:
                        self.ui.avail_method_lw.setCurrentRow(0)
            else:
                self.update_method()
            self.method_step()

    def import_method(self) -> None:
        """
        open import method window
        import method from a method file
        """
        self.import_method_window.file_loc = self.method_file_path
        self.import_method_window.show()

    def update_after_import(self, im_method: dict) -> None:
        """
        update method list after import and close import window

        Args:
            im_method (dict): imported methods
        """
        if im_method:
            for name, steps in im_method.items():
                if name not in self.list_methods:
                    self.list_methods.update({name: steps})
            self.save_method_json()
            self.update_method()
        self.import_method_window.close()

    def update_svm_status(self) -> None:
        """
        update svm channel infomation
        """
        try:
            for svm_board in self.svm_list:
                svm_sta_list = self.svms[svm_board]["Status"]
                svm_list_status = [f"{a}" for a in svm_sta_list]
                first_part = svm_list_status[0:5]
                second_part = svm_list_status[5:]
                status_list1 = " ".join(first_part)
                status_list2 = " ".join(second_part)
                status_list = f"{status_list1}\n{status_list2}"
                self.items[svm_board].set_status(status_list)
        except Exception as e:
            log.error(e)

    def show_context_menu(self, pos) -> None:
        """
        show context menu
        """
        menu = QMenu()
        if self.ui.method_step_Lw.selectedItems():
            action1 = menu.addAction("Copy selected lines")
            action1.triggered.connect(self.copy_lines)
            if len(self.copy_items) > 0:
                action3 = menu.addAction("Insert before selected row")
                action3.triggered.connect(self.insert_lines_before)
                action2 = menu.addAction("Insert after selected row")
                action2.triggered.connect(self.insert_lines_after)

        menu.exec(self.ui.method_step_Lw.mapToGlobal(pos))

    def copy_lines(self) -> None:
        """
        copy the selected items in the list
        """
        self.copy_items = self.ui.method_step_Lw.selectedItems()

    def insert_lines_after(self) -> None:
        """
        insert copied lines after highlighted line
        """
        current_row = self.ui.method_step_Lw.currentRow()
        for item in self.copy_items:
            insert_item = QListWidgetItem()
            insert_item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )
            insert_item.setText(item.text())
            self.ui.method_step_Lw.insertItem(current_row + 1, insert_item)
            current_row += 1

    def insert_lines_before(self) -> None:
        """
        insert copied lines before highlighted line
        """
        current_row = self.ui.method_step_Lw.currentRow()
        for item in self.copy_items:
            insert_item = QListWidgetItem()
            insert_item.setFlags(
                qtc.Qt.ItemIsSelectable
                | qtc.Qt.ItemIsEditable
                | qtc.Qt.ItemIsDragEnabled
                | qtc.Qt.ItemIsUserCheckable
                | qtc.Qt.ItemIsEnabled
            )
            insert_item.setText(item.text())
            self.ui.method_step_Lw.insertItem(current_row, insert_item)
            current_row += 1

    def show_pump_context_menu(self, pos):
        # if not self.Conn_Flag:
        #     return
        menu = QMenu()
        pos1 = self.ui.system_view.mapToScene(pos)
        number_per_row = (self.ui.system_view.width() - 10) // 220
        row = pos1.y() // 220
        column = pos1.x() // 220
        part_index = int(row * number_per_row + column)
        part_name = self.item_list[part_index]
        if part_name in self.cfp_list:
            action1 = menu.addAction("Change pumps setting")
            action1.triggered.connect(lambda: self.config_cfp_pump(part_name))
            menu.exec(self.ui.system_view.mapToGlobal(pos))
        # elif part_name in self.liquid_pump_list:
        #     action1 = menu.addAction("Change pump setting")
        #     action1.triggered.connect(
        #         lambda: self.config_liquid_pump(part_name)
        #     )
        #     menu.exec(self.ui.system_view.mapToGlobal(pos))

    def config_liquid_pump(self, pump_name):

        pass

    def config_cfp_pump(self, pump_name):

        self.cfp_window = cfp_config(pump_name)
        self.cfp_window.show()
        self.cfp_window.activateWindow()
        self.cfp_window.raise_()
