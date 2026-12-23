#!/usr/bin/env python3
"""Google Ads Transparency Center: kéo toàn bộ creative của một nhà quảng cáo (theo mã AR...) hoặc của một miền,
phân trang bằng token, bằng RPC công khai `SearchService/SearchCreatives` (không đăng nhập), gọi từ trong trang.

Định dạng đã học bằng cách bắt RPC của chính giao diện (13/11... xem notes.md):
  yêu cầu : {"2": cỡ_trang, "3": {"8":[mã_vùng_số], "12":{"1":"<miền hoặc rỗng>","2":true}, "13":{"1":["AR..."]}},
             "4": "<token trang kế>", "7":{"1":1,"2":0,"3":2704}}
  phản hồi: "1": [creative], "2": token trang kế, "4": tổng ước lượng
  creative: "1" mã nhà QC, "2" mã creative, "3" nội dung (xem trước), "4" định dạng (1 chữ, 2 ảnh, 3 video),
            "6".1 lần hiển thị đầu (epoch giây), "7".1 lần hiển thị cuối, "12" tên nhà QC, "13" số vùng/ước lượng

Chạy:
  python gat_creatives.py --adv AR... --label x [--region US]
  python gat_creatives.py --domain getcolora.com --label x
"""
import argparse
import datetime as dt
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
REGION_NUM = {"US": 2840, "GB": 2826, "DE": 2276, "FR": 2250, "IT": 2380, "ES": 2724, "NL": 2528, "IE": 2372,
              "CA": 2124, "AU": 2036, "VN": 2704}

JS = """
async (req) => {
  const body = new URLSearchParams();
  body.set('f.req', JSON.stringify(req));
  const r = await fetch('/anji/_/rpc/SearchService/SearchCreatives?authuser=', {
    method: 'POST', headers: {'content-type': 'application/x-www-form-urlencoded;charset=UTF-8'},
    body: body.toString(), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def ts(sec):
    return dt.datetime.fromtimestamp(int(sec), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fetch(pg, adv=None, domain="", region=None, page_size=40, max_pages=60):
    flt = {"12": {"1": domain or "", "2": True}}
    if region:
        flt["8"] = [REGION_NUM[region]]
    if adv:
        flt["13"] = {"1": [adv]}
    recs, token, total, pages, errs = [], None, None, 0, []
    while pages < max_pages:
        req = {"2": page_size, "3": flt, "7": {"1": 1, "2": 0, "3": 2704}}
        if token:
            req["4"] = token
        try:
            res = pg.evaluate(JS, req)
        except Exception as e:  # noqa: BLE001
            errs.append(f"evaluate: {e}")
            break
        if res["status"] != 200:
            errs.append(f"HTTP {res['status']}: {res['text'][:200]}")
            break
        try:
            j = json.loads(res["text"])
        except Exception as e:  # noqa: BLE001
            errs.append(f"json: {e}: {res['text'][:200]}")
            break
        pages += 1
        recs.extend(j.get("1", []))
        total = j.get("4", total)
        token = j.get("2")
        if not token or not j.get("1"):
            break
    return recs, total, pages, errs


def summarize(recs):
    if not recs:
        return "0 creative"
    fmts = {}
    for r in recs:
        fmts[r.get("4")] = fmts.get(r.get("4"), 0) + 1
    firsts = [int(r["6"]["1"]) for r in recs if r.get("6")]
    lasts = [int(r["7"]["1"]) for r in recs if r.get("7")]
    return (f"{len(recs)} creative; định dạng {fmts}; đầu sớm nhất {ts(min(firsts))}; đầu muộn nhất {ts(max(firsts))}; "
            f"cuối muộn nhất {ts(max(lasts))}; cuối sớm nhất {ts(min(lasts))}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--adv")
    ap.add_argument("--domain", default="")
    ap.add_argument("--region")
    ap.add_argument("--label", required=True)
    ap.add_argument("--max-pages", type=int, default=60)
    a = ap.parse_args()
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        try:
            pg.goto("https://adstransparency.google.com/?region=anywhere&hl=en", wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(3500)
        recs, total, pages, errs = fetch(pg, a.adv, a.domain, a.region, 40, a.max_pages)
        out = {"label": a.label, "adv": a.adv, "domain": a.domain, "region": a.region,
               "read_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
               "total_reported": total, "pages": pages, "errors": errs, "creatives": recs}
        (RAW / f"gat_creatives_{re.sub(r'[^\w-]+', '_', a.label)}.json").write_text(
            json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"[{a.label}] tổng báo cáo={total}; trang={pages}; lỗi={errs}")
        print("  ", summarize(recs))
        br.close()


if __name__ == "__main__":
    main()
