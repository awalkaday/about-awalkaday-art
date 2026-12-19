#!/usr/bin/env python3
"""Read every WALK token from Ethereum and Arweave (Instagram links from the web register) into _data/tokens.csv, and check the register against it.

    python3 scripts/token-ledger.py            # rebuild _data/tokens.csv, then check
    python3 scripts/token-ledger.py --check    # only check the register against the saved file

The check reports: how many tokens exist, pictures used twice (same SHA-256), names used twice,
and register rows whose name, date or Instagram link disagrees with the token.
An Instagram post's code contains its posting time, so links are tested without visiting Instagram.

Standard library only. Needs access to an Ethereum RPC and arweave.net (not for --check).
"""
import argparse, csv, datetime as dt, json, re, sys, time, urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_data" / "tokens.csv"
CONTRACT = "0xE31801C2E58b151C3deD2cB29dA56147b7f27eB1"
RPC = "https://ethereum-rpc.publicnode.com"
TOKEN_URI = "c87b56dd"                     # tokenURI(uint256)
MONTHS = "January February March April May June July August September October November December".split()
FIELDS = ["token_id", "name", "date", "location", "season", "instagram", "gallery_file", "image_txid", "image_sha256", "width"]


def fetch(url, data=None):
    for attempt in range(8):
        try:
            head = {"user-agent": "walking-memories", "accept": "*/*"}
            if data:
                head["content-type"] = "application/json"      # Arweave answers 500 to a GET that carries one
            req = urllib.request.Request(url, data, head)
            return json.load(urllib.request.urlopen(req, timeout=40))
        except Exception as error:
            last = error
            time.sleep(2 * attempt + 1)
    raise SystemExit(f"{url}: {last}")


def token(number):
    call = {"to": CONTRACT, "data": f"0x{TOKEN_URI}{number:064x}"}
    reply = fetch(RPC, json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": [call, "latest"]}).encode())
    if "result" not in reply:
        return None                        # the contract reverts for a token that does not exist
    raw = bytes.fromhex(reply["result"][2:])
    meta = fetch(raw[64:64 + int.from_bytes(raw[32:64], "big")].decode())
    trait = {a["trait_type"]: a["value"] for a in meta["attributes"]}
    day = re.match(r"awalkaday ([\d.]+)-(\d+)", meta["name"])
    try:
        date = dt.date(int(trait["YEAR"]), MONTHS.index(trait["MONTH"]) + 1, int(trait["DATE"]))
    except (KeyError, ValueError):         # four tokens lack a complete date; the name holds the day of the year
        date = dt.date(int(day[2]), 1, 1) + dt.timedelta(int(float(day[1])) - 1)
    return {"token_id": number, "name": meta["name"], "date": date.isoformat(), "location": trait.get("LOCATION", ""),
            "season": trait.get("SEASON", ""), "gallery_file": (meta.get("external_url") or "").rsplit("/", 1)[-1],
            "image_txid": meta["image"].rstrip("/").rsplit("/", 1)[-1],
            "image_sha256": meta["image_details"]["sha256"], "width": meta["image_details"]["width"]}


def register():
    """Rows of the web register (data/register.md): name, Instagram link or "", date, token ID."""
    page = (ROOT / "data" / "register.md").read_text(encoding="utf-8")
    return re.findall(r'<a href="[^"]+/\d+"[^>]*>([^<]+)</a></td><td align="center">(?:<a href="([^"]+)">)?([\d-]+)(?:</a>)?</td>'
                      r'<td align="center">(\d+)</td>', page)


def rebuild():
    rows, start = [], 1
    with ThreadPoolExecutor(4) as pool:
        while True:
            batch = [r for r in pool.map(token, range(start, start + 50)) if r]
            rows += batch
            if not batch:
                break
            start += 50
    posts = {number: post for _, post, _, number in register()}      # the only field that is not on the blockchain
    rows.sort(key=lambda r: (r["date"][:4], float(r["name"].split()[1].rsplit("-", 1)[0]), r["token_id"]))
    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows({**r, "instagram": posts.get(str(r["token_id"]), "")} for r in rows)


def posted(url):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    number = 0
    for char in url.rstrip("/").rsplit("/", 1)[-1][:11]:
        number = number * 64 + alphabet.index(char)
    return dt.datetime.fromtimestamp(((number >> 23) + 1314220021721) / 1000, dt.timezone.utc).date()


def check():
    tokens = {r["token_id"]: r for r in csv.DictReader(OUT.open(encoding="utf-8"))}
    rows = register()
    print(f"{len(tokens)} tokens, {len({t['image_sha256'] for t in tokens.values()})} different pictures, {len(rows)} register rows")
    names, posts, problems = defaultdict(list), defaultdict(list), []
    for number, t in tokens.items():
        names[t["name"]].append(number)
    for name, post, date, number in rows:
        t = tokens.get(number)
        if not t:
            problems.append(f"register row {number} has no token"); continue
        if name != t["name"] or date != t["date"]:
            problems.append(f"token {number}: register says {name}, {date}; token says {t['name']}, {t['date']}")
        if post:
            posts[post].append((number, name, date))
        if post != t["instagram"]:
            problems.append(f"token {number}: Instagram link differs from the saved file; rebuild it")
    for post, users in posts.items():
        if len({u[2] for u in users}) > 1:
            problems.append(f"one post for photographs of different days: {post} (posted {posted(post)}) <- "
                            + ", ".join(f"token {n} {name}" for n, name, _ in users))
    for name, numbers in names.items():
        if len(numbers) > 1:
            print(f"same name, different pictures: {name} = tokens {', '.join(numbers)}")
    print("\n".join("PROBLEM " + p for p in problems) or "register agrees with the tokens")
    return bool(problems)


ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("--check", action="store_true")
if not ap.parse_args().check:
    rebuild()
sys.exit(check())
