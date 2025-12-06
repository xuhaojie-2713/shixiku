# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QStackedWidget, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(940, 670)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page = QWidget()
        self.page.setObjectName(u"page")
        self.page.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.verticalLayout_2 = QVBoxLayout(self.page)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_orig = QLabel(self.page)
        self.label_orig.setObjectName(u"label_orig")
        self.label_orig.setStyleSheet(u"background-color: rgb(170, 255, 255);")

        self.horizontalLayout.addWidget(self.label_orig)

        self.label_det = QLabel(self.page)
        self.label_det.setObjectName(u"label_det")
        self.label_det.setStyleSheet(u"background-color: rgb(170, 255, 255);")

        self.horizontalLayout.addWidget(self.label_det)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.pushButton_image = QPushButton(self.page)
        self.pushButton_image.setObjectName(u"pushButton_image")

        self.verticalLayout_2.addWidget(self.pushButton_image)

        self.stackedWidget.addWidget(self.page)
        self.page_2 = QWidget()
        self.page_2.setObjectName(u"page_2")
        self.verticalLayout_3 = QVBoxLayout(self.page_2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_orig_video = QLabel(self.page_2)
        self.label_orig_video.setObjectName(u"label_orig_video")
        self.label_orig_video.setStyleSheet(u"background-color: rgb(255, 255, 0);")

        self.horizontalLayout_2.addWidget(self.label_orig_video)

        self.label_det_video = QLabel(self.page_2)
        self.label_det_video.setObjectName(u"label_det_video")
        self.label_det_video.setStyleSheet(u"background-color: rgb(255, 255, 0);")

        self.horizontalLayout_2.addWidget(self.label_det_video)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)

        self.pushButton_video = QPushButton(self.page_2)
        self.pushButton_video.setObjectName(u"pushButton_video")

        self.verticalLayout_3.addWidget(self.pushButton_video)

        self.stackedWidget.addWidget(self.page_2)
        self.page_3 = QWidget()
        self.page_3.setObjectName(u"page_3")
        self.verticalLayout_4 = QVBoxLayout(self.page_3)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_orig_cap = QLabel(self.page_3)
        self.label_orig_cap.setObjectName(u"label_orig_cap")
        self.label_orig_cap.setStyleSheet(u"background-color: rgb(0, 170, 255);")

        self.horizontalLayout_3.addWidget(self.label_orig_cap)

        self.label_det_cap = QLabel(self.page_3)
        self.label_det_cap.setObjectName(u"label_det_cap")
        self.label_det_cap.setStyleSheet(u"background-color: rgb(0, 170, 255);")

        self.horizontalLayout_3.addWidget(self.label_det_cap)


        self.verticalLayout_4.addLayout(self.horizontalLayout_3)

        self.pushButton_cap = QPushButton(self.page_3)
        self.pushButton_cap.setObjectName(u"pushButton_cap")

        self.verticalLayout_4.addWidget(self.pushButton_cap)

        self.stackedWidget.addWidget(self.page_3)
        self.page_4 = QWidget()
        self.page_4.setObjectName(u"page_4")
        self.pushButton_client = QPushButton(self.page_4)
        self.pushButton_client.setObjectName(u"pushButton_client")
        self.pushButton_client.setGeometry(QRect(370, 400, 161, 101))
        self.layoutWidget = QWidget(self.page_4)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(380, 220, 134, 48))
        self.verticalLayout_5 = QVBoxLayout(self.layoutWidget)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.lineEdit_ip = QLineEdit(self.layoutWidget)
        self.lineEdit_ip.setObjectName(u"lineEdit_ip")

        self.verticalLayout_5.addWidget(self.lineEdit_ip, 0, Qt.AlignmentFlag.AlignHCenter)

        self.lineEdit_port = QLineEdit(self.layoutWidget)
        self.lineEdit_port.setObjectName(u"lineEdit_port")

        self.verticalLayout_5.addWidget(self.lineEdit_port)

        self.stackedWidget.addWidget(self.page_4)

        self.verticalLayout.addWidget(self.stackedWidget)

        self.comboBox_page = QComboBox(self.centralwidget)
        self.comboBox_page.setObjectName(u"comboBox_page")

        self.verticalLayout.addWidget(self.comboBox_page)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 940, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label_orig.setText("")
        self.label_det.setText("")
        self.pushButton_image.setText(QCoreApplication.translate("MainWindow", u"\u56fe\u50cf\u68c0\u6d4b", None))
        self.label_orig_video.setText("")
        self.label_det_video.setText("")
        self.pushButton_video.setText(QCoreApplication.translate("MainWindow", u"\u89c6\u9891\u68c0\u6d4b", None))
        self.label_orig_cap.setText("")
        self.label_det_cap.setText("")
        self.pushButton_cap.setText(QCoreApplication.translate("MainWindow", u"\u5f00\u542f\u6444\u50cf\u5934", None))
        self.pushButton_client.setText(QCoreApplication.translate("MainWindow", u"\u8fde\u63a5\u670d\u52a1\u5668", None))
    # retranslateUi

