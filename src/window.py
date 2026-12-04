from PyQt6.QtWidgets import *
from pathlib import Path
from yt_download import OutputFormat
from dl_options import DLOptions, default_options
from yt_download import VideoDL
from zephyr_widgets import FormWidget, ConsoleView

options = default_options
class FilePathInput(QLineEdit):

    def __init__(self):
        super().__init__()

    def isValidFilePath(self):
        try:
            path = Path(self.text())
        except:
            return False
        
        if path.exists():
            return True
        else:
            return False


class OutputFileDirectory(FilePathInput):

    def __init__(self):
        super().__init__()
        self.default_path = "./output/"

class DownloadWidget(QWidget):

    has_link_error = False
    has_output_folder_error = False

    def __init__(self):
        super().__init__()

        #has_error

        layout = QVBoxLayout()

        link_input = QLineEdit()
        link_error_label = QLabel("Error with Link")
        link_error_label.setStyleSheet("color: red")
        layout.addWidget(link_input)
        layout.addWidget(link_error_label)

        output_folder_input = FilePathInput()
        output_folder_error_label = QLabel("Error with output directory")
        output_folder_error_label.setStyleSheet("color: red")
        layout.addWidget(output_folder_input)
        layout.addWidget(output_folder_error_label)

        self.setLayout(layout)



class Window(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zephyr")
        self.resize(650,800)

        layout = QVBoxLayout()

        form = FormWidget()
        layout.addWidget(form)

        download_btn = QPushButton("Download")
        console_view = ConsoleView()
        console_view.start_log("console")
        download_btn.clicked.connect(console_view.start)

        layout.addWidget(download_btn)
        layout.addWidget(console_view)


        combo = QComboBox()
        for member in OutputFormat:
            combo.addItem(member.name)
        #layout.addWidget(combo)

        self.check = QCheckBox(text="test")
        self.check.stateChanged.connect(self.onStateChanged)
        #layout.addWidget(self.check)



        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)
        self.show()

    def download_vid(self):
        temp = VideoDL(options)
        temp.download("https://www.youtube.com/watch?v=5FV8sHNUTAI")
        print("done")

    def onStateChanged(self):
        if self.check.isChecked():
            options["noplaylist"] = True
            self.check.setText("Checked")
        else:
            self.check.setText("Unchecked")
            options["noplaylist"] = False

        print(options)


class InputsWidget(QWidget):

    def __init__(self):
        super().__init__()
        self.is_valid_url = False
        self.is_valid_path = False

        layout = QVBoxLayout()

        url_edit = QLineEdit()
        url_edit_label = QLabel("Video Link")
        layout.addWidget(url_edit_label)
        layout.addWidget(url_edit)

        output_folder_edit = QLineEdit()
        output_folder_label = QLabel("Output Folder")
        layout.addWidget(output_folder_label)
        layout.addWidget(output_folder_edit)

        self.setLayout(layout)

    def on_submit(self):
        self.is_valid_output_folder("")

    def is_valid_output_folder(self, path):
        try:
            path2 = Path(path)

            if path2.exists():
                self.is_valid_path = True
            else:
                self.is_valid_path = False
                return "Invalid path"
        except:
            self.is_valid_path = False

class OutputFolderInput(QLineEdit):

    def __init__(self):
        super().__init__()

        self.error_message = ""
        self.error_message_label = QLabel(self.error_message)
        

