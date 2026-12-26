#!/usr/bin/env python3
"""Verify every app in this repo against its PLAN.md / verify.json.

Each app folder carries verify.json: machine-readable requirements taken
from the approved plan. This script checks every requirement against the
actual code, line by line, and prints PASS/FAIL with file:line evidence.
Exit code 1 = at least one deviation from plan. No dependencies, no keys.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def check(app_dir, c):
    kind = c.get("type")
    target = (app_dir / c.get("file", "index.html")).resolve()
    try:
        rel = target.relative_to(ROOT)
    except ValueError:
        return False, f"{c.get('file')!r}: path escapes the repo root"
    if kind == "file_exists":
        return target.exists(), f"{rel} {'exists' if target.exists() else 'MISSING'}"
    if not target.exists():
        return False, f"{rel} MISSING (needed for this check)"
    lines = target.read_text(errors="replace").splitlines()
    try:
        hits = [i + 1 for i, ln in enumerate(lines)
                if (re.search(c["value"], ln) if kind == "regex" else c["value"] in ln)]
    except (re.error, KeyError, TypeError) as e:
        return False, f"{rel}: invalid check spec ({e})"
    if kind in ("contains", "regex"):
        return bool(hits), (f"{rel}:{hits[0]}: {lines[hits[0]-1].strip()[:100]}"
                            if hits else f"{rel}: not found: {c['value']!r}")
    if kind == "not_contains":
        return not hits, (f"{rel}:{hits[0]}: FORBIDDEN present: {lines[hits[0]-1].strip()[:100]}"
                          if hits else f"{rel}: forbidden string absent: {c['value']!r}")
    return False, f"unknown check type {kind!r}"

def main():
    specs = sorted(ROOT.glob("*/verify.json"))
    if not specs:
        print("FAIL: no app verify.json files found"); return 1
    total = failed = 0
    for spec in specs:
        try:
            data = json.loads(spec.read_text())
        except (json.JSONDecodeError, OSError) as e:
            print(f"FAIL  {spec.relative_to(ROOT)}: unreadable verify.json ({e})")
            total += 1; failed += 1; continue
        print(f"\n== {data['app']}  (plan: {spec.parent.name}/PLAN.md)")
        for c in data["checks"]:
            total += 1
            ok, evidence = check(spec.parent, c)
            failed += not ok
            print(f"{'PASS' if ok else 'FAIL'}  [{c['id']}] {c['requirement']}\n      {evidence}")
    print(f"\n{'DEVIATION FROM PLAN' if failed else 'ALL APPS MATCH THEIR PLAN'}: "
          f"{total - failed}/{total} requirements passed, {failed} failed.")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
