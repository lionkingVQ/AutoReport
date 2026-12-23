"""Public Google Play pages (VN, vi): Hanzii listing + search order for key terms + competitor listings. Read-only."""
import re, json, os, html, requests
OUT = r"C:\Claude - Hanzii\eUp-Marketing-Agents-main\products\HA\Raw Data\UA\ASO\Play Console\Public"
os.makedirs(OUT, exist_ok=True)
H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36", "Accept-Language": "vi-VN,vi;q=0.9"}
def get(url, params):
    r = requests.get(url, params=params, headers=H, timeout=40); r.raise_for_status(); return r.text
def listing(pkg):
    t = get("https://play.google.com/store/apps/details", {"id": pkg, "hl": "vi", "gl": "VN"})
    def m(p, s=t, g=1):
        x = re.search(p, s, re.S); return html.unescape(x.group(g)).strip() if x else None
    title = m(r'<h1[^>]*itemprop="name"[^>]*>(?:<span[^>]*>)?(.*?)<') or m(r'<title id="main-title">(.*?) – Ứng dụng') or m(r"<title>(.*?)</title>")
    short = m(r'<meta name="description" content="(.*?)"')
    full = m(r'<div class="bARER"[^>]*>(.*?)</div>') or m(r'data-g-id="description"[^>]*>(.*?)</div>')
    if full: full = re.sub(r"<br\s*/?>", "\n", full); full = html.unescape(re.sub(r"<[^>]+>", "", full))
    rating = m(r'<div class="TT9eCd"[^>]*aria-label="[^"]*?([\d,\.]+)\s*sao') or m(r'"ratingValue":"?([\d\.]+)')
    rcount = m(r'"ratingCount":"?(\d+)')
    installs = m(r'<div class="ClM7O">([^<]*?)</div>\s*<div class="g1rdde">Lượt tải xuống') or m(r'(\d[\d\.,]*\+?)\s*</div><div class="g1rdde">Lượt tải')
    shots = len(set(re.findall(r'https://play-lh\.googleusercontent\.com/[\w\-]+=w\d+-h\d+', t)))
    video = "youtube" in t.lower()
    updated = m(r'Đã cập nhật vào</div><div class="xg1aie">(.*?)</div>')
    return {"pkg": pkg, "title": title, "short_desc_meta": short, "full_desc": full, "rating": rating, "rating_count": rcount, "installs": installs, "img_urls": shots, "has_youtube": video, "updated": updated}
res = {"hanzii": listing("com.eup.hanzii")}
search = {}
for term in ["học tiếng trung", "từ điển tiếng trung", "hsk", "dịch tiếng trung", "tiếng trung"]:
    try:
        t = get("https://play.google.com/store/search", {"q": term, "c": "apps", "hl": "vi", "gl": "VN"})
        ids = []
        for p in re.findall(r'/store/apps/details\?id=([\w\.]+)', t):
            if p not in ids: ids.append(p)
        search[term] = ids[:12]
    except Exception as e:
        search[term] = f"err {e}"
res["search"] = search
comp_ids = []
for term, ids in search.items():
    if isinstance(ids, list):
        for p in ids[:6]:
            if p not in comp_ids and p != "com.eup.hanzii": comp_ids.append(p)
res["competitors"] = {}
for p in comp_ids[:14]:
    try:
        x = listing(p); x.pop("full_desc", None); res["competitors"][p] = x
    except Exception as e:
        res["competitors"][p] = {"err": str(e)}
json.dump(res, open(os.path.join(OUT, "play_public_vn_2026-11-23.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok", res["hanzii"]["title"], len(res["hanzii"]["full_desc"] or ""), {k: (v[:5] if isinstance(v, list) else v) for k, v in search.items()})
