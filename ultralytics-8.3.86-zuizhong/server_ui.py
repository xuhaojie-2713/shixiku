# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'server.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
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
from PySide6.QtWidgets import (QApplication, QComboBox, QGroupBox, QHBoxLayout,
    QLabel, QMainWindow, QMenuBar, QProgressBar,
    QPushButton, QSizePolicy, QSlider, QSpacerItem,
    QStatusBar, QTextEdit, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(950, 650)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout_main = QHBoxLayout(self.centralwidget)
        self.horizontalLayout_main.setObjectName(u"horizontalLayout_main")
        self.verticalLayout_left = QVBoxLayout()
        self.verticalLayout_left.setObjectName(u"verticalLayout_left")
        self.groupBox_network = QGroupBox(self.centralwidget)
        self.groupBox_network.setObjectName(u"groupBox_network")
        self.vboxLayout = QVBoxLayout(self.groupBox_network)
        self.vboxLayout.setObjectName(u"vboxLayout")
        self.pushButton_listen = QPushButton(self.groupBox_network)
        self.pushButton_listen.setObjectName(u"pushButton_listen")

        self.vboxLayout.addWidget(self.pushButton_listen)

        self.pushButton_clear = QPushButton(self.groupBox_network)
        self.pushButton_clear.setObjectName(u"pushButton_clear")

        self.vboxLayout.addWidget(self.pushButton_clear)


        self.verticalLayout_left.addWidget(self.groupBox_network)

        self.groupBox_data = QGroupBox(self.centralwidget)
        self.groupBox_data.setObjectName(u"groupBox_data")
        self.vboxLayout1 = QVBoxLayout(self.groupBox_data)
        self.vboxLayout1.setObjectName(u"vboxLayout1")
        self.label_pack = QLabel(self.groupBox_data)
        self.label_pack.setObjectName(u"label_pack")

        self.vboxLayout1.addWidget(self.label_pack)

        self.comboBox_pack = QComboBox(self.groupBox_data)
        self.comboBox_pack.addItem("")
        self.comboBox_pack.addItem("")
        self.comboBox_pack.addItem("")
        self.comboBox_pack.setObjectName(u"comboBox_pack")

        self.vboxLayout1.addWidget(self.comboBox_pack)

        self.hboxLayout = QHBoxLayout()
        self.hboxLayout.setObjectName(u"hboxLayout")
        self.horizontalSlider_conf = QSlider(self.groupBox_data)
        self.horizontalSlider_conf.setObjectName(u"horizontalSlider_conf")
        self.horizontalSlider_conf.setOrientation(Qt.Horizontal)

        self.hboxLayout.addWidget(self.horizontalSlider_conf)

        self.label_conf_value = QLabel(self.groupBox_data)
        self.label_conf_value.setObjectName(u"label_conf_value")

        self.hboxLayout.addWidget(self.label_conf_value)


        self.vboxLayout1.addLayout(self.hboxLayout)


        self.verticalLayout_left.addWidget(self.groupBox_data)

        self.groupBox_video = QGroupBox(self.centralwidget)
        self.groupBox_video.setObjectName(u"groupBox_video")
        self.vboxLayout2 = QVBoxLayout(self.groupBox_video)
        self.vboxLayout2.setObjectName(u"vboxLayout2")
        self.progressBar_video = QProgressBar(self.groupBox_video)
        self.progressBar_video.setObjectName(u"progressBar_video")

        self.vboxLayout2.addWidget(self.progressBar_video)

        self.horizontalSlider_video_progress = QSlider(self.groupBox_video)
        self.horizontalSlider_video_progress.setObjectName(u"horizontalSlider_video_progress")
        self.horizontalSlider_video_progress.setOrientation(Qt.Horizontal)

        self.vboxLayout2.addWidget(self.horizontalSlider_video_progress)


        self.verticalLayout_left.addWidget(self.groupBox_video)

        self.groupBox_theme = QGroupBox(self.centralwidget)
        self.groupBox_theme.setObjectName(u"groupBox_theme")
        self.vboxLayout3 = QVBoxLayout(self.groupBox_theme)
        self.vboxLayout3.setObjectName(u"vboxLayout3")
        self.pushButton_theme = QPushButton(self.groupBox_theme)
        self.pushButton_theme.setObjectName(u"pushButton_theme")

        self.vboxLayout3.addWidget(self.pushButton_theme)


        self.verticalLayout_left.addWidget(self.groupBox_theme)

        self.verticalSpacer_left = QSpacerItem(20, 200, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_left.addItem(self.verticalSpacer_left)


        self.horizontalLayout_main.addLayout(self.verticalLayout_left)

        self.textEdit = QTextEdit(self.centralwidget)
        self.textEdit.setObjectName(u"textEdit")

        self.horizontalLayout_main.addWidget(self.textEdit)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"YOLO Server", None))
        self.groupBox_network.setTitle(QCoreApplication.translate("MainWindow", u"\u7f51\u7edc\u63a7\u5236", None))
        self.pushButton_listen.setText(QCoreApplication.translate("MainWindow", u"\u76d1\u542c\u5ba2\u6237\u7aef", None))
        self.pushButton_clear.setText(QCoreApplication.translate("MainWindow", u"\u6e05\u7a7a\u63a5\u6536\u533a", None))
        self.groupBox_data.setTitle(QCoreApplication.translate("MainWindow", u"\u6570\u636e\u63a7\u5236", None))
        self.label_pack.setText(QCoreApplication.translate("MainWindow", u"\u5bfc\u51fa\u683c\u5f0f:", None))
        self.comboBox_pack.setItemText(0, QCoreApplication.translate("MainWindow", u"JSON", None))
        self.comboBox_pack.setItemText(1, QCoreApplication.translate("MainWindow", u"XML", None))
        self.comboBox_pack.setItemText(2, QCoreApplication.translate("MainWindow", u"RAW", None))

        self.label_conf_value.setText(QCoreApplication.translate("MainWindow", u"0.50", None))
        self.groupBox_video.setTitle(QCoreApplication.translate("MainWindow", u"\u89c6\u9891\u8fdb\u5ea6", None))
        self.groupBox_theme.setTitle(QCoreApplication.translate("MainWindow", u"\u5916\u89c2\u8bbe\u7f6e", None))
        self.pushButton_theme.setText(QCoreApplication.translate("MainWindow", u"\u5207\u6362\u4e3b\u9898", None))
        self.textEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u63a5\u6536\u5230\u7684\u5ba2\u6237\u7aef\u6570\u636e\u5c06\u5728\u6b64\u663e\u793a...", None))
    # retranslateUi

