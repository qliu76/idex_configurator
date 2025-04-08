from PySide6.QtWidgets import QWidget, QFileDialog, QMessageBox
import PySide6.QtCore as qtc
import os
import csv
from datetime import datetime

from .history_data_plot_ui import Ui_Form
from shared import Pyqtfig
from model import SystemPara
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
            with_legend=False,
        )
        self.legend = pg.LegendItem(
            offset=(300, 50),
            labelTextSize="10pt",
            labelTextColor="k",
            brush=pg.mkBrush(color=(245, 245, 245)),
        )
        self.legend.setParentItem(self.history_plot.canvas.graphicsItem())
        plot_item = self.history_plot.canvas.getPlotItem()
        plot_item.showGrid(x=False, y=False)
        self.ui.plot_layout.addWidget(self.history_plot.canvas)
        self.ui.open_folder_btn.clicked.connect(self.open_folder)
        self.colors = [
            "#1f77b4",
            "#ff7f0e",
            "#2ca02c",
            "#d62728",
            "#9467bd",
            "#8c564b",
            "#e377c2",
            "#7f7f7f",
            "#bcbd22",
            "#17becf",
        ]
        self.column_names = []
        self.x_label_index = 1
        self.y_label_index = 2
        self.folder_path = self.RESULTS_PATH

        self.ui.listWidget.itemSelectionChanged.connect(self.data_change)
        self.ui.cb_x_axis.currentIndexChanged.connect(self.set_axis_label)
        self.ui.cb_y_axis.currentIndexChanged.connect(self.set_axis_label)
        self.ui.pb_refresh.clicked.connect(self.show_folder)
        self.ui.legend_cb.checkStateChanged.connect(self.show_legend)
        self.ui.sort_by_name_cb.checkStateChanged.connect(self.show_folder)

    def show_legend(self) -> None:
        """
        show or hide legend
        """
        if self.ui.legend_cb.isChecked():
            self.history_plot.canvas.scene().addItem(self.legend)
            self.legend.setParentItem(self.history_plot.canvas.graphicsItem())
            self.legend.setOffset(self.legend_pos)
        else:
            self.legend_pos = self.legend.pos()
            self.history_plot.canvas.scene().removeItem(self.legend)
        self.plot_history()

    def closeEvent(self, event) -> None:
        """
        Event when the UI is closing
        """
        self.close_plot.emit(True)
        event.accept()

    def open_folder(self) -> None:
        """
        open a folder
        """
        select_folder = QFileDialog.getExistingDirectory(
            self.ui.open_folder_btn, "Select folder", self.folder_path
        )
        if select_folder:
            head_tail = (select_folder).replace("\\", "/").split("/")[-3:]
            dir = "\\".join(head_tail)
            self.ui.folder_name.setText(f"{dir}\\")
            self.folder_path = select_folder

        self.show_folder()

    def show_folder(self) -> None:
        """
        show folder content
        """
        self.ui.listWidget.clear()
        item_list = []
        self.x_axis = " "
        self.y_axis = " "
        if self.ui.sort_by_name_cb.isChecked():
            filenames = sorted(
                fnmatch.filter(os.listdir(self.folder_path), "*data.csv")
            )
        else:
            filenames = sorted(
                fnmatch.filter(os.listdir(self.folder_path), "*data.csv"),
                key=lambda s: os.path.getmtime(
                    os.path.join(self.folder_path, s)
                ),
            )
        for filename in filenames:
            self.ui.listWidget.addItem(filename)
            item_list.append(filename)
        if len(self.selected_item) > 0:
            for item in self.selected_item:
                for row in range(self.ui.listWidget.count()):
                    if item == self.ui.listWidget.item(row).text():
                        self.ui.listWidget.item(row).setSelected(True)

    def data_change(self):
        """
        data set change
        """
        self.history_plot.canvas.clear()
        if len(self.ui.listWidget.selectedItems()) < 1:
            return
        item = self.ui.listWidget.selectedItems()[0].text()
        fullname = os.path.normpath(os.path.join(self.folder_path, item))
        with open(fullname, newline="") as csvfile:
            data_reader = csv.reader(csvfile)
            title = next(data_reader)
            if title != self.column_names:
                self.column_names = title
                self.ui.cb_x_axis.clear()
                self.ui.cb_x_axis.addItems(title)
                self.ui.cb_x_axis.setCurrentIndex(1)
                self.ui.cb_y_axis.clear()
                self.ui.cb_y_axis.addItems(title)
                self.ui.cb_y_axis.setCurrentIndex(2)
        self.set_axis_label()

    def set_axis_label(self) -> None:
        """
        set labels
        """
        self.x_label = self.ui.cb_x_axis.currentText()
        self.y_label = self.ui.cb_y_axis.currentText()
        if self.x_label in self.column_names:
            self.x_label_index = self.column_names.index(self.x_label)
        if self.y_label in self.column_names:
            self.y_label_index = self.column_names.index(self.y_label)

        if "psi" in self.y_label.lower():
            self.y_label = "Pressure (psi)"
        elif "mAu" in self.y_label.lower():
            self.y_label = "UV Adsorption (mAu)"
        elif "mmHg" in self.y_label.lower():
            self.y_label = "Vacuum Level (mmHg)"
        elif "rpm" in self.y_label.lower():
            self.y_label = "Vacuum Pump RPM"
        elif "sec" in self.y_label.lower():
            self.y_label = "Time (sec)"
        elif "date/time" in self.y_label.lower():
            self.y_label = "Date/Time"

        if "psi" in self.x_label.lower():
            self.x_label = "Pressure (psi)"
        elif "mAu" in self.x_label.lower():
            self.x_label = "UV Adsorption (mAu)"
        elif "mmHg" in self.x_label.lower():
            self.x_label = "Vacuum Level (mmHg)"
        elif "rpm" in self.x_label.lower():
            self.x_label = "Vacuum Pump RPM"
        elif "sec" in self.x_label.lower():
            self.x_label = "Time (sec)"
        elif "date/time" in self.x_label.lower():
            self.x_label = "Date/Time"

        self.history_plot.x_axis.setLabel(self.x_label)
        self.history_plot.y_axis.setLabel(self.y_label)
        self.plot_history()

    def plot_history(self) -> None:
        """
        plot history data
        """
        self.legend.clear()
        self.history_plot.canvas.clear()
        self.selected_item = []
        self.selected_item.clear()
        for item in self.ui.listWidget.selectedItems():
            self.selected_item.append(item.text())
        if not self.selected_item:
            return
        if self.x_label in self.column_names:
            self.x_label_index = self.column_names.index(self.x_label)
        if self.y_label in self.column_names:
            self.y_label_index = self.column_names.index(self.y_label)

        for i, file in enumerate(self.selected_item):
            fullname = os.path.normpath(os.path.join(self.folder_path, file))
            with open(fullname, newline="") as csvfile:
                data_reader = csv.reader(csvfile)
                title = next(data_reader)
                if title != self.column_names:
                    QMessageBox.information(
                        self,
                        "Different data structure",
                        "Choose same data structure datas",
                    )
                    self.ui.listWidget.clearSelection()
                    return
                # Y_value_choice = title[self.ui.cb_y_axis.currentIndex()]
                Y_value_choice = self.ui.cb_y_axis.currentIndex()
                X_value_choice = self.ui.cb_x_axis.currentIndex()
                Y_value = []
                X_value = []
                for row in data_reader:
                    if X_value_choice == 0:
                        value = datetime.fromisoformat(row[X_value_choice])
                        X_value.append(value.timestamp())
                    else:
                        X_value.append(float(row[X_value_choice]))
                    if Y_value_choice == 0:
                        value = datetime.fromisoformat(row[Y_value_choice])
                        Y_value.append(value.timestamp())
                    else:
                        Y_value.append(float(row[Y_value_choice]))

                if i < 7:
                    color = self.colors[i]
                else:
                    color = pg.intColor(i - 8)
                if X_value and Y_value:
                    try:
                        line = self.history_plot.canvas.plot(
                            X_value,
                            Y_value,
                            name=file,
                            pen=pg.mkPen(color=color, width=3),
                        )
                        self.legend.addItem(line, file)
                    except Exception:
                        pass
        self.history_plot.p1.vb.autoRange(padding=0.05)
