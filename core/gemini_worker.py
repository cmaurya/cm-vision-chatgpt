from PyQt6.QtCore import QThread, pyqtSignal
import google.generativeai as genai
import os


class GeminiWorker(QThread):
    finished = pyqtSignal(str)

    def __init__(self, prompt: str):
        super().__init__()
        self.prompt = prompt

    def run(self):
        try:
            genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
            model = genai.GenerativeModel("models/gemini-1.5-pro")
            response = model.generate_content(self.prompt)
            self.finished.emit(response.text.strip())
        except Exception as e:
            self.finished.emit(f"Gemini error: {e}")
