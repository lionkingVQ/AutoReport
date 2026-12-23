#!/usr/bin/env python3
"""TikTok Commercial Content Library (EU/EEA + GB + CH + TR): chạy các truy vấn tìm theo tên nhà quảng cáo bằng cách
MỞ ĐÚNG URL kết quả của trang (trang tự gọi /api/v1/search kèm tiêu đề x-ccl-str — không dựng tay được), rồi bắt phản hồi.

URL mẫu của giao diện (start_time/end_time tính bằng mili giây ở URL, giây ở API):
  https://library.tiktok.com/ads?region=all&start_time=<ms>&end_time=<ms>&adv_name=<tên>&adv_biz_ids=
      &query_type=1&sort_type=create_time,desc&ad_type=0&ad_status=0&ages=all&ad_reach=all&gender=ALL
  region: 'all' hoặc danh sách cách nhau dấu phẩy (DE,FR) đều chạy; 'ALL' viết hoa bị từ chối ('invalid search').
  ad_status: 0 = tất cả, 1 = đang chạy, 2 = đã dừng.
Lưu mọi phản hồi nguyên văn vào ../_raw/ttccl_runs/.

Chạy:  python ttccl_run.py            (bộ truy vấn mặc định cho Colora + đối chứng)
       python ttccl_run.py --only control
"""
import datetime as dt
import json
import re
import sys
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent / "_raw" / "ttccl_runs"
RUNS.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def ms(y, m, d, hh=0, mm=0, ss=0):
    return int(dt.datetime(y, m, d, hh, mm, ss, tzinfo=dt.timezone.utc).timestamp() * 1000)


def day(msec):
    return dt.datetime.fromtimestamp(int(msec) / 1000, dt.timezone.utc).strftime("%Y-%m-%d")


def build_url(region, name, start_ms, end_ms, ad_status=0, query_type=1, ids=""):
    return (f"https://library.tiktok.com/ads?region={region}&start_time={start_ms}&end_time={end_ms}"
            f"&adv_name={urllib.parse.quote(name)}&adv_biz_ids={ids}&query_type={query_type}"
            f"&sort_type=create_time,desc&ad_type=0&ad_status={ad_status}&ages=all&ad_reach=all&gender=ALL")


def ui_search(pg, region, name, start_ms, end_ms, ad_status=0, query_type=1, ids="", wait_max=30):
    got = []

    def on_resp(r):
        if "/api/v1/search" in r.url:
            try:
                t = r.text()
            except Exception as e:  # noqa: BLE001
                t = f"<<{e}>>"
            got.append({"status": r.status, "url": r.url, "text": t})

    pg.on("response", on_resp)
    try:
        pg.goto(build_url(region, name, start_ms, end_ms, ad_status, query_type, ids),
                wait_until="domcontentloaded", timeout=90000)
    except Exception as e:  # noqa: BLE001
        got.append({"status": -1, "url": "goto", "text": f"<<goto lỗi: {e}>>"})
    waited = 0
    while waited < wait_max * 1000:
        pg.wait_for_timeout(500)
        waited += 500
        if any(g["status"] == 200 for g in got):
            break
        if any(g["status"] in (425,) for g in got):  # 'invalid search' không thử lại
            break
    pg.wait_for_timeout(800)
    pg.remove_listener("response", on_resp)
    ok = [g for g in got if g["status"] == 200]
    return (json.loads(ok[-1]["text"]) if ok else None), got


def run(pg, tag, region, name, start, end, ad_status=0, query_type=1, ids=""):
    j, raw = ui_search(pg, region, name, start, end, ad_status, query_type, ids)
    fn = RUNS / f"{tag}__{re.sub(r'[^A-Za-z0-9]+', '_', region)}__{re.sub(r'[^A-Za-z0-9]+', '_', name)[:40]}__s{ad_status}__{day(start)}_{day(end)}.json"
    fn.write_text(json.dumps({"tag": tag, "region": region, "name": name, "start_ms": start, "end_ms": end,
                              "ad_status": ad_status, "query_type": query_type, "ok": j is not None,
                              "http": [(g["status"], g["url"][-70:]) for g in raw], "response": j},
                             ensure_ascii=False, indent=1), encoding="utf-8")
    if j is None:
        return {"ok": False, "total": None, "n": 0, "http": [g["status"] for g in raw]}
    data = j.get("data") or []
    return {"ok": True, "total": j.get("total"), "n": len(data), "has_more": j.get("has_more"),
            "ads": [(a.get("id"), a.get("name"), day(a.get("first_shown_date", 0)), day(a.get("last_shown_date", 0))) for a in data]}


def main():
    only = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--only" else None
    in_win = (ms(2026, 10, 13), ms(2026, 11, 3, 23, 59, 59))
    wide = (ms(2026, 1, 1), ms(2026, 11, 3, 23, 59, 59))
    jobs = []
    if only in (None, "control"):
        # đối chứng: nhà quảng cáo lớn chắc chắn có quảng cáo ở EU; kiểm cả ý nghĩa của 'Last shown date'
        jobs += [("ctrl", "all", "Duolingo", *in_win, 0),
                 ("ctrl", "all", "Duolingo", ms(2026, 10, 23), ms(2026, 11, 3, 23, 59, 59), 0),
                 ("ctrl", "all", "Duolingo", ms(2026, 9, 1), ms(2026, 10, 12, 23, 59, 59), 0)]
    if only in (None, "colora"):
        names = ["Colora", "Colora: Adult Coloring Book", "Colora Coloring Community", "Colora App", "Ume Labs", "AF10",
                 "AF10 S.r.l.", "getcolora", "getcolora.com", "Didi Plums", "didiplums", "colora_app"]
        for n in names:
            jobs.append(("colora", "all", n, *in_win, 0))
            jobs.append(("colora", "all", n, *wide, 0))
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        for tag, region, name, s, e, st in jobs:
            r = run(pg, tag, region, name, s, e, st)
            print(f"[{tag}] {name!r} {day(s)}..{day(e)} status={st}: {({k: v for k, v in r.items() if k != 'ads'})}")
            for a in (r.get("ads") or [])[:6]:
                print("     ", a)
        br.close()


if __name__ == "__main__":
    main()
