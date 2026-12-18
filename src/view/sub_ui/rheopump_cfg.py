import logging
import sys

from PySide6.QtWidgets import QApplication, QWidget

from .rheopump_cfg_ui import Ui_rheopump

log = logging.getLogger(__name__)


class rheopump_config(QWidget, Ui_rheopump):
    """
    class to setup UV detector
    """

    def __init__(self) -> None:
        super().__init__()
        self.ui = Ui_rheopump()
        self.ui.setupUi(self)
        self.setWindowTitle("Configurate HTRS pump")
        self.step_mode = {
            0: "Step Mode",
            1: "Full step",
            2: "Half step",
            4: "1/4 step",
            8: "1/8 step",
        }
        self.sensor_position = {0: "Sensor Position", 1: "Top", 2: "Bottom"}

        self.ui.pump_step_cb.addItems(self.step_mode.values())
        self.ui.sensor_pos_cb.addItems(self.sensor_position.values())

    def show_setting(self, current_value_list: list) -> None:

        self.ui.pump_v_lbl.setText(str(current_value_list[0]))
        self.ui.pump_stroke_lbl.setText(str(current_value_list[1]))
        self.ui.pump_sensor_pos_lbl.setText(
            self.sensor_position[current_value_list[2] + 1]
        )
        self.ui.pump_current_lbl.setText(str(current_value_list[3]))
        self.ui.pump_step_mode_lbl.setText(
            self.step_mode[current_value_list[4]]
        )

    def get_new_setting(self) -> list:
        try:
            volume = (
                0
                if (self.ui.pump_v_le.text() == "")
                else (int(self.ui.pump_v_le.text()))
            )
            stroke = (
                (int(self.ui.pump_stroke_le.text()))
                if (self.ui.pump_stroke_le.text() != "")
                else 0
            )
            mode = list(self.step_mode.keys())[
                int(self.ui.pump_step_cb.currentIndex())
            ]
            sensor = int(self.ui.sensor_pos_cb.currentIndex())
            current = (
                (int(self.ui.pump_current_le.text()))
                if (self.ui.pump_current_le.text() != "")
                else 0
            )
            return (volume, stroke, sensor, current, mode)
        except Exception as e:
            log.error(e)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    MainWindow = Ui_rheopump()
    window = rheopump_config()
    window.show()
    # MainWindow.setWindowTitle("S")

    sys.exit(app.exec())
