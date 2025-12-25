import json
import os

CHAT_DIR = "chat_logs"
os.makedirs(CHAT_DIR, exist_ok=True)

def _chat_path(project):
    return os.path.join(CHAT_DIR, f"{project}.json")

def load_chat(project):
    path = _chat_path(project)
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save_message(project, role, content):
    path = _chat_path(project)
    data = load_chat(project)
    data.append((role, content))
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
