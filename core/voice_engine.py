import pyttsx3
import threading

_engine = pyttsx3.init()
_engine.setProperty("rate", 175)

def speak_async(text: str):
    def _speak():
        try:
            _engine.say(text)
            _engine.runAndWait()
        except Exception as e:
            print("Voice error:", e)

    threading.Thread(target=_speak, daemon=True).start()
