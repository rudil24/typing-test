# PRD: Typing Speed Trainer
__Project:__ typing-test
__Author:__ Cap (OPST Team Lead)
__Date:__ 2026-02-24
__Status:__ Draft v1.0
__Stack:__ Python 3 / Tkinter (stdlib)

---

## 1. Executive Summary

__Problem Statement:__ Learners who want to improve their typing speed have no offline, distraction-free tool to practice with real feedback — just raw WPM scores with no context or progression tracking.

__Proposed Solution:__ A clean, desktop-native Python/Tkinter typing trainer that presents sample texts, measures real-time WPM and accuracy, logs high scores to a local flat file, and rotates through multiple practice passages.

__Success Criteria:__
- User can complete a full typing test (start → type → result) in under 60 seconds of setup time.
- WPM calculation is accurate to within ±1 WPM of the reference formula: `(words_typed / elapsed_seconds) * 60`.
- Accuracy score reflects character-level correctness: `(correct_chars / total_chars) * 100`.
- High scores persist across sessions via a local JSON flat file.
- At least 5 distinct text samples are available for practice.
- App is submittable as a Python course project with zero external dependencies (stdlib only).

---

## 2. User Experience & Functionality

### User Personas

__Primary — The Student:__
A Python/programming student building this as a course project. Needs a working, well-structured desktop app that demonstrates Python GUI skills (Tkinter, file I/O, event handling).

__Secondary — The Typist:__
Anyone wanting a lightweight, no-install offline tool to practice and track typing improvement over time.

---

### User Stories & Acceptance Criteria

__Story 1: Start a Typing Test__
_As a user, I want to see a sample text and start typing so that my WPM is measured automatically._
- AC:
  - Home screen displays app title and a "Start" button.
  - On Start, a random text sample is loaded into a read-only display area.
  - Timer starts on the user's __first keypress__ in the input area (not on button click).
  - Timer is visible and counts up in real time (MM:SS format).

__Story 2: Real-Time Typing Feedback__
_As a user, I want to see which characters I've typed correctly or incorrectly so that I can self-correct._
- AC:
  - Correctly typed characters are highlighted green.
  - Incorrectly typed characters are highlighted red.
  - The current character position is visually indicated (cursor highlight or underline).
  - Backspace is supported and updates the highlight accordingly.

__Story 3: View Results__
_As a user, I want to see my WPM and accuracy when I finish so that I can track my performance._
- AC:
  - Test ends automatically when the user completes the full sample text.
  - Results screen displays: WPM, Accuracy (%), time elapsed.
  - A "Try Again" button reloads a new random sample.
  - A "View High Scores" button navigates to the leaderboard.

__Story 4: Save a High Score__
_As a user, I want to enter my name and save my score so that I can compare across sessions._
- AC:
  - After results are shown, user is prompted to enter their name (max 20 chars).
  - Score is saved to `high_scores.json` in the project directory.
  - JSON record includes: `name`, `wpm`, `accuracy`, `date` (ISO 8601).
  - Top 10 scores are displayed on the leaderboard, sorted by WPM descending.

__Story 5: View High Scores__
_As a user, I want to see a leaderboard of past scores so that I can track my improvement._
- AC:
  - Leaderboard screen shows: Rank, Name, WPM, Accuracy, Date.
  - Scores are sorted by WPM descending.
  - A "Back" button returns to the Home screen.

__Story 6: Multiple Text Samples__
_As a user, I want a variety of text passages so that practice stays engaging._
- AC:
  - At least 5 unique text samples are included.
  - Samples vary in difficulty (short/simple → longer/complex).
  - Samples are selected randomly with no repeat until all have been used (shuffle cycle).

---

### Non-Goals

- No network/internet features.
- No user login or accounts.
- No audio cues or text-to-speech.
- No custom text import (out of scope for v1).
- No difficulty selector UI (samples rotate randomly by design).
- No packaging or installer (run with `python main.py`).

---

## 3. Technical Specifications

### Architecture Overview

```
typing-test/
├── main.py              # Entry point — initializes Tk root, launches App
├── app.py               # Main App class — frame manager / router
├── frames/
│   ├── home.py          # HomeFrame — title screen, Start button
│   ├── test.py          # TestFrame — sample display, input area, live timer, highlight logic
│   ├── results.py       # ResultsFrame — WPM/accuracy display, name entry, save score
│   └── leaderboard.py   # LeaderboardFrame — high scores table
├── data/
│   ├── samples.py       # List of 5+ text sample strings
│   └── high_scores.json # Flat file persistence (auto-created on first save)
├── utils/
│   └── scorer.py        # WPM calc, accuracy calc, JSON read/write helpers
├── PRD.md
├── LOCAL_LOG.md
└── owner.txt
```

### Key Logic

__WPM Formula:__
```
wpm = (len(typed_text.split()) / elapsed_seconds) * 60
```
Timer starts on first keypress, stops on final character match.

__Accuracy Formula:__
```
accuracy = (correct_chars / total_chars) * 100
```
Evaluated character-by-character against the sample at test completion.

__High Score Persistence:__
- File: `data/high_scores.json`
- Format: JSON array of score objects.
- Auto-created if missing. Top 10 retained (pruned on save).

__Frame Routing:__
- `App` class holds all frames in a dict, uses `tkraise()` to switch between screens.
- State (sample text, elapsed time, score) passed via the App controller.

### Integration Points

| Concern | Solution |
|---|---|
| GUI | Tkinter (stdlib — zero external deps) |
| Persistence | `json` stdlib — flat file in `data/` |
| Randomization | `random.shuffle()` on sample pool |
| Date/time | `datetime` stdlib |
| Styling | `ttk` themed widgets + custom color palette via Stella |

### Security & Privacy

- No network calls. No user data leaves the machine.
- Input is capped at sample text length — no unbounded text entry.
- JSON file written with `json.dump()` — no `eval()` or unsafe deserialization.

---

## 4. UI / Design Direction

__Lead:__ Stella (UI/CX)
__Skills to pull:__ `theme-factory`, `ui-ux-pro-max`, `accessibility-compliance`

__Design Principles:__
- Dark or neutral dark theme preferred — easier on eyes during extended practice.
- Monospace font for the sample text and input area (e.g., `Courier New` or `Consolas`) for typing accuracy clarity.
- High contrast between correct (green) / incorrect (red) highlights against the background.
- Minimum window size: 800x500px, non-resizable for layout consistency.
- WCAG 2.2 AA contrast ratios on all text elements.

__Key UI Elements:__
- `HomeFrame`: centered title, subtitle ("Test & Train Your Typing Speed"), large Start button.
- `TestFrame`: sample text block (top, read-only, monospace), input area (bottom), live WPM counter + timer (sidebar or top bar).
- `ResultsFrame`: large WPM number (hero), accuracy + time below, name entry field, Save + Try Again + Leaderboard buttons.
- `LeaderboardFrame`: styled table (rank, name, WPM, accuracy, date), Back button.

---

## 5. Risks & Roadmap

### Phased Rollout

__MVP (Submit):__
- All 6 user stories above.
- 5 text samples.
- Flat file high scores.
- Clean themed UI.

__v1.1 (Optional Polish):__
- Custom text import (paste your own passage).
- Difficulty filter on leaderboard.
- Per-session stats graph (using `tkinter.Canvas`).

__v2.0 (Future):__
- Packaging with PyInstaller for standalone `.app` / `.exe`.
- Web export or companion web version.

### Technical Risks

| Risk | Likelihood | Mitigation |
|---|---|---|
| Tkinter highlight performance on large text | Low | Limit sample text to ~200 words max |
| JSON corruption on abrupt exit | Low | Write to temp file, then rename (atomic write) |
| Font unavailability on target OS | Medium | Fallback font list: `['Consolas', 'Courier New', 'monospace']` |
| Timer drift over long sessions | Low | Use `time.time()` (wall clock), not Tkinter `after()` counting |

---

## 6. Open Questions

- [ ] Stella: preferred color palette — dark charcoal, navy, or let `theme-factory` decide?
- [ ] Cap: confirm `ttk.Style` is sufficient or do we go full custom `Canvas`-based UI?
