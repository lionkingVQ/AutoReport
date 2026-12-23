#!/usr/bin/env python3
"""Mở chi tiết từng thẻ Ad Library (nút "See ad details" / "See summary details") và lưu hộp thoại + GraphQL.

Một lần mở trang view-all (page id Colora) -> cuộn tới hết thẻ -> bấm lần lượt từng nút chi tiết.
Lưu: raw/details_<tag>/detail_<NNN>.json {index, dialog_text, graphql:[{meta,text}]} + ảnh chụp hộp thoại (tuỳ chọn).
Không đăng nhập. Không lưu cookie/token.

  python collect_details.py --tag de --country DE --limit 2 --shots
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from collect_adlib import UA, build_url, COUNT_JS, wait_ready  # noqa: E402
import adlib_parse  # noqa: E402

RAW = adlib_parse.RAW

BTN_SEL = 'div[role="button"]:has-text("See ad details"), div[role="button"]:has-text("See summary details")'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--country", required=True)
    ap.add_argument("--page-id", default="1292076903990306")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--shots", action="store_true")
    ap.add_argument("--headed", action="store_true")
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    d = RAW / f"details_{a.tag}"
    d.mkdir(parents=True, exist_ok=True)
    url = build_url({"tag": a.tag, "country": a.country, "page_id": a.page_id})
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=not a.headed, args=["--disable-blink-features=AutomationControlled"])
        ctx = browser.new_context(viewport={"width": 1400, "height": 1600}, locale="en-US", user_agent=UA)
        page = ctx.new_page()
        gql = []

        def on_response(r):
            try:
                if "/api/graphql" in r.url and r.request.method == "POST":
                    post = urllib.parse.parse_qs(r.request.post_data or "")
                    meta = {k: (post.get(k) or [""])[0][:3000] for k in ("doc_id", "fb_api_req_friendly_name", "variables")}
                    gql.append({"meta": meta, "text": r.text()})
            except Exception as e:
                gql.append({"meta": {"error": f"{type(e).__name__}: {e}"}, "text": ""})

        page.on("response", on_response)
        page.goto(url, wait_until="domcontentloaded", timeout=70000)
        print("ready:", wait_ready(page), flush=True)
        page.wait_for_timeout(5000)
        for label in ("Decline optional cookies", "Allow all cookies"):
            try:
                b = page.get_by_role("button", name=label)
                if b.count():
                    b.first.click(timeout=2500)
                    page.wait_for_timeout(1200)
                    break
            except Exception:
                pass
        last, still = -1, 0
        for _ in range(60):
            n = page.evaluate(COUNT_JS)
            still = still + 1 if n == last else 0
            last = n
            if still >= 6:
                break
            page.mouse.wheel(0, 4200)
            page.wait_for_timeout(3000)
        page.evaluate("() => window.scrollTo(0, 0)")
        page.wait_for_timeout(1000)
        btns = page.locator(BTN_SEL)
        total = btns.count()
        print(f"cards={last} buttons={total}", flush=True)
        end = total if not a.limit else min(total, a.start + a.limit)
        for i in range(a.start, end):
            gql.clear()
            rec = {"index": i, "utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
            try:
                b = btns.nth(i)
                b.scroll_into_view_if_needed(timeout=8000)
                page.wait_for_timeout(400)
                b.click(timeout=8000)
                page.wait_for_timeout(3500)
                dlg = page.locator('div[role="dialog"]').last
                rec["dialog_text"] = dlg.inner_text(timeout=8000) if dlg.count() else page.evaluate("() => document.body.innerText")[:4000]
                if a.shots:
                    page.screenshot(path=str(d / f"detail_{i:03d}.png"), full_page=False)
            except Exception as e:
                rec["error"] = f"{type(e).__name__}: {e}"[:300]
            rec["graphql"] = list(gql)
            (d / f"detail_{i:03d}.json").write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
            m = re.search(r"Library ID:?\s*(\d+)", rec.get("dialog_text", "") or "")
            print(i, (m.group(1) if m else "?"), "gql=", len(rec["graphql"]), rec.get("error", ""), flush=True)
            try:
                page.keyboard.press("Escape")
                page.wait_for_timeout(900)
                # nếu hộp thoại còn mở, bấm nút đóng
                if page.locator('div[role="dialog"]').count():
                    c = page.get_by_role("button", name="Close")
                    if c.count():
                        c.first.click(timeout=2000)
                        page.wait_for_timeout(700)
            except Exception:
                pass
        ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
