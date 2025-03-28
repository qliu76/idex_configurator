from PySide6.QtWidgets import QWidget, QFileDialog, QMessageBox
import PySide6.QtCore as qtc
import os
# import sys

from .history_data_plot_ui import Ui_Form
from shared import Pyqtfig
from model import SystemPara
import pandas as pd
import fnmatch
import pyqtgraph as pg


class plot_history_data(SystemPara, QWidget, Ui_Form):
    """
    class for generating a history data plot window
    """
    close_plot = qtc.Signal(bool)

    def __init__(self) -> None:
        """
        initialization of the class

        Args:
        """
        super(plot_history_data, self).__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setWindowTitle("History Data Plot")
        self.setWindowFlags(self.windowFlags() | qtc.Qt.CustomizeWindowHint)
        self.setWindowFlag(qtc.Qt.WindowMaximizeButtonHint, True)
        self.selected_item = []
        self.history_plot = Pyqtfig(
            background=(250, 250, 250),
            title="History Data Plot",
            with_legend=False)
        plot_item = self.history_plot.canvas.getPlotItem()
        plot_item.showGrid(x=False, y=False)
        self.ui.plot_layout.addWidget(self.history_plot.canvas)
        self.history_plot.canvas.addLegend(
            labelTextSize="10pt",
            labelTextColor='k',
            brush=pg.mkBrush(color=(245, 245, 245)))
        self.ui.open_folder_btn.clicked.connect(self.open_folder)
        self.colors = ["k", "b", "g", "y", "r", "c", "m", "d"]
        self.column_names = []
        self.x_label_index = 1
        self.y_label_index = 2

        self.ui.listWidget.itemSelectionChanged.connect(self.data_change)
        self.ui.cb_x_axis.currentIndexChanged.connect(self.plot_history)
        self.ui.cb_y_axis.currentIndexChanged.connect(self.plot_history)
        self.ui.pb_refresh.clicked.connect(self.show_folder)

    def closeEvent(self, event) -> None:
        """
        Event when the UI is closing
        """
        self.close_plot.emit(True)
        event.accept()

    def open_folder(self):
        select_folder = QFileDialog.getExistingDirectory(
            self.ui.open_folder_btn, "Select folder", self.folder_path
        )
        if select_folder:
            head_tail = (select_folder).split("/")
            self.ui.folder_name.setText(f"{head_tail[-2]}\\{head_tail[-1]}\\")
            self.folder_path = select_folder

        self.show_folder()

    def update_folder(self, file_sig):
        if file_sig:
            self.show_folder()

    def show_folder(self):
        self.ui.listWidget.clear()
        item_list = []
        self.x_axis = " "
        self.y_axis = " "
        sorted(
            os.listdir(self.folder_path),
            key=lambda s: os.path.getmtime(os.path.join(self.folder_path, s)),
        )
        for filename in sorted(
            fnmatch.filter(os.listdir(self.folder_path), "*.csv"),
            key=lambda s: os.path.getmtime(os.path.join(self.folder_path, s)),
        ):
            self.ui.listWidget.addItem(filename)
            item_list.append(filename)
        for item in self.selected_item:
            for row in range(self.ui.listWidget.count()):
                if item == self.ui.listWidget.item(row).text():
                    self.ui.listWidget.item(row).setSelected(True)

    def data_change(self):
        """
        data set change
        """
        # self.selected_item.clear()
        self.history_plot.canvas.clear()
        if len(self.ui.listWidget.selectedItems()) < 1:
            return
        item = self.ui.listWidget.selectedItems()[0].text()
        fullname = os.path.normpath(os.path.join(self.folder_path, item))
        with open(fullname, newline="") as csvfile:
            df = pd.read_csv(csvfile)
            title = list(df.columns)
            if title != self.column_names:
                self.column_names = title
                self.ui.cb_x_axis.clear()
                self.ui.cb_x_axis.addItems(title)
                self.ui.cb_x_axis.setCurrentIndex(self.x_label_index)
                self.ui.cb_y_axis.clear()
                self.ui.cb_y_axis.addItems(title)
                self.ui.cb_y_axis.setCurrentIndex(self.y_label_index)
                self.x_label = self.ui.cb_x_axis.currentText()
                self.y_label = self.ui.cb_y_axis.currentText()
                self.x_label_index = self.column_names.index(self.x_label)
                self.y_label_index = self.column_names.index(self.y_label)

                if "psi" in self.y_label.lower():
                    self.y_label = "Pressure (psi)"
                elif "mAu" in self.y_label.lower():
                    self.y_label = "UV Adsorption (mAu)"
                elif "mmHg" in self.y_label.lower():
                    self.y_label = "Vacuum Level (mmHg)"
                elif "rpm" in self.y_label.lower():
                    self.y_label = "Vacuum Pump RPM"
                elif "time" in self.y_label.lower():
                    self.y_label = "Time (sec)"

                if "psi" in self.x_label.lower():
                    self.x_label = "Pressure (psi)"
                elif "mAu" in self.x_label.lower():
                    self.x_label = "UV Adsorption (mAu)"
                elif "mmHg" in self.x_label.lower():
                    self.x_label = "Vacuum Level (mmHg)"
                elif "rpm" in self.x_label.lower():
                    self.x_label = "Vacuum Pump RPM"
                elif "time" in self.x_label.lower():
                    self.x_label = "Time (sec)"

                self.history_plot.x_axis.setLabel(self.x_label)
                self.history_plot.y_axis.setLabel(self.y_label)

        self.plot_history()

    def plot_history(self):
        self.selected_item = []
        self.selected_item.clear()
        for item in self.ui.listWidget.selectedItems():
            self.selected_item.append(item.text())
        self.history_plot.canvas.clear()

        for i, file in enumerate(self.selected_item):
            fullname = os.path.normpath(os.path.join(self.folder_path, file))
            with open(fullname, newline="") as csvfile:
                df = pd.read_csv(csvfile)
                title = list(df.columns)
                if title != self.column_names:
                    QMessageBox.information(
                        self,
                        "Different data structure",
                        "Choose same data structure datas")
                    self.ui.listWidget.clearSelection()
                    return
                Y_value_choice = title[self.ui.cb_y_axis.currentIndex()]
                Y_value = df[Y_value_choice].to_list()

                X_value_choice = title[self.ui.cb_x_axis.currentIndex()]
                X_value = df[X_value_choice].to_list()
                if i < 7:
                    color = self.colors[i]
                else:
                    color = pg.intColor(i-8)
                if X_value and Y_value:
                    try:
                        self.history_plot.canvas.plot(
                            X_value,
                            Y_value,
                            name=file,
                            pen=pg.mkPen(color=color, width=3)
                        )
                    except Exception:
                        pass
        self.history_plot.p1.vb.autoRange(
            padding=0.05
        )
