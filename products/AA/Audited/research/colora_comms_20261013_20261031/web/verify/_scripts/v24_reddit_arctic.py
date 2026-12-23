"""v24: Reddit qua kho luu tru Arctic Shift (cong khai): (1) bai + binh luan cua tac gia didiplums (moi nhat), (2) tim 'colora'/'getcolora' trong cac
subreddit tren chu de to mau/marker/app trong cua so 2026-10-13..31; ghi do tre cua kho."""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

AS = "https://arctic-shift.photon-reddit.com/api"
out = {"read_utc": vlib.now_utc(), "queries": {}}


def get(name, url, retries=3):
    for i in range(retries):
        r = vlib.fetch(url, label="v24_" + name, ua="chrome126", tag="as_" + name, save=False, timeout=60)
        if r["status"] == 200:
            return r
        time.sleep(6 * (i + 1))
    return r


def utc(ts):
    import datetime as dt
    return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


r = get("didi_posts", f"{AS}/posts/search?author=didiplums&limit=100&sort=desc")
try:
    j = json.loads(r["text"])["data"]
except Exception:
    j = []
out["queries"]["didi_posts"] = {"status": r["status"], "n": len(j), "newest": utc(j[0]["created_utc"]) if j else None,
                                "items": [{"utc": utc(x["created_utc"]), "sub": x.get("subreddit"), "title": x.get("title")[:100]} for x in j[:12]]}
print("didi posts", r["status"], len(j), out["queries"]["didi_posts"]["newest"])
r = get("didi_comments", f"{AS}/comments/search?author=didiplums&limit=100&sort=desc")
try:
    c = json.loads(r["text"])["data"]
except Exception:
    c = []
out["queries"]["didi_comments"] = {"status": r["status"], "n": len(c), "newest": utc(c[0]["created_utc"]) if c else None,
                                   "items": [{"utc": utc(x["created_utc"]), "sub": x.get("subreddit"), "body": (x.get("body") or "")[:120]} for x in c[:8]]}
print("didi comments", r["status"], len(c), out["queries"]["didi_comments"]["newest"])
for it in out["queries"]["didi_comments"]["items"][:5]:
    print("   ", it)

subs = ["Ohuhu", "coloring", "adultcoloring", "alcoholmarkers", "ColoringBooks", "ipad", "iPadApps", "procreate", "colorists", "AppleWatch", "iosapps", "AppHookup",
        "SideProject", "indiegames", "cozygames", "cozy", "ColorizeMyPhoto", "CrayolaMarkers", "Markers", "copic", "ohuhumarkers", "Coloring_Books", "adultcolouring"]
hits = {}
for s in subs:
    for q in ("colora", "getcolora"):
        r = get(f"s_{s}_{q}", f"{AS}/posts/search?subreddit={s}&query={q}&after=2026-09-25&before=2026-11-04&limit=50&sort=desc", retries=2)
        try:
            d = json.loads(r["text"])["data"] or []
        except Exception:
            d = []
        key = f"{s}:{q}"
        hits[key] = {"status": r["status"], "n": len(d), "items": [{"utc": utc(x["created_utc"]), "title": (x.get("title") or "")[:100],
                                                                    "url": "https://www.reddit.com" + (x.get("permalink") or "")} for x in d[:5]]}
        if d:
            print("HIT", key, len(d), hits[key]["items"][:2])
    time.sleep(0.5)
out["queries"]["sub_search"] = hits
# do tre cua kho: bai moi nhat cua r/Ohuhu
r = get("ohuhu_newest", f"{AS}/posts/search?subreddit=Ohuhu&limit=3&sort=desc")
try:
    d = json.loads(r["text"])["data"]
    out["queries"]["ohuhu_newest"] = [utc(x["created_utc"]) for x in d]
    print("r/Ohuhu newest in archive:", out["queries"]["ohuhu_newest"])
except Exception as e:  # noqa: BLE001
    print("ohuhu newest err", e)
(vlib.VERIFY / "v24_reddit_arctic.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved; non-empty queries:", [k for k, v in hits.items() if v["n"]])
