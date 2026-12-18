# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'rheopump_cfg.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_rheopump(object):
    def setupUi(self, rheopump):
        if not rheopump.objectName():
            rheopump.setObjectName(u"rheopump")
        rheopump.resize(674, 526)
        rheopump.setStyleSheet(u"QPushButton{\n"
"	font: 75 10pt \"Arial\";\n"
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
        self.verticalLayout = QVBoxLayout(rheopump)
        self.verticalLayout.setSpacing(4)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(3, 3, 3, 3)
        self.frame = QFrame(rheopump)
        self.frame.setObjectName(u"frame")
        self.frame.setMaximumSize(QSize(16777215, 50))
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"font: 16pt \"MS Shell Dlg 2\";")

        self.horizontalLayout.addWidget(self.label)

        self.pump_list_cb = QComboBox(self.frame)
        self.pump_list_cb.setObjectName(u"pump_list_cb")
        self.pump_list_cb.setMinimumSize(QSize(0, 40))

        self.horizontalLayout.addWidget(self.pump_list_cb)


        self.verticalLayout.addWidget(self.frame)

        self.line = QFrame(rheopump)
        self.line.setObjectName(u"line")
        self.line.setFrameShadow(QFrame.Plain)
        self.line.setLineWidth(2)
        self.line.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout.addWidget(self.line)

        self.frame_24 = QFrame(rheopump)
        self.frame_24.setObjectName(u"frame_24")
        self.frame_24.setFrameShape(QFrame.StyledPanel)
        self.frame_24.setFrameShadow(QFrame.Raised)
        self.gridLayout = QGridLayout(self.frame_24)
        self.gridLayout.setObjectName(u"gridLayout")
        self.frame_25 = QFrame(self.frame_24)
        self.frame_25.setObjectName(u"frame_25")
        self.frame_25.setFrameShape(QFrame.StyledPanel)
        self.frame_25.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_18 = QHBoxLayout(self.frame_25)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_2 = QLabel(self.frame_25)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(175, 0))
        self.label_2.setMaximumSize(QSize(175, 50))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(10)
        font.setBold(False)
        font.setItalic(False)
        self.label_2.setFont(font)

        self.horizontalLayout_18.addWidget(self.label_2)

        self.get_setting_btn = QPushButton(self.frame_25)
        self.get_setting_btn.setObjectName(u"get_setting_btn")
        self.get_setting_btn.setMinimumSize(QSize(77, 50))
        self.get_setting_btn.setMaximumSize(QSize(200, 16777215))
        self.get_setting_btn.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_18.addWidget(self.get_setting_btn)

        self.set_setting_btn = QPushButton(self.frame_25)
        self.set_setting_btn.setObjectName(u"set_setting_btn")
        self.set_setting_btn.setMinimumSize(QSize(77, 50))
        self.set_setting_btn.setMaximumSize(QSize(200, 16777215))
        self.set_setting_btn.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_18.addWidget(self.set_setting_btn)


        self.gridLayout.addWidget(self.frame_25, 2, 0, 1, 1)

        self.frame_27 = QFrame(self.frame_24)
        self.frame_27.setObjectName(u"frame_27")
        self.frame_27.setFrameShape(QFrame.StyledPanel)
        self.frame_27.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_19 = QHBoxLayout(self.frame_27)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.label_18 = QLabel(self.frame_27)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setMinimumSize(QSize(175, 0))
        self.label_18.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_19.addWidget(self.label_18)

        self.pump_v_lbl = QLabel(self.frame_27)
        self.pump_v_lbl.setObjectName(u"pump_v_lbl")
        self.pump_v_lbl.setMinimumSize(QSize(200, 0))
        self.pump_v_lbl.setMaximumSize(QSize(200, 16777215))
        self.pump_v_lbl.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_19.addWidget(self.pump_v_lbl)

        self.pump_v_le = QLineEdit(self.frame_27)
        self.pump_v_le.setObjectName(u"pump_v_le")
        self.pump_v_le.setMinimumSize(QSize(200, 40))
        self.pump_v_le.setMaximumSize(QSize(200, 16777215))
        self.pump_v_le.setInputMethodHints(Qt.ImhDigitsOnly)
        self.pump_v_le.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_19.addWidget(self.pump_v_le)


        self.gridLayout.addWidget(self.frame_27, 3, 0, 1, 1)

        self.frame_26 = QFrame(self.frame_24)
        self.frame_26.setObjectName(u"frame_26")
        self.frame_26.setFrameShape(QFrame.StyledPanel)
        self.frame_26.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_20 = QHBoxLayout(self.frame_26)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.label_20 = QLabel(self.frame_26)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setMinimumSize(QSize(175, 0))
        self.label_20.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_20.addWidget(self.label_20)

        self.pump_stroke_lbl = QLabel(self.frame_26)
        self.pump_stroke_lbl.setObjectName(u"pump_stroke_lbl")
        self.pump_stroke_lbl.setMinimumSize(QSize(200, 0))
        self.pump_stroke_lbl.setMaximumSize(QSize(200, 16777215))
        self.pump_stroke_lbl.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_20.addWidget(self.pump_stroke_lbl)

        self.pump_stroke_le = QLineEdit(self.frame_26)
        self.pump_stroke_le.setObjectName(u"pump_stroke_le")
        self.pump_stroke_le.setMinimumSize(QSize(200, 40))
        self.pump_stroke_le.setMaximumSize(QSize(200, 16777215))
        self.pump_stroke_le.setInputMethodHints(Qt.ImhDigitsOnly)
        self.pump_stroke_le.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_20.addWidget(self.pump_stroke_le)


        self.gridLayout.addWidget(self.frame_26, 4, 0, 1, 1)

        self.frame_28 = QFrame(self.frame_24)
        self.frame_28.setObjectName(u"frame_28")
        self.frame_28.setFrameShape(QFrame.StyledPanel)
        self.frame_28.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_28)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_22 = QLabel(self.frame_28)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setMinimumSize(QSize(175, 0))
        self.label_22.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_2.addWidget(self.label_22)

        self.pump_step_mode_lbl = QLabel(self.frame_28)
        self.pump_step_mode_lbl.setObjectName(u"pump_step_mode_lbl")
        self.pump_step_mode_lbl.setMinimumSize(QSize(200, 0))
        self.pump_step_mode_lbl.setMaximumSize(QSize(200, 16777215))
        self.pump_step_mode_lbl.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_2.addWidget(self.pump_step_mode_lbl)

        self.pump_step_cb = QComboBox(self.frame_28)
        self.pump_step_cb.setObjectName(u"pump_step_cb")
        self.pump_step_cb.setMinimumSize(QSize(200, 40))
        self.pump_step_cb.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_2.addWidget(self.pump_step_cb)


        self.gridLayout.addWidget(self.frame_28, 5, 0, 1, 1)

        self.frame_29 = QFrame(self.frame_24)
        self.frame_29.setObjectName(u"frame_29")
        self.frame_29.setFrameShape(QFrame.StyledPanel)
        self.frame_29.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_29)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_24 = QLabel(self.frame_29)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setMinimumSize(QSize(175, 0))
        self.label_24.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_3.addWidget(self.label_24)

        self.pump_sensor_pos_lbl = QLabel(self.frame_29)
        self.pump_sensor_pos_lbl.setObjectName(u"pump_sensor_pos_lbl")
        self.pump_sensor_pos_lbl.setMinimumSize(QSize(200, 0))
        self.pump_sensor_pos_lbl.setMaximumSize(QSize(200, 16777215))
        self.pump_sensor_pos_lbl.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_3.addWidget(self.pump_sensor_pos_lbl)

        self.sensor_pos_cb = QComboBox(self.frame_29)
        self.sensor_pos_cb.setObjectName(u"sensor_pos_cb")
        self.sensor_pos_cb.setMinimumSize(QSize(200, 40))
        self.sensor_pos_cb.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_3.addWidget(self.sensor_pos_cb)


        self.gridLayout.addWidget(self.frame_29, 6, 0, 1, 1)

        self.frame_30 = QFrame(self.frame_24)
        self.frame_30.setObjectName(u"frame_30")
        self.frame_30.setFrameShape(QFrame.StyledPanel)
        self.frame_30.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.frame_30)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_26 = QLabel(self.frame_30)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setMinimumSize(QSize(175, 0))
        self.label_26.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_4.addWidget(self.label_26)

        self.pump_current_lbl = QLabel(self.frame_30)
        self.pump_current_lbl.setObjectName(u"pump_current_lbl")
        self.pump_current_lbl.setMinimumSize(QSize(200, 0))
        self.pump_current_lbl.setMaximumSize(QSize(200, 16777215))
        self.pump_current_lbl.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_4.addWidget(self.pump_current_lbl)

        self.pump_current_le = QLineEdit(self.frame_30)
        self.pump_current_le.setObjectName(u"pump_current_le")
        self.pump_current_le.setMinimumSize(QSize(200, 40))
        self.pump_current_le.setMaximumSize(QSize(200, 16777215))
        self.pump_current_le.setInputMethodHints(Qt.ImhDigitsOnly)
        self.pump_current_le.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_4.addWidget(self.pump_current_le)


        self.gridLayout.addWidget(self.frame_30, 7, 0, 1, 1)


        self.verticalLayout.addWidget(self.frame_24)


        self.retranslateUi(rheopump)

        QMetaObject.connectSlotsByName(rheopump)
    # setupUi

    def retranslateUi(self, rheopump):
        rheopump.setWindowTitle(QCoreApplication.translate("rheopump", u"Form", None))
        self.label.setText(QCoreApplication.translate("rheopump", u"Select  Pump:", None))
        self.label_2.setText(QCoreApplication.translate("rheopump", u"<html><head/><body><p align=\"center\"><span style=\" font-size:14pt;\">Parameter</span></p></body></html>", None))
        self.get_setting_btn.setText(QCoreApplication.translate("rheopump", u"Get Current\n"
"Settings", None))
        self.set_setting_btn.setText(QCoreApplication.translate("rheopump", u"Set Settings", None))
        self.label_18.setText(QCoreApplication.translate("rheopump", u"Pump Volume", None))
        self.pump_v_lbl.setText(QCoreApplication.translate("rheopump", u"TextLabel", None))
        self.label_20.setText(QCoreApplication.translate("rheopump", u"Pump Stroke (steps)", None))
        self.pump_stroke_lbl.setText(QCoreApplication.translate("rheopump", u"TextLabel", None))
        self.label_22.setText(QCoreApplication.translate("rheopump", u"Step Mode", None))
        self.pump_step_mode_lbl.setText(QCoreApplication.translate("rheopump", u"TextLabel", None))
        self.label_24.setText(QCoreApplication.translate("rheopump", u"Sensor Position", None))
        self.pump_sensor_pos_lbl.setText(QCoreApplication.translate("rheopump", u"TextLabel", None))
        self.label_26.setText(QCoreApplication.translate("rheopump", u"Motor Current (mA)", None))
        self.pump_current_lbl.setText(QCoreApplication.translate("rheopump", u"TextLabel", None))
    # retranslateUi

