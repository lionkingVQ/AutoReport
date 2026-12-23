"""Extractor HeyKorea tu FEED GraphQL (nguon dang tin): moi bai -> url, date, text day du,
reactions (tong top_reactions), comment_count (total_count), shares (i18n_share_count).

Permalink React bi nhieu boi comment GHIM quang cao giong nhau moi bai -> KHONG dung.
Feed node lien ket text<->post_id, va feedback id base64 giai ma ra post_id.

Chay: python scripts/scrape_heykorea_feed.py --target 100
"""
from __future__ import annotations
import argparse, base64, csv, datetime as dt, json, re, sys
from pathlib import Path
from typing import Any
import scrape_facebook_comments as fb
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
FIELDS = ["post_id", "post_url", "post_date", "post_text", "reactions", "comments_count", "shares"]


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", (t or "")).strip()


def decode_post_id(fid: str) -> str:
    try:
        dec = base64.b64decode(fid + "===").decode("utf-8", "replace")
    except Exception:
        return ""
    m = re.search(r"feedback:(\d+)", dec)
    if m:
        return m.group(1)
    # dang UzpfS...: S:<uid>:<postid>:<postid>
    m = re.search(r":(\d{6,}):(\d{6,})$", dec)
    return m.group(2) if m else ""


def sum_top_reactions(node: dict) -> int | None:
    tr = node.get("top_reactions")
    if isinstance(tr, dict) and isinstance(tr.get("edges"), list):
        total = 0
        ok = False
        for e in tr["edges"]:
            rc = e.get("reaction_count") if isinstance(e, dict) else None
            if isinstance(rc, int):
                total += rc; ok = True
        if ok:
            return total
    return None


def deep_find_share(node: Any) -> int | None:
    """Tim i18n_share_count/share_count trong subtree feedback."""
    found = []
    def walk(o):
        if isinstance(o, dict):
            for k in ("i18n_share_count", "share_count"):
                v = o.get(k)
                if isinstance(v, int):
                    found.append(v)
                elif isinstance(v, str) and v.isdigit():
                    found.append(int(v))
                elif isinstance(v, dict) and isinstance(v.get("count"), int):
                    found.append(v["count"])
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(node)
    return max(found) if found else None


def collect(obj: Any, texts: dict, meta: dict, feeds: dict) -> None:
    if isinstance(obj, dict):
        # message text node co post_id numeric
        msg = obj.get("message")
        pid = obj.get("post_id")
        if isinstance(msg, dict) and isinstance(msg.get("text"), str) and isinstance(pid, str) and pid.isdigit():
            t = msg["text"]
            if len(t) > len(texts.get(pid, "")):
                texts[pid] = t
        # meta node: url + creation_time + post_id
        url = obj.get("wwwURL") or obj.get("url") or obj.get("permalink_url")
        ct = obj.get("creation_time")
        if isinstance(url, str) and "facebook.com" in url and re.search(r"/(posts|videos|reel|permalink|story)", url):
            p2 = obj.get("post_id")
            if isinstance(p2, str) and p2.isdigit():
                m = meta.setdefault(p2, {})
                m.setdefault("url", url.split("?")[0])
                if isinstance(ct, int) and 1_600_000_000 < ct < 2_100_000_000:
                    m["ts"] = ct
        # feedback node: comment total + reactions + share + decodable id
        if "comment_rendering_instance" in obj and isinstance(obj.get("id"), str):
            fpid = decode_post_id(obj["id"])
            if fpid:
                f = feeds.setdefault(fpid, {})
                cri = obj.get("comment_rendering_instance")
                if isinstance(cri, dict):
                    c = (cri.get("comments") or {}).get("total_count")
                    if isinstance(c, int):
                        f["comments"] = c
                if obj.get("url") and "url" not in f:
                    f["url"] = obj["url"].split("?")[0]
                ufi = obj.get("comet_ufi_summary_and_actions_renderer")
                fbk = ufi.get("feedback") if isinstance(ufi, dict) else None
                if isinstance(fbk, dict):
                    r = sum_top_reactions(fbk)
                    if r is not None:
                        f["reactions"] = max(r, f.get("reactions", 0))
                    sh = deep_find_share(fbk)
                    if sh is not None:
                        f["shares"] = max(sh, f.get("shares", 0))
                sh2 = deep_find_share(obj)
                if sh2 is not None:
                    f["shares"] = max(sh2, f.get("shares", 0))
        for v in obj.values():
            collect(v, texts, meta, feeds)
    elif isinstance(obj, list):
        for v in obj:
            collect(v, texts, meta, feeds)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--target", type=int, default=100)
    ap.add_argument("--max-scrolls", type=int, default=120)
    ap.add_argument("--pause-ms", type=int, default=2200)
    ap.add_argument("--browser", type=Path)
    ap.add_argument("--headful", action="store_true")
    args = ap.parse_args()

    texts: dict[str, str] = {}
    meta: dict[str, dict] = {}
    feeds: dict[str, dict] = {}

    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=not args.headful, executable_path=str(fb.find_chrome(args.browser)),
                               args=["--disable-blink-features=AutomationControlled", "--no-first-run"])
        ctx = b.new_context(locale="vi-VN", viewport={"width": 1300, "height": 1100},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36")
        ctx.add_cookies(load_cookies(COOKIES))
        page = ctx.new_page()

        def on_resp(resp):
            try:
                if "/graphql" in resp.url:
                    t = resp.text().lstrip().removeprefix("for (;;);")
                    for line in t.splitlines():
                        line = line.strip()
                        if line.startswith("{"):
                            try:
                                collect(json.loads(line), texts, meta, feeds)
                            except json.JSONDecodeError:
                                pass
            except Exception:
                pass
        page.on("response", on_resp)
        page.goto("https://www.facebook.com/heykorea.kr", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(4000)
        stable = 0
        for _ in range(args.max_scrolls):
            before = len(meta)
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            page.wait_for_timeout(args.pause_ms)
            enough = sum(1 for p in meta if p in texts or p in feeds)
            if enough >= args.target:
                break
            if len(meta) == before:
                stable += 1
                page.mouse.wheel(0, 4000)
                page.wait_for_timeout(800)
                if stable >= 6:
                    break
            else:
                stable = 0
        ctx.close(); b.close()

    # merge keyed by post_id
    rows = []
    ids = set(meta) | set(texts) | set(feeds)
    for pid in ids:
        m = meta.get(pid, {}); f = feeds.get(pid, {})
        url = m.get("url") or f.get("url") or f"https://www.facebook.com/heykorea.kr/posts/{pid}"
        ts = m.get("ts")
        date = dt.datetime.fromtimestamp(ts, TZ).date().isoformat() if ts else ""
        rows.append({"post_id": pid, "post_url": url, "post_date": date,
                     "post_text": norm(texts.get(pid, "")),
                     "reactions": f.get("reactions"), "comments_count": f.get("comments"),
                     "shares": f.get("shares")})
    # keep rows that have text or engagement; sort by date desc; cap target
    rows = [r for r in rows if r["post_text"] or r["reactions"] is not None or r["comments_count"] is not None]
    rows.sort(key=lambda r: r["post_date"] or "", reverse=True)
    rows = rows[: args.target]

    OUTDIR.mkdir(parents=True, exist_ok=True)
    posts_path = OUTDIR / "heykorea_100posts.csv"
    with posts_path.open("w", encoding="utf-8-sig", newline="") as h:
        w = csv.DictWriter(h, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)
    def s(k): return sum(r[k] for r in rows if isinstance(r[k], int))
    cov = {"posts": len(rows), "with_text": sum(1 for r in rows if r["post_text"]),
           "with_reactions": sum(1 for r in rows if isinstance(r["reactions"], int)),
           "with_comments": sum(1 for r in rows if isinstance(r["comments_count"], int)),
           "with_shares": sum(1 for r in rows if isinstance(r["shares"], int)),
           "sum_reactions": s("reactions"), "sum_comments": s("comments_count"), "sum_shares": s("shares"),
           "scraped_at": dt.datetime.now(TZ).isoformat()}
    (OUTDIR / "heykorea_100posts_feedcoverage.json").write_text(
        json.dumps(cov, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(cov, ensure_ascii=False))
    # sanity sample
    for r in rows[:6]:
        print(f"  {r['post_id']} react={r['reactions']} cmt={r['comments_count']} share={r['shares']} txt={len(r['post_text'])} | {r['post_text'][:55]}")
    print(f"OUT: {posts_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
