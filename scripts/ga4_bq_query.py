"""Run guarded read-only BigQuery queries against the Mazii GA4 export.

Examples:
  python scripts/ga4_bq_query.py --dry-run --sql "SELECT MIN(_TABLE_SUFFIX), MAX(_TABLE_SUFFIX) FROM `<PROJECT>.<GA4_DATASET>.events_*` WHERE _TABLE_SUFFIX BETWEEN '20260601' AND '20260625'"
  python scripts/ga4_bq_query.py --sql-file tmp/query.sql --out tmp/result.csv --max-rows 5000
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any, Iterable

from google.cloud import bigquery
from google.oauth2 import service_account


SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
# Dự án tính tiền + dataset GA4 đọc từ khai báo (config/bq_query_registry.json).
# KHÔNG nhúng cứng ở đây: nhân bản sang sản phẩm khác mà quên sửa = truy vấn chạy vào
# dataset cũ và hoá đơn ghi vào dự án cũ, im lặng. Thiếu khai báo → registry báo lỗi rõ.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import bq_defaults, project, project_field_or_none  # noqa: E402


from product import focus  # noqa: E402

# Nguồn GA4 KHÔNG còn là hằng cấp module: nó phụ thuộc sản phẩm đang chạy, giải trong main().
DEFAULT_SA = "config/sa-bigquery.json"
FORBIDDEN_SQL_TOKENS = {
    "ALTER",
    "CALL",
    "CREATE",
    "DELETE",
    "DROP",
    "EXPORT",
    "GRANT",
    "INSERT",
    "LOAD",
    "MERGE",
    "REVOKE",
    "TRUNCATE",
    "UPDATE",
}


def configure_windows_utf8() -> None:
    if sys.platform == "win32":
        for stream in (sys.stdout, sys.stderr):
            if hasattr(stream, "reconfigure"):
                stream.reconfigure(encoding="utf-8")


def repo_path(relative_path: str, *, must_exist: bool = False) -> Path:
    """Đưa một đường dẫn về dạng tuyệt đối và bắt buộc nằm TRONG repo.

    Nhận cả đường dẫn tương đối (người gõ) và tuyệt đối-trong-repo (do bộ giải đường dẫn
    theo sản phẩm sinh ra — `raw_dir()`/`reports_dir()` trả về Path tuyệt đối). Trước đây hàm
    này chặn cứng mọi đường tuyệt đối, nên sau khi dữ liệu dời vào `products/<MÃ>/` thì ba
    chỗ truyền thẳng kết quả của bộ giải vào đây bị chặn oan — trong đó một chỗ nuốt lỗi
    thành "cache không hợp lệ" và lặng lẽ trích xuất lại. Đường dẫn NGOÀI repo vẫn bị chặn.
    """
    path = Path(relative_path)
    if path.is_absolute():
        resolved = path.resolve()
        try:
            resolved.relative_to(REPO_ROOT)
        except ValueError as exc:
            raise ValueError(
                f"Đường dẫn nằm ngoài repo, không nhận: {relative_path}"
            ) from exc
        if must_exist and not resolved.exists():
            raise FileNotFoundError(f"Path not found: {relative_path}")
        return resolved

    resolved = (REPO_ROOT / path).resolve()
    try:
        resolved.relative_to(REPO_ROOT)
    except ValueError as exc:
        raise ValueError(f"Path escapes repo root: {relative_path}") from exc

    if must_exist and not resolved.exists():
        raise FileNotFoundError(f"Path not found: {relative_path}")
    return resolved


def parse_dataset_ref(dataset: str, default_project: str) -> bigquery.DatasetReference:
    parts = dataset.split(".")
    if len(parts) == 1:
        return bigquery.DatasetReference(default_project, parts[0])
    if len(parts) == 2:
        return bigquery.DatasetReference(parts[0], parts[1])
    raise ValueError("--dataset must be DATASET or PROJECT.DATASET")


def strip_comments_and_literals(sql: str) -> str:
    """Remove comments and string bodies before applying a simple read-only guard."""
    result: list[str] = []
    i = 0
    n = len(sql)
    in_single = False
    in_double = False
    in_backtick = False
    in_line_comment = False
    in_block_comment = False

    while i < n:
        ch = sql[i]
        nxt = sql[i + 1] if i + 1 < n else ""

        if in_line_comment:
            if ch == "\n":
                in_line_comment = False
                result.append("\n")
            else:
                result.append(" ")
            i += 1
            continue

        if in_block_comment:
            if ch == "*" and nxt == "/":
                in_block_comment = False
                result.extend("  ")
                i += 2
            else:
                result.append(" ")
                i += 1
            continue

        if in_single:
            if ch == "\\" and nxt:
                result.extend("  ")
                i += 2
                continue
            if ch == "'":
                in_single = False
            result.append(" ")
            i += 1
            continue

        if in_double:
            if ch == "\\" and nxt:
                result.extend("  ")
                i += 2
                continue
            if ch == '"':
                in_double = False
            result.append(" ")
            i += 1
            continue

        if in_backtick:
            if ch == "`":
                in_backtick = False
            result.append(" ")
            i += 1
            continue

        if ch == "-" and nxt == "-":
            in_line_comment = True
            result.extend("  ")
            i += 2
            continue
        if ch == "#":
            in_line_comment = True
            result.append(" ")
            i += 1
            continue
        if ch == "/" and nxt == "*":
            in_block_comment = True
            result.extend("  ")
            i += 2
            continue
        if ch == "'":
            in_single = True
            result.append(" ")
            i += 1
            continue
        if ch == '"':
            in_double = True
            result.append(" ")
            i += 1
            continue
        if ch == "`":
            in_backtick = True
            result.append(" ")
            i += 1
            continue

        result.append(ch)
        i += 1

    return "".join(result)


def validate_select_only(sql: str) -> str:
    stripped = sql.strip()
    if not stripped:
        raise ValueError("SQL is empty")

    guard_sql = strip_comments_and_literals(stripped)
    single_statement = guard_sql.strip().rstrip(";").strip()
    if ";" in single_statement:
        raise ValueError("Only one SELECT statement is allowed")

    if not re.match(r"^(SELECT|WITH)\b", single_statement, flags=re.IGNORECASE):
        raise ValueError("Only SELECT/WITH read-only queries are allowed")

    tokens = set(re.findall(r"\b[A-Z_]+\b", single_statement.upper()))
    forbidden = sorted(tokens & FORBIDDEN_SQL_TOKENS)
    if forbidden:
        raise ValueError(f"Forbidden SQL token(s) for read-only mode: {', '.join(forbidden)}")

    return stripped


def load_sql(args: argparse.Namespace) -> str:
    if args.sql_file:
        return repo_path(args.sql_file, must_exist=True).read_text(encoding="utf-8")
    return args.sql


def value_to_text(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, (dict, list, tuple)):
        return json.dumps(value, ensure_ascii=False, default=str)
    return str(value)


def rows_to_dicts(rows: Iterable[bigquery.table.Row]) -> list[dict[str, str]]:
    output: list[dict[str, str]] = []
    for row in rows:
        output.append({key: value_to_text(value) for key, value in row.items()})
    return output


def print_table(rows: list[dict[str, str]], field_names: list[str]) -> None:
    if not field_names:
        print("(no columns)")
        return
    if not rows:
        print("(no rows)")
        return

    widths = {name: len(name) for name in field_names}
    for row in rows:
        for name in field_names:
            widths[name] = min(max(widths[name], len(row.get(name, ""))), 80)

    def trim(text: str, width: int) -> str:
        return text if len(text) <= width else text[: width - 1] + "..."

    header = " | ".join(name.ljust(widths[name]) for name in field_names)
    divider = "-+-".join("-" * widths[name] for name in field_names)
    print(header)
    print(divider)
    for row in rows:
        print(" | ".join(trim(row.get(name, ""), widths[name]).ljust(widths[name]) for name in field_names))


def write_csv(path: Path, rows: list[dict[str, str]], field_names: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=field_names, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def print_csv(rows: list[dict[str, str]], field_names: list[str]) -> None:
    writer = csv.DictWriter(sys.stdout, fieldnames=field_names, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


def truncation_warning(total_rows: int | None, returned: int, max_rows: int) -> str | None:
    """Cảnh báo khi --max-rows cắt bớt kết quả. Trước đây cắt IM LẶNG (mặc định 100 dòng):
    CSV trông như đủ mà thiếu phần đuôi — không lỗi, chỉ sai."""
    if total_rows is None or total_rows <= returned:
        return None
    return (
        f"⚠️ CẢNH BÁO — KẾT QUẢ BỊ CẮT CỤT: truy vấn trả {total_rows:,} dòng nhưng chỉ lấy "
        f"{returned:,} (--max-rows {max_rows:,}). Mọi tổng/đếm từ đầu ra này đều THIẾU. "
        f"Chạy lại với --max-rows {total_rows} (truy vấn chạy lại, quét byte như lần này)."
    )


def format_bytes(value: int) -> str:
    gib = value / (1024 ** 3)
    return f"{value:,} bytes ({gib:.3f} GiB)"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run cost-guarded SELECT queries against GA4 BigQuery export.")
    sql_group = parser.add_mutually_exclusive_group(required=True)
    sql_group.add_argument("--sql", help="SQL query text. Only SELECT/WITH is allowed.")
    sql_group.add_argument("--sql-file", help="Repo-relative path to a UTF-8 SQL file.")
    parser.add_argument("--out", help="Repo-relative CSV output path.")
    parser.add_argument("--format", choices=("table", "csv"), default="table", help="Stdout format. Default: table.")
    parser.add_argument("--max-rows", type=int, default=100, help="Maximum rows to fetch/write. Default: 100.")
    parser.add_argument("--max-gb", type=float, default=5.0, help="maximum_bytes_billed in GiB. Default: 5.")
    parser.add_argument("--dry-run", action="store_true", help="Estimate bytes scanned and do not execute.")
    parser.add_argument("--project", default=None,
                        help="Dự án tính tiền truy vấn. Bỏ trống = khai của sản phẩm đang chạy (config/projects.json → ga4_billing_project).")
    parser.add_argument("--product", "-P", default=None,
                        help="Mã sản phẩm cần lấy nguồn GA4. Bỏ trống = sản phẩm đang focus (nhiều sản phẩm hoạt động → báo lỗi, không tự chọn).")
    parser.add_argument("--sa", default=None,
                        help="Repo-relative service-account key. Bỏ trống = khai của sản phẩm đang chạy "
                             f"(config/projects.json → ga4_sa_key), không khai thì {DEFAULT_SA}.")
    parser.add_argument("--dataset", default=None,
                        help="PROJECT.DATASET chứa data GA4. Bỏ trống = khai của sản phẩm đang chạy (config/projects.json → ga4_dataset).")
    return parser


def main() -> int:
    configure_windows_utf8()
    parser = build_parser()
    args = parser.parse_args()

    # Nguồn GA4 giải theo SẢN PHẨM lúc chạy (không phải lúc import): mỗi app là một property
    # GA4 riêng, nên dataset dùng chung = sản phẩm này đọc số của sản phẩm khác mà không có
    # cảnh báo nào, và hoá đơn truy vấn ghi sai dự án.
    if not args.project or not args.dataset or not args.sa:
        _code = getattr(args, "product", None) or focus()
        _proj, _ds = bq_defaults(_code)
        args.project = args.project or _proj
        args.dataset = args.dataset or _ds
        # Chìa khoá cũng theo SẢN PHẨM: mỗi app có thể nằm trong một dự án GCP riêng, nên một
        # chìa dùng chung nghĩa là lệnh cho app này xác thực bằng chìa của app khác — thất bại
        # ở tầng quyền chứ không nói rõ là khai thiếu. Chưa khai `ga4_sa_key` thì lùi về chìa
        # dùng chung, giữ nguyên hành vi cũ cho các sản phẩm đang dùng nó.
        args.sa = args.sa or project_field_or_none("ga4_sa_key", _code) or DEFAULT_SA

    if args.max_rows <= 0:
        parser.error("--max-rows must be a positive integer")
    if args.max_gb <= 0:
        parser.error("--max-gb must be greater than 0")

    try:
        sql = validate_select_only(load_sql(args))
        sa_path = repo_path(args.sa, must_exist=True)
        out_path = repo_path(args.out) if args.out else None
        dataset_ref = parse_dataset_ref(args.dataset, args.project)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    credentials = service_account.Credentials.from_service_account_file(str(sa_path))
    client = bigquery.Client(project=args.project, credentials=credentials)

    try:
        dataset = client.get_dataset(dataset_ref)
        location = dataset.location
    except Exception as exc:
        print(f"Error: cannot access dataset {args.dataset}: {exc}", file=sys.stderr)
        return 1

    max_bytes = int(args.max_gb * 1024 ** 3)
    job_config = bigquery.QueryJobConfig(
        default_dataset=dataset_ref,
        dry_run=args.dry_run,
        maximum_bytes_billed=max_bytes,
        use_query_cache=False,
    )

    try:
        job = client.query(sql, job_config=job_config, location=location)
        if args.dry_run:
            estimated = int(job.total_bytes_processed or 0)
            print(f"Dry run only. Estimated bytes processed: {format_bytes(estimated)}", file=sys.stderr)
            print(f"maximum_bytes_billed: {format_bytes(max_bytes)}", file=sys.stderr)
            return 0

        row_iter = job.result(max_results=args.max_rows)
        field_names = [field.name for field in row_iter.schema]
        rows = rows_to_dicts(row_iter)
        processed = int(job.total_bytes_processed or 0)
        billed = int(job.total_bytes_billed or 0)

        print(f"Bytes processed: {format_bytes(processed)}", file=sys.stderr)
        print(f"Bytes billed: {format_bytes(billed)}", file=sys.stderr)
        total_rows = getattr(row_iter, "total_rows", None)
        print(f"Rows returned: {len(rows)} (max {args.max_rows}; result total {total_rows})", file=sys.stderr)
        warning = truncation_warning(total_rows, len(rows), args.max_rows)
        if warning:
            print(warning, file=sys.stderr)

        if out_path:
            write_csv(out_path, rows, field_names)
            print(f"CSV written: {out_path.relative_to(REPO_ROOT)}", file=sys.stderr)

        if args.format == "csv":
            print_csv(rows, field_names)
        else:
            print_table(rows, field_names)
        return 0
    except Exception as exc:
        print(f"Error: query failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
