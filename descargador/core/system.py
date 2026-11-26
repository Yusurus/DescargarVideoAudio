"""Operaciones que dependen del sistema operativo."""

import os
import shutil
import subprocess
import sys
from pathlib import Path


def default_download_dir() -> str:
    """Carpeta de descargas del sistema (respeta ~/Descargas en Linux)."""
    if sys.platform.startswith("linux") and shutil.which("xdg-user-dir"):
        path = subprocess.run(["xdg-user-dir", "DOWNLOAD"], capture_output=True,
                              text=True).stdout.strip()
        if path:
            return path
    return str(Path.home() / "Downloads")


def open_folder(path: str):
    """Abre la carpeta en el explorador de archivos."""
    Path(path).mkdir(parents=True, exist_ok=True)
    if sys.platform.startswith("win"):
        os.startfile(path)
    else:
        subprocess.Popen(["open" if sys.platform == "darwin" else "xdg-open", path])


def has_ffmpeg() -> bool:
    return shutil.which("ffmpeg") is not None
