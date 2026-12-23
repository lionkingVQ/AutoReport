"""Đọc số cho email báo cáo in-app — CHỈ đọc CSV đã có trên đĩa (CSV-first), không kéo gì.

Ba nguồn, mỗi nguồn có luật đọc riêng đã trả giá thật (xem `.claude/rules/commands-cookbook.md`):
  - Business Metrics (BM): hạt NGÀY × thị trường × nền tảng. Tỉ lệ tính từ TỔNG (Σ Số đơn ÷ Σ User tổng),
    không lấy trung bình các tỉ lệ ngày. Ngày cuối thường chưa có `User tổng` → loại khỏi %CR, nêu rõ.
  - Product Performance (PPM): hạt NGÀY, tỉ lệ do BI tính ở đúng độ cắt. File ngày không có mẫu số thật,
    nên con số tuần là XẤP XỈ (trung bình có trọng số) — báo cáo phải ghi rõ.
  - GA4 funnel: file do `ga4_extract_funnels.py` ghi, tên `<funnel_id>_<YYYYMMDD>_<YYYYMMDD>.csv`.
    Thiếu file của kỳ → trả None để báo "chưa kéo", KHÔNG tự tính lại ở đây.

Mọi đường dẫn đi qua `product.raw_dir` (phép đổi gốc sản phẩm); thiếu dữ liệu thì nói thiếu, không mượn
thư mục sản phẩm khác.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import product  # noqa: E402
import registry  # noqa: E402

PLATFORM_LABEL = {"adr": "Android", "android": "Android", "ios": "iOS", "web": "Web", "app": "App"}


def to_date(value: str) -> date:
    return datetime.strptime(value[:10], "%Y-%m-%d").date()


def days_between(start: date, end: date) -> list[date]:
    return [start + timedelta(days=i) for i in range((end - start).days + 1)]


def norm_platform(value: str) -> str:
    return PLATFORM_LABEL.get(value.strip().lower(), value.strip())


def market_code(name: str) -> str:
    """'united states' → 'US'; tên lạ giữ nguyên dạng Title để còn nhìn ra, không nhét vào 'Other'."""
    name = (name or "").strip()
    if not name:
        return "?"
    return registry.normalize_market(name) or (name.upper() if len(name) <= 3 else name.title())


def _num(value: str) -> float | None:
    value = (value or "").strip()
    if value == "":
        return None
    try:
        return float(value)
    except ValueError:
        return None


# ── Business Metrics ──────────────────────────────────────────────────────────
BM_FILE = re.compile(r"_busMetrics_(?P<m>[A-Za-z]+)_(?P<p>Adr|iOS|Web)_Q(?P<q>\d)_(?P<y>\d{4})\.csv$")


@dataclass
class BMWindow:
    re_vnd: float = 0.0
    admob: float = 0.0
    orders: float = 0.0
    users: float = 0.0  # Σ User tổng, CHỈ các ngày có số
    new_users: float = 0.0
    days_in_window: int = 0
    days_with_users: int = 0
    days_missing_users: list[date] = field(default_factory=list)
    days_with_data: int = 0

    @property
    def cr_pct(self) -> float | None:
        return self.orders / self.users * 100 if self.users and self.days_with_users else None

    @property
    def arppu(self) -> float | None:
        return (self.re_vnd - self.admob) / self.orders if self.orders else None


def load_bm(code: str, years: set[int]) -> dict[tuple[str, str], list[dict]]:
    """{(market, platform): [dòng ngày đã ép số]} — mọi thị trường có file."""
    out: dict[tuple[str, str], list[dict]] = {}
    for year in sorted(years):
        base = product.raw_dir("Business Metrics", str(year), code=code)
        if not base.is_dir():
            continue
        for path in sorted(base.glob("*_busMetrics_*.csv")):
            match = BM_FILE.search(path.name)
            if not match:
                continue  # Overhead / MeTotals / file tổng — không phải hạt thị trường × nền tảng
            key = (match["m"].upper() if match["m"] != "Other" else "Other", norm_platform(match["p"]))
            with path.open(encoding="utf-8-sig", newline="") as handle:
                for row in csv.DictReader(handle):
                    try:
                        day = to_date(row["Date"])
                    except (KeyError, ValueError):
                        continue
                    out.setdefault(key, []).append(
                        {
                            "date": day,
                            "re": _num(row.get("Re")),
                            "admob": _num(row.get("Admob")),
                            "orders": _num(row.get("Số đơn")),
                            "users": _num(row.get("User tổng")),
                            "new_users": _num(row.get("New User Tổng")),
                        }
                    )
    return out


def bm_window(rows: list[dict], start: date, end: date) -> BMWindow:
    w = BMWindow(days_in_window=(end - start).days + 1)
    seen: dict[date, dict] = {r["date"]: r for r in rows if start <= r["date"] <= end}
    for day in days_between(start, end):
        row = seen.get(day)
        if row is None or row["re"] is None and row["orders"] is None:
            continue
        w.days_with_data += 1
        w.re_vnd += row["re"] or 0.0
        w.admob += row["admob"] or 0.0
        w.orders += row["orders"] or 0.0
        if row["users"] is None:
            w.days_missing_users.append(day)
        else:
            w.users += row["users"]
            w.days_with_users += 1
            w.new_users += row["new_users"] or 0.0
    return w


def bm_covered_to(code: str) -> date | None:
    path = product.raw_dir("Business Metrics", code=code) / "_pull_coverage.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    dates = [to_date(v["covered_to"]) for k, v in data.items() if k[:2] == "20" and isinstance(v, dict) and v.get("covered_to")]
    return max(dates) if dates else None


# ── Product Performance ───────────────────────────────────────────────────────
@dataclass
class PPMWindow:
    new_users: float = 0.0
    dau_avg: float | None = None
    dau_mau: float | None = None  # ngày CUỐI kỳ (MAU là cửa sổ trượt 30 ngày)
    r1: float | None = None
    r7: float | None = None
    session_au: float | None = None
    duration_au: float | None = None
    onboarding_cr: float | None = None
    days: int = 0


def load_ppm(code: str, years: set[int]) -> dict[tuple[str, str], list[dict]]:
    out: dict[tuple[str, str], list[dict]] = {}
    for year in sorted(years):
        path = product.raw_dir("Product Performance Metrics", str(year), code=code)
        files = list(path.glob("*_productPerf_daily_*.csv")) if path.is_dir() else []
        for file in files:
            with file.open(encoding="utf-8-sig", newline="") as handle:
                for row in csv.DictReader(handle):
                    try:
                        day = to_date(row["Date"])
                    except (KeyError, ValueError):
                        continue
                    key = (row["Market"], norm_platform(row["Platform"]))
                    out.setdefault(key, []).append(
                        {
                            "date": day,
                            "r1": _num(row.get("R1 Rate1")),
                            "r7": _num(row.get("R7 Rate1")),
                            "new_users": _num(row.get("New User1")),
                            "dau": _num(row.get("DAU1")),
                            "dau_mau": _num(row.get("DAU/MAU1")),
                            "session_au": _num(row.get("Session/AU1")),
                            "duration_au": _num(row.get("Duration/AU")),
                            "onboarding": _num(row.get("Onboarding CR1")),
                        }
                    )
    return out


def _weighted(rows: list[dict], value_key: str, weight_key: str) -> float | None:
    num = den = 0.0
    for r in rows:
        v, w = r[value_key], r[weight_key]
        if v is None or not w:
            continue
        num += v * w
        den += w
    return num / den if den else None


def ppm_window(rows: list[dict], start: date, end: date) -> PPMWindow:
    inside = sorted((r for r in rows if start <= r["date"] <= end), key=lambda r: r["date"])
    w = PPMWindow(days=len(inside))
    if not inside:
        return w
    w.new_users = sum(r["new_users"] or 0.0 for r in inside)
    dau = [r["dau"] for r in inside if r["dau"] is not None]
    w.dau_avg = sum(dau) / len(dau) if dau else None
    last = [r["dau_mau"] for r in inside if r["dau_mau"] is not None and 0 <= r["dau_mau"] <= 1]  # tỉ lệ >100% là đo hỏng của nguồn (Product Performance tự cảnh báo)
    w.dau_mau = last[-1] if last else None
    w.r1 = _weighted(inside, "r1", "new_users")
    w.r7 = _weighted(inside, "r7", "new_users")
    w.session_au = _weighted(inside, "session_au", "dau")
    w.duration_au = _weighted(inside, "duration_au", "dau")
    w.onboarding_cr = _weighted(inside, "onboarding", "new_users")
    return w


# ── GA4 funnel ────────────────────────────────────────────────────────────────
@dataclass
class FunnelRow:
    market: str
    platform: str
    steps: list[str]
    users: list[int]
    prev_conv: list[float | None]
    anchor_conv: list[float | None]
    dims: dict[str, str] = field(default_factory=dict)  # chiều phụ (type, paywall_source…)


@dataclass
class FunnelData:
    funnel_id: str
    start: date
    end: date
    path: Path
    window_complete: bool
    cache_until: str
    steps: list[str]
    rows: list[FunnelRow]


def declared_funnel(code: str, funnel_id: str) -> dict | None:
    block = product.product_config("ga4_funnels.json", code)
    for funnel in (block or {}).get("funnels", []):
        if funnel.get("id") == funnel_id and funnel.get("enabled"):
            return funnel
    return None


def load_funnel(code: str, funnel_id: str, start: date, end: date) -> tuple[FunnelData | None, str | None]:
    """→ (dữ liệu, lý do thiếu). Lý do thiếu luôn cụ thể: không có file / định nghĩa đã đổi / chưa khai."""
    declared = declared_funnel(code, funnel_id)
    if declared is None:
        return None, f"funnel `{funnel_id}` chưa khai hoặc đang tắt cho sản phẩm này"
    path = product.raw_dir("GA4", "funnels", code=code) / f"{funnel_id}_{start:%Y%m%d}_{end:%Y%m%d}.csv"
    if not path.is_file():
        return None, f"chưa có file {path.name} (kéo bằng ga4_extract_funnels.py --since {start:%Y%m%d} --until {end:%Y%m%d})"
    grouped: dict[tuple, dict[int, dict]] = {}
    complete, cache_until = True, ""
    extra_dims = [d for d in declared.get("breakdowns", []) if d not in ("market", "platform")]
    with path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("row_level") != "detail":
                continue
            complete = complete and row.get("window_complete") == "true"
            cache_until = row.get("cache_event_until", "")
            key = (row.get("market", ""), row.get("platform", ""), *(row.get(d, "") for d in extra_dims))
            grouped.setdefault(key, {})[int(row["step_index"])] = row
    declared_steps = [s["event_name"] for s in declared["steps"]]
    rows: list[FunnelRow] = []
    for key, by_index in grouped.items():
        ordered = [by_index[i] for i in sorted(by_index)]
        steps = [r["step_event_name"] for r in ordered]
        if steps != declared_steps:
            return None, (
                f"định nghĩa funnel `{funnel_id}` trong file {path.name} ({' → '.join(steps)}) "
                f"khác khai báo hiện hành ({' → '.join(declared_steps)}) — kéo lại kỳ này"
            )
        rows.append(
            FunnelRow(
                market=market_code(key[0]),
                platform=norm_platform(key[1]),
                steps=steps,
                users=[int(r["step_users"]) for r in ordered],
                prev_conv=[_num(r["previous_step_conversion_pct"]) for r in ordered],
                anchor_conv=[_num(r["anchor_conversion_pct"]) for r in ordered],
                dims={d: key[2 + i] for i, d in enumerate(extra_dims)},
            )
        )
    return FunnelData(funnel_id, start, end, path, complete, cache_until, declared_steps, rows), None


# ── khung tuần ────────────────────────────────────────────────────────────────
def week_block(year: int, month: int, n: int) -> tuple[date, date]:
    """Khối 7 ngày kiểu Paid Ads W1 Oct: W1 = 01–07, W2 = 08–14, W3 = 15–21, W4 = 22–28, W5 = 29–hết tháng."""
    start = date(year, month, 1 + 7 * (n - 1))
    nxt = date(year + (month == 12), month % 12 + 1, 1)
    last = nxt - timedelta(days=1)
    if start > last:
        raise ValueError(f"tháng {month:02d}/{year} không có W{n}")
    return start, min(start + timedelta(days=6), last) if n < 5 else last


def latest_complete_week(today: date) -> tuple[int, int, int]:
    """(năm, tháng, n) của khối tuần mới nhất đã trọn trước `today` (ngày cuối ≤ hôm qua)."""
    probe = today - timedelta(days=1)
    for back in range(0, 70):
        day = probe - timedelta(days=back)
        n = min((day.day - 1) // 7 + 1, 5)
        start, end = week_block(day.year, day.month, n)
        if end <= probe:
            return day.year, day.month, n
    raise RuntimeError("không dựng được khối tuần")
