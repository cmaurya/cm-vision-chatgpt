from datetime import datetime, timedelta, timezone


class PreventionEngine:
    """
    Phase 4 — Proactive Prevention Engine
    Uses timezone-aware UTC everywhere.
    """

    def __init__(self, recent_episodes: list):
        self.recent_episodes = recent_episodes

    def evaluate_risk(self, current_analysis: str) -> dict:
        if len(self.recent_episodes) < 2:
            return self._no_risk()

        repetition_count = 0
        time_window_hits = 0

        now = datetime.now(timezone.utc)

        for ep in self.recent_episodes:
            if self._is_similar(ep["analysis"], current_analysis):
                repetition_count += 1

            ep_time = self._parse_timestamp(ep["timestamp"])

            if now - ep_time < timedelta(minutes=15):
                time_window_hits += 1

        if repetition_count >= 3 and time_window_hits >= 2:
            return self._block()

        if repetition_count >= 2:
            return self._warning()

        if time_window_hits >= 2:
            return self._nudge()

        return self._hint()

    # -----------------------------
    # Helpers
    # -----------------------------
    def _parse_timestamp(self, ts: str) -> datetime:
        """
        Safely parse ISO timestamp into timezone-aware datetime.
        """
        dt = datetime.fromisoformat(ts)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt

    def _is_similar(self, past_text: str, current_text: str) -> bool:
        past_words = set(past_text.lower().split())
        current_words = set(current_text.lower().split())
        return len(past_words.intersection(current_words)) > 12

    # -----------------------------
    # Intervention Levels
    # -----------------------------
    def _hint(self):
        return {
            "level": "HINT",
            "message": (
                "⚪ Hint:\n"
                "- You may be approaching a familiar situation.\n"
                "- Consider slowing down and reviewing recent steps."
            )
        }

    def _nudge(self):
        return {
            "level": "NUDGE",
            "message": (
                "🟡 Nudge:\n"
                "- You’ve been in similar situations recently.\n"
                "- A quick review now could save time later."
            )
        }

    def _warning(self):
        return {
            "level": "WARNING",
            "message": (
                "🟠 Warning:\n"
                "- You are repeating a known pattern.\n"
                "- Stop and reassess before continuing.\n"
                "- Reuse a previous working approach."
            )
        }

    def _block(self):
        return {
            "level": "BLOCK",
            "message": (
                "🔴 Critical Warning:\n"
                "- You are repeatedly entering a failure loop.\n"
                "- Continuing now is likely to waste time.\n"
                "- Pause immediately and change strategy."
            )
        }

    def _no_risk(self):
        return {
            "level": "NONE",
            "message": "No prevention needed at this time."
        }
