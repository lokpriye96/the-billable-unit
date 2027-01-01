"""
Opens every source link and reports what answered.

    python tools/check_links.py

Fails only when a page is gone (404, 410) or the address does not exist. Some sites refuse robots
but open normally in a browser; those are listed, not failed.
"""
import csv
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WHO = "Utkarsh Saxena lokpriye96@users.noreply.github.com"  # sec.gov asks every visitor script to say who it is
BROWSER = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"


def visit(row):
    agent = WHO if "sec.gov" in row["url"] else BROWSER
    url = row["url"].replace(" ", "%20")
    for _ in range(2):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": agent, "Accept": "*/*", "Accept-Language": "en"})
            with urllib.request.urlopen(req, timeout=40) as r:
                r.read(2048)
                return row, str(r.status)
        except urllib.error.HTTPError as e:
            code = str(e.code)
        except Exception as e:
            code = type(e).__name__ + ": " + str(e)[:80]
    return row, code


rows = list(csv.DictReader(open(ROOT / "data" / "sources.csv", encoding="utf-8")))
with ThreadPoolExecutor(5) as pool:
    seen = list(pool.map(visit, rows))
ok = [r for r, c in seen if c == "200"]
gone = [(r, c) for r, c in seen if c in ("404", "410") or "Name or service not known" in c]
other = [(r, c) for r, c in seen if c != "200" and (r, c) not in gone]
print(f"{len(ok)} of {len(rows)} source links open")
for r, c in other:
    print("check in a browser:", c, r["id"], r["url"])
for r, c in gone:
    print("GONE:", c, r["id"], r["url"])
sys.exit(1 if gone else 0)
