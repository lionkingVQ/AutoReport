#!/usr/bin/env python3
"""Kiểm chứng độc lập (agent verify, kênh ig): dò thêm các handle Instagram có thể là tài khoản chính thức khác của Colora / Ume Labs / AF10
bằng trang web ẩn danh (Playwright Chromium mặc định, không đăng nhập, không đổi User-Agent), CÓ đối chứng giả (handle bịa) và đối chứng dương (colora_app).
Mỗi handle: tiêu đề trang, og:description, 300 ký tự chữ nhìn thấy. Không lưu bài/ảnh/bình luận của tài khoản lạ.

Dùng:  python -X utf8 -I v_handle_probe.py
Ghi:   <ig>/verify/handle_probe_<UTC>.json
"""
from __future__ import annotations

import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent

CONTROL_FAKE = "qx_colora_v3m8t2"
CONTROL_POS = "colora_app"
CANDIDATES = [
    "colora_official", "colora.hq", "colorahq", "joincolora", "trycolora", "usecolora", "colora_coloring", "coloracoloring",
    "colora.community", "getcolora_app", "colora.app.official", "colora_app_official", "thecoloraapp",
    "ume.labs", "ume_labs", "umelabsapp", "af10srl", "af10.srl", "af10_srl",
]


def probe(page, handle: str) -> dict:
    url = f"https://www.instagram.com/{handle}/"
    rec = {"handle": handle, "url": url, "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        resp = page.goto(url, wait_until="domcontentloaded", timeout=45000)
        rec["http_status"] = resp.status if resp else None
        try:
            page.wait_for_load_state("networkidle", timeout=12000)
        except Exception:
            pass
        time.sleep(1.5)
        rec["final_url"] = page.url
        rec["title"] = page.title()
        meta = page.evaluate("""() => Object.fromEntries(Array.from(document.querySelectorAll('meta[property="og:description"],meta[name="description"]')).map(m => [m.getAttribute('property')||m.getAttribute('name'), m.getAttribute('content')]))""")
        rec["og_description"] = (meta.get("og:description") or meta.get("description") or "")[:260]
        text = page.evaluate("() => document.body ? document.body.innerText : ''")
        rec["visible_head"] = re.sub(r"\s+", " ", text)[:300]
        t = (rec["title"] or "").lower()
        rec["exists"] = not ("isn't available" in t or "isn’t available" in t or "page not found" in t) and "(@" in (rec["title"] or "")
    except Exception as exc:  # noqa: BLE001
        rec["error"] = repr(exc)[:400]
    return rec


def main() -> None:
    from playwright.sync_api import sync_playwright
    cands = sys.argv[1:] or CANDIDATES  # tham số dòng lệnh = danh sách handle cần dò lại
    order = [CONTROL_POS, CONTROL_FAKE] + cands + [CONTROL_FAKE]
    res = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={"width": 1280, "height": 1200}, locale="en-US", timezone_id="UTC")
        page = ctx.new_page()
        for h in order:
            r = probe(page, h)
            res.append(r)
            print(h, "| status", r.get("http_status"), "| exists", r.get("exists"), "| title:", (r.get("title") or "")[:80], "| og:", (r.get("og_description") or "")[:100], "| err", r.get("error"))
            time.sleep(4)
        browser.close()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    path = OUT / f"handle_probe_{stamp}.json"
    path.write_text(json.dumps({"controls": {"fake": CONTROL_FAKE, "positive": CONTROL_POS}, "runs": res}, ensure_ascii=False, indent=2), encoding="utf-8")
    print("saved", path)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
