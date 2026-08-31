import logging
import sys

from PySide6.QtWidgets import QApplication, QWidget

from model import Hardware

from .led_config_ui import Ui_Form

log = logging.getLogger(__name__)


class led_config(Hardware, QWidget, Ui_Form):
    """
    class to setup UV detector
    """

    def __init__(self, uv_name: list) -> None:
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setWindowTitle("Configurate UV setting")

        self.uv_name_list = uv_name
        self.ui.led_off_btn.setDisabled(True)
        self.ui.led_on_btn.setDisabled(False)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    MainWindow = Ui_Form()
    window = led_config()
    window.show()
    # MainWindow.setWindowTitle("S")

    sys.exit(app.exec())
