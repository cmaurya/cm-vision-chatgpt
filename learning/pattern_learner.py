import json
import os
from datetime import datetime, timezone


class PatternLearner:
    """
    Phase 5 — Learning & Pattern Refinement

    Tracks recurring cognitive patterns and escalations over time.
    """

    def __init__(self):
        self.path = "learning/pattern_memory.json"
        os.makedirs("learning", exist_ok=True)

        if not os.path.exists(self.path):
            with open(self.path, "w") as f:
                json.dump({}, f)

    def record_pattern(self, pattern_key: str, prevention_level: str):
        data = self._load()

        entry = data.get(pattern_key, {
            "count": 0,
            "last_seen": None,
            "levels": []
        })

        entry["count"] += 1
        entry["last_seen"] = datetime.now(timezone.utc).isoformat()
        entry["levels"].append(prevention_level)

        data[pattern_key] = entry
        self._save(data)

    def get_pattern_stats(self, pattern_key: str):
        data = self._load()
        return data.get(pattern_key)

    def _load(self):
        with open(self.path, "r") as f:
            return json.load(f)

    def _save(self, data):
        with open(self.path, "w") as f:
            json.dump(data, f, indent=2)
