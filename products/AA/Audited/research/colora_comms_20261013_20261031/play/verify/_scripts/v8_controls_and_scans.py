"""V8 (kiểm chứng độc lập, kênh Google Play): các phép kiểm bổ trợ
 (a) Đối chứng khoá JSON: tải Colorfy và Recolor, xem khoá điểm [51], IAP [19], video [100] có mặt -> chứng minh vắng mặt ở Colora là thật.
 (b) ld+json / aggregateRating trên trang Colora và trang đối chứng.
 (c) Quét từ khoá TRÊN MỌI BẢN DỊCH (de/fr/es/es-MX/pt/ja/vi + en): AI / real / never / daily / premium / subscription / digital / brush / canvas / PDF / paper...
     (agent thu thập chỉ quét en-US; các bản dịch chỉ đọc dòng quảng cáo và Ohuhu).
 (d) Siêu dữ liệu PNG của 10 ảnh listing (tìm dấu thời gian tạo/phần mềm xuất) — đường chưa ai thử để dò ngày làm ảnh.
 (e) Quét chữ 'beta|testing|early access|pre-regist' trong trang Colora.
 (f) SimilarWeb bằng Playwright (JS bật) cho gói Android.
 (g) APKMirror: kết quả tìm 'colora' có mục nào của gói/nhà phát hành Colora không.
Ghi: verify/v8_controls_and_scans.json
usage: python -I -X utf8 v8_controls_and_scans.py
"""
import json
import pathlib
import re
import time
from datetime import datetime, timezone

import requests
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
PLAY = VERIFY.parent
AA_ROOT = HERE.parents[5]
MEDIA = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play"
RAW, SHOTS = MEDIA / "verify" / "raw", MEDIA / "verify" / "shots"
PKG = "app.getcolora.android"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
out = {"run_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
dec = json.JSONDecoder()


def blocks_of(text):
    b = {}
    for m in re.finditer(r"AF_initDataCallback\(\{key: '(ds:\d+)', hash: '[^']*', data:", text):
        try:
            b[m.group(1)], _ = dec.raw_decode(text, m.end())
        except Exception:  # noqa: BLE001
            pass
    return b


def app_d(text, pkg):
    for k, b in blocks_of(text).items():
        try:
            if b[1][2][77][0] == pkg:
                return b[1][2]
        except (IndexError, KeyError, TypeError):
            continue
    return None


def g(o, *p):
    for x in p:
        try:
            o = o[x]
        except (IndexError, KeyError, TypeError):
            return None
    return o


# (a) + (b)
ctrl = {}
for pkg in (PKG, "com.fungamesforfree.colorfy", "com.sumoing.recolor"):
    r = requests.get(f"https://play.google.com/store/apps/details?id={pkg}&hl=en&gl=us", headers={"User-Agent": UA}, timeout=45)
    d = app_d(r.text, pkg)
    ld = re.search(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', r.text, re.S)
    ldj = None
    try:
        ldj = json.loads(ld.group(1)) if ld else None
    except Exception:  # noqa: BLE001
        ldj = None
    ctrl[pkg] = {"http": r.status_code, "bytes": len(r.text), "d_found": d is not None,
                 "d51_rating_block_present": g(d, 51) is not None, "score": g(d, 51, 0, 1),
                 "d19_iap_block_present": g(d, 19) is not None, "d100_video_block_present": g(d, 100) is not None,
                 "ldjson_present": ld is not None, "ldjson_has_aggregateRating": bool(ldj and "aggregateRating" in ldj),
                 "ldjson_keys": sorted(ldj.keys()) if isinstance(ldj, dict) else None,
                 "read_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    time.sleep(1.5)
out["control_keys"] = ctrl

# (c) quét từ khoá mọi bản dịch (dùng trang tải ở V1 + các tệp mô tả của agent thu thập)
KW = {
    "AI": r"\bAI\b|\bKI\b|\bIA\b|artificial intelligence|künstliche|intelligence artificielle|inteligencia artificial|inteligência artificial|人工知能|trí tuệ nhân tạo",
    "real/human": r"\breal\b|\bhuman\b|\bechte[nr]?\b|\bvrai(e|s|es)?\b|\bréel(le|s)?\b|\breales?\b|\breais\b|\breal\b|本物|リアル|人間|\bthật\b",
    "never": r"\bnever\b|\bnie\b|\bniemals\b|\bjamais\b|\bnunca\b|\bjamás\b|決して|絶対|không bao giờ",
    "daily/every day": r"\bdaily\b|every day|new page|täglich|jeden Tag|quotidien|chaque jour|tous les jours|\bdiari[oa]s?\b|cada día|\bdiári[oa]s?\b|todo dia|毎日|hàng ngày|mỗi ngày",
    "premium/subscription/purchase": r"premium|subscri|\babo\b|abonnement|suscripci|assinatura|サブスク|定期購入|đăng ký|in-app|purchase|Kauf|achat|compra|購入",
    "digital/brush/canvas/PDF/paper/print": r"digital|brush|canvas|\bPDF\b|paper|print|pinsel|pinceau|pincel|ペン|ブラシ|bút vẽ",
    "ads": r"native ads|werbung|annonces|anuncios|anúncios|広告|quảng cáo",
    "Ohuhu": r"Ohuhu",
    "marker": r"marker|marcador|marqueur|マーカー|bút màu|Marker",
}
scan = {}
texts = {}
for f in sorted(RAW.glob("*_*.page.txt")):
    if not re.fullmatch(r"[a-z]{2}_[a-z]{2}\.page\.txt", f.name):
        continue
    t = f.read_text(encoding="utf-8", errors="replace")
    d = app_d(t, PKG)
    if d:
        desc = re.sub(r"<[^>]+>", " ", (g(d, 72, 0, 1) or "").replace("<br>", "\n"))
        texts[f.name[:5]] = (g(d, 0, 0) or "") + "\n" + (g(d, 73, 0, 1) or "") + "\n" + desc
for f in sorted(PLAY.glob("play_listing_text_*.txt")):
    key = f.stem.replace("play_listing_text_", "")
    texts.setdefault(key, f.read_text(encoding="utf-8"))
for loc, tx in texts.items():
    scan[loc] = {k: len(re.findall(rx, tx, re.I if k not in ("AI",) else 0)) for k, rx in KW.items()}
    scan[loc]["chars"] = len(tx)
out["keyword_scan_by_locale"] = scan

# (d) metadata PNG
meta = {}
for f in sorted(SHOTS.glob("img_*.png")):
    im = Image.open(f)
    info = {k: (str(v)[:80]) for k, v in im.info.items() if k not in ("icc_profile",)}
    meta[f.name] = {"format": im.format, "size": im.size, "mode": im.mode, "info": info,
                    "has_exif": bool(getattr(im, "getexif", None) and len(im.getexif()) > 0), "text_chunks": dict(getattr(im, "text", {}) or {}) if hasattr(im, "text") else {}}
out["png_metadata"] = meta

# (e) beta/testing trong trang Colora
t = (RAW / "en_us.page.txt").read_text(encoding="utf-8", errors="replace")
out["beta_words_in_page"] = {w: len(re.findall(w, t, re.I)) for w in ("beta", "early access", "pre-regist", "testing", "join the")}

# (g) APKMirror 'colora'
ap = RAW / "tp6_apkmirror_search_colora.page.txt"
if ap.exists():
    a = ap.read_text(encoding="utf-8", errors="replace")
    out["apkmirror_colora_search"] = {"no_results_phrase": "No results found" in a, "mentions_getcolora": "getcolora" in a.lower(),
                                      "mentions_ume_labs": "ume labs" in a.lower(),
                                      "app_titles": re.findall(r'class="appRowTitle[^"]*"[^>]*>\s*<a[^>]*>([^<]{2,80})<', a)[:15]}

# (f) SimilarWeb bằng Playwright
try:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(headless=True)
        ctx = br.new_context(locale="en-US", viewport={"width": 1366, "height": 900})
        pg = ctx.new_page()
        resp = pg.goto(f"https://www.similarweb.com/app/google/{PKG}/", wait_until="domcontentloaded", timeout=45000)
        pg.wait_for_timeout(7000)
        body = pg.inner_text("body")
        out["similarweb_playwright"] = {"http": resp.status if resp else None, "title": pg.title(), "text_len": len(body), "head": body[:300].replace("\n", " | "),
                                        "mentions_colora": bool(re.search(r"colora", body, re.I))}
        ctx.close()
        br.close()
except Exception as e:  # noqa: BLE001
    out["similarweb_playwright"] = f"EXC {type(e).__name__}: {str(e)[:200]}"

(VERIFY / "v8_controls_and_scans.json").write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1, default=str)[:6500])
