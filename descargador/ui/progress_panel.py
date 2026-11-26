"""Estado, barra de progreso y botones de descarga."""

import customtkinter as ctk

from .theme import SECONDARY, Card, format_duration


class ProgressPanel(Card):
    def __init__(self, master, on_download, on_cancel):
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        self.status_label = ctk.CTkLabel(self, text="Listo", anchor="w")
        self.status_label.grid(row=0, column=0, columnspan=2, sticky="ew", padx=12, pady=(8, 2))
        self.bar = ctk.CTkProgressBar(self, height=10)
        self.bar.set(0)
        self.bar.grid(row=1, column=0, columnspan=2, sticky="ew", padx=12)
        self.download_btn = ctk.CTkButton(self, text="Descargar", height=40, state="disabled",
                                          font=ctk.CTkFont(size=15, weight="bold"),
                                          command=on_download)
        self.download_btn.grid(row=2, column=0, sticky="ew", padx=12, pady=12)
        self.cancel_btn = ctk.CTkButton(self, text="Cancelar", width=110, height=40,
                                        state="disabled", command=on_cancel, **SECONDARY)
        self.cancel_btn.grid(row=2, column=1, padx=(0, 12))

    def set_status(self, text: str, fraction=None):
        self.status_label.configure(text=text)
        if fraction is not None:
            self.bar.set(fraction)

    def enable_download(self, enabled: bool):
        self.download_btn.configure(state="normal" if enabled else "disabled")

    def set_busy(self, busy: bool):
        self.enable_download(not busy)
        self.cancel_btn.configure(state="normal" if busy else "disabled")

    def show_progress(self, data: dict):
        text = f"{data['index']}/{data['count']}  ·  " if data["index"] and data["count"] else ""
        if data["fraction"] is None:
            text += f"{data['downloaded_mb']:.1f} MB"
        else:
            text += f"{data['fraction']:.0%}"
        text += f"  ·  {data['speed_mbps']:.1f} MB/s"
        if data["eta"]:
            text += f"  ·  quedan {format_duration(data['eta'])}"
        self.set_status(text, data["fraction"])
