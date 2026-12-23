"""Trình duyệt ẩn danh (Playwright Chromium, KHÔNG đăng nhập) mở trang App Store công khai của Colora:
 (1) chụp phần đầu trang listing (tên, phụ đề, điểm, giá, nút Get) — bằng chứng "xem thật";
 (2) mở "See All Reviews" (?see-all=reviews), cuộn, đọc danh sách đánh giá hiển thị + bắt phản hồi JSON mà chính trang gọi
     (chỉ giữ nội dung, ngày, sao, phản hồi của nhà phát triển; BỎ tên người dùng; KHÔNG ghi tiêu đề/token của request).
usage: python -I -X utf8 playwright_listing_reviews.py <cc> [<cc> ...]
Ghi: media/ios/page_top_<cc>_20261103.png ; media/ios/web/see_all_reviews_<cc>.json
"""
import json
import re
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
AA = HERE.parents[4]
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ios"
APP = "6755427681"
SLUG = {"us": "colora-adult-coloring-book", "gb": "colora-adult-colouring-book", "ca": "colora-adult-coloring-book"}


def scrub_review(item):
    a = item.get("attributes") or {}
    out = {
        "id": item.get("id"),
        "date": a.get("date"),
        "rating": a.get("rating"),
        "title": a.get("title"),
        "review": a.get("review"),
        "is_edited": a.get("isEdited"),
    }
    dr = a.get("developerResponse")
    if dr:
        out["developer_response"] = {"modified": dr.get("modified"), "body": dr.get("body")}
    return out


def run(cc):
    url_page = f"https://apps.apple.com/{cc}/app/{SLUG.get(cc, 'colora')}/id{APP}"
    url_all = url_page + "?see-all=reviews&platform=iphone"
    captured = []
    with sync_playwright() as p:
        br = p.chromium.launch(headless=True)
        ctx = br.new_context(viewport={"width": 1280, "height": 1000}, locale="en-US",
                             user_agent=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                                         "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"))
        page = ctx.new_page()

        def on_resp(resp):
            u = resp.url
            if "amp-api" in u and "/reviews" in u:
                try:
                    j = resp.json()
                except Exception:
                    return
                captured.append({"status": resp.status, "path": re.sub(r"\?.*$", "", u), "data": j})

        page.on("response", on_resp)
        # (1) trang chính — chụp phần đầu
        page.goto(url_page, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(4000)
        top = MEDIA / f"page_top_{cc}_20261103.png"
        page.screenshot(path=str(top), clip={"x": 0, "y": 0, "width": 1280, "height": 760})
        print("screenshot", top.name)
        # (2) See All Reviews
        page.goto(url_all, wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(6000)
        for _ in range(8):
            page.mouse.wheel(0, 2500)
            page.wait_for_timeout(1200)
        # DOM: số thẻ đánh giá hiển thị + văn bản (không lấy tên)
        cards = page.evaluate("""() => {
            const out = [];
            document.querySelectorAll('[class*="review"], article').forEach(n => {
                const t = (n.innerText || '').trim();
                if (t && t.length > 20 && t.length < 3000) out.push(t.slice(0, 600));
            });
            return out.slice(0, 80);
        }""")
        br.close()
    reviews = []
    for c in captured:
        d = (c["data"] or {}).get("data") or []
        for it in d:
            reviews.append(scrub_review(it))
    dedup = {r["id"]: r for r in reviews if r.get("id")}
    res = {
        "storefront": cc, "page": url_all, "n_api_responses": len(captured),
        "api_status": sorted({c["status"] for c in captured}), "api_paths": sorted({c["path"] for c in captured}),
        "n_reviews": len(dedup), "reviews": sorted(dedup.values(), key=lambda r: r.get("date") or "", reverse=True),
        "dom_card_texts_n": len(cards),
    }
    out = MEDIA / "web" / f"see_all_reviews_{cc}.json"
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(cc, "api responses:", len(captured), "status:", res["api_status"], "reviews:", len(dedup), "dom cards:", len(cards))
    return res


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    for cc in sys.argv[1:] or ["us"]:
        try:
            run(cc)
        except Exception as e:  # noqa: BLE001
            print(cc, "LỖI:", repr(e)[:300])
        time.sleep(2)
