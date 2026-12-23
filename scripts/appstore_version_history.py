#!/usr/bin/env python3
"""Lấy lịch sử phiên bản iOS công khai từ trang App Store web.

Script này dành cho app mà repo không có quyền App Store Connect. Nguồn chính là
JSON `serialized-server-data` được Apple nhúng trong trang apps.apple.com; nguồn
dự phòng là DOM của phần "Version History" trên cùng trang công khai.

Chạy:
  python scripts/appstore_version_history.py --product <MÃ>
  python scripts/appstore_version_history.py --product <MÃ> --app-id <id App Store khác> [--country us]

`--app-id` đọc lịch sử phiên bản của app KHÔNG phải của mình (vd đối thủ): kết quả ghi vào
nhánh dữ liệu DỌC NGÀNH của sản phẩm (Raw Data/Market Metrics/<ngành>/<năm>/VersionHistory/),
không ghi vào thư mục sản phẩm — lịch phát hành của đối thủ là dữ liệu ngành, dùng chung.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from product import file_prefix, focus, raw_dir  # noqa: E402
from registry import project_field  # noqa: E402

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

APP_STORE_URL = "https://apps.apple.com/{country}/app/id{app_id}"
SOURCE_JSON = "apps.apple.com serialized-server-data"
SOURCE_DOM = "apps.apple.com DOM Version History"

MONTHS = {
    "Jan": 1,
    "Feb": 2,
    "Mar": 3,
    "Apr": 4,
    "May": 5,
    "Jun": 6,
    "Jul": 7,
    "Aug": 8,
    "Sep": 9,
    "Oct": 10,
    "Nov": 11,
    "Dec": 12,
}


@dataclass(frozen=True)
class VersionRow:
    version: str
    release_date: str
    release_notes: str
    source: str

    def as_csv_row(self) -> dict[str, str]:
        return {
            "version": self.version,
            "release_date": self.release_date,
            "release_notes": self.release_notes,
            "source": self.source,
        }


class ScriptByIdParser(HTMLParser):
    """Trích nội dung script theo id, tránh regex trên HTML."""

    def __init__(self, target_id: str):
        super().__init__()
        self.target_id = target_id
        self._inside = False
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "script" and dict(attrs).get("id") == self.target_id:
            self._inside = True

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "script" and self._inside:
            self._inside = False

    def handle_data(self, data: str) -> None:
        if self._inside:
            self.parts.append(data)

    @property
    def text(self) -> str:
        return "".join(self.parts).strip()


class VersionHistoryDomParser(HTMLParser):
    """Dự phòng: đọc các block version trong modal Version History đã render sẵn."""

    def __init__(self):
        super().__init__()
        self.rows: list[VersionRow] = []
        self._current: dict[str, Any] | None = None
        self._depth = 0
        self._in_metadata = False
        self._in_notes = False
        self._metadata_span_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_dict = dict(attrs)
        classes = set((attrs_dict.get("class") or "").split())
        if tag.lower() == "div" and "container" in classes and "detail" in classes:
            self._current = {"notes": [], "version": "", "date": ""}
            self._depth = 1
            self._in_metadata = False
            self._in_notes = False
            self._metadata_span_depth = 0
            return

        if self._current is None:
            return

        self._depth += 1
        if tag.lower() == "div" and "metadata" in classes:
            self._in_metadata = True
        elif tag.lower() == "p":
            self._in_notes = True
        elif tag.lower() == "time":
            self._current["date"] = attrs_dict.get("datetime") or ""
        elif tag.lower() == "span" and self._in_metadata:
            self._metadata_span_depth += 1

    def handle_endtag(self, tag: str) -> None:
        if self._current is None:
            return

        if tag.lower() == "p":
            self._in_notes = False
        elif tag.lower() == "div" and self._in_metadata and self._depth > 0:
            self._in_metadata = False
        elif tag.lower() == "span" and self._metadata_span_depth:
            self._metadata_span_depth -= 1

        self._depth -= 1
        if self._depth <= 0:
            version = clean_version(self._current.get("version", ""))
            release_date = clean_text(self._current.get("date", ""))
            notes = clean_text("".join(self._current.get("notes", [])))
            if version and release_date:
                self.rows.append(VersionRow(version, release_date, notes, SOURCE_DOM))
            self._current = None
            self._in_metadata = False
            self._in_notes = False
            self._metadata_span_depth = 0

    def handle_data(self, data: str) -> None:
        if self._current is None:
            return
        if self._in_notes and not self._in_metadata:
            self._current["notes"].append(data)
        elif self._in_metadata and self._metadata_span_depth and not self._current["version"]:
            self._current["version"] = data


def clean_text(value: Any) -> str:
    """Chuẩn hóa text để ghi CSV nhưng vẫn giữ xuống dòng trong release notes."""
    text = "" if value is None else str(value)
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [" ".join(line.split()) for line in text.split("\n")]
    return "\n".join(line for line in lines if line).strip()


def clean_version(value: Any) -> str:
    version = clean_text(value)
    return re.sub(r"^Version\s+", "", version, flags=re.IGNORECASE).strip()


def parse_apple_datetime(value: str) -> str:
    """Đổi ngày kiểu Apple sang ISO UTC; nếu DOM chỉ có YYYY-MM-DD thì giữ nguyên."""
    text = clean_text(value)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
        return text
    match = re.match(
        r"^[A-Za-z]{3}\s+([A-Za-z]{3})\s+(\d{1,2})\s+(\d{4})\s+"
        r"(\d{2}):(\d{2}):(\d{2})\s+GMT([+-])(\d{2})(\d{2})",
        text,
    )
    if not match:
        return text
    mon, day, year, hour, minute, second, sign, off_hour, off_minute = match.groups()
    if mon not in MONTHS:
        return text
    offset = timedelta(hours=int(off_hour), minutes=int(off_minute))
    if sign == "-":
        offset = -offset
    dt = datetime(
        int(year),
        MONTHS[mon],
        int(day),
        int(hour),
        int(minute),
        int(second),
        tzinfo=timezone(offset),
    )
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fetch_text(url: str) -> str:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/128.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            raw = response.read()
    except urllib.error.HTTPError as exc:
        body = exc.read(300).decode("utf-8", "replace")
        raise RuntimeError(f"Apple trả HTTP {exc.code} khi tải {url}: {body}") from exc
    return raw.decode("utf-8", "replace")


def extract_serialized_payload(html: str) -> dict[str, Any]:
    parser = ScriptByIdParser("serialized-server-data")
    parser.feed(html)
    if not parser.text:
        raise RuntimeError("Không thấy script serialized-server-data trong HTML.")
    try:
        payload = json.loads(parser.text)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Không parse được serialized-server-data: {exc}") from exc
    if not isinstance(payload, dict):
        raise RuntimeError("serialized-server-data không phải JSON object.")
    return payload


def walk(node: Any):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for item in node:
            yield from walk(item)


def extract_rows_from_payload(payload: dict[str, Any]) -> list[VersionRow]:
    rows: list[VersionRow] = []
    for node in walk(payload):
        if node.get("page") != "versionHistory":
            continue
        page_data = node.get("pageData")
        if not isinstance(page_data, dict):
            continue
        if page_data.get("isIncomplete") is True:
            raise RuntimeError("Apple đánh dấu pageData.isIncomplete=true cho Version History.")
        for shelf in page_data.get("shelves") or []:
            if not isinstance(shelf, dict):
                continue
            for item in shelf.get("items") or []:
                if not isinstance(item, dict):
                    continue
                version = clean_version(item.get("primarySubtitle"))
                release_date = parse_apple_datetime(item.get("secondarySubtitle", ""))
                notes = clean_text(item.get("text"))
                if version and release_date:
                    rows.append(VersionRow(version, release_date, notes, SOURCE_JSON))
    return dedupe_rows(rows)


def extract_rows_from_dom(html: str) -> list[VersionRow]:
    parser = VersionHistoryDomParser()
    parser.feed(html)
    return dedupe_rows(parser.rows)


def dedupe_rows(rows: list[VersionRow]) -> list[VersionRow]:
    seen: set[tuple[str, str]] = set()
    out: list[VersionRow] = []
    for row in rows:
        key = (row.version, row.release_date)
        if key in seen:
            continue
        seen.add(key)
        out.append(row)
    return out


def attach_source_url(rows: list[VersionRow], url: str) -> list[VersionRow]:
    """Ghi nguồn đủ URL để người sau kiểm chứng lại được."""
    return [
        VersionRow(row.version, row.release_date, row.release_notes, f"{url} ({row.source})")
        for row in rows
    ]


def write_csv(rows: list[VersionRow], project: str, other_app: str | None = None,
              country: str = "us") -> Path:
    if other_app:
        out_dir = raw_dir("Market Metrics", str(date.today().year), "VersionHistory", code=project)
        out_name = f"ios_versionHistory_{other_app}_{country}_{date.today():%Y-%m-%d}.csv"
    else:
        out_dir = raw_dir("UA", "ASO", "App Store Connect", "Version History", code=project)
        out_name = f"{file_prefix(project)}iosVersionHistory_{date.today():%Y-%m-%d}.csv"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / out_name
    with out_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["version", "release_date", "release_notes", "source"],
        )
        writer.writeheader()
        writer.writerows(row.as_csv_row() for row in rows)
    return out_path


def print_table(rows: list[VersionRow]) -> None:
    print()
    print(f"{'version':<10} release_date")
    print(f"{'-' * 10} {'-' * 20}")
    for row in rows:
        print(f"{row.version:<10} {row.release_date}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--product",
        help="Mã sản phẩm. Bắt buộc nên truyền rõ khi repo có nhiều sản phẩm active.",
    )
    parser.add_argument(
        "--country",
        default="us",
        help="Storefront public của App Store web để đọc trang, mặc định: us.",
    )
    parser.add_argument(
        "--app-id",
        help="Id App Store của app KHÁC (vd đối thủ). Bỏ trống = app của sản phẩm (asc_app_id).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    project = focus()
    other_app = str(args.app_id).strip() if args.app_id else None
    if other_app and not other_app.isdigit():
        print(f"--app-id phải là id số của App Store, nhận: {other_app!r}", file=sys.stderr)
        return 2
    app_id = other_app or project_field("asc_app_id")
    url = APP_STORE_URL.format(country=args.country.strip().lower(), app_id=app_id)

    print(f"Đang lấy Version History công khai cho product {project}, app id {app_id}.")
    html = fetch_text(url)

    errors: list[str] = []
    rows: list[VersionRow] = []
    try:
        rows = extract_rows_from_payload(extract_serialized_payload(html))
    except Exception as exc:
        errors.append(f"{SOURCE_JSON}: {exc}")

    if not rows:
        try:
            rows = extract_rows_from_dom(html)
        except Exception as exc:
            errors.append(f"{SOURCE_DOM}: {exc}")

    if not rows:
        print("Không lấy được lịch sử phiên bản. Các đường đã thử:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 2

    rows = attach_source_url(rows, url)
    out_path = write_csv(rows, project, other_app, args.country.strip().lower())
    print(f"Đã ghi {out_path} - {len(rows)} phiên bản.")
    print_table(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
