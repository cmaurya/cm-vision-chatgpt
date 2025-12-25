from gemini_analyzer import GeminiAnalyzer

class ChatController:
    def __init__(self, memory_manager, project_name):
        self.memory = memory_manager
        self.project = project_name
        self.gemini = GeminiAnalyzer()

    def ask(self, user_message: str) -> str:
        episodes = self.memory.get_recent_episodes(
            project_name=self.project,
            limit=5
        )

        history = ""
        for ep in episodes:
            history += f"""
Time: {ep['created_at']}
Context: {ep['app_context']}
Analysis: {ep['analysis']}
"""

        prompt = f"""
You are CM Vision, a senior AI assistant.

Current Project:
{self.project}

Recent Work:
{history}

User Question:
{user_message}

Answer clearly and practically.
"""

        return self.gemini.ask_text(prompt)
