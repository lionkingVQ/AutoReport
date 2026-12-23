#!/usr/bin/env python3
"""Mở hồ sơ TikTok công khai bằng Chromium thật (Playwright, không đăng nhập) để qua thử thách JS của WAF.

Với mỗi handle: tải https://www.tiktok.com/@<handle>, đợi JSON nhúng __UNIVERSAL_DATA_FOR_REHYDRATION__,
đọc webapp.user-detail (statusCode, user, stats), chụp ảnh màn hình để XEM. Có handle ĐỐI CHỨNG (giả)
để phân biệt "tồn tại thật" với "WAF trả cùng một trang".

Dùng: python -I -X utf8 tt_profile_playwright.py --out <thư mục> handle1 handle2 ...
Không lưu thông tin người dùng thường; chỉ hồ sơ đang xét.
"""
from __future__ import annotations

import argparse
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
WAIT_S = 40  # giây tối đa đợi WAF giải thử thách (đổi bằng --wait)
SCRIPT_RE = re.compile(
    r'<script id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>', re.S
)


def probe(ctx, handle: str, out: Path) -> dict:
    page = ctx.new_page()
    url = f"https://www.tiktok.com/@{handle}"
    res: dict = {"handle": handle, "url": url}
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        # đợi WAF giải xong: chờ tới khi có script dữ liệu hoặc hết 25 giây
        t0 = time.time()
        html = ""
        while time.time() - t0 < WAIT_S:
            try:
                html = page.content()
            except Exception:  # noqa: BLE001 - trang đang chuyển hướng khi WAF giải thử thách
                page.wait_for_timeout(1000)
                continue
            if "__UNIVERSAL_DATA_FOR_REHYDRATION__" in html:
                break
            page.wait_for_timeout(1000)
        res["waited_s"] = round(time.time() - t0, 1)
        res["final_url"] = page.url
        res["title"] = page.title()
        m = SCRIPT_RE.search(html)
        if not m:
            res["json_found"] = False
            res["body_len"] = len(html)
        else:
            res["json_found"] = True
            data = json.loads(m.group(1))
            scope = data.get("__DEFAULT_SCOPE__", {})
            ud = scope.get("webapp.user-detail", {})
            res["statusCode"] = ud.get("statusCode")
            res["statusMsg"] = ud.get("statusMsg")
            ui = ud.get("userInfo") or {}
            user = ui.get("user") or {}
            res["user"] = {
                k: user.get(k)
                for k in (
                    "id", "uniqueId", "nickname", "signature", "verified", "privateAccount",
                    "createTime", "region", "language", "bioLink", "secUid",
                )
            }
            res["stats"] = ui.get("stats")
            res["statsV2"] = ui.get("statsV2")
        try:  # đợi lưới video / phần bio vẽ xong rồi mới chụp để ảnh không trắng
            page.wait_for_selector(
                '[data-e2e="user-post-item"], [data-e2e="user-bio"], [data-e2e="user-page"]',
                timeout=20000,
            )
        except Exception:  # noqa: BLE001
            pass
        page.wait_for_timeout(2500)
        shot = out / f"tt_profile_{handle}.png"
        page.screenshot(path=str(shot), full_page=False)
        res["screenshot"] = str(shot)
    except Exception as exc:  # noqa: BLE001
        res["error"] = repr(exc)
    finally:
        page.close()
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("handles", nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--headed", action="store_true")
    ap.add_argument("--wait", type=int, default=40)
    a = ap.parse_args()
    global WAIT_S
    WAIT_S = a.wait
    a.out.mkdir(parents=True, exist_ok=True)
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=not a.headed)
        for h in a.handles:
            # mỗi handle một ngữ cảnh trình duyệt mới + nghỉ vài giây: dồn dập thì WAF của TikTok đòi thử thách lại
            ctx = browser.new_context(
                user_agent=UA, locale="en-US", viewport={"width": 1280, "height": 900}
            )
            res = probe(ctx, h, a.out)
            ctx.close()
            results.append(res)
            print(json.dumps(res, ensure_ascii=False)[:900], flush=True)
            time.sleep(4)
        browser.close()
    (a.out / "tt_profile_playwright_summary.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
