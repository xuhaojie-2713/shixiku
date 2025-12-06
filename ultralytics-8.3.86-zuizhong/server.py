#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YOLO 检测服务端（TCP-JSON）
集成客户端连接提示 + 数据接收 + 导出功能
"""

import sys
import os
import json
import time

from PySide6.QtWidgets import (
    QMainWindow, QApplication, QMessageBox, QFileDialog, QTextEdit, QWidget,
    QHBoxLayout, QVBoxLayout, QPushButton, QComboBox, QSlider, QLabel,
    QProgressBar, QStatusBar
)
from PySide6.QtNetwork import QTcpServer, QTcpSocket
from PySide6.QtCore import Qt

from PySide6.QtGui import QAction
# ------------------------------------------------------------------
#  若 designer 生成的 ui 不存在，先给空壳
# ------------------------------------------------------------------
try:
    from server_ui import Ui_MainWindow
except ImportError:
    class Ui_MainWindow:
        def setupUi(self, win: QMainWindow):
            win.resize(950, 650)
            central = QWidget(win)
            win.setCentralWidget(central)
            lay = QHBoxLayout(central)
            # 左侧控制
            left = QWidget()
            v = QVBoxLayout(left)
            self.pushButton_listen = QPushButton("监听客户端")
            self.pushButton_clear = QPushButton("清空接收区")
            self.comboBox_pack = QComboBox()
            self.comboBox_pack.addItems(["JSON", "XML", "RAW"])
            self.horizontalSlider_conf = QSlider(Qt.Horizontal)
            self.horizontalSlider_conf.setRange(0, 100)
            self.horizontalSlider_conf.setValue(50)
            self.label_conf_value = QLabel("0.50")
            self.progressBar_video = QProgressBar()
            self.horizontalSlider_video_progress = QSlider(Qt.Horizontal)
            self.pushButton_theme = QPushButton("切换主题")
            self.textEdit = QTextEdit()
            for w in (self.pushButton_listen, self.pushButton_clear, self.comboBox_pack,
                      self.horizontalSlider_conf, self.label_conf_value,
                      self.progressBar_video, self.horizontalSlider_video_progress,
                      self.pushButton_theme, self.textEdit):
                v.addWidget(w)
            lay.addWidget(left)
            lay.addWidget(self.textEdit, stretch=1)
            win.setStatusBar(QStatusBar())


# ------------------------------------------------------------------
#  主窗口
# ------------------------------------------------------------------
class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("YOLO Server")
        self._init_menu()
        self._init_style()

        # 网络
        self.server: QTcpServer | None = None
        self.clients: list[QTcpSocket] = []
        self.received_history: list[dict] = []

        # 绑定
        self.pushButton_listen.clicked.connect(self.toggle_listen)
        self.pushButton_clear.clicked.connect(self.log_clear)
        self.pushButton_theme.clicked.connect(self.cycle_theme)

        # 滑块只读
        self.horizontalSlider_conf.setEnabled(False)
        self.horizontalSlider_video_progress.setEnabled(False)

        # 状态栏
        self.statusBar().showMessage("就绪")

    # ----------  菜单栏  ----------
    def _init_menu(self):
        menubar = self.menuBar()
        file_menu = menubar.addMenu("文件(&F)")
        file_menu.addAction("导出记录", self.export_data, "Ctrl+S")
        file_menu.addSeparator()
        file_menu.addAction("退出", self.close, "Ctrl+Q")
        theme_menu = menubar.addMenu("主题(&T)")
        for name, file in [("浅色", "style_light.qss"),
                           ("深色", "style_dark.qss"),
                           ("蓝紫", "style.qss")]:
            act = QAction(name, self)
            act.triggered.connect(lambda _, f=file: self.load_theme(f))
            theme_menu.addAction(act)

    # ----------  样式  ----------
    def _init_style(self):
        for f in ("style.qss", "style_dark.qss", "style_light.qss"):
            if os.path.exists(f):
                self.load_theme(f)
                break

    def load_theme(self, file: str):
        try:
            with open(file, encoding="utf-8") as fh:
                self.setStyleSheet(fh.read())
        except Exception as e:
            QMessageBox.warning(self, "主题", f"加载失败：{e}")

    def cycle_theme(self):
        names = ["style_light.qss", "style_dark.qss", "style.qss"]
        current = getattr(self, "_theme_idx", 0)
        current = (current + 1) % len(names)
        self._theme_idx = current
        self.load_theme(names[current])

    # ----------  监听 / 停止 ----------
    def toggle_listen(self):
        if self.server and self.server.isListening():
            self.server.close()
            self.pushButton_listen.setText("开始监听")
            self.log("已停止监听")
        else:
            port = 8000
            self.server = QTcpServer(self)
            ok = self.server.listen(port=port)
            if not ok:
                QMessageBox.critical(self, "监听失败", f"端口 {port} 被占用")
                return
            self.server.newConnection.connect(self.on_new_client)
            self.pushButton_listen.setText("停止监听")
            self.log(f"✅ 开始在端口 {port} 监听")

    # ----------  新客户端 ----------
    def on_new_client(self):
        while self.server.hasPendingConnections():
            client = self.server.nextPendingConnection()
            self.init_listen_client(client)

    # ----------  已连接客户端处理 ----------
    def init_listen_client(self, client: QTcpSocket):
        ip, port = client.peerAddress().toString(), client.peerPort()
        print(f'客户端已连接：{ip}:{port}')
        QMessageBox.information(self, '消息', f'客户端已连接：{ip}:{port}')
        self.clients.append(client)
        client.readyRead.connect(lambda: self.receive_client_data(client))
        client.disconnected.connect(lambda: self.on_client_disconnected(client))
        self.log(f"客户端接入：{ip}:{port}")

    # ----------  接收数据 + 解析 ----------
    def receive_client_data(self, client: QTcpSocket):
        while client.canReadLine():
            line = client.readLine().data().decode().strip()
            if not line:
                continue
            self.log(f"原始报文：{line}")
            try:
                obj = json.loads(line)
            except Exception as e:
                self.log(f"❌ JSON 解析失败：{e}")
                continue
            self.received_history.append(obj)
            self.parse_and_print(obj)

    def parse_and_print(self, obj: dict):
        try:
            # 🌟 美化打印 JSON
            pretty_str = json.dumps(obj, indent=2, ensure_ascii=False)
            self.log("接收到完整数据包:\n" + pretty_str + "\n", preformat=True)

            # 物体数量
            if "objects" in obj:
                self.log(f"物体数量: {len(obj['objects'])}")
                for num_dict in obj["objects"]:
                    class_id = num_dict.get("class_id")
                    class_name = num_dict.get("class_name")
                    class_num = num_dict.get("count")
                    self.log(f"类别ID={class_id}, 名称={class_name}, 数量={class_num}")

            # 锚框信息
            if "bounding_boxes" in obj:
                for d in obj["bounding_boxes"]:
                    bbox = d.get("bbox")
                    anchor = d.get("anchor_box")
                    self.log(
                        f"框 {d.get('class_name')}  "
                        f"置信 {d.get('confidence'):.3f}  "
                        f"bbox={bbox}  "
                        f"anchor_box={anchor}"
                    )

        except Exception as e:
            self.log(f"❌ 解析异常: {e}")

    # ----------  断开 ----------
    def on_client_disconnected(self, client: QTcpSocket):
        ip, port = client.peerAddress().toString(), client.peerPort()
        if client in self.clients:
            self.clients.remove(client)
        client.deleteLater()
        self.log(f"客户端断开：{ip}:{port}")

    # ----------  日志 ----------
    def log(self, msg: str, preformat: bool = False):
        """
        记录日志到 QTextEdit
        :param msg: 日志内容
        :param preformat: 是否保留换行和缩进
        """
        t = time.strftime("%H:%M:%S")

        if preformat:
            # <pre> 会保持缩进和换行
            html_msg = f"<pre>[{t}] {msg}</pre>"
            self.textEdit.append(html_msg)
        else:
            # 默认：普通单行日志
            self.textEdit.append(f"[{t}] {msg}")

        # 自动滚动到底部
        self.textEdit.verticalScrollBar().setValue(
            self.textEdit.verticalScrollBar().maximum()
        )

    def log_clear(self):
        self.textEdit.clear()
        self.received_history.clear()

    # ----------  导出 (JSON/XML/RAW) ----------
    def export_data(self):
        fmt = self.comboBox_pack.currentText()

        if fmt == "JSON":
            suffix, ftype = "json", "JSON Files (*.json)"
        elif fmt == "XML":
            suffix, ftype = "xml", "XML Files (*.xml)"
        else:
            suffix, ftype = "txt", "Text Files (*.txt)"

        path, _ = QFileDialog.getSaveFileName(
            self,
            "导出记录",
            f"server_log_{int(time.time())}.{suffix}",
            ftype,
        )
        if not path:
            return

        try:
            if fmt == "JSON":
                with open(path, "w", encoding="utf-8") as f:
                    json.dump(self.received_history, f, ensure_ascii=False, indent=2)
            elif fmt == "XML":
                from xml.etree.ElementTree import Element, SubElement, tostring
                from xml.dom import minidom

                root = Element("records")
                for item in self.received_history:
                    rec = SubElement(root, "record")
                    for k, v in item.items():
                        e = SubElement(rec, k)
                        e.text = str(v)

                xml_str = minidom.parseString(tostring(root)).toprettyxml(indent="  ")
                with open(path, "w", encoding="utf-8") as f:
                    f.write(xml_str)
            else:  # RAW
                with open(path, "w", encoding="utf-8") as f:
                    for item in self.received_history:
                        f.write(str(item) + "\n")

            self.log(f"✅ 已导出 {len(self.received_history)} 条记录到 {path} ({fmt})")
        except Exception as e:
            QMessageBox.critical(self, "导出失败", str(e))

# ------------------------------------------------------------------
#  main
# ------------------------------------------------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
