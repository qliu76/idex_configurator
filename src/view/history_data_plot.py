from PySide6.QtGui import (
    QClipboard,
)
from PySide6.QtWidgets import (
    QWidget,
    QFileDialog,
    QHeaderView,
    QMessageBox,
    QTableWidgetItem,
)
import PySide6.QtCore as qtc
import os
import csv
from datetime import datetime

from .history_data_plot_ui import Ui_Form
from shared import Pyqtfig
from model import SystemPara
import fnmatch
import pyqtgraph as pg
import numpy as np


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
            "#000000",
            "#1f77b4",
            "#2ca02c",
            "#9467bd",
            "#8c564b",
            "#7f7f7f",
            "#e377c2",
            "#bcbd22",
            "#17becf",
            "#ff7f0e",
            "#d62728",
        ]
        self.column_names = []
        self.x_label_index = 1
        self.y_label_index = 2
        self.folder_path = self.RESULT_PATH

        self.ui.listWidget.itemSelectionChanged.connect(self.data_change)
        self.ui.cb_x_axis.currentIndexChanged.connect(self.set_axis_label)
        self.ui.cb_y_axis.currentIndexChanged.connect(self.set_axis_label)
        self.ui.pb_refresh.clicked.connect(self.show_folder)
        self.ui.legend_cb.checkStateChanged.connect(self.show_legend)
        self.ui.sort_by_name_cb.checkStateChanged.connect(self.show_folder)
        self.ui.inte_para_btn.clicked.connect(self.set_plot_width)
        self.ui.show_para_chb.checkStateChanged.connect(
            self.show_integration_para)
        self.ui.copy_btn.clicked.connect(
            lambda: self.copy_to_clipboard(self.ui.area_result_tw)
        )
        self.ui.peak_cal_chb.toggled.connect(self.plot_history)
        self.ui.peak_cal_chb.toggled.connect(self.show_integration)
        self.ui.show_sm_cb.toggled.connect(self.plot_history)
        self.ui.show_raw_cb.toggled.connect(self.plot_history)

        self.ui.frame_9.setHidden(True)
        self.show_integration()
        self.show_integration_para()
        self.ui.smooth_spacing_le.setText(str(self.spacing))
        self.ui.slope_threshold_le.setText(str(self.grad_input))
        self.ui.curve_threshold_le.setText(str(self.curve_input))

        self.ui.idex_rb.toggled.connect(self.plot_history)
        self.ui.scipy_rb.toggled.connect(self.plot_history)

    def show_integration_para(self) -> None:
        if self.ui.show_para_chb.isChecked():
            self.ui.frame_57.setHidden(False)
        else:
            self.ui.frame_57.setHidden(True)
        # self.ui.cal_frame.setHidden(True)

    # def hide_intergration_para(self) -> None:
    #     self.ui.frame_57.setHidden(True)
        # self.ui.cal_frame.setHidden(True)
        # self.ui.frame_57.setHidden(True)
        # self.ui.frame_12.setHidden(True)
        # self.ui.peak_cal_chb.setChecked(False)

    def show_integration(self) -> None:
        """
        show/hide integration table

        """
        if self.ui.peak_cal_chb.isChecked():
            self.ui.show_sm_cb.setHidden(False)
            # self.ui.frame_12.setHidden(False)
            self.ui.cal_frame.setHidden(False)
        else:
            self.ui.show_sm_cb.setHidden(True)
            self.ui.frame_12.setHidden(True)
            self.ui.cal_frame.setHidden(True)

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
        self.data: list = []
        self.data.clear()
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
                if (
                    "mAu" in self.ui.cb_y_axis.currentText()
                    and "sec" in self.ui.cb_x_axis.currentText()
                ):
                    self.ui.frame_9.setHidden(False)
                else:
                    self.ui.frame_9.setHidden(True)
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

                if i < 11:
                    color = self.colors[i]
                else:
                    color = pg.intColor(i - 11)
                if X_value and Y_value:
                    try:
                        if self.ui.show_raw_cb.isChecked():
                            line = self.history_plot.canvas.plot(
                                X_value,
                                Y_value,
                                name=file,
                                pen=pg.mkPen(color=color, width=2),
                            )
                            self.legend.addItem(line, file)
                    except Exception:
                        pass

                if (
                    self.ui.peak_cal_chb.isChecked()
                    and "mAu" in self.ui.cb_y_axis.currentText()
                ):
                    Y_value_int = []
                    X_value_int = []
                    for j, time in enumerate(X_value):
                        if time < self.plot_start:
                            continue
                        if not self.plot_stop:
                            X_value_int.append(time)
                            Y_value_int.append(Y_value[j])
                        else:
                            if time < self.plot_stop:
                                X_value_int.append(time)
                                Y_value_int.append(Y_value[j])
                    smooth_time, smoothed, grad, curv = self.smooth_data(
                        X_value_int, Y_value_int
                    )
                    if self.ui.show_sm_cb.isChecked():
                        if i < 11:
                            color = self.colors[-i-1]
                        else:
                            color = pg.intColor(i + 11)
                        line = self.history_plot.canvas.plot(
                            smooth_time,
                            smoothed,
                            name=file + "smoothed",
                            pen=pg.mkPen(color=color, width=3),
                        )
                        self.legend.addItem(line, file + " smoothed")
                        # line = self.history_plot.canvas.plot(
                        #     smooth_time,
                        #     grad,
                        #     name=file + "grad",
                        #     pen=pg.mkPen(color=self.colors[-i-1], width=3),
                        # )
                        # self.legend.addItem(line, file + " grad")
                        # line = self.history_plot.canvas.plot(
                        #     smooth_time,
                        #     curv,
                        #     name=file + "curv",
                        #     pen=pg.mkPen(color=self.colors[-i-2], width=3),
                        # )
                        # self.legend.addItem(line, file + " curv")
                    if self.ui.idex_rb.isChecked():
                        (
                            auc,
                            peak,
                            lBound,
                            rBound,
                            smoothSignal,
                            smoothTime,
                        ) = self.measurePeakSmooth(
                            list(smooth_time),
                            list(smoothed),
                            list(grad),
                            list(curv)
                        )
                    elif self.ui.scipy_rb.isChecked():
                        (
                            auc,
                            peak,
                            lBound,
                            rBound,
                            smoothSignal,
                            smoothTime,
                        ) = self.scipy_find_peaks(
                            list(smooth_time), list(smoothed)
                        )
                        return

                    xvalue = [
                        smoothTime[lBound],
                        smoothTime[rBound],
                    ]
                    yvalue = [
                        smoothSignal[lBound],
                        smoothSignal[rBound],
                    ]
                    count = rBound - lBound + 1
                    x_baseline, y_baseline = self.set_baseline(
                        xvalue, yvalue, count
                    )

                    self.history_plot.canvas.plot(
                        x_baseline,
                        y_baseline,
                        name=file + "  baseline",
                        pen=pg.mkPen(color=pg.intColor(i), width=1),
                    )

                    y_correct = list(
                        np.array(smoothSignal[lBound: rBound + 1])
                        - np.array(y_baseline)
                    )
                    area = round(np.trapezoid(y_correct, x_baseline), 2)

                    self.data.append(
                        [
                            str(file),
                            str(area),
                            str(round(smoothSignal[peak], 2)),
                            str(round(smoothTime[lBound], 2)),
                            str(round(smoothTime[peak], 2)),
                            str(round(smoothTime[rBound], 2)),
                            str(
                                round(
                                    (smoothTime[rBound] - smoothTime[lBound]),
                                    2,
                                )
                            ),
                        ]
                    )
                    if len(self.data) > 0:
                        column_name = [
                            "FileName",
                            "Area",
                            "Peak Height",
                            "left",
                            "Peak",
                            "Right",
                            "Peak Width",
                        ]
                        self.set_table_data(
                            self.ui.area_result_tw, self.data, column_name
                        )
                        self.ui.cal_frame.setHidden(False)
                else:
                    self.ui.cal_frame.setHidden(True)
        self.history_plot.p1.vb.autoRange(padding=0.05)

    def set_table_data(
        self, table_tw: QTableWidgetItem, table_data: list, table_header: list
    ) -> None:
        """
        set data into a tablewidget

        Args:
            table_tw (QTableWidgetItem): tablewidget to show the data
            table_data (list): the data to be shown
            table_header (list): the column names
        """
        table_tw.setRowCount(len(table_data))
        table_tw.setColumnCount(len(table_header))
        table_tw.setHorizontalHeaderLabels(table_header)
        header = table_tw.horizontalHeader()
        for column in range(len(table_header)):
            header.setSectionResizeMode(column, QHeaderView.ResizeToContents)

        for row in range(len(table_data)):
            for column in range(len(table_header)):
                table_tw.setItem(
                    row,
                    column,
                    QTableWidgetItem(table_data[row][column]),
                )

    def set_plot_width(self) -> None:
        """
        set the plot showing range
        """
        if self.ui.low_time_le.text():
            self.plot_start = int(self.ui.low_time_le.text())
        else:
            self.plot_start = 0
        if self.ui.high_time_le.text():
            self.plot_stop = int(self.ui.high_time_le.text())
        else:
            self.plot_stop = None
        self.spacing = float(self.ui.smooth_spacing_le.text())
        self.grad_input = float(self.ui.slope_threshold_le.text())
        self.curve_input = float(self.ui.curve_threshold_le.text())
        self.win_size = int(self.ui.sg_win_size_le.text())
        self.plot_history()

    def copy_to_clipboard(self, table_chosen: QTableWidgetItem) -> None:
        """
        copy the peak info to clipboard

        Args:
            table_chosen (QTableWidgetItem): table widget to copy data from
        """
        column_num = table_chosen.columnCount()
        data_dict = []
        column_header = []
        for num in range(column_num):
            column_header.append(table_chosen.horizontalHeaderItem(num).text())
        for row in range(table_chosen.rowCount()):
            row_data = []
            for col_num, column in enumerate(column_header):
                item = table_chosen.item(row, col_num)
                row_data.append(item.text() if item is not None else "")
            data_dict.append("\t".join(row_data))
        clipboard = QClipboard()
        clipboard.setText(
            "\t".join(column_header) + "\n" + "\n".join(data_dict)
        )
