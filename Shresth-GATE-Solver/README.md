# Shresth: GATE Solver

Single-file export of the Shresth GATE doubt solver, for GATE Mechanical Engineering preparation.

## How to use

Open `index.html` in any browser. No server, no internet, no dependencies. All data is saved in that browser's `localStorage`.

## What's included

- **Solve** — type/paste a question, pick subject/topic, Easy/Medium/Hard rating, exam time/skip note, match source (PYQ year/set or book + author + page), topic weightage note
- **Hint mode** — hint → formula hint → full solution, revealed step by step only when you ask
- **Formula cards** — auto-saved from each doubt (one per line), filterable per subject
- **Library** — per-subject folders as local lists: PYQ / Textbook / Handwritten Notes / Syllabus, plus topic weightage notes
- **Mistake DNA** — mistake log by type (concept, formula, units, sign, calculation…) with weak-topic pattern
- **Spaced revision** — every doubt returns for retest after 1, 7 and 30 days
- **Drill timer** — timed similar-question practice with a log

## Difference from the Muse version

The Muse version of Shresth GATE by Royyy does AI solving from photo/voice/type, searches the uploaded PYQ/textbook/notes library, and syncs with the GATE Prep Tracker. This standalone file has no AI and no server — it is the offline companion for your own notes, formulas, mistakes and revision. Solutions and hints are what you write into it.

Data is per-browser: clearing browser storage deletes it. There is no sync or backup in this main copy.

## Branch status

A v2 (JSON export/import backup, revision grading, edit mode, Mistake DNA by type, drill fixes, MCQ/MSQ/NAT fields, formula flashcards) lives on branch `shresth-gate-v2` and is **not merged** — Royyyy approved it as "Done good"; merging awaits his say-so.
