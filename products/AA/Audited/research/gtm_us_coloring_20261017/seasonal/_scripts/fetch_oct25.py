"""Fetch extra Wayback captures near 2025-10-18 and 2025-10-30 for each app (Halloween 2025 coverage). Polite: 6s gap, backoff on 429."""
import json, os, re, subprocess, sys, time, urllib.parse, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fetch_apps import parse_page  # noqa

BASE = os.path.abspath(os.path.join(HERE, ".."))
W = os.path.join(BASE, "raw", "wayback")
APPS = ["1183717726", "1062006344", "1517805311", "1009442510", "1407852246", "1557392270", "1274972321", "1420058690", "1528595748"]
TARGETS = [datetime.date(2025, 10, 18), datetime.date(2025, 10, 30)]


def pick(aid):
    p = os.path.join(W, f"cdx3_{aid}.json")
    if not os.path.exists(p):
        return []
    rows = json.load(open(p))
    cands = []
    for ts, orig in rows:
        u = urllib.parse.unquote(orig)
        if re.search(r"[?&]l=", u) or re.search(r"[?&](ign-|pt=|ct=|campaign|utm|irclickid|at=)", u):
            continue
        d = datetime.datetime.strptime(ts[:8], "%Y%m%d").date()
        if datetime.date(2025, 10, 8) <= d <= datetime.date(2025, 11, 4):
            cands.append((ts, orig, d))
    chosen = []
    for t in TARGETS:
        if not cands:
            break
        best = min(cands, key=lambda c: abs((c[2] - t).days))
        if best not in chosen and all(abs((best[2] - c[2]).days) >= 6 for c in chosen):
            chosen.append(best)
    return chosen


for aid in APPS:
    for ts, orig, d in pick(aid):
        dest = os.path.join(W, f"{aid}_{ts}.page.txt")
        if not (os.path.exists(dest) and os.path.getsize(dest) > 20000):
            for attempt in range(4):
                r = subprocess.run(["curl", "-s", "--compressed", "-m", "170", "-L", "-o", dest, "-w", "%{http_code}",
                                    f"https://web.archive.org/web/{ts}id_/{orig}"], capture_output=True, text=True)
                if r.stdout[-3:] in ("429", "503", "000"):
                    print("   backoff", r.stdout[-3:], flush=True)
                    time.sleep(60 * (attempt + 1))
                    continue
                break
            time.sleep(6)
        pg = parse_page(dest)
        json.dump(pg, open(os.path.join(W, f"{aid}_{ts}.parsed.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(aid, ts, "events", len(pg.get("app_events") or []), "err", pg.get("error"), flush=True)
print("DONE")
