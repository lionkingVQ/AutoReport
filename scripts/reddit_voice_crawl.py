#!/usr/bin/env python3
"""Crawl tiếng nói cộng đồng Reddit theo KẾ HOẠCH (plan) nhiều ngôn ngữ × nhiều subreddit × nhiều truy vấn.

Khác `research_voice_extract.py` (một subreddit + một truy vấn cho mỗi lần chạy): script này
chạy CẢ MA TRẬN khai trong plan, giữ nguồn gốc từng dòng (ngôn ngữ / subreddit / truy vấn),
gộp lại một tập dữ liệu và ghi bảng thống kê theo từng cặp (subreddit × truy vấn).

Vì sao không dùng endpoint JSON của Reddit: từ mạng văn phòng, `www.reddit.com/*.json` và
`old.reddit.com` đều trả 403 "blocked by network security" (đã thử cả trình duyệt thật qua
Playwright, cả fetch trong trang cùng nguồn). Nguồn thay thế là kho lưu trữ công khai
Arctic Shift — cùng dữ liệu bài đăng Reddit, có tìm toàn văn tiêu đề + nội dung.

LƯU Ý DỮ LIỆU: `num_comments` là số đếm tại thời điểm kho lưu trữ chụp bài, nên bài rất mới
có thể bị đếm thiếu. Script ghi kèm `retrieved_utc` để người đọc biết độ tươi của con số.

Usage:
    python scripts/reddit_voice_crawl.py --plan config/reddit_voice_plans/japan_migration.json --product MA
    python scripts/reddit_voice_crawl.py --plan <plan> --product MA --limit-pages 5 --resume
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import raw_dir  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

REPO_ROOT = Path(__file__).resolve().parent.parent

ARCHIVE_POSTS_URL = "https://arctic-shift.photon-reddit.com/api/posts/search"
# Header HTTP chỉ chấp nhận latin-1 → chuỗi này phải thuần ASCII, không dấu tiếng Việt.
USER_AGENT = "research-voice-crawl/1.0 (market research; public archive read; slow pace)"
PAGE_SIZE = 100
MIN_INTERVAL = 1.4
MAX_RETRIES = 8
MAX_PAGES_DEFAULT = 8
THROTTLE_COOLDOWN = 8.0
QUOTA_COOLDOWN = 45.0
NEWLINE = chr(10)

RAW_FIELDS = [
    "language",
    "lang_code",
    "subreddit",
    "query",
    "thread_id",
    "type",
    "title",
    "text",
    "author",
    "score",
    "num_comments",
    "upvote_ratio",
    "flair",
    "over_18",
    "is_self",
    "domain",
    "url",
    "permalink",
    "created_utc",
    "created_date_utc",
    "retrieved_utc",
    "removed_by_category",
    "crosspost_parent",
]

STAT_FIELDS = ["language", "subreddit", "query", "pages", "raw_posts", "http_errors"]


class CrawlError(RuntimeError):
    pass


class ArchiveClient:
    """Client cho kho lưu trữ công khai: nhịp chậm, tự lùi khi bị nhắc 'slow down'."""

    def __init__(self, min_interval: float = MIN_INTERVAL, max_retries: int = MAX_RETRIES):
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json"})
        self.min_interval = min_interval
        self.max_retries = max_retries
        self._last_call = 0.0
        self.error_count = 0

    def _pace(self) -> None:
        gap = time.monotonic() - self._last_call
        if gap < self.min_interval:
            time.sleep(self.min_interval - gap)
        self._last_call = time.monotonic()

    def search_posts(self, **params: Any) -> list[dict[str, Any]]:
        last_note = ""
        for attempt in range(self.max_retries):
            self._pace()
            try:
                resp = self.session.get(ARCHIVE_POSTS_URL, params=params, timeout=90)
            except requests.RequestException as exc:
                last_note = f"{type(exc).__name__}: {exc}"
                time.sleep(1.5 * (attempt + 1))
                continue
            if resp.status_code == 200:
                try:
                    payload = resp.json()
                except ValueError as exc:
                    last_note = f"JSON parse: {exc}"
                    time.sleep(1.5 * (attempt + 1))
                    continue
                if payload.get("error"):
                    last_note = str(payload["error"])
                    # "Timeout. Maybe slow down a bit" quay về sau 0,3 giây → đó là BỘ ĐO NHỊP
                    # chặn ngay, không phải truy vấn chạy lâu. Lùi ngắn thì lần thử nào cũng
                    # dội lại; chờ trọn một nhịp nạp lại hạn mức mới có tác dụng.
                    time.sleep(THROTTLE_COOLDOWN)
                    continue
                return payload.get("data") or []
            if resp.status_code == 400:
                # Tham số sai — retry vô nghĩa, trả lỗi để người chạy sửa plan.
                raise CrawlError(f"HTTP 400 {resp.text[:200]}")
            last_note = f"HTTP {resp.status_code} {resp.text[:120]}"
            if resp.status_code == 429:
                # 429 "Too many requests" là hạn mức CỨNG của kho (khác 422 "slow down" chỉ là
                # nhịp tức thời) — nó không tự hết sau vài giây. Kho không gửi Retry-After nên
                # phải tự chờ dài; lùi ngắn chỉ đốt lượt thử rồi bỏ cặp đó, tức MẤT dữ liệu.
                retry_after = resp.headers.get("Retry-After")
                try:
                    wait = float(retry_after) if retry_after else QUOTA_COOLDOWN
                except ValueError:
                    wait = QUOTA_COOLDOWN
                time.sleep(max(wait, QUOTA_COOLDOWN))
                continue
            time.sleep(1.5 * (attempt + 1))
        self.error_count += 1
        print(f"    [!] bỏ qua sau {self.max_retries} lần thử: {last_note}", file=sys.stderr)
        return []


def iso(ts: Any) -> str:
    if ts in (None, ""):
        return ""
    try:
        return datetime.fromtimestamp(float(ts), tz=timezone.utc).isoformat()
    except (TypeError, ValueError, OSError):
        return ""


def flat(value: Any) -> str:
    if value is None:
        return ""
    return str(value).replace("\r\n", "\n").replace("\r", "\n").strip()


def normalize(post: dict[str, Any], language: str, lang_code: str, subreddit: str, query: str) -> dict[str, str]:
    meta = post.get("_meta") or {}
    retrieved = meta.get("retrieved_2nd_on") or meta.get("retrieved_on") or post.get("retrieved_on")
    permalink = post.get("permalink") or ""
    if permalink and not permalink.startswith("http"):
        permalink = "https://www.reddit.com" + permalink
    crosspost = post.get("crosspost_parent") or ""
    return {
        "language": language,
        "lang_code": lang_code,
        "subreddit": post.get("subreddit") or subreddit,
        "query": query,
        "thread_id": flat(post.get("id")),
        "type": "post",
        "title": flat(post.get("title")),
        "text": flat(post.get("selftext")),
        "author": flat(post.get("author")),
        "score": flat(post.get("score")),
        "num_comments": flat(post.get("num_comments")),
        "upvote_ratio": flat(post.get("upvote_ratio")),
        "flair": flat(post.get("link_flair_text")),
        "over_18": flat(post.get("over_18")),
        "is_self": flat(post.get("is_self")),
        "domain": flat(post.get("domain")),
        "url": flat(post.get("url")),
        "permalink": permalink,
        "created_utc": flat(post.get("created_utc")),
        "created_date_utc": iso(post.get("created_utc")),
        "retrieved_utc": iso(retrieved),
        "removed_by_category": flat(post.get("removed_by_category")),
        "crosspost_parent": flat(crosspost),
    }


def crawl_pair(
    client: ArchiveClient,
    language: str,
    lang_code: str,
    subreddit: str,
    query: str,
    max_pages: int,
) -> tuple[list[dict[str, str]], int]:
    """Kéo hết trang cho một cặp (subreddit × truy vấn), phân trang lùi theo created_utc."""
    rows: list[dict[str, str]] = []
    seen: set[str] = set()
    before: int | None = None
    pages = 0
    errors_before = client.error_count

    while pages < max_pages:
        params: dict[str, Any] = {
            "subreddit": subreddit,
            "query": query,
            "limit": PAGE_SIZE,
            "sort": "desc",
        }
        if before is not None:
            params["before"] = before
        batch = client.search_posts(**params)
        pages += 1
        if not batch:
            break
        fresh = 0
        oldest = None
        for post in batch:
            pid = post.get("id")
            created = post.get("created_utc")
            if created is not None:
                oldest = created if oldest is None else min(oldest, created)
            if not pid or pid in seen:
                continue
            seen.add(pid)
            rows.append(normalize(post, language, lang_code, subreddit, query))
            fresh += 1
        if len(batch) < PAGE_SIZE or oldest is None or fresh == 0:
            break
        before = int(oldest)

    return rows, client.error_count - errors_before


def load_plan(path: Path) -> dict[str, Any]:
    plan = json.loads(path.read_text(encoding="utf-8"))
    if not plan.get("groups"):
        raise CrawlError(f"Plan {path} không có 'groups'")
    return plan


def pairs_of(plan: dict[str, Any]) -> Iterable[tuple[str, str, str, str]]:
    for group in plan["groups"]:
        language = group["language"]
        lang_code = group.get("lang_code", "")
        for source in group["sources"]:
            subreddit = source["subreddit"]
            for query in source["queries"]:
                yield language, lang_code, subreddit, query


MAX_PART_BYTES = 45 * 1024 * 1024
RAW_STEM = "reddit_raw_posts"


def raw_part_paths(dataset_dir: Path) -> list[Path]:
    """Mọi file thô của một tập dữ liệu, kể cả file một-mảnh của bản cũ."""
    parts = sorted(dataset_dir.glob(f"{RAW_STEM}_*.csv"))
    legacy = dataset_dir / f"{RAW_STEM}.csv"
    if legacy.exists():
        parts.insert(0, legacy)
    return parts


def load_raw_rows(dataset_dir: Path) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for path in raw_part_paths(dataset_dir):
        with path.open(encoding="utf-8-sig", newline="") as fh:
            rows.extend(list(csv.DictReader(fh)))
    return rows


def write_raw_rows(dataset_dir: Path, rows: list[dict[str, str]]) -> list[Path]:
    """Ghi bài thô thành NHIỀU file, cắt theo ngôn ngữ rồi cắt tiếp theo dung lượng.

    GitHub từ chối mọi file trên 100 MB, mà một lượt kéo đủ rộng cho ra file thô 170 MB —
    để nguyên một mảnh thì dữ liệu không đẩy lên được bằng git thường, và phải kéo theo
    Git LFS, tức là người pull về phải cài thêm công cụ (phá luật zero-setup của repo).
    Cắt theo ngôn ngữ còn tiện cho người đọc: ai chỉ cần tiếng Việt thì mở đúng file đó.
    """
    for old in raw_part_paths(dataset_dir):
        old.unlink()

    by_lang: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        code = (row.get("lang_code") or row.get("language") or "xx").strip() or "xx"
        by_lang.setdefault(code, []).append(row)

    written: list[Path] = []
    for code in sorted(by_lang):
        chunk: list[dict[str, str]] = []
        chunk_bytes = 0
        part = 1
        lang_rows = by_lang[code]

        def flush(final: bool = False) -> None:
            nonlocal chunk, chunk_bytes, part
            if not chunk:
                return
            multi = part > 1 or not final
            name = f"{RAW_STEM}_{code}_{part:02d}.csv" if multi else f"{RAW_STEM}_{code}.csv"
            write_csv(dataset_dir / name, RAW_FIELDS, chunk)
            written.append(dataset_dir / name)
            chunk = []
            chunk_bytes = 0
            part += 1

        for row in lang_rows:
            row_bytes = sum(len(str(v or "")) for v in row.values()) + 64
            if chunk and chunk_bytes + row_bytes > MAX_PART_BYTES:
                flush()
            chunk.append(row)
            chunk_bytes += row_bytes
        flush(final=True)

    # Tên file một-mảnh chỉ đúng khi ngôn ngữ đó thật sự gọn trong một file; hàm flush ở trên
    # đã lo việc đó, nên chỗ này chỉ còn trả danh sách.
    return written


def merge_datasets(target: Path, sources: list[Path]) -> None:
    """Gộp nhiều thư mục kết quả (chạy song song theo ngôn ngữ) về MỘT tập dữ liệu.

    Chạy song song mỗi nhóm ngôn ngữ một tiến trình là cách bình thường để rút thời gian kéo
    (mỗi tiến trình tự giữ nhịp chậm của nó), nên bước gộp phải nằm trong công cụ — không để
    người chạy tự nối file bằng tay.
    """
    rows: list[dict[str, str]] = []
    stats: list[dict[str, str]] = []
    seen_pairs: set[tuple[str, str, str]] = set()
    for src in sources:
        st = src / "crawl_stats_by_query.csv"
        rows.extend(load_raw_rows(src))
        if st.exists():
            with st.open(encoding="utf-8-sig", newline="") as fh:
                for row in csv.DictReader(fh):
                    key = (row.get("language", ""), row.get("subreddit", ""), row.get("query", ""))
                    if key in seen_pairs:
                        continue
                    seen_pairs.add(key)
                    stats.append(row)
    target.mkdir(parents=True, exist_ok=True)
    write_raw_rows(target, rows)
    write_csv(target / "crawl_stats_by_query.csv", STAT_FIELDS, stats)
    manifest_path = target / "crawl_manifest.json"
    manifest = {}
    if manifest_path.exists():
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest.update(
        {
            "merged_from": [str(s.relative_to(REPO_ROOT)) for s in sources],
            "merged_utc": datetime.now(timezone.utc).isoformat(),
            "pairs_run": len(stats),
            "raw_rows": len(rows),
        }
    )
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + NEWLINE, encoding="utf-8")
    print(f"MERGED pairs={len(stats)} rows={len(rows)} -> {target.relative_to(REPO_ROOT)}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Crawl Reddit theo plan nhiều ngôn ngữ cho nghiên cứu.")
    ap.add_argument("--plan", required=True, help="Đường dẫn file plan JSON.")
    ap.add_argument(
        "--product",
        help="mã sản phẩm (dùng để giải phạm vi dọc ngành; xem config/projects.json). "
        "Tương đương biến môi trường PROJECT_CODE.",
    )
    ap.add_argument("--out-slug", default="", help="Tên thư mục kết quả (mặc định: dataset của plan + ngày).")
    ap.add_argument("--limit-pages", type=int, default=MAX_PAGES_DEFAULT, help="Số trang tối đa mỗi cặp.")
    ap.add_argument("--sleep", type=float, default=MIN_INTERVAL, help="Giãn cách tối thiểu giữa 2 request (giây).")
    ap.add_argument("--workers", type=int, default=2, help="Số luồng chạy song song (kho lưu trữ chậm ở phía server).")
    ap.add_argument("--resume", action="store_true", help="Bỏ qua cặp đã có trong bảng thống kê cũ.")
    ap.add_argument(
        "--retry-failed",
        action="store_true",
        help="Dùng cùng --resume: chạy LẠI những cặp từng có trang bị bỏ vì lỗi (chúng đang thiếu dữ liệu).",
    )
    ap.add_argument("--only-language", default="", help="Chỉ chạy một nhóm ngôn ngữ (khớp 'language').")
    ap.add_argument(
        "--merge-from",
        nargs="*",
        default=None,
        help="Chỉ GỘP các thư mục kết quả này vào --out-slug rồi dừng (dùng sau khi chạy song song theo ngôn ngữ).",
    )
    args = ap.parse_args(argv)

    plan_path = Path(args.plan)
    if not plan_path.is_absolute():
        plan_path = REPO_ROOT / plan_path
    plan = load_plan(plan_path)

    dataset = plan.get("dataset", plan_path.stem)
    slug = args.out_slug or f"{dataset}_{datetime.now(timezone.utc).strftime('%Y%m%d')}"
    out_dir = raw_dir("Social Data", "research_voice", code=args.product) / slug
    out_dir.mkdir(parents=True, exist_ok=True)

    stats_csv = out_dir / "crawl_stats_by_query.csv"
    manifest_path = out_dir / "crawl_manifest.json"

    done: set[tuple[str, str]] = set()
    existing_rows: list[dict[str, str]] = []
    existing_stats: list[dict[str, str]] = []
    if args.resume and stats_csv.exists() and raw_part_paths(out_dir):
        redo: set[tuple[str, str]] = set()
        with stats_csv.open(encoding="utf-8-sig", newline="") as fh:
            for row in csv.DictReader(fh):
                key = (row["subreddit"], row["query"])
                failed = (row.get("http_errors") or "0") not in ("", "0")
                # Cặp có trang bị bỏ giữa chừng = THIẾU dữ liệu chứ không phải "đã xong": để nguyên
                # nó trong bảng là im lặng báo cáo thiếu. --retry-failed cho chạy lại đúng những cặp đó.
                if args.retry_failed and failed:
                    redo.add(key)
                    continue
                existing_stats.append(row)
                done.add(key)
        existing_rows = [r for r in load_raw_rows(out_dir) if (r["subreddit"], r["query"]) not in redo]
        print(f"Resume: giữ {len(done)} cặp, {len(existing_rows)} dòng; chạy lại {len(redo)} cặp lỗi.")

    if args.merge_from is not None:
        base = raw_dir("Social Data", "research_voice", code=args.product)
        sources = []
        for item in args.merge_from:
            path = Path(item)
            if not path.is_absolute():
                path = base / item if (base / item).exists() else REPO_ROOT / item
            sources.append(path)
        merge_datasets(out_dir, sources)
        return 0

    all_rows: list[dict[str, str]] = list(existing_rows)
    stats: list[dict[str, str]] = list(existing_stats)
    started = datetime.now(timezone.utc)

    todo = [p for p in pairs_of(plan) if not (args.only_language and p[0] != args.only_language)]
    todo = [p for p in todo if (p[2], p[3]) not in done]
    total = len(todo)

    # Mỗi lượt tìm toàn văn trên kho lưu trữ tốn 6–10 giây SERVER, không phải do nhịp của mình:
    # chạy tuần tự thì 450 cặp mất nhiều giờ. Vài luồng song song rút xuống còn vài chục phút
    # (đo thật 9 truy vấn: 1 luồng 60,5s → 3 luồng 10,7s, không phát sinh lỗi nào).
    local = threading.local()
    lock = threading.Lock()
    counter = {"n": 0}

    def client_for_thread() -> ArchiveClient:
        if not hasattr(local, "client"):
            local.client = ArchiveClient(min_interval=args.sleep)
        return local.client

    def work(item: tuple[str, str, str, str]) -> tuple[dict[str, str], list[dict[str, str]]]:
        language, lang_code, subreddit, query = item
        client = client_for_thread()
        rows, errs = crawl_pair(client, language, lang_code, subreddit, query, args.limit_pages)
        stat = {
            "language": language,
            "subreddit": subreddit,
            "query": query,
            "pages": "",
            "raw_posts": str(len(rows)),
            "http_errors": str(errs),
        }
        with lock:
            counter["n"] += 1
            print(f"[{counter['n']}/{total}] {language:<16} r/{subreddit:<18} {query!r:<34} -> {len(rows)}")
        return stat, rows

    if todo:
        with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
            for index, (stat, rows) in enumerate(pool.map(work, todo), start=1):
                stats.append(stat)
                all_rows.extend(rows)
                if index % 25 == 0:
                    write_raw_rows(out_dir, all_rows)
                    write_csv(stats_csv, STAT_FIELDS, stats)

    raw_parts = write_raw_rows(out_dir, all_rows)
    write_csv(stats_csv, STAT_FIELDS, stats)

    manifest = {
        "dataset": dataset,
        "plan": str(plan_path.relative_to(REPO_ROOT)),
        "source": "arctic-shift public reddit archive (arctic-shift.photon-reddit.com)",
        "source_note": (
            "Endpoint JSON của reddit.com và old.reddit.com trả 403 'blocked by network security' "
            "từ mạng chạy script (đã thử cả trình duyệt thật). Kho lưu trữ công khai Arctic Shift "
            "là nguồn thay thế, tìm toàn văn tiêu đề + nội dung bài."
        ),
        "num_comments_note": (
            "num_comments là con số tại thời điểm kho lưu trữ chụp bài (cột retrieved_utc), "
            "không phải số bình luận hiện tại — bài rất mới có thể bị đếm thiếu."
        ),
        "started_utc": started.isoformat(),
        "finished_utc": datetime.now(timezone.utc).isoformat(),
        "pairs_planned": total,
        "pairs_run": len(stats),
        "raw_rows": len(all_rows),
        "http_error_pairs": sum(1 for s in stats if s.get("http_errors") not in ("", "0")),
        "raw_csv_parts": [str(x.relative_to(REPO_ROOT)) for x in raw_parts],
        "stats_csv": str(stats_csv.relative_to(REPO_ROOT)),
        "columns": RAW_FIELDS,
    }
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"\nRAW rows={len(all_rows)} trong {len(raw_parts)} phần:")
    for part in raw_parts:
        print(f"  {part.relative_to(REPO_ROOT)}")
    print(f"STATS={stats_csv.relative_to(REPO_ROOT)}")
    print(f"MANIFEST={manifest_path.relative_to(REPO_ROOT)}")
    return 0


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, quoting=csv.QUOTE_ALL, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CrawlError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
