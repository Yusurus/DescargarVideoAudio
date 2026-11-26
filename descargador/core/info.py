"""Análisis de una URL sin descargarla."""

from typing import Any, Callable, Dict

import yt_dlp

from ..config import BEST, DEFAULT_QUALITIES
from .options import base_options


def get_video_info(url: str, log: Callable[[str], None]) -> Dict[str, Any]:
    """Devuelve la información de un video o playlist."""
    options = {**base_options(log), "extract_flat": "in_playlist"}
    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=False)

    result = {
        "title": info.get("title") or "Sin título",
        "uploader": info.get("uploader") or info.get("channel") or "Desconocido",
        "duration": info.get("duration"),
        "thumbnail": info.get("thumbnail"),
    }

    if "entries" in info:
        entries = [e for e in info["entries"] if e]
        thumbnails = (entries[0].get("thumbnails") if entries else None) or []
        result.update(type="playlist", count=len(entries), qualities=DEFAULT_QUALITIES,
                      thumbnail=result["thumbnail"] or (thumbnails[-1]["url"] if thumbnails else None))
    else:
        heights = {f["height"] for f in info.get("formats", [])
                   if f.get("height") and f.get("vcodec") != "none"}
        result.update(type="video",
                      qualities=[BEST] + [f"{h}p" for h in sorted(heights, reverse=True)])
    return result
