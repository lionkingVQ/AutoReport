"""Crawl getcolora.com (<= 2 tang) + thu duong dan pho bien + control soft-404.
Chay: python -X utf8 -I crawl_site.py
Ghi: web/pages/*.txt, web/site_summary.json, web/fetch_log.csv (qua webfetch.py)
"""
import json
import sys
import time
from pathlib import Path
from urllib.parse import urlparse, urldefrag

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

BASE = "https://getcolora.com"
CORE = ["/", "/support", "/legal/privacy", "/legal/terms", "/robots.txt", "/sitemap.xml", "/sitemap_index.xml"]
WELL = ["/.well-known/apple-app-site-association", "/apple-app-site-association", "/.well-known/assetlinks.json",
        "/.well-known/security.txt", "/humans.txt", "/llms.txt", "/ads.txt", "/app-ads.txt", "/favicon.ico",
        "/manifest.json", "/site.webmanifest", "/feed", "/rss", "/rss.xml", "/feed.xml", "/atom.xml", "/index.xml"]
COMMON = ["blog", "press", "changelog", "community", "challenge", "challenges", "events", "download", "app", "help",
          "faq", "about", "news", "updates", "whats-new", "releases", "careers", "jobs", "contact", "team", "gallery",
          "creators", "artists", "shop", "store", "invite", "refer", "redeem", "gift", "partners", "brand", "media",
          "presskit", "press-kit", "free", "daily", "spooky", "halloween", "holiday", "advent", "ohuhu", "didi",
          "didiplums", "legal", "legal/cookies", "legal/community-guidelines", "community-guidelines", "guidelines",
          "terms", "privacy", "dmca", "copyright", "report", "delete-account", "account-deletion", "support/faq",
          "support/contact", "support/delete-account", "premium", "pricing", "subscription", "subscribe", "newsletter",
          "discord", "ambassador", "ambassadors", "creator", "creator-program", "affiliate", "promo", "offer",
          "link", "l", "go", "r", "s", "dl", "install", "get", "ios", "android", "apple", "play", "api",
          "api/newsletter/subscribe", "api/health", "status"]
CONTROL = "/zzz-nonexistent-9d2f81-colora-control"


def text_to_file(url, html, ua):
    txt = W.html_text(html)
    p = W.PAGES / f"{W.slug(url)}__{ua}.txt"
    p.write_text(txt, encoding="utf-8")
    return str(p.relative_to(W.REPO)).replace("\\", "/"), txt


def main():
    summary = {"collected_utc": W.now_utc(), "pages": {}, "paths": {}, "external": {}, "control": {}}
    sess = W.requests.Session()

    # 0) control
    c = W.fetch(BASE + CONTROL, label="control-404", ua="chrome", session=sess)
    summary["control"] = {"status": c["status"], "sha": c["sha"][:16], "bytes": len(c["content"]),
                          "final_url": c["final_url"], "headers": c["headers"], "error": c["error"]}
    control_sha = c["sha"]
    time.sleep(0.5)

    # 1) core pages: home with 3 UAs, others chrome
    for path in CORE:
        for ua in (["chrome", "iphone", "curl"] if path == "/" else ["chrome"]):
            url = BASE + path
            r = W.fetch(url, label="core", ua=ua, session=sess)
            rec = {"status": r["status"], "final_url": r["final_url"], "bytes": len(r["content"]), "sha": r["sha"][:16],
                   "headers": r["headers"], "saved": r["saved"], "error": r["error"], "history": r["history"],
                   "same_as_control": (r["sha"] == control_sha and bool(r["sha"]))}
            if r["ok"] and r["status"] == 200 and "html" in r["headers"].get("Content-Type", ""):
                rec["text_file"], txt = text_to_file(url, r["text"], ua)
                rec["text_len"] = len(txt)
            summary["pages"][f"{path}|{ua}"] = rec
            time.sleep(0.4)

    # 2) well-known + common paths
    todo = WELL + ["/" + p for p in COMMON]
    for path in todo:
        url = BASE + path
        r = W.fetch(url, label="probe", ua="chrome", session=sess, save=False)
        ct = r["headers"].get("Content-Type", "")
        summary["paths"][path] = {"status": r["status"], "bytes": len(r["content"]), "sha": r["sha"][:16],
                                  "ct": ct, "final_url": r["final_url"], "same_as_control": r["sha"] == control_sha and bool(r["sha"]),
                                  "error": r["error"], "history": r["history"]}
        time.sleep(0.25)

    # 3) crawl links <= 2 tang tu cac trang HTML 200 (chrome)
    seen = set()
    frontier = [(BASE + "/", 0)]
    host = urlparse(BASE).netloc
    while frontier:
        url, depth = frontier.pop(0)
        url = urldefrag(url)[0]
        if url in seen:
            continue
        seen.add(url)
        r = W.fetch(url, label=f"crawl-d{depth}", ua="chrome", session=sess, save=False)
        if not (r["ok"] and r["status"] == 200 and "html" in r["headers"].get("Content-Type", "")):
            continue
        for L in W.links_of(r["text"], url):
            u = urldefrag(L["url"])[0]
            p = urlparse(u)
            if p.scheme not in ("http", "https"):
                continue
            if p.netloc == host:
                if depth + 1 <= 2 and u not in seen and L["tag"] in ("a", "iframe", "form"):
                    frontier.append((u, depth + 1))
            else:
                summary["external"].setdefault(p.netloc, set()).add(u)
        time.sleep(0.3)
    summary["external"] = {k: sorted(v) for k, v in summary["external"].items()}
    summary["crawled"] = sorted(seen)

    (W.WEB / "site_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    print("OK", len(summary["pages"]), "core;", len(summary["paths"]), "probes;", len(seen), "crawled")
    # in nhanh
    for k, v in summary["pages"].items():
        print(k, v["status"], v["bytes"], v["sha"], v.get("same_as_control"), v.get("error"))
    ok = {p: v for p, v in summary["paths"].items() if v["status"] not in (404, None)}
    print("PATHS non-404:", json.dumps(ok, ensure_ascii=False)[:3000])
    print("CONTROL:", summary["control"]["status"], summary["control"]["sha"], summary["control"]["bytes"])
    print("EXTERNAL:", json.dumps(summary["external"], ensure_ascii=False)[:3000])


if __name__ == "__main__":
    main()
