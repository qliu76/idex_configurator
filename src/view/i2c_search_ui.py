# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'i2c_search.ui'
##
## Created by: Qt User Interface Compiler version 6.8.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QRadioButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(387, 554)
        Form.setStyleSheet(u"QPushButton{\n"
"	font: 75 10pt \"Arial\";\n"
"	border: 1px solid #8f8f91;\n"
"	min-width: 20px;\n"
"	border-radius: 10px;\n"
"	background-color: rgb(240, 246, 255);\n"
"}\n"
"\n"
"QPushButton:disabled{\n"
"		background-color:rgb(230, 230, 230);\n"
"}\n"
"QPushButton:hover{\n"
"		background-color:rgb(0, 255, 0);\n"
"}\n"
"QPushButton:pressed{\n"
"		background-color:rgb(0, 255, 0);\n"
"}\n"
"\n"
"QLabel{\n"
"	\n"
"	font: 10pt \"Arial\";\n"
"}\n"
"\n"
"QTabWidget{\n"
"	font: 75 12pt \"Arial\";\n"
"}\n"
"\n"
"QTabWidget::pane{\n"
"	border-top: 2px solid #c2c7cb;\n"
"}\n"
"\n"
"QTabWidget::tab-bar{\n"
"	left: 5px;\n"
"	alignment: center;\n"
"	border-right: 2px solid #c2c7cb;\n"
"}\n"
"\n"
"QTabBar::tab:selected{\n"
"\n"
"	background-color: rgb(0, 255, 0);\n"
"	font: Italic;\n"
"}\n"
"\n"
"QTabBar::tab{\n"
"	height: 30px;\n"
"	border: 2px solid #c4c4c3;\n"
"	border-bottom-color: #C2C7CB;\n"
"	border-top-left-radius: 4px;\n"
"	border-top-right-radius:4px;\n"
"	min-width: 18ex;\n"
"	background: qlineargradient(x1: 0,"
                        " y1: 0, x2: 0, y2: 1,\n"
"                                stop: 0 #fafafa, stop: 0.4 #f4f4f4,\n"
"                                stop: 0.5 #e7e7e7, stop: 1.0 #fafafa);\n"
"	/*width: 200px;*/\n"
"}\n"
"\n"
"QComboBox{\n"
"	font: 10pt \"Arial\";\n"
"	background-color: rgb(255,255,255);\n"
"}\n"
"\n"
"QLineEdit{background-color: rgb(255,255,255)}\n"
"QLineEdit{font: 75 8pt \"MS Shell Dlg 2\";}\n"
"\n"
"QListWidget{\n"
"	background-color: rgb(243, 243, 243);\n"
"	}\n"
"\n"
"QListWidget::item:selected{\n"
"	\n"
"	background-color: rgb(106, 106, 106);\n"
"	}\n"
"\n"
"QListWidget:disabled{\n"
"	background-color: rgb(230, 230, 230)\n"
"	}")
        self.horizontalLayout = QHBoxLayout(Form)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.frame)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frame_2 = QFrame(self.frame)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(-1, 4, -1, 4)
        self.label = QLabel(self.frame_2)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(16777215, 50))
        self.label.setSizeIncrement(QSize(0, 0))
        self.label.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_2.addWidget(self.label)

        self.com_cb = QComboBox(self.frame_2)
        self.com_cb.setObjectName(u"com_cb")
        self.com_cb.setMaximumSize(QSize(16777215, 35))
        self.com_cb.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_2.addWidget(self.com_cb)

        self.refresh_btn = QPushButton(self.frame_2)
        self.refresh_btn.setObjectName(u"refresh_btn")
        self.refresh_btn.setMinimumSize(QSize(22, 50))
        self.refresh_btn.setMaximumSize(QSize(16777215, 50))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(10)
        font.setBold(False)
        font.setItalic(False)
        self.refresh_btn.setFont(font)

        self.horizontalLayout_2.addWidget(self.refresh_btn)


        self.verticalLayout.addWidget(self.frame_2)

        self.search_btn = QPushButton(self.frame)
        self.search_btn.setObjectName(u"search_btn")
        self.search_btn.setMinimumSize(QSize(22, 50))
        self.search_btn.setMaximumSize(QSize(16777215, 16777215))
        self.search_btn.setFont(font)

        self.verticalLayout.addWidget(self.search_btn)

        self.frame_3 = QFrame(self.frame)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_3)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(-1, 4, -1, 4)
        self.label_2 = QLabel(self.frame_3)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"font: 11pt \"MS Shell Dlg 2\";")

        self.verticalLayout_2.addWidget(self.label_2)

        self.label_3 = QLabel(self.frame_3)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"background-color: rgb(170, 255, 255);\n"
"font: 75 12pt \"MS Shell Dlg 2\";")

        self.verticalLayout_2.addWidget(self.label_3)


        self.verticalLayout.addWidget(self.frame_3)

        self.frame_4 = QFrame(self.frame)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_4)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, -1, 0, 0)
        self.label_4 = QLabel(self.frame_4)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"font: 75 14pt \"MS Shell Dlg 2\";")
        self.label_4.setAlignment(Qt.AlignCenter)

        self.verticalLayout_3.addWidget(self.label_4)

        self.frame_6 = QFrame(self.frame_4)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_6)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.pump_rb = QRadioButton(self.frame_6)
        self.pump_rb.setObjectName(u"pump_rb")

        self.verticalLayout_4.addWidget(self.pump_rb)

        self.valve_rb = QRadioButton(self.frame_6)
        self.valve_rb.setObjectName(u"valve_rb")

        self.verticalLayout_4.addWidget(self.valve_rb)

        self.degasser_rb = QRadioButton(self.frame_6)
        self.degasser_rb.setObjectName(u"degasser_rb")

        self.verticalLayout_4.addWidget(self.degasser_rb)

        self.ps200_rb = QRadioButton(self.frame_6)
        self.ps200_rb.setObjectName(u"ps200_rb")

        self.verticalLayout_4.addWidget(self.ps200_rb)

        self.uv_rb = QRadioButton(self.frame_6)
        self.uv_rb.setObjectName(u"uv_rb")

        self.verticalLayout_4.addWidget(self.uv_rb)

        self.cc_rb = QRadioButton(self.frame_6)
        self.cc_rb.setObjectName(u"cc_rb")

        self.verticalLayout_4.addWidget(self.cc_rb)

        self.suv_rb = QRadioButton(self.frame_6)
        self.suv_rb.setObjectName(u"suv_rb")

        self.verticalLayout_4.addWidget(self.suv_rb)


        self.verticalLayout_3.addWidget(self.frame_6)

        self.frame_5 = QFrame(self.frame_4)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, 0, -1, -1)
        self.label_5 = QLabel(self.frame_5)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_3.addWidget(self.label_5)

        self.address_cb = QComboBox(self.frame_5)
        self.address_cb.setObjectName(u"address_cb")
        self.address_cb.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_3.addWidget(self.address_cb)

        self.label_6 = QLabel(self.frame_5)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_3.addWidget(self.label_6)

        self.new_address_le = QLineEdit(self.frame_5)
        self.new_address_le.setObjectName(u"new_address_le")
        self.new_address_le.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_3.addWidget(self.new_address_le)


        self.verticalLayout_3.addWidget(self.frame_5)

        self.change_btn = QPushButton(self.frame_4)
        self.change_btn.setObjectName(u"change_btn")
        self.change_btn.setMinimumSize(QSize(22, 50))
        self.change_btn.setFont(font)

        self.verticalLayout_3.addWidget(self.change_btn)


        self.verticalLayout.addWidget(self.frame_4)


        self.horizontalLayout.addWidget(self.frame)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"COM Ports", None))
        self.refresh_btn.setText(QCoreApplication.translate("Form", u"Refresh", None))
        self.search_btn.setText(QCoreApplication.translate("Form", u"Search", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Found I2C addresses:", None))
        self.label_3.setText("")
        self.label_4.setText(QCoreApplication.translate("Form", u"Change Addresses", None))
        self.pump_rb.setText(QCoreApplication.translate("Form", u"Liquid Pump", None))
        self.valve_rb.setText(QCoreApplication.translate("Form", u"Valve", None))
        self.degasser_rb.setText(QCoreApplication.translate("Form", u"Degasser", None))
        self.ps200_rb.setText(QCoreApplication.translate("Form", u"PS200", None))
        self.uv_rb.setText(QCoreApplication.translate("Form", u"uv", None))
        self.cc_rb.setText(QCoreApplication.translate("Form", u"CC board", None))
        self.suv_rb.setText(QCoreApplication.translate("Form", u"Stand Along UV", None))
        self.label_5.setText(QCoreApplication.translate("Form", u"Change address", None))
        self.label_6.setText(QCoreApplication.translate("Form", u"to", None))
        self.change_btn.setText(QCoreApplication.translate("Form", u"Change", None))
    # retranslateUi

