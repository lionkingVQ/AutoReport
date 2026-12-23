"""Merge all parsed App Store captures (Wayback + live read) into:
  raw/events_merged.json   (unique in-app events per app with first/last capture seen)
  raw/versions_merged.json (unique release notes per app)
  raw/iap_timeline.json    (IAP/subscription lists over time per app)
and print compact reports. Public Wayback + live store pages only.
"""
import glob, json, os, re, sys, collections

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
RAW = os.path.join(BASE, "raw")
NAMES = {
    "1183717726": "Lake", "1062006344": "Pigment", "6752579720": "Infinity Coloring Book", "1517805311": "Color Pop",
    "1027352017": "Recolor", "1009442510": "Colorfy", "6741319460": "Cozy Home", "6745823845": "Color Goods",
    "6755427681": "Colora", "1407852246": "Happy Color", "1557392270": "Zen Color", "1274972321": "Pixel Art (Easybrain)",
    "1420058690": "Paint by Number (Oakever)", "1528595748": "Finch", "571800810": "Calm", "493145008": "Headspace",
}

events = {}      # key -> dict
versions = {}    # (aid, version, date) -> dict
iaps = collections.defaultdict(dict)  # aid -> {ts_or_date: [(name, price)]}
subs = collections.defaultdict(dict)


def add_event(aid, ev, src_ts, canonical):
    if not ev.get("title"):
        return
    key = (aid, ev.get("title"), (ev.get("startDate") or "")[:10])
    e = events.setdefault(key, {"aid": aid, "app": NAMES[aid], "title": ev.get("title"), "subtitle": ev.get("subtitle"),
                                "detail": ev.get("detail"), "start": ev.get("startDate"), "end": ev.get("endDate"),
                                "kind": ev.get("kind"), "badge": ev.get("appEventBadgeKind"), "event_id": ev.get("appEventId"),
                                "promo_start": ev.get("promotionStartDate"), "seen": []})
    if ev.get("promotionStartDate") and not e.get("promo_start"):
        e["promo_start"] = ev.get("promotionStartDate")
    e["seen"].append({"ts": src_ts, "url": canonical})
    # keep latest known end date (events can be extended)
    if ev.get("endDate") and (not e["end"] or ev["endDate"] > e["end"]):
        e["end"] = ev["endDate"]


_LIVE = {a: r["page"].get("canonical") for a, r in json.load(open(os.path.join(RAW, "parsed", "_all.json"), encoding="utf-8")).items()}


def ingest(aid, ts, pg):
    if not pg or "error" in pg:
        return
    can = pg.get("canonical") or _LIVE.get(aid)
    for ev in pg.get("app_events") or []:
        add_event(aid, ev, ts, can)
    for v in pg.get("version_history") or []:
        k = (aid, v.get("version"), v.get("date"))
        if k not in versions:
            versions[k] = {"aid": aid, "app": NAMES[aid], "version": v.get("version"), "date": v.get("date"), "text": v.get("text"), "first_seen": ts, "url": can}
    if pg.get("latest_version"):
        v = pg["latest_version"]
        ver = (v.get("version") or "").replace("Version ", "")
        k = (aid, ver, v.get("date"))
        if k not in versions:
            versions[k] = {"aid": aid, "app": NAMES[aid], "version": ver, "date": v.get("date"), "text": v.get("text"), "first_seen": ts, "url": can}
    if pg.get("iap_list"):
        iaps[aid][ts] = [tuple(x) for x in pg["iap_list"]]
    if pg.get("subscriptions_shelf"):
        subs[aid][ts] = [(s.get("title"), s.get("productDescription"), s.get("price"), s.get("productIdentifier")) for s in pg["subscriptions_shelf"]]


# wayback captures
for f in sorted(glob.glob(os.path.join(RAW, "wayback", "*_*.parsed.json"))):
    m = re.match(r"(\d+)_(\d+)\.parsed\.json", os.path.basename(f))
    if not m:
        continue
    aid, ts = m.group(1), m.group(2)
    if aid not in NAMES:
        continue
    try:
        pg = json.load(open(f, encoding="utf-8"))
    except Exception:
        continue
    ingest(aid, ts, pg)

# live read (17/10/2026)
for f in glob.glob(os.path.join(RAW, "parsed", "[0-9]*.json")):
    aid = os.path.basename(f).split(".")[0]
    rec = json.load(open(f, encoding="utf-8"))
    ingest(aid, "live20261017", rec["page"])

out_e = sorted(events.values(), key=lambda e: (e["app"], e["start"] or ""))
json.dump(out_e, open(os.path.join(RAW, "events_merged.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
out_v = sorted(versions.values(), key=lambda v: (v["app"], v["date"] or ""))
json.dump(out_v, open(os.path.join(RAW, "versions_merged.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump({"iap": {a: {t: v for t, v in d.items()} for a, d in iaps.items()},
           "subs": {a: {t: v for t, v in d.items()} for a, d in subs.items()}},
          open(os.path.join(RAW, "iap_timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("events", len(out_e), "versions", len(out_v), "apps with iap", len(iaps))
cnt = collections.Counter(e["app"] for e in out_e)
print(dict(cnt))

if "--iap" in sys.argv:
    for aid, d in iaps.items():
        prev = None
        print("==", NAMES[aid])
        for ts in sorted(d):
            cur = sorted(set(d[ts]))
            if cur != prev:
                print("  ", ts, "; ".join(f"{n}={p}" for n, p in cur))
                prev = cur
