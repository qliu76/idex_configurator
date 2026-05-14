# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'led_config.ui'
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
    QLabel, QLineEdit, QPushButton, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(609, 450)
        Form.setStyleSheet(u"QPushButton{\n"
"	font: 75 12pt \"Arial\";\n"
"	border: 1px solid #8f8f91;\n"
"	min-width: 75px;\n"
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
"	font: 12pt \"Arial\";\n"
"}\n"
"\n"
"QComboBox{\n"
"	font: 12pt \"Arial\";\n"
"	background-color: rgb(255,255,255);\n"
"}\n"
"\n"
"QLineEdit{background-color: rgb(255,255,255)}\n"
"QLineEdit{font: 75 12pt \"MS Shell Dlg 2\";}\n"
"")
        self.horizontalLayout_4 = QHBoxLayout(Form)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout = QVBoxLayout(self.frame)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frame_2 = QFrame(self.frame)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMaximumSize(QSize(16777215, 80))
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(self.frame_2)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(175, 16777215))
        self.label.setStyleSheet(u"font: 20pt \"MS Shell Dlg 2\";")

        self.horizontalLayout.addWidget(self.label)

        self.uv_list_cb = QComboBox(self.frame_2)
        self.uv_list_cb.setObjectName(u"uv_list_cb")
        self.uv_list_cb.setMinimumSize(QSize(0, 45))
        self.uv_list_cb.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout.addWidget(self.uv_list_cb)


        self.verticalLayout.addWidget(self.frame_2)

        self.frame_9 = QFrame(self.frame)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setMaximumSize(QSize(16777215, 80))
        self.frame_9.setFrameShape(QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_9)
        self.horizontalLayout_7.setSpacing(30)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.led_on_btn = QPushButton(self.frame_9)
        self.led_on_btn.setObjectName(u"led_on_btn")
        self.led_on_btn.setMinimumSize(QSize(77, 50))

        self.horizontalLayout_7.addWidget(self.led_on_btn)

        self.led_off_btn = QPushButton(self.frame_9)
        self.led_off_btn.setObjectName(u"led_off_btn")
        self.led_off_btn.setMinimumSize(QSize(77, 50))

        self.horizontalLayout_7.addWidget(self.led_off_btn)


        self.verticalLayout.addWidget(self.frame_9)

        self.line_2 = QFrame(self.frame)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setLineWidth(3)
        self.line_2.setMidLineWidth(3)
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line_2)

        self.frame_8 = QFrame(self.frame)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setFrameShape(QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_8)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.frame_3 = QFrame(self.frame_8)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setMaximumSize(QSize(200, 16777215))
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_3)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.set_current_btn = QPushButton(self.frame_3)
        self.set_current_btn.setObjectName(u"set_current_btn")
        self.set_current_btn.setMinimumSize(QSize(77, 75))

        self.verticalLayout_3.addWidget(self.set_current_btn)

        self.current_le = QLineEdit(self.frame_3)
        self.current_le.setObjectName(u"current_le")

        self.verticalLayout_3.addWidget(self.current_le)


        self.horizontalLayout_6.addWidget(self.frame_3)

        self.line = QFrame(self.frame_8)
        self.line.setObjectName(u"line")
        self.line.setLineWidth(2)
        self.line.setMidLineWidth(2)
        self.line.setFrameShape(QFrame.Shape.VLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.horizontalLayout_6.addWidget(self.line)

        self.frame_4 = QFrame(self.frame_8)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_4)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.frame_5 = QFrame(self.frame_4)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_2 = QLabel(self.frame_5)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_2.addWidget(self.label_2)

        self.current_lbl = QLabel(self.frame_5)
        self.current_lbl.setObjectName(u"current_lbl")
        self.current_lbl.setFrameShape(QFrame.StyledPanel)

        self.horizontalLayout_2.addWidget(self.current_lbl)


        self.verticalLayout_2.addWidget(self.frame_5)

        self.frame_6 = QFrame(self.frame_4)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_6)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_4 = QLabel(self.frame_6)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_3.addWidget(self.label_4)

        self.voltage_lbl = QLabel(self.frame_6)
        self.voltage_lbl.setObjectName(u"voltage_lbl")
        self.voltage_lbl.setFrameShape(QFrame.StyledPanel)

        self.horizontalLayout_3.addWidget(self.voltage_lbl)


        self.verticalLayout_2.addWidget(self.frame_6)

        self.frame_7 = QFrame(self.frame_4)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_3 = QLabel(self.frame_7)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_5.addWidget(self.label_3)

        self.adc_lbl = QLabel(self.frame_7)
        self.adc_lbl.setObjectName(u"adc_lbl")
        self.adc_lbl.setFrameShape(QFrame.StyledPanel)

        self.horizontalLayout_5.addWidget(self.adc_lbl)


        self.verticalLayout_2.addWidget(self.frame_7)


        self.horizontalLayout_6.addWidget(self.frame_4)


        self.verticalLayout.addWidget(self.frame_8)


        self.horizontalLayout_4.addWidget(self.frame)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.label.setText(QCoreApplication.translate("Form", u"Select UV:", None))
        self.led_on_btn.setText(QCoreApplication.translate("Form", u"LED ON", None))
        self.led_off_btn.setText(QCoreApplication.translate("Form", u"LED OFF", None))
        self.set_current_btn.setText(QCoreApplication.translate("Form", u"Set Current (mA)", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Current(mA):", None))
        self.current_lbl.setText(QCoreApplication.translate("Form", u"TextLabel", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"Voltage(V)", None))
        self.voltage_lbl.setText(QCoreApplication.translate("Form", u"TextLabel", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"ADC (count)", None))
        self.adc_lbl.setText(QCoreApplication.translate("Form", u"TextLabel", None))
    # retranslateUi

