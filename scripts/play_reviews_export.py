#!/usr/bin/env python3
"""Pull Google Play review CSV exports from a Play Console GCS bucket.

The Play Console monthly review exports are UTF-16 CSV files. This script
uses the standard csv module so quoted review text with commas, quotes, and
newlines stays in one record.

Date filtering uses "Review Submit Date and Time".
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Iterable
from urllib.parse import parse_qs, urlsplit

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import project_field  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

try:
    from google.cloud import storage
    from google.oauth2 import service_account
except ImportError as exc:  # pragma: no cover - exercised only on missing deps
    raise SystemExit(
        "Missing dependency: google-cloud-storage. "
        "Install repo dependencies with: python -m pip install -r requirements.txt"
    ) from exc


if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


REPO_ROOT = Path(__file__).resolve().parents[1]
# Mỗi TÀI KHOẢN NHÀ PHÁT HÀNH có một kho riêng, nên kho phải đọc từ khai báo của sản
# phẩm (`config/projects.json` → `gcs_bucket`), y như scripts/play_gcs_pull.py đã làm.
# Gõ cứng kho của một sản phẩm nghĩa là 10 sản phẩm của nhà khác bị tra trong kho nhà
# Mazii và nhận "Available package months: (none)" — đo 15/09/2026: MJ, MH, MTK, HA, HJ,
# HKR, HC, TJ, TG, TS đều fail như vậy trong khi đánh giá vẫn nằm đủ ở kho đúng. Lỗi
# này KHÔNG crash lúc phân tích, nó chỉ làm đánh giá đứng im ở lần kéo tay gần nhất.
DEFAULT_BUCKET = ""
DEFAULT_PACKAGE = project_field("play_package")
DEFAULT_SERVICE_ACCOUNT = "config/svc-handy-platform.json"
DEFAULT_OUTPUT_DIR = raw_dir("UA", "ASO", "Reviews", code=PROJECT)

DATE_COLUMN = "Review Submit Date and Time"
STAR_COLUMN = "Star Rating"
LANGUAGE_COLUMN = "Reviewer Language"
APP_VERSION_COLUMN = "App Version Name"
DEVICE_COLUMN = "Device"
TITLE_COLUMN = "Review Title"
TEXT_COLUMN = "Review Text"
REPLY_COLUMN = "Developer Reply Text"
LINK_COLUMN = "Review Link"

REQUIRED_COLUMNS = {
    DATE_COLUMN,
    STAR_COLUMN,
    LANGUAGE_COLUMN,
    APP_VERSION_COLUMN,
    DEVICE_COLUMN,
    TITLE_COLUMN,
    TEXT_COLUMN,
    REPLY_COLUMN,
}

OUTPUT_COLUMNS = [
    "review_id",
    "date",
    "star_rating",
    "reviewer_language",
    "app_version",
    "device",
    "title",
    "text",
    "has_developer_reply",
]


class ExportError(RuntimeError):
    """Raised for user-actionable export failures."""


@dataclass(frozen=True)
class BlobRef:
    name: str
    size: int | None


@dataclass
class ExportResult:
    output_path: Path
    rows: list[dict[str, str]]
    source_blobs: list[BlobRef]
    missing_months: list[str]
    available_months: list[str]
    top_level_prefixes: list[str]
    country_columns: list[str]
    date_parse_errors: int = 0
    star_parse_errors: int = 0


def parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"Invalid date {value!r}; expected YYYY-MM-DD."
        ) from exc


def load_mcp_play_env() -> dict[str, str]:
    path = REPO_ROOT / ".mcp.json"
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    env = (
        data.get("mcpServers", {})
        .get("play-console", {})
        .get("env", {})
    )
    if not isinstance(env, dict):
        return {}
    return {str(k): str(v) for k, v in env.items() if isinstance(v, str)}


def default_from_env(name: str, mcp_env: dict[str, str], fallback: str) -> str:
    return os.environ.get(name) or mcp_env.get(name) or fallback


def resolve_repo_path(value: str) -> Path:
    expanded = os.path.expandvars(os.path.expanduser(value))
    path = Path(expanded)
    if path.is_absolute():
        return path
    return (REPO_ROOT / path).resolve()


def build_parser() -> argparse.ArgumentParser:
    mcp_env = load_mcp_play_env()
    # Thứ tự: khai báo của SẢN PHẨM trước, rồi mới tới biến môi trường / .mcp.json.
    # Ngược lại thì GCS_BUCKET_NAME dùng chung trong .mcp.json đè lên mọi sản phẩm.
    try:
        product_bucket = (project_field("gcs_bucket") or "").strip()
    except Exception:
        product_bucket = ""
    bucket_default = product_bucket or default_from_env("GCS_BUCKET_NAME", mcp_env, DEFAULT_BUCKET)
    package_default = default_from_env("PLAY_PACKAGE_NAME", mcp_env, DEFAULT_PACKAGE)
    service_account_default = default_from_env(
        "GOOGLE_SERVICE_ACCOUNT_KEY",
        mcp_env,
        DEFAULT_SERVICE_ACCOUNT,
    )

    parser = argparse.ArgumentParser(
        description=(
            "Read monthly Google Play review CSV exports from a GCS bucket, "
            "merge months, filter by submit date, and write a UTF-8 CSV."
        ),
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
        epilog=(
            "Date filtering uses the Play export column "
            f"{DATE_COLUMN!r}. If --from is omitted, it defaults to --to minus "
            "90 days, matching the recent-90-days workflow."
        ),
    )
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument(
        "--from",
        dest="from_date",
        type=parse_date,
        help="Inclusive review submit start date in YYYY-MM-DD.",
    )
    parser.add_argument(
        "--to",
        dest="to_date",
        type=parse_date,
        default=date.today(),
        help="Inclusive review submit end date in YYYY-MM-DD.",
    )
    parser.add_argument(
        "--bucket",
        default=bucket_default,
        help="GCS bucket containing Play Console exports.",
    )
    parser.add_argument(
        "--package",
        dest="package_name",
        default=package_default,
        help="Android package name to pull reviews for.",
    )
    parser.add_argument(
        "--service-account",
        default=service_account_default,
        help="Path to a Google service account JSON key, relative to repo root if not absolute.",
    )
    parser.add_argument(
        "--output-dir",
        default=str(DEFAULT_OUTPUT_DIR.relative_to(REPO_ROOT)),
        help="Output directory, relative to repo root if not absolute.",
    )
    return parser


def months_between(start: date, end: date) -> list[str]:
    months: list[str] = []
    year = start.year
    month = start.month
    while (year, month) <= (end.year, end.month):
        months.append(f"{year:04d}{month:02d}")
        month += 1
        if month == 13:
            year += 1
            month = 1
    return months


def previous_month(month_key: str) -> str:
    year = int(month_key[:4])
    month = int(month_key[4:])
    month -= 1
    if month == 0:
        year -= 1
        month = 12
    return f"{year:04d}{month:02d}"


def next_month(month_key: str) -> str:
    year = int(month_key[:4])
    month = int(month_key[4:])
    month += 1
    if month == 13:
        year += 1
        month = 1
    return f"{year:04d}{month:02d}"


def format_month_ranges(months: list[str]) -> str:
    if not months:
        return "(none)"
    unique = sorted(set(months))
    ranges: list[str] = []
    start = unique[0]
    prev = unique[0]
    for current in unique[1:]:
        if previous_month(current) == prev:
            prev = current
            continue
        ranges.append(start if start == prev else f"{start}..{prev}")
        start = prev = current
    ranges.append(start if start == prev else f"{start}..{prev}")
    return ", ".join(ranges)


def get_storage_client(service_account_path: Path) -> storage.Client:
    if not service_account_path.exists():
        raise ExportError(f"Service account JSON not found: {service_account_path}")
    creds = service_account.Credentials.from_service_account_file(
        str(service_account_path)
    )
    return storage.Client(credentials=creds, project=creds.project_id)


def list_top_level_prefixes(client: storage.Client, bucket_name: str) -> list[str]:
    iterator = client.list_blobs(bucket_name, delimiter="/")
    list(iterator)
    return sorted(iterator.prefixes)


def list_review_blobs(client: storage.Client, bucket_name: str) -> list[BlobRef]:
    return [
        BlobRef(blob.name, blob.size)
        for blob in client.list_blobs(bucket_name, prefix="reviews/")
    ]


def package_month_map(blobs: Iterable[BlobRef], package_name: str) -> dict[str, BlobRef]:
    pattern = re.compile(r"^reviews/reviews_(?P<package>.+)_(?P<month>\d{6})\.csv$")
    found: dict[str, BlobRef] = {}
    for blob in blobs:
        match = pattern.match(blob.name)
        if match and match.group("package") == package_name:
            found[match.group("month")] = blob
    return found


def resolve_month_blobs(
    blobs: list[BlobRef],
    package_name: str,
    target_months: list[str],
) -> tuple[list[BlobRef], list[str], list[str]]:
    blob_by_name = {blob.name: blob for blob in blobs}
    by_month = package_month_map(blobs, package_name)
    selected: list[BlobRef] = []
    missing: list[str] = []

    for month in target_months:
        exact = f"reviews/reviews_{package_name}_{month}.csv"
        if exact in blob_by_name:
            selected.append(blob_by_name[exact])
            continue
        if month in by_month:
            selected.append(by_month[month])
            continue

        candidates = [
            blob
            for blob in blobs
            if package_name in blob.name
            and month in Path(blob.name).name
            and blob.name.lower().endswith(".csv")
        ]
        if len(candidates) == 1:
            selected.append(candidates[0])
        elif len(candidates) > 1:
            names = ", ".join(blob.name for blob in candidates)
            raise ExportError(
                f"Ambiguous review export candidates for {package_name} {month}: {names}"
            )
        else:
            missing.append(month)

    return selected, missing, sorted(by_month)


def detect_encoding(raw: bytes) -> str:
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return "utf-16"
    try:
        decoded = raw.decode("utf-16-le")
    except UnicodeDecodeError:
        return "utf-8-sig"
    first_line = decoded.splitlines()[0] if decoded.splitlines() else ""
    if "," in first_line and "\x00" not in first_line:
        return "utf-16-le"
    return "utf-8-sig"


def read_review_export(raw: bytes, blob_name: str) -> tuple[list[str], list[dict[str, str]]]:
    encoding = detect_encoding(raw)
    text = raw.decode(encoding)
    stream = io.StringIO(text, newline="")
    reader = csv.DictReader(stream)
    if reader.fieldnames is None:
        raise ExportError(f"CSV export is empty: {blob_name}")
    reader.fieldnames = [
        field.lstrip("\ufeff") if field is not None else field
        for field in reader.fieldnames
    ]
    missing = sorted(REQUIRED_COLUMNS - set(reader.fieldnames))
    if missing:
        raise ExportError(
            f"CSV export {blob_name} is missing required columns: {', '.join(missing)}. "
            f"Headers found: {reader.fieldnames}"
        )
    return reader.fieldnames, list(reader)


def parse_submit_datetime(value: str) -> datetime:
    cleaned = (value or "").strip()
    if cleaned.endswith("Z"):
        cleaned = f"{cleaned[:-1]}+00:00"
    return datetime.fromisoformat(cleaned)


def parse_star(value: str) -> int | None:
    cleaned = (value or "").strip()
    if not cleaned:
        return None
    try:
        return int(float(cleaned))
    except ValueError:
        return None


def review_id_from_row(row: dict[str, str]) -> str:
    link = (row.get(LINK_COLUMN) or "").strip()
    if link:
        query = parse_qs(urlsplit(link).query)
        for key in ("reviewId", "reviewid", "review_id"):
            values = query.get(key)
            if values and values[0]:
                return values[0]

    stable_fields = [
        row.get("Package Name", ""),
        row.get("Review Submit Millis Since Epoch", ""),
        row.get("Review Last Update Millis Since Epoch", ""),
        row.get(STAR_COLUMN, ""),
        row.get(LANGUAGE_COLUMN, ""),
        row.get(DEVICE_COLUMN, ""),
        row.get(TITLE_COLUMN, ""),
        row.get(TEXT_COLUMN, ""),
    ]
    digest = hashlib.sha1("\x1f".join(stable_fields).encode("utf-8")).hexdigest()
    return f"synthetic_{digest[:16]}"


def normalize_row(row: dict[str, str], submit_date: date, star: int | None) -> dict[str, str]:
    reply = (row.get(REPLY_COLUMN) or "").strip()
    return {
        "review_id": review_id_from_row(row),
        "date": submit_date.isoformat(),
        "star_rating": "" if star is None else str(star),
        "reviewer_language": (row.get(LANGUAGE_COLUMN) or "").strip(),
        "app_version": (row.get(APP_VERSION_COLUMN) or "").strip(),
        "device": (row.get(DEVICE_COLUMN) or "").strip(),
        "title": row.get(TITLE_COLUMN) or "",
        "text": row.get(TEXT_COLUMN) or "",
        "has_developer_reply": "true" if reply else "false",
    }


def output_path(output_dir: Path, start: date, end: date) -> Path:
    return output_dir / f"play_reviews_{start.isoformat()}_{end.isoformat()}.csv"


def write_output(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def export_reviews(args: argparse.Namespace) -> ExportResult:
    start = args.from_date or (args.to_date - timedelta(days=90))
    end = args.to_date
    if start > end:
        raise ExportError("--from must be earlier than or equal to --to.")

    service_account_path = resolve_repo_path(args.service_account)
    out_dir = resolve_repo_path(args.output_dir)

    client = get_storage_client(service_account_path)
    top_prefixes = list_top_level_prefixes(client, args.bucket)
    review_blobs = list_review_blobs(client, args.bucket)
    if not review_blobs:
        prefix_text = ", ".join(top_prefixes) if top_prefixes else "(none)"
        raise ExportError(
            f"Bucket {args.bucket!r} has no blobs under 'reviews/'. "
            f"Top-level prefixes found: {prefix_text}"
        )

    target_months = months_between(start, end)
    source_blobs, missing_months, available_months = resolve_month_blobs(
        review_blobs,
        args.package_name,
        target_months,
    )
    if not source_blobs:
        raise ExportError(
            f"No review export files found for package {args.package_name!r} "
            f"in months {', '.join(target_months)}. "
            f"Available package months: {format_month_ranges(available_months)}"
        )

    output_rows: list[dict[str, str]] = []
    country_columns: set[str] = set()
    date_parse_errors = 0
    star_parse_errors = 0
    bucket = client.bucket(args.bucket)

    for blob_ref in source_blobs:
        raw = bucket.blob(blob_ref.name).download_as_bytes()
        headers, rows = read_review_export(raw, blob_ref.name)
        country_columns.update(
            header
            for header in headers
            if "country" in header.lower() or "region" in header.lower()
        )
        for raw_row in rows:
            try:
                submit_dt = parse_submit_datetime(raw_row.get(DATE_COLUMN, ""))
            except ValueError:
                date_parse_errors += 1
                continue
            submit_date = submit_dt.date()
            if not (start <= submit_date <= end):
                continue
            star = parse_star(raw_row.get(STAR_COLUMN, ""))
            if star is None:
                star_parse_errors += 1
            output_rows.append(normalize_row(raw_row, submit_date, star))

    output_rows.sort(key=lambda row: (row["date"], row["review_id"]))
    path = output_path(out_dir, start, end)
    write_output(path, output_rows)

    return ExportResult(
        output_path=path,
        rows=output_rows,
        source_blobs=source_blobs,
        missing_months=missing_months,
        available_months=available_months,
        top_level_prefixes=top_prefixes,
        country_columns=sorted(country_columns),
        date_parse_errors=date_parse_errors,
        star_parse_errors=star_parse_errors,
    )


def summarize(result: ExportResult, args: argparse.Namespace) -> str:
    start = args.from_date or (args.to_date - timedelta(days=90))
    end = args.to_date
    total = len(result.rows)
    star_counts: Counter[int] = Counter()
    lang_counts: Counter[str] = Counter()
    lang_star_sum: defaultdict[str, int] = defaultdict(int)
    dates = [row["date"] for row in result.rows if row.get("date")]

    for row in result.rows:
        star = parse_star(row.get("star_rating", ""))
        if star is not None:
            star_counts[star] += 1
        lang = row.get("reviewer_language") or "(blank)"
        lang_counts[lang] += 1
        if star is not None:
            lang_star_sum[lang] += star

    lines = [
        "Google Play reviews export summary",
        f"Package: {args.package_name}",
        f"Bucket: {args.bucket}",
        f"Date column: {DATE_COLUMN}",
        f"Requested date range: {start.isoformat()}..{end.isoformat()} inclusive",
        (
            "Available package months: "
            f"{format_month_ranges(result.available_months)} "
            f"({len(result.available_months)} files)"
        ),
        "Source blobs:",
    ]
    lines.extend(f"  - {blob.name}" for blob in result.source_blobs)
    lines.append(
        "Missing target months: "
        + (", ".join(result.missing_months) if result.missing_months else "none")
    )
    lines.append(
        "CSV country/region columns: "
        + (", ".join(result.country_columns) if result.country_columns else "none")
    )
    lines.append(f"Output CSV: {result.output_path}")
    lines.append(f"Total reviews: {total}")
    lines.append(
        "Star distribution: "
        + ", ".join(f"{star}: {star_counts.get(star, 0)}" for star in range(1, 6))
    )
    if dates:
        lines.append(f"Actual date coverage: {min(dates)}..{max(dates)}")
    else:
        lines.append("Actual date coverage: none")

    lines.append("Reviewer language breakdown:")
    if lang_counts:
        for lang, count in sorted(lang_counts.items(), key=lambda item: (-item[1], item[0])):
            avg = lang_star_sum[lang] / count if count else 0
            lines.append(f"  - {lang}: count={count}, avg_star={avg:.2f}")
    else:
        lines.append("  - none")

    if result.date_parse_errors:
        lines.append(f"Date parse errors skipped: {result.date_parse_errors}")
    if result.star_parse_errors:
        lines.append(f"Star parse warnings: {result.star_parse_errors}")

    return "\n".join(lines)


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        result = export_reviews(args)
    except ExportError as exc:
        parser.exit(2, f"ERROR: {exc}\n")

    print(summarize(result, args))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
