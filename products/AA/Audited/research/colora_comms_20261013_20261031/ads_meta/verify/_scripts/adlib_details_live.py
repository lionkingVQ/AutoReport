#!/usr/bin/env python3
"""Kiểm chứng độc lập (ads_meta): gọi lại truy vấn chi tiết minh bạch (AdLibraryV3AdDetailsQuery) của chính trang Ad Library
cho (1) 51 Library ID đang có, (2) 4 ID 'vắng' (1077907595137622, 2853345585065605, 970171499463005, 2179927342568126),
rồi so với số của agent thu thập. KHÔNG đăng nhập; mẫu yêu cầu chỉ giữ trong bộ nhớ.

  python adlib_details_live.py            # 51 ID + 4 ID vắng
  python adlib_details_live.py --only-vanished
Ghi: media/ads_meta/verify/live/details/detail_<id>.json (ngoài git) và verify/details_live.csv (trong git).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import time
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_root() -> Path:
    p = HERE
    for _ in range(14):
        if (p / "tools" / "bin").is_dir() and (p / "config").is_dir():
            return p
        p = p.parent
    raise SystemExit("không tìm thấy gốc repo")


ROOT = find_root()
CH = ROOT / "products" / "AA" / "Audited" / "research" / "colora_comms_20261013_20261031" / "ads_meta"
LIVE = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_meta" / "verify" / "live"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
PAGE = "1292076903990306"
VIEW = f"https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL&media_type=all&view_all_page_id={PAGE}&search_type=page"
VANISHED = ["1077907595137622", "2853345585065605", "970171499463005", "2179927342568126"]
FETCH_JS = """async ({url, headers, body}) => { const r = await fetch(url, {method:'POST', headers, body, credentials:'include'}); return {status:r.status, text: await r.text()}; }"""


def parse(text: str):
    try:
        t = json.loads(text)
    except Exception:
        return None
    ad = (((t.get("data") or {}).get("ad_library_main") or {}).get("ad_details"))
    if not ad:
        return {"ad_details": None, "raw_head": text[:200]}
    tr = ad.get("transparency_by_location") or {}
    eu, uk = tr.get("eu_transparency"), tr.get("uk_transparency")
    pb = (ad.get("aaa_info") or {}).get("payer_beneficiary_data")
    pinfo = ((ad.get("ad_library_page_info") or {}).get("page_info")) or {}
    out = {"ad_details": True, "payer_beneficiary": pb, "page_ig_followers": pinfo.get("ig_followers"), "page_likes": pinfo.get("likes"),
           "page_category": pinfo.get("page_category"), "page_verification": pinfo.get("page_verification")}
    for nm, x, key in (("eu", eu, "eu_total_reach"), ("uk", uk, "total_reach")):
        if x:
            out[nm] = {"locs": [l.get("name") for l in x.get("location_audience", [])], "gender": x.get("gender_audience"),
                       "age": x.get("age_audience"), "reach": x.get(key)}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only-vanished", action="store_true")
    ap.add_argument("--gap", type=float, default=1.4)
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    ids = []
    if not a.only_vanished:
        ads = json.load(open(LIVE / "v_all_page" / "ads.json", encoding="utf-8"))
        ids = [x["ad_archive_id"] for x in sorted(ads, key=lambda r: r["start_ts"] or 0)]
    ids += VANISHED
    out = LIVE / "details"
    out.mkdir(parents=True, exist_ok=True)
    tmpl = {}
    rows = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1600}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()

        def on_req(req):
            try:
                if "/api/graphql" in req.url and req.method == "POST":
                    post = urllib.parse.parse_qs(req.post_data or "")
                    nm = (post.get("fb_api_req_friendly_name") or [""])[0]
                    if nm == "AdLibraryV3AdDetailsQuery" and nm not in tmpl:
                        hdr = {k: v for k, v in req.headers.items() if k.lower().startswith("x-fb-") or k.lower() in ("x-asbd-id", "content-type")}
                        tmpl[nm] = {"url": req.url, "headers": hdr, "post": req.post_data, "vars": json.loads((post.get("variables") or ["{}"])[0])}
            except Exception:
                pass

        pg.on("request", on_req)
        pg.goto(VIEW, wait_until="domcontentloaded", timeout=70000)
        try:
            pg.wait_for_function("() => document.body && /Library ID:/.test(document.body.innerText)", timeout=90000)
        except Exception:
            pass
        pg.wait_for_timeout(4500)
        for label in ("Decline optional cookies", "Allow all cookies"):
            try:
                b = pg.get_by_role("button", name=label)
                if b.count():
                    b.first.click(timeout=2500)
                    pg.wait_for_timeout(1000)
                    break
            except Exception:
                pass
        for attempt in range(3):
            if tmpl:
                break
            try:
                btn = pg.locator('div[role="button"]:has-text("See ad details")')
                if btn.count():
                    btn.first.scroll_into_view_if_needed(timeout=8000)
                    btn.first.click(timeout=8000)
                    pg.wait_for_timeout(3500)
                    pg.screenshot(path=str(out / "ui_ad_details_dialog.png"))
                    pg.keyboard.press("Escape")
                    pg.wait_for_timeout(800)
            except Exception as e:  # noqa: BLE001
                print("click lỗi", type(e).__name__, str(e)[:120], flush=True)
        if not tmpl:
            print("KHÔNG bắt được mẫu yêu cầu")
            ctx.close(); br.close()
            raise SystemExit(2)

        def call(new_vars):
            t = tmpl["AdLibraryV3AdDetailsQuery"]
            post = urllib.parse.parse_qs(t["post"], keep_blank_values=True)
            flat = {k: v[0] for k, v in post.items()}
            v = dict(t["vars"])
            v.update(new_vars)
            flat["variables"] = json.dumps(v, separators=(",", ":"))
            return pg.evaluate(FETCH_JS, {"url": t["url"], "headers": t["headers"], "body": urllib.parse.urlencode(flat)})

        for i, aid in enumerate(ids):
            try:
                res = call({"adArchiveID": aid, "pageID": PAGE, "country": "ALL"})
                (out / f"detail_{aid}.json").write_text(json.dumps({"ad_archive_id": aid, "status": res["status"], "text": res["text"]}, ensure_ascii=False), encoding="utf-8")
                p = parse(res["text"]) or {}
                row = {"ad_id": aid, "status": res["status"], "has_details": bool(p.get("ad_details")), "payer": "", "eu_reach": "", "uk_reach": "",
                       "eu_aud": "", "uk_aud": "", "ig_followers": p.get("page_ig_followers"), "fb_likes": p.get("page_likes"), "raw_head": p.get("raw_head", "")}
                if p.get("payer_beneficiary"):
                    row["payer"] = "; ".join(f"{x.get('payer')} / {x.get('beneficiary')}" for x in p["payer_beneficiary"])
                for nm in ("eu", "uk"):
                    if p.get(nm):
                        row[f"{nm}_reach"] = p[nm]["reach"]
                        ag = p[nm].get("age") or {}
                        row[f"{nm}_aud"] = f"{p[nm]['gender']} {ag.get('min')}-{ag.get('max')} @ {'+'.join(p[nm]['locs'])}"
                rows.append(row)
                print(i, aid, res["status"], row["has_details"], row["eu_reach"] or row["uk_reach"], flush=True)
            except Exception as e:  # noqa: BLE001
                rows.append({"ad_id": aid, "status": f"lỗi {type(e).__name__}", "has_details": False})
                print(i, aid, "lỗi", type(e).__name__, str(e)[:120], flush=True)
            time.sleep(a.gap)
        ctx.close()
        br.close()
    fn = CH / "verify" / ("details_live_vanished.csv" if a.only_vanished else "details_live.csv")
    keys = ["ad_id", "status", "has_details", "payer", "eu_reach", "uk_reach", "eu_aud", "uk_aud", "ig_followers", "fb_likes", "raw_head"]
    with open(fn, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print("đã ghi", fn.name, len(rows), dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))


if __name__ == "__main__":
    main()
