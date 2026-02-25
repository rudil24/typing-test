import tkinter as tk
from frames.home import HomeFrame
from frames.test import TestFrame
from frames.results import ResultsFrame
from frames.leaderboard import LeaderboardFrame


class App(tk.Frame):
    """
    Central controller. Manages all frames and shared state.
    Routing is done via tkraise() — only one frame visible at a time.
    """

    def __init__(self, master):
        super().__init__(master)
        master.geometry("800x500")

        # Shared state passed between frames
        self.state = {
            "sample_text": "",
            "elapsed": 0.0,
            "wpm": 0,
            "accuracy": 0.0,
        }

        # Build all frames, stacked on top of each other
        self._frames = {}
        for FrameClass in (HomeFrame, TestFrame, ResultsFrame, LeaderboardFrame):
            frame = FrameClass(self)
            self._frames[FrameClass.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.show("HomeFrame")

    def show(self, frame_name):
        """Raise a frame by class name string and call its on_show hook if present."""
        frame = self._frames[frame_name]
        if hasattr(frame, "on_show"):
            frame.on_show()
        frame.tkraise()

    def get_frame(self, frame_name):
        return self._frames[frame_name]
