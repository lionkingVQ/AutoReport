#!/usr/bin/env python3
"""X Ads Repository (DSA): gọi POST /ads-repository/api/ads-search từ trong trang với userId CHÍNH XÁC (chuỗi JSON dựng tay để không mất
độ chính xác số 64-bit như giao diện) cho các handle liên quan Colora; countries = toàn bộ danh sách 'Entire EU' (lấy bằng cách bấm giao diện).
Khoảng ngày: cả năm 2026 (01/01–04/11) và cửa sổ 13–31/10/2026; kèm đối chứng (duolingo).

Chạy:  python x_ads_search.py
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
HANDLES = ["getcolora", "Coloraapp", "colora_official", "colora_app", "UmeLabs", "Colora", "duolingo"]
JS_POST = """
async ([path, bodyText]) => {
  const r = await fetch(path, {method: 'POST', headers: {'content-type': 'application/json'}, body: bodyText, credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def main():
    captured = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_req(r):
            if "ads-search" in r.url:
                captured["last_ads_search"] = r.post_data

        pg.on("request", on_req)
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        # danh sách 27 nước EU theo đúng các nước trong ô quốc gia của giao diện (Austria ... Sweden)
        countries = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE", "IT", "LV", "LT", "LU", "MT",
                     "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"]
        print("số nước:", len(countries))
        # tra id chính xác bằng user-search
        ids = {}
        for h in HANDLES:
            r = pg.evaluate("""async (n) => { const r = await fetch('/ads-repository/api/user-search', {method:'POST', headers:{'content-type':'application/json'},
                              body: JSON.stringify({screenName:n}), credentials:'include'}); return await r.text(); }""", h)
            m = re.search(r'"id_str":"(\d+)"', r)
            ids[h] = m.group(1) if m else None
            time.sleep(0.8)
        print("id:", ids)
        res = {}
        cj = json.dumps(countries)
        for h, uid in ids.items():
            if not uid:
                continue
            for wname, s, e in (("year_2026", "2026-01-01", "2026-11-04"), ("win_13_31oct", "2026-10-13", "2026-10-31")):
                body = f'{{"userId":{uid},"countries":{cj},"startDate":"{s}","endDate":"{e}"}}'
                r = pg.evaluate(JS_POST, ["/ads-repository/api/ads-search", body])
                try:
                    j = json.loads(r["text"])
                except Exception:  # noqa: BLE001
                    j = {"raw": r["text"][:200]}
                n = len(j.get("ads") or []) if isinstance(j, dict) else None
                res[f"{h}|{wname}"] = {"http": r["status"], "n_ads": n, "sample": (j.get("ads") or [])[:2] if isinstance(j, dict) else j}
                print(f"[{h} id={uid} {wname}] HTTP {r['status']} ads={n}")
                time.sleep(1.0)
        (OUT / "results.json").write_text(json.dumps({"countries": countries, "ids": ids, "res": res}, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    main()
