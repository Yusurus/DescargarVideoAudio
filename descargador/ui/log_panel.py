"""Registro de actividad."""

from datetime import datetime

import customtkinter as ctk


class LogPanel(ctk.CTkTextbox):
    def __init__(self, master):
        super().__init__(master, height=90, state="disabled",
                         font=ctk.CTkFont(family="monospace", size=12))

    def add(self, message: str):
        self.configure(state="normal")
        self.insert("end", f"[{datetime.now():%H:%M:%S}] {message}\n")
        self.see("end")
        self.configure(state="disabled")
