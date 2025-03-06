import serial.tools.list_ports as ps
from PySide6.QtWidgets import (
    QWidget,
    QApplication
)
import sys

from .i2c_search_ui import Ui_Form
from ihslibrary import i2cadapter, htrs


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

    def get_com_port(self) -> None:
        """
        Get available COM port and add to drop down list
        """
        com_ports = []
        ports = ps.comports()
        for port, desc, hwid in sorted(ports):
            com_ports.append(port)
        self.ui.com_cb.addItems(com_ports)

    def search_i2c(self) -> None:
        """
        search i2c addresses
        """
        self.ui.search_btn.setVisible(False)
        comport = self.ui.com_cb.currentText()
        master_control = i2cadapter.I2CAdapter(port=comport)
        address_list = []
        master_control._ser.close()

        for address in range(7, 100):
            try:
                if address < 80:
                    valve = htrs.ValveHTRS(
                        is_i2c=True,
                        device_address=address,
                        serial_main=master_control,
                        timeout=0.5,
                    )
                    response = valve.get_valve_firmware()
                else:
                    ps200 = i2cadapter.PS200(
                        device_address=address,
                        serial_main=master_control,
                        timeout=0.5,
                    )
                    response = ps200.get_serial_number()
                if response != 0:
                    address_list.append(address)
                    self.ui.label_3.setText(
                        ", ".join(str(a) for a in address_list)
                    )
            except Exception:
                pass
        self.ui.search_btn.setVisible(True)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    MainWindow = Ui_Form()
    window = search_i2c()
    window.show()
    # MainWindow.setWindowTitle("S")

    sys.exit(app.exec())
