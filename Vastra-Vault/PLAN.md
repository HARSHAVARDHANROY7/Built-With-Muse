# PLAN — Vastra Vault

## Goal

Catalogue Royyyy's clothes and generate daily outfit suggestions. Starts empty; he adds his own clothes.

## Standard plan (approved features)

- [x] Starts empty — no seeded clothes
- [x] Catalogue with categories, search/filter, bulk add one-per-line
- [x] Today's Look outfit generator
- [x] Saved outfits
- [x] Laundry basket + wear history
- [x] Insights
- [x] Data in browser localStorage, single-user standalone

## Constraints

- Standalone file(s) in this folder; works from GitHub Pages and offline.
- No accounts, logins or API keys for the user.
- Changes to this plan need Royyyy's approval first; approved deviations are recorded below, then `verify.json` is updated in the same commit.

## Approved deviations

- None recorded yet (plan seeded 2026-12-25 from the code as it exists on main + Royyyy's known specs).

## Manual-check items (cannot be verified by script)

- No clothes are pre-seeded with invented items
- Categories match Royyyy's real wardrobe types
- Muse version (photo AI, private closets) is separate from this standalone

## Verification log

- 2026-12-25: Plan + verify.json seeded; automatic checks run locally (GitHub Actions copies prepared in docs/github-actions/, not yet activated). Semantic review by Muse before push.
- 2026-12-26: Codebase-update audit on branch `codebase-update-v2` (bug fixes only, no feature/interface changes; main untouched pending Royyyy's merge approval). verify_plan.py + check_code.py re-run locally; results in the branch commit/report.
