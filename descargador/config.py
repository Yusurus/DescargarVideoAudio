"""Constantes compartidas."""

from pathlib import Path

APP_TITLE = "Descargador de video y audio"
ICON_PATH = Path(__file__).resolve().parent.parent / "assets" / "icono.ico"

BEST = "Mejor disponible"
DEFAULT_QUALITIES = [BEST, "1080p", "720p", "480p"]
AUDIO_FORMATS = ["mp3", "m4a"]
