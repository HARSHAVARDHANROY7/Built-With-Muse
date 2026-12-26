# PLAN — Shresth: GATE Solver

## Goal

Offline companion for GATE ME doubts: solve log, hint mode, formula cards, library, Mistake DNA, spaced revision, drills.

## Standard plan (approved features)

- [x] Solve log with subject/topic and Easy/Medium/Hard rating
- [x] Hint mode: hint, then formula hint, then full solution
- [x] Formula cards auto-saved per doubt
- [x] Library folders incl. Syllabus
- [x] Mistake DNA log by mistake type
- [x] Spaced revision (1/7/30 days)
- [x] Drill timer
- [x] Data in browser localStorage, no AI in standalone

## Constraints

- Standalone file(s) in this folder; works from GitHub Pages and offline.
- No accounts, logins or API keys for the user.
- Changes to this plan need Royyyy's approval first; approved deviations are recorded below, then `verify.json` is updated in the same commit.

## Approved deviations

- None recorded yet (plan seeded 2026-12-25 from the code as it exists on main + Royyyy's known specs).

## Manual-check items (cannot be verified by script)

- Muse version does AI photo/voice solving; standalone honestly has no AI
- Solutions cite PYQ year/set or book/author/page in the Muse version
- v2 stays on branch shresth-gate-v2 until Royyyy says merge

## Verification log

- 2026-12-25: Plan + verify.json seeded; automatic checks run locally (GitHub Actions copies prepared in docs/github-actions/, not yet activated). Semantic review by Muse before push.
- 2026-12-26: Codebase-update audit on branch `codebase-update-v2` (bug fixes only, no feature/interface changes; main untouched pending Royyyy's merge approval). verify_plan.py + check_code.py re-run locally; results in the branch commit/report.
