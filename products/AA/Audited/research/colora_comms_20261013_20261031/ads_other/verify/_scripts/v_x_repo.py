#!/usr/bin/env python3
"""VERIFY ads_other — X Ads Repository: (1) tìm liên kết 'Commercial Communications CSV' thật trên trang và thử tải/HEAD;
(2) ads-search với userId chính xác cho đối chứng lớn ở CỬA SỔ RỘNG (cả năm 2026) và nhiều nước (khác bản thu thập: chỉ thử cửa sổ 27/10-03/11);
(3) lặp ads-search cho Colora/@getcolora... để so. Không đăng nhập. Đầu ra: ../_raw/x/*.json + in tóm tắt."""
import json
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "x"
RAW.mkdir(parents=True, exist_ok=True)
MEDIA = HERE.parents[5] / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
EU = ["AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU", "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE"]
JS_POST = """
async ([path, bodyText]) => {
  const r = await fetch(path, {method: 'POST', headers: {'content-type': 'application/json'}, body: bodyText, credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def main():
    out = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA, accept_downloads=True)
        pg = ctx.new_page()
        reqs = []
        pg.on("request", lambda r: reqs.append((r.method, r.url[:160])) if "ads.x.com" in r.url or "twimg" in r.url else None)
        pg.goto("https://ads.x.com/ads-repository", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(6000)
        links = pg.eval_on_selector_all("a", "els => els.map(e => ({t: e.innerText.trim().slice(0,80), h: e.href}))")
        out["links"] = links
        for l in links:
            print("LINK:", l["t"], "|", l["h"])
        # (1) CSV: HEAD + thử tải
        csv_links = [l for l in links if re.search(r"csv|download|commercial", (l["t"] + l["h"]).lower())]
        out["csv_attempts"] = []
        for l in csv_links:
            try:
                r = ctx.request.fetch(l["h"], method="HEAD", timeout=30000)
                rec = {"url": l["h"], "status": r.status, "headers": {k: v for k, v in r.headers.items() if k.lower() in ("content-type", "content-length", "content-disposition", "location")}}
            except Exception as e:  # noqa: BLE001
                rec = {"url": l["h"], "error": str(e)[:200]}
            out["csv_attempts"].append(rec)
            print("CSV HEAD:", rec)
        # bấm thử liên kết CSV, bắt tải xuống
        try:
            with pg.expect_download(timeout=30000) as dl:
                pg.get_by_text(re.compile(r"Commercial Communications CSV", re.I)).first.click()
            d = dl.value
            tmp = MEDIA / "x_csv_probe"
            tmp.mkdir(exist_ok=True)
            path = tmp / (d.suggested_filename or "x_commercial.csv")
            d.save_as(str(path))
            out["csv_download"] = {"file": str(path), "size": path.stat().st_size, "name": d.suggested_filename}
            print("CSV tải được:", out["csv_download"])
        except Exception as e:  # noqa: BLE001
            out["csv_download"] = {"error": str(e)[:300]}
            print("CSV tải lỗi:", str(e)[:300])
        pg.wait_for_timeout(1500)
        print("requests sau khi bấm CSV:", [x for x in reqs if re.search(r"csv|download|commercial", x[1].lower())][:8])

        # (2) đối chứng cửa sổ rộng
        def uid(h):
            r = pg.evaluate("""async (n) => { const r = await fetch('/ads-repository/api/user-search', {method:'POST', headers:{'content-type':'application/json'},
                              body: JSON.stringify({screenName:n}), credentials:'include'}); return await r.text(); }""", h)
            m = re.search(r'"id_str":"(\d+)"', r)
            return m.group(1) if m else None

        out["ads_search"] = {}
        tests = [("duolingo", "FR"), ("Spotify", "FR"), ("Netflix", "DE"), ("amazon", "DE"), ("McDonalds", "FR"), ("temu", "FR"), ("SHEIN", "FR"), ("getcolora", "ALL"), ("Coloraapp", "ALL"), ("colora_app", "ALL"), ("colora_official", "ALL"), ("UmeLabs", "ALL")]
        for h, cc in tests:
            u = uid(h)
            if not u:
                print(f"[{h}] không có id")
                continue
            countries = EU if cc == "ALL" else [cc]
            for wname, s, e in (("year_2026", "2026-01-01", "2026-11-04"), ("last_year_all", "2025-11-04", "2026-11-04"), ("oct", "2026-10-01", "2026-10-31")):
                body = f'{{"userId":{u},"countries":{json.dumps(countries)},"startDate":"{s}","endDate":"{e}"}}'
                r = None
                for attempt in range(3):
                    r = pg.evaluate(JS_POST, ["/ads-repository/api/ads-search", body])
                    if r["status"] == 200:
                        break
                    time.sleep(5 * (attempt + 1))
                try:
                    j = json.loads(r["text"])
                except Exception:  # noqa: BLE001
                    j = {"raw": r["text"][:150]}
                n = len(j.get("ads") or []) if isinstance(j, dict) else None
                out["ads_search"][f"{h}|{cc}|{wname}"] = {"uid": u, "http": r["status"], "n_ads": n, "keys": sorted((j.get("ads") or [{}])[0].keys())[:12] if n else None}
                print(f"[{h} id={u} {cc} {wname}] HTTP {r['status']} ads={n}", flush=True)
                time.sleep(1.0)
        br.close()
    (RAW / "v_x_repo_results.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
