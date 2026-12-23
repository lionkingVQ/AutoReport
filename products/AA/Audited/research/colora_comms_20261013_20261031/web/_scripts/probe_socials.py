"""Do kenh xa hoi/cong dong khac cua Colora (khong phai IG/TikTok/YouTube/Facebook da lam): Threads, X, Pinterest, Reddit, Bluesky,
LinkedIn, Discord. Moi nen tang: handle ung vien + handle DOI CHUNG (bia) de phat hien WAF tra cung mot trang.
Chay: python -X utf8 -I probe_socials.py
"""
import hashlib
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

CTRL = "zzzcoloractrl8f3a2"
CANDS = ["colora_app", "getcolora", "coloraapp", "colora"]
OUT = {"collected_utc": W.now_utc(), "results": []}


def summarize(t):
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
    og = {m[0]: m[1] for m in re.findall(r'<meta (?:property|name)="(og:title|og:description|description|twitter:title)" content="([^"]*)"', t)}
    return (title.group(1).strip()[:140] if title else None), {k: v[:200] for k, v in og.items()}


def probe(platform, url_fmt, handles, ua="chrome"):
    for h in handles + [CTRL]:
        url = url_fmt.format(h=h)
        r = W.fetch(url, label=f"social-{platform}", ua=ua, timeout=40, save=False)
        title, og = summarize(r["text"])
        rec = {"platform": platform, "handle": h, "control": h == CTRL, "url": url, "status": r["status"], "final": r["final_url"],
               "bytes": len(r["content"]), "sha": hashlib.sha256(r["content"]).hexdigest()[:12], "title": title, "og": og, "error": r["error"]}
        OUT["results"].append(rec)
        print(f"{platform:10} {h:20} {r['status']} {len(r['content']):7} {rec['sha']} | {title} | {json.dumps(og, ensure_ascii=False)[:230]} | {r['error'][:90]}")
        time.sleep(0.8)


probe("threads", "https://www.threads.com/@{h}", CANDS)
probe("x", "https://x.com/{h}", ["colora_app", "getcolora"])
probe("pinterest", "https://www.pinterest.com/{h}/", CANDS)
probe("reddit_sub", "https://www.reddit.com/r/{h}/about.json", ["colora", "coloraapp", "getcolora"], ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-bot")
probe("bluesky", "https://public.api.bsky.app/xrpc/app.bsky.actor.getProfile?actor={h}", ["getcolora.com", "colora.bsky.social", "colora-app.bsky.social"])
probe("linkedin", "https://www.linkedin.com/company/{h}/", ["colora-app", "getcolora", "af10-srl", "af10"])
probe("mastodon", "https://mastodon.social/@{h}", ["colora_app", "getcolora"])
(W.WEB / "social_probe.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
