"""Lay NOI DUNG comment cho cac bai HeyKorea co comments_count>=1.
Tai dung scrape_post_comments (tang network, da chay voi MigiiTOPIK) tu scrape_fb_network_comments.
Ghi kem co_author flag de tach comment cua PAGE (ghim quang cao) vs comment USER.

Chay: python scripts/scrape_heykorea_comments.py --min-comments 1
      python scripts/scrape_heykorea_comments.py --only-ids 123,456   # test
"""
from __future__ import annotations
import argparse, csv, datetime as dt, json, sys
from pathlib import Path
import scrape_facebook_comments as fb
import scrape_fb_network_comments as net
from scrape_fb_korean_comments import load_cookies

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
OUTDIR = COMMENTS_DIR
COOKIES = ROOT / "config" / "fb_cookies.txt"
TZ = dt.timezone(dt.timedelta(hours=7), "Asia/Ho_Chi_Minh")
IN = OUTDIR / "heykorea_100posts.csv"
OUT = OUTDIR / "heykorea_100posts_comments.csv"
FIELDS = ["post_id", "post_url", "post_date", "comments_count",
          "comment_author", "comment_text", "comment_likes", "comment_date", "is_page_author"]
PAGE_NAMES = {"heykorea: app học tiếng hàn", "heykorea", "hey korea"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--min-comments", type=int, default=1)
    ap.add_argument("--only-ids", default="")
    ap.add_argument("--wait-ms", type=int, default=5000)
    ap.add_argument("--expand-rounds", type=int, default=14)
    ap.add_argument("--browser", type=Path)
    ap.add_argument("--headful", action="store_true")
    args = ap.parse_args()

    rows = list(csv.DictReader(open(IN, encoding="utf-8-sig")))
    only = {x.strip() for x in args.only_ids.split(",") if x.strip()}
    def cc(r):
        try: return int(r["comments_count"])
        except: return 0
    if only:
        todo = [r for r in rows if r["post_id"] in only]
    else:
        todo = [r for r in rows if cc(r) >= args.min_comments]
    todo.sort(key=cc, reverse=True)

    out_rows = []
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=not args.headful, executable_path=str(fb.find_chrome(args.browser)),
                               args=["--disable-blink-features=AutomationControlled", "--no-first-run"])
        ctx = b.new_context(locale="vi-VN", viewport={"width": 1300, "height": 1100},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36")
        ctx.add_cookies(load_cookies(COOKIES))
        for idx, r in enumerate(todo, 1):
            url = r["post_url"]
            cs = net.scrape_post_comments(ctx, url, args.wait_ms, args.expand_rounds)
            for c in cs:
                is_page = c["author"].strip().casefold() in PAGE_NAMES
                out_rows.append({"post_id": r["post_id"], "post_url": url, "post_date": r["post_date"],
                                 "comments_count": r["comments_count"], "comment_author": c["author"],
                                 "comment_text": c["text"], "comment_likes": c["likes"],
                                 "comment_date": c["date"], "is_page_author": "1" if is_page else "0"})
            print(f"[{idx}/{len(todo)}] shown={r['comments_count']} got={len(cs)} {url[-22:]}", flush=True)
        ctx.close(); b.close()

    with OUT.open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, fieldnames=FIELDS); w.writeheader(); w.writerows(out_rows)
    user_rows = [x for x in out_rows if x["is_page_author"] == "0"]
    print(f"\nTONG comment lay duoc: {len(out_rows)} | comment USER (khong phai page): {len(user_rows)}")
    print(f"OUT: {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
