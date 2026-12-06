from PyQt6.QtWidgets import *
from yt_download import OutputFormat
from dl_options import DLOptions, default_options, default_ytdl_opts
from yt_download import VideoDL
from zephyr_widgets import FormWidget, ConsoleView, DownloadOptionsWidget

options = default_ytdl_opts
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
        download_btn.clicked.connect(console_view.start_download)

        print(options)
        temp = DownloadOptionsWidget(default_ytdl_opts)

        layout.addWidget(download_btn)
        layout.addWidget(temp)
        layout.addWidget(console_view)


        widget = QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)
        self.show()



