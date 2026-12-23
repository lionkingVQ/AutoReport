"""watch — phán quyết sau thay đổi (GIỮ / BIÊN / HOÀN, kiểu XANH/VÀNG/ĐỎ của asa_bid_watch.py), tự hoàn,
nhịp chi, vòng học ngắn. Chủ: approvals-exec.

Hợp đồng: contract.md §4.13. Thuần trên dữ liệu đã nạp (facts/metrics/quality/ledger); đầu ra là WatchResult +
Proposal hoàn (rule WATCH_ROLLBACK / WATCH_HALF_ROLLBACK / R2_QUALITY_* / PACING_CUT, parent_id = action gốc) —
đề xuất hoàn lại đi qua classify + guards như mọi đề xuất (hoàn LÀM TĂNG CHI phân lớp như lệnh tăng).

Phán quyết (plan §3.4 R6 + §8 "Tự hoàn"; ngưỡng ở policy `pressure.verdict.*` và `watch.*`):
- ép tCPA: ε = Δinstall% (đã trừ đối chứng organic cùng thị trường + xu hướng trước của camp) ÷ |ΔtCPA%|;
  GIỮ ε ≤ 2 và chất lượng ổn · BIÊN 2 < ε ≤ 3,5 (sàn nhớ 28 ngày) · HOÀN ε > 3,5 / nhịp < 1 / CPR3 xấu > 10% / ĐỎ;
  không có chuỗi organic phủ đủ hai cửa sổ → NO_CONTROL (không phán, không mở AUTO);
- tăng ngân sách (và tăng tCPA): ở +3 ngày chỉ chờ; từ +7 ngày mCPI_lo80 > 1,2 × KPI → hoàn hết, 1,0–1,2 → hoàn nửa;
- ĐỎ trong 7 ngày sau một lần tăng/ép của bot → hoàn.

Ngân sách v3 (SPEC v3 §B.3.7, LuongTD 11/11/2026; hàm thuần autopilot_core.budget_ladder): bước TĂNG của luật thang
(R4_SCALE_BUDGET / R4_SCALE_BEYOND / R4_SCALE_PROPOSE) được chấm theo CẢ THANG, trên bước cuối của thang:
- +response_window_days (3) sau bước cuối: chi ăn < min_spend_response (30%) phần ngân sách thêm → DỪNG thang (BIÊN,
  không hoàn); sau trim_after_days (14) mà ngân sách > 1,5 × chi TB 7 ngày → R5_BUDGET_TRIM về 1,25 × chi (AUTO);
- +ladder_hold_days (7) sau bước cuối: CPI7 > KPI → hoàn CẢ thang (WATCH_ROLLBACK) về ngân sách trước bước đầu;
- mCPI đo được (từ +7): lo80 > 1,2 × KPI → hoàn hết, > 1,0 × KPI (|z| ≥ 2) → hoàn nửa thang;
- eval_window_days (14) sau bước đầu, cửa sổ 14v14: CPI14 sau ÷ trước − 1 > clamp(r_max(Δs thực, CPI14 trước,
  marginal_cpi_max_x_kpi × KPI), 5%, 15%) → hoàn cả thang, ngược lại GIỮ. Hoàn ghi điểm bão hoà (saturation_until,
  28 ngày; policy đọc mốc = giá trị sau lần hoàn). Phán quyết ghi ở WATCH_RESULT detail.numbers.ladder (policy đọc).
Phép hoàn thang KHÔNG dùng `scale.saturation_cpi_rise_pct` (giữ cho bước tăng ngân sách ngoài thang).

Chất lượng kéo theo TUẦN (LuongTD chốt 07/11/2026): verdict mang tuần cohort T2–CN (`week`) và áp cho mọi ngày tới khi
tuần sau được kéo. "ĐỎ trong N ngày sau thay đổi" vì thế so TUẦN COHORT với ngày thay đổi, không so ngày chạy: verdict
chỉ quy cho thay đổi d0 khi tuần cohort giao [d0, d0 + N − 1] (tuần trước thay đổi không đổ lỗi được cho nó; tuần
công bố muộn ~4 ngày vẫn bắt được thay đổi đầu tuần). Verdict không có `week` → luật cũ theo ngày chạy.
"""
from __future__ import annotations

import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import budget_ladder as BL  # noqa: E402 — lõi ngân sách v3 dùng chung (không import engine)
from uac_autopilot import stats as S  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

PRESSURE_RULES = frozenset({T.RuleId.R6_PRESSURE, T.RuleId.R6_PULL_TO_CAP, T.RuleId.R6_SLACK})
# Thang ngân sách v3 (§B.3.6–B.3.7): bước tăng của các luật này được chấm theo cả thang (bước cuối mang phán quyết)
LADDER_RULES = frozenset({T.RuleId.R4_SCALE_BUDGET, T.RuleId.R4_SCALE_BEYOND, T.RuleId.R4_SCALE_PROPOSE})
LADDER_FINAL = frozenset({"KEEP", "REVERT_FULL", "REVERT_HALF"})
PRE_DAYS = 14
TREND_DAYS = 28
MIN_POST_DAYS = 7
MIN_BUDGET_POST_DAYS = 5
CONTROL_MIN_COVERAGE = 0.8
TREND_CLAMP = 0.5
_FAILED_CHILD = frozenset({T.ActionState.FAILED, T.ActionState.ABORTED, T.ActionState.REJECTED,
                           T.ActionState.VETOED, T.ActionState.EXPIRED, T.ActionState.STALE,
                           T.ActionState.SUPERSEDED, T.ActionState.BLOCKED, T.ActionState.REFUSED})


# ----------------------------------------------------------------------------- tiện ích
def _p(policy: Optional[T.PolicyBundle], dotted: str, default: Any) -> Any:
    v = policy.get(dotted, None) if policy is not None else None
    return default if v is None else v


def _exec_date(a: T.Action) -> Optional[date]:
    if not a.executed_at:
        return None
    try:
        d = datetime.fromisoformat(str(a.executed_at).replace("Z", "+00:00"))
    except ValueError:
        return None
    return (d if d.tzinfo else d.replace(tzinfo=timezone.utc)).date()


def _is_pressure(p: T.Proposal) -> bool:
    return p.rule_id in PRESSURE_RULES or (p.field is T.Field.TARGET_CPA and p.direction is T.Direction.DOWN
                                           and p.rule_id not in T.ROLLBACK_RULES)


def _quality(quality: Mapping[str, T.QualityVerdict], p: T.Proposal) -> Optional[T.QualityVerdict]:
    q = quality.get(str(p.campaign_id)) if quality else None
    if q is None and quality and p.cell:
        q = quality.get(f"cell:{p.cell}")
    return q


_APP_CAUSES = (T.QualityCause.APP_OR_SEASON, T.QualityCause.APP_RELEASE)


def _traffic_red(q: Optional[T.QualityVerdict]) -> bool:
    """ĐỎ quy cho traffic (không phải app/mùa vụ) — chỉ loại này mới hoàn lệnh của bot (plan §4: ĐỎ app/mùa chỉ
    cấm tăng)."""
    return q is not None and q.state is T.QualityState.RED and q.cause not in _APP_CAUSES


def _verdict_week(q: Optional[T.QualityVerdict]) -> Optional[date]:
    try:
        return date.fromisoformat(str(q.week)) if q is not None and q.week else None
    except ValueError:
        return None


def _staleness(policy: Optional[T.PolicyBundle]) -> int:
    return int(_p(policy, "quality.week_staleness_days", T.QUALITY_WEEK_STALENESS_DEFAULT))


def _covers(q: Optional[T.QualityVerdict], d0: date, days: int, as_of: date,
            staleness_days: int = T.QUALITY_WEEK_STALENESS_DEFAULT) -> bool:
    """Verdict "chấm" thay đổi ngày d0 khi (a) tuần cohort của verdict giao [d0, d0 + days − 1], hoặc (b) verdict đó
    còn ĐANG CHỜ lúc d0 (tuần đã xong trước d0 nhưng chưa tới hạn bắt buộc — types.quality_week_pending_at): nhịp tuần
    nên lần tăng T2–T5 (kể cả sáng thứ Năm, trước lượt QUALITY) làm mà chưa thấy tuần vừa xong — tuần đó ĐỎ thì lần
    tăng phải chịu. Không có tuần → luật cũ (0 ≤ as_of − d0 ≤ days)."""
    wk = _verdict_week(q)
    if wk is None:
        return 0 <= (as_of - d0).days <= days
    overlap = d0 <= wk + timedelta(days=6) and d0 + timedelta(days=max(1, int(days)) - 1) >= wk
    return overlap or T.quality_week_pending_at(wk, d0, staleness_days)


def _after_change(q: Optional[T.QualityVerdict], d0: date) -> bool:
    """Tuần cohort của verdict có ngày cohort từ d0 trở đi (verdict tuần trước thay đổi không chấm thay đổi đó)."""
    wk = _verdict_week(q)
    return wk is None or wk + timedelta(days=6) >= d0


def _cpr3_or_junk(q: T.QualityVerdict, policy: Optional[T.PolicyBundle]) -> bool:
    """CPR3 xấu hơn nền quá pressure.verdict.cpr3_worse_max, hoặc cờ rác D10 (onboarding sập)."""
    met = q.metrics or {}
    if (met.get("onboarding") or {}).get("d10"):
        return True
    c = met.get("cpr3") or {}
    if str(c.get("state", "")).upper() in ("AMBER", "RED"):
        return True
    try:
        rel = float(c.get("rel")) if c.get("rel") is not None else None
    except (TypeError, ValueError):
        rel = None
    return rel is not None and rel > float(_p(policy, "pressure.verdict.cpr3_worse_max", 0.10))


def _aux_only(q: Optional[T.QualityVerdict]) -> bool:
    """VÀNG chỉ do chỉ số phụ (quality đánh cờ) — chỉ cấm tăng, không tự hành động."""
    return q is not None and bool(((q.metrics or {}).get("flags") or {}).get("aux_only"))


def _days(bundle: T.FactsBundle, cid: str) -> dict[date, T.CampaignDay]:
    return {d.date: d for d in bundle.days if str(d.campaign_id) == str(cid) and d.settled}


def _inst(d: T.CampaignDay) -> float:
    return float(d.installs if d.install_share is not None or d.installs else d.conversions)


def _window(days: Mapping[date, T.CampaignDay], start: date, end: date) -> tuple[int, float, float]:
    """(số ngày đã chín có dữ liệu, chi, install) trong [start, end]."""
    n, cost, inst = 0, 0.0, 0.0
    d = start
    while d <= end:
        x = days.get(d)
        if x is not None:
            n += 1
            cost += float(x.cost or 0.0)
            inst += _inst(x)
        d += timedelta(days=1)
    return n, cost, inst


def _series_window(series: Optional[Mapping[date, float]], start: date, end: date) -> tuple[int, float]:
    if not series:
        return 0, 0.0
    n, tot = 0, 0.0
    d = start
    while d <= end:
        if d in series and series[d] is not None:
            n += 1
            tot += float(series[d])
        d += timedelta(days=1)
    return n, tot


def _control_change(series: Optional[Mapping[date, float]], pre: tuple[date, date], post: tuple[date, date]
                    ) -> Optional[float]:
    """Δ% của đối chứng organic giữa hai cửa sổ (theo ngày); None nếu thiếu phủ."""
    n0, t0 = _series_window(series, *pre)
    n1, t1 = _series_window(series, *post)
    need0 = ((pre[1] - pre[0]).days + 1) * CONTROL_MIN_COVERAGE
    need1 = ((post[1] - post[0]).days + 1) * CONTROL_MIN_COVERAGE
    if n0 < need0 or n1 < need1 or t0 <= 0:
        return None
    return (t1 / n1) / (t0 / n0) - 1.0


def _pre_trend(days: Mapping[date, T.CampaignDay], d0: date, post_mid: date) -> float:
    """Xu hướng trước của chính camp (hồi quy tuyến tính install/ngày, TREND_DAYS ngày trước d0), quy ra Δ% tại
    giữa cửa sổ sau so với giữa cửa sổ trước. Thiếu điểm → 0."""
    pts = [((d - d0).days, _inst(x)) for d, x in days.items() if d0 - timedelta(days=TREND_DAYS) <= d < d0]
    if len(pts) < PRE_DAYS:
        return 0.0
    n = len(pts)
    mx = sum(p[0] for p in pts) / n
    my = sum(p[1] for p in pts) / n
    sxx = sum((p[0] - mx) ** 2 for p in pts)
    if sxx <= 0 or my <= 0:
        return 0.0
    slope = sum((p[0] - mx) * (p[1] - my) for p in pts) / sxx
    pre_mid = -(PRE_DAYS + 1) / 2.0
    gap = (post_mid - d0).days - pre_mid
    return max(-TREND_CLAMP, min(TREND_CLAMP, slope * gap / my))


def _kpi(control: T.ControlFile, cell: Optional[str], as_of: date) -> Optional[float]:
    c = control.cells.get(cell or "") if control else None
    plan = c.month_plan(as_of.strftime("%Y-%m")) if c else None
    return float(plan.kpi_cpi) if plan and plan.kpi_cpi and plan.kpi_cpi > 0 else None


def _mcpi(days: Mapping[date, T.CampaignDay], d0: date, post_end: date, phi: float, z80: float,
          dorg: Optional[float], min_z: float = 2.0) -> tuple[T.MCPI, dict[str, Any]]:
    """mCPI sau một bước tăng (delta method, CÙNG công thức cho mọi dấu của Δinstall):
    lo80 = Δchi ÷ (Δinstall + z80·sd) — cận LẠC QUAN; cận trên của Δinstall vẫn ≤ 0 → lo80 = ∞ (kể cả lạc quan cũng
    không mua thêm được install). `usable` = |z| ≥ min_z (plan §3.2 "chỉ dùng khi z ≥ 2"); không dùng được thì người
    gọi chỉ được hoàn khi CẬN LẠC QUAN vẫn tệ, còn lại đứng yên."""
    pre = (d0 - timedelta(days=PRE_DAYS), d0 - timedelta(days=1))
    post = (d0 + timedelta(days=1), post_end)
    n0, c0, i0 = _window(days, *pre)
    n1, c1, i1 = _window(days, *post)
    nums = {"pre_days": n0, "post_days": n1, "pre_cost_pd": c0 / n0 if n0 else None,
            "post_cost_pd": c1 / n1 if n1 else None, "pre_ipd": i0 / n0 if n0 else None,
            "post_ipd": i1 / n1 if n1 else None, "control_change": dorg}
    if not n0 or not n1:
        return T.MCPI(None, None, None, None, False, "insufficient"), nums
    base = (i0 / n0) * (1.0 + (dorg or 0.0))
    dcost = c1 / n1 - c0 / n0
    dinst = i1 / n1 - base
    sd = math.sqrt(max(phi, 1.0) * (i1 / n1 / n1 + i0 / n0 / n0)) if (i0 or i1) else 0.0
    z = dinst / sd if sd > 0 else None
    method = "control" if dorg is not None else "raw"
    nums.update(dcost_pd=dcost, dinst_pd=dinst, sd_dinst=sd)
    usable = z is not None and abs(z) >= float(min_z)
    up = dinst + z80 * sd
    lo = dcost / up if up > 0 else math.inf
    hi_den = dinst - z80 * sd
    hi = dcost / hi_den if hi_den > 0 else math.inf
    value = dcost / dinst if dinst > 0 else math.inf
    return T.MCPI(value, lo, hi, z, usable, method), nums


def step_mcpi(bundle: T.FactsBundle, campaign_id: str, d0: date, *, policy: T.PolicyBundle, phi: float = 1.0,
              control_series: Optional[Mapping[date, float]] = None) -> Optional[T.MCPI]:
    """mCPI của bước tăng ngân sách ngày d0 (cùng cửa sổ/công thức với phán quyết +7 ngày) để policy R4/R8/phong bì
    đọc qua CampaignMetrics.mcpi. Chưa đủ ngày đã chín sau bước → None (policy đứng yên)."""
    days = _days(bundle, str(campaign_id))
    if not days:
        return None
    eval_days = sorted(int(x) for x in _p(policy, "watch.budget_up_eval_days", [3, 7]))
    final = eval_days[-1] if eval_days else 7
    post_end = min(max(days), d0 + timedelta(days=final))
    if (post_end - d0).days < MIN_BUDGET_POST_DAYS:
        return None
    pre = (d0 - timedelta(days=PRE_DAYS), d0 - timedelta(days=1))
    dorg = _control_change(control_series, pre, (d0 + timedelta(days=1), post_end))
    mc, _ = _mcpi(days, d0, post_end, phi, float(_p(policy, "metrics.ci_z80", 1.28)), dorg,
                  float(_p(policy, "metrics.mcpi_min_z", 2.0)))
    return mc


# ----------------------------------------------------------------------------- thang ngân sách v3 (§B.3.7)
def _v3(policy: Optional[T.PolicyBundle]) -> Optional[dict[str, Any]]:
    v = policy.get("scale_v3") if policy is not None else None
    return dict(v) if isinstance(v, Mapping) else None


def is_ladder_action(a: T.Action) -> bool:
    """Bước TĂNG ngân sách của luật thang v3 (không phải hoàn)."""
    p = a.proposal
    return (p.field is T.Field.DAILY_BUDGET and p.rule_id in LADDER_RULES and p.rule_id not in T.ROLLBACK_RULES
            and T.direction_of(p.field, p.before, p.after) is T.Direction.UP)


def _bot_steps(ledger: T.LedgerState, cid: str) -> list[tuple[date, float, float]]:
    """Mọi lần bot đổi ngân sách của camp theo sổ (cả hoàn / giảm): (ngày, trước, sau) — đầu vào current_ladder."""
    out = []
    for c in ledger.changes:
        if str(c.campaign_id) != str(cid) or c.actor_kind != "bot" or T.Field(c.field) is not T.Field.DAILY_BUDGET:
            continue
        try:
            d = datetime.fromisoformat(str(c.ts).replace("Z", "+00:00"))
            d0 = (d if d.tzinfo else d.replace(tzinfo=timezone.utc)).date()
            b, a = float(c.before), float(c.after)
        except (TypeError, ValueError):
            continue
        if b > 0 and a > 0:
            out.append((d0, b, a))
    return sorted(out, key=lambda s: s[0])


def _chain_of(steps: Sequence[tuple[date, float, float]], d0: date, gap_days: int
              ) -> Optional[list[tuple[date, float, float]]]:
    """Chuỗi bước TĂNG (cách nhau ≤ gap_days, bước giảm cắt chuỗi) chứa ngày d0 + các bước giảm ngay sau chuỗi (trước
    bước tăng của chuỗi kế) — cắt đúng thang của action để budget_ladder.current_ladder chấm (kể cả thang cũ hơn)."""
    chains: list[tuple[list, list]] = []
    cur: list = []
    after: list = []
    for s in steps:
        if s[2] > s[1] * (1.0 + 1e-9):
            if after or (cur and (s[0] - cur[-1][0]).days > gap_days):
                chains.append((cur, after))
                cur, after = [], []
            cur.append(s)
        elif cur:
            after.append(s)
    if cur:
        chains.append((cur, after))
    for c, a in chains:
        if any(x[0] == d0 for x in c):
            return list(c) + list(a)
    return None


def _ladder_kinds(a: T.Action) -> list[dict[str, Any]]:
    """Phán quyết thang đã ghi trên action (WATCH_RESULT detail.numbers.ladder), theo thứ tự ghi."""
    out = []
    for w in a.watch or []:
        lad = (w.get("numbers") or {}).get("ladder") if isinstance(w, Mapping) else None
        if isinstance(lad, Mapping) and lad.get("kind"):
            out.append(dict(lad))
    return out


def _ladder_role(ledger: T.LedgerState, a: T.Action, cfg: Mapping[str, Any]) -> Optional[tuple[bool, date]]:
    """(action là bước CUỐI của thang?, ngày bước đầu) — None khi không dựng được thang từ sổ."""
    d0 = _exec_date(a)
    if d0 is None:
        return None
    chain = _chain_of(_bot_steps(ledger, str(a.proposal.campaign_id)), d0, int(cfg["ladder_gap_days"]))
    ups = [s for s in chain or [] if s[2] > s[1] * (1.0 + 1e-9)]
    if not ups:
        return None
    return ups[-1][0] == d0, ups[0][0]


# ----------------------------------------------------------------------------- lịch chấm
def due(ledger: T.LedgerState, *, as_of: date, policy: T.PolicyBundle) -> list[str]:
    """action_id đã chạy có mốc chấm hôm nay (+3/+7 ngày đã chín cho ngân sách tăng; cuối cửa sổ cho tCPA ép).
    Bước thang ngân sách v3: chỉ BƯỚC CUỐI của thang được chấm (thay cả thang) — mỗi lượt từ +response_window_days
    tới khi có phán quyết cuối (GIỮ / HOÀN / HOÀN NỬA); thang DỪNG → chấm lại một lần ở +trim_after_days (cắt ngân sách
    không tiêu)."""
    eval_days = [int(x) for x in _p(policy, "watch.budget_up_eval_days", [3, 7])]
    cfg = _v3(policy)
    out = []
    for aid in sorted(ledger.actions):
        a = ledger.actions[aid]
        if a.state not in (T.ActionState.EXECUTED, T.ActionState.ALREADY_APPLIED) or a.rolled_back_by:
            continue
        p = a.proposal
        if p.field is None or p.rule_id in T.ROLLBACK_RULES or T.is_text_field(p.field):
            continue                   # lệnh thay chữ có nhịp theo dõi riêng (text_swap.due / text_swap.watch)
        d0 = _exec_date(a)
        if d0 is None:
            continue
        k = (as_of - d0).days
        if cfg is not None and is_ladder_action(a):
            role = _ladder_role(ledger, a, cfg)
            if role is not None:
                if role[0]:
                    kinds = _ladder_kinds(a)
                    last = kinds[-1]["kind"] if kinds else None
                    if last in LADDER_FINAL:
                        pass
                    elif k >= int(cfg["response_window_days"]):
                        out.append(aid)        # DỪNG không phải phán quyết cuối (BUD-2): chấm tiếp các vế hoàn
                continue               # bước giữa thang: phán quyết nằm ở bước cuối
        hit = False
        if p.is_increase and k in eval_days:
            hit = True
        if p.expectation is not None and (as_of.isoformat() in (p.expectation.eval_dates or [])
                                          or as_of.isoformat() == p.expectation.review_date):
            hit = True
        if p.review_date and as_of.isoformat() >= p.review_date and not a.watch:
            hit = True
        if hit:
            out.append(aid)
    return out


# ----------------------------------------------------------------------------- phán quyết một action
def evaluate(action: T.Action, bundle: T.FactsBundle, metrics: Mapping[str, T.CampaignMetrics],
             quality: Mapping[str, T.QualityVerdict], control: T.ControlFile, policy: T.PolicyBundle,
             ledger: T.LedgerState, *, as_of: date, control_series: Optional[Mapping[date, float]] = None,
             cells: Optional[Mapping[str, T.CellMetrics]] = None) -> T.WatchResult:
    """ε = Δconversion% (trừ đối chứng: organic cùng thị trường + xu hướng trước của camp) ÷ |ΔtCPA%| →
    GIỮ (ε ≤ 2, chất lượng ổn) / BIÊN (2 < ε ≤ 3,5 → sàn nhớ 28 ngày) / HOÀN (ε > 3,5, nhịp < 1, CPR3 xấu > 10%, ĐỎ);
    không đối chứng → NO_CONTROL. Ngân sách tăng: mCPI_lo80 > 1,2 × KPI → hoàn hết; 1,0–1,2 → hoàn nửa.

    `control_series` = install organic/ngày cùng thị trường (Play/GA4) theo ngày; `cells` để đọc nhịp volume ô."""
    p = action.proposal
    cid = str(p.campaign_id)
    d0 = _exec_date(action)
    if d0 is None or p.field is None:
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, None, numbers={"why": "chưa chạy / không có trường"})
    k = (as_of - d0).days
    q = _quality(quality, p)
    pressure = _is_pressure(p)
    vd = "pressure.verdict."
    red_days = int(_p(policy, "watch.red_after_change_days", 7))
    mem = ledger.memory.get(cid) if ledger and ledger.memory else None
    bad_before = mem.bad_verdicts_in_row if mem else 0
    numbers: dict[str, Any] = {"days_since": k, "quality": q.state.value if q else None}
    if _traffic_red(q) and _covers(q, d0, red_days, as_of, _staleness(policy)) and (p.is_increase or pressure):
        rb = _rollback_or_none(action, ledger, T.RuleId.WATCH_ROLLBACK, 1.0, {"quality": "RED", "days_since": k})
        return T.WatchResult(action.action_id, T.WatchVerdict.REVERT, k, numbers=numbers, rollback=rb,
                             memory_update=_mem(cid, T.WatchVerdict.REVERT, bad_before, policy, as_of, action, None))
    days = _days(bundle, cid)
    settled_end = max(days) if days else None
    if settled_end is None:
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k, numbers={**numbers, "why": "chưa có ngày đã chín"})
    z80 = float(_p(policy, "metrics.ci_z80", 1.28))
    m = metrics.get(cid) if metrics else None
    phi = float(m.phi) if m is not None and m.phi else 1.0
    if p.field is T.Field.TARGET_CPA and p.direction is T.Direction.DOWN:
        return _eval_pressure(action, days, settled_end, k, q, m, control_series, cells, policy, ledger, as_of,
                              numbers, bad_before)
    cfg = _v3(policy)
    if cfg is not None and ledger is not None and is_ladder_action(action):
        role = _ladder_role(ledger, action, cfg)
        if role is not None:
            return _eval_ladder(action, role, cfg, bundle, days, settled_end, m, phi, z80, control, policy, ledger,
                                as_of=as_of, control_series=control_series, numbers=numbers, bad_before=bad_before)
    if p.is_increase and p.field in (T.Field.DAILY_BUDGET, T.Field.TARGET_CPA):
        eval_days = sorted(int(x) for x in _p(policy, "watch.budget_up_eval_days", [3, 7]))
        final = eval_days[-1] if eval_days else 7
        if k < final:
            return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k,
                                 numbers={**numbers, "why": f"mốc +{k} ngày chỉ kiểm guard; chấm mCPI ở +{final}"})
        post_end = min(settled_end, d0 + timedelta(days=final))
        if (post_end - d0).days < MIN_BUDGET_POST_DAYS:
            return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k,
                                 numbers={**numbers, "why": "chưa đủ ngày đã chín sau thay đổi"})
        pre = (d0 - timedelta(days=PRE_DAYS), d0 - timedelta(days=1))
        dorg = _control_change(control_series, pre, (d0 + timedelta(days=1), post_end))
        mc, nums = _mcpi(days, d0, post_end, phi, z80, dorg, float(_p(policy, "metrics.mcpi_min_z", 2.0)))
        numbers.update(nums)
        kpi = _kpi(control, p.cell, as_of)
        numbers["kpi"] = kpi
        if kpi is None or mc.lo80 is None:
            return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k, mcpi=mc,
                                 numbers={**numbers, "why": "thiếu KPI hoặc thiếu dữ liệu để tính mCPI"})
        if nums.get("dcost_pd") is not None and nums["pre_cost_pd"] and nums["dcost_pd"] <= 0.05 * nums["pre_cost_pd"]:
            verdict = T.WatchVerdict.KEEP
            numbers["why"] = "chi chưa tăng đáng kể sau thay đổi"
        else:
            full = float(_p(policy, "watch.mcpi_full_revert_x_kpi", 1.2))
            half = float(_p(policy, "watch.mcpi_half_revert_x_kpi", 1.0))
            lo = mc.lo80 if mc.lo80 is not None else math.inf
            numbers["mcpi_lo80_x_kpi"] = None if math.isinf(lo) else lo / kpi
            if lo > full * kpi:
                verdict = T.WatchVerdict.REVERT          # kể cả cận lạc quan cũng quá đắt
            elif not mc.usable:
                verdict = T.WatchVerdict.KEEP            # |z| < mcpi_min_z: không xác định → đứng yên
                numbers["why"] = "mCPI chưa xác định (|z| dưới ngưỡng) — đứng yên, không hoàn theo nhiễu"
            elif lo > half * kpi:
                verdict = T.WatchVerdict.HALF_REVERT
            else:
                verdict = T.WatchVerdict.KEEP
        rb = None
        if verdict is T.WatchVerdict.REVERT:
            rb = _rollback_or_none(action, ledger, T.RuleId.WATCH_ROLLBACK, 1.0, _ev(numbers))
        elif verdict is T.WatchVerdict.HALF_REVERT:
            rb = _rollback_or_none(action, ledger, T.RuleId.WATCH_HALF_ROLLBACK, 0.5, _ev(numbers))
        mu = _mem(cid, verdict, bad_before, policy, as_of, action, None)
        # plan R4: "CPI +15% sau một bước +20%" → bão hoà, dừng scale 28 ngày (kể cả khi mCPI chưa xác định)
        try:
            pre_cpi = nums["pre_cost_pd"] / nums["pre_ipd"] if nums.get("pre_ipd") else None
            post_cpi = nums["post_cost_pd"] / nums["post_ipd"] if nums.get("post_ipd") else None
        except (TypeError, ZeroDivisionError):
            pre_cpi = post_cpi = None
        rise = float(_p(policy, "scale.saturation_cpi_rise_pct", 15)) / 100.0
        if (p.field is T.Field.DAILY_BUDGET and pre_cpi and post_cpi and post_cpi / pre_cpi - 1.0 > rise
                and "saturation_until" not in mu):
            numbers["cpi_rise"] = post_cpi / pre_cpi - 1.0
            mu["saturation_until"] = (as_of + timedelta(days=int(_p(policy, "scale.saturation_pause_days", 28)))
                                      ).isoformat()
        return T.WatchResult(action.action_id, verdict, k, mcpi=mc, numbers=numbers, rollback=rb, memory_update=mu)
    # giảm ngân sách / trạng thái / khác: tới ngày đánh giá thì GIỮ (không có gì để hoàn tự động)
    review = p.review_date or (p.expectation.review_date if p.expectation else None)
    if review and as_of.isoformat() < review:
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k, numbers={**numbers, "review_date": review})
    return T.WatchResult(action.action_id, T.WatchVerdict.KEEP, k, numbers=numbers,
                         memory_update=_mem(cid, T.WatchVerdict.KEEP, 0, policy, as_of, action, None))


def _ladder_members(ledger: T.LedgerState, cid: str, step_days: set[date]) -> list[str]:
    """action_id các bước tăng (luật thang) của camp có ngày chạy thuộc thang."""
    out = []
    for aid in sorted(ledger.actions):
        a = ledger.actions[aid]
        if str(a.proposal.campaign_id) == str(cid) and is_ladder_action(a) and _exec_date(a) in step_days \
                and a.state in T.APPLIED_STATES | {T.ActionState.ROLLED_BACK}:
            out.append(aid)
    return out


def _trim_proposal(action: T.Action, before: float, after: float, evidence: Mapping[str, Any]) -> T.Proposal:
    """R5_BUDGET_TRIM (§B.3.7 mục 1): cắt phần ngân sách không tiêu sau khi thang DỪNG — chiều giảm, không đổi chi
    (classify: AUTO). Cha = bước cuối của thang; before = ngân sách đang chạy (so-và-đặt)."""
    rb = rollback_proposal(action, rule_id=T.RuleId.R5_BUDGET_TRIM, fraction=1.0, evidence=dict(evidence))
    rb.before, rb.after = before, after
    rb.direction = T.direction_of(rb.field, before, after)
    rb.is_increase = rb.direction is T.Direction.UP
    rb.step_pct = T.step_pct(rb.field, before, after)
    rb.evidence.pop("rollback_of", None)
    rb.evidence.update(trim_of=action.action_id, applied_after=before, original_before=None)
    return rb


def _eval_ladder(action: T.Action, role: tuple[bool, date], cfg: Mapping[str, Any], bundle: T.FactsBundle,
                 days: Mapping[date, T.CampaignDay], settled_end: date, m: Optional[T.CampaignMetrics], phi: float,
                 z80: float, control: T.ControlFile, policy: T.PolicyBundle, ledger: T.LedgerState, *, as_of: date,
                 control_series: Optional[Mapping[date, float]], numbers: dict[str, Any],
                 bad_before: int) -> T.WatchResult:
    """Phán quyết CẢ THANG ngân sách v3 trên bước cuối (§B.3.7; budget_ladder.ladder_verdict):
    DỪNG (phản ứng chi < 30% sau +3 ngày) → BIÊN, không hoàn; sau +trim_after_days ngân sách > 1,5 × chi TB 7 ngày →
    R5_BUDGET_TRIM; CPI7 > KPI sau +7 ngày từ bước cuối, mCPI lo80 > 1,2 × KPI, hoặc CPI14 tăng quá ngưỡng r_max kẹp
    (14v14 từ bước đầu) → HOÀN cả thang về ngân sách trước bước đầu (mCPI 1,0–1,2 × KPI, |z| ≥ 2 → hoàn nửa); qua
    14 ngày không vượt ngưỡng → GIỮ. Phán quyết ghi ở numbers.ladder (policy đọc lượt sau)."""
    p = action.proposal
    cid = str(p.campaign_id)
    d0 = _exec_date(action)
    assert d0 is not None
    k = (as_of - d0).days
    is_last, start = role
    if not is_last:
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k,
                             numbers={**numbers, "why": "bước giữa thang — phán quyết nằm ở bước cuối của thang"})
    gap, floor_days = int(cfg["ladder_gap_days"]), int(cfg["anchor_floor_days"])
    chain = _chain_of(_bot_steps(ledger, cid), d0, gap) or []
    ups = [s for s in chain if s[2] > s[1] * (1.0 + 1e-9)]
    pts = S.budget_points([d for d in bundle.days if str(d.campaign_id) == cid], until=as_of - timedelta(days=1))
    lad = BL.current_ladder(chain, pts, now=as_of, gap_days=gap, floor_days=floor_days,
                            ladder_max_pct=float(cfg["ladder_max_pct"]))
    members = _ladder_members(ledger, cid, {s[0] for s in ups})
    kinds = _ladder_kinds(action)
    if lad is None or not ups:
        lad_n = {"kind": "KEEP", "why": f"thang quá cửa sổ {floor_days} ngày mà chưa chấm được — đóng, không hoàn",
                 "covers": members}
        return T.WatchResult(action.action_id, T.WatchVerdict.KEEP, k, numbers={**numbers, "ladder": lad_n},
                             memory_update=_mem(cid, T.WatchVerdict.KEEP, 0, policy, as_of, action, None))
    # BUD-2: một lần DỪNG (phản ứng chi thấp) KHÔNG đóng thang — lõi xét các vế hoàn trước DỪNG ở mỗi lượt tới khi
    # GIỮ / HOÀN; DỪNG lặp lại chỉ là CHỜ (không ghi BIÊN lần hai), cắt ngân sách không tiêu chạy một lần
    stopped = any(x.get("kind") == "STOP" for x in kinds)
    trimmed = any(x.get("trim") for x in kinds)
    target = float(ups[0][1])                     # hoàn về ngân sách TRƯỚC bước đầu của thang (giá trị cũ của bot)
    kpi = _kpi(control, p.cell, as_of)
    numbers["kpi"] = kpi
    base = {"anchor": lad.anchor, "revert_to": target, "start": lad.start.isoformat(), "last_step": d0.isoformat(),
            "steps": len(ups), "top": lad.top, "covers": members}
    if kpi is None:
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k,
                             numbers={**numbers, "why": "thiếu KPI tháng — chưa chấm thang"})
    # phản ứng chi của bước cuối: chi TB w ngày sau ÷ trước, so với phần ngân sách thêm (ngày đổi không tính)
    w = int(cfg["response_window_days"])
    n0, s0, _ = S.window_sum(pts, d0 - timedelta(days=w), d0 - timedelta(days=1))
    n1, s1, _ = S.window_sum(pts, d0 + timedelta(days=1), d0 + timedelta(days=w))
    r3 = BL.spend_response(s0 / n0, s1 / n1, ups[-1][1], ups[-1][2]) if n0 >= w and n1 >= w else None
    # CPI14 trước / sau bước đầu (14v14 trên ngày đã chín) + mức tăng chi thực
    ev = int(cfg["eval_window_days"])
    a0, c0, i0 = _window(days, start - timedelta(days=ev), start - timedelta(days=1))
    a1, c1, i1 = _window(days, start + timedelta(days=1), min(settled_end, start + timedelta(days=ev)))
    ok0, ok1 = a0 >= MIN_POST_DAYS and i0 > 0, a1 >= MIN_POST_DAYS and i1 > 0
    pre, post = (c0 / i0 if ok0 else None), (c1 / i1 if ok1 else None)
    ds = (c1 / a1) / (c0 / a0) - 1.0 if ok0 and ok1 and c0 > 0 else None
    # mCPI của cả thang — cùng mốc phán quyết mCPI hiện có (từ +max(budget_up_eval_days) sau bước cuối)
    lo80, usable, mc = None, False, None
    final = max(int(x) for x in _p(policy, "watch.budget_up_eval_days", [3, 7]))
    if k >= final and (settled_end - start).days >= MIN_BUDGET_POST_DAYS:
        pre_w = (start - timedelta(days=PRE_DAYS), start - timedelta(days=1))
        dorg = _control_change(control_series, pre_w, (start + timedelta(days=1), settled_end))
        mc, mc_nums = _mcpi(days, start, settled_end, phi, z80, dorg, float(_p(policy, "metrics.mcpi_min_z", 2.0)))
        if mc.lo80 is not None:
            # cận lạc quan vô hạn (cả cận trên của Δinstall ≤ 0) = quá đắt ở mọi mức → số hữu hạn lớn nhất cho lõi
            lo80 = mc.lo80 if math.isfinite(mc.lo80) else sys.float_info.max
            usable = bool(mc.usable)
        numbers.update({f"mcpi_{kk}": vv for kk, vv in mc_nums.items()})
    cfg2 = {**cfg, "mcpi_full_revert_x_kpi": float(_p(policy, "watch.mcpi_full_revert_x_kpi", 1.2)),
            "mcpi_half_revert_x_kpi": float(_p(policy, "watch.mcpi_half_revert_x_kpi", 1.0))}
    v = BL.ladder_verdict(lad, now=as_of, cpi7_after=(m.cpi7.value if m is not None else None), cpi14_pre=pre,
                          cpi14_after=post, delta_spend=ds, kpi=kpi, response3=r3, mcpi_lo80=lo80, mcpi_usable=usable,
                          cfg=cfg2)
    lad_n = {**base, "kind": v.kind, "why": v.why, **{kk: vv for kk, vv in (v.numbers or {}).items()}}
    if lad_n.get("mcpi_lo80") == sys.float_info.max:
        lad_n.update(mcpi_lo80=None, mcpi_lo80_infinite=True)
    if v.kind in ("NONE", "STOP") and stopped and not trimmed and k >= int(cfg["trim_after_days"]):
        b_now = (m.budget if m is not None and m.budget else None) or _budget_now(bundle, cid)
        s7 = m.spend_avg7 if m is not None else None
        tt = BL.trim_target(b_now, s7, days_since_step=k, cfg=cfg)
        lad_n.update(kind="STOP", trim=True, budget_now=b_now, spend_avg7=s7, trim_to=tt,
                     why=("thang đã dừng; ngân sách > " + str(cfg["trim_budget_x_spend"]) + " × chi TB 7 ngày → cắt về "
                          + str(cfg["trim_to_x_spend"]) + " × chi") if tt is not None else
                     "thang đã dừng; ngân sách không vượt nhiều so với chi — không cần cắt")
        rb = None
        if tt is not None and b_now and tt < float(b_now) and not _has_rollback(ledger, action.action_id):
            rb = _trim_proposal(action, float(b_now), tt, {"ladder": _clean(lad_n), "trim_reason": "unspent_budget",
                                                           "spend_avg7": s7})
        return T.WatchResult(action.action_id, T.WatchVerdict.MARGINAL, k, numbers={**numbers, "ladder": lad_n},
                             rollback=rb, memory_update={"campaign_id": cid, "action_id": action.action_id,
                                                         "rule_id": p.rule_id.value,
                                                         "verdict": T.WatchVerdict.MARGINAL.value})
    if v.kind == "NONE" or (v.kind == "STOP" and stopped):
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k, mcpi=mc,
                             numbers={**numbers, "ladder": lad_n, "why": v.why})
    verdict = {"STOP": T.WatchVerdict.MARGINAL, "KEEP": T.WatchVerdict.KEEP, "REVERT_FULL": T.WatchVerdict.REVERT,
               "REVERT_HALF": T.WatchVerdict.HALF_REVERT}[v.kind]
    nums = {**numbers, "ladder": lad_n}
    rb = None
    if verdict in (T.WatchVerdict.REVERT, T.WatchVerdict.HALF_REVERT):
        frac = 1.0 if verdict is T.WatchVerdict.REVERT else 0.5
        rule = T.RuleId.WATCH_ROLLBACK if frac == 1.0 else T.RuleId.WATCH_HALF_ROLLBACK
        rb = _rollback_or_none(action, ledger, rule, frac, _ev({**nums, "covers": members, "saturation_level": target}))
        if rb is not None:
            _retarget(rb, target, frac)
            if rb.direction is not T.Direction.DOWN:
                rb = None                         # ngân sách đã ở / dưới mốc (người đã hạ) — không còn gì để hoàn
    return T.WatchResult(action.action_id, verdict, k, mcpi=mc, numbers=nums, rollback=rb,
                         memory_update=_mem(cid, verdict, bad_before, policy, as_of, action, None))


def _clean(v: Any) -> Any:
    """Bỏ inf/NaN (JSON của sổ không nhận) — đệ quy."""
    v = T.to_jsonable(v)
    if isinstance(v, float) and (math.isinf(v) or v != v):
        return None
    if isinstance(v, dict):
        return {k: _clean(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_clean(x) for x in v]
    return v


def _ev(numbers: Mapping[str, Any]) -> dict[str, Any]:
    return _clean(dict(numbers))


def _eval_pressure(action: T.Action, days: Mapping[date, T.CampaignDay], settled_end: date, k: int,
                   q: Optional[T.QualityVerdict], m: Optional[T.CampaignMetrics],
                   control_series: Optional[Mapping[date, float]], cells: Optional[Mapping[str, T.CellMetrics]],
                   policy: T.PolicyBundle, ledger: T.LedgerState, as_of: date, numbers: dict[str, Any],
                   bad_before: int) -> T.WatchResult:
    p = action.proposal
    cid = str(p.campaign_id)
    d0 = _exec_date(action)
    assert d0 is not None
    review = p.review_date or (p.expectation.review_date if p.expectation else None)
    post_end = min(settled_end, d0 + timedelta(days=PRE_DAYS))
    n_post = (post_end - d0).days
    if n_post < MIN_POST_DAYS or (review and as_of.isoformat() < review):
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k,
                             numbers={**numbers, "why": "cửa sổ sau thay đổi chưa đủ", "post_days": max(n_post, 0)})
    pre = (d0 - timedelta(days=PRE_DAYS), d0 - timedelta(days=1))
    post = (d0 + timedelta(days=1), post_end)
    n0, _, i0 = _window(days, *pre)
    n1, _, i1 = _window(days, *post)
    if not n0 or not n1 or i0 <= 0:
        return T.WatchResult(action.action_id, T.WatchVerdict.PENDING, k, numbers={**numbers, "why": "thiếu install"})
    raw = (i1 / n1) / (i0 / n0) - 1.0
    dorg = _control_change(control_series, pre, post)
    post_mid = post[0] + timedelta(days=(post[1] - post[0]).days // 2)
    trend = _pre_trend(days, d0, post_mid)
    try:
        dt = abs(float(p.after) / float(p.before) - 1.0)
    except (TypeError, ValueError, ZeroDivisionError):
        dt = 0.0
    numbers.update(pre_ipd=i0 / n0, post_ipd=i1 / n1, raw_change=raw, control_change=dorg, pre_trend=trend,
                   tcpa_step=dt)
    if dorg is None:
        return T.WatchResult(action.action_id, T.WatchVerdict.NO_CONTROL, k, numbers=numbers,
                             memory_update={"campaign_id": cid, "verdict": T.WatchVerdict.NO_CONTROL.value,
                                            "action_id": action.action_id, "rule_id": p.rule_id.value})
    adj = (1.0 + raw) / ((1.0 + dorg) * (1.0 + trend)) - 1.0
    eps = (max(0.0, -adj) / dt) if dt > 0 else None
    numbers.update(adjusted_change=adj, eps=eps)
    keep_max = float(_p(policy, "pressure.verdict.keep_eps_max", 2.0))
    marg_max = float(_p(policy, "pressure.verdict.marginal_eps_max", 3.5))
    cpr3_max = float(_p(policy, "pressure.verdict.cpr3_worse_max", 0.10))
    then = (p.evidence or {}).get("cpr3")
    worse = None
    if m is not None and m.cpr3 and then:
        try:
            worse = float(m.cpr3) / float(then) - 1.0
        except (TypeError, ValueError, ZeroDivisionError):
            worse = None
    pace = None
    if cells and p.cell and p.cell in cells:
        pace = cells[p.cell].pace
    numbers.update(cpr3_change=worse, pace=pace)
    reasons = []
    q_ok = _after_change(q, d0)                      # verdict tuần cohort trước lần ép không chấm lần ép
    if _traffic_red(q) and q_ok:
        reasons.append("chất lượng ĐỎ")
    if eps is not None and eps > marg_max:
        reasons.append(f"ε {eps:.2f} > {marg_max}")
    if pace is not None and pace < 1.0:
        reasons.append(f"nhịp volume {pace:.2f} < 1")
    if worse is not None and worse > cpr3_max:
        reasons.append(f"CPR3 xấu {worse * 100:.0f}% > {cpr3_max * 100:.0f}%")
    if reasons:
        verdict = T.WatchVerdict.REVERT
    elif (eps is not None and eps > keep_max) or (q is not None and q_ok and q.state is T.QualityState.AMBER
                                                  and not _aux_only(q) and q.cause not in _APP_CAUSES):
        verdict = T.WatchVerdict.MARGINAL
    else:
        verdict = T.WatchVerdict.KEEP
    numbers["reasons"] = reasons
    rb = _rollback_or_none(action, ledger, T.RuleId.WATCH_ROLLBACK, 1.0, _ev(numbers)) \
        if verdict is T.WatchVerdict.REVERT else None
    return T.WatchResult(action.action_id, verdict, k, eps=eps, numbers=numbers, rollback=rb,
                         memory_update=_mem(cid, verdict, bad_before, policy, as_of, action, eps))


def _mem(cid: str, verdict: T.WatchVerdict, bad_before: int, policy: T.PolicyBundle, as_of: date,
         action: T.Action, eps: Optional[float]) -> dict[str, Any]:
    p = action.proposal
    out: dict[str, Any] = {"campaign_id": cid, "action_id": action.action_id, "rule_id": p.rule_id.value,
                           "verdict": verdict.value, "eps": eps}
    pressure = _is_pressure(p)
    days = int(_p(policy, "pressure.verdict.floor_memory_days", 28))
    if pressure:
        bad = bad_before + 1 if verdict in (T.WatchVerdict.MARGINAL, T.WatchVerdict.REVERT) else 0
        out["bad_verdicts_in_row"] = bad
        stop_after = int(_p(policy, "pressure.verdict.stop_after_bad_verdicts", 2))
        if bad >= stop_after:
            out["pressure_stop_until"] = (as_of + timedelta(days=int(_p(policy, "pressure.verdict.stop_days", 28)))
                                          ).isoformat()
    if verdict is T.WatchVerdict.MARGINAL and pressure:
        try:
            step = abs(float(p.after) / float(p.before) - 1.0)
            out["floor_memory"] = round(float(p.after) * (1.0 + step), 6)
            out["floor_memory_until"] = (as_of + timedelta(days=days)).isoformat()
        except (TypeError, ValueError, ZeroDivisionError):
            pass
    if verdict in (T.WatchVerdict.REVERT, T.WatchVerdict.HALF_REVERT) and p.field is not None:
        out["reverted_value"] = {"field": p.field.value, "value": p.after,
                                 "until": (as_of + timedelta(days=int(_p(policy, "anti_oscillation.avoid_reverted_days",
                                                                         28)))).isoformat()}
        if p.is_increase and p.field is T.Field.DAILY_BUDGET:
            out["saturation_until"] = (as_of + timedelta(days=int(_p(policy, "scale.saturation_pause_days", 28)))
                                       ).isoformat()
    out["rule_hit"] = {"rule": p.rule_id.value, "keep": verdict is T.WatchVerdict.KEEP}
    return out


# ----------------------------------------------------------------------------- thang ép
def ladder(campaign_id: str, ledger: T.LedgerState, bundle: T.FactsBundle, policy: T.PolicyBundle, *,
           as_of: date, control_series: Optional[Mapping[date, float]] = None) -> dict:
    """Chấm cả thang ép luỹ kế (đầu thang → nay, có đối chứng): volume ròng ≥ 0,85 × lúc đầu; 2 BIÊN/HOÀN liên tiếp
    → ngừng ép 28 ngày."""
    cid = str(campaign_id)
    acts = sorted((a for a in ledger.actions.values()
                   if str(a.proposal.campaign_id) == cid and a.proposal.field is T.Field.TARGET_CPA
                   and a.state in T.APPLIED_STATES | {T.ActionState.ROLLED_BACK} and _exec_date(a) is not None),
                  key=lambda a: (a.executed_at or "", a.action_id))
    steps: list[T.Action] = []
    for a in reversed(acts):
        if _is_pressure(a.proposal) and a.state is not T.ActionState.ROLLED_BACK:
            steps.append(a)
        else:
            break
    steps.reverse()
    out: dict[str, Any] = {"campaign_id": cid, "steps": [a.action_id for a in steps]}
    mem = ledger.memory.get(cid) if ledger.memory else None
    min_net = float(_p(policy, "pressure.verdict.ladder_min_net_volume", 0.85))
    stop_after = int(_p(policy, "pressure.verdict.stop_after_bad_verdicts", 2))
    if mem and mem.bad_verdicts_in_row >= stop_after:
        out["stop_until"] = (mem.pressure_stop_until or
                             (as_of + timedelta(days=int(_p(policy, "pressure.verdict.stop_days", 28)))).isoformat())
    if not steps:
        out.update(verdict="KHÔNG CÓ THANG", ok=True)
        return out
    start = steps[0]
    d_start = _exec_date(start)
    start_tcpa = (mem.ladder_start.get("tcpa") if mem and mem.ladder_start else None) or start.proposal.before
    now_tcpa = steps[-1].executed_after if steps[-1].executed_after is not None else steps[-1].proposal.after
    days = _days(bundle, cid)
    if not days or d_start is None:
        out.update(verdict="CHƯA ĐỦ", ok=True)
        return out
    end = max(days)
    pre = (d_start - timedelta(days=PRE_DAYS), d_start - timedelta(days=1))
    now_w = (max(d_start + timedelta(days=1), end - timedelta(days=PRE_DAYS - 1)), end)
    n0, _, i0 = _window(days, *pre)
    n1, _, i1 = _window(days, *now_w)
    try:
        cum = float(now_tcpa) / float(start_tcpa) - 1.0
    except (TypeError, ValueError, ZeroDivisionError):
        cum = None
    out.update(start_date=d_start.isoformat(), start_tcpa=start_tcpa, now_tcpa=now_tcpa, cum_tcpa_pct=cum,
               start_ipd=i0 / n0 if n0 else None, now_ipd=i1 / n1 if n1 else None)
    if not n0 or not n1 or i0 <= 0 or (now_w[1] - now_w[0]).days + 1 < MIN_POST_DAYS:
        out.update(verdict="CHƯA ĐỦ", ok=True)
        return out
    raw_ratio = (i1 / n1) / (i0 / n0)
    dorg = _control_change(control_series, pre, now_w)
    out["raw_ratio"] = raw_ratio
    if dorg is None:
        out.update(verdict=T.WATCH_LABEL_VI["NO_CONTROL"], ok=raw_ratio >= min_net, control_ratio=None,
                   net_volume_ratio=None)
        return out
    net = raw_ratio / (1.0 + dorg)
    ok = net >= min_net
    out.update(control_ratio=1.0 + dorg, net_volume_ratio=net, ok=ok,
               verdict=T.WATCH_LABEL_VI["KEEP"] if ok else T.WATCH_LABEL_VI["REVERT"])
    if not ok:
        out["rollback_to"] = start_tcpa
        out["stop_until"] = (as_of + timedelta(days=int(_p(policy, "pressure.verdict.stop_days", 28)))).isoformat()
    return out


# ----------------------------------------------------------------------------- đề xuất hoàn
def rollback_proposal(action: T.Action, *, rule_id: T.RuleId, fraction: float = 1.0,
                      evidence: Optional[dict] = None) -> T.Proposal:
    """Đề xuất hoàn: before = action.executed_after, after = before gốc (hoặc một nửa quãng), parent_id = action_id.
    Mỗi action chỉ hoàn 1 lần (ledger kiểm)."""
    p = action.proposal
    if p.field is None:
        raise T.UacError(f"{action.action_id}: không có trường để hoàn.")
    if T.is_text_field(p.field):
        # lệnh thay chữ: hoàn = ghi lại danh sách cũ (đúng 1 dòng khác) — HOAN qua thư / DUNG HOAN / watch
        if fraction != 1.0:
            raise T.UacError("Hoàn chữ chỉ hoàn trọn (không hoàn nửa).")
        from uac_autopilot import text_swap
        return text_swap.rollback_proposal(action, rule_id=rule_id, evidence=evidence)
    f = p.field
    cur = action.executed_after if action.executed_after is not None else p.after
    orig = p.before
    if f is T.Field.STATUS:
        if fraction != 1.0:
            raise T.UacError("Hoàn trạng thái chỉ hoàn trọn (không hoàn nửa).")
        after = str(orig).upper()
        cur = str(cur).upper()
    else:
        if not 0.0 < fraction <= 1.0:
            raise T.UacError("fraction phải trong (0; 1].")
        cur, o = float(cur), float(orig)
        after = o if fraction == 1.0 else cur + (o - cur) * fraction
    direction = T.direction_of(f, cur, after)
    ev = {"rollback_of": action.action_id, "fraction": fraction, "original_before": orig, "applied_after": cur}
    ev.update(evidence or {})
    return T.Proposal(product=p.product, customer_id=p.customer_id, campaign_id=p.campaign_id, app_id=p.app_id,
                      cell=p.cell, rule_id=T.RuleId(rule_id), field=f, before=cur, after=after,
                      step_pct=T.step_pct(f, cur, after), direction=direction, currency=p.currency, evidence=ev,
                      expectation=None,
                      rollback_condition=T.RollbackCondition("Lệnh hoàn không tự hoàn lại; lượt sau lập kế hoạch từ đầu.",
                                                             []),
                      review_date=None, diag_codes=list(p.diag_codes), quality_state=p.quality_state,
                      campaign_name=p.campaign_name, parent_id=action.action_id,
                      fraction=fraction if fraction != 1.0 else None, is_increase=direction is T.Direction.UP,
                      source="watch")


def _has_rollback(ledger: T.LedgerState, action_id: str) -> bool:
    for x in ledger.actions.values():
        # chỉ con còn sống / đã áp mới chặn đề xuất hoàn mới (con SHADOW_ONLY/BLOCKED/FORBIDDEN… không khoá)
        if x.proposal.parent_id == action_id and x.proposal.rule_id in T.ROLLBACK_RULES | {T.RuleId.PACING_CUT} \
                and x.state in T.LIVE_CHILD_STATES and x.state not in _FAILED_CHILD:
            return True
    return False


def _rollback_or_none(action: T.Action, ledger: T.LedgerState, rule: T.RuleId, fraction: float,
                      evidence: Mapping[str, Any]) -> Optional[T.Proposal]:
    if action.rolled_back_by or action.state is T.ActionState.ROLLED_BACK or (ledger and _has_rollback(ledger, action.action_id)):
        return None
    return rollback_proposal(action, rule_id=rule, fraction=fraction, evidence=dict(evidence))


def quality_rollbacks(ledger: T.LedgerState, quality: Mapping[str, T.QualityVerdict], policy: T.PolicyBundle, *,
                      as_of: date) -> list[T.Proposal]:
    """ĐỎ trong 7 ngày sau một lần tăng/ép của bot → hoàn; VÀNG → hoàn một nửa lần TĂNG.

    "Trong 7 ngày" so TUẦN COHORT của verdict (nhịp tuần) với ngày thay đổi — xem `_covers`. Verdict chấm lần tăng/ép
    nào thì mọi lần tăng/ép SAU đó trên cùng (camp, trường) cũng vào cùng một đề xuất hoàn: về giá trị trước lần được
    chấm đầu tiên, cha = lần gần nhất (before = giá trị đang chạy — so-và-đặt G18 khớp). ĐỎ do app/mùa vụ không hoàn
    (đổi giá không chữa)."""
    days = int(_p(policy, "quality_rules.red_rollback_days", 7))
    stale = _staleness(policy)
    groups: dict[tuple[str, str], list[T.Action]] = {}
    for a in ledger.actions.values():
        p = a.proposal
        d0 = _exec_date(a)
        if (a.state not in (T.ActionState.EXECUTED, T.ActionState.ALREADY_APPLIED, T.ActionState.VERIFIED)
                or p.field is None or p.rule_id in T.ROLLBACK_RULES or d0 is None
                or (as_of - d0).days < 0 or a.rolled_back_by or _has_rollback(ledger, a.action_id)):
            continue
        if not (p.is_increase or _is_pressure(p)):
            continue
        groups.setdefault((str(p.campaign_id), p.field.value), []).append(a)
    out = []
    for (cid, _f), acts in sorted(groups.items()):
        q = _quality(quality, acts[0].proposal)
        if q is None:
            continue
        acts.sort(key=lambda a: (a.executed_at or "", a.action_id))
        first = next((i for i, a in enumerate(acts) if _covers(q, _exec_date(a), days, as_of, stale)), None)
        if first is None:
            continue
        acts = acts[first:]          # lần được chấm đầu tiên + mọi lần sau (giá trị đang chạy là của lần cuối)
        last = acts[-1]
        if _traffic_red(q):
            # plan R2: ĐỎ phải kèm CPR3 xấu hoặc cờ rác (D10) — không dùng retention làm căn cứ duy nhất
            if not _cpr3_or_junk(q, policy):
                continue
            rb = rollback_proposal(last, rule_id=T.RuleId.R2_QUALITY_ROLLBACK, fraction=1.0,
                                   evidence={"quality": "RED", "cause": q.cause.value,
                                             "covers": [a.action_id for a in acts]})
            _retarget(rb, acts[0].proposal.before, 1.0)
            out.append(rb)
        elif q.state is T.QualityState.AMBER and not _aux_only(q) and q.cause not in _APP_CAUSES:
            ups = [a for a in acts if a.proposal.is_increase]
            if not ups:
                continue
            last_up = ups[-1]
            rb = rollback_proposal(last_up, rule_id=T.RuleId.R2_QUALITY_HALF_ROLLBACK, fraction=0.5,
                                   evidence={"quality": "AMBER", "covers": [a.action_id for a in ups]})
            _retarget(rb, ups[0].proposal.before, 0.5)
            out.append(rb)
    return out


def _retarget(rb: T.Proposal, first_before: Any, fraction: float) -> None:
    if rb.field is T.Field.STATUS:
        return
    try:
        cur, o = float(rb.before), float(first_before)
    except (TypeError, ValueError):
        return
    rb.after = o if fraction == 1.0 else cur + (o - cur) * fraction
    rb.direction = T.direction_of(rb.field, cur, rb.after)
    rb.is_increase = rb.direction is T.Direction.UP
    rb.step_pct = T.step_pct(rb.field, cur, rb.after)
    rb.evidence["original_before"] = first_before


# ----------------------------------------------------------------------------- nhịp chi
def _budget_now(bundle: T.FactsBundle, cid: str) -> Optional[float]:
    row = (bundle.settings_latest or {}).get(str(cid)) or {}
    v = row.get("campaignBudget.amountMicros")
    try:
        if v not in (None, ""):
            return float(v)
    except (TypeError, ValueError):
        pass
    days = sorted((d for d in bundle.days if str(d.campaign_id) == str(cid) and d.budget), key=lambda d: d.date)
    return float(days[-1].budget) if days else None


def _pace_ratio(cm: T.CellMetrics, plan: T.PlanMonth) -> Optional[float]:
    vals = []
    if cm.days_elapsed and cm.days_in_month and plan.monthly_budget:
        to_date = plan.monthly_budget * cm.days_elapsed / cm.days_in_month
        if to_date > 0:
            vals.append(cm.spend_mtd / to_date)
    if cm.projected_month_spend and plan.monthly_budget:
        vals.append(cm.projected_month_spend / plan.monthly_budget)
    return max(vals) if vals else None


def _pacing_plan(control: T.ControlFile, policy: T.PolicyBundle, bundle: T.FactsBundle,
                 cells: Mapping[str, T.CellMetrics], as_of: date) -> list[dict[str, Any]]:
    over = float(_p(policy, "watch.pace_overspend_x", 1.15))
    cap = float(_p(policy, "auto_caps.budget_down_pct", 20)) / 100.0
    out = []
    for cell_id in sorted(cells):
        cm = cells[cell_id]
        c = control.cells.get(cell_id)
        plan = c.month_plan(cm.month) if c else None
        if plan is None or not cm.valid or not plan.monthly_budget:
            continue
        ratio = _pace_ratio(cm, plan)
        if ratio is None or ratio <= over:
            continue
        days_left = max(1, (cm.days_in_month or 30) - (cm.days_elapsed or 0))
        target_day = max(0.0, (plan.monthly_budget - cm.spend_mtd) / days_left)
        excess = max(0.0, (cm.expected_spend_day or 0.0) - target_day)
        camps = []
        for cid, mc in sorted(control.campaigns.items()):
            if mc.cell != cell_id or T.Field.DAILY_BUDGET not in mc.allowed_levers or mc.mode is T.Mode.OFF:
                continue
            b = _budget_now(bundle, cid)
            if not b or b <= 0:
                continue
            floor = float((mc.pre_autopilot or {}).get("budget") or 0.0)
            cuttable = max(0.0, min(b * cap, b - floor))
            camps.append({"campaign_id": cid, "budget": b, "floor": floor, "cuttable": cuttable, "camp": mc})
        total = sum(x["cuttable"] for x in camps)
        cut_total = min(excess, total)
        for x in camps:
            x["cut"] = x["cuttable"] * (cut_total / total) if total > 0 else 0.0
        out.append({"cell": cell_id, "ratio": ratio, "target_day": target_day, "excess": excess, "camps": camps,
                    "uncovered": max(0.0, excess - cut_total), "unmanaged_load": cm.unmanaged_load,
                    "owner": c.owner_handle if c else None, "plan": plan, "cm": cm})
    return out


def pacing(ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle, bundle: T.FactsBundle,
           cells: Mapping[str, T.CellMetrics], ledger: T.LedgerState, *, as_of: date) -> list[T.Proposal]:
    """Nhịp chi > 1,15 × kế hoạch → đóng băng tăng + cắt về đúng nhịp (PACING_CUT) trên camp bot quản, không dưới mức
    trước autopilot; phần vượt do camp người quản → chỉ báo chủ camp (không đề xuất)."""
    out = []
    for blk in _pacing_plan(control, policy, bundle, cells, as_of):
        for x in blk["camps"]:
            b, cut = x["budget"], x["cut"]
            if cut < 0.01 * b:
                continue
            mc: T.ManagedCampaign = x["camp"]
            after = b - cut
            ev = {"pace_ratio": round(blk["ratio"], 4), "monthly_budget": blk["plan"].monthly_budget,
                  "spend_mtd": blk["cm"].spend_mtd, "target_spend_day": round(blk["target_day"], 2),
                  "excess_spend_day": round(blk["excess"], 2), "floor_pre_autopilot": x["floor"]}
            review = (as_of + timedelta(days=3)).isoformat()
            out.append(T.Proposal(
                product=ctx.code, customer_id=mc.customer_id, campaign_id=mc.campaign_id, app_id=mc.app_id,
                cell=blk["cell"], rule_id=T.RuleId.PACING_CUT, field=T.Field.DAILY_BUDGET, before=b, after=after,
                step_pct=T.step_pct(T.Field.DAILY_BUDGET, b, after), direction=T.Direction.DOWN,
                currency=control.currency, evidence=ev,
                expectation=T.Expectation(metric="spend_per_day", lo=None, hi=round(blk["target_day"], 2),
                                          eval_dates=[review], review_date=review),
                rollback_condition=T.RollbackCondition("Không tự hoàn; nhịp chi về ≤ kế hoạch thì lượt sau xét tăng lại.",
                                                       []),
                review_date=review, campaign_name=mc.name_hint or "", is_increase=False, source="pacing"))
    return out


def pacing_alerts(control: T.ControlFile, policy: T.PolicyBundle, bundle: T.FactsBundle,
                  cells: Mapping[str, T.CellMetrics], *, as_of: date) -> list[dict[str, Any]]:
    """Cảnh báo nhịp chi: {p, code, text, cell, freeze_increases, owner} — đóng băng mọi lệnh tăng của ô; phần vượt
    mà camp bot không gánh được (camp người quản / đã ở mức trước autopilot) → báo chủ camp."""
    out = []
    for blk in _pacing_plan(control, policy, bundle, cells, as_of):
        txt = (f"Ô {blk['cell']}: nhịp chi {blk['ratio']:.2f}× kế hoạch — đóng băng mọi lệnh tăng; chi/ngày cần về "
               f"{blk['target_day']:.2f}.")
        if blk["uncovered"] > 0:
            txt += (f" Phần vượt {blk['uncovered']:.2f}/ngày không cắt được trên camp bot quản (camp người quản hoặc đã ở "
                    "mức trước autopilot) — chủ camp xử lý.")
        out.append({"p": "P1" if blk["uncovered"] > 0 else "P2", "code": "PACE_OVERSPEND", "text": txt,
                    "cell": blk["cell"], "freeze_increases": True, "owner": blk["owner"],
                    "uncovered_per_day": blk["uncovered"]})
    return out


# ----------------------------------------------------------------------------- dòng sổ
def memory_updates(results: Sequence[T.WatchResult]) -> list[dict]:
    """Dòng sổ MEMORY_UPDATE (ε, sàn nhớ, bão hoà, đếm phán quyết xấu liên tiếp, tỉ lệ trúng luật)."""
    out = []
    settable = ("floor_memory", "floor_memory_until", "saturation_until", "pressure_stop_until",
                "bad_verdicts_in_row")
    for r in results:
        if not r.memory_update:
            continue
        mu = _ev(r.memory_update)
        detail: dict[str, Any] = {"set": {k: mu[k] for k in settable if k in mu}, "append": {},
                                  "verdict": mu.get("verdict")}
        if mu.get("eps") is not None:
            detail["append"]["eps_samples"] = [mu["eps"]]
        if mu.get("reverted_value"):
            detail["append"]["reverted_values"] = [mu["reverted_value"]]
        if mu.get("rule_hit"):
            detail["rule_hit"] = mu["rule_hit"]
        out.append({"event": T.LedgerEvent.MEMORY_UPDATE.value, "campaign_id": mu.get("campaign_id"),
                    "rule_id": mu.get("rule_id"), "actor": "system",
                    "note": f"Vòng học ngắn {r.action_id}: {T.WATCH_LABEL_VI.get(r.verdict.value, r.verdict.value)}",
                    "detail": detail})
    return out


def watch_entries(results: Sequence[T.WatchResult]) -> list[dict]:
    """Dòng WATCH_RESULT (+ VERIFIED khi GIỮ) cho mọi phán quyết khác CHỜ."""
    out = []
    for r in results:
        if r.verdict is T.WatchVerdict.PENDING:
            continue
        out.append({"event": T.LedgerEvent.WATCH_RESULT.value, "action_id": r.action_id, "actor": "system",
                    "note": f"Phán quyết {T.WATCH_LABEL_VI.get(r.verdict.value, r.verdict.value)} (+{r.eval_day} ngày)",
                    "detail": {"verdict": r.verdict.value, "eval_day": r.eval_day, "eps": r.eps,
                               "mcpi": _clean(r.mcpi) if r.mcpi else None, "numbers": _ev(r.numbers)}})
        if r.verdict is T.WatchVerdict.KEEP:
            out.append({"event": T.LedgerEvent.VERIFIED.value, "action_id": r.action_id, "actor": "system",
                        "state": T.ActionState.VERIFIED.value, "note": "Watch phán GIỮ"})
    return out
