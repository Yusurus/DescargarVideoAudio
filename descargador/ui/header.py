"""Cabecera: logo, versión del motor y tema."""

import customtkinter as ctk

from .theme import MUTED, SECONDARY, logo


class Header(ctk.CTkFrame):
    def __init__(self, master, version: str, on_update):
        super().__init__(master, fg_color="transparent")
        self.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(self, text="  Descargador", image=logo(40), compound="left",
                     font=ctk.CTkFont(size=24, weight="bold")).grid(row=0, column=0, sticky="w")
        self.version_label = ctk.CTkLabel(self, text_color=MUTED)
        self.version_label.grid(row=0, column=1, padx=8)
        self.update_btn = ctk.CTkButton(self, text="Actualizar motor", width=130,
                                        command=on_update, **SECONDARY)
        self.update_btn.grid(row=0, column=2, padx=(0, 8))
        ctk.CTkButton(self, text="Tema", width=70, command=self.toggle_theme, **SECONDARY
                      ).grid(row=0, column=3)
        self.set_version(version)

    def set_version(self, version: str):
        self.version_label.configure(text=f"yt-dlp {version}")

    def set_updating(self, updating: bool):
        self.update_btn.configure(state="disabled" if updating else "normal",
                                  text="Actualizando..." if updating else "Actualizar motor")

    def toggle_theme(self):
        ctk.set_appearance_mode("light" if ctk.get_appearance_mode() == "Dark" else "dark")
