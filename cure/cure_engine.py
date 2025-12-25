class CureEngine:
    """
    Phase 3 — Reactive Cure Engine

    Uses:
    - Current analysis
    - Recent episodic memory

    Goal:
    - Detect repetition
    - Suggest focused corrective action
    """

    def __init__(self, recent_episodes: list):
        self.recent_episodes = recent_episodes

    def generate_cure(self, current_analysis: str) -> str:
        """
        Generate a practical cure based on memory + current state.
        """

        if not self.recent_episodes:
            return (
                "🩺 Cure Suggestion:\n"
                "- This appears to be a new situation.\n"
                "- Proceed step by step and observe the outcome.\n"
                "- CM Vision will remember this for future reference."
            )

        repeated_signals = 0

        for ep in self.recent_episodes:
            if self._is_similar(ep["analysis"], current_analysis):
                repeated_signals += 1

        if repeated_signals >= 2:
            return (
                "🩺 Cure Suggestion (High Confidence):\n"
                "- You have encountered a similar situation multiple times.\n"
                "- Pause and review your previous steps carefully.\n"
                "- Re-apply the last known working fix instead of trying new changes.\n"
                "- Avoid repeating quick experiments — stabilize first."
            )

        return (
            "🩺 Cure Suggestion:\n"
            "- This situation resembles a previous one.\n"
            "- Review recent memory and reuse what worked earlier.\n"
            "- Make only one small change at a time."
        )

    def _is_similar(self, past_text: str, current_text: str) -> bool:
        """
        Very simple similarity check (Phase 3.0).
        Will be replaced by embeddings in Phase 3.5.
        """
        past_words = set(past_text.lower().split())
        current_words = set(current_text.lower().split())

        overlap = past_words.intersection(current_words)
        return len(overlap) > 15
