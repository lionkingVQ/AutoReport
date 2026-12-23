#!/usr/bin/env python3
"""VERIFY ads_other — Google Ads Transparency Center: chạy lại cách của agent thu thập (SearchSuggestions theo tên) VÀ thêm đường khác:
  (a) SearchSuggestions cho biến thể tên mới chưa thử (Colora LLC/Inc/Labs/Studio..., Ume Labs LLC, ...) + đối chứng dương;
  (b) SearchCreatives theo MIỀN cho ~20 miền ứng viên (getcolora.com/.app, colora.app, trycolora..., didiplums.com, ohuhu.com làm đối chứng thương hiệu đối tác);
  (c) SearchCreatives theo MIỀN + lọc vùng US (đối chứng duolingo.com);
Không đăng nhập, không khoá. Đầu ra: ../_raw/gat/*.json + in tóm tắt."""
import datetime as dt
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "gat"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")

SUGGEST_Q = [
    "Calm.com, Inc.",  # đối chứng dương
    "Colora", "colora", "Colora LLC", "Colora Inc", "Colora Inc.", "Colora Labs", "Colora Studio", "Colora Studios", "Colora Games",
    "Colora Apps", "Colora App Inc", "Colora Community", "Colora Coloring Book", "Colora Adult Coloring", "Colora Technologies",
    "Colora Ltd", "Colora GmbH", "Colora S.r.l.", "Colora Srl", "Colora Oy", "Colora AB",
    "Ume Labs", "Ume Labs LLC", "Ume Labs, Inc.", "Ume Labs Inc.", "Ume Labs Ltd", "UmeLabs LLC", "Ume Labs S.R.L.",
    "AF10", "AF10 S.r.l.", "AF10 SRL", "AF10 S.R.L.", "AF10 Srl", "AF10 Labs", "AF10 Apps",
    "Didi Plums", "Didi Plums Art", "Didi Plums Studio", "Didi Plums LLC", "DidiPlums",
    "Coloring Community", "Cozy Pages",
]
DOMAINS = [
    "getcolora.com", "www.getcolora.com", "getcolora.app", "colora.app", "coloraapp.com", "colora-app.com", "trycolora.com",
    "usecolora.com", "joincolora.com", "colora.co", "colora.io", "colora.ai", "colora.art", "colora.community", "coloracommunity.com",
    "colora.social", "coloraapp.co", "colora.studio", "didiplums.com", "ohuhu.com", "apps.apple.com", "linktr.ee",
]
MATCH = re.compile(r"colora(?!d)|ume\s?labs|af\s?10|didi\s?plum|getcolora", re.I)
REGION_US = 2840

JS_SUG = """
async ([q, n1, n2]) => {
  const body = new URLSearchParams();
  body.set('f.req', JSON.stringify({"1": q, "2": n1, "3": n2, "5": {"1": 1}}));
  const r = await fetch('/anji/_/rpc/SearchService/SearchSuggestions?authuser=', {
    method: 'POST', headers: {'content-type': 'application/x-www-form-urlencoded;charset=UTF-8'},
    body: body.toString(), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""
JS_CRE = """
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


def main():
    out = {"read_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "suggest": {}, "domains": {}}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://adstransparency.google.com/?region=anywhere&hl=en", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(4000)

        # (a) gợi ý theo tên
        for q in SUGGEST_Q:
            try:
                res = pg.evaluate(JS_SUG, [q, 100, 40])
            except Exception as e:  # noqa: BLE001
                res = {"status": -1, "text": f"<<{e}>>"}
            hits, n_adv, n_dom = [], 0, 0
            try:
                j = json.loads(res["text"])
                for it in j.get("1", []):
                    if "1" in it:
                        a = it["1"]
                        n_adv += 1
                        hits.append(("ADV", a.get("1"), a.get("2"), a.get("3"), (a.get("4") or {}).get("2")))
                    elif "2" in it:
                        n_dom += 1
                        hits.append(("DOM", it["2"].get("1")))
            except Exception as e:  # noqa: BLE001
                hits.append(("ERR", str(e)[:100]))
            match = [h for h in hits if MATCH.search(" ".join(str(x) for x in h))]
            out["suggest"][q] = {"status": res["status"], "n_adv": n_adv, "n_dom": n_dom, "match": match,
                                 "all_adv_names": [h[1] for h in hits if h[0] == "ADV"][:120]}
            print(f"[{res['status']}] {q!r}: {n_adv} nhà QC, {n_dom} miền; khớp-regex={match}", flush=True)
            pg.wait_for_timeout(500)

        # (b) SearchCreatives theo miền (toàn cầu)
        for d in DOMAINS:
            req = {"2": 40, "3": {"12": {"1": d, "2": True}}, "7": {"1": 1, "2": 0, "3": 2704}}
            try:
                res = pg.evaluate(JS_CRE, req)
                j = json.loads(res["text"]) if res["status"] == 200 else {}
            except Exception as e:  # noqa: BLE001
                res, j = {"status": -1, "text": str(e)[:200]}, {}
            recs = j.get("1", [])
            lasts = [int(r["7"]["1"]) for r in recs if r.get("7")]
            names = sorted({r.get("12") for r in recs if r.get("12")})[:8]
            out["domains"][d] = {"status": res["status"], "n_first_page": len(recs), "total_reported": j.get("4"),
                                 "last_max": ts(max(lasts)) if lasts else None, "advertiser_names": names}
            print(f"[domain {d}] HTTP {res['status']} n={len(recs)} total={j.get('4')} last_max={ts(max(lasts)) if lasts else '-'} adv={names}", flush=True)
            pg.wait_for_timeout(500)

        # (c) miền + lọc vùng US: đối chứng duolingo.com, ứng viên getcolora.com
        out["domains_US"] = {}
        for d in ["duolingo.com", "getcolora.com", "colora.app"]:
            req = {"2": 40, "3": {"8": [REGION_US], "12": {"1": d, "2": True}}, "7": {"1": 1, "2": 0, "3": 2704}}
            res = pg.evaluate(JS_CRE, req)
            j = json.loads(res["text"]) if res["status"] == 200 else {}
            recs = j.get("1", [])
            lasts = [int(r["7"]["1"]) for r in recs if r.get("7")]
            out["domains_US"][d] = {"status": res["status"], "n_first_page": len(recs), "total_reported": j.get("4"), "last_max": ts(max(lasts)) if lasts else None}
            print(f"[domain+US {d}] HTTP {res['status']} n={len(recs)} total={j.get('4')} last_max={ts(max(lasts)) if lasts else '-'}", flush=True)
        br.close()
    (RAW / "v_gat_results.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
