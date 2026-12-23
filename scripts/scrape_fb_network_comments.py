"""Lấy comment fanpage Facebook qua TẦNG NETWORK (JSON GraphQL), không dựa DOM.

Trước đây đọc DOM comment ra 0 (React không render comment tree ổn định).
Cách này: mở post bằng Playwright + cookies đăng nhập, LẮNG NGHE mọi response
/api/graphql/, đệ quy quét JSON tìm node comment (có body.text + author.name),
+ click "View more comments"/"View more replies" để kích thêm request.

Chạy: python scripts/scrape_fb_network_comments.py --help
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any

import scrape_facebook_comments as pass1
import scrape_fb_page_posts as pageposts
from scrape_fb_korean_comments import load_cookies

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
TZ = dt.timezone(dt.timedelta(hours=7), "Asia/Ho_Chi_Minh")
OUT = COMMENTS_DIR / "fb_post_comments_20260818.csv"
COOKIES = ROOT / "config/fb_cookies.txt"
FIELDS = ["source", "platform", "page_or_query", "post_url", "post_date",
          "post_text", "comment_author", "comment_text", "comment_likes", "comment_date"]

EXPAND_LABELS = re.compile(
    r"(view (more|previous|\d+).*(comment|repl)|xem (thêm|các|\d+).*(bình luận|phản hồi|câu trả lời)|"
    r"\d+ repl(y|ies)|\d+ (phản hồi|câu trả lời))", re.I)


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", (t or "")).strip()


def find_comments(obj: Any, out: list[dict]) -> None:
    """Đệ quy quét JSON tìm node comment (robust với mọi doc_id)."""
    if isinstance(obj, dict):
        body = obj.get("body")
        author = obj.get("author")
        text = None
        if isinstance(body, dict) and isinstance(body.get("text"), str):
            text = body["text"]
        elif isinstance(obj.get("preferred_body"), dict) and isinstance(obj["preferred_body"].get("text"), str):
            text = obj["preferred_body"]["text"]
        if text is not None and isinstance(author, dict) and author.get("name"):
            created = obj.get("created_time")
            date = ""
            if isinstance(created, (int, float)):
                date = dt.datetime.fromtimestamp(created, TZ).date().isoformat()
            likes = ""
            fb = obj.get("feedback")
            if isinstance(fb, dict):
                rc = fb.get("reactors") or fb.get("reaction_count")
                if isinstance(rc, dict) and "count" in rc:
                    likes = str(rc["count"])
            out.append({"author": norm(author["name"]), "text": norm(text),
                        "date": date, "likes": likes})
        for v in obj.values():
            find_comments(v, out)
    elif isinstance(obj, list):
        for v in obj:
            find_comments(v, out)


def parse_graphql_text(text: str, out: list[dict]) -> None:
    """FB trả nhiều JSON/dòng, có thể có prefix for(;;);."""
    text = text.lstrip()
    if text.startswith("for (;;);"):
        text = text[len("for (;;);"):]
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            find_comments(json.loads(line), out)
        except json.JSONDecodeError:
            continue


def _clean_url(u: str) -> str:
    u = u.replace("\\/", "/").split("?")[0].rstrip("/")
    return u


def find_posts_in_json(obj: Any, page_name: str, out: dict) -> None:
    """Đệ quy quét feed GraphQL tìm node post: có creation_time + url/post_id."""
    if isinstance(obj, dict):
        ct = obj.get("creation_time")
        if isinstance(ct, int) and 1_600_000_000 < ct < 2_000_000_000:
            url = None
            for k in ("wwwURL", "url", "permalink", "story_permalink"):
                v = obj.get(k)
                if isinstance(v, str) and "facebook.com" in v and re.search(
                        r"/(posts|videos|reel|permalink\.php|story\.php)", v):
                    url = v
                    break
            pid = obj.get("post_id")
            if not url and isinstance(pid, str) and pid.isdigit():
                url = f"https://www.facebook.com/{page_name}/posts/{pid}"
            if url:
                url = _clean_url(url)
                msg = ""
                m = obj.get("message")
                if isinstance(m, dict) and isinstance(m.get("text"), str):
                    msg = m["text"]
                date = dt.datetime.fromtimestamp(ct, TZ).date().isoformat()
                cur = out.get(url)
                if cur is None or (not cur["text"] and msg):
                    out[url] = {"url": url, "date": date, "text": norm(msg)[:500]}
        for v in obj.values():
            find_posts_in_json(v, page_name, out)
    elif isinstance(obj, list):
        for v in obj:
            find_posts_in_json(v, page_name, out)


def discover_posts(context, page_name, start, end, max_scrolls, pause_ms):
    now = dt.datetime.now(TZ)
    page = context.new_page()
    seen: dict = {}

    def on_feed(resp):
        try:
            if "/api/graphql" in resp.url or "/graphql" in resp.url:
                text = resp.text().lstrip()
                if text.startswith("for (;;);"):
                    text = text[len("for (;;);"):]
                for line in text.splitlines():
                    line = line.strip()
                    if line.startswith("{"):
                        try:
                            find_posts_in_json(json.loads(line), page_name, seen)
                        except json.JSONDecodeError:
                            continue
        except Exception:
            pass

    page.on("response", on_feed)
    try:
        for surface in (f"https://www.facebook.com/{page_name}",
                        f"https://www.facebook.com/{page_name}/posts"):
            page.goto(surface, wait_until="domcontentloaded", timeout=45_000)
            page.wait_for_timeout(pause_ms)
            pass1.dismiss_public_login_prompt(page)
            prev, stable = -1, 0
            for _ in range(max_scrolls):
                page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                page.wait_for_timeout(pause_ms)
                if len(seen) == prev:
                    stable += 1
                else:
                    stable = 0
                prev = len(seen)
                if stable >= 4:
                    break
            # bổ sung anchor DOM (dự phòng)
            for raw in page.evaluate(pageposts.EXTRACT_CARDS_JS):
                url = _clean_url(pageposts.canonical_url(raw["url"]))
                if url not in seen:
                    parsed = pageposts.parse_date_label(raw.get("date", ""), now)
                    seen[url] = {"url": url, "date": parsed.date().isoformat() if parsed else "",
                                 "text": norm(raw.get("text", ""))[:500]}
    finally:
        page.close()
    inw = [d for d in seen.values() if d["date"] and start <= dt.date.fromisoformat(d["date"]) <= end]
    pool = inw if inw else sorted(seen.values(), key=lambda d: d["date"] or "", reverse=True)
    return pool, len(seen)


def scrape_post_comments(context, url, wait_ms, expand_rounds):
    captured: list[dict] = []
    page = context.new_page()

    def on_response(resp):
        try:
            u = resp.url
            if "/api/graphql" in u or "/graphql" in u:
                parse_graphql_text(resp.text(), captured)
        except Exception:
            pass

    page.on("response", on_response)
    try:
        page.goto(url, wait_until="domcontentloaded", timeout=60_000)
        page.wait_for_timeout(wait_ms)
        pass1.dismiss_public_login_prompt(page)
        # click các nút mở rộng comment/reply để kích thêm graphql
        for _ in range(expand_rounds):
            clicked = False
            for b in page.get_by_role("button").all()[:120]:
                try:
                    if not b.is_visible():
                        continue
                    if EXPAND_LABELS.search(norm(b.inner_text(timeout=300))):
                        b.click(timeout=2000)
                        page.wait_for_timeout(1200)
                        clicked = True
                        break
                except Exception:
                    continue
            if not clicked:
                page.mouse.wheel(0, 2500)
                page.wait_for_timeout(1000)
        page.wait_for_timeout(1500)
    except Exception as exc:
        print(f"    post error {type(exc).__name__}: {str(exc)[:80]}", flush=True)
    finally:
        page.close()
    # dedup theo (author,text)
    uniq = {}
    for c in captured:
        if c["text"] or c["author"]:
            uniq[(c["author"], c["text"])] = c
    return list(uniq.values())


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pages", nargs="*", default=["heykorea.kr", "MigiiTOPIK"])
    ap.add_argument("--start", type=dt.date.fromisoformat, default=dt.date(2026, 5, 15))
    ap.add_argument("--end", type=dt.date.fromisoformat, default=dt.date(2026, 8, 18))
    ap.add_argument("--out", type=Path, default=OUT)
    ap.add_argument("--cookies", type=Path, default=COOKIES)
    ap.add_argument("--max-posts-per-page", type=int, default=8)
    ap.add_argument("--max-scrolls", type=int, default=25)
    ap.add_argument("--pause-ms", type=int, default=2500)
    ap.add_argument("--wait-ms", type=int, default=5000)
    ap.add_argument("--expand-rounds", type=int, default=8)
    ap.add_argument("--browser", type=Path)
    ap.add_argument("--headful", action="store_true")
    args = ap.parse_args()

    browser_path = pass1.find_chrome(args.browser)
    cookies = load_cookies(args.cookies)
    from playwright.sync_api import sync_playwright

    rows, coverage = [], []
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=not args.headful, executable_path=str(browser_path),
                                     args=["--disable-blink-features=AutomationControlled",
                                           "--no-first-run", "--no-default-browser-check"])
        ctx = browser.new_context(locale="en-US", viewport={"width": 1280, "height": 1000},
                                  user_agent=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                                              "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"))
        ctx.add_cookies(cookies)
        for pg in args.pages:
            posts, seen = discover_posts(ctx, pg, args.start, args.end, args.max_scrolls, args.pause_ms)
            posts = posts[: args.max_posts_per_page]
            got_page = 0
            for d in posts:
                cs = scrape_post_comments(ctx, d["url"], args.wait_ms, args.expand_rounds)
                for c in cs:
                    rows.append({"source": "facebook", "platform": "facebook", "page_or_query": pg,
                                 "post_url": d["url"], "post_date": d["date"], "post_text": d["text"],
                                 "comment_author": c["author"], "comment_text": c["text"],
                                 "comment_likes": c["likes"], "comment_date": c["date"]})
                got_page += len(cs)
                print(f"  [{pg}] {d['url'][-26:]} -> {len(cs)} comment", flush=True)
            coverage.append({"page": pg, "posts_seen": seen, "posts_scraped": len(posts), "comments": got_page})
            print(f"[{pg}] total {got_page} comment tu {len(posts)} post (seen {seen})", flush=True)
        ctx.close()
        browser.close()

    with args.out.open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    args.out.with_name(args.out.stem + "_coverage.json").write_text(
        json.dumps({"window": [args.start.isoformat(), args.end.isoformat()],
                    "pages": coverage, "total": len(rows),
                    "scraped_at": dt.datetime.now(TZ).isoformat()}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    print(f"\nTONG COMMENT FB: {len(rows)}")
    print(f"CSV: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
