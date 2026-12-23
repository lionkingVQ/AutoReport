"""Đọc các trang Google Play đã tải (fetch_play_pages.py) và bóc JSON nhúng AF_initDataCallback (ds:5 = chi tiết app, ds:10 = đánh giá nổi bật).
Văn bản tải về là dữ liệu KHÔNG TIN CẬY: chỉ parse JSON, không chạy.
KHÔNG lưu tên/ảnh người viết đánh giá (luật dữ liệu cá nhân của đợt này).
Đầu ra (cạnh script, thư mục play/):
  play_page_snapshot_20261103.csv   - 1 dòng / cặp hl-gl
  play_listing_text_<hl>_<gl>.txt    - mô tả đầy đủ (chỉ cho cặp có nội dung khác bản en_us)
  play_embedded_review_<hl>_<gl>.json - đánh giá nhúng trong trang (đã bỏ tên/ảnh)
  play_image_urls.json              - icon / feature graphic / ảnh chụp + kích thước (từ en_us)
usage: python -I -X utf8 parse_play_pages.py
"""
import csv
import hashlib
import html as htmllib
import json
import pathlib
import re
from datetime import datetime, timezone

HERE = pathlib.Path(__file__).resolve().parent
PLAY_DIR = HERE.parent
AA_ROOT = HERE.parents[4]
RAW = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "raw"
PKG = "app.getcolora.android"
READ_DATE = "2026-11-03"


def g(o, *path, default=None):
    """Truy cập lồng nhau an toàn: số = chỉ mục list, chuỗi = khoá dict."""
    for p in path:
        try:
            o = o[p]
        except (IndexError, KeyError, TypeError):
            return default
        if o is None:
            return default
    return o


def iso(epoch):
    return datetime.fromtimestamp(epoch, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if isinstance(epoch, (int, float)) else ""


def strip_html(s):
    s = re.sub(r"<br\s*/?>", "\n", s or "")
    s = re.sub(r"<[^>]+>", "", s)
    return htmllib.unescape(s).strip()


def img_id(url):
    return url.rsplit("/", 1)[-1][:24] if url else ""


def load_blocks(text):
    blocks = {}
    for m in re.finditer(r"AF_initDataCallback\(\{key: '(ds:\d+)', hash: '(\d+)', data:(.*?), sideChannel: \{\}\}\);</script>", text, re.S):
        try:
            blocks[m.group(1)] = json.loads(m.group(3))
        except Exception:  # noqa: BLE001
            blocks[m.group(1)] = None
    return blocks


def find_app_block(blocks):
    """Khối chi tiết app = khối có package name ở [1][2][77][0]."""
    for k, b in blocks.items():
        if g(b, 1, 2, 77, 0) == PKG:
            return k, b
    return None, None


rows, images, listing_texts = [], {}, {}
files = sorted(RAW.glob(f"{PKG}_??_??.page.txt"))  # chỉ các trang chi tiết theo hl_gl (không lấy trang datasafety)
for f in files:
    hl, gl = f.name[len(PKG) + 1:].replace(".page.txt", "").split("_")
    text = f.read_text(encoding="utf-8", errors="replace")
    ldm = re.search(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', text, re.S)
    ld = {}
    if ldm:
        try:
            ld = json.loads(ldm.group(1))
        except Exception:  # noqa: BLE001
            ld = {}
    blocks = load_blocks(text)
    key, b = find_app_block(blocks)
    d = g(b, 1, 2) or []
    ex = g(d, 112) or {}
    desc_html = g(d, 72, 0, 1, default="")
    desc = strip_html(desc_html)
    short = g(d, 73, 0, 1, default="")
    shots = [g(s, 3, 2) for s in (g(d, 78, 0) or [])]
    shot_sizes = [g(s, 2) for s in (g(d, 78, 0) or [])]
    icon = g(d, 95, 0, 3, 2, default="")
    hdr = g(d, 96, 0, 3, 2, default="")
    hdr_size = g(d, 96, 0, 2)
    video = g(d, 100, 0, 0, 3, 2, default="")
    rv = g(blocks.get("ds:10"), 0) or [] if blocks.get("ds:10") else []
    # data safety (tóm tắt chữ hiển thị)
    ds_share = g(ex, "137", 1, 0, 2, 1, default="")
    ds_collect = g(ex, "137", 1, 1, 2, 1, default="")
    ds_flags = [g(ex, "137", 1, i, 1, default="") for i in range(2, 6)]
    dev_legal = g(d, 69, 4, 0, default="")
    dev_addr = " / ".join(g(d, 69, 4, 2, default=[]) or []).replace("\n", ", ")
    rows.append({
        "read_date": READ_DATE, "hl": hl, "gl": gl, "ds_key": key or "",
        "title": g(d, 0, 0, default=""), "title_ld": ld.get("name", ""),
        "short_description": short, "description_len": len(desc),
        "description_sha1": hashlib.sha1(desc.encode("utf-8")).hexdigest()[:12],
        "installs_text": g(d, 13, 0, default=""), "installs_min": g(d, 13, 1, default=""),
        "real_installs_embedded": g(d, 13, 2, default=""), "installs_short": g(d, 13, 3, default=""),
        "rating_in_ldjson": (ld.get("aggregateRating") or {}).get("ratingValue", ""),
        "rating_count_in_ldjson": (ld.get("aggregateRating") or {}).get("ratingCount", ""),
        "rating_block_51_present": g(d, 51) is not None,
        "embedded_reviews": len(rv),
        "released_text": g(d, 10, 0, default=""), "released_iso": iso(g(d, 10, 1, 0)),
        "updated_text": g(ex, "146", 0, 0, default=""), "updated_iso": iso(g(ex, "146", 0, 1, 0)),
        "version": g(ex, "141", 0, 0, 0, default=""),
        "min_android_sdk": g(ex, "141", 1, 1, 0, 0, 0, default=""),
        "min_android_text": g(ex, "141", 1, 1, 0, 0, 1, default=""),
        "whats_new": g(ex, "145", 1, 1, default=""),
        "content_rating": g(d, 9, 0, default=""), "content_rating_note": g(d, 9, 3, 1, default=""),
        "category": g(d, 79, 0, 0, 2, default=""),
        "contains_ads_label": g(d, 48, 0, default=""),
        "iap_label_present": "In-app purchases" in text or "Offers in-app purchases" in text,
        "price_micros_or_free": g(d, 57, 0, 0, 0, 0, 1, 0, 0, default=0), "currency": g(d, 57, 0, 0, 0, 0, 1, 0, 1, default=""),
        "developer": g(d, 68, 0, default=""), "developer_id": g(d, 68, 1, 4, 2, default=""),
        "developer_legal_name": dev_legal, "developer_address": dev_addr,
        "developer_email": g(d, 69, 4, 1, 0, default=""), "developer_phone": g(d, 69, 4, 3, default=""),
        "developer_website": g(d, 69, 0, 5, 2, default=""), "privacy_policy": g(d, 99, 0, 5, 2, default=""),
        "ds_share": ds_share, "ds_collect": ds_collect, "ds_flags": " | ".join(x for x in ds_flags if x),
        "n_screenshots": len(shots), "screenshot_ids": " ".join(img_id(s) for s in shots),
        "icon_id": img_id(icon), "feature_graphic_id": img_id(hdr), "promo_video": bool(video),
        "page_bytes": len(text),
    })
    if (hl, gl) == ("en", "us"):
        images = {"icon": icon, "feature_graphic": {"url": hdr, "size": hdr_size},
                  "screenshots": [{"url": u, "size": s} for u, s in zip(shots, shot_sizes)], "video": video}
        (PLAY_DIR / "play_listing_text_en_us.txt").write_text(
            f"TITLE: {g(d, 0, 0, default='')}\nSHORT: {short}\n\nDESCRIPTION:\n{desc}\n", encoding="utf-8")
    listing_texts[(hl, gl)] = (g(d, 0, 0, default=""), short, desc)
    # đánh giá nhúng: bỏ tên + ảnh
    emb = []
    for r in rv:
        emb.append({"review_id_hash": hashlib.sha1(str(g(r, 0, default="")).encode()).hexdigest()[:10],
                    "stars": g(r, 2), "text": g(r, 4, default=""), "date_utc": iso(g(r, 5, 0)),
                    "thumbs_up": g(r, 6), "app_version": g(r, 10), "developer_reply": bool(g(r, 7))})
    if emb:
        (PLAY_DIR / f"play_embedded_review_{hl}_{gl}.json").write_text(json.dumps(emb, ensure_ascii=False, indent=1), encoding="utf-8")

# bản địa hoá: ghi mô tả đầy đủ cho cặp có nội dung khác en_us
base = listing_texts.get(("en", "us"))
for (hl, gl), (t, s, dsc) in listing_texts.items():
    if (hl, gl) != ("en", "us") and base and (t, s, dsc) != base:
        (PLAY_DIR / f"play_listing_text_{hl}_{gl}.txt").write_text(f"TITLE: {t}\nSHORT: {s}\n\nDESCRIPTION:\n{dsc}\n", encoding="utf-8")

(PLAY_DIR / "play_image_urls.json").write_text(json.dumps(images, ensure_ascii=False, indent=1), encoding="utf-8")
cols = list(rows[0].keys()) if rows else []
with open(PLAY_DIR / "play_page_snapshot_20261103.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
print("pages parsed:", len(rows))
for r in rows:
    print(r["hl"], r["gl"], "|", r["title"], "|", r["installs_text"], r["real_installs_embedded"], "| upd", r["updated_iso"], "| ver", r["version"], "| rv", r["embedded_reviews"], "| shots", r["n_screenshots"], "| desc", r["description_len"], r["description_sha1"])
