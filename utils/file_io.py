"""
Flat-file persistence for high scores.
Scores stored in data/high_scores.json.
Atomic write pattern: write to temp file, then rename.
"""

import json
import os
import tempfile
from datetime import datetime

SCORES_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "high_scores.json")
SCORES_PATH = os.path.normpath(SCORES_PATH)
MAX_SCORES = 10


def load_scores() -> list:
    """Load scores from JSON file. Returns empty list if file missing or corrupt."""
    if not os.path.exists(SCORES_PATH):
        return []
    try:
        with open(SCORES_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
    except (json.JSONDecodeError, OSError):
        pass
    return []


def save_score(name: str, wpm: int, accuracy: float) -> list:
    """
    Append a new score, sort by WPM descending, prune to top MAX_SCORES.
    Returns the updated scores list.
    Uses atomic write (temp file + rename) to prevent corruption.
    Raises ValueError if name is blank.
    """
    name = name.strip()[:20]
    if not name:
        raise ValueError("Name must not be blank.")
    scores = load_scores()
    scores.append({
        "name": name,
        "wpm": wpm,
        "accuracy": accuracy,
        "date": datetime.now().strftime("%Y-%m-%d"),
    })
    scores.sort(key=lambda s: s["wpm"], reverse=True)
    scores = scores[:MAX_SCORES]

    # Atomic write
    dir_path = os.path.dirname(SCORES_PATH)
    os.makedirs(dir_path, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=dir_path, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(scores, f, indent=2)
        os.replace(tmp_path, SCORES_PATH)
    except OSError:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise

    return scores
