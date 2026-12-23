#!/usr/bin/env python3
"""Mô phỏng economics của offer first-purchase trên baseline aggregate.

Script chỉ dùng Python stdlib và không chứa tên sản phẩm, market, giá hay path
cố định. Baseline có thể được đọc từ một/nhiều CSV daily hoặc truyền trực tiếp.

Quy ước mặc định:

* ``incrementality_rate = incremental_orders / baseline_orders``.
* ``cannibalization_rate`` dùng basis ``offer-redemptions``:
  ``rate = cannibalized / (incremental + cannibalized)``. Có thể đổi basis
  bằng ``--cannibalization-basis``.
* Cannibalized orders đã nằm trong baseline orders, nên mẫu số mới chỉ cộng
  incremental orders.
* Discount depth dùng percentage points âm: ``-70`` nghĩa là giảm 70% trên
  realized price cùng basis với revenue. Nếu có list ladder thực, script dùng
  tỷ lệ ``ladder_price/list_price``. Có thể chuyển sang quy đổi list trực tiếp
  bằng ``--discount-reference list-converted``.

Revenue mới:

    base_orders * base_arppu
    + incremental_orders * offer_price
    + cannibalized_orders * (offer_price - realized_full_price)

ARPPU mới lấy revenue trên chia ``base_orders + incremental_orders``.
"""

from __future__ import annotations

import argparse
import calendar
import csv
import json
import math
import sys
from dataclasses import asdict, dataclass
from datetime import date
from pathlib import Path
from typing import Iterable, Sequence


try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except (AttributeError, OSError):
    pass


EPSILON = 1e-9


class ModelError(ValueError):
    """Lỗi input/schema có thông báo phù hợp cho CLI."""


@dataclass(frozen=True)
class Baseline:
    orders: float
    arppu: float
    users: float
    realized_prices: dict[str, float]
    package_orders: dict[str, float]
    metrics_months: int | None
    package_months: int | None
    metrics_rows: int
    package_rows: int
    package_negative_order_rows: int
    metrics_revenue_total: float | None
    metrics_orders_total: float | None
    package_revenue_total: float | None
    package_orders_total: float | None
    lineage: str

    @property
    def revenue(self) -> float:
        return self.orders * self.arppu

    @property
    def cr(self) -> float:
        return self.orders / self.users

    @property
    def eligible_incremental_orders(self) -> float:
        return max(self.users - self.orders, 0.0)


@dataclass(frozen=True)
class OfferResult:
    duration: str
    discount_depth_pct: float | None
    offer_price: float
    offer_price_formula: str
    realized_full_price: float
    effective_discount_pct: float
    cannibalization_rate: float
    cannibalization_basis: str
    target_package_orders: float
    incremental_orders: float
    cannibalized_orders: float
    realized_cannibalization_share: float
    cannibalization_capacity_capped: bool
    new_revenue: float
    new_orders: float
    new_arppu: float
    new_cr: float
    cr_uplift_pp: float
    guardrail_hold: bool
    floor_bound_status: str
    max_incremental_before_floor: float | None
    max_incremental_before_floor_integer: int | None
    max_incremental_before_floor_eligible_capped: float | None
    frontier_feasible: bool
    frontier_min_incremental: float | None
    frontier_incremental: float | None
    frontier_incremental_integer: int | None
    frontier_cannibalized: float | None
    frontier_arppu: float | None
    frontier_cr: float | None
    frontier_cr_uplift_pp: float | None
    frontier_integer_arppu: float | None
    frontier_integer_cr: float | None
    frontier_binding: str | None


@dataclass(frozen=True)
class LinearSegment:
    low: float
    high: float
    revenue_intercept: float
    marginal_revenue: float


def parse_iso_date(value: str, label: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ModelError(f"{label} phải theo YYYY-MM-DD, nhận: {value!r}") from exc


def parse_number(value: object, *, context: str) -> float:
    if value is None:
        return 0.0
    text = str(value).strip()
    if not text:
        return 0.0
    text = text.replace(",", "")
    try:
        number = float(text)
    except ValueError as exc:
        raise ModelError(f"Không parse được số tại {context}: {value!r}") from exc
    if not math.isfinite(number):
        raise ModelError(f"Số không hữu hạn tại {context}: {value!r}")
    return number


def parse_assignments(items: Sequence[str] | None, label: str) -> dict[str, float]:
    result: dict[str, float] = {}
    for item in items or []:
        if "=" not in item:
            raise ModelError(f"{label} phải theo PACKAGE=VALUE, nhận: {item!r}")
        key, raw_value = item.split("=", 1)
        key = key.strip()
        if not key:
            raise ModelError(f"{label} có package rỗng: {item!r}")
        if key in result:
            raise ModelError(f"{label} bị lặp package {key!r}")
        result[key] = parse_number(raw_value, context=f"{label} {key}")
    return result


def parse_ladder_assignments(
    items: Sequence[str] | None,
) -> dict[tuple[str, float], float]:
    """Parse PACKAGE@DEPTH=PRICE; PRICE ở source currency và sẽ nhân FX."""
    result: dict[tuple[str, float], float] = {}
    for item in items or []:
        if "=" not in item or "@" not in item.split("=", 1)[0]:
            raise ModelError(
                f"--ladder-price phải theo PACKAGE@DEPTH=VALUE, nhận: {item!r}"
            )
        key_part, raw_value = item.split("=", 1)
        package, raw_depth = key_part.rsplit("@", 1)
        package = package.strip()
        if not package:
            raise ModelError(f"--ladder-price có package rỗng: {item!r}")
        depth = parse_number(raw_depth, context=f"--ladder-price depth {package}")
        validate_depth(depth)
        key = (package, depth)
        if key in result:
            raise ModelError(f"--ladder-price bị lặp {package}@{depth:g}")
        price = parse_number(raw_value, context=f"--ladder-price {package}@{depth:g}")
        if price < 0:
            raise ModelError("Ladder price không được âm")
        result[key] = price
    return result


def require_columns(fieldnames: Sequence[str] | None, required: Iterable[str], path: Path) -> None:
    if fieldnames is None:
        raise ModelError(f"CSV không có header: {path}")
    missing = [column for column in required if column not in fieldnames]
    if missing:
        raise ModelError(f"CSV {path} thiếu cột: {', '.join(missing)}")


def reject_duplicate_paths(paths: Sequence[Path], label: str) -> None:
    seen: set[str] = set()
    for path in paths:
        key = str(path.resolve()).casefold()
        if key in seen:
            raise ModelError(f"{label} bị truyền lặp cùng path: {path}")
        seen.add(key)


def read_metrics_csvs(
    paths: Sequence[Path],
    start: date,
    end: date,
    *,
    date_column: str,
    revenue_columns: Sequence[str],
    orders_column: str,
    users_column: str,
) -> dict[str, object]:
    reject_duplicate_paths(paths, "--metrics-csv")
    revenue = 0.0
    orders = 0.0
    users = 0.0
    rows_used = 0
    months: set[tuple[int, int]] = set()

    for path in paths:
        if not path.is_file():
            raise ModelError(f"Không tìm thấy metrics CSV: {path}")
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            require_columns(
                reader.fieldnames,
                [date_column, orders_column, users_column, *revenue_columns],
                path,
            )
            for row_number, row in enumerate(reader, start=2):
                try:
                    row_date = date.fromisoformat((row.get(date_column) or "").strip())
                except ValueError as exc:
                    raise ModelError(
                        f"Date sai tại {path}:{row_number}: {row.get(date_column)!r}"
                    ) from exc
                if not start <= row_date <= end:
                    continue
                rows_used += 1
                months.add((row_date.year, row_date.month))
                orders += parse_number(
                    row.get(orders_column), context=f"{path}:{row_number}:{orders_column}"
                )
                users += parse_number(
                    row.get(users_column), context=f"{path}:{row_number}:{users_column}"
                )
                for column in revenue_columns:
                    revenue += parse_number(
                        row.get(column), context=f"{path}:{row_number}:{column}"
                    )

    if rows_used == 0:
        raise ModelError(f"Không có metrics row trong period {start}..{end}")
    if not months:
        raise ModelError("Không xác định được tháng từ metrics CSV")
    if orders <= 0 or users <= 0:
        raise ModelError("Metrics aggregate phải có orders và users > 0")

    month_count = len(months)
    return {
        "orders_per_month": orders / month_count,
        "users_per_month": users / month_count,
        "arppu": revenue / orders,
        "month_count": month_count,
        "rows_used": rows_used,
        "revenue_total": revenue,
        "orders_total": orders,
    }


def read_package_csvs(
    paths: Sequence[Path],
    start: date,
    end: date,
    *,
    market: str | None,
    platforms: set[str],
    date_column: str,
    market_column: str,
    platform_column: str,
    duration_column: str,
    revenue_column: str,
    orders_column: str,
) -> dict[str, object]:
    reject_duplicate_paths(paths, "--package-csv")
    by_duration: dict[str, dict[str, float]] = {}
    months: set[tuple[int, int]] = set()
    rows_used = 0
    negative_order_rows = 0
    seen_keys: set[tuple[str, str, str, str]] = set()

    for path in paths:
        if not path.is_file():
            raise ModelError(f"Không tìm thấy package CSV: {path}")
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            required = [
                date_column,
                duration_column,
                revenue_column,
                orders_column,
            ]
            if market is not None:
                required.append(market_column)
            if platforms:
                required.append(platform_column)
            require_columns(reader.fieldnames, required, path)

            for row_number, row in enumerate(reader, start=2):
                try:
                    row_date = date.fromisoformat((row.get(date_column) or "").strip())
                except ValueError as exc:
                    raise ModelError(
                        f"Date sai tại {path}:{row_number}: {row.get(date_column)!r}"
                    ) from exc
                if not start <= row_date <= end:
                    continue
                if market is not None and row.get(market_column) != market:
                    continue
                if platforms and row.get(platform_column) not in platforms:
                    continue

                duration = (row.get(duration_column) or "").strip()
                if not duration:
                    raise ModelError(f"Duration rỗng tại {path}:{row_number}")
                key = (
                    row_date.isoformat(),
                    row.get(market_column, "") if market_column in row else "",
                    row.get(platform_column, "") if platform_column in row else "",
                    duration,
                )
                if key in seen_keys:
                    raise ModelError(
                        "Package CSV có duplicate key sau khi nối file: "
                        f"Date/Market/Platform/Duration={key}"
                    )
                seen_keys.add(key)
                rows_used += 1
                months.add((row_date.year, row_date.month))
                bucket = by_duration.setdefault(duration, {"revenue": 0.0, "orders": 0.0})
                bucket["revenue"] += parse_number(
                    row.get(revenue_column), context=f"{path}:{row_number}:{revenue_column}"
                )
                row_orders = parse_number(
                    row.get(orders_column), context=f"{path}:{row_number}:{orders_column}"
                )
                bucket["orders"] += row_orders
                if row_orders < 0:
                    negative_order_rows += 1

    if rows_used == 0:
        raise ModelError(f"Không có package row sau filter trong period {start}..{end}")
    if not months:
        raise ModelError("Không xác định được tháng từ package CSV")

    month_count = len(months)
    realized_prices: dict[str, float] = {}
    package_orders: dict[str, float] = {}
    revenue_total = 0.0
    orders_total = 0.0
    for duration, values in by_duration.items():
        revenue_total += values["revenue"]
        orders_total += values["orders"]
        package_orders[duration] = values["orders"] / month_count
        if values["orders"] > 0:
            realized_prices[duration] = values["revenue"] / values["orders"]

    return {
        "realized_prices": realized_prices,
        "package_orders": package_orders,
        "month_count": month_count,
        "rows_used": rows_used,
        "revenue_total": revenue_total,
        "orders_total": orders_total,
        "negative_order_rows": negative_order_rows,
    }


def build_baseline(args: argparse.Namespace) -> Baseline:
    start: date | None = None
    end: date | None = None
    if args.start_date or args.end_date:
        if not args.start_date or not args.end_date:
            raise ModelError("Phải truyền cả --start-date và --end-date")
        start = parse_iso_date(args.start_date, "--start-date")
        end = parse_iso_date(args.end_date, "--end-date")
        if end < start:
            raise ModelError("--end-date phải >= --start-date")
        full_calendar_months = (
            start.day == 1
            and end.day == calendar.monthrange(end.year, end.month)[1]
        )
        if not full_calendar_months and (args.metrics_csv or args.package_csv):
            print(
                "WARNING: period không gồm trọn tháng; orders/users per month đang "
                "chia theo số calendar-month unique. Cân nhắc direct baseline override.",
                file=sys.stderr,
            )

    metrics_data: dict[str, object] = {}
    if args.metrics_csv:
        if start is None or end is None:
            raise ModelError("Đọc --metrics-csv cần --start-date và --end-date")
        metrics_data = read_metrics_csvs(
            [Path(path) for path in args.metrics_csv],
            start,
            end,
            date_column=args.metrics_date_column,
            revenue_columns=args.metrics_revenue_column,
            orders_column=args.metrics_orders_column,
            users_column=args.metrics_users_column,
        )

    orders = args.baseline_orders
    if orders is None:
        orders = metrics_data.get("orders_per_month")
    arppu = args.baseline_arppu
    if arppu is None:
        arppu = metrics_data.get("arppu")
    users = args.baseline_users
    if users is None:
        users = metrics_data.get("users_per_month")

    if orders is None or arppu is None:
        raise ModelError(
            "Cần --metrics-csv hoặc truyền đủ --baseline-orders và --baseline-arppu"
        )
    orders = float(orders)
    arppu = float(arppu)
    if users is None and args.baseline_cr is not None:
        if args.baseline_cr <= 0:
            raise ModelError("--baseline-cr phải > 0 và nhập dạng decimal, ví dụ 0.05")
        users = orders / args.baseline_cr
    if users is None:
        raise ModelError("Cần users từ metrics, --baseline-users hoặc --baseline-cr")
    users = float(users)
    if orders <= 0 or arppu <= 0 or users <= 0:
        raise ModelError("Baseline orders, ARPPU và users phải > 0")
    if orders > users + EPSILON:
        raise ModelError("Baseline orders không thể lớn hơn baseline users")

    package_data: dict[str, object] = {}
    if args.package_csv:
        if start is None or end is None:
            raise ModelError("Đọc --package-csv cần --start-date và --end-date")
        package_data = read_package_csvs(
            [Path(path) for path in args.package_csv],
            start,
            end,
            market=args.market,
            platforms=set(args.platform or []),
            date_column=args.package_date_column,
            market_column=args.package_market_column,
            platform_column=args.package_platform_column,
            duration_column=args.package_duration_column,
            revenue_column=args.package_revenue_column,
            orders_column=args.package_orders_column,
        )

    realized_prices = dict(package_data.get("realized_prices", {}))
    realized_prices.update(parse_assignments(args.realized_price, "--realized-price"))
    package_orders = dict(package_data.get("package_orders", {}))
    package_orders.update(parse_assignments(args.package_orders, "--package-orders"))
    if any(value < 0 for value in package_orders.values()):
        raise ModelError("Package orders không được âm")
    if any(value <= 0 for value in realized_prices.values()):
        raise ModelError("Realized price phải > 0")

    period_text = f"{start}..{end}" if start is not None else "direct-input"
    lineage_parts = [f"period={period_text}"]
    if args.metrics_csv:
        lineage_parts.append("metrics=" + ";".join(args.metrics_csv))
    if args.package_csv:
        lineage_parts.append("packages=" + ";".join(args.package_csv))
    if args.market is not None:
        lineage_parts.append(f"market={args.market}")
    if args.platform:
        lineage_parts.append("platforms=" + ",".join(args.platform))

    return Baseline(
        orders=orders,
        arppu=arppu,
        users=users,
        realized_prices=realized_prices,
        package_orders=package_orders,
        metrics_months=metrics_data.get("month_count"),
        package_months=package_data.get("month_count"),
        metrics_rows=int(metrics_data.get("rows_used", 0)),
        package_rows=int(package_data.get("rows_used", 0)),
        package_negative_order_rows=int(package_data.get("negative_order_rows", 0)),
        metrics_revenue_total=metrics_data.get("revenue_total"),
        metrics_orders_total=metrics_data.get("orders_total"),
        package_revenue_total=package_data.get("revenue_total"),
        package_orders_total=package_data.get("orders_total"),
        lineage=" | ".join(lineage_parts),
    )


def validate_rate(value: float, label: str, *, upper_open: bool = False) -> None:
    invalid = value < 0 or value > 1 or (upper_open and value >= 1)
    if invalid:
        upper = "< 1" if upper_open else "<= 1"
        raise ModelError(f"{label} phải trong [0, 1] ({upper} ở cận trên)")


def validate_depth(depth: float) -> None:
    if depth < -100 or depth > 0:
        raise ModelError("Discount depth phải trong [-100, 0], ví dụ -70")


def resolve_offer_price(
    duration: str,
    *,
    discount_depth: float | None,
    absolute_price: float | None,
    list_prices: dict[str, float],
    ladder_prices: dict[tuple[str, float], float],
    realized_prices: dict[str, float],
    fx_rate: float,
    discount_reference: str,
) -> float:
    if absolute_price is not None:
        if absolute_price < 0:
            raise ModelError("--absolute-price không được âm")
        return absolute_price
    if discount_depth is None:
        raise ModelError("Cần discount depth hoặc absolute price")
    validate_depth(discount_depth)
    ladder_key = (duration, discount_depth)
    if discount_reference == "realized":
        if duration not in realized_prices:
            raise ModelError(f"Thiếu realized price cho {duration!r}")
        reference = realized_prices[duration]
        if ladder_key in ladder_prices:
            if duration not in list_prices or list_prices[duration] <= 0:
                raise ModelError(
                    f"Dùng ladder ratio cho {duration!r} cần --list-price > 0"
                )
            return reference * ladder_prices[ladder_key] / list_prices[duration]
        return reference * (1.0 + discount_depth / 100.0)

    if discount_reference == "list-converted":
        if ladder_key in ladder_prices:
            return ladder_prices[ladder_key] * fx_rate
        if duration not in list_prices:
            raise ModelError(f"Thiếu --list-price cho {duration!r}")
        return list_prices[duration] * fx_rate * (1.0 + discount_depth / 100.0)
    raise ModelError(f"Discount reference không hỗ trợ: {discount_reference}")


def describe_offer_price(
    duration: str,
    *,
    discount_depth: float | None,
    absolute_price: float | None,
    list_prices: dict[str, float],
    ladder_prices: dict[tuple[str, float], float],
    fx_rate: float,
    discount_reference: str,
) -> str:
    if absolute_price is not None:
        return f"absolute model-currency price={absolute_price:g}"
    if discount_depth is None:
        return "unresolved"
    ladder_key = (duration, discount_depth)
    if discount_reference == "realized":
        if ladder_key in ladder_prices and duration in list_prices:
            return (
                "realized_full_price * "
                f"({ladder_prices[ladder_key]:g}/{list_prices[duration]:g})"
            )
        return f"realized_full_price * {1.0 + discount_depth / 100.0:g}"
    if ladder_key in ladder_prices:
        return f"{ladder_prices[ladder_key]:g} * FX({fx_rate:g})"
    if duration in list_prices:
        return (
            f"{list_prices[duration]:g} * {1.0 + discount_depth / 100.0:g} "
            f"* FX({fx_rate:g})"
        )
    return f"list-converted depth={discount_depth:g}, FX={fx_rate:g}"


def cannibalized_orders(
    incremental: float,
    rate: float,
    basis: str,
    *,
    baseline_orders: float,
    target_package_orders: float,
) -> tuple[float, bool]:
    validate_rate(rate, "Cannibalization rate", upper_open=(basis == "offer-redemptions"))
    if basis == "offer-redemptions":
        requested = incremental * rate / (1.0 - rate) if rate else 0.0
    elif basis == "target-package-orders":
        requested = target_package_orders * rate
    elif basis == "baseline-orders":
        requested = baseline_orders * rate
    else:
        raise ModelError(f"Cannibalization basis không hỗ trợ: {basis}")
    actual = min(requested, target_package_orders)
    return actual, requested > target_package_orders + EPSILON


def build_segments(
    baseline: Baseline,
    *,
    offer_price: float,
    realized_full_price: float,
    rate: float,
    basis: str,
    target_package_orders: float,
    max_incremental: float,
) -> list[LinearSegment]:
    revenue = baseline.revenue
    price_delta = offer_price - realized_full_price
    if basis == "offer-redemptions" and rate > 0 and target_package_orders > 0:
        validate_rate(rate, "Cannibalization rate", upper_open=True)
        alpha = rate / (1.0 - rate)
        cap_at = target_package_orders / alpha
        first_high = min(max_incremental, cap_at)
        segments = [
            LinearSegment(
                low=0.0,
                high=first_high,
                revenue_intercept=revenue,
                marginal_revenue=offer_price + alpha * price_delta,
            )
        ]
        if max_incremental > cap_at + EPSILON:
            segments.append(
                LinearSegment(
                    low=cap_at,
                    high=max_incremental,
                    revenue_intercept=revenue + target_package_orders * price_delta,
                    marginal_revenue=offer_price,
                )
            )
        return segments

    fixed_cannibalized, _ = cannibalized_orders(
        0.0,
        rate,
        basis,
        baseline_orders=baseline.orders,
        target_package_orders=target_package_orders,
    )
    return [
        LinearSegment(
            low=0.0,
            high=max_incremental,
            revenue_intercept=revenue + fixed_cannibalized * price_delta,
            marginal_revenue=offer_price,
        )
    ]


def feasible_interval(
    segment: LinearSegment,
    *,
    baseline_orders: float,
    lower: float,
    upper: float | None,
) -> tuple[float, float] | None:
    low = segment.low
    high = segment.high

    # (intercept + marginal*i)/(orders+i) >= lower
    coefficient = segment.marginal_revenue - lower
    right_side = lower * baseline_orders - segment.revenue_intercept
    if coefficient > EPSILON:
        low = max(low, right_side / coefficient)
    elif coefficient < -EPSILON:
        high = min(high, right_side / coefficient)
    elif right_side > EPSILON:
        return None

    if upper is not None:
        # (intercept + marginal*i)/(orders+i) <= upper
        coefficient = segment.marginal_revenue - upper
        right_side = upper * baseline_orders - segment.revenue_intercept
        if coefficient > EPSILON:
            high = min(high, right_side / coefficient)
        elif coefficient < -EPSILON:
            low = max(low, right_side / coefficient)
        elif right_side < -EPSILON:
            return None

    low = max(low, segment.low, 0.0)
    high = min(high, segment.high)
    if low > high + 1e-7:
        return None
    return max(low, 0.0), max(high, 0.0)


def all_feasible_intervals(
    segments: Sequence[LinearSegment],
    *,
    baseline_orders: float,
    lower: float,
    upper: float | None,
) -> list[tuple[float, float]]:
    intervals = []
    for segment in segments:
        interval = feasible_interval(
            segment,
            baseline_orders=baseline_orders,
            lower=lower,
            upper=upper,
        )
        if interval is not None:
            intervals.append(interval)
    return intervals


def point_economics(
    baseline: Baseline,
    *,
    incremental: float,
    offer_price: float,
    realized_full_price: float,
    cannibalization_rate: float,
    cannibalization_basis: str,
    target_package_orders: float,
) -> dict[str, float | bool]:
    cannibalized, capped = cannibalized_orders(
        incremental,
        cannibalization_rate,
        cannibalization_basis,
        baseline_orders=baseline.orders,
        target_package_orders=target_package_orders,
    )
    revenue = (
        baseline.revenue
        + incremental * offer_price
        + cannibalized * (offer_price - realized_full_price)
    )
    orders = baseline.orders + incremental
    redemptions = incremental + cannibalized
    return {
        "cannibalized": cannibalized,
        "capped": capped,
        "revenue": revenue,
        "orders": orders,
        "arppu": revenue / orders,
        "cr": orders / baseline.users,
        "realized_share": cannibalized / redemptions if redemptions else 0.0,
    }


def largest_feasible_integer(
    intervals: Sequence[tuple[float, float]],
    baseline: Baseline,
    *,
    offer_price: float,
    realized_full_price: float,
    cannibalization_rate: float,
    cannibalization_basis: str,
    target_package_orders: float,
    guardrail_min: float,
    guardrail_max: float | None,
) -> tuple[int | None, dict[str, float | bool] | None]:
    """Lấy integer lớn nhất và verify lại bằng công thức point-level."""
    finite = [interval for interval in intervals if not math.isinf(interval[1])]
    for low, high in sorted(finite, key=lambda item: item[1], reverse=True):
        candidate = math.floor(high + 1e-8)
        minimum = math.ceil(low - 1e-8)
        while candidate >= minimum:
            point = point_economics(
                baseline,
                incremental=float(candidate),
                offer_price=offer_price,
                realized_full_price=realized_full_price,
                cannibalization_rate=cannibalization_rate,
                cannibalization_basis=cannibalization_basis,
                target_package_orders=target_package_orders,
            )
            arppu = float(point["arppu"])
            if arppu >= guardrail_min - 1e-7 and (
                guardrail_max is None or arppu <= guardrail_max + 1e-7
            ):
                return candidate, point
            candidate -= 1
    return None, None


def evaluate_offer(
    baseline: Baseline,
    *,
    duration: str,
    discount_depth: float | None,
    offer_price: float,
    incrementality_rate: float,
    cannibalization_rate: float,
    cannibalization_basis: str,
    guardrail_min: float,
    guardrail_max: float,
    offer_price_formula: str = "direct/model-currency",
) -> OfferResult:
    if duration not in baseline.realized_prices:
        raise ModelError(f"Thiếu realized price cho target package {duration!r}")
    if duration not in baseline.package_orders:
        raise ModelError(f"Thiếu package orders/tháng cho target package {duration!r}")
    if offer_price < 0:
        raise ModelError("Offer price không được âm")
    validate_rate(incrementality_rate, "Incrementality rate")
    validate_rate(
        cannibalization_rate,
        "Cannibalization rate",
        upper_open=(cannibalization_basis == "offer-redemptions"),
    )
    if guardrail_min <= 0 or guardrail_max < guardrail_min:
        raise ModelError("Guardrail phải thỏa 0 < min <= max")

    incremental = baseline.orders * incrementality_rate
    if incremental > baseline.eligible_incremental_orders + EPSILON:
        raise ModelError(
            "Incremental orders làm CR vượt 100%; giảm --incrementality-rate"
        )
    target_orders = baseline.package_orders[duration]
    realized_full = baseline.realized_prices[duration]
    scenario_point = point_economics(
        baseline,
        incremental=incremental,
        offer_price=offer_price,
        realized_full_price=realized_full,
        cannibalization_rate=cannibalization_rate,
        cannibalization_basis=cannibalization_basis,
        target_package_orders=target_orders,
    )
    cannibalized = float(scenario_point["cannibalized"])
    was_capped = bool(scenario_point["capped"])
    new_revenue = float(scenario_point["revenue"])
    new_orders = float(scenario_point["orders"])
    new_arppu = float(scenario_point["arppu"])
    new_cr = float(scenario_point["cr"])
    realized_share = float(scenario_point["realized_share"])
    guardrail_hold = guardrail_min - EPSILON <= new_arppu <= guardrail_max + EPSILON

    unbounded_segments = build_segments(
        baseline,
        offer_price=offer_price,
        realized_full_price=realized_full,
        rate=cannibalization_rate,
        basis=cannibalization_basis,
        target_package_orders=target_orders,
        max_incremental=math.inf,
    )
    floor_intervals_raw = all_feasible_intervals(
        unbounded_segments,
        baseline_orders=baseline.orders,
        lower=guardrail_min,
        upper=None,
    )
    floor_max_raw = max((item[1] for item in floor_intervals_raw), default=None)
    if floor_max_raw is None:
        floor_status = "no-feasible-incremental"
    elif math.isinf(floor_max_raw):
        floor_status = "unbounded-by-floor"
    else:
        floor_status = "floor-binding"
    if floor_max_raw is None or math.isinf(floor_max_raw):
        floor_integer = None
    else:
        floor_integer, _ = largest_feasible_integer(
            floor_intervals_raw,
            baseline,
            offer_price=offer_price,
            realized_full_price=realized_full,
            cannibalization_rate=cannibalization_rate,
            cannibalization_basis=cannibalization_basis,
            target_package_orders=target_orders,
            guardrail_min=guardrail_min,
            guardrail_max=None,
        )

    capacity_segments = build_segments(
        baseline,
        offer_price=offer_price,
        realized_full_price=realized_full,
        rate=cannibalization_rate,
        basis=cannibalization_basis,
        target_package_orders=target_orders,
        max_incremental=baseline.eligible_incremental_orders,
    )
    floor_intervals_capped = all_feasible_intervals(
        capacity_segments,
        baseline_orders=baseline.orders,
        lower=guardrail_min,
        upper=None,
    )
    floor_max_capped = max((item[1] for item in floor_intervals_capped), default=None)

    frontier_intervals = all_feasible_intervals(
        capacity_segments,
        baseline_orders=baseline.orders,
        lower=guardrail_min,
        upper=guardrail_max,
    )
    if frontier_intervals:
        frontier_min = min(item[0] for item in frontier_intervals)
        frontier_incremental = max(item[1] for item in frontier_intervals)
        frontier_point = point_economics(
            baseline,
            incremental=frontier_incremental,
            offer_price=offer_price,
            realized_full_price=realized_full,
            cannibalization_rate=cannibalization_rate,
            cannibalization_basis=cannibalization_basis,
            target_package_orders=target_orders,
        )
        frontier_cannibalized = float(frontier_point["cannibalized"])
        frontier_arppu = float(frontier_point["arppu"])
        frontier_cr = float(frontier_point["cr"])
        frontier_integer, frontier_integer_point = largest_feasible_integer(
            frontier_intervals,
            baseline,
            offer_price=offer_price,
            realized_full_price=realized_full,
            cannibalization_rate=cannibalization_rate,
            cannibalization_basis=cannibalization_basis,
            target_package_orders=target_orders,
            guardrail_min=guardrail_min,
            guardrail_max=guardrail_max,
        )
        frontier_integer_arppu = (
            float(frontier_integer_point["arppu"])
            if frontier_integer_point is not None
            else None
        )
        frontier_integer_cr = (
            float(frontier_integer_point["cr"])
            if frontier_integer_point is not None
            else None
        )
        bindings = []
        if abs(frontier_arppu - guardrail_min) <= 0.01:
            bindings.append("lower")
        if abs(frontier_arppu - guardrail_max) <= 0.01:
            bindings.append("upper")
        if abs(frontier_incremental - baseline.eligible_incremental_orders) <= 0.01:
            bindings.append("eligible-cap")
        frontier_binding = "+".join(bindings) or "segment/cap"
    else:
        frontier_min = None
        frontier_incremental = None
        frontier_integer = None
        frontier_cannibalized = None
        frontier_arppu = None
        frontier_cr = None
        frontier_integer_arppu = None
        frontier_integer_cr = None
        frontier_binding = None

    return OfferResult(
        duration=duration,
        discount_depth_pct=discount_depth,
        offer_price=offer_price,
        offer_price_formula=offer_price_formula,
        realized_full_price=realized_full,
        effective_discount_pct=(offer_price / realized_full - 1.0) * 100.0,
        cannibalization_rate=cannibalization_rate,
        cannibalization_basis=cannibalization_basis,
        target_package_orders=target_orders,
        incremental_orders=incremental,
        cannibalized_orders=cannibalized,
        realized_cannibalization_share=realized_share,
        cannibalization_capacity_capped=was_capped,
        new_revenue=new_revenue,
        new_orders=new_orders,
        new_arppu=new_arppu,
        new_cr=new_cr,
        cr_uplift_pp=(new_cr - baseline.cr) * 100.0,
        guardrail_hold=guardrail_hold,
        floor_bound_status=floor_status,
        max_incremental_before_floor=(
            None if floor_max_raw is None or math.isinf(floor_max_raw) else floor_max_raw
        ),
        max_incremental_before_floor_integer=floor_integer,
        max_incremental_before_floor_eligible_capped=floor_max_capped,
        frontier_feasible=bool(frontier_intervals),
        frontier_min_incremental=frontier_min,
        frontier_incremental=frontier_incremental,
        frontier_incremental_integer=frontier_integer,
        frontier_cannibalized=frontier_cannibalized,
        frontier_arppu=frontier_arppu,
        frontier_cr=frontier_cr,
        frontier_cr_uplift_pp=(
            (frontier_cr - baseline.cr) * 100.0 if frontier_cr is not None else None
        ),
        frontier_integer_arppu=frontier_integer_arppu,
        frontier_integer_cr=frontier_integer_cr,
        frontier_binding=frontier_binding,
    )


def format_number(value: float | None, decimals: int = 2) -> str:
    if value is None:
        return "—"
    return f"{value:,.{decimals}f}"


def print_baseline(baseline: Baseline, currency_label: str) -> None:
    print("BASELINE")
    print(f"  Orders/tháng : {format_number(baseline.orders)}")
    print(f"  Users/tháng  : {format_number(baseline.users)}")
    print(f"  CR            : {baseline.cr * 100:.4f}%")
    print(f"  ARPPU         : {format_number(baseline.arppu)} {currency_label}")
    print(f"  Lineage       : {baseline.lineage}")
    if baseline.metrics_months is not None and baseline.package_months is not None:
        print(
            "  Coverage      : "
            f"metrics={baseline.metrics_months} tháng/{baseline.metrics_rows} rows; "
            f"packages={baseline.package_months} tháng/{baseline.package_rows} rows"
        )
        if baseline.package_negative_order_rows:
            print(
                "  Package netting: "
                f"{baseline.package_negative_order_rows} row(s) orders âm được giữ theo net"
            )
    if (
        baseline.metrics_revenue_total is not None
        and baseline.package_revenue_total is not None
        and baseline.metrics_revenue_total
    ):
        revenue_delta = (
            baseline.package_revenue_total / baseline.metrics_revenue_total - 1.0
        ) * 100.0
        orders_delta = (
            baseline.package_orders_total / baseline.metrics_orders_total - 1.0
        ) * 100.0
        print(
            "  Reconcile pkg : "
            f"revenue Δ={revenue_delta:+.3f}%; orders Δ={orders_delta:+.3f}%"
        )


def print_single(result: OfferResult, baseline: Baseline, currency_label: str) -> None:
    print("\nSCENARIO")
    rows = [
        ("Target package", result.duration),
        ("Offer price", f"{format_number(result.offer_price)} {currency_label}"),
        ("Offer price formula", result.offer_price_formula),
        ("Realized full price", f"{format_number(result.realized_full_price)} {currency_label}"),
        ("Effective discount", f"{result.effective_discount_pct:+.3f}%"),
        ("Incremental orders", format_number(result.incremental_orders)),
        ("Cannibalized orders", format_number(result.cannibalized_orders)),
        ("ARPPU mới", f"{format_number(result.new_arppu)} {currency_label}"),
        ("CR mới", f"{result.new_cr * 100:.4f}%"),
        ("CR uplift", f"{result.cr_uplift_pp:+.4f} pp"),
        ("Guardrail hold", str(result.guardrail_hold)),
        ("Floor bound", result.floor_bound_status),
        (
            "Max incremental trước floor",
            "unbounded-by-floor"
            if result.floor_bound_status == "unbounded-by-floor"
            else format_number(result.max_incremental_before_floor),
        ),
        (
            "Max incremental integer-safe",
            str(result.max_incremental_before_floor_integer)
            if result.max_incremental_before_floor_integer is not None
            else "—",
        ),
        (
            "Max incremental trong full guardrail",
            format_number(result.frontier_incremental),
        ),
        (
            "Frontier incremental integer-safe",
            str(result.frontier_incremental_integer)
            if result.frontier_incremental_integer is not None
            else "—",
        ),
        ("Frontier CR", f"{(result.frontier_cr or 0) * 100:.4f}%" if result.frontier_cr is not None else "—"),
        ("Frontier binding", result.frontier_binding or "—"),
    ]
    width = max(len(label) for label, _ in rows)
    for label, value in rows:
        print(f"  {label:<{width}} : {value}")
    if result.cannibalization_capacity_capped:
        print("  WARNING: cannibalized orders đã chạm cap package orders baseline.")
    if result.new_cr > 1 + EPSILON or baseline.cr > 1 + EPSILON:
        print("  WARNING: CR > 100%; kiểm tra denominator users.")


CSV_FIELDS = [
    "duration",
    "discount_depth_pct",
    "cannibalization_rate",
    "cannibalization_basis",
    "offer_price",
    "offer_price_formula",
    "realized_full_price",
    "effective_discount_pct",
    "target_package_orders",
    "incremental_orders",
    "incrementality_rate",
    "cannibalized_orders",
    "realized_cannibalization_share",
    "cannibalization_capacity_capped",
    "new_arppu",
    "new_cr",
    "cr_uplift_pp",
    "guardrail_hold",
    "floor_bound_status",
    "max_incremental_before_floor",
    "max_incremental_before_floor_integer",
    "max_incremental_before_floor_eligible_capped",
    "frontier_feasible",
    "frontier_min_incremental",
    "frontier_incremental",
    "frontier_incremental_integer",
    "frontier_cannibalized",
    "frontier_arppu",
    "frontier_cr",
    "frontier_cr_uplift_pp",
    "frontier_integer_arppu",
    "frontier_integer_cr",
    "frontier_binding",
    "is_cr_max_frontier",
    "baseline_orders",
    "baseline_arppu",
    "baseline_users",
    "baseline_cr",
    "guardrail_min",
    "guardrail_max",
    "lineage",
]


def result_to_csv_row(
    result: OfferResult,
    baseline: Baseline,
    *,
    guardrail_min: float,
    guardrail_max: float,
    global_frontier_cr: float | None,
) -> dict[str, object]:
    row = asdict(result)
    row.pop("new_revenue")
    row.pop("new_orders")
    row["is_cr_max_frontier"] = bool(
        global_frontier_cr is not None
        and result.frontier_cr is not None
        and abs(result.frontier_cr - global_frontier_cr) <= 1e-12
    )
    row.update(
        {
            "incrementality_rate": result.incremental_orders / baseline.orders,
            "baseline_orders": baseline.orders,
            "baseline_arppu": baseline.arppu,
            "baseline_users": baseline.users,
            "baseline_cr": baseline.cr,
            "guardrail_min": guardrail_min,
            "guardrail_max": guardrail_max,
            "lineage": baseline.lineage,
        }
    )
    return {field: row.get(field, "") for field in CSV_FIELDS}


def write_sweep_csv(
    path: Path,
    results: Sequence[OfferResult],
    baseline: Baseline,
    *,
    guardrail_min: float,
    guardrail_max: float,
    global_frontier_cr: float | None,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for result in results:
            writer.writerow(
                result_to_csv_row(
                    result,
                    baseline,
                    guardrail_min=guardrail_min,
                    guardrail_max=guardrail_max,
                    global_frontier_cr=global_frontier_cr,
                )
            )


def print_sweep(
    results: Sequence[OfferResult],
    baseline: Baseline,
    *,
    guardrail_min: float,
    guardrail_max: float,
    currency_label: str,
) -> float | None:
    scenario_holds = sum(result.guardrail_hold for result in results)
    capped = sum(result.cannibalization_capacity_capped for result in results)
    print("\nSWEEP")
    print(
        f"  Rows={len(results)}; scenario guardrail hold={scenario_holds}/{len(results)}; "
        f"cannibalization-cap rows={capped}"
    )
    print(
        "  Dur       Depth  Cannib  OfferPrice  ScenarioARPPU  Hold  "
        "MaxIncr(full)  FrontierCR  Bind"
    )
    for result in results:
        print(
            f"  {result.duration:<9} {result.discount_depth_pct:>6.0f}% "
            f"{result.cannibalization_rate:>6.0%} "
            f"{result.offer_price:>11,.0f} "
            f"{result.new_arppu:>14,.0f} "
            f"{str(result.guardrail_hold):>5} "
            f"{format_number(result.frontier_incremental, 1):>14} "
            f"{(f'{result.frontier_cr * 100:.3f}%' if result.frontier_cr is not None else '—'):>11} "
            f"{result.frontier_binding or '—'}"
        )

    feasible = [result for result in results if result.frontier_cr is not None]
    if not feasible:
        print(f"\nFRONTIER: không có nghiệm trong [{guardrail_min:,.0f}, {guardrail_max:,.0f}]")
        return None
    global_frontier_cr = max(result.frontier_cr for result in feasible if result.frontier_cr is not None)
    winners = [
        result
        for result in feasible
        if result.frontier_cr is not None
        and abs(result.frontier_cr - global_frontier_cr) <= 1e-12
    ]
    print(
        f"\nCR-MAX FRONTIER (full guardrail {guardrail_min:,.0f}..{guardrail_max:,.0f} "
        f"{currency_label})"
    )
    for result in winners:
        print(
            f"  {result.duration}, depth={result.discount_depth_pct:.0f}%, "
            f"cannib={result.cannibalization_rate:.0%}: "
            f"incremental={result.frontier_incremental:,.2f}, "
            f"ARPPU={result.frontier_arppu:,.2f}, "
            f"CR={result.frontier_cr * 100:.4f}% "
            f"(uplift={result.frontier_cr_uplift_pp:+.4f} pp), "
            f"binding={result.frontier_binding}"
        )
    return global_frontier_cr


def add_common_arguments(parser: argparse.ArgumentParser) -> None:
    source = parser.add_argument_group("baseline sources")
    source.add_argument("--metrics-csv", action="append", help="Daily metrics CSV; lặp flag để blend nhiều segment")
    source.add_argument("--package-csv", action="append", help="Daily package-mix CSV; lặp flag để nối period")
    source.add_argument("--start-date", help="Ngày đầu inclusive, YYYY-MM-DD")
    source.add_argument("--end-date", help="Ngày cuối inclusive, YYYY-MM-DD")
    source.add_argument("--market", help="Giá trị filter market trong package CSV; bỏ qua để lấy tất cả")
    source.add_argument("--platform", action="append", help="Giá trị filter platform; lặp flag; bỏ qua để lấy tất cả")

    direct = parser.add_argument_group("direct baseline overrides")
    direct.add_argument("--baseline-orders", type=float, help="Orders/tháng; override giá trị đọc CSV")
    direct.add_argument("--baseline-arppu", type=float, help="ARPPU baseline; override giá trị đọc CSV")
    direct.add_argument("--baseline-users", type=float, help="Users/tháng; override giá trị đọc CSV")
    direct.add_argument("--baseline-cr", type=float, help="CR decimal, ví dụ 0.05; dùng suy ra users")
    direct.add_argument("--realized-price", action="append", metavar="PACKAGE=VALUE", help="Override realized price theo package")
    direct.add_argument("--package-orders", action="append", metavar="PACKAGE=VALUE", help="Override package orders/tháng")
    direct.add_argument("--list-price", action="append", metavar="PACKAGE=VALUE", help="List price trước FX theo package")
    direct.add_argument(
        "--ladder-price",
        action="append",
        metavar="PACKAGE@DEPTH=VALUE",
        help="Giá sale thực trước FX, override phép tính list×(1+depth)",
    )
    direct.add_argument("--fx-rate", type=float, default=1.0, help="Nhân list price sang currency model (default: 1)")

    model = parser.add_argument_group("model")
    model.add_argument("--incrementality-rate", type=float, required=True, help="Net-new orders / baseline orders, decimal")
    model.add_argument(
        "--cannibalization-basis",
        choices=["offer-redemptions", "target-package-orders", "baseline-orders"],
        default="offer-redemptions",
        help=(
            "Mẫu số của cannibalization rate; default offer-redemptions = "
            "cannibalized/(incremental+cannibalized)"
        ),
    )
    model.add_argument("--guardrail-min", type=float, default=430000.0)
    model.add_argument("--guardrail-max", type=float, default=450000.0)
    model.add_argument("--currency-label", default="currency-units")
    model.add_argument(
        "--discount-reference",
        choices=["realized", "list-converted"],
        default="realized",
        help=(
            "realized (default, cùng revenue basis; ladder dùng ratio) hoặc "
            "list-converted (list/ladder × FX)"
        ),
    )

    metrics_schema = parser.add_argument_group("metrics CSV schema")
    metrics_schema.add_argument("--metrics-date-column", default="Date")
    metrics_schema.add_argument("--metrics-revenue-column", action="append", default=None, help="Revenue component; lặp flag (default: Revenue)")
    metrics_schema.add_argument("--metrics-orders-column", default="Orders")
    metrics_schema.add_argument("--metrics-users-column", default="Users")

    package_schema = parser.add_argument_group("package CSV schema")
    package_schema.add_argument("--package-date-column", default="Date")
    package_schema.add_argument("--package-market-column", default="Market")
    package_schema.add_argument("--package-platform-column", default="Platform")
    package_schema.add_argument("--package-duration-column", default="SubDuration")
    package_schema.add_argument("--package-revenue-column", default="Revenue")
    package_schema.add_argument("--package-orders-column", default="Orders")


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Mô phỏng offer economics và sweep frontier ARPPU/CR (stdlib-only).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Rate nhập dạng decimal (0.10 = 10%). Discount depth nhập dạng -70.\n"
            "Nếu có CSV, orders/users được aggregate rồi chia số tháng unique; "
            "ARPPU = tổng revenue / tổng orders."
        ),
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    single = subparsers.add_parser("single", help="Chạy một offer")
    add_common_arguments(single)
    single.add_argument("--target-package", required=True)
    price_group = single.add_mutually_exclusive_group(required=True)
    price_group.add_argument("--discount-depth", type=float)
    price_group.add_argument("--absolute-price", type=float)
    single.add_argument("--cannibalization-rate", type=float, required=True)

    sweep = subparsers.add_parser("sweep", help="Quét duration × depth × cannibalization")
    add_common_arguments(sweep)
    sweep.add_argument("--duration", action="append", help="Duration; lặp flag (default: Lifetime,1Y,3M)")
    sweep.add_argument("--depth", action="append", type=float, help="Depth; lặp flag (default: -50,-60,-70,-80)")
    sweep.add_argument("--cannibalization", action="append", type=float, help="Rate decimal; lặp flag (default: 0,.15,.30,.50)")
    sweep.add_argument("--output-csv", type=Path, help="Ghi toàn bộ sweep rows ra CSV UTF-8-SIG")
    return parser


def normalize_args(args: argparse.Namespace) -> None:
    if args.metrics_revenue_column is None:
        args.metrics_revenue_column = ["Revenue"]
    if args.fx_rate <= 0:
        raise ModelError("--fx-rate phải > 0")


def main(argv: Sequence[str] | None = None) -> int:
    parser = make_parser()
    args = parser.parse_args(argv)
    try:
        normalize_args(args)
        baseline = build_baseline(args)
        list_prices = parse_assignments(args.list_price, "--list-price")
        ladder_prices = parse_ladder_assignments(args.ladder_price)
        if any(value < 0 for value in list_prices.values()):
            raise ModelError("List price không được âm")
        print_baseline(baseline, args.currency_label)

        if args.command == "single":
            offer_price = resolve_offer_price(
                args.target_package,
                discount_depth=args.discount_depth,
                absolute_price=args.absolute_price,
                list_prices=list_prices,
                ladder_prices=ladder_prices,
                realized_prices=baseline.realized_prices,
                fx_rate=args.fx_rate,
                discount_reference=args.discount_reference,
            )
            offer_price_formula = describe_offer_price(
                args.target_package,
                discount_depth=args.discount_depth,
                absolute_price=args.absolute_price,
                list_prices=list_prices,
                ladder_prices=ladder_prices,
                fx_rate=args.fx_rate,
                discount_reference=args.discount_reference,
            )
            result = evaluate_offer(
                baseline,
                duration=args.target_package,
                discount_depth=args.discount_depth,
                offer_price=offer_price,
                incrementality_rate=args.incrementality_rate,
                cannibalization_rate=args.cannibalization_rate,
                cannibalization_basis=args.cannibalization_basis,
                guardrail_min=args.guardrail_min,
                guardrail_max=args.guardrail_max,
                offer_price_formula=offer_price_formula,
            )
            print_single(result, baseline, args.currency_label)
            return 0

        durations = args.duration or ["Lifetime", "1Y", "3M"]
        depths = args.depth or [-50.0, -60.0, -70.0, -80.0]
        cannibalizations = args.cannibalization or [0.0, 0.15, 0.30, 0.50]
        for depth in depths:
            validate_depth(depth)
        for rate in cannibalizations:
            validate_rate(
                rate,
                "--cannibalization",
                upper_open=(args.cannibalization_basis == "offer-redemptions"),
            )

        results = []
        for duration in durations:
            for depth in depths:
                offer_price = resolve_offer_price(
                    duration,
                    discount_depth=depth,
                    absolute_price=None,
                    list_prices=list_prices,
                    ladder_prices=ladder_prices,
                    realized_prices=baseline.realized_prices,
                    fx_rate=args.fx_rate,
                    discount_reference=args.discount_reference,
                )
                offer_price_formula = describe_offer_price(
                    duration,
                    discount_depth=depth,
                    absolute_price=None,
                    list_prices=list_prices,
                    ladder_prices=ladder_prices,
                    fx_rate=args.fx_rate,
                    discount_reference=args.discount_reference,
                )
                for rate in cannibalizations:
                    results.append(
                        evaluate_offer(
                            baseline,
                            duration=duration,
                            discount_depth=depth,
                            offer_price=offer_price,
                            incrementality_rate=args.incrementality_rate,
                            cannibalization_rate=rate,
                            cannibalization_basis=args.cannibalization_basis,
                            guardrail_min=args.guardrail_min,
                            guardrail_max=args.guardrail_max,
                            offer_price_formula=offer_price_formula,
                        )
                    )

        global_frontier_cr = print_sweep(
            results,
            baseline,
            guardrail_min=args.guardrail_min,
            guardrail_max=args.guardrail_max,
            currency_label=args.currency_label,
        )
        if args.output_csv:
            write_sweep_csv(
                args.output_csv,
                results,
                baseline,
                guardrail_min=args.guardrail_min,
                guardrail_max=args.guardrail_max,
                global_frontier_cr=global_frontier_cr,
            )
            print(f"\nWROTE {args.output_csv}")
        return 0
    except ModelError as exc:
        parser.error(str(exc))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
