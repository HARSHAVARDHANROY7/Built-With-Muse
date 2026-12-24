# Activate the workflows (one-time, 1 minute)

The Muse GitHub App does not have the `workflows` permission, so Muse
cannot push files into `.github/workflows/` (GitHub returns 403).
Everything else is already live. To switch the automatic checks on:

Option A (easiest): on github.com, open this folder, open
`code-check.yml`, copy its contents, then Add file → Create new file,
name it `.github/workflows/code-check.yml`, paste, commit. Repeat for
`codeql.yml`. The first run starts automatically on that commit.

Option B: grant the Muse GitHub App the Workflows permission in
GitHub Settings → Applications → Muse → Repository permissions, then
ask Muse to push the two workflow files.

Until then, run the same checks locally:
`python3 tools/verify_plan.py && python3 tools/check_code.py`
