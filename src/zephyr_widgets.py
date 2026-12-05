from PyQt6.QtWidgets import *
from PyQt6 import QtCore
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtCore import QRegularExpression, QObject, pyqtSignal, QThread
import os
import yt_dlp
import threading

from download_worker import DownloadWorker

class UrlInputWidget(QLineEdit):

    def __init__(self):
        super().__init__()

        self.error_msg = ""
        self.line_edit = QLineEdit()
        reg_expr = "" #"^https?:\/\/(?:www\.)?[-a-zA-Z0-9@:%._\+~#=]{1,256}\.[a-zA-Z0-9()]{1,63}\b(?:[-a-zA-Z0-9()@:%_\+.~#?&\/=]*)$"
        input_validator = QRegularExpressionValidator(
            QRegularExpression(reg_expr),  self.line_edit
        )
        self.line_edit.setValidator(input_validator)

    def has_error(self):
        return not len(self.error_msg) == 0

class OutputFolderInput(QLineEdit):

    def __init__(self):
        super().__init__()

        self.error_message = ""
        self.line_edit = QLineEdit()

    def validate_path(self, path):
        if os.path.exists(path):
            self.error_message = "Path does not exist"
            return False
        else:
            self.error_message = ""
            return True

    def has_error(self):
        return not len(self.error_message) == 0

    def set_error(self):
        self.error_message = "Test Error Message"

class FormWidget(QWidget):

    def __init__(self):
        super().__init__()

        layout = QFormLayout()
        self.setLayout(layout)

        self.url_input = UrlInputWidget()
        self.path_input = OutputFolderInput()

        self.url_error = QLabel("Error: ")
        self.url_error.setVisible(self.url_input.has_error())
        self.path_error = QLabel("Error: ")
        self.path_error.setVisible(self.path_input.has_error())

        btn = QPushButton("Test Input Validation")
        btn.clicked.connect(self.test)
        layout.addWidget(btn)

        layout.addRow("Url:", self.url_input)
        layout.addWidget(self.url_error)
        layout.addRow("Output Folder:", self.path_input)
        layout.addWidget(self.path_error)
        layout.addRow(btn)

    def test(self):
        self.path_input.set_error()
        if self.path_input.has_error():
            self.path_error.setVisible(True)

class ConsoleView(QPlainTextEdit):

    def __init__(self):
        super().__init__()
        self.setReadOnly(True)
        self.worker = DownloadWorker()
        self.worker.progress.connect(self.update_progress)
        self.url = "https://www.youtube.com/watch?v=lWDZeA_rfkg"

    def start_download(self):
        threading.Thread(target=self.worker.download, args=(self.url,), daemon=True).start()

    def update_progress(self, pct, filename):
        self.appendPlainText(f"Downloading: {filename}, ({pct:.1f}%)")