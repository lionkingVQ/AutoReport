"""List Wayback captures (CDX) of each app's apps.apple.com US page, 2025-09 .. 2026-02.
Usage: python -I wayback_cdx.py   -> prints dates per app and writes raw/wayback/cdx_<id>.json
"""
import json, os, subprocess, time, urllib.parse

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
W = os.path.join(BASE, "raw", "wayback")
os.makedirs(W, exist_ok=True)
allp = json.load(open(os.path.join(BASE, "raw", "parsed", "_all.json"), encoding="utf-8"))
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"


def cdx(url, frm="20250901", to="20260215"):
    q = ("https://web.archive.org/cdx/search/cdx?url=" + urllib.parse.quote(url, safe="") +
         f"&from={frm}&to={to}&output=json&fl=timestamp,statuscode,length&filter=statuscode:200&collapse=timestamp:8")
    r = subprocess.run(["curl", "-s", "-m", "90", "-A", UA, q], capture_output=True, text=True)
    try:
        rows = json.loads(r.stdout)
    except Exception:
        return {"error": r.stdout[:200] or r.stderr[:200]}
    return rows[1:] if rows else []


out = {}
for aid, rec in allp.items():
    can = rec["page"].get("canonical")
    rows = cdx(can.replace("https://", ""))
    out[aid] = rows
    json.dump(rows, open(os.path.join(W, f"cdx_{aid}.json"), "w"), indent=0)
    if isinstance(rows, dict):
        print(rec["name"], aid, "ERR", rows)
    else:
        print(rec["name"], aid, len(rows), " ".join(r[0][:8] for r in rows))
    time.sleep(1.0)
