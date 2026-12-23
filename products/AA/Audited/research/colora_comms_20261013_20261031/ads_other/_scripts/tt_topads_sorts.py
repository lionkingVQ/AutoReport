#!/usr/bin/env python3
"""TikTok Creative Center Top Ads (không đăng nhập): tìm 'colora' (US, 180 ngày) rồi bấm lần lượt các thẻ sắp xếp
(For You / Reach / CTR / Others) để mỗi lần lấy một trang đầu khác nhau; hợp nhất ID duy nhất để đo độ phủ so với total_count,
rồi lọc chữ 'colora' (không phải Colorado) trong tiêu đề/tên thương hiệu."""
import json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "tt_topads"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
BRAND = re.compile(r"colora(?!d)", re.I)

def main():
    kw = sys.argv[1] if len(sys.argv) > 1 else "colora"
    region = sys.argv[2] if len(sys.argv) > 2 else "US"
    period = sys.argv[3] if len(sys.argv) > 3 else "180"
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width":1400,"height":1700}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        got = []
        def on(r):
            if "/top_ads/v2/list" in r.url and "keyword=" in r.url:
                try: got.append((r.url, r.json()))
                except Exception as e: got.append((r.url, {"err": str(e)[:100]}))
        pg.on("response", on)
        pg.goto(f"https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en?period={period}&region={region}", wait_until="domcontentloaded", timeout=60000)
        pg.wait_for_timeout(9000)
        try: pg.mouse.click(1014, 556)
        except Exception: pass
        pg.keyboard.press("Escape"); pg.wait_for_timeout(1000)
        inp = pg.locator("input").first
        inp.click(timeout=15000); inp.fill(kw); pg.wait_for_timeout(1500); inp.press("Enter"); pg.wait_for_timeout(9000)
        for label in ["Reach", "CTR", "Others"]:
            try:
                pg.get_by_text(re.compile(rf"^\s*{label}\s*$")).first.click(timeout=6000)
                pg.wait_for_timeout(6000)
                if label == "Others":
                    pg.screenshot(path=str(RAW / f"sorts_{kw}_others_menu.png"))
                    print("menu Others:", pg.inner_text("body")[600:1100].replace("\n"," | "))
            except Exception as e:
                print("không bấm được", label, str(e)[:120])
        seen, uniq = set(), []
        for url, j in got:
            d = (j or {}).get("data") or {}
            m = re.search(r"order_by=([^&]*)", url)
            mats = d.get("materials") or []
            print("order_by", m.group(1) if m else None, "| code", (j or {}).get("code"), "| n", len(mats), "| total", (d.get("pagination") or {}).get("total_count"))
            for x in mats:
                if x["id"] not in seen:
                    seen.add(x["id"]); uniq.append(x)
        hits = [x for x in uniq if BRAND.search(f"{x.get('ad_title','')} {x.get('brand_name','')}")]
        print("ID duy nhất:", len(uniq), "| khớp 'colora' (không phải Colorado):", len(hits))
        (RAW / f"sorts_{kw}_{region}_{period}.json").write_text(json.dumps({"keyword": kw, "region": region, "period": period, "urls": [u for u,_ in got], "n_unique": len(uniq), "hits": hits, "materials": uniq}, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()
if __name__ == "__main__":
    main()
