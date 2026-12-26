# PLAN — Team Secret Spinner (standalone)

## Goal

Secret random pairing for Royyyy's 9-member team: nobody knows who got whom.

## Standard plan (approved features)

- [x] Private code per person
- [x] Spin reveals only your own assignment
- [x] No self-pairing, no repeats
- [x] Organiser sees who has spun, never pairings
- [x] Code reissue for lost codes
- [x] Fresh round wipes pairings/codes
- [x] Secrecy warning for standalone localStorage

## Constraints

- Standalone file(s) in this folder; works from GitHub Pages and offline.
- No accounts, logins or API keys for the user.
- Changes to this plan need Royyyy's approval first; approved deviations are recorded below, then `verify.json` is updated in the same commit.

## Approved deviations

- None recorded yet (plan seeded 2026-12-25 from the code as it exists on main + Royyyy's known specs).

## Manual-check items (cannot be verified by script)

- Pairings/codes never revealed to organiser or teammates
- Fresh round only on Royyyy's explicit instruction (wipes current round)
- Muse version keeps pairings server-side; standalone secrecy depends on device access

## Verification log

- 2026-12-25: Plan + verify.json seeded; automatic checks run locally (GitHub Actions copies prepared in docs/github-actions/, not yet activated). Semantic review by Muse before push.
- 2026-12-26: Codebase-update audit on branch `codebase-update-v2` (bug fixes only, no feature/interface changes; main untouched pending Royyyy's merge approval). verify_plan.py + check_code.py re-run locally; results in the branch commit/report.
