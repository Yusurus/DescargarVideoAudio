"""Descarga en un hilo aparte, con progreso y cancelación."""

import threading
from pathlib import Path
from typing import Any, Callable, Dict

import yt_dlp
from yt_dlp.utils import DownloadCancelled

from .options import base_options, download_options
from .system import has_ffmpeg


class VideoDownloader:
    """Los callbacks se llaman desde hilos secundarios."""

    def __init__(self, progress_callback: Callable[[str, Any], None],
                 log_callback: Callable[[str], None]):
        self.progress_callback = progress_callback
        self.log = log_callback
        self.is_downloading = False
        self._cancel = threading.Event()

    def start_download(self, url: str, folder: str, audio: bool, quality: str,
                       playlist: bool) -> bool:
        if self.is_downloading:
            return False
        self.is_downloading = True
        self._cancel.clear()
        threading.Thread(target=self._download, daemon=True,
                         args=(url, folder, audio, quality, playlist)).start()
        return True

    def cancel_download(self):
        """Detiene la descarga en el siguiente aviso de progreso."""
        if self.is_downloading:
            self.log("Cancelando descarga...")
            self._cancel.set()

    def _download(self, url, folder, audio, quality, playlist):
        try:
            Path(folder).mkdir(parents=True, exist_ok=True)
            self.log(f"Descargando {url} ({'audio' if audio else 'video'}, {quality}) en {folder}")
            ffmpeg = has_ffmpeg()
            if not ffmpeg:
                self.log("Aviso: ffmpeg no está instalado; la calidad y el formato quedan limitados.")
            options = {
                **base_options(self.log),
                **download_options(folder, audio, quality, playlist, ffmpeg),
                "progress_hooks": [self._progress_hook],
                "postprocessor_hooks": [self._postprocessor_hook],
            }
            with yt_dlp.YoutubeDL(options) as ydl:
                failed = ydl.download([url])
            if failed:
                raise RuntimeError("Uno o más elementos fallaron. Revisa el registro.")
            self.progress_callback("completed", folder)
        except DownloadCancelled:
            self.progress_callback("cancelled", None)
        except Exception as error:
            self.progress_callback("error", str(error))
        finally:
            self.is_downloading = False

    def _check_cancel(self):
        if self._cancel.is_set():
            raise DownloadCancelled()

    def _progress_hook(self, data: Dict):
        self._check_cancel()
        if data["status"] != "downloading":
            return
        total = data.get("total_bytes") or data.get("total_bytes_estimate")
        downloaded = data.get("downloaded_bytes") or 0
        info = data.get("info_dict", {})
        self.progress_callback("progress", {
            "fraction": min(downloaded / total, 1.0) if total else None,
            "downloaded_mb": downloaded / 1024 ** 2,
            "speed_mbps": (data.get("speed") or 0) / 1024 ** 2,
            "eta": data.get("eta"),
            "index": info.get("playlist_index"),
            "count": info.get("n_entries"),
        })

    def _postprocessor_hook(self, data: Dict):
        self._check_cancel()
        if data["status"] == "started":
            self.progress_callback("processing", None)
