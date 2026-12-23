#!/usr/bin/env python3
"""VERIFY ads_other (lượt 2, đọc ngày 2026-11-04) — Google Ads Transparency Center: đọc lại (SearchSuggestions theo tên + SearchCreatives theo miền,
toàn cầu và lọc US) cho Colora/Ume Labs/AF10/Didi Plums/getcolora + đối chứng Calm.com, Inc. và calm.com / duolingo.com.
Không đăng nhập. Đầu ra: ../_raw/v2/gat_recheck_20261104.json"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "v2"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
SUGGEST_Q = ["Calm.com, Inc.", "Colora", "Colora App", "Colora: Adult Coloring Book", "Colora Coloring Community", "getcolora", "getcolora.com", "Ume Labs", "AF10", "AF10 S.r.l.",
             "AF10 S.R.L.", "Didi Plums", "DidiPlums", "Ohuhu", "The Bright Agency"]
DOMAINS = ["getcolora.com", "www.getcolora.com", "colora.app", "didiplums.com", "beehiiv.com", "calm.com"]
MATCH = re.compile(r"colora(?!d)|ume\s?labs|af\s?10|didi\s?plum|getcolora", re.I)
JS_SUG = """
async ([q, n1, n2]) => {
  const body = new URLSearchParams();
  body.set('f.req', JSON.stringify({"1": q, "2": n1, "3": n2, "5": {"1": 1}}));
  const r = await fetch('/anji/_/rpc/SearchService/SearchSuggestions?authuser=', {method: 'POST', headers: {'content-type': 'application/x-www-form-urlencoded;charset=UTF-8'}, body: body.toString(), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""
JS_CRE = """
async (req) => {
  const body = new URLSearchParams();
  body.set('f.req', JSON.stringify(req));
  const r = await fetch('/anji/_/rpc/SearchService/SearchCreatives?authuser=', {method: 'POST', headers: {'content-type': 'application/x-www-form-urlencoded;charset=UTF-8'}, body: body.toString(), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def ts(sec):
    return dt.datetime.fromtimestamp(int(sec), dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def main():
    out = {"read_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "suggest": {}, "domains": {}, "domains_US": {}}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://adstransparency.google.com/?region=anywhere&hl=en", wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(4000)
        for q in SUGGEST_Q:
            try:
                res = pg.evaluate(JS_SUG, [q, 100, 40])
                j = json.loads(res["text"])
            except Exception as e:  # noqa: BLE001
                res, j = {"status": -1, "text": str(e)[:100]}, {}
            advs, doms = [], []
            for it in j.get("1", []):
                if "1" in it:
                    a = it["1"]
                    advs.append((a.get("1"), a.get("2"), a.get("3"), (a.get("4") or {}).get("2")))
                elif "2" in it:
                    doms.append(it["2"].get("1"))
            m_adv = [a for a in advs if MATCH.search(str(a[0]))]
            m_dom = [d for d in doms if MATCH.search(str(d))]
            out["suggest"][q] = {"status": res["status"], "n_adv": len(advs), "n_dom": len(doms), "match_adv": m_adv, "match_dom": m_dom}
            print(f"[{res['status']}] {q!r}: {len(advs)} nhà QC, {len(doms)} miền; khớp nhà QC={[(a[0], a[2]) for a in m_adv]} khớp miền={m_dom}", flush=True)
            pg.wait_for_timeout(600)
        for d in DOMAINS:
            for label, region in (("global", None), ("US", 2840)):
                f3 = {"12": {"1": d, "2": True}}
                if region:
                    f3["8"] = [region]
                req = {"2": 40, "3": f3, "7": {"1": 1, "2": 0, "3": 2704}}
                try:
                    res = pg.evaluate(JS_CRE, req)
                    j = json.loads(res["text"]) if res["status"] == 200 else {}
                except Exception as e:  # noqa: BLE001
                    res, j = {"status": -1, "text": str(e)[:200]}, {}
                recs = j.get("1", [])
                lasts = [int(r["7"]["1"]) for r in recs if r.get("7")]
                names = sorted({r.get("12") for r in recs if r.get("12")})[:6]
                rec = {"status": res["status"], "n_first_page": len(recs), "total_reported": j.get("4"), "last_max": ts(max(lasts)) if lasts else None, "advertiser_names": names}
                out["domains" if label == "global" else "domains_US"][d] = rec
                print(f"[domain {d} {label}] HTTP {res['status']} n={len(recs)} total={j.get('4')} last_max={rec['last_max']} adv={names}", flush=True)
                pg.wait_for_timeout(600)
        br.close()
    (RAW / "gat_recheck_20261104.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
