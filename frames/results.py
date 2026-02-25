import tkinter as tk
from tkinter import ttk
from utils.file_io import save_score
import theme


class ResultsFrame(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self._build()

    # ------------------------------------------------------------------
    # Layout
    # ------------------------------------------------------------------

    def _build(self):
        theme.style_frame(self)
        self.columnconfigure(0, weight=1)
        for r in range(7):
            self.rowconfigure(r, weight=(1 if r in (0, 6) else 0))

        ttk.Label(self, text="Result", style="Title.TLabel").grid(
            row=1, column=0, pady=(0, 4)
        )

        # Hero WPM
        self._wpm_var = tk.StringVar(value="0 WPM")
        ttk.Label(self, textvariable=self._wpm_var, style="Hero.TLabel").grid(
            row=2, column=0, pady=(0, 4)
        )

        # Accuracy + time
        self._detail_var = tk.StringVar(value="")
        ttk.Label(self, textvariable=self._detail_var, style="Subtitle.TLabel").grid(
            row=3, column=0, pady=(0, 20)
        )

        # Name entry
        name_frame = tk.Frame(self)
        theme.style_frame(name_frame)
        name_frame.grid(row=4, column=0, pady=(0, 16))

        ttk.Label(name_frame, text="Your name:", style="Label.TLabel").pack(side="left", padx=(0, 8))
        self._name_var = tk.StringVar()
        self._name_entry = ttk.Entry(name_frame, textvariable=self._name_var, width=20)
        self._name_entry.pack(side="left")
        self._name_entry.bind("<Return>", lambda e: self._save())

        self._status_var = tk.StringVar(value="")
        ttk.Label(self, textvariable=self._status_var, style="Status.TLabel").grid(
            row=4, column=0, sticky="s", pady=(48, 0)
        )

        # Buttons
        btn_frame = tk.Frame(self)
        theme.style_frame(btn_frame)
        btn_frame.grid(row=5, column=0, pady=(0, 0))

        ttk.Button(btn_frame, text="Save Score", style="Primary.TButton", command=self._save).pack(
            side="left", padx=6
        )
        ttk.Button(btn_frame, text="Try Again", style="Secondary.TButton", command=self._try_again).pack(
            side="left", padx=6
        )
        ttk.Button(btn_frame, text="High Scores", style="Secondary.TButton", command=self._leaderboard).pack(
            side="left", padx=6
        )

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def on_show(self):
        state = self.master.state
        self._wpm_var.set(f"{state['wpm']} WPM")
        mins = int(state["elapsed"]) // 60
        secs = int(state["elapsed"]) % 60
        self._detail_var.set(
            f"Accuracy: {state['accuracy']}%    Time: {mins:02d}:{secs:02d}"
        )
        self._name_var.set("")
        self._status_var.set("")
        self._name_entry.config(state="normal")
        self._name_entry.focus_set()

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def _save(self):
        name = self._name_var.get().strip()
        if not name:
            self._status_var.set("Please enter your name before saving.")
            return
        state = self.master.state
        save_score(name, state["wpm"], state["accuracy"])
        self._status_var.set(f"Score saved! Nice work, {name}.")
        self._name_entry.config(state="disabled")

    def _try_again(self):
        self.master.show("TestFrame")

    def _leaderboard(self):
        self.master.show("LeaderboardFrame")
