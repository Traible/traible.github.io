#!/usr/bin/env python3
"""PostToolUse hook: after index.html is edited, rebuild Artem-Osadchyi-CV.pdf
(Chromium print, A4 — same as the published PDF) and require exactly 2 pages.
Exit 2 => Claude sees the problem and must fix it."""
import json, os, sys, subprocess, pathlib

try:
    data = json.load(sys.stdin)
except Exception:
    sys.exit(0)
fp = str((data.get("tool_input") or {}).get("file_path") or "")
root = pathlib.Path(os.environ.get("CLAUDE_PROJECT_DIR") or pathlib.Path(__file__).resolve().parents[2])
if pathlib.Path(fp).name != "index.html" or pathlib.Path(fp).resolve().parent != root.resolve():
    sys.exit(0)

out = root / "Artem-Osadchyi-CV.pdf"
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto((root / "index.html").as_uri(), wait_until="networkidle")
        pg.emulate_media(media="print")
        pg.pdf(path=str(out), format="A4", print_background=True)
        b.close()
except Exception as e:
    print(f"PDF rebuild failed: {e}", file=sys.stderr)
    sys.exit(2)

info = subprocess.run(["pdfinfo", str(out)], capture_output=True, text=True).stdout
pages = next((int(l.split()[-1]) for l in info.splitlines() if l.startswith("Pages:")), -1)
if pages != 2:
    print(f"Artem-Osadchyi-CV.pdf now has {pages} pages; it must be exactly 2. Shorten or fix the layout in index.html.", file=sys.stderr)
    sys.exit(2)
print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse",
      "additionalContext": "Artem-Osadchyi-CV.pdf rebuilt (2 pages). Also copy it to C:\\CareerOps\\career-ops\\output\\cv-site\\ and keep cv.md in sync."}}))
