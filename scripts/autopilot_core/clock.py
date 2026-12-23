"""clock — đồng hồ theo múi giờ org (network-agnostic, không import gì riêng ASA).

Trong mã, `datetime` luôn có tzinfo (UTC); ngày dữ liệu (`date`) suy theo múi giờ org.
Múi giờ IANA đọc qua zoneinfo (Windows cần gói tzdata); thêm dạng lệch cố định "UTC", "UTC+7", "+07:00".
Múi giờ không đọc được → ValueError (đọc lỗi = từ chối, không lùi về giờ máy).
"""
from __future__ import annotations

import calendar
import re
from datetime import date, datetime, timedelta, timezone, tzinfo
from functools import lru_cache

_OFFSET_RE = re.compile(r"^(?:UTC|GMT)?\s*([+-])(\d{1,2})(?::?(\d{2}))?$", re.IGNORECASE)


@lru_cache(maxsize=64)
def zone(tz: str) -> tzinfo:
    """Đổi tên múi giờ → tzinfo. Hỗ trợ IANA (zoneinfo) và lệch cố định."""
    name = str(tz or "").strip()
    if not name:
        raise ValueError("thiếu tên múi giờ")
    if name.upper() in ("UTC", "GMT", "Z", "ETC/UTC"):
        return timezone.utc
    m = _OFFSET_RE.match(name)
    if m:
        sign = 1 if m.group(1) == "+" else -1
        hours, minutes = int(m.group(2)), int(m.group(3) or 0)
        if hours > 14 or minutes > 59:
            raise ValueError(f"lệch múi giờ không hợp lệ: {name}")
        return timezone(sign * timedelta(hours=hours, minutes=minutes))
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(name)
    except Exception as e:  # noqa: BLE001 — thiếu tzdata hoặc tên sai
        raise ValueError(f"không đọc được múi giờ {name!r} ({type(e).__name__}: {e}); "
                         "trên Windows cần gói tzdata") from e


def _aware(now: datetime) -> datetime:
    if not isinstance(now, datetime):
        raise TypeError("now phải là datetime")
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("now phải có tzinfo (UTC) — không nhận giờ trần")
    return now


def utc(now: datetime) -> datetime:
    return _aware(now).astimezone(timezone.utc)


def local(now: datetime, tz: str) -> datetime:
    return _aware(now).astimezone(zone(tz))


def local_date(ts: datetime, tz: str) -> date:
    return local(ts, tz).date()


def in_window(now: datetime, tz: str, hours: list[int], weekdays: list[int]) -> bool:
    """Giờ local trong [start, end) và thứ thuộc `weekdays` (0 = Thứ Hai … 6 = Chủ nhật).
    start > end = khung qua nửa đêm (thứ xét theo ngày local hiện tại). Khai báo hỏng → False."""
    try:
        start, end = int(hours[0]), int(hours[1])
        days = {int(d) for d in weekdays}
    except Exception:  # noqa: BLE001
        return False
    if not (0 <= start <= 24 and 0 <= end <= 24):
        return False
    t = local(now, tz)
    if t.weekday() not in days:
        return False
    h = t.hour + t.minute / 60.0 + t.second / 3600.0
    if start == end:
        return False
    if start < end:
        return start <= h < end
    return h >= start or h < end


def days_in_month(d: date) -> int:
    return calendar.monthrange(d.year, d.month)[1]


def data_as_of(now: datetime, tz: str, lag_days: int) -> date:
    """Ngày dữ liệu cuối dùng được = ngày local hôm nay − lag_days."""
    return local(now, tz).date() - timedelta(days=int(lag_days))


def month_key(d: date) -> str:
    return f"{d.year:04d}-{d.month:02d}"


def month_start(d: date) -> date:
    return d.replace(day=1)


def parse_ts(value) -> datetime | None:
    """ISO → datetime có tz (chuỗi không tz coi là UTC). Hỏng → None."""
    if isinstance(value, datetime):
        return value if value.tzinfo else value.replace(tzinfo=timezone.utc)
    if not value:
        return None
    try:
        s = str(value).strip()
        if s.endswith("Z"):
            s = s[:-1] + "+00:00"
        dt = datetime.fromisoformat(s)
    except Exception:  # noqa: BLE001
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
