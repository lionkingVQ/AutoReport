#!/usr/bin/env python3
"""Đối chứng cho X Ads Repository: thử các tài khoản quảng cáo lớn (khoảng ngày hẹp, vài nước) để có ít nhất một ca trả quảng cáo > 0,
chứng minh API ads-search chạy khi có dữ liệu (lần chạy trước: đối chứng duolingo trả HTTP 503).

Chạy:  python x_ads_control.py
"""
import json
import re
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "_raw" / "x_ads_search"
OUT.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
HANDLES = ["amazon", "AmazonDE", "Booking", "temu", "Spotify", "SamsungMobile", "McDonalds", "Netflix", "duolingo"]
JS_POST = """
async ([path, bodyText]) => {
  const r = await fetch(path, {method: 'POST', headers: {'content-type': 'application/json'}, body: bodyText, credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def main():
    res = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        for h in HANDLES:
            r = pg.evaluate("""async (n) => { const r = await fetch('/ads-repository/api/user-search', {method:'POST', headers:{'content-type':'application/json'},
                              body: JSON.stringify({screenName:n}), credentials:'include'}); return await r.text(); }""", h)
            m = re.search(r'"id_str":"(\d+)"', r)
            uid = m.group(1) if m else None
            if not uid:
                print(f"[{h}] không có id: {r[:100]}")
                continue
            for wname, s, e, cc in (("27oct_3nov_FR", "2026-10-27", "2026-11-03", ["FR"]), ("27oct_3nov_DE_FR_IT_ES_NL", "2026-10-27", "2026-11-03", ["DE", "FR", "IT", "ES", "NL"])):
                body = f'{{"userId":{uid},"countries":{json.dumps(cc)},"startDate":"{s}","endDate":"{e}"}}'
                rr = None
                for attempt in range(3):
                    rr = pg.evaluate(JS_POST, ["/ads-repository/api/ads-search", body])
                    if rr["status"] == 200:
                        break
                    time.sleep(6 * (attempt + 1))
                try:
                    j = json.loads(rr["text"])
                except Exception:  # noqa: BLE001
                    j = {"raw": rr["text"][:150]}
                n = len(j.get("ads") or []) if isinstance(j, dict) else None
                res[f"{h}|{wname}"] = {"uid": uid, "http": rr["status"], "n_ads": n}
                print(f"[{h} id={uid} {wname}] HTTP {rr['status']} ads={n}", flush=True)
                if n:
                    print("   mẫu khoá:", sorted((j['ads'][0] or {}).keys())[:12])
                time.sleep(1.2)
        (OUT / "control_results.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
