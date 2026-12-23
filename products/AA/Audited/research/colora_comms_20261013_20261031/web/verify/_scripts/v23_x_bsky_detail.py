"""v23: (1) phan tich __NEXT_DATA__ cua embed timeline X (syndication) cho getcolora/didiplums; (2) Bluesky public API: profile + author feed cua
didiplums.bsky.social va colora.bsky.social (so bai, ngay moi nhat, bai trong cua so 2026-10-13..31, nhac Colora)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

out = {"read_utc": vlib.now_utc(), "x": {}, "bsky": {}}
for h in ("getcolora", "didiplums", "colora_app"):
    r = vlib.fetch(f"https://syndication.twitter.com/srv/timeline-profile/screen-name/{h}", label="v23_x_synd", ua="chrome126", tag="xs_" + h)
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', r["text"], re.S)
    info = {"status": r["status"], "bytes": len(r["content"])}
    if m:
        j = json.loads(m.group(1))
        pp = j["props"]["pageProps"]
        info["pageProps_keys"] = sorted(pp.keys())
        tl = pp.get("timeline", {}) or {}
        entries = tl.get("entries", []) if isinstance(tl, dict) else []
        info["n_entries"] = len(entries)
        info["hasResults"] = pp.get("contextProvider", {}).get("hasResults")
        info["headerProps"] = {k: pp.get("headerProps", {}).get(k) for k in ("screenName", "statsText", "userId", "formattedFollowersCount")} if isinstance(pp.get("headerProps"), dict) else None
        info["entries_sample"] = []
        for e in entries[:10]:
            c = e.get("content", {}).get("tweet", {})
            info["entries_sample"].append({"created_at": c.get("created_at"), "text": (c.get("full_text") or c.get("text") or "")[:140]})
    out["x"][h] = info
    print("X", h, {k: info.get(k) for k in ("status", "n_entries", "hasResults", "headerProps")})
    for s in info.get("entries_sample", [])[:5]:
        print("    ", s)

for a in ("didiplums.bsky.social", "colora.bsky.social"):
    pr = vlib.fetch(f"https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor={a}", label="v23_bsky_profile", ua="chrome126", tag="bp_" + a, save=False)
    prj = json.loads(pr["text"]) if pr["status"] == 200 else {}
    fr = vlib.fetch(f"https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed?actor={a}&limit=50&filter=posts_and_author_threads", label="v23_bsky_feed", ua="chrome126", tag="bf_" + a, save=False)
    frj = json.loads(fr["text"]) if fr["status"] == 200 else {}
    posts = []
    for it in frj.get("feed", []):
        p = it.get("post", {})
        rec = p.get("record", {})
        posts.append({"createdAt": rec.get("createdAt"), "text": (rec.get("text") or "")[:160], "indexedAt": p.get("indexedAt"),
                      "repost": bool(it.get("reason"))})
    info = {"profile": {k: prj.get(k) for k in ("handle", "displayName", "description", "followersCount", "followsCount", "postsCount", "createdAt", "indexedAt")},
            "n_feed": len(posts), "posts": posts[:30]}
    info["in_window"] = [p for p in posts if p["createdAt"] and "2026-10-13" <= p["createdAt"][:10] <= "2026-10-31"]
    info["mention_colora"] = [p for p in posts if re.search(r"\bcolora\b", p["text"], re.I)]
    out["bsky"][a] = info
    print("BSKY", a, info["profile"])
    print("   feed n:", len(posts), "newest:", posts[0]["createdAt"] if posts else None, "in window:", len(info["in_window"]), "mention Colora:", len(info["mention_colora"]))
    for p in posts[:6]:
        print("     ", p["createdAt"], p["text"][:100].replace("\n", " "))
(vlib.VERIFY / "v23_x_bsky_detail.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
