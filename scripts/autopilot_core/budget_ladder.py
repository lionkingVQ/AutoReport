#!/usr/bin/env python3
"""budget_ladder — luật ngân sách v3 DÙNG CHUNG cho UAC + ASA Autopilot (SPEC v3.1 §B.2, LuongTD 11/11/2026).

Luật của LuongTD: camp tiêu hết ngân sách ngày VÀ CPI dưới mục tiêu → máy tự tăng ngân sách trong giới hạn
(+10% / +20%); bước lớn hơn hoặc vượt phong bì → đề xuất để duyệt; chiều giảm đối xứng. Module này chỉ gồm HÀM
THUẦN (không I/O, không mạng, không import engine): hai engine gọi với số của mình, mọi con số do Python tính.

Từ khoá cấu hình (`cfg`) theo tên khối `scale_v3` của UAC (đơn vị phần trăm cho bước / trần); engine ASA dựng
dict cùng tên từ khoá `rules.R5_scale.budget_*` của mình (phân số × 100):
    hit_ratio, hit_days_min, hit_days_strong, min_data_days, hit_days_min_post_change, constrained_min_hit_days,
    u7_min, cpi7_lt_target, cpi7_max_x_kpi, cpi14_max_x_kpi, strong_cpi7_hi80_max_x_kpi, strong_cpi14_max_x_kpi,
    step_pct, strong_step_pct, min_step_pct, quality_missing_max_step_pct, spacing_days_after_10,
    spacing_days_after_20, ladder_gap_days, ladder_max_pct, ladder_hold_days, eval_window_days, anchor_floor_days,
    min_spend_response, response_window_days, response_block_days, marginal_cpi_max_x_kpi, precedent_min_events,
    revert_rise_floor_pct, revert_rise_cap_pct, propose_step_pct, propose_cpi7_hi80_max_x_kpi, trim_after_days,
    trim_budget_x_spend, trim_to_x_spend
  chiều giảm (`down_step`) đọc khối `scale_v3_down`: cpi7_over_x_target, cpi14_over_x_kpi, step_pct, strong_step_pct.
Thiếu khoá → KeyError (không tự lùi về số mặc định — lùi im lặng là nới luật mà không ai thấy).

Ngữ nghĩa chốt:
- "Hết ngân sách" chỉ đếm ngày SAU lần đổi ngân sách gần nhất (bất kể ai đổi). Ngày đổi là ngày đầu tiên ngân sách
  mới xuất hiện trong chuỗi; ngày đó chi lẫn hai mức nên KHÔNG đếm. Ngày thiếu chi hoặc thiếu ngân sách không vào
  mẫu số (sửa lỗi U7 của UAC).
- Thang = chuỗi bước TĂNG của bot cách nhau ≤ ladder_gap_days; mốc = min(ngân sách trước bước đầu, ngân sách thấp
  nhất 28 ngày). Nghỉ quá gap rồi bước tiếp mở thang mới với mốc = min(ngân sách hiện hành, thấp nhất 28 ngày), nên
  +30%/thang không cộng dồn. Không có bước bot nào trong 28 ngày → không có thang (luỹ kế 28 ngày chặn thay).
- Luỹ kế 28 ngày: ngân sách mới ÷ ngân sách thấp nhất 28 ngày; AUTO ≤ cum28_auto_x, duyệt ≤ cum28_approve_x, hơn
  nữa CẤM (writer cả hai engine giữ trần cứng riêng). Không tính được → CẤM (đọc lỗi = từ chối cho chiều tăng).
- Ngưỡng hoàn thang = clamp(r_max(Δs thực, CPI14 trước, marginal_cpi_max_x_kpi × KPI), floor, cap): mức CPI bình
  quân được phép tăng mà CPI biên vẫn ≤ ngưỡng biên.

    python scripts/autopilot_core/budget_ladder.py --selftest
"""
from __future__ import annotations

import math
import statistics
import sys
from dataclasses import dataclass, field, replace
from datetime import date, datetime, timedelta
from typing import Any, Iterable, Mapping, Optional, Sequence

_TOL = 1e-9
QUALITIES = ("GREEN", "MISSING", "AMBER", "RED")
LADDER_STATES = ("OPEN", "HOLD", "STOPPED", "KEPT", "REVERTED")
VERDICT_KINDS = ("NONE", "STOP", "KEEP", "REVERT_FULL", "REVERT_HALF")
CUM28_CLASSES = ("AUTO", "APPROVE", "FORBIDDEN")


# --------------------------------------------------------------------------------------------- tiện ích
def _f(v: Any) -> Optional[float]:
    """Số hữu hạn (bool / None / NaN / vô cực → None)."""
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, (int, float)):
        x = float(v)
        return x if math.isfinite(x) else None
    return None


def _day(v: Any) -> date:
    return v.date() if isinstance(v, datetime) else v


def _same(a: float, b: float) -> bool:
    return abs(a - b) <= max(1e-9, 1e-6 * max(abs(a), abs(b)))


# --------------------------------------------------------------------------------------------- kiểu
@dataclass(frozen=True)
class DayPoint:
    """Một ngày của MỘT camp: chi, ngân sách ngày hiệu lực của chính ngày đó, chuyển đổi (None = thiếu dữ liệu)."""
    day: date
    spend: Optional[float]
    budget: Optional[float]
    conversions: Optional[float] = None


@dataclass(frozen=True)
class Held:
    """Kết quả điều kiện A ("hết ngân sách"). hits/days = số ngày chạm / số ngày có dữ liệu trong cửa sổ đã xét;
    since = ngày đổi ngân sách gần nhất nằm trong cửa sổ (None = không đổi trong cửa sổ)."""
    held: bool
    strong: bool
    why: str
    hits: int = 0
    days: int = 0
    since: Optional[date] = None
    u7: Optional[float] = None


@dataclass
class Ladder:
    """Thang hiện hành. steps = [(ngày, ngân sách trước, ngân sách sau)] các bước TĂNG của bot.

    state ∈ {OPEN, HOLD, STOPPED, KEPT, REVERTED}: current_ladder chỉ suy được OPEN / HOLD (chạm trần thang khi bên
    gọi đưa ladder_max_pct) / STOPPED / REVERTED (bot đã hạ sau thang); KEPT và STOPPED theo phán quyết do engine
    phủ lên từ bộ nhớ của mình (dataclasses.replace). closed = đã nghỉ quá gap_days (bước kế tiếp mở thang mới);
    next_anchor = mốc áp cho bước kế tiếp (thang còn mở: = anchor; đã đóng: min(ngân sách hiện hành, thấp nhất 28
    ngày))."""
    anchor: float
    start: date
    steps: list
    state: str
    closed: bool = False
    next_anchor: Optional[float] = None

    @property
    def top(self) -> float:
        return float(self.steps[-1][2]) if self.steps else float(self.anchor)

    @property
    def last_step_day(self) -> Optional[date]:
        return self.steps[-1][0] if self.steps else None

    def ceiling(self, ladder_max_pct: float) -> float:
        base = self.next_anchor if self.next_anchor is not None else self.anchor
        return float(base) * (1.0 + float(ladder_max_pct) / 100.0)


@dataclass(frozen=True)
class Verdict:
    kind: str                 # NONE | STOP | KEEP | REVERT_FULL | REVERT_HALF
    why: str
    numbers: dict = field(default_factory=dict)


# --------------------------------------------------------------------------------------------- điều kiện A
def hit_days(points: Sequence[DayPoint], *, ratio: float, since: Optional[date] = None) -> tuple[int, int]:
    """(số ngày chi ≥ ratio × ngân sách CỦA CHÍNH NGÀY ĐÓ, số ngày có dữ liệu), chỉ đếm ngày > since.
    Ngày thiếu chi hoặc thiếu / ≤ 0 ngân sách KHÔNG tính vào mẫu số."""
    hits = n = 0
    for p in points:
        if since is not None and p.day <= since:
            continue
        s, b = _f(p.spend), _f(p.budget)
        if s is None or b is None or b <= 0:
            continue
        n += 1
        if s >= ratio * b - _TOL:
            hits += 1
    return hits, n


def last_budget_change(points: Sequence[DayPoint]) -> Optional[date]:
    """Ngày gần nhất mà ngân sách khác ngày có ngân sách liền trước (mọi người đổi) = ngày đầu tiên của mức mới."""
    seq = sorted((p for p in points if _f(p.budget) is not None), key=lambda p: p.day)
    last = None
    for prev, cur in zip(seq, seq[1:]):
        if not _same(float(prev.budget), float(cur.budget)):
            last = cur.day
    return last


def _util(points: Iterable[DayPoint], since: Optional[date] = None) -> Optional[float]:
    s_sum = b_sum = 0.0
    n = 0
    for p in points:
        if since is not None and p.day <= since:
            continue
        s, b = _f(p.spend), _f(p.budget)
        if s is None or b is None or b <= 0:
            continue
        s_sum += s
        b_sum += b
        n += 1
    return s_sum / b_sum if n and b_sum > 0 else None


def budget_held(points: Sequence[DayPoint], *, ratio: float, min_days: int, strong_days: int, min_data_days: int,
                min_days_post_change: int, constrained_flag: bool, u7: Optional[float], u7_min: float,
                constrained_min_hit_days: int = 2, window_days: int = 7) -> Held:
    """Điều kiện A (§B.3.1 / §B.4) trên cửa sổ `window_days` ngày lịch kết thúc ở ngày mới nhất của `points`
    (D-1). Ngày trước cửa sổ chỉ dùng để phát hiện lần đổi ngân sách.

    Không đổi trong cửa sổ: chạm ≥ min_days với ≥ min_data_days ngày có dữ liệu; HOẶC u7 (bên gọi đưa, None → tự tính
    Σchi ÷ Σngân sách trên ngày có dữ liệu) ≥ u7_min với ≥ min_data_days ngày; HOẶC constrained_flag và chạm ≥
    constrained_min_hit_days. "Mạnh" = chạm ≥ strong_days khi cả window_days ngày đều có dữ liệu.
    Có đổi trong cửa sổ: chỉ xét w ngày có dữ liệu SAU lần đổi; cần w ≥ min_days_post_change và chạm ≥
    max(min_days_post_change, ⌈min_days/window_days × w⌉); U7 (vẫn đòi ≥ min_data_days ngày) và nhánh constrained
    cũng chỉ tính trên các ngày đó; không bao giờ "mạnh"."""
    pts = sorted(points, key=lambda p: p.day)
    if not pts:
        return Held(False, False, "không có dữ liệu ngày")
    end = pts[-1].day
    start = end - timedelta(days=window_days - 1)
    win = [p for p in pts if start <= p.day <= end]
    chg = last_budget_change(pts)
    if chg is not None and chg >= start:
        hits, w = hit_days(win, ratio=ratio, since=chg)
        u = _util(win, since=chg)
        if w < min_days_post_change:
            return Held(False, False, f"ngân sách đổi ngày {chg.isoformat()}: mới có {w} ngày dữ liệu sau lần đổi "
                        f"(cần ≥ {min_days_post_change})", hits, w, chg, u)
        need = max(min_days_post_change, -(-int(min_days) * w // int(window_days)))
        if hits >= need:
            return Held(True, False, f"chạm {hits}/{w} ngày sau lần đổi {chg.isoformat()} (cần {need})",
                        hits, w, chg, u)
        if w >= min_data_days and u is not None and u >= u7_min - _TOL:
            return Held(True, False, f"tiêu {u:.0%} ngân sách trên {w} ngày sau lần đổi", hits, w, chg, u)
        if constrained_flag and hits >= constrained_min_hit_days:
            return Held(True, False, f"nền tảng báo bị giới hạn ngân sách + chạm {hits} ngày sau lần đổi",
                        hits, w, chg, u)
        return Held(False, False, f"chỉ chạm {hits}/{w} ngày sau lần đổi {chg.isoformat()} (cần {need})",
                    hits, w, chg, u)
    hits, n = hit_days(win, ratio=ratio)
    u = _f(u7) if _f(u7) is not None else _util(win)
    strong = n >= window_days and hits >= strong_days
    if n >= min_data_days and hits >= min_days:
        return Held(True, strong, f"chạm {hits}/{n} ngày", hits, n, None, u)
    if n >= min_data_days and u is not None and u >= u7_min - _TOL:
        return Held(True, False, f"tiêu {u:.0%} ngân sách 7 ngày", hits, n, None, u)
    if constrained_flag and hits >= constrained_min_hit_days:
        return Held(True, False, f"nền tảng báo bị giới hạn ngân sách + chạm {hits} ngày", hits, n, None, u)
    if n < min_data_days:
        return Held(False, False, f"chỉ {n} ngày có dữ liệu (cần ≥ {min_data_days})", hits, n, None, u)
    return Held(False, False, f"chỉ chạm {hits}/{n} ngày (cần {min_days})", hits, n, None, u)


def response_block(responses: Iterable[tuple[date, Optional[float]]], *, now: date, cfg: Mapping) -> bool:
    """§B.3.1 "chặn thêm": trong response_block_days ngày qua có bước tăng mà phản ứng chi 3 ngày < min_spend_response
    → camp không còn bị ngân sách giữ → không tăng."""
    now = _day(now)
    for d, r in responses or ():
        rv = _f(r)
        if rv is None:
            continue
        if 0 <= (now - _day(d)).days <= int(cfg["response_block_days"]) and rv < float(cfg["min_spend_response"]):
            return True
    return False


# --------------------------------------------------------------------------------------------- điều kiện B
def threshold(kpi: float, target: Optional[float]) -> float:
    """min(target, kpi) khi có target (tCPA / CPA goal hiệu lực, > 0), ngược lại kpi."""
    t = _f(target)
    return min(t, float(kpi)) if t is not None and t > 0 else float(kpi)


def cpi_gate(*, cpi7: Optional[float], cpi14: Optional[float], kpi: Optional[float], target: Optional[float],
             cfg: Mapping) -> tuple[bool, str]:
    """Điều kiện B (§B.3.2 / §B.4): CPI7 < target (khi có), CPI7 ≤ cpi7_max_x_kpi × KPI, CPI14 ≤ cpi14_max_x_kpi × KPI.
    Thiếu số → không đạt (chiều tăng: đọc lỗi = từ chối)."""
    c7, c14, k = _f(cpi7), _f(cpi14), _f(kpi)
    if c7 is None or c14 is None or k is None or k <= 0:
        return False, "thiếu CPI7 / CPI14 / KPI"
    t = _f(target)
    if bool(cfg["cpi7_lt_target"]) and t is not None and t > 0 and not c7 < t - _TOL:
        return False, f"CPI7 {c7:,.2f} không dưới mục tiêu {t:,.2f}"
    if c7 > float(cfg["cpi7_max_x_kpi"]) * k + _TOL:
        return False, f"CPI7 {c7:,.2f} vượt KPI {k:,.2f}"
    if c14 > float(cfg["cpi14_max_x_kpi"]) * k + _TOL:
        return False, f"CPI14 {c14:,.2f} vượt KPI {k:,.2f}"
    return True, "CPI dưới min(mục tiêu, KPI)"


def strong_ok(*, held: Held, cpi7_hi80: Optional[float], cpi14: Optional[float], kpi: Optional[float],
              quality: str, saturated: bool, prev_verdict: Optional[str], cfg: Mapping) -> bool:
    """Đủ điều kiện bước +20% (§B.3.3): A mạnh, CPI7_hi80 ≤ strong_cpi7_hi80_max_x_kpi × KPI, CPI14 ≤
    strong_cpi14_max_x_kpi × KPI, chất lượng XANH, không có điểm bão hoà còn hiệu lực, thang trước (nếu có) KEEP."""
    hi, c14, k = _f(cpi7_hi80), _f(cpi14), _f(kpi)
    if not (held.held and held.strong) or hi is None or c14 is None or k is None or k <= 0:
        return False
    if str(quality or "").upper() != "GREEN" or saturated:
        return False
    if prev_verdict not in (None, "KEEP"):
        return False
    return (hi <= float(cfg["strong_cpi7_hi80_max_x_kpi"]) * k + _TOL
            and c14 <= float(cfg["strong_cpi14_max_x_kpi"]) * k + _TOL)


# --------------------------------------------------------------------------------------------- 28 ngày
def floor28(points: Sequence[DayPoint], *, now: date, days: int = 28) -> Optional[float]:
    """Ngân sách thấp nhất trong `days` ngày trượt kết thúc ở `now` (gồm ngày `now` nếu bên gọi đưa điểm hôm nay)."""
    now = _day(now)
    lo = now - timedelta(days=days - 1)
    vals = [float(p.budget) for p in points if lo <= p.day <= now and _f(p.budget) is not None and p.budget > 0]
    return min(vals) if vals else None


def cum28_x(new_budget: float, points: Sequence[DayPoint], *, now: date, days: int = 28) -> Optional[float]:
    """new_budget ÷ floor28; None khi không tính được."""
    fl = floor28(points, now=now, days=days)
    nb = _f(new_budget)
    if fl is None or fl <= 0 or nb is None:
        return None
    return nb / fl


def cum28_gate(x: Optional[float], *, auto_x: float, approve_x: float) -> str:
    """AUTO (≤ auto_x) · APPROVE (≤ approve_x) · FORBIDDEN (vượt, hoặc không tính được — chiều tăng đọc lỗi = từ chối)."""
    v = _f(x)
    if v is None:
        return "FORBIDDEN"
    if v <= float(auto_x) + 1e-6:
        return "AUTO"
    if v <= float(approve_x) + 1e-6:
        return "APPROVE"
    return "FORBIDDEN"


# --------------------------------------------------------------------------------------------- CPI biên
def precedent_ratio(events: Iterable[tuple[float, float]], *, min_events: int) -> Optional[float]:
    """events = (CPI trước, CPI biên) của các lần NGƯỜI tăng ngân sách trong cửa sổ. Trung vị (CPI biên ÷ CPI trước),
    điểm ước lượng, không đòi |z| ≥ 2. Ít hơn min_events lần đo hợp lệ → None (không áp cổng)."""
    ratios = []
    for ev in events or ():
        try:
            b, m = _f(ev[0]), _f(ev[1])
        except (TypeError, IndexError):
            continue
        if b is None or m is None or b <= 0 or m <= 0:
            continue
        ratios.append(m / b)
    if len(ratios) < int(min_events):
        return None
    return float(statistics.median(ratios))


def precedent_gate(*, cpi7: Optional[float], events: Iterable[tuple[float, float]], kpi: float, cfg: Mapping,
                   portfolio_x: Optional[float] = None) -> dict:
    """Cổng tiền lệ CPI biên (§B.3.2b). block = CPI7 × M_camp > marginal_cpi_max_x_kpi × KPI (chặn AUTO, không chặn
    đề xuất). Chưa đủ lần đo → không chặn; khi bên gọi đưa hệ số danh mục (`portfolio_x`, đọc từ policy) thì in số
    ước theo hệ số đó. Có M_camp mà thiếu CPI7 → chặn."""
    evs = list(events or ())
    n = sum(1 for e in evs if isinstance(e, (tuple, list)) and len(e) >= 2 and _f(e[0]) and _f(e[1])
            and e[0] > 0 and e[1] > 0)
    m = precedent_ratio(evs, min_events=int(cfg["precedent_min_events"]))
    c7, k = _f(cpi7), float(kpi)
    lim = float(cfg["marginal_cpi_max_x_kpi"]) * k
    out = {"m_camp": m, "n": n, "expected_mcpi": None, "limit": lim, "portfolio_mcpi": None, "block": False,
           "why": ""}
    if m is None:
        px = _f(portfolio_x)
        if px is not None and c7 is not None:
            out["portfolio_mcpi"] = c7 * px
        out["why"] = f"chưa có tiền lệ riêng ({n} lần đo, cần {cfg['precedent_min_events']})"
        return out
    if c7 is None:
        out.update(block=True, why="có tiền lệ CPI biên nhưng thiếu CPI7")
        return out
    out["expected_mcpi"] = c7 * m
    out["block"] = c7 * m > lim + _TOL
    out["why"] = (f"CPI biên dự kiến {c7 * m:,.2f} " + ("vượt" if out["block"] else "trong") + f" ngưỡng {lim:,.2f} "
                  f"({n} lần đo, hệ số {m:.2f})")
    return out


def r_max(delta_spend: float, cpi_before: float, marginal_max: float) -> float:
    """(1+Δs)/(1+Δs·c/marginal_max) − 1: mức tăng CPI bình quân lớn nhất mà CPI biên vẫn ≤ marginal_max.
    Δs ≤ 0 hoặc số không hợp lệ → 0 (ngưỡng chặt nhất; bên gọi kẹp sàn)."""
    ds, c, m = _f(delta_spend), _f(cpi_before), _f(marginal_max)
    if ds is None or c is None or m is None or ds <= 0 or c <= 0 or m <= 0:
        return 0.0
    den = 1.0 + ds * c / m
    return (1.0 + ds) / den - 1.0 if den > 0 else 0.0


def implied_mcpi(spend_before: Optional[float], inst_before: Optional[float], spend_after: Optional[float],
                 inst_after: Optional[float]) -> Optional[float]:
    """CPI biên ngầm định = Δchi ÷ Δinstall (cùng độ dài cửa sổ trước / sau). Δinstall ≤ 0, Δchi < 0 hoặc thiếu số
    → None (không in một con số vô nghĩa)."""
    sb, ib, sa, ia = (_f(x) for x in (spend_before, inst_before, spend_after, inst_after))
    if None in (sb, ib, sa, ia):
        return None
    di, ds = ia - ib, sa - sb
    if di <= 0 or ds < 0:
        return None
    return ds / di


def spend_response(avg_before: Optional[float], avg_after: Optional[float], budget_before: Optional[float],
                   budget_after: Optional[float]) -> Optional[float]:
    """(chi TB sau − chi TB trước) ÷ (ngân sách sau − ngân sách trước); None khi mẫu số ≤ 0 hoặc thiếu số."""
    ab, aa, bb, ba = (_f(x) for x in (avg_before, avg_after, budget_before, budget_after))
    if None in (ab, aa, bb, ba) or ba - bb <= 0:
        return None
    return (aa - ab) / (ba - bb)


# --------------------------------------------------------------------------------------------- thang
def current_ladder(bot_budget_steps: Sequence[tuple[date, float, float]], points: Sequence[DayPoint], *, now: date,
                   gap_days: int, floor_days: int = 28, ladder_max_pct: Optional[float] = None) -> Optional[Ladder]:
    """Thang = chuỗi bước TĂNG của bot, hai bước liền nhau cách ≤ gap_days; bước giảm của bot cắt chuỗi.
    Trả chuỗi gần nhất có bước trong floor_days ngày qua, ngược lại None.

    anchor = min(ngân sách trước bước đầu, floor28(points)). Nghỉ quá gap_days → closed, và mốc cho bước kế tiếp
    (next_anchor) = min(ngân sách hiện hành, floor28): mở thang mới KHÔNG được mốc cao hơn ngân sách thấp nhất 28
    ngày, nên +30% / thang không cộng dồn thành luỹ kế lớn. Bot hạ sau thang → REVERTED (về ≤ mốc) / STOPPED."""
    now = _day(now)
    steps = []
    for st in bot_budget_steps or ():
        try:
            d, b, a = _day(st[0]), _f(st[1]), _f(st[2])
        except (TypeError, IndexError):
            continue
        if d is None or b is None or a is None or b <= 0 or a <= 0:
            continue
        steps.append((d, b, a))
    steps.sort(key=lambda s: s[0])
    chain: list = []
    after_chain: list = []
    for s in steps:
        up = s[2] > s[1] * (1.0 + 1e-9)
        if up:
            if after_chain or (chain and (s[0] - chain[-1][0]).days > gap_days):
                chain, after_chain = [], []
            chain.append(s)
        elif chain:
            after_chain.append(s)
    if not chain or (now - chain[-1][0]).days > floor_days:
        return None
    fl = floor28(points, now=now, days=floor_days)
    anchor = min(chain[0][1], fl) if fl is not None else chain[0][1]
    current = chain[-1][2]
    if after_chain:
        current = after_chain[-1][2]
    else:
        latest = [p for p in sorted(points, key=lambda p: p.day) if p.day <= now and _f(p.budget) is not None]
        if latest and latest[-1].day >= chain[-1][0]:
            current = float(latest[-1].budget)
    closed = (now - chain[-1][0]).days > gap_days
    nxt = anchor if not closed else (min(current, fl) if fl is not None else current)
    state = "OPEN"
    if after_chain:
        state = "REVERTED" if any(a <= anchor * (1.0 + 1e-6) for _, _, a in after_chain) else "STOPPED"
    elif ladder_max_pct is not None and chain[-1][2] >= anchor * (1.0 + float(ladder_max_pct) / 100.0) * (1 - 1e-6):
        state = "HOLD"
    return Ladder(anchor=float(anchor), start=chain[0][0], steps=list(chain), state=state, closed=closed,
                  next_anchor=float(nxt))


def choose_step(*, strong: bool, quality: str, cfg: Mapping) -> Optional[float]:
    """quality ∈ {GREEN, MISSING, AMBER, RED}. strong ∧ GREEN → strong_step_pct; GREEN → step_pct; MISSING →
    min(step_pct, quality_missing_max_step_pct) (0 → None); AMBER / RED / lạ → None. Trả phân số (0,10 = +10%).
    `strong` là kết quả strong_ok (bên gọi tính)."""
    q = str(quality or "").upper()
    if q == "GREEN":
        return float(cfg["strong_step_pct"] if strong else cfg["step_pct"]) / 100.0
    if q == "MISSING":
        s = min(float(cfg["step_pct"]), float(cfg["quality_missing_max_step_pct"]))
        return s / 100.0 if s > 0 else None
    return None


def clamp_to_ceiling(step: Optional[float], current: float, ceiling: Optional[float], cfg: Mapping) -> Optional[float]:
    """Cắt bước để current × (1+step) ≤ ceiling; phần còn lại < min_step_pct → None. ceiling None → giữ bước."""
    s, cur = _f(step), _f(current)
    if s is None or cur is None or cur <= 0:
        return None
    ce = _f(ceiling)
    if ce is None:
        return s
    if cur * (1.0 + s) <= ce * (1.0 + 1e-9):
        return s
    cut = ce / cur - 1.0
    if cut < float(cfg["min_step_pct"]) / 100.0 - _TOL:
        return None
    return cut


def clamp_to_ladder(step: Optional[float], ladder: Optional[Ladder], current: float, cfg: Mapping) -> Optional[float]:
    """Cắt bước để current × (1+step) ≤ mốc × (1 + ladder_max_pct); mốc = ladder.next_anchor (thang đã đóng) hoặc
    anchor. Còn < min_step_pct → None (vào HOLD). Không có thang → giữ bước (luỹ kế 28 ngày chặn thay)."""
    if ladder is None:
        s = _f(step)
        return s if s is not None and _f(current) is not None and current > 0 else None
    return clamp_to_ceiling(step, current, ladder.ceiling(float(cfg["ladder_max_pct"])), cfg)


def spacing_ok(last_step: Optional[tuple[date, float]], *, now: date, cfg: Mapping) -> bool:
    """last_step = (ngày, bước phân số) của bước tăng gần nhất của bot. Bước ≤ +10% → cách ≥ spacing_days_after_10;
    > +10% → cách ≥ spacing_days_after_20. Không có bước → True."""
    if not last_step:
        return True
    d, s = _day(last_step[0]), _f(last_step[1])
    gap = (_day(now) - d).days
    if s is None:
        return gap >= int(cfg["spacing_days_after_20"])
    need = int(cfg["spacing_days_after_10"]) if s <= 0.10 + 1e-6 else int(cfg["spacing_days_after_20"])
    return gap >= need


def ladder_verdict(ladder: Ladder, *, now: date, cpi7_after: Optional[float], cpi14_pre: Optional[float],
                   cpi14_after: Optional[float], delta_spend: Optional[float], kpi: float,
                   response3: Optional[float], mcpi_lo80: Optional[float], mcpi_usable: bool,
                   cfg: Mapping) -> Verdict:
    """Phán quyết thang (§B.3.7). Các vế HOÀN xét TRƯỚC (budget F BUD-2: thang nhiều bước mà bước cuối không tiêu hết
    vẫn phải bị chấm hoàn khi các bước trước đã làm chi tăng ở CPI biên xấu):
    1. +ladder_hold_days sau bước cuối: CPI7 > KPI → REVERT_FULL;
    2. mCPI: lo80 > mcpi_full_revert_x_kpi (1,2) × KPI → REVERT_FULL; đo được (|z| ≥ 2) và lo80 >
       mcpi_half_revert_x_kpi (1,0) × KPI → REVERT_HALF (giữ phán quyết hiện có của hai engine);
    3. eval_window_days sau bước đầu (14v14): CPI14 sau ÷ CPI14 trước − 1 > clamp(r_max(Δs thực, CPI14 trước,
       marginal_cpi_max_x_kpi × KPI), revert_rise_floor_pct, revert_rise_cap_pct) → REVERT_FULL;
    4. +response_window_days sau bước cuối: phản ứng chi < min_spend_response → STOP (không hoàn; KHÔNG phải phán
       quyết cuối — engine chấm tiếp các vế hoàn tới khi KEEP / REVERT);
    5. KEEP chỉ khi đã qua 14v14 (eval_window_days từ bước đầu) VÀ đã giữ ladder_hold_days từ bước cuối (BUD-3: chạm
       trần → giữ 7 ngày rồi mới chấm, để vế CPI7 của bước cuối kịp xét); chưa đủ / thiếu số → NONE.
    Thang đã KEPT / STOPPED / REVERTED → NONE."""
    now = _day(now)
    k = float(kpi)
    if ladder.state in ("KEPT", "STOPPED", "REVERTED"):
        return Verdict("NONE", f"thang đã {ladder.state}")
    if not ladder.steps:
        return Verdict("NONE", "thang chưa có bước")
    d_last = (now - ladder.steps[-1][0]).days
    d_first = (now - ladder.start).days
    nums: dict = {"days_since_last": d_last, "days_since_first": d_first, "anchor": ladder.anchor,
                  "top": ladder.top, "kpi": k}
    r3 = _f(response3)
    stop = r3 is not None and d_last >= int(cfg["response_window_days"]) and r3 < float(cfg["min_spend_response"]) - _TOL
    if r3 is not None:
        nums["response3"] = r3

    def _stop_or(v: Verdict) -> Verdict:
        if stop:
            return Verdict("STOP", f"chi chỉ tăng {r3:.0%} phần ngân sách thêm sau {cfg['response_window_days']} ngày — "
                           "camp không còn bị ngân sách giữ, dừng thang (chưa vượt vế hoàn nào)", nums)
        return v
    c7 = _f(cpi7_after)
    if d_last >= int(cfg["ladder_hold_days"]) and c7 is not None and c7 > k + _TOL:
        nums["cpi7_after"] = c7
        return Verdict("REVERT_FULL", f"CPI7 {c7:,.2f} vượt KPI {k:,.2f} sau {d_last} ngày từ bước cuối", nums)
    lo = _f(mcpi_lo80)
    if lo is not None:
        full = float(cfg.get("mcpi_full_revert_x_kpi", 1.2))
        half = float(cfg.get("mcpi_half_revert_x_kpi", 1.0))
        nums["mcpi_lo80"] = lo
        if lo > full * k + _TOL:
            return Verdict("REVERT_FULL", f"cận dưới CPI biên {lo:,.2f} > {full:g} × KPI", nums)
        if mcpi_usable and lo > half * k + _TOL:
            return Verdict("REVERT_HALF", f"cận dưới CPI biên {lo:,.2f} > {half:g} × KPI", nums)
    if d_first < int(cfg["eval_window_days"]):
        return _stop_or(Verdict("NONE", f"chưa tới ngày chấm thang ({d_first}/{cfg['eval_window_days']} ngày)", nums))
    pre, post, ds = _f(cpi14_pre), _f(cpi14_after), _f(delta_spend)
    if pre is None or post is None or ds is None or pre <= 0:
        return _stop_or(Verdict("NONE", "thiếu CPI14 trước / sau hoặc mức tăng chi để chấm thang", nums))
    rm = r_max(ds, pre, float(cfg["marginal_cpi_max_x_kpi"]) * k)
    thr = min(max(rm, float(cfg["revert_rise_floor_pct"]) / 100.0), float(cfg["revert_rise_cap_pct"]) / 100.0)
    rise = post / pre - 1.0
    nums.update({"r_max": rm, "threshold": thr, "rise": rise, "delta_spend": ds, "cpi14_pre": pre,
                 "cpi14_after": post})
    if rise > thr + _TOL:
        return Verdict("REVERT_FULL", f"CPI14 tăng {rise:.1%} > ngưỡng hoàn {thr:.1%} (r_max {rm:.1%})", nums)
    if stop:
        return _stop_or(Verdict("NONE", "", nums))
    if d_last < int(cfg["ladder_hold_days"]):
        return Verdict("NONE", f"14v14 chưa vượt ngưỡng hoàn nhưng bước cuối mới giữ {d_last}/{cfg['ladder_hold_days']} "
                       "ngày — chưa GIỮ (chờ vế CPI7 của bước cuối)", nums)
    return Verdict("KEEP", f"CPI14 tăng {rise:.1%} ≤ ngưỡng hoàn {thr:.1%}", nums)


def trim_target(budget: Optional[float], spend_avg7: Optional[float], *, days_since_step: int,
                cfg: Mapping) -> Optional[float]:
    """§B.3.7 mục 1: sau trim_after_days ngày mà ngân sách > trim_budget_x_spend × chi TB 7 ngày → ngân sách mới =
    trim_to_x_spend × chi TB 7 ngày (cắt phần không tiêu, không đổi chi). Không cần → None."""
    b, s = _f(budget), _f(spend_avg7)
    if b is None or s is None or s <= 0 or int(days_since_step) < int(cfg["trim_after_days"]):
        return None
    if b > float(cfg["trim_budget_x_spend"]) * s + _TOL:
        return float(cfg["trim_to_x_spend"]) * s
    return None


def down_step(*, held: Held, cpi7: Optional[float], cpi7_lo80: Optional[float], cpi14: Optional[float],
              kpi: float, target: Optional[float], cfg: Mapping) -> Optional[float]:
    """Giảm đối xứng (§B.3.8, cfg = khối scale_v3_down). Chỉ khi camp đang hết ngân sách (A):
    CPI7_lo80 > KPI → strong_step_pct (−20%); CPI7 > cpi7_over_x_target × min(target, KPI) VÀ CPI14 >
    cpi14_over_x_kpi × KPI → step_pct (−10%); còn lại None. Trả phân số âm."""
    if not held.held:
        return None
    k = float(kpi)
    lo = _f(cpi7_lo80)
    if lo is not None and lo > k + _TOL:
        return float(cfg["strong_step_pct"]) / 100.0
    c7, c14 = _f(cpi7), _f(cpi14)
    if c7 is None or c14 is None:
        return None
    if c7 > float(cfg["cpi7_over_x_target"]) * threshold(k, target) + _TOL and \
            c14 > float(cfg["cpi14_over_x_kpi"]) * k + _TOL:
        return float(cfg["step_pct"]) / 100.0
    return None


def propose_step(*, held: Held, ladder: Optional[Ladder], verdict_last: Optional[str], cfg: Mapping,
                 cpi7_hi80: Optional[float] = None, kpi: Optional[float] = None,
                 saturated: bool = False) -> Optional[float]:
    """R4_SCALE_PROPOSE / bước đề xuất duyệt (§B.3.5): A mạnh, CPI7_hi80 ≤ propose_cpi7_hi80_max_x_kpi × KPI, và
    (thang đã chạm trần + được chấm KEEP) hoặc (đang ở điểm bão hoà — vượt chỉ qua duyệt). Trả propose_step_pct
    (phân số) hoặc None. Thiếu CPI7_hi80 / KPI → None."""
    hi, k = _f(cpi7_hi80), _f(kpi)
    if not (held.held and held.strong) or hi is None or k is None or k <= 0:
        return None
    if hi > float(cfg["propose_cpi7_hi80_max_x_kpi"]) * k + _TOL:
        return None
    at_cap = (ladder is not None and ladder.steps
              and ladder.top >= ladder.anchor * (1.0 + float(cfg["ladder_max_pct"]) / 100.0) * (1 - 1e-6))
    if (at_cap and verdict_last == "KEEP") or saturated:
        return float(cfg["propose_step_pct"]) / 100.0
    return None


# --------------------------------------------------------------------------------------------- phong bì
def overrun_tier(projected: Optional[float], plan: Optional[float], *,
                 tiers: Sequence[tuple[float, str]], beyond: str = "NONE") -> str:
    """Bậc theo dự phóng chi tháng ÷ kế hoạch: tiers = [(trần tỉ lệ, nhãn)] tăng dần, vd UAC
    [(min(1,k), "AUTO"), (1,2, "T2"), (1,3, "T3")]; vượt mọi bậc hoặc thiếu số → `beyond`."""
    p, pl = _f(projected), _f(plan)
    if p is None or pl is None or pl <= 0:
        return beyond
    r = p / pl
    for cap, label in sorted(tiers, key=lambda t: float(t[0])):
        if r <= float(cap) + 1e-9:
            return label
    return beyond


def cell_daily_ceiling(month_budget: float, days_in_month: int, x: float) -> float:
    """Trần Σ ngân sách ngày các camp ENABLED của ô = x × ngân sách tháng ô ÷ số ngày tháng. Hệ số `x` là hằng số
    của writer (lõi không giữ trần)."""
    return float(x) * float(month_budget) / int(days_in_month)


# --------------------------------------------------------------------------------------------- selftest
SELFTEST_CFG = {
    "hit_ratio": 0.95, "hit_days_min": 4, "hit_days_strong": 6, "min_data_days": 5, "hit_days_min_post_change": 3,
    "use_budget_constrained": True, "constrained_min_hit_days": 2, "u7_min": 0.90,
    "cpi7_lt_target": True, "cpi7_max_x_kpi": 1.00, "cpi14_max_x_kpi": 1.00,
    "strong_cpi7_hi80_max_x_kpi": 1.00, "strong_cpi14_max_x_kpi": 0.90,
    "step_pct": 10, "strong_step_pct": 20, "min_step_pct": 5, "quality_missing_max_step_pct": 10,
    "spacing_days_after_10": 3, "spacing_days_after_20": 7, "ladder_gap_days": 7,
    "ladder_max_pct": 30, "ladder_hold_days": 7, "eval_window_days": 14, "anchor_floor_days": 28,
    "min_spend_response": 0.30, "response_window_days": 3, "response_block_days": 14,
    "marginal_cpi_max_x_kpi": 1.00, "precedent_min_events": 3, "precedent_window_days": 365,
    "revert_rise_floor_pct": 5, "revert_rise_cap_pct": 15, "propose_step_pct": 30, "propose_cpi7_hi80_max_x_kpi": 0.90,
    "trim_after_days": 14, "trim_budget_x_spend": 1.5, "trim_to_x_spend": 1.25,
}   # bản chép §B.3.9 cho selftest — engine đọc từ config của mình
SELFTEST_DOWN = {"cpi7_over_x_target": 1.10, "cpi14_over_x_kpi": 1.00, "step_pct": -10, "strong_step_pct": -20}


def selftest() -> int:
    ok = bad = 0

    def chk(label: str, cond: Any, detail: Any = "") -> None:
        nonlocal ok, bad
        if cond:
            ok += 1
        else:
            bad += 1
            print(f"  FAIL {label}" + (f" — {detail}" if detail != "" else ""))

    cfg = dict(SELFTEST_CFG)
    D0 = date(2026, 11, 2)                      # thứ Hai
    KPI, TCPA, B = 1000.0, 900.0, 100_000.0

    def series(spends: Sequence[Optional[float]], budget: Any = B, end: date = D0 - timedelta(days=1)) -> list:
        n = len(spends)
        out = []
        for i, s in enumerate(spends):
            d = end - timedelta(days=n - 1 - i)
            b = budget[i] if isinstance(budget, (list, tuple)) else budget
            out.append(DayPoint(d, None if s is None else s * 1000.0, b, None))
        return out

    def held_of(pts: list, *, flag: bool = False, u7: Optional[float] = None) -> Held:
        return budget_held(pts, ratio=cfg["hit_ratio"], min_days=cfg["hit_days_min"],
                           strong_days=cfg["hit_days_strong"], min_data_days=cfg["min_data_days"],
                           min_days_post_change=cfg["hit_days_min_post_change"], constrained_flag=flag, u7=u7,
                           u7_min=cfg["u7_min"], constrained_min_hit_days=cfg["constrained_min_hit_days"])

    def history(n: int = 35, budget: float = B, end: date = D0 - timedelta(days=8)) -> list:
        return [DayPoint(end - timedelta(days=n - 1 - i), budget * 0.9, budget, None) for i in range(n)]

    def up(pts: list, *, cpi7: float, hi80: float, cpi14: float, quality: str, current: float = B,
           target: Optional[float] = TCPA, ladder: Optional[Ladder] = None, events: Sequence = (),
           now: date = D0, prev_verdict: Optional[str] = None, saturated: bool = False) -> tuple:
        """Ghép các hàm lõi như một engine sẽ ghép (selftest, không phải API)."""
        h = held_of(pts)
        if not h.held:
            return None, "NO_A", h.why
        good, why = cpi_gate(cpi7=cpi7, cpi14=cpi14, kpi=KPI, target=target, cfg=cfg)
        if not good:
            return None, "NO_B", why
        strong = strong_ok(held=h, cpi7_hi80=hi80, cpi14=cpi14, kpi=KPI, quality=quality, saturated=saturated,
                           prev_verdict=prev_verdict, cfg=cfg)
        step = choose_step(strong=strong, quality=quality, cfg=cfg)
        step = clamp_to_ladder(step, ladder, current, cfg)
        if step is not None and saturated:
            step = clamp_to_ceiling(step, current, current, cfg)
        if step is None:
            return None, "HOLD", ""
        new = current * (1 + step)
        tier = "AUTO"
        pg = precedent_gate(cpi7=cpi7, events=events, kpi=KPI, cfg=cfg, portfolio_x=1.61)
        if pg["block"]:
            tier = "T1"
        g = cum28_gate(cum28_x(new, pts, now=now), auto_x=1.5, approve_x=2.0)
        if g == "APPROVE":
            tier = "T1"
        elif g == "FORBIDDEN":
            return None, "FORBIDDEN", ""
        return round(new, 6), tier, pg

    hist = history()
    # ---- B1: chạm 7/7, CPI7 800, hi80 900, CPI14 850, XANH, chưa có thang → +20% AUTO
    b1 = hist + series([99, 98, 97, 99, 100, 96, 98])
    r = up(b1, cpi7=800, hi80=900, cpi14=850, quality="GREEN")
    chk("B1: +20% → 120.000 AUTO", r[0] == 120_000 and r[1] == "AUTO", r)
    # ---- B2: chạm 4/7, CPI7 880, CPI14 950, MẤT DỮ LIỆU → +10% AUTO
    b2 = hist + series([99, 80, 97, 70, 100, 60, 98])
    r = up(b2, cpi7=880, hi80=950, cpi14=950, quality="MISSING")
    chk("B2: +10% → 110.000 AUTO", r[0] == 110_000 and r[1] == "AUTO", r)
    # ---- B3: tCPA 1.050, CPI7 1.020 (< tCPA, > KPI) → không tăng
    r = up(b1, cpi7=1020, hi80=1100, cpi14=990, quality="GREEN", target=1050)
    chk("B3: CPI7 dưới tCPA nhưng trên KPI → không tăng", r[0] is None and r[1] == "NO_B", r)
    chk("threshold = min(target, KPI)", threshold(1000, 1050) == 1000 and threshold(1000, 900) == 900
        and threshold(1000, None) == 1000)
    # ---- B4: dự phóng 1,15 / 1,25 / 1,35 × kế hoạch → T2 / T3 / không đề xuất
    tiers = [(1.0, "AUTO"), (1.2, "T2"), (1.3, "T3")]
    chk("B4: dự phóng vượt kế hoạch → T2 / T3 / NONE",
        [overrun_tier(x * 3_000_000, 3_000_000, tiers=tiers) for x in (1.15, 1.25, 1.35, 0.95)]
        == ["T2", "T3", "NONE", "AUTO"])
    # ---- B5: ngày 0 +20% (100→120); ngày 7 bước +10% cắt còn 130; ngày 14 CPI7 1.080 > KPI → hoàn về 100
    steps5 = [(D0, B, 120_000.0)]
    pts5 = hist + series([99] * 7) + [DayPoint(D0 + timedelta(days=i), 119_000.0, 120_000.0, None) for i in range(7)]
    lad = current_ladder(steps5, pts5, now=D0 + timedelta(days=7), gap_days=cfg["ladder_gap_days"],
                         ladder_max_pct=cfg["ladder_max_pct"])
    s7 = clamp_to_ladder(0.10, lad, 120_000.0, cfg)
    chk("B5 ngày 7: bước +10% cắt còn 130.000 (thang +30% so mốc 100.000)",
        lad is not None and lad.anchor == B and s7 is not None and abs(120_000 * (1 + s7) - 130_000) < 1e-6,
        (lad, s7))
    steps5b = steps5 + [(D0 + timedelta(days=7), 120_000.0, 130_000.0)]
    pts5b = pts5 + [DayPoint(D0 + timedelta(days=7 + i), 129_000.0, 130_000.0, None) for i in range(7)]
    lad14 = current_ladder(steps5b, pts5b, now=D0 + timedelta(days=14), gap_days=7, ladder_max_pct=30)
    v = ladder_verdict(lad14, now=D0 + timedelta(days=14), cpi7_after=1080, cpi14_pre=850, cpi14_after=1000,
                       delta_spend=0.25, kpi=KPI, response3=0.9, mcpi_lo80=None, mcpi_usable=False, cfg=cfg)
    chk("B5 ngày 14: CPI7 1.080 > KPI → REVERT_FULL về mốc 100.000",
        lad14 is not None and lad14.state == "HOLD" and v.kind == "REVERT_FULL" and lad14.anchor == B, (lad14, v))
    sat = lad14.anchor
    r = up(hist + series([99] * 7, budget=sat, end=D0 + timedelta(days=14)), cpi7=800, hi80=850, cpi14=850,
           quality="GREEN", current=sat, now=D0 + timedelta(days=15), saturated=True)
    chk("B5 ngày 15: điểm bão hoà 100.000 → không AUTO vượt mốc", r[0] is None and r[1] == "HOLD", r)
    hs = held_of(series([99] * 7, budget=sat, end=D0 + timedelta(days=14)))
    chk("B5 ngày 15: chỉ R4_SCALE_PROPOSE (+30%) khi bão hoà",
        propose_step(held=hs, ladder=None, verdict_last=None, cfg=cfg, cpi7_hi80=850, kpi=KPI, saturated=True)
        == 0.30)
    # ---- B6: sau +10% (100→110) chi TB 3 ngày 98 → 100 nghìn → phản ứng 0,20 → STOPPED; 14 ngày không tăng
    resp = spend_response(98_000, 100_000, B, 110_000)
    lad6 = current_ladder([(D0, B, 110_000.0)], hist, now=D0 + timedelta(days=3), gap_days=7)
    v6 = ladder_verdict(lad6, now=D0 + timedelta(days=3), cpi7_after=None, cpi14_pre=None, cpi14_after=None,
                        delta_spend=None, kpi=KPI, response3=resp, mcpi_lo80=None, mcpi_usable=False, cfg=cfg)
    chk("B6: phản ứng 0,20 → STOP (không hoàn)", abs(resp - 0.20) < 1e-9 and v6.kind == "STOP", (resp, v6))
    chk("B6: 14 ngày không tăng nữa (chặn theo phản ứng), ngày 15 hết chặn",
        response_block([(D0, resp)], now=D0 + timedelta(days=14), cfg=cfg)
        and not response_block([(D0, resp)], now=D0 + timedelta(days=15), cfg=cfg)
        and not response_block([(D0, 0.5)], now=D0 + timedelta(days=3), cfg=cfg))
    # ---- B7: thang chạm +30%, giữ 7 ngày, KEEP; chạm 7/7; hi80 850 → R4_SCALE_PROPOSE +30% (T1)
    lad7 = current_ladder([(D0 - timedelta(days=14), B, 120_000.0), (D0 - timedelta(days=7), 120_000.0, 130_000.0)],
                          hist, now=D0, gap_days=7, ladder_max_pct=30)
    h7 = held_of(series([129, 128, 130, 127, 129, 130, 128], budget=130_000.0))
    chk("B7: R4_SCALE_PROPOSE +30% khi thang chạm trần + KEEP + A mạnh + hi80 ≤ 0,9 KPI",
        lad7 is not None and lad7.state == "HOLD" and propose_step(held=h7, ladder=lad7, verdict_last="KEEP", cfg=cfg,
                                                                   cpi7_hi80=850, kpi=KPI) == 0.30, (lad7, h7))
    chk("B7: hi80 950 > 0,9 KPI hoặc chưa KEEP → không đề xuất",
        propose_step(held=h7, ladder=lad7, verdict_last="KEEP", cfg=cfg, cpi7_hi80=950, kpi=KPI) is None
        and propose_step(held=h7, ladder=lad7, verdict_last=None, cfg=cfg, cpi7_hi80=850, kpi=KPI) is None
        and propose_step(held=h7, ladder=lad7, verdict_last="KEEP", cfg=cfg) is None)
    # ---- B8: chạm 5/7; CPI7 1.150 > 990; CPI14 1.050 → −10% AUTO; biến thể lo80 1.020 → −20%
    h8 = held_of(series([99, 98, 50, 99, 97, 60, 99]))
    chk("B8: −10%", down_step(held=h8, cpi7=1150, cpi7_lo80=980, cpi14=1050, kpi=KPI, target=TCPA, cfg=SELFTEST_DOWN)
        == -0.10, h8)
    chk("B8 biến thể: lo80 1.020 > KPI → −20%",
        down_step(held=h8, cpi7=1150, cpi7_lo80=1020, cpi14=1050, kpi=KPI, target=TCPA, cfg=SELFTEST_DOWN) == -0.20)
    chk("B8: CPI7 1.150 nhưng CPI14 ≤ KPI → không giảm",
        down_step(held=h8, cpi7=1150, cpi7_lo80=980, cpi14=990, kpi=KPI, target=TCPA, cfg=SELFTEST_DOWN) is None)
    # ---- B9: chi 60% ngân sách; CPI7 1.300 → không giảm ngân sách (đòn bẩy là tCPA)
    h9 = held_of(series([60] * 7))
    chk("B9: không hết ngân sách → không cắt ngân sách",
        not h9.held and down_step(held=h9, cpi7=1300, cpi7_lo80=1200, cpi14=1300, kpi=KPI, target=TCPA,
                                  cfg=SELFTEST_DOWN) is None)
    # ---- B10: chỉ 3 ngày có dữ liệu, cả 3 chạm → không tăng
    b10 = series([None, None, 99, None, 98, 99, None])
    h10 = held_of(b10)
    chk("B10: 3 ngày có dữ liệu → không đạt A (ngày thiếu không vào mẫu số)", not h10.held and h10.days == 3, h10)
    chk("hit_days bỏ ngày thiếu dữ liệu", hit_days(b10, ratio=0.95) == (3, 3))
    # ---- B11: như B1 nhưng thứ Sáu → lõi vẫn ra đề xuất (khung giờ G19 là guard engine)
    r = up(b1, cpi7=800, hi80=900, cpi14=850, quality="GREEN", now=D0 + timedelta(days=4))
    chk("B11: thứ Sáu — lõi không phụ thuộc thứ trong tuần (+20% vẫn được đề xuất, G19 ở engine)",
        r[0] == 120_000 and (D0 + timedelta(days=4)).weekday() == 4, r)
    # ---- B12: 4 lần người tăng, tỉ số [4,2; 1,7; 4,2; 2,2] → M = 3,2; 800 × 3,2 = 2.560 > KPI → T1
    ev = [(1000, 4200), (1000, 1700), (1000, 4200), (1000, 2200)]
    r = up(b1, cpi7=800, hi80=900, cpi14=850, quality="GREEN", events=ev)
    chk("B12: cổng tiền lệ → +20% thành T1, in CPI biên dự kiến 2.560",
        r[0] == 120_000 and r[1] == "T1" and abs(r[2]["m_camp"] - 3.2) < 1e-9
        and abs(r[2]["expected_mcpi"] - 2560) < 1e-6, r)
    r = up(b1, cpi7=800, hi80=900, cpi14=850, quality="GREEN", events=ev[:2])
    chk("B12 biến thể 2 lần đo: không áp cổng, AUTO, in ước theo hệ số danh mục 1,61 = 1.288",
        r[1] == "AUTO" and r[2]["m_camp"] is None and abs(r[2]["portfolio_mcpi"] - 1288) < 1e-6, r)
    chk("precedent_ratio: < 3 lần → None; trung vị", precedent_ratio(ev[:2], min_events=3) is None
        and precedent_ratio(ev, min_events=3) == 3.2 and precedent_ratio([(0, 1), (1, None)] + ev[:2], min_events=3)
        is None)
    # ---- B13: ngày 0 +10% (100 → 110); ngày 1–3 chi [109, 101, 108] (chạm 1/3); 4 ngày trước đều chạm 100
    b13 = series([99, 98, 99, 104, 109, 101, 108], budget=[B, B, B, 110_000.0, 110_000.0, 110_000.0, 110_000.0],
                  end=D0 + timedelta(days=3))
    h13 = held_of(hist + b13)
    # SPEC ghi "chạm 1/3"; với hit_ratio 0,95 × 110 = 104,5 thì [109, 101, 108] chạm 2/3 — kết luận không đổi (cần
    # 3/3), và U7 96% không cứu được vì chỉ 3 ngày dữ liệu (< min_data_days)
    chk("B13: chỉ đếm 3 ngày sau lần đổi, chưa đủ 3/3 → không đạt A",
        not h13.held and h13.days == 3 and h13.hits < 3 and h13.since == D0, h13)
    b13b = series([99, 98, 99, 104, 109, 108, 108], budget=[B, B, B, 110_000.0, 110_000.0, 110_000.0, 110_000.0],
                  end=D0 + timedelta(days=3))
    chk("B13: 3/3 ngày sau lần đổi chạm → đạt A, không 'mạnh'",
        held_of(hist + b13b).held and not held_of(hist + b13b).strong)
    chk("last_budget_change = ngày đầu của mức mới", last_budget_change(hist + b13) == D0)
    # ---- B14: thang 100 → 130 xong ngày 0 (KEEP); ngày 10 đủ A + B → mốc = thấp nhất 28 ngày = 100 → không AUTO
    st14 = [(D0 - timedelta(days=7), B, 120_000.0), (D0, 120_000.0, 130_000.0)]
    pts14 = hist + series([99] * 7) + [DayPoint(D0 + timedelta(days=i), 129_000.0, 130_000.0, None)
                                       for i in range(10)]
    lad14b = current_ladder(st14, pts14, now=D0 + timedelta(days=10), gap_days=7, ladder_max_pct=30)
    r = up(pts14, cpi7=800, hi80=850, cpi14=850, quality="GREEN", current=130_000.0, ladder=lad14b,
           now=D0 + timedelta(days=10), prev_verdict="KEEP")
    chk("B14: nghỉ quá gap không mở thang mới trên mốc 100.000 → không AUTO",
        lad14b is not None and lad14b.closed and lad14b.next_anchor == B and r[0] is None and r[1] == "HOLD",
        (lad14b, r))
    h14 = held_of(pts14)
    chk("B14: chỉ R4_SCALE_PROPOSE (T1) khi đủ điều kiện",
        propose_step(held=h14, ladder=replace(lad14b, state="KEPT"), verdict_last="KEEP", cfg=cfg, cpi7_hi80=850,
                     kpi=KPI) == 0.30)
    # ---- B15: thang +30%, chi 100 → 112 (Δs 0,12), CPI14 777 → 825 (+6,2%) → r_max 2,4% → kẹp 5% → hoàn
    rm = r_max(0.12, 777, 1000)
    chk("B15: r_max = 1,12/(1+0,12×0,777) − 1 ≈ 2,4%", abs(rm - (1.12 / (1 + 0.12 * 0.777) - 1)) < 1e-12
        and 0.0244 < rm < 0.0246, rm)
    lad15 = current_ladder([(D0 - timedelta(days=14), B, 120_000.0), (D0 - timedelta(days=7), 120_000.0, 130_000.0)],
                           hist, now=D0, gap_days=7, ladder_max_pct=30)
    v15 = ladder_verdict(lad15, now=D0, cpi7_after=840, cpi14_pre=777, cpi14_after=825, delta_spend=0.12, kpi=KPI,
                         response3=0.6, mcpi_lo80=None, mcpi_usable=False, cfg=cfg)
    chk("B15: +6,2% > ngưỡng kẹp 5% → REVERT_FULL", v15.kind == "REVERT_FULL"
        and abs(v15.numbers["threshold"] - 0.05) < 1e-12, v15)
    v15k = ladder_verdict(lad15, now=D0, cpi7_after=790, cpi14_pre=777, cpi14_after=800, delta_spend=0.12, kpi=KPI,
                          response3=0.6, mcpi_lo80=None, mcpi_usable=False, cfg=cfg)
    chk("ladder_verdict KEEP khi CPI14 tăng ≤ ngưỡng", v15k.kind == "KEEP", v15k)
    v15c = ladder_verdict(lad15, now=D0, cpi7_after=800, cpi14_pre=500, cpi14_after=590, delta_spend=0.5, kpi=KPI,
                          response3=0.6, mcpi_lo80=None, mcpi_usable=False, cfg=cfg)
    chk("ladder_verdict kẹp trần 15% (r_max lớn) → +18% vẫn hoàn",
        v15c.kind == "REVERT_FULL" and abs(v15c.numbers["threshold"] - 0.15) < 1e-12, v15c)
    chk("ladder_verdict REVERT_HALF khi mCPI đo được lo80 > 1,0 KPI; FULL khi > 1,2 KPI (kể cả chưa đo được)",
        ladder_verdict(lad15, now=D0 - timedelta(days=5), cpi7_after=None, cpi14_pre=None, cpi14_after=None,
                       delta_spend=None, kpi=KPI, response3=None, mcpi_lo80=1100, mcpi_usable=True, cfg=cfg).kind
        == "REVERT_HALF"
        and ladder_verdict(lad15, now=D0 - timedelta(days=5), cpi7_after=None, cpi14_pre=None, cpi14_after=None,
                           delta_spend=None, kpi=KPI, response3=None, mcpi_lo80=1300, mcpi_usable=False,
                           cfg=cfg).kind == "REVERT_FULL"
        and ladder_verdict(lad15, now=D0 - timedelta(days=5), cpi7_after=None, cpi14_pre=None, cpi14_after=None,
                           delta_spend=None, kpi=KPI, response3=None, mcpi_lo80=1100, mcpi_usable=False,
                           cfg=cfg).kind == "NONE")
    # ---- BUD-2: thang 100 → 120 → 130, bước cuối không tiêu (phản ứng 0,10) nhưng CPI biên xấu → vẫn HOÀN (vế hoàn xét
    # trước STOP); cùng số mà không vế hoàn nào vượt → STOP
    lad_s = current_ladder([(D0 - timedelta(days=10), B, 120_000.0), (D0 - timedelta(days=3), 120_000.0, 130_000.0)],
                           hist, now=D0, gap_days=7, ladder_max_pct=30)
    vs = ladder_verdict(lad_s, now=D0, cpi7_after=1300, cpi14_pre=800, cpi14_after=1150, delta_spend=0.19, kpi=KPI,
                        response3=0.10, mcpi_lo80=1500, mcpi_usable=True, cfg=cfg)
    vs7 = ladder_verdict(lad_s, now=D0 + timedelta(days=4), cpi7_after=1300, cpi14_pre=800, cpi14_after=1150,
                         delta_spend=0.19, kpi=KPI, response3=0.10, mcpi_lo80=None, mcpi_usable=False, cfg=cfg)
    vs_ok = ladder_verdict(lad_s, now=D0, cpi7_after=900, cpi14_pre=800, cpi14_after=810, delta_spend=0.19, kpi=KPI,
                           response3=0.10, mcpi_lo80=None, mcpi_usable=False, cfg=cfg)
    chk("BUD-2: phản ứng 0,10 + mCPI lo80 1.500 > 1,2 × KPI → REVERT_FULL (không STOP); ngày +7 từ bước cuối: CPI7 "
        "1.300 > KPI → REVERT_FULL; không vế hoàn nào → STOP",
        vs.kind == "REVERT_FULL" and vs7.kind == "REVERT_FULL" and vs_ok.kind == "STOP", (vs, vs7, vs_ok))
    # ---- BUD-3: +10% ngày 0, +10% ngày 4, cắt 130 ngày 8; ngày 14 (bước cuối mới 6 ngày): CPI14 +3,8% → chưa KEEP;
    # ngày 15: CPI7 1.200 > KPI → REVERT_FULL; CPI7 tốt thì ngày 15 mới KEEP
    lad_k = current_ladder([(D0 - timedelta(days=14), B, 110_000.0), (D0 - timedelta(days=10), 110_000.0, 121_000.0),
                            (D0 - timedelta(days=6), 121_000.0, 130_000.0)], hist, now=D0, gap_days=7,
                           ladder_max_pct=30)
    kw = dict(cpi14_pre=800, cpi14_after=830, delta_spend=0.2, kpi=KPI, response3=0.9, mcpi_lo80=None,
              mcpi_usable=False, cfg=cfg)
    vk14 = ladder_verdict(lad_k, now=D0, cpi7_after=1200, **kw)
    vk15 = ladder_verdict(lad_k, now=D0 + timedelta(days=1), cpi7_after=1200, **kw)
    vk15g = ladder_verdict(lad_k, now=D0 + timedelta(days=1), cpi7_after=900, **kw)
    chk("BUD-3: KEEP chỉ sau khi bước cuối giữ đủ 7 ngày (ngày 14 → NONE; ngày 15 CPI7 > KPI → REVERT_FULL, CPI7 tốt → "
        "KEEP)", vk14.kind == "NONE" and vk15.kind == "REVERT_FULL" and vk15g.kind == "KEEP", (vk14, vk15, vk15g))
    chk("ladder_verdict: thiếu số lúc chấm → NONE (không KEEP); thang đã KEPT → NONE",
        ladder_verdict(lad15, now=D0, cpi7_after=None, cpi14_pre=None, cpi14_after=825, delta_spend=0.12, kpi=KPI,
                       response3=None, mcpi_lo80=None, mcpi_usable=False, cfg=cfg).kind == "NONE"
        and ladder_verdict(replace(lad15, state="KEPT"), now=D0, cpi7_after=2000, cpi14_pre=777, cpi14_after=900,
                           delta_spend=0.1, kpi=KPI, response3=None, mcpi_lo80=None, mcpi_usable=False,
                           cfg=cfg).kind == "NONE")
    # ---- B16: như B1, ngân sách thấp nhất 28 ngày 70.000 (người tăng 70 → 100 ngày −20) → × 1,71 > 1,5 → T1
    b16 = [DayPoint(D0 - timedelta(days=28 - i), (63_000.0 if i < 8 else 90_000.0), (70_000.0 if i < 8 else B), None)
           for i in range(21)] + series([99, 98, 97, 99, 100, 96, 98])
    r = up(b16, cpi7=800, hi80=900, cpi14=850, quality="GREEN")
    x16 = cum28_x(120_000.0, b16, now=D0)
    chk("B16: 120.000 ÷ 70.000 = × 1,71 > 1,5 → T1", r[0] == 120_000 and r[1] == "T1" and abs(x16 - 120 / 70) < 1e-9,
        (r, x16))
    chk("floor28 = 70.000; ngoài 28 ngày không tính",
        floor28(b16, now=D0) == 70_000.0 and floor28(b16, now=D0 + timedelta(days=7)) == B)
    # ---- B17: bật camp máy tạo 300.000; Σ ENABLED 120.000; ô 3.000.000 / 30 ngày → 420.000 > 150.000
    ce = cell_daily_ceiling(3_000_000, 30, 1.5)
    chk("B17: Σ sau lệnh 420.000 > trần ô 1,5 × 100.000 → writer CELL_CEILING", ce == 150_000.0 and 420_000 > ce)
    # ---- ASA-7: thấp nhất 28 ngày = 0,6 × hiện tại, bước +10% → × 1,83 → duyệt; × 2,0 trở lên → CẤM
    pts_a7 = [DayPoint(D0 - timedelta(days=20), 0.6 * B, 0.6 * B, None)] + series([99] * 7)
    xa7 = cum28_x(B * 1.1, pts_a7, now=D0)
    chk("ASA-7: × 1,83 → APPROVE (LEADER)", abs(xa7 - 1.1 / 0.6) < 1e-9
        and cum28_gate(xa7, auto_x=1.5, approve_x=2.0) == "APPROVE", xa7)
    chk("ASA-7: × 2,1 → FORBIDDEN; ≤ 1,5 → AUTO; không tính được → FORBIDDEN",
        cum28_gate(2.1, auto_x=1.5, approve_x=2.0) == "FORBIDDEN" and cum28_gate(1.2, auto_x=1.5, approve_x=2.0)
        == "AUTO" and cum28_gate(None, auto_x=1.5, approve_x=2.0) == "FORBIDDEN")
    # ---- lẻ theo G.1
    chk("clamp_to_ladder: 132 → 130; còn < 5% → None; không thang → giữ bước",
        abs(120_000 * (1 + clamp_to_ladder(0.10, lad, 120_000.0, cfg)) - 130_000) < 1e-6
        and clamp_to_ladder(0.10, lad, 126_000.0, cfg) is None and clamp_to_ladder(0.2, None, B, cfg) == 0.2)
    chk("spacing: +10% cách 3 ngày; +20% cách 7 ngày",
        spacing_ok((D0, 0.10), now=D0 + timedelta(days=3), cfg=cfg)
        and not spacing_ok((D0, 0.10), now=D0 + timedelta(days=2), cfg=cfg)
        and not spacing_ok((D0, 0.20), now=D0 + timedelta(days=6), cfg=cfg)
        and spacing_ok((D0, 0.20), now=D0 + timedelta(days=7), cfg=cfg) and spacing_ok(None, now=D0, cfg=cfg))
    chk("choose_step: AMBER/RED → None; MISSING bị siết về 0 → None",
        choose_step(strong=True, quality="AMBER", cfg=cfg) is None and choose_step(strong=False, quality="RED",
                                                                                   cfg=cfg) is None
        and choose_step(strong=True, quality="MISSING", cfg={**cfg, "quality_missing_max_step_pct": 0}) is None
        and choose_step(strong=True, quality="MISSING", cfg=cfg) == 0.10)
    chk("current_ladder: không bước bot trong 28 ngày → None; bước giảm về mốc → REVERTED",
        current_ladder([(D0 - timedelta(days=40), B, 120_000.0)], hist, now=D0, gap_days=7) is None
        and current_ladder([(D0 - timedelta(days=10), B, 120_000.0), (D0 - timedelta(days=3), 120_000.0, B)], hist,
                           now=D0, gap_days=7).state == "REVERTED")
    chk("implied_mcpi: Δchi ÷ Δinstall; Δinstall ≤ 0 → None",
        implied_mcpi(1_400_000, 1000, 1_568_000, 1080) == 2100.0 and implied_mcpi(1, 10, 2, 10) is None)
    chk("spend_response: mẫu số ≤ 0 → None", spend_response(1, 2, 100, 100) is None)
    chk("trim_target: sau 14 ngày ngân sách 160 > 1,5 × 100 → 125",
        trim_target(160.0, 100.0, days_since_step=14, cfg=cfg) == 125.0
        and trim_target(160.0, 100.0, days_since_step=13, cfg=cfg) is None
        and trim_target(140.0, 100.0, days_since_step=20, cfg=cfg) is None)
    chk("U7 nhánh: chạm 3/7 nhưng tiêu ≥ 90% → đạt A",
        held_of(series([94, 94, 94, 90, 92, 91, 93])).held)
    chk("BUDGET_CONSTRAINED + chạm 2 ngày → đạt A; không cờ → không",
        held_of(series([99, 98, 80, 70, 60, 50, 40]), flag=True).held
        and not held_of(series([99, 98, 80, 70, 60, 50, 40])).held)
    try:
        choose_step(strong=True, quality="GREEN", cfg={})
        chk("thiếu khoá cfg → KeyError (không lùi về mặc định)", False)
    except KeyError:
        chk("thiếu khoá cfg → KeyError (không lùi về mặc định)", True)
    print(f"budget_ladder selftest: {ok}/{ok + bad} ĐẠT" if not bad else f"budget_ladder selftest: {ok}/{ok + bad} — ĐỎ")
    return 0 if not bad else 1


def main(argv: Optional[list[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--selftest"]:
        return selftest()
    print("dùng: python scripts/autopilot_core/budget_ladder.py --selftest  (module hàm thuần, engine nạp trực tiếp)")
    return 2


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    sys.exit(main())
