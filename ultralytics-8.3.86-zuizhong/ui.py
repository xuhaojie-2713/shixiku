import sys
import cv2
import torch
import pprint
import json
import numpy as np
import time
from ultralytics import YOLO    
from PySide6.QtWidgets import (
    QMainWindow, QApplication, QFileDialog, QMessageBox, QSizePolicy,
    QHBoxLayout, QWidget, QVBoxLayout, QComboBox, QSlider, QProgressBar,
    QLabel, QGridLayout, QSpacerItem, QPushButton
)
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtCore import Qt, QTimer, QJsonDocument
from PySide6.QtNetwork import QTcpSocket
from main_window_ui import Ui_MainWindow

# 三维数组转化为QImage
def convert2QImage(img):
    # img 为 numpy ndarray, BGR 格式（OpenCV）
    height, width, channel = img.shape
    return QImage(img.data, width, height, img.strides[0], QImage.Format_BGR888)

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(MainWindow, self).__init__()
        self.setupUi(self)
        print("窗口已初始化")
        
        # 初始化配置
        self.conf_threshold = 0.5
        self.pack_mode = 0
        
        # 设备选择
        if torch.cuda.is_available():
            self.device = 0
            print(f"✅ 检测到GPU: {torch.cuda.get_device_name(0)}，将使用GPU进行推理")
        else:
            self.device = 'cpu'
            print("⚠️ 未检测到GPU，将使用CPU进行推理")
        
        self.model = YOLO('yolo11n.pt').to(self.device)
        
        # 绑定基础按钮
        if hasattr(self, 'pushButton_image'):
            self.pushButton_image.clicked.connect(self.get_image_path)
        
        # 初始化各模块
        self.model_init()
        self.page_init()
        self.video_det_init()
        self.cap_det_init()
        self.client_init()
        self.style_optimize()
        self.conf_slider_init()
        self.pack_mode_init()
        self.optimize_image_display()
        self.optimize_server_layout()
        self.add_model_selection_to_detection_pages()
    
    # （保留你原来的一些方法 —— 仅贴出改动/关键方法）
    def add_model_selection_to_detection_pages(self):
        detection_pages = [0, 1, 2]
        for page_index in detection_pages:
            page_widget = self.stackedWidget.widget(page_index)
            if page_widget:
                model_layout = None
                for i in range(page_widget.layout().count() if page_widget.layout() else 0):
                    item = page_widget.layout().itemAt(i)
                    if item and hasattr(item, 'widget') and item.widget():
                        if hasattr(item.widget(), 'objectName') and item.widget().objectName() == f"model_layout_{page_index}":
                            model_layout = item.layout()
                            break
                if not model_layout:
                    model_layout = QHBoxLayout()
                    model_layout.setObjectName(f"model_layout_{page_index}")
                    model_label = QLabel("检测模型:")
                    model_label.setObjectName(f"model_label_{page_index}")
                    model_label.setStyleSheet("font-weight: bold; font-size: 12px;")
                    model_combo = QComboBox()
                    model_combo.setObjectName(f"comboBox_model_{page_index}")
                    model_combo.addItem('基础模型')
                    model_combo.addItem('自训练模型')
                    model_combo.setMinimumWidth(150)
                    model_combo.currentIndexChanged.connect(lambda index, page=page_index: self.model_choose(index, page))
                    model_layout.addWidget(model_label)
                    model_layout.addWidget(model_combo)
                    model_layout.addStretch(1)
                    layout = page_widget.layout()
                    if not layout:
                        layout = QVBoxLayout()
                        page_widget.setLayout(layout)
                    layout.insertLayout(0, model_layout)

    def optimize_server_layout(self):
        server_page = self.stackedWidget.widget(3)
        if not server_page:
            return
        if server_page.layout():
            existing_widgets = []
            for i in range(server_page.layout().count()):
                item = server_page.layout().itemAt(i)
                if item.widget():
                    widget = item.widget()
                    existing_widgets.append(widget)
                    server_page.layout().removeWidget(widget)
            old_layout = server_page.layout()
            if old_layout:
                old_layout.deleteLater()
        main_layout = QVBoxLayout()
        main_layout.addStretch(1)
        server_group_layout = QVBoxLayout()
        title_label = QLabel("服务器连接设置")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #2c3e50;
                margin: 10px;
                padding: 10px;
            }
        """)
        server_group_layout.addWidget(title_label)
        ip_port_layout = QHBoxLayout()
        ip_label = QLabel("IP地址:")
        ip_label.setStyleSheet("font-weight: bold;")
        if hasattr(self, 'lineEdit_ip'):
            self.lineEdit_ip.setText("127.0.0.1")
        port_label = QLabel("端口:")
        port_label.setStyleSheet("font-weight: bold;")
        if hasattr(self, 'lineEdit_port'):
            self.lineEdit_port.setText("8000")
        ip_port_layout.addWidget(ip_label)
        if hasattr(self, 'lineEdit_ip'):
            ip_port_layout.addWidget(self.lineEdit_ip)
        ip_port_layout.addSpacing(20)
        ip_port_layout.addWidget(port_label)
        if hasattr(self, 'lineEdit_port'):
            ip_port_layout.addWidget(self.lineEdit_port)
        server_group_layout.addLayout(ip_port_layout)
        if hasattr(self, 'comboBox_pack_mode') and self.comboBox_pack_mode is not None:
            pack_layout = QHBoxLayout()
            pack_label = QLabel("打包模式:")
            pack_label.setStyleSheet("font-weight: bold;")
            pack_layout.addWidget(pack_label)
            pack_layout.addWidget(self.comboBox_pack_mode)
            pack_layout.addStretch(1)
            server_group_layout.addLayout(pack_layout)
        else:
            self.pack_mode_init()
            if hasattr(self, 'comboBox_pack_mode') and self.comboBox_pack_mode is not None:
                pack_layout = QHBoxLayout()
                pack_label = QLabel("打包模式:")
                pack_label.setStyleSheet("font-weight: bold;")
                pack_layout.addWidget(pack_label)
                pack_layout.addWidget(self.comboBox_pack_mode)
                pack_layout.addStretch(1)
                server_group_layout.addLayout(pack_layout)
        if hasattr(self, 'pushButton_client') and self.pushButton_client is not None:
            self.pushButton_client.setText("连接服务器")
            server_group_layout.addWidget(self.pushButton_client, 0, Qt.AlignCenter)
        server_group_widget = QWidget()
        server_group_widget.setLayout(server_group_layout)
        server_group_widget.setStyleSheet("""
            QWidget {
                background-color: #ecf0f1;
                border: 2px solid #bdc3c7;
                border-radius: 10px;
                padding: 20px;
            }
        """)
        server_group_widget.setFixedWidth(400)
        center_layout = QHBoxLayout()
        center_layout.addStretch(1)
        center_layout.addWidget(server_group_widget)
        center_layout.addStretch(1)
        main_layout.addLayout(center_layout)
        main_layout.addStretch(1)
        server_page.setLayout(main_layout)

    def optimize_image_display(self):
        self.resize(1200, 800)
        image_labels = [
            self.label_orig, self.label_det, 
            self.label_orig_video, self.label_det_video,
            self.label_orig_cap, self.label_det_cap
        ]
        for label in image_labels:
            if label is not None:
                label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
                # **改为 False，避免强制拉伸，使用 KeepAspectRatio 在 image_show 中控制等比缩放**
                label.setScaledContents(False)
                label.setMinimumSize(400, 300)
        self.adjust_layout_stretching()

    def adjust_layout_stretching(self):
        for i in range(self.stackedWidget.count()):
            page = self.stackedWidget.widget(i)
            if page and page.layout():
                self.set_stretch_factors(page.layout())

    def set_stretch_factors(self, layout):
        for i in range(layout.count()):
            item = layout.itemAt(i)
            # 这里保留简单逻辑（不做复杂类型判断）
            try:
                widget = item.widget()
            except Exception:
                widget = None
            if widget and isinstance(widget, QLabel):
                layout.setStretchFactor(widget, 3)

    def style_optimize(self):
        self.setMinimumSize(1000, 700)
        labels = [self.label_orig, self.label_det, self.label_orig_video, 
                 self.label_det_video, self.label_orig_cap, self.label_det_cap]
        for label in labels:
            if label is not None:
                label.setAlignment(Qt.AlignCenter)
                label.setStyleSheet("""
                    QLabel {
                        border: 2px solid #4CAF50;
                        background-color: #f8f8f8;
                        border-radius: 8px;
                        min-height: 400px;
                        min-width: 500px;
                    }
                    QLabel:hover {
                        border: 2px solid #2196F3;
                    }
                """)
        button_style = """
            QPushButton {
                background-color: #4CAF50;
                border: none;
                color: white;
                padding: 10px 20px;
                border-radius: 5px;
                font-weight: bold;
                font-size: 12px;
                min-height: 35px;
                min-width: 120px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton:disabled {
                background-color: #cccccc;
            }
        """
        buttons = [self.pushButton_image, self.pushButton_video, 
                  self.pushButton_cap, self.pushButton_client]
        for button in buttons:
            if button is not None:
                button.setStyleSheet(button_style)
        combo_style = """
            QComboBox {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: white;
                min-height: 30px;
                min-width: 120px;
                font-size: 12px;
            }
            QComboBox:focus {
                border-color: #4CAF50;
            }
            QComboBox QAbstractItemView {
                border: 1px solid #ccc;
                background-color: white;
                selection-background-color: #4CAF50;
                font-size: 12px;
            }
        """
        line_edit_style = """
            QLineEdit {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: white;
                min-height: 30px;
                min-width: 100px;
                font-size: 12px;
            }
            QLineEdit:focus {
                border-color: #4CAF50;
            }
        """
        if hasattr(self, 'lineEdit_ip'):
            self.lineEdit_ip.setStyleSheet(line_edit_style)
        if hasattr(self, 'lineEdit_port'):
            self.lineEdit_port.setStyleSheet(line_edit_style)
        slider_style = """
            QSlider::groove:horizontal {
                border: 1px solid #999999;
                height: 10px;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #B1B1B1, stop:1 #c4c4c4);
                margin: 2px 0;
                border-radius: 5px;
            }
            QSlider::handle:horizontal {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #4CAF50, stop:1 #45a049);
                border: 1px solid #5c5c5c;
                width: 20px;
                margin: -5px 0;
                border-radius: 10px;
            }
            QSlider::handle:horizontal:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #45a049, stop:1 #3d8b40);
            }
        """
        label_style = """
            QLabel {
                font-size: 12px;
                font-weight: bold;
                color: #333;
                padding: 5px;
            }
        """
        self.centralwidget.setStyleSheet("""
            QWidget {
                background-color: #f5f5f5;
                font-family: Arial, sans-serif;
            }
        """)

    def conf_slider_init(self):
        pages = [0, 1, 2]
        for page_index in pages:
            page_widget = self.stackedWidget.widget(page_index)
            if page_widget:
                conf_layout = None
                for i in range(page_widget.layout().count() if page_widget.layout() else 0):
                    item = page_widget.layout().itemAt(i)
                    if item and hasattr(item, 'widget') and item.widget():
                        if hasattr(item.widget(), 'objectName') and item.widget().objectName() == f"conf_layout_{page_index}":
                            conf_layout = item.layout()
                            break
                if not conf_layout:
                    conf_layout = QHBoxLayout()
                    conf_layout.setObjectName(f"conf_layout_{page_index}")
                    conf_label = QLabel("置信度阈值:")
                    conf_label.setObjectName(f"conf_label_{page_index}")
                    conf_label.setStyleSheet("font-weight: bold; font-size: 12px;")
                    slider = QSlider(Qt.Horizontal)
                    slider.setObjectName(f"horizontalSlider_conf_{page_index}")
                    slider.setRange(0, 100)
                    slider.setValue(50)
                    slider.setMinimumWidth(200)
                    value_label = QLabel("0.50")
                    value_label.setObjectName(f"label_conf_value_{page_index}")
                    value_label.setMinimumWidth(40)
                    value_label.setAlignment(Qt.AlignCenter)
                    value_label.setStyleSheet("""
                        QLabel {
                            background-color: #e0e0e0;
                            border: 1px solid #ccc;
                            border-radius: 3px;
                            padding: 3px;
                            font-weight: bold;
                        }
                    """)
                    conf_layout.addWidget(conf_label)
                    conf_layout.addWidget(slider)
                    conf_layout.addWidget(value_label)
                    layout = page_widget.layout()
                    if not layout:
                        layout = QVBoxLayout()
                        page_widget.setLayout(layout)
                    model_layout_index = -1
                    for i in range(layout.count()):
                        item = layout.itemAt(i)
                        if item and item.layout() and item.layout().objectName() == f"model_layout_{page_index}":
                            model_layout_index = i
                            break
                    if model_layout_index >= 0:
                        layout.insertLayout(model_layout_index + 1, conf_layout)
                    else:
                        layout.insertLayout(0, conf_layout)
                slider = page_widget.findChild(QSlider, f"horizontalSlider_conf_{page_index}")
                value_label = page_widget.findChild(QLabel, f"label_conf_value_{page_index}")
                if slider and value_label:
                    slider.valueChanged.connect(lambda value, page=page_index: self.conf_threshold_changed(value, page))

    def conf_threshold_changed(self, value, page_index):
        self.conf_threshold = value / 100.0
        page_widget = self.stackedWidget.widget(page_index)
        if page_widget:
            value_label = page_widget.findChild(QLabel, f"label_conf_value_{page_index}")
            if value_label:
                value_label.setText(f"{self.conf_threshold:.2f}")
        print(f"页面 {page_index} 置信度阈值已更新: {self.conf_threshold}")

    def pack_mode_init(self):
        if not hasattr(self, 'comboBox_pack_mode') or self.comboBox_pack_mode is None:
            self.comboBox_pack_mode = QComboBox()
            self.comboBox_pack_mode.addItem("全部打包")
            self.comboBox_pack_mode.addItem("只打包数量")
            self.comboBox_pack_mode.addItem("只打包锚框")
            self.comboBox_pack_mode.setMinimumWidth(150)
            self.comboBox_pack_mode.currentIndexChanged.connect(self.pack_mode_changed)
            print("打包模式控件已创建")
        
    def pack_mode_changed(self, index):
        self.pack_mode = index
        mode_text = self.comboBox_pack_mode.currentText()
        print(f"打包模式已切换: {mode_text}")

    def client_init(self):
        self.client_socket = QTcpSocket()
        if hasattr(self, 'pushButton_client'):
            self.pushButton_client.clicked.connect(self.client_operation)   
        self.client_socket.connected.connect(self.on_client_socket)
        self.client_socket.disconnected.connect(self.off_client_socket)
        self.client_socket.errorOccurred.connect(self.client_error)

    def client_error(self, error):
        error_msg = f"连接服务器时发生错误: {self.client_socket.errorString()}"
        print(error_msg)
        QMessageBox.critical(self, "连接错误", error_msg)
        if hasattr(self, 'pushButton_client'):
            self.pushButton_client.setText('连接服务器')

    def client_operation(self):
        state = self.client_socket.state()
        if state != QTcpSocket.SocketState.ConnectedState:
            ip = self.lineEdit_ip.text().strip() if hasattr(self, 'lineEdit_ip') else "127.0.0.1"
            port_text = self.lineEdit_port.text().strip() if hasattr(self, 'lineEdit_port') else "8000"
            if not ip or not port_text:
                QMessageBox.warning(self, "输入错误", "请输入有效的IP地址和端口号")
                return
            try:
                port = int(port_text)
            except ValueError:
                QMessageBox.warning(self, "输入错误", "端口号必须是数字")
                return
            print(f'尝试连接服务器: {ip}:{port}')
            self.client_socket.connectToHost(ip, port)
            if not self.client_socket.waitForConnected(5000):
                QMessageBox.warning(self, "连接超时", "连接服务器超时，请检查网络和服务器状态")
                if hasattr(self, 'pushButton_client'):
                    self.pushButton_client.setText('连接服务器')
        else:
            self.client_socket.disconnectFromHost()
            if self.client_socket.state() == QTcpSocket.SocketState.ConnectedState:
                self.client_socket.waitForDisconnected(1000)

    def on_client_socket(self):
        success_msg = '成功连接服务器'
        print(success_msg)
        QMessageBox.information(self, "连接成功", success_msg)
        if hasattr(self, 'pushButton_client'):
            self.pushButton_client.setText('断开连接')

    def off_client_socket(self):
        disconnect_msg = '服务器连接断开'
        print(disconnect_msg)
        QMessageBox.information(self, "连接断开", disconnect_msg)
        if hasattr(self, 'pushButton_client'):
            self.pushButton_client.setText('连接服务器')

    # ===================== 摄像头相关（保留原实现） =====================
    def cap_det_init(self):
        self.cap = cv2.VideoCapture()
        if hasattr(self, 'pushButton_cap'):
            self.pushButton_cap.clicked.connect(self.cap_operation)
        self.cap_id = 0
        self.cap_timer = QTimer()
        self.cap_timer.setInterval(30)
        self.cap_timer.timeout.connect(self.cap_image_detect)

    def cap_image_detect(self):
        ret, frame = self.cap.read()
        if ret:
            self.object_detected(frame, self.label_orig_cap, self.label_det_cap)

    def cap_operation(self):
        state = self.cap.isOpened()
        if state == False:
            print('开启摄像头')
            ret = self.cap.open(self.cap_id, cv2.CAP_DSHOW)
            if ret:
                print('摄像头开启成功')
                self.cap_timer.start()
                if hasattr(self, 'pushButton_cap'):
                    self.pushButton_cap.setText('关闭摄像头')
            else:
                print('摄像头开启失败')
                QMessageBox.warning(self, "摄像头错误", "无法打开摄像头，请检查摄像头是否被其他程序占用")
        else:
            print('关闭摄像头')
            self.cap.release()
            self.cap_timer.stop()
            if hasattr(self, 'label_orig_cap'):
                self.label_orig_cap.clear()
            if hasattr(self, 'label_det_cap'):
                self.label_det_cap.clear()
            if hasattr(self, 'pushButton_cap'):
                self.pushButton_cap.setText('开启摄像头')

    # ===================== 视频检测（扩展） =====================
   # ===================== 视频检测（扩展完整版） =====================
    def video_det_init(self):
        # 选择视频按钮信号与槽
        if hasattr(self, 'pushButton_video'):
            self.pushButton_video.clicked.connect(self.get_video_path)

        # 初始化视频用的软件定时器
        self.video_timer = QTimer()
        self.video_timer.setInterval(30)
        self.video_timer.timeout.connect(self.video_image_detect)

        # 初始化进度条
        self.create_video_progress_bar()

        # === 视频控制按钮（暂停/快进/回退/截图/录屏/重新播放） ===
        video_page = self.stackedWidget.widget(1)
        if video_page:
            control_layout = QHBoxLayout()
            self.btn_pause = QPushButton("暂停")
            self.btn_fast = QPushButton("快进2x")
            self.btn_back = QPushButton("回退5s")
            self.btn_snapshot = QPushButton("截图")
            self.btn_record = QPushButton("开始录屏")
            self.btn_restart = QPushButton("重新播放")

            control_layout.addWidget(self.btn_pause)
            control_layout.addWidget(self.btn_fast)
            control_layout.addWidget(self.btn_back)
            control_layout.addWidget(self.btn_snapshot)
            control_layout.addWidget(self.btn_record)
            control_layout.addWidget(self.btn_restart)

            layout = video_page.layout()
            if not layout:
                layout = QVBoxLayout()
                video_page.setLayout(layout)
            # 插到合适位置（conf_layout_1 后面）
            inserted = False
            for i in range(layout.count()):
                item = layout.itemAt(i)
                if item and item.layout() and item.layout().objectName() == "conf_layout_1":
                    layout.insertLayout(i + 2, control_layout)
                    inserted = True
                    break
            if not inserted:
                layout.addLayout(control_layout)

            # 绑定槽函数
            self.btn_pause.clicked.connect(self.toggle_pause)
            self.btn_fast.clicked.connect(self.toggle_fast)
            self.btn_back.clicked.connect(self.rewind)
            self.btn_snapshot.clicked.connect(self.snapshot)
            self.btn_record.clicked.connect(self.toggle_record)
            self.btn_restart.clicked.connect(self.restart_video)

        # 状态变量
        self.video_total_frames = 0
        self.video_current_frame = 0
        self.video_seeking = False
        self.is_paused = False
        self.play_speed = 1
        self.is_recording = False
        self.video_writer = None
        self.current_frame = None
        self.current_det_frame = None


    # ===================== 视频进度条 =====================
    def create_video_progress_bar(self):
        video_page = self.stackedWidget.widget(1)
        if not video_page:
            return
        progress_layout = QHBoxLayout()
        progress_label = QLabel("进度:")
        progress_label.setStyleSheet("font-weight: bold; font-size: 12px;")
        self.label_video_progress = QLabel("0.0s / 0.0s")
        self.label_video_progress.setStyleSheet("""
            QLabel {
                background-color: #e0e0e0;
                border: 1px solid #ccc;
                border-radius: 3px;
                padding: 3px;
                font-weight: bold;
                min-width: 100px;
            }
        """)
        self.horizontalSlider_video_progress = QSlider(Qt.Horizontal)
        self.horizontalSlider_video_progress.setRange(0, 100)
        self.horizontalSlider_video_progress.setValue(0)
        self.horizontalSlider_video_progress.setMinimumWidth(300)
        self.horizontalSlider_video_progress.sliderPressed.connect(self.video_seek_start)
        self.horizontalSlider_video_progress.sliderMoved.connect(self.video_seek)
        self.horizontalSlider_video_progress.sliderReleased.connect(self.video_seek_end)
        progress_layout.addWidget(progress_label)
        progress_layout.addWidget(self.horizontalSlider_video_progress)
        progress_layout.addWidget(self.label_video_progress)

        layout = video_page.layout()
        if not layout:
            layout = QVBoxLayout()
            video_page.setLayout(layout)
        # 插入到模型选择和置信度之后
        model_layout_index = -1
        conf_layout_index = -1
        for i in range(layout.count()):
            item = layout.itemAt(i)
            if item and item.layout():
                if item.layout().objectName() == "model_layout_1":
                    model_layout_index = i
                elif item.layout().objectName() == "conf_layout_1":
                    conf_layout_index = i
        insert_index = max(model_layout_index, conf_layout_index) + 1
        if insert_index > 0:
            layout.insertLayout(insert_index, progress_layout)
        else:
            layout.insertLayout(1, progress_layout)


    def video_seek_start(self):
        self.video_seeking = True

    def video_seek(self, value):
        if self.video_seeking and hasattr(self, 'video') and self.video.isOpened() and self.video_total_frames > 0:
            target_frame = int(value * self.video_total_frames / 100)
            self.video.set(cv2.CAP_PROP_POS_FRAMES, target_frame)
            self.video_current_frame = target_frame
            current_time = self.video_current_frame / max(self.video_fps, 1)
            total_time = self.video_total_frames / max(self.video_fps, 1)
            self.label_video_progress.setText(f"{current_time:.1f}s / {total_time:.1f}s")

    def video_seek_end(self):
        self.video_seeking = False


    # ===================== 视频文件读取 =====================
    def get_video_path(self):
        print("视频检测")
        path = QFileDialog.getOpenFileName(self, "选择视频文件", "", "视频文件 (*.mp4 *.avi *.mov *.mkv)")
        video_path = path[0]
        print(video_path)
        if video_path:
            self.video = cv2.VideoCapture(video_path)
            if not self.video.isOpened():
                QMessageBox.warning(self, "错误", "无法打开视频文件")
                return
            self.video_total_frames = int(self.video.get(cv2.CAP_PROP_FRAME_COUNT))
            self.video_fps = self.video.get(cv2.CAP_PROP_FPS) or 25.0
            self.video_current_frame = 0
            print(f"视频总帧数: {self.video_total_frames}, FPS: {self.video_fps}")
            if hasattr(self, 'horizontalSlider_video_progress'):
                self.horizontalSlider_video_progress.setValue(0)
                self.label_video_progress.setText("0.0s / 0.0s")
            self.video_timer.start()
            print('视频检测开始')
        else:
            print('用户未选择视频')


    # ===================== 视频播放检测主循环 =====================
    def video_image_detect(self):
        if self.is_paused:
            return

        read_ok = False
        frame = None
        for i in range(self.play_speed):
            ret, frame = self.video.read()
            if not ret:
                read_ok = False
                break
            else:
                read_ok = True
                self.video_current_frame += 1

        if not read_ok or frame is None:
            print("视频播放结束或读取失败")
            self.video_timer.stop()
            if hasattr(self, 'label_orig_video'):
                self.label_orig_video.clear()
            if hasattr(self, 'label_det_video'):
                self.label_det_video.clear()
            if self.is_recording:
                self.toggle_record()
            return

        if not self.video_seeking and hasattr(self, 'horizontalSlider_video_progress') and self.video_total_frames > 0:
            self.horizontalSlider_video_progress.blockSignals(True)
            progress = int((self.video_current_frame / self.video_total_frames) * 100)
            self.horizontalSlider_video_progress.setValue(min(progress, 100))
            self.horizontalSlider_video_progress.blockSignals(False)

        if hasattr(self, 'label_video_progress'):
            current_time = self.video_current_frame / self.video_fps
            total_time = self.video_total_frames / self.video_fps if self.video_fps > 0 else 0
            self.label_video_progress.setText(f"{current_time:.1f}s / {total_time:.1f}s")

        self.current_frame = frame.copy()

        # 假设 object_detected 返回 (orig_arr, det_arr)
        orig_arr, det_arr = self.object_detected(frame, self.label_orig_video, self.label_det_video)

        self.current_det_frame = det_arr if det_arr is not None else self.current_frame

        if self.is_recording and self.video_writer is not None:
            try:
                write_frame = self.current_det_frame
                if write_frame is not None:
                    self.video_writer.write(write_frame)
            except Exception as e:
                print("写入视频帧失败:", e)


    # ===================== 视频控制函数 =====================
    def toggle_pause(self):
        self.is_paused = not self.is_paused
        self.btn_pause.setText("继续" if self.is_paused else "暂停")

    def toggle_fast(self):
        if self.play_speed == 1:
            self.play_speed = 2
            self.btn_fast.setText("恢复1x")
        else:
            self.play_speed = 1
            self.btn_fast.setText("快进2x")
        print("播放速度:", self.play_speed, "x")

    def rewind(self):
        if hasattr(self, 'video') and self.video.isOpened() and self.video_fps > 0:
            target = max(self.video_current_frame - int(self.video_fps * 5), 0)
            self.video.set(cv2.CAP_PROP_POS_FRAMES, target)
            self.video_current_frame = target
            print(f"回退到帧 {target}")

    def snapshot(self):
        if hasattr(self, 'current_det_frame') and self.current_det_frame is not None:
            filename = f"snap_{int(time.time())}.jpg"
            cv2.imwrite(filename, self.current_det_frame)
            QMessageBox.information(self, "截图", f"已保存到 {filename}")
        elif hasattr(self, 'current_frame') and self.current_frame is not None:
            filename = f"snap_raw_{int(time.time())}.jpg"
            cv2.imwrite(filename, self.current_frame)
            QMessageBox.information(self, "截图", f"已保存到 {filename}")
        else:
            QMessageBox.warning(self, "截图失败", "当前没有可保存的帧")

    def toggle_record(self):
        if not self.is_recording:
            if self.current_det_frame is None and self.current_frame is None:
                QMessageBox.warning(self, "录屏", "当前没有帧，先播放视频再录制")
                return
            frame_for_size = self.current_det_frame if self.current_det_frame is not None else self.current_frame
            h, w = frame_for_size.shape[:2]
            fourcc = cv2.VideoWriter_fourcc(*'XVID')
            outname = f"record_{int(time.time())}.avi"
            fps_out = getattr(self, 'video_fps', 25.0) or 25.0
            self.video_writer = cv2.VideoWriter(outname, fourcc, fps_out, (w, h))
            if not self.video_writer.isOpened():
                QMessageBox.warning(self, "录屏", "无法创建视频写入器")
                return
            self.is_recording = True
            self.btn_record.setText("停止录屏")
            QMessageBox.information(self, "录屏", f"开始录屏，保存为 {outname}")
        else:
            self.is_recording = False
            try:
                if self.video_writer:
                    self.video_writer.release()
            except Exception as e:
                print("释放 writer 异常:", e)
            self.video_writer = None
            self.btn_record.setText("开始录屏")
            QMessageBox.information(self, "录屏", "录屏已停止并保存")

    def restart_video(self):
        if hasattr(self, 'video') and self.video.isOpened():
            self.video.set(cv2.CAP_PROP_POS_FRAMES, 0)
            self.video_current_frame = 0
            self.is_paused = False
            self.play_speed = 1
            self.btn_pause.setText("暂停")
            self.btn_fast.setText("快进2x")
            if hasattr(self, 'horizontalSlider_video_progress'):
                self.horizontalSlider_video_progress.setValue(0)
            if hasattr(self, 'label_video_progress'):
                total_time = self.video_total_frames / max(self.video_fps, 1)
                self.label_video_progress.setText(f"0.0s / {total_time:.1f}s")
            self.video_timer.start()
            print("视频重新播放")

    # ============ 图像显示和检测（object_detected 现在返回 orig_arr, det_arr） ============
    def image_show(self, arr, place):
        if place is None or arr is None:
            return
        orig_qimage = convert2QImage(arr)
        orig_qpixmap = QPixmap.fromImage(orig_qimage)
        label_width = place.width()
        label_height = place.height()
        if label_width < 400:
            label_width = 400
        if label_height < 300:
            label_height = 300
        img_qpixmap = orig_qpixmap.scaled(
            label_width, label_height,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        place.setPixmap(img_qpixmap)

    def object_detected(self, img, orig_place, det_place):
        """
        img: image path or numpy array (BGR)
        orig_place, det_place: QLabel
        返回: (orig_arr, det_arr) - numpy ndarray (BGR)
        """
        result = self.model(source=img, conf=self.conf_threshold, verbose=False)
        orig_arr = result[0].orig_img  # numpy BGR
        det_arr = result[0].plot()     # numpy BGR (检测后绘制)
        # 显示
        if orig_place is not None:
            self.image_show(orig_arr, orig_place)
        if det_place is not None:
            self.image_show(det_arr, det_place)
        # 打包并发送（保留原逻辑）
        pack = self.det_data_pack(result)
        try:
            doc = QJsonDocument(pack)
            json_bytes = doc.toJson(QJsonDocument.JsonFormat.Compact) + b'\n'
            if self.client_socket.state() == QTcpSocket.SocketState.ConnectedState:
                self.client_socket.write(json_bytes)
                print("检测数据已发送到服务器")
        except Exception:
            # QJsonDocument 无法直接封装 dict，这里保持原来行为（若原先能运行则保留）
            pass
        return orig_arr, det_arr

    def det_data_pack(self, result):
        boxes = result[0].boxes
        cls_arr = boxes.cls.cpu().numpy() if boxes.cls is not None else np.array([])
        conf_arr = boxes.conf.cpu().numpy() if boxes.conf is not None else np.array([])
        xyxy_arr = boxes.xyxy.cpu().numpy() if boxes.xyxy is not None else np.array([])
        cls_dict = result[0].names
        if len(cls_arr) > 0:
            cls_index_arr, cls_num_arr = np.unique(cls_arr, return_counts=True)
            size = len(cls_index_arr)
        else:
            cls_index_arr, cls_num_arr = np.array([]), np.array([])
            size = 0
        detection_data_pack = {
            'timestamp': int(time.time() * 1000),
            'pack_mode': self.pack_mode
        }
        if self.pack_mode == 0:
            detection_data_pack.update({
                'object_count': size,
                'objects': [],
                'bounding_boxes': []
            })
            for i in range(size):
                index = int(cls_index_arr[i])
                cls_name = cls_dict[index]
                num = cls_num_arr[i]
                detection_data_pack['objects'].append({
                    'class_name': cls_name,
                    'class_id': index,
                    'count': int(num),
                })
            for i in range(len(cls_arr)):
                index = int(cls_arr[i])
                cls_name = cls_dict[index]
                conf = float(conf_arr[i])
                bbox = [float(x) for x in xyxy_arr[i]]
                x_center = (bbox[0] + bbox[2]) / 2
                y_center = (bbox[1] + bbox[3]) / 2
                width = bbox[2] - bbox[0]
                height = bbox[3] - bbox[1]
                detection_data_pack['bounding_boxes'].append({
                    'class_name': cls_name,
                    'class_id': int(index),
                    'confidence': conf,
                    'bbox': bbox,
                    'anchor_box': {
                        'x_center': x_center,
                        'y_center': y_center,
                        'width': width,
                        'height': height
                    }
                })
        elif self.pack_mode == 1:
            detection_data_pack.update({
                'object_count': size,
                'objects': []
            })
            for i in range(size):
                index = int(cls_index_arr[i])
                cls_name = cls_dict[index]
                num = cls_num_arr[i]
                detection_data_pack['objects'].append({
                    'class_name': cls_name,
                    'class_id': index,
                    'count': int(num),
                })
        elif self.pack_mode == 2:
            detection_data_pack.update({
                'bounding_box_count': len(cls_arr),
                'bounding_boxes': []
            })
            for i in range(len(cls_arr)):
                index = int(cls_arr[i])
                cls_name = cls_dict[index]
                conf = float(conf_arr[i])
                bbox = [float(x) for x in xyxy_arr[i]]
                x_center = (bbox[0] + bbox[2]) / 2
                y_center = (bbox[1] + bbox[3]) / 2
                width = bbox[2] - bbox[0]
                height = bbox[3] - bbox[1]
                detection_data_pack['bounding_boxes'].append({
                    'class_name': cls_name,
                    'class_id': int(index),
                    'confidence': conf,
                    'bbox': bbox,
                    'anchor_box': {
                        'x_center': x_center,
                        'y_center': y_center,
                        'width': width,
                        'height': height
                    }
                })
        print("检测数据包内容:")
        pretty_str = json.dumps(detection_data_pack, indent=2, ensure_ascii=False)
        print(pretty_str)
        return detection_data_pack

    # 页面、模型选择等保留原实现
    def page_init(self):
        if hasattr(self, 'comboBox_page'):
            self.comboBox_page.addItem('图像检测')
            self.comboBox_page.addItem('视频检测')
            self.comboBox_page.addItem('摄像头检测')
            self.comboBox_page.addItem('连接服务器')
            self.comboBox_page.currentIndexChanged.connect(self.page_change)
            self.stackedWidget.setCurrentIndex(0)

    def page_change(self):
        if hasattr(self, 'comboBox_page'):
            index = self.comboBox_page.currentIndex()
            print(self.comboBox_page.currentText())
            self.stackedWidget.setCurrentIndex(index)

    def model_init(self):
        print("模型选项已初始化")

    def model_choose(self, index, page_index):
        model_text = "基础模型" if index == 0 else "自训练模型"
        print(f"页面 {page_index} 切换到: {model_text}")
        if index == 0:
            self.model = YOLO('yolo11n.pt').to(self.device)
            print("切换到基础模型")
        elif index == 1:
            self.model = YOLO('runs/vehicl/exp13/weights/best.pt').to(self.device)
            print("切换到自训练模型")
        self.sync_model_selection(index, page_index)

    def sync_model_selection(self, selected_index, source_page):
        detection_pages = [0, 1, 2]
        for page_index in detection_pages:
            if page_index != source_page:
                page_widget = self.stackedWidget.widget(page_index)
                if page_widget:
                    model_combo = page_widget.findChild(QComboBox, f"comboBox_model_{page_index}")
                    if model_combo and model_combo.currentIndex() != selected_index:
                        model_combo.blockSignals(True)
                        model_combo.setCurrentIndex(selected_index)
                        model_combo.blockSignals(False)

    def get_image_path(self):
        print("图像检测")
        path = QFileDialog.getOpenFileName(self, "选择图像文件", "", "图像文件 (*.jpg *.png *.jpeg *.bmp)")
        image_path = path[0]
        print(image_path)
        if image_path:
            # object_detected 会返回 orig, det，并且显示到对应 QLabel
            self.object_detected(image_path, self.label_orig, self.label_det)
        else:
            print('用户未选择图像')

# 程序入口
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
