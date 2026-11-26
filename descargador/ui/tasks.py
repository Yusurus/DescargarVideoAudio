"""Puente entre hilos secundarios y el hilo de la interfaz."""

import queue
import threading


class TaskQueue:
    """Solo el hilo principal toca la interfaz; los demás encolan aquí."""

    def __init__(self, widget, interval_ms: int = 100):
        self.widget = widget
        self.interval_ms = interval_ms
        self.events = queue.Queue()
        self._process()

    def post(self, function, *args):
        self.events.put((function, args))

    def run(self, work, on_success, on_error):
        def task():
            try:
                self.post(on_success, work())
            except Exception as error:
                self.post(on_error, str(error))
        threading.Thread(target=task, daemon=True).start()

    def _process(self):
        while not self.events.empty():
            function, args = self.events.get()
            function(*args)
        self.widget.after(self.interval_ms, self._process)
