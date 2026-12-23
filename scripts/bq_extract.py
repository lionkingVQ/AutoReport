#!/usr/bin/env python3
"""Registry runner for governed BigQuery extracts."""
import argparse
import json
import os
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path


SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
DEFAULT_REGISTRY = "config/bq_query_registry.json"

sys.path.insert(0, str(SCRIPT_DIR))
from product import focus  # noqa: E402


if sys.platform == "win32":
    try:
        sys.stdin.reconfigure(encoding="utf-8")
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


def repo_path(path_text):
    path = Path(path_text)
    if path.is_absolute():
        resolved = path.resolve()
    else:
        resolved = (REPO_ROOT / path).resolve()
    try:
        resolved.relative_to(REPO_ROOT)
    except ValueError as exc:
        raise ValueError(f"Path escapes repo root: {path_text}") from exc
    return resolved


def _check_product_scope(entry_id, values):
    """Chặn đường dẫn dữ liệu KHÔNG có chiều sản phẩm.

    `Raw Data/...` trần là đường dẫn của thời một-sản-phẩm. Để nguyên thì entry ghi ra một
    thư mục ở gốc repo mà không skill nào đọc, và sản phẩm thứ hai ghi đè đúng file của sản
    phẩm thứ nhất (cùng tên, cùng chỗ) — sai mà không báo. Đúng: `products/{product}/Raw Data/...`.
    """
    for value in values:
        if not isinstance(value, str):
            continue
        for area in ("Raw Data/", "Reports/", "Audited/", "Finalized/"):
            if value.startswith(area):
                raise ValueError(
                    f"{entry_id}: đường dẫn '{value}' thiếu chiều sản phẩm. "
                    f"Viết 'products/{{product}}/{area}...' — bộ chạy tự thay {{product}} bằng mã "
                    "sản phẩm đang chạy. Để trần thì sản phẩm thứ hai ghi đè file của sản phẩm thứ nhất."
                )


def load_registry(path_text):
    path = repo_path(path_text)
    with path.open("r", encoding="utf-8-sig") as handle:
        registry = json.load(handle)
    entries = registry.get("entries")
    if not isinstance(entries, list):
        raise ValueError("Registry must contain entries array")
    seen = set()
    for entry in entries:
        entry_id = entry.get("id")
        if not isinstance(entry_id, str) or not entry_id:
            raise ValueError("Every registry entry needs a non-empty id")
        if entry_id in seen:
            raise ValueError(f"Duplicate entry id: {entry_id}")
        seen.add(entry_id)
        builder = entry.get("builder")
        if not isinstance(builder, list) or not builder or not all(isinstance(item, str) for item in builder):
            raise ValueError(f"{entry_id}: builder must be a non-empty string array")
        period_args = entry.get("period_args", [])
        if not isinstance(period_args, list) or not all(isinstance(item, str) for item in period_args):
            raise ValueError(f"{entry_id}: period_args must be a string array")
        _check_product_scope(entry_id, [entry.get("output", "")] + list(period_args) + list(builder))
    return registry


def latest_closed_month(today=None):
    today = today or date.today()
    first_this_month = today.replace(day=1)
    last_closed = first_this_month - timedelta(days=1)
    return f"{last_closed.year:04d}-{last_closed.month:02d}"


def month_end(year, month):
    if month == 12:
        return date(year, 12, 31)
    return date(year, month + 1, 1) - timedelta(days=1)


def parse_date(value, label):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise ValueError(f"{label} must be YYYY-MM-DD: {value}") from exc


def resolve_period(period_text):
    text = (period_text or latest_closed_month()).strip()

    month_match = re.fullmatch(r"(\d{4})-(\d{2})", text)
    if month_match:
        year = int(month_match.group(1))
        month = int(month_match.group(2))
        if month < 1 or month > 12:
            raise ValueError(f"Invalid month period: {text}")
        start = date(year, month, 1)
        end = month_end(year, month)
        return {
            "start": start,
            "end": end,
            "label": f"{year:04d}-{month:02d}",
            "month": f"{year:04d}-{month:02d}",
        }

    quarter_match = re.fullmatch(r"(\d{4})-Q([1-4])", text, re.IGNORECASE)
    if quarter_match:
        year = int(quarter_match.group(1))
        quarter = int(quarter_match.group(2))
        start_month = (quarter - 1) * 3 + 1
        end_month = start_month + 2
        return {
            "start": date(year, start_month, 1),
            "end": month_end(year, end_month),
            "label": f"{year:04d}-Q{quarter}",
            "month": f"{year:04d}-Q{quarter}",
        }

    range_match = re.fullmatch(r"(\d{4}-\d{2}-\d{2}):(\d{4}-\d{2}-\d{2})", text)
    if range_match:
        start = parse_date(range_match.group(1), "range start")
        end = parse_date(range_match.group(2), "range end")
        if start > end:
            raise ValueError(f"Period start must be on or before end: {text}")
        return {
            "start": start,
            "end": end,
            "label": f"{start:%Y%m%d}_{end:%Y%m%d}",
            "month": f"{start:%Y%m%d}_{end:%Y%m%d}",
        }

    raise ValueError("Period must be YYYY-MM, YYYY-Qn, or YYYY-MM-DD:YYYY-MM-DD")


def template_context(period_info, extra=None):
    start = period_info["start"]
    end = period_info["end"]
    context = {
        "start": start.isoformat(),
        "end": end.isoformat(),
        "month": period_info["month"],
        "period": period_info["label"],
        "start_suffix": start.strftime("%Y%m%d"),
        "end_suffix": end.strftime("%Y%m%d"),
        "month_us": f"{start:%Y_%m}",
        "start_suffix=YYYYMMDD": start.strftime("%Y%m%d"),
        "end_suffix=YYYYMMDD": end.strftime("%Y%m%d"),
    }
    if extra:
        for key, value in extra.items():
            context[str(key)] = str(value)
    return context


def render_text(value, context):
    output = value
    for key, replacement in context.items():
        output = output.replace("{" + key + "}", replacement)
    return output


def render_list(values, context):
    return [render_text(value, context) for value in values]


def matrix_combinations(matrix):
    if not matrix:
        return [{}]
    if not isinstance(matrix, dict):
        raise ValueError("matrix must be an object")
    keys = list(matrix.keys())
    combos = [{}]
    for key in keys:
        values = matrix[key]
        if not isinstance(values, list) or not values:
            raise ValueError(f"matrix.{key} must be a non-empty array")
        next_combos = []
        for combo in combos:
            for value in values:
                new_combo = dict(combo)
                new_combo[key] = value
                next_combos.append(new_combo)
        combos = next_combos
    return combos


def command_for_builder(builder):
    if not builder:
        raise ValueError("empty builder")
    first = builder[0].lower()
    if first in {"python", "python3", "py"}:
        return [sys.executable] + builder[1:]
    if builder[0].endswith(".py"):
        return [sys.executable] + builder
    return list(builder)


def command_display(command):
    return subprocess.list2cmdline(command)


def stderr_tail(stderr_text):
    lines = [line.strip() for line in (stderr_text or "").splitlines() if line.strip()]
    return " | ".join(lines[-8:])


def truncate(value, width):
    text = str(value or "")
    if len(text) <= width:
        return text
    return text[: max(0, width - 3)] + "..."


def print_summary(results):
    print("")
    print("Summary")
    headers = ["id", "status", "code", "output", "stderr_tail"]
    rows = []
    for result in results:
        rows.append(
            [
                result["run_id"],
                "ok" if result["ok"] else "failed",
                str(result["returncode"]),
                result.get("output") or "",
                result.get("stderr_tail") or "",
            ]
        )
    widths = [len(header) for header in headers]
    caps = [36, 10, 6, 52, 96]
    for row in rows:
        for index, cell in enumerate(row):
            widths[index] = min(max(widths[index], len(cell)), caps[index])
    print(" | ".join(headers[index].ljust(widths[index]) for index in range(len(headers))))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(" | ".join(truncate(row[index], widths[index]).ljust(widths[index]) for index in range(len(headers))))


def selected_entries(registry, only_text):
    entries = registry.get("entries", [])
    if not only_text:
        return entries
    requested = [item.strip() for item in only_text.split(",") if item.strip()]
    by_id = {entry["id"]: entry for entry in entries}
    missing = [entry_id for entry_id in requested if entry_id not in by_id]
    if missing:
        raise ValueError(f"Unknown --only id(s): {', '.join(missing)}")
    return [by_id[entry_id] for entry_id in requested]


def list_entries(registry):
    entries = registry.get("entries", [])
    if not entries:
        print("(registry has no entries)")
        return
    for entry in entries:
        builder = " ".join(entry.get("builder", []))
        matrix = entry.get("matrix")
        matrix_note = ""
        if matrix:
            parts = []
            for key, values in matrix.items():
                parts.append(f"{key}={','.join(str(value) for value in values)}")
            matrix_note = " | matrix: " + "; ".join(parts)
        print(f"{entry.get('id')} | {entry.get('description', '')}")
        print(f"  builder: {builder}")
        print(f"  cadence: {entry.get('cadence', '')}{matrix_note}")


def credential_path(registry, entry):
    """Chìa cho lượt chạy này, ưu tiên chìa RIÊNG của sản phẩm.

    Sổ `config/bq_query_registry.json` chỉ khai MỘT chìa ở mức gốc, vốn là chìa của dự án
    GCP dùng chung. Sản phẩm có dự án GCP RIÊNG (khai `ga4_sa_key` trong
    config/projects.json) mà vẫn dùng chìa gốc thì mọi truy vấn trả
    `403 bigquery.datasets.get denied` — và lỗi đó đọc y như "chưa được cấp quyền", nên
    dễ đi xin quyền thay vì sửa chỗ chọn chìa. Đo 16/09/2026 trên một sản phẩm: chìa
    riêng của nó `list_datasets` + `get_dataset` + dry-run đều chạy, nhưng đường qua sổ
    này lại nạp chìa của dự án khác.

    Thứ tự: chìa khai riêng cho entry → chìa của sản phẩm đang chạy → chìa gốc của sổ.
    """
    sa = entry.get("sa")
    if not sa:
        code = os.environ.get("PRODUCT_CODE_RUN")
        if code:
            try:
                sys.path.insert(0, str(SCRIPT_DIR))
                from registry import project_field  # noqa: PLC0415
                sa = project_field("ga4_sa_key", code=code)
            except Exception:                                      # noqa: BLE001
                sa = None
    sa = sa or registry.get("sa")
    if not sa:
        return None
    return repo_path(sa)


def build_runs(registry, entries, period_info, dry_run, max_gb, product):
    runs = []
    for entry in entries:
        for combo in matrix_combinations(entry.get("matrix")):
            context = template_context(period_info, dict(combo, product=product))
            run_id = entry["id"]
            if combo:
                combo_text = ",".join(f"{key}={combo[key]}" for key in combo)
                run_id = f"{run_id}[{combo_text}]"

            builder = render_list(entry.get("builder", []), context)
            command = command_for_builder(builder)
            command.extend(render_list(entry.get("period_args", []), context))

            if dry_run:
                if entry.get("supports_dry_run", False):
                    command.append("--dry-run")
                else:
                    runs.append(
                        {
                            "run_id": run_id,
                            "entry": entry,
                            "command": None,
                            "output": render_text(entry.get("output", ""), context),
                            "preflight_error": "Entry does not support --dry-run; real query was not executed.",
                        }
                    )
                    continue

            if entry.get("supports_max_gb", False):
                effective_max_gb = max_gb if max_gb is not None else entry.get("max_gb")
                if effective_max_gb is not None:
                    command.extend(["--max-gb", str(effective_max_gb)])

            runs.append(
                {
                    "run_id": run_id,
                    "entry": entry,
                    "command": command,
                    "output": render_text(entry.get("output", ""), context),
                    "preflight_error": None,
                }
            )
    return runs


def run_one(registry, run):
    entry = run["entry"]
    run_id = run["run_id"]
    if run.get("preflight_error"):
        return {
            "run_id": run_id,
            "returncode": 2,
            "ok": False,
            "stdout": "",
            "stderr": run["preflight_error"],
            "stderr_tail": run["preflight_error"],
            "output": run.get("output", ""),
        }

    sa_path = credential_path(registry, entry)
    if sa_path is not None and not sa_path.exists():
        message = f"Service account file not found: {sa_path.relative_to(REPO_ROOT)}"
        return {
            "run_id": run_id,
            "returncode": 2,
            "ok": False,
            "stdout": "",
            "stderr": message,
            "stderr_tail": message,
            "output": run.get("output", ""),
        }

    env = os.environ.copy()
    if sa_path is not None:
        env["GOOGLE_APPLICATION_CREDENTIALS"] = str(sa_path)
    env["BQ_REGISTRY_RUN"] = "1"  # cờ cho hook bq_query_guard: lượt này đã đi qua registry
    product_code = os.environ.get("PRODUCT_CODE_RUN")
    if product_code:
        env["PROJECT_CODE"] = product_code  # script con giải nguồn GA4 + đường ghi theo ĐÚNG sản phẩm này

    command = run["command"]
    print("")
    print(f"== {run_id} ==")
    print(f"command: {command_display(command)}")
    completed = subprocess.run(
        command,
        cwd=str(REPO_ROOT),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if completed.stdout:
        print(completed.stdout, end="" if completed.stdout.endswith("\n") else "\n")
    if completed.stderr:
        print(completed.stderr, file=sys.stderr, end="" if completed.stderr.endswith("\n") else "\n")
    return {
        "run_id": run_id,
        "returncode": completed.returncode,
        "ok": completed.returncode == 0,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
        "stderr_tail": stderr_tail(completed.stderr),
        "output": run.get("output", ""),
    }


def build_parser():
    parser = argparse.ArgumentParser(description="Run governed BigQuery extracts from config/bq_query_registry.json.")
    parser.add_argument("--list", action="store_true", help="Print registered extract ids and exit.")
    parser.add_argument("--period", help="YYYY-MM, YYYY-Qn, or YYYY-MM-DD:YYYY-MM-DD. Default: latest closed month.")
    parser.add_argument("--only", help="Comma-separated registry id list to run.")
    parser.add_argument("--dry-run", action="store_true", help="Pass --dry-run to registered builders; never execute real queries.")
    parser.add_argument("--max-gb", type=float, help="Override per-entry max_gb guard for builders that support it.")
    parser.add_argument("--product", "-P", default=None,
                        help="Mã sản phẩm cần kéo. Bỏ trống = sản phẩm đang focus (nhiều sản phẩm hoạt động → báo lỗi, không tự chọn).")
    parser.add_argument("--registry", default=DEFAULT_REGISTRY, help=f"Repo-relative registry path. Default: {DEFAULT_REGISTRY}.")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    if args.max_gb is not None and args.max_gb <= 0:
        parser.error("--max-gb must be greater than 0")

    try:
        product_code = args.product or focus()
        registry = load_registry(args.registry)
        if args.list:
            list_entries(registry)
            return 0
        period_info = resolve_period(args.period)
        entries = selected_entries(registry, args.only)
        runs = build_runs(registry, entries, period_info, args.dry_run, args.max_gb, product_code)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    os.environ["PRODUCT_CODE_RUN"] = product_code
    print(
        "BQ registry run: "
        f"product={product_code} period={period_info['label']} start={period_info['start'].isoformat()} end={period_info['end'].isoformat()} "
        f"dry_run={'true' if args.dry_run else 'false'}"
    )
    results = []
    for run in runs:
        results.append(run_one(registry, run))
    print_summary(results)
    return 1 if any(not result["ok"] for result in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
