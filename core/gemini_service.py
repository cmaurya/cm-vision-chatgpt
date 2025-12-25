import os
import base64
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")


def _encode_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def ask_gemini(context: dict) -> str:
    """
    context = {
        "text": "...",
        "screenshots": [list of image paths]
    }
    """

    parts = [{"text": context["text"]}]

    for img_path in context.get("screenshots", []):
        parts.append({
            "inline_data": {
                "mime_type": "image/png",
                "data": _encode_image(img_path)
            }
        })

    response = model.generate_content(parts)
    return response.text.strip()
