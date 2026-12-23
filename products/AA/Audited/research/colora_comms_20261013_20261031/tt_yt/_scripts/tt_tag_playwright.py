#!/usr/bin/env python3
"""Mở trang thẻ/tìm kiếm công khai của TikTok bằng Chromium thật (không đăng nhập), bắt JSON API nội bộ của trang.

Dùng: python -I -X utf8 tt_tag_playwright.py --out <thư mục> --urls <url1> <url2> ... [--scroll N]
Với mỗi URL: ghi (a) JSON challenge-detail/search nhúng sẵn trong trang, (b) mọi phản hồi XHR có 'item_list'/'search'
(đã rút gọn: id video, createTime, desc, tác giả công khai, chỉ số), (c) ảnh chụp màn hình để XEM.
Không đăng nhập, không lưu bình luận hay thông tin người dùng thường.
"""
from __future__ import annotations

import argparse
import hashlib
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


def slim_item(it: dict) -> dict:
    a = it.get("author") if isinstance(it.get("author"), dict) else {}
    st = it.get("stats") or {}
    return {
        "id": it.get("id"),
        "createTime": it.get("createTime"),
        "desc": it.get("desc"),
        "author_uniqueId": a.get("uniqueId") if a else it.get("author"),
        "author_nickname": a.get("nickname") if a else None,
        "playCount": st.get("playCount"),
        "diggCount": st.get("diggCount"),
        "commentCount": st.get("commentCount"),
        "shareCount": st.get("shareCount"),
        "collectCount": st.get("collectCount"),
        "isAd": it.get("isAd"),
        "duetEnabled": it.get("duetEnabled"),
        "music": (it.get("music") or {}).get("title"),
        "textExtra": [t.get("hashtagName") for t in (it.get("textExtra") or []) if t.get("hashtagName")],
    }


def run(ctx, url: str, out: Path, scroll: int) -> dict:
    page = ctx.new_page()
    tag = re.sub(r"[^A-Za-z0-9]+", "_", url.split("tiktok.com/")[-1])[:60]
    res: dict = {"url": url, "tag": tag, "xhr": []}
    captured: list[dict] = []

    def on_response(resp):
        u = resp.url
        if ("item_list" in u or "/api/search" in u or "challenge/detail" in u) and resp.request.resource_type in ("xhr", "fetch"):
            raw = ""
            try:
                raw = resp.text()
            except Exception:  # noqa: BLE001
                raw = ""
            try:
                body = json.loads(raw) if raw else None
            except Exception:  # noqa: BLE001
                body = None
            captured.append(
                {"url": u[:300], "status": resp.status, "json": body, "body_len": len(raw), "body_head": raw[:160]}
            )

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
        res["final_url"] = page.url
        res["title"] = page.title()
        m = SCRIPT_RE.search(html)
        if m:
            try:
                data = json.loads(m.group(1))
                scope = data.get("__DEFAULT_SCOPE__", {})
                res["scope_keys"] = list(scope.keys())
                cd = scope.get("webapp.challenge-detail")
                if cd is not None:
                    res["challenge_detail"] = {
                        "statusCode": cd.get("statusCode"),
                        "challengeInfo": cd.get("challengeInfo"),
                    }
                res["scope_other"] = {
                    k: (v if isinstance(v, (int, str, float, bool)) or v is None else "…")
                    for k, v in scope.items()
                    if k not in ("webapp.challenge-detail",)
                }
            except Exception as exc:  # noqa: BLE001
                res["embedded_json_error"] = repr(exc)
        page.wait_for_timeout(3000)
        for _ in range(scroll):
            page.mouse.wheel(0, 2500)
            page.wait_for_timeout(1800)
        shot = out / f"tt_{tag}.png"
        page.screenshot(path=str(shot), full_page=False)
        res["screenshot"] = str(shot)
    except Exception as exc:  # noqa: BLE001
        res["error"] = repr(exc)
    finally:
        page.close()
    items: dict[str, dict] = {}
    for c in captured:
        j = c.get("json")
        entry = {
            "url": c["url"], "status": c["status"],
            "body_len": c.get("body_len"), "body_head": c.get("body_head") if not isinstance(j, dict) else None,
        }
        if isinstance(j, dict) and "challengeInfo" in j:
            res["challenge_detail_xhr"] = {"statusCode": j.get("statusCode"), "challengeInfo": j.get("challengeInfo")}
        if isinstance(j, dict):
            entry["keys"] = list(j.keys())[:12]
            entry["statusCode"] = j.get("statusCode") if "statusCode" in j else j.get("status_code")
            entry["hasMore"] = j.get("hasMore")
            lst = j.get("itemList") or j.get("item_list") or []
            if not lst and isinstance(j.get("data"), list):
                for d in j["data"]:
                    if isinstance(d, dict) and isinstance(d.get("item"), dict):
                        lst.append(d["item"])
            entry["n_items"] = len(lst)
            for it in lst:
                if isinstance(it, dict) and it.get("id"):
                    items[it["id"]] = slim_item(it)
        res["xhr"].append(entry)
    res["items"] = list(items.values())
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--urls", nargs="+", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--scroll", type=int, default=3)
    ap.add_argument("--headed", action="store_true")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not a.headed)
        ctx = browser.new_context(user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900})
        for u in a.urls:
            res = run(ctx, u, a.out, a.scroll)
            results.append(res)
            (a.out / f"tt_{res['tag']}.json").write_text(
                json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            print(
                json.dumps(
                    {k: res.get(k) for k in ("url", "title", "error", "screenshot")}
                    | {"n_items": len(res.get("items", [])), "n_xhr": len(res.get("xhr", []))},
                    ensure_ascii=False,
                ),
                flush=True,
            )
            time.sleep(4)
        ctx.close()
        browser.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
