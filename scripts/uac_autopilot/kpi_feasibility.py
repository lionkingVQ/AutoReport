"""kpi_feasibility — nối lõi `autopilot_core.feasibility` vào UAC Autopilot (rep_39 §6 P1–P4, LuongTD 10/11/2026).

KPI CPI người đưa nhưng thực tế không thể đạt → máy hành xử như một UA giỏi:
  P1  chấm từng ô FEASIBLE / AT_RISK / INFEASIBLE (lõi `assess_cell`, đủ cả bốn điều kiện) + đường cong chi–CPI;
  P2  sàn volume của ô: lệnh giảm volume làm volume dự phóng rơi dưới sàn → việc tay FLOOR_HOLD + cảnh báo P1, trừ khi
      CPI vượt trần chống đốt tiền (hard_max_cpi_x_kpi × KPI: vẫn dừng được nhưng T1); phanh chi-mà-0-install luôn chạy;
  P3  INFEASIBLE liên tục ≥ review_after_infeasible_days → đề xuất KPI_REVIEW (3 phương án có số); trong lúc chờ: giữ ở
      sàn, ngừng luật siết của ô. KPI DUYET = `kpi_override` trên sổ (dòng APPROVED có HMAC của chính đề xuất đó), kẹp
      ≤ kpi_override_max_x × KPI control, hết hạn cuối tháng. Máy KHÔNG BAO GIỜ tự nâng KPI;
  P4  cờ UNDERDELIVERY (pace < 0,85 liên tục ≥ 10 ngày VÀ chi thêm không mua được install dưới KPI).

Thuần trên dữ liệu đã nạp (facts / chỉ số / sổ) — không I/O, không mạng. Mọi ngưỡng đọc từ `policy.feasibility.*`
(config/uac_autopilot.json `_default.feasibility`; luật siết ở config.TIGHTEN_RULES); sàn riêng của ô ở control
`cells[].min_installs_per_day`. Không mã sản phẩm, thị trường, KPI nào trong mã.

"Bị chặn" (điều kiện 2/4 của lõi) suy từ sổ, tái lập được cho mọi ngày đã qua: trong `blocked_lookback_days` ngày
có đề xuất siết của ô đang chờ duyệt / hết hạn không ai trả lời / bị từ chối / bị guard chặn, hoặc một FLOOR_HOLD,
hoặc ô đang giữ chờ KPI_REVIEW. Chuỗi INFEASIBLE đếm lại theo từng ngày chạy (cắt dữ liệu + sổ tới ngày đó) — không
cần trạng thái mới trên sổ.
"""
from __future__ import annotations

import math
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import feasibility as FE  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

R = T.RuleId
F = T.Field
A = T.ActionState

# luật siết volume của ô (đếm bước siết; bị chặn = bước siết không chạy được)
TIGHTEN_RULES = frozenset({R.R3_REPAIR_TCPA, R.R3_REPAIR_BUDGET, R.R3_PAUSE, R.R6_PRESSURE, R.R6_PULL_TO_CAP,
                           R.R6_SLACK, R.R2_QUALITY_CUT})
# luật dừng khi ô đang giữ chờ KPI_REVIEW (chất lượng R2 không phải luật siết theo KPI — vẫn chạy, vẫn qua sàn)
HOLD_RULES = frozenset({R.R3_REPAIR_TCPA, R.R3_REPAIR_BUDGET, R.R3_PAUSE, R.R6_PRESSURE, R.R6_PULL_TO_CAP,
                        R.R6_SLACK})
SAFETY_RULES = frozenset({R.R1_BRAKE, R.INTEGRITY_BRAKE, R.PACING_CUT}) | T.ROLLBACK_RULES
_BLOCKED_STATES = frozenset({A.PENDING_APPROVAL, A.EXPIRED, A.REJECTED, A.VETOED, A.BLOCKED, A.MANUAL_OPEN})
# lệnh SIẾT bị "chặn" tính cho điều kiện 2 (phản biện v2 B): người chủ động PHỦ QUYẾT / TỪ CHỐI một lệnh cắt là quyết
# định của người ("đừng cắt"), không phải bằng chứng KPI bất khả → không tính; đề xuất của CHÍNH ngày chạy đang chờ
# duyệt chưa ai kịp trả lời → không tính.
_TIGHTEN_BLOCKED_STATES = frozenset({A.PENDING_APPROVAL, A.EXPIRED, A.BLOCKED, A.MANUAL_OPEN})
# KPI_REVIEW do phanh giá trị LTV/CAC dựng (value_guard: KPI Me/Re không khả thi) — xem lại KPI Me/Re, không phải KPI
# CPI: không giữ ô ở sàn, không tính là "bị chặn", không thành kpi_override (after = None)
VALUE_TRIGGER = "VALUE_INFEASIBLE"


def is_value_review(act: T.Action) -> bool:
    return act.proposal.rule_id is R.KPI_REVIEW and (act.proposal.evidence or {}).get("trigger") == VALUE_TRIGGER


_EXTRA_KEYS = ("baseline_days", "baseline_lookback_days", "blocked_lookback_days", "collapse_x_baseline",
               "collapse_zero_spend_days", "review_t2_max_kpi_up_pct")


# ----------------------------------------------------------------------------- tiện ích
def params(policy: T.PolicyBundle) -> dict[str, Any]:
    """Khối policy.feasibility (đủ khoá lõi + khoá của engine). Thiếu khối / thiếu khoá engine / sai kiểu →
    ConfigError (đọc lỗi = từ chối: engine báo cáo ô "không chấm được" thay vì đoán)."""
    blk = policy.get("feasibility") if policy is not None else None
    if not isinstance(blk, Mapping):
        raise T.ConfigError("Chính sách thiếu nhóm `feasibility` (config/uac_autopilot.json).")
    try:
        core = FE.params(blk)
    except ValueError as exc:
        raise T.ConfigError(f"Chính sách feasibility sai: {exc}") from exc
    out: dict[str, Any] = dict(core)
    for k in _EXTRA_KEYS:
        v = blk.get(k)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)) or float(v) < 0:
            raise T.ConfigError(f"Chính sách thiếu/sai khoá `feasibility.{k}` (nhận {v!r}).")
        out[k] = v
    return out


def _f(x: Any) -> Optional[float]:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def _d(x: Any) -> Optional[date]:
    if isinstance(x, datetime):
        return x.date()
    if isinstance(x, date):
        return x
    try:
        return date.fromisoformat(str(x)[:10])
    except (TypeError, ValueError):
        return None


def _is_duyet(r: Any) -> bool:
    try:
        return T.ApprovalVerb(getattr(r, "verb", None)) is T.ApprovalVerb.DUYET
    except (ValueError, TypeError):
        return False


def _month_of_action(act: T.Action) -> Optional[str]:
    m = T.ACTION_ID_RE.match(act.action_id or "")
    if m:
        d = m.group(2)
        return f"{d[:4]}-{d[4:6]}"
    d0 = _d(act.created_at)
    return f"{d0:%Y-%m}" if d0 else None


def cell_camps(control: T.ControlFile, cell_id: str) -> set[str]:
    return {cid for cid, c in (control.campaigns or {}).items() if c.cell == cell_id}


def _act_cell(act: T.Action, control: T.ControlFile) -> Optional[str]:
    p = act.proposal
    if p.cell:
        return str(p.cell)
    c = (control.campaigns or {}).get(str(p.campaign_id or ""))
    return c.cell if c is not None else None


def _down(field_: Any, before: Any, after: Any) -> bool:
    try:
        return T.direction_of(field_, before, after) is T.Direction.DOWN
    except (ValueError, TypeError):
        return False


# ----------------------------------------------------------------------------- KPI override (P3)
def kpi_overrides(ledger: T.LedgerState, control: T.ControlFile, month: str,
                  policy: T.PolicyBundle) -> dict[str, dict[str, Any]]:
    """ô → KPI duyệt trên sổ cho tháng `month`: đề xuất KPI_REVIEW của tháng đó có bản ghi DUYET (người đủ bậc, mã
    HMAC — approvals đã kiểm khi ghi dòng APPROVED vào chuỗi băm). Kẹp ≤ kpi_override_max_x × KPI control; KPI control
    thiếu / KPI duyệt ≤ KPI control → bỏ (override chỉ để NÂNG mục tiêu theo quyết định của người). KPI control lúc
    đề xuất (evidence.kpi_control) khác KPI control hiện tại / không ghi → HẾT hiệu lực (bất biến 12, cùng luật ASA
    feasible: người đổi KPI control giữa tháng thì mức nâng đã duyệt theo KPI cũ không còn đúng bậc). Hết tháng → hết
    hiệu lực (khoá theo tháng của mã action). Nhiều bản duyệt → bản mới nhất."""
    P = params(policy)
    out: dict[str, dict[str, Any]] = {}
    for act in sorted(ledger.actions.values(), key=lambda a: (str(a.created_at), a.action_id)):
        p = act.proposal
        if p.rule_id is not R.KPI_REVIEW or _month_of_action(act) != month:
            continue
        duyet = [r for r in act.approvals or [] if _is_duyet(r)]
        if not duyet:
            continue
        cell_id = _act_cell(act, control)
        cell = (control.cells or {}).get(cell_id or "")
        pm = cell.month_plan(month) if cell is not None else None
        kc = _f(pm.kpi_cpi) if pm is not None else None
        req = _f(p.after)
        if not cell_id or kc is None or req is None or req <= kc:
            continue
        kc_rec = _f((p.evidence or {}).get("kpi_control"))
        if kc_rec is None or abs(kc_rec - kc) > 1e-6:
            continue                       # KPI control đã đổi sau lúc duyệt (hoặc không ghi) → hết hiệu lực
        val = FE.clamp_kpi_override(req, kpi_control=kc, policy=P)
        if val is None:
            continue
        out[cell_id] = {"kpi": round(val, 6), "requested": req, "kpi_control": kc, "action_id": act.action_id,
                        "approved_by": duyet[-1].by_handle, "approved_at": duyet[-1].at, "month": month,
                        "clamped": val < req - 1e-9}
    return out


# ----------------------------------------------------------------------------- chuỗi ngày + mốc
def cell_series(bundle: T.FactsBundle, cell_id: str, camps: set[str]) -> list[tuple[date, float, float]]:
    """(ngày, chi, install) của các camp bot quản trong ô — chỉ ngày đã chín (D-2, iOS D-4)."""
    acc: dict[date, list[float]] = {}
    for d in bundle.days:
        if str(d.campaign_id) not in camps or not d.settled:
            continue
        a = acc.setdefault(d.date, [0.0, 0.0])
        a[0] += float(d.cost or 0.0)
        a[1] += float(d.installs or 0.0)
    return [(k, v[0], v[1]) for k, v in sorted(acc.items())]


def settled_end(bundle: T.FactsBundle, policy: T.PolicyBundle, camps: set[str], *, as_of: date) -> Optional[date]:
    """Ngày đã chín cuối của ô = min(ngày dữ liệu cuối của lượt kéo, as_of − độ trễ chín theo nền tảng của ô). Không
    biết ngày dữ liệu cuối của lượt kéo → None (bên gọi lùi về dòng cuối của ô)."""
    thru = bundle.data_through
    if thru is None:
        return None
    plats = {d.platform for d in bundle.days if str(d.campaign_id) in camps}
    lag_and = int(policy.get("windows.settle_lag_days", 2))
    lag_ios = int(policy.get("windows.settle_lag_days_ios", 4))
    # có iOS / nền tảng không rõ → trễ dài (an toàn, cùng luật facts.settled)
    lag = lag_ios if (not plats or T.Platform.IOS in plats or None in plats) else lag_and
    return min(thru, as_of - timedelta(days=lag))


def fill_missing_days(series: Sequence[tuple[date, float, float]], end: date) -> list[tuple[date, float, float]]:
    """Chuỗi ngày liên tục từ dòng đầu tới `end`: ngày vắng dòng = (chi 0, install 0). Dòng sau `end` bị bỏ; `end`
    trước dòng cuối (không xảy ra với ngày đã chín) → giữ nguyên chuỗi."""
    if not series:
        return []
    if end < series[-1][0]:
        return list(series)
    have = {r[0]: r for r in series}
    out: list[tuple[date, float, float]] = []
    d = series[0][0]
    while d <= end:
        out.append(have.get(d, (d, 0.0, 0.0)))
        d += timedelta(days=1)
    return out


def _reducing_changes(ledger: T.LedgerState, camps: set[str]) -> list[T.ChangeRecord]:
    out = []
    for c in ledger.changes:
        if c.campaign_id not in camps or c.actor_kind != "bot" or c.is_rollback:
            continue
        try:
            if R(c.rule_id) not in TIGHTEN_RULES:
                continue
        except (ValueError, TypeError):
            continue
        if not _down(c.field, c.before, c.after):
            continue
        st = ledger.actions.get(c.action_id or "")
        if st is not None and st.state not in T.APPLIED_STATES | {A.VERIFIED, A.ROLLED_BACK}:
            continue
        out.append(c)
    return sorted(out, key=lambda c: str(c.ts))


def baseline(series: Sequence[tuple[date, float, float]], ledger: T.LedgerState, camps: set[str], *,
             run_day: date, lag_days: int, P: Mapping[str, Any]) -> dict[str, Any]:
    """Volume mốc (install/ngày): trung bình baseline_days ngày dữ liệu TRƯỚC lần siết đầu tiên của bot trong
    baseline_lookback_days ngày; chưa có lần siết → baseline_days ngày dữ liệu gần nhất. Không có dữ liệu → None."""
    look = int(P["baseline_lookback_days"])
    days = int(P["baseline_days"])
    first = None
    for c in _reducing_changes(ledger, camps):
        d = _d(c.ts)
        if d is not None and run_day - timedelta(days=look) <= d <= run_day:
            first = d
            break
    if first is not None:
        end = first - timedelta(days=lag_days + 1)
        basis = "truoc_lan_siet"
    else:
        end = series[-1][0] if series else None
        basis = "gan_nhat"
    if end is None:
        return {"ipd": None, "basis": None, "start": None, "end": None}
    start = end - timedelta(days=days - 1)
    rows = [r for r in series if start <= r[0] <= end]
    if not rows:
        return {"ipd": None, "basis": basis, "start": start.isoformat(), "end": end.isoformat()}
    ipd = sum(r[2] for r in rows) / len(rows)
    return {"ipd": ipd, "basis": basis, "start": rows[0][0].isoformat(), "end": rows[-1][0].isoformat(),
            "days": len(rows), "first_tighten": first.isoformat() if first else None}


def steps_and_blocked(ledger: T.LedgerState, control: T.ControlFile, cell_id: str, camps: set[str], *,
                      run_day: date, P: Mapping[str, Any]) -> tuple[int, bool, list[str], bool]:
    # (phản biện v2 B) phần tử thứ tư = chặn CẤU TRÚC (sàn volume giữ lệnh / ô giữ chờ xem lại KPI): chỉ nó mới thay
    # được điều kiện 4 (volume ròng giảm) của lõi; lệnh siết người chưa trả lời chỉ thay điều kiện 2.
    """(số bước siết đã áp trong lookback_days, bị chặn?, lý do) tính TỚI ngày chạy `run_day` (dùng cho cả ngày cũ)."""
    look = int(P["lookback_days"])
    steps = 0
    for c in _reducing_changes(ledger, camps):
        d = _d(c.ts)
        if d is not None and run_day - timedelta(days=look) < d <= run_day:
            steps += 1
    blk_days = int(P["blocked_lookback_days"])
    why: list[str] = []
    capped = False
    for act in ledger.actions.values():
        p = act.proposal
        d = _d(act.created_at)
        if d is None or not (run_day - timedelta(days=blk_days) < d <= run_day):
            continue
        if _act_cell(act, control) != cell_id and str(p.campaign_id or "") not in camps:
            continue
        rule = p.rule_id
        if rule is R.FLOOR_HOLD:
            capped = True
            why.append(f"{act.action_id}: sàn volume giữ lệnh {(p.evidence or {}).get('held_rule') or 'giảm'}")
        elif rule is R.KPI_REVIEW and not is_value_review(act) and \
                act.state in _BLOCKED_STATES | {A.APPROVED, A.PENDING_APPROVAL}:
            if not any(_is_duyet(r) for r in act.approvals or []):
                capped = True
                why.append(f"{act.action_id}: ô giữ ở sàn chờ xem lại KPI")
        elif (rule in TIGHTEN_RULES and p.field is not None and act.state in _TIGHTEN_BLOCKED_STATES
              and not (act.state is A.PENDING_APPROVAL and d >= run_day)
              and _down(p.field, p.before, p.after)):
            why.append(f"{act.action_id}: {rule.value} {act.state.value}")
    return steps, bool(why), sorted(set(why))[:5], capped


def _exclusions(cell_id: str, decl: Optional[T.Cell], metrics: Mapping[str, T.CampaignMetrics], camps: set[str],
                freeze: Sequence[T.FreezeWindow], integrity: Optional[T.IntegrityResult], day: date,
                today: bool) -> list[str]:
    out: list[str] = []
    market = decl.market if decl is not None else cell_id.split("|")[0]
    for w in freeze or []:
        if w.start <= day <= w.end and w.scope in ("ALL", cell_id, market):
            out.append("seasonal_freeze")
            break
    if today:
        sp = {cid: float(m.spend7 or 0.0) for cid, m in metrics.items() if cid in camps}
        tot = sum(sp.values())
        learn = sum(v for cid, v in sp.items() if metrics[cid].learning)
        if tot > 0 and learn / tot >= 0.5:
            out.append("learning")
        if integrity is not None and not integrity.passed:
            out.append("integrity_gate")
    return out


def _change_days(bundle: T.FactsBundle, camps: set[str]) -> list[date]:
    out = set()
    for c in bundle.timeline or []:
        if c.campaign_id in camps and str(c.field) in (F.TARGET_CPA.value, F.DAILY_BUDGET.value, F.STATUS.value):
            d = _d(c.ts)
            if d is not None:
                out.add(d)
    return sorted(out)


def _trailing_zero(series: Sequence[tuple[date, float, float]]) -> int:
    n = 0
    for r in reversed(series):
        if r[1] > 0:
            break
        n += 1
    return n


# ----------------------------------------------------------------------------- chấm ô
def assess_cell(cell_id: str, *, control: T.ControlFile, policy: T.PolicyBundle, bundle: T.FactsBundle,
                cellm: T.CellMetrics, metrics: Mapping[str, T.CampaignMetrics], ledger: T.LedgerState,
                integrity: Optional[T.IntegrityResult], freeze: Sequence[T.FreezeWindow], as_of: date,
                override: Optional[Mapping[str, Any]] = None) -> dict[str, Any]:
    """Một ô → dict JSON được (không inf/NaN). Ô không hợp lệ / thiếu KPI → {"state": None, "reason": …}."""
    P = params(policy)
    kpi = _f(cellm.kpi_cpi)
    if not cellm.valid or not kpi or kpi <= 0:
        return {"state": None, "reason": "ô không hợp lệ hoặc thiếu KPI tháng — không chấm khả thi"}
    decl = (control.cells or {}).get(cell_id)
    camps = cell_camps(control, cell_id)
    series = cell_series(bundle, cell_id, camps)
    # phản biện v2 (B): Google KHÔNG trả dòng cho ngày camp không hiển thị → mốc là ngày ĐÃ CHÍN cuối của dữ liệu kéo
    # về (không phải dòng cuối của ô); ngày vắng dòng = chi 0 / install 0 (đúng ca sụp thật: Google ngừng phân phối)
    if series:
        series = fill_missing_days(series, settled_end(bundle, policy, camps, as_of=as_of) or series[-1][0])
    if not series:
        return {"state": None, "reason": "chưa có ngày dữ liệu đã chín của ô"}
    end = series[-1][0]
    lag = max(0, (as_of - end).days)
    base = baseline(series, ledger, camps, run_day=as_of, lag_days=lag, P=P)
    floor_ov = decl.min_installs_per_day if decl is not None else None
    floor = FE.volume_floor(baseline_ipd=base["ipd"], policy=P, min_installs_per_day=floor_ov)
    nv = int(P["net_volume_window_days"])
    last = [r for r in series if r[0] > end - timedelta(days=nv)]
    ipd7 = sum(r[2] for r in last) / nv
    spend7 = sum(r[1] for r in last) / nv

    # trạng thái hôm nay + chuỗi INFEASIBLE theo từng ngày chạy (tái lập từ dữ liệu + sổ)
    need = int(P["review_after_infeasible_days"])
    history: list[tuple[date, str]] = []
    today_res: dict[str, Any] = {}
    for k in range(need + 1):
        run_day = as_of - timedelta(days=k)
        steps, blocked, why, capped = steps_and_blocked(ledger, control, cell_id, camps, run_day=run_day, P=P)
        excl = _exclusions(cell_id, decl, metrics, camps, freeze, integrity, run_day, today=(k == 0))
        try:
            res = FE.assess_cell(series, kpi=kpi, tighten_steps=steps, blocked=blocked, baseline_ipd=base["ipd"],
                                 exclusions=excl, policy=P, as_of=end - timedelta(days=k), volume_capped=capped)
        except ValueError as exc:
            return {"state": None, "reason": f"không chấm được: {exc}"}
        if k == 0:
            today_res = dict(res, blocked_why=why, exclusions=excl)
        history.append((end - timedelta(days=k), res["state"]))
        if res["state"] != FE.INFEASIBLE:
            break
    streak = FE.infeasible_streak(history)
    review_due = streak >= need

    # đường cong chi–CPI từ các đoạn giữa những lần đổi cài đặt
    pts = FE.points_from_segments(series, _change_days(bundle, camps), policy=P)
    curve = FE.fit_curve(pts, policy=P)
    win = today_res.get("window") or {}
    cpi_now = _f(win.get("cpi"))
    dim = int(cellm.days_in_month or 30)
    mb = _f(cellm.monthly_budget)
    # trần tháng HIỆU LỰC (× hệ số LTV/CAC k_m của value_guard, như phong bì + nhịp volume ở stats.cell_metrics): máy
    # cắt chi vì LTV/CAC kém thì không được tự coi đó là "thiếu tiêu" rồi đề xuất nâng KPI (phản biện v2)
    mb_eff = _f(getattr(cellm, "monthly_budget_eff", None)) or mb
    plan_ipd = (mb_eff / kpi / dim) if mb_eff else None
    plan_spend = (mb_eff / dim) if mb_eff else None

    # P4 — thiếu tiêu ở KPI
    pace_rows = [(r[0], r[1] / plan_spend) for r in series if plan_spend] if plan_spend else []
    mlo = [float(m.mcpi.lo80) for cid, m in metrics.items()
           if cid in camps and m.mcpi is not None and m.mcpi.usable and m.mcpi.lo80 is not None]
    scale_blocked = any(m.mcpi is not None and (not m.mcpi.usable or (m.mcpi.lo80 is not None and m.mcpi.lo80 > kpi))
                        for cid, m in metrics.items() if cid in camps)
    under = FE.underdelivery(pace_rows, kpi=kpi, mcpi_lo80=min(mlo) if mlo else None, scale_blocked=scale_blocked,
                             curve=curve, spend_pd_now=spend7 or None, plan_daily_spend=plan_spend, policy=P)
    state = today_res.get("state")
    if state == FE.INFEASIBLE:
        under = dict(under, flag=False, code=None, suppressed="INFEASIBLE")

    options = None
    if (review_due or under.get("flag")) and plan_ipd:
        remaining = max(0, dim - int(cellm.days_elapsed or 0))
        try:
            options = FE.kpi_review_options(kpi=kpi, volume_plan_ipd=plan_ipd, curve=curve,
                                            kpi_control=_f(cellm.kpi_control) or kpi, cpi_now=cpi_now,
                                            ipd_now=ipd7 or None, monthly_budget=mb, days_in_month=dim,
                                            spend_mtd=float(cellm.spend_mtd or 0.0), days_left=remaining, policy=P)
        except ValueError as exc:
            options = {"error": str(exc)}

    # giữ ở sàn: đến hạn xem lại, hoặc KPI_REVIEW đang chờ. Người đã TỪ CHỐI trong tháng = phương án (b) "giữ KPI, chấp
    # nhận volume": KHÔNG giữ — luật siết của ô chạy lại về KPI (phản biện v2 F2: giữ ở sàn tới hết tháng nghĩa là để
    # máy chi ở CPI giữa 1,2× và trần chống đốt tiền suốt tháng, ngược ý "giữ KPI").
    month = f"{as_of:%Y-%m}"
    pend = rej = None
    answered: list[str] = []
    for act in ledger.actions.values():
        if act.proposal.rule_id is not R.KPI_REVIEW or _act_cell(act, control) != cell_id or is_value_review(act):
            continue
        if _month_of_action(act) != month:
            continue
        if act.state is A.PENDING_APPROVAL:
            pend = act.action_id
        if act.state is A.REJECTED:
            rej = act.action_id
        if act.state is A.REJECTED or any(_is_duyet(r) for r in act.approvals or []):
            answered.append(act.action_id)
    hold, hold_why = False, ""
    if rej and not pend:
        hold_why = (f"người đã TỪ CHỐI nâng KPI ({rej}) — giữ KPI, chấp nhận volume thấp: luật siết của ô chạy lại "
                    "về KPI, không hỏi lại trong tháng")
    elif review_due:
        hold, hold_why = True, f"KPI không khả thi {streak} ngày liên tục — giữ ở sàn, chờ người xem lại KPI"
    elif pend:
        hold, hold_why = True, f"đang chờ duyệt xem lại KPI ({pend}) — giữ ở sàn, ngừng siết"

    zero = _trailing_zero(series)
    ratio = (ipd7 / base["ipd"]) if base["ipd"] else None
    collapse_why = []
    if ratio is not None and ratio < float(P["collapse_x_baseline"]):
        collapse_why.append("volume_below_baseline")
    if zero >= int(P["collapse_zero_spend_days"]):
        collapse_why.append("zero_spend")
    out = {
        "state": state, "raw_state": today_res.get("raw_state"), "label_vi": today_res.get("label_vi"),
        "kpi": kpi, "kpi_control": _f(cellm.kpi_control) or kpi, "kpi_override": dict(override) if override else None,
        "conditions": today_res.get("conditions"), "reasons": today_res.get("reasons"),
        "exclusions": today_res.get("exclusions"), "tighten_steps": today_res.get("tighten_steps"),
        "blocked": today_res.get("blocked"), "blocked_why": today_res.get("blocked_why"),
        "cpi14": win.get("cpi"), "cpi14_lo80": win.get("cpi_lo80"), "cpi14_hi80": win.get("cpi_hi80"),
        "cpi_x_kpi": today_res.get("cpi_x_kpi"), "net_volume_ratio": today_res.get("net_volume_ratio"),
        "streak_days": streak, "review_due": review_due, "data_end": end.isoformat(),
        "baseline": base, "baseline_ipd": base["ipd"], "floor_ipd": floor,
        "floor_source": "control" if floor_ov else "policy", "ipd7": ipd7, "spend_pd7": spend7,
        "volume_ratio": ratio, "zero_spend_days": zero, "collapse": bool(collapse_why), "collapse_why": collapse_why,
        "hard_max_cpi": float(P["hard_max_cpi_x_kpi"]) * kpi, "plan_ipd": plan_ipd, "plan_spend_pd": plan_spend,
        "curve": curve.to_dict(), "underdelivery": under, "options": options,
        "hold": hold, "hold_why": hold_why, "review_pending": pend, "review_rejected": rej,
        "review_answered": sorted(answered),
    }
    return FE.clean(out)


def assess_all(*, control: T.ControlFile, policy: T.PolicyBundle, bundle: T.FactsBundle,
               cells: Mapping[str, T.CellMetrics], metrics: Mapping[str, T.CampaignMetrics], ledger: T.LedgerState,
               integrity: Optional[T.IntegrityResult], freeze: Sequence[T.FreezeWindow], as_of: date,
               overrides: Optional[Mapping[str, Mapping[str, Any]]] = None) -> dict[str, dict[str, Any]]:
    out = {}
    for cell_id in sorted(cells):
        cm = cells[cell_id]
        try:
            out[cell_id] = assess_cell(cell_id, control=control, policy=policy, bundle=bundle, cellm=cm,
                                       metrics=metrics, ledger=ledger, integrity=integrity, freeze=freeze,
                                       as_of=as_of, override=(overrides or {}).get(cell_id))
        except T.ConfigError:
            raise
        except Exception as exc:  # noqa: BLE001 — một ô hỏng không làm hỏng lượt (ô đó coi như không chấm được)
            out[cell_id] = {"state": None, "reason": f"không chấm được: {type(exc).__name__}: {exc}"}
        cm.feasibility = out[cell_id]
    return out


# ----------------------------------------------------------------------------- sàn volume cho một lệnh (P2)
def volume_factor(prop: T.Proposal, m: Optional[T.CampaignMetrics], eps: float) -> Optional[float]:
    """Hệ số volume ước tính của camp sau lệnh (1 = không đổi). Tắt camp → 0; hạ tCPA x → (1+x)^ε (volume ∝ tCPA^ε —
    cùng giả định với policy._tcpa_up); cắt ngân sách dưới chi thực → ngân sách mới ÷ chi TB 7 ngày."""
    if prop.field is None:
        return None
    f = F(prop.field)
    if f is F.STATUS:
        return 0.0 if str(prop.after).upper() == "PAUSED" else None
    b, a = _f(prop.before), _f(prop.after)
    if b is None or a is None or b <= 0 or a >= b:
        return None
    if f is F.TARGET_CPA:
        return max(0.0, (a / b) ** max(0.0, float(eps)))
    spend = _f(m.spend_avg7) if m is not None else None
    if not spend or spend <= 0:
        return None
    return min(1.0, a / spend)


def floor_gate(prop: T.Proposal, cellm: Optional[T.CellMetrics], m: Optional[T.CampaignMetrics], *,
               policy: T.PolicyBundle, eps: float) -> Optional[dict[str, Any]]:
    """Phán quyết sàn volume cho MỘT lệnh giảm volume (None = không áp: không phải lệnh giảm / ô chưa chấm).
    Kết quả = FE.floor_check + {camp_ipd, factor, removed_ipd}. CPI xét trần chống đốt tiền = CPI14 của camp (lệnh tắt
    một camp đốt tiền vẫn dừng được), thiếu thì CPI14 của ô."""
    if prop.rule_id in SAFETY_RULES or prop.direction is not T.Direction.DOWN:
        return None
    fz = (cellm.feasibility if cellm is not None else None) or {}
    if not fz or fz.get("state") is None or fz.get("floor_ipd") is None:
        return None
    fac = volume_factor(prop, m, eps)
    if fac is None or fac >= 1.0:
        return None
    camp_ipd = float(m.installs_per_day or 0.0) if m is not None else 0.0
    removed = camp_ipd * (1.0 - fac)
    proj = FE.project_volume(_f(fz.get("ipd7")), removed_ipd=removed)
    cpi = (m.cpi14.value if m is not None and m.cpi14 is not None else None) or _f(fz.get("cpi14"))
    kpi = _f(fz.get("kpi")) or _f(cellm.kpi_cpi if cellm is not None else None)
    if not kpi:
        return None
    res = FE.floor_check(projected_ipd=proj, floor_ipd=_f(fz.get("floor_ipd")), cpi=cpi, kpi=kpi,
                         policy=params(policy))
    return dict(res, camp_ipd=camp_ipd, factor=fac, removed_ipd=removed, cell_ipd7=_f(fz.get("ipd7")))


def review_tier(evidence: Mapping[str, Any], policy: T.PolicyBundle) -> tuple[T.ActionClass, str]:
    """Bậc duyệt của KPI_REVIEW: nâng KPI ≤ review_t2_max_kpi_up_pct → T2, cao hơn → T3; không có phương án nâng
    (chỉ (b)/(c)) → T2. Đọc lỗi → T3 (phía thận trọng)."""
    try:
        lim = float(params(policy)["review_t2_max_kpi_up_pct"])
    except T.ConfigError:
        return T.ActionClass.T3, "không đọc được ngưỡng bậc duyệt KPI_REVIEW"
    up = _f((evidence or {}).get("kpi_up_pct"))
    # phản biện v2 (B): mức nâng LUỸ KẾ so với KPI control (KPI hiện hành có thể đã là kpi_override) — lấy mức lớn hơn
    nk, kc = _f((evidence or {}).get("new_kpi")), _f((evidence or {}).get("kpi_control"))
    up_c = _f((evidence or {}).get("kpi_up_pct_vs_control"))
    if up_c is None and nk is not None and kc:
        up_c = (nk / kc - 1.0) * 100.0
    if up is not None and up_c is not None:
        up = max(up, up_c)
    elif up is None and up_c is not None:
        up = up_c
    if (evidence or {}).get("trigger") == VALUE_TRIGGER:
        return T.ActionClass.T3, "xem lại KPI Me/Re (KPI nào thắng khi Me/Re và volume mâu thuẫn — cấp T3)"
    if (evidence or {}).get("new_kpi") is None:
        return T.ActionClass.T2, "xem lại KPI (không có phương án nâng KPI)"
    if up is None:
        return T.ActionClass.T3, "không đọc được % nâng KPI"
    return (T.ActionClass.T2 if up <= lim + 1e-9 else T.ActionClass.T3,
            f"đề xuất nâng KPI +{up:.1f}% (T2 tới +{lim:g}%)")


def collapse_cells(cells: Mapping[str, T.CellMetrics]) -> list[str]:
    return sorted(c for c, cm in cells.items() if (cm.feasibility or {}).get("collapse"))


def infeasible_cells(cells: Mapping[str, T.CellMetrics]) -> list[str]:
    return sorted(c for c, cm in cells.items() if (cm.feasibility or {}).get("state") == FE.INFEASIBLE)
