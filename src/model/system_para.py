import json
import logging
import os
# import shutil
import sys
import csv
import time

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
        ]
        self.disable_zero_uv_button = True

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
                self.APP_DIR, "src//view//icon.ico")
        else:
            self.APP_DIR = os.path.dirname(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            )
            self.system_config_path = os.path.join(self.APP_DIR, "src//config")
            os.makedirs(self.system_config_path, exist_ok=True)
            self.icon_file_path = os.path.join(
                self.APP_DIR, "src//view//icon.ico")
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
            self.svms: dict = configure["hardware"]["SVM"]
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
            self.svm_list: list = list(self.svms.keys())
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
            )
            self.signal_list = [
                self.PS200_list,
                self.uv_list,
                self.degasser_list,
                self.degasser_list,
                self.suv_list,
            ]
            self.signal_name_list = []
            self.project_name: str = configure["project name"]
            for item in self.liquid_pump_list:
                if "Post-wait(sec)" not in self.liquid_pumps[item]:
                    self.liquid_pumps[item]["Post-wait(sec)"] = 1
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
        self.svms = {}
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
                "SVM": self.svms,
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
