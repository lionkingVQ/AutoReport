"""Tai + luu text cac trang bo sung phat hien trong crawl: /legal/cookies, /legal/dmca, /app,
cac tep .well-known, ads.txt, app-ads.txt. Chay: python -X utf8 -I fetch_extra_pages.py"""
import sys, time, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W

BASE = "https://getcolora.com"
URLS = ["/legal/cookies", "/legal/dmca", "/app", "/.well-known/apple-app-site-association", "/.well-known/assetlinks.json",
        "/ads.txt", "/app-ads.txt"]
res = {}
for p in URLS:
    r = W.fetch(BASE + p, label="extra", ua="chrome")
    rec = {"status": r["status"], "bytes": len(r["content"]), "sha": r["sha"][:16], "headers": r["headers"], "saved": r["saved"], "history": r["history"]}
    ct = r["headers"].get("Content-Type", "")
    if r["status"] == 200 and "html" in ct:
        txt = W.html_text(r["text"])
        f = W.PAGES / f"{W.slug(BASE + p)}__chrome.txt"
        f.write_text(txt, encoding="utf-8")
        rec["text_file"] = str(f.relative_to(W.REPO)).replace("\\", "/")
        print("=====", p, r["status"], r["bytes"] if "bytes" in r else len(r["content"]))
        print(txt[:6000])
    else:
        print("=====", p, r["status"], ct)
        print(r["text"][:1500])
    res[p] = rec
    time.sleep(0.4)
(W.WEB / "extra_pages_summary.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
