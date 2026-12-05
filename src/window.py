from PyQt6.QtWidgets import *
from yt_download import OutputFormat
from dl_options import DLOptions, default_options
from yt_download import VideoDL
from zephyr_widgets import FormWidget, ConsoleView

options = default_options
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
        # console_view.start_log("console")
        download_btn.clicked.connect(console_view.start_download)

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


