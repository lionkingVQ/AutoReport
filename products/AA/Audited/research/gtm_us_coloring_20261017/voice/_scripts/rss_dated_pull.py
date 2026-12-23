"""Supplementary pull: same PUBLIC Apple RSS endpoint as scripts/store_reviews_rss_pull.py, but KEEPS the `updated` date of each review
(the repo tool drops it). Used only to (a) get the date window of each app's 500-review sample, (b) mark reviews inside the 90-day window.
Output: raw/rss_reviews_us_dated/rss_dated_<appid>_us.csv
"""
import json, sys, time, urllib.request, urllib.error, csv, pathlib
sys.stdout.reconfigure(encoding="utf-8")
BASE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw")
OUT = BASE / "rss_reviews_us_dated"; OUT.mkdir(exist_ok=True)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"
APPS = {"Lake":"1183717726","Pigment":"1062006344","Infinity":"6752579720","ColorPop":"1517805311","Recolor":"1027352017","Colorfy":"1009442510",
        "CozyHome":"6741319460","ColorGoods":"6745823845","Colora":"6755427681","HappyColor":"1407852246","ZenColor":"1557392270",
        "PixelArt":"1274972321","PaintByNumber":"1420058690","Finch":"1528595748","Calm":"571800810","Headspace":"493145008"}
RSS = "https://itunes.apple.com/us/rss/customerreviews/page={page}/id={app}/sortby=mostrecent/json"

def fetch(url, tries=3):
    for a in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            if e.code in (403, 404): return None
            time.sleep(1.5*(a+1))
        except Exception:
            time.sleep(1.5*(a+1))
    return None

lab = lambda x: ((x or {}).get("label") or "").strip() if isinstance(x, dict) else ""
for name, app in APPS.items():
    rows, seen = [], set()
    for page in range(1, 11):
        p = fetch(RSS.format(page=page, app=app))
        if not p: break
        raw = (p.get("feed") or {}).get("entry") or []
        if isinstance(raw, dict): raw = [raw]
        batch = [e for e in raw if "im:rating" in e]
        if not batch: break
        fresh = 0
        for e in batch:
            rid = lab(e.get("id"))
            if not rid or rid in seen: continue
            seen.add(rid); fresh += 1
            rows.append(dict(app=name, app_id=app, review_id=rid, updated=lab(e.get("updated")), rating=lab(e.get("im:rating")),
                             title=lab(e.get("title")), content=lab(e.get("content")).replace("\n", " "),
                             app_version=lab(e.get("im:version")), vote_sum=lab(e.get("im:voteSum")), vote_count=lab(e.get("im:voteCount"))))
        if not fresh: break
        time.sleep(0.4)
    with (OUT / f"rss_dated_{app}_us.csv").open("w", encoding="utf-8-sig", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["app","app_id","review_id","updated","rating","title","content","app_version","vote_sum","vote_count"])
        w.writeheader(); w.writerows(rows)
    ds = sorted(r["updated"] for r in rows if r["updated"])
    print(f"{name:14} {app:11} n={len(rows):4}  {ds[0][:10] if ds else '-'} -> {ds[-1][:10] if ds else '-'}")
