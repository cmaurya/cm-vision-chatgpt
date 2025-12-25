import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

class GeminiAnalyzer:
    def __init__(self):
        genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def analyze_image(self, image_path: str) -> str:
        from PIL import Image
        img = Image.open(image_path)

        prompt = """
You are CM Vision.
Explain what the user is doing, tools used,
and give insights relevant to software development.
"""

        response = self.model.generate_content([prompt, img])
        return response.text

    def ask_text(self, prompt: str) -> str:
        response = self.model.generate_content(prompt)
        return response.text
