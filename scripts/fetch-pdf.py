#!/usr/bin/env python3
"""
Put the newest published PDF on the website, so that browsers can show it: printlab.awalkaday.art/pdf/

    python3 scripts/fetch-pdf.py        (deploy.yml runs it before every build; needs the gh command, signed in)

Takes the newest release that is not a draft or a candidate (-rc), saves its PDF in pdf/ and writes _pdf.yml, read by
Jekyll after _config.yml. Neither is committed. If GitHub does not answer, nothing is written and the site links to the
PDF on GitHub, as set under `pdf:` in _config.yml.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "repos/awalkaday/about-awalkaday-art"


def gh(*args):
    return subprocess.run(["gh", "api", *args], check=True, capture_output=True).stdout


def newest():
    releases = [r for r in json.loads(gh(f"{REPO}/releases?per_page=50")) if not r["draft"] and re.fullmatch(r"v\d+\.\d+\.\d+", r["tag_name"])]
    for r in sorted(releases, key=lambda r: [int(n) for n in r["tag_name"][1:].split(".")], reverse=True):
        for asset in r["assets"]:
            if asset["name"] == f"walking-memories-{r['tag_name']}.pdf":
                return r["tag_name"], asset
    raise LookupError("no published PDF")


try:
    version, asset = newest()
    data = gh(f"{REPO}/releases/assets/{asset['id']}", "-H", "Accept: application/octet-stream")
    if not data.startswith(b"%PDF") or len(data) != asset["size"]:
        raise ValueError("the download is not complete")
    (ROOT / "pdf").mkdir(exist_ok=True)
    (ROOT / "pdf" / asset["name"]).write_bytes(data)
    (ROOT / "_pdf.yml").write_text(f'pdf:\n  version: "{version}"\n  size: "{round(asset["size"] / 1e6)} MB"\n  file: "/pdf/{asset["name"]}"\n')
    print(f"{asset['name']}, {len(data) / 1e6:.1f} MB, goes on the site")
except (subprocess.CalledProcessError, LookupError, ValueError, OSError) as error:
    print(f"::warning::no PDF on the site, the pages link to GitHub instead ({error})", file=sys.stderr)
