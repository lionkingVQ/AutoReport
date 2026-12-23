#!/usr/bin/env python3
"""Fetch and cache daily FX rates for paid-ads currency methodology.

Public sources:
  Primary: Stooq daily CSV, Close column
  Historical fallback: currency-api via jsDelivr
  Latest fallback: open.er-api.com latest/USD JSON

CLI:
  python scripts/fx_rate.py --date 2026-07-15
  python scripts/fx_rate.py --from 2026-07-01 --to 2026-07-15 --avg
  python scripts/fx_rate.py --from 2026-07-01 --to 2026-07-15 --avg --json

Default output:
  Raw Data/FX/usdvnd_daily.csv

Notes:
  - USD/VND is the supported production pair; --base/--quote are kept generic.
  - Stooq may return only trading days; single-date requests use the nearest prior
    available day when the requested day has no row.
  - The script never hardcodes an exchange-rate value. Every printed/cache rate
    includes source and fetched_at.
  - Set FX_RATE_FORCE_OFFLINE=1 to smoke-test cache fallback without changing code.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import sys
import tempfile
import time
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Iterable

import requests

import sys as _sys_mp
from pathlib import Path as _Path_mp
_sys_mp.path.insert(0, str(_Path_mp(__file__).resolve().parents[0]))
from product import file_prefix, focus, raw_dir  # noqa: E402



# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


ROOT = Path(__file__).resolve().parents[1]
FX_DIR = raw_dir("FX", code=PROJECT)
CACHE_FIELDS = ["date", "base", "quote", "rate", "source", "fetched_at"]
REQUEST_TIMEOUT_SECONDS = 20
PRIOR_LOOKBACK_DAYS = 14
STOOQ_URL = "https://stooq.com/q/d/l/"
OPEN_ER_API_URL_TEMPLATE = "https://open.er-api.com/v6/latest/{base}"
CURRENCY_API_URL_TEMPLATE = (
    "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@{day}"
    "/v1/currencies/{base}.json"
)


class FxRateError(RuntimeError):
    """Raised when no online/cache path can satisfy the requested window."""


class FetchError(RuntimeError):
    """Raised for one public-source fetch failure."""


@dataclass(frozen=True)
class FxRate:
    day: date
    base: str
    quote: str
    rate: Decimal
    source: str
    fetched_at: str

    def cache_key(self) -> str:
        return self.day.isoformat()

    def to_csv_row(self) -> dict[str, str]:
        return {
            "date": self.day.isoformat(),
            "base": self.base,
            "quote": self.quote,
            "rate": decimal_to_text(self.rate),
            "source": self.source,
            "fetched_at": self.fetched_at,
        }

    def to_json_obj(self) -> dict[str, str]:
        return self.to_csv_row()


@dataclass
class ResolveResult:
    rows: list[FxRate]
    warnings: list[str]
    source_errors: list[str]
    requested_date: date | None = None
    used_prior_date: bool = False


def cache_path(base: str, quote: str) -> Path:
    return FX_DIR / f"{base.lower()}{quote.lower()}_daily.csv"


def today_iso() -> str:
    return date.today().isoformat()


def parse_day(value: str, flag: str) -> date:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise SystemExit(f"{flag} phải dùng format YYYY-MM-DD") from exc


def parse_source_day(value: str, source: str) -> date:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise FetchError(f"{source}: ngày `{value}` không đúng format YYYY-MM-DD") from exc


def iter_days(start: date, end: date) -> Iterable[date]:
    current = start
    while current <= end:
        yield current
        current += timedelta(days=1)


def decimal_to_text(value: Decimal) -> str:
    text = format(value, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text


def parse_rate(value: object, source: str) -> Decimal:
    try:
        rate = Decimal(str(value))
    except (InvalidOperation, ValueError) as exc:
        raise FetchError(f"{source}: không parse được rate `{value}`") from exc
    if rate <= 0:
        raise FetchError(f"{source}: rate không hợp lệ `{value}`")
    return rate


def human_rate(value: Decimal) -> str:
    return f"{value:,.2f}"


def compact_text(text: str, limit: int = 180) -> str:
    one_line = " ".join(text.split())
    if len(one_line) <= limit:
        return one_line
    return one_line[:limit] + "..."


def request_get(session: requests.Session, url: str, *, params: dict[str, str] | None = None) -> requests.Response:
    if os.environ.get("FX_RATE_FORCE_OFFLINE"):
        raise FetchError("FX_RATE_FORCE_OFFLINE=1")
    try:
        response = session.get(
            url,
            params=params,
            timeout=REQUEST_TIMEOUT_SECONDS,
            headers={"User-Agent": "mazii-strategy-fx-rate/1.0"},
        )
        response.raise_for_status()
        return response
    except requests.RequestException as exc:
        raise FetchError(str(exc)) from exc


def fetch_stooq(base: str, quote: str, start: date, end: date, fetched_at: str) -> list[FxRate]:
    session = requests.Session()
    symbol = f"{base}{quote}".lower()
    params = {
        "s": symbol,
        "i": "d",
        "d1": start.strftime("%Y%m%d"),
        "d2": end.strftime("%Y%m%d"),
    }
    response = request_get(session, STOOQ_URL, params=params)
    text = response.text
    if not text.lstrip().startswith("Date,"):
        raise FetchError(f"Stooq không trả CSV: {compact_text(text)}")

    rows: list[FxRate] = []
    source = f"stooq:{response.url}"
    reader = csv.DictReader(io.StringIO(text))
    for row in reader:
        raw_day = (row.get("Date") or "").strip()
        raw_close = (row.get("Close") or "").strip()
        if not raw_day or not raw_close or raw_close.upper() == "N/D":
            continue
        try:
            day = datetime.strptime(raw_day, "%Y-%m-%d").date()
        except ValueError:
            continue
        if start <= day <= end:
            rows.append(
                FxRate(
                    day=day,
                    base=base,
                    quote=quote,
                    rate=parse_rate(raw_close, source),
                    source=source,
                    fetched_at=fetched_at,
                )
            )
    if not rows:
        raise FetchError("Stooq không có row trong window yêu cầu")
    return rows


def fetch_currency_api_dates(
    base: str,
    quote: str,
    days: Iterable[date],
    fetched_at: str,
) -> list[FxRate]:
    session = requests.Session()
    rows: list[FxRate] = []
    errors: list[str] = []
    base_key = base.lower()
    quote_key = quote.lower()
    for day in days:
        url = CURRENCY_API_URL_TEMPLATE.format(day=day.isoformat(), base=base_key)
        try:
            response = request_get(session, url)
            payload = response.json()
            source_day = parse_source_day(str(payload.get("date") or ""), "currency-api")
            rates = payload.get(base_key)
            if not isinstance(rates, dict) or quote_key not in rates:
                raise FetchError(f"currency-api thiếu rates.{quote_key}")
            rows.append(
                FxRate(
                    day=source_day,
                    base=base,
                    quote=quote,
                    rate=parse_rate(rates[quote_key], "currency-api"),
                    source=f"currency-api-jsdelivr:{response.url}",
                    fetched_at=fetched_at,
                )
            )
        except (FetchError, ValueError, json.JSONDecodeError) as exc:
            errors.append(f"{day.isoformat()}: {exc}")
    if not rows:
        detail = "; ".join(errors[:3])
        if len(errors) > 3:
            detail += f"; ... thêm {len(errors) - 3} lỗi"
        raise FetchError(f"currency-api không trả row nào. {detail}")
    return rows


def fetch_open_er_latest(base: str, quote: str, fetched_at: str) -> FxRate:
    session = requests.Session()
    url = OPEN_ER_API_URL_TEMPLATE.format(base=base)
    response = request_get(session, url)
    try:
        payload = response.json()
    except json.JSONDecodeError as exc:
        raise FetchError(f"open.er-api không trả JSON: {compact_text(response.text)}") from exc
    if payload.get("result") != "success":
        raise FetchError(f"open.er-api result={payload.get('result')}")
    rates = payload.get("rates")
    if not isinstance(rates, dict) or quote not in rates:
        raise FetchError(f"open.er-api thiếu rates.{quote}")

    latest_text = str(payload.get("time_last_update_utc") or "")
    try:
        latest_day = datetime.strptime(latest_text, "%a, %d %b %Y %H:%M:%S %z").date()
    except ValueError:
        latest_day = date.today()

    return FxRate(
        day=latest_day,
        base=base,
        quote=quote,
        rate=parse_rate(rates[quote], "open.er-api"),
        source=f"open-er-api:{response.url}",
        fetched_at=fetched_at,
    )


def read_cache(base: str, quote: str) -> dict[str, FxRate]:
    path = cache_path(base, quote)
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != CACHE_FIELDS:
            raise FxRateError(
                f"Cache schema không đúng ở {path}: {reader.fieldnames}; cần {CACHE_FIELDS}"
            )
        rows: dict[str, FxRate] = {}
        for row in reader:
            if (row.get("base") or "").upper() != base or (row.get("quote") or "").upper() != quote:
                continue
            raw_day = row.get("date") or ""
            try:
                day = parse_day(raw_day, "cache.date")
                rate = parse_rate(row.get("rate") or "", "cache")
            except (SystemExit, FetchError):
                continue
            rows[day.isoformat()] = FxRate(
                day=day,
                base=base,
                quote=quote,
                rate=rate,
                source=row.get("source") or "cache-unknown-source",
                fetched_at=row.get("fetched_at") or "",
            )
    return rows


def upsert_cache(base: str, quote: str, new_rows: Iterable[FxRate]) -> None:
    rows = read_cache(base, quote)
    for row in new_rows:
        rows[row.cache_key()] = row

    path = cache_path(base, quote)
    path.parent.mkdir(parents=True, exist_ok=True)
    # Ghi NGUYÊN TỬ: tệp tạm cùng thư mục rồi `os.replace`. Cache tỷ giá là tệp CHUNG toàn danh mục (scope global)
    # mà `clean_paid_ads.py` của mọi sản phẩm đọc; khi nhiều sản phẩm chạy song song, ghi thẳng bằng "w" để lộ
    # tệp ghi dở (cắt cụt) cho người đọc. Tên tệp tạm khớp `*.csv.tmp*` trong .gitignore nên có sót cũng không vào git.
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=f"{path.name}.tmp")   # tên DUY NHẤT (cả giữa các luồng)
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=CACHE_FIELDS, lineterminator="\n")
            writer.writeheader()
            for key in sorted(rows):
                writer.writerow(rows[key].to_csv_row())
        try:
            os.chmod(tmp, 0o644)          # mkstemp tạo 0600; giữ quyền như tệp mở bằng "w" thường
        except OSError:
            pass
        for attempt in range(6):          # Windows từ chối thay khi đích đang được tiến trình khác mở đọc
            try:
                os.replace(tmp, path)
                break
            except PermissionError:
                if attempt == 5:
                    raise
                time.sleep(0.05 * (attempt + 1))
    finally:
        try:
            tmp.unlink()
        except OSError:
            pass


def try_fetch_online_range(base: str, quote: str, start: date, end: date) -> tuple[dict[str, FxRate], list[str]]:
    fetched_at = today_iso()
    fetched: dict[str, FxRate] = {}
    errors: list[str] = []

    try:
        for row in fetch_stooq(base, quote, start, end, fetched_at):
            fetched[row.cache_key()] = row
    except FetchError as exc:
        errors.append(f"stooq: {exc}")

    missing_days = [day for day in iter_days(start, end) if day.isoformat() not in fetched]
    if missing_days:
        try:
            for row in fetch_currency_api_dates(base, quote, missing_days, fetched_at):
                fetched[row.cache_key()] = row
        except FetchError as exc:
            errors.append(f"currency-api-jsdelivr: {exc}")

    missing_keys = {day.isoformat() for day in iter_days(start, end)} - set(fetched)
    if missing_keys:
        try:
            row = fetch_open_er_latest(base, quote, fetched_at)
            if row.cache_key() in missing_keys:
                fetched[row.cache_key()] = row
        except FetchError as exc:
            errors.append(f"open-er-api: {exc}")

    if fetched:
        upsert_cache(base, quote, fetched.values())
    return fetched, errors


def resolve_range(base: str, quote: str, start: date, end: date) -> ResolveResult:
    cache = read_cache(base, quote)
    warnings: list[str] = []
    fetched, errors = try_fetch_online_range(base, quote, start, end)

    rows_by_day = dict(fetched)
    missing = [day for day in iter_days(start, end) if day.isoformat() not in rows_by_day]
    cache_hits = 0
    for day in missing:
        cached = cache.get(day.isoformat())
        if cached:
            rows_by_day[day.isoformat()] = cached
            cache_hits += 1

    still_missing = [day.isoformat() for day in iter_days(start, end) if day.isoformat() not in rows_by_day]
    # MỘT NGÀY HỔNG GIỮA WINDOW KHÔNG ĐƯỢC LÀM ĐỔ CẢ KỲ. Nguồn công khai có ngày không phát
    # bản (đo 07/09/2026: `currency-api@2026-08-19` trả 404 trong khi 18 và 20 đều 200, và
    # stooq thì chặn bằng phép thử JavaScript), nên đòi ĐỦ 31/31 ngày là để một lỗ hổng của
    # nguồn chặn cả bình quân tháng — trong khi tỷ giá hai ngày kề nhau lệch dưới 0,5%.
    # Cách xử: mang tỷ giá của NGÀY LIỀN TRƯỚC sang, ghi rõ trong cột `source` là mang sang
    # và nói ra trong phần cảnh báo. KHÔNG ghi dòng mang-sang vào sổ cache (`upsert_cache` chỉ
    # nhận `fetched`): sổ là bản ghi của nguồn, mang sang là phép tính của người đọc.
    carried: list[str] = []
    if still_missing:
        pool = dict(rows_by_day)
        pool.update({k: v for k, v in cache.items() if k not in pool})
        for key in list(still_missing):
            prior = nearest_prior(pool, date.fromisoformat(key))
            if prior is None:
                continue
            rows_by_day[key] = FxRate(
                day=date.fromisoformat(key), base=prior.base, quote=prior.quote,
                rate=prior.rate, fetched_at=prior.fetched_at,
                source=f"carry-forward:{prior.day.isoformat()} ({prior.source})",
            )
            carried.append(key)
        still_missing = [d for d in still_missing if d not in set(carried)]
    if carried:
        warnings.append(
            "Nguồn không phát bản cho "
            + ", ".join(carried[:10])
            + ("..." if len(carried) > 10 else "")
            + " — mang tỷ giá ngày liền trước sang cho đúng số ngày của kỳ; "
              "sổ Raw Data/FX KHÔNG ghi dòng mang sang."
        )
    if still_missing:
        if cache_hits:
            warnings.append(
                "Một phần window dùng cache vì online không trả đủ ngày; các ngày còn thiếu vẫn không có cache."
            )
        raise FxRateError(
            "Không lấy được tỷ giá cho ngày: "
            + ", ".join(still_missing[:10])
            + ("..." if len(still_missing) > 10 else "")
            + ". Lỗi nguồn: "
            + " | ".join(errors)
        )
    if not fetched and cache_hits:
        warnings.append("Không refresh được nguồn online, dùng cache hiện có cho toàn bộ window.")
    elif cache_hits:
        warnings.append("Một phần window dùng cache vì online không trả đủ ngày.")

    return ResolveResult(
        rows=[rows_by_day[day.isoformat()] for day in iter_days(start, end)],
        warnings=warnings,
        source_errors=errors,
    )


def resolve_single(base: str, quote: str, requested_day: date) -> ResolveResult:
    cache = read_cache(base, quote)
    fetched_at = today_iso()
    warnings: list[str] = []
    errors: list[str] = []

    online_rows: dict[str, FxRate] = {}
    start = requested_day - timedelta(days=PRIOR_LOOKBACK_DAYS)
    try:
        for row in fetch_stooq(base, quote, start, requested_day, fetched_at):
            online_rows[row.cache_key()] = row
    except FetchError as exc:
        errors.append(f"stooq: {exc}")

    if not online_rows:
        try:
            for row in fetch_currency_api_dates(base, quote, [requested_day], fetched_at):
                online_rows[row.cache_key()] = row
        except FetchError as exc:
            errors.append(f"currency-api-jsdelivr: {exc}")

    if not online_rows:
        try:
            row = fetch_open_er_latest(base, quote, fetched_at)
            if row.day <= requested_day:
                online_rows[row.cache_key()] = row
            else:
                errors.append(
                    f"open-er-api: latest date {row.day.isoformat()} nằm sau requested date {requested_day.isoformat()}"
                )
        except FetchError as exc:
            errors.append(f"open-er-api: {exc}")

    if online_rows:
        upsert_cache(base, quote, online_rows.values())
        selected = nearest_prior(online_rows, requested_day)
        if selected:
            return ResolveResult(
                rows=[selected],
                warnings=warnings,
                source_errors=errors,
                requested_date=requested_day,
                used_prior_date=selected.day != requested_day,
            )

    selected = nearest_prior(cache, requested_day)
    if selected:
        warnings.append("Không refresh được nguồn online, dùng cache hiện có.")
        return ResolveResult(
            rows=[selected],
            warnings=warnings,
            source_errors=errors,
            requested_date=requested_day,
            used_prior_date=selected.day != requested_day,
        )

    raise FxRateError(
        f"Không lấy được tỷ giá {base}/{quote} cho {requested_day.isoformat()} "
        f"và không có cache phù hợp. Lỗi nguồn: {' | '.join(errors)}"
    )


def nearest_prior(rows: dict[str, FxRate], requested_day: date) -> FxRate | None:
    candidates = [row for row in rows.values() if row.day <= requested_day]
    if not candidates:
        return None
    return max(candidates, key=lambda row: row.day)


def average_rate(rows: list[FxRate]) -> Decimal:
    if not rows:
        raise FxRateError("Không có row để tính trung bình")
    total = sum((row.rate for row in rows), Decimal("0"))
    return total / Decimal(len(rows))


def print_human(result: ResolveResult, *, show_avg: bool = False, range_start: date | None = None, range_end: date | None = None) -> None:
    for warning in result.warnings:
        print(f"Cảnh báo: {warning}", file=sys.stderr)

    if result.requested_date is not None:
        row = result.rows[0]
        if result.used_prior_date:
            print(
                f"{row.base}/{row.quote} {result.requested_date.isoformat()} dùng ngày gần nhất trước đó "
                f"{row.day.isoformat()} = {human_rate(row.rate)} {row.quote} "
                f"(source: {row.source}; fetched_at: {row.fetched_at})"
            )
        else:
            print(
                f"{row.base}/{row.quote} {row.day.isoformat()} = {human_rate(row.rate)} {row.quote} "
                f"(source: {row.source}; fetched_at: {row.fetched_at})"
            )
        return

    for row in result.rows:
        print(
            f"{row.day.isoformat()} {row.base}/{row.quote} = {human_rate(row.rate)} {row.quote} "
            f"(source: {row.source}; fetched_at: {row.fetched_at})"
        )

    if show_avg:
        assert range_start is not None and range_end is not None
        avg = average_rate(result.rows)
        source_counts: dict[str, int] = {}
        fetched_dates = sorted({row.fetched_at for row in result.rows})
        for row in result.rows:
            source_name = row.source.split(":", 1)[0]
            source_counts[source_name] = source_counts.get(source_name, 0) + 1
        sources = ", ".join(f"{name}={count}" for name, count in sorted(source_counts.items()))
        fetched_at = ",".join(fetched_dates)
        print(
            f"Trung bình {range_start.isoformat()} đến {range_end.isoformat()} = "
            f"{human_rate(avg)} {result.rows[0].quote}/{result.rows[0].base} "
            f"(n={len(result.rows)}; source: {sources}; fetched_at: {fetched_at})"
        )


def print_json(result: ResolveResult, *, show_avg: bool = False, range_start: date | None = None, range_end: date | None = None) -> None:
    payload: dict[str, object] = {
        "rates": [row.to_json_obj() for row in result.rows],
        "warnings": result.warnings,
        "source_errors": result.source_errors,
    }
    if result.requested_date is not None:
        payload["requested_date"] = result.requested_date.isoformat()
        payload["effective_date"] = result.rows[0].day.isoformat()
        payload["used_prior_date"] = result.used_prior_date
    else:
        assert range_start is not None and range_end is not None
        payload["from"] = range_start.isoformat()
        payload["to"] = range_end.isoformat()
        if show_avg:
            payload["average_rate"] = decimal_to_text(average_rate(result.rows))
            payload["average_source_note"] = "source/fetched_at per row"
    print(json.dumps(payload, ensure_ascii=False, indent=2))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Fetch and cache USD/VND daily exchange rates.")
    parser.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    parser.add_argument("--date", help="Single date, format YYYY-MM-DD.")
    parser.add_argument("--from", dest="from_date", help="Range start date, format YYYY-MM-DD.")
    parser.add_argument("--to", dest="to_date", help="Range end date, format YYYY-MM-DD.")
    parser.add_argument("--avg", action="store_true", help="With --from/--to, also print mean rate over the window.")
    parser.add_argument("--base", default="USD", help="Base currency. Default: USD.")
    parser.add_argument("--quote", default="VND", help="Quote currency. Default: VND.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    base = str(args.base).upper()
    quote = str(args.quote).upper()

    has_single = bool(args.date)
    has_range = bool(args.from_date or args.to_date)
    if has_single == has_range:
        raise SystemExit("Chọn đúng một mode: --date hoặc --from YYYY-MM-DD --to YYYY-MM-DD")
    if has_range and not (args.from_date and args.to_date):
        raise SystemExit("Range cần đủ --from YYYY-MM-DD và --to YYYY-MM-DD")
    if args.avg and not has_range:
        raise SystemExit("--avg chỉ dùng với --from/--to")

    if has_single:
        requested_day = parse_day(args.date, "--date")
        result = resolve_single(base, quote, requested_day)
        if args.json:
            print_json(result)
        else:
            print_human(result)
        return 0

    start = parse_day(args.from_date, "--from")
    end = parse_day(args.to_date, "--to")
    if end < start:
        raise SystemExit("--to phải >= --from")

    result = resolve_range(base, quote, start, end)
    if args.json:
        print_json(result, show_avg=args.avg, range_start=start, range_end=end)
    else:
        print_human(result, show_avg=args.avg, range_start=start, range_end=end)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except FxRateError as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(2) from exc
