# TASK_LIST.md — Typing Speed Trainer
__Project:__ typing-test
__Managed by:__ Cap (OPST Team Lead)
__Date:__ 2026-02-24
__Status:__ Complete — all 35 tasks delivered, post-build fixes applied, retro executed

---

## Phase 0 — Project Scaffolding
__Owner: Cap__

- [x] `0.1` Create project directory structure (`frames/`, `data/`, `utils/`)
- [x] `0.2` Create empty `__init__.py` files for each package
- [x] `0.3` Create `main.py` entry point (initializes Tk root, launches App)
- [x] `0.4` Create `app.py` — App controller class with frame router (`tkraise()` pattern)
- [x] `0.5` Initialize `LOCAL_LOG.md` (already done)

---

## Phase 1 — Data Layer
__Owner: Cap / Schema (data modeling)__

- [x] `1.1` Create `data/samples.py` — 5+ unique text samples (varied difficulty, max ~200 words each)
- [x] `1.2` Implement shuffle cycle logic so samples don't repeat until all are used
- [x] `1.3` Create `utils/scorer.py` — WPM formula, accuracy formula, helper functions
- [x] `1.4` Create `utils/file_io.py` — JSON read/write for `high_scores.json` (atomic write, auto-create, top-10 pruning)

---

## Phase 2 — Core Frames (Logic)
__Owner: Nexus (logic layer)__

- [x] `2.1` Build `frames/home.py` — HomeFrame (title, subtitle, Start button)
- [x] `2.2` Build `frames/test.py` — TestFrame
  - [x] `2.2a` Load and display random sample text (read-only, monospace)
  - [x] `2.2b` Input area — binds keypress events
  - [x] `2.2c` Timer — starts on first keypress using `time.time()`, displays MM:SS live via `after()`
  - [x] `2.2d` Real-time character highlight logic (correct=green, incorrect=red, current=underline)
  - [x] `2.2e` Auto-detect test completion (final char match) → trigger results transition
- [x] `2.3` Build `frames/results.py` — ResultsFrame
  - [x] `2.3a` Display WPM (hero number), Accuracy (%), time elapsed
  - [x] `2.3b` Name entry field (max 20 chars) + Save Score button
  - [x] `2.3c` "Try Again" button → new random sample back to TestFrame
  - [x] `2.3d` "View High Scores" button → LeaderboardFrame
- [x] `2.4` Build `frames/leaderboard.py` — LeaderboardFrame
  - [x] `2.4a` Read and display top 10 scores from `high_scores.json`
  - [x] `2.4b` Table columns: Rank, Name, WPM, Accuracy, Date
  - [x] `2.4c` Sort by WPM descending
  - [x] `2.4d` "Back" button → HomeFrame

---

## Phase 3 — UI / Styling
__Owner: Stella (UI/CX)__
__Skills:__ `theme-factory`, `ui-ux-pro-max`, `accessibility-compliance`

- [x] `3.1` Define color palette and font config (dark theme, monospace for text areas)
- [x] `3.2` Apply `ttk.Style` theming globally across all frames
- [x] `3.3` Style HomeFrame — centered layout, hero title, styled Start button
- [x] `3.4` Style TestFrame — sample text block, input area, live stats bar
- [x] `3.5` Style ResultsFrame — hero WPM number, clean result cards, button row
- [x] `3.6` Style LeaderboardFrame — alternating row colors, rank column, clean table layout
- [x] `3.7` WCAG 2.2 AA contrast check on all text/background combos
- [x] `3.8` Set fixed window size (800x500), title bar, icon (if applicable)

---

## Phase 4 — Integration & Wiring
__Owner: Cap__

- [x] `4.1` Wire all frames into App controller — confirm routing works end-to-end
- [x] `4.2` Pass state between frames (sample text, elapsed time, WPM, accuracy)
- [x] `4.3` Test full user flow: Home → Test → Results (save) → Leaderboard → Back → Home
- [x] `4.4` Confirm `high_scores.json` is created on first run and persists correctly

---

## Phase 5 — QA & Polish
__Owner: Vera (QA)__

- [x] `5.1` Manual test: WPM accuracy vs. known reference (type known text, verify calculation)
- [x] `5.2` Edge case — user types nothing, clicks away: no crash, no score saved
- [x] `5.3` Edge case — `high_scores.json` missing or corrupted: app handles gracefully
- [x] `5.4` Edge case — name field empty: prompt user, do not save blank name
- [x] `5.5` Edge case — backspace at position 0: no crash
- [x] `5.6` Run on clean Python 3 install (no external deps) — confirm stdlib only
- [x] `5.7` Final visual review — consistent spacing, no clipped text, readable on light/dark OS themes

---

## Phase 6 — Wrap-Up
__Owner: Cap__

- [x] `6.1` Final pass on all files — remove debug prints, clean comments
- [x] `6.2` Update `LOCAL_LOG.md` with retrospective notes
- [x] `6.3` Confirm project is ready to submit

---

__Total Tasks:__ 35

