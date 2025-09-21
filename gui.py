#!/usr/bin/env python3
"""
ContextPacker GUI - 图形用户界面
使用PySide6构建的现代化桌面应用程序
"""

import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                               QHBoxLayout, QPushButton, QLabel, QRadioButton,
                               QTextEdit, QButtonGroup, QFileDialog, QMessageBox)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QIcon
from context_packer.scanner import scan_files
from context_packer.merger import merge_files


class PackerWorker(QThread):
    """文件打包工作线程"""

    # 定义信号
    progress = Signal(str)  # 进度信息
    finished = Signal(str)  # 完成信息
    error = Signal(str)     # 错误信息

    def __init__(self, input_dir, output_file, output_format):
        super().__init__()
        self.input_dir = input_dir
        self.output_file = output_file
        self.output_format = output_format

    def run(self):
        """在后台线程中执行打包任务"""
        try:
            self.progress.emit("开始扫描文件...")

            # 扫描文件
            file_paths = scan_files(self.input_dir)

            if not file_paths:
                self.error.emit("在指定目录中没有找到任何支持的文件")
                return

            self.progress.emit(f"找到 {len(file_paths)} 个文件，开始合并...")

            # 合并文件
            merged_content = merge_files(file_paths, self.output_format, self.input_dir)

            self.progress.emit("正在写入文件...")

            # 写入文件
            with open(self.output_file, 'w', encoding='utf-8') as f:
                f.write(merged_content)

            self.finished.emit(f"成功! 已将 {len(file_paths)} 个文件打包到: {self.output_file}")

        except Exception as e:
            self.error.emit(f"打包过程中发生错误: {str(e)}")


class MainWindow(QMainWindow):
    """ContextPacker主窗口"""

    def __init__(self):
        super().__init__()
        self.selected_folder = None
        self.worker = None
        self.init_ui()

    def init_ui(self):
        """初始化用户界面"""
        # 设置窗口标题和大小
        self.setWindowTitle("ContextPacker")
        self.setGeometry(100, 100, 600, 500)

        # 设置窗口图标
        if os.path.exists('icon.png'):
            self.setWindowIcon(QIcon('icon.png'))

        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 创建主布局
        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        # 1. 文件夹选择区域
        folder_layout = QHBoxLayout()
        self.select_folder_btn = QPushButton("选择文件夹")
        self.folder_label = QLabel("未选择文件夹")
        self.folder_label.setStyleSheet("color: gray; font-style: italic;")

        folder_layout.addWidget(self.select_folder_btn)
        folder_layout.addWidget(self.folder_label, 1)  # 1表示拉伸因子
        main_layout.addLayout(folder_layout)

        # 2. 输出格式选择区域
        format_layout = QHBoxLayout()
        format_label = QLabel("输出格式:")

        # 创建单选按钮组
        self.format_group = QButtonGroup()
        self.md_radio = QRadioButton("Markdown (.md)")
        self.txt_radio = QRadioButton("纯文本 (.txt)")
        self.json_radio = QRadioButton("JSON (.json)")

        # 默认选择Markdown
        self.md_radio.setChecked(True)

        # 添加到按钮组
        self.format_group.addButton(self.md_radio, 0)
        self.format_group.addButton(self.txt_radio, 1)
        self.format_group.addButton(self.json_radio, 2)

        format_layout.addWidget(format_label)
        format_layout.addWidget(self.md_radio)
        format_layout.addWidget(self.txt_radio)
        format_layout.addWidget(self.json_radio)
        format_layout.addStretch()  # 添加弹性空间
        main_layout.addLayout(format_layout)

        # 3. 打包按钮
        self.pack_btn = QPushButton("开始打包文件")
        self.pack_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px;
                font-size: 14px;
                font-weight: bold;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:disabled {
                background-color: #cccccc;
                color: #666666;
            }
        """)
        main_layout.addWidget(self.pack_btn)

        # 4. 日志/状态显示区域
        log_label = QLabel("操作日志:")
        main_layout.addWidget(log_label)

        self.log_text = QTextEdit()
        self.log_text.setReadOnly(True)
        self.log_text.setMaximumHeight(200)
        self.log_text.setPlainText("准备就绪，请选择要打包的文件夹...")
        main_layout.addWidget(self.log_text)

        # 连接信号和槽
        self.select_folder_btn.clicked.connect(self.select_folder)
        self.pack_btn.clicked.connect(self.pack_files)

    def select_folder(self):
        """选择要打包的文件夹"""
        folder = QFileDialog.getExistingDirectory(
            self,
            "选择要打包的文件夹",
            "",
            QFileDialog.ShowDirsOnly | QFileDialog.DontResolveSymlinks
        )

        if folder:
            self.selected_folder = folder
            self.folder_label.setText(folder)
            self.folder_label.setStyleSheet("color: black; font-style: normal;")
            self.log_text.append(f"已选择文件夹: {folder}")

    def get_selected_format(self):
        """获取选中的输出格式"""
        if self.md_radio.isChecked():
            return 'md'
        elif self.txt_radio.isChecked():
            return 'txt'
        elif self.json_radio.isChecked():
            return 'json'
        return 'md'  # 默认值

    def pack_files(self):
        """打包文件的主要处理方法"""
        # 检查是否选择了文件夹
        if not self.selected_folder:
            self.log_text.append("错误: 请先选择要打包的文件夹")
            return

        # 获取输出格式
        output_format = self.get_selected_format()

        # 获取文件扩展名
        format_extensions = {
            'md': '.md',
            'txt': '.txt',
            'json': '.json'
        }
        ext = format_extensions.get(output_format, '.txt')

        # 选择保存位置
        save_path, _ = QFileDialog.getSaveFileName(
            self,
            "保存打包文件",
            f"context_package{ext}",
            f"文件 (*{ext})"
        )

        if not save_path:
            return  # 用户取消了保存

        # 禁用打包按钮，防止重复点击
        self.pack_btn.setEnabled(False)
        self.pack_btn.setText("正在打包...")

        # 创建并启动工作线程
        self.worker = PackerWorker(self.selected_folder, save_path, output_format)

        # 连接信号
        self.worker.progress.connect(self.on_progress)
        self.worker.finished.connect(self.on_finished)
        self.worker.error.connect(self.on_error)

        # 启动线程
        self.worker.start()

    def on_progress(self, message):
        """处理进度信息"""
        self.log_text.append(message)

    def on_finished(self, message):
        """处理完成信息"""
        self.log_text.append(message)
        self.log_text.append(f"输出格式: {self.get_selected_format().upper()}")

        # 重新启用打包按钮
        self.pack_btn.setEnabled(True)
        self.pack_btn.setText("开始打包文件")

        # 清理工作线程
        self.worker = None

    def on_error(self, error_message):
        """处理错误信息"""
        self.log_text.append(f"错误: {error_message}")
        QMessageBox.critical(self, "错误", f"打包过程中发生错误:\n{error_message}")

        # 重新启用打包按钮
        self.pack_btn.setEnabled(True)
        self.pack_btn.setText("开始打包文件")

        # 清理工作线程
        self.worker = None


def main():
    """启动GUI应用程序"""
    app = QApplication(sys.argv)
    
    # 创建主窗口
    window = MainWindow()
    window.show()
    
    # 运行应用程序
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
