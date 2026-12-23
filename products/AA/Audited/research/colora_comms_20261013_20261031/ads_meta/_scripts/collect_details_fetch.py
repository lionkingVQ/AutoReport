#!/usr/bin/env python3
"""Lấy chi tiết minh bạch (EU/UK, payer/beneficiary, đối tượng) cho từng Library ID bằng chính truy vấn GraphQL
mà nút "See ad details" của trang Ad Library gọi (không đăng nhập, không token riêng).

Quy trình: mở view-all (page id Colora) -> bấm 1 nút "See ad details" và 1 nút "See summary details" để bắt MẪU yêu cầu
-> với từng Library ID gọi lại cùng truy vấn (đổi biến adArchiveID / collationGroupID) từ trong trang, cách nhau 1,3 giây.
Mẫu yêu cầu (có mã phiên ẩn danh của trang) chỉ giữ trong bộ nhớ, KHÔNG ghi ra file.

  python collect_details_fetch.py --view-country ALL --ids-from all_page
  python collect_details_fetch.py --view-country ALL --ids 1386649530117990,2338156443672258
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from collect_adlib import UA, build_url, COUNT_JS, wait_ready  # noqa: E402
import adlib_parse  # noqa: E402

RAW = adlib_parse.RAW

FETCH_JS = r"""
async ({url, headers, body}) => {
  const r = await fetch(url, {method: 'POST', headers, body, credentials: 'include'});
  const t = await r.text();
  return {status: r.status, text: t};
}
"""

BTN_DETAIL = 'div[role="button"]:has-text("See ad details")'
BTN_SUMMARY = 'div[role="button"]:has-text("See summary details")'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--view-country", default="ALL")
    ap.add_argument("--page-id", default="1292076903990306")
    ap.add_argument("--ids", default="")
    ap.add_argument("--ids-from", default="", help="tag của lần mở đã lưu để lấy danh sách Library ID")
    ap.add_argument("--gap", type=float, default=1.3)
    ap.add_argument("--out-tag", default="adetails")
    ap.add_argument("--collations", action="store_true", help="gọi thêm truy vấn thành viên nhóm cho mỗi collation_id")
    a = ap.parse_args()
    ids = [x for x in a.ids.split(",") if x]
    coll_ids = []
    if a.ids_from:
        ads = adlib_parse.load_tag_ads(a.ids_from)
        ads.sort(key=lambda x: x.get("start_date") or 0)
        ids += [str(x["ad_archive_id"]) for x in ads]
        coll_ids = sorted({str(x.get("collation_id")) for x in ads if x.get("collation_id")})
    seen = set()
    ids = [i for i in ids if not (i in seen or seen.add(i))]
    out = RAW / a.out_tag
    out.mkdir(parents=True, exist_ok=True)
    from playwright.sync_api import sync_playwright
    url = build_url({"tag": "x", "country": a.view_country, "page_id": a.page_id})
    tmpl = {}

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = browser.new_context(viewport={"width": 1400, "height": 1600}, locale="en-US", user_agent=UA)
        page = ctx.new_page()

        def on_request(req):
            try:
                if "/api/graphql" in req.url and req.method == "POST":
                    post = urllib.parse.parse_qs(req.post_data or "")
                    name = (post.get("fb_api_req_friendly_name") or [""])[0]
                    if name in ("AdLibraryV3AdDetailsQuery", "AdLibraryV3AdCollationDetailsQuery") and name not in tmpl:
                        hdr = {k: v for k, v in req.headers.items() if k.lower().startswith("x-fb-") or k.lower() in ("x-asbd-id", "content-type")}
                        tmpl[name] = {"url": req.url, "headers": hdr, "post": req.post_data, "vars": json.loads((post.get("variables") or ["{}"])[0])}
            except Exception:
                pass

        page.on("request", on_request)
        page.goto(url, wait_until="domcontentloaded", timeout=70000)
        print("ready:", wait_ready(page), flush=True)
        page.wait_for_timeout(5000)
        for label in ("Decline optional cookies", "Allow all cookies"):
            try:
                b = page.get_by_role("button", name=label)
                if b.count():
                    b.first.click(timeout=2500)
                    page.wait_for_timeout(1200)
                    break
            except Exception:
                pass
        # bắt mẫu: một nút chi tiết thường + một nút nhóm
        for sel, nm in ((BTN_DETAIL, "AdLibraryV3AdDetailsQuery"), (BTN_SUMMARY, "AdLibraryV3AdCollationDetailsQuery")):
            for attempt in range(3):
                if nm in tmpl:
                    break
                try:
                    btn = page.locator(sel)
                    if btn.count():
                        btn.first.scroll_into_view_if_needed(timeout=8000)
                        btn.first.click(timeout=8000)
                        page.wait_for_timeout(3500)
                        page.keyboard.press("Escape")
                        page.wait_for_timeout(900)
                except Exception as e:
                    print("click lỗi", nm, type(e).__name__, str(e)[:120], flush=True)
        print("mẫu bắt được:", sorted(tmpl), flush=True)
        if "AdLibraryV3AdDetailsQuery" not in tmpl:
            print("KHÔNG bắt được mẫu AdDetails — dừng")
            ctx.close(); browser.close()
            sys.exit(2)

        def call(name, new_vars):
            t = tmpl[name]
            post = urllib.parse.parse_qs(t["post"], keep_blank_values=True)
            flat = {k: v[0] for k, v in post.items()}
            v = dict(t["vars"])
            v.update(new_vars)
            flat["variables"] = json.dumps(v, separators=(",", ":"))
            body = urllib.parse.urlencode(flat)
            res = page.evaluate(FETCH_JS, {"url": t["url"], "headers": t["headers"], "body": body})
            return res

        n_ok = 0
        for i, aid in enumerate(ids):
            dest = out / f"detail_{aid}.json"
            try:
                res = call("AdLibraryV3AdDetailsQuery", {"adArchiveID": aid, "pageID": a.page_id, "country": a.view_country})
                dest.write_text(json.dumps({"ad_archive_id": aid, "view_country": a.view_country, "status": res["status"], "text": res["text"]}, ensure_ascii=False), encoding="utf-8")
                ok = '"ad_details"' in res["text"]
                n_ok += 1 if ok else 0
                print(i, aid, res["status"], "ok" if ok else res["text"][:160], flush=True)
            except Exception as e:
                print(i, aid, "lỗi", type(e).__name__, str(e)[:160], flush=True)
            time.sleep(a.gap)
        print("AdDetails ok:", n_ok, "/", len(ids), flush=True)
        if a.collations and "AdLibraryV3AdCollationDetailsQuery" in tmpl:
            for cid in coll_ids:
                dest = out / f"collation_{cid}.json"
                try:
                    res = call("AdLibraryV3AdCollationDetailsQuery", {"collationGroupID": cid, "countries": [a.view_country]})
                    dest.write_text(json.dumps({"collation_id": cid, "view_country": a.view_country, "status": res["status"], "text": res["text"]}, ensure_ascii=False), encoding="utf-8")
                    print("collation", cid, res["status"], len(res["text"]), flush=True)
                except Exception as e:
                    print("collation", cid, "lỗi", type(e).__name__, str(e)[:160], flush=True)
                time.sleep(a.gap)
        ctx.close()
        browser.close()


if __name__ == "__main__":
    main()
