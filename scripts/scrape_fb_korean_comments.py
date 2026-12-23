"""Thu comment DƯỚI BÀI VIẾT fanpage Facebook dạy/học tiếng Hàn cho người Việt.

Dùng cho corpus nghiên cứu audience "người Việt học tiếng Hàn".
Hai bước trong 1 lần chạy, dùng chung phiên đăng nhập từ cookies (config/fb_cookies.txt):
  1. Discovery: mở timeline từng page, cuộn, gom permalink post + ngày, lọc theo cửa sổ.
  2. Comment: với mỗi post trong cửa sổ, mở dialog comment, "All comments", expand,
     thu comment (tái dùng máy trích của scrape_facebook_comments{,_pass2}).

Ép UI tiếng Anh bằng cookie locale=en_US để aria-label "Comment by/Reply by" ổn định.

Chạy: python scripts/scrape_fb_korean_comments.py --help
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import scrape_facebook_comments as pass1
import scrape_facebook_comments_pass2 as pass2
import scrape_fb_page_posts as pageposts

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
TZ = dt.timezone(dt.timedelta(hours=7), "Asia/Ho_Chi_Minh")
DEFAULT_OUT = COMMENTS_DIR / "fb_post_comments_20260818.csv"
DEFAULT_COOKIES = ROOT / "config/fb_cookies.txt"

# Page mặc định: bắt buộc + tự chọn thêm các page tiếng HÀN cho người Việt.
DEFAULT_PAGES = [
    "tienghanthaytu", "hangu.sejong", "duhochangquoc", "tienghanonline",
    "heykorea.kr",
    "MigiiTOPIK",
    "tuhoctienghanabc",        # Tự học tiếng Hàn
    "hoctiengHanQuoconline",   # Học tiếng Hàn Quốc Online
    "trungtamtiengHanSGV",     # SGV tiếng Hàn
    "KoreanClass101viet",      # (nếu tồn tại)
]

FIELDS = ["source", "platform", "page_or_query", "post_url", "post_date",
          "post_text", "comment_author", "comment_text", "comment_likes", "comment_date"]


@dataclass
class Discovered:
    page: str
    post_url: str
    post_date: str          # ISO nếu parse được
    date_as_shown: str
    post_text: str


def load_cookies(path: Path) -> list[dict[str, Any]]:
    cookies: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 7:
            continue
        domain, _flag, cpath, secure, expiry, name, value = parts
        cookie: dict[str, Any] = {
            "name": name, "value": value, "domain": domain, "path": cpath or "/",
            "secure": secure.upper() == "TRUE", "httpOnly": False, "sameSite": "Lax",
        }
        try:
            exp = int(expiry)
            if exp > 0:
                cookie["expires"] = exp
        except ValueError:
            pass
        cookies.append(cookie)
    # Ép UI tiếng Anh để aria-label ổn định
    cookies.append({"name": "locale", "value": "en_US", "domain": ".facebook.com",
                    "path": "/", "secure": True, "httpOnly": False, "sameSite": "Lax"})
    return cookies


def discover_page(context: Any, page_name: str, start: dt.date, end: dt.date,
                  max_scrolls: int, pause_ms: int) -> tuple[list[Discovered], dict]:
    now = dt.datetime.now(TZ)
    page = context.new_page()
    seen: dict[str, Discovered] = {}
    cov = {"page": page_name, "cards_seen": 0, "in_window": 0, "final_url": "",
           "dated": 0, "nearest_before": "", "nearest_after": ""}
    try:
        for surface in (f"https://m.facebook.com/{page_name}",
                        f"https://m.facebook.com/{page_name}/posts",
                        f"https://www.facebook.com/{page_name}/posts"):
            page.goto(surface, wait_until="domcontentloaded", timeout=45_000)
            page.wait_for_timeout(pause_ms)
            pass1.dismiss_public_login_prompt(page)
            stable, previous = 0, -1
            for _ in range(max_scrolls):
                cards = page.evaluate(pageposts.EXTRACT_CARDS_JS)
                if len(cards) == previous:
                    stable += 1
                else:
                    stable = 0
                previous = len(cards)
                if stable >= 3:
                    break
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                page.wait_for_timeout(pause_ms)
            cov["final_url"] = page.url
            cards = page.evaluate(pageposts.EXTRACT_CARDS_JS)
            cov["cards_seen"] = max(cov["cards_seen"], len(cards))
            for raw in cards:
                url = pageposts.canonical_url(raw["url"])
                if "/photo" in url and "/posts/" not in url:
                    pass
                parsed = pageposts.parse_date_label(raw.get("date", ""), now)
                seen[url] = Discovered(
                    page=page_name, post_url=url,
                    post_date=parsed.isoformat() if parsed else "",
                    date_as_shown=pageposts.clean(raw.get("date", "")),
                    post_text=pageposts.clean(raw.get("text", ""))[:2000],
                )
    except Exception as exc:
        cov["error"] = f"{type(exc).__name__}: {exc}"
    finally:
        page.close()
    cov["surfaces_tried"] = 3
    dated = [d for d in seen.values() if d.post_date]
    cov["dated"] = len(dated)
    in_window = [d for d in dated
                 if start <= dt.datetime.fromisoformat(d.post_date).date() <= end]
    cov["in_window"] = len(in_window)
    cov["post_dates_min_max"] = [
        min((d.post_date[:10] for d in in_window), default=""),
        max((d.post_date[:10] for d in in_window), default=""),
    ]
    # Giữ permalink đã quét để coverage audit được, kể cả khi Facebook không
    # render comment.  Không include post ngoài cửa sổ.
    cov["posts_scanned"] = [d.post_url for d in sorted(in_window, key=lambda x: x.post_date)]
    return in_window, cov


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pages", nargs="*", default=DEFAULT_PAGES,
                        help="Username page FB (mặc định: danh sách page tiếng Hàn)")
    parser.add_argument("--start", type=dt.date.fromisoformat, default=dt.date(2026, 5, 15))
    parser.add_argument("--end", type=dt.date.fromisoformat, default=dt.date(2026, 8, 18))
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--cookies", type=Path, default=DEFAULT_COOKIES)
    parser.add_argument("--cap-seconds", type=int, default=120, help="Cap thu comment mỗi post")
    parser.add_argument("--max-posts-per-page", type=int, default=15)
    parser.add_argument("--max-scrolls", type=int, default=25)
    parser.add_argument("--pause-ms", type=int, default=2200)
    parser.add_argument("--browser", type=Path)
    parser.add_argument("--headful", action="store_true")
    parser.add_argument("--discover-only", action="store_true")
    args = parser.parse_args()

    if not args.cookies.is_file():
        print(f"Thiếu cookies: {args.cookies}", file=sys.stderr)
        return 2
    browser_path = pass1.find_chrome(args.browser)
    cookies = load_cookies(args.cookies)

    from playwright.sync_api import sync_playwright

    rows: list[dict[str, Any]] = []
    coverage: list[dict] = []
    args.out.parent.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=not args.headful, executable_path=str(browser_path),
            args=["--disable-background-networking", "--no-first-run",
                  "--no-default-browser-check", "--disable-blink-features=AutomationControlled"],
        )
        context = browser.new_context(
            locale="en-US", viewport={"width": 1280, "height": 1000},
            user_agent=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                        "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"),
        )
        context.add_cookies(cookies)

        all_posts: list[Discovered] = []
        for page_name in args.pages:
            found, cov = discover_page(context, page_name, args.start, args.end,
                                       args.max_scrolls, args.pause_ms)
            found = sorted(found, key=lambda d: d.post_date, reverse=True)[: args.max_posts_per_page]
            cov["taken"] = len(found)
            coverage.append(cov)
            all_posts.extend(found)
            print(f"[discover] {page_name}: cards={cov['cards_seen']} "
                  f"in_window={cov['in_window']} taken={len(found)} ({cov.get('error','ok')})",
                  flush=True)

        if not args.discover_only:
            for i, d in enumerate(all_posts):
                post = pass1.Post(page=d.page, post_id=d.post_url.rstrip("/").split("/")[-1],
                                  post_url=d.post_url, post_date=d.post_date[:10],
                                  post_topic="")
                target = pass2.Target(post, 0)
                try:
                    res = pass2.scrape_target(context, target, args.cap_seconds,
                                              seed=20260818 + i)
                    got = res.comments
                except Exception as exc:
                    print(f"  [{d.page}] {d.post_url} ERROR {type(exc).__name__}", flush=True)
                    got = []
                for c in got:
                    rows.append({
                        "source": "facebook", "platform": "facebook",
                        "page_or_query": d.page, "post_url": d.post_url,
                        "post_date": d.post_date[:10], "post_text": d.post_text,
                        "comment_author": c.commenter_name, "comment_text": c.comment_text,
                        "comment_likes": c.comment_reactions, "comment_date": "",
                    })
                print(f"  [{d.page}] {d.post_url[-24:]} -> {len(got)} comment", flush=True)

        context.close()
        browser.close()

    with args.out.open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    cov_path = args.out.with_name(args.out.stem + "_coverage.json")
    cov_path.write_text(json.dumps({
        "window": [args.start.isoformat(), args.end.isoformat()],
        "pages": coverage, "total_comments": len(rows),
        "scraped_at": dt.datetime.now(TZ).isoformat(),
    }, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\nTong comment FB: {len(rows)}")
    print(f"CSV: {args.out}")
    print(f"Coverage: {cov_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
