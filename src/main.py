"""
main module to start the application. It also define the log file location
"""

import logging
from logging.handlers import RotatingFileHandler
import sys
import os

from PySide6.QtWidgets import QApplication, QSystemTrayIcon, QMenu
from PySide6.QtGui import QIcon, QAction
from PySide6.QtCore import QLockFile

from view import IdexConfigurator

if getattr(sys, "frozen", False):
    # we are running in executable mode
    APP_DIR = os.path.dirname(sys.executable)  # location of exe
    temp = sys._MEIPASS
    icon_file_path = temp + "//src//view//icon.ico"
    import pyi_splash
else:
    # we are running in a normal Python environment
    APP_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    icon_file_path = APP_DIR + "//src//view//icon.ico"

log_PATH = os.path.join(APP_DIR, "Logs")
os.makedirs(log_PATH, exist_ok=True)

try:
    from ctypes import windll
    myappid = 'IDEX_HS.IDEX_Configurator.version2.5'
    windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
except ImportError:
    pass

if __name__ == "__main__":

    # set up logging environment
    log_file = APP_DIR + "//Logs//log.log"
    lock_flie = APP_DIR + "//Logs//lockfile.lock"

    rfh = RotatingFileHandler(
        filename=log_file,
        mode="a",
        maxBytes=5 * 1024 * 1024,
        backupCount=2,
        encoding=None,
        delay=False,
    )
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s: [%(levelname)s]: %(name)s: %(message)s",
        datefmt="%y-%m-%d %H:%M:%S ",
        handlers=[rfh],
    )
    logging.getLogger("IHSLogger").setLevel(logging.CRITICAL)
    logging.info("--------------------------------")
    logging.info("Program starts!")

    lockfile = QLockFile(lock_flie)
    if not lockfile.tryLock(100):
        logging.info("Another instance of the program is running")
        raise SystemExit("Another instance of the program is running")
    # start program
    try:
        app = QApplication(sys.argv)
        window = IdexConfigurator()
        # create system tray icon
        tray_icon = QSystemTrayIcon(QIcon(icon_file_path))
        tray_icon.setToolTip("idex_configurator".title())
        tray_icon.setVisible(True)

        menu = QMenu()

        show_action = QAction("Show")
        show_action.triggered.connect(lambda: window.show())
        menu.addAction(show_action)

        minimize_action = QAction("Minimize")
        minimize_action.triggered.connect(lambda: window.hide())
        menu.addAction(minimize_action)

        exit_action = QAction("Exit")
        exit_action.triggered.connect(app.quit)
        menu.addAction(exit_action)

        tray_icon.setContextMenu(menu)
        # show the window
        window.show()
        if getattr(sys, 'frozen', False):
            pyi_splash.close()
    except Exception as e:
        logging.error(e)
        raise SystemExit("Cannot start program, terminate code")

    sys.exit(app.exec())
    lockfile.unlock()
