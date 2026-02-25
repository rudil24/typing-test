import tkinter as tk
from tkinter import ttk
from utils.file_io import load_scores
import theme


class LeaderboardFrame(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self._build()

    # ------------------------------------------------------------------
    # Layout
    # ------------------------------------------------------------------

    def _build(self):
        theme.style_frame(self)
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(2, weight=0)

        ttk.Label(self, text="High Scores", style="Title.TLabel").grid(
            row=0, column=0, pady=(24, 12)
        )

        # Table container
        table_frame = tk.Frame(self)
        theme.style_frame(table_frame)
        table_frame.grid(row=1, column=0, sticky="nsew", padx=60)
        table_frame.columnconfigure(0, weight=1)
        table_frame.rowconfigure(0, weight=1)

        cols = ("rank", "name", "wpm", "accuracy", "date")
        self._tree = ttk.Treeview(
            table_frame,
            columns=cols,
            show="headings",
            style="Leaderboard.Treeview",
            selectmode="none",
        )

        col_config = [
            ("rank",     "#",         50,  "center"),
            ("name",     "Name",     200,  "w"),
            ("wpm",      "WPM",       80,  "center"),
            ("accuracy", "Accuracy",  90,  "center"),
            ("date",     "Date",     110,  "center"),
        ]
        for col, heading, width, anchor in col_config:
            self._tree.heading(col, text=heading, anchor=anchor)
            self._tree.column(col, width=width, anchor=anchor, stretch=(col == "name"))

        self._tree.grid(row=0, column=0, sticky="nsew")
        self._tree.tag_configure("odd",  background=theme.COLORS["row_odd"])
        self._tree.tag_configure("even", background=theme.COLORS["row_even"])

        # Back button
        ttk.Button(self, text="Back", style="Secondary.TButton", command=self._back).grid(
            row=2, column=0, pady=16
        )

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    def on_show(self):
        self._load()

    def _load(self):
        # Clear existing rows
        for row in self._tree.get_children():
            self._tree.delete(row)

        scores = load_scores()
        if not scores:
            self._tree.insert("", "end", values=("—", "No scores yet", "—", "—", "—"))
            return

        for i, s in enumerate(scores, start=1):
            tag = "odd" if i % 2 else "even"
            self._tree.insert(
                "", "end",
                values=(i, s["name"], s["wpm"], f"{s['accuracy']}%", s["date"]),
                tags=(tag,),
            )

    # ------------------------------------------------------------------
    # Actions
    # ------------------------------------------------------------------

    def _back(self):
        self.master.show("HomeFrame")
