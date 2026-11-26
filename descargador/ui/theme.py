"""Estilos y utilidades de presentación."""

import customtkinter as ctk
from PIL import Image, ImageTk

from ..config import ICON_PATH

MUTED = ("gray40", "gray65")
SECONDARY = {"fg_color": "transparent", "border_width": 1,
             "text_color": ("gray10", "gray90")}


class Card(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, corner_radius=12)


def format_duration(seconds) -> str:
    if not seconds:
        return ""
    minutes, secs = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours}:{minutes:02d}:{secs:02d}" if hours else f"{minutes}:{secs:02d}"


def logo(size: int) -> ctk.CTkImage:
    return ctk.CTkImage(Image.open(ICON_PATH), size=(size, size))


def set_window_icon(window):
    """Icono de ventana en Windows, Linux y macOS."""
    if window.tk.call("tk", "windowingsystem") == "win32":
        window.iconbitmap(ICON_PATH)
    else:
        window.icon_image = ImageTk.PhotoImage(Image.open(ICON_PATH))  # evita que se libere
        window.iconphoto(True, window.icon_image)
