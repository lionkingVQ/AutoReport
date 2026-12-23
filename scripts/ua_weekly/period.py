#!/usr/bin/env python3
"""Kỳ báo cáo tuần — sinh cur / liền kỳ / cùng kỳ từ MỘT mã tuần ISO.

Vì sao có module này: bốn script của báo cáo tuần trước đây mỗi script tự khai lại
CUR/POP/YOY bằng ngày cứng. Sai một chỗ là hai tab trong cùng bản báo cáo nói hai kỳ
khác nhau mà không crash. Ở đây khai một lần, mọi script đọc lại.

Quy ước ĐÃ CHỐT, không đổi theo tuần:
  cur = tuần ISO được chỉ định (thứ Hai → Chủ nhật)
  pop = tuần ISO ngay trước (cùng độ dài, luôn 7 ngày → không cần chuẩn hoá)
  yoy = CÙNG SỐ TUẦN ISO của năm trước (không phải cùng ngày dương lịch) — giữ nguyên
        vị trí trong tuần và phần lớn vị trí mùa vụ
  trend = 8 tuần ISO liên tiếp, kết thúc ở cur

Dùng:
    from period import Period
    P = Period.from_iso_week("2026-W28")
    P.cur, P.pop, P.yoy      # (date, date)
    P.of(d)                  # "cur" | "pop" | "yoy" | None
    P.trend_weeks            # ["2026-W21", ..., "2026-W28"]
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, timedelta

TREND_WEEKS = 8
WEEK_RE = re.compile(r"^(\d{4})-W(\d{1,2})$")
# Nhận cả `:` (người gõ) và `_` (dạng nhãn `P.label`, cũng là tên thư mục kỳ) — run.py
# truyền `P.label` xuống các chặng con, nên thiếu `_` là chuỗi chặng vỡ ngay bước hai.
RANGE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})\s*[:~_]\s*(\d{4}-\d{2}-\d{2})$")


def iso_week(d: date) -> str:
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def week_start(d: date) -> date:
    return d - timedelta(days=d.weekday())


def week_range(year: int, week: int) -> tuple[date, date]:
    mon = date.fromisocalendar(year, week, 1)
    return mon, mon + timedelta(days=6)


def weeks_in_year(year: int) -> int:
    return date(year, 12, 28).isocalendar()[1]


def _minus_year(d: date) -> date:
    """Cùng ngày dương lịch năm trước; 29/02 lùi về 28/02 (năm trước không có ngày đó)."""
    try:
        return d.replace(year=d.year - 1)
    except ValueError:
        return date(d.year - 1, 2, 28)


@dataclass(frozen=True)
class Period:
    year: int
    week: int
    #: Chế độ KHOẢNG NGÀY tường minh (10 ngày cuối tháng, nửa tháng, kỳ chiến dịch…).
    #: Để None = chế độ tuần ISO như cũ.
    start: date | None = None
    end: date | None = None
    #: Chế độ ALIGNED (báo cáo UA tự động, Leader chốt 18/09/2026): tuần CN→ngày-đủ-số, nhưng
    #: LIỀN KỲ = ĐÚNG CÁC THỨ tương ứng của tuần trước (KHÁC range-pop vốn lấy N ngày liền trước),
    #: và CÙNG KỲ = cùng ngày dương lịch năm ngoái. Bốn trường này ghi đè `pop`/`yoy`; để None thì
    #: mọi hành vi cũ (ISO week, range) KHÔNG đổi một chút nào.
    pop_s: date | None = None
    pop_e: date | None = None
    yoy_s: date | None = None
    yoy_e: date | None = None

    @property
    def is_range(self) -> bool:
        return self.start is not None and self.end is not None

    @property
    def is_aligned(self) -> bool:
        return self.pop_s is not None

    @property
    def days(self) -> int:
        a, b = self.cur
        return (b - a).days + 1

    # ---------------------------------------------------------------- dựng
    @classmethod
    def from_range(cls, spec: str) -> "Period":
        """`2026-07-22:2026-07-31` → kỳ 10 ngày; liền kỳ và cùng kỳ suy ra theo quy ước trên."""
        m = RANGE_RE.match((spec or "").strip())
        if not m:
            raise ValueError(
                f"Khoảng ngày không đúng: {spec!r}. Dạng đúng: 2026-07-22:2026-07-31."
            )
        a, b = date.fromisoformat(m.group(1)), date.fromisoformat(m.group(2))
        if b < a:
            raise ValueError(f"Khoảng ngày ngược: {a} → {b}.")
        y, w, _ = b.isocalendar()
        return cls(y, w, a, b)

    @classmethod
    def from_aligned(cls, cur_start: date, cur_end: date) -> "Period":
        """Tuần CN→ngày-đủ-số với liền kỳ = ĐÚNG các thứ tuần trước, cùng kỳ = cùng ngày năm ngoái."""
        n = (cur_end - cur_start).days
        pop_s = cur_start - timedelta(days=7)
        y, w, _ = cur_end.isocalendar()
        return cls(y, w, start=cur_start, end=cur_end,
                   pop_s=pop_s, pop_e=pop_s + timedelta(days=n),
                   yoy_s=_minus_year(cur_start), yoy_e=_minus_year(cur_end))

    @classmethod
    def from_iso_week(cls, spec: str) -> "Period":
        """Nhận mã tuần ISO, khoảng ngày tường minh, và spec ALIGNED `aln:CN:ngày-đủ-số`."""
        raw = (spec or "").strip()
        if raw.lower().startswith("aln:"):
            _, a, b = raw.split(":", 2)
            return cls.from_aligned(date.fromisoformat(a), date.fromisoformat(b))
        if RANGE_RE.match(raw):
            return cls.from_range(raw)
        m = WEEK_RE.match(raw.upper())
        if not m:
            raise ValueError(
                f"Kỳ không đúng: {spec!r}. Dạng đúng: 2026-W28 (tuần ISO) "
                "hoặc 2026-07-22:2026-07-31 (khoảng ngày)."
            )
        y, w = int(m.group(1)), int(m.group(2))
        if not 1 <= w <= weeks_in_year(y):
            raise ValueError(f"Năm {y} chỉ có {weeks_in_year(y)} tuần ISO, không có tuần {w}.")
        return cls(y, w)

    @classmethod
    def from_date(cls, d: date) -> "Period":
        y, w, _ = d.isocalendar()
        return cls(y, w)

    @classmethod
    def latest_complete(cls, today: date | None = None) -> "Period":
        """Tuần ISO gần nhất ĐÃ kết thúc (mặc định khi không truyền --week)."""
        today = today or date.today()
        return cls.from_date(week_start(today) - timedelta(days=1))

    # ---------------------------------------------------------------- kỳ
    @property
    def label(self) -> str:
        if self.is_range:
            return f"{self.start.isoformat()}_{self.end.isoformat()}"
        return f"{self.year}-W{self.week:02d}"

    @property
    def cur(self) -> tuple[date, date]:
        if self.is_range:
            return self.start, self.end
        return week_range(self.year, self.week)

    @property
    def pop(self) -> tuple[date, date]:
        if self.pop_s is not None:
            return self.pop_s, self.pop_e
        if self.is_range:
            n = (self.end - self.start).days + 1
            b = self.start - timedelta(days=1)
            return b - timedelta(days=n - 1), b
        mon = self.cur[0] - timedelta(days=7)
        return mon, mon + timedelta(days=6)

    @property
    def yoy(self) -> tuple[date, date]:
        if self.yoy_s is not None:
            return self.yoy_s, self.yoy_e
        if self.is_range:
            return _minus_year(self.start), _minus_year(self.end)
        y = self.year - 1
        w = min(self.week, weeks_in_year(y))
        return week_range(y, w)

    @property
    def trend_from(self) -> date:
        # Trend giữ nhịp TUẦN cho cả hai chế độ: mục trên trang tên là "Trend 8 tuần".
        return week_start(self.cur[1]) - timedelta(weeks=TREND_WEEKS - 1)

    @property
    def trend_weeks(self) -> list[str]:
        return [iso_week(self.trend_from + timedelta(weeks=i)) for i in range(TREND_WEEKS)]

    # ---------------------------------------------------------------- tra
    def of(self, d: date) -> str | None:
        for name in ("cur", "pop", "yoy"):
            a, b = getattr(self, name)
            if a <= d <= b:
                return name
        return None

    def in_trend(self, d: date) -> bool:
        return self.trend_from <= d <= max(self.cur[1], week_start(self.cur[1]) + timedelta(days=6))

    def as_meta(self) -> dict:
        return {
            "week": self.label,
            "mode": "range" if self.is_range else "iso_week",
            "days": self.days,
            "cur": [self.cur[0].isoformat(), self.cur[1].isoformat()],
            "pop": [self.pop[0].isoformat(), self.pop[1].isoformat()],
            "yoy": [self.yoy[0].isoformat(), self.yoy[1].isoformat()],
            "weeks": self.trend_weeks,
        }


if __name__ == "__main__":
    import sys

    from common import utf8_stdout

    utf8_stdout()
    spec = sys.argv[1] if len(sys.argv) > 1 else Period.latest_complete().label
    P = Period.from_iso_week(spec)
    print(f"kỳ          {P.label} ({P.days} ngày, {'khoảng ngày' if P.is_range else 'tuần ISO'})")
    print(f"kỳ này      {P.cur[0]} → {P.cur[1]}")
    print(f"liền kỳ     {P.pop[0]} → {P.pop[1]}")
    print(f"cùng kỳ     {P.yoy[0]} → {P.yoy[1]}")
    print(f"trend       {P.trend_weeks[0]} → {P.trend_weeks[-1]} ({TREND_WEEKS} tuần)")
