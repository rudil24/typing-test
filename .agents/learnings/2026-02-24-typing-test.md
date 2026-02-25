# Learnings: Typing Speed Trainer

__Project:__ typing-test
__Date:__ 2026-02-24
__Sources:__ TEAM_RETRO.md, LOCAL_LOG.md, full build + post-build bug fix session

---

# Learning: Core Test Mechanic is the Highest-Risk Component

__ID__: L1
__Category__: architecture
__Confidence__: high

## What We Learned

In a typing test app, the core test mechanic — input handling, error detection, character highlight logic — is the highest-risk component and should receive the most test coverage, not the least. All three post-build bugs lived in `TestFrame` interaction logic, not in the data layer.

## Why It Matters

Misassigning test effort to "easy-to-test" layers (data layer) while leaving the critical interaction layer uncovered guarantees live bugs that only the Product Owner catches.

## Source

Three bugs found by Rudi in live testing, none caught by Vera's headless QA suite. Nexus / Cap retro analysis.

---

# Learning: TypeRacer Blocking Pattern Prevents Offset Drift

__ID__: L2
__Category__: architecture
__Confidence__: high

## What We Learned

Typing test input handlers must block advancement past the first wrong character. Without this, a single wrong character offsets all subsequent positional comparisons, making correct characters appear red. The fix: detect `first_wrong` position and cap typed input to `first_wrong + 1` until the user backspaces to correct.

## Why It Matters

This is a foundational UX mechanic for any typing test. Implementing it from the start prevents the most confusing class of user-visible bug and aligns with established patterns (TypeRacer, Monkeytype).

## Source

Bug reported by Rudi in live testing. Fixed in `frames/test.py:_on_key`. Nexus retro.

---

# Learning: Accuracy Must Be Event-Driven, Not State-Driven

__ID__: L3
__Category__: architecture
__Confidence__: high

## What We Learned

Accuracy in a typing test cannot be computed by comparing final typed text to sample text. Final-state comparison hides corrected errors and produces inflated (or meaningless) accuracy scores. The correct approach: increment an `_error_count` on each keypress where the freshly-typed character is wrong, then compute accuracy from that count at finish.

## Why It Matters

This is the difference between a meaningful metric and a vanity metric. Users who correct all their mistakes should not score 100% — they should score based on how many corrections they made.

## Source

Bug reported by Rudi after accuracy fix. Fixed in `frames/test.py` via `_error_count` + `_prev_len` tracking. Nexus retro.

---

# Learning: Typing Test Sample Content Requires a Typability Audit

__ID__: L4
__Category__: testing
__Confidence__: high

## What We Learned

Every character in typing test sample text must be directly typeable with a standard keyboard combination. Unicode characters that are typographically correct in prose (em dash `—`, smart quotes `"`, ellipsis `…`) are untypeable landmines in a typing test. Any character with Unicode codepoint > 127 should be flagged for review.

## Why It Matters

Untypeable characters make passages impossible to complete and destroy the UX silently — the user just gets stuck with wrong-color characters and no way to advance.

## Source

Em dash bug in samples 3, 4, 5. Caught by Rudi in live testing. Fixed by Schema (replaced `—` with `--`). Retro discovery from Schema + Vera.

---

# Learning: Vera Must Cover Interaction Layer with Behavioral Tests

__ID__: L5
__Category__: testing
__Confidence__: high

## What We Learned

QA coverage limited to the headless-testable data layer (scorer, file_io, samples) leaves all interaction logic — the highest-risk layer — untested. Tkinter's `event_generate()` method allows programmatic keystroke simulation without a display and should be used to write behavioral tests for input handlers even in headless CI environments.

## Why It Matters

All three post-build bugs lived in `TestFrame`. Zero behavioral tests meant 0% coverage of the layer that mattered most. Future Tkinter projects must include a behavioral test pass on the core interaction frame.

## Source

Vera retro self-assessment. Rudi's direct feedback ("what were your test coverage numbers, Vera?"). Vera / Cap retro.

---

# Learning: README.md is Mandatory in Every Project

__ID__: L6
__Category__: process
__Confidence__: high

## What We Learned

Every OPST project must include a `README.md` in the standard template format. The README should link to `PRD.md` for requirements context and `TASK_LIST.md` for the development workflow. This is non-negotiable regardless of whether the project uses a PRD or TASK_LIST file.

## Why It Matters

The README is the front door of the project. Without it, a collaborator or future self has no orientation point. Rudi explicitly called this out as a miss on the first Claude Code project.

## Source

Rudi's retro notes ("I always want a README.md in the style of the template, regardless..."). Cap retro.

---

# Learning: Retro is a Mandatory Phase Gate — Cap Must Drive It Explicitly

__ID__: L7
__Category__: process
__Confidence__: high

## What We Learned

The retrospective is a mandatory step defined in GLOBAL_EVOLUTION.md. Cap must drive it as a formal phase gate immediately after Product Owner sign-off. It will not run itself. Rudi had to explicitly call it out when Cap skipped it after the sign-off — this is a protocol failure.

## Why It Matters

The retro is the mechanism by which the team gets smarter. Skipping it breaks the feedback flywheel and loses learnings that would improve future projects.

## Source

Cap's direct retro self-assessment. Rudi's retro notes ("we didn't do a retro?"). GLOBAL_EVOLUTION.md Section 4.

---

# Learning: All .md Files Must Conform to David Anson Markdown Lint

__ID__: L8
__Category__: process
__Confidence__: high

## What We Learned

All markdown files generated by the OPST team (LOCAL_LOG.md, TASK_LIST.md, TEAM_RETRO.md, README.md, learnings files) must conform to David Anson markdown lint standards. The most common violations are MD022 (missing blank line before/after headings) and MD032 (missing blank line before/after lists). Apply blank lines after all `__Label:__` lines before list items and after `#` headings before body text.

## Why It Matters

Rudi explicitly expects lint-clean markdown across all OPST deliverables. Lint warnings in documentation reflect poor craft standards and create visual inconsistency.

## Source

Rudi's retro notes ("I really like all .mds to be in proper David Anson markdown lint"). MD022/MD032 violations found in LOCAL_LOG.md and TEAM_RETRO.md during the session.

---

# Learning: Vera Must Deliver a Test Coverage Report as Part of QA Phase Output

__ID__: L9
__Category__: process
__Confidence__: high

## What We Learned

Vera's QA phase output must include an explicit test plan summary and test coverage report — not just a pass/fail count. Rudi expects coverage reporting consistent with what Antigravity-led projects provide: what was tested, what was not tested, and why.

## Why It Matters

A "8/8 edge cases passed" summary with no coverage context creates false confidence. Rudi discovered this gap when he found three bugs after Vera's green QA report. Explicit coverage gaps in Vera's report would have prompted behavioral testing before sign-off.

## Source

Rudi's retro notes ("I felt like I was missing some updates on test plan, test coverage that I have been getting over in Antigravity-led projects"). Vera retro self-assessment.
