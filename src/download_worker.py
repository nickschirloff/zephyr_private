from PyQt6.QtCore import QObject, pyqtSignal
import yt_dlp

class DownloadWorker(QObject):
    progress = pyqtSignal(float, str)

    def __init__(self):
        super().__init__()

    def download(self, url):
        def hook(d):
            status = d["status"]
            if status == "downloading":
                pct = d.get('downloaded_bytes', 0) / d.get('total_bytes', 1) * 100
                self.progress.emit(pct, d.get("filename", ""))

        ytdl_opts = {
            "progress_hooks": [hook]
        }

        with yt_dlp.YoutubeDL(ytdl_opts) as ydl:
            ydl.download([url])