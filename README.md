# Typing Speed Trainer - Claude Code Agent

A clean, dark-themed desktop typing speed trainer built with Python and Tkinter. Test your WPM, see real-time character-level feedback, and track your best scores on a local leaderboard.

Built as a Python course project (Angela Yu curriculum) — zero external dependencies, runs anywhere Python 3 is installed.

## Key Features

- Real-time character highlighting — green for correct, red for incorrect, yellow underline for current position
- WPM and accuracy calculated at finish, with event-driven error counting (corrections count against you)
- TypeRacer-style error blocking — must backspace to fix a mistake before continuing
- 5 passages of varied difficulty, shuffled in cycles so no repeat until all 5 are used
- Top-10 high score leaderboard persisted to `data/high_scores.json`
- Dark charcoal theme, WCAG 2.2 AA compliant (12.5:1 contrast ratio)

## Project Documents

- [PRD.md](PRD.md) — Full product requirements document
- [TASK_LIST.md](TASK_LIST.md) — 35-task build plan across 6 phases

## Tech Stack

- __Language:__ Python 3.8+
- __UI Framework:__ Tkinter (stdlib)
- __Persistence:__ JSON flat file (`data/high_scores.json`)
- __Dependencies:__ None — stdlib only

## Prerequisites

- Python 3.8 or higher with Tkinter support

To verify your Python has Tkinter:

```bash
python3 -c "import tkinter; print('Tkinter OK')"
```

If you see `ModuleNotFoundError: No module named '_tkinter'`, see [Troubleshooting](#troubleshooting) below.

## Getting Started

### 1. Clone or Download

```bash
git clone <repo-url>
cd typing-test
```

### 2. Run

No install step needed — stdlib only.

```bash
python3 main.py
```

The app opens at 800×500 pixels. Click **Start** to begin your first test.

## How It Works

### Application Flow

```
HomeFrame → TestFrame → ResultsFrame → LeaderboardFrame
                ↑                              |
                └──────────── Try Again ───────┘
```

### Directory Structure

```
typing-test/
├── main.py              # Entry point — Tk root, theme, App launch
├── app.py               # App controller — frame router via tkraise()
├── theme.py             # Stella's dark theme — palette, ttk.Style, helpers
├── frames/
│   ├── home.py          # HomeFrame — title + Start button
│   ├── test.py          # TestFrame — core typing mechanic
│   ├── results.py       # ResultsFrame — score display + name entry
│   └── leaderboard.py   # LeaderboardFrame — top-10 Treeview table
├── data/
│   ├── samples.py       # 5 typing passages + SampleManager shuffle cycle
│   └── high_scores.json # Auto-created on first score save
└── utils/
    ├── scorer.py        # calculate_wpm(), calculate_accuracy()
    └── file_io.py       # Atomic JSON read/write, top-10 pruning
```

### Frame Router Pattern

All four screens are `tk.Frame` subclasses stacked in the `App` controller. Navigation is handled by `tkraise()` — no screen is destroyed and recreated. Each frame implements an optional `on_show()` hook that fires on every navigation so it can reset state (TestFrame) or reload data (LeaderboardFrame).

### Typing Mechanic

`TestFrame._on_key` fires on every `KeyRelease` event. It:

1. Finds the first wrong character position (`first_wrong`)
2. Blocks input beyond `first_wrong + 1` — user must backspace to correct
3. Increments `_error_count` when a new character is typed wrong
4. Updates character-level `tk.Text` tags (correct / incorrect / current / pending)
5. Auto-detects completion when typed length equals sample length

Accuracy at finish: `(sample_len - error_count) / sample_len * 100`

### Persistence

`utils/file_io.py` uses an atomic write pattern: scores are written to a temp file then renamed via `os.replace()`, preventing corruption if the process is interrupted. The top 10 scores are retained on each save (sorted by WPM descending).

## Running Tests

The project includes a headless unit test suite covering the data layer:

```bash
python3 -m pytest utils/ data/ -v
```

Or without pytest:

```bash
python3 -m unittest discover -s . -p "test_*.py" -v
```

__Test coverage:__

| Layer | Coverage |
| --- | --- |
| `utils/scorer.py` | WPM formula, accuracy formula, zero-division guards |
| `utils/file_io.py` | Atomic write, corrupt JSON, top-10 pruning, blank-name guard |
| `data/samples.py` | Shuffle cycle (two full cycles verified) |
| `frames/test.py` | Not covered — behavioral tests require display or `event_generate()` |

## Troubleshooting

### `ModuleNotFoundError: No module named '_tkinter'`

Tkinter is not included in your Python build. This is common with Homebrew Python on macOS.

__Fix for Homebrew Python:__

```bash
brew install python-tk@3.x
```

Replace `3.x` with your Python minor version (e.g., `python-tk@3.14`).

Then verify:

```bash
python3 -c "import tkinter; print('Tkinter OK')"
```

__Alternative:__ Use system Python (`/usr/bin/python3`) which includes Tkinter on macOS by default.

### `high_scores.json` not found

This is expected on first run. The file is auto-created the first time you save a score.

### Score not saving

Make sure you entered a name in the name field before clicking Save. Blank names are rejected.

## Theme Notes

The dark theme is defined in `theme.py` (Stella's work):

- Background: `#1e1e2e` (dark charcoal)
- Accent: `#7c6af7` (purple)
- Primary text: `#cdd6f4` (12.5:1 contrast ratio — WCAG 2.2 AA)
- Correct chars: `#4ade80` (green)
- Incorrect chars: `#f87171` (red)
- Current position: `#facc15` (yellow underline)
- Font: Consolas → Menlo → Courier New → Courier (monospace fallback chain)
