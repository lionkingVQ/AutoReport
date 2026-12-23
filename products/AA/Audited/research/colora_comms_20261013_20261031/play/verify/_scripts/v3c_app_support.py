"""V3c (kiểm chứng độc lập, kênh Google Play): mở khối "App support" (thông tin liên hệ nhà phát hành) bằng nhiều bộ chọn khác nhau và chụp.
Mục đích: nâng phần pháp nhân/địa chỉ AF10 SRL từ T2 (JSON nhúng) lên T1 (đọc trên giao diện).
Ghi: verify/v3c_app_support.json ; media/play/verify/shots/v_app_support_*.png
usage: python -I -X utf8 v3c_app_support.py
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
URL = "https://play.google.com/store/apps/details?id=app.getcolora.android&hl=en&gl=us"
out = {"run_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "attempts": []}
with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    for vp_name, vp in (("desktop", {"width": 1366, "height": 1000}), ("mobile", {"width": 412, "height": 915})):
        ctx = br.new_context(locale="en-US", viewport=vp, is_mobile=(vp_name == "mobile"))
        page = ctx.new_page()
        page.goto(URL, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(6000)
        before = page.inner_text("body")
        done = False
        for label, loc in (("get_by_text exact", lambda: page.get_by_text("App support", exact=True).first),
                           ("aria-label contains", lambda: page.locator('[aria-label*="App support"]').first),
                           ("role=button name", lambda: page.get_by_role("button", name=re.compile("App support", re.I)).first),
                           ("xpath ancestor button", lambda: page.locator('xpath=//*[normalize-space(text())="App support"]/ancestor-or-self::*[self::button or @role="button" or @jsaction][1]').first),
                           ("expand_more sibling", lambda: page.locator('xpath=//*[normalize-space(text())="App support"]/following::*[normalize-space(text())="expand_more"][1]').first)):
            try:
                l = loc()
                if l.count() == 0:
                    out["attempts"].append({"view": vp_name, "how": label, "result": "count=0"})
                    continue
                l.click(timeout=4000)
                page.wait_for_timeout(1500)
                after = page.inner_text("body")
                grew = len(after) - len(before)
                out["attempts"].append({"view": vp_name, "how": label, "result": f"clicked; text grew by {grew} chars"})
                if grew > 20:
                    i = after.find("App support")
                    seg = after[i:i + 900]
                    out[f"app_support_text_{vp_name}"] = seg
                    page.screenshot(path=str(SHOTS / f"v_app_support_{vp_name}.png"), full_page=(vp_name == "mobile"))
                    done = True
                    break
            except Exception as e:  # noqa: BLE001
                out["attempts"].append({"view": vp_name, "how": label, "result": f"{type(e).__name__}: {str(e)[:120]}"})
        out[f"done_{vp_name}"] = done
        ctx.close()
    br.close()
(VERIFY / "v3c_app_support.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1)[:3500])
