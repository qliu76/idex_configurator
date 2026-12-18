import logging
import sys

from PySide6.QtWidgets import QApplication, QWidget

from .cfp_config_ui import Ui_Continuous_flow

log = logging.getLogger(__name__)


class cfp_config(QWidget, Ui_Continuous_flow):
    """
    class to setup continuous flow pumps
    """

    def __init__(self, cfp: str | None) -> None:
        super().__init__()
        self.ui = Ui_Continuous_flow()
        self.ui.setupUi(self)
        self.setWindowTitle("Configurate Continuous Flow Pump setting")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    MainWindow = Ui_Continuous_flow()
    window = cfp_config()
    window.show()
    # MainWindow.setWindowTitle("S")

    sys.exit(app.exec())
