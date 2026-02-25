"""
Text samples for the typing trainer.
5 passages, varied difficulty. Max ~200 words each.
Shuffle cycle is managed by SampleManager so no repeat until all used.
"""

import random

SAMPLES = [
    # 1 — Easy: short sentences, common words
    (
        "The quick brown fox jumps over the lazy dog. "
        "Pack my box with five dozen liquor jugs. "
        "How vexingly quick daft zebras jump. "
        "The five boxing wizards jump quickly. "
        "Sphinx of black quartz, judge my vow."
    ),

    # 2 — Medium: general prose
    (
        "Programming is the art of telling another human what one wants the computer to do. "
        "Good code is its own best documentation. "
        "As you're about to add a comment, ask yourself: how can I improve the code "
        "so that this comment isn't needed? "
        "Simplicity is the soul of efficiency. "
        "The best error message is the one that never shows up."
    ),

    # 3 — Medium-Hard: longer sentences, punctuation
    (
        "In the beginning was the command line, and the command line was good. "
        "It was simple, direct, and unambiguous -- you typed a command, the computer obeyed. "
        "There were no icons, no windows, no mouse. "
        "There was only the cursor blinking patiently in the dark, "
        "waiting for you to tell it what to do next."
    ),

    # 4 — Hard: technical language, mixed punctuation
    (
        "A well-designed API is a joy to use and a nightmare to change. "
        "REST principles suggest that resources should be nouns, not verbs: "
        "use GET /users/42 rather than GET /getUser?id=42. "
        "Idempotency matters: a PUT or DELETE called twice should produce the same result. "
        "Version your APIs from day one -- retrofitting versioning is painful."
    ),

    # 5 — Hard: literary prose, complex rhythm
    (
        "It is a truth universally acknowledged that a software project in possession "
        "of a good spec must be in want of more time. "
        "No plan survives first contact with the compiler. "
        "Yet we plan anyway, because the act of planning forces clarity -- "
        "it surfaces assumptions, exposes dependencies, "
        "and gives the team a shared map of where they are going, "
        "even if the territory turns out to be different."
    ),
]


class SampleManager:
    """Manages a shuffle cycle so all samples are used before repeating."""

    def __init__(self):
        self._pool = []

    def next(self):
        if not self._pool:
            self._pool = list(range(len(SAMPLES)))
            random.shuffle(self._pool)
        return SAMPLES[self._pool.pop()]
