"""v22: thu lai cac muc 'blocked' cua agent thu thap bang DUONG MOI (cong khai, khong dang nhap, khong gia mao UA crawler):
X (og + embed syndication), Threads (threads.com/.net), Pinterest RSS, Bluesky public AppView API, Reddit (Arctic Shift tim theo tu khoa + tac gia, RSS).
Ghi loi nguyen van."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc(), "tries": []}


def rec(name, url, **kw):
    r = vlib.fetch(url, label="v22_" + name, ua=kw.pop("ua", "chrome126"), tag=name, timeout=kw.pop("timeout", 45), **kw)
    t = r["text"]
    og = {}
    for k in ("og:title", "og:description", "twitter:title", "twitter:description"):
        m = re.search(rf'(?:property|name)="{k}" content="([^"]*)"', t)
        if m:
            og[k] = m.group(1)[:200]
    row = {"name": name, "url": url, "status": r["status"], "bytes": len(r["content"]), "error": r["error"], "ctype": r["headers"].get("Content-Type", ""),
           "og": og, "head": re.sub(r"\s+", " ", vlib.html_text(t) if "html" in r["headers"].get("Content-Type", "") else t)[:260]}
    out["tries"].append(row)
    print(name, r["status"], len(r["content"]), og.get("og:description") or row["head"][:120], r["error"][:80])
    return r


# ---- X
rec("x_getcolora_http", "https://x.com/getcolora")
rec("x_colora_app_http", "https://x.com/colora_app")
rec("x_syndication_getcolora", "https://syndication.twitter.com/srv/timeline-profile/screen-name/getcolora")
rec("x_syndication_didiplums", "https://syndication.twitter.com/srv/timeline-profile/screen-name/didiplums")
# ---- Threads
rec("threads_com", "https://www.threads.com/@colora_app")
rec("threads_net", "https://www.threads.net/@colora_app")
rec("threads_control", "https://www.threads.com/@zzzcontrol9d2f81x")
# ---- Pinterest RSS
for h in ("getcolora", "colora_app", "didiplums"):
    rec(f"pin_rss_{h}", f"https://www.pinterest.com/{h}/feed.rss")
# ---- Bluesky public API
for a in ("colora.bsky.social", "getcolora.com", "didiplums.bsky.social", "colora.app", "coloraapp.bsky.social", "zzzcontrol9d2f81x.bsky.social"):
    rec("bsky_" + a, f"https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor={a}")
# ---- Reddit: Arctic Shift theo tu khoa (kho luu tru; co do tre)
AS = "https://arctic-shift.photon-reddit.com/api"
for q in ("getcolora", "getcolora.com", "colora app", "Colora coloring app"):
    rec("as_posts_" + q.replace(" ", "_"), f"{AS}/posts/search?query={q.replace(' ', '%20')}&after=2026-10-01&before=2026-11-04&limit=50&sort=desc")
rec("as_comments_getcolora", f"{AS}/comments/search?body=getcolora&after=2026-10-01&before=2026-11-04&limit=50&sort=desc")
rec("as_didi_author_posts", f"{AS}/posts/search?author=didiplums&limit=20&sort=desc")
rec("as_didi_author_comments", f"{AS}/comments/search?author=didiplums&limit=20&sort=desc")
rec("as_colora_app_author", f"{AS}/posts/search?author=colora_app&limit=20&sort=desc")
rec("as_colora_author", f"{AS}/posts/search?author=getcolora&limit=20&sort=desc")
# ---- Reddit RSS (tien le trong repo)
rec("reddit_rss_didi", "https://www.reddit.com/user/didiplums/submitted/.rss")
(vlib.VERIFY / "v22_blocked_retry.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
