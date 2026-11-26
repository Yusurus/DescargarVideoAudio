"""Miniatura, título y datos del contenido analizado."""

import io
import urllib.request

import customtkinter as ctk
from PIL import Image

from .theme import MUTED, Card, format_duration

THUMB_SIZE = (192, 108)


def fetch_thumbnail(address: str) -> Image.Image:
    """Descarga la miniatura (bloquea: llamar desde un hilo secundario)."""
    with urllib.request.urlopen(address, timeout=10) as response:
        image = Image.open(io.BytesIO(response.read()))
        image.load()
    return image


class InfoCard(Card):
    def __init__(self, master):
        super().__init__(master)
        self.grid_columnconfigure(1, weight=1)
        self.thumb = ctk.CTkLabel(self, text="Sin vista previa", width=THUMB_SIZE[0],
                                  height=THUMB_SIZE[1], text_color=MUTED,
                                  fg_color=("gray80", "gray25"), corner_radius=8)
        self.thumb.grid(row=0, column=0, rowspan=2, padx=12, pady=12)
        self.title_label = ctk.CTkLabel(self, text="Analiza un enlace para empezar",
                                        font=ctk.CTkFont(size=15, weight="bold"),
                                        wraplength=460, justify="left", anchor="w")
        self.title_label.grid(row=0, column=1, sticky="sw", padx=(0, 12))
        self.meta_label = ctk.CTkLabel(self, text="", text_color=MUTED, anchor="w")
        self.meta_label.grid(row=1, column=1, sticky="nw", padx=(0, 12), pady=(4, 0))
        # Imagen transparente: CustomTkinter no borra una imagen al asignar None.
        self.empty = ctk.CTkImage(Image.new("RGBA", THUMB_SIZE), size=THUMB_SIZE)

    def show(self, info):
        extra = (f"{info['count']} videos" if info["type"] == "playlist"
                 else format_duration(info["duration"]))
        self.title_label.configure(text=info["title"])
        self.meta_label.configure(text="  ·  ".join(filter(None, [info["uploader"], extra])))
        self.thumb.configure(image=self.empty, text="Sin vista previa", compound="center")

    def show_thumbnail(self, image: Image.Image):
        self.thumb.configure(image=ctk.CTkImage(image, size=THUMB_SIZE), text="")
