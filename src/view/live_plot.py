from PySide6.QtWidgets import (
    QWidget,
    QApplication
)
import PySide6.QtCore as qtc
import sys

from .live_plot_ui import Ui_Form
from shared import Plot_fig


class plot_data_live(QWidget, Ui_Form):
    def __init__(self, p_list, uv_list) -> None:
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setWindowTitle("Real Time Plot")
        self.setWindowFlags(self.windowFlags() | qtc.Qt.CustomizeWindowHint)
        self.setWindowFlag(qtc.Qt.WindowMaximizeButtonHint, True)
        self.rt_plot = Plot_fig(p_list, uv_list)
        self.ui.plot_layout.addWidget(
            self.rt_plot.rt_plot_fig.canvas
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    MainWindow = Ui_Form()
    window = plot_data_live([], [])
    window.show()

    sys.exit(app.exec())
