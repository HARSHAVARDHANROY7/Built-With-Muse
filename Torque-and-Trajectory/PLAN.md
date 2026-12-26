# PLAN — Torque & Trajectory

## Goal

Personal portfolio for Harshavardhan Roy: PMS Analyst & Mechanical Engineer, built from his LinkedIn.

## Standard plan (approved features)

- [x] Name and role in title
- [x] About section
- [x] Experience section
- [x] Contact section with LinkedIn link
- [x] Mechanical engineering identity visible

## Constraints

- Standalone file(s) in this folder; works from GitHub Pages and offline.
- No accounts, logins or API keys for the user.
- Changes to this plan need Royyyy's approval first; approved deviations are recorded below, then `verify.json` is updated in the same commit.

## Approved deviations

- None recorded yet (plan seeded 2026-12-25 from the code as it exists on main + Royyyy's known specs).

## Manual-check items (cannot be verified by script)

- Content matches his real LinkedIn (no invented achievements)
- Enhanced Muse build publishing needs his fresh approval (process rule)

## Verification log

- 2026-12-25: Plan + verify.json seeded; automatic checks run locally (GitHub Actions copies prepared in docs/github-actions/, not yet activated). Semantic review by Muse before push.
- 2026-12-26: Codebase-update audit on branch `codebase-update-v2` (bug fixes only, no feature/interface changes; main untouched pending Royyyy's merge approval). verify_plan.py + check_code.py re-run locally; results in the branch commit/report.
