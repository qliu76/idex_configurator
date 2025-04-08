from PySide6.QtWidgets import (
    QWidget,
    QFileDialog,
    QToolTip
)
from PySide6.QtGui import QCursor
import PySide6.QtCore as qtc
import json

from .import_list_ui_ui import Ui_Form
from model import SystemPara


class import_method_w(SystemPara, QWidget, Ui_Form):
    """
    class to choose import list
    """
    update_sig = qtc.Signal(dict)

    def __init__(self, file_loc) -> None:
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setWindowTitle("import method")

        self.ui.openfile_btn.clicked.connect(self.open_file)
        self.ui.importfile_btn.clicked.connect(self.import_file)
        self.ui.cancel_btn.clicked.connect(self.cancel_import)
        self.ui.import_list.itemClicked.connect(self.show_tooltip)
        self.file_loc = file_loc

    def open_file(self) -> None:
        method_file = QFileDialog.getOpenFileName(
            self.ui.openfile_btn,
            "Open existing method file",
            self.file_loc,
            "*.json"
        )[0]
        if method_file:
            self.ui.import_list.clear()
            with open(method_file, "r", encoding="utf-8") as f:
                self.file_method = json.load(f)["method"]
            for method in self.file_method:
                self.ui.import_list.addItem(method)

    def import_file(self) -> None:
        """
        import selected methods
        """
        selected = {}
        for method in self.ui.import_list.selectedItems():
            method_name = method.text()
            selected.update(
                {method_name: self.file_method[method_name]})
        self.update_sig.emit(selected)

    def cancel_import(self) -> None:
        """
        cancel import windown=
        """
        self.update_sig.emit(None)

    def show_tooltip(self) -> None:
        """
        showing method steps when a method is highlighted
        """
        text = ""
        highlighted_txt = self.ui.import_list.currentItem().text()
        steps = self.file_method[highlighted_txt]
        for step in steps:
            text += f"{step}\n"
        QToolTip.showText(QCursor.pos(), text, msecShowTime=10000)
        self.ui.import_list.setToolTip(text)
