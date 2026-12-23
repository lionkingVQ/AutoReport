#!/usr/bin/env python3
"""Mở trang công khai bằng Playwright Chromium mặc định (không đăng nhập, không đổi User-Agent, không né CAPTCHA/login wall)
rồi lưu: tiêu đề, meta og:*, chữ nhìn thấy, danh sách link, ảnh chụp màn hình.

Dùng:  python ig_web_snapshot.py <nhãn> <url> [<nhãn> <url> ...]
Ghi:   <scratchpad>/media/ig/_web/<nhãn>.json|.png ; tổng hợp web_snapshots_20261103.json cạnh script (thư mục ig/).
Gặp login wall / CAPTCHA / checkpoint thì GHI NHẬN và dừng ở trang đó — không tìm cách vượt.
"""
from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent


def find_repo(start: Path) -> Path:
    for p in [start, *start.parents]:
        if (p / "CLAUDE.md").exists() and (p / "config").is_dir():
            return p
    raise SystemExit("Không tìm thấy gốc repo.")


REPO = find_repo(HERE)
OUT = REPO / "products/AA/scratchpad/colora-comms-20261103/media/ig/_web"
OUT.mkdir(parents=True, exist_ok=True)
SUMMARY = HERE.parent / "web_snapshots_20261103.json"

LOGIN_MARKERS = ("accounts/login", "/checkpoint", "challenge")
WALL_TEXT = ("log in to continue", "login to continue", "sign up to see", "log in to see", "captcha", "verify you are human",
             "sorry, this page isn't available", "page not found", "the link you followed may be broken")


def snap(page, label: str, url: str) -> dict:
    rec = {"label": label, "url": url, "read_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    try:
        resp = page.goto(url, wait_until="domcontentloaded", timeout=45000)
        rec["http_status"] = resp.status if resp else None
        try:
            page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        time.sleep(1.5)
        rec["final_url"] = page.url
        rec["title"] = page.title()
        metas = page.evaluate("""() => Object.fromEntries(Array.from(document.querySelectorAll('meta[property^="og:"],meta[name="description"],meta[name="twitter:title"]')).map(m => [m.getAttribute('property')||m.getAttribute('name'), m.getAttribute('content')]))""")
        rec["meta"] = metas
        text = page.evaluate("() => document.body ? document.body.innerText : ''")
        rec["text"] = text[:6000]
        links = page.evaluate("""() => Array.from(document.querySelectorAll('a[href]')).map(a => ({text:(a.innerText||'').trim().slice(0,160), href:a.href}))""")
        rec["links"] = links[:200]
        low = (text or "").lower()
        rec["wall_markers"] = [m for m in WALL_TEXT if m in low] + [m for m in LOGIN_MARKERS if m in page.url.lower()]
        shot = OUT / f"{label}.png"
        page.screenshot(path=str(shot), full_page=False)
        rec["screenshot"] = str(shot.relative_to(REPO)).replace("\\", "/")
    except Exception as exc:
        rec["error"] = repr(exc)[:400]
    (OUT / f"{label}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    return rec


def main() -> None:
    args = sys.argv[1:]
    if len(args) < 2 or len(args) % 2:
        print(__doc__)
        return
    pairs = list(zip(args[::2], args[1::2]))
    from playwright.sync_api import sync_playwright
    results = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={"width": 1280, "height": 1600}, locale="en-US")
        page = ctx.new_page()
        for label, url in pairs:
            r = snap(page, label, url)
            results.append(r)
            print(label, "| status", r.get("http_status"), "| final", r.get("final_url"), "| title:", (r.get("title") or "")[:100], "| walls:", r.get("wall_markers"), "| err:", r.get("error"))
            time.sleep(3)
        browser.close()
    prev = []
    if SUMMARY.exists():
        try:
            prev = json.loads(SUMMARY.read_text(encoding="utf-8"))
        except Exception:
            prev = []
    SUMMARY.write_text(json.dumps(prev + results, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
