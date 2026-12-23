"""V3 (kiểm chứng độc lập, kênh Google Play): mở trang Play thật bằng Playwright Chromium, tự chụp và đọc.
Khác agent thu thập ở chỗ: (a) bấm mở hộp thoại "About this app" để đọc "Released on"/"Updated on" TRÊN GIAO DIỆN (nâng T2 -> T1),
(b) mở hộp thoại Data safety, (c) kiểm có/không mục "Ratings and reviews" và nút xem trailer ngay trên DOM, (d) chụp cả desktop lẫn mobile.
Ghi ảnh -> media/play/verify/shots/ ; chữ hiển thị -> verify/v3_visible_text_*.txt ; tóm tắt -> verify/v3_playwright_summary.json
usage: python -I -X utf8 v3_playwright_render.py
"""
import json
import pathlib
import re
from datetime import datetime, timezone

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
AA_ROOT = HERE.parents[5]
SHOTS = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "verify" / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)
PKG = "app.getcolora.android"
URL = f"https://play.google.com/store/apps/details?id={PKG}&hl=en&gl=us"


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


summary = {"run_at_utc": now(), "url": URL, "views": []}
with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    for name, vp, mobile in (("desktop", {"width": 1366, "height": 900}, False), ("mobile", {"width": 412, "height": 915}, True)):
        ctx = br.new_context(locale="en-US", viewport=vp, is_mobile=mobile, has_touch=mobile)
        page = ctx.new_page()
        v = {"view": name, "steps": []}
        try:
            resp = page.goto(URL, wait_until="domcontentloaded", timeout=60000)
            v["http"] = resp.status if resp else None
            page.wait_for_timeout(6000)
            for _ in range(5):
                page.mouse.wheel(0, 1200)
                page.wait_for_timeout(500)
            page.evaluate("window.scrollTo(0,0)")
            page.wait_for_timeout(800)
            page.screenshot(path=str(SHOTS / f"v_page_{name}.png"), full_page=True)
            txt = page.inner_text("body")
            (VERIFY / f"v3_visible_text_{name}.txt").write_text(txt, encoding="utf-8")
            v["title"] = page.title()
            v["has_ratings_and_reviews_text"] = bool(re.search(r"Ratings and reviews|Rate this app|reviews", txt, re.I))
            v["has_trailer_text"] = bool(re.search(r"trailer|Watch video|play_circle", txt, re.I))
            v["has_in_app_purchases_text"] = bool(re.search(r"In-app purchases|Offers in-app", txt, re.I))
            v["has_contains_ads_text"] = "Contains ads" in txt
            v["updated_on_visible"] = (re.search(r"Updated on\s*\n?\s*([A-Za-z]{3,9} \d{1,2}, \d{4})", txt) or [None, None])[1]
            v["downloads_visible"] = (re.search(r"(\d[\d,.]*[KMB]?\+)\s*\n?\s*Downloads", txt) or [None, None])[1]
            v["n_img_tags"] = page.locator("img").count()
            v["n_video_tags"] = page.locator("video").count()
            # (a) hộp thoại About this app
            opened = False
            for sel in ('button[aria-label*="About this app"]', 'button:has-text("About this app")', 'h2:has-text("About this app")'):
                try:
                    loc = page.locator(sel).first
                    if loc.count():
                        loc.click(timeout=4000)
                        opened = True
                        v["steps"].append(f"clicked about via {sel}")
                        break
                except Exception as e:  # noqa: BLE001
                    v["steps"].append(f"about click fail {sel}: {type(e).__name__}")
            page.wait_for_timeout(2500)
            if opened:
                dlg = ""
                try:
                    dlg = page.inner_text('[role="dialog"]')
                except Exception as e:  # noqa: BLE001
                    v["steps"].append(f"dialog text fail: {type(e).__name__}")
                (VERIFY / f"v3_about_dialog_{name}.txt").write_text(dlg, encoding="utf-8")
                page.screenshot(path=str(SHOTS / f"v_about_dialog_{name}.png"))
                v["about_dialog_len"] = len(dlg)
                v["released_on_visible"] = (re.search(r"Released on\s*\n?\s*([A-Za-z]{3,9} \d{1,2}, \d{4})", dlg) or [None, None])[1]
                v["about_updated_visible"] = (re.search(r"Updated on\s*\n?\s*([A-Za-z]{3,9} \d{1,2}, \d{4})", dlg) or [None, None])[1]
                v["about_version_visible"] = (re.search(r"Version\s*\n?\s*([0-9][0-9.]*)", dlg) or [None, None])[1]
                v["about_requires_visible"] = (re.search(r"Requires Android\s*\n?\s*([^\n]+)", dlg) or [None, None])[1]
                try:
                    page.keyboard.press("Escape")
                    page.wait_for_timeout(800)
                except Exception:  # noqa: BLE001
                    pass
            # (b) hộp thoại Data safety
            opened2 = False
            for sel in ('button[aria-label*="Data safety"]', 'h2:has-text("Data safety")', 'button:has-text("See details")'):
                try:
                    loc = page.locator(sel).first
                    if loc.count():
                        loc.click(timeout=4000)
                        opened2 = True
                        v["steps"].append(f"clicked datasafety via {sel}")
                        break
                except Exception as e:  # noqa: BLE001
                    v["steps"].append(f"ds click fail {sel}: {type(e).__name__}")
            page.wait_for_timeout(2500)
            if opened2:
                dlg2 = ""
                try:
                    dlg2 = page.inner_text('[role="dialog"]')
                except Exception as e:  # noqa: BLE001
                    v["steps"].append(f"ds dialog text fail: {type(e).__name__}")
                (VERIFY / f"v3_datasafety_dialog_{name}.txt").write_text(dlg2, encoding="utf-8")
                page.screenshot(path=str(SHOTS / f"v_datasafety_dialog_{name}.png"))
                v["datasafety_dialog_len"] = len(dlg2)
        except Exception as e:  # noqa: BLE001
            v["error"] = f"{type(e).__name__}: {str(e)[:300]}"
        summary["views"].append(v)
        ctx.close()
    br.close()
(VERIFY / "v3_playwright_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1))
