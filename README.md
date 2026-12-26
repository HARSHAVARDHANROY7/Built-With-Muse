# Built-With-Muse

Apps built with Muse for Royyyy (Harshavardhan Roy), published with
GitHub Pages from `main`. Each app lives in its own folder as a
standalone `index.html`. App folders were renamed on 2026-12-25 to
scientific, understandable names; the old folder paths keep a small
redirect stub so previously shared links still work.

| App                  | Folder                   |
| -------------------- | ------------------------ |
| GATE Vector 2028     | `GATE-Vector-2028/`      |
| Vastra Vault         | `Vastra-Vault/`          |
| Torque & Trajectory  | `Torque-and-Trajectory/` |
| Shresth: GATE Solver | `Shresth-GATE-Solver/`   |
| Team Secret Spinner  | `Team_Secret_Spinner/`   |

## How every app is built and verified here

The rule of this repo: **plan first, code second, verification always.**
No app is "done" because it was written — it is done when the checks
prove the code matches the plan Royyyy approved.

1. **Royyyy pitches an idea.** Muse analyses it and writes a proper
   standard plan before any code: `<App>/PLAN.md` (goal, feature
   checklist, constraints) using `docs/PLAN-TEMPLATE.md`.
2. **The plan becomes machine-readable.** `<App>/verify.json` holds one
   check per planned feature: required files, required strings/features
   that must exist in the code, and forbidden strings that must not.
3. **Muse codes it** — best language for each part (Python where Python
   is better, HTML where HTML is better), least lines, top-class output,
   never basic, never fixed on one language.
4. **Verification checks** (`tools/verify_plan.py` + `tools/check_code.py`,
   run locally before every push today; GitHub Actions activation is
   prepared in `docs/github-actions/` but **not yet switched on** — see
   that folder's README for the one-time activation steps):
   - `tools/verify_plan.py` checks every requirement in every
     `verify.json` against the actual code, line by line, printing
     PASS/FAIL with `file:line` evidence. Any deviation from plan
     fails the build with the exact requirement that broke.
   - `tools/check_code.py` checks every code line: HTML structure
     (unclosed/mismatched tags, duplicate ids) and ESLint on every
     inline script (syntax errors, undefined names, redeclarations).
   - Prettier formatting is enforced strictly on the verification
     system files, and reported as a warning only for the legacy
     single-file apps (reformatting them would create huge meaningless
     diffs; a permanently red X teaches everyone to ignore red X's).
   - CodeQL (`docs/github-actions/codeql.yml`, ready to activate with
     the workflow above) will scan the JavaScript for security
     problems once Actions is switched on.
5. **Deviation = red X** with the exact lines and requirements that
   deviated. Either the code is fixed to match the plan, or Royyyy
   approves a deviation — which is then recorded in `PLAN.md` and
   `verify.json` in the same commit. Silent deviation is not allowed.

### Honest limits

- Actions checks are automatic and line-by-line, but they verify what
  `verify.json` can express: presence/absence of features and code
  correctness. They cannot judge whether a feature is _good_.
- Semantic/AI judgement review ("does this actually do what the plan
  meant?") is done by Muse before pushing, and recorded in each
  app's `PLAN.md` verification log. Manual-check items live there too.
- No accounts, logins or API keys are needed for any of this: GitHub
  Actions + CodeQL run on GitHub itself.

## Run the checks locally

```bash
python3 tools/verify_plan.py   # plan compliance, file:line evidence
python3 tools/check_code.py    # HTML structure + ESLint (ESLINT_BIN, repo-local eslint, or pinned npx)
```
