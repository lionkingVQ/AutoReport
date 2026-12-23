#!/usr/bin/env python3
"""VERIFY ads_other — X Ads Repository: tìm 'điểm cắt dữ liệu' của kho (ngày muộn nhất mà bất kỳ nhà QC đối chứng nào còn có quảng cáo),
bằng cách quét theo tháng cho nhà QC đối chứng đã có dương tính (amazon, id 20793816, DE) và vài nhà QC lớn khác, nhiều nước.
Nếu kho không có dữ liệu 2026 thì kết quả 0 cho Colora ở 13-31/10/2026 KHÔNG diễn giải được (T4 về nguyên nhân).
Đầu ra: ../_raw/x/v_x_repo_cutoff.json."""
import json
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "x"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
JS_POST = """
async ([path, bodyText]) => {
  const r = await fetch(path, {method: 'POST', headers: {'content-type': 'application/json'}, body: bodyText, credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""
MONTHS = [("2025-06-01", "2025-06-30"), ("2025-07-01", "2025-07-31"), ("2025-08-01", "2025-08-31"), ("2025-09-01", "2025-09-30"), ("2025-10-01", "2025-10-31"),
          ("2025-11-01", "2025-11-30"), ("2025-12-01", "2025-12-31"), ("2026-01-01", "2026-01-31"), ("2026-02-01", "2026-02-28"), ("2026-03-01", "2026-03-31"),
          ("2026-04-01", "2026-04-30"), ("2026-05-01", "2026-05-31"), ("2026-06-01", "2026-06-30"), ("2026-07-01", "2026-07-31"), ("2026-08-01", "2026-08-31"),
          ("2026-09-01", "2026-09-30"), ("2026-10-01", "2026-10-31"), ("2026-11-01", "2026-11-04")]
ADVS = [("amazon", ["DE"]), ("amazon", ["FR", "IT", "ES", "NL", "SE", "PL"]), ("SHEIN", ["FR", "DE", "ES", "IT"]), ("Spotify", ["DE", "FR", "SE", "NL"]), ("Booking", ["DE", "FR", "ES", "IT", "NL"])]


def main():
    out = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        for h, cc in ADVS:
            r = pg.evaluate("""async (n) => { const r = await fetch('/ads-repository/api/user-search', {method:'POST', headers:{'content-type':'application/json'},
                              body: JSON.stringify({screenName:n}), credentials:'include'}); return await r.text(); }""", h)
            m = re.search(r'"id_str":"(\d+)"', r)
            if not m:
                print(f"[{h}] không có id")
                continue
            u = m.group(1)
            for s, e in MONTHS:
                body = f'{{"userId":{u},"countries":{json.dumps(cc)},"startDate":"{s}","endDate":"{e}"}}'
                rr = None
                for attempt in range(3):
                    rr = pg.evaluate(JS_POST, ["/ads-repository/api/ads-search", body])
                    if rr["status"] == 200:
                        break
                    time.sleep(5 * (attempt + 1))
                try:
                    j = json.loads(rr["text"])
                except Exception:  # noqa: BLE001
                    j = {"raw": rr["text"][:150]}
                ads = (j.get("ads") or []) if isinstance(j, dict) else []
                out[f"{h}|{'+'.join(cc)}|{s}"] = {"http": rr["status"], "n": len(ads), "sample_keys": sorted(ads[0].keys())[:14] if ads else None,
                                                  "sample": [{k: a.get(k) for k in list(a.keys())[:8]} for a in ads[:2]]}
                print(f"[{h} {'+'.join(cc)} {s}..{e}] HTTP {rr['status']} n={len(ads)}", flush=True)
                time.sleep(0.8)
        br.close()
    (RAW / "v_x_repo_cutoff.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
