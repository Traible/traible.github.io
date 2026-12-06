#!/usr/bin/env python3
"""PreToolUse(Bash) hook: no force push / history rewrite on the public site repo."""
import json, re, sys
try:
    cmd = str((json.load(sys.stdin).get("tool_input") or {}).get("command") or "")
except Exception:
    sys.exit(0)
if re.search(r"\bgit\s+push\b[^\n;&|]*(\s--force(-with-lease)?\b|\s-f\b|\s\+\S)", cmd) or re.search(r"\bgit\s+reset\s+[^\n;&|]*--hard\b", cmd):
    print("Blocked: no force push or reset --hard on traible.github.io (house rule).", file=sys.stderr)
    sys.exit(2)
