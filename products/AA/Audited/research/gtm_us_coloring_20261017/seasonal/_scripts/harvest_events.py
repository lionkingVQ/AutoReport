"""Harvest In-App Events (App Store 'appEvents' shelf) + subscriptions/IAP lists over time from Wayback captures.
For each app: CDX list (prefix on slug) 2025-09-01..2026-10-16, keep captures >= GAP days apart, fetch raw (id_), parse.
Output: raw/wayback/<aid>_<ts>.parsed.json (+ .page.txt), raw/events_harvest.json, raw/harvest_log.txt
Polite: 5s between fetches, backoff on 429. Public Wayback Machine only.
"""
import json, os, re, subprocess, sys, time, urllib.parse, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fetch_apps import parse_page  # noqa

BASE = os.path.abspath(os.path.join(HERE, ".."))
W = os.path.join(BASE, "raw", "wayback")
LOG = open(os.path.join(BASE, "raw", "harvest_log.txt"), "a", encoding="utf-8")
GAP = int(os.environ.get("GAP", "12"))

APPS = {  # aid: (name, slug prefix)
    "1183717726": ("Lake", "lake-coloring"),
    "1062006344": ("Pigment", "adult-coloring-book-pigment"),
    "1517805311": ("Color Pop", "color-pop"),
    "1027352017": ("Recolor", "recolor"),
    "1009442510": ("Colorfy", "colorfy"),
    "1407852246": ("Happy Color", "happy-color"),
    "1557392270": ("Zen Color", "zen-color"),
    "1274972321": ("Pixel Art", "pixel-art"),
    "1420058690": ("Paint by Number", "paint-by-number"),
    "1528595748": ("Finch", "finch"),
    "571800810": ("Calm", "calm"),
    "493145008": ("Headspace", "headspace"),
    "6741319460": ("Cozy Home", "cozy-home"),
    "6752579720": ("Infinity", "infinity-coloring"),
    "6755427681": ("Colora", "colora"),
    "6745823845": ("Color Goods", "color-goods"),
}
only = set(sys.argv[1:])


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.write(s + "\n")
    LOG.flush()


def curl(args, dest=None):
    for attempt in range(4):
        cmd = ["curl", "-s", "--compressed", "-m", "170", "-L"] + (["-o", dest] if dest else []) + ["-w", "%{http_code}"] + args
        r = subprocess.run(cmd, capture_output=True, text=True)
        code = r.stdout[-3:] if dest else None
        if dest and code in ("429", "503", "000"):
            log("   backoff", code, "attempt", attempt)
            time.sleep(60 * (attempt + 1))
            continue
        return r.stdout
    return ""


def cdx(aid, slug):
    out = os.path.join(W, f"cdx3_{aid}.json")
    if os.path.exists(out) and os.path.getsize(out) > 5:
        return json.load(open(out))
    url = f"apps.apple.com/us/app/{slug}"
    q = ["-G", "https://web.archive.org/cdx/search/cdx", "--data-urlencode", f"url={url}", "--data-urlencode", "matchType=prefix",
         "--data-urlencode", "from=20250901", "--data-urlencode", "to=20261016", "--data-urlencode", "output=json",
         "--data-urlencode", "fl=timestamp,original", "--data-urlencode", "filter=statuscode:200",
         "--data-urlencode", f"filter=original:.*id{aid}.*", "--data-urlencode", "collapse=timestamp:8"]
    for attempt in range(4):
        r = subprocess.run(["curl", "-s", "--compressed", "-m", "170"] + q, capture_output=True, text=True)
        try:
            rows = json.loads(r.stdout)[1:]
            json.dump(rows, open(out, "w"))
            return rows
        except Exception:
            log("   cdx retry", aid, r.stdout[:80])
            time.sleep(45 * (attempt + 1))
    return []


def pick(rows):
    # keep plain English page captures (no locale param), spaced >= GAP days
    keep, last = [], None
    for ts, orig in sorted(rows):
        u = urllib.parse.unquote(orig)
        if re.search(r"[?&]l=", u):
            continue
        if re.search(r"[?&](ign-|pt=|ct=|campaign|utm|irclickid)", u):
            continue
        d = datetime.datetime.strptime(ts[:8], "%Y%m%d")
        if last is None or (d - last).days >= GAP:
            keep.append((ts, orig))
            last = d
    return keep


results = {}
for aid, (name, slug) in APPS.items():
    if only and aid not in only:
        continue
    rows = cdx(aid, slug)
    sel = pick(rows)
    log(f"== {name} {aid}: {len(rows)} captures, selected {len(sel)}")
    time.sleep(3)
    for ts, orig in sel:
        dest = os.path.join(W, f"{aid}_{ts}.page.txt")
        if not (os.path.exists(dest) and os.path.getsize(dest) > 20000):
            curl([f"https://web.archive.org/web/{ts}id_/{orig}"], dest)
            time.sleep(5)
        try:
            pg = parse_page(dest)
        except Exception as e:  # noqa
            pg = {"error": repr(e)}
        json.dump(pg, open(os.path.join(W, f"{aid}_{ts}.parsed.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        nev = len(pg.get("app_events") or [])
        log(f"   {ts} events={nev} iap={len(pg.get('iap_list') or [])} err={pg.get('error')}")
        results.setdefault(aid, []).append({"ts": ts, "orig": orig, "events": pg.get("app_events"), "iap": pg.get("iap_list"),
                                            "subs": pg.get("subscriptions_shelf"), "subtitle": pg.get("subtitle"),
                                            "latest_version": pg.get("latest_version")})
json.dump(results, open(os.path.join(BASE, "raw", "events_harvest.json" if not only else f"events_harvest_{'_'.join(sorted(only))}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
log("DONE")
