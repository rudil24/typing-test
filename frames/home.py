import tkinter as tk
from tkinter import ttk
import theme


class HomeFrame(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self._build()

    def _build(self):
        theme.style_frame(self)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        self.rowconfigure(1, weight=0)
        self.rowconfigure(2, weight=0)
        self.rowconfigure(3, weight=0)
        self.rowconfigure(4, weight=1)

        ttk.Label(self, text="Typing Speed Trainer", style="Title.TLabel").grid(
            row=1, column=0, pady=(0, 8)
        )
        ttk.Label(self, text="Test & train your typing speed.", style="Subtitle.TLabel").grid(
            row=2, column=0, pady=(0, 32)
        )
        ttk.Button(
            self,
            text="Start",
            style="Primary.TButton",
            command=self._start,
        ).grid(row=3, column=0)

    def _start(self):
        self.master.show("TestFrame")
