#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, đọc ngày 2026-11-04) — X Ads Repository (EU):
 (1) user-search lại các handle liên quan Colora/Ume Labs: còn trả tài khoản như bản thu thập 03/11? (id, tên hiển thị)
 (2) ads-search 27 nước EU cho từng handle, cửa sổ 13-31/10/2026 (đọc lại)
 (3) kiểm điểm cắt dữ liệu: nhà QC đối chứng 'amazon' ở DE theo các tháng 2025-10, 2025-11, 2025-12, 2026-10 (bản kiểm 03/11: có dữ liệu tới 2025-11, 0 từ 2025-12).
Đầu ra: ../_raw/v2/x_recheck_20261104.json (không lưu ảnh/nội dung người dùng)."""
import json
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "v2"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
EU = "AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE".split()
HANDLES = ["getcolora", "Coloraapp", "colora_official", "colora_app", "UmeLabs", "didiplums", "colora", "amazon"]
JS_POST = """
async ([path, bodyText]) => {
  const r = await fetch(path, {method: 'POST', headers: {'content-type': 'application/json'}, body: bodyText, credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def main():
    out = {"user": {}, "ads_window": {}, "cutoff": {}}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        uids = {}
        for h in HANDLES:
            r = pg.evaluate(JS_POST, ["/ads-repository/api/user-search", json.dumps({"screenName": h})])
            try:
                j = json.loads(r["text"])
            except Exception:  # noqa: BLE001
                j = {"raw": r["text"][:150]}
            uid = j.get("id_str") if isinstance(j, dict) else None
            nm = j.get("name") if isinstance(j, dict) else None
            out["user"][h] = {"http": r["status"], "id_str": uid, "name": (nm if h not in ("colora",) else "(ẩn: tài khoản cá nhân)")}
            if uid:
                uids[h] = uid
            print(f"[user {h}] HTTP {r['status']} id={uid} name={out['user'][h]['name']!r}", flush=True)
            time.sleep(1.0)
        for h in ("getcolora", "Coloraapp", "colora_official", "colora_app", "UmeLabs"):
            if h not in uids:
                continue
            body = json.dumps({"userId": int(uids[h]), "countries": EU, "startDate": "2026-10-13", "endDate": "2026-10-31"})
            rr = None
            for a in range(3):
                rr = pg.evaluate(JS_POST, ["/ads-repository/api/ads-search", body])
                if rr["status"] == 200:
                    break
                time.sleep(6 * (a + 1))
            try:
                j = json.loads(rr["text"])
            except Exception:  # noqa: BLE001
                j = {"raw": rr["text"][:150]}
            n = len((j.get("ads") or [])) if isinstance(j, dict) else None
            out["ads_window"][h] = {"http": rr["status"], "n": n}
            print(f"[ads-search {h} EU27 13-31/10] HTTP {rr['status']} n={n}", flush=True)
            time.sleep(1.0)
        if "amazon" in uids:
            for s, e in (("2025-10-01", "2025-10-31"), ("2025-11-01", "2025-11-30"), ("2025-12-01", "2025-12-31"), ("2026-10-13", "2026-10-31")):
                body = json.dumps({"userId": int(uids["amazon"]), "countries": ["DE"], "startDate": s, "endDate": e})
                rr = None
                for a in range(3):
                    rr = pg.evaluate(JS_POST, ["/ads-repository/api/ads-search", body])
                    if rr["status"] == 200:
                        break
                    time.sleep(6 * (a + 1))
                try:
                    j = json.loads(rr["text"])
                except Exception:  # noqa: BLE001
                    j = {"raw": rr["text"][:150]}
                n = len((j.get("ads") or [])) if isinstance(j, dict) else None
                out["cutoff"][f"amazon|DE|{s}..{e}"] = {"http": rr["status"], "n": n}
                print(f"[control amazon DE {s}..{e}] HTTP {rr['status']} n={n}", flush=True)
                time.sleep(1.0)
        br.close()
    (RAW / "x_recheck_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
