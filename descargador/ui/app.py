"""Ventana principal: une los paneles con la lógica."""

from tkinter import messagebox

import customtkinter as ctk

from ..config import APP_TITLE
from ..core.downloader import VideoDownloader
from ..core.info import get_video_info
from ..core.updater import engine_version, update_engine
from .header import Header
from .info_card import InfoCard, fetch_thumbnail
from .log_panel import LogPanel
from .options_panel import OptionsPanel
from .progress_panel import ProgressPanel
from .tasks import TaskQueue
from .theme import set_window_icon
from .url_bar import UrlBar


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("760x680")
        self.minsize(680, 620)
        set_window_icon(self)

        self.tasks = TaskQueue(self)
        self.downloader = VideoDownloader(
            progress_callback=lambda status, data: self.tasks.post(self.on_progress, status, data),
            log_callback=self.post_log,
        )
        self.analyzed_url = None

        self.header = Header(self, engine_version(), on_update=self.update_engine)
        self.url_bar = UrlBar(self, on_analyze=self.analyze)
        self.info_card = InfoCard(self)
        self.options = OptionsPanel(self)
        self.progress = ProgressPanel(self, on_download=self.download,
                                      on_cancel=self.downloader.cancel_download)
        self.log_panel = LogPanel(self)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(5, weight=1)
        panels = (self.header, self.url_bar, self.info_card, self.options,
                  self.progress, self.log_panel)
        for row, panel in enumerate(panels):
            panel.grid(row=row, column=0, sticky="nsew", padx=20,
                       pady=(16 if row == 0 else 6, 16 if row == 5 else 6))

        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def post_log(self, message: str):
        """Seguro desde cualquier hilo."""
        self.tasks.post(self.log_panel.add, message)

    # ---------- Análisis ----------

    def analyze(self):
        url = self.url_bar.url
        if not url or self.url_bar.busy:
            return
        self.url_bar.set_busy(True)
        self.progress.enable_download(False)
        self.progress.set_status("Obteniendo información...")
        self.tasks.run(lambda: get_video_info(url, self.post_log),
                       lambda info: self.show_info(url, info),
                       self.show_analysis_error)

    def show_info(self, url, info):
        self.analyzed_url = url
        self.url_bar.set_busy(False)
        self.info_card.show(info)
        self.options.apply_info(info)
        if info["thumbnail"]:
            self.tasks.run(lambda: fetch_thumbnail(info["thumbnail"]),
                           lambda image: self.show_thumbnail(url, image),
                           lambda error: self.log_panel.add(f"No se pudo cargar la miniatura: {error}"))
        if not self.downloader.is_downloading:
            self.progress.enable_download(True)
            self.progress.set_status("Listo para descargar", 0)

    def show_thumbnail(self, url, image):
        if url == self.analyzed_url:  # descarta miniaturas de análisis anteriores
            self.info_card.show_thumbnail(image)

    def show_analysis_error(self, error):
        self.url_bar.set_busy(False)
        self.progress.set_status("No se pudo analizar el enlace")
        self.log_panel.add(error)
        messagebox.showerror("Error", f"{error}\n\nSi el enlace es correcto, "
                                      "prueba el botón «Actualizar motor».")

    # ---------- Descarga ----------

    def download(self):
        url = self.url_bar.url
        if url != self.analyzed_url:
            messagebox.showwarning("Enlace cambiado", "Analiza el nuevo enlace antes de descargar.")
            return
        if self.downloader.start_download(url, **self.options.selection):
            self.set_downloading(True)
            self.progress.set_status("Preparando descarga...", 0)

    def set_downloading(self, downloading: bool):
        self.progress.set_busy(downloading)
        self.header.update_btn.configure(state="disabled" if downloading else "normal")

    def on_progress(self, status, data):
        if status == "progress":
            self.progress.show_progress(data)
            return
        if status == "processing":
            self.progress.set_status("Procesando con ffmpeg...")
            return

        self.set_downloading(False)
        if status == "completed":
            self.progress.set_status("Descarga completada", 1)
            self.log_panel.add(f"Descarga completada en {data}")
        elif status == "cancelled":
            self.progress.set_status("Descarga cancelada", 0)
            self.log_panel.add("Descarga cancelada")
        elif status == "error":
            self.progress.set_status("Error en la descarga")
            self.log_panel.add(data)
            messagebox.showerror("Error en la descarga", data)

    # ---------- Motor y cierre ----------

    def update_engine(self):
        self.header.set_updating(True)
        previous = engine_version()

        def done(version):
            self.header.set_updating(False)
            self.header.set_version(version)
            message = ("Ya tienes la última versión." if version == previous
                       else f"Actualizado a {version}. Reinicia la aplicación para usarlo.")
            self.log_panel.add(message)
            messagebox.showinfo("Actualización", message)

        def failed(error):
            self.header.set_updating(False)
            self.log_panel.add(error)
            messagebox.showerror("No se pudo actualizar", error[-600:])

        self.tasks.run(update_engine, done, failed)

    def on_close(self):
        if self.downloader.is_downloading:
            if not messagebox.askokcancel("Cerrar", "Hay una descarga en curso. ¿Cancelar y cerrar?"):
                return
            self.downloader.cancel_download()
        self.destroy()


def main():
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme("blue")
    App().mainloop()
