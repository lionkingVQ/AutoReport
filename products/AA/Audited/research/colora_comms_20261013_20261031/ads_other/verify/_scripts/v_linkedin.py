#!/usr/bin/env python3
"""VERIFY ads_other — LinkedIn Ad Library (công khai): bản thu thập chỉ đọc TRANG ĐẦU của accountOwner=Colora (1.521 quảng cáo 'Colorado…'), nên có thể bỏ sót.
Cách làm khác: thêm bộ lọc ngày tuỳ chọn 13–31/10/2026 (và quốc gia US) để thu hẹp, rồi cuộn/đọc HẾT các quảng cáo, liệt kê nhà QC duy nhất và lọc dấu hiệu Colora.
Đầu ra: ../_raw/linkedin_v/*.txt|json + ảnh ở media/ads_other/verify/ + in tóm tắt."""
import json
import re
import sys
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "linkedin_v"
RAW.mkdir(parents=True, exist_ok=True)
MEDIA = HERE.parents[5] / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
HIT = re.compile(r"colora(?!d)|ume labs|af10|didi|getcolora", re.I)
BASE = "https://www.linkedin.com/ad-library/search"
JOBS = [
    {"accountOwner": "Colora", "dateOption": "custom-date-range", "startdate": "2026-10-13", "enddate": "2026-10-31"},
    {"accountOwner": "Colora", "countries": "US", "dateOption": "custom-date-range", "startdate": "2026-10-13", "enddate": "2026-10-31"},
    {"keyword": "Colora app", "dateOption": "custom-date-range", "startdate": "2026-10-13", "enddate": "2026-10-31"},
    {"keyword": "coloring app", "dateOption": "custom-date-range", "startdate": "2026-10-13", "enddate": "2026-10-31"},
    {"keyword": "adult coloring", "dateOption": "custom-date-range", "startdate": "2026-10-13", "enddate": "2026-10-31"},
    {"accountOwner": "Colora Inc"}, {"accountOwner": "Colora LLC"}, {"accountOwner": "Colora Coloring Community"}, {"accountOwner": "Didi Plums"},
    {"accountOwner": "Duolingo", "dateOption": "custom-date-range", "startdate": "2026-10-13", "enddate": "2026-10-31"},
]


def main():
    res = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1600}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        for job in JOBS:
            url = BASE + "?" + urllib.parse.urlencode(job)
            err = None
            try:
                pg.goto(url, wait_until="domcontentloaded", timeout=60000)
            except Exception as e:  # noqa: BLE001
                err = str(e)[:200]
            pg.wait_for_timeout(6000)
            # cuộn nhiều lần / bấm 'Show more results' để tải thêm
            for _ in range(14):
                try:
                    btn = pg.get_by_role("button", name=re.compile(r"show more results", re.I))
                    if btn.count():
                        btn.first.click(timeout=3000)
                        pg.wait_for_timeout(1800)
                    else:
                        pg.mouse.wheel(0, 4000)
                        pg.wait_for_timeout(900)
                except Exception:  # noqa: BLE001
                    break
            try:
                txt = pg.inner_text("body")
            except Exception as e:  # noqa: BLE001
                txt = f"<<{e}>>"
            m = re.search(r"([\d,]+|No) ads? match(?:es)? your search criteria", txt)
            names = re.findall(r"\n([^\n]{2,90})\n\nPromoted\n", txt)
            uniq = list(dict.fromkeys(names))
            hit = [n for n in uniq if HIT.search(n)]
            hit_txt = len(HIT.findall(txt))
            key = re.sub(r"[^A-Za-z0-9]+", "_", "_".join(f"{k}_{v}" for k, v in job.items()))[:80]
            pg.screenshot(path=str(MEDIA / f"linkedin_{key}.png"))
            row = {"job": job, "match_line": m.group(0) if m else None, "n_adv_loaded": len(uniq), "advertisers_loaded": uniq[:60], "name_hits": hit, "text_hits": hit_txt,
                   "login_wall": bool(re.search(r"Sign in to see|Join now", txt[:600])), "error": err}
            res.append(row)
            print(f"[{job}] {row['match_line']} | nhà QC đã tải={len(uniq)} | khớp tên={hit} | khớp chữ={hit_txt} | err={err}", flush=True)
        br.close()
    (RAW / "v_linkedin_results.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
