#!/usr/bin/env python3
"""Mở một bài TikTok công khai bằng Chromium thật (không đăng nhập): đọc itemStruct nhúng, tải ảnh (bài ảnh), chụp màn hình.

Dùng: python -I -X utf8 tt_post_playwright.py --out <thư mục> <URL1> [<URL2> ...]
Ghi mỗi bài: <out>/<id>/item.json (đã rút gọn, KHÔNG có bình luận), <out>/<id>/img_XX.jpg (nếu bài ảnh), <out>/<id>/page.png.
Các trường nhãn quảng cáo/hợp tác được giữ nguyên để đối chiếu: isAd, adLabelVersion, commerceInfo, aigcLabelType, suggestedWords...
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
)
SCRIPT_RE = re.compile(
    r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', re.S
)


def iso(ts):
    try:
        return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:  # noqa: BLE001
        return None


def slim(item: dict) -> dict:
    a = item.get("author") if isinstance(item.get("author"), dict) else {}
    st = item.get("stats") or {}
    stv2 = item.get("statsV2") or {}
    ip = item.get("imagePost") or {}
    imgs = []
    for im in ip.get("images", []) or []:
        urls = ((im.get("imageURL") or {}).get("urlList")) or []
        if urls:
            imgs.append(urls[0])
    return {
        "id": item.get("id"),
        "createTime": item.get("createTime"),
        "date_utc": iso(item.get("createTime")),
        "desc": item.get("desc"),
        "author_uniqueId": a.get("uniqueId"),
        "author_nickname": a.get("nickname"),
        "author_verified": a.get("verified"),
        "stats": st,
        "statsV2": stv2,
        "isAd": item.get("isAd"),
        "adLabelVersion": item.get("adLabelVersion"),
        "commerceInfo": item.get("commerceInfo"),
        "aigcLabelType": item.get("aigcLabelType"),
        "AIGCDescription": item.get("AIGCDescription"),
        "diversificationLabels": item.get("diversificationLabels"),
        "music": {k: (item.get("music") or {}).get(k) for k in ("title", "authorName", "original", "duration")},
        "video": {k: (item.get("video") or {}).get(k) for k in ("duration", "width", "height", "ratio")},
        "textExtra": [t.get("hashtagName") for t in (item.get("textExtra") or []) if t.get("hashtagName")],
        "imagePost_n": len(imgs),
        "image_urls": imgs,
        "locationCreated": item.get("locationCreated"),
        "isPinnedItem": item.get("isPinnedItem"),
        "collected": item.get("collected"),
        "originalItem": item.get("originalItem"),
        "duetEnabled": item.get("duetEnabled"),
        "stitchEnabled": item.get("stitchEnabled"),
        "challenges": [c.get("title") for c in (item.get("challenges") or [])],
    }


def run(ctx, url: str, out: Path) -> dict:
    m = re.search(r"/(?:video|photo)/(\d+)", url)
    pid = m.group(1) if m else re.sub(r"\W+", "_", url)[-20:]
    d = out / pid
    d.mkdir(parents=True, exist_ok=True)
    page = ctx.new_page()
    res = {"url": url, "id": pid}
    xhr_items: list[dict] = []

    def on_response(resp):
        # bài ảnh (/photo/) không có itemStruct nhúng sẵn: lấy từ API chi tiết bài mà chính trang gọi
        if "/api/item/detail" in resp.url:
            try:
                j = resp.json()
                it = (j.get("itemInfo") or {}).get("itemStruct")
                if it:
                    xhr_items.append(it)
                else:
                    res.setdefault("xhr_detail_notes", []).append({"status_code": j.get("statusCode"), "status_msg": j.get("status_msg")})
            except Exception as exc:  # noqa: BLE001
                res.setdefault("xhr_detail_notes", []).append(repr(exc))

    page.on("response", on_response)
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        t0 = time.time()
        html = ""
        while time.time() - t0 < 40:
            try:
                html = page.content()
            except Exception:  # noqa: BLE001
                page.wait_for_timeout(1000)
                continue
            if "__UNIVERSAL_DATA_FOR_REHYDRATION__" in html:
                break
            page.wait_for_timeout(1000)
        mm = SCRIPT_RE.search(html)
        if mm:
            data = json.loads(mm.group(1))
            vd = (data.get("__DEFAULT_SCOPE__") or {}).get("webapp.video-detail") or {}
            res["statusCode"] = vd.get("statusCode")
            res["statusMsg"] = vd.get("statusMsg")
            item = (vd.get("itemInfo") or {}).get("itemStruct")
            if not item:
                page.wait_for_timeout(6000)
                item = xhr_items[0] if xhr_items else None
            if item:
                s = slim(item)
                res["item"] = s
                (d / "item.json").write_text(json.dumps(s, ensure_ascii=False, indent=2), encoding="utf-8")
                for i, u in enumerate(s.get("image_urls") or [], start=1):
                    try:
                        r = ctx.request.get(u, headers={"Referer": "https://www.tiktok.com/"}, timeout=40000)
                        if r.ok:
                            (d / f"img_{i:02d}.jpg").write_bytes(r.body())
                    except Exception as exc:  # noqa: BLE001
                        res.setdefault("img_errors", []).append(repr(exc))
        page.wait_for_timeout(2500)
        page.screenshot(path=str(d / "page.png"), full_page=False)
    except Exception as exc:  # noqa: BLE001
        res["error"] = repr(exc)
    finally:
        page.close()
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    allr = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for u in a.urls:
            # mỗi URL một ngữ cảnh trình duyệt mới: dùng lại cookie cũ khiến WAF của TikTok đòi thử thách lần nữa
            ctx = browser.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
            r = run(ctx, u, a.out)
            ctx.close()
            allr.append(r)
            it = r.get("item") or {}
            print(
                json.dumps(
                    {"id": r["id"], "status": r.get("statusCode"), "date": it.get("date_utc"), "author": it.get("author_uniqueId"),
                     "isAd": it.get("isAd"), "imgs": it.get("imagePost_n"), "stats": it.get("stats"), "error": r.get("error")},
                    ensure_ascii=False,
                ),
                flush=True,
            )
            time.sleep(6)
        browser.close()
    (a.out / "tt_post_summary.json").write_text(json.dumps(allr, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
