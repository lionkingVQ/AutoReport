#!/usr/bin/env python3
"""Google Ads Transparency Center: tìm nhà quảng cáo / miền theo danh sách từ khoá bằng RPC công khai
`SearchService/SearchSuggestions` (không đăng nhập), gọi từ trong trang để dùng đúng cookie/ngữ cảnh.

Chạy:  python gat_search.py            (dùng danh sách mặc định cho Colora)
Đầu ra: ../_raw/gat_suggestions.json  (mọi phản hồi nguyên văn) + in các dòng khớp regex
"""
import json
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "_raw"
RAW.mkdir(parents=True, exist_ok=True)
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")

QUERIES = [
    # đối chứng đã biết có quảng cáo (nhà quảng cáo thật ở bài nền 17/10)
    "Calm.com, Inc.",
    # Colora và biến thể
    "Colora", "Colora App", "Colora Coloring", "Colora Coloring Community", "Colora: Adult Coloring Book",
    "Colora Adult Coloring Book", "getcolora", "getcolora.com", "colora.app", "coloraapp",
    # pháp nhân / nhà phát triển
    "Ume Labs", "UmeLabs", "Ume Labs Inc", "Ume Labs LLC", "Ume Labs S.r.l.", "UME LABS",
    "AF10", "AF10 S.r.l.", "AF10 SRL", "AF10 S.R.L.", "AF 10 S.r.l.",
    # người sáng lập
    "Didi Plums", "DidiPlums", "didiplums", "Didi Plums LLC",
]
MATCH = re.compile(r"colora\b|\bcolora[^d]|ume\s?labs|af\s?10|didi\s?plums|getcolora", re.I)

JS = """
async ([q, n1, n2]) => {
  const body = new URLSearchParams();
  body.set('f.req', JSON.stringify({"1": q, "2": n1, "3": n2, "5": {"1": 1}}));
  const r = await fetch('/anji/_/rpc/SearchService/SearchSuggestions?authuser=', {
    method: 'POST', headers: {'content-type': 'application/x-www-form-urlencoded;charset=UTF-8'},
    body: body.toString(), credentials: 'include'});
  return {status: r.status, text: await r.text()};
}
"""


def main():
    # tuỳ chọn: python gat_search.py --tag <nhãn> "<từ khoá 1>" "<từ khoá 2>" ...  (ghi đè danh sách mặc định)
    tag, queries = "main", QUERIES
    args = sys.argv[1:]
    if args and args[0] == "--tag":
        tag, queries = args[1], args[2:]
    results = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = br.new_context(viewport={"width": 1400, "height": 1200}, locale="en-US", user_agent=UA)
        pg = ctx.new_page()
        try:
            pg.goto("https://adstransparency.google.com/?region=anywhere", wait_until="domcontentloaded", timeout=90000)
        except Exception as e:  # noqa: BLE001
            print("goto lỗi:", str(e)[:300])
        pg.wait_for_timeout(4000)
        for q in queries:
            try:
                res = pg.evaluate(JS, [q, 100, 40])
            except Exception as e:  # noqa: BLE001
                res = {"status": -1, "text": f"<<lỗi evaluate: {e}>>"}
            results[q] = res
            hits = []
            try:
                j = json.loads(res["text"])
                for it in j.get("1", []):
                    if "1" in it:
                        a = it["1"]
                        hits.append(("ADV", a.get("1"), a.get("2"), a.get("3"), (a.get("4") or {}).get("2")))
                    elif "2" in it:
                        hits.append(("DOM", it["2"].get("1")))
            except Exception as e:  # noqa: BLE001
                hits.append(("ERR", str(e)[:100]))
            n_adv = sum(1 for h in hits if h[0] == "ADV")
            n_dom = sum(1 for h in hits if h[0] == "DOM")
            print(f"[{res['status']}] {q!r}: {n_adv} nhà QC, {n_dom} miền")
            for h in hits:
                if MATCH.search(" ".join(str(x) for x in h)):
                    print("   KHỚP:", h)
        fn = "gat_suggestions.json" if tag == "main" else f"gat_suggestions_{tag}.json"
        (RAW / fn).write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
        br.close()


if __name__ == "__main__":
    sys.exit(main())
