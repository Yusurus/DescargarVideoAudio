"""Versión y actualización del motor de descarga (yt-dlp)."""

import subprocess
import sys
from importlib import metadata


def engine_version() -> str:
    """Versión instalada (refleja actualizaciones sin reiniciar)."""
    return metadata.version("yt-dlp")


def update_engine() -> str:
    """Actualiza yt-dlp con pip en el mismo entorno que ejecuta la aplicación."""
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", "-U", "yt-dlp[default]"],
        capture_output=True, text=True, timeout=300,
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "pip no pudo actualizar yt-dlp")
    return engine_version()
