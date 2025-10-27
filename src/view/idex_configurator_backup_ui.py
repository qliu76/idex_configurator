# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'idex_configurator_backup.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QCheckBox, QComboBox,
    QFrame, QGraphicsView, QHBoxLayout, QLabel,
    QLayout, QLineEdit, QListView, QListWidget,
    QListWidgetItem, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QSplitter, QStatusBar, QTabWidget,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1248, 800)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setMinimumSize(QSize(1024, 800))
        MainWindow.setMaximumSize(QSize(16000, 10000))
        MainWindow.setStyleSheet(u"background-color: rgb(220, 220, 220)\n"
"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.centralwidget.sizePolicy().hasHeightForWidth())
        self.centralwidget.setSizePolicy(sizePolicy1)
        self.centralwidget.setMinimumSize(QSize(1024, 0))
        self.centralwidget.setStyleSheet(u"QPushButton{\n"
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
        self.verticalLayout_21 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_21.setSpacing(0)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.verticalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.splitter = QSplitter(self.centralwidget)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Horizontal)
        self.tabWidget = QTabWidget(self.splitter)
        self.tabWidget.setObjectName(u"tabWidget")
        sizePolicy1.setHeightForWidth(self.tabWidget.sizePolicy().hasHeightForWidth())
        self.tabWidget.setSizePolicy(sizePolicy1)
        self.tabWidget.setStyleSheet(u"")
        self.tabWidget.setTabShape(QTabWidget.Rounded)
        self.tabWidget.setTabBarAutoHide(False)
        self.start_tab = QWidget()
        self.start_tab.setObjectName(u"start_tab")
        self.verticalLayout_3 = QVBoxLayout(self.start_tab)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.frame_3 = QFrame(self.start_tab)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.frame_3.setLineWidth(0)
        self.verticalLayout_4 = QVBoxLayout(self.frame_3)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label = QLabel(self.frame_3)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"font: 14pt \"MS Shell Dlg 2\";")
        self.label.setLineWidth(0)
        self.label.setWordWrap(True)

        self.verticalLayout_4.addWidget(self.label)


        self.verticalLayout_3.addWidget(self.frame_3)

        self.set_up_system_btn = QPushButton(self.start_tab)
        self.set_up_system_btn.setObjectName(u"set_up_system_btn")
        self.set_up_system_btn.setMinimumSize(QSize(77, 50))
        self.set_up_system_btn.setToolTipDuration(3000)

        self.verticalLayout_3.addWidget(self.set_up_system_btn)

        self.change_system_btn = QPushButton(self.start_tab)
        self.change_system_btn.setObjectName(u"change_system_btn")
        self.change_system_btn.setMinimumSize(QSize(77, 50))
        self.change_system_btn.setToolTipDuration(3000)

        self.verticalLayout_3.addWidget(self.change_system_btn)

        self.load_system_btn = QPushButton(self.start_tab)
        self.load_system_btn.setObjectName(u"load_system_btn")
        self.load_system_btn.setMinimumSize(QSize(77, 50))
        self.load_system_btn.setToolTipDuration(3000)

        self.verticalLayout_3.addWidget(self.load_system_btn)

        self.tabWidget.addTab(self.start_tab, "")
        self.Config_tab = QWidget()
        self.Config_tab.setObjectName(u"Config_tab")
        self.horizontalLayout_4 = QHBoxLayout(self.Config_tab)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.frame_2 = QFrame(self.Config_tab)
        self.frame_2.setObjectName(u"frame_2")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.frame_2.sizePolicy().hasHeightForWidth())
        self.frame_2.setSizePolicy(sizePolicy2)
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.frame_2.setLineWidth(0)
        self.verticalLayout_5 = QVBoxLayout(self.frame_2)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.frame_4 = QFrame(self.frame_2)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.frame_4.setLineWidth(0)
        self.verticalLayout_7 = QVBoxLayout(self.frame_4)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.frame_5 = QFrame(self.frame_4)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setMinimumSize(QSize(0, 75))
        self.frame_5.setMaximumSize(QSize(16777215, 75))
        self.frame_5.setFrameShape(QFrame.NoFrame)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.frame_5.setLineWidth(0)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_8.setSpacing(20)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.load_existing_system_btn = QPushButton(self.frame_5)
        self.load_existing_system_btn.setObjectName(u"load_existing_system_btn")
        self.load_existing_system_btn.setMinimumSize(QSize(77, 60))

        self.horizontalLayout_8.addWidget(self.load_existing_system_btn)

        self.save_config_btn = QPushButton(self.frame_5)
        self.save_config_btn.setObjectName(u"save_config_btn")
        self.save_config_btn.setMinimumSize(QSize(77, 60))

        self.horizontalLayout_8.addWidget(self.save_config_btn)

        self.save_as_btn = QPushButton(self.frame_5)
        self.save_as_btn.setObjectName(u"save_as_btn")
        self.save_as_btn.setMinimumSize(QSize(77, 60))

        self.horizontalLayout_8.addWidget(self.save_as_btn)


        self.verticalLayout_7.addWidget(self.frame_5)

        self.frame_9 = QFrame(self.frame_4)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setMaximumSize(QSize(16777215, 40))
        self.frame_9.setFrameShape(QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.frame_9.setLineWidth(0)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_9)
        self.horizontalLayout_10.setSpacing(0)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.json_file_name = QLabel(self.frame_9)
        self.json_file_name.setObjectName(u"json_file_name")
        self.json_file_name.setMaximumSize(QSize(16777215, 40))
        self.json_file_name.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";\n"
"background-color: rgb(170, 255, 255);")
        self.json_file_name.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_10.addWidget(self.json_file_name)


        self.verticalLayout_7.addWidget(self.frame_9)

        self.frame_6 = QFrame(self.frame_4)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setMinimumSize(QSize(0, 50))
        self.frame_6.setMaximumSize(QSize(16777215, 50))
        self.frame_6.setFrameShape(QFrame.NoFrame)
        self.frame_6.setFrameShadow(QFrame.Raised)
        self.frame_6.setLineWidth(0)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_6)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.frame_6)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignVCenter)

        self.horizontalLayout_3.addWidget(self.label_2)

        self.set_item_list_cb = QComboBox(self.frame_6)
        self.set_item_list_cb.setObjectName(u"set_item_list_cb")
        self.set_item_list_cb.setMinimumSize(QSize(0, 40))
        font = QFont()
        font.setFamilies([u"Arial"])
        font.setPointSize(10)
        font.setBold(False)
        font.setItalic(False)
        self.set_item_list_cb.setFont(font)

        self.horizontalLayout_3.addWidget(self.set_item_list_cb)

        self.add_component = QPushButton(self.frame_6)
        self.add_component.setObjectName(u"add_component")
        self.add_component.setMinimumSize(QSize(77, 50))

        self.horizontalLayout_3.addWidget(self.add_component)


        self.verticalLayout_7.addWidget(self.frame_6)

        self.frame_7 = QFrame(self.frame_4)
        self.frame_7.setObjectName(u"frame_7")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.frame_7.sizePolicy().hasHeightForWidth())
        self.frame_7.setSizePolicy(sizePolicy3)
        self.frame_7.setMinimumSize(QSize(0, 120))
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.frame_7.setLineWidth(0)
        self.verticalLayout = QVBoxLayout(self.frame_7)
        self.verticalLayout.setSpacing(2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.valve_fr = QFrame(self.frame_7)
        self.valve_fr.setObjectName(u"valve_fr")
        self.valve_fr.setFrameShape(QFrame.StyledPanel)
        self.valve_fr.setFrameShadow(QFrame.Raised)
        self.valve_fr.setLineWidth(0)
        self.verticalLayout_10 = QVBoxLayout(self.valve_fr)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.frame_11 = QFrame(self.valve_fr)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.NoFrame)
        self.frame_11.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_11)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_3 = QLabel(self.frame_11)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_6.addWidget(self.label_3)

        self.valve_name_le = QLineEdit(self.frame_11)
        self.valve_name_le.setObjectName(u"valve_name_le")

        self.horizontalLayout_6.addWidget(self.valve_name_le)

        self.label_4 = QLabel(self.frame_11)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_6.addWidget(self.label_4)

        self.valve_pos_le = QLineEdit(self.frame_11)
        self.valve_pos_le.setObjectName(u"valve_pos_le")
        self.valve_pos_le.setInputMethodHints(Qt.ImhDigitsOnly)

        self.horizontalLayout_6.addWidget(self.valve_pos_le)


        self.verticalLayout_10.addWidget(self.frame_11)


        self.verticalLayout.addWidget(self.valve_fr)

        self.pump_fr = QFrame(self.frame_7)
        self.pump_fr.setObjectName(u"pump_fr")
        self.pump_fr.setFrameShape(QFrame.StyledPanel)
        self.pump_fr.setFrameShadow(QFrame.Raised)
        self.pump_fr.setLineWidth(0)
        self.verticalLayout_11 = QVBoxLayout(self.pump_fr)
        self.verticalLayout_11.setSpacing(0)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.verticalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.frame_14 = QFrame(self.pump_fr)
        self.frame_14.setObjectName(u"frame_14")
        self.frame_14.setFrameShape(QFrame.NoFrame)
        self.frame_14.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_14)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_8 = QLabel(self.frame_14)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_9.addWidget(self.label_8)

        self.pump_name_le = QLineEdit(self.frame_14)
        self.pump_name_le.setObjectName(u"pump_name_le")

        self.horizontalLayout_9.addWidget(self.pump_name_le)

        self.label_13 = QLabel(self.frame_14)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_9.addWidget(self.label_13)

        self.pump_step_le = QLineEdit(self.frame_14)
        self.pump_step_le.setObjectName(u"pump_step_le")
        self.pump_step_le.setInputMethodHints(Qt.ImhDigitsOnly)

        self.horizontalLayout_9.addWidget(self.pump_step_le)

        self.label_9 = QLabel(self.frame_14)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_9.addWidget(self.label_9)

        self.pump_vol_le = QLineEdit(self.frame_14)
        self.pump_vol_le.setObjectName(u"pump_vol_le")
        self.pump_vol_le.setInputMethodHints(Qt.ImhDigitsOnly)

        self.horizontalLayout_9.addWidget(self.pump_vol_le)


        self.verticalLayout_11.addWidget(self.frame_14)


        self.verticalLayout.addWidget(self.pump_fr)

        self.degasser_fr = QFrame(self.frame_7)
        self.degasser_fr.setObjectName(u"degasser_fr")
        self.degasser_fr.setFrameShape(QFrame.NoFrame)
        self.degasser_fr.setFrameShadow(QFrame.Raised)
        self.degasser_fr.setLineWidth(0)
        self.horizontalLayout_14 = QHBoxLayout(self.degasser_fr)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.label_14 = QLabel(self.degasser_fr)
        self.label_14.setObjectName(u"label_14")

        self.horizontalLayout_14.addWidget(self.label_14)

        self.degasser_name_le = QLineEdit(self.degasser_fr)
        self.degasser_name_le.setObjectName(u"degasser_name_le")

        self.horizontalLayout_14.addWidget(self.degasser_name_le)


        self.verticalLayout.addWidget(self.degasser_fr)

        self.ps200_fr = QFrame(self.frame_7)
        self.ps200_fr.setObjectName(u"ps200_fr")
        self.ps200_fr.setFrameShape(QFrame.NoFrame)
        self.ps200_fr.setFrameShadow(QFrame.Raised)
        self.ps200_fr.setLineWidth(0)
        self.horizontalLayout_49 = QHBoxLayout(self.ps200_fr)
        self.horizontalLayout_49.setObjectName(u"horizontalLayout_49")
        self.label_29 = QLabel(self.ps200_fr)
        self.label_29.setObjectName(u"label_29")

        self.horizontalLayout_49.addWidget(self.label_29)

        self.ps200_name_le = QLineEdit(self.ps200_fr)
        self.ps200_name_le.setObjectName(u"ps200_name_le")

        self.horizontalLayout_49.addWidget(self.ps200_name_le)


        self.verticalLayout.addWidget(self.ps200_fr)

        self.uv_fr = QFrame(self.frame_7)
        self.uv_fr.setObjectName(u"uv_fr")
        self.uv_fr.setFrameShape(QFrame.NoFrame)
        self.uv_fr.setFrameShadow(QFrame.Raised)
        self.uv_fr.setLineWidth(0)
        self.horizontalLayout_17 = QHBoxLayout(self.uv_fr)
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.label_15 = QLabel(self.uv_fr)
        self.label_15.setObjectName(u"label_15")

        self.horizontalLayout_17.addWidget(self.label_15)

        self.uv_name_le = QLineEdit(self.uv_fr)
        self.uv_name_le.setObjectName(u"uv_name_le")

        self.horizontalLayout_17.addWidget(self.uv_name_le)


        self.verticalLayout.addWidget(self.uv_fr)

        self.suv_fr = QFrame(self.frame_7)
        self.suv_fr.setObjectName(u"suv_fr")
        self.suv_fr.setFrameShape(QFrame.StyledPanel)
        self.suv_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_66 = QHBoxLayout(self.suv_fr)
        self.horizontalLayout_66.setObjectName(u"horizontalLayout_66")
        self.label_48 = QLabel(self.suv_fr)
        self.label_48.setObjectName(u"label_48")

        self.horizontalLayout_66.addWidget(self.label_48)

        self.suv_name_le = QLineEdit(self.suv_fr)
        self.suv_name_le.setObjectName(u"suv_name_le")

        self.horizontalLayout_66.addWidget(self.suv_name_le)


        self.verticalLayout.addWidget(self.suv_fr)

        self.cfp_fr = QFrame(self.frame_7)
        self.cfp_fr.setObjectName(u"cfp_fr")
        self.cfp_fr.setFrameShape(QFrame.StyledPanel)
        self.cfp_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_54 = QHBoxLayout(self.cfp_fr)
        self.horizontalLayout_54.setObjectName(u"horizontalLayout_54")
        self.label_35 = QLabel(self.cfp_fr)
        self.label_35.setObjectName(u"label_35")

        self.horizontalLayout_54.addWidget(self.label_35)

        self.cfp_name_le = QLineEdit(self.cfp_fr)
        self.cfp_name_le.setObjectName(u"cfp_name_le")

        self.horizontalLayout_54.addWidget(self.cfp_name_le)


        self.verticalLayout.addWidget(self.cfp_fr)

        self.trigger_fr = QFrame(self.frame_7)
        self.trigger_fr.setObjectName(u"trigger_fr")
        self.trigger_fr.setFrameShape(QFrame.StyledPanel)
        self.trigger_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_59 = QHBoxLayout(self.trigger_fr)
        self.horizontalLayout_59.setObjectName(u"horizontalLayout_59")
        self.label_43 = QLabel(self.trigger_fr)
        self.label_43.setObjectName(u"label_43")

        self.horizontalLayout_59.addWidget(self.label_43)

        self.trigger_name_le = QLineEdit(self.trigger_fr)
        self.trigger_name_le.setObjectName(u"trigger_name_le")

        self.horizontalLayout_59.addWidget(self.trigger_name_le)


        self.verticalLayout.addWidget(self.trigger_fr)

        self.svm_fr = QFrame(self.frame_7)
        self.svm_fr.setObjectName(u"svm_fr")
        self.svm_fr.setFrameShape(QFrame.StyledPanel)
        self.svm_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_63 = QHBoxLayout(self.svm_fr)
        self.horizontalLayout_63.setObjectName(u"horizontalLayout_63")
        self.label_45 = QLabel(self.svm_fr)
        self.label_45.setObjectName(u"label_45")

        self.horizontalLayout_63.addWidget(self.label_45)

        self.svm_name_le = QLineEdit(self.svm_fr)
        self.svm_name_le.setObjectName(u"svm_name_le")

        self.horizontalLayout_63.addWidget(self.svm_name_le)


        self.verticalLayout.addWidget(self.svm_fr)

        self.com_fr = QFrame(self.frame_7)
        self.com_fr.setObjectName(u"com_fr")
        self.com_fr.setInputMethodHints(Qt.ImhDigitsOnly)
        self.com_fr.setFrameShape(QFrame.NoFrame)
        self.com_fr.setFrameShadow(QFrame.Raised)
        self.com_fr.setLineWidth(0)
        self.horizontalLayout_18 = QHBoxLayout(self.com_fr)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_18 = QLabel(self.com_fr)
        self.label_18.setObjectName(u"label_18")

        self.horizontalLayout_18.addWidget(self.label_18)

        self.com_set_cb = QComboBox(self.com_fr)
        self.com_set_cb.setObjectName(u"com_set_cb")
        self.com_set_cb.setMinimumSize(QSize(150, 0))

        self.horizontalLayout_18.addWidget(self.com_set_cb)

        self.label_19 = QLabel(self.com_fr)
        self.label_19.setObjectName(u"label_19")

        self.horizontalLayout_18.addWidget(self.label_19)

        self.i2c_address_le = QLineEdit(self.com_fr)
        self.i2c_address_le.setObjectName(u"i2c_address_le")

        self.horizontalLayout_18.addWidget(self.i2c_address_le)


        self.verticalLayout.addWidget(self.com_fr)

        self.com_fr_2 = QFrame(self.frame_7)
        self.com_fr_2.setObjectName(u"com_fr_2")
        self.com_fr_2.setFrameShape(QFrame.NoFrame)
        self.com_fr_2.setFrameShadow(QFrame.Raised)
        self.com_fr_2.setLineWidth(0)
        self.horizontalLayout_5 = QHBoxLayout(self.com_fr_2)
        self.horizontalLayout_5.setSpacing(15)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.label_5 = QLabel(self.com_fr_2)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_5.addWidget(self.label_5)

        self.com_port_name_le = QLineEdit(self.com_fr_2)
        self.com_port_name_le.setObjectName(u"com_port_name_le")

        self.horizontalLayout_5.addWidget(self.com_port_name_le)

        self.is_i2c_chk = QCheckBox(self.com_fr_2)
        self.is_i2c_chk.setObjectName(u"is_i2c_chk")
        self.is_i2c_chk.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_5.addWidget(self.is_i2c_chk)


        self.verticalLayout.addWidget(self.com_fr_2)


        self.verticalLayout_7.addWidget(self.frame_7)

        self.frame_8 = QFrame(self.frame_4)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setMaximumSize(QSize(16777215, 1000))
        self.frame_8.setFrameShape(QFrame.NoFrame)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.frame_8.setLineWidth(0)
        self.verticalLayout_6 = QVBoxLayout(self.frame_8)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.line = QFrame(self.frame_8)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_6.addWidget(self.line)

        self.line_7 = QFrame(self.frame_8)
        self.line_7.setObjectName(u"line_7")
        self.line_7.setFrameShadow(QFrame.Plain)
        self.line_7.setLineWidth(4)
        self.line_7.setMidLineWidth(4)
        self.line_7.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_6.addWidget(self.line_7)

        self.label_34 = QLabel(self.frame_8)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";")
        self.label_34.setLineWidth(0)
        self.label_34.setAlignment(Qt.AlignCenter)

        self.verticalLayout_6.addWidget(self.label_34)

        self.frame_21 = QFrame(self.frame_8)
        self.frame_21.setObjectName(u"frame_21")
        self.frame_21.setFrameShape(QFrame.NoFrame)
        self.frame_21.setFrameShadow(QFrame.Raised)
        self.frame_21.setLineWidth(0)
        self.horizontalLayout_30 = QHBoxLayout(self.frame_21)
        self.horizontalLayout_30.setSpacing(5)
        self.horizontalLayout_30.setObjectName(u"horizontalLayout_30")
        self.horizontalLayout_30.setContentsMargins(0, 0, 0, 0)
        self.frame_22 = QFrame(self.frame_21)
        self.frame_22.setObjectName(u"frame_22")
        self.frame_22.setFrameShape(QFrame.NoFrame)
        self.frame_22.setFrameShadow(QFrame.Plain)
        self.frame_22.setLineWidth(0)
        self.verticalLayout_13 = QVBoxLayout(self.frame_22)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.label_6 = QLabel(self.frame_22)
        self.label_6.setObjectName(u"label_6")
        font1 = QFont()
        font1.setFamilies([u"MS Shell Dlg 2"])
        font1.setPointSize(12)
        font1.setBold(False)
        font1.setItalic(False)
        self.label_6.setFont(font1)
        self.label_6.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";")

        self.verticalLayout_13.addWidget(self.label_6)

        self.items_list = QListWidget(self.frame_22)
        self.items_list.setObjectName(u"items_list")
        self.items_list.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")
        self.items_list.setFrameShape(QFrame.NoFrame)

        self.verticalLayout_13.addWidget(self.items_list)


        self.horizontalLayout_30.addWidget(self.frame_22)

        self.line_19 = QFrame(self.frame_21)
        self.line_19.setObjectName(u"line_19")
        self.line_19.setFrameShadow(QFrame.Plain)
        self.line_19.setFrameShape(QFrame.Shape.VLine)

        self.horizontalLayout_30.addWidget(self.line_19)

        self.frame_20 = QFrame(self.frame_21)
        self.frame_20.setObjectName(u"frame_20")
        self.frame_20.setMaximumSize(QSize(16777215, 200))
        self.frame_20.setFrameShape(QFrame.NoFrame)
        self.frame_20.setFrameShadow(QFrame.Raised)
        self.frame_20.setLineWidth(0)
        self.verticalLayout_12 = QVBoxLayout(self.frame_20)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(10, 0, 10, 9)
        self.frame_23 = QFrame(self.frame_20)
        self.frame_23.setObjectName(u"frame_23")
        self.frame_23.setFrameShape(QFrame.NoFrame)
        self.frame_23.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_19 = QHBoxLayout(self.frame_23)
        self.horizontalLayout_19.setSpacing(0)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.name_lbl = QLabel(self.frame_23)
        self.name_lbl.setObjectName(u"name_lbl")
        self.name_lbl.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_19.addWidget(self.name_lbl)

        self.modify_name_le = QLineEdit(self.frame_23)
        self.modify_name_le.setObjectName(u"modify_name_le")

        self.horizontalLayout_19.addWidget(self.modify_name_le)


        self.verticalLayout_12.addWidget(self.frame_23)

        self.modify_com_fr = QFrame(self.frame_20)
        self.modify_com_fr.setObjectName(u"modify_com_fr")
        self.modify_com_fr.setFrameShape(QFrame.NoFrame)
        self.modify_com_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_29 = QHBoxLayout(self.modify_com_fr)
        self.horizontalLayout_29.setSpacing(0)
        self.horizontalLayout_29.setObjectName(u"horizontalLayout_29")
        self.horizontalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.label_20 = QLabel(self.modify_com_fr)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_29.addWidget(self.label_20)

        self.modify_com_cb = QComboBox(self.modify_com_fr)
        self.modify_com_cb.setObjectName(u"modify_com_cb")

        self.horizontalLayout_29.addWidget(self.modify_com_cb)


        self.verticalLayout_12.addWidget(self.modify_com_fr)

        self.modify_i2c_fr = QFrame(self.frame_20)
        self.modify_i2c_fr.setObjectName(u"modify_i2c_fr")
        self.modify_i2c_fr.setFrameShape(QFrame.NoFrame)
        self.modify_i2c_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_28 = QHBoxLayout(self.modify_i2c_fr)
        self.horizontalLayout_28.setSpacing(0)
        self.horizontalLayout_28.setObjectName(u"horizontalLayout_28")
        self.horizontalLayout_28.setContentsMargins(0, 0, 0, 0)
        self.label_17 = QLabel(self.modify_i2c_fr)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_28.addWidget(self.label_17)

        self.modify_i2c_le = QLineEdit(self.modify_i2c_fr)
        self.modify_i2c_le.setObjectName(u"modify_i2c_le")
        self.modify_i2c_le.setInputMethodHints(Qt.ImhDigitsOnly)

        self.horizontalLayout_28.addWidget(self.modify_i2c_le)


        self.verticalLayout_12.addWidget(self.modify_i2c_fr)

        self.modify_extra1_fr = QFrame(self.frame_20)
        self.modify_extra1_fr.setObjectName(u"modify_extra1_fr")
        self.modify_extra1_fr.setFrameShape(QFrame.NoFrame)
        self.modify_extra1_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_27 = QHBoxLayout(self.modify_extra1_fr)
        self.horizontalLayout_27.setSpacing(0)
        self.horizontalLayout_27.setObjectName(u"horizontalLayout_27")
        self.horizontalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.extra_name1_lbl = QLabel(self.modify_extra1_fr)
        self.extra_name1_lbl.setObjectName(u"extra_name1_lbl")
        self.extra_name1_lbl.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_27.addWidget(self.extra_name1_lbl)

        self.extra1_le = QLineEdit(self.modify_extra1_fr)
        self.extra1_le.setObjectName(u"extra1_le")
        self.extra1_le.setInputMethodHints(Qt.ImhDigitsOnly)

        self.horizontalLayout_27.addWidget(self.extra1_le)


        self.verticalLayout_12.addWidget(self.modify_extra1_fr)

        self.modify_extra2_fr = QFrame(self.frame_20)
        self.modify_extra2_fr.setObjectName(u"modify_extra2_fr")
        self.modify_extra2_fr.setFrameShape(QFrame.NoFrame)
        self.modify_extra2_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_26 = QHBoxLayout(self.modify_extra2_fr)
        self.horizontalLayout_26.setSpacing(0)
        self.horizontalLayout_26.setObjectName(u"horizontalLayout_26")
        self.horizontalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.extra_name2_lbl = QLabel(self.modify_extra2_fr)
        self.extra_name2_lbl.setObjectName(u"extra_name2_lbl")
        self.extra_name2_lbl.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_26.addWidget(self.extra_name2_lbl)

        self.extra2_le = QLineEdit(self.modify_extra2_fr)
        self.extra2_le.setObjectName(u"extra2_le")
        self.extra2_le.setInputMethodHints(Qt.ImhDigitsOnly)

        self.horizontalLayout_26.addWidget(self.extra2_le)


        self.verticalLayout_12.addWidget(self.modify_extra2_fr)

        self.modify_extra3_fr = QFrame(self.frame_20)
        self.modify_extra3_fr.setObjectName(u"modify_extra3_fr")
        self.modify_extra3_fr.setFrameShape(QFrame.StyledPanel)
        self.modify_extra3_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_65 = QHBoxLayout(self.modify_extra3_fr)
        self.horizontalLayout_65.setSpacing(0)
        self.horizontalLayout_65.setObjectName(u"horizontalLayout_65")
        self.horizontalLayout_65.setContentsMargins(0, 0, 0, 0)
        self.extra_name3_lbl = QLabel(self.modify_extra3_fr)
        self.extra_name3_lbl.setObjectName(u"extra_name3_lbl")
        self.extra_name3_lbl.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_65.addWidget(self.extra_name3_lbl)

        self.extra3_le = QLineEdit(self.modify_extra3_fr)
        self.extra3_le.setObjectName(u"extra3_le")

        self.horizontalLayout_65.addWidget(self.extra3_le)


        self.verticalLayout_12.addWidget(self.modify_extra3_fr)

        self.check_i2c_fr = QFrame(self.frame_20)
        self.check_i2c_fr.setObjectName(u"check_i2c_fr")
        self.check_i2c_fr.setFrameShape(QFrame.NoFrame)
        self.check_i2c_fr.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_31 = QHBoxLayout(self.check_i2c_fr)
        self.horizontalLayout_31.setObjectName(u"horizontalLayout_31")
        self.horizontalLayout_31.setContentsMargins(0, 5, 0, 0)
        self.modify_i2c_chb = QCheckBox(self.check_i2c_fr)
        self.modify_i2c_chb.setObjectName(u"modify_i2c_chb")

        self.horizontalLayout_31.addWidget(self.modify_i2c_chb)


        self.verticalLayout_12.addWidget(self.check_i2c_fr)


        self.horizontalLayout_30.addWidget(self.frame_20)


        self.verticalLayout_6.addWidget(self.frame_21)

        self.frame_13 = QFrame(self.frame_8)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setFrameShape(QFrame.NoFrame)
        self.frame_13.setFrameShadow(QFrame.Raised)
        self.frame_13.setLineWidth(0)
        self.horizontalLayout_15 = QHBoxLayout(self.frame_13)
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.modify_item_btn = QPushButton(self.frame_13)
        self.modify_item_btn.setObjectName(u"modify_item_btn")
        self.modify_item_btn.setMinimumSize(QSize(77, 50))

        self.horizontalLayout_15.addWidget(self.modify_item_btn)

        self.delete_item_btn = QPushButton(self.frame_13)
        self.delete_item_btn.setObjectName(u"delete_item_btn")
        self.delete_item_btn.setMinimumSize(QSize(77, 50))

        self.horizontalLayout_15.addWidget(self.delete_item_btn)

        self.find_i2c_btn = QPushButton(self.frame_13)
        self.find_i2c_btn.setObjectName(u"find_i2c_btn")
        self.find_i2c_btn.setMinimumSize(QSize(77, 50))
        self.find_i2c_btn.setMaximumSize(QSize(150, 16777215))
        self.find_i2c_btn.setToolTipDuration(3000)

        self.horizontalLayout_15.addWidget(self.find_i2c_btn)

        self.run_system_btn = QPushButton(self.frame_13)
        self.run_system_btn.setObjectName(u"run_system_btn")
        self.run_system_btn.setMinimumSize(QSize(77, 50))
        self.run_system_btn.setMaximumSize(QSize(16777215, 150))
        self.run_system_btn.setToolTipDuration(3000)

        self.horizontalLayout_15.addWidget(self.run_system_btn)


        self.verticalLayout_6.addWidget(self.frame_13)


        self.verticalLayout_7.addWidget(self.frame_8)


        self.verticalLayout_5.addWidget(self.frame_4)


        self.horizontalLayout_4.addWidget(self.frame_2)

        self.tabWidget.addTab(self.Config_tab, "")
        self.Connect_tab = QWidget()
        self.Connect_tab.setObjectName(u"Connect_tab")
        self.verticalLayout_26 = QVBoxLayout(self.Connect_tab)
        self.verticalLayout_26.setSpacing(0)
        self.verticalLayout_26.setObjectName(u"verticalLayout_26")
        self.verticalLayout_26.setContentsMargins(0, 0, 0, 0)
        self.connect_main_frame = QFrame(self.Connect_tab)
        self.connect_main_frame.setObjectName(u"connect_main_frame")
        self.connect_main_frame.setFrameShape(QFrame.StyledPanel)
        self.connect_main_frame.setFrameShadow(QFrame.Raised)
        self.connect_main_frame.setLineWidth(0)
        self.horizontalLayout_23 = QHBoxLayout(self.connect_main_frame)
        self.horizontalLayout_23.setSpacing(3)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.horizontalLayout_23.setContentsMargins(0, 0, 0, 0)
        self.com_frame = QFrame(self.connect_main_frame)
        self.com_frame.setObjectName(u"com_frame")
        sizePolicy2.setHeightForWidth(self.com_frame.sizePolicy().hasHeightForWidth())
        self.com_frame.setSizePolicy(sizePolicy2)
        self.com_frame.setMinimumSize(QSize(200, 0))
        self.com_frame.setMaximumSize(QSize(4000, 16777215))
        self.com_frame.setFrameShape(QFrame.NoFrame)
        self.com_frame.setFrameShadow(QFrame.Raised)
        self.com_frame.setLineWidth(0)
        self.verticalLayout_25 = QVBoxLayout(self.com_frame)
        self.verticalLayout_25.setObjectName(u"verticalLayout_25")
        self.verticalSpacer_7 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_25.addItem(self.verticalSpacer_7)

        self.frame_28 = QFrame(self.com_frame)
        self.frame_28.setObjectName(u"frame_28")
        self.frame_28.setFrameShape(QFrame.NoFrame)
        self.frame_28.setFrameShadow(QFrame.Raised)
        self.frame_28.setLineWidth(0)
        self.horizontalLayout_41 = QHBoxLayout(self.frame_28)
        self.horizontalLayout_41.setObjectName(u"horizontalLayout_41")
        self.label_28 = QLabel(self.frame_28)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setMaximumSize(QSize(150, 16777215))
        self.label_28.setLineWidth(0)

        self.horizontalLayout_41.addWidget(self.label_28)

        self.configure_lbl = QLabel(self.frame_28)
        self.configure_lbl.setObjectName(u"configure_lbl")
        font2 = QFont()
        font2.setFamilies([u"MS Shell Dlg 2"])
        font2.setPointSize(16)
        font2.setBold(False)
        font2.setItalic(False)
        self.configure_lbl.setFont(font2)
        self.configure_lbl.setStyleSheet(u"font: 75 16pt \"MS Shell Dlg 2\";\n"
"background-color: rgb(170, 255, 255);")
        self.configure_lbl.setLineWidth(0)
        self.configure_lbl.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_41.addWidget(self.configure_lbl)


        self.verticalLayout_25.addWidget(self.frame_28)

        self.line_11 = QFrame(self.com_frame)
        self.line_11.setObjectName(u"line_11")
        self.line_11.setFrameShadow(QFrame.Plain)
        self.line_11.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_25.addWidget(self.line_11)

        self.connect_lbl = QLabel(self.com_frame)
        self.connect_lbl.setObjectName(u"connect_lbl")
        self.connect_lbl.setMinimumSize(QSize(0, 50))
        self.connect_lbl.setFont(font)
        self.connect_lbl.setStyleSheet(u"#label{\n"
"\n"
"font: 14pt \"Arial\";\n"
"\n"
"}")
        self.connect_lbl.setLineWidth(0)
        self.connect_lbl.setAlignment(Qt.AlignCenter)

        self.verticalLayout_25.addWidget(self.connect_lbl)

        self.frame_26 = QFrame(self.com_frame)
        self.frame_26.setObjectName(u"frame_26")
        self.frame_26.setFrameShape(QFrame.NoFrame)
        self.frame_26.setFrameShadow(QFrame.Raised)
        self.frame_26.setLineWidth(0)
        self.verticalLayout_18 = QVBoxLayout(self.frame_26)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.frame_27 = QFrame(self.frame_26)
        self.frame_27.setObjectName(u"frame_27")
        self.frame_27.setFrameShape(QFrame.NoFrame)
        self.frame_27.setFrameShadow(QFrame.Raised)
        self.frame_27.setLineWidth(0)
        self.horizontalLayout_35 = QHBoxLayout(self.frame_27)
        self.horizontalLayout_35.setObjectName(u"horizontalLayout_35")
        self.com_refresh_btn = QPushButton(self.frame_27)
        self.com_refresh_btn.setObjectName(u"com_refresh_btn")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.com_refresh_btn.sizePolicy().hasHeightForWidth())
        self.com_refresh_btn.setSizePolicy(sizePolicy4)
        self.com_refresh_btn.setMinimumSize(QSize(77, 50))
        self.com_refresh_btn.setMaximumSize(QSize(150, 16777215))
        self.com_refresh_btn.setFont(font)

        self.horizontalLayout_35.addWidget(self.com_refresh_btn)


        self.verticalLayout_18.addWidget(self.frame_27)

        self.com_sel_fram = QFrame(self.frame_26)
        self.com_sel_fram.setObjectName(u"com_sel_fram")
        self.com_sel_fram.setFrameShape(QFrame.NoFrame)
        self.com_sel_fram.setFrameShadow(QFrame.Raised)
        self.com_sel_fram.setLineWidth(0)
        self.horizontalLayout_20 = QHBoxLayout(self.com_sel_fram)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_20.addItem(self.horizontalSpacer_2)

        self.label_10 = QLabel(self.com_sel_fram)
        self.label_10.setObjectName(u"label_10")
        sizePolicy2.setHeightForWidth(self.label_10.sizePolicy().hasHeightForWidth())
        self.label_10.setSizePolicy(sizePolicy2)

        self.horizontalLayout_20.addWidget(self.label_10)

        self.com_cb = QComboBox(self.com_sel_fram)
        self.com_cb.setObjectName(u"com_cb")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.com_cb.sizePolicy().hasHeightForWidth())
        self.com_cb.setSizePolicy(sizePolicy5)
        self.com_cb.setMinimumSize(QSize(0, 50))
        self.com_cb.setMaximumSize(QSize(300, 16777215))

        self.horizontalLayout_20.addWidget(self.com_cb)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_20.addItem(self.horizontalSpacer_3)


        self.verticalLayout_18.addWidget(self.com_sel_fram)

        self.com_sel_fram_2 = QFrame(self.frame_26)
        self.com_sel_fram_2.setObjectName(u"com_sel_fram_2")
        self.com_sel_fram_2.setFrameShape(QFrame.NoFrame)
        self.com_sel_fram_2.setFrameShadow(QFrame.Raised)
        self.com_sel_fram_2.setLineWidth(0)
        self.horizontalLayout_33 = QHBoxLayout(self.com_sel_fram_2)
        self.horizontalLayout_33.setObjectName(u"horizontalLayout_33")
        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_33.addItem(self.horizontalSpacer_4)

        self.label_11 = QLabel(self.com_sel_fram_2)
        self.label_11.setObjectName(u"label_11")
        sizePolicy2.setHeightForWidth(self.label_11.sizePolicy().hasHeightForWidth())
        self.label_11.setSizePolicy(sizePolicy2)

        self.horizontalLayout_33.addWidget(self.label_11)

        self.com_cb_2 = QComboBox(self.com_sel_fram_2)
        self.com_cb_2.setObjectName(u"com_cb_2")
        sizePolicy5.setHeightForWidth(self.com_cb_2.sizePolicy().hasHeightForWidth())
        self.com_cb_2.setSizePolicy(sizePolicy5)
        self.com_cb_2.setMinimumSize(QSize(0, 50))
        self.com_cb_2.setMaximumSize(QSize(300, 16777215))

        self.horizontalLayout_33.addWidget(self.com_cb_2)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_33.addItem(self.horizontalSpacer_7)


        self.verticalLayout_18.addWidget(self.com_sel_fram_2)

        self.com_sel_fram_3 = QFrame(self.frame_26)
        self.com_sel_fram_3.setObjectName(u"com_sel_fram_3")
        self.com_sel_fram_3.setFrameShape(QFrame.NoFrame)
        self.com_sel_fram_3.setFrameShadow(QFrame.Raised)
        self.com_sel_fram_3.setLineWidth(0)
        self.horizontalLayout_34 = QHBoxLayout(self.com_sel_fram_3)
        self.horizontalLayout_34.setObjectName(u"horizontalLayout_34")
        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_34.addItem(self.horizontalSpacer_6)

        self.label_16 = QLabel(self.com_sel_fram_3)
        self.label_16.setObjectName(u"label_16")
        sizePolicy2.setHeightForWidth(self.label_16.sizePolicy().hasHeightForWidth())
        self.label_16.setSizePolicy(sizePolicy2)

        self.horizontalLayout_34.addWidget(self.label_16)

        self.com_cb_3 = QComboBox(self.com_sel_fram_3)
        self.com_cb_3.setObjectName(u"com_cb_3")
        sizePolicy5.setHeightForWidth(self.com_cb_3.sizePolicy().hasHeightForWidth())
        self.com_cb_3.setSizePolicy(sizePolicy5)
        self.com_cb_3.setMinimumSize(QSize(0, 50))
        self.com_cb_3.setMaximumSize(QSize(300, 16777215))

        self.horizontalLayout_34.addWidget(self.com_cb_3)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_34.addItem(self.horizontalSpacer_8)


        self.verticalLayout_18.addWidget(self.com_sel_fram_3)


        self.verticalLayout_25.addWidget(self.frame_26)

        self.line_14 = QFrame(self.com_frame)
        self.line_14.setObjectName(u"line_14")
        self.line_14.setFrameShadow(QFrame.Plain)
        self.line_14.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_25.addWidget(self.line_14)

        self.connect_frame = QFrame(self.com_frame)
        self.connect_frame.setObjectName(u"connect_frame")
        self.connect_frame.setFrameShape(QFrame.NoFrame)
        self.connect_frame.setFrameShadow(QFrame.Plain)
        self.connect_frame.setLineWidth(0)
        self.horizontalLayout_21 = QHBoxLayout(self.connect_frame)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.connect_btn = QPushButton(self.connect_frame)
        self.connect_btn.setObjectName(u"connect_btn")
        self.connect_btn.setMinimumSize(QSize(77, 50))
        self.connect_btn.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_21.addWidget(self.connect_btn)


        self.verticalLayout_25.addWidget(self.connect_frame)

        self.disconnect_frame = QFrame(self.com_frame)
        self.disconnect_frame.setObjectName(u"disconnect_frame")
        self.disconnect_frame.setFrameShape(QFrame.NoFrame)
        self.disconnect_frame.setFrameShadow(QFrame.Raised)
        self.disconnect_frame.setLineWidth(0)
        self.horizontalLayout_22 = QHBoxLayout(self.disconnect_frame)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.disconnect_btn = QPushButton(self.disconnect_frame)
        self.disconnect_btn.setObjectName(u"disconnect_btn")
        self.disconnect_btn.setMinimumSize(QSize(77, 50))
        self.disconnect_btn.setMaximumSize(QSize(200, 16777215))
        self.disconnect_btn.setFont(font)

        self.horizontalLayout_22.addWidget(self.disconnect_btn)


        self.verticalLayout_25.addWidget(self.disconnect_frame)

        self.line_13 = QFrame(self.com_frame)
        self.line_13.setObjectName(u"line_13")
        self.line_13.setFrameShadow(QFrame.Plain)
        self.line_13.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_25.addWidget(self.line_13)

        self.para_frame = QFrame(self.com_frame)
        self.para_frame.setObjectName(u"para_frame")
        sizePolicy2.setHeightForWidth(self.para_frame.sizePolicy().hasHeightForWidth())
        self.para_frame.setSizePolicy(sizePolicy2)
        self.para_frame.setMinimumSize(QSize(0, 0))
        self.para_frame.setMaximumSize(QSize(4000, 16777215))
        self.para_frame.setStyleSheet(u"QLabel{\n"
"	\n"
"	font: 9pt \"Arial\";\n"
"}\n"
"\n"
"QLineEdit{\n"
"	\n"
"	font: 9pt \"Arial\";\n"
"}")
        self.para_frame.setFrameShape(QFrame.NoFrame)
        self.para_frame.setFrameShadow(QFrame.Raised)
        self.para_frame.setLineWidth(0)
        self.horizontalLayout_25 = QHBoxLayout(self.para_frame)
        self.horizontalLayout_25.setSpacing(0)
        self.horizontalLayout_25.setObjectName(u"horizontalLayout_25")
        self.horizontalLayout_25.setContentsMargins(0, 0, 5, 0)
        self.para_frame2 = QFrame(self.para_frame)
        self.para_frame2.setObjectName(u"para_frame2")
        self.para_frame2.setFrameShape(QFrame.NoFrame)
        self.para_frame2.setFrameShadow(QFrame.Raised)
        self.para_frame2.setLineWidth(0)
        self.verticalLayout_20 = QVBoxLayout(self.para_frame2)
        self.verticalLayout_20.setSpacing(0)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.verticalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.para_btn_frame = QFrame(self.para_frame2)
        self.para_btn_frame.setObjectName(u"para_btn_frame")
        self.para_btn_frame.setMaximumSize(QSize(3000, 16777215))
        self.para_btn_frame.setFrameShape(QFrame.NoFrame)
        self.para_btn_frame.setFrameShadow(QFrame.Plain)
        self.para_btn_frame.setLineWidth(0)
        self.horizontalLayout_39 = QHBoxLayout(self.para_btn_frame)
        self.horizontalLayout_39.setObjectName(u"horizontalLayout_39")
        self.frame_82 = QFrame(self.para_btn_frame)
        self.frame_82.setObjectName(u"frame_82")
        self.frame_82.setMaximumSize(QSize(400, 16777215))
        self.frame_82.setFrameShape(QFrame.NoFrame)
        self.frame_82.setFrameShadow(QFrame.Plain)
        self.frame_82.setLineWidth(0)
        self.verticalLayout_9 = QVBoxLayout(self.frame_82)
        self.verticalLayout_9.setSpacing(3)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(-1, 0, -1, 0)
        self.label_75 = QLabel(self.frame_82)
        self.label_75.setObjectName(u"label_75")
        self.label_75.setMaximumSize(QSize(16777215, 40))
        self.label_75.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.verticalLayout_9.addWidget(self.label_75)

        self.project_name_le = QLineEdit(self.frame_82)
        self.project_name_le.setObjectName(u"project_name_le")
        self.project_name_le.setMinimumSize(QSize(0, 40))
        self.project_name_le.setMaximumSize(QSize(16777215, 50))
        self.project_name_le.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.verticalLayout_9.addWidget(self.project_name_le)

        self.set_project_name_btn = QPushButton(self.frame_82)
        self.set_project_name_btn.setObjectName(u"set_project_name_btn")
        sizePolicy.setHeightForWidth(self.set_project_name_btn.sizePolicy().hasHeightForWidth())
        self.set_project_name_btn.setSizePolicy(sizePolicy)
        self.set_project_name_btn.setMinimumSize(QSize(77, 50))
        self.set_project_name_btn.setMaximumSize(QSize(1500, 50))

        self.verticalLayout_9.addWidget(self.set_project_name_btn)

        self.line_12 = QFrame(self.frame_82)
        self.line_12.setObjectName(u"line_12")
        self.line_12.setFrameShape(QFrame.Shape.HLine)
        self.line_12.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_9.addWidget(self.line_12)


        self.horizontalLayout_39.addWidget(self.frame_82)


        self.verticalLayout_20.addWidget(self.para_btn_frame)


        self.horizontalLayout_25.addWidget(self.para_frame2)


        self.verticalLayout_25.addWidget(self.para_frame)

        self.verticalSpacer_8 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_25.addItem(self.verticalSpacer_8)


        self.horizontalLayout_23.addWidget(self.com_frame)


        self.verticalLayout_26.addWidget(self.connect_main_frame)

        self.tabWidget.addTab(self.Connect_tab, "")
        self.Method_dev_tab = QWidget()
        self.Method_dev_tab.setObjectName(u"Method_dev_tab")
        self.horizontalLayout_36 = QHBoxLayout(self.Method_dev_tab)
        self.horizontalLayout_36.setSpacing(6)
        self.horizontalLayout_36.setObjectName(u"horizontalLayout_36")
        self.horizontalLayout_36.setContentsMargins(0, 6, 0, 0)
        self.frame_71 = QFrame(self.Method_dev_tab)
        self.frame_71.setObjectName(u"frame_71")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.frame_71.sizePolicy().hasHeightForWidth())
        self.frame_71.setSizePolicy(sizePolicy6)
        self.frame_71.setFrameShape(QFrame.NoFrame)
        self.frame_71.setFrameShadow(QFrame.Raised)
        self.frame_71.setLineWidth(0)
        self.horizontalLayout_40 = QHBoxLayout(self.frame_71)
        self.horizontalLayout_40.setSpacing(6)
        self.horizontalLayout_40.setObjectName(u"horizontalLayout_40")
        self.horizontalLayout_40.setContentsMargins(0, 6, 0, 0)
        self.frame_80 = QFrame(self.frame_71)
        self.frame_80.setObjectName(u"frame_80")
        sizePolicy7 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy7.setHorizontalStretch(0)
        sizePolicy7.setVerticalStretch(0)
        sizePolicy7.setHeightForWidth(self.frame_80.sizePolicy().hasHeightForWidth())
        self.frame_80.setSizePolicy(sizePolicy7)
        self.frame_80.setMinimumSize(QSize(350, 0))
        self.frame_80.setMaximumSize(QSize(400, 16777215))
        self.frame_80.setFrameShape(QFrame.NoFrame)
        self.frame_80.setFrameShadow(QFrame.Raised)
        self.frame_80.setLineWidth(0)
        self.verticalLayout_16 = QVBoxLayout(self.frame_80)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(-1, 0, 0, 6)
        self.frame_81 = QFrame(self.frame_80)
        self.frame_81.setObjectName(u"frame_81")
        sizePolicy3.setHeightForWidth(self.frame_81.sizePolicy().hasHeightForWidth())
        self.frame_81.setSizePolicy(sizePolicy3)
        self.frame_81.setMinimumSize(QSize(0, 0))
        self.frame_81.setMaximumSize(QSize(16777215, 550))
        self.frame_81.setFrameShape(QFrame.NoFrame)
        self.frame_81.setFrameShadow(QFrame.Plain)
        self.frame_81.setLineWidth(0)
        self.verticalLayout_8 = QVBoxLayout(self.frame_81)
        self.verticalLayout_8.setSpacing(3)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setSizeConstraint(QLayout.SetDefaultConstraint)
        self.verticalLayout_8.setContentsMargins(5, 0, 5, 5)
        self.label_84 = QLabel(self.frame_81)
        self.label_84.setObjectName(u"label_84")
        sizePolicy8 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        sizePolicy8.setHorizontalStretch(0)
        sizePolicy8.setVerticalStretch(0)
        sizePolicy8.setHeightForWidth(self.label_84.sizePolicy().hasHeightForWidth())
        self.label_84.setSizePolicy(sizePolicy8)
        self.label_84.setMaximumSize(QSize(16777215, 30))
        self.label_84.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")
        self.label_84.setFrameShape(QFrame.NoFrame)
        self.label_84.setLineWidth(0)

        self.verticalLayout_8.addWidget(self.label_84)

        self.line_21 = QFrame(self.frame_81)
        self.line_21.setObjectName(u"line_21")
        sizePolicy.setHeightForWidth(self.line_21.sizePolicy().hasHeightForWidth())
        self.line_21.setSizePolicy(sizePolicy)
        self.line_21.setMaximumSize(QSize(16777215, 5))
        self.line_21.setFrameShadow(QFrame.Plain)
        self.line_21.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_21)

        self.frame_35 = QFrame(self.frame_81)
        self.frame_35.setObjectName(u"frame_35")
        sizePolicy8.setHeightForWidth(self.frame_35.sizePolicy().hasHeightForWidth())
        self.frame_35.setSizePolicy(sizePolicy8)
        self.frame_35.setMaximumSize(QSize(16777215, 100))
        self.frame_35.setFrameShape(QFrame.NoFrame)
        self.frame_35.setFrameShadow(QFrame.Plain)
        self.frame_35.setLineWidth(0)
        self.verticalLayout_24 = QVBoxLayout(self.frame_35)
        self.verticalLayout_24.setSpacing(7)
        self.verticalLayout_24.setObjectName(u"verticalLayout_24")
        self.verticalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.frame_84 = QFrame(self.frame_35)
        self.frame_84.setObjectName(u"frame_84")
        sizePolicy3.setHeightForWidth(self.frame_84.sizePolicy().hasHeightForWidth())
        self.frame_84.setSizePolicy(sizePolicy3)
        self.frame_84.setFrameShape(QFrame.NoFrame)
        self.frame_84.setFrameShadow(QFrame.Raised)
        self.frame_84.setLineWidth(0)
        self.horizontalLayout_42 = QHBoxLayout(self.frame_84)
        self.horizontalLayout_42.setSpacing(2)
        self.horizontalLayout_42.setObjectName(u"horizontalLayout_42")
        self.horizontalLayout_42.setContentsMargins(0, 0, 0, 0)
        self.add_pump_btn = QPushButton(self.frame_84)
        self.add_pump_btn.setObjectName(u"add_pump_btn")
        sizePolicy9 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy9.setHorizontalStretch(0)
        sizePolicy9.setVerticalStretch(0)
        sizePolicy9.setHeightForWidth(self.add_pump_btn.sizePolicy().hasHeightForWidth())
        self.add_pump_btn.setSizePolicy(sizePolicy9)
        self.add_pump_btn.setMinimumSize(QSize(77, 30))
        self.add_pump_btn.setMaximumSize(QSize(75, 16777215))
        self.add_pump_btn.setToolTipDuration(2000)

        self.horizontalLayout_42.addWidget(self.add_pump_btn)

        self.pump_combo = QComboBox(self.frame_84)
        self.pump_combo.setObjectName(u"pump_combo")
        sizePolicy10 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy10.setHorizontalStretch(0)
        sizePolicy10.setVerticalStretch(0)
        sizePolicy10.setHeightForWidth(self.pump_combo.sizePolicy().hasHeightForWidth())
        self.pump_combo.setSizePolicy(sizePolicy10)
        self.pump_combo.setMinimumSize(QSize(100, 0))

        self.horizontalLayout_42.addWidget(self.pump_combo)

        self.pump_list_combo = QComboBox(self.frame_84)
        self.pump_list_combo.setObjectName(u"pump_list_combo")

        self.horizontalLayout_42.addWidget(self.pump_list_combo)


        self.verticalLayout_24.addWidget(self.frame_84)

        self.frame_85 = QFrame(self.frame_35)
        self.frame_85.setObjectName(u"frame_85")
        sizePolicy3.setHeightForWidth(self.frame_85.sizePolicy().hasHeightForWidth())
        self.frame_85.setSizePolicy(sizePolicy3)
        self.frame_85.setFrameShape(QFrame.NoFrame)
        self.frame_85.setFrameShadow(QFrame.Raised)
        self.frame_85.setLineWidth(0)
        self.horizontalLayout_43 = QHBoxLayout(self.frame_85)
        self.horizontalLayout_43.setSpacing(3)
        self.horizontalLayout_43.setObjectName(u"horizontalLayout_43")
        self.horizontalLayout_43.setContentsMargins(-1, 0, -1, 0)
        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_43.addItem(self.horizontalSpacer_5)

        self.label_76 = QLabel(self.frame_85)
        self.label_76.setObjectName(u"label_76")
        self.label_76.setMinimumSize(QSize(25, 0))
        self.label_76.setMaximumSize(QSize(25, 16777215))
        self.label_76.setLineWidth(0)
        self.label_76.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_43.addWidget(self.label_76)

        self.flow_rate_input = QLineEdit(self.frame_85)
        self.flow_rate_input.setObjectName(u"flow_rate_input")
        sizePolicy10.setHeightForWidth(self.flow_rate_input.sizePolicy().hasHeightForWidth())
        self.flow_rate_input.setSizePolicy(sizePolicy10)
        self.flow_rate_input.setMinimumSize(QSize(75, 0))
        self.flow_rate_input.setMaximumSize(QSize(75, 16777215))

        self.horizontalLayout_43.addWidget(self.flow_rate_input)

        self.label_77 = QLabel(self.frame_85)
        self.label_77.setObjectName(u"label_77")
        self.label_77.setLineWidth(0)

        self.horizontalLayout_43.addWidget(self.label_77)

        self.volume_input = QLineEdit(self.frame_85)
        self.volume_input.setObjectName(u"volume_input")
        self.volume_input.setMaximumSize(QSize(75, 16777215))

        self.horizontalLayout_43.addWidget(self.volume_input)

        self.label_78 = QLabel(self.frame_85)
        self.label_78.setObjectName(u"label_78")
        self.label_78.setLineWidth(0)

        self.horizontalLayout_43.addWidget(self.label_78)


        self.verticalLayout_24.addWidget(self.frame_85)

        self.frame_36 = QFrame(self.frame_35)
        self.frame_36.setObjectName(u"frame_36")
        sizePolicy3.setHeightForWidth(self.frame_36.sizePolicy().hasHeightForWidth())
        self.frame_36.setSizePolicy(sizePolicy3)
        self.frame_36.setFrameShape(QFrame.NoFrame)
        self.frame_36.setFrameShadow(QFrame.Raised)
        self.frame_36.setLineWidth(0)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_36)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.add_home_pump_btn = QPushButton(self.frame_36)
        self.add_home_pump_btn.setObjectName(u"add_home_pump_btn")
        sizePolicy9.setHeightForWidth(self.add_home_pump_btn.sizePolicy().hasHeightForWidth())
        self.add_home_pump_btn.setSizePolicy(sizePolicy9)
        self.add_home_pump_btn.setMinimumSize(QSize(77, 30))
        self.add_home_pump_btn.setMaximumSize(QSize(75, 750))
        self.add_home_pump_btn.setToolTipDuration(2000)

        self.horizontalLayout_2.addWidget(self.add_home_pump_btn)

        self.label_33 = QLabel(self.frame_36)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setMaximumSize(QSize(75, 16777215))
        self.label_33.setLineWidth(0)

        self.horizontalLayout_2.addWidget(self.label_33)

        self.pump_list_combo_2 = QComboBox(self.frame_36)
        self.pump_list_combo_2.setObjectName(u"pump_list_combo_2")

        self.horizontalLayout_2.addWidget(self.pump_list_combo_2)


        self.verticalLayout_24.addWidget(self.frame_36)


        self.verticalLayout_8.addWidget(self.frame_35)

        self.line_2 = QFrame(self.frame_81)
        self.line_2.setObjectName(u"line_2")
        sizePolicy.setHeightForWidth(self.line_2.sizePolicy().hasHeightForWidth())
        self.line_2.setSizePolicy(sizePolicy)
        self.line_2.setMaximumSize(QSize(16777215, 5))
        self.line_2.setFrameShadow(QFrame.Plain)
        self.line_2.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_2)

        self.frame_45 = QFrame(self.frame_81)
        self.frame_45.setObjectName(u"frame_45")
        sizePolicy8.setHeightForWidth(self.frame_45.sizePolicy().hasHeightForWidth())
        self.frame_45.setSizePolicy(sizePolicy8)
        self.frame_45.setMaximumSize(QSize(16777215, 60))
        self.frame_45.setFrameShape(QFrame.NoFrame)
        self.frame_45.setFrameShadow(QFrame.Raised)
        self.verticalLayout_17 = QVBoxLayout(self.frame_45)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.frame_89 = QFrame(self.frame_45)
        self.frame_89.setObjectName(u"frame_89")
        sizePolicy8.setHeightForWidth(self.frame_89.sizePolicy().hasHeightForWidth())
        self.frame_89.setSizePolicy(sizePolicy8)
        self.frame_89.setMaximumSize(QSize(16777215, 30))
        self.frame_89.setFrameShape(QFrame.NoFrame)
        self.frame_89.setFrameShadow(QFrame.Plain)
        self.frame_89.setLineWidth(0)
        self.horizontalLayout_47 = QHBoxLayout(self.frame_89)
        self.horizontalLayout_47.setSpacing(4)
        self.horizontalLayout_47.setObjectName(u"horizontalLayout_47")
        self.horizontalLayout_47.setContentsMargins(0, 0, 0, 0)
        self.add_valve_btn = QPushButton(self.frame_89)
        self.add_valve_btn.setObjectName(u"add_valve_btn")
        sizePolicy9.setHeightForWidth(self.add_valve_btn.sizePolicy().hasHeightForWidth())
        self.add_valve_btn.setSizePolicy(sizePolicy9)
        self.add_valve_btn.setMinimumSize(QSize(77, 30))
        self.add_valve_btn.setMaximumSize(QSize(75, 16777215))
        self.add_valve_btn.setToolTipDuration(2000)

        self.horizontalLayout_47.addWidget(self.add_valve_btn)

        self.label_81 = QLabel(self.frame_89)
        self.label_81.setObjectName(u"label_81")
        sizePolicy11 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy11.setHorizontalStretch(0)
        sizePolicy11.setVerticalStretch(0)
        sizePolicy11.setHeightForWidth(self.label_81.sizePolicy().hasHeightForWidth())
        self.label_81.setSizePolicy(sizePolicy11)
        self.label_81.setMaximumSize(QSize(40, 16777215))
        self.label_81.setLineWidth(0)

        self.horizontalLayout_47.addWidget(self.label_81)

        self.valve_list_combo = QComboBox(self.frame_89)
        self.valve_list_combo.setObjectName(u"valve_list_combo")
        sizePolicy10.setHeightForWidth(self.valve_list_combo.sizePolicy().hasHeightForWidth())
        self.valve_list_combo.setSizePolicy(sizePolicy10)
        self.valve_list_combo.setMaximumSize(QSize(150, 16777215))

        self.horizontalLayout_47.addWidget(self.valve_list_combo)

        self.label_21 = QLabel(self.frame_89)
        self.label_21.setObjectName(u"label_21")
        sizePolicy2.setHeightForWidth(self.label_21.sizePolicy().hasHeightForWidth())
        self.label_21.setSizePolicy(sizePolicy2)
        self.label_21.setMaximumSize(QSize(80, 16777215))
        self.label_21.setLineWidth(0)

        self.horizontalLayout_47.addWidget(self.label_21)

        self.cb_valve_pos = QComboBox(self.frame_89)
        self.cb_valve_pos.setObjectName(u"cb_valve_pos")
        sizePolicy10.setHeightForWidth(self.cb_valve_pos.sizePolicy().hasHeightForWidth())
        self.cb_valve_pos.setSizePolicy(sizePolicy10)
        self.cb_valve_pos.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout_47.addWidget(self.cb_valve_pos)

        self.valve_mode_cb = QComboBox(self.frame_89)
        self.valve_mode_cb.setObjectName(u"valve_mode_cb")
        self.valve_mode_cb.setMaximumSize(QSize(50, 16777215))

        self.horizontalLayout_47.addWidget(self.valve_mode_cb)

        self.horizontalSpacer_11 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_47.addItem(self.horizontalSpacer_11)


        self.verticalLayout_17.addWidget(self.frame_89)


        self.verticalLayout_8.addWidget(self.frame_45)

        self.line_8 = QFrame(self.frame_81)
        self.line_8.setObjectName(u"line_8")
        sizePolicy.setHeightForWidth(self.line_8.sizePolicy().hasHeightForWidth())
        self.line_8.setSizePolicy(sizePolicy)
        self.line_8.setMaximumSize(QSize(16777215, 5))
        self.line_8.setFrameShadow(QFrame.Plain)
        self.line_8.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_8)

        self.frame_86 = QFrame(self.frame_81)
        self.frame_86.setObjectName(u"frame_86")
        sizePolicy8.setHeightForWidth(self.frame_86.sizePolicy().hasHeightForWidth())
        self.frame_86.setSizePolicy(sizePolicy8)
        self.frame_86.setMaximumSize(QSize(16777215, 30))
        self.frame_86.setFrameShape(QFrame.NoFrame)
        self.frame_86.setFrameShadow(QFrame.Plain)
        self.frame_86.setLineWidth(0)
        self.horizontalLayout_44 = QHBoxLayout(self.frame_86)
        self.horizontalLayout_44.setSpacing(2)
        self.horizontalLayout_44.setObjectName(u"horizontalLayout_44")
        self.horizontalLayout_44.setContentsMargins(0, 0, 0, 0)
        self.add_degasser_btn = QPushButton(self.frame_86)
        self.add_degasser_btn.setObjectName(u"add_degasser_btn")
        sizePolicy9.setHeightForWidth(self.add_degasser_btn.sizePolicy().hasHeightForWidth())
        self.add_degasser_btn.setSizePolicy(sizePolicy9)
        self.add_degasser_btn.setMinimumSize(QSize(77, 30))
        self.add_degasser_btn.setMaximumSize(QSize(75, 16777215))
        self.add_degasser_btn.setToolTipDuration(2000)

        self.horizontalLayout_44.addWidget(self.add_degasser_btn)

        self.label_22 = QLabel(self.frame_86)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setMaximumSize(QSize(20, 16777215))
        self.label_22.setLineWidth(0)

        self.horizontalLayout_44.addWidget(self.label_22)

        self.vacuum_list_combo = QComboBox(self.frame_86)
        self.vacuum_list_combo.setObjectName(u"vacuum_list_combo")
        sizePolicy10.setHeightForWidth(self.vacuum_list_combo.sizePolicy().hasHeightForWidth())
        self.vacuum_list_combo.setSizePolicy(sizePolicy10)
        self.vacuum_list_combo.setMaximumSize(QSize(300, 16777215))

        self.horizontalLayout_44.addWidget(self.vacuum_list_combo)

        self.label_26 = QLabel(self.frame_86)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setMaximumSize(QSize(20, 16777215))
        self.label_26.setLineWidth(0)

        self.horizontalLayout_44.addWidget(self.label_26)

        self.vac_level_le = QLineEdit(self.frame_86)
        self.vac_level_le.setObjectName(u"vac_level_le")
        sizePolicy10.setHeightForWidth(self.vac_level_le.sizePolicy().hasHeightForWidth())
        self.vac_level_le.setSizePolicy(sizePolicy10)
        self.vac_level_le.setMaximumSize(QSize(40, 16777215))

        self.horizontalLayout_44.addWidget(self.vac_level_le)

        self.label_27 = QLabel(self.frame_86)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setLineWidth(0)

        self.horizontalLayout_44.addWidget(self.label_27)


        self.verticalLayout_8.addWidget(self.frame_86)

        self.line_9 = QFrame(self.frame_81)
        self.line_9.setObjectName(u"line_9")
        sizePolicy.setHeightForWidth(self.line_9.sizePolicy().hasHeightForWidth())
        self.line_9.setSizePolicy(sizePolicy)
        self.line_9.setMaximumSize(QSize(16777215, 5))
        self.line_9.setFrameShadow(QFrame.Plain)
        self.line_9.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_9)

        self.frame_87 = QFrame(self.frame_81)
        self.frame_87.setObjectName(u"frame_87")
        sizePolicy8.setHeightForWidth(self.frame_87.sizePolicy().hasHeightForWidth())
        self.frame_87.setSizePolicy(sizePolicy8)
        self.frame_87.setMaximumSize(QSize(16777215, 30))
        self.frame_87.setFrameShape(QFrame.NoFrame)
        self.frame_87.setFrameShadow(QFrame.Plain)
        self.frame_87.setLineWidth(0)
        self.horizontalLayout_45 = QHBoxLayout(self.frame_87)
        self.horizontalLayout_45.setSpacing(6)
        self.horizontalLayout_45.setObjectName(u"horizontalLayout_45")
        self.horizontalLayout_45.setContentsMargins(0, 0, 0, 0)
        self.add_wait_btn = QPushButton(self.frame_87)
        self.add_wait_btn.setObjectName(u"add_wait_btn")
        sizePolicy9.setHeightForWidth(self.add_wait_btn.sizePolicy().hasHeightForWidth())
        self.add_wait_btn.setSizePolicy(sizePolicy9)
        self.add_wait_btn.setMinimumSize(QSize(77, 30))
        self.add_wait_btn.setMaximumSize(QSize(75, 16777215))
        self.add_wait_btn.setToolTipDuration(2000)

        self.horizontalLayout_45.addWidget(self.add_wait_btn)

        self.label_79 = QLabel(self.frame_87)
        self.label_79.setObjectName(u"label_79")
        self.label_79.setMaximumSize(QSize(75, 16777215))
        self.label_79.setLineWidth(0)
        self.label_79.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_45.addWidget(self.label_79)

        self.wait_time_input = QLineEdit(self.frame_87)
        self.wait_time_input.setObjectName(u"wait_time_input")
        self.wait_time_input.setMaximumSize(QSize(100, 16777215))

        self.horizontalLayout_45.addWidget(self.wait_time_input)

        self.label_80 = QLabel(self.frame_87)
        self.label_80.setObjectName(u"label_80")
        self.label_80.setLineWidth(0)

        self.horizontalLayout_45.addWidget(self.label_80)


        self.verticalLayout_8.addWidget(self.frame_87)

        self.line_3 = QFrame(self.frame_81)
        self.line_3.setObjectName(u"line_3")
        sizePolicy.setHeightForWidth(self.line_3.sizePolicy().hasHeightForWidth())
        self.line_3.setSizePolicy(sizePolicy)
        self.line_3.setMaximumSize(QSize(16777215, 5))
        self.line_3.setFrameShadow(QFrame.Plain)
        self.line_3.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_3)

        self.frame_40 = QFrame(self.frame_81)
        self.frame_40.setObjectName(u"frame_40")
        sizePolicy3.setHeightForWidth(self.frame_40.sizePolicy().hasHeightForWidth())
        self.frame_40.setSizePolicy(sizePolicy3)
        self.frame_40.setMaximumSize(QSize(16777215, 60))
        self.frame_40.setFrameShape(QFrame.NoFrame)
        self.frame_40.setFrameShadow(QFrame.Plain)
        self.frame_40.setLineWidth(0)
        self.verticalLayout_28 = QVBoxLayout(self.frame_40)
        self.verticalLayout_28.setObjectName(u"verticalLayout_28")
        self.verticalLayout_28.setContentsMargins(0, 0, 0, 0)
        self.frame_88 = QFrame(self.frame_40)
        self.frame_88.setObjectName(u"frame_88")
        sizePolicy8.setHeightForWidth(self.frame_88.sizePolicy().hasHeightForWidth())
        self.frame_88.setSizePolicy(sizePolicy8)
        self.frame_88.setMaximumSize(QSize(16777215, 30))
        self.frame_88.setFrameShape(QFrame.NoFrame)
        self.frame_88.setFrameShadow(QFrame.Sunken)
        self.frame_88.setLineWidth(0)
        self.horizontalLayout_46 = QHBoxLayout(self.frame_88)
        self.horizontalLayout_46.setSpacing(5)
        self.horizontalLayout_46.setObjectName(u"horizontalLayout_46")
        self.horizontalLayout_46.setContentsMargins(0, 0, 0, 0)
        self.add_logging_btn = QPushButton(self.frame_88)
        self.add_logging_btn.setObjectName(u"add_logging_btn")
        sizePolicy9.setHeightForWidth(self.add_logging_btn.sizePolicy().hasHeightForWidth())
        self.add_logging_btn.setSizePolicy(sizePolicy9)
        self.add_logging_btn.setMinimumSize(QSize(77, 30))
        self.add_logging_btn.setMaximumSize(QSize(75, 16777215))
        self.add_logging_btn.setToolTipDuration(2000)

        self.horizontalLayout_46.addWidget(self.add_logging_btn)

        self.label_30 = QLabel(self.frame_88)
        self.label_30.setObjectName(u"label_30")
        sizePolicy11.setHeightForWidth(self.label_30.sizePolicy().hasHeightForWidth())
        self.label_30.setSizePolicy(sizePolicy11)
        self.label_30.setMinimumSize(QSize(100, 0))
        self.label_30.setMaximumSize(QSize(100, 16777215))
        self.label_30.setLineWidth(0)

        self.horizontalLayout_46.addWidget(self.label_30)

        self.system_logging_cb = QComboBox(self.frame_88)
        self.system_logging_cb.setObjectName(u"system_logging_cb")
        sizePolicy9.setHeightForWidth(self.system_logging_cb.sizePolicy().hasHeightForWidth())
        self.system_logging_cb.setSizePolicy(sizePolicy9)
        self.system_logging_cb.setMaximumSize(QSize(400, 16777215))

        self.horizontalLayout_46.addWidget(self.system_logging_cb)

        self.label_42 = QLabel(self.frame_88)
        self.label_42.setObjectName(u"label_42")
        self.label_42.setLineWidth(0)

        self.horizontalLayout_46.addWidget(self.label_42)

        self.system_log_speed_le = QLineEdit(self.frame_88)
        self.system_log_speed_le.setObjectName(u"system_log_speed_le")
        self.system_log_speed_le.setMaximumSize(QSize(40, 16777215))

        self.horizontalLayout_46.addWidget(self.system_log_speed_le)

        self.label_41 = QLabel(self.frame_88)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setLineWidth(0)

        self.horizontalLayout_46.addWidget(self.label_41)


        self.verticalLayout_28.addWidget(self.frame_88)


        self.verticalLayout_8.addWidget(self.frame_40)

        self.line_4 = QFrame(self.frame_81)
        self.line_4.setObjectName(u"line_4")
        sizePolicy.setHeightForWidth(self.line_4.sizePolicy().hasHeightForWidth())
        self.line_4.setSizePolicy(sizePolicy)
        self.line_4.setMaximumSize(QSize(16777215, 5))
        self.line_4.setFrameShadow(QFrame.Plain)
        self.line_4.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_4)

        self.frame_34 = QFrame(self.frame_81)
        self.frame_34.setObjectName(u"frame_34")
        sizePolicy8.setHeightForWidth(self.frame_34.sizePolicy().hasHeightForWidth())
        self.frame_34.setSizePolicy(sizePolicy8)
        self.frame_34.setMaximumSize(QSize(16777215, 130))
        self.frame_34.setFrameShape(QFrame.NoFrame)
        self.frame_34.setFrameShadow(QFrame.Plain)
        self.frame_34.setLineWidth(0)
        self.verticalLayout_22 = QVBoxLayout(self.frame_34)
        self.verticalLayout_22.setSpacing(6)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.verticalLayout_22.setContentsMargins(0, 0, 0, 0)
        self.frame_90 = QFrame(self.frame_34)
        self.frame_90.setObjectName(u"frame_90")
        sizePolicy3.setHeightForWidth(self.frame_90.sizePolicy().hasHeightForWidth())
        self.frame_90.setSizePolicy(sizePolicy3)
        self.frame_90.setMaximumSize(QSize(16777215, 35))
        self.frame_90.setFrameShape(QFrame.NoFrame)
        self.frame_90.setFrameShadow(QFrame.Sunken)
        self.frame_90.setLineWidth(0)
        self.horizontalLayout_50 = QHBoxLayout(self.frame_90)
        self.horizontalLayout_50.setSpacing(10)
        self.horizontalLayout_50.setObjectName(u"horizontalLayout_50")
        self.horizontalLayout_50.setContentsMargins(0, 0, 0, 0)
        self.add_uv_btn = QPushButton(self.frame_90)
        self.add_uv_btn.setObjectName(u"add_uv_btn")
        sizePolicy9.setHeightForWidth(self.add_uv_btn.sizePolicy().hasHeightForWidth())
        self.add_uv_btn.setSizePolicy(sizePolicy9)
        self.add_uv_btn.setMinimumSize(QSize(77, 30))
        self.add_uv_btn.setMaximumSize(QSize(75, 16777215))
        self.add_uv_btn.setToolTipDuration(2000)

        self.horizontalLayout_50.addWidget(self.add_uv_btn)

        self.uv_action_cb = QComboBox(self.frame_90)
        self.uv_action_cb.setObjectName(u"uv_action_cb")

        self.horizontalLayout_50.addWidget(self.uv_action_cb)

        self.uv_cb = QComboBox(self.frame_90)
        self.uv_cb.setObjectName(u"uv_cb")

        self.horizontalLayout_50.addWidget(self.uv_cb)


        self.verticalLayout_22.addWidget(self.frame_90)

        self.frame_37 = QFrame(self.frame_34)
        self.frame_37.setObjectName(u"frame_37")
        sizePolicy3.setHeightForWidth(self.frame_37.sizePolicy().hasHeightForWidth())
        self.frame_37.setSizePolicy(sizePolicy3)
        self.frame_37.setMaximumSize(QSize(16777215, 35))
        self.frame_37.setFrameShape(QFrame.NoFrame)
        self.frame_37.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_56 = QHBoxLayout(self.frame_37)
        self.horizontalLayout_56.setObjectName(u"horizontalLayout_56")
        self.horizontalLayout_56.setContentsMargins(0, 0, 0, 0)
        self.add_uv_log_btn = QPushButton(self.frame_37)
        self.add_uv_log_btn.setObjectName(u"add_uv_log_btn")
        sizePolicy9.setHeightForWidth(self.add_uv_log_btn.sizePolicy().hasHeightForWidth())
        self.add_uv_log_btn.setSizePolicy(sizePolicy9)
        self.add_uv_log_btn.setMinimumSize(QSize(77, 30))
        self.add_uv_log_btn.setMaximumSize(QSize(75, 16777215))
        self.add_uv_log_btn.setToolTipDuration(2000)

        self.horizontalLayout_56.addWidget(self.add_uv_log_btn)

        self.label_40 = QLabel(self.frame_37)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setLineWidth(0)

        self.horizontalLayout_56.addWidget(self.label_40)

        self.uv_cb_3 = QComboBox(self.frame_37)
        self.uv_cb_3.setObjectName(u"uv_cb_3")

        self.horizontalLayout_56.addWidget(self.uv_cb_3)

        self.uv_log_cb = QComboBox(self.frame_37)
        self.uv_log_cb.setObjectName(u"uv_log_cb")
        sizePolicy12 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy12.setHorizontalStretch(0)
        sizePolicy12.setVerticalStretch(0)
        sizePolicy12.setHeightForWidth(self.uv_log_cb.sizePolicy().hasHeightForWidth())
        self.uv_log_cb.setSizePolicy(sizePolicy12)

        self.horizontalLayout_56.addWidget(self.uv_log_cb)


        self.verticalLayout_22.addWidget(self.frame_37)

        self.frame_91 = QFrame(self.frame_34)
        self.frame_91.setObjectName(u"frame_91")
        sizePolicy3.setHeightForWidth(self.frame_91.sizePolicy().hasHeightForWidth())
        self.frame_91.setSizePolicy(sizePolicy3)
        self.frame_91.setMaximumSize(QSize(16777215, 35))
        self.frame_91.setFrameShape(QFrame.NoFrame)
        self.frame_91.setFrameShadow(QFrame.Sunken)
        self.frame_91.setLineWidth(0)
        self.horizontalLayout_52 = QHBoxLayout(self.frame_91)
        self.horizontalLayout_52.setSpacing(10)
        self.horizontalLayout_52.setObjectName(u"horizontalLayout_52")
        self.horizontalLayout_52.setContentsMargins(0, 0, 0, 0)
        self.add_balance_uv_btn = QPushButton(self.frame_91)
        self.add_balance_uv_btn.setObjectName(u"add_balance_uv_btn")
        sizePolicy9.setHeightForWidth(self.add_balance_uv_btn.sizePolicy().hasHeightForWidth())
        self.add_balance_uv_btn.setSizePolicy(sizePolicy9)
        self.add_balance_uv_btn.setMinimumSize(QSize(77, 30))
        self.add_balance_uv_btn.setMaximumSize(QSize(75, 16777215))
        self.add_balance_uv_btn.setToolTipDuration(2000)

        self.horizontalLayout_52.addWidget(self.add_balance_uv_btn)

        self.label_32 = QLabel(self.frame_91)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setLineWidth(0)

        self.horizontalLayout_52.addWidget(self.label_32)

        self.uv_cb_2 = QComboBox(self.frame_91)
        self.uv_cb_2.setObjectName(u"uv_cb_2")

        self.horizontalLayout_52.addWidget(self.uv_cb_2)


        self.verticalLayout_22.addWidget(self.frame_91)


        self.verticalLayout_8.addWidget(self.frame_34)

        self.line_26 = QFrame(self.frame_81)
        self.line_26.setObjectName(u"line_26")
        self.line_26.setFrameShadow(QFrame.Plain)
        self.line_26.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_26)

        self.frame_43 = QFrame(self.frame_81)
        self.frame_43.setObjectName(u"frame_43")
        self.frame_43.setFrameShape(QFrame.StyledPanel)
        self.frame_43.setFrameShadow(QFrame.Sunken)
        self.verticalLayout_30 = QVBoxLayout(self.frame_43)
        self.verticalLayout_30.setObjectName(u"verticalLayout_30")
        self.verticalLayout_30.setContentsMargins(0, 0, 0, 0)
        self.frame_48 = QFrame(self.frame_43)
        self.frame_48.setObjectName(u"frame_48")
        self.frame_48.setFrameShape(QFrame.StyledPanel)
        self.frame_48.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_67 = QHBoxLayout(self.frame_48)
        self.horizontalLayout_67.setSpacing(10)
        self.horizontalLayout_67.setObjectName(u"horizontalLayout_67")
        self.horizontalLayout_67.setContentsMargins(0, 0, 0, 0)
        self.add_suv_btn = QPushButton(self.frame_48)
        self.add_suv_btn.setObjectName(u"add_suv_btn")
        sizePolicy9.setHeightForWidth(self.add_suv_btn.sizePolicy().hasHeightForWidth())
        self.add_suv_btn.setSizePolicy(sizePolicy9)
        self.add_suv_btn.setMinimumSize(QSize(77, 30))
        self.add_suv_btn.setMaximumSize(QSize(75, 16777215))
        self.add_suv_btn.setToolTipDuration(2000)

        self.horizontalLayout_67.addWidget(self.add_suv_btn)

        self.suv_action_cb = QComboBox(self.frame_48)
        self.suv_action_cb.setObjectName(u"suv_action_cb")

        self.horizontalLayout_67.addWidget(self.suv_action_cb)

        self.suv_cb = QComboBox(self.frame_48)
        self.suv_cb.setObjectName(u"suv_cb")

        self.horizontalLayout_67.addWidget(self.suv_cb)


        self.verticalLayout_30.addWidget(self.frame_48)

        self.frame_47 = QFrame(self.frame_43)
        self.frame_47.setObjectName(u"frame_47")
        self.frame_47.setFrameShape(QFrame.StyledPanel)
        self.frame_47.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_68 = QHBoxLayout(self.frame_47)
        self.horizontalLayout_68.setSpacing(5)
        self.horizontalLayout_68.setObjectName(u"horizontalLayout_68")
        self.horizontalLayout_68.setContentsMargins(0, 0, 0, 0)
        self.add_suv_log_btn = QPushButton(self.frame_47)
        self.add_suv_log_btn.setObjectName(u"add_suv_log_btn")
        sizePolicy9.setHeightForWidth(self.add_suv_log_btn.sizePolicy().hasHeightForWidth())
        self.add_suv_log_btn.setSizePolicy(sizePolicy9)
        self.add_suv_log_btn.setMinimumSize(QSize(77, 30))
        self.add_suv_log_btn.setMaximumSize(QSize(75, 16777215))
        self.add_suv_log_btn.setToolTipDuration(2000)

        self.horizontalLayout_68.addWidget(self.add_suv_log_btn)

        self.label_49 = QLabel(self.frame_47)
        self.label_49.setObjectName(u"label_49")
        sizePolicy2.setHeightForWidth(self.label_49.sizePolicy().hasHeightForWidth())
        self.label_49.setSizePolicy(sizePolicy2)
        self.label_49.setMinimumSize(QSize(130, 0))
        self.label_49.setLineWidth(0)

        self.horizontalLayout_68.addWidget(self.label_49)

        self.suv_cb_3 = QComboBox(self.frame_47)
        self.suv_cb_3.setObjectName(u"suv_cb_3")
        sizePolicy9.setHeightForWidth(self.suv_cb_3.sizePolicy().hasHeightForWidth())
        self.suv_cb_3.setSizePolicy(sizePolicy9)
        self.suv_cb_3.setMaximumSize(QSize(100, 16777215))

        self.horizontalLayout_68.addWidget(self.suv_cb_3)

        self.suv_log_cb = QComboBox(self.frame_47)
        self.suv_log_cb.setObjectName(u"suv_log_cb")
        sizePolicy9.setHeightForWidth(self.suv_log_cb.sizePolicy().hasHeightForWidth())
        self.suv_log_cb.setSizePolicy(sizePolicy9)
        self.suv_log_cb.setMaximumSize(QSize(70, 16777215))

        self.horizontalLayout_68.addWidget(self.suv_log_cb)


        self.verticalLayout_30.addWidget(self.frame_47)

        self.frame_46 = QFrame(self.frame_43)
        self.frame_46.setObjectName(u"frame_46")
        self.frame_46.setFrameShape(QFrame.StyledPanel)
        self.frame_46.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_69 = QHBoxLayout(self.frame_46)
        self.horizontalLayout_69.setSpacing(10)
        self.horizontalLayout_69.setObjectName(u"horizontalLayout_69")
        self.horizontalLayout_69.setContentsMargins(0, 0, 0, 0)
        self.add_balance_suv_btn = QPushButton(self.frame_46)
        self.add_balance_suv_btn.setObjectName(u"add_balance_suv_btn")
        sizePolicy9.setHeightForWidth(self.add_balance_suv_btn.sizePolicy().hasHeightForWidth())
        self.add_balance_suv_btn.setSizePolicy(sizePolicy9)
        self.add_balance_suv_btn.setMinimumSize(QSize(77, 30))
        self.add_balance_suv_btn.setMaximumSize(QSize(75, 16777215))
        self.add_balance_suv_btn.setToolTipDuration(2000)

        self.horizontalLayout_69.addWidget(self.add_balance_suv_btn)

        self.label_50 = QLabel(self.frame_46)
        self.label_50.setObjectName(u"label_50")
        self.label_50.setLineWidth(0)

        self.horizontalLayout_69.addWidget(self.label_50)

        self.suv_cb_2 = QComboBox(self.frame_46)
        self.suv_cb_2.setObjectName(u"suv_cb_2")

        self.horizontalLayout_69.addWidget(self.suv_cb_2)


        self.verticalLayout_30.addWidget(self.frame_46)


        self.verticalLayout_8.addWidget(self.frame_43)

        self.line_20 = QFrame(self.frame_81)
        self.line_20.setObjectName(u"line_20")
        sizePolicy.setHeightForWidth(self.line_20.sizePolicy().hasHeightForWidth())
        self.line_20.setSizePolicy(sizePolicy)
        self.line_20.setMaximumSize(QSize(16777215, 5))
        self.line_20.setFrameShadow(QFrame.Plain)
        self.line_20.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_20)

        self.frame_38 = QFrame(self.frame_81)
        self.frame_38.setObjectName(u"frame_38")
        sizePolicy8.setHeightForWidth(self.frame_38.sizePolicy().hasHeightForWidth())
        self.frame_38.setSizePolicy(sizePolicy8)
        self.frame_38.setMaximumSize(QSize(16777215, 30))
        self.frame_38.setFrameShape(QFrame.NoFrame)
        self.frame_38.setFrameShadow(QFrame.Plain)
        self.frame_38.setLineWidth(0)
        self.horizontalLayout_55 = QHBoxLayout(self.frame_38)
        self.horizontalLayout_55.setObjectName(u"horizontalLayout_55")
        self.horizontalLayout_55.setContentsMargins(0, 0, 0, 0)
        self.add_cfp_btn = QPushButton(self.frame_38)
        self.add_cfp_btn.setObjectName(u"add_cfp_btn")
        sizePolicy9.setHeightForWidth(self.add_cfp_btn.sizePolicy().hasHeightForWidth())
        self.add_cfp_btn.setSizePolicy(sizePolicy9)
        self.add_cfp_btn.setMinimumSize(QSize(77, 30))
        self.add_cfp_btn.setMaximumSize(QSize(75, 16777215))
        self.add_cfp_btn.setToolTipDuration(2000)

        self.horizontalLayout_55.addWidget(self.add_cfp_btn)

        self.label_36 = QLabel(self.frame_38)
        self.label_36.setObjectName(u"label_36")
        sizePolicy.setHeightForWidth(self.label_36.sizePolicy().hasHeightForWidth())
        self.label_36.setSizePolicy(sizePolicy)
        self.label_36.setMaximumSize(QSize(60, 16777215))
        self.label_36.setLineWidth(0)

        self.horizontalLayout_55.addWidget(self.label_36)

        self.cfp_cb = QComboBox(self.frame_38)
        self.cfp_cb.setObjectName(u"cfp_cb")
        self.cfp_cb.setMaximumSize(QSize(75, 16777215))

        self.horizontalLayout_55.addWidget(self.cfp_cb)

        self.label_37 = QLabel(self.frame_38)
        self.label_37.setObjectName(u"label_37")
        sizePolicy11.setHeightForWidth(self.label_37.sizePolicy().hasHeightForWidth())
        self.label_37.setSizePolicy(sizePolicy11)
        self.label_37.setMaximumSize(QSize(15, 16777215))
        self.label_37.setLineWidth(0)

        self.horizontalLayout_55.addWidget(self.label_37)

        self.cfp_flow_rate_le = QLineEdit(self.frame_38)
        self.cfp_flow_rate_le.setObjectName(u"cfp_flow_rate_le")
        sizePolicy10.setHeightForWidth(self.cfp_flow_rate_le.sizePolicy().hasHeightForWidth())
        self.cfp_flow_rate_le.setSizePolicy(sizePolicy10)
        self.cfp_flow_rate_le.setMinimumSize(QSize(30, 0))
        self.cfp_flow_rate_le.setMaximumSize(QSize(75, 16777215))

        self.horizontalLayout_55.addWidget(self.cfp_flow_rate_le)

        self.label_38 = QLabel(self.frame_38)
        self.label_38.setObjectName(u"label_38")
        sizePolicy.setHeightForWidth(self.label_38.sizePolicy().hasHeightForWidth())
        self.label_38.setSizePolicy(sizePolicy)
        self.label_38.setMaximumSize(QSize(45, 16777215))
        self.label_38.setLineWidth(0)

        self.horizontalLayout_55.addWidget(self.label_38)


        self.verticalLayout_8.addWidget(self.frame_38)

        self.line_22 = QFrame(self.frame_81)
        self.line_22.setObjectName(u"line_22")
        sizePolicy.setHeightForWidth(self.line_22.sizePolicy().hasHeightForWidth())
        self.line_22.setSizePolicy(sizePolicy)
        self.line_22.setMaximumSize(QSize(16777215, 5))
        self.line_22.setFrameShadow(QFrame.Plain)
        self.line_22.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_22)

        self.frame_42 = QFrame(self.frame_81)
        self.frame_42.setObjectName(u"frame_42")
        sizePolicy3.setHeightForWidth(self.frame_42.sizePolicy().hasHeightForWidth())
        self.frame_42.setSizePolicy(sizePolicy3)
        self.frame_42.setMaximumSize(QSize(16777215, 35))
        self.frame_42.setFrameShape(QFrame.NoFrame)
        self.frame_42.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_60 = QHBoxLayout(self.frame_42)
        self.horizontalLayout_60.setObjectName(u"horizontalLayout_60")
        self.horizontalLayout_60.setContentsMargins(0, 0, 0, 0)
        self.add_trigger_btn = QPushButton(self.frame_42)
        self.add_trigger_btn.setObjectName(u"add_trigger_btn")
        sizePolicy8.setHeightForWidth(self.add_trigger_btn.sizePolicy().hasHeightForWidth())
        self.add_trigger_btn.setSizePolicy(sizePolicy8)
        self.add_trigger_btn.setMinimumSize(QSize(77, 30))
        self.add_trigger_btn.setMaximumSize(QSize(75, 16777215))
        self.add_trigger_btn.setToolTipDuration(2000)

        self.horizontalLayout_60.addWidget(self.add_trigger_btn)

        self.label_44 = QLabel(self.frame_42)
        self.label_44.setObjectName(u"label_44")
        sizePolicy3.setHeightForWidth(self.label_44.sizePolicy().hasHeightForWidth())
        self.label_44.setSizePolicy(sizePolicy3)

        self.horizontalLayout_60.addWidget(self.label_44)

        self.trigger_cb = QComboBox(self.frame_42)
        self.trigger_cb.setObjectName(u"trigger_cb")
        sizePolicy3.setHeightForWidth(self.trigger_cb.sizePolicy().hasHeightForWidth())
        self.trigger_cb.setSizePolicy(sizePolicy3)

        self.horizontalLayout_60.addWidget(self.trigger_cb)

        self.trigger_action_cb = QComboBox(self.frame_42)
        self.trigger_action_cb.setObjectName(u"trigger_action_cb")
        sizePolicy3.setHeightForWidth(self.trigger_action_cb.sizePolicy().hasHeightForWidth())
        self.trigger_action_cb.setSizePolicy(sizePolicy3)

        self.horizontalLayout_60.addWidget(self.trigger_action_cb)


        self.verticalLayout_8.addWidget(self.frame_42)

        self.line_25 = QFrame(self.frame_81)
        self.line_25.setObjectName(u"line_25")
        sizePolicy.setHeightForWidth(self.line_25.sizePolicy().hasHeightForWidth())
        self.line_25.setSizePolicy(sizePolicy)
        self.line_25.setMaximumSize(QSize(16777215, 5))
        self.line_25.setFrameShadow(QFrame.Plain)
        self.line_25.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_8.addWidget(self.line_25)

        self.frame_41 = QFrame(self.frame_81)
        self.frame_41.setObjectName(u"frame_41")
        sizePolicy3.setHeightForWidth(self.frame_41.sizePolicy().hasHeightForWidth())
        self.frame_41.setSizePolicy(sizePolicy3)
        self.frame_41.setMaximumSize(QSize(16777215, 35))
        self.frame_41.setFrameShape(QFrame.NoFrame)
        self.frame_41.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_57 = QHBoxLayout(self.frame_41)
        self.horizontalLayout_57.setSpacing(5)
        self.horizontalLayout_57.setObjectName(u"horizontalLayout_57")
        self.horizontalLayout_57.setContentsMargins(0, 0, 0, 0)
        self.add_svm_btn = QPushButton(self.frame_41)
        self.add_svm_btn.setObjectName(u"add_svm_btn")
        sizePolicy9.setHeightForWidth(self.add_svm_btn.sizePolicy().hasHeightForWidth())
        self.add_svm_btn.setSizePolicy(sizePolicy9)
        self.add_svm_btn.setMinimumSize(QSize(77, 30))
        self.add_svm_btn.setMaximumSize(QSize(75, 16777215))
        self.add_svm_btn.setToolTipDuration(2000)

        self.horizontalLayout_57.addWidget(self.add_svm_btn)

        self.label_46 = QLabel(self.frame_41)
        self.label_46.setObjectName(u"label_46")
        sizePolicy.setHeightForWidth(self.label_46.sizePolicy().hasHeightForWidth())
        self.label_46.setSizePolicy(sizePolicy)
        self.label_46.setMaximumSize(QSize(30, 16777215))
        self.label_46.setLineWidth(0)

        self.horizontalLayout_57.addWidget(self.label_46)

        self.svm_list_cb = QComboBox(self.frame_41)
        self.svm_list_cb.setObjectName(u"svm_list_cb")
        self.svm_list_cb.setMaximumSize(QSize(75, 16777215))

        self.horizontalLayout_57.addWidget(self.svm_list_cb)

        self.svm_action_cb = QComboBox(self.frame_41)
        self.svm_action_cb.setObjectName(u"svm_action_cb")
        self.svm_action_cb.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_57.addWidget(self.svm_action_cb)

        self.label_47 = QLabel(self.frame_41)
        self.label_47.setObjectName(u"label_47")
        sizePolicy.setHeightForWidth(self.label_47.sizePolicy().hasHeightForWidth())
        self.label_47.setSizePolicy(sizePolicy)
        self.label_47.setMaximumSize(QSize(45, 16777215))
        self.label_47.setLineWidth(0)

        self.horizontalLayout_57.addWidget(self.label_47)

        self.svm_channel_cb = QComboBox(self.frame_41)
        self.svm_channel_cb.setObjectName(u"svm_channel_cb")
        self.svm_channel_cb.setMaximumSize(QSize(40, 16777215))

        self.horizontalLayout_57.addWidget(self.svm_channel_cb)


        self.verticalLayout_8.addWidget(self.frame_41)


        self.verticalLayout_16.addWidget(self.frame_81)

        self.line_5 = QFrame(self.frame_80)
        self.line_5.setObjectName(u"line_5")
        sizePolicy.setHeightForWidth(self.line_5.sizePolicy().hasHeightForWidth())
        self.line_5.setSizePolicy(sizePolicy)
        self.line_5.setMaximumSize(QSize(16777215, 5))
        self.line_5.setFrameShadow(QFrame.Plain)
        self.line_5.setLineWidth(2)
        self.line_5.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_16.addWidget(self.line_5)

        self.frame_94 = QFrame(self.frame_80)
        self.frame_94.setObjectName(u"frame_94")
        sizePolicy6.setHeightForWidth(self.frame_94.sizePolicy().hasHeightForWidth())
        self.frame_94.setSizePolicy(sizePolicy6)
        self.frame_94.setFrameShape(QFrame.NoFrame)
        self.frame_94.setFrameShadow(QFrame.Raised)
        self.frame_94.setLineWidth(0)
        self.verticalLayout_29 = QVBoxLayout(self.frame_94)
        self.verticalLayout_29.setObjectName(u"verticalLayout_29")
        self.verticalLayout_29.setContentsMargins(0, 0, 0, 0)
        self.label_85 = QLabel(self.frame_94)
        self.label_85.setObjectName(u"label_85")
        sizePolicy8.setHeightForWidth(self.label_85.sizePolicy().hasHeightForWidth())
        self.label_85.setSizePolicy(sizePolicy8)
        self.label_85.setMaximumSize(QSize(16777215, 20))
        self.label_85.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";")

        self.verticalLayout_29.addWidget(self.label_85)

        self.avail_method_lw = QListWidget(self.frame_94)
        self.avail_method_lw.setObjectName(u"avail_method_lw")
        sizePolicy1.setHeightForWidth(self.avail_method_lw.sizePolicy().hasHeightForWidth())
        self.avail_method_lw.setSizePolicy(sizePolicy1)
        self.avail_method_lw.setMinimumSize(QSize(0, 100))
        self.avail_method_lw.setSizeIncrement(QSize(0, 0))
        self.avail_method_lw.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")
        self.avail_method_lw.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.avail_method_lw.setProperty(u"showDropIndicator", False)
        self.avail_method_lw.setDragEnabled(False)
        self.avail_method_lw.setDragDropOverwriteMode(False)
        self.avail_method_lw.setDragDropMode(QAbstractItemView.NoDragDrop)
        self.avail_method_lw.setDefaultDropAction(Qt.IgnoreAction)
        self.avail_method_lw.setMovement(QListView.Static)
        self.avail_method_lw.setResizeMode(QListView.Fixed)
        self.avail_method_lw.setSortingEnabled(True)

        self.verticalLayout_29.addWidget(self.avail_method_lw)

        self.frame_44 = QFrame(self.frame_94)
        self.frame_44.setObjectName(u"frame_44")
        sizePolicy3.setHeightForWidth(self.frame_44.sizePolicy().hasHeightForWidth())
        self.frame_44.setSizePolicy(sizePolicy3)
        self.frame_44.setMinimumSize(QSize(0, 50))
        self.frame_44.setMaximumSize(QSize(16777215, 50))
        self.frame_44.setFrameShape(QFrame.StyledPanel)
        self.frame_44.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_64 = QHBoxLayout(self.frame_44)
        self.horizontalLayout_64.setObjectName(u"horizontalLayout_64")
        self.horizontalLayout_64.setContentsMargins(-1, 0, -1, 0)
        self.delete_method_btn = QPushButton(self.frame_44)
        self.delete_method_btn.setObjectName(u"delete_method_btn")
        sizePolicy1.setHeightForWidth(self.delete_method_btn.sizePolicy().hasHeightForWidth())
        self.delete_method_btn.setSizePolicy(sizePolicy1)
        self.delete_method_btn.setMinimumSize(QSize(77, 40))
        self.delete_method_btn.setMaximumSize(QSize(150000, 40))

        self.horizontalLayout_64.addWidget(self.delete_method_btn)

        self.archive_btn = QPushButton(self.frame_44)
        self.archive_btn.setObjectName(u"archive_btn")
        sizePolicy1.setHeightForWidth(self.archive_btn.sizePolicy().hasHeightForWidth())
        self.archive_btn.setSizePolicy(sizePolicy1)
        self.archive_btn.setMinimumSize(QSize(77, 40))
        self.archive_btn.setMaximumSize(QSize(16777215, 40))

        self.horizontalLayout_64.addWidget(self.archive_btn)

        self.import_btn = QPushButton(self.frame_44)
        self.import_btn.setObjectName(u"import_btn")
        sizePolicy1.setHeightForWidth(self.import_btn.sizePolicy().hasHeightForWidth())
        self.import_btn.setSizePolicy(sizePolicy1)
        self.import_btn.setMinimumSize(QSize(77, 40))
        self.import_btn.setMaximumSize(QSize(16777215, 40))

        self.horizontalLayout_64.addWidget(self.import_btn)


        self.verticalLayout_29.addWidget(self.frame_44)


        self.verticalLayout_16.addWidget(self.frame_94)


        self.horizontalLayout_40.addWidget(self.frame_80)

        self.line_15 = QFrame(self.frame_71)
        self.line_15.setObjectName(u"line_15")
        self.line_15.setFrameShadow(QFrame.Plain)
        self.line_15.setFrameShape(QFrame.Shape.VLine)

        self.horizontalLayout_40.addWidget(self.line_15)

        self.frame_39 = QFrame(self.frame_71)
        self.frame_39.setObjectName(u"frame_39")
        self.frame_39.setFrameShape(QFrame.StyledPanel)
        self.frame_39.setFrameShadow(QFrame.Raised)
        self.verticalLayout_27 = QVBoxLayout(self.frame_39)
        self.verticalLayout_27.setObjectName(u"verticalLayout_27")
        self.verticalLayout_27.setContentsMargins(0, 0, 0, 0)
        self.add_to_method_lw = QListWidget(self.frame_39)
        self.add_to_method_lw.setObjectName(u"add_to_method_lw")
        self.add_to_method_lw.setMaximumSize(QSize(16777215, 150))
        self.add_to_method_lw.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")
        self.add_to_method_lw.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.add_to_method_lw.setProperty(u"showDropIndicator", False)
        self.add_to_method_lw.setDefaultDropAction(Qt.IgnoreAction)

        self.verticalLayout_27.addWidget(self.add_to_method_lw)

        self.frame_33 = QFrame(self.frame_39)
        self.frame_33.setObjectName(u"frame_33")
        sizePolicy1.setHeightForWidth(self.frame_33.sizePolicy().hasHeightForWidth())
        self.frame_33.setSizePolicy(sizePolicy1)
        self.frame_33.setMaximumSize(QSize(16777215, 35))
        self.frame_33.setFrameShape(QFrame.NoFrame)
        self.frame_33.setFrameShadow(QFrame.Raised)
        self.frame_33.setLineWidth(0)
        self.horizontalLayout = QHBoxLayout(self.frame_33)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, 0, -1, 0)
        self.add_high_method_btn = QPushButton(self.frame_33)
        self.add_high_method_btn.setObjectName(u"add_high_method_btn")
        self.add_high_method_btn.setMinimumSize(QSize(77, 30))
        self.add_high_method_btn.setMaximumSize(QSize(350, 30))
        self.add_high_method_btn.setToolTipDuration(2000)

        self.horizontalLayout.addWidget(self.add_high_method_btn)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout_27.addWidget(self.frame_33)

        self.line_16 = QFrame(self.frame_39)
        self.line_16.setObjectName(u"line_16")
        self.line_16.setFrameShape(QFrame.Shape.HLine)
        self.line_16.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_27.addWidget(self.line_16)

        self.frame_76 = QFrame(self.frame_39)
        self.frame_76.setObjectName(u"frame_76")
        sizePolicy1.setHeightForWidth(self.frame_76.sizePolicy().hasHeightForWidth())
        self.frame_76.setSizePolicy(sizePolicy1)
        self.frame_76.setMinimumSize(QSize(0, 450))
        self.frame_76.setFrameShape(QFrame.NoFrame)
        self.frame_76.setFrameShadow(QFrame.Plain)
        self.frame_76.setLineWidth(0)
        self.verticalLayout_47 = QVBoxLayout(self.frame_76)
        self.verticalLayout_47.setSpacing(10)
        self.verticalLayout_47.setObjectName(u"verticalLayout_47")
        self.verticalLayout_47.setContentsMargins(0, 3, 0, 3)
        self.label_39 = QLabel(self.frame_76)
        self.label_39.setObjectName(u"label_39")
        self.label_39.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";")

        self.verticalLayout_47.addWidget(self.label_39)

        self.frame_77 = QFrame(self.frame_76)
        self.frame_77.setObjectName(u"frame_77")
        self.frame_77.setFrameShape(QFrame.NoFrame)
        self.frame_77.setFrameShadow(QFrame.Sunken)
        self.frame_77.setLineWidth(0)
        self.horizontalLayout_38 = QHBoxLayout(self.frame_77)
        self.horizontalLayout_38.setSpacing(5)
        self.horizontalLayout_38.setObjectName(u"horizontalLayout_38")
        self.horizontalLayout_38.setContentsMargins(0, 5, 5, 5)
        self.clear_method_btn = QPushButton(self.frame_77)
        self.clear_method_btn.setObjectName(u"clear_method_btn")
        self.clear_method_btn.setMinimumSize(QSize(77, 50))
        self.clear_method_btn.setToolTipDuration(2000)

        self.horizontalLayout_38.addWidget(self.clear_method_btn)

        self.save_current_method_btn = QPushButton(self.frame_77)
        self.save_current_method_btn.setObjectName(u"save_current_method_btn")
        self.save_current_method_btn.setMinimumSize(QSize(77, 30))
        self.save_current_method_btn.setMaximumSize(QSize(10000, 50))
        self.save_current_method_btn.setToolTipDuration(2000)

        self.horizontalLayout_38.addWidget(self.save_current_method_btn)

        self.save_method_btn = QPushButton(self.frame_77)
        self.save_method_btn.setObjectName(u"save_method_btn")
        self.save_method_btn.setMinimumSize(QSize(77, 50))
        self.save_method_btn.setToolTipDuration(2000)

        self.horizontalLayout_38.addWidget(self.save_method_btn)

        self.del_step_btn = QPushButton(self.frame_77)
        self.del_step_btn.setObjectName(u"del_step_btn")
        self.del_step_btn.setMinimumSize(QSize(77, 50))
        self.del_step_btn.setToolTipDuration(2000)

        self.horizontalLayout_38.addWidget(self.del_step_btn)


        self.verticalLayout_47.addWidget(self.frame_77)

        self.method_step_Lw = QListWidget(self.frame_76)
        self.method_step_Lw.setObjectName(u"method_step_Lw")
        self.method_step_Lw.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")
        self.method_step_Lw.setFrameShape(QFrame.NoFrame)
        self.method_step_Lw.setDragEnabled(True)
        self.method_step_Lw.setDragDropMode(QAbstractItemView.InternalMove)
        self.method_step_Lw.setDefaultDropAction(Qt.MoveAction)
        self.method_step_Lw.setSelectionMode(QAbstractItemView.ExtendedSelection)

        self.verticalLayout_47.addWidget(self.method_step_Lw)

        self.frame_29 = QFrame(self.frame_76)
        self.frame_29.setObjectName(u"frame_29")
        self.frame_29.setFrameShape(QFrame.NoFrame)
        self.frame_29.setFrameShadow(QFrame.Raised)
        self.frame_29.setLineWidth(0)
        self.horizontalLayout_48 = QHBoxLayout(self.frame_29)
        self.horizontalLayout_48.setObjectName(u"horizontalLayout_48")
        self.horizontalLayout_48.setContentsMargins(0, 0, 0, 0)
        self.run_btn = QPushButton(self.frame_29)
        self.run_btn.setObjectName(u"run_btn")
        sizePolicy9.setHeightForWidth(self.run_btn.sizePolicy().hasHeightForWidth())
        self.run_btn.setSizePolicy(sizePolicy9)
        self.run_btn.setMinimumSize(QSize(77, 50))

        self.horizontalLayout_48.addWidget(self.run_btn)

        self.stop_btn = QPushButton(self.frame_29)
        self.stop_btn.setObjectName(u"stop_btn")
        sizePolicy9.setHeightForWidth(self.stop_btn.sizePolicy().hasHeightForWidth())
        self.stop_btn.setSizePolicy(sizePolicy9)
        self.stop_btn.setMinimumSize(QSize(77, 50))

        self.horizontalLayout_48.addWidget(self.stop_btn)


        self.verticalLayout_47.addWidget(self.frame_29)


        self.verticalLayout_27.addWidget(self.frame_76)


        self.horizontalLayout_40.addWidget(self.frame_39)


        self.horizontalLayout_36.addWidget(self.frame_71)

        self.tabWidget.addTab(self.Method_dev_tab, "")
        self.run_seq_tab = QWidget()
        self.run_seq_tab.setObjectName(u"run_seq_tab")
        self.verticalLayout_14 = QVBoxLayout(self.run_seq_tab)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(0, 0, 0, 0)
        self.frame_10 = QFrame(self.run_seq_tab)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setFrameShape(QFrame.NoFrame)
        self.frame_10.setFrameShadow(QFrame.Raised)
        self.frame_10.setLineWidth(0)
        self.horizontalLayout_11 = QHBoxLayout(self.frame_10)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.frame_75 = QFrame(self.frame_10)
        self.frame_75.setObjectName(u"frame_75")
        self.frame_75.setMinimumSize(QSize(200, 0))
        self.frame_75.setMaximumSize(QSize(250, 25000))
        self.frame_75.setFrameShape(QFrame.NoFrame)
        self.frame_75.setFrameShadow(QFrame.Raised)
        self.frame_75.setLineWidth(0)
        self.verticalLayout_52 = QVBoxLayout(self.frame_75)
        self.verticalLayout_52.setSpacing(6)
        self.verticalLayout_52.setObjectName(u"verticalLayout_52")
        self.verticalLayout_52.setContentsMargins(0, 0, 0, 0)
        self.frame_74 = QFrame(self.frame_75)
        self.frame_74.setObjectName(u"frame_74")
        sizePolicy6.setHeightForWidth(self.frame_74.sizePolicy().hasHeightForWidth())
        self.frame_74.setSizePolicy(sizePolicy6)
        self.frame_74.setFrameShape(QFrame.NoFrame)
        self.frame_74.setFrameShadow(QFrame.Raised)
        self.frame_74.setLineWidth(0)
        self.verticalLayout_48 = QVBoxLayout(self.frame_74)
        self.verticalLayout_48.setSpacing(10)
        self.verticalLayout_48.setObjectName(u"verticalLayout_48")
        self.verticalLayout_48.setContentsMargins(0, 0, 0, 0)
        self.label_74 = QLabel(self.frame_74)
        self.label_74.setObjectName(u"label_74")
        self.label_74.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";")
        self.label_74.setAlignment(Qt.AlignCenter)

        self.verticalLayout_48.addWidget(self.label_74)

        self.avail_method_lw_4 = QListWidget(self.frame_74)
        self.avail_method_lw_4.setObjectName(u"avail_method_lw_4")
        self.avail_method_lw_4.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")
        self.avail_method_lw_4.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.avail_method_lw_4.setProperty(u"showDropIndicator", False)
        self.avail_method_lw_4.setDragEnabled(False)
        self.avail_method_lw_4.setDragDropOverwriteMode(False)
        self.avail_method_lw_4.setDragDropMode(QAbstractItemView.NoDragDrop)
        self.avail_method_lw_4.setDefaultDropAction(Qt.IgnoreAction)
        self.avail_method_lw_4.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.avail_method_lw_4.setMovement(QListView.Static)
        self.avail_method_lw_4.setSortingEnabled(True)

        self.verticalLayout_48.addWidget(self.avail_method_lw_4)


        self.verticalLayout_52.addWidget(self.frame_74)

        self.frame_79 = QFrame(self.frame_75)
        self.frame_79.setObjectName(u"frame_79")
        sizePolicy6.setHeightForWidth(self.frame_79.sizePolicy().hasHeightForWidth())
        self.frame_79.setSizePolicy(sizePolicy6)
        self.frame_79.setMinimumSize(QSize(0, 50))
        self.frame_79.setMaximumSize(QSize(4000, 5000))
        self.frame_79.setFrameShape(QFrame.NoFrame)
        self.frame_79.setFrameShadow(QFrame.Raised)
        self.frame_79.setLineWidth(0)
        self.verticalLayout_15 = QVBoxLayout(self.frame_79)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.line_6 = QFrame(self.frame_79)
        self.line_6.setObjectName(u"line_6")
        self.line_6.setFrameShadow(QFrame.Plain)
        self.line_6.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_15.addWidget(self.line_6)

        self.s1_lbl = QLabel(self.frame_79)
        self.s1_lbl.setObjectName(u"s1_lbl")
        sizePolicy3.setHeightForWidth(self.s1_lbl.sizePolicy().hasHeightForWidth())
        self.s1_lbl.setSizePolicy(sizePolicy3)
        self.s1_lbl.setMaximumSize(QSize(16777215, 40))
        self.s1_lbl.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";")
        self.s1_lbl.setLineWidth(0)
        self.s1_lbl.setAlignment(Qt.AlignCenter)

        self.verticalLayout_15.addWidget(self.s1_lbl)

        self.frame_105 = QFrame(self.frame_79)
        self.frame_105.setObjectName(u"frame_105")
        self.frame_105.setMaximumSize(QSize(16777215, 40))
        self.frame_105.setFrameShape(QFrame.NoFrame)
        self.frame_105.setFrameShadow(QFrame.Raised)
        self.frame_105.setLineWidth(0)
        self.horizontalLayout_62 = QHBoxLayout(self.frame_105)
        self.horizontalLayout_62.setObjectName(u"horizontalLayout_62")
        self.horizontalLayout_62.setContentsMargins(9, 0, 9, 0)
        self.add_to_sequence_btn = QPushButton(self.frame_105)
        self.add_to_sequence_btn.setObjectName(u"add_to_sequence_btn")
        self.add_to_sequence_btn.setMinimumSize(QSize(77, 30))
        icon = QIcon()
        icon.addFile(u":/icons/down-arrow.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.add_to_sequence_btn.setIcon(icon)

        self.horizontalLayout_62.addWidget(self.add_to_sequence_btn)

        self.del_from_sequence_btn = QPushButton(self.frame_105)
        self.del_from_sequence_btn.setObjectName(u"del_from_sequence_btn")
        self.del_from_sequence_btn.setMinimumSize(QSize(77, 30))
        icon1 = QIcon()
        icon1.addFile(u":/icons/up-arrows.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.del_from_sequence_btn.setIcon(icon1)

        self.horizontalLayout_62.addWidget(self.del_from_sequence_btn)


        self.verticalLayout_15.addWidget(self.frame_105)

        self.sequence_step_lw = QListWidget(self.frame_79)
        self.sequence_step_lw.setObjectName(u"sequence_step_lw")
        sizePolicy1.setHeightForWidth(self.sequence_step_lw.sizePolicy().hasHeightForWidth())
        self.sequence_step_lw.setSizePolicy(sizePolicy1)
        self.sequence_step_lw.setMaximumSize(QSize(16777215, 2000))
        self.sequence_step_lw.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")
        self.sequence_step_lw.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.sequence_step_lw.setDragEnabled(True)
        self.sequence_step_lw.setDragDropOverwriteMode(False)
        self.sequence_step_lw.setDragDropMode(QAbstractItemView.InternalMove)
        self.sequence_step_lw.setMovement(QListView.Free)

        self.verticalLayout_15.addWidget(self.sequence_step_lw)

        self.frame_31 = QFrame(self.frame_79)
        self.frame_31.setObjectName(u"frame_31")
        self.frame_31.setFrameShape(QFrame.NoFrame)
        self.frame_31.setFrameShadow(QFrame.Raised)
        self.frame_31.setLineWidth(0)
        self.horizontalLayout_37 = QHBoxLayout(self.frame_31)
        self.horizontalLayout_37.setObjectName(u"horizontalLayout_37")
        self.horizontalLayout_37.setContentsMargins(9, 0, 9, 0)
        self.save_seq_btn = QPushButton(self.frame_31)
        self.save_seq_btn.setObjectName(u"save_seq_btn")
        self.save_seq_btn.setMinimumSize(QSize(77, 40))

        self.horizontalLayout_37.addWidget(self.save_seq_btn)

        self.save_as_seq_btn = QPushButton(self.frame_31)
        self.save_as_seq_btn.setObjectName(u"save_as_seq_btn")
        self.save_as_seq_btn.setMinimumSize(QSize(77, 40))

        self.horizontalLayout_37.addWidget(self.save_as_seq_btn)

        self.clear_seq_btn = QPushButton(self.frame_31)
        self.clear_seq_btn.setObjectName(u"clear_seq_btn")
        self.clear_seq_btn.setMinimumSize(QSize(77, 40))

        self.horizontalLayout_37.addWidget(self.clear_seq_btn)


        self.verticalLayout_15.addWidget(self.frame_31)


        self.verticalLayout_52.addWidget(self.frame_79)


        self.horizontalLayout_11.addWidget(self.frame_75)

        self.line_17 = QFrame(self.frame_10)
        self.line_17.setObjectName(u"line_17")
        self.line_17.setFrameShadow(QFrame.Plain)
        self.line_17.setFrameShape(QFrame.Shape.VLine)

        self.horizontalLayout_11.addWidget(self.line_17)

        self.frame_16 = QFrame(self.frame_10)
        self.frame_16.setObjectName(u"frame_16")
        self.frame_16.setFrameShape(QFrame.NoFrame)
        self.frame_16.setFrameShadow(QFrame.Raised)
        self.frame_16.setLineWidth(0)
        self.verticalLayout_23 = QVBoxLayout(self.frame_16)
        self.verticalLayout_23.setSpacing(3)
        self.verticalLayout_23.setObjectName(u"verticalLayout_23")
        self.verticalLayout_23.setContentsMargins(0, -1, 0, 0)
        self.frame_17 = QFrame(self.frame_16)
        self.frame_17.setObjectName(u"frame_17")
        self.frame_17.setFrameShape(QFrame.NoFrame)
        self.frame_17.setFrameShadow(QFrame.Raised)
        self.frame_17.setLineWidth(0)
        self.verticalLayout_66 = QVBoxLayout(self.frame_17)
        self.verticalLayout_66.setSpacing(3)
        self.verticalLayout_66.setObjectName(u"verticalLayout_66")
        self.verticalLayout_66.setContentsMargins(-1, 4, -1, -1)
        self.frame_12 = QFrame(self.frame_17)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setMinimumSize(QSize(0, 30))
        self.frame_12.setMaximumSize(QSize(16777215, 7000))
        self.frame_12.setFrameShape(QFrame.NoFrame)
        self.frame_12.setFrameShadow(QFrame.Raised)
        self.frame_12.setLineWidth(0)
        self.horizontalLayout_12 = QHBoxLayout(self.frame_12)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_7 = QLabel(self.frame_12)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_12.addWidget(self.label_7)


        self.verticalLayout_66.addWidget(self.frame_12)

        self.method_step_Lw_2 = QListWidget(self.frame_17)
        self.method_step_Lw_2.setObjectName(u"method_step_Lw_2")
        self.method_step_Lw_2.setMinimumSize(QSize(0, 300))
        self.method_step_Lw_2.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")
        self.method_step_Lw_2.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.method_step_Lw_2.setProperty(u"showDropIndicator", False)
        self.method_step_Lw_2.setDragEnabled(False)
        self.method_step_Lw_2.setDragDropMode(QAbstractItemView.NoDragDrop)
        self.method_step_Lw_2.setDefaultDropAction(Qt.IgnoreAction)
        self.method_step_Lw_2.setSelectionMode(QAbstractItemView.SingleSelection)

        self.verticalLayout_66.addWidget(self.method_step_Lw_2)

        self.frame_19 = QFrame(self.frame_17)
        self.frame_19.setObjectName(u"frame_19")
        self.frame_19.setMinimumSize(QSize(0, 25))
        self.frame_19.setMaximumSize(QSize(16777215, 60))
        self.frame_19.setFrameShape(QFrame.NoFrame)
        self.frame_19.setFrameShadow(QFrame.Raised)
        self.frame_19.setLineWidth(0)
        self.horizontalLayout_13 = QHBoxLayout(self.frame_19)
        self.horizontalLayout_13.setSpacing(0)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.horizontalLayout_13.setContentsMargins(0, 0, 0, 0)
        self.frame_18 = QFrame(self.frame_19)
        self.frame_18.setObjectName(u"frame_18")
        self.frame_18.setMaximumSize(QSize(16777215, 20))
        self.frame_18.setFrameShape(QFrame.NoFrame)
        self.frame_18.setFrameShadow(QFrame.Raised)
        self.frame_18.setLineWidth(0)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_18)
        self.horizontalLayout_7.setSpacing(3)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(5, 0, 5, 0)
        self.label_23 = QLabel(self.frame_18)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setMaximumSize(QSize(125, 16777215))

        self.horizontalLayout_7.addWidget(self.label_23)

        self.label_25 = QLabel(self.frame_18)
        self.label_25.setObjectName(u"label_25")
        sizePolicy11.setHeightForWidth(self.label_25.sizePolicy().hasHeightForWidth())
        self.label_25.setSizePolicy(sizePolicy11)
        self.label_25.setMaximumSize(QSize(250, 16777215))

        self.horizontalLayout_7.addWidget(self.label_25)

        self.lineEdit = QLineEdit(self.frame_18)
        self.lineEdit.setObjectName(u"lineEdit")
        sizePolicy.setHeightForWidth(self.lineEdit.sizePolicy().hasHeightForWidth())
        self.lineEdit.setSizePolicy(sizePolicy)
        self.lineEdit.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_7.addWidget(self.lineEdit)

        self.label_24 = QLabel(self.frame_18)
        self.label_24.setObjectName(u"label_24")
        sizePolicy1.setHeightForWidth(self.label_24.sizePolicy().hasHeightForWidth())
        self.label_24.setSizePolicy(sizePolicy1)
        self.label_24.setMaximumSize(QSize(1000, 16777215))
        self.label_24.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_7.addWidget(self.label_24)


        self.horizontalLayout_13.addWidget(self.frame_18)


        self.verticalLayout_66.addWidget(self.frame_19)

        self.run_method_btn = QPushButton(self.frame_17)
        self.run_method_btn.setObjectName(u"run_method_btn")
        self.run_method_btn.setMinimumSize(QSize(77, 35))
        self.run_method_btn.setMaximumSize(QSize(16777215, 35))
        self.run_method_btn.setToolTipDuration(2000)

        self.verticalLayout_66.addWidget(self.run_method_btn)


        self.verticalLayout_23.addWidget(self.frame_17)

        self.line_18 = QFrame(self.frame_16)
        self.line_18.setObjectName(u"line_18")
        self.line_18.setFrameShadow(QFrame.Plain)
        self.line_18.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_23.addWidget(self.line_18)

        self.frame_30 = QFrame(self.frame_16)
        self.frame_30.setObjectName(u"frame_30")
        self.frame_30.setFrameShape(QFrame.NoFrame)
        self.frame_30.setFrameShadow(QFrame.Raised)
        self.frame_30.setLineWidth(0)
        self.verticalLayout_19 = QVBoxLayout(self.frame_30)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.verticalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.frame_32 = QFrame(self.frame_30)
        self.frame_32.setObjectName(u"frame_32")
        self.frame_32.setFrameShape(QFrame.NoFrame)
        self.frame_32.setFrameShadow(QFrame.Raised)
        self.frame_32.setLineWidth(0)
        self.horizontalLayout_51 = QHBoxLayout(self.frame_32)
        self.horizontalLayout_51.setObjectName(u"horizontalLayout_51")
        self.horizontalLayout_51.setContentsMargins(0, 0, 0, 0)
        self.label_31 = QLabel(self.frame_32)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_51.addWidget(self.label_31)

        self.del_seq_btn = QPushButton(self.frame_32)
        self.del_seq_btn.setObjectName(u"del_seq_btn")
        sizePolicy9.setHeightForWidth(self.del_seq_btn.sizePolicy().hasHeightForWidth())
        self.del_seq_btn.setSizePolicy(sizePolicy9)
        self.del_seq_btn.setMinimumSize(QSize(77, 30))
        self.del_seq_btn.setMaximumSize(QSize(120, 16777215))

        self.horizontalLayout_51.addWidget(self.del_seq_btn)


        self.verticalLayout_19.addWidget(self.frame_32)

        self.avail_seq_lw = QListWidget(self.frame_30)
        self.avail_seq_lw.setObjectName(u"avail_seq_lw")
        self.avail_seq_lw.setDragDropMode(QAbstractItemView.NoDragDrop)
        self.avail_seq_lw.setDefaultDropAction(Qt.IgnoreAction)

        self.verticalLayout_19.addWidget(self.avail_seq_lw)


        self.verticalLayout_23.addWidget(self.frame_30)

        self.frame_100 = QFrame(self.frame_16)
        self.frame_100.setObjectName(u"frame_100")
        self.frame_100.setFrameShape(QFrame.NoFrame)
        self.frame_100.setFrameShadow(QFrame.Raised)
        self.frame_100.setLineWidth(0)
        self.horizontalLayout_61 = QHBoxLayout(self.frame_100)
        self.horizontalLayout_61.setSpacing(0)
        self.horizontalLayout_61.setObjectName(u"horizontalLayout_61")
        self.horizontalLayout_61.setContentsMargins(0, 0, 0, 0)
        self.s1_frame = QFrame(self.frame_100)
        self.s1_frame.setObjectName(u"s1_frame")
        self.s1_frame.setFrameShape(QFrame.NoFrame)
        self.s1_frame.setFrameShadow(QFrame.Raised)
        self.s1_frame.setLineWidth(0)
        self.horizontalLayout_53 = QHBoxLayout(self.s1_frame)
        self.horizontalLayout_53.setSpacing(0)
        self.horizontalLayout_53.setObjectName(u"horizontalLayout_53")
        self.horizontalLayout_53.setContentsMargins(10, 0, 0, 0)
        self.stop_run_btn = QPushButton(self.s1_frame)
        self.stop_run_btn.setObjectName(u"stop_run_btn")
        sizePolicy9.setHeightForWidth(self.stop_run_btn.sizePolicy().hasHeightForWidth())
        self.stop_run_btn.setSizePolicy(sizePolicy9)
        self.stop_run_btn.setMinimumSize(QSize(77, 40))

        self.horizontalLayout_53.addWidget(self.stop_run_btn)

        self.frame = QFrame(self.s1_frame)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.NoFrame)
        self.frame.setFrameShadow(QFrame.Raised)
        self.frame.setLineWidth(0)
        self.horizontalLayout_16 = QHBoxLayout(self.frame)
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.horizontalLayout_16.setContentsMargins(0, 0, 0, 0)
        self.run_sequce_btn = QPushButton(self.frame)
        self.run_sequce_btn.setObjectName(u"run_sequce_btn")
        sizePolicy9.setHeightForWidth(self.run_sequce_btn.sizePolicy().hasHeightForWidth())
        self.run_sequce_btn.setSizePolicy(sizePolicy9)
        self.run_sequce_btn.setMinimumSize(QSize(77, 40))

        self.horizontalLayout_16.addWidget(self.run_sequce_btn)

        self.run_times = QLineEdit(self.frame)
        self.run_times.setObjectName(u"run_times")
        self.run_times.setMaximumSize(QSize(40, 16777215))

        self.horizontalLayout_16.addWidget(self.run_times)

        self.label_12 = QLabel(self.frame)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_16.addWidget(self.label_12)


        self.horizontalLayout_53.addWidget(self.frame)


        self.horizontalLayout_61.addWidget(self.s1_frame)


        self.verticalLayout_23.addWidget(self.frame_100)


        self.horizontalLayout_11.addWidget(self.frame_16)


        self.verticalLayout_14.addWidget(self.frame_10)

        self.tabWidget.addTab(self.run_seq_tab, "")
        self.splitter.addWidget(self.tabWidget)
        self.frame_24 = QFrame(self.splitter)
        self.frame_24.setObjectName(u"frame_24")
        sizePolicy13 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Expanding)
        sizePolicy13.setHorizontalStretch(0)
        sizePolicy13.setVerticalStretch(0)
        sizePolicy13.setHeightForWidth(self.frame_24.sizePolicy().hasHeightForWidth())
        self.frame_24.setSizePolicy(sizePolicy13)
        self.frame_24.setMinimumSize(QSize(400, 0))
        self.frame_24.setMaximumSize(QSize(800, 16777215))
        self.frame_24.setFrameShape(QFrame.StyledPanel)
        self.frame_24.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_24 = QHBoxLayout(self.frame_24)
        self.horizontalLayout_24.setSpacing(0)
        self.horizontalLayout_24.setObjectName(u"horizontalLayout_24")
        self.horizontalLayout_24.setContentsMargins(0, 0, 0, 0)
        self.line_10 = QFrame(self.frame_24)
        self.line_10.setObjectName(u"line_10")
        self.line_10.setFrameShadow(QFrame.Plain)
        self.line_10.setMidLineWidth(4)
        self.line_10.setFrameShape(QFrame.Shape.VLine)

        self.horizontalLayout_24.addWidget(self.line_10)

        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.frame_15 = QFrame(self.frame_24)
        self.frame_15.setObjectName(u"frame_15")
        sizePolicy11.setHeightForWidth(self.frame_15.sizePolicy().hasHeightForWidth())
        self.frame_15.setSizePolicy(sizePolicy11)
        self.frame_15.setMinimumSize(QSize(0, 0))
        self.frame_15.setFrameShape(QFrame.StyledPanel)
        self.frame_15.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_58 = QHBoxLayout(self.frame_15)
        self.horizontalLayout_58.setObjectName(u"horizontalLayout_58")
        self.horizontalLayout_58.setContentsMargins(-1, 0, -1, 0)
        self.live_plot_chb = QCheckBox(self.frame_15)
        self.live_plot_chb.setObjectName(u"live_plot_chb")
        self.live_plot_chb.setMaximumSize(QSize(1500, 16777215))
        self.live_plot_chb.setToolTipDuration(3000)
        self.live_plot_chb.setStyleSheet(u"font: 14pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_58.addWidget(self.live_plot_chb)

        self.history_plot_chb = QCheckBox(self.frame_15)
        self.history_plot_chb.setObjectName(u"history_plot_chb")
        font3 = QFont()
        font3.setPointSize(14)
        self.history_plot_chb.setFont(font3)
        self.history_plot_chb.setToolTipDuration(3000)
        self.history_plot_chb.setStyleSheet(u"font: 14pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_58.addWidget(self.history_plot_chb)


        self.verticalLayout_2.addWidget(self.frame_15)

        self.line_23 = QFrame(self.frame_24)
        self.line_23.setObjectName(u"line_23")
        self.line_23.setFrameShadow(QFrame.Plain)
        self.line_23.setLineWidth(2)
        self.line_23.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_2.addWidget(self.line_23)

        self.system_view = QGraphicsView(self.frame_24)
        self.system_view.setObjectName(u"system_view")
        sizePolicy14 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        sizePolicy14.setHorizontalStretch(0)
        sizePolicy14.setVerticalStretch(0)
        sizePolicy14.setHeightForWidth(self.system_view.sizePolicy().hasHeightForWidth())
        self.system_view.setSizePolicy(sizePolicy14)
        self.system_view.setMinimumSize(QSize(400, 650))
        self.system_view.setMaximumSize(QSize(800, 100000))
        self.system_view.setFrameShape(QFrame.NoFrame)
        self.system_view.setFrameShadow(QFrame.Plain)
        self.system_view.setLineWidth(5)
        self.system_view.setMidLineWidth(3)
        self.system_view.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.system_view.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)

        self.verticalLayout_2.addWidget(self.system_view)

        self.line_24 = QFrame(self.frame_24)
        self.line_24.setObjectName(u"line_24")
        self.line_24.setFrameShadow(QFrame.Plain)
        self.line_24.setLineWidth(2)
        self.line_24.setFrameShape(QFrame.Shape.HLine)

        self.verticalLayout_2.addWidget(self.line_24)

        self.frame_25 = QFrame(self.frame_24)
        self.frame_25.setObjectName(u"frame_25")
        sizePolicy14.setHeightForWidth(self.frame_25.sizePolicy().hasHeightForWidth())
        self.frame_25.setSizePolicy(sizePolicy14)
        self.frame_25.setMaximumSize(QSize(16777215, 80))
        self.frame_25.setFrameShape(QFrame.NoFrame)
        self.frame_25.setFrameShadow(QFrame.Plain)
        self.frame_25.setLineWidth(0)
        self.horizontalLayout_32 = QHBoxLayout(self.frame_25)
        self.horizontalLayout_32.setSpacing(20)
        self.horizontalLayout_32.setObjectName(u"horizontalLayout_32")
        self.horizontalLayout_32.setContentsMargins(10, 0, 10, 0)
        self.auto_arrange_btn = QPushButton(self.frame_25)
        self.auto_arrange_btn.setObjectName(u"auto_arrange_btn")
        self.auto_arrange_btn.setMinimumSize(QSize(77, 50))
        self.auto_arrange_btn.setMaximumSize(QSize(200, 16777215))
        self.auto_arrange_btn.setToolTipDuration(3000)

        self.horizontalLayout_32.addWidget(self.auto_arrange_btn)

        self.log_system_data_btn = QPushButton(self.frame_25)
        self.log_system_data_btn.setObjectName(u"log_system_data_btn")
        self.log_system_data_btn.setMinimumSize(QSize(77, 50))
        self.log_system_data_btn.setMaximumSize(QSize(200, 16777215))
        self.log_system_data_btn.setToolTipDuration(3000)

        self.horizontalLayout_32.addWidget(self.log_system_data_btn)

        self.zero_uv_btn = QPushButton(self.frame_25)
        self.zero_uv_btn.setObjectName(u"zero_uv_btn")
        self.zero_uv_btn.setMinimumSize(QSize(77, 50))

        self.horizontalLayout_32.addWidget(self.zero_uv_btn)

        self.zero_suv_btn = QPushButton(self.frame_25)
        self.zero_suv_btn.setObjectName(u"zero_suv_btn")
        self.zero_suv_btn.setMinimumSize(QSize(77, 50))

        self.horizontalLayout_32.addWidget(self.zero_suv_btn)


        self.verticalLayout_2.addWidget(self.frame_25)


        self.horizontalLayout_24.addLayout(self.verticalLayout_2)

        self.splitter.addWidget(self.frame_24)

        self.verticalLayout_21.addWidget(self.splitter)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusBar = QStatusBar(MainWindow)
        self.statusBar.setObjectName(u"statusBar")
        font4 = QFont()
        font4.setFamilies([u"Arial"])
        font4.setPointSize(11)
        font4.setItalic(True)
        self.statusBar.setFont(font4)
        self.statusBar.setStyleSheet(u"\n"
"background-color:rgb(236, 236, 236);\n"
"border:1px solid #8f8f91")
        MainWindow.setStatusBar(self.statusBar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(3)
        self.com_set_cb.setCurrentIndex(-1)
        self.items_list.setCurrentRow(-1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
#if QT_CONFIG(tooltip)
        self.tabWidget.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.label.setText(QCoreApplication.translate("MainWindow", u"Thank you for choosing IDEX components!\n"
"\n"
"You can configurate a system from a blank template and save the configuration file.\n"
"\n"
"You can choose an existing configuration file and modify the file or save as a new file.\n"
"\n"
"You can also run system and choose a configuration.", None))
#if QT_CONFIG(tooltip)
        self.set_up_system_btn.setToolTip(QCoreApplication.translate("MainWindow", u"Start an empty configuration file", None))
#endif // QT_CONFIG(tooltip)
        self.set_up_system_btn.setText(QCoreApplication.translate("MainWindow", u"Configurate System From Scratch", None))
#if QT_CONFIG(tooltip)
        self.change_system_btn.setToolTip(QCoreApplication.translate("MainWindow", u"Open an existing configuration file", None))
#endif // QT_CONFIG(tooltip)
        self.change_system_btn.setText(QCoreApplication.translate("MainWindow", u"Configurate System From Existing File", None))
#if QT_CONFIG(tooltip)
        self.load_system_btn.setToolTip(QCoreApplication.translate("MainWindow", u"Run a configured system", None))
#endif // QT_CONFIG(tooltip)
        self.load_system_btn.setText(QCoreApplication.translate("MainWindow", u"Run System", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.start_tab), QCoreApplication.translate("MainWindow", u"Start", None))
#if QT_CONFIG(tooltip)
        self.Config_tab.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.load_existing_system_btn.setText(QCoreApplication.translate("MainWindow", u"Load Configuration", None))
        self.save_config_btn.setText(QCoreApplication.translate("MainWindow", u"Save Configuration", None))
        self.save_as_btn.setText(QCoreApplication.translate("MainWindow", u"Save As...", None))
        self.json_file_name.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Add a", None))
        self.add_component.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Valve name:", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Total Positions:", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Pump name:", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Steps: ", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Volume(uL):", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Degasser name:", None))
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"PS200 name:", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"UV detector  name:", None))
        self.label_48.setText(QCoreApplication.translate("MainWindow", u"Stand alone UV Detector Name:", None))
        self.label_35.setText(QCoreApplication.translate("MainWindow", u"Continuous Flow Pump (CFP) name:", None))
        self.label_43.setText(QCoreApplication.translate("MainWindow", u"Trigger name:", None))
        self.label_45.setText(QCoreApplication.translate("MainWindow", u"SVM name:", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"COM:", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"I2C address:", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"COM port name:", None))
        self.is_i2c_chk.setText(QCoreApplication.translate("MainWindow", u"is I2c", None))
        self.label_34.setText(QCoreApplication.translate("MainWindow", u"Modify Components", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"All Components:", None))
        self.name_lbl.setText(QCoreApplication.translate("MainWindow", u"Name:", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"COM:", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"I2C Address:", None))
        self.extra_name1_lbl.setText(QCoreApplication.translate("MainWindow", u"Extra 1:", None))
        self.extra_name2_lbl.setText(QCoreApplication.translate("MainWindow", u"Extra 2:", None))
        self.extra_name3_lbl.setText(QCoreApplication.translate("MainWindow", u"Extra 3: ", None))
        self.modify_i2c_chb.setText(QCoreApplication.translate("MainWindow", u"is I2C", None))
        self.modify_item_btn.setText(QCoreApplication.translate("MainWindow", u"Modify Selected", None))
        self.delete_item_btn.setText(QCoreApplication.translate("MainWindow", u"Delete Selected", None))
#if QT_CONFIG(tooltip)
        self.find_i2c_btn.setToolTip(QCoreApplication.translate("MainWindow", u"Find I2C addresses of parts", None))
#endif // QT_CONFIG(tooltip)
        self.find_i2c_btn.setText(QCoreApplication.translate("MainWindow", u"Find I2C addresses", None))
#if QT_CONFIG(tooltip)
        self.run_system_btn.setToolTip(QCoreApplication.translate("MainWindow", u"Run configured system", None))
#endif // QT_CONFIG(tooltip)
        self.run_system_btn.setText(QCoreApplication.translate("MainWindow", u"Run System", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Config_tab), QCoreApplication.translate("MainWindow", u"Build System", None))
#if QT_CONFIG(tooltip)
        self.Connect_tab.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"Loaded Cconfiguration:", None))
        self.configure_lbl.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.connect_lbl.setText(QCoreApplication.translate("MainWindow", u"Connect Hardware to port:", None))
        self.com_refresh_btn.setText(QCoreApplication.translate("MainWindow", u"Refresh Port", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"main_com_lbl", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.connect_btn.setText(QCoreApplication.translate("MainWindow", u"CONNECT", None))
        self.disconnect_btn.setText(QCoreApplication.translate("MainWindow", u"DISCONNECT", None))
        self.label_75.setText(QCoreApplication.translate("MainWindow", u"Project Name:", None))
        self.set_project_name_btn.setText(QCoreApplication.translate("MainWindow", u"Select Project Folder", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Connect_tab), QCoreApplication.translate("MainWindow", u"Connect", None))
#if QT_CONFIG(tooltip)
        self.Method_dev_tab.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.label_84.setText(QCoreApplication.translate("MainWindow", u"Method Builder:", None))
#if QT_CONFIG(tooltip)
        self.add_pump_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add pump operation", None))
#endif // QT_CONFIG(tooltip)
        self.add_pump_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_76.setText(QCoreApplication.translate("MainWindow", u"at", None))
        self.label_77.setText(QCoreApplication.translate("MainWindow", u" uL/min for ", None))
        self.label_78.setText(QCoreApplication.translate("MainWindow", u" uL", None))
#if QT_CONFIG(tooltip)
        self.add_home_pump_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add home pump", None))
#endif // QT_CONFIG(tooltip)
        self.add_home_pump_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_33.setText(QCoreApplication.translate("MainWindow", u"Home", None))
#if QT_CONFIG(tooltip)
        self.add_valve_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add move valve", None))
#endif // QT_CONFIG(tooltip)
        self.add_valve_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_81.setText(QCoreApplication.translate("MainWindow", u"Move", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u" to position", None))
#if QT_CONFIG(tooltip)
        self.add_degasser_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add set vacuum pump", None))
#endif // QT_CONFIG(tooltip)
        self.add_degasser_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"Set", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"at", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"mmHg", None))
#if QT_CONFIG(tooltip)
        self.add_wait_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add wait time", None))
#endif // QT_CONFIG(tooltip)
        self.add_wait_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_79.setText(QCoreApplication.translate("MainWindow", u"Wait for", None))
        self.label_80.setText(QCoreApplication.translate("MainWindow", u"  minutes", None))
#if QT_CONFIG(tooltip)
        self.add_logging_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add start/stop systen logging data", None))
#endif // QT_CONFIG(tooltip)
        self.add_logging_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"System logging", None))
        self.label_42.setText(QCoreApplication.translate("MainWindow", u"at", None))
        self.label_41.setText(QCoreApplication.translate("MainWindow", u"sec/sample", None))
#if QT_CONFIG(tooltip)
        self.add_uv_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add turn on/off a uv", None))
#endif // QT_CONFIG(tooltip)
        self.add_uv_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
#if QT_CONFIG(tooltip)
        self.add_uv_log_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add start/stop UV logging data", None))
#endif // QT_CONFIG(tooltip)
        self.add_uv_log_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_40.setText(QCoreApplication.translate("MainWindow", u"SIB UV logging", None))
#if QT_CONFIG(tooltip)
        self.add_balance_uv_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add balance a UV", None))
#endif // QT_CONFIG(tooltip)
        self.add_balance_uv_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"SIB Balance", None))
#if QT_CONFIG(tooltip)
        self.add_suv_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add turn on/off a uv", None))
#endif // QT_CONFIG(tooltip)
        self.add_suv_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
#if QT_CONFIG(tooltip)
        self.add_suv_log_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add start/stop UV logging data", None))
#endif // QT_CONFIG(tooltip)
        self.add_suv_log_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_49.setText(QCoreApplication.translate("MainWindow", u"Stand alone UV logging", None))
#if QT_CONFIG(tooltip)
        self.add_balance_suv_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add balance a UV", None))
#endif // QT_CONFIG(tooltip)
        self.add_balance_suv_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_50.setText(QCoreApplication.translate("MainWindow", u"Stand alone Balance", None))
#if QT_CONFIG(tooltip)
        self.add_cfp_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add a step to operate CFP", None))
#endif // QT_CONFIG(tooltip)
        self.add_cfp_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_36.setText(QCoreApplication.translate("MainWindow", u"Run CFP", None))
        self.label_37.setText(QCoreApplication.translate("MainWindow", u"at", None))
        self.label_38.setText(QCoreApplication.translate("MainWindow", u"uL/min", None))
#if QT_CONFIG(tooltip)
        self.add_trigger_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add a step to send contact closure signal", None))
#endif // QT_CONFIG(tooltip)
        self.add_trigger_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_44.setText(QCoreApplication.translate("MainWindow", u"Trigger: Send", None))
#if QT_CONFIG(tooltip)
        self.add_svm_btn.setToolTip(QCoreApplication.translate("MainWindow", u"add a step to operate CFP", None))
#endif // QT_CONFIG(tooltip)
        self.add_svm_btn.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_46.setText(QCoreApplication.translate("MainWindow", u"SVM", None))
        self.label_47.setText(QCoreApplication.translate("MainWindow", u"channel", None))
        self.label_85.setText(QCoreApplication.translate("MainWindow", u"Available Methods:", None))
        self.delete_method_btn.setText(QCoreApplication.translate("MainWindow", u"Delete\n"
"Method", None))
        self.archive_btn.setText(QCoreApplication.translate("MainWindow", u"Archive\n"
"Selected", None))
        self.import_btn.setText(QCoreApplication.translate("MainWindow", u"Import", None))
#if QT_CONFIG(tooltip)
        self.add_high_method_btn.setToolTip(QCoreApplication.translate("MainWindow", u"Add highlighted method to method step", None))
#endif // QT_CONFIG(tooltip)
        self.add_high_method_btn.setText(QCoreApplication.translate("MainWindow", u"Add Highlighted method to \"Make a Method\"", None))
        self.label_39.setText(QCoreApplication.translate("MainWindow", u"Make a Method:", None))
#if QT_CONFIG(tooltip)
        self.clear_method_btn.setToolTip(QCoreApplication.translate("MainWindow", u"Clear Method table", None))
#endif // QT_CONFIG(tooltip)
        self.clear_method_btn.setText(QCoreApplication.translate("MainWindow", u"Clear", None))
#if QT_CONFIG(tooltip)
        self.save_current_method_btn.setToolTip(QCoreApplication.translate("MainWindow", u"save method as current name", None))
#endif // QT_CONFIG(tooltip)
        self.save_current_method_btn.setText(QCoreApplication.translate("MainWindow", u"Save as \n"
"Current", None))
#if QT_CONFIG(tooltip)
        self.save_method_btn.setToolTip(QCoreApplication.translate("MainWindow", u"save as a new method", None))
#endif // QT_CONFIG(tooltip)
        self.save_method_btn.setText(QCoreApplication.translate("MainWindow", u"Save as \n"
"New", None))
#if QT_CONFIG(tooltip)
        self.del_step_btn.setToolTip(QCoreApplication.translate("MainWindow", u"delete a step in the method", None))
#endif // QT_CONFIG(tooltip)
        self.del_step_btn.setText(QCoreApplication.translate("MainWindow", u"Delete\n"
"Steps", None))
        self.run_btn.setText(QCoreApplication.translate("MainWindow", u"Run Selected Lines", None))
        self.stop_btn.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.Method_dev_tab), QCoreApplication.translate("MainWindow", u"Method Dev", None))
#if QT_CONFIG(tooltip)
        self.run_seq_tab.setToolTip("")
#endif // QT_CONFIG(tooltip)
        self.label_74.setText(QCoreApplication.translate("MainWindow", u"Available Methods:", None))
        self.s1_lbl.setText(QCoreApplication.translate("MainWindow", u"Build a Sequence", None))
        self.add_to_sequence_btn.setText(QCoreApplication.translate("MainWindow", u"Add Method", None))
        self.del_from_sequence_btn.setText(QCoreApplication.translate("MainWindow", u"Remove Method", None))
        self.save_seq_btn.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.save_as_seq_btn.setText(QCoreApplication.translate("MainWindow", u"Save as", None))
        self.clear_seq_btn.setText(QCoreApplication.translate("MainWindow", u"Clear", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Method Steps:", None))
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"  Save data file to:", None))
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"-data.csv", None))
#if QT_CONFIG(tooltip)
        self.run_method_btn.setToolTip(QCoreApplication.translate("MainWindow", u"run the highlighted method", None))
#endif // QT_CONFIG(tooltip)
        self.run_method_btn.setText(QCoreApplication.translate("MainWindow", u"Run Method", None))
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"Available Sequences:", None))
        self.del_seq_btn.setText(QCoreApplication.translate("MainWindow", u"Delete Selected", None))
        self.stop_run_btn.setText(QCoreApplication.translate("MainWindow", u"Stop Run", None))
        self.run_sequce_btn.setText(QCoreApplication.translate("MainWindow", u"Run Sequence", None))
        self.run_times.setText(QCoreApplication.translate("MainWindow", u"1", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"times", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.run_seq_tab), QCoreApplication.translate("MainWindow", u"Run Method", None))
#if QT_CONFIG(tooltip)
        self.live_plot_chb.setToolTip(QCoreApplication.translate("MainWindow", u"Open/Close Live plot", None))
#endif // QT_CONFIG(tooltip)
        self.live_plot_chb.setText(QCoreApplication.translate("MainWindow", u"Show Live Plot", None))
#if QT_CONFIG(tooltip)
        self.history_plot_chb.setToolTip(QCoreApplication.translate("MainWindow", u"Open/Close History Data plot window", None))
#endif // QT_CONFIG(tooltip)
        self.history_plot_chb.setText(QCoreApplication.translate("MainWindow", u"Plot History Data", None))
#if QT_CONFIG(tooltip)
        self.auto_arrange_btn.setToolTip(QCoreApplication.translate("MainWindow", u"Auto-arrange icons", None))
#endif // QT_CONFIG(tooltip)
        self.auto_arrange_btn.setText(QCoreApplication.translate("MainWindow", u"Auto Rearrange", None))
#if QT_CONFIG(tooltip)
        self.log_system_data_btn.setToolTip(QCoreApplication.translate("MainWindow", u"Start/Stop system data logging", None))
#endif // QT_CONFIG(tooltip)
        self.log_system_data_btn.setText(QCoreApplication.translate("MainWindow", u"Log System Data", None))
        self.zero_uv_btn.setText(QCoreApplication.translate("MainWindow", u"Zero UV", None))
        self.zero_suv_btn.setText(QCoreApplication.translate("MainWindow", u"Zero SUV", None))
    # retranslateUi

