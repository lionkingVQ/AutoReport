"""PASS 3: scrape public Facebook comments around the Jan 2026 JLPT results window.

No login, cookie, or token is used. Each post has its own deadline. Comments are
appended, flushed, and fsynced immediately after every post so a stopped run can
be resumed without losing completed work.
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import random
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import scrape_facebook_comments as pass1
import scrape_facebook_comments_pass2 as pass2


ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
DEFAULT_OUTPUT = COMMENTS_DIR / "jlpt_comments_jan2026.csv"
DEFAULT_CAPTIONS = COMMENTS_DIR / "jan2026_captions.md"
DEFAULT_REPORT = COMMENTS_DIR / "jan2026_report.md"


TARGETS = [
    pass2.Target(pass1.Post("Mazii", "1338836498261070", "https://www.facebook.com/1115234413954614/posts/1338836498261070", "2026-01-24", "u.jlpt inspire"), 210),
    pass2.Target(pass1.Post("Mazii", "1344508477693872", "https://www.facebook.com/1115234413954614/posts/1344508477693872", "2026-01-30", "f.troll jlpt"), 123),
    pass2.Target(pass1.Post("Mazii", "1343391534472233", "https://www.facebook.com/1115234413954614/posts/1343391534472233", "2026-01-29", "u.jlpt inspire"), 85),
    pass2.Target(pass1.Post("Mazii", "1343752061102847", "https://www.facebook.com/1115234413954614/posts/1343752061102847", "2026-01-29", "u.jlpt inspire"), 58),
    pass2.Target(pass1.Post("Mazii", "1343881134423273", "https://www.facebook.com/1115234413954614/posts/1343881134423273", "2026-01-29", "u.jlpt thông tin"), 41),
    pass2.Target(pass1.Post("Mazii", "1340650581412995", "https://www.facebook.com/1115234413954614/posts/1340650581412995", "2026-01-26", "u.jlpt inspire"), 37),
    pass2.Target(pass1.Post("Mazii", "1343919257752794", "https://www.facebook.com/1115234413954614/posts/1343919257752794", "2026-01-29", "e.minigame"), 33),
    pass2.Target(pass1.Post("Mazii", "1337519071726146", "https://www.facebook.com/1115234413954614/posts/1337519071726146", "2026-01-22", "f.troll jlpt"), 31),
    pass2.Target(pass1.Post("Mazii", "1344234537721266", "https://www.facebook.com/1115234413954614/posts/1344234537721266", "2026-01-30", "u.jlpt thông tin"), 28),
    pass2.Target(pass1.Post("Mazii", "1343356964475690", "https://www.facebook.com/1115234413954614/posts/1343356964475690", "2026-01-29", "u.jlpt inspire"), 26),
    pass2.Target(pass1.Post("Mazii", "1341951017949618", "https://www.facebook.com/1115234413954614/posts/1341951017949618", "2026-01-27", "f.troll jlpt"), 25),
    pass2.Target(pass1.Post("Mazii", "1343913841086669", "https://www.facebook.com/1115234413954614/posts/1343913841086669", "2026-01-29", "u.jlpt inspire"), 25),
    pass2.Target(pass1.Post("Mazii", "1336335841844469", "https://www.facebook.com/1115234413954614/posts/1336335841844469", "2026-01-21", "u.jlpt thông tin"), 23),
    pass2.Target(pass1.Post("Mazii", "1341761911301862", "https://www.facebook.com/1115234413954614/posts/1341761911301862", "2026-01-27", "u.jlpt inspire"), 20),
    pass2.Target(pass1.Post("Mazii", "1343450571132996", "https://www.facebook.com/1115234413954614/posts/1343450571132996", "2026-01-29", "u.jlpt inspire"), 19),
    pass2.Target(pass1.Post("Mazii", "1342676917877028", "https://www.facebook.com/1115234413954614/posts/1342676917877028", "2026-01-28", "u.jlpt thông tin"), 16),
    pass2.Target(pass1.Post("Mazii Việt Nam", "122150854094818981", "https://www.facebook.com/122113911560818981/posts/122150854094818981", "2026-01-29", "Mazii Việt Nam"), 6),
]


@dataclass
class Result:
    target: pass2.Target
    comments: list[pass1.Comment]
    caption: str
    elapsed_seconds: float
    reason: str
    expand_clicks: int


def extract_caption(page: Any) -> str:
    """Prefer the public OG description; fall back to the first post message."""
    try:
        value = page.locator('meta[property="og:description"]').get_attribute("content", timeout=2_000)
        if value := pass1.normalize_text(value or ""):
            return value
    except Exception:
        pass
    try:
        candidates = page.locator('[role="article"] [data-ad-preview="message"], [role="article"] [dir="auto"]')
        texts = candidates.evaluate_all(
            "els => els.filter(e => e.offsetWidth || e.offsetHeight || e.getClientRects().length)"
            ".map(e => e.innerText || '').filter(Boolean)"
        )
        return max((pass1.normalize_text(text) for text in texts), key=len, default="")
    except Exception:
        return ""


def scrape_target(context: Any, target: pass2.Target, cap_seconds: int, seed: int) -> Result:
    started = time.monotonic()
    deadline = started + cap_seconds
    page = context.new_page()
    page.set_default_timeout(2_500)
    found: dict[tuple[str, str], pass1.Comment] = {}
    caption = ""
    clicks = 0
    stagnant = 0
    reason = "count stopped growing for 3 consecutive tries"
    rng = random.Random(seed)
    try:
        page.goto(target.post.post_url, wait_until="domcontentloaded", timeout=min(45_000, cap_seconds * 1_000))
        page.wait_for_timeout(min(5_000, max(0, int((deadline - time.monotonic()) * 1_000))))
        pass2.dismiss_overlays(page)
        caption = extract_caption(page)
        pass1.open_comment_dialog(page)
        pass2.select_all_comments(page, deadline)
        pass2.collect(page, target.post, found)

        while time.monotonic() < deadline and stagnant < 3:
            before = len(found)
            clicked = pass2.click_one_expand(page, deadline, rng)
            if clicked:
                clicks += 1
            else:
                page.mouse.wheel(0, rng.randint(1_500, 3_000))
                page.wait_for_timeout(rng.randint(500, 900))
            pass2.collect(page, target.post, found)
            stagnant = 0 if len(found) > before else stagnant + 1

        if time.monotonic() >= deadline:
            reason = f"hard cap {cap_seconds}s reached"
        pass2.expand_truncated_text(page, deadline, rng)
        pass2.collect(page, target.post, found)
        if not found:
            body = pass1.normalize_text(page.locator("body").inner_text(timeout=2_500))
            if "this content isn't available" in body.casefold():
                reason = "blocked: Facebook displayed `This content isn't available` on public/no-login surface"
    except Exception as exc:
        reason = f"browser error: {type(exc).__name__}: {pass1.normalize_text(str(exc))[:180]}"
        try:
            if not caption:
                caption = extract_caption(page)
            pass2.collect(page, target.post, found)
        except Exception:
            pass
    finally:
        page.close()
    return Result(target, list(found.values()), caption, time.monotonic() - started, reason, clicks)


def atomic_write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def write_captions(path: Path, results: list[Result]) -> None:
    lines = ["# Facebook post captions — JAN 2026 JLPT window", ""]
    for result in results:
        post = result.target.post
        lines.extend([
            f"## {post.post_id}", "",
            f"- URL: {post.post_url}",
            f"- Page: {post.page}",
            f"- Post date: {post.post_date}",
            f"- Topic: {post.post_topic}", "",
            result.caption or "_[Caption unavailable on the public page]_", "",
        ])
    atomic_write(path, "\n".join(lines))


def append_caption(path: Path, result: Result) -> None:
    """Persist one caption block without replacing blocks from an earlier resume run."""
    path.parent.mkdir(parents=True, exist_ok=True)
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    marker = f"## {result.target.post.post_id}"
    if marker in existing:
        return
    if not existing:
        existing = "# Facebook post captions — JAN 2026 JLPT window\n\n"
    post = result.target.post
    block = "\n".join([
        marker, "",
        f"- URL: {post.post_url}",
        f"- Page: {post.page}",
        f"- Post date: {post.post_date}",
        f"- Topic: {post.post_topic}", "",
        result.caption or "_[Caption unavailable on the public page]_", "", "",
    ])
    atomic_write(path, existing.rstrip() + "\n\n" + block)


def csv_counts(path: Path) -> dict[str, int]:
    import csv

    counts: dict[str, int] = {}
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            post_id = row.get("post_id", "")
            counts[post_id] = counts.get(post_id, 0) + 1
    return counts


def write_report(path: Path, results: list[Result], output: Path) -> None:
    counts = csv_counts(output)
    total = sum(counts.values())
    lines = [
        "# Facebook comments JAN 2026 — public/no login", "",
        f"- Thời điểm cập nhật: {dt.datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- Đã xử lý: **{len(results)} of {len(TARGETS)} URLs**",
        f"- Tổng comment hiện có trong CSV: **{total}**",
        "- De-dup: `(post_id, commenter_name, comment_text)`.", "",
        "## Kết quả theo URL", "",
    ]
    for result in results:
        target = result.target
        got = counts.get(target.post.post_id, 0)
        lines.append(
            f"- {target.post.post_url} — got **{got} of {target.announced_count} announced**; "
            f"{result.elapsed_seconds:.1f}s; {result.reason}; expand clicks={result.expand_clicks}."
        )
    lines.extend(["", f"**Total comments scraped: {total}.**", ""])
    atomic_write(path, "\n".join(lines))


def append_report_result(path: Path, result: Result, output: Path) -> None:
    """Upsert a per-post result and recompute totals across resume invocations."""
    counts = csv_counts(output)
    old_lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    result_lines = [line for line in old_lines if line.startswith("- https://www.facebook.com/")]
    post = result.target.post
    prefix = f"- {post.post_url} —"
    result_lines = [line for line in result_lines if not line.startswith(prefix)]
    result_lines.append(
        f"{prefix} got **{counts.get(post.post_id, 0)} of {result.target.announced_count} announced**; "
        f"{result.elapsed_seconds:.1f}s; {result.reason}; expand clicks={result.expand_clicks}."
    )
    order = {target.post.post_url: index for index, target in enumerate(TARGETS)}
    result_lines.sort(key=lambda line: next((rank for url, rank in order.items() if line.startswith(f"- {url} —")), 999))
    total = sum(counts.values())
    lines = [
        "# Facebook comments JAN 2026 — public/no login", "",
        f"- Thời điểm cập nhật: {dt.datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- Đã xử lý: **{len(result_lines)} of {len(TARGETS)} URLs**",
        f"- Tổng comment hiện có trong CSV: **{total}**",
        "- De-dup: `(post_id, commenter_name, comment_text)`.", "",
        "## Kết quả theo URL", "",
        *result_lines, "", f"**Total comments scraped: {total}.**", "",
    ]
    atomic_write(path, "\n".join(lines))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--captions", type=Path, default=DEFAULT_CAPTIONS)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--browser", type=Path)
    parser.add_argument("--cap-seconds", type=int, default=175)
    parser.add_argument("--post-id", action="append", help="Run only these post IDs (repeatable).")
    parser.add_argument("--headful", action="store_true")
    return parser.parse_args()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    args = parse_args()
    targets = TARGETS
    if args.post_id:
        wanted = set(args.post_id)
        targets = [target for target in targets if target.post.post_id in wanted]
    pass2.ensure_output(args.output)
    seen = pass2.existing_keys(args.output)
    browser_path = pass1.find_chrome(args.browser)
    results: list[Result] = []

    from playwright.sync_api import sync_playwright

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=not args.headful,
            executable_path=str(browser_path),
            args=["--disable-background-networking", "--no-first-run", "--no-default-browser-check"],
        )
        context = browser.new_context(
            locale="en-GB",
            viewport={"width": 1280, "height": 1000},
            user_agent=("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"),
        )
        for index, target in enumerate(targets):
            result = scrape_target(context, target, args.cap_seconds, seed=20260813 + index)
            results.append(result)
            pass2.append_post(args.output, result.comments, seen)
            append_caption(args.captions, result)
            append_report_result(args.report, result, args.output)
            print(f"{target.post.post_id} → got {len(result.comments)} comments", flush=True)
        context.close()
        browser.close()

    print(f"TOTAL → {sum(csv_counts(args.output).values())} comments", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
