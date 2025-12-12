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

logging.getLogger("ihslibrary.IdexDegasser").setLevel(logging.FATAL)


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

        self.start_run: bool = False  # flag to start run
        self.inter = 500

    def create_data_lists(
        self,
        pressure_length: int,
        uv_length: int,
        degasser_length: int,
        suv_length: int,
        scale_length: int,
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
        self.suv_data: list = []
        self.vacuum_level_data: list = []
        self.vacuum_rpm_data: list = []
        self.scale_data: list = []
        for _ in range(pressure_length):
            self.pressure_data.append(deque(np.array([]), maxlen=point_num))
        for _ in range(uv_length):
            self.uv_data.append(deque(np.array([]), maxlen=point_num))
        for _ in range(suv_length):
            self.suv_data.append(deque(np.array([]), maxlen=point_num))
        for _ in range(scale_length):
            self.scale_data.append(deque(np.array([]), maxlen=point_num))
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
        data_set = self.get_data()
        pressure_data = data_set[0]
        uv_data = data_set[1]
        vacuum_level_data = data_set[2]
        vacuum_rpm_data = data_set[3]
        suv_data = data_set[4]
        scale_data = data_set[5]
        new_data = [datetime.now(), time.time()]
        if (
            len(pressure_data) > 0
            or len(uv_data) > 0
            or len(vacuum_level_data) > 0
            or len(suv_data) > 0
            or len(scale_data) > 0
        ):
            if len(pressure_data) > 0:
                for data in pressure_data:
                    new_data.append(data)
            if len(uv_data) > 0:
                for data in uv_data:
                    new_data.append(data)
            if len(vacuum_level_data) > 0:
                for data in vacuum_level_data:
                    new_data.append(data)
                for data in vacuum_rpm_data:
                    new_data.append(data)
            if len(suv_data) > 0:
                for data in suv_data:
                    new_data.append(data)
            if len(scale_data) > 0:
                for data in scale_data:
                    new_data.append(data)
            self.data_send.emit(new_data)

    @qtc.Slot(list)
    def send_data_to_plot(self, data_list: list) -> None:
        """
        function to convert data from raw to data can be plotted

        Args:
            data_list (list): data list from self.data_update
        """
        if self.start_time1 != self.start_time2:
            self.time_save = deque(
                (
                    np.array(self.time_save)
                    - (self.start_time2 - self.start_time1)
                ),
                maxlen=point_num,
            )
            self.start_time1 = self.start_time2
            self.data_converted = True
        self.time_save.append(round((data_list[1] - self.start_time2), 1))
        for i, pressure in enumerate(self.pressure_data):
            pressure.append(data_list[i + 2])
        pre_length = len(self.pressure_data)
        for i, uv_data in enumerate(self.uv_data):
            uv_raw_data = data_list[i + 2 + pre_length]
            if uv_raw_data is not np.nan:
                if uv_raw_data < self.black_uv[i] + 10:
                    uv_raw_data = self.black_uv[i] + 10
                uv_data.append(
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
            else:
                uv_data.append(np.nan)
        uv_len = len(self.uv_data)
        for i, vac_level in enumerate(self.vacuum_level_data):
            vac_level.append(data_list[i + 2 + pre_length + uv_len])
        vac_len = len(self.vacuum_level_data)
        for i, vac_rpm in enumerate(self.vacuum_rpm_data):
            vac_rpm.append(data_list[i + 2 + pre_length + uv_len + vac_len])
        vac_rpm_len = len(self.vacuum_rpm_data)
        for i, suv_data in enumerate(self.suv_data):
            suv_raw_data = data_list[
                i + 2 + pre_length + uv_len + vac_len + vac_rpm_len
            ]
            if suv_raw_data is not np.nan:
                if suv_raw_data < self.black_suv[i] + 10:
                    suv_raw_data = self.black_suv[i] + 10
                suv_data.append(
                    round(
                        1000
                        * math.log10(
                            (self.zero_suv[i] - self.black_suv[i])
                            / (suv_raw_data - self.black_suv[i])
                            if self.suv_status[i]
                            else 1
                        ),
                        3,
                    )
                )
            else:
                suv_data.append(np.nan)
        suv_len = len(self.suv_data)
        for i, scale_data in enumerate(self.scale_data):
            if len(scale_data) > 0:
                old_data = scale_data[-1]
            data = data_list[i + 2 + pre_length + uv_len + vac_len + suv_len]
            if data:
                scale_data.append(
                    float(data)
                )
            else:
                if len(scale_data) > 0:
                    scale_data.append(old_data)
                else:
                    scale_data.append(0)
