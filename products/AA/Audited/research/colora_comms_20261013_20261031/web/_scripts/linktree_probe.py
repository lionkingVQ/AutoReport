"""Doc link-in-bio https://linktr.ee/didiplums (HTTP truoc, Playwright neu bi chan). Trich __NEXT_DATA__ -> danh sach link."""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

URL = "https://linktr.ee/didiplums"
out = {"collected_utc": W.now_utc(), "http": {}, "playwright": {}}
for ua in ("chrome", "iphone", "curl"):
    r = W.fetch(URL, label="linktree", ua=ua, timeout=60, tag="lt")
    out["http"][ua] = {"status": r["status"], "bytes": len(r["content"]), "sha": r["sha"][:16], "final_url": r["final_url"],
                       "headers": r["headers"], "error": r["error"], "saved": r["saved"]}
    print(ua, r["status"], len(r["content"]), r["final_url"], r["error"])
    time.sleep(1)
    if r["status"] == 200:
        t = r["text"]
        m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', t, re.S)
        print("  next_data:", bool(m))
        if m:
            try:
                d = json.loads(m.group(1))
                (W.PAGES / "linktree_didiplums__next_data.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
                pp = d.get("props", {}).get("pageProps", {})
                acc = pp.get("account", {}) or {}
                print("  account keys:", list(acc.keys())[:30])
                print("  pageTitle:", acc.get("pageTitle"), "| desc:", acc.get("description"))
                print("  profilePicture:", acc.get("profilePictureUrl"))
                links = pp.get("links", []) or acc.get("links", []) or []
                print("  links:", len(links))
                for L in links:
                    print("   -", L.get("position"), L.get("type"), "|", L.get("title"), "|", L.get("url"), "| locked:", L.get("locked"))
                    for sub in (L.get("links") or []):
                        print("       *", sub.get("title"), "|", sub.get("url"))
                print("  socialLinks:", json.dumps(pp.get("socialLinks"), ensure_ascii=False)[:800])
                print("  integrations:", json.dumps(pp.get("integrations"), ensure_ascii=False)[:500])
            except Exception as e:  # noqa: BLE001
                print("  parse error:", e)
        break
