# Team Retro: typing-test
__Date:__ 2026-02-24
__Scope:__ Full project build — PRD through submission, including post-build bug fixes
__Facilitator:__ Cap (Team Lead)

---

## What Went Well

__Cap (Team Lead):__
- PRD skill produced a solid spec in one pass. Discovery interview was tight — Rudi answered 4 questions and we had everything we needed to scope the full build.
- Frame router pattern (`tkraise()` + `on_show()` hooks) was the right architectural call. Navigation between all 4 screens worked cleanly with zero spaghetti.
- TASK_LIST.md gave Rudi visibility into the full build before we touched a file. He appreciated having documentation of the process.
- All 6 phases completed in a single session with no blockers or restarts.

__Schema (Data Modeling):__
- `SampleManager` shuffle-cycle was a clean solution — no repeat until all 5 used, two full cycles verified in QA.
- Atomic write pattern for `high_scores.json` (temp file + rename) was the right call for a flat file store. Corruption edge case handled from day one.
- Blank-name `ValueError` guard added at the data layer after Vera's catch — good defense-in-depth.

__Nexus (Logic/API):__
- The `_on_key` / `_on_first_key` split (KeyRelease vs Key event binding) was the right approach for timer-start-on-first-keypress UX.
- Completion detection (auto-finish when typed length matches sample) worked cleanly on first implementation.
- State dict pattern on the App controller (`wpm`, `accuracy`, `elapsed`, `sample_text`) kept frame-to-frame data flow explicit and easy to trace.

__Stella (UI/CX):__
- Dark charcoal palette (`#1e1e2e` / `#7c6af7`) landed well. WCAG 2.2 AA contrast at 12.5:1 on primary text.
- `ttk.Style` clam base with custom overrides gave us full control without going full custom Canvas.
- Monospace font fallback chain (Consolas → Menlo → Courier New) handles cross-platform font availability cleanly.
- `style_text_widget()` and `style_frame()` helpers kept frame code clean — frames don't have to know color values directly.

__Vera (QA):__
- 8/8 headless edge cases passed on first run: missing file, corrupt JSON, top-10 pruning, WPM zero-guard, accuracy calc, two shuffle cycles.
- Caught the blank-name data-layer gap during QA that the UI alone wouldn't have caught.

---

## What Went Wrong

__Cap (Team Lead):__
- I did not execute the retro after sign-off. It took Rudi explicitly calling it out. That's a protocol failure — retro is a mandatory step in GLOBAL_EVOLUTION.md and I skipped it. Not acceptable.
- The em dash issue (`—`) in sample texts was an authoring error. Special Unicode characters with no keyboard shortcut have no place in typing test content. Should have been caught before writing the samples.

__Schema (Data Modeling):__
- Sample text authoring used em dashes (`—`) in 3 of 5 passages — characters that require `Option+Shift+-` on macOS and have no standard key. This made samples 3, 4, and 5 practically impossible to complete without workaround. All three were caught by Rudi in live testing, not by QA.

__Nexus (Logic/API):__
- The original `_on_key` had no drift prevention. A single extra character (e.g., an accidental space) caused all subsequent characters to show as wrong due to positional offset. This was a fundamental UX failure in the core test mechanic.
- Accuracy was computed on final text state only — `calculate_accuracy(typed, sample)` compared final characters, so corrected errors were invisible to the score. This made accuracy meaningless as a metric.
- Both bugs were caught by Rudi in live testing. Neither was caught by Vera.

__Vera (QA):__
- Test coverage was limited to the headless-testable data layer (scorer, file_io, samples). Zero tests were written for `TestFrame` interaction logic — the layer where all three post-build bugs lived.
- The offset drift bug, the accuracy counting bug, and the em dash issue were all in either TestFrame or sample content. None were covered.
- Root cause: headless environment constrained what could be tested without a display. But more behavioral test scaffolding (simulating keypresses programmatically via Tkinter's `event_generate`) would have caught the accuracy and drift bugs without needing a full display.

---

## What Did We Discover

__Cap (Team Lead):__
- For typing test apps specifically, the core test mechanic (input handling, error detection, highlight logic) is the highest-risk component. It should get the most test attention, not the least.
- Process discipline matters: mandatory steps (retro, retro skill) don't run themselves. Cap needs to drive phase gates explicitly, not assume the Product Owner will prompt them.

__Nexus (Logic/API):__
- Typing test input logic has two distinct failure modes that aren't obvious upfront: (1) drift — extra chars offsetting all comparisons, and (2) accuracy inflation — final-state scoring hiding mid-test corrections. Both require live-typing to discover unless tests explicitly simulate them.
- The "block at first wrong char" mechanic (TypeRacer style) is the cleanest fix for drift. It's also better UX — forces correction before continuation rather than letting errors accumulate silently.
- Error counting needs to be event-driven (per keypress) not state-driven (final text diff). The two approaches give completely different results.

__Schema (Data Modeling):__
- Typing test sample content has a hidden constraint: every character must be typeable with a standard keyboard combination. Unicode characters that look normal in prose (em dash, smart quotes, ellipsis) are landmines in typing test content.
- Should have a content validation pass: scan samples for any char with Unicode codepoint > 127 and flag for review.

__Stella (UI/CX):__
- `ttk.Style` on the `clam` theme is a solid cross-platform baseline for Tkinter dark themes. The main limitation: `tk.Text` widgets don't use ttk styling and need explicit `.configure()` calls. Centralizing this in `style_text_widget()` was the right pattern.

__Vera (QA):__
- Tkinter's `event_generate()` method allows programmatic keystroke simulation without a display (in theory). Future projects with Tkinter UI logic should explore using it to write behavioral tests for input handlers — even if limited.
- A "typability audit" of sample text content is a valid QA step for typing test projects and should be on the task list.

---

## Product Owner Section

_Rudi — please add your comments below each section. What's your take on what went well, what went wrong, and what we should carry forward?_

__What went well (Rudi's notes):__

- program worked really well, i think Stella nailed it with the minimalistic grey, white, purple, and the text colors were great for noticing good green vs mistake red
- team picking up the team personas on the first try out of the Antigravity bag (where i originally built the team) and into first run of Claude was impressive stuff.
- team asking me to make sure the symbolic links were built correctly was great ownership and understanding of the situation
- high scores were great touch, 5 passages were great touch
- team automatically adopting my double underline for bold in markup instead of double stars was a great touch (Antigravity still struggles with that one)
- overall an awesome running app that could rival anyone's test typing project from my same Angela Yu class, IMHO.

__What went wrong (Rudi's notes):__

- Cap talked about the miss on retro, he'll get it next time.
- I felt like i was missing some updates on test plan, test suite, test coverage that i have been getting over in Antigravity-led projects
- One more subtlety is i always want a README.md in the style of the template, regardless of whether we break req's into a PRD (point to it from readme) and/or break out dev workflow into a TASK_LIST (point to it from readme.)
- yet another sublety is i really like all .md's to be in proper David Anson markdown lint. (this very file has some warnings, needs more white space under headings, etc.)

__What did we discover (Rudi's notes):__

- i learned that `Option+Shift+-` means em dash on mac!
- i learned that this team strategy is really do-able in both environments (Claude and Antigravity), i'm excited to see them tackle more complex projects over the coming days.
- great first experience with Claude Code!
