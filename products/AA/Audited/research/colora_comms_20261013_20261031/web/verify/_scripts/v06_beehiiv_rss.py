"""v06: duong DOC LAP de liet ke ban tin Didi Plums: (1) tim link RSS cong khai trong <head>/trang chu (rss.beehiiv.com/feeds/<id>.xml)
roi tai feed; (2) so voi sitemap + archive cua agent thu thap; (3) doc ngay dang tung bai tu feed (pubDate)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

res = {"read_utc": vlib.now_utc()}
home = vlib.fetch("https://didiplums.beehiiv.com/", label="v06_home", ua="chrome126", tag="home")
res["home_status"] = home["status"]
txt = home["text"]
rss_links = sorted(set(re.findall(r'(https?://[^"\'\s<>]*rss[^"\'\s<>]*)', txt, re.I)))
alt = re.findall(r'<link[^>]+rel=["\']alternate["\'][^>]*>', txt, re.I)
res["rss_like_urls_in_home"] = rss_links[:20]
res["link_alternate_tags"] = alt[:10]
print("rss-like urls:", rss_links[:10])
print("alternate tags:", alt[:5])

feeds = [u for u in rss_links if u.endswith(".xml") or "/feeds/" in u]
res["feeds"] = {}
for u in feeds[:5]:
    r = vlib.fetch(u, label="v06_feed", ua="chrome126", tag="feed")
    info = {"status": r["status"], "bytes": len(r["content"]), "ctype": r["headers"].get("Content-Type", "")}
    body = r["text"]
    items = re.findall(r"<item>(.*?)</item>", body, re.S)
    info["n_items"] = len(items)
    parsed = []
    for it in items:
        title = re.search(r"<title>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</title>", it, re.S)
        link = re.search(r"<link>(.*?)</link>", it, re.S)
        pub = re.search(r"<pubDate>(.*?)</pubDate>", it, re.S)
        parsed.append({"title": (title.group(1).strip() if title else "")[:120], "link": link.group(1).strip() if link else "",
                       "pubDate": pub.group(1).strip() if pub else ""})
    info["items"] = parsed
    lb = re.search(r"<lastBuildDate>(.*?)</lastBuildDate>", body)
    info["lastBuildDate"] = lb.group(1) if lb else ""
    res["feeds"][u] = info
    print(u, r["status"], len(r["content"]), "items", len(items), "lastBuild", info["lastBuildDate"])
    for p in parsed[:6]:
        print("   ", p["pubDate"], "|", p["title"], "|", p["link"])
(vlib.VERIFY / "v06_beehiiv_rss.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
