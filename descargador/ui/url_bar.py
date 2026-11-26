"""Entrada del enlace."""

import customtkinter as ctk

from .theme import SECONDARY, Card


class UrlBar(Card):
    def __init__(self, master, on_analyze):
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        self.entry = ctk.CTkEntry(self, height=38,
                                  placeholder_text="Pega aquí el enlace del video o playlist")
        self.entry.grid(row=0, column=0, sticky="ew", padx=(12, 8), pady=12)
        self.entry.bind("<Return>", lambda _: on_analyze())
        ctk.CTkButton(self, text="Pegar", width=70, height=38, command=self.paste, **SECONDARY
                      ).grid(row=0, column=1, padx=(0, 8))
        self.button = ctk.CTkButton(self, text="Analizar", width=110, height=38,
                                    command=on_analyze)
        self.button.grid(row=0, column=2, padx=(0, 12))

    @property
    def url(self) -> str:
        return self.entry.get().strip()

    @property
    def busy(self) -> bool:
        return self.button.cget("state") == "disabled"

    def set_busy(self, busy: bool):
        self.button.configure(state="disabled" if busy else "normal",
                              text="Analizando..." if busy else "Analizar")

    def paste(self):
        try:
            text = self.clipboard_get().strip()
        except Exception:
            return  # Portapapeles vacío o sin texto
        self.entry.delete(0, "end")
        self.entry.insert(0, text)
