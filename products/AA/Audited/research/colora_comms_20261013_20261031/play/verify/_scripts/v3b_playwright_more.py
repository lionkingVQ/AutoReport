"""V3b (kiểm chứng độc lập, kênh Google Play): bổ sung cho V3.
 (a) Mở rộng khối "App support" để đọc thông tin liên hệ nhà phát hành ngay trên giao diện (pháp nhân/địa chỉ có hiển thị thật không).
 (b) Cuộn hộp thoại "About this app" tới cuối và chụp (đọc "Released on", "Version", "Offered by" bằng mắt).
 (c) Mở trang Data safety (/store/apps/datasafety) bằng trình duyệt, chụp và lấy chữ hiển thị để so với JSON của agent thu thập.
 (d) Kiểm trang thử nghiệm mở (open beta): chỉ ghi chuỗi chuyển hướng (không đăng nhập).
Ghi ảnh -> media/play/verify/shots/ ; chữ -> verify/v3b_*.txt ; tóm tắt -> verify/v3b_summary.json
usage: python -I -X utf8 v3b_playwright_more.py
"""
import json
import pathlib
import re
from datetime import datetime, timezone

import requests
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
AA_ROOT = HERE.parents[5]
SHOTS = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "verify" / "shots"
PKG = "app.getcolora.android"
URL = f"https://play.google.com/store/apps/details?id={PKG}&hl=en&gl=us"
DS_URL = f"https://play.google.com/store/apps/datasafety?id={PKG}&hl=en&gl=us"


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


summary = {"run_at_utc": now(), "steps": []}
with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    ctx = br.new_context(locale="en-US", viewport={"width": 1366, "height": 1000})
    page = ctx.new_page()
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(6000)
    # (a) App support
    try:
        page.locator('button:has-text("App support")').first.click(timeout=5000)
        page.wait_for_timeout(1500)
        t = page.inner_text("body")
        i = t.find("App support")
        seg = t[i:i + 700]
        (VERIFY / "v3b_app_support_text.txt").write_text(seg, encoding="utf-8")
        summary["app_support_text_head"] = seg[:600]
        page.screenshot(path=str(SHOTS / "v_app_support_expanded.png"), clip={"x": 880, "y": 380, "width": 480, "height": 420})
    except Exception as e:  # noqa: BLE001
        summary["steps"].append(f"app_support fail {type(e).__name__}: {str(e)[:150]}")
    # (b) About this app, cuộn tới cuối
    try:
        page.locator('button[aria-label*="About this app"]').first.click(timeout=5000)
        page.wait_for_timeout(2500)
        page.evaluate("""() => { const d = document.querySelector('[role="dialog"]'); if(!d) return; const els = d.querySelectorAll('*'); for (const e of els) { if (e.scrollHeight > e.clientHeight + 20) { e.scrollTop = e.scrollHeight; } } }""")
        page.wait_for_timeout(1200)
        page.screenshot(path=str(SHOTS / "v_about_dialog_bottom.png"))
        summary["steps"].append("about dialog scrolled + screenshot ok")
        page.keyboard.press("Escape")
    except Exception as e:  # noqa: BLE001
        summary["steps"].append(f"about scroll fail {type(e).__name__}: {str(e)[:150]}")
    # (c) Data safety
    try:
        page.goto(DS_URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(5000)
        txt = page.inner_text("body")
        (VERIFY / "v3b_datasafety_visible_text.txt").write_text(txt, encoding="utf-8")
        page.screenshot(path=str(SHOTS / "v_datasafety_page.png"), full_page=True)
        summary["datasafety_len"] = len(txt)
        summary["datasafety_title"] = page.title()
    except Exception as e:  # noqa: BLE001
        summary["steps"].append(f"datasafety fail {type(e).__name__}: {str(e)[:150]}")
    ctx.close()
    br.close()
# (d) open beta
try:
    r = requests.get(f"https://play.google.com/apps/testing/{PKG}", allow_redirects=True, timeout=30,
                     headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"})
    summary["open_beta"] = {"chain": [(h.status_code, h.headers.get("Location", "")[:160]) for h in r.history], "final_http": r.status_code,
                            "final_url": r.url[:200], "title": (re.search(r"<title>(.*?)</title>", r.text, re.S) or [None, ""])[1][:80]}
except Exception as e:  # noqa: BLE001
    summary["open_beta"] = f"EXC {type(e).__name__}: {str(e)[:120]}"
(VERIFY / "v3b_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1)[:3000])
