"""v33: kiem lai cac khang dinh VANG MAT bang cach lam lai + cach khac:
 (A3) them lo duong dan getcolora.com (blog/press/news/...) kem control;
 (A4) host ngoai trong cac trang getcolora.com (landing/support/legal/app-login/u) -> co link mang xa hoi khong;
 (A5) didiplums.com: lay sitemap (58 URL) va dem 'Colora' (word-boundary) o chu hien thi + HTML tung trang."""
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib  # noqa: E402

res = {"read_utc": vlib.now_utc()}

# ---- A3
paths = ["/blog", "/blog/", "/press", "/news", "/community", "/events", "/event", "/help", "/faq", "/about", "/contact", "/pricing", "/premium", "/careers",
         "/jobs", "/terms", "/privacy", "/cookies", "/dmca", "/legal", "/legal/", "/support/faq", "/support/contact", "/discover", "/explore", "/features",
         "/how-it-works", "/artists", "/creators", "/books", "/library", "/gallery", "/showcase", "/stories", "/journal", "/posts", "/post", "/p", "/u", "/t",
         "/challenge-rules", "/rules", "/guidelines", "/community-guidelines", "/safety", "/ai", "/no-ai", "/ai-policy", "/halloween", "/spooky", "/fall", "/autumn",
         "/winter", "/christmas", "/blackfriday", "/black-friday", "/sale", "/discount", "/giveaway", "/contest"]
a3 = {}
ctrl = vlib.fetch("https://getcolora.com/zzz-control-9d2f81-verify", label="v33_ctrl", ua="chrome126", tag="ctrl", save=False, allow_redirects=False)
ctrl_sig = (ctrl["status"], len(ctrl["content"]))
hits = []
for p in paths:
    r = vlib.fetch("https://getcolora.com" + p, label="v33_a3", ua="chrome126", tag="a3", save=False, allow_redirects=False, timeout=30)
    sig = (r["status"], len(r["content"]))
    a3[p] = {"status": r["status"], "bytes": len(r["content"]), "loc": r["headers"].get("Location", "")}
    if sig != ctrl_sig:
        hits.append((p, sig, a3[p]["loc"]))
res["A3"] = {"control": ctrl_sig, "n_paths": len(paths), "differs_from_control": hits, "all": a3}
print("A3 control", ctrl_sig, "differ:", hits)

# ---- A4 host ngoai
hosts = Counter()
per_page = {}
for name in ("", "support", "legal_privacy", "legal_terms", "legal_cookies", "legal_dmca", "app_login", "u_colora"):
    pat = {"": "getcolora.com__chrome126__rh__200.htm", "support": "getcolora.com_support__chrome126__rh__200.htm",
           "app_login": "getcolora.com_app_login__chrome126__*__200.htm", "u_colora": "getcolora.com_u_colora__chrome126__u_colora__200.htm"}.get(name, f"getcolora.com_{name}__chrome126__rh__200.htm")
    fs = list((vlib.RAW / "site").glob(pat))
    if not fs:
        per_page[name or "home"] = "no file"
        continue
    t = fs[0].read_text(encoding="utf-8", errors="replace")
    hs = Counter()
    for l in vlib.links_of(t, "https://getcolora.com/"):
        h = urlparse(l["url"]).netloc
        if h and h != "getcolora.com":
            hs[h] += 1
    # chuoi URL trong script (mang xa hoi)
    soc = sorted(set(re.findall(r"https?://(?:www\.)?(?:instagram|facebook|tiktok|youtube|x|twitter|threads|pinterest|discord|reddit|linkedin|bsky)\.[a-z]+/[^\s\"'<>)]+", t)))
    per_page[name or "home"] = {"hosts": dict(hs), "social_urls_in_source": soc[:10]}
    hosts.update(hs)
res["A4"] = per_page
print("A4", json.dumps(per_page, ensure_ascii=False)[:900])

# ---- A5 didiplums.com
sm = vlib.fetch("https://www.didiplums.com/sitemap.xml", label="v33_sitemap", ua="chrome126", tag="smd", save=False)
urls = re.findall(r"<loc>(.*?)</loc>", sm["text"])
a5 = {}
for u in urls:
    r = vlib.fetch(u, label="v33_a5", ua="chrome126", tag="a5", save=False, timeout=40)
    if r["status"] != 200:
        a5[u] = {"status": r["status"]}
        continue
    txt = vlib.html_text(r["text"])
    a5[u] = {"status": 200, "colora_text": len(re.findall(r"\bcolora\b", txt, re.I)), "colora_html": len(re.findall(r"\bcolora\b", r["text"], re.I)),
             "getcolora": len(re.findall(r"getcolora", r["text"], re.I))}
n200 = sum(1 for v in a5.values() if v["status"] == 200)
pos = {u: v for u, v in a5.items() if v.get("colora_text") or v.get("colora_html") or v.get("getcolora")}
res["A5"] = {"n_urls": len(urls), "n200": n200, "positive": pos}
print("A5 urls", len(urls), "200:", n200, "with Colora:", pos)
(vlib.VERIFY / "v33_absence_checks.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
