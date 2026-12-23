"""V07 — ĐƯỜNG MỚI cho mục "blocked: amp-api / danh sách đánh giá đầy đủ": Chromium ẩn danh (không đăng nhập) mở trang
?see-all=reviews, cuộn ĐÚNG khung modal (chuột đặt trên modal + phím End/PageDown), ghi lại số thẻ đánh giá, các cuộc gọi mạng
do CHÍNH trang gọi (chỉ ghi đường dẫn + mã trả về, KHÔNG ghi token), và chụp màn hình.
Không lưu tên người dùng: chỉ đếm thẻ và lưu ảnh chụp ở thư mục media (ngoài git).
usage: python -I -X utf8 v07_playwright_seeall.py <cc> [platform]
"""
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vlib as V  # noqa: E402

OUTD = V.MEDIA / "pw"
OUTD.mkdir(parents=True, exist_ok=True)


def main(cc, platform):
    from playwright.sync_api import sync_playwright
    calls = []
    with sync_playwright() as p:
        br = p.chromium.launch(headless=True)
        ctx = br.new_context(locale="en-US", viewport={"width": 1280, "height": 1500}, user_agent=V.UA)
        page = ctx.new_page()

        def on_resp(r):
            u = r.url
            if "amp-api" in u or "/reviews" in u:
                path = re.sub(r"\?.*$", "", u)
                q = re.sub(r"(token|Authorization)=[^&]+", r"\1=<ẩn>", u.split("?", 1)[1]) if "?" in u else ""
                calls.append({"t": V.utcnow(), "status": r.status, "path": path, "query": q[:200]})

        page.on("response", on_resp)
        url = f"https://apps.apple.com/{cc}/app/id{V.APP}?see-all=reviews&platform={platform}"
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(4000)
        res = {"url": url, "utc": V.utcnow()}

        def count_cards():
            return page.evaluate("""() => {
                const sels = ['.we-customer-review','[class*="customer-review"]','article','li[class*="review"]','[class*="review-card"]'];
                const out = {};
                for (const s of sels) { out[s] = document.querySelectorAll(s).length; }
                const txt = document.body.innerText || '';
                out.text_len = txt.length;
                // đếm theo mẫu ngày en-US 'M/D/YY' hoặc 'Xd ago'
                out.date_like = (txt.match(/\\b\\d{1,2}\\/\\d{1,2}\\/\\d{2,4}\\b/g) || []).length;
                return out;
            }""")

        res["cards_initial"] = count_cards()
        page.screenshot(path=str(OUTD / f"seeall_{cc}_{platform}_initial.png"))
        # tìm vùng cuộn: phần tử có scrollHeight > clientHeight và overflowY auto/scroll
        info = page.evaluate("""() => {
            const els = [...document.querySelectorAll('*')].filter(e => {
                const s = getComputedStyle(e);
                return (s.overflowY === 'auto' || s.overflowY === 'scroll') && e.scrollHeight > e.clientHeight + 20;
            });
            return els.slice(0, 8).map(e => ({tag: e.tagName, cls: (e.className||'').toString().slice(0,80), sh: e.scrollHeight, ch: e.clientHeight}));
        }""")
        res["scrollables"] = info
        steps = []
        for i in range(14):
            page.mouse.move(640, 700)
            page.mouse.wheel(0, 1600)
            page.keyboard.press("End")
            page.wait_for_timeout(1400)
            c = count_cards()
            steps.append({"i": i, "cards": c})
            # cuộn thẳng phần tử cuộn lớn nhất
            page.evaluate("""() => {
                const els = [...document.querySelectorAll('*')].filter(e => {
                    const s = getComputedStyle(e);
                    return (s.overflowY === 'auto' || s.overflowY === 'scroll') && e.scrollHeight > e.clientHeight + 20;
                });
                els.forEach(e => { e.scrollTop = e.scrollHeight; });
                window.scrollTo(0, document.body.scrollHeight);
            }""")
            page.wait_for_timeout(900)
        res["steps"] = steps
        res["cards_final"] = count_cards()
        page.screenshot(path=str(OUTD / f"seeall_{cc}_{platform}_final.png"))
        res["network_calls_by_page"] = calls
        # tìm các nút Sort/Most Recent
        res["sort_controls"] = page.evaluate("""() => [...document.querySelectorAll('button,select,[role="combobox"],[role="button"]')]
            .map(e => (e.innerText||e.getAttribute('aria-label')||'').trim()).filter(t => /sort|recent|helpful|filter/i.test(t)).slice(0,10)""")
        br.close()
    (V.VERIFY / f"v07_playwright_seeall_{cc}_{platform}.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("cards_initial", "cards_final", "sort_controls")}, ensure_ascii=False)[:1500])
    print("network calls by page:", len(calls), calls[:6])


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main(sys.argv[1] if len(sys.argv) > 1 else "us", sys.argv[2] if len(sys.argv) > 2 else "iphone")
