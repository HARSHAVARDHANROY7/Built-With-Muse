# PLAN — GATE Vector 2028

## Goal

Track GATE Mechanical 2028 preparation: subjects/topics, study sessions, mocks, revision and errors, in one standalone page.

## Standard plan (approved features)

- [x] Exam countdown to GATE ME 2028
- [x] 12 subjects with topic checklists
- [x] Study-session logging with PYQ accuracy
- [x] Mock-test recording with scores
- [x] Spaced-revision queue
- [x] Error log
- [x] Data saved in browser localStorage (standalone, no account)

## Constraints

- Standalone file(s) in this folder; works from GitHub Pages and offline.
- No accounts, logins or API keys for the user.
- Changes to this plan need Royyyy's approval first; approved deviations are recorded below, then `verify.json` is updated in the same commit.

## Approved deviations

- None recorded yet (plan seeded 2026-12-25 from the code as it exists on main + Royyyy's known specs).

## Manual-check items (cannot be verified by script)

- Countdown date is the real expected GATE 2028 date
- Topic list matches the current ME syllabus
- Check-ins stay paused until Royyyy says he has started (process rule, not code)

## Verification log

- 2026-12-25: Plan + verify.json seeded; automatic checks run locally (GitHub Actions copies prepared in docs/github-actions/, not yet activated). Semantic review by Muse before push.
- 2026-12-26: Codebase-update audit on branch `codebase-update-v2` (bug fixes only, no feature/interface changes; main untouched pending Royyyy's merge approval). verify_plan.py + check_code.py re-run locally; results in the branch commit/report.
