"""
Scoring utilities: WPM and accuracy calculations.
"""


def calculate_wpm(typed_text: str, elapsed_seconds: float) -> int:
    """
    Standard WPM formula: words typed divided by elapsed minutes.
    Returns 0 if elapsed time is effectively zero to avoid division errors.
    """
    if elapsed_seconds < 1:
        return 0
    words = len(typed_text.strip().split())
    return round((words / elapsed_seconds) * 60)


def calculate_accuracy(typed_text: str, sample_text: str) -> float:
    """
    Character-level accuracy against the sample.
    Compares only up to the length of what was typed.
    Returns a percentage rounded to 1 decimal place.
    """
    if not typed_text:
        return 0.0
    total = len(typed_text)
    correct = sum(
        1 for i, ch in enumerate(typed_text)
        if i < len(sample_text) and ch == sample_text[i]
    )
    return round((correct / total) * 100, 1)
