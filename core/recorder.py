import os
import time
from datetime import datetime
import threading
import mss
from PIL import Image


class ScreenRecorder:
    def __init__(self, project_name, interval, on_capture):
        self.project_name = project_name
        self.interval = interval
        self.on_capture = on_capture
        self.running = False
        self.thread = None

        self.output_dir = os.path.join("screenshots", project_name)
        os.makedirs(self.output_dir, exist_ok=True)

    def start(self):
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()

    def stop(self):
        self.running = False

    def _loop(self):
        with mss.mss() as sct:
            monitor = sct.monitors[1]
            while self.running:
                timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
                filepath = os.path.join(self.output_dir, f"{timestamp}.png")

                screenshot = sct.grab(monitor)
                image = Image.frombytes(
                    "RGB",
                    screenshot.size,
                    screenshot.rgb
                )
                image.save(filepath)

                self.on_capture(filepath)
                time.sleep(self.interval)
