# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'history_data_plot.ui'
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
    QFrame, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QListWidget, QListWidgetItem, QPushButton,
    QRadioButton, QSizePolicy, QSpacerItem, QSplitter,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1124, 632)
        Form.setStyleSheet(u"QPushButton{\n"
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
        self.horizontalLayout_7 = QHBoxLayout(Form)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.splitter = QSplitter(Form)
        self.splitter.setObjectName(u"splitter")
        self.splitter.setOrientation(Qt.Horizontal)
        self.sidebar = QFrame(self.splitter)
        self.sidebar.setObjectName(u"sidebar")
        self.sidebar.setMinimumSize(QSize(350, 0))
        self.sidebar.setMaximumSize(QSize(700, 16777215))
        self.sidebar.setFrameShape(QFrame.StyledPanel)
        self.sidebar.setFrameShadow(QFrame.Plain)
        self.verticalLayout = QVBoxLayout(self.sidebar)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.splitter_3 = QSplitter(self.sidebar)
        self.splitter_3.setObjectName(u"splitter_3")
        self.splitter_3.setOrientation(Qt.Vertical)
        self.frame_13 = QFrame(self.splitter_3)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setFrameShape(QFrame.NoFrame)
        self.frame_13.setFrameShadow(QFrame.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.frame_13)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.frame_2 = QFrame(self.frame_13)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setMaximumSize(QSize(16777215, 45))
        self.frame_2.setFrameShape(QFrame.NoFrame)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, 0, -1, 0)
        self.open_folder_btn = QPushButton(self.frame_2)
        self.open_folder_btn.setObjectName(u"open_folder_btn")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.open_folder_btn.sizePolicy().hasHeightForWidth())
        self.open_folder_btn.setSizePolicy(sizePolicy)
        self.open_folder_btn.setMinimumSize(QSize(77, 40))
        self.open_folder_btn.setMaximumSize(QSize(200, 40))
        self.open_folder_btn.setBaseSize(QSize(100, 0))

        self.horizontalLayout.addWidget(self.open_folder_btn)

        self.sort_by_name_cb = QCheckBox(self.frame_2)
        self.sort_by_name_cb.setObjectName(u"sort_by_name_cb")
        self.sort_by_name_cb.setMaximumSize(QSize(100, 16777215))
        self.sort_by_name_cb.setChecked(False)

        self.horizontalLayout.addWidget(self.sort_by_name_cb)


        self.verticalLayout_7.addWidget(self.frame_2)

        self.frame_15 = QFrame(self.frame_13)
        self.frame_15.setObjectName(u"frame_15")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.frame_15.sizePolicy().hasHeightForWidth())
        self.frame_15.setSizePolicy(sizePolicy1)
        self.frame_15.setMinimumSize(QSize(0, 35))
        self.frame_15.setMaximumSize(QSize(16777215, 35))
        self.frame_15.setFrameShape(QFrame.NoFrame)
        self.frame_15.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_15)
        self.horizontalLayout_9.setSpacing(5)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.folder_name = QLineEdit(self.frame_15)
        self.folder_name.setObjectName(u"folder_name")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.folder_name.sizePolicy().hasHeightForWidth())
        self.folder_name.setSizePolicy(sizePolicy2)
        self.folder_name.setMinimumSize(QSize(0, 20))
        font = QFont()
        font.setFamilies([u"MS Shell Dlg 2"])
        font.setPointSize(8)
        font.setBold(False)
        font.setItalic(False)
        self.folder_name.setFont(font)

        self.horizontalLayout_9.addWidget(self.folder_name)

        self.pb_refresh = QPushButton(self.frame_15)
        self.pb_refresh.setObjectName(u"pb_refresh")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.pb_refresh.sizePolicy().hasHeightForWidth())
        self.pb_refresh.setSizePolicy(sizePolicy3)
        self.pb_refresh.setMinimumSize(QSize(77, 0))
        self.pb_refresh.setFont(font)
        self.pb_refresh.setStyleSheet(u"font: 8pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_9.addWidget(self.pb_refresh)


        self.verticalLayout_7.addWidget(self.frame_15)

        self.listWidget = QListWidget(self.frame_13)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.listWidget.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.listWidget.setSelectionMode(QAbstractItemView.ExtendedSelection)

        self.verticalLayout_7.addWidget(self.listWidget)

        self.splitter_3.addWidget(self.frame_13)
        self.frame_14 = QFrame(self.splitter_3)
        self.frame_14.setObjectName(u"frame_14")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.frame_14.sizePolicy().hasHeightForWidth())
        self.frame_14.setSizePolicy(sizePolicy4)
        self.frame_14.setFrameShape(QFrame.NoFrame)
        self.frame_14.setFrameShadow(QFrame.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame_14)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.frame_9 = QFrame(self.frame_14)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setMaximumSize(QSize(16777215, 30))
        self.frame_9.setFrameShape(QFrame.NoFrame)
        self.frame_9.setFrameShadow(QFrame.Raised)
        self.verticalLayout_3 = QVBoxLayout(self.frame_9)
        self.verticalLayout_3.setSpacing(4)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.frame_69 = QFrame(self.frame_9)
        self.frame_69.setObjectName(u"frame_69")
        self.frame_69.setMaximumSize(QSize(16777215, 30))
        self.frame_69.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")
        self.frame_69.setFrameShape(QFrame.NoFrame)
        self.frame_69.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_55 = QHBoxLayout(self.frame_69)
        self.horizontalLayout_55.setSpacing(4)
        self.horizontalLayout_55.setObjectName(u"horizontalLayout_55")
        self.horizontalLayout_55.setContentsMargins(0, 0, 0, 0)
        self.peak_cal_chb = QCheckBox(self.frame_69)
        self.peak_cal_chb.setObjectName(u"peak_cal_chb")

        self.horizontalLayout_55.addWidget(self.peak_cal_chb)

        self.show_para_chb = QCheckBox(self.frame_69)
        self.show_para_chb.setObjectName(u"show_para_chb")

        self.horizontalLayout_55.addWidget(self.show_para_chb)


        self.verticalLayout_3.addWidget(self.frame_69)


        self.verticalLayout_9.addWidget(self.frame_9)

        self.cal_frame = QFrame(self.frame_14)
        self.cal_frame.setObjectName(u"cal_frame")
        self.cal_frame.setMaximumSize(QSize(16777215, 250))
        self.cal_frame.setFrameShape(QFrame.NoFrame)
        self.cal_frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_39 = QVBoxLayout(self.cal_frame)
        self.verticalLayout_39.setSpacing(0)
        self.verticalLayout_39.setObjectName(u"verticalLayout_39")
        self.verticalLayout_39.setContentsMargins(0, 4, 0, 0)
        self.line_2 = QFrame(self.cal_frame)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_39.addWidget(self.line_2)

        self.frame_56 = QFrame(self.cal_frame)
        self.frame_56.setObjectName(u"frame_56")
        self.frame_56.setMaximumSize(QSize(16777215, 35))
        self.frame_56.setFrameShape(QFrame.NoFrame)
        self.frame_56.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_56)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.horizontalLayout_10.setContentsMargins(20, 0, 20, 0)
        self.copy_btn = QPushButton(self.frame_56)
        self.copy_btn.setObjectName(u"copy_btn")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.copy_btn.sizePolicy().hasHeightForWidth())
        self.copy_btn.setSizePolicy(sizePolicy5)
        self.copy_btn.setMinimumSize(QSize(77, 30))
        self.copy_btn.setMaximumSize(QSize(250, 16777215))
        self.copy_btn.setLayoutDirection(Qt.LeftToRight)

        self.horizontalLayout_10.addWidget(self.copy_btn)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer)

        self.save_int_btn = QPushButton(self.frame_56)
        self.save_int_btn.setObjectName(u"save_int_btn")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.save_int_btn.sizePolicy().hasHeightForWidth())
        self.save_int_btn.setSizePolicy(sizePolicy6)
        self.save_int_btn.setMinimumSize(QSize(77, 30))
        self.save_int_btn.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_10.addWidget(self.save_int_btn)


        self.verticalLayout_39.addWidget(self.frame_56)

        self.frame_49 = QFrame(self.cal_frame)
        self.frame_49.setObjectName(u"frame_49")
        self.frame_49.setFrameShape(QFrame.NoFrame)
        self.frame_49.setFrameShadow(QFrame.Raised)
        self.verticalLayout_57 = QVBoxLayout(self.frame_49)
        self.verticalLayout_57.setSpacing(0)
        self.verticalLayout_57.setObjectName(u"verticalLayout_57")
        self.verticalLayout_57.setContentsMargins(0, 0, 0, 0)
        self.area_result_tw = QTableWidget(self.frame_49)
        self.area_result_tw.setObjectName(u"area_result_tw")
        self.area_result_tw.setMinimumSize(QSize(0, 200))
        self.area_result_tw.setMaximumSize(QSize(16777215, 300))

        self.verticalLayout_57.addWidget(self.area_result_tw)


        self.verticalLayout_39.addWidget(self.frame_49)


        self.verticalLayout_9.addWidget(self.cal_frame)

        self.splitter_3.addWidget(self.frame_14)

        self.verticalLayout.addWidget(self.splitter_3)

        self.splitter.addWidget(self.sidebar)
        self.frame_8 = QFrame(self.splitter)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setFrameShape(QFrame.NoFrame)
        self.frame_8.setFrameShadow(QFrame.Raised)
        self.frame_8.setLineWidth(0)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_8)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.splitter_2 = QSplitter(self.frame_8)
        self.splitter_2.setObjectName(u"splitter_2")
        self.splitter_2.setOrientation(Qt.Horizontal)
        self.frame = QFrame(self.splitter_2)
        self.frame.setObjectName(u"frame")
        sizePolicy6.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy6)
        self.frame.setMinimumSize(QSize(200, 0))
        self.frame.setMaximumSize(QSize(500, 16777215))
        self.frame.setFrameShape(QFrame.NoFrame)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frame)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.frame_7 = QFrame(self.frame)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setMinimumSize(QSize(0, 175))
        self.frame_7.setMaximumSize(QSize(16777215, 175))
        self.frame_7.setFrameShape(QFrame.NoFrame)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.verticalLayout_5 = QVBoxLayout(self.frame_7)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(4, -1, 4, 4)
        self.legend_cb = QCheckBox(self.frame_7)
        self.legend_cb.setObjectName(u"legend_cb")
        font1 = QFont()
        font1.setPointSize(12)
        self.legend_cb.setFont(font1)
        self.legend_cb.setChecked(True)

        self.verticalLayout_5.addWidget(self.legend_cb)

        self.show_raw_cb = QCheckBox(self.frame_7)
        self.show_raw_cb.setObjectName(u"show_raw_cb")
        self.show_raw_cb.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")
        self.show_raw_cb.setChecked(True)

        self.verticalLayout_5.addWidget(self.show_raw_cb)

        self.show_sm_cb = QCheckBox(self.frame_7)
        self.show_sm_cb.setObjectName(u"show_sm_cb")
        font2 = QFont()
        font2.setFamilies([u"MS Shell Dlg 2"])
        font2.setPointSize(12)
        font2.setBold(False)
        font2.setItalic(False)
        self.show_sm_cb.setFont(font2)
        self.show_sm_cb.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.verticalLayout_5.addWidget(self.show_sm_cb)

        self.derivative_cb = QCheckBox(self.frame_7)
        self.derivative_cb.setObjectName(u"derivative_cb")
        self.derivative_cb.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.verticalLayout_5.addWidget(self.derivative_cb)

        self.line_3 = QFrame(self.frame_7)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.Shape.HLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_5.addWidget(self.line_3)


        self.verticalLayout_8.addWidget(self.frame_7)

        self.frame_12 = QFrame(self.frame)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setFrameShape(QFrame.NoFrame)
        self.frame_12.setFrameShadow(QFrame.Raised)
        self.verticalLayout_6 = QVBoxLayout(self.frame_12)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 6)
        self.idex_rb = QRadioButton(self.frame_12)
        self.idex_rb.setObjectName(u"idex_rb")
        self.idex_rb.setChecked(True)

        self.verticalLayout_6.addWidget(self.idex_rb)

        self.scipy_rb = QRadioButton(self.frame_12)
        self.scipy_rb.setObjectName(u"scipy_rb")

        self.verticalLayout_6.addWidget(self.scipy_rb)

        self.manual_rb = QRadioButton(self.frame_12)
        self.manual_rb.setObjectName(u"manual_rb")

        self.verticalLayout_6.addWidget(self.manual_rb)

        self.line = QFrame(self.frame_12)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_6.addWidget(self.line)


        self.verticalLayout_8.addWidget(self.frame_12)

        self.frame_57 = QFrame(self.frame)
        self.frame_57.setObjectName(u"frame_57")
        sizePolicy7 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)
        sizePolicy7.setHorizontalStretch(0)
        sizePolicy7.setVerticalStretch(0)
        sizePolicy7.setHeightForWidth(self.frame_57.sizePolicy().hasHeightForWidth())
        self.frame_57.setSizePolicy(sizePolicy7)
        self.frame_57.setMaximumSize(QSize(16777215, 300))
        self.frame_57.setContextMenuPolicy(Qt.PreventContextMenu)
        self.frame_57.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")
        self.frame_57.setFrameShape(QFrame.NoFrame)
        self.frame_57.setFrameShadow(QFrame.Raised)
        self.verticalLayout_58 = QVBoxLayout(self.frame_57)
        self.verticalLayout_58.setSpacing(0)
        self.verticalLayout_58.setObjectName(u"verticalLayout_58")
        self.verticalLayout_58.setContentsMargins(0, 0, 0, 6)
        self.label_16 = QLabel(self.frame_57)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setMaximumSize(QSize(16777215, 20))
        font3 = QFont()
        font3.setFamilies([u"MS Shell Dlg 2"])
        font3.setPointSize(10)
        font3.setBold(False)
        font3.setItalic(False)
        self.label_16.setFont(font3)
        self.label_16.setStyleSheet(u"font: 75 10pt \"MS Shell Dlg 2\";")

        self.verticalLayout_58.addWidget(self.label_16)

        self.frame_62 = QFrame(self.frame_57)
        self.frame_62.setObjectName(u"frame_62")
        sizePolicy4.setHeightForWidth(self.frame_62.sizePolicy().hasHeightForWidth())
        self.frame_62.setSizePolicy(sizePolicy4)
        self.frame_62.setMinimumSize(QSize(0, 110))
        self.frame_62.setMaximumSize(QSize(16777215, 150))
        self.frame_62.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")
        self.frame_62.setFrameShape(QFrame.NoFrame)
        self.frame_62.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_62)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.frame_53 = QFrame(self.frame_62)
        self.frame_53.setObjectName(u"frame_53")
        self.frame_53.setMaximumSize(QSize(16777215, 25))
        self.frame_53.setFrameShape(QFrame.NoFrame)
        self.frame_53.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_49 = QHBoxLayout(self.frame_53)
        self.horizontalLayout_49.setSpacing(4)
        self.horizontalLayout_49.setObjectName(u"horizontalLayout_49")
        self.horizontalLayout_49.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.frame_53)
        self.label.setObjectName(u"label")

        self.horizontalLayout_49.addWidget(self.label)

        self.sg_win_size_le = QLineEdit(self.frame_53)
        self.sg_win_size_le.setObjectName(u"sg_win_size_le")
        self.sg_win_size_le.setInputMethodHints(Qt.ImhDigitsOnly)

        self.horizontalLayout_49.addWidget(self.sg_win_size_le)


        self.verticalLayout_2.addWidget(self.frame_53)

        self.frame_66 = QFrame(self.frame_62)
        self.frame_66.setObjectName(u"frame_66")
        sizePolicy4.setHeightForWidth(self.frame_66.sizePolicy().hasHeightForWidth())
        self.frame_66.setSizePolicy(sizePolicy4)
        self.frame_66.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")
        self.frame_66.setFrameShape(QFrame.NoFrame)
        self.frame_66.setFrameShadow(QFrame.Raised)
        self.verticalLayout_59 = QVBoxLayout(self.frame_66)
        self.verticalLayout_59.setSpacing(4)
        self.verticalLayout_59.setObjectName(u"verticalLayout_59")
        self.verticalLayout_59.setContentsMargins(0, 0, 0, 0)
        self.frame_51 = QFrame(self.frame_66)
        self.frame_51.setObjectName(u"frame_51")
        self.frame_51.setMaximumSize(QSize(16777215, 25))
        self.frame_51.setFrameShape(QFrame.NoFrame)
        self.frame_51.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_18 = QHBoxLayout(self.frame_51)
        self.horizontalLayout_18.setSpacing(4)
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.horizontalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.label_10 = QLabel(self.frame_51)
        self.label_10.setObjectName(u"label_10")
        sizePolicy8 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy8.setHorizontalStretch(0)
        sizePolicy8.setVerticalStretch(0)
        sizePolicy8.setHeightForWidth(self.label_10.sizePolicy().hasHeightForWidth())
        self.label_10.setSizePolicy(sizePolicy8)
        self.label_10.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_18.addWidget(self.label_10)

        self.smooth_spacing_le = QLineEdit(self.frame_51)
        self.smooth_spacing_le.setObjectName(u"smooth_spacing_le")
        sizePolicy9 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy9.setHorizontalStretch(0)
        sizePolicy9.setVerticalStretch(0)
        sizePolicy9.setHeightForWidth(self.smooth_spacing_le.sizePolicy().hasHeightForWidth())
        self.smooth_spacing_le.setSizePolicy(sizePolicy9)
        self.smooth_spacing_le.setMaximumSize(QSize(16777215, 30))

        self.horizontalLayout_18.addWidget(self.smooth_spacing_le)


        self.verticalLayout_59.addWidget(self.frame_51)

        self.frame_10 = QFrame(self.frame_66)
        self.frame_10.setObjectName(u"frame_10")
        self.frame_10.setMaximumSize(QSize(16777215, 25))
        self.frame_10.setFrameShape(QFrame.NoFrame)
        self.frame_10.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_10)
        self.horizontalLayout_3.setSpacing(4)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.label_14 = QLabel(self.frame_10)
        self.label_14.setObjectName(u"label_14")
        sizePolicy4.setHeightForWidth(self.label_14.sizePolicy().hasHeightForWidth())
        self.label_14.setSizePolicy(sizePolicy4)
        self.label_14.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_3.addWidget(self.label_14)

        self.slope_threshold_le = QLineEdit(self.frame_10)
        self.slope_threshold_le.setObjectName(u"slope_threshold_le")
        sizePolicy6.setHeightForWidth(self.slope_threshold_le.sizePolicy().hasHeightForWidth())
        self.slope_threshold_le.setSizePolicy(sizePolicy6)
        self.slope_threshold_le.setMaximumSize(QSize(16777215, 30))

        self.horizontalLayout_3.addWidget(self.slope_threshold_le)


        self.verticalLayout_59.addWidget(self.frame_10)

        self.frame_11 = QFrame(self.frame_66)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setMaximumSize(QSize(16777215, 25))
        self.frame_11.setFrameShape(QFrame.NoFrame)
        self.frame_11.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_11)
        self.horizontalLayout_8.setSpacing(4)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.label_15 = QLabel(self.frame_11)
        self.label_15.setObjectName(u"label_15")
        sizePolicy4.setHeightForWidth(self.label_15.sizePolicy().hasHeightForWidth())
        self.label_15.setSizePolicy(sizePolicy4)
        self.label_15.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_8.addWidget(self.label_15)

        self.curve_threshold_le = QLineEdit(self.frame_11)
        self.curve_threshold_le.setObjectName(u"curve_threshold_le")
        sizePolicy6.setHeightForWidth(self.curve_threshold_le.sizePolicy().hasHeightForWidth())
        self.curve_threshold_le.setSizePolicy(sizePolicy6)
        self.curve_threshold_le.setMaximumSize(QSize(16777215, 30))

        self.horizontalLayout_8.addWidget(self.curve_threshold_le)


        self.verticalLayout_59.addWidget(self.frame_11)

        self.frame_68 = QFrame(self.frame_66)
        self.frame_68.setObjectName(u"frame_68")
        self.frame_68.setMaximumSize(QSize(16777215, 25))
        self.frame_68.setFrameShape(QFrame.NoFrame)
        self.frame_68.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_54 = QHBoxLayout(self.frame_68)
        self.horizontalLayout_54.setObjectName(u"horizontalLayout_54")
        self.horizontalLayout_54.setContentsMargins(0, 0, 0, 0)
        self.label_17 = QLabel(self.frame_68)
        self.label_17.setObjectName(u"label_17")
        sizePolicy9.setHeightForWidth(self.label_17.sizePolicy().hasHeightForWidth())
        self.label_17.setSizePolicy(sizePolicy9)
        self.label_17.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_54.addWidget(self.label_17)

        self.low_time_le = QLineEdit(self.frame_68)
        self.low_time_le.setObjectName(u"low_time_le")
        sizePolicy6.setHeightForWidth(self.low_time_le.sizePolicy().hasHeightForWidth())
        self.low_time_le.setSizePolicy(sizePolicy6)
        self.low_time_le.setMaximumSize(QSize(30, 16777215))

        self.horizontalLayout_54.addWidget(self.low_time_le)

        self.label_19 = QLabel(self.frame_68)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setStyleSheet(u"font: 10pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_54.addWidget(self.label_19)

        self.high_time_le = QLineEdit(self.frame_68)
        self.high_time_le.setObjectName(u"high_time_le")
        sizePolicy6.setHeightForWidth(self.high_time_le.sizePolicy().hasHeightForWidth())
        self.high_time_le.setSizePolicy(sizePolicy6)
        self.high_time_le.setMaximumSize(QSize(30, 16777215))

        self.horizontalLayout_54.addWidget(self.high_time_le)


        self.verticalLayout_59.addWidget(self.frame_68)


        self.verticalLayout_2.addWidget(self.frame_66)


        self.verticalLayout_58.addWidget(self.frame_62)

        self.line_4 = QFrame(self.frame_57)
        self.line_4.setObjectName(u"line_4")
        self.line_4.setFrameShape(QFrame.Shape.HLine)
        self.line_4.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_58.addWidget(self.line_4)


        self.verticalLayout_8.addWidget(self.frame_57)

        self.frame_67 = QFrame(self.frame)
        self.frame_67.setObjectName(u"frame_67")
        self.frame_67.setMinimumSize(QSize(100, 0))
        self.frame_67.setFrameShape(QFrame.NoFrame)
        self.frame_67.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_53 = QHBoxLayout(self.frame_67)
        self.horizontalLayout_53.setObjectName(u"horizontalLayout_53")
        self.horizontalLayout_53.setContentsMargins(0, 0, 0, 0)
        self.inte_para_btn = QPushButton(self.frame_67)
        self.inte_para_btn.setObjectName(u"inte_para_btn")
        self.inte_para_btn.setMinimumSize(QSize(77, 40))
        self.inte_para_btn.setMaximumSize(QSize(16777215, 40))
        self.inte_para_btn.setFont(font2)
        self.inte_para_btn.setStyleSheet(u"font: 12pt \"MS Shell Dlg 2\";")

        self.horizontalLayout_53.addWidget(self.inte_para_btn)


        self.verticalLayout_8.addWidget(self.frame_67)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_8.addItem(self.verticalSpacer)

        self.cb_y_axis = QComboBox(self.frame)
        self.cb_y_axis.setObjectName(u"cb_y_axis")
        sizePolicy10 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy10.setHorizontalStretch(0)
        sizePolicy10.setVerticalStretch(0)
        sizePolicy10.setHeightForWidth(self.cb_y_axis.sizePolicy().hasHeightForWidth())
        self.cb_y_axis.setSizePolicy(sizePolicy10)

        self.verticalLayout_8.addWidget(self.cb_y_axis)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_8.addItem(self.verticalSpacer_2)

        self.splitter_2.addWidget(self.frame)
        self.frame_5 = QFrame(self.splitter_2)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.NoFrame)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.frame_3 = QFrame(self.frame_5)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.NoFrame)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_3)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.frame_6 = QFrame(self.frame_3)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.NoFrame)
        self.frame_6.setFrameShadow(QFrame.Sunken)
        self.horizontalLayout_6 = QHBoxLayout(self.frame_6)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.plot_layout = QVBoxLayout()
        self.plot_layout.setObjectName(u"plot_layout")

        self.horizontalLayout_6.addLayout(self.plot_layout)


        self.verticalLayout_4.addWidget(self.frame_6)

        self.frame_4 = QFrame(self.frame_3)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setMaximumSize(QSize(16777215, 50))
        self.frame_4.setFrameShape(QFrame.NoFrame)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.frame_4)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalSpacer_3 = QSpacerItem(754, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_3)

        self.cb_x_axis = QComboBox(self.frame_4)
        self.cb_x_axis.setObjectName(u"cb_x_axis")
        self.cb_x_axis.setMinimumSize(QSize(150, 0))

        self.horizontalLayout_4.addWidget(self.cb_x_axis)

        self.horizontalSpacer_4 = QSpacerItem(754, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_4)


        self.verticalLayout_4.addWidget(self.frame_4)


        self.horizontalLayout_5.addWidget(self.frame_3)

        self.splitter_2.addWidget(self.frame_5)

        self.horizontalLayout_2.addWidget(self.splitter_2)

        self.splitter.addWidget(self.frame_8)

        self.horizontalLayout_7.addWidget(self.splitter)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
#if QT_CONFIG(tooltip)
        self.open_folder_btn.setToolTip(QCoreApplication.translate("Form", u"Change data folder to show files", None))
#endif // QT_CONFIG(tooltip)
        self.open_folder_btn.setText(QCoreApplication.translate("Form", u"Change Folder", None))
        self.sort_by_name_cb.setText(QCoreApplication.translate("Form", u"sort by Name", None))
        self.pb_refresh.setText(QCoreApplication.translate("Form", u"Refresh", None))
#if QT_CONFIG(tooltip)
        self.listWidget.setToolTip(QCoreApplication.translate("Form", u"file in bold font has integration result saved", None))
#endif // QT_CONFIG(tooltip)
        self.peak_cal_chb.setText(QCoreApplication.translate("Form", u"Peak Integration", None))
        self.show_para_chb.setText(QCoreApplication.translate("Form", u"show integration parameter", None))
#if QT_CONFIG(tooltip)
        self.copy_btn.setToolTip(QCoreApplication.translate("Form", u"copy table to clipboard", None))
#endif // QT_CONFIG(tooltip)
        self.copy_btn.setText(QCoreApplication.translate("Form", u"Copy to Clipboard", None))
        self.save_int_btn.setText(QCoreApplication.translate("Form", u"Save Integration", None))
        self.legend_cb.setText(QCoreApplication.translate("Form", u"Show Legend", None))
        self.show_raw_cb.setText(QCoreApplication.translate("Form", u"Show raw data\n"
"plot", None))
        self.show_sm_cb.setText(QCoreApplication.translate("Form", u"Show smoothed\n"
"curve", None))
        self.derivative_cb.setText(QCoreApplication.translate("Form", u"Show 1st & 2nd\n"
"Derivative plot", None))
        self.idex_rb.setText(QCoreApplication.translate("Form", u"IDEX integration", None))
        self.scipy_rb.setText(QCoreApplication.translate("Form", u"SciPy", None))
        self.manual_rb.setText(QCoreApplication.translate("Form", u"Manual", None))
        self.label_16.setText(QCoreApplication.translate("Form", u"Integration parameters:", None))
        self.label.setText(QCoreApplication.translate("Form", u"SG_window size", None))
        self.sg_win_size_le.setText(QCoreApplication.translate("Form", u"21", None))
        self.label_10.setText(QCoreApplication.translate("Form", u"spacing:", None))
        self.smooth_spacing_le.setText(QCoreApplication.translate("Form", u"0.1", None))
        self.label_14.setText(QCoreApplication.translate("Form", u"slope:", None))
        self.slope_threshold_le.setText(QCoreApplication.translate("Form", u"0.001", None))
        self.label_15.setText(QCoreApplication.translate("Form", u"curve:", None))
        self.curve_threshold_le.setText(QCoreApplication.translate("Form", u"0.1", None))
        self.label_17.setText(QCoreApplication.translate("Form", u"finding peak range:", None))
        self.low_time_le.setText(QCoreApplication.translate("Form", u"0", None))
        self.label_19.setText(QCoreApplication.translate("Form", u"to", None))
        self.inte_para_btn.setText(QCoreApplication.translate("Form", u"Set", None))
    # retranslateUi

