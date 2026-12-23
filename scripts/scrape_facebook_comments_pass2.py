"""PASS 2: scrape sâu comment public của 6 bài Facebook JLPT giá trị cao.

Không dùng đăng nhập/cookie/token. Mỗi bài có deadline riêng; kết quả được append,
flush và fsync ngay khi bài đó hoàn tất để một lần chạy bị ngắt không làm mất các
bài đã xong.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import os
import random
import re
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import scrape_facebook_comments as pass1


ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
DEFAULT_OUTPUT = COMMENTS_DIR / "jlpt_comments_pass2.csv"
DEFAULT_REPORT = COMMENTS_DIR / "pass2_report.md"
FIELDS = list(pass1.Comment.__dataclass_fields__)


@dataclass(frozen=True)
class Target:
    post: pass1.Post
    announced_count: int


TARGETS = [
    Target(pass1.Post("Mazii Việt Nam", "122133894260818981", "https://www.facebook.com/122113911560818981/posts/122133894260818981", "2025-08-25", "bé 11 tuổi N3 manten"), 904),
    Target(pass1.Post("Mazii", "1212870417524346", "https://www.facebook.com/1115234413954614/posts/1212870417524346", "2025-08-24", "nhả vía đỗ đạt"), 154),
    Target(pass1.Post("Mazii", "1213283377483050", "https://www.facebook.com/1115234413954614/posts/1213283377483050", "2025-08-25", "ông Tám 89/180"), 137),
    Target(pass1.Post("Mazii", "1211944040950317", "https://www.facebook.com/1115234413954614/posts/1211944040950317", "2025-08-23", "nhả vía khoe điểm minigame"), 52),
    Target(pass1.Post("Mazii", "1212861694191885", "https://www.facebook.com/1115234413954614/posts/1212861694191885", "2025-08-24", "đỗ chưa nhỉ flex điểm"), 30),
    Target(pass1.Post("Mazii", "1213389334139121", "https://www.facebook.com/1115234413954614/posts/1213389334139121", "2025-08-25", "em bé lớp 3 9 tuổi N4"), 66),
]


EXPAND_RE = re.compile(
    r"(?:"
    r"view\s+(?:more|previous|\d+\s+more).*comments?|"
    r"view\s+(?:more|previous|\d+\s+more).*repl(?:y|ies)|"
    r"\d+\s+(?:more\s+)?repl(?:y|ies)|"
    r"xem\s+(?:thêm|các|\d+).*bình\s*luận|"
    r"xem\s+(?:thêm|các|\d+).*(?:phản\s*hồi|câu\s*trả\s*lời)|"
    r"\d+\s+(?:phản\s*hồi|câu\s*trả\s*lời)"
    r")",
    re.IGNORECASE,
)
SEE_MORE_RE = re.compile(r"^(?:See more|Xem thêm)$", re.IGNORECASE)
SORT_RE = re.compile(
    r"^(?:Most relevant|Newest|All comments|Phù hợp nhất|Mới nhất|Tất cả bình luận)",
    re.IGNORECASE,
)
ALL_COMMENTS_RE = re.compile(r"^(?:All comments|Tất cả bình luận)", re.IGNORECASE)


@dataclass
class RunResult:
    target: Target
    comments: list[pass1.Comment]
    elapsed_seconds: float
    reason: str
    expand_clicks: int
    stopped_cycles: int


def normalize_key(name: str, text: str) -> tuple[str, str]:
    return (pass1.normalize_text(name).casefold(), pass1.normalize_text(text).casefold())


def ensure_output(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.stat().st_size:
        return
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        csv.DictWriter(handle, fieldnames=FIELDS).writeheader()
        handle.flush()
        os.fsync(handle.fileno())


def existing_keys(path: Path) -> set[tuple[str, str, str]]:
    if not path.exists() or not path.stat().st_size:
        return set()
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return {
            (row["post_id"], *normalize_key(row["commenter_name"], row["comment_text"]))
            for row in csv.DictReader(handle)
        }


def append_post(path: Path, comments: list[pass1.Comment], seen: set[tuple[str, str, str]]) -> int:
    unique: list[pass1.Comment] = []
    batch_seen: set[tuple[str, str, str]] = set()
    for comment in comments:
        key = (comment.post_id, *normalize_key(comment.commenter_name, comment.comment_text))
        if key in seen or key in batch_seen:
            continue
        batch_seen.add(key)
        unique.append(comment)
    with path.open("a", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        for comment in unique:
            writer.writerow(asdict(comment))
        handle.flush()
        os.fsync(handle.fileno())
    seen.update(batch_seen)
    return len(unique)


def collect(page: Any, post: pass1.Post, found: dict[tuple[str, str], pass1.Comment]) -> None:
    """Thu DOM hiện có rồi de-dup bắt buộc theo (name, text)."""
    temporary: dict[str, pass1.Comment] = {}
    pass1.collect_visible(page, post, temporary)
    for comment in temporary.values():
        found.setdefault(normalize_key(comment.commenter_name, comment.comment_text), comment)


def dismiss_overlays(page: Any) -> None:
    # Chỉ đóng đúng login prompt. Nút `Close` chung có thể là nút đóng chính
    # comment dialog của post và sẽ làm mất toàn bộ comment đã render.
    pass1.dismiss_public_login_prompt(page)


def select_all_comments(page: Any, deadline: float) -> bool:
    buttons = page.get_by_role("button", name=SORT_RE)
    for index in range(buttons.count()):
        if time.monotonic() >= deadline:
            return False
        try:
            button = buttons.nth(index)
            if not button.is_visible():
                continue
            text = pass1.normalize_text(button.inner_text(timeout=700))
            if ALL_COMMENTS_RE.search(text):
                return True
            button.click(timeout=2_500)
            page.wait_for_timeout(500)
            items = page.get_by_role("menuitem", name=ALL_COMMENTS_RE)
            for item_index in range(items.count()):
                item = items.nth(item_index)
                if item.is_visible():
                    item.click(timeout=2_500)
                    page.wait_for_timeout(1_500)
                    return True
        except Exception:
            continue
    return False


def click_one_expand(page: Any, deadline: float, rng: random.Random) -> bool:
    """Click một nút comment/reply đang hiện; lần sau re-query để tránh stale DOM."""
    buttons = page.get_by_role("button")
    for index in range(buttons.count()):
        if time.monotonic() >= deadline:
            return False
        try:
            button = buttons.nth(index)
            if not button.is_visible():
                continue
            label = pass1.normalize_text(button.inner_text(timeout=350))
            if not label or not EXPAND_RE.search(label):
                continue
            button.scroll_into_view_if_needed(timeout=1_000)
            button.click(timeout=2_500)
            page.wait_for_timeout(rng.randint(350, 750))
            dismiss_overlays(page)
            return True
        except Exception:
            continue
    return False


def expand_truncated_text(page: Any, deadline: float, rng: random.Random) -> None:
    for _ in range(40):
        if time.monotonic() >= deadline:
            return
        buttons = page.get_by_role("button", name=SEE_MORE_RE)
        target = None
        for index in range(buttons.count()):
            try:
                if buttons.nth(index).is_visible():
                    target = buttons.nth(index)
                    break
            except Exception:
                continue
        if target is None:
            return
        try:
            target.click(timeout=1_500)
            page.wait_for_timeout(rng.randint(100, 250))
        except Exception:
            return


def scrape_target(context: Any, target: Target, cap_seconds: int, seed: int) -> RunResult:
    started = time.monotonic()
    deadline = started + cap_seconds
    page = context.new_page()
    page.set_default_timeout(2_500)
    found: dict[tuple[str, str], pass1.Comment] = {}
    clicks = 0
    stagnant = 0
    reason = "count stopped growing for 3 consecutive tries"
    rng = random.Random(seed)
    try:
        page.goto(target.post.post_url, wait_until="domcontentloaded", timeout=min(45_000, cap_seconds * 1_000))
        page.wait_for_timeout(min(5_000, max(0, int((deadline - time.monotonic()) * 1_000))))
        dismiss_overlays(page)
        pass1.open_comment_dialog(page)
        select_all_comments(page, deadline)
        collect(page, target.post, found)

        while time.monotonic() < deadline and stagnant < 3:
            before = len(found)
            clicked = click_one_expand(page, deadline, rng)
            if not clicked:
                # Cuộn chậm xuống cuối để Facebook render nút/comment chưa có trong viewport.
                page.mouse.wheel(0, rng.randint(1_500, 3_000))
                page.wait_for_timeout(rng.randint(500, 900))
            else:
                clicks += 1
            collect(page, target.post, found)
            if len(found) > before:
                stagnant = 0
            else:
                stagnant += 1

        if time.monotonic() >= deadline:
            reason = f"hard cap {cap_seconds}s reached"
        expand_truncated_text(page, deadline, rng)
        collect(page, target.post, found)
    except Exception as exc:
        reason = f"browser error: {type(exc).__name__}: {pass1.normalize_text(str(exc))[:180]}"
        try:
            collect(page, target.post, found)
        except Exception:
            pass
    finally:
        page.close()
    return RunResult(target, list(found.values()), time.monotonic() - started, reason, clicks, stagnant)


def write_report(path: Path, results: list[RunResult], added_by_post: dict[str, int], total_added: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Facebook comments PASS 2 — public/no login",
        "",
        f"- Thời điểm chạy: {dt.datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- Tổng comment thêm vào CSV: **{total_added}**",
        "- De-dup: `(commenter_name, comment_text)` trong từng post.",
        "",
        "## Kết quả theo URL",
        "",
    ]
    for result in results:
        target = result.target
        got = len(result.comments)
        added = added_by_post[target.post.post_id]
        lines.append(
            f"- {target.post.post_url} — got **{got} of {target.announced_count} announced**; "
            f"added {added}; {result.elapsed_seconds:.1f}s; {result.reason}; expand clicks={result.expand_clicks}."
        )
    lines.extend(["", f"**Total comments added: {total_added}.**", ""])
    path.write_text("\n".join(lines), encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--browser", type=Path)
    parser.add_argument("--cap-seconds", type=int, default=175)
    parser.add_argument("--post-id", action="append", help="Chạy một/vài post cụ thể để resume/debug")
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
    ensure_output(args.output)
    seen = existing_keys(args.output)
    browser_path = pass1.find_chrome(args.browser)
    results: list[RunResult] = []
    added_by_post: dict[str, int] = {}
    total_added = 0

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
            added = append_post(args.output, result.comments, seen)
            added_by_post[target.post.post_id] = added
            total_added += added
            print(f"{target.post.post_id} → got {len(result.comments)} comments", flush=True)
        context.close()
        browser.close()

    write_report(args.report, results, added_by_post, total_added)
    print(f"TOTAL → added {total_added} comments", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
