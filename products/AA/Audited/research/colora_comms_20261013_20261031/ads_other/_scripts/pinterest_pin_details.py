#!/usr/bin/env python3
"""Pinterest Ads Repository: lấy chi tiết từng Pin quảng cáo (PinResource/get, field_set_key=detailed) của các ID đã tìm thấy
trong ../_raw/pinterest_repo/scan_<tên>.json, lưu JSON thô, tải ảnh bìa vào thư mục media (ngoài git) và ghép bảng ảnh để MỞ XEM.

Chạy:  python pinterest_pin_details.py <tên> <mã_nước> [cửa_sổ]
"""
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

import requests
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pinterest_repo_query as P  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]
MEDIA = ROOT / "products" / "AA" / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "pinterest"
MEDIA.mkdir(parents=True, exist_ok=True)


def pin_get(pg, pin_id):
    inner = {"id": pin_id, "field_set_key": "detailed",
             "add_fields": "storypinvideoblock.video[V_HLSV3_MOBILE, V_720P, V_EXP3, V_EXP4, V_EXP5, V_EXP6, V_EXP7]"}
    data = json.dumps({"options": inner, "context": {}}, separators=(",", ":"))
    url = ("/resource/PinResource/get/?source_url=" + urllib.parse.quote("/ads-repository/", safe="") + "&data=" +
           urllib.parse.quote(data, safe="") + f"&_={int(time.time() * 1000)}")
    for i in range(3):
        res = pg.evaluate(P.JS, [url, P.HDRS])
        if res["status"] == 200:
            return json.loads(res["text"])
        time.sleep(4 * (i + 1))
    return {"error": res["status"], "text": res["text"][:200]}


def main():
    name, cc = sys.argv[1], sys.argv[2]
    wname = sys.argv[3] if len(sys.argv) > 3 else "W0_in"
    scan = json.loads((P.RAW / f"scan_{name.replace(' ', '_')}.json").read_text(encoding="utf-8"))
    pins = scan[f"{wname}|{cc}"]["pins"]
    out = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=P.UA)
        pg = ctx.new_page()

        def on_req(r):
            if "ads_repository" in urllib.parse.unquote(r.url) and not P.HDRS["x-app-version"]:
                v = r.headers.get("x-app-version")
                if v:
                    P.HDRS["x-app-version"] = v

        pg.on("request", on_req)
        pg.goto("https://ads.pinterest.com/ads-repository/", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(8000)
        for p in pins:
            j = pin_get(pg, p["pin_id"])
            d = (j.get("resource_response") or {}).get("data") or {}
            imgs = d.get("images") or {}
            img_url = (imgs.get("orig") or imgs.get("736x") or imgs.get("474x") or {}).get("url")
            rec = {"pin_id": p["pin_id"], "ad_details": p.get("ad_details"), "title": d.get("title") or d.get("grid_title"),
                   "description": (d.get("description") or "")[:400], "link": d.get("link") or d.get("tracked_link"),
                   "domain": d.get("domain"), "advertiser": (d.get("advertiser") or d.get("pinner") or {}).get("full_name") if isinstance(d.get("advertiser") or d.get("pinner"), dict) else None,
                   "img_url": img_url, "is_video": bool(d.get("videos")), "raw_keys": sorted(d.keys())[:40]}
            out.append(rec)
            (P.RAW / f"pin_{p['pin_id']}.json").write_text(json.dumps(j, ensure_ascii=False, indent=1)[:400000], encoding="utf-8")
            print(p["pin_id"], "|", rec["title"], "|", rec["link"], "|", rec["domain"], "| video:", rec["is_video"], "|", (rec["description"] or "")[:100].replace("\n", " "))
            time.sleep(1.5)
        br.close()
    (P.RAW / f"pins_{name.replace(' ', '_')}_{cc}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    ims = []
    for rec in out:
        if not rec["img_url"]:
            continue
        try:
            r = requests.get(rec["img_url"], headers={"User-Agent": P.UA}, timeout=60)
            fn = MEDIA / f"{cc}_{rec['pin_id']}.jpg"
            fn.write_bytes(r.content)
            im = Image.open(fn).convert("RGB")
            im.thumbnail((360, 520))
            ims.append((rec["pin_id"][-6:], im))
        except Exception as e:  # noqa: BLE001
            print("ảnh lỗi", rec["pin_id"], e)
    if ims:
        W = sum(i.size[0] + 15 for _, i in ims) + 15
        H = max(i.size[1] for _, i in ims) + 40
        sheet = Image.new("RGB", (W, H), "white")
        dr = ImageDraw.Draw(sheet)
        x = 15
        for cap, im in ims:
            sheet.paste(im, (x, 25))
            dr.text((x, 8), cap, fill="black")
            x += im.size[0] + 15
        out_png = MEDIA / f"sheet_{name.replace(' ', '_')}_{cc}.png"
        sheet.save(out_png)
        print("bảng ảnh:", out_png)


if __name__ == "__main__":
    main()
