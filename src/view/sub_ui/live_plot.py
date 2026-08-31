import sys

import PySide6.QtCore as qtc
from PySide6.QtWidgets import QApplication, QWidget

from shared import Plot_fig

from .live_plot_ui import Ui_Form


class plot_data_live(QWidget, Ui_Form):
    """
    class for generating a live plot window

    """

    close_plot = qtc.Signal(bool)

    def __init__(self, y1_list: list, y2_list: list) -> None:
        """
        initialization of the class

        Args:
            y1_list (_type_): y1 name list
            uv_list (_type_): y2 name list
        """
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setWindowTitle("Real Time Plot")
        self.setWindowFlags(self.windowFlags() | qtc.Qt.CustomizeWindowHint)
        self.setWindowFlag(qtc.Qt.WindowMaximizeButtonHint, True)
        self.rt_plot = Plot_fig(y1_list, y2_list)
        self.ui.plot_layout.addWidget(self.rt_plot.rt_plot_fig.canvas)
        self.item_list = []
        self.ui.show_right_yaxis_chb.setChecked(False)
        self.ui.frame_6.setVisible(False)
        self.ui.show_right_yaxis_chb.stateChanged.connect(self.show_y2_choice)

    def update_combox(self) -> None:
        self.ui.left_y_cb.clear()
        self.ui.right_y_cb.clear()
        self.ui.left_y_cb.addItems(self.item_list)
        self.ui.right_y_cb.addItems(self.item_list)

    def show_y2_choice(self) -> None:
        """
        whether to show Y2
        """
        if self.ui.show_right_yaxis_chb.isChecked():
            self.ui.frame_6.setVisible(True)
        else:
            self.ui.frame_6.setVisible(False)

    def closeEvent(self, event) -> None:
        """
        Event when the UI is closing
        """
        self.close_plot.emit(True)
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    MainWindow = Ui_Form()
    window = plot_data_live([], [])
    window.show()

    sys.exit(app.exec())
