"""Email Business Metrics — vì sao Re tăng/giảm (User tổng × %CR_Tổng × ARPPU), vấn đề chính, chỉ số cần cải thiện.

Dùng khung dùng chung `email_report/shell.py` + màu `email_report/palette.py` (đọc từ brand guideline của sản phẩm).
CHỈ đọc CSV Business Metrics đã có trên đĩa (CSV-first) — không kéo gì; thiếu số thì dừng và nói thiếu ngày nào.

Công thức (`.claude/skills/leader-mkt/references/business-metrics-analytic-v2.md` §2, §6):
    Re − Admob = User tổng × %CR_Tổng × ARPPU       (%CR_Tổng = Số đơn / User tổng; ARPPU = (Re − Admob) / Số đơn)
Δ(Re − Admob) được chia cho ba nhân tố bằng phép phân rã log-mean (LMDI): cộng lại khớp TUYỆT ĐỐI với Δ, không có
phần dư. Admob đứng riêng. Bảng tính từng market rồi cộng lên dòng Tổng, nên dòng Tổng khớp tổng các dòng market.

Dùng:
    python scripts/email_report/business.py --product AA                       # khối tuần Wn mới nhất đã trọn
    python scripts/email_report/business.py --product MA --start 2026-10-08 --end 2026-10-14 --out <thư mục>
Kỳ so sánh = số ngày bằng nhau ngay trước kỳ báo cáo (W2 Oct 08–14/10 so 01–07/10), cùng kiểu mail Paid Ads.
Ghi ra `<out>/<MÃ>_business_<đầu>_<cuối>.{html,txt,json}`; KHÔNG gửi — gửi qua scripts/send_email.py sau khi duyệt.
"""

from __future__ import annotations

import argparse
import csv
import html as _html
import json
import math
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

import product  # noqa: E402
from email_report import sources as S  # noqa: E402
from email_report.palette import load_palette  # noqa: E402
from email_report.shell import (  # noqa: E402
    DASH, GROUP_NAME, MINUS, Col, Email, Raw, Row, delta_pct, delta_pp, num, pct,
)

ROLE = "Business Metrics Specialist (AI)"
SHARE_MIN = 0.03        # market ≥3% Re (kỳ này hoặc kỳ trước) mới lên bảng riêng — leader-mkt §4a
MATERIAL = 0.01         # một nhân tố chỉ gọi là "kéo Re xuống" khi mất ≥1% Re kỳ trước
SMALL_ORDERS = 30       # dưới ngưỡng này ở một trong hai kỳ → số %CR/ARPPU dao động mạnh, nói rõ
ALPHA = 0.05
MONTH = {1: "Jan", 2: "Feb", 3: "Mar", 4: "Apr", 5: "May", 6: "Jun", 7: "Jul", 8: "Aug", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dec"}
FACTORS = ("user", "cr", "arppu", "admob")
FACTOR_NAME = {"user": "User tổng", "cr": "%CR_Tổng", "arppu": "ARPPU", "admob": "Admob"}
OTHER_BUCKET = "Other"
REST_LABEL = "Các market còn lại"

BM_STEM = re.compile(r"_busMetrics_(?P<m>[A-Za-z]+)_(?P<p>[A-Za-z0-9]+)(?:_Q\d)?_(?P<y>\d{4})\.csv$")


class DataNotReady(RuntimeError):
    """Kỳ báo cáo chưa có đủ số trên đĩa — dừng, không đoán, không lấp bằng số của kỳ khác."""


# ── đọc số ────────────────────────────────────────────────────────────────────
@dataclass
class Agg:
    re: float = 0.0
    admob: float = 0.0
    orders: float = 0.0
    users: float = 0.0
    users_ads: float = 0.0
    users_org: float = 0.0
    me: float = 0.0          # ME tổng cấp nền tảng = chi quảng cáo (ads install + non-install + thuế)
    me_install: float = 0.0
    overhead: float = 0.0    # ME Booking + ME Branding cấp thị trường

    def add(self, other: "Agg") -> None:
        for name in self.__dataclass_fields__:
            setattr(self, name, getattr(self, name) + getattr(other, name))

    @property
    def direct(self) -> float:
        return self.re - self.admob

    @property
    def cr(self) -> float | None:
        return self.orders / self.users if self.users else None

    @property
    def arppu(self) -> float | None:
        return self.direct / self.orders if self.orders else None

    @property
    def ads_share(self) -> float | None:
        return self.users_ads / self.users if self.users else None


def _read_days(code: str, years: set[int]) -> dict[tuple[str, str], dict[date, dict]]:
    """{(market, platform): {ngày: dòng}} — khoá theo NGÀY nên cặp file cả-năm/quý trùng nhau không cộng đôi."""
    out: dict[tuple[str, str], dict[date, dict]] = {}
    for year in sorted(years):
        base = product.raw_dir("Business Metrics", str(year), code=code)
        if not base.is_dir():
            continue
        for path in sorted(base.glob("*_busMetrics_*.csv")):
            match = BM_STEM.search(path.name)
            if not match or match["m"] in ("Overhead", "MeTotals", "Total"):
                continue
            key = (match["m"], S.norm_platform(match["p"]))
            with path.open(encoding="utf-8-sig", newline="") as handle:
                for row in csv.DictReader(handle):
                    try:
                        day = S.to_date(row["Date"])
                    except (KeyError, ValueError):
                        continue
                    out.setdefault(key, {})[day] = {
                        "re": S._num(row.get("Re")),
                        "admob": S._num(row.get("Admob")),
                        "orders": S._num(row.get("Số đơn")),
                        "users": S._num(row.get("User tổng")),
                        "users_ads": S._num(row.get("User Ads")),
                        "users_org": S._num(row.get("User Organic")),
                        "me": S._num(row.get("ME tổng")),
                        "me_install": S._num(row.get("ME Ads Install")),
                    }
    return out


def _read_overhead(code: str, years: set[int]) -> dict[tuple[str, date], float]:
    """{(thị trường, ngày): Booking + Branding} — khoản CẤP THỊ TRƯỜNG, lấy một lần mỗi (ngày × thị trường)."""
    out: dict[tuple[str, date], float] = {}
    for year in sorted(years):
        path = product.raw_dir("Business Metrics", str(year), code=code) / f"{product.file_prefix(code)}busMetrics_Overhead_{year}.csv"
        if not path.is_file():
            continue
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                try:
                    day = S.to_date(row["Date"])
                except (KeyError, ValueError):
                    continue
                out[(row.get("Thị trường", "").strip(), day)] = (S._num(row.get("ME Booking")) or 0.0) + (S._num(row.get("ME Branding")) or 0.0)
    return out


def _read_pkg(code: str, years: set[int]) -> dict[tuple[str, date], dict[str, list[float]]]:
    """{(thị trường, ngày): {SubDuration: [Số đơn, IAP Revenue]}} — file cơ cấu gói bán hạt NGÀY × SKU."""
    out: dict[tuple[str, date], dict[str, list[float]]] = {}
    for year in sorted(years):
        path = product.raw_dir("Business Metrics", "Sales Package Structure", str(year), code=code) / f"{product.file_prefix(code)}salesPkgMix_daily_{year}.csv"
        if not path.is_file():
            continue
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                try:
                    day = S.to_date(row["Date"])
                except (KeyError, ValueError):
                    continue
                slot = out.setdefault((row.get("Market", "").strip(), day), {}).setdefault((row.get("SubDuration") or "?").strip(), [0.0, 0.0])
                slot[0] += S._num(row.get("Order number")) or 0.0
                slot[1] += S._num(row.get("IAP Revenue")) or 0.0
    return out


@dataclass
class Dataset:
    code: str
    days: dict[tuple[str, str], dict[date, dict]]
    overhead: dict[tuple[str, date], float]
    pulled: dict[str, dict]  # sổ độ phủ theo tháng
    pkg: dict[tuple[str, date], dict[str, list[float]]] = field(default_factory=dict)

    def pkg_window(self, members: list[str], start: date, end: date) -> dict[str, list[float]]:
        """Cơ cấu gói của một dòng báo cáo. `Other` của BM = mọi thị trường của file gói KHÔNG nằm trong danh sách tách riêng."""
        explicit = {m for (m, _p) in self.days if m != OTHER_BUCKET}
        out: dict[str, list[float]] = {}
        for (market, day), subs in self.pkg.items():
            if not start <= day <= end:
                continue
            if market not in members and not (OTHER_BUCKET in members and market not in explicit):
                continue
            for sub, (orders, rev) in subs.items():
                slot = out.setdefault(sub, [0.0, 0.0])
                slot[0] += orders
                slot[1] += rev
        return out

    def missing_days(self, start: date, end: date) -> list[date]:
        """Ngày chưa có số: không dòng nào có Re, hoặc tổng User tổng = 0 (nguồn trả Re trước, User sau)."""
        bad = []
        for day in S.days_between(start, end):
            rows = [d[day] for d in self.days.values() if day in d]
            has_re = any(r["re"] is not None for r in rows)
            users = sum(r["users"] or 0.0 for r in rows)
            if not has_re or users <= 0:
                bad.append(day)
        return bad

    def window(self, start: date, end: date) -> dict[str, Agg]:
        out: dict[str, Agg] = {}
        for (market, _platform), by_day in self.days.items():
            agg = out.setdefault(market, Agg())
            for day in S.days_between(start, end):
                r = by_day.get(day)
                if not r:
                    continue
                agg.re += r["re"] or 0.0
                agg.admob += r["admob"] or 0.0
                agg.orders += r["orders"] or 0.0
                agg.users += r["users"] or 0.0
                agg.users_ads += r["users_ads"] or 0.0
                agg.users_org += r["users_org"] or 0.0
                agg.me += r["me"] or 0.0
                agg.me_install += r["me_install"] or 0.0
        seen_overhead: set[tuple[str, date]] = set()
        for (market, day), value in self.overhead.items():
            if start <= day <= end and (market, day) not in seen_overhead:
                seen_overhead.add((market, day))
                out.setdefault(market, Agg()).overhead += value
        return out


def load_dataset(code: str, start: date, end: date, prev_start: date) -> Dataset:
    years = {prev_start.year, end.year}
    base = product.raw_dir("Business Metrics", code=code)
    try:
        pulled = json.loads((base / "_pull_coverage.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pulled = {}
    return Dataset(code, _read_days(code, years), _read_overhead(code, years), pulled, _read_pkg(code, years))


# ── phân rã ───────────────────────────────────────────────────────────────────
def _logmean(a: float, b: float) -> float:
    return a if a == b else (a - b) / (math.log(a) - math.log(b))


@dataclass
class Contribution:
    user: float = 0.0
    cr: float = 0.0
    arppu: float = 0.0
    admob: float = 0.0
    approx: bool = False   # nhân tố không xác định được (đơn/User về 0) → phần dư dồn vào %CR_Tổng

    @property
    def total(self) -> float:
        return self.user + self.cr + self.arppu + self.admob

    def as_dict(self) -> dict[str, float]:
        return {"user": self.user, "cr": self.cr, "arppu": self.arppu, "admob": self.admob}


def decompose(prev: Agg, cur: Agg) -> Contribution:
    """Δ(Re − Admob) = c_user + c_cr + c_arppu (khớp tuyệt đối), Admob = Δ Admob."""
    d0, d1 = prev.direct, cur.direct
    out = Contribution(admob=cur.admob - prev.admob)
    delta = d1 - d0
    if delta == 0:
        return out
    u0, u1, o0, o1 = prev.users, cur.users, prev.orders, cur.orders
    if min(d0, d1, u0, u1) <= 0:
        out.cr, out.approx = delta, True
        return out
    weight = _logmean(d1, d0)
    out.user = weight * math.log(u1 / u0)
    if min(o0, o1) <= 0:
        out.cr, out.approx = delta - out.user, True
        return out
    out.cr = weight * math.log((o1 / u1) / (o0 / u0))
    out.arppu = weight * math.log((d1 / o1) / (d0 / o0))
    return out


def cr_significance(prev: Agg, cur: Agg) -> float | None:
    """p-value hai phía của kiểm định hai tỉ lệ (đơn / User tổng). Xấp xỉ: User tổng đếm theo ngày nên một người
    có thể góp nhiều ngày → p thật còn lớn hơn một chút; đủ để loại dao động rõ ràng là nhiễu."""
    if not prev.users or not cur.users:
        return None
    pooled = (prev.orders + cur.orders) / (prev.users + cur.users)
    se = math.sqrt(pooled * (1 - pooled) * (1 / prev.users + 1 / cur.users))
    if se == 0:
        return None
    z = (cur.orders / cur.users - prev.orders / prev.users) / se
    return math.erfc(abs(z) / math.sqrt(2))


# ── dựng báo cáo (số + chẩn đoán) ─────────────────────────────────────────────
@dataclass
class Line:
    name: str
    prev: Agg
    cur: Agg
    contrib: Contribution
    members: list[str] = field(default_factory=list)

    @property
    def d_re(self) -> float:
        return self.cur.re - self.prev.re


@dataclass
class Report:
    code: str
    start: date
    end: date
    prev_start: date
    prev_end: date
    lines: list[Line]            # market lên bảng + dòng "còn lại" (nếu có)
    total: Line
    notes: list[str] = field(default_factory=list)


def _sum(aggs) -> Agg:
    total = Agg()
    for a in aggs:
        total.add(a)
    return total


def build_report(ds: Dataset, start: date, end: date) -> Report:
    length = (end - start).days + 1
    prev_end = start - timedelta(days=1)
    prev_start = prev_end - timedelta(days=length - 1)
    for label, (a, b) in (("kỳ báo cáo", (start, end)), ("kỳ so sánh", (prev_start, prev_end))):
        missing = ds.missing_days(a, b)
        if missing:
            raise DataNotReady(
                f"{ds.code}: {label} {a:%d/%m}–{b:%d/%m/%Y} chưa đủ số Business Metrics — thiếu "
                f"Re/User tổng ngày {', '.join(f'{d:%d/%m}' for d in missing)}. Kéo lại BusMetrics "
                f"(powerbi_api_pull.py --product {ds.code} --start {a} --end {b}) rồi chạy lại."
            )
    cur, prev = ds.window(start, end), ds.window(prev_start, prev_end)
    re_cur, re_prev = sum(a.re for a in cur.values()), sum(a.re for a in prev.values())
    markets = set(cur) | set(prev)

    def share(m: str) -> float:
        a = cur.get(m, Agg()).re / re_cur if re_cur else 0.0
        b = prev.get(m, Agg()).re / re_prev if re_prev else 0.0
        return max(a, b)

    shown = sorted((m for m in markets if share(m) >= SHARE_MIN), key=lambda m: -abs(cur.get(m, Agg()).re - prev.get(m, Agg()).re))
    rest = sorted(m for m in markets if m not in shown)
    lines = [Line(m, prev.get(m, Agg()), cur.get(m, Agg()), decompose(prev.get(m, Agg()), cur.get(m, Agg())), [m]) for m in shown]
    if rest:
        r_prev, r_cur = _sum(prev.get(m, Agg()) for m in rest), _sum(cur.get(m, Agg()) for m in rest)
        lines.append(Line(REST_LABEL, r_prev, r_cur, decompose(r_prev, r_cur), rest))
    t_prev, t_cur = _sum(prev.values()), _sum(cur.values())
    contrib = Contribution(
        user=sum(l.contrib.user for l in lines), cr=sum(l.contrib.cr for l in lines),
        arppu=sum(l.contrib.arppu for l in lines), admob=sum(l.contrib.admob for l in lines),
        approx=any(l.contrib.approx for l in lines),
    )
    total = Line("Tổng", t_prev, t_cur, contrib, sorted(markets))
    return Report(ds.code, start, end, prev_start, prev_end, lines, total)


# ── định dạng ─────────────────────────────────────────────────────────────────
def tr(value: float | None, decimals: int = 1) -> str:
    return DASH if value is None else num(value / 1e6, decimals)


def signed_tr(value: float, decimals: int = 1) -> str:
    text = num(value / 1e6, decimals)
    return text if text.startswith(MINUS) or set(text) <= set("0,") else f"+{text}"


def with_d(main: str, d: str | None) -> str:
    return f"{main} ({d})" if d else main


def _b(text: str) -> str:
    return f"<strong>{_html.escape(text)}</strong>"


def _esc(text: str) -> str:
    return _html.escape(text)


def period_label(start: date, end: date) -> str:
    if (end - start).days == 6 and (start.day - 1) % 7 == 0:
        return f"W{(start.day - 1) // 7 + 1} {MONTH[start.month]}"
    return f"{start:%d/%m}–{end:%d/%m}"


def range_text(a: date, b: date) -> str:
    return f"{a:%d}–{b:%d/%m/%Y}" if (a.month, a.year) == (b.month, b.year) else f"{a:%d/%m}–{b:%d/%m/%Y}"


# ── chẩn đoán ─────────────────────────────────────────────────────────────────
def _market_label(line: Line) -> str:
    return line.name


def _problem(line: Line, factor: str, report: Report) -> str:
    """Một câu: số trước → sau của nhân tố, kèm các số cùng nguồn giúp đọc nguyên nhân (không phỏng đoán)."""
    p, c = line.prev, line.cur
    value = line.contrib.as_dict()[factor]
    head = f"{_market_label(line)}: "
    if factor == "user":
        ads = f"User Ads {num(p.users_ads)} → {num(c.users_ads)}"
        org = f"User Organic {num(p.users_org)} → {num(c.users_org)}"
        cost = f"ME Ads Install {tr(p.me_install)} → {tr(c.me_install)} triệu VND"
        return f"{head}User tổng {num(p.users)} → {num(c.users)} ({delta_pct(c.users, p.users)}); {ads}, {org}; {cost}"
    if factor == "cr":
        pv = cr_significance(p, c)
        sig = "" if pv is None else (f"; kiểm định hai tỉ lệ p = {num(pv, 3)} — " + ("khác biệt có ý nghĩa thống kê" if pv < ALPHA else "chưa đủ ý nghĩa thống kê, có thể chỉ là dao động"))
        share = f"; tỷ trọng User Ads trong User tổng {pct(p.ads_share * 100 if p.ads_share is not None else None)} → {pct(c.ads_share * 100 if c.ads_share is not None else None)}"
        return (f"{head}%CR_Tổng {pct(p.cr * 100, 2)} → {pct(c.cr * 100, 2)} ({delta_pp(c.cr * 100, p.cr * 100, 2)}), "
                f"Số đơn {num(p.orders)} → {num(c.orders)}{share}{sig}")
    if factor == "arppu":
        return (f"{head}ARPPU {num(p.arppu)} → {num(c.arppu)} VND ({delta_pct(c.arppu, p.arppu)}) với Số đơn "
                f"{num(p.orders)} → {num(c.orders)}")
    return f"{head}Admob {tr(p.admob, 2)} → {tr(c.admob, 2)} triệu VND"


def _small(line: Line) -> bool:
    return min(line.prev.orders, line.cur.orders) < SMALL_ORDERS


def _offset(line: Line, factor: str) -> str:
    """User tổng và %CR_Tổng là hai mặt của cùng một biến động khi Số đơn gần như không đổi: User giảm mà đơn giữ
    nguyên thì %CR_Tổng tăng theo. Nêu phần bù ra để người đọc không tưởng đó là mất doanh thu."""
    if factor not in ("user", "cr"):
        return ""
    other = "cr" if factor == "user" else "user"
    gain, own = line.contrib.as_dict()[other], line.contrib.as_dict()[factor]
    if gain * own >= 0:
        return ""
    p, c = line.prev, line.cur
    orders = f"Số đơn {num(p.orders)} → {num(c.orders)} ({delta_pct(c.orders, p.orders) or DASH})"
    if gain + own >= 0:
        return f" {FACTOR_NAME[other]} {signed_tr(gain)} triệu bù lại hết nên {orders}."
    return f" {FACTOR_NAME[other]} {signed_tr(gain)} triệu chỉ bù lại một phần: {orders}."


def mix_text(ds: Dataset, line: Line, report: Report) -> str:
    """Cơ cấu Số đơn theo gói (SubDuration) kỳ này so kỳ trước + Doanh thu mỗi đơn của hai gói lớn nhất. Chỉ nêu khi tổng
    đơn của file gói khớp Số đơn của BM trong 5% — lệch thì bỏ (hai nguồn phân loại thị trường không trùng)."""
    cur = ds.pkg_window(line.members, report.start, report.end)
    prev = ds.pkg_window(line.members, report.prev_start, report.prev_end)
    n_cur, n_prev = sum(v[0] for v in cur.values()), sum(v[0] for v in prev.values())
    if not n_cur or not n_prev:
        return ""
    if abs(n_cur - line.cur.orders) > 0.05 * max(line.cur.orders, 1) or abs(n_prev - line.prev.orders) > 0.05 * max(line.prev.orders, 1):
        return ""
    shifts = []
    for sub in set(cur) | set(prev):
        a = prev.get(sub, [0.0, 0.0])[0] / n_prev * 100
        b = cur.get(sub, [0.0, 0.0])[0] / n_cur * 100
        if abs(b - a) >= 3:
            shifts.append((sub, a, b))
    shifts.sort(key=lambda x: -abs(x[2] - x[1]))
    parts = []
    if shifts:
        parts.append("Cơ cấu Số đơn theo gói: " + ", ".join(f"{sub} {num(a, 0)}% → {num(b, 0)}%" for sub, a, b in shifts[:3]))
    else:
        parts.append("Cơ cấu Số đơn theo gói gần như không đổi (mọi gói lệch dưới 3 điểm %)")
    per_order = []
    for sub in sorted(cur, key=lambda k: -cur[k][0])[:2]:
        if sub in prev and prev[sub][0] and cur[sub][0]:
            a, b = prev[sub][1] / prev[sub][0], cur[sub][1] / cur[sub][0]
            if a and abs(b / a - 1) >= 0.05:
                per_order.append(f"{sub} {num(a)} → {num(b)} VND ({delta_pct(b, a)})")
    if per_order:
        parts.append("Doanh thu mỗi đơn: " + ", ".join(per_order))
    return "; ".join(parts) + "."


def _arppu_context(ds: Dataset, line: Line, report: Report) -> str:
    base = f"{_market_label(line)}: ARPPU {num(line.prev.arppu)} → {num(line.cur.arppu)} VND ({delta_pct(line.cur.arppu, line.prev.arppu)})"
    extra = mix_text(ds, line, report)
    return f"{base}. {extra}" if extra else f"{base}."


def kb_events(code: str, lo: date, hi: date, limit: int = 3) -> list[tuple[str, str, date]]:
    """Mục trong `knowledge-base/actions/**` có ngày rơi vào [lo, hi] ở tiêu đề hoặc vài dòng đầu — đối chiếu NGÀY, chưa kiểm
    nhân quả. Tách mục theo dòng bắt đầu bằng `## ` hoặc `### `."""
    try:
        kb_root = product.kb_dir(code=code)
        root = product.kb_dir("actions", code=code)
    except Exception:
        return []
    if not root.is_dir():
        return []
    date_re = re.compile(r"\b(\d{1,2})/(\d{1,2})(?:/(\d{4}))?\b")
    found: list[tuple[str, str, date]] = []
    for path in sorted(root.rglob("*.md")):
        title, head = None, []
        sections: list[tuple[str, list[str]]] = []
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("## ") or line.startswith("### "):
                if title:
                    sections.append((title, head))
                title, head = line.lstrip("# ").strip(), []
            elif title and line.strip() and len(head) < 6:
                head.append(line)
        if title:
            sections.append((title, head))
        for title, head in sections:
            hits = []
            for day_s, month_s, year_s in date_re.findall(title + "\n" + "\n".join(head)):
                try:
                    d = date(int(year_s) if year_s else hi.year, int(month_s), int(day_s))
                except ValueError:
                    continue
                if lo <= d <= hi:
                    hits.append(d)
            if hits:
                clean = re.sub(r"[*`|]", "", title).strip()
                found.append((clean[:110], path.relative_to(kb_root).as_posix(), max(hits)))
    found.sort(key=lambda x: -x[2].toordinal())
    return found[:limit]


def diagnose(report: Report) -> dict:
    t = report.total
    re_prev = t.prev.re or 1.0
    totals = t.contrib.as_dict()
    ranked = sorted(totals.items(), key=lambda kv: -abs(kv[1]))
    cells = [(l, f, v) for l in report.lines for f, v in l.contrib.as_dict().items() if v < 0]
    cells.sort(key=lambda x: x[2])
    worst = cells[0] if cells and -cells[0][2] >= MATERIAL * re_prev else None
    drag = sorted(((f, v) for f, v in totals.items() if v < 0), key=lambda kv: kv[1])
    return {"ranked": ranked, "worst": worst, "drag": drag, "re_prev": re_prev}


# ── dựng email ────────────────────────────────────────────────────────────────
def _freshness(ds: Dataset, report: Report) -> list[str]:
    notes = []
    months = sorted({f"{d:%Y-%m}" for d in (report.prev_start, report.end)})
    pulled = [ds.pulled.get(m, {}) for m in months]
    stamps = [p.get("pulled_at") for p in pulled if p.get("pulled_at")]
    if stamps:
        last = max(stamps)
        lag = (S.to_date(last) - report.end).days
        notes.append(f"Business Metrics lấy từ Power BI ngày {S.to_date(last):%d/%m/%Y}")
        if lag < 3:
            notes.append(f"kéo chỉ {lag} ngày sau khi kỳ đóng nên số 2–3 ngày cuối kỳ có thể còn tăng khi nguồn cập nhật thêm")
    return notes


def build_email(ds: Dataset, report: Report) -> tuple[Email, dict]:
    pal = load_palette(report.code)
    dg = diagnose(report)
    t = report.total
    sub = f"{range_text(report.start, report.end)}, so sánh với {range_text(report.prev_start, report.prev_end)}"
    label = period_label(report.start, report.end)
    is_block = label.startswith("W")
    title = f"{report.code} Business Report" + (f" {label.split()[0]}" if is_block else "")   # tiêu đề do Leader chốt 20/10/2026: "<mã> Business Report W2 (<kỳ>)"
    subject = f"{title} ({report.start:%d}-{report.end:%d/%m/%Y})" if (report.start.month, report.start.year) == (report.end.month, report.end.year) else f"{title} ({sub})"
    mail = Email(pal, kicker=f"{GROUP_NAME} · {pal.brand} ({report.code})", title=title, subtitle=sub, role=ROLE, subject=subject)
    mail.greeting()

    # ---- 1. trả lời ba câu hỏi
    d_re = t.cur.re - t.prev.re
    re_move = "tăng" if d_re > 0 else ("giảm" if d_re < 0 else "đi ngang")
    parts = [f"{FACTOR_NAME[f]} {signed_tr(v)} triệu" for f, v in dg["ranked"] if abs(v) >= 0.05e6 or f == dg["ranked"][0][0]]
    lead_factor, lead_value = dg["ranked"][0]
    cu, cc = t.contrib.user, t.contrib.cr
    net = ""
    if cu * cc < 0 and abs(cu + cc) < 0.5 * max(abs(cu), abs(cc)):
        net = f" User tổng và %CR_Tổng bù trừ nhau (gộp lại chỉ {signed_tr(cu + cc)} triệu, Số đơn {delta_pct(t.cur.orders, t.prev.orders) or DASH})."
    sign = 1 if lead_value > 0 else -1
    where = max(report.lines, key=lambda l: sign * l.contrib.as_dict()[lead_factor])
    where_v = where.contrib.as_dict()[lead_factor]
    where_txt = f" Chủ yếu ở {where.name} ({signed_tr(where_v)} triệu)." if sign * where_v > 0 else ""
    # Cơ cấu gói chỉ nêu MỘT lần: ở dòng "vấn đề chính" / "cần cải thiện" khi ARPPU kéo xuống, ở đây khi ARPPU là lý do tăng.
    lead_ctx = " " + _arppu_context(ds, where, report) if lead_factor == "arppu" and lead_value > 0 and where_txt else ""
    reason = Raw(
        f"{_b(f'Re {tr(t.cur.re)} triệu VND')} ({delta_pct(t.cur.re, t.prev.re) or DASH}, {signed_tr(d_re)} triệu so với {tr(t.prev.re)} triệu) — {re_move} chủ yếu "
        f"{_b('do ' + FACTOR_NAME[lead_factor])} ({signed_tr(lead_value)} triệu). Chia đủ: {_esc(' · '.join(parts))}.{_esc(net)}{_esc(where_txt)}{_esc(lead_ctx)}"
    )

    worst = dg["worst"]
    if worst:
        wl, wf, wv = worst
        note = " (mẫu nhỏ — xem cột Số đơn)" if wf in ("cr", "arppu") and _small(wl) else ""
        problem = Raw(f"{_b(_market_label(wl) + ' · ' + FACTOR_NAME[wf])} kéo Re {signed_tr(wv)} triệu ({_esc(num(-wv / dg['re_prev'] * 100, 1))}% Re kỳ trước){_esc(note)}. {_esc(_problem(wl, wf, report))}.{_esc(_offset(wl, wf))}{_esc(' ' + mix_text(ds, wl, report) if wf == 'arppu' and mix_text(ds, wl, report) else '')}")
    else:
        problem = Raw(f"Không có market × chỉ số nào kéo Re xuống từ {_esc(num(MATERIAL * 100, 0))}% Re kỳ trước trở lên trong kỳ này.")

    if dg["drag"]:
        f_drag, v_drag = dg["drag"][0]
        sig = ""
        if f_drag == "cr":
            movers = [(l, cr_significance(l.prev, l.cur)) for l in report.lines if l.contrib.cr < 0]
            movers = [(l, p) for l, p in movers if p is not None]
            if movers:
                best = min(movers, key=lambda x: x[0].contrib.cr)
                sig = f" Mức giảm %CR_Tổng lớn nhất ở {best[0].name} " + ("có ý nghĩa thống kê." if best[1] < ALPHA else "chưa đủ ý nghĩa thống kê (p = " + num(best[1], 3) + ").")
        other_f = "cr" if f_drag == "user" else "user"
        gain = t.contrib.as_dict()[other_f] if f_drag in ("user", "cr") else 0.0
        offset = ""
        if f_drag in ("user", "cr") and gain > 0:
            orders = f"Số đơn {num(t.prev.orders)} → {num(t.cur.orders)} ({delta_pct(t.cur.orders, t.prev.orders) or DASH})"
            if gain + v_drag >= 0:
                offset = f" {FACTOR_NAME[other_f]} cùng kỳ {signed_tr(gain)} triệu bù lại hết nên chưa mất doanh thu ({orders}) — tín hiệu để theo dõi."
            else:
                offset = f" {FACTOR_NAME[other_f]} cùng kỳ {signed_tr(gain)} triệu chỉ bù lại một phần: {orders}."
        elif f_drag == "arppu":
            arppu_lines = [l for l in report.lines if l.contrib.arppu < 0]
            if arppu_lines:
                target = min(arppu_lines, key=lambda l: l.contrib.arppu)
                if not (worst and worst[0] is target and worst[1] == "arppu"):   # dòng "vấn đề chính" đã nêu đúng ô này
                    offset = " " + _arppu_context(ds, target, report)
        improve = Raw(
            f"{_b(FACTOR_NAME[f_drag])}: cộng các market, chỉ số này kéo Re {signed_tr(v_drag)} triệu — đưa về mức kỳ trước (các chỉ số khác giữ nguyên) "
            f"là lấy lại khoảng {_b(tr(-v_drag) + ' triệu VND')} ({_esc(num(-v_drag / dg['re_prev'] * 100, 1))}% Re kỳ trước).{_esc(offset)}{_esc(sig)}"
        )
    else:
        weakest = min(dg["ranked"], key=lambda kv: kv[1])
        improve = Raw(f"Không chỉ số nào kéo Re xuống kỳ này; đóng góp thấp nhất là {_b(FACTOR_NAME[weakest[0]])} ({signed_tr(weakest[1])} triệu).")

    summary = [
        Row([Raw(_b("Doanh thu đổi vì đâu")), reason]),
        Row([Raw(_b("Vấn đề chính cần giải quyết")), problem]),
        Row([Raw(_b("Chỉ số cần cải thiện")), improve]),
    ]
    events = kb_events(report.code, report.prev_start, report.end)
    if events:
        items = "".join(f" <br>• {_esc(title)} <span style=\"color:{pal.muted};\">({_esc(f'{when:%d/%m}')} · {_esc(path)})</span>" for title, path, when in events)
        summary.append(Row([Raw(_b("Sự kiện đã ghi trong KB cùng kỳ")), Raw(f"Trùng ngày với kỳ so sánh hoặc kỳ báo cáo, chưa kiểm nhân quả:{items}")]))
    mail.section("1. Tóm tắt")
    mail.table([Col("Câu hỏi", 22), Col("Trả lời", 78)], summary)

    # ---- 2. Re đổi vì đâu — theo market
    mail.section("2. Re đổi vì đâu, theo market", "(triệu VND; mỗi cột = phần thay đổi của Re do chỉ số đó, cộng lại bằng Δ Re)")
    cols = [Col("Market", 15), Col("Re kỳ này", 14, "right"), Col("Δ Re", 10, "right"), Col("Do User tổng", 11, "right"),
            Col("Do %CR_Tổng", 11, "right"), Col("Do ARPPU", 10, "right"), Col("Do Admob", 10, "right"), Col("Lý do chính", 19)]
    rows = []
    for line in report.lines + [t]:
        c = line.contrib
        top = max(c.as_dict().items(), key=lambda kv: abs(kv[1]))
        why = DASH if abs(line.d_re) < 1 else f"{FACTOR_NAME[top[0]]} ({signed_tr(top[1])})"
        name = line.name if line is not t else "Tổng"
        if line.name == REST_LABEL:
            name = f"{REST_LABEL} ({len(line.members)})"
        rows.append(Row(
            [name, with_d(tr(line.cur.re), delta_pct(line.cur.re, line.prev.re)), signed_tr(line.d_re), signed_tr(c.user),
             signed_tr(c.cr), signed_tr(c.arppu), signed_tr(c.admob), why],
            kind="total" if line is t else "normal",
        ))
    mail.table(cols, rows)

    # ---- 3. chỉ số gốc
    mail.section("3. Chỉ số gốc", "(kỳ này, trong ngoặc là thay đổi so với kỳ trước; ARPPU chỉ so cùng market qua các kỳ)")
    cols = [Col("Market", 15), Col("User tổng", 14, "right"), Col("Số đơn", 12, "right"), Col("%CR_Tổng", 15, "right"),
            Col("ARPPU (VND)", 16, "right"), Col("Tỷ trọng User Ads", 14, "right"), Col("Me/Re", 14, "right")]
    rows = []
    for line in report.lines + [t]:
        p, c = line.prev, line.cur
        name = "Tổng" if line is t else (f"{REST_LABEL} ({len(line.members)})" if line.name == REST_LABEL else line.name)
        meRe = (c.me + c.overhead) / c.re * 100 if c.re else None
        meRe_p = (p.me + p.overhead) / p.re * 100 if p.re else None
        small = " *" if _small(line) else ""
        rows.append(Row(
            [name, with_d(num(c.users), delta_pct(c.users, p.users)), with_d(num(c.orders), delta_pct(c.orders, p.orders)) + small,
             with_d(pct(c.cr * 100 if c.cr is not None else None, 2), delta_pp(c.cr * 100 if c.cr is not None else None, p.cr * 100 if p.cr is not None else None, 2)),
             with_d(num(c.arppu), delta_pct(c.arppu, p.arppu)),
             with_d(pct(c.ads_share * 100 if c.ads_share is not None else None), delta_pp(c.ads_share * 100 if c.ads_share is not None else None, p.ads_share * 100 if p.ads_share is not None else None)),
             with_d(pct(meRe), delta_pp(meRe, meRe_p))],
            kind="total" if line is t else "normal",
        ))
    mail.table(cols, rows)

    # ---- ghi chú giới hạn
    notes = ["Me/Re = (ME tổng quảng cáo + ME Booking + ME Branding) ÷ Re, chưa gồm ME Tool và Lương NS (chỉ có cấp công ty)"]
    if any(_small(l) for l in report.lines + [t]):
        notes.append(f"Dấu * = dưới {SMALL_ORDERS} đơn ở một trong hai kỳ, %CR_Tổng và ARPPU của dòng đó dao động mạnh theo vài đơn")
    other = next((l for l in report.lines if l.name == OTHER_BUCKET), None)
    if other and other.cur.re / (t.cur.re or 1) >= 0.20:
        notes.append(f"{OTHER_BUCKET} chiếm {num(other.cur.re / t.cur.re * 100, 1)}% Re kỳ này và là phần dư của Business Metrics (mọi nước chưa tách riêng), chưa tách được từng nước")
    if t.contrib.approx or any(l.contrib.approx for l in report.lines):
        notes.append("có dòng đơn hoặc User tổng về 0 ở một kỳ nên phần thay đổi dồn vào %CR_Tổng")
    blended = (t.cur.cr or 0) - (t.prev.cr or 0)
    if t.contrib.cr and blended and (blended > 0) != (t.contrib.cr > 0):
        notes.append("%CR_Tổng gộp ở bảng 3 đi ngược chiều với cột Do %CR_Tổng ở bảng 2 vì tỷ trọng User giữa các market đổi; bảng 2 đo từng market nên không lẫn hiệu ứng này")
    notes += _freshness(ds, report)
    mail.callout("Giới hạn dữ liệu: " + "; ".join(n.rstrip(".") for n in notes) + ".")

    payload = {
        "product": report.code,
        "period": [str(report.start), str(report.end)],
        "prev": [str(report.prev_start), str(report.prev_end)],
        "total": {"re": t.cur.re, "re_prev": t.prev.re, "contrib": t.contrib.as_dict()},
        "lines": [
            {"name": l.name, "members": l.members, "re": l.cur.re, "re_prev": l.prev.re, "contrib": l.contrib.as_dict(),
             "users": [l.prev.users, l.cur.users], "orders": [l.prev.orders, l.cur.orders]}
            for l in report.lines
        ],
        "worst": None if not dg["worst"] else {"line": dg["worst"][0].name, "factor": dg["worst"][1], "value": dg["worst"][2]},
        "notes": notes,
    }
    return mail, payload


def main() -> int:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--product", required=True, help="mã sản phẩm (AA, MA, …)")
    ap.add_argument("--start", help="YYYY-MM-DD; mặc định khối tuần Wn mới nhất đã trọn")
    ap.add_argument("--end", help="YYYY-MM-DD")
    ap.add_argument("--out", help="thư mục ghi html/txt/json (mặc định ./_email_preview)")
    args = ap.parse_args()
    code = args.product.upper()
    if args.start and args.end:
        start, end = date.fromisoformat(args.start), date.fromisoformat(args.end)
    else:
        year, month, n = S.latest_complete_week(date.today())
        start, end = S.week_block(year, month, n)
    length = (end - start).days + 1
    prev_start = start - timedelta(days=length)
    ds = load_dataset(code, start, end, prev_start)
    try:
        report = build_report(ds, start, end)
    except DataNotReady as exc:
        print(f"CHƯA DỰNG ĐƯỢC: {exc}")
        return 2
    mail, payload = build_email(ds, report)
    out = Path(args.out or "_email_preview")
    out.mkdir(parents=True, exist_ok=True)
    stem = f"{code}_business_{start:%Y%m%d}_{end:%Y%m%d}"
    (out / f"{stem}.html").write_text(mail.render_html(), encoding="utf-8")
    (out / f"{stem}.txt").write_text(mail.render_text(), encoding="utf-8")
    (out / f"{stem}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    print(f"Subject: {mail.subject}")
    print(f"Đã ghi {out / (stem + '.html')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
