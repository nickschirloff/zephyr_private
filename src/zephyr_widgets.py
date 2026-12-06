from PyQt6.QtWidgets import *
from PyQt6 import QtCore
from PyQt6.QtGui import QRegularExpressionValidator
from PyQt6.QtCore import QRegularExpression, QObject, pyqtSignal, QThread
import os
import yt_dlp
import threading
from yt_download import OutputFormat

from dl_options import DownloadOptions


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


class DownloadOptionsWidget(QWidget):

    def __init__(self, options: DownloadOptions):
        super().__init__()
        self.options = options

        layout = QGridLayout()
        # x, y, xspan, yspan
        layout.addWidget(_OutputTypeSelect(self.update_options), 1, 1, 2, 1)
        layout.addWidget(_PlaylistCheckbox(self.toggle_option), 2, 1, 2, 1)

        self.setLayout(layout)

    def update_options(self, key: DownloadOptions, value: str):
        self.options[key] = value
        print(self.options)

    def toggle_option(self, key):
        val = self.options[key]
        self.update_options(key, not val)

class _OutputTypeSelect(QComboBox):

    def __init__(self, update_opts):
        super().__init__()
        self.update_opts = update_opts
        self.currentIndex = 0
        for member in OutputFormat:
            self.addItem(member.name)
        self.currentIndexChanged.connect(self.activated)

    def activated(self, idx):
        self.currentIndex = idx
        self.update_opts("audio_format", OutputFormat[self.get_active_format()].value)

    def get_active_format(self):
        return self.itemText(self.currentIndex)

class _PlaylistCheckbox(QCheckBox):

    def __init__(self, toggle_option):
        super().__init__(text="Is Playlist")
        self.toggle_option = toggle_option

    def on_state_change(self):
        self.toggle_option("noplaylist")

    
    

    