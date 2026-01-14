import logging
import time

# from datetime import datetime

from .instrument import Instrument
import PySide6.QtCore as qtc
from shared import Worker

log = logging.getLogger(__name__)


class WorkFlow(Instrument):
    sequence_num = qtc.Signal(list)

    def __init__(self) -> None:
        super(WorkFlow, self).__init__()
        log.info("start workflow module")
        self.running = False

    @qtc.Slot(int, list, list, bool, bool, list, list)
    def get_seq_list(
        self,
        cycle_num: int,
        list1: list[list[str]],
        list2: list[list[list[str]]],
        is_full_run: bool,
        is_quick_run: bool,
        quick_run_pos: list,
        method_times: list,
    ) -> None:
        """
        Get the workflow steps and convert to functions.
        compile the list of functions and their variables and
        store them i self.func and self.vari.
        Start a thread to run sequence based on the list of functions

        Parameters
        ----------
        cycle_num: cycle to run the methods
        list1 : list
            list of method names that will be run
        list2 : list
            list of steps of each method
        is_full_run : bool
            whether the run is a full sequence run or a method run
            True:  a full sequence run
            False: a single method run
        is_quick_run : bool
            whether it is running from method development tab
        """
        self.func: list[list[list]] = []
        self.vari: list[list[list]] = []
        self.samplelist: list = []
        self.func.clear()
        self.vari.clear()

        for sample_num, current_method in enumerate(list1):
            self.func.append([])
            self.vari.append([])

            for method_number, method in enumerate(list1[sample_num]):
                self.func[sample_num].append([])
                self.vari[sample_num].append([])

                for item in list2[sample_num][method_number]:
                    text = item.split()
                    if "uL/min" in text and "CFP" not in text:
                        index = text.index("at")
                        pump_name = " ".join(text[1:index])
                        running_pump = self.running_pumps[pump_name]
                        pump_index = self.liquid_pump_list.index(pump_name)
                        flow_rate = float(text[text.index("uL/min") - 1])
                        volume = float(text[text.index("uL") - 1])

                        if "Aspirate" in text:
                            bool = True
                        else:
                            bool = False
                        self.func[sample_num][method_number].append(
                            self.run_liquid_pump
                        )
                        self.vari[sample_num][method_number].append(
                            [running_pump, pump_index, bool, flow_rate, volume]
                        )
                    elif "Home" in text:
                        pump_name = " ".join(text[1:])
                        running_pump = self.running_pumps[pump_name]
                        pump_index = self.liquid_pump_list.index(pump_name)
                        self.func[sample_num][method_number].append(
                            self.home_liquid_pump
                        )
                        self.vari[sample_num][method_number].append(
                            [pump_index, running_pump]
                        )
                    elif "Wait" in text:
                        if (
                            "minutes" in text
                            or "minute" in text
                            or "min" in text
                            or "mins" in text
                        ):
                            waittime = float(text[text.index("for") + 1]) * 60
                        if (
                            "seconds" in text
                            or "second" in text
                            or "sec" in text
                            or "secs" in text
                        ):
                            waittime = float(text[text.index("for") + 1])
                        self.func[sample_num][method_number].append(
                            self.wait_time
                        )
                        self.vari[sample_num][method_number].append([waittime])
                    elif "Move" in text:
                        index = text.index("to")
                        sel_valve_name = " ".join(text[1:index])
                        valve = self.running_valves[sel_valve_name]
                        index = text.index("position")
                        sel_valve_pos = text[index + 1]
                        port = int(sel_valve_pos)
                        if len(text[index:]) > 2:
                            mode = text[-1]
                        else:
                            mode = "default"
                        self.func[sample_num][method_number].append(
                            self.move_valve
                        )
                        self.vari[sample_num][method_number].append(
                            [valve, port, mode]
                        )
                    elif "System" in text:
                        on_off = text[text.index("logging") + 1]
                        if on_off == "Start":
                            index1 = text.index("at")
                            index2 = text.index("sec/sample")
                            speed = " ".join(text[index1 + 1: index2])
                            freq = float(speed)
                        else:
                            freq = 0
                        self.func[sample_num][method_number].append(
                            self.turn_logging
                        )
                        self.vari[sample_num][method_number].append(
                            [on_off, freq]
                        )
                    elif item.startswith("Fast logging"):
                        on_off = text[-1]
                        uv_name = " ".join(text[2:-1])
                        self.func[sample_num][method_number].append(
                            self.uv_high_logging
                        )
                        self.vari[sample_num][method_number].append(
                            [uv_name, on_off]
                        )
                    elif "Set" in text:
                        index = text.index("at")
                        vac_pump_sel_name = " ".join(text[1:index])
                        vac_pump = self.running_degassers[vac_pump_sel_name]
                        vac_level = float(text[text.index("mmHg") - 1])
                        self.func[sample_num][method_number].append(
                            self.start_vacuum_pump
                        )
                        self.vari[sample_num][method_number].append(
                            [vac_pump, vac_level]
                        )
                    elif item.startswith("Turn"):
                        action = text[1]
                        uv_name = " ".join(text[2:])
                        if action == "ON":
                            state = 1
                        else:
                            state = 0
                        self.func[sample_num][method_number].append(
                            self.set_uv_state
                        )
                        self.vari[sample_num][method_number].append(
                            [uv_name, state]
                        )
                    elif item.startswith("Balance"):
                        uv_name = " ".join(text[1:])
                        self.func[sample_num][method_number].append(
                            self.balance_uv
                        )
                        self.vari[sample_num][method_number].append([uv_name])
                    elif "CFP" in text:
                        index = text.index("at")
                        cfp_name = " ".join(text[2:index])
                        cfp = self.running_cfps[cfp_name]
                        flow_rate = float(text[text.index("uL/min") - 1])
                        cfp_index = self.cfp_list.index(cfp_name)
                        self.func[sample_num][method_number].append(
                            self.run_cfp
                        )
                        self.vari[sample_num][method_number].append(
                            [cfp_index, cfp, flow_rate]
                        )
                    elif "Trigger" in text:
                        trigger_name = " ".join(text[2:-2])
                        trigger_action = text[-2]
                        trigger = self.running_triggers[trigger_name]
                        self.func[sample_num][method_number].append(
                            self.start_trigger
                        )
                        self.vari[sample_num][method_number].append(
                            [trigger, trigger_action]
                        )
                    elif "SVM" in text:
                        svm_name = text[1]
                        svm_on_off = text[2]
                        channel = text[-1]
                        self.func[sample_num][method_number].append(
                            self.svm_operation
                        )
                        self.vari[sample_num][method_number].append(
                            [svm_name, svm_on_off, int(channel)]
                        )
                    else:
                        self.msg_box.emit(
                            "Error", "Not recognized sequence step!"
                        )
        self.worker1 = Worker(
            self.run_sequence,
            is_full_run,
            list1,
            cycle_num,
            is_quick_run,
            quick_run_pos,
            method_times,
        )
        self.threadpool.start(self.worker1)

    def run_sequence(
        self,
        is_full_run: bool,
        list1: list[list[str]],
        cycle_num: int,
        is_quick_run: bool,
        quick_run_pos: list,
        method_times: list,
    ) -> None:
        """
        Run workflow according to get_seq_list function

        Parameters
        ----------
        is_full_run : bool
            whether the run is a full sequence run or a method run
            True:  a full sequence run
            False: a single method run
        list1 : list[list[str]]
            list of method  names for each sample that will be run
        cycle number : int
            number of cycle to run
        is_quick_run : bool
            whether it is running from method development tab
        """
        self.stop_run = False
        if self.system_log_sig and self.system_logging:
            self.start_system_logging.emit(False)
        for cycle in range(cycle_num):
            for sample_num, current_sample in enumerate(self.func):
                if self.stop_run:
                    break
                log.info("Start workflow")
                self.filed_saved = False
                for method_num, method in enumerate(self.func[sample_num]):
                    for num in range(method_times[method_num]):
                        self.data_converted = False
                        self.run_status.emit(True)
                        self.delete_vline.emit(True)
                        log.info(
                            f"Start method '{list1[sample_num][method_num]}'"
                        )
                        if self.log_file and self.running_list_name != "":
                            self.file_name = (
                                f"{self.running_list_name}"
                                + f"_{list1[sample_num][method_num]}"
                            )
                            self.filename_generate(self.file_name)
                        if self.stop_run:
                            break
                        for step in range(
                            len(self.func[sample_num][method_num])
                        ):
                            if self.stop_run:
                                break
                            if is_quick_run:
                                pos = [quick_run_pos[step], len(quick_run_pos)]
                            else:
                                pos = []
                            self.sequence_num.emit(
                                [
                                    cycle,
                                    method_num,
                                    step,
                                    is_full_run,
                                    is_quick_run,
                                    pos,
                                    num + 1,
                                ]
                            )
                            self.func[sample_num][method_num][step](
                                *self.vari[sample_num][method_num][step]
                            )
                    self.delete_vline.emit(True)
                    time.sleep(1)
                self.run_status.emit(False)
        self.running_list_name = ""

        if self.stop_run:
            log.info("Workflow terminated, Please dispense pump")
            self.stop_run = False
            # self.run_status.emit(True)
            # for i, running_pump in enumerate(self.running_pumps):
            #     self.full_dispense_pump(i, running_pump)
            self.run_status.emit(False)
        self.log_and_show("Run Finished")

    def wait_time(self, time_sec: float) -> None:
        """
        wait time (time_sec seconds)

        Parameters
        ----------
        time_sec : float
            time to wait, in seconds
        """
        time1 = time.time()
        start = 0
        while start < time_sec and not self.stop_run:
            (
                time.sleep(time1 + start + 1 - time.time())
                if time1 + start + 1 - time.time() > 0
                else time.sleep(0)
            )
            start += 1

    # def full_dispense_pump(
    #         self,
    #         pump_num: int,
    #         running_pump: object) -> None:
    #     """
    #     dispense everything to waste line
    #     first get the pump position, and convert it to volume,
    #     then dispense the calculated volume+10uL
    #     """
    #     try:
    #         self.delete_vline.emit(True)
    #         pos = self.get_liquid_pump_position(running_pump)
    #         log.info(f"pump position at {pos}")
    #         pump_name = self.liquid_pump_list[pump_num]
    #         pump_step = self.liquid_pumps[pump_name]["Steps"]
    #         pump_volume = self.liquid_pumps[pump_name]["Volume"]
    #         vol = round((pump_step - pos) / pump_step * pump_volume + 10)
    #         self.log_and_show("Fully Dispensing pump")
    #         self.run_liquid_pump(running_pump, pump_num, False, 2500, vol)
    #         self.log_and_show("pump fully dispensed")
    #         pos = self.get_liquid_pump_position(running_pump)
    #         log.info(f"current pump position at {pos}")
    #     except Exception as e:
    #         log.error("failed to home pump")
    #         log.error(e)

    def log_and_show(self, msg: str) -> None:
        """
        log the info and show the message in status bar

        Args:
            msg (str): message to be logged and shown
        """
        log.info(msg)
        self.status_update.emit(msg)
