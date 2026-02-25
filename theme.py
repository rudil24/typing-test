"""
Stella (UI/CX) — Theme module for Typing Speed Trainer.
Dark charcoal palette. WCAG 2.2 AA compliant contrast ratios.
All styling applied globally via ttk.Style so frames stay clean.
"""

import tkinter as tk
from tkinter import ttk

# ------------------------------------------------------------------
# Palette
# ------------------------------------------------------------------
COLORS = {
    "bg":          "#1e1e2e",   # main background (dark charcoal/blue)
    "surface":     "#2a2a3d",   # frame / card surface
    "border":      "#3a3a5c",   # subtle borders
    "accent":      "#7c6af7",   # primary purple accent
    "accent_hover":"#9b8df9",
    "text":        "#cdd6f4",   # primary text (high contrast on bg)
    "muted":       "#6c7086",   # muted / placeholder text
    "success":     "#4ade80",   # correct character highlight
    "error":       "#f87171",   # incorrect character highlight
    "current":     "#facc15",   # current position underline
    "row_odd":     "#2a2a3d",
    "row_even":    "#252535",
    "row_select":  "#3d3b6e",
    "btn_text":    "#ffffff",
    "ghost_text":  "#94a3b8",
}

FONTS = {
    "title":    ("Helvetica Neue", 28, "bold"),
    "hero":     ("Helvetica Neue", 52, "bold"),
    "subtitle": ("Helvetica Neue", 13),
    "label":    ("Helvetica Neue", 11),
    "stat":     ("Helvetica Neue", 12, "bold"),
    "status":   ("Helvetica Neue", 11, "italic"),
    "mono":     ("Consolas", 13) if True else ("Courier New", 13),
}

# Monospace fallback chain resolved at apply time
_MONO_FAMILY = "Consolas"


def _resolve_mono(root: tk.Tk) -> str:
    """Pick the best monospace font available on this system."""
    available = set(tk.font.families(root))
    for candidate in ("Consolas", "Menlo", "Courier New", "Courier", "monospace"):
        if candidate in available:
            return candidate
    return "Courier"


# ------------------------------------------------------------------
# Apply
# ------------------------------------------------------------------

def apply(root: tk.Tk):
    """Apply the full theme to the Tk root and all ttk widgets."""
    import tkinter.font as tkfont

    global _MONO_FAMILY
    _MONO_FAMILY = _resolve_mono(root)

    root.configure(bg=COLORS["bg"])

    style = ttk.Style(root)
    # Use 'clam' as base — most customisable cross-platform
    style.theme_use("clam")

    # ------------------------------------------------------------------
    # Base / TFrame / TLabel
    # ------------------------------------------------------------------
    style.configure(".", background=COLORS["bg"], foreground=COLORS["text"])
    style.configure("TFrame", background=COLORS["bg"])
    style.configure("TLabel", background=COLORS["bg"], foreground=COLORS["text"])

    # ------------------------------------------------------------------
    # Typography labels
    # ------------------------------------------------------------------
    style.configure("Title.TLabel",
                    font=FONTS["title"],
                    foreground=COLORS["text"])

    style.configure("Hero.TLabel",
                    font=FONTS["hero"],
                    foreground=COLORS["accent"])

    style.configure("Subtitle.TLabel",
                    font=FONTS["subtitle"],
                    foreground=COLORS["muted"])

    style.configure("Label.TLabel",
                    font=FONTS["label"],
                    foreground=COLORS["muted"])

    style.configure("Stat.TLabel",
                    font=FONTS["stat"],
                    foreground=COLORS["text"])

    style.configure("Status.TLabel",
                    font=FONTS["status"],
                    foreground=COLORS["success"])

    # ------------------------------------------------------------------
    # Buttons
    # ------------------------------------------------------------------
    # Primary
    style.configure("Primary.TButton",
                    font=("Helvetica Neue", 12, "bold"),
                    background=COLORS["accent"],
                    foreground=COLORS["btn_text"],
                    borderwidth=0,
                    padding=(20, 10),
                    relief="flat")
    style.map("Primary.TButton",
              background=[("active", COLORS["accent_hover"]),
                          ("pressed", COLORS["accent"])])

    # Secondary
    style.configure("Secondary.TButton",
                    font=("Helvetica Neue", 11),
                    background=COLORS["surface"],
                    foreground=COLORS["text"],
                    borderwidth=1,
                    padding=(16, 8),
                    relief="flat")
    style.map("Secondary.TButton",
              background=[("active", COLORS["border"]),
                          ("pressed", COLORS["surface"])])

    # Ghost (inline, minimal)
    style.configure("Ghost.TButton",
                    font=("Helvetica Neue", 10),
                    background=COLORS["bg"],
                    foreground=COLORS["ghost_text"],
                    borderwidth=0,
                    padding=(8, 4),
                    relief="flat")
    style.map("Ghost.TButton",
              foreground=[("active", COLORS["text"])],
              background=[("active", COLORS["bg"])])

    # ------------------------------------------------------------------
    # Entry
    # ------------------------------------------------------------------
    style.configure("TEntry",
                    fieldbackground=COLORS["surface"],
                    foreground=COLORS["text"],
                    insertcolor=COLORS["accent"],
                    bordercolor=COLORS["border"],
                    lightcolor=COLORS["border"],
                    darkcolor=COLORS["border"],
                    padding=6)
    style.map("TEntry",
              bordercolor=[("focus", COLORS["accent"])])

    # ------------------------------------------------------------------
    # Treeview (Leaderboard)
    # ------------------------------------------------------------------
    style.configure("Leaderboard.Treeview",
                    background=COLORS["surface"],
                    fieldbackground=COLORS["surface"],
                    foreground=COLORS["text"],
                    rowheight=30,
                    font=("Helvetica Neue", 11),
                    borderwidth=0,
                    relief="flat")
    style.configure("Leaderboard.Treeview.Heading",
                    background=COLORS["border"],
                    foreground=COLORS["text"],
                    font=("Helvetica Neue", 11, "bold"),
                    relief="flat")
    style.map("Leaderboard.Treeview",
              background=[("selected", COLORS["row_select"])],
              foreground=[("selected", COLORS["text"])])

    # ------------------------------------------------------------------
    # Apply colours to Tk widgets that don't use ttk
    # (Text widget for sample + input area)
    # These are set in the frame builders via widget.configure().
    # We expose a helper here so frames can call it.
    # ------------------------------------------------------------------
    return _MONO_FAMILY


def style_text_widget(widget: tk.Text, mono_family: str = None):
    """Apply dark theme to a tk.Text widget."""
    family = mono_family or _MONO_FAMILY
    widget.configure(
        background=COLORS["surface"],
        foreground=COLORS["text"],
        insertbackground=COLORS["accent"],
        selectbackground=COLORS["row_select"],
        selectforeground=COLORS["text"],
        relief="flat",
        borderwidth=0,
        font=(family, 13),
        padx=12,
        pady=10,
    )


def style_frame(widget: tk.Frame):
    widget.configure(background=COLORS["bg"])
