"""Crawl didiplums.com theo sitemap (+ /ohuhu), luu text, tim 'colora', 'app', 'winter cuties', 'free page', uu dai.
Chay: python -X utf8 -I crawl_didiplums.py
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

BASE = "https://www.didiplums.com"
r = W.fetch(BASE + "/sitemap.xml", label="didi-sitemap", ua="chrome", tag="dsm2")
urls = re.findall(r"<loc>([^<]+)</loc>", r["text"])
extra = [BASE + "/ohuhu", BASE + "/ohuhu/", BASE + "/colora", BASE + "/app", BASE + "/blog", BASE + "/news",
         BASE + "/winter-cuties", BASE + "/paperbacks/winter-cuties", BASE + "/digital/winter-cuties",
         "https://colors.didiplums.com/"]
allu = []
for u in urls + extra:
    if u not in allu:
        allu.append(u)
print("urls:", len(allu))
pat = re.compile(r"colora|app store|apps\.apple|google play|winter cuties|free page|free coloring|challenge|giveaway|% off|buy 3|black friday|cyber|sale|coupon|code|pre-?order|launch", re.I)
summary = {}
for u in allu:
    rr = W.fetch(u, label="didi-crawl", ua="chrome", timeout=45, tag="dc")
    rec = {"status": rr["status"], "bytes": len(rr["content"]), "sha": rr["sha"][:16], "final_url": rr["final_url"],
           "etag": rr["headers"].get("ETag", ""), "last_modified": rr["headers"].get("Last-Modified", "")}
    if rr["status"] == 200 and "html" in rr["headers"].get("Content-Type", ""):
        txt = W.html_text(rr["text"])
        f = W.PAGES / f"didiplums_{W.slug(u)}.txt"
        f.write_text(txt, encoding="utf-8")
        rec["text_file"] = str(f.relative_to(W.REPO)).replace("\\", "/")
        hits = []
        for m in pat.finditer(txt):
            s = max(0, m.start() - 70)
            hits.append(txt[s:m.end() + 110].replace("\n", " "))
        rec["hits"] = hits[:12]
        title = re.search(r"<title[^>]*>(.*?)</title>", rr["text"], re.S | re.I)
        rec["title"] = title.group(1).strip() if title else ""
        links = W.links_of(rr["text"], rr["final_url"])
        rec["ext_links"] = sorted({L["url"].split("#")[0][:160] for L in links if L["tag"] == "a" and "didiplums.com" not in L["url"]})[:25]
    summary[u] = rec
    print(rr["status"], u, rec.get("title", "")[:70], "| hits:", len(rec.get("hits", [])), "| ext:", rec.get("ext_links", [])[:4])
    time.sleep(0.5)
(W.WEB / "didiplums_crawl.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
