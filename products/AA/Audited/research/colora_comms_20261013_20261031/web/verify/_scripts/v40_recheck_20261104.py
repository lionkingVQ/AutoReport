"""v40 (lan kiem chung tiep 2026-11-04): doc LAI nguon cong khai de so voi ban da luu 03/11.
- getcolora.com: hash 12 duong dan + bien the iPhone (so voi v01 03/11 va page_hashes.json cua agent thu thap)
- beehiiv: archive loader JSON (5 trang) + sitemap.xml -> so bai, bai moi nhat
- Linktree: updatedAt + danh sach link
- /u/colora, /u/didiplums: so bai/follower + og:image (tai ve de xem)
Chi trang cong khai, khong dang nhap. Log: verify/fetch_log_20261104.csv"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

vlib.LOG = vlib.VERIFY / "fetch_log_20261104.csv"
out = {"read_utc": vlib.now_utc()}

# 1) getcolora.com
prev = json.load(open(vlib.WEB / "page_hashes.json", encoding="utf-8"))["pages"]
v01 = json.load(open(vlib.VERIFY / "v01_getcolora_rehash.json", encoding="utf-8"))
paths = ["/", "/support", "/legal/privacy", "/legal/terms", "/legal/cookies", "/legal/dmca", "/app/login", "/robots.txt",
         "/ads.txt", "/app-ads.txt", "/.well-known/apple-app-site-association", "/.well-known/assetlinks.json"]
pages = {}
for p in paths:
    r = vlib.fetch("https://getcolora.com" + p, label="v40_rehash", ua="chrome126", tag="d04")
    pages[p] = {"status": r["status"], "bytes": len(r["content"]), "sha16": r["sha"][:16],
                "sha16_collector_0311": prev.get(p, {}).get("sha2"), "sha16_verify_0311": v01["pages"].get(p, {}).get("sha16_now"),
                "same_as_0311": r["sha"][:16] == prev.get(p, {}).get("sha2"), "last_modified": r["headers"].get("Last-Modified", ""),
                "etag": r["headers"].get("ETag", "")}
    print(p, r["status"], len(r["content"]), r["sha"][:16], "SAME" if pages[p]["same_as_0311"] else "DIFF")
r = vlib.fetch("https://getcolora.com/", label="v40_iphone", ua="iphone", tag="d04")
pages["/ (iphone)"] = {"status": r["status"], "bytes": len(r["content"]), "sha16": r["sha"][:16],
                       "sha16_verify_0311": v01["variants"]["iphone"]["sha16"], "same_as_0311": r["sha"][:16] == v01["variants"]["iphone"]["sha16"]}
print("iphone", r["status"], len(r["content"]), r["sha"][:16])
out["getcolora"] = pages

# 2) beehiiv
rows, meta = [], {}
for page in range(1, 8):
    url = f"https://didiplums.beehiiv.com/archive?page={page}&_data=routes%2Farchive"
    r = vlib.fetch(url, label=f"v40_archive_json_{page}", ua="chrome126", tag=f"aj{page}")
    if r["status"] != 200:
        meta[page] = {"status": r["status"]}
        break
    try:
        j = json.loads(r["text"])
    except Exception as e:  # noqa: BLE001
        meta[page] = {"json_error": str(e)[:100]}
        break
    pp = j.get("paginatedPosts", {})
    meta[page] = pp.get("pagination")
    posts = pp.get("posts") or []
    for q in posts:
        rows.append({"slug": q.get("slug"), "created_at": q.get("created_at"), "updated_at": q.get("updated_at"),
                     "override_scheduled_at": q.get("override_scheduled_at"), "status": q.get("status"),
                     "audience": q.get("audience"), "title": q.get("web_title")})
    if not posts:
        break
rows.sort(key=lambda x: str(x["created_at"]), reverse=True)
out["beehiiv_archive"] = {"n": len(rows), "pagination": meta, "newest": rows[:3], "after_2026_10_01": [x for x in rows if str(x["created_at"])[:10] > "2026-10-01"],
                          "in_window": [x for x in rows if "2026-10-13" <= str(x["created_at"])[:10] <= "2026-10-31"]}
print("beehiiv archive n:", len(rows), "newest:", rows[0]["created_at"] if rows else None, rows[0]["slug"] if rows else None)
r = vlib.fetch("https://didiplums.beehiiv.com/sitemap.xml", label="v40_sitemap", ua="chrome126", tag="d04")
locs = re.findall(r"<loc>([^<]+)</loc>", r["text"])
lastmods = re.findall(r"<lastmod>([^<]+)</lastmod>", r["text"])
out["beehiiv_sitemap"] = {"status": r["status"], "n_loc": len(locs), "n_posts": len([l for l in locs if "/p/" in l]),
                          "lastmod_max": max(lastmods) if lastmods else None}
print("sitemap", r["status"], len(locs), "posts", out["beehiiv_sitemap"]["n_posts"], "lastmod max", out["beehiiv_sitemap"]["lastmod_max"])
# trang chu va /posts (12 bai dau)
for nm, u in (("home", "https://didiplums.beehiiv.com/"), ("posts", "https://didiplums.beehiiv.com/posts")):
    r = vlib.fetch(u, label=f"v40_{nm}", ua="chrome126", tag="d04")
    slugs = re.findall(r'href="/p/([^"?#]+)"', r["text"])
    seen = []
    for s in slugs:
        if s not in seen:
            seen.append(s)
    out[f"beehiiv_{nm}"] = {"status": r["status"], "first_slugs": seen[:5], "n_slugs": len(seen)}
    print(nm, r["status"], seen[:3])

# 3) Linktree
r = vlib.fetch("https://linktr.ee/didiplums", label="v40_linktree", ua="chrome126", tag="d04")
m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', r["text"], re.S)
lt = {"status": r["status"]}
if m:
    j = json.loads(m.group(1))
    props = j["props"]["pageProps"]
    acct = props.get("account", {})
    lt["updatedAt"] = acct.get("updatedAt")
    links = props.get("links", []) or []
    lt["n_links"] = len(links)
    lt["links"] = [{"pos": l.get("position"), "id": l.get("id"), "title": l.get("title"), "url": (l.get("url") or "")[:160]} for l in links]
    print("linktree updatedAt", lt["updatedAt"], "n_links", lt["n_links"])
out["linktree"] = lt

# 4) share pages /u/*
prof = {}
for name in ("colora", "didiplums"):
    r = vlib.fetch(f"https://getcolora.com/u/{name}", label="v40_profile", ua="chrome126", tag=f"d04_{name}")
    t = r["text"]
    txt = re.sub(r"\s+", " ", vlib.html_text(t))
    info = {"status": r["status"], "sha16": r["sha"][:16], "posts_followers": re.findall(r"(\d[\d,\.]*[KkMm]?)\s*(posts|followers|following)", txt, re.I)[:4],
            "text_head": txt[:300]}
    for k in ("og:title", "og:description", "og:image"):
        mm = re.search(rf'property="{k}" content="([^"]*)"', t)
        info[k] = mm.group(1) if mm else None
    prof[name] = info
    print(name, info["posts_followers"], info["og:image"])
    if info["og:image"]:
        ri = vlib.fetch(info["og:image"].replace("&amp;", "&"), label="v40_og_image", ua="chrome126", tag=f"ogimg_{name}")
        info["og_image_status"] = ri["status"]
        info["og_image_bytes"] = len(ri["content"])
        info["og_image_saved"] = ri["saved"]
        info["og_image_headers"] = ri["headers"]
        print("  og image", ri["status"], len(ri["content"]), ri["saved"], ri["headers"].get("Last-Modified", ""), ri["headers"].get("ETag", ""))
out["profiles"] = prof

(vlib.VERIFY / "v40_recheck_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("saved")
