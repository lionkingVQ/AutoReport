#!/usr/bin/env python3
"""VERIFY ads_other — Google Ads Transparency Center: bản thu thập chỉ chụp TRANG 1 của danh sách 'Showing 86 results for Colora' (sắp theo số creative giảm dần;
10 dòng/trang). Một nhà QC nhỏ (ít creative) có thể nằm ở trang sau. Cách làm: mở thẳng URL kết quả (search?query=...) → bấm 'Next Page' tới hết, ghi MỌI dòng
(tên, ~số quảng cáo, nước) ở tab 'By advertiser name' và 'By domain'; in dòng khớp 'colora' không phải colorado.
Chạy: python v_gat_ui_all.py <từ khoá>
Đầu ra: ../_raw/gat/ui_all_<từ khoá>.json + ảnh trang đầu/cuối ở media/ads_other/verify/."""
import json
import re
import sys
import urllib.parse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw" / "gat"
RAW.mkdir(parents=True, exist_ok=True)
MEDIA = HERE.parents[5] / "scratchpad" / "colora-comms-20261103" / "media" / "ads_other" / "verify"
MEDIA.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")
sys.stdout.reconfigure(encoding="utf-8")
QUERY = sys.argv[1] if len(sys.argv) > 1 else "Colora"
TAG = re.sub(r"[^A-Za-z0-9]+", "_", QUERY)
HEADER_RE = re.compile(r"Showing [\d,]+ results? for [^\n.]+")
ADS_RE = re.compile(r"^~?([\d.,]+K?)\+? ads?$")


SKIP_LINES = ("Advertiser has verified their identity", "how_to_reg", "Multiple advertiser accounts have a similar name")


def parse_rows(txt):
    """Dòng nhà QC trong DOM: tên / how_to_reg / 'Advertiser has verified their identity' / '~N ads' / 'Based in: X' (tab domain: chỉ tên miền, không có dòng 'ads')."""
    rows = []
    lines = [l.strip() for l in txt.split("\n") if l.strip()]
    for i, l in enumerate(lines):
        if ADS_RE.match(l) and i > 0:
            j = i - 1
            while j > 0 and lines[j] in SKIP_LINES:
                j -= 1
            based = None
            if i + 1 < len(lines) and lines[i + 1].startswith("Based in"):
                based = lines[i + 1].replace("Based in:", "").strip()
            rows.append({"name": lines[j], "ads": l, "based": based})
    if not rows and "Showing" in txt:  # tab domain
        try:
            s = next(k for k, x in enumerate(lines) if x.startswith("Showing"))
            body = lines[s + 1:]
            if "chevron_left" in body:
                body = body[:body.index("chevron_left")]
            rows = [{"name": x, "ads": None, "based": None} for x in body]
        except StopIteration:
            pass
    return rows


def main():
    out = {"query": QUERY, "tabs": {}}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1500}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        pg.goto("https://adstransparency.google.com/search?region=anywhere&hl=en&query=" + urllib.parse.quote(QUERY), wait_until="domcontentloaded", timeout=90000)
        pg.wait_for_timeout(8000)
        for tab in ("By advertiser name", "By domain"):
            if tab == "By domain":
                try:
                    pg.locator('tab-button[aria-label="By domain"]').first.click(timeout=5000)
                    pg.wait_for_timeout(4000)
                except Exception as e:  # noqa: BLE001
                    print("không chuyển tab domain:", str(e)[:100])
                    break
            allrows, pages, texts = [], 0, []
            m = HEADER_RE.search(pg.inner_text("body"))
            head = m.group(0) if m else None
            for _ in range(30):
                body_txt = pg.inner_text("body")
                texts.append(body_txt)
                rows = parse_rows(body_txt)
                allrows.extend(rows)
                pages += 1
                if pages == 1:
                    pg.screenshot(path=str(MEDIA / f"gat_ui_all_{TAG}_{tab.replace(' ', '_')}_p1.png"))
                nxt = pg.locator("material-button.next-page-button")
                if not nxt.count() or nxt.first.get_attribute("aria-disabled") == "true":
                    break
                try:
                    nxt.first.click(timeout=4000)
                    pg.wait_for_timeout(2500)
                except Exception:  # noqa: BLE001
                    break
            pg.screenshot(path=str(MEDIA / f"gat_ui_all_{TAG}_{tab.replace(' ', '_')}_last.png"))
            uniq = list({(r["name"], r["ads"], r["based"]): r for r in allrows}.values())
            hits = [r for r in uniq if re.search(r"colora(?!d)", r["name"], re.I)]
            out["tabs"][tab] = {"header": head, "pages": pages, "n_rows_total": len(allrows), "n_rows": len(uniq), "rows_all": allrows, "colora_like": hits, "page_texts": texts}
            print(f"== {tab}: header={head} | trang={pages} | tổng dòng đọc được={len(allrows)} | dòng khác nhau={len(uniq)}")
            print("   tên (theo thứ tự):", [r["name"] for r in allrows])
            print("   dòng chứa 'colora' (không phải colorado):", [(r["name"], r["ads"], r["based"]) for r in hits])
        br.close()
    (RAW / f"ui_all_{TAG}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
