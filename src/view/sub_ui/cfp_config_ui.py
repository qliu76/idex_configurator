# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'cfp_config.ui'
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

class Ui_Continuous_flow(object):
    def setupUi(self, Continuous_flow):
        if not Continuous_flow.objectName():
            Continuous_flow.setObjectName(u"Continuous_flow")
        Continuous_flow.resize(625, 311)
        Continuous_flow.setStyleSheet(u"QPushButton{\n"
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
        self.verticalLayout = QVBoxLayout(Continuous_flow)
        self.verticalLayout.setSpacing(4)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(3, 3, 3, 3)
        self.frame = QFrame(Continuous_flow)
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

        self.cfp_list_cb = QComboBox(self.frame)
        self.cfp_list_cb.setObjectName(u"cfp_list_cb")
        self.cfp_list_cb.setMinimumSize(QSize(0, 40))

        self.horizontalLayout.addWidget(self.cfp_list_cb)


        self.verticalLayout.addWidget(self.frame)

        self.line = QFrame(Continuous_flow)
        self.line.setObjectName(u"line")
        self.line.setFrameShadow(QFrame.Plain)
        self.line.setLineWidth(2)
        self.line.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout.addWidget(self.line)

        self.frame_2 = QFrame(Continuous_flow)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(3, 3, 3, 3)
        self.frame_3 = QFrame(self.frame_2)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setMinimumSize(QSize(300, 0))
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_3)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(3, 3, 3, 3)
        self.get_setting_btn = QPushButton(self.frame_3)
        self.get_setting_btn.setObjectName(u"get_setting_btn")
        self.get_setting_btn.setMinimumSize(QSize(77, 40))
        self.get_setting_btn.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.verticalLayout_2.addWidget(self.get_setting_btn)

        self.frame_5 = QFrame(self.frame_3)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_5)
        self.verticalLayout_4.setSpacing(3)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(3, 3, 3, 3)
        self.frame_7 = QFrame(self.frame_5)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_2 = QLabel(self.frame_7)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_3.addWidget(self.label_2)

        self.fast_speed_lbl = QLabel(self.frame_7)
        self.fast_speed_lbl.setObjectName(u"fast_speed_lbl")

        self.horizontalLayout_3.addWidget(self.fast_speed_lbl)

        self.label_8 = QLabel(self.frame_7)
        self.label_8.setObjectName(u"label_8")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label_8.sizePolicy().hasHeightForWidth())
        self.label_8.setSizePolicy(sizePolicy)
        self.label_8.setMaximumSize(QSize(20, 16777215))

        self.horizontalLayout_3.addWidget(self.label_8)


        self.verticalLayout_4.addWidget(self.frame_7)

        self.frame_8 = QFrame(self.frame_5)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setFrameShape(QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.frame_8)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_5 = QLabel(self.frame_8)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_4.addWidget(self.label_5)

        self.pump1_overlap_lbl = QLabel(self.frame_8)
        self.pump1_overlap_lbl.setObjectName(u"pump1_overlap_lbl")

        self.horizontalLayout_4.addWidget(self.pump1_overlap_lbl)

        self.label_11 = QLabel(self.frame_8)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMaximumSize(QSize(20, 16777215))

        self.horizontalLayout_4.addWidget(self.label_11)


        self.verticalLayout_4.addWidget(self.frame_8)

        self.frame_13 = QFrame(self.frame_5)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setFrameShape(QFrame.StyledPanel)
        self.frame_13.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_13)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_7 = QLabel(self.frame_13)
        self.label_7.setObjectName(u"label_7")

        self.horizontalLayout_5.addWidget(self.label_7)

        self.pump2_overlap_lbl = QLabel(self.frame_13)
        self.pump2_overlap_lbl.setObjectName(u"pump2_overlap_lbl")

        self.horizontalLayout_5.addWidget(self.pump2_overlap_lbl)

        self.label_12 = QLabel(self.frame_13)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMaximumSize(QSize(20, 16777215))

        self.horizontalLayout_5.addWidget(self.label_12)


        self.verticalLayout_4.addWidget(self.frame_13)


        self.verticalLayout_2.addWidget(self.frame_5)


        self.horizontalLayout_2.addWidget(self.frame_3)

        self.line_2 = QFrame(self.frame_2)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShadow(QFrame.Plain)
        self.line_2.setFrameShape(QFrame.Shape.VLine)

        self.horizontalLayout_2.addWidget(self.line_2)

        self.frame_4 = QFrame(self.frame_2)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_4)
        self.verticalLayout_3.setSpacing(3)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(3, 3, 3, 3)
        self.set_setting_btn = QPushButton(self.frame_4)
        self.set_setting_btn.setObjectName(u"set_setting_btn")
        self.set_setting_btn.setMinimumSize(QSize(77, 40))
        self.set_setting_btn.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.verticalLayout_3.addWidget(self.set_setting_btn)

        self.frame_6 = QFrame(self.frame_4)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frame_6)
        self.verticalLayout_5.setSpacing(3)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(3, 3, 3, 3)
        self.frame_12 = QFrame(self.frame_6)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setFrameShape(QFrame.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_12)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_9 = QLabel(self.frame_12)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_6.addWidget(self.label_9)

        self.fast_speed_le = QLineEdit(self.frame_12)
        self.fast_speed_le.setObjectName(u"fast_speed_le")

        self.horizontalLayout_6.addWidget(self.fast_speed_le)

        self.label_6 = QLabel(self.frame_12)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(20, 16777215))

        self.horizontalLayout_6.addWidget(self.label_6)


        self.verticalLayout_5.addWidget(self.frame_12)

        self.frame_9 = QFrame(self.frame_6)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setFrameShape(QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_9)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_10 = QLabel(self.frame_9)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_7.addWidget(self.label_10)

        self.pump1_overlap_le = QLineEdit(self.frame_9)
        self.pump1_overlap_le.setObjectName(u"pump1_overlap_le")

        self.horizontalLayout_7.addWidget(self.pump1_overlap_le)

        self.label_3 = QLabel(self.frame_9)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMaximumSize(QSize(20, 16777215))

        self.horizontalLayout_7.addWidget(self.label_3)


        self.verticalLayout_5.addWidget(self.frame_9)

        self.frame_11 = QFrame(self.frame_6)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_11)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_13 = QLabel(self.frame_11)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_8.addWidget(self.label_13)

        self.pump2_overlap_le = QLineEdit(self.frame_11)
        self.pump2_overlap_le.setObjectName(u"pump2_overlap_le")

        self.horizontalLayout_8.addWidget(self.pump2_overlap_le)

        self.label_4 = QLabel(self.frame_11)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMaximumSize(QSize(20, 16777215))

        self.horizontalLayout_8.addWidget(self.label_4)


        self.verticalLayout_5.addWidget(self.frame_11)


        self.verticalLayout_3.addWidget(self.frame_6)


        self.horizontalLayout_2.addWidget(self.frame_4)


        self.verticalLayout.addWidget(self.frame_2)


        self.retranslateUi(Continuous_flow)

        QMetaObject.connectSlotsByName(Continuous_flow)
    # setupUi

    def retranslateUi(self, Continuous_flow):
        Continuous_flow.setWindowTitle(QCoreApplication.translate("Continuous_flow", u"Form", None))
        self.label.setText(QCoreApplication.translate("Continuous_flow", u"Select Continuou Flow Pump:", None))
        self.get_setting_btn.setText(QCoreApplication.translate("Continuous_flow", u"Current Settings", None))
        self.label_2.setText(QCoreApplication.translate("Continuous_flow", u"Pumps Fast Speed\n"
"(Adaptive Aspiration):", None))
        self.fast_speed_lbl.setText(QCoreApplication.translate("Continuous_flow", u"TextLabel", None))
        self.label_8.setText(QCoreApplication.translate("Continuous_flow", u"%", None))
        self.label_5.setText(QCoreApplication.translate("Continuous_flow", u"Pump 1 Overlap:", None))
        self.pump1_overlap_lbl.setText(QCoreApplication.translate("Continuous_flow", u"TextLabel", None))
        self.label_11.setText(QCoreApplication.translate("Continuous_flow", u"%", None))
        self.label_7.setText(QCoreApplication.translate("Continuous_flow", u"Pump 2 Overlap:", None))
        self.pump2_overlap_lbl.setText(QCoreApplication.translate("Continuous_flow", u"TextLabel", None))
        self.label_12.setText(QCoreApplication.translate("Continuous_flow", u"%", None))
        self.set_setting_btn.setText(QCoreApplication.translate("Continuous_flow", u"Set Settings", None))
        self.label_9.setText(QCoreApplication.translate("Continuous_flow", u"Pumps Fast Speed\n"
"(Adaptive Aspiration):", None))
        self.label_6.setText(QCoreApplication.translate("Continuous_flow", u"%", None))
        self.label_10.setText(QCoreApplication.translate("Continuous_flow", u"Pump 1 Overlap:", None))
        self.label_3.setText(QCoreApplication.translate("Continuous_flow", u"%", None))
        self.label_13.setText(QCoreApplication.translate("Continuous_flow", u"Pump 2 Overlap:", None))
        self.label_4.setText(QCoreApplication.translate("Continuous_flow", u"%", None))
    # retranslateUi

