"""Tham do website cua nguoi sang lap: didiplums.com (+www), colors.didiplums.com, newsletter.didiplums.com.
In: status, nen tang (header/meta), title, link noi bo, sitemap, robots.
Chay: python -X utf8 -I probe_didiplums_sites.py
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

HOSTS = ["https://www.didiplums.com/", "https://didiplums.com/", "https://colors.didiplums.com/",
         "https://newsletter.didiplums.com/"]
res = {}
for u in HOSTS:
    r = W.fetch(u, label="didi-site", ua="chrome", timeout=60, tag="ds")
    t = r["text"]
    title = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
    gen = re.findall(r'<meta[^>]+name="generator"[^>]+content="([^"]+)"', t)
    shop = "cdn.shopify.com" in t or "Shopify" in t
    sq = "squarespace" in t.lower()
    wix = "wixstatic" in t.lower()
    webf = "webflow" in t.lower()
    nxt = "__NEXT_DATA__" in t or "_next/static" in t
    print("==", u, r["status"], r["final_url"], len(r["content"]), r["sha"][:12], "| title:", (title.group(1).strip()[:100] if title else None),
          "| gen:", gen, "| shopify:", shop, "squarespace:", sq, "wix:", wix, "webflow:", webf, "next:", nxt)
    print("   headers:", {k: v[:80] for k, v in r["headers"].items() if k in ("Server", "Last-Modified", "ETag", "Cache-Control", "Content-Type", "Age")})
    print("   error:", r["error"])
    res[u] = {"status": r["status"], "final_url": r["final_url"], "bytes": len(r["content"]), "sha": r["sha"][:16],
              "title": title.group(1).strip() if title else None, "headers": r["headers"], "saved": r["saved"],
              "platform": {"shopify": shop, "squarespace": sq, "wix": wix, "webflow": webf, "next": nxt}}
    if r["status"] == 200 and "html" in r["headers"].get("Content-Type", ""):
        links = W.links_of(t, r["final_url"])
        host = re.sub(r"^https?://([^/]+).*", r"\1", r["final_url"])
        internal = sorted({L["url"].split("#")[0] for L in links if L["tag"] == "a" and host in L["url"]})
        external = sorted({L["url"].split("#")[0] for L in links if L["tag"] == "a" and host not in L["url"]})
        print("   internal:", len(internal), internal[:40])
        print("   external:", len(external), [e[:110] for e in external[:40]])
        txt = W.html_text(t)
        (W.PAGES / f"{W.slug(r['final_url'])}__chrome.txt").write_text(txt, encoding="utf-8")
        print("   text head:", txt[:700].replace("\n", " | "))
    time.sleep(0.8)
for base in ("https://www.didiplums.com", "https://colors.didiplums.com", "https://newsletter.didiplums.com"):
    for p in ("/robots.txt", "/sitemap.xml"):
        r = W.fetch(base + p, label="didi-site-meta", ua="chrome", timeout=45, tag="dsm")
        print("--", base + p, r["status"], len(r["content"]), (r["text"][:300].replace("\n", " ") if r["status"] == 200 else ""))
        time.sleep(0.5)
(W.WEB / "didiplums_sites_probe.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
