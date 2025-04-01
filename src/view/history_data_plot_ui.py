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
    QFrame, QHBoxLayout, QLineEdit, QListWidget,
    QListWidgetItem, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(1172, 742)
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
        self.horizontalLayout_2 = QHBoxLayout(Form)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.sidebar = QFrame(Form)
        self.sidebar.setObjectName(u"sidebar")
        self.sidebar.setMinimumSize(QSize(350, 0))
        self.sidebar.setMaximumSize(QSize(350, 16777215))
        self.sidebar.setFrameShape(QFrame.StyledPanel)
        self.sidebar.setFrameShadow(QFrame.Plain)
        self.verticalLayout_3 = QVBoxLayout(self.sidebar)
        self.verticalLayout_3.setSpacing(5)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(5, 0, 5, 0)
        self.frame_2 = QFrame(self.sidebar)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.open_folder_btn = QPushButton(self.frame_2)
        self.open_folder_btn.setObjectName(u"open_folder_btn")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.open_folder_btn.sizePolicy().hasHeightForWidth())
        self.open_folder_btn.setSizePolicy(sizePolicy)
        self.open_folder_btn.setMinimumSize(QSize(77, 50))
        self.open_folder_btn.setMaximumSize(QSize(200, 50))
        self.open_folder_btn.setBaseSize(QSize(100, 0))

        self.horizontalLayout.addWidget(self.open_folder_btn)

        self.sort_by_name_cb = QCheckBox(self.frame_2)
        self.sort_by_name_cb.setObjectName(u"sort_by_name_cb")
        self.sort_by_name_cb.setMaximumSize(QSize(100, 16777215))
        self.sort_by_name_cb.setChecked(False)

        self.horizontalLayout.addWidget(self.sort_by_name_cb)


        self.verticalLayout_3.addWidget(self.frame_2)

        self.frame_15 = QFrame(self.sidebar)
        self.frame_15.setObjectName(u"frame_15")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.frame_15.sizePolicy().hasHeightForWidth())
        self.frame_15.setSizePolicy(sizePolicy1)
        self.frame_15.setMinimumSize(QSize(0, 35))
        self.frame_15.setMaximumSize(QSize(16777215, 35))
        self.frame_15.setFrameShape(QFrame.StyledPanel)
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


        self.verticalLayout_3.addWidget(self.frame_15)

        self.listWidget = QListWidget(self.sidebar)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        self.listWidget.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.listWidget.setSelectionMode(QAbstractItemView.ExtendedSelection)

        self.verticalLayout_3.addWidget(self.listWidget)


        self.horizontalLayout_2.addWidget(self.sidebar)

        self.line = QFrame(Form)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.VLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.horizontalLayout_2.addWidget(self.line)

        self.frame = QFrame(Form)
        self.frame.setObjectName(u"frame")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy4)
        self.frame.setMinimumSize(QSize(150, 0))
        self.frame.setMaximumSize(QSize(150, 16777215))
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_8 = QVBoxLayout(self.frame)
        self.verticalLayout_8.setSpacing(0)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.frame_7 = QFrame(self.frame)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setMinimumSize(QSize(0, 50))
        self.frame_7.setMaximumSize(QSize(16777215, 50))
        self.frame_7.setFrameShape(QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.legend_cb = QCheckBox(self.frame_7)
        self.legend_cb.setObjectName(u"legend_cb")
        font1 = QFont()
        font1.setPointSize(12)
        self.legend_cb.setFont(font1)
        self.legend_cb.setChecked(True)

        self.horizontalLayout_3.addWidget(self.legend_cb)


        self.verticalLayout_8.addWidget(self.frame_7)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_8.addItem(self.verticalSpacer)

        self.cb_y_axis = QComboBox(self.frame)
        self.cb_y_axis.setObjectName(u"cb_y_axis")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.cb_y_axis.sizePolicy().hasHeightForWidth())
        self.cb_y_axis.setSizePolicy(sizePolicy5)

        self.verticalLayout_8.addWidget(self.cb_y_axis)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_8.addItem(self.verticalSpacer_2)


        self.horizontalLayout_2.addWidget(self.frame)

        self.frame_5 = QFrame(Form)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.frame_3 = QFrame(self.frame_5)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)
        self.verticalLayout_4 = QVBoxLayout(self.frame_3)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.frame_6 = QFrame(self.frame_3)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.StyledPanel)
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
        self.frame_4.setFrameShape(QFrame.StyledPanel)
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


        self.horizontalLayout_2.addWidget(self.frame_5)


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
        self.legend_cb.setText(QCoreApplication.translate("Form", u"Show Legend", None))
    # retranslateUi

