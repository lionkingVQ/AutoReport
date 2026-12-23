"""Tai toan van cac so ban tin Didi Plums can doc (neo truoc cua so + so lien quan Colora).
Ghi: web/pages/beehiiv_<slug>.txt (text), web/pages/beehiiv_<slug>.links.json (link ngoai + anh), raw vao scratchpad.
Chay: python -X utf8 -I beehiiv_posts.py [slug ...]
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import webfetch as W  # noqa: E402

B = "https://didiplums.beehiiv.com/p/"
DEFAULT = ["your-october-s-free-page-is-finally-here", "it-s-blending-o-clock",
           "new-release-spooky-nights-by-didi-plums-bf07", "colora-is-now-on-android",
           "what-if-you-could-cozy-color-anywhere", "your-september-s-free-page-is-finally-here-4a43"]


def parse_post(slug):
    url = B + slug
    r = W.fetch(url, label="beehiiv-post", ua="chrome", timeout=60, tag="bhpost")
    t = r["text"]
    meta = {}
    for k, pat in {
        "title": r'<meta property="og:title" content="([^"]*)"',
        "desc": r'<meta property="og:description" content="([^"]*)"',
        "published_time": r'<meta property="article:published_time" content="([^"]*)"',
        "modified_time": r'<meta property="article:modified_time" content="([^"]*)"',
        "og_image": r'<meta property="og:image" content="([^"]*)"',
    }.items():
        m = re.search(pat, t)
        meta[k] = m.group(1) if m else ""
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    meta["ld_json"] = [x[:1500] for x in ld][:2]
    for key in ("created_at", "published_at", "web_published_at", "updated_at", "scheduled_at", "datePublished", "dateModified"):
        ms = re.findall(r'"%s"\s*:\s*"([^"]+)"' % key, t)
        if ms:
            meta[key] = ms[:3]
    txt = W.html_text(t)
    f = W.PAGES / f"beehiiv_{slug}.txt"
    f.write_text(txt, encoding="utf-8")
    ext, imgs = [], []
    for L in W.links_of(t, url):
        u = L["url"]
        host = re.sub(r"^https?://([^/]+).*", r"\1", u)
        if L["tag"] == "a" and host != "didiplums.beehiiv.com" and "fonts.g" not in host:
            ext.append({"url": u, "text": L["text"]})
        if L["tag"] == "img" and "media.beehiiv.com" in host and "/uploads/asset/" in u:
            imgs.append(u)
    (W.PAGES / f"beehiiv_{slug}.links.json").write_text(
        json.dumps({"url": url, "meta": meta, "ext_links": ext, "images": imgs}, ensure_ascii=False, indent=1), encoding="utf-8")
    return r, meta, txt, ext, imgs


if __name__ == "__main__":
    slugs = sys.argv[1:] or DEFAULT
    for s in slugs:
        r, meta, txt, ext, imgs = parse_post(s)
        print("=" * 100)
        print(s, r["status"], len(r["content"]), "| published_time:", meta.get("published_time"), "| created_at:", meta.get("created_at"))
        print("TITLE:", meta["title"], "| DESC:", meta["desc"])
        print("EXT LINKS:")
        seen = set()
        for e in ext:
            if e["url"] in seen:
                continue
            seen.add(e["url"])
            print("   ", e["url"][:230], "|", e["text"][:70])
        print("IMAGES:", len(imgs))
        print("TEXT:")
        print(txt[:6000])
        time.sleep(1)
