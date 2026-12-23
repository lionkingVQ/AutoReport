"""V3d (kiểm chứng độc lập, kênh Google Play): mở trang Data safety bằng Chromium, bấm mở TỪNG mục xổ xuống (expand_more) và đọc chữ hiển thị,
để đối chiếu "mục đích" (purposes) từng loại dữ liệu với JSON của agent thu thập (play_data_safety_en_us_20261103.json).
Ghi: verify/v3d_datasafety_expanded_text.txt ; verify/v3d_datasafety_compare.json ; ảnh -> media/play/verify/shots/v_datasafety_expanded.png
usage: python -I -X utf8 v3d_datasafety_expand.py
"""
import json
import pathlib
import re
from datetime import datetime, timezone

from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).resolve().parent
VERIFY = HERE.parent
PLAY = VERIFY.parent
AA_ROOT = HERE.parents[5]
SHOTS = AA_ROOT / "scratchpad" / "colora-comms-20261103" / "media" / "play" / "verify" / "shots"
URL = "https://play.google.com/store/apps/datasafety?id=app.getcolora.android&hl=en&gl=us"

with sync_playwright() as p:
    br = p.chromium.launch(headless=True)
    ctx = br.new_context(locale="en-US", viewport={"width": 1366, "height": 1400})
    page = ctx.new_page()
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(5000)
    loc = page.locator('xpath=//*[normalize-space(text())="expand_more"]')
    n = loc.count()
    clicked = 0
    for i in range(n):
        try:
            loc.nth(i).click(timeout=2500)
            clicked += 1
            page.wait_for_timeout(250)
        except Exception:  # noqa: BLE001
            pass
    # lượt bổ sung bằng click trong trang (JS) cho các mục còn đóng
    for _ in range(4):
        js_clicked = page.evaluate("""() => { let c = 0; document.querySelectorAll('*').forEach(e => { if (e.children.length === 0 && e.textContent.trim() === 'expand_more') { const t = e.closest('[role=button],button,[jsaction]') || e.parentElement; if (t) { t.click(); c++; } } }); return c; }""")
        clicked += js_clicked
        page.wait_for_timeout(500)
        if js_clicked == 0:
            break
    page.wait_for_timeout(1000)
    txt = page.inner_text("body")
    page.screenshot(path=str(SHOTS / "v_datasafety_expanded.png"), full_page=True)
    ctx.close()
    br.close()
(VERIFY / "v3d_datasafety_expanded_text.txt").write_text(txt, encoding="utf-8")

# so với JSON của agent thu thập
coll = json.load(open(PLAY / "play_data_safety_en_us_20261103.json", encoding="utf-8"))
res = {"run_at_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "expanders_found": n, "expanders_clicked": clicked, "checks": []}
for section in ("shared", "collected"):
    for cat in coll[section]:
        for t in cat["types"]:
            ok_type = t["type"] in txt
            purposes = [x.strip() for x in re.split(r",\s*(?=[A-Z])", t["purposes"])]
            res["checks"].append({"section": section, "category": cat["category"], "type": t["type"], "type_visible": ok_type,
                                  "purposes_collector": t["purposes"], "all_purpose_words_visible": all(w.split(",")[0] in txt for w in purposes)})
(VERIFY / "v3d_datasafety_compare.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("expanders", n, "clicked", clicked, "text_len", len(txt))
print("all types visible:", all(c["type_visible"] for c in res["checks"]), "| all purposes visible:", all(c["all_purpose_words_visible"] for c in res["checks"]))
i = txt.find("Data shared")
print(txt[i:i + 2600])
