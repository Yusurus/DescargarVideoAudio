"""Tipo, calidad, playlist y carpeta de destino."""

from tkinter import filedialog, messagebox

import customtkinter as ctk

from ..config import AUDIO_FORMATS, DEFAULT_QUALITIES
from ..core.system import default_download_dir, open_folder
from .theme import SECONDARY, Card


class OptionsPanel(Card):
    def __init__(self, master):
        super().__init__(master)
        self.grid_columnconfigure(1, weight=1)
        self.video_qualities = DEFAULT_QUALITIES

        ctk.CTkLabel(self, text="Tipo").grid(row=0, column=0, sticky="w", padx=12, pady=(12, 6))
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.grid(row=0, column=1, sticky="w", pady=(12, 6))
        self.kind = ctk.CTkSegmentedButton(row, values=["Video", "Audio"],
                                           command=lambda _: self._refresh_qualities())
        self.kind.set("Video")
        self.kind.pack(side="left")
        self.quality_menu = ctk.CTkOptionMenu(row, width=170)
        self.quality_menu.pack(side="left", padx=12)
        self.playlist_switch = ctk.CTkSwitch(row, text="Playlist completa")
        self.playlist_switch.pack(side="left")
        self._refresh_qualities()

        ctk.CTkLabel(self, text="Carpeta").grid(row=1, column=0, sticky="w", padx=12, pady=(6, 12))
        folder_row = ctk.CTkFrame(self, fg_color="transparent")
        folder_row.grid(row=1, column=1, sticky="ew", padx=(0, 12), pady=(6, 12))
        folder_row.grid_columnconfigure(0, weight=1)
        self.folder_var = ctk.StringVar(value=default_download_dir())
        ctk.CTkEntry(folder_row, textvariable=self.folder_var).grid(row=0, column=0, sticky="ew")
        ctk.CTkButton(folder_row, text="Examinar", width=90, command=self._browse, **SECONDARY
                      ).grid(row=0, column=1, padx=(8, 0))
        ctk.CTkButton(folder_row, text="Abrir", width=70, command=self._open, **SECONDARY
                      ).grid(row=0, column=2, padx=(8, 0))

    @property
    def selection(self) -> dict:
        """Parámetros listos para VideoDownloader.start_download."""
        return {
            "folder": self.folder_var.get(),
            "audio": self.kind.get() == "Audio",
            "quality": self.quality_menu.get(),
            "playlist": bool(self.playlist_switch.get()),
        }

    def apply_info(self, info):
        self.video_qualities = info["qualities"]
        self._refresh_qualities()
        if info["type"] == "playlist":
            self.playlist_switch.select()
        else:
            self.playlist_switch.deselect()

    def _refresh_qualities(self):
        values = AUDIO_FORMATS if self.kind.get() == "Audio" else self.video_qualities
        self.quality_menu.configure(values=values)
        self.quality_menu.set(values[0])

    def _browse(self):
        folder = filedialog.askdirectory(initialdir=self.folder_var.get())
        if folder:
            self.folder_var.set(folder)

    def _open(self):
        try:
            open_folder(self.folder_var.get())
        except Exception as error:
            messagebox.showerror("Error", f"No se pudo abrir la carpeta:\n{error}")
