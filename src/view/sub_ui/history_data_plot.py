from PySide6.QtGui import QClipboard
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
import logging

log = logging.getLogger(__name__)


class plot_history_data(SystemPara, QWidget, Ui_Form):
    """
    class for generating a history data plot window
    """

    close_plot = qtc.Signal(bool)
    draw_manual_line = qtc.Signal(int)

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
            title="Peak Integration",
            with_legend=False,
        )
        self.legend = pg.LegendItem(
            offset=(400, 50),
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
            self.show_integration_para
        )
        self.ui.copy_btn.clicked.connect(
            lambda: self.copy_to_clipboard(self.ui.area_result_tw)
        )
        self.ui.save_int_btn.clicked.connect(self.save_inte_to_file)
        self.ui.peak_cal_chb.toggled.connect(self.plot_history)
        self.ui.peak_cal_chb.toggled.connect(self.show_integration)
        self.ui.show_sm_cb.toggled.connect(self.plot_history)
        self.ui.derivative_cb.toggled.connect(self.plot_history)
        self.ui.show_raw_cb.toggled.connect(self.plot_history)
        self.method = ["IDEX"]

        self.ui.frame_9.setHidden(True)
        self.show_integration()
        self.show_integration_para()
        self.set_inte_para(0)
        self.toggle_method()
        self.ui.scipy_rb.setVisible(False)

        self.font = self.ui.listWidget.font()

        self.ui.idex_rb.toggled.connect(self.toggle_method)
        self.ui.scipy_rb.toggled.connect(self.toggle_method)
        self.ui.manual_rb.toggled.connect(self.toggle_method)

        self.history_plot.p1.scene().sigMouseClicked.connect(
            self.manual_pick_line
        )
        self.clicked_points = []
        self.draw_manual_line.connect(self.integrate_manual_line)
        # self.manual = False
        self.inte_result = []
        self.column_name = [
            "FileName",
            "Area",
            "Peak Height",
            "left",
            "Peak",
            "Right",
            "Peak Width",
        ]
        self.file_list = {}
        self.reset = False
        self.choose_two_point = False

    def set_inte_para(self, index) -> None:
        if len(self.spacing) < index + 1:
            return
        self.ui.smooth_spacing_le.setText(str(self.spacing[index]))
        self.ui.slope_threshold_le.setText(str(self.grad[index]))
        self.ui.curve_threshold_le.setText(str(self.curv[index]))
        self.ui.sg_win_size_le.setText(str(self.win_size[index]))
        if len(self.selected_item) == 1:
            if self.method[index] == "IDEX":
                self.ui.idex_rb.setChecked(True)
            elif self.method[index] == "SCIPY":
                self.ui.scipy_rb.setChecked(True)
            elif self.method[index] == "MANUAL":
                self.ui.manual_rb.setChecked(True)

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
            self.ui.derivative_cb.setHidden(False)
            self.ui.frame_12.setHidden(False)
            self.ui.cal_frame.setHidden(False)
            self.ui.frame_67.setHidden(False)
        else:
            self.ui.show_sm_cb.setHidden(True)
            self.ui.derivative_cb.setHidden(True)
            self.ui.frame_12.setHidden(True)
            self.ui.cal_frame.setHidden(True)
            self.ui.frame_67.setHidden(True)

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
                    os.path.join(self.folder_path, s),
                ),
                reverse=True,
            )
        for filename in filenames:
            self.ui.listWidget.addItem(filename)
            fullname = os.path.normpath(
                os.path.join(self.folder_path, filename))
            if fullname not in self.file_list:
                self.file_list[fullname] = False
            if self.file_list[fullname]:
                self.font.setBold(True)
                self.ui.listWidget.item(
                    self.ui.listWidget.count() - 1
                ).setFont(self.font)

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
        if len(self.ui.listWidget.selectedItems()) > 1:
            self.ui.save_int_btn.setDisabled(True)
        else:
            self.ui.save_int_btn.setDisabled(False)
        item = self.ui.listWidget.selectedItems()[0].text()
        fullname = os.path.normpath(os.path.join(self.folder_path, item))
        with open(fullname, newline="") as csvfile:
            self.ui.idex_rb.setChecked(True)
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
        else:
            return
        if self.y_label in self.column_names:
            self.y_label_index = self.column_names.index(self.y_label)
        else:
            return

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
        # if self.ui.show_sm_cb.isChecked():
        #     self.manual = False
        # elif self.ui.scipy_rb.isChecked():
        #     self.manual = False
        # if not self.manual:
        self.valid_plot = True
        self.initiation_plot()
        for i, file in enumerate(self.selected_item):
            self.fullname = os.path.normpath(
                os.path.join(self.folder_path, file)
            )
            with open(self.fullname, newline="") as csvfile:
                data_reader = csv.reader(csvfile)
                title = next(data_reader)
                self.rows = list(data_reader)
                item = self.ui.listWidget.findItems(file, qtc.Qt.MatchExactly)
                if len(self.rows[-3]) == 0:
                    self.font.setBold(True)
                    item[0].setFont(self.font)
                else:
                    self.font.setBold(False)
                    item[0].setFont(self.font)
                self.plot_raw_data(i, title, file)
                if not self.valid_plot:
                    return
                if self.ui.peak_cal_chb.isChecked() and "mAu" in self.y_label:
                    if self.ui.show_sm_cb.isChecked():
                        self.plot_smoothed_data(i, file)
                    if self.ui.derivative_cb.isChecked():
                        self.plot_dev_data(i, file)
                    self.integrate_lines(i)

                self.history_plot.p1.vb.autoRange(padding=0.05)
                self.reset = False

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
        self.reset = True
        self.plot_history()

    def get_integration_para(self) -> None:
        """
        set integration parameters
        """
        self.spacing_input = float(self.ui.smooth_spacing_le.text())
        if self.spacing_input < 0.1:
            QMessageBox.information(
                self,
                "Input Error",
                "Spacing input must be at least 0.1.",
            )
            self.valid_plot = False
        self.grad_input = float(self.ui.slope_threshold_le.text())
        self.curve_input = float(self.ui.curve_threshold_le.text())
        self.win_size_input = int(self.ui.sg_win_size_le.text())
        if self.win_size_input % 2 == 0:
            QMessageBox.information(
                self,
                "Input Error",
                "Window size must be an odd number.",
            )
            self.valid_plot = False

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

    def manual_pick_line(self, event) -> None:
        """
        manually pick a vertical line

        Args:
            event : mouse click event
        """
        if not self.ui.manual_rb.isChecked():
            return
        if not self.choose_two_point:
            return
        if len(self.clicked_points) == 2:
            self.clicked_points.clear()
        if event.button() == qtc.Qt.LeftButton:
            mouse_point = self.history_plot.p1.vb.mapSceneToView(
                event.scenePos()
            )
            point1_x, point_1_y = mouse_point.x(), mouse_point.y()
            self.clicked_points.append((point1_x, point_1_y))

            if len(self.clicked_points) == 2:
                self.left_bond = self.clicked_points[0][0]
                self.right_bond = self.clicked_points[1][0]
                if self.left_bond > self.right_bond:
                    self.left_bond, self.right_bond = (
                        self.right_bond,
                        self.left_bond,
                    )
                if abs(self.right_bond - self.left_bond) < 2:
                    QMessageBox.information(
                        self,
                        "Integration Error",
                        "Please pick two different points for integration.",
                    )
                    self.clicked_points.clear()
                    return
                # self.manual = True
                self.draw_manual_line.emit(0)
                self.choose_two_point = False
                self.ui.inte_para_btn.setText("Click to select points")
            else:
                self.ui.inte_para_btn.setText("Choose second points")

    def integrate_manual_line(self, i) -> None:
        """
        integrate based on manually picked lines
        """
        file = self.selected_item[i]
        fullname = os.path.normpath(os.path.join(self.folder_path, file))
        (
            auc,
            peak,
            lBound,
            rBound,
            smoothSignal,
            smoothTime,
        ) = self.measurePeakSmooth(
            i,
            list(self.smooth_time[i]),
            list(self.smoothed[i]),
            list(self.smooth_grad[i]),
            list(self.smooth_curv[i]),
        )
        if not self.file_list[fullname]:
            self.left_bond_int[i] = self.left_bond
            self.right_bond_int[i] = self.right_bond
        if abs(self.right_bond_int[i] - self.left_bond_int[i]) < 2:
            log.error(
                "Integration Error: "
                + "Please pick two different points for integration."
            )
            return

        for k, time_x in enumerate(self.smooth_time[i]):
            if time_x > self.left_bond_int[i]:
                lBound = k - 1
                break
        for k, time_x in enumerate(self.smooth_time[i]):
            if time_x > self.right_bond_int[i]:
                rBound = k - 1
                break

        xvalue = [
            smoothTime[lBound],
            smoothTime[rBound],
        ]
        yvalue = [
            smoothSignal[lBound],
            smoothSignal[rBound],
        ]
        count = rBound - lBound + 1
        x_baseline, y_baseline = self.set_baseline(xvalue, yvalue, count)

        baseline = self.history_plot.canvas.plot(
            x_baseline,
            y_baseline,
            name=file + "  baseline",
            pen=pg.mkPen(color=pg.intColor(i), width=1),
        )
        self.legend.addItem(baseline, file + " baseline")
        y_correct = list(
            np.array(smoothSignal[lBound: rBound + 1]) - np.array(y_baseline)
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
            self.set_table_data(
                self.ui.area_result_tw, self.data, self.column_name
            )

    def initiation_plot(self) -> None:
        """
        initiate the plot area
        """
        self.data: list = []
        self.data.clear()
        self.legend.clear()
        self.history_plot.canvas.clear()
        selected_item = []
        for item in self.ui.listWidget.selectedItems():
            selected_item.append(item.text())
        if set(selected_item) != set(self.selected_item):
            self.selected_item = selected_item
        if not self.selected_item:
            return
        if self.x_label in self.column_names:
            self.x_label_index = self.column_names.index(self.x_label)
        if self.y_label in self.column_names:
            self.y_label_index = self.column_names.index(self.y_label)

        self.smooth_time = []
        self.smoothed = []
        self.grad = []
        self.curv = []
        self.spacing = []
        self.win_size = []
        self.left_bond_int = []
        self.right_bond_int = []
        self.method = []
        self.smooth_grad = []
        self.smooth_curv = []

    def plot_raw_data(self, i, title, file) -> None:
        """
        plot raw data
        """
        if len(self.rows[-3]) == 0 and not self.reset:
            self.file_list[self.fullname] = True
            self.inte_result = self.rows[-1]
            self.spacing.append(float(self.inte_result[7]))
            self.grad.append(float(self.inte_result[8]))
            self.curv.append(float(self.inte_result[9]))
            self.win_size.append(int(self.inte_result[6]))
            self.method.append(self.inte_result[10])
            self.left_bond_int.append(float(self.inte_result[2]))
            self.right_bond_int.append(float(self.inte_result[4]))
            self.set_inte_para(i)
        else:
            self.file_list[self.fullname] = False
            self.get_integration_para()
            if not self.valid_plot:
                return
            self.spacing.append(float(self.spacing_input))
            self.grad.append(float(self.grad_input))
            self.curv.append(float(self.curve_input))
            self.win_size.append(int(self.win_size_input))
            if self.ui.idex_rb.isChecked():
                self.method.append("IDEX")
            elif self.ui.scipy_rb.isChecked():
                self.method.append("SCIPY")
            elif self.ui.manual_rb.isChecked():
                self.method.append("MANUAL")
            self.left_bond_int.append(0.0)
            self.right_bond_int.append(0.0)
        if title != self.column_names:
            QMessageBox.information(
                self,
                "Different data structure",
                "Choose same data structure datas",
            )
            self.ui.listWidget.clearSelection()
            return
        # Y_value_choice = title[self.ui.cb_y_axis.currentIndex()]
        if self.x_label_index >= len(title) or self.y_label_index >= len(
            title
        ):
            return
        Y_value_choice = self.y_label_index
        X_value_choice = self.x_label_index
        Y_value = []
        X_value = []
        if "mAu" in self.y_label and "sec" in self.x_label:
            self.ui.frame_9.setHidden(False)
        else:
            self.ui.frame_9.setHidden(True)
        for row in self.rows:
            if len(row) != len(title):
                break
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
        if self.ui.peak_cal_chb.isChecked() and "mAu" in self.y_label:
            Y_value_int = []
            X_value_int = []
            for j, time_x in enumerate(X_value):
                if time_x < self.plot_start:
                    continue
                if not self.plot_stop:
                    X_value_int.append(time_x)
                    Y_value_int.append(Y_value[j])
                else:
                    if time_x < self.plot_stop:
                        X_value_int.append(time_x)
                        Y_value_int.append(Y_value[j])
            smooth_time, smoothed, grad, curv = self.smooth_data(
                X_value_int, Y_value_int, i
            )
            self.smooth_time.append(smooth_time)
            self.smoothed.append(smoothed)
            self.smooth_grad.append(grad)
            self.smooth_curv.append(curv)
            self.ui.cal_frame.setHidden(False)
        else:
            self.ui.cal_frame.setHidden(True)

    def plot_smoothed_data(self, i, file) -> None:
        """ """

        if i < 11:
            color = self.colors[-i - 1]
        else:
            color = pg.intColor(i + 11)
        smooth_line = self.history_plot.canvas.plot(
            self.smooth_time[i],
            self.smoothed[i],
            name=file + " smoothed",
            pen=pg.mkPen(color=color, width=3),
        )
        self.legend.addItem(smooth_line, file + " smoothed")

    def plot_dev_data(self, i, file) -> None:
        """ """

        if self.ui.manual_rb.isChecked():
            return
        line = self.history_plot.canvas.plot(
            self.smooth_time[i],
            self.smooth_grad[i],
            name=file + " grad",
            pen=pg.mkPen(color=self.colors[-i - 1], width=3),
        )
        self.legend.addItem(line, file + " grad")
        line = self.history_plot.canvas.plot(
            self.smooth_time[i],
            self.smooth_curv[i],
            name=file + " curv",
            pen=pg.mkPen(color=self.colors[-i - 2], width=3),
        )
        self.legend.addItem(line, file + " curv")

    def integrate_lines(self, i) -> None:
        """
        integrate based on picked lines
        """
        file_count = len(self.selected_item)

        if self.method[i] == "IDEX":
            self.idex_integration(i, flag=True)
        if self.method[i] == "SCIPY":
            self.idex_integration(i, flag=False)
        if self.method[i] == "MANUAL":
            if file_count > 1:
                self.integrate_manual_line(i)
            else:
                if self.file_list[self.fullname]:
                    self.integrate_manual_line(i)
                else:
                    self.ui.inte_para_btn.setText("Choose first points")
                    self.choose_two_point = True
                    return

    def idex_integration(self, i: int, flag: bool) -> None:
        """
        idex integration method
        """
        try:
            if flag:
                (
                    auc,
                    peak,
                    lBound,
                    rBound,
                    smoothSignal,
                    smoothTime,
                ) = self.measurePeakSmooth(
                    i,
                    list(self.smooth_time[i]),
                    list(self.smoothed[i]),
                    list(self.smooth_grad[i]),
                    list(self.smooth_curv[i]),
                )
            else:
                (
                    auc,
                    peak,
                    lBound,
                    rBound,
                    smoothSignal,
                    smoothTime,
                ) = self.scipy_find_peaks(
                    list(self.smooth_time[i]), list(self.smoothed[i])
                )
            xvalue = [
                smoothTime[lBound],
                smoothTime[rBound],
            ]
            yvalue = [
                smoothSignal[lBound],
                smoothSignal[rBound],
            ]
            count = rBound - lBound + 1
            x_baseline, y_baseline = self.set_baseline(xvalue, yvalue, count)

            line = self.history_plot.canvas.plot(
                x_baseline,
                y_baseline,
                name=self.selected_item[i] + "  baseline",
                pen=pg.mkPen(color=pg.intColor(i), width=1),
            )
            self.legend.addItem(line, self.selected_item[i] + " baseline")

            y_correct = list(
                np.array(smoothSignal[lBound: rBound + 1])
                - np.array(y_baseline)
            )
            area = round(np.trapezoid(y_correct, x_baseline), 2)
            self.data.append(
                [
                    str(self.selected_item[i]),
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
                self.set_table_data(
                    self.ui.area_result_tw, self.data, self.column_name
                )
        except Exception as e:
            log.error(e)

    def save_inte_to_file(self) -> None:
        """
        save the integration results to the csv file.
        """
        if len(self.ui.listWidget.selectedItems()) != 1:
            QMessageBox.information(
                self,
                "Save Integration",
                "Please select one file to save integration result.",
            )
        else:
            file_name = self.ui.listWidget.selectedItems()[0].text()
            fullname = os.path.normpath(
                os.path.join(self.folder_path, file_name)
            )

            added_title = [
                "Area",
                "Peak Height",
                "left",
                "Peak",
                "Right",
                "Peak Width",
                "Fiter Window Size",
                "Smoothing Spacing",
                "Slope Threshold",
                "curv Threshold",
                "method",
            ]
            inte_results = self.data[0][1:] + [
                str(self.win_size[0]),
                str(self.spacing[0]),
                str(self.grad[0]),
                str(self.curv[0]),
                self.method[0],
            ]
            rows = []
            with open(fullname, "r", newline="") as csvfile:
                reader = csv.reader(csvfile)
                rows = list(reader)
                title = rows[0]
                if len(rows[-3]) != len(title):
                    self.file_list[fullname] = True

            if self.file_list[fullname]:
                rows[-1] = inte_results
            else:
                rows.append([])
                rows.append(added_title)
                rows.append(inte_results)
            with open(fullname, "w", newline="") as csvfile:
                writer = csv.writer(csvfile)
                writer.writerows(rows)
            item = self.ui.listWidget.selectedItems()[0]
            self.font.setBold(True)
            item.setFont(self.font)

    def toggle_method(self) -> None:
        """
        toggle integration method
        """
        if self.ui.idex_rb.isChecked():
            self.ui.inte_para_btn.setText("Set")
            self.ui.frame_51.setHidden(False)
            self.ui.frame_10.setHidden(False)
            self.ui.frame_11.setHidden(False)
            self.ui.derivative_cb.setDisabled(False)
        elif self.ui.scipy_rb.isChecked():
            self.ui.inte_para_btn.setText("Set")
            self.ui.frame_51.setHidden(False)
            self.ui.frame_10.setHidden(False)
            self.ui.frame_11.setHidden(False)
            self.ui.derivative_cb.setDisabled(False)
        elif self.ui.manual_rb.isChecked():
            self.ui.inte_para_btn.setText("Click to select points")
            self.ui.frame_10.setHidden(True)
            self.ui.frame_11.setHidden(True)
            self.ui.derivative_cb.setDisabled(True)
