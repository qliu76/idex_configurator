import serial.tools.list_ports as ps
from PySide6.QtWidgets import (
    QWidget,
    QApplication,
    QMessageBox
)
import sys
import logging

from .i2c_search_ui import Ui_Form
from ihslibrary.rheolink import RheoPump, RheoValve
from ihslibrary.usbi2c import PS200, AdapterBase, SIB
from ihslibrary.cc import DPP
from ihslibrary.idex import IdexDegasser, IdexUV

logging.getLogger("ihslibrary.rheolink.rheovalve").setLevel(logging.CRITICAL)
logging.getLogger("ihslibrary.usbi2c.ps200").setLevel(logging.CRITICAL)

log = logging.getLogger("i2c search")


class search_i2c(QWidget, Ui_Form):
    """
    class to search i2c addresses on a COM port
    """
    def __init__(self) -> None:
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setWindowTitle("Search I2C addresses")

        self.get_com_port()
        self.ui.search_btn.clicked.connect(self.search_i2c)
        self.ui.change_btn.clicked.connect(self.change_address)
        self.ui.refresh_btn.clicked.connect(self.get_com_port)
        self.item_list = [self.ui.pump_rb,
                          self.ui.valve_rb,
                          self.ui.degasser_rb,
                          self.ui.ps200_rb,
                          self.ui.uv_rb,
                          self.ui.cc_rb,
                          self.ui.suv_rb]
        self.protocol = [RheoPump,
                         RheoValve,
                         IdexDegasser,
                         PS200,
                         SIB,
                         DPP,
                         IdexUV]

    def get_com_port(self) -> None:
        """
        Get available COM port and add to drop down list
        """
        com_ports = []
        ports = ps.comports()
        for port, desc, hwid in sorted(ports):
            com_ports.append(port)
        self.ui.com_cb.clear()
        self.ui.com_cb.addItems(com_ports)

    def connect_port(self, port: str) -> None:
        """
        connect to port

        Args:
            port (str): com port
        """
        try:
            self.master_control = AdapterBase(port=port)
            self.address_list = []
            return 1
        except Exception as e:
            log.error(e)
            return 0

    def search_i2c(self) -> None:
        """
        search i2c addresses
        """
        self.ui.search_btn.setVisible(False)
        comport = self.ui.com_cb.currentText()
        connected = self.connect_port(comport)
        if connected != 1:
            QMessageBox.information(
                self,
                "COM port not available",
                f"Cannot open {comport} ",
            )
            return
        self.master_control.close()
        log.info("Start to search i2c addresses")
        for address in range(7, 100):
            try:
                if address < 80:
                    valve = RheoValve(
                        is_i2c=True,
                        device_address=address,
                        serial_controller=self.master_control,
                        timeout=0.1,
                    )
                    response = valve.get_valve_firmware()
                else:
                    ps200 = PS200(
                        device_address=address,
                        serial_controller=self.master_control,
                        timeout=0.1,
                    )
                    response = ps200.get_serial_number()
                if response != 0:
                    self.address_list.append(address)
                    self.ui.label_3.setText(
                        ", ".join(str(a) for a in self.address_list)
                    )
            except Exception:
                pass
        addres_text = self.ui.label_3.text().replace(",", "").split(" ")
        log.info(f"Found i2c address: {addres_text}")
        self.ui.address_cb.clear()
        self.ui.address_cb.addItems(addres_text)
        self.master_control.close()
        self.ui.search_btn.setVisible(True)

    def change_address(self) -> None:
        """
        change I2C address of a component
        """
        self.ui.label_3.setText("")
        ready = False
        old_address_txt = self.ui.address_cb.currentText()
        if old_address_txt:
            old_address = int(old_address_txt)
            ready = True
        else:
            QMessageBox.information(
                self,
                "Missing old number",
                "Please choose an old address!",
            )
        new_address_txt = self.ui.new_address_le.text()
        if new_address_txt and ready:
            if new_address_txt.isdigit():
                new_address = int(new_address_txt)
                ready = True
            else:
                ready = False
                QMessageBox.information(
                    self,
                    "Numbers only",
                    "Please put numbers only!",
                )
        else:
            QMessageBox.information(
                self,
                "Missing number",
                "Please put new address!",
            )
        if ready:
            for num, radio in enumerate(self.item_list):
                if radio.isChecked():
                    self.checked = num
            if self.checked in [0, 1, 2, 5, 6]:
                item = self.protocol[self.checked](
                    is_i2c=True,
                    device_address=old_address,
                    serial_controller=self.master_control
                )
            elif self.checked == 3:
                item = self.protocol[self.checked](
                    device_address=old_address,
                    serial_controller=self.master_control
                )
            elif self.checked == 4:
                item = self.protocol[self.checked](
                    device_address=old_address,
                    serial_main=self.master_control
                )
            changed = item.change_device_address(new_address)
            if changed == 1:
                log.info(
                    f"changed i2c address from {old_address} to {new_address}")
                self.master_control.close()
                QMessageBox.information(
                    self,
                    "I2C address changed",
                    "Please cycle power and refresh!",
                )
            else:
                QMessageBox.information(
                    self,
                    f"Fail to change I2C address {old_address}",
                    "Please check!",
                )
        self.master_control._ser.close()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    MainWindow = Ui_Form()
    window = search_i2c()
    window.show()
    # MainWindow.setWindowTitle("S")

    sys.exit(app.exec())
