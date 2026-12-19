#!/usr/bin/env python3
"""Shorten a veraPDF JSON report to the rules that fail: python3 scripts/pdf-ua-summary.py report.json [--summary summary.md]"""
import argparse, json
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument("report")
ap.add_argument("--summary")
a = ap.parse_args()
try:
    job = json.loads(Path(a.report).read_text(encoding="utf-8"))["report"]["jobs"][0]
    result = job["validationResult"]
    details = (result[0] if isinstance(result, list) else result)["details"]
    lines = [f"- PDF/UA-1 (veraPDF): {details['passedRules']} rules passed, {details['failedRules']} failed"]
    for rule in sorted(details.get("ruleSummaries", []), key=lambda r: -r["failedChecks"]):
        lines.append(f"  - {rule['clause']}-{rule['testNumber']}: {rule['failedChecks']} x {rule['description'][:160]}")
except (OSError, ValueError, KeyError, IndexError) as error:
    lines = [f"- PDF/UA-1 (veraPDF): no report ({type(error).__name__})"]
print("\n".join(lines))
if a.summary:
    with open(a.summary, "a", encoding="utf-8") as f:
        f.write("\n" + "\n".join(lines) + "\n")
