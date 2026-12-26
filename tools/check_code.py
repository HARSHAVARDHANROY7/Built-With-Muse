#!/usr/bin/env python3
"""Line-by-line code check for the single-file HTML apps in this repo.

1. Extracts every inline <script> (padding blank lines so line numbers
   still match the HTML file) and runs ESLint on it: syntax errors,
   undefined names, redeclarations and duplicate keys are ERRORS.
2. Checks HTML structure: mismatched/unclosed tags and duplicate ids.
Warnings (style) never fail the build; real errors do. No dependencies
beyond node/eslint, which the workflow installs pinned.
"""
import json, os, re, subprocess, sys, tempfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","source","track","wbr"}

class Structure(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.stack, self.ids, self.problems = [], {}, []
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "id" and v:
                if v in self.ids: self.problems.append(f"duplicate id {v!r} (first at line {self.ids[v]})")
                self.ids[v] = self.getpos()[0]
        if tag not in VOID: self.stack.append((tag, self.getpos()[0]))
    def handle_endtag(self, tag):
        if tag in VOID: return
        if self.stack and self.stack[-1][0] == tag: self.stack.pop()
        elif any(t == tag for t, _ in self.stack):
            while self.stack and self.stack[-1][0] != tag:
                t, ln = self.stack.pop(); self.problems.append(f"<{t}> opened line {ln} never closed")
            self.stack.pop()
        else: self.problems.append(f"stray </{tag}> at line {self.getpos()[0]}")

def main():
    html_files = sorted(p for p in ROOT.glob("*/*.html"))
    if not html_files:
        print("ERROR: no app HTML files found — nothing was checked.")
        return 1
    problems = 0
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".code-check-") as tmp:
        extracted = []
        for p in html_files:
            text = p.read_text(errors="replace")
            s = Structure(); s.feed(text)
            for t, ln in s.stack: s.problems.append(f"<{t}> opened line {ln} never closed")
            for prob in s.problems:
                problems += 1; print(f"ERROR {p.relative_to(ROOT)}: {prob}")
            blocks = []
            for m in re.finditer(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", text, re.S | re.I):
                if 'type="application/json"' in m.group(0)[:80]: continue
                blocks.append("\n" * text[:m.start(1)].count("\n") + m.group(1))
            if blocks:
                out = Path(tmp) / f"{p.parent.name}__{p.stem}.js"
                out.write_text("\n".join(blocks)); extracted.append((p, out))
        if extracted:
            local = ROOT / "node_modules" / ".bin" / "eslint"
            eslint = os.environ.get("ESLINT_BIN") or (str(local) if local.exists() else None)
            cmd = ([eslint] if eslint else ["npx", "--yes", "eslint@9.39.1"]) + [
                   "--config", str(ROOT / "eslint.config.mjs"),
                   "--format", "json"] + [str(o) for _, o in extracted]
            r = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
            names = {o.name: str(p.relative_to(ROOT)) for p, o in extracted}
            try:
                results = json.loads(r.stdout)
            except Exception:
                print(f"ERROR: eslint itself failed (exit {r.returncode}): {r.stderr[:300]}")
                problems += 1; results = []
            for res in results:
                rel = names.get(Path(res["filePath"]).name, res["filePath"])
                for m in res["messages"]:
                    level = "ERROR" if m["severity"] == 2 else "warn "
                    if m["severity"] == 2: problems += 1
                    print(f"{level} {rel}:{m.get('line',0)}:{m.get('column',0)} "
                          f"{m['message']} [{m.get('ruleId') or 'syntax'}]")
    print(f"\nCode check: {'FAILED' if problems else 'PASSED'} "
          f"({len(html_files)} HTML files, structure + inline-JS lint).")
    return 1 if problems else 0

if __name__ == "__main__":
    sys.exit(main())
