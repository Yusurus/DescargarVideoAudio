"""Construcción de las opciones de yt-dlp."""

from pathlib import Path
from typing import Any, Callable, Dict

from ..config import BEST


class YdlLogger:
    """Envía los avisos y errores de yt-dlp al registro de la aplicación."""

    def __init__(self, log: Callable[[str], None]):
        self.log = log

    def debug(self, message):
        pass

    def info(self, message):
        pass

    def warning(self, message):
        self.log(f"Aviso: {message}")

    def error(self, message):
        self.log(message)


def base_options(log: Callable[[str], None]) -> Dict[str, Any]:
    return {
        "logger": YdlLogger(log),
        "noprogress": True,
        "color": "never",
        # YouTube exige un motor JavaScript; por defecto yt-dlp solo busca deno.
        "js_runtimes": {"deno": {}, "node": {}},
    }


def download_options(folder: str, audio: bool, quality: str, playlist: bool,
                     ffmpeg: bool) -> Dict[str, Any]:
    """Opciones propias de una descarga (se suman a las base)."""
    name = "%(playlist_title)s/%(playlist_index)02d - %(title)s.%(ext)s" if playlist \
        else "%(title)s.%(ext)s"
    options = {
        "outtmpl": str(Path(folder) / name),
        "noplaylist": not playlist,
        # En playlists un video caído no detiene el resto.
        "ignoreerrors": "only_download" if playlist else False,
    }

    if audio:
        options["format"] = "bestaudio/best"
        if ffmpeg:
            options["postprocessors"] = [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": quality,
                "preferredquality": "192",
            }]
        return options

    limit = "" if quality == BEST else f"[height<={quality.rstrip('p')}]"
    if ffmpeg:
        options["format"] = f"bv*{limit}+ba/b{limit}"
        options["format_sort"] = ["res", "ext:mp4:m4a"]
        options["merge_output_format"] = "mp4/mkv"
    else:
        options["format"] = f"b{limit}"
    return options
