import logging
import sys

from PySide6.QtWidgets import QApplication, QWidget

from model import Hardware

from .cfp_config_ui import Ui_Continuous_flow

log = logging.getLogger(__name__)


class cfp_config(Hardware, QWidget, Ui_Continuous_flow):
    """
    class to setup UV detector
    """

    def __init__(self, cfp: str | None) -> None:
        super().__init__()
        self.ui = Ui_Continuous_flow()
        self.ui.setupUi(self)
        self.setWindowTitle("Configurate Continuous Flow Pump setting")
        if cfp is not None:
            self.ui.cfp_list_cb.addItems(self.cfp_list)
            self.ui.cfp_list_cb.setCurrentText(cfp)
            self.cfp_pump = self.running_cfps[cfp]

            self.ui.cfp_list_cb.currentIndexChanged.connect(self.show_setting)
            self.ui.get_setting_btn.connect(self.show_setting)
            self.ui.set_setting_btn.connect(self.set_setting)

    def show_setting(self):
        cfp = self.ui.cfp_list_cb.currentText()
        self.cfp_pump = self.running_cfps[cfp]
        self.fast_speed = self.cfp_pump.get_pump_fast_speed()
        self.pump1_overlap = self.cfp_pump.get_pump_overlap1()
        self.pump2_overlap = self.cfp_pump.get_pump_overlap2()

        self.ui.fast_speed_lbl.setText(str(self.fast_speed))
        self.ui.pump1_overlap_lbl.setText(str(self.pump1_overlap))
        self.ui.pump2_overlap_lbl.setText(str(self.pump2_overlap))

    def set_setting(self):
        cfp = self.ui.cfp_list_cb.currentText()
        self.cfp_pump = self.running_cfps[cfp]
        new_fast_speed = int(self.ui.fast_speed_le.text())
        pump_overlap1 = int(self.ui.pump1_overlap_le.text())
        pump_overlap2 = int(self.ui.pump2_overlap_le.text())
        if new_fast_speed != self.fast_speed:
            self.fast_speed = new_fast_speed
            self.cfp_pump.set_pump_fast_speed(new_fast_speed)
        if pump_overlap1 != self.pump1_overlap:
            self.pump1_overlap = pump_overlap1
            self.cfp_pump.set_pump_overlap1(pump_overlap1)
        if pump_overlap2 != self.pump2_overlap:
            self.pump2_overlap = pump_overlap2
            self.cfp_pump.set_pump_overlap2(pump_overlap2)
        self.show_setting()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    MainWindow = Ui_Continuous_flow()
    window = cfp_config()
    window.show()
    # MainWindow.setWindowTitle("S")

    sys.exit(app.exec())
