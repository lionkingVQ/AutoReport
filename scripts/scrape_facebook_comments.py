"""Thu thập bình luận công khai từ danh sách bài Facebook cho corpus nghiên cứu.

Script ưu tiên các bề mặt web công khai và không vượt qua đăng nhập/CAPTCHA.
Chạy ``python scripts/scrape_facebook_comments.py --help`` để xem CLI.
"""

from __future__ import annotations

import argparse
import csv
import html
import json
import re
import datetime as dt
import os
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, build_opener


ROOT = Path(__file__).resolve().parents[1]
import product  # noqa: E402 — đường dẫn theo sản phẩm: chạy với PROJECT_CODE=<MÃ>
COMMENTS_DIR = product.raw_dir("Social Data", "research_comments")  # products/<MÃ>/Raw Data/Social Data/research_comments
DEFAULT_OUT = COMMENTS_DIR / "jlpt_comments_raw.csv"
DEFAULT_REPORT = COMMENTS_DIR / "scrape_report.md"
DEFAULT_EVIDENCE = ROOT / "tmp/facebook_comments_evidence"

POSTS = [
    # page, id, date, topic
    ("Mazii", "1115234413954614", "1214466947364693", "2025-08-26", "avatar nhóm bạn sau biết điểm"),
    ("Mazii", "1115234413954614", "1213218177489570", "2025-08-25", "phi tần tranh sủng xem điểm"),
    ("Mazii", "1115234413954614", "1213389334139121", "2025-08-25", "em bé lớp 3 9 tuổi N4"),
    ("Mazii", "1115234413954614", "1213412820803439", "2025-08-25", "phim Nhật rơi nước mắt"),
    ("Mazii", "1115234413954614", "1213544714123583", "2025-08-25", "Mazii giúp mình đỗ N2 (testimonial)"),
    ("Mazii", "1115234413954614", "1213574860787235", "2025-08-25", "đổi luật minigame"),
    ("Mazii", "1115234413954614", "1213610474117007", "2025-08-25", "chuỗi tình bạn cùng đỗ"),
    ("Mazii", "1115234413954614", "1213639184114136", "2025-08-25", "điểm nào cũng là điểm đỗ"),
    ("Mazii", "1115234413954614", "1212876430857078", "2025-08-25", "đỗ tổng nhưng liệt 1 kỹ năng"),
    ("Mazii", "1115234413954614", "1213204160824305", "2025-08-25", "chỗ này để flex điểm"),
    ("Mazii", "1115234413954614", "1213283377483050", "2025-08-25", "ông Tám 89/180 (meme)"),
    ("Mazii", "1115234413954614", "1213445877466800", "2025-08-25", "nhẹ lòng nặng tiền thi lại"),
    ("Mazii", "1115234413954614", "1213690410775680", "2025-08-25", "bão não nihongo"),
    ("Mazii", "1115234413954614", "1212795967531791", "2025-08-24", "nhả vía sale"),
    ("Mazii", "1115234413954614", "1212870417524346", "2025-08-24", "nhả vía đỗ đạt"),
    ("Mazii", "1115234413954614", "1212897440854977", "2025-08-24", "manten thi thử thi thật"),
    ("Mazii", "1115234413954614", "1212861694191885", "2025-08-24", "đỗ chưa nhỉ flex điểm"),
    ("Mazii", "1115234413954614", "1211622074315847", "2025-08-23", "người không đi thi là chiến thắng"),
    ("Mazii", "1115234413954614", "1211748747636513", "2025-08-23", "mega livestream báo điểm"),
    ("Mazii", "1115234413954614", "1211944040950317", "2025-08-23", "nhả vía khoe điểm minigame"),
    ("Mazii", "1115234413954614", "1210664471078274", "2025-08-22", "manifest cầu may"),
    ("Mazii", "1115234413954614", "1211068567704531", "2025-08-22", "cách tra cứu điểm"),
    ("Mazii", "1115234413954614", "1210281354449919", "2025-08-21", "sắp công chiếu (teaser)"),
    ("Mazii", "1115234413954614", "1209138601230861", "2025-08-20", "chưa chắc đọc đúng từ"),
    ("Mazii Việt Nam", "122113911560818981", "122133894260818981", "2025-08-25", "bé 11 tuổi N3 manten"),
    ("Mazii Việt Nam", "122113911560818981", "122133918176818981", "2025-08-25", "khoe điểm nhận quà"),
    ("Mazii Việt Nam", "122113911560818981", "122133870482818981", "2025-08-25", "flex điểm"),
    ("Mazii Việt Nam", "122113911560818981", "122133799754818981", "2025-08-24", "livestream hóng điểm"),
    ("Mazii Việt Nam", "122113911560818981", "122133734042818981", "2025-08-24", "Sơn Tùng khoe điểm"),
    ("Mazii Việt Nam", "122113911560818981", "122133805964818981", "2025-08-24", "nhả vía manten"),
    ("Mazii Việt Nam", "122113911560818981", "122133786656818981", "2025-08-24", "còn 12h công bố điểm"),
    ("Mazii Việt Nam", "122113911560818981", "122133493418818981", "2025-08-22", "tương truyền điểm cao"),
    ("Mazii Việt Nam", "122113911560818981", "122133373136818981", "2025-08-21", "team haha/sad/heart"),
]

EXTRA_POSTS = [
    ("Group JLPT", "2518027005231790", "https://www.facebook.com/groups/1322191701481999/posts/2518027005231790/", "2025-08-25", "group JLPT: tự học N4 6 tháng"),
    ("Group Không Giỏi Tiếng Nhật Xóa Group", "3333671506783893", "https://www.facebook.com/groups/khonggioitiengnhatxoagroup2352021/posts/3333671506783893/", "2025-08-25", "group: tự học N4"),
    ("Public share", "1FeiBhmnix", "https://www.facebook.com/share/p/1FeiBhmnix/", "2025-08-22", "tương truyền điểm cao"),
    ("Public share", "1CKuUHwvYJ", "https://www.facebook.com/share/p/1CKuUHwvYJ/", "2025-08-26", "user khoe điểm cao"),
    ("Public share", "1AJHgHAMPM", "https://www.facebook.com/share/p/1AJHgHAMPM/", "2025-08-25", "user khoe điểm"),
    ("Public share", "19dYC21aQw", "https://www.facebook.com/share/p/19dYC21aQw/", "2025-08-26", "user khoe điểm"),
]


@dataclass(frozen=True)
class Post:
    page: str
    post_id: str
    post_url: str
    post_date: str
    post_topic: str


@dataclass(frozen=True)
class Comment:
    post_id: str
    post_url: str
    page: str
    post_date: str
    post_topic: str
    commenter_name: str
    comment_text: str
    comment_reactions: str
    reply_to: str
    scraped_ok: str = "true"


@dataclass
class PostResult:
    post: Post
    comments: list[Comment]
    advertised_count: int | None
    status: str
    reason: str
    method: str
    title: str = ""
    resolved_url: str = ""
    sort_all_comments: bool = False
    opened_comment_dialog: bool = False
    dismissed_login_prompt: bool = False
    expansion_clicks: int = 0
    fallback_probes: str = ""


def all_posts() -> list[Post]:
    rows = [Post(page, post_id, f"https://www.facebook.com/{owner}/posts/{post_id}", date, topic)
            for page, owner, post_id, date, topic in POSTS]
    rows.extend(Post(*row) for row in EXTRA_POSTS)
    return rows


def normalize_text(value: str) -> str:
    value = html.unescape(value).replace("\u00a0", " ")
    return re.sub(r"\s+", " ", value).strip()


def write_csv(comments: Iterable[Comment], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(Comment.__dataclass_fields__)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for comment in comments:
            writer.writerow(asdict(comment))


def find_chrome(explicit: Path | None) -> Path:
    candidates = [
        explicit,
        Path(os.environ.get("PROGRAMFILES", "")) / "Google/Chrome/Application/chrome.exe",
        Path(os.environ.get("PROGRAMFILES(X86)", "")) / "Microsoft/Edge/Application/msedge.exe",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Google/Chrome/Application/chrome.exe",
    ]
    for candidate in candidates:
        if candidate and candidate.is_file():
            return candidate
    raise FileNotFoundError("Không tìm thấy Chrome/Edge. Truyền đường dẫn bằng --browser.")


EXTRACT_JS = r"""
els => {
  function visible(e) {
    return !!(e.offsetWidth || e.offsetHeight || e.getClientRects().length);
  }
  function textWithEmoji(root) {
    if (!root) return '';
    let out = '';
    function visit(node) {
      if (node.nodeType === Node.TEXT_NODE) { out += node.data; return; }
      if (node.nodeType !== Node.ELEMENT_NODE) return;
      if (node.tagName === 'IMG' && node.getAttribute('alt')) {
        out += node.getAttribute('alt');
        return;
      }
      if (node.tagName === 'BR') out += '\n';
      for (const child of node.childNodes) visit(child);
      if (['DIV', 'P'].includes(node.tagName)) out += '\n';
    }
    visit(root);
    return out;
  }
  return els.filter(visible).map(e => {
    const aria = e.getAttribute('aria-label') || '';
    const content = [...e.querySelectorAll('[lang]')].find(visible) || null;
    const authorSpan = [...e.querySelectorAll('span[dir="auto"]')]
      .find(x => visible(x) && x !== content && (x.innerText || '').trim());
    const urls = [...e.querySelectorAll('a[href]')].map(x => x.href);
    const commentIDs = [];
    const replyIDs = [];
    for (const href of urls) {
      try {
        const u = new URL(href);
        const replyID = u.searchParams.get('reply_comment_id');
        const commentID = u.searchParams.get('comment_id');
        if (replyID) replyIDs.push(replyID);
        if (commentID) commentIDs.push(commentID);
      } catch (_) {}
    }
    const preferredIDs = aria.startsWith('Reply by ') && replyIDs.length ? replyIDs : commentIDs;
    const numericID = [...preferredIDs].reverse().find(x => /^\d+$/.test(x));
    const reactionNode = [...e.querySelectorAll('[aria-label]')].find(x =>
      /\breactions?\b/i.test(x.getAttribute('aria-label') || ''));
    const reactionLabel = reactionNode ? reactionNode.getAttribute('aria-label') : '';
    const reactionMatch = (reactionLabel || '').match(/([\d.,]+(?:[KMB])?)\s+reactions?/i);
    const replyMatch = aria.match(/^Reply by .+? to (.+?)(?:'s|’s) comment\b/i);
    return {
      aria,
      author: authorSpan ? authorSpan.innerText : '',
      text: textWithEmoji(content),
      reactions: reactionMatch ? reactionMatch[1] : '',
      reply_to: replyMatch ? replyMatch[1] : '',
      comment_id: numericID || preferredIDs[0] || ''
    };
  });
}
"""


def advertised_comment_count(page: Any) -> int | None:
    texts = page.locator('[role="button"]').evaluate_all(
        "els => els.filter(e => e.offsetWidth || e.offsetHeight || e.getClientRects().length)"
        ".map(e => (e.innerText || '').replace(/\\s+/g, ' ').trim())"
    )
    counts: list[int] = []
    for text in texts:
        if re.fullmatch(r"No comments?", text, re.I):
            counts.append(0)
            continue
        match = re.fullmatch(r"([\d.,]+)\s+comments?", text, re.I)
        if match:
            counts.append(int(re.sub(r"\D", "", match.group(1))))
    return max(counts) if counts else None


def collect_visible(page: Any, post: Post, found: dict[str, Comment]) -> None:
    # Facebook does not consistently honour the browser ``locale`` for an
    # authenticated session.  In particular, a Vietnamese account currently
    # renders ``Bình luận của`` / ``Phản hồi của`` even when the context asks
    # for en-US.  Keep the English selectors, but also accept the observed VN
    # variants; this is deliberately a DOM-only fallback, not a private API.
    locator = page.locator(
        '[aria-label^="Comment by "], [aria-label^="Reply by "], '
        '[aria-label^="Bình luận của "], [aria-label^="Phản hồi của "]'
    )
    for raw in locator.evaluate_all(EXTRACT_JS):
        name = normalize_text(raw["author"])
        text = normalize_text(raw["text"])
        reply_to = normalize_text(raw["reply_to"])
        if not name:
            aria = raw["aria"]
            match = re.match(
                r"^(?:(?:Comment|Reply) by|(?:Bình luận|Phản hồi) của) (.+?)(?: to .+?)? "
                r"(?:\d+ .+ ago|just now|\d+ .+ trước|vừa xong)$",
                aria,
            )
            name = normalize_text(match.group(1)) if match else ""
        if not name:
            continue
        comment = Comment(
            post_id=post.post_id,
            post_url=post.post_url,
            page=post.page,
            post_date=post.post_date,
            post_topic=post.post_topic,
            commenter_name=name,
            comment_text=text,
            comment_reactions=raw["reactions"],
            reply_to=reply_to,
        )
        stable_id = raw["comment_id"]
        key = f"id:{stable_id}" if stable_id else "text:" + "\x1f".join(
            (name.casefold(), text.casefold(), reply_to.casefold())
        )
        found.setdefault(key, comment)


EXPAND_RE = re.compile(
    r"(?:^View (?:more|previous).*comments?$|^View .*repl(?:y|ies)$|"
    r"^(?:.+ replied\s*·\s*)?\d+\s+repl(?:y|ies)$)", re.I
)


def click_all_comments_sort(page: Any) -> bool:
    try:
        sort_button = page.get_by_role("button", name=re.compile(r"^(?:Most relevant|Newest|All comments)"))
        for index in range(sort_button.count()):
            button = sort_button.nth(index)
            if not button.is_visible():
                continue
            if normalize_text(button.inner_text()).startswith("All comments"):
                return True
            button.click(timeout=5_000)
            page.wait_for_timeout(500)
            items = page.get_by_role("menuitem").filter(has_text=re.compile(r"^All comments"))
            for item_index in range(items.count()):
                item = items.nth(item_index)
                if item.is_visible():
                    item.click(timeout=5_000)
                    page.wait_for_timeout(2_500)
                    return True
    except Exception:
        return False
    return False


def dismiss_public_login_prompt(page: Any) -> bool:
    """Đóng prompt đăng nhập tùy chọn đang che nội dung vốn đã render public."""
    login_prompt = page.get_by_role("button", name="Log in to Facebook", exact=True)
    if not any(login_prompt.nth(i).is_visible() for i in range(login_prompt.count())):
        return False
    close_buttons = page.get_by_role("button", name="Close", exact=True)
    for index in range(close_buttons.count()):
        close = close_buttons.nth(index)
        if close.is_visible():
            try:
                close.click(timeout=5_000)
                page.wait_for_timeout(1_000)
                return True
            except Exception:
                return False
    return False


def open_comment_dialog(page: Any) -> bool:
    """Mở dialog comment cho share/group URL nếu trang chỉ hiện preview."""
    existing_sort = page.get_by_role("button", name=re.compile(r"^(?:Most relevant|Newest|All comments)"))
    if any(existing_sort.nth(i).is_visible() for i in range(existing_sort.count())):
        return False
    buttons = page.get_by_role("button")
    for index in range(buttons.count()):
        try:
            button = buttons.nth(index)
            if not button.is_visible():
                continue
            text = normalize_text(button.inner_text(timeout=500))
            if re.fullmatch(r"[\d.,]+\s+comments?", text, re.I):
                button.click(timeout=6_000)
                page.wait_for_timeout(2_500)
                return True
        except Exception:
            continue
    return False


def expand_comments(page: Any, post: Post, found: dict[str, Comment], max_clicks: int) -> int:
    clicks = 0
    collect_visible(page, post, found)
    while clicks < max_clicks:
        buttons = page.get_by_role("button")
        candidate = None
        for index in range(buttons.count()):
            try:
                button = buttons.nth(index)
                if not button.is_visible():
                    continue
                text = normalize_text(button.inner_text(timeout=500))
                if EXPAND_RE.search(text):
                    candidate = button
                    break
            except Exception:
                continue
        if candidate is None:
            break
        try:
            candidate.click(timeout=6_000)
            clicks += 1
            page.wait_for_timeout(700)
            dismiss_public_login_prompt(page)
            collect_visible(page, post, found)
        except Exception:
            break

    # Mở nội dung comment bị rút gọn. Chỉ click nút đang hiển thị và có đúng nhãn.
    for _ in range(100):
        more = page.get_by_role("button", name=re.compile(r"^See more$", re.I))
        target = next((more.nth(i) for i in range(more.count()) if more.nth(i).is_visible()), None)
        if target is None:
            break
        try:
            target.click(timeout=3_000)
            page.wait_for_timeout(150)
        except Exception:
            break
    collect_visible(page, post, found)
    return clicks


def fallback_http_probes(post: Post, timeout: int = 20) -> str:
    parsed_path = post.post_url.split("facebook.com", 1)[-1]
    variants = {
        "mbasic": "https://mbasic.facebook.com" + parsed_path,
        "m": "https://m.facebook.com" + parsed_path,
        "embed": "https://www.facebook.com/plugins/post.php?href=" + quote(post.post_url, safe=""),
    }
    opener = build_opener()
    notes: list[str] = []
    for method, url in variants.items():
        request = Request(url, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36",
            "Accept-Language": "vi-VN,vi;q=0.9,en;q=0.8",
        })
        try:
            with opener.open(request, timeout=timeout) as response:
                body = response.read(750_000).decode("utf-8", errors="replace")
                final = response.geturl()
                if "login.php" in final or re.search(r"Log in to Facebook|Đăng nhập Facebook", body, re.I):
                    notes.append(f"{method}=blocked(login required)")
                elif re.search(r"Sorry, something went wrong|This content isn't available|Lỗi Facebook", body, re.I):
                    notes.append(f"{method}=blocked(error page)")
                elif re.search(r"Comment by |Bình luận của |comment_id", body, re.I):
                    notes.append(f"{method}=works(comment markup exposed)")
                else:
                    notes.append(f"{method}=unhelpful(no comment markup)")
        except HTTPError as exc:
            notes.append(f"{method}=blocked(HTTP {exc.code})")
        except (URLError, TimeoutError, OSError) as exc:
            notes.append(f"{method}=blocked({type(exc).__name__})")
    return "; ".join(notes)


def classify_result(result: PostResult, body_text: str) -> None:
    count = len(result.comments)
    advertised = result.advertised_count
    inaccessible = next((message for message in (
        "This content isn't available",
        "This content isn't available at the moment",
        "Content not found",
        "Nội dung này hiện không dùng được",
    ) if message.casefold() in body_text.casefold()), "")
    if advertised is not None and count >= advertised:
        result.status = f"OK {count} comments"
        result.reason = "Đã lấy đủ số comment Facebook công bố trên giao diện public."
    elif count:
        result.status = f"partial {count} comments"
        if advertised is None:
            result.reason = "Lấy được comment public nhưng Facebook không công bố tổng để đối soát."
        else:
            result.reason = f"Giao diện công bố {advertised}, nhưng phiên public chỉ tải được {count}."
    elif advertised == 0:
        result.status = "OK 0 comments"
        result.reason = "Giao diện public công bố bài không có comment."
    elif advertised:
        result.status = "blocked"
        result.reason = f"Facebook công bố {advertised} comment nhưng không trả nội dung comment cho phiên public."
    elif inaccessible:
        result.status = "blocked"
        result.reason = f"Facebook hiển thị: “{inaccessible}”."
    elif "log in" in result.title.casefold() or "đăng nhập" in result.title.casefold():
        result.status = "blocked"
        result.reason = "Facebook chuyển bài sang màn hình yêu cầu đăng nhập."
    else:
        result.status = "blocked"
        result.reason = "Bài không trả comment count hoặc comment markup trong phiên public không đăng nhập."


def scrape_post(context: Any, post: Post, wait_ms: int, max_clicks: int) -> PostResult:
    result = PostResult(post, [], None, "blocked", "", "Chrome/Playwright public (no login)")
    page = context.new_page()
    found: dict[str, Comment] = {}
    body_text = ""
    try:
        page.goto(post.post_url, wait_until="domcontentloaded", timeout=60_000)
        page.wait_for_timeout(wait_ms)
        result.title = page.title()
        result.resolved_url = page.url
        result.dismissed_login_prompt = dismiss_public_login_prompt(page)
        result.advertised_count = advertised_comment_count(page)
        result.opened_comment_dialog = open_comment_dialog(page)
        result.sort_all_comments = click_all_comments_sort(page)
        if result.sort_all_comments and result.advertised_count is None:
            result.advertised_count = advertised_comment_count(page)
        result.expansion_clicks = expand_comments(page, post, found, max_clicks)
        result.comments = list(found.values())
        body_text = page.locator("body").inner_text(timeout=5_000)[:100_000]
        classify_result(result, body_text)
    except Exception as exc:
        result.reason = f"Browser error: {type(exc).__name__}: {normalize_text(str(exc))[:300]}"
    finally:
        page.close()
    if result.status == "blocked" or result.status.startswith("partial"):
        result.fallback_probes = fallback_http_probes(post)
    return result


def write_report(results: list[PostResult], path: Path, browser_path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    total = sum(len(result.comments) for result in results)
    ok = sum(result.status.startswith("OK") for result in results)
    partial = sum(result.status.startswith("partial") for result in results)
    blocked = sum(result.status == "blocked" for result in results)
    lines = [
        "# Facebook JLPT comments — scrape report",
        "",
        f"- Thời điểm chạy: {dt.datetime.now().astimezone().isoformat(timespec='seconds')}",
        f"- Nguồn: {len(results)} URL public; không dùng cookie/token đăng nhập",
        f"- Tổng comment ghi vào CSV: **{total}**",
        f"- URL: **{ok} OK / {partial} partial / {blocked} blocked**",
        f"- Browser: `{browser_path}`",
        "",
        "## Capability map theo phương pháp",
        "",
        "| Cơ chế | Trạng thái | Quan sát |",
        "|---|---|---|",
        "| Chrome headless + Playwright, public URL | works/partial theo từng URL | Tải React DOM, chọn `All comments`, mở comment/reply và giữ emoji. |",
        "| `www.facebook.com` qua HTTP thuần | blocked | Mẫu kiểm tra trả HTTP 400 `Sorry, something went wrong`; browser thật vẫn tải được. |",
        "| `mbasic.facebook.com` | blocked/unhelpful | Fallback cho URL lỗi được ghi ở từng dòng; thường chuyển login hoặc error page. |",
        "| `m.facebook.com` | blocked/unhelpful | Fallback cho URL lỗi được ghi ở từng dòng; không có comment markup khi browser chính thất bại. |",
        "| Public post embed/plugin | unhelpful | Embed không phải comment plugin và không mở thêm comment khi browser chính thất bại. |",
        "| Facebook Graph API / authenticated browser | untried | Không có access token/cookie; không bypass đăng nhập hoặc CAPTCHA. |",
        "",
        "## Capability map theo URL",
        "",
        "| # | post_id | page | topic | status | public count | method / evidence |",
        "|---:|---|---|---|---|---:|---|",
    ]
    for index, result in enumerate(results, 1):
        post = result.post
        evidence = result.reason
        evidence += (f" Method: {result.method}; dismissed login prompt={result.dismissed_login_prompt}; "
                     f"opened dialog={result.opened_comment_dialog}; "
                     f"All comments={result.sort_all_comments}; expand clicks={result.expansion_clicks}.")
        if result.fallback_probes:
            evidence += " Fallback: " + result.fallback_probes + "."
        def safe(value: str) -> str:
            return value.replace("|", "\\|").replace("\n", " ")
        advertised = "?" if result.advertised_count is None else str(result.advertised_count)
        lines.append(
            f"| {index} | [{safe(post.post_id)}]({post.post_url}) | {safe(post.page)} | "
            f"{safe(post.post_topic)} | **{safe(result.status)}** | {advertised} | {safe(evidence)} |"
        )
    lines.extend([
        "",
        "## Ghi chú chất lượng",
        "",
        "- CSV dùng UTF-8 có BOM để Excel trên Windows giữ đúng dấu tiếng Việt và emoji.",
        "- De-duplicate theo `comment_id` Facebook; khi DOM không lộ ID, dùng bộ `(name, text, reply_to)`.",
        "- Comment chỉ có ảnh/sticker vẫn được giữ thành một row nhưng `comment_text` có thể rỗng; không tự OCR hoặc bịa nội dung.",
        "- `OK` nghĩa là số row thu được bằng/không thấp hơn comment count mà giao diện public công bố tại thời điểm chạy. `partial` không khẳng định đã đủ.",
        "- Muốn mở các URL blocked/partial sâu hơn cần cookie của tài khoản có quyền xem chính URL đó hoặc Facebook API access hợp lệ; script không thu thập hay log credential.",
        "",
        f"**Tổng comment scraped: {total}.**",
        "",
    ])
    path.write_text("\n".join(lines), encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--report", type=Path, default=DEFAULT_REPORT)
    parser.add_argument("--evidence-dir", type=Path, default=DEFAULT_EVIDENCE)
    parser.add_argument("--browser", type=Path, help="Đường dẫn chrome.exe/msedge.exe")
    parser.add_argument("--wait-ms", type=int, default=6_000, help="Thời gian chờ React render mỗi URL")
    parser.add_argument("--max-clicks", type=int, default=200, help="Giới hạn nút mở comment/reply cho mỗi URL")
    parser.add_argument("--headful", action="store_true", help="Hiện browser để debug")
    parser.add_argument("--limit", type=int, help="Chỉ chạy N URL đầu để smoke test")
    parser.add_argument("--post-id", action="append", help="Chỉ chạy post_id này; có thể lặp option")
    parser.add_argument("--probe-only", action="store_true", help="In manifest URL, không scrape")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.probe_only:
        print(json.dumps([asdict(post) for post in all_posts()], ensure_ascii=False, indent=2))
        return 0
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Thiếu dependency playwright. Chạy: python -m pip install -r requirements.txt", file=sys.stderr)
        return 2

    browser_path = find_chrome(args.browser)
    posts = all_posts()
    if args.post_id:
        wanted = set(args.post_id)
        posts = [post for post in posts if post.post_id in wanted]
    posts = posts[: args.limit]
    results: list[PostResult] = []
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
        for index, post in enumerate(posts, 1):
            result = scrape_post(context, post, args.wait_ms, args.max_clicks)
            results.append(result)
            print(f"[{index:02d}/{len(posts):02d}] {post.post_id}: {result.status}", flush=True)
        context.close()
        browser.close()

    comments = [comment for result in results for comment in result.comments]
    write_csv(comments, args.output)
    write_report(results, args.report, browser_path)
    print(f"Đã ghi {len(comments)} comments: {args.output}")
    print(f"Capability map: {args.report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
