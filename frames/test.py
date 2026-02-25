import tkinter as tk
from tkinter import ttk
import time
from data.samples import SampleManager
from utils.scorer import calculate_wpm, calculate_accuracy
import theme

# Shared sample manager — shuffle cycle persists across tests in a session
_sample_manager = SampleManager()


class TestFrame(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self._sample = ""
        self._start_time = None
        self._timer_job = None
        self._done = False
        self._build()

    # ------------------------------------------------------------------
    # Layout
    # ------------------------------------------------------------------

    def _build(self):
        theme.style_frame(self)
        self.rowconfigure(0, weight=0)  # stats bar
        self.rowconfigure(1, weight=1)  # sample text
        self.rowconfigure(2, weight=0)  # input area
        self.columnconfigure(0, weight=1)

        # Stats bar
        stats = tk.Frame(self, name="statsbar")
        theme.style_frame(stats)
        stats.grid(row=0, column=0, sticky="ew", padx=24, pady=(16, 0))
        stats.columnconfigure(0, weight=1)
        stats.columnconfigure(1, weight=1)
        stats.columnconfigure(2, weight=0)

        self._wpm_var = tk.StringVar(value="WPM: —")
        self._timer_var = tk.StringVar(value="00:00")

        ttk.Label(stats, textvariable=self._wpm_var, style="Stat.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(stats, textvariable=self._timer_var, style="Stat.TLabel").grid(
            row=0, column=1, sticky="e"
        )
        ttk.Button(stats, text="Quit", style="Ghost.TButton", command=self._quit).grid(
            row=0, column=2, padx=(16, 0)
        )

        # Sample text display
        sample_frame = tk.Frame(self, name="sampleframe")
        theme.style_frame(sample_frame)
        sample_frame.grid(row=1, column=0, sticky="nsew", padx=24, pady=12)
        sample_frame.rowconfigure(0, weight=1)
        sample_frame.columnconfigure(0, weight=1)

        self._sample_text = tk.Text(
            sample_frame,
            wrap="word",
            state="disabled",
            cursor="arrow",
            name="sampletext",
        )
        self._sample_text.grid(row=0, column=0, sticky="nsew")
        theme.style_text_widget(self._sample_text)
        self._sample_text.tag_configure("correct", foreground=theme.COLORS["success"])
        self._sample_text.tag_configure("incorrect", foreground=theme.COLORS["error"], underline=False)
        self._sample_text.tag_configure("current", foreground=theme.COLORS["current"], underline=True)
        self._sample_text.tag_configure("pending", foreground=theme.COLORS["muted"])

        # Input area
        input_frame = tk.Frame(self, name="inputframe")
        theme.style_frame(input_frame)
        input_frame.grid(row=2, column=0, sticky="ew", padx=24, pady=(0, 16))
        input_frame.columnconfigure(0, weight=1)

        ttk.Label(input_frame, text="Type here:", style="Label.TLabel").grid(
            row=0, column=0, sticky="w", pady=(0, 4)
        )
        self._input = tk.Text(input_frame, height=3, wrap="word", name="inputarea")
        self._input.grid(row=1, column=0, sticky="ew")
        theme.style_text_widget(self._input)
        self._input.bind("<KeyRelease>", self._on_key)
        self._input.bind("<Key>", self._on_first_key)

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def on_show(self):
        """Called by App.show() each time this frame is raised."""
        self._reset()

    def _reset(self):
        self._done = False
        self._start_time = None
        self._error_count = 0
        self._prev_len = 0
        if self._timer_job:
            self.after_cancel(self._timer_job)
            self._timer_job = None

        self._sample = _sample_manager.next()
        self.master.state["sample_text"] = self._sample

        self._wpm_var.set("WPM: —")
        self._timer_var.set("00:00")

        # Clear input
        self._input.config(state="normal")
        self._input.delete("1.0", "end")
        self._input.focus_set()

        # Load sample text
        self._sample_text.config(state="normal")
        self._sample_text.delete("1.0", "end")
        self._sample_text.insert("1.0", self._sample)
        self._sample_text.config(state="disabled")

        self._update_highlights("")

    # ------------------------------------------------------------------
    # Timer
    # ------------------------------------------------------------------

    def _on_first_key(self, event):
        """Start timer on very first keypress."""
        if self._start_time is None and not self._done:
            # Ignore modifier-only keys
            if event.char or event.keysym in ("BackSpace", "Delete"):
                self._start_time = time.time()
                self._tick()

    def _tick(self):
        if self._done or self._start_time is None:
            return
        elapsed = time.time() - self._start_time
        minutes = int(elapsed) // 60
        seconds = int(elapsed) % 60
        self._timer_var.set(f"{minutes:02d}:{seconds:02d}")
        self._timer_job = self.after(500, self._tick)

    # ------------------------------------------------------------------
    # Input handling & highlight logic
    # ------------------------------------------------------------------

    def _on_key(self, event):
        if self._done:
            return
        typed_raw = self._input.get("1.0", "end-1c")

        # Find first wrong position in the raw input.
        first_wrong = None
        for i, ch in enumerate(typed_raw):
            if i >= len(self._sample) or ch != self._sample[i]:
                first_wrong = i
                break

        # Count an error when: a new character was typed (length grew) AND
        # the wrong char is at the last position (freshly typed, not a
        # pre-existing error the user is trying to type past).
        if (len(typed_raw) > self._prev_len
                and first_wrong is not None
                and first_wrong == len(typed_raw) - 1):
            self._error_count += 1

        # Block advancing past the first wrong character.
        typed = typed_raw
        if first_wrong is not None and len(typed_raw) > first_wrong + 1:
            typed = typed_raw[:first_wrong + 1]
            self._input.delete("1.0", "end")
            self._input.insert("1.0", typed)
            self._input.mark_set("insert", "end")

        self._prev_len = len(typed)

        self._update_highlights(typed)

        # Live WPM update
        if self._start_time:
            elapsed = time.time() - self._start_time
            wpm = calculate_wpm(typed, elapsed)
            self._wpm_var.set(f"WPM: {wpm}")

        # Check completion
        if len(typed) >= len(self._sample):
            self._finish(typed)

    def _update_highlights(self, typed: str):
        self._sample_text.config(state="normal")
        self._sample_text.tag_remove("correct", "1.0", "end")
        self._sample_text.tag_remove("incorrect", "1.0", "end")
        self._sample_text.tag_remove("current", "1.0", "end")
        self._sample_text.tag_remove("pending", "1.0", "end")

        for i, ch in enumerate(self._sample):
            start = f"1.{i}"
            end = f"1.{i + 1}"
            if i < len(typed):
                tag = "correct" if typed[i] == ch else "incorrect"
            elif i == len(typed):
                tag = "current"
            else:
                tag = "pending"
            self._sample_text.tag_add(tag, start, end)

        self._sample_text.config(state="disabled")

    # ------------------------------------------------------------------
    # Finish
    # ------------------------------------------------------------------

    def _finish(self, typed: str):
        self._done = True
        if self._timer_job:
            self.after_cancel(self._timer_job)

        elapsed = time.time() - self._start_time if self._start_time else 1
        wpm = calculate_wpm(typed, elapsed)
        # Accuracy based on errors made during typing, not just the final text.
        # Each wrong keypress counts even if corrected.
        accuracy = round(max(0.0, (1 - self._error_count / len(self._sample)) * 100), 1)

        self.master.state["elapsed"] = elapsed
        self.master.state["wpm"] = wpm
        self.master.state["accuracy"] = accuracy

        self._input.config(state="disabled")
        self.master.show("ResultsFrame")

    def _quit(self):
        if self._timer_job:
            self.after_cancel(self._timer_job)
        self.master.show("HomeFrame")
