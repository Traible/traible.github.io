#!/usr/bin/env python3
"""PreToolUse hook: index.html is public. Block phone numbers and the EF SET certificate link."""
import json, re, sys
try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
ti = d.get("tool_input") or {}
text = "\n".join(str(x) for x in [ti.get("content"), ti.get("new_string")] + [e.get("new_string") for e in ti.get("edits") or []] if x)
reasons = []
if re.search(r"\+?47[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{3}|tel:", text):
    reasons.append("a phone number (never on the public website)")
if re.search(r"efset", text, re.I):
    reasons.append("an EF SET reference (never link or attach the certificate)")
if reasons:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
          "permissionDecisionReason": "Public site: edit contains " + " and ".join(reasons) + "."}}))
sys.exit(0)
