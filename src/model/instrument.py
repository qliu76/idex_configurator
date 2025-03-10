# import csv
import logging
import time
from collections import deque
from datetime import datetime
import math

import numpy as np
import PySide6.QtCore as qtc

from .hardware import Hardware

log = logging.getLogger(__name__)
point_num = 720


class Instrument(Hardware):
    """
    class define the actions of the components of the Instrument.
    it also includes the signals send to update_UI  to change UI display

    Parameters
    ----------
    Hardware : class
        Class to define the communication to the hardware to
        eliminate multiple visits on the same COM port at the same time
    """

    def __init__(self) -> None:
        super(Instrument, self).__init__()
        log.info("start instrument")
        log.info("instantiate an instrument class")

        # initiate variables
        self.start_time1 = time.time()
        self.start_time2 = time.time()

        self.start_run: bool = False  # flag to start run

    def create_data_lists(
        self, pressure_length: int, uv_length: int, degasser_length: int
    ) -> None:
        """
        create deque lists for pressure and uv

        Args:
            pressure_length (int): number of pressure sensors
            uv_length (int): number of UV detectors
        """

        self.time_save: deque = deque(np.array([]), maxlen=point_num)
        self.pressure_data: list = []
        self.uv_data: list = []
        self.vacuum_level_data: list = []
        self.vacuum_rpm_data: list = []
        for _ in range(pressure_length):
            self.pressure_data.append(deque(np.array([]), maxlen=point_num))
        for _ in range(uv_length):
            self.uv_data.append(deque(np.array([]), maxlen=point_num))
        for _ in range(degasser_length):
            self.vacuum_level_data.append(
                deque(np.array([]), maxlen=point_num)
            )
            self.vacuum_rpm_data.append(deque(np.array([]), maxlen=point_num))

    def data_update(self) -> None:
        """
        function to update data from pressure transducer,
        UV raw, and convert UV raw to UV adsorption unit.
        it sends data to plot module for real time plotting
        """
        pressure_data = self.get_data()[0]
        uv_data = self.get_data()[1]
        vacuum_level_data = self.get_data()[2]
        vacuum_rpm_data = self.get_data()[3]
        new_data = [datetime.now(), time.time()]
        if (
            len(pressure_data) > 0
            or len(uv_data) > 0
            or len(vacuum_level_data) > 0
        ):
            if len(pressure_data) > 0:
                new_data.append(*pressure_data)
            if len(uv_data) > 0:
                new_data.append(*uv_data)
            if len(vacuum_level_data) > 0:
                new_data.append(*vacuum_level_data)
                new_data.append(*vacuum_rpm_data)
            self.data_send.emit(new_data)

    @qtc.Slot(list)
    def send_data_to_plot(self, data_list: list) -> None:
        """
        function to convert data from raw to data can be plotted

        Args:
            data_list (list): data list from self.data_update
        """
        if abs(self.start_time1 - self.start_time2) > 1:
            self.time_save = deque(
                (
                    np.array(self.time_save)
                    - (self.start_time2 - self.start_time1)
                ),
                maxlen=point_num,
            )
            self.start_time1 = self.start_time2
        self.time_save.append(round((data_list[1] - self.start_time2), 1))
        for i, pressure in enumerate(self.pressure_data):
            pressure.append(data_list[i + 2])
        pre_length = len(self.pressure_data)
        for i, uv_data in enumerate(self.uv_data):
            uv_raw_data = data_list[i + 2 + pre_length]
            if uv_raw_data < 10:
                uv_raw_data = 40
            self.uv_data.append(
                round(
                    1000
                    * math.log10(
                        (self.zero_uv[i] - self.black_uv[i])
                        / (uv_raw_data - self.black_uv[i])
                        if self.uv_status[i]
                        else 1
                    ),
                    3,
                )
            )
        uv_len = len(self.uv_data)
        for i, vac_level in enumerate(self.vacuum_level_data):
            vac_level.append(data_list[i + 2 + pre_length + uv_len])
        vac_len = len(self.vacuum_level_data)
        for i, vac_rpm in enumerate(self.vacuum_rpm_data):
            vac_rpm.append(data_list[i + 2 + pre_length + uv_len + vac_len])

        # self.data_generated.emit(
        #     np.array(self.time_save),
        #     np.array(self.pressure_data),
        #     np.array(self.uv_data),
        #     np.array(self.vacuum_level_data),
        #     np.array(self.vacuum_rpm_data)
        # )

    def turn_logging(self, sig: str) -> None:
        """
        function to start/stop logging

        Parameters
        ----------
        sig : str
            "Start":start logging
            "Stop": stop logging
        """
        if sig == "Start":
            log.info("start logging")
            self.data_list = []
            self.data_count = 0
            self.log_flag = True
            # self.delete_vline.emit(True)
        else:
            self.log_flag = False
            log.info("stop logging")
            # if not self.stop_run:
            #     self.save_log_data()
            self.data_list.clear()

    def stop_current_run(self) -> None:
        """
        turn stop_run signal to True and stop the current run
        """
        self.stop_run = True
        self.msg_box.emit("Wait", "Please wait for current step to finish!")
