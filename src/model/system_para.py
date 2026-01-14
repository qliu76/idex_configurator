import json
import logging
import os

# import shutil
import sys
import csv
import time
import numpy as np
from math import factorial

# from datetime import datetime
import PySide6.QtCore as qtc

log = logging.getLogger(__name__)


class SystemPara:
    """
    class to define system parameters, as well as define the file path
    """

    popup_info = qtc.Signal(str, str)
    log_name = qtc.Signal(str)

    def __init__(self) -> None:
        super(SystemPara, self).__init__()
        self.threadpool = qtc.QThreadPool()  # thread setting
        log.info("start SystemPara")
        self.create_file_path()
        self.Conn_Flag: bool = False  # flag whether the hardware is connected
        self.config_file_path = ""  # initializing config file path
        self.method_file_path = ""  # initializing method file path
        self.valve_pos = []
        self.zero_uv = []
        self.zero_suv = []
        self.timer_list = []
        self.data_converted = False
        self.running_list_name = ""
        self.system_logging = False
        self.system_log_sig = False
        self.log_file = False
        # initiate variables
        self.start_time1 = time.time()
        self.start_time2 = self.start_time1
        self.list_components = [
            "valve",
            "liquid pump",
            "degasser",
            "PS200",
            "SIB UV",
            "Stand-alone UV",
            "CFP",
            "Trigger",
            "SVM",
            "Mt_scale",
            "Analog_inputs",
        ]
        self.disable_zero_uv_button = True
        self.file_name = ""
        self.grad = [0.01]
        self.curv = [1]
        self.spacing = [0.1]
        self.plot_stop = False
        self.plot_start = 0
        self.win_size = [11]
        self.analog_type = {}
        self.analog_unit = []

    def create_file_path(self) -> None:
        """
        create the folder structure to save config file
        and result
        """

        if getattr(sys, "frozen", False):
            self.APP_DIR = sys._MEIPASS
            path = os.path.dirname(sys.executable)
            self.system_config_path = os.path.join(path, "config")
            os.makedirs(self.system_config_path, exist_ok=True)
            # old_config_path = os.path.join(self.APP_DIR, "src\\config")
            # for file in os.listdir(old_config_path):
            #     dst_file = os.path.join(self.system_config_path, file)
            #     if not os.path.isfile(dst_file):
            #         src_file = os.path.join(old_config_path, file)
            #         shutil.copy(src_file, dst_file)
            self.icon_file_path = os.path.join(
                self.APP_DIR, "src//view//icon.ico"
            )
        else:
            self.APP_DIR = os.path.dirname(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            )
            self.system_config_path = os.path.join(self.APP_DIR, "src//config")
            os.makedirs(self.system_config_path, exist_ok=True)
            self.icon_file_path = os.path.join(
                self.APP_DIR, "src//view//icon.ico"
            )
        self.RESULT_PATH = self.system_config_path

    def read_json(self) -> None:
        """
        read config json file and initialize variables
        """
        try:
            with open(self.config_file_path, "r", encoding="utf-8") as f:
                configure = json.load(f)
                comp_list = list(configure["hardware"].keys())
            for component in self.list_components:
                if component not in comp_list:
                    configure["hardware"][component] = {}
            self.com_ports: dict = configure["COMport"]
            self.valves: dict = configure["hardware"]["valve"]
            self.liquid_pumps: dict = configure["hardware"]["liquid_pump"]
            self.degassers: dict = configure["hardware"]["degasser"]
            self.PS200s: dict = configure["hardware"]["PS200"]
            self.uvs: dict = configure["hardware"]["UV"]
            self.suvs: dict = configure["hardware"]["Stand-alone UV"]
            self.cfps: dict = configure["hardware"]["CFP"]
            self.triggers: dict = configure["hardware"]["Trigger"]
            self.scales: dict = configure["hardware"]["Mt_scale"]
            self.svms: dict = configure["hardware"]["SVM"]
            self.ais: dict = configure["hardware"]["Analog_inputs"]
            self.com_ports_list: list = list(self.com_ports.keys())
            self.valve_list: list = list(self.valves.keys())
            for valve in self.valves.values():
                self.valve_pos.append(valve["Status"])
            self.liquid_pump_list: list = list(self.liquid_pumps.keys())
            self.degasser_list: list = list(self.degassers.keys())
            self.PS200_list: list = list(self.PS200s.keys())
            self.uv_list: list = list(self.uvs.keys())
            for uv in self.uvs.values():
                self.zero_uv.append(uv["Status"])
            self.suv_list: list = list(self.suvs.keys())
            for suv in self.suvs.values():
                self.zero_suv.append(suv["Status"])
            self.cfp_list: list = list(self.cfps.keys())
            self.trigger_list: list = list(self.triggers.keys())
            self.scale_list: list = list(self.scales.keys())
            self.svm_list: list = list(self.svms.keys())
            self.ai_list: list = list(self.ais.keys())
            self.hardware_list: list = configure["hardware"].keys()
            self.all_items: list = [
                self.valves,
                self.liquid_pumps,
                self.degassers,
                self.PS200s,
                self.uvs,
                self.cfps,
                self.triggers,
                self.svms,
                self.suvs,
                self.scales,
                self.ais,
            ]
            self.item_list: list = (
                self.valve_list
                + self.liquid_pump_list
                + self.degasser_list
                + self.PS200_list
                + self.uv_list
                + self.cfp_list
                + self.trigger_list
                + self.svm_list
                + self.suv_list
                + self.scale_list
                + self.ai_list
            )
            self.signal_list: list = [
                self.PS200_list,
                self.uv_list,
                self.degasser_list,
                self.degasser_list,
                self.suv_list,
                self.scale_list,
                self.ai_list
            ]
            self.signal_name_list = []
            self.project_name: str = configure["project name"]
            for item in self.liquid_pump_list:
                if "Post-wait(sec)" not in self.liquid_pumps[item]:
                    self.liquid_pumps[item]["Post-wait(sec)"] = 1
                if str(self.liquid_pumps[item]["Steps"])[0] not in ["+", "-"]:
                    self.liquid_pumps[item]["Steps"] = (
                        "-" + str(self.liquid_pumps[item]["Steps"])
                    )
            for item in self.PS200_list:
                if "Limit" not in self.PS200s[item]:
                    self.PS200s[item]["Limit"] = 250
                if "Slope" in self.PS200s[item]:
                    self.PS200s.pop(item)
            for item in self.ai_list:
                try:
                    int(self.ais[item]["Channel"])
                    self.analog_type[item] = "ads"
                except ValueError:
                    self.analog_type[item] = "ni"
            self.save_json()
        except Exception as e:
            log.error(e)

    def blank_json(self) -> None:
        """
        create blank config json file, and a method json file
        """
        self.com_ports = {}
        self.valves = {}
        self.liquid_pumps = {}
        self.degassers = {}
        self.PS200s = {}
        self.uvs = {}
        self.suvs = {}
        self.cfps = {}
        self.triggers = {}
        self.scales = {}
        self.svms = {}
        self.ais = {}
        self.project_name = "Default"
        self.save_json()
        self.list_methods = {}
        self.list_sequences = {}
        self.save_method_json()

    def save_json(self) -> None:
        """
        save variables to config.json
        """
        try:
            data = {}
            data["COMport"] = self.com_ports
            data["hardware"] = {
                "valve": self.valves,
                "liquid_pump": self.liquid_pumps,
                "degasser": self.degassers,
                "PS200": self.PS200s,
                "UV": self.uvs,
                "Stand-alone UV": self.suvs,
                "CFP": self.cfps,
                "Trigger": self.triggers,
                "Mt_scale": self.scales,
                "SVM": self.svms,
                "Analog_inputs": self.ais,
            }
            data["project name"] = self.project_name
            with open(self.config_file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            self.popup_info.emit("Error", e)
            log.error(e)

    def save_data(self, file_path: str, data: dict, fieldname: list) -> None:
        """
        method to save pressure, uv, uv_raw data

        Parameters
        ----------
        file_path : str
            save file into this file path
        data : dict
            data specified in Instrument.data_update method
        fieldname : str
            the field name in the data structure
        """
        try:
            file_path = file_path.replace("\\", "/")
            with open(
                file_path, mode="a", newline="", encoding="utf-8"
            ) as file:
                writer = csv.DictWriter(file, fieldnames=fieldname)
                if os.path.getsize(file_path) == 0:
                    writer.writeheader()
                writer.writerow(data)  # write data to file
        except Exception as e:
            self.popup_info.emit("Error", e)
            log.error(e)

    def read_method_json(self) -> None:
        """
        read method json file and get list methods
        """
        try:
            with open(self.method_file_path, "r", encoding="utf-8") as f:
                method_conf = json.load(f)
            self.list_methods = method_conf["method"]
            self.list_sequences = method_conf["sequence"]
        except Exception as e:
            self.popup_info.emit("Error", e)
            log.error(e)

    def save_method_json(self) -> None:
        """
        save methods list to method json file
        """
        try:
            data = {}
            data["method"] = self.list_methods
            data["sequence"] = self.list_sequences
            with open(self.method_file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            self.popup_info.emit("Error", e)
            log.error(e)

    def filename_generate(self, file_name: str) -> None:
        """
        generate a file name for saving data.  If a number is
        giving, check whether it exists.  if it exists, add 1 to counter
        and add to file name.  behind the counter, it also add the datetime

        Parameters
        ----------
        file_name : str
            given a file name
        """
        self.file_list()
        if file_name in self.folder_filelist:
            num = self.folder_filelist[file_name] + 1
        else:
            num = 1
        self.run_filename = f"{file_name}-{num:03}" + "-data.csv"
        self.filename_last = f"-{num:03}" + "-data.csv"
        file_name = file_name.rsplit("_", 1)[0]
        self.log_name.emit(file_name)
        self.DATA_PATH = os.path.join(self.RESULTS_PATH, self.run_filename)

    def file_list(self) -> None:
        """
        get all csv file names and count the number of files with same first
        part of name.
        """
        self.folder_filelist = {}
        tempfolderlist = []
        for filename in os.listdir(self.RESULTS_PATH):
            if filename[-8:] == "data.csv":
                tempfolderlist.append(filename)

        for count, filename in enumerate(tempfolderlist):
            filename_list = filename.split("-")
            filelist = filename_list[0]
            if filelist not in self.folder_filelist:
                self.folder_filelist[filelist] = int(filename_list[1])
            else:
                if int(filename_list[1]) > self.folder_filelist[filelist]:
                    self.folder_filelist[filelist] = int(filename_list[1])

    def set_baseline(self, xvalue: list, yvalue: list, num_count: int) -> list:
        """
        based on xvalue and y value, generate a baseline data set

        Args:
            xvalue (list): [xvalue start point, xvalue end point]
            yvalue (list): [yvalue start point, yvalue end point]
            num_count (int): data point number to generate
        Returns:
            list: generated x baseline list and y baseline list
        """
        x_incr = (xvalue[1] - xvalue[0]) / num_count
        y_incr = (yvalue[1] - yvalue[0]) / num_count
        x_baseline = np.array([])
        y_baseline = np.array([])
        for i in range(num_count):
            x_baseline = np.append(x_baseline, xvalue[0] + i * x_incr)
            y_baseline = np.append(
                y_baseline,
                yvalue[0] + i * y_incr,
            )
        return (x_baseline, y_baseline)

    def calculate_peak(self, file_path: str) -> float:
        """
        calculate the peak area

        Args:
            file_path (str): data file location

        Returns:
            float: return calculated area
        """
        time: list = []
        Y_value: list = []
        df: list = []
        with open(file_path, newline="") as csvfile:
            df_total = csv.reader(csvfile)
            titles: list = next(df_total)
            for index, name in enumerate(titles):
                df.append([])
                if "time" in name.lower():
                    timename = index
                if (
                    "mau" in name.lower()
                    or "absorbance" in name.lower()
                    or "adsorption" in name.lower()
                ):
                    adsorption_name = index
                if "volume" in name.lower():
                    volume_name = index
            for row in df_total:
                if not row:
                    continue
                if float(row[timename]) < self.plot_start:
                    continue
                for col, value in enumerate(row):
                    if not self.plot_stop:
                        df[col].append(float(value) if col != 0 else value)
                    else:
                        if row[timename] < self.plot_stop:
                            df[col].append(float(value) if col != 0 else value)

            time = df[timename]
            Y_value = df[adsorption_name]
            if "Sample volume [uL]" in titles:
                sample_volume = df[volume_name][1]
            else:
                sample_volume = 0
        (
            auc,
            peak,
            lBound,
            rBound,
            smoothSignal,
            smoothTime,
        ) = self.measurePeakSmooth(list(Y_value), list(time))

        xvalue = [
            smoothTime[lBound],
            smoothTime[rBound],
        ]
        yvale = [
            smoothSignal[lBound],
            smoothSignal[rBound],
        ]
        count = rBound - lBound + 1
        x_baseline, y_baseline = self.set_baseline(xvalue, yvale, count)
        y_correct = list(
            np.array(smoothSignal[lBound: rBound + 1]) - np.array(y_baseline)
        )
        area = round(np.trapz(y_correct, x_baseline), 2)

        return (
            sample_volume,
            area,
            round(smoothSignal[peak], 2),
            round(smoothTime[peak], 2),
            round((smoothTime[rBound] - smoothTime[lBound]), 2),
        )

    def smooth_data(self, time_1, signal_1, index) -> list:
        """
        smooth data points
        Args:
            signal_l (list): data to be find peak
            time_l (list): time data

        Returns:
            float
            area under calculation, peak time, left bound time,
            right bound time, smoothed signal list, smoothed time list
        """
        signal_a = np.array(signal_1)
        time = np.array(time_1)

        x = np.arange(
            round(time[0], 2),
            round(time[len(time) - 1], 2),
            self.spacing[index],
        )
        filtered = self.savitzky_golay(
            signal_a, window_size=self.win_size[index], order=3
        )

        smoothed = np.interp(x, time, filtered)

        grad = self.savitzky_golay(
            smoothed, window_size=5, order=2, deriv=1
        )  # gradient/first derivative
        curv = self.savitzky_golay(smoothed, window_size=5, order=2, deriv=2)

        return x, smoothed, grad, curv

    def measurePeakSmooth(self, i, x, smoothed, grad, curv) -> float:
        """
        Adapted original PI AreaOfLargestPeak to account for Midex data
        Args:
            signal_l (list): data to be find peak
            time_l (list): time data

        Returns:
            float
            area under calculation, peak time, left bound time,
            right bound time, smoothed signal list, smoothed time list
        """
        peaks = []
        lBounds = []
        rBounds = []
        aucs = []
        peak_h = []
        # Find all peaks
        idx = 0
        while idx < np.size(smoothed):
            while idx < np.size(smoothed) and grad[idx] <= 0:
                idx += 1

            while idx < np.size(smoothed) and grad[idx] > 0:
                idx += 1

            if idx < np.size(smoothed) - 1:
                peaks.append(idx)

        # Set thresholds
        th_grad = self.grad[i] * np.max(grad)
        th_curv = -self.curv[i] * np.min(curv)
        # print(th_grad)
        # print(th_curv)

        # th_grad = 0.03 * np.max(grad)
        # th_curv = -0.001 * np.min(curv)

        # Measure all peaks
        for peak in peaks:
            peak_h.append(smoothed[peak])
            # Find left bound
            idx = peak - 5
            while idx > 0 and grad[idx] > th_grad and curv[idx] < th_curv * 10:
                idx -= 1
            while idx > 0 and grad[idx] > th_grad and curv[idx] > -th_curv:
                idx -= 1
            while idx > 0 and smoothed[idx + 1] < smoothed[idx]:
                idx += 1
            lBound = np.max([idx, 0])

            # Find right bound
            idx = peak + 5
            while (
                idx < np.size(smoothed) - 1
                and grad[idx] < -th_grad
                and curv[idx] < th_curv * 10
            ):
                idx += 1
            while (
                idx < np.size(smoothed) - 1
                and grad[idx] < -th_grad
                and curv[idx] > -th_curv
            ):
                idx += 1
            while (
                idx < np.size(smoothed) - 1
                and smoothed[idx - 1] < smoothed[idx]
            ):
                idx -= 1
            rBound = np.min([idx, np.size(smoothed) - 1])

            # Get bound values
            val_left = smoothed[lBound]
            val_right = smoothed[rBound - 1]

            aucs.append(
                np.sum(smoothed[lBound:rBound])
                - val_left * (peak - lBound)
                - val_right * (rBound - peak)
            )
            lBounds.append(lBound)
            rBounds.append(rBound)
        # Select highest peak
        try:
            idx = np.argmax(peak_h)
            auc = aucs[idx]
            peak = peaks[idx]
            lBound = lBounds[idx]
            rBound = rBounds[idx]
        except ValueError:
            # no peaks found
            auc, peak, lBound = 0, 0, 0
            rBound = np.size(smoothed) - 1
        return auc, peak, lBound, rBound, smoothed, x

    def savitzky_golay(
        self, y, window_size, order, deriv=0, rate=1
    ) -> None | np.ndarray:
        """
        Apply the Savitzky-Golay filter to data.

        Parameters:
        y : array_like
            The input data to be smoothed.
        window_size : int
            The length of the filter window (i.e., the number of coefficients).
            window_size must be a positive odd integer.
        order : int
            The order of the polynomial used in the filtering.
            Must be less than window_size - 1.
        deriv : int, optional
            The order of the derivative to compute (default is 0,
            which means only smoothing).
        rate : int, optional
            The spacing of the derivative (default is 1).

        Returns:
        ys : ndarray
            The filtered data.
        """
        try:
            window_size = np.abs(np.int32(window_size))
            order = np.abs(np.int32(order))
            if window_size % 2 != 1 or window_size < 1:
                raise TypeError(
                    "window_size size must be a positive odd number"
                )
            if window_size < order + 2:
                raise TypeError(
                    "window_size is too small for the polynomial order"
                )
        except Exception as e:
            log.error(f"Error: {e}")
            return None

        half_window = (window_size - 1) // 2
        # Precompute the coefficients
        b = np.asmatrix(
            [
                [k**i for i in range(order + 1)]
                for k in range(-half_window, half_window + 1)
            ]
        )
        m = np.linalg.pinv(b).A[deriv] * rate**deriv * factorial(deriv)

        # Pad the signal at the extremes with values taken
        #  from the signal itself
        firstvals = y[0] - np.abs(y[1: half_window + 1][::-1] - y[0])
        lastvals = y[-1] + np.abs(y[-half_window - 1: -1][::-1] - y[-1])
        y = np.concatenate((firstvals, y, lastvals))

        ys = np.convolve(m[::-1], y, mode="valid")
        return ys
