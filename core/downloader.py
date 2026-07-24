import os
import glob
from yt_dlp import YoutubeDL

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOWNLOAD_FOLDER = os.path.join(BASE_DIR, "downloads")

os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)


class TwitterDownloader:

    def download(self, url):

        before = set(glob.glob(os.path.join(DOWNLOAD_FOLDER, "*")))

        options = {
            "format": "best",
            "outtmpl": os.path.join(DOWNLOAD_FOLDER, "%(id)s.%(ext)s"),
            "restrictfilenames": True,
            "noplaylist": True
        }

        with YoutubeDL(options) as ydl:
            ydl.download([url])

        after = set(glob.glob(os.path.join(DOWNLOAD_FOLDER, "*")))

        new_files = list(after - before)

        if not new_files:
            raise Exception("Download gagal.")

        return new_files[0]