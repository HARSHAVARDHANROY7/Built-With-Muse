# Shresth GATE by Royyy — standalone offline companion

Single-file export of the Shresth GATE doubt solver, for GATE Mechanical Engineering preparation.

## How to use

Open `index.html` in any browser. No server, no internet, no dependencies. All data is saved in that browser's `localStorage` (`shresth_gate_v2`, with automatic migration from `shresth_gate_v1`).

## What's included

- **Solve** — type/paste a question, pick subject/topic (with autocomplete), question type (**MCQ / MSQ / NAT**), **marks (1/2)**, Easy/Medium/Hard rating, exam time/skip note, match source (PYQ year/set or book + author + page), topic weightage note, full search/filter/sort, and edit mode
- **Hint mode** — hint → formula hint → full solution, with toggleable reveal panels on both Solve and Revision tabs
- **Formula cards** — auto-saved from each doubt (one per line) with automatic deduplication, manual **Dedupe** merge tool, backlinks jumping straight to the source doubt, inline editing, ME symbol toolbar, and **Flashcard quiz mode**
- **Library** — per-subject folders as local lists: PYQ / Textbook / Handwritten Notes / Syllabus, plus topic weightage notes — all with inline editing and subject filter
- **Mistake DNA** — mistake log with breakdown bars by **mistake type** and **subject**, normalised weak-topic clusters (tap to filter), filters, and inline editing
- **Spaced revision** — every doubt returns for retest after 1, 7 and 30 days with a live **due badge** on the tab, inline hint/formula/solution toggles, **Forgot / Hard / Good / Easy** SM-2-lite grading, pending/due/upcoming/completed filters, and reopen/undo
- **Drill timer** — timed similar-question practice (clamped 1–180 min) with **Pause / Resume / Reset**, Web Audio API beep alarm (muteable), **Subject + Attempted / Correct** logging, accuracy summary stats, and row deletion
- **Backup & Restore** — **Export JSON** / **Import JSON** with `schemaVersion: 2`, Merge or Replace import options, and safe `try/catch` storage handling

## v2 Changelog

1. **JSON Backup, Schema Versioning & Safe Storage**
   - Added `schemaVersion: 2` (`shresth_gate_v2`) with automatic one-time migration from `shresth_gate_v1` (preserving the original `v1` key as a safety copy).
   - Added **Export JSON** (downloads dated backup file) and **Import JSON** supporting both **Merge** and **Replace** modes, validation, and legacy v1/wrapped backup compatibility.
   - Wrapped all `localStorage` reads/writes in `try/catch` with clear status pill and warning banners when storage is unavailable or full.

2. **Revision Tab Retest & Grading**
   - Added live **due badge** on the Revision tab (counting only non-orphaned due items).
   - Added inline **toggleable** Hint, Formula Hint, and Full Solution reveals right inside revision cards.
   - Replaced single "mark done" button with **Forgot / Hard / Good / Easy** grading (SM-2-lite interval scheduling), plus filter chips (**All pending / Due now / Upcoming / Completed**), overdue labels, **Reopen**, and **Open in Solve**.

3. **Full Edit Mode & Toggleable Reveals**
   - Added **Edit** mode for Doubts (loads back into the Solve form with Cancel), Formulas, Library entries, Weightage notes, and Mistakes (inline edit rows; `Escape` cancels inline edits).
   - Converted Hint, Formula Hint, and Full Solution buttons into true **on/off toggles** with active states and collision-free element IDs.

4. **Mistake DNA Breakdown & Normalised Topics**
   - Added visual breakdown bars by **mistake type** and **subject** with counts and percentages.
   - Normalised topic keys (case/whitespace-insensitive) so entries like `"Bending Stress"` and `"bending  stress"` aggregate accurately into weak-topic clusters.
   - Added clickable weak-topic rows plus Subject, Mistake Type, and Search filters.

5. **Enhanced Drill Timer & Logging**
   - Added **Pause / Resume** and **Reset** controls with pause-accurate elapsed time tracking and progress bar.
   - Clamped drill minutes to `1–180` with live idle preview.
   - Added offline **Web Audio API** 3-beep alarm on completion (with mute toggle).
   - Added **Subject**, **Attempted**, and **Correct** fields with accuracy %, summary stats, and **Delete** button for drill rows.

6. **MCQ / MSQ / NAT, Marks & Better Search/Filters**
   - Added **Question type** (`MCQ` / `MSQ` / `NAT`) and **Marks** (`1` / `2` / unspecified) fields and badges on doubt and revision cards.
   - Expanded search across question, topic, subject, source, hints, solution, weightage, and exam time note, plus Subject / Difficulty / Type / Marks filters and sorting (**Newest / Oldest / Hard→Easy / Easy→Hard / Subject A–Z**).

7. **Formulas: Dedupe, Backlinks, Flashcard Quiz & ME Symbol Toolbar**
   - Deduplicates formulas per subject (case/whitespace-normalised) on save and via one-click **Dedupe**, merging distinct notes and backlinks.
   - Added clickable **backlink** pills on formula cards to jump straight to the linked doubt(s) in Solve (auto-cleaned when doubts are deleted).
   - Added **Flashcard quiz mode** (Formula → Note or Note → Formula, shuffle, progress/score tracking, keyboard shortcuts `Space` / `←` / `→`).
   - Added **ME Symbol Toolbar** (`σ τ ε α β γ θ ω ρ μ ν η λ Δ π φ ζ κ √ ∫ ∂ ∑ ∞ ≈ ≠ ≤ ≥ ± × ÷ · ° → ∝ ² ³ ⁻¹ ₀ ₁ ₂ ₜ`) on Solve and Formulas tabs, inserting at the cursor position.

8. **Topic Autocomplete**
   - Added dynamic HTML5 `<datalist>` topic autocomplete powered by your existing topics plus built-in GATE ME starter topics, prioritizing the currently selected subject.

## Difference from the Muse version

The Muse version of Shresth GATE by Royyy does AI solving from photo/voice/type, searches the uploaded PYQ/textbook/notes library, and syncs with the GATE Prep Tracker. This standalone file has no AI and no server — it is the offline companion for your own notes, formulas, mistakes and revision. Solutions and hints are what you write into it.

Data is per-browser: clearing browser storage deletes it. Use **Export JSON** regularly to keep an offline backup you can restore via **Import JSON**.
