#!/usr/bin/env python3
"""Tìm kiếm TikTok công khai (không đăng nhập) bằng Chromium thật, bắt JSON API tìm kiếm của chính trang.

Dùng: python -I -X utf8 tt_search_playwright.py --out <thư mục> --queries "colora app" "getcolora" ... [--kind general|video|user] [--scroll N]
- kind general -> https://www.tiktok.com/search?q=...      (API /api/search/general/full)
- kind video   -> https://www.tiktok.com/search/video?q=... (API /api/search/item/full)
- kind user    -> https://www.tiktok.com/search/user?q=...  (API /api/search/user/full)
Chỉ giữ các mục đến từ API tìm kiếm (KHÔNG lấy nguồn prefetch/explore). Ghi JSONL gọn: id, ngày (UTC), mô tả, tác giả công khai,
chỉ số (đọc tại ngày chạy), hashtag; với kind user: uniqueId/nickname/signature/số follower của hồ sơ khớp 'colora'.
Không đăng nhập, không lưu bình luận hay dữ liệu người dùng thường.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import quote

from playwright.sync_api import sync_playwright

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
)
KIND_URL = {
    "general": "https://www.tiktok.com/search?q={q}",
    "video": "https://www.tiktok.com/search/video?q={q}",
    "user": "https://www.tiktok.com/search/user?q={q}",
}


def iso(ts):
    try:
        return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    except Exception:  # noqa: BLE001
        return None


def slim_video(it: dict) -> dict:
    a = it.get("author") if isinstance(it.get("author"), dict) else {}
    st = it.get("stats") or {}
    return {
        "type": "video",
        "id": it.get("id"),
        "date_utc": iso(it.get("createTime")),
        "desc": it.get("desc"),
        "author_uniqueId": a.get("uniqueId") if a else it.get("author"),
        "author_nickname": a.get("nickname") if a else None,
        "playCount": st.get("playCount"),
        "diggCount": st.get("diggCount"),
        "commentCount": st.get("commentCount"),
        "shareCount": st.get("shareCount"),
        "collectCount": st.get("collectCount"),
        "isAd": it.get("isAd"),
        "music": (it.get("music") or {}).get("title"),
        "hashtags": [t.get("hashtagName") for t in (it.get("textExtra") or []) if t.get("hashtagName")],
        "duration": (it.get("video") or {}).get("duration"),
        "adLabel": it.get("adLabelVersion") or it.get("commerceInfo"),
    }


def slim_user(u: dict) -> dict:
    ui = u.get("user_info") or u
    return {
        "type": "user",
        "uniqueId": ui.get("unique_id") or ui.get("uniqueId"),
        "nickname": ui.get("nickname"),
        "signature": ui.get("signature"),
        "follower_count": ui.get("follower_count") if "follower_count" in ui else (u.get("stats") or {}).get("followerCount"),
        "verified": ui.get("custom_verify") or ui.get("verified"),
        "uid": ui.get("uid") or ui.get("id"),
    }


def run_query(ctx, kind: str, q: str, out: Path, scroll: int) -> dict:
    url = KIND_URL[kind].format(q=quote(q))
    page = ctx.new_page()
    captured: list[dict] = []

    def on_response(resp):
        u = resp.url
        if "/api/search/" in u and resp.request.resource_type in ("xhr", "fetch"):
            raw = ""
            try:
                raw = resp.text()
            except Exception:  # noqa: BLE001
                raw = ""
            try:
                body = json.loads(raw) if raw else None
            except Exception:  # noqa: BLE001
                body = None
            captured.append({"url": u, "status": resp.status, "len": len(raw), "json": body})

    page.on("response", on_response)
    res = {"kind": kind, "query": q, "url": url, "xhr": [], "items": []}
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(6000)
        for _ in range(scroll):
            page.mouse.wheel(0, 3000)
            page.wait_for_timeout(2500)
        res["title"] = page.title()
        tag = re.sub(r"[^A-Za-z0-9]+", "_", f"{kind}_{q}")[:50]
        shot = out / f"tt_search_{tag}.png"
        page.screenshot(path=str(shot), full_page=False)
        res["screenshot"] = str(shot)
    except Exception as exc:  # noqa: BLE001
        res["error"] = repr(exc)
    finally:
        page.close()
    seen: dict[str, dict] = {}
    for c in captured:
        j = c.get("json")
        e = {"url": c["url"].split("?")[0], "status": c["status"], "len": c["len"]}
        if isinstance(j, dict):
            e["statusCode"] = j.get("status_code", j.get("statusCode"))
            e["has_more"] = j.get("has_more", j.get("hasMore"))
            e["keys"] = list(j.keys())[:14]
            lst = j.get("data") or []
            n = 0
            for d in lst:
                if isinstance(d, dict) and isinstance(d.get("item"), dict):
                    v = slim_video(d["item"])
                    if v.get("id"):
                        seen[f"v{v['id']}"] = v
                        n += 1
                elif isinstance(d, dict) and d.get("type") == 4 and d.get("user_list"):
                    pass
            for ul in (j.get("user_list") or []):
                s = slim_user(ul)
                if s.get("uniqueId"):
                    seen[f"u{s['uniqueId']}"] = s
                    n += 1
            for it in (j.get("itemList") or j.get("item_list") or []):
                if isinstance(it, dict) and it.get("id"):
                    v = slim_video(it)
                    seen[f"v{v['id']}"] = v
                    n += 1
            e["n_parsed"] = n
        res["xhr"].append(e)
    res["items"] = list(seen.values())
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--queries", nargs="+", required=True)
    ap.add_argument("--kind", default="general", choices=list(KIND_URL))
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--scroll", type=int, default=4)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    all_res = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
        for q in a.queries:
            r = run_query(ctx, a.kind, q, a.out, a.scroll)
            all_res.append(r)
            print(
                json.dumps(
                    {"kind": a.kind, "q": q, "title": r.get("title"), "error": r.get("error"),
                     "n_items": len(r["items"]), "xhr": [(x["url"].rsplit("/", 3)[-3:], x["status"], x["len"], x.get("n_parsed"), x.get("has_more")) for x in r["xhr"]]},
                    ensure_ascii=False,
                ),
                flush=True,
            )
            time.sleep(5)
        ctx.close()
        browser.close()
    fn = a.out / f"tt_search_{a.kind}{('_' + a.tag) if a.tag else ''}_{dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%SZ')}.json"
    fn.write_text(json.dumps(all_res, ensure_ascii=False, indent=2), encoding="utf-8")
    print("WROTE", fn)
    return 0


if __name__ == "__main__":
    sys.exit(main())
