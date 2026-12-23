"""Ho so khac cua nguoi sang lap (khong phai IG/TikTok/YouTube/Facebook/Linktree/beehiiv da lam): Amazon author, Etsy, Patreon, X, Pinterest.
Moi nen tang kem handle DOI CHUNG de phat hien WAF tra cung mot trang. Chay: python -X utf8 -I probe_founder_other.py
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
T = [
    ("amazon_author", "https://www.amazon.com/stores/Didi-Plums/author/B0DCT753WV"),
    ("etsy_didiplums", "https://www.etsy.com/shop/didiplums"),
    ("etsy_control", f"https://www.etsy.com/shop/{CTRL}"),
    ("patreon_didiplums", "https://www.patreon.com/didiplums"),
    ("patreon_control", f"https://www.patreon.com/{CTRL}"),
    ("x_didiplums", "https://x.com/didiplums"),
    ("x_control", f"https://x.com/{CTRL}"),
    ("mybook_spooky", "https://mybook.to/spookynights"),
]
out = []
for key, url in T:
    r = W.fetch(url, label=f"founder-{key}", ua="chrome", timeout=45, tag=key, save=False)
    t = r["text"]
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
    og = {m[0]: m[1][:200] for m in re.findall(r'<meta (?:property|name)="(og:title|og:description|description)" content="([^"]*)"', t)}
    low = t.lower()
    flags = [k for k in ("captcha", "robot check", "enter the characters", "verify you are human", "access denied", "sign in", "log in") if k in low]
    rec = {"key": key, "url": url, "status": r["status"], "final": r["final_url"], "bytes": len(r["content"]), "sha": hashlib.sha256(r["content"]).hexdigest()[:12],
           "title": title.group(1).strip()[:120] if title else None, "og": og, "flags": flags, "error": r["error"]}
    out.append(rec)
    print(f"{key:18} {r['status']} {len(r['content']):7} {rec['sha']} | final={r['final_url'][:80]} | {rec['title']} | {json.dumps(og, ensure_ascii=False)[:200]} | {flags} | {r['error'][:80]}")
    time.sleep(1.0)
(W.WEB / "founder_other_probe.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
