"""v11: tai lai cac bai ban tin Didi Plums (JSON-LD ngay dang, so lan nhac 'Colora', link store/UTM, anh co alt/src nhac Colora)
cho bai 01/10 va cac bai khac. Dung: python v11_post_check.py slug1 slug2 ... (mac dinh: 5 bai gan nhat)"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse, parse_qs

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

slugs = sys.argv[1:] or ["your-october-s-free-page-is-finally-here", "it-s-blending-o-clock",
                         "new-release-spooky-nights-by-didi-plums-bf07", "your-september-s-free-page-is-finally-here-4a43",
                         "your-opinion-matters-share-your-thoughts-on-fall-cuties", "colora-is-now-on-android"]
out = {"read_utc": vlib.now_utc(), "posts": {}}
for s in slugs:
    url = f"https://didiplums.beehiiv.com/p/{s}"
    r = vlib.fetch(url, label="v11_post", ua="chrome126", tag="post")
    t = r["text"]
    info = {"status": r["status"], "bytes": len(r["content"])}
    # JSON-LD
    ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    for blob in ld:
        try:
            j = json.loads(blob)
        except Exception:
            continue
        if isinstance(j, dict) and j.get("@type") in ("BlogPosting", "Article", "NewsArticle"):
            info["jsonld"] = {k: j.get(k) for k in ("headline", "datePublished", "dateModified", "url")}
    ogt = re.search(r'property="og:title" content="([^"]*)"', t)
    info["og_title"] = ogt.group(1) if ogt else None
    txt = vlib.html_text(t)
    info["colora_mentions_text"] = len(re.findall(r"colora", txt, re.I))
    info["colora_mentions_raw_html"] = len(re.findall(r"colora", t, re.I))
    links = vlib.links_of(t, url)
    store, imgs = [], []
    for l in links:
        u = l["url"]
        if re.search(r"apps\.apple\.com|play\.google\.com|getcolora|testflight|onelink|appsflyer|app\.link", u, re.I):
            q = parse_qs(urlparse(u).query)
            store.append({"url": u[:260], "ppid": q.get("ppid"), "utm": {k: v for k, v in q.items() if k.startswith("utm_")}, "text": l["text"][:60]})
        if l["tag"] == "img":
            imgs.append(u)
    info["store_links"] = store
    alt = re.findall(r'<img[^>]+alt="([^"]*)"', t)
    info["img_alts_with_colora"] = [a for a in alt if re.search("colora", a, re.I)]
    info["n_imgs"] = len(imgs)
    info["img_urls_with_colora"] = [u for u in imgs if re.search("colora", u, re.I)]
    # doan quanh 'Colora'
    ctx = []
    for m in re.finditer(r"colora", txt, re.I):
        a, b = max(0, m.start() - 140), min(len(txt), m.end() + 180)
        ctx.append(re.sub(r"\s+", " ", txt[a:b]))
        if len(ctx) >= 4:
            break
    info["colora_context"] = ctx
    out["posts"][s] = info
    print(s, r["status"], "colora(text/raw):", info["colora_mentions_text"], info["colora_mentions_raw_html"], "jsonld:", info.get("jsonld", {}).get("datePublished"),
          "stores:", len(store), "img_alt_colora:", len(info["img_alts_with_colora"]))
(vlib.VERIFY / "v11_post_check.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
