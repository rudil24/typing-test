# Retrospective: Typing Speed Trainer

__Date:__ 2026-02-24
__Scope:__ Full project build — PRD through submission, post-build bug fixes, and retro synthesis
__Team:__ Cap (Lead), Nexus (Logic), Stella (UI/CX), Schema (Data), Vera (QA)
__Product Owner:__ Rudi Lewis

---

## Summary

Successful first Claude Code (CLI) deployment of the OPST framework. Full Python/Tkinter typing speed trainer built and submitted in a single session across 6 phases. Three post-build bugs found by Rudi in live testing — none caught by Vera's headless QA — surfacing critical gaps in test coverage strategy for interaction-heavy UI layers.

---

## What Went Well

- PRD skill produced a complete spec in one pass from a 4-question discovery interview.
- Frame router pattern (`tkraise()` + `on_show()` hooks) was the right architectural call — zero routing spaghetti.
- `SampleManager` shuffle-cycle and atomic write pattern for `high_scores.json` both worked cleanly.
- Dark charcoal palette (`#1e1e2e` / `#7c6af7`) landed with Rudi — WCAG 2.2 AA compliance at 12.5:1.
- `ttk.Style` clam base + monospace font fallback chain (Consolas → Menlo → Courier New) gave full control cross-platform.
- All 6 phases completed in one session with no blockers.
- OPST team personas transferred from Antigravity to Claude Code on first run.
- Team auto-adopted Rudi's double-underscore bold convention.

---

## What Could Be Improved

- Cap skipped the mandatory retro phase gate after sign-off. Rudi had to call it out. Not acceptable.
- Vera's QA covered only the headless data layer. Zero behavioral tests for `TestFrame` — the highest-risk layer.
- All three post-build bugs (offset drift, accuracy inflation, em dashes) lived in `TestFrame` or sample content. All were caught by Rudi, not Vera.
- No `README.md` generated. Rudi expects one in every project in template format.
- Markdown lint violations (MD022, MD032) in `LOCAL_LOG.md` and `TEAM_RETRO.md`.
- No test coverage report delivered with QA phase output.

---

## Learnings Extracted

- L1: Core test mechanic is the highest-risk component — test it most
- L2: TypeRacer blocking pattern prevents offset drift — implement from day one
- L3: Accuracy must be event-driven (per keypress), not state-driven (final text diff)
- L4: Typability audit required for all typing test sample content (flag Unicode > 127)
- L5: Vera must cover interaction layer with behavioral tests (Tkinter `event_generate()`)
- L6: README.md is mandatory in every project — link to PRD and TASK_LIST
- L7: Retro is a mandatory phase gate — Cap must drive it explicitly after sign-off
- L8: All .md files must conform to David Anson markdown lint (MD022, MD032)
- L9: Vera must deliver a test coverage report as part of QA phase output

See: `.agents/learnings/2026-02-24-typing-test.md`

---

## Action Items

- [x] Write learnings file
- [x] Write retro summary
- [x] Create README.md
- [x] Tick off completed tasks in TASK_LIST.md
- [x] Update LOCAL_LOG.md
- [ ] Update GLOBAL_EVOLUTION.md with L6, L7, L8 process rules
- [ ] Update Vera persona with L5, L9 QA directives
