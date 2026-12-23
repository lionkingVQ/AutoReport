"""policy — chế độ ô + luật R0–R9 (§3.4 của plan). Chủ: decide.

Hợp đồng: contract.md §4.8. Thuần, tất định, không I/O. Mỗi camp tối đa 1 đề xuất ghi/lượt (trừ cặp R8),
gặp luật đầu tiên khớp thì dừng; không đụng đòn bẩy khi camp còn cửa sổ theo dõi mở (trừ phanh và hoàn).
Mọi Proposal mang: rule_id, evidence (số của engine), expectation, review_date, rollback_condition.
`after` là giá trị CHƯA làm tròn — guards.round_safe (G26) làm tròn về phía an toàn rồi kiểm lại. Ngoại lệ:
khi một trần (trần cứng của writer, trần AUTO 0,90 × KPI) đang chặn, `after` được đặt sẵn lên lưới làm tròn
về phía bên trong trần, để làm tròn ở G26 không đẩy nó vượt trần.
Bất biến: không bao giờ đề xuất tCPA ≥ KPI ở luật AUTO (trần AUTO = value.auto_tcpa_cap_x_kpi × KPI).

Mọi ngưỡng đọc từ PolicyBundle (config/uac_autopilot.json đã gộp); trần cứng đọc từ hằng số writer qua
classify.hard_caps(). Vòng học ngắn (§9b): bộ nhớ camp `LedgerState.memory[cid]` (ε, sàn nhớ, bão hoà, ngừng
ép, mức từng bị HOÀN, tỉ lệ trúng luật) là prior cho R5 (mCPI kỳ vọng) và R6 (cỡ bước, ngừng thang).

Ngân sách v3 (SPEC v3 §B.3, luật của LuongTD 11/11/2026; hàm thuần ở autopilot_core.budget_ladder, khối `scale_v3` /
`scale_v3_down`): R4_SCALE_BUDGET / R4_SCALE_BEYOND / R4_SCALE_PROPOSE (thay logic, giữ RuleId) và R4_BUDGET_DOWN mới.
- A "hết ngân sách": chạm ≥ 4/7 ngày (≥ 5 ngày có dữ liệu) | U7 ≥ 0,90 | BUDGET_CONSTRAINED + ≥ 2 ngày chạm — CHỈ đếm
  ngày SAU lần đổi ngân sách gần nhất (bất kể ai đổi); bước tăng 14 ngày qua mà chi ăn < 30% phần tăng → không tăng.
- B: CPI7 < tCPA, CPI7 ≤ KPI, CPI14 ≤ KPI. Cổng tiền lệ CPI biên (stats.precedent_*) chặn AUTO → T1
  (`evidence.precedent_block`). +10% (XANH hoặc MẤT DỮ LIỆU) / +20% (A mạnh, hi80 ≤ KPI, CPI14 ≤ 0,90 KPI, XANH, không
  bão hoà, thang trước GIỮ). Nhịp 3 / 7 ngày; thang ≤ +30% so mốc = min(trước bước đầu, ngân sách thấp nhất 28 ngày);
  luỹ kế 28 ngày (`evidence.cum28_x`) > × 1,5 → T1, > × 2,0 → không đề xuất; điểm bão hoà (sau hoàn thang, hoặc khởi
  tạo từ lịch sử) chỉ vượt qua R4_SCALE_PROPOSE (T1). R5B_VOLUME_BUDGET không còn sinh. Phán quyết thang ở watch.py.
- Thứ tự trong một camp: R1 → R2 → R3 → R4_BUDGET_DOWN → R4 tăng → R5 → R5b (chỉ tCPA) → R6; một lệnh / camp / lượt.
- Test đang mở (§D.5, testing_uac): R3–R6 không đụng camp test, không lệnh tăng nào; R8 tắt ở ô cha có test mở; phong
  bì ngày ô cha trừ phần giữ chỗ (stats.apply_test_reserve). Không đọc được trạng thái test → chỉ giảm / phanh.
"""
from __future__ import annotations

import math
import statistics
import sys
from dataclasses import dataclass, field as dc_field, replace as dc_replace
from datetime import date, datetime, time as dtime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from autopilot_core import budget_ladder as BL  # noqa: E402 — lõi ngân sách v3 dùng chung (không import engine)
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import classify as C  # noqa: E402
from uac_autopilot import diagnose as D  # noqa: E402
from uac_autopilot import kpi_feasibility as KF  # noqa: E402
from uac_autopilot import core_text as _CT  # noqa: E402
from uac_autopilot import stats as S  # noqa: E402

F = T.Field
R = T.RuleId
_EPS = 1e-9
PRESSURE_RULES = frozenset({R.R6_PRESSURE, R.R6_PULL_TO_CAP, R.R6_SLACK})
BRAKE_RULES = frozenset({R.R1_BRAKE, R.INTEGRITY_BRAKE})
R5_RULES = frozenset({R.R5_SCALE_BID, R.R5B_VOLUME_TCPA})
# Thang ngân sách v3 (§B.3): bước tăng của các luật này nối thành thang; cùng R4_BUDGET_DOWN theo nhịp 3 / 7 ngày của
# luật (spacing_ok) thay cho cooldown ngân sách 7 ngày (§B.3.6 — cooldown vẫn áp sau lần hoàn).
LADDER_RULES = frozenset({R.R4_SCALE_BUDGET, R.R4_SCALE_BEYOND, R.R4_SCALE_PROPOSE})
BUDGET_V3_RULES = LADDER_RULES | {R.R4_BUDGET_DOWN}
# §D.5: luật số không đụng camp test đang mở (R3, R4, R5, R5b, R6 — mọi RuleId mang các tiền tố này)
TEST_FROZEN_PREFIXES = ("R3", "R4", "R5", "R6")
# Cửa sổ đếm số lần đổi tCPA — gắn với tên khoá anti_oscillation.max_tcpa_changes_14d.
_TCPA_CHANGES_WINDOW_DAYS = 14


# ----------------------------------------------------------------------------- tiện ích chung
def _P(policy: T.PolicyBundle, dotted: str) -> Any:
    v = policy.get(dotted)
    if v is None:
        raise T.ConfigError(f"Chính sách thiếu khoá `{dotted}` (config/uac_autopilot.json).")
    return v


def _f(x: Any) -> Optional[float]:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(v) else v


def _r(x: Optional[float], nd: int = 4) -> Optional[float]:
    return None if x is None else round(float(x), nd)


def _d(x: Any) -> Optional[date]:
    if x is None or x == "":
        return None
    if isinstance(x, datetime):
        return x.date()
    if isinstance(x, date):
        return x
    try:
        return datetime.fromisoformat(str(x)).date()
    except (TypeError, ValueError):
        try:
            return date.fromisoformat(str(x)[:10])
        except (TypeError, ValueError):
            return None


def _active_until(x: Any, as_of: date) -> bool:
    d = _d(x)
    return d is not None and d >= as_of


def _call(fn: Callable[[], Any], fallback: Callable[[], Any]) -> Any:
    """Gọi hàm hợp đồng của nhóm khác; khi nhóm đó chưa nối (NotImplementedError) dùng bản tại chỗ."""
    try:
        return fn()
    except NotImplementedError:
        return fallback()


def _direction_allowed_local(v: Optional[T.QualityVerdict], direction: T.Direction, *, is_pressure: bool,
                             is_rollback_down: bool = False) -> bool:
    """Bảng §4 của plan (bản tại chỗ, dùng khi quality.direction_allowed chưa nối)."""
    up = direction is T.Direction.UP
    if v is None:
        return (not up and not is_pressure) or is_rollback_down
    s = v.state
    if s is T.QualityState.GREEN or s is T.QualityState.NOT_MEASURED:
        return True
    if s is T.QualityState.AMBER:
        return not up
    if s is T.QualityState.RED:
        if v.cause is T.QualityCause.TRAFFIC_QUALITY:
            return not up and not is_pressure
        return not up
    return (not up and not is_pressure) or is_rollback_down


def direction_allowed(v: Optional[T.QualityVerdict], direction: T.Direction, *, is_pressure: bool,
                      is_rollback_down: bool = False) -> bool:
    from uac_autopilot import quality as Q
    return _call(lambda: Q.direction_allowed(v, direction, is_pressure=is_pressure,
                                             is_rollback_down=is_rollback_down),
                 lambda: _direction_allowed_local(v, direction, is_pressure=is_pressure,
                                                  is_rollback_down=is_rollback_down))


def expected_mcpi_tcpa(cpi_now: float, x: float, eps: float) -> Optional[float]:
    """mCPI kỳ vọng khi tCPA +x: CPI·[(1+x)(1+εx) − 1]/(εx) (plan §3.4 R5)."""
    from uac_autopilot import stats as S

    def local() -> Optional[float]:
        if x <= 0 or eps <= 0:
            return None
        return cpi_now * ((1.0 + x) * (1.0 + eps * x) - 1.0) / (eps * x)
    try:
        return S.expected_mcpi_tcpa(cpi_now, x, eps)
    except NotImplementedError:
        return local()
    except (ZeroDivisionError, ValueError):
        return None


def month_plan(control: T.ControlFile, cell: str, month: str) -> Optional[T.PlanMonth]:
    from uac_autopilot import config as CF

    def local() -> Optional[T.PlanMonth]:
        c = control.cells.get(cell)
        return c.month_plan(month) if c else None
    try:
        return CF.month_plan(control, cell, month)
    except NotImplementedError:
        return local()
    except T.ConfigError:
        return None


# ----------------------------------------------------------------------------- làm tròn + trần cứng
def _grid(policy: T.PolicyBundle, currency: str, field_: F) -> list[tuple[Optional[float], float]]:
    from uac_autopilot import config as CF

    def local() -> list[tuple[Optional[float], float]]:
        tbl = (policy.get("rounding") or {}).get(currency) or {}
        rows = tbl.get(field_.value) or []
        return [(None if r[0] is None else float(r[0]), float(r[1])) for r in rows]
    try:
        return list(CF.rounding_steps(policy, currency, field_))
    except NotImplementedError:
        return local()
    except T.ConfigError:
        return []


def _step_for(value: float, grid: Sequence[tuple[Optional[float], float]]) -> Optional[float]:
    for upper, step in grid:
        if upper is None or value < upper:
            return step
    return grid[-1][1] if grid else None


def snap(value: float, grid: Sequence[tuple[Optional[float], float]], how: str) -> float:
    """Đặt `value` lên lưới làm tròn: how = 'down' | 'up'. Lưới rỗng → giữ nguyên."""
    st = _step_for(value, grid)
    if not st:
        return value
    q = value / st
    n = math.floor(q + 1e-9) if how == "down" else math.ceil(q - 1e-9)
    return round(n * st, 10)


def fit_hard(before: float, after: float, field_: F, *, policy: T.PolicyBundle, currency: str,
             kpi: Optional[float] = None) -> tuple[Optional[float], bool]:
    """Kẹp `after` trong trần cứng của writer (bước ≤ MAX_*_STEP; tCPA ≤ MAX_TCPA_KPI_RATIO × KPI) sao cho làm tròn
    theo tiền tệ ở cả hai chiều vẫn trong trần. Trả (after, đã_kẹp). Không thể (lưới thô hơn dải) → (None, True)."""
    caps = C.hard_caps()
    step = caps["tcpa_step"] if field_ is F.TARGET_CPA else caps["budget_step"]
    lo, hi = before * (1.0 - step), before * (1.0 + step)
    if field_ is F.TARGET_CPA and kpi:
        hi = min(hi, caps["tcpa_kpi_ratio"] * kpi)
    a = min(max(after, lo), hi)
    clamped = abs(a - after) > _EPS
    grid = _grid(policy, currency, field_)
    if grid:
        down, up = snap(a, grid, "down"), snap(a, grid, "up")
        if up > hi + _EPS or down < lo - _EPS:
            # một chiều làm tròn ra khỏi dải → đặt sẵn lên lưới phía trong
            cand = [v for v in (down, up) if lo - _EPS <= v <= hi + _EPS]
            if not cand:
                return None, True
            a = min(cand, key=lambda v: abs(v - after))
            clamped = True
    return a, clamped


# ----------------------------------------------------------------------------- chế độ ô + sàn
def cell_regime(cell: T.CellMetrics, prev: Optional[T.CellRegime], policy: T.PolicyBundle) -> T.CellRegime:
    """B < 0,85 SCALE · B ≥ 0,95 CPI_DOWN · còn lại NEUTRAL; dải trễ regime.hysteresis quanh ngưỡng so với `prev`;
    REPAIR đè lên mọi chế độ khi CPI7_lo80 của ô > KPI. Ủy cho stats.regime (MỘT cài đặt): dải trễ cả khi vào lẫn
    ra; phong bì ngày = 0 (đã chi chạm trần tháng, B None) → CPI_DOWN."""
    from uac_autopilot import stats as S
    kpi = _f(cell.kpi_cpi)
    if cell.valid and kpi and cell.cpi7_lo80 is not None and cell.cpi7_lo80 > kpi:
        return T.CellRegime.REPAIR
    if not cell.valid:
        return T.CellRegime.NEUTRAL
    return S.regime(_f(cell.b_ratio), prev, envelope=cell.envelope_day,
                    scale_below=float(_P(policy, "regime.scale_below_b")),
                    cpi_down_from=float(_P(policy, "regime.cpi_down_from_b")),
                    hysteresis=float(_P(policy, "regime.hysteresis")))


def tcpa_floor(cell: T.Cell, plan: T.PlanMonth, campaign: T.ManagedCampaign,
               memory: Optional[T.CampaignMemory], policy: T.PolicyBundle, *,
               as_of: Optional[date] = None) -> float:
    """Sàn = max(sàn ô, 0,5 × KPI, 0,8 × CPI trước autopilot, sàn nhớ còn hạn). Neo vào KPI, không neo CPI28 đang
    trôi. `as_of` (tuỳ chọn) để bỏ sàn nhớ đã hết hạn; thiếu → sàn nhớ luôn tính (phía an toàn)."""
    kpi = float(plan.kpi_cpi)
    terms = [float(_P(policy, "pressure.floor_x_kpi")) * kpi]
    if _f(cell.tcpa_floor):
        terms.append(float(cell.tcpa_floor))
    pre = _f((campaign.pre_autopilot or {}).get("cpi28")) or _f(cell.pre_autopilot_cpi)
    if pre:
        terms.append(float(_P(policy, "pressure.floor_x_pre_autopilot_cpi")) * pre)
    if memory is not None and _f(memory.floor_memory):
        if as_of is None or memory.floor_memory_until is None or _active_until(memory.floor_memory_until, as_of):
            terms.append(float(memory.floor_memory))
    return max(terms)


# ----------------------------------------------------------------------------- R0 + hạn chế suy từ sổ
@dataclass
class FreezeInfo:
    """Hạn chế của một camp trong lượt này (R0 + trạng thái sổ)."""
    reasons: list[str] = dc_field(default_factory=list)
    full: bool = False                                  # không làm gì (kể cả phanh)
    down_only: bool = False                             # chỉ giảm/phanh/hoàn chiều giảm; không ép giá
    lever_block: dict[str, str] = dc_field(default_factory=dict)   # field → lý do (tuyệt đối, kể cả phanh)
    cooldown: dict[str, str] = dc_field(default_factory=dict)      # field → lý do (phanh + hoàn được bỏ qua)
    watch_open: str = ""                                # lý do cửa sổ theo dõi đang mở
    rule_block: set[str] = dc_field(default_factory=set)
    suppressed: set[tuple[str, str]] = dc_field(default_factory=set)  # (rule, direction) bị TUCHOI
    watch_rules: set[str] = dc_field(default_factory=set)   # luật của các lần ghi đang mở cửa sổ theo dõi
    test_frozen: str = ""                                    # camp test đang mở (§D.5): R3–R6 + mọi lệnh tăng bị chặn

    def merge(self, other: Optional["FreezeInfo"]) -> "FreezeInfo":
        if other is None:
            return self
        out = FreezeInfo(reasons=list(dict.fromkeys(self.reasons + other.reasons)),
                         full=self.full or other.full, down_only=self.down_only or other.down_only,
                         lever_block={**other.lever_block, **self.lever_block},
                         cooldown={**other.cooldown, **self.cooldown},
                         watch_open=self.watch_open or other.watch_open,
                         rule_block=self.rule_block | other.rule_block,
                         suppressed=self.suppressed | other.suppressed,
                         watch_rules=self.watch_rules | other.watch_rules,
                         test_frozen=self.test_frozen or other.test_frozen)
        return out


@dataclass
class CampaignInputs:
    """Đầu vào phụ plan() dựng cho plan_campaign (tuỳ chọn khi gọi plan_campaign trực tiếp)."""
    freeze: Optional[FreezeInfo] = None
    days: list[T.CampaignDay] = dc_field(default_factory=list)
    network: dict[str, Any] = dc_field(default_factory=dict)
    quality_level: T.QualityLevel = T.QualityLevel.NONE
    held: list[T.Proposal] = dc_field(default_factory=list)   # FLOOR_HOLD (lệnh giảm bị sàn volume giữ) — plan() gom
    settings: dict[str, Any] = dc_field(default_factory=dict)  # ảnh chụp cài đặt hôm nay (settings_latest) — §B.3.1
    cell_budget_sum: Optional[float] = None                    # Σ ngân sách ngày các camp ENABLED KHÁC của ô (trần ô
                                                               # writer); None = không kiểm (gọi plan_campaign trực tiếp)
    cell_budget_unknown: list[str] = dc_field(default_factory=list)  # BUD-7: camp cùng ô có thể ENABLED mà không đọc
                                                               # được ngân sách → Σ không biết → R4 không tăng
    notes: list[str] = dc_field(default_factory=list)          # ghi chú luật ngân sách v3 (vì sao không tăng) — plan() gom
    budget_ctx: Any = None                                     # bộ đệm _bctx (một lần / camp / lượt)
    history: list[T.CampaignDay] = dc_field(default_factory=list)  # BUD-1: chuỗi DÀI (facts.precedent_history) cho
                                                               # cổng tiền lệ + điểm bão hoà; rỗng → dùng `days`


def bot_changes(ledger: T.LedgerState, cid: str, field_: Optional[F] = None) -> list[T.ChangeRecord]:
    out = [c for c in ledger.changes if c.campaign_id == cid and c.actor_kind == "bot"
           and (field_ is None or T.Field(c.field) is field_)]
    return sorted(out, key=lambda c: str(c.ts))


def _days_since(ts: Any, as_of: date) -> Optional[int]:
    d = _d(ts)
    return None if d is None else (as_of - d).days


def _state_of(ledger: T.LedgerState, action_id: Optional[str]) -> Optional[T.ActionState]:
    a = ledger.actions.get(action_id or "")
    return a.state if a is not None else None


def ledger_restrictions(campaign: T.ManagedCampaign, metrics: Optional[T.CampaignMetrics], ledger: T.LedgerState,
                        *, as_of: date, policy: T.PolicyBundle) -> FreezeInfo:
    """HUMAN_OWNED · khoá đòn bẩy do người sửa · luật bị tắt · TUCHOI · cooldown · cửa sổ theo dõi đang mở."""
    cid = campaign.campaign_id
    fi = FreezeInfo()
    for f in F:
        key = f"{cid}|{f.value}"
        if key in ledger.human_owned:
            fi.lever_block[f.value] = f"{f.value} đang HUMAN_OWNED (người đặt ngoài dải chính sách)"
        until = ledger.lever_frozen_until.get(key)
        if until and _active_until(until, as_of) and f.value not in fi.lever_block:
            fi.lever_block[f.value] = f"{f.value} khoá do người vừa sửa (tới {str(until)[:10]})"
    for key, until in ledger.rule_disabled_until.items():
        c, _, rule = key.partition("|")
        if c == cid and _active_until(until, as_of):
            fi.rule_block.add(rule)
            fi.reasons.append(f"luật {rule} bị tắt (người sửa ngược) tới {str(until)[:10]}")
    for key, until in ledger.suppressed_until.items():
        parts = key.split("|")
        if len(parts) == 3 and parts[0] == cid and _active_until(until, as_of):
            fi.suppressed.add((parts[1], parts[2]))
    cd = policy.get("cooldown_days") or {}
    ipd = metrics.installs_per_day if metrics is not None else 0.0
    for f in (F.TARGET_CPA, F.DAILY_BUDGET):
        ch = bot_changes(ledger, cid, f)
        if not ch:
            continue
        last = ch[-1]
        since = _days_since(last.ts, as_of)
        if since is None:
            continue
        if last.is_rollback:
            need = int(cd.get("after_rollback") or 0)
        elif f is F.DAILY_BUDGET and str(last.rule_id or "") in {r.value for r in BUDGET_V3_RULES}:
            # §B.3.6: bước trong thang ngân sách v3 (và R4_BUDGET_DOWN) đi theo nhịp 3 / 7 ngày của luật (spacing_ok),
            # không theo cooldown ngân sách 7 ngày — cooldown vẫn áp sau lần hoàn (kể cả hoàn cũ hơn lần đổi cuối)
            rb_need = int(cd.get("after_rollback") or 0)
            rb = [c for c in ch if c.is_rollback and (_days_since(c.ts, as_of) or 0) < rb_need]
            if rb:
                fi.cooldown[f.value] = (f"cooldown {f.value}: vừa hoàn {_days_since(rb[-1].ts, as_of)} ngày trước "
                                        f"(cần {rb_need} ngày)")
            continue
        elif f is F.TARGET_CPA:
            low = float(cd.get("low_volume_ipd") or 0)
            need = int(cd.get("tcpa_low_volume") if ipd < low else cd.get("tcpa") or 0)
            min_conv = float(cd.get("tcpa_min_conv_since") or 0)
            if since >= need and ipd * since < min_conv:
                fi.cooldown[f.value] = (f"cooldown tCPA: mới {ipd * since:.0f} conversion từ lần đổi trước "
                                        f"(cần {min_conv:.0f})")
                continue
        else:
            need = int(cd.get("budget") or 0)
        if since < need:
            fi.cooldown[f.value] = f"cooldown {f.value}: đổi {since} ngày trước (cần {need} ngày)"
    # cửa sổ theo dõi: lần ghi (không phải hoàn) của bot còn chưa có phán quyết
    win_t = int(cd.get("tcpa_low_volume") or 0)
    win_b = max([int(x) for x in (policy.get("watch.budget_up_eval_days") or [0])] or [0])
    for c in bot_changes(ledger, cid):
        if c.is_rollback or (c.rule_id in {r.value for r in BRAKE_RULES}):
            continue
        st = _state_of(ledger, c.action_id)
        if st is not None and st not in (T.ActionState.EXECUTED, T.ActionState.ALREADY_APPLIED):
            continue
        since = _days_since(c.ts, as_of)
        win = win_t if T.Field(c.field) is F.TARGET_CPA else win_b
        if since is not None and since < win:
            fi.watch_open = f"cửa sổ theo dõi {c.action_id or c.rule_id} còn mở ({since}/{win} ngày)"
            fi.watch_rules.add(str(c.rule_id or ""))
    if fi.watch_open:
        fi.reasons.append(fi.watch_open)
    fi.reasons.extend(v for v in fi.lever_block.values())
    fi.reasons.extend(v for v in fi.cooldown.values())
    return fi


def _freeze_info(campaign: T.ManagedCampaign, metrics: Optional[T.CampaignMetrics], integrity: T.IntegrityResult,
                 ledger: T.LedgerState, freeze_windows: Sequence[T.FreezeWindow], labels: Sequence[str], *,
                 as_of: date, policy: T.PolicyBundle, control: Optional[T.ControlFile] = None,
                 status: Optional[str] = None, primary_status: Optional[str] = None) -> FreezeInfo:
    fi = FreezeInfo()
    if not integrity.passed:
        if T.Direction.DOWN in (integrity.allowed_directions or []):
            fi.down_only = True
            fi.reasons.append("trượt cổng toàn vẹn — chỉ cho giảm và phanh")
        else:
            fi.full = True
            fi.reasons.append("trượt cổng toàn vẹn — không hướng nào được phép")
    if integrity.conv_action_changed:
        fi.down_only = True
        fi.reasons.append("cấu hình conversion_action vừa đổi — chặn tăng và ép giá")
    elig = policy.get("eligibility") or {}
    if status is not None and str(status).upper() not in [s.upper() for s in elig.get("allowed_statuses") or []]:
        fi.full = True
        fi.reasons.append(f"trạng thái camp {status} ngoài danh sách cho phép")
    if primary_status and str(primary_status).upper() in [s.upper() for s in elig.get("blocked_primary_status") or []]:
        fi.full = True
        fi.reasons.append(f"primary_status {primary_status} ngoài danh sách cho phép")
    if metrics is not None and metrics.learning:
        fi.down_only = True
        fi.reasons.append(f"đang learning ({metrics.learning_days} ngày) — chỉ cho giảm")
    if any(str(l).strip().lower() == "claude-hold" for l in labels or []):
        fi.full = True
        fi.reasons.append("nhãn claude-hold trên camp")
    cell_decl = control.cells.get(campaign.cell) if control is not None else None
    # thị trường: khai ở ô; không có control → phần đầu của mã ô "<thị trường>|<nền tảng>|<mục tiêu>"
    market = cell_decl.market if cell_decl is not None else (campaign.cell or "").split("|")[0] or None
    for w in freeze_windows or []:
        if w.start <= as_of <= w.end and w.scope in ("ALL", campaign.cell, market):
            fi.down_only = True
            fi.reasons.append(f"lịch đóng băng: {w.why} ({w.start.isoformat()}–{w.end.isoformat()})")
    return fi.merge(ledger_restrictions(campaign, metrics, ledger, as_of=as_of, policy=policy))


def freeze_reasons(campaign: T.ManagedCampaign, metrics: Optional[T.CampaignMetrics], integrity: T.IntegrityResult,
                   ledger: T.LedgerState, freeze_windows: Sequence[T.FreezeWindow], labels: Sequence[str], *,
                   as_of: date, policy: T.PolicyBundle, status: Optional[str] = None,
                   primary_status: Optional[str] = None) -> list[str]:
    """R0: trượt cổng · trạng thái ngoài danh sách · learning (vẫn cho giảm) · nhãn claude-hold · lịch đóng băng ·
    HUMAN_OWNED · luật bị tắt (người sửa ngược 2 lần/30 ngày) · cooldown. Rỗng = không đóng băng.
    `status`/`primary_status` (tuỳ chọn): trạng thái mới nhất của camp từ snapshot."""
    return _freeze_info(campaign, metrics, integrity, ledger, freeze_windows, labels, as_of=as_of, policy=policy,
                        status=status, primary_status=primary_status).reasons


def permitted(prop: T.Proposal, fi: FreezeInfo) -> Optional[str]:
    """None = được phép; chuỗi = lý do chặn. Phanh + hoàn chiều giảm bỏ qua cooldown, cửa sổ theo dõi, down_only."""
    fld = prop.field.value if prop.field is not None else None
    if fi.full:
        return "camp đóng băng hoàn toàn"
    if fld and fld in fi.lever_block:
        return fi.lever_block[fld]
    if prop.rule_id.value in fi.rule_block:
        return f"luật {prop.rule_id.value} đang bị tắt"
    if (prop.rule_id.value, prop.direction.value) in fi.suppressed:
        return "đề xuất cùng luật và chiều vừa bị TUCHOI"
    down = prop.direction is T.Direction.DOWN
    if prop.rule_id in BRAKE_RULES:
        return None
    if fi.test_frozen and (prop.is_increase or prop.direction is T.Direction.UP
                           or prop.rule_id.value.startswith(TEST_FROZEN_PREFIXES)):
        return fi.test_frozen
    if prop.rule_id in T.ROLLBACK_RULES or prop.rule_id is R.R1_RESTORE:
        if fi.down_only and not down:
            return "chỉ cho giảm (hoàn làm tăng chi bị chặn)"
        return None
    v3 = {r.value for r in BUDGET_V3_RULES}
    if fi.watch_open and not (prop.rule_id in BUDGET_V3_RULES and fi.watch_rules and fi.watch_rules <= v3):
        # cửa sổ mở chỉ bởi bước thang ngân sách v3 → bước kế tiếp đi theo nhịp 3 / 7 ngày của luật (§B.3.6)
        return fi.watch_open
    if fld and fld in fi.cooldown:
        return fi.cooldown[fld]
    if fi.down_only and (not down or prop.field is F.TARGET_CPA):
        return "chỉ cho giảm ngân sách / phanh / hoàn chiều giảm"
    return None


# ----------------------------------------------------------------------------- dựng đề xuất
@dataclass
class _Env:
    campaign: T.ManagedCampaign
    ctx: T.ProductCtx
    control: T.ControlFile
    policy: T.PolicyBundle
    m: T.CampaignMetrics
    cellm: T.CellMetrics
    cell: Optional[T.Cell]
    plan_month: Optional[T.PlanMonth]
    regime: T.CellRegime
    q: Optional[T.QualityVerdict]
    codes: dict[str, dict]
    integrity: T.IntegrityResult
    ledger: T.LedgerState
    mem: Optional[T.CampaignMemory]
    as_of: date
    kpi: float
    inputs: CampaignInputs

    @property
    def currency(self) -> str:
        return self.control.currency

    @property
    def cap_auto(self) -> float:
        return float(_P(self.policy, "value.auto_tcpa_cap_x_kpi")) * self.kpi

    @property
    def levers(self) -> set[F]:
        return {F(x) for x in self.campaign.allowed_levers}

    @property
    def eps_prior(self) -> tuple[float, str]:
        """ε dùng làm prior: trung vị mẫu ε của camp (bộ nhớ, vòng học ngắn) → ε̂ của stats."""
        if self.mem is not None and self.mem.eps_samples:
            return float(statistics.median(self.mem.eps_samples)), "memory"
        return float(self.m.eps_hat), self.m.eps_source

    def green(self) -> bool:
        return self.q is not None and self.q.state is T.QualityState.GREEN


def _quality_effective(cid: str, cell: Optional[str], quality: Mapping[str, T.QualityVerdict]) -> Optional[T.QualityVerdict]:
    """Verdict cấp camp; camp không đo được (NOT_MEASURED / không có) → verdict cấp ô `cell:<ô>`."""
    v = quality.get(cid)
    if v is not None and v.state is not T.QualityState.NOT_MEASURED and v.level is not T.QualityLevel.CELL:
        return v
    cv = quality.get(f"cell:{cell}") if cell else None
    return cv if cv is not None else v


def _evidence(e: _Env, **extra: Any) -> dict[str, Any]:
    m, c = e.m, e.cellm
    eps, eps_src = e.eps_prior
    ev = {
        "kpi": _r(e.kpi), "cpi7": _r(m.cpi7.value), "cpi7_lo80": _r(m.cpi7.lo), "cpi7_hi80": _r(m.cpi7.hi),
        "cpi14": _r(m.cpi14.value), "cpi14_lo80": _r(m.cpi14.lo), "cpi14_hi80": _r(m.cpi14.hi),
        "cpi28": _r(m.cpi28), "tcpa": _r(m.tcpa), "budget": _r(m.budget), "spend_avg7": _r(m.spend_avg7),
        "spend14": _r(m.spend14), "conv7": _r(m.conv7), "installs_per_day": _r(m.installs_per_day),
        "u7": _r(m.u7), "binding_b": _r(m.binding_b), "binding": m.binding.value,
        "budget_state": m.budget_state.value, "phi": _r(m.phi), "eps": _r(eps), "eps_source": eps_src,
        "mcpi": _r(m.mcpi.value) if m.mcpi else None, "mcpi_lo80": _r(m.mcpi.lo80) if m.mcpi else None,
        "mcpi_hi80": _r(m.mcpi.hi80) if m.mcpi else None, "mcpi_usable": bool(m.mcpi and m.mcpi.usable),
        "cpr3": _r(m.cpr3), "regime": e.regime.value, "cell_b": _r(c.b_ratio), "cell_pace": _r(c.pace),
        "cell_cpi_mtd": _r(c.cpi_mtd), "envelope_day": _r(c.envelope_day),
        "projected_month_spend": _r(c.projected_month_spend), "monthly_budget": _r(c.monthly_budget),
        "quality": e.q.state.value if e.q else None, "window_end": m.window_end.isoformat(),
    }
    if e.mem is not None and e.mem.rule_hits:
        ev["rule_hits"] = dict(e.mem.rule_hits)
    ev.update(extra)
    return ev


def _review_days(e: _Env, field_: Optional[F], rule: R, extra: Mapping[str, Any]) -> int:
    if field_ is F.DAILY_BUDGET:
        return max(int(x) for x in _P(e.policy, "watch.budget_up_eval_days"))
    if rule in PRESSURE_RULES and extra.get("cadence_days"):
        return int(extra["cadence_days"])
    cd = e.policy.get("cooldown_days") or {}
    low = float(cd.get("low_volume_ipd") or 0)
    return int(cd.get("tcpa_low_volume") if e.m.installs_per_day < low else cd.get("tcpa") or 0)


def _settle(e: _Env) -> int:
    ios = e.cell is not None and e.cell.platform is T.Platform.IOS
    return int(_P(e.policy, "windows.settle_lag_days_ios" if ios else "windows.settle_lag_days"))


def _expectation(e: _Env, field_: Optional[F], rule: R, before: Any, after: Any,
                 extra: Optional[dict] = None) -> tuple[T.Expectation, T.RollbackCondition, str]:
    ex = extra or {}
    days = _review_days(e, field_, rule, ex)
    settle = _settle(e)
    review = (e.as_of + timedelta(days=days + settle)).isoformat()
    if field_ is F.DAILY_BUDGET:
        evals = [(e.as_of + timedelta(days=int(d) + settle)).isoformat()
                 for d in _P(e.policy, "watch.budget_up_eval_days")]
    else:
        evals = [review]
    m = e.m
    if field_ is F.TARGET_CPA and _f(before) and _f(after):
        x = float(after) / float(before) - 1.0
        eps = e.eps_prior[0]
        cpi = m.cpi7.value or m.cpi14.value
        lo = cpi * (1.0 + x) if cpi is not None and x < 0 else cpi
        hi = cpi if cpi is not None and x < 0 else (cpi * (1.0 + x) if cpi is not None else None)
        exp = T.Expectation(metric="CPI7", lo=_r(lo), hi=_r(hi), eval_dates=evals, review_date=review)
        vv = e.policy.get("pressure.verdict") or {}
        if x < 0:
            rb = T.RollbackCondition(
                text=(f"Hoàn về {before} nếu ε > {vv.get('marginal_eps_max')} (install giảm quá mạnh so với bước "
                      f"{x * 100:.1f}%), nhịp volume < {_P(e.policy, 'pressure.pace_min')}, CPR3 xấu hơn "
                      f"{float(vv.get('cpr3_worse_max', 0)) * 100:.0f}% hoặc chất lượng ĐỎ."),
                rules=[{"kind": "eps_gt", "value": vv.get("marginal_eps_max"), "action": "revert"},
                       {"kind": "eps_gt", "value": vv.get("keep_eps_max"), "action": "floor_memory"},
                       {"kind": "pace_lt", "value": _P(e.policy, "pressure.pace_min"), "action": "revert"},
                       {"kind": "cpr3_worse_gt", "value": vv.get("cpr3_worse_max"), "action": "revert"},
                       {"kind": "quality_red", "action": "revert"}])
        else:
            rb = T.RollbackCondition(
                text=(f"Hoàn về {before} nếu mCPI_lo80 > {_P(e.policy, 'scale.mcpi_max_x_kpi')} × KPI, CPI7 vượt "
                      f"trần AUTO {_r(e.cap_auto)} hoặc chất lượng VÀNG/ĐỎ trong "
                      f"{_P(e.policy, 'watch.red_after_change_days')} ngày."),
                rules=[{"kind": "mcpi_lo80_gt", "x_kpi": _P(e.policy, "scale.mcpi_max_x_kpi"), "action": "revert"},
                       {"kind": "cpi7_gt", "value": _r(e.cap_auto), "action": "revert"},
                       {"kind": "quality_red_within_days", "days": _P(e.policy, "watch.red_after_change_days"),
                        "action": "revert"},
                       {"kind": "quality_amber", "action": "half_revert"}])
        return exp, rb, review
    if field_ is F.DAILY_BUDGET and _f(before) is not None and _f(after) is not None:
        b, a = float(before), float(after)
        up = a > b
        spend = m.spend_avg7
        lo, hi = (spend, a) if up else (min(a, spend), a)
        exp = T.Expectation(metric="spend_per_day", lo=_r(lo), hi=_r(hi), eval_dates=evals, review_date=review)
        if up and rule in LADDER_RULES:
            return _ladder_expectation(e, before, ex, exp, review, settle)
        if up:
            w = e.policy.get("watch") or {}
            rb = T.RollbackCondition(
                text=(f"Ở +{max(int(x) for x in _P(e.policy, 'watch.budget_up_eval_days'))} ngày: mCPI_lo80 > "
                      f"{w.get('mcpi_full_revert_x_kpi')} × KPI → hoàn hết về {before}; trong "
                      f"{w.get('mcpi_half_revert_x_kpi')}–{w.get('mcpi_full_revert_x_kpi')} × KPI → hoàn nửa; ĐỎ "
                      f"trong {w.get('red_after_change_days')} ngày → hoàn; nhịp chi > {w.get('pace_overspend_x')} × "
                      f"kế hoạch → cắt về nhịp."),
                rules=[{"kind": "mcpi_lo80_gt", "x_kpi": w.get("mcpi_full_revert_x_kpi"), "action": "revert"},
                       {"kind": "mcpi_lo80_gt", "x_kpi": w.get("mcpi_half_revert_x_kpi"), "action": "half_revert"},
                       {"kind": "quality_red_within_days", "days": w.get("red_after_change_days"),
                        "action": "revert"},
                       {"kind": "pace_overspend_x", "value": w.get("pace_overspend_x"), "action": "pacing_cut"}])
        else:
            rb = T.RollbackCondition(
                text=(f"Hành động giảm: không tự hoàn. Theo dõi nhịp volume của ô (dưới "
                      f"{_P(e.policy, 'pressure.pace_min')} thì báo PIC)."),
                rules=[{"kind": "pace_lt", "value": _P(e.policy, "pressure.pace_min"), "action": "alert"}])
        return exp, rb, review
    # trạng thái / MANUAL / phong bì
    exp = T.Expectation(metric="spend_per_day", lo=None, hi=None, eval_dates=evals, review_date=review)
    rb = T.RollbackCondition(text="Người duyệt quyết định khi xem lại vào ngày đánh giá.", rules=[])
    return exp, rb, review


def _ladder_expectation(e: _Env, before: Any, ex: Mapping[str, Any], exp: T.Expectation, review: str, settle: int
                        ) -> tuple[T.Expectation, T.RollbackCondition, str]:
    """Kỳ vọng + điều kiện hoàn của một bước thang ngân sách v3 (§B.3.7 — watch chấm CẢ thang, không chấm từng bước):
    mốc chấm +response_window_days, +ladder_hold_days, +eval_window_days (cộng trễ chín số)."""
    from uac_autopilot import report as _R   # số kiểu Việt (không in float thô)
    cfg = _P(e.policy, "scale_v3")
    w = e.policy.get("watch") or {}
    rw, hold, ev = int(cfg["response_window_days"]), int(cfg["ladder_hold_days"]), int(cfg["eval_window_days"])
    evals = sorted({(e.as_of + timedelta(days=d + settle)).isoformat() for d in (rw, hold, ev)})
    exp = T.Expectation(metric=exp.metric, lo=exp.lo, hi=exp.hi, eval_dates=evals, review_date=evals[-1])
    anchor = ex.get("ladder_anchor") if _f(ex.get("ladder_anchor")) is not None else before
    red = int(_P(e.policy, "watch.red_after_change_days"))
    sat_days = int(_P(e.policy, "scale.saturation_pause_days"))
    rb = T.RollbackCondition(
        text=(f"Thang ngân sách (watch chấm cả thang): sau {rw} ngày chi ăn dưới "
              f"{_R._ratio_pct(cfg['min_spend_response'])} phần ngân sách thêm → dừng thang, không hoàn; {hold} ngày "
              f"sau bước cuối CPI7 > KPI → hoàn cả thang về mốc {_R._money(anchor)} {e.currency}; {ev} ngày sau bước "
              f"đầu (so {ev} ngày trước với {ev} ngày sau) CPI14 tăng quá ngưỡng r_max (kẹp "
              f"{_R._num(cfg['revert_rise_floor_pct'])}–{_R._num(cfg['revert_rise_cap_pct'])}%) → hoàn cả thang; cận "
              f"dưới CPI biên > {_R._num(w.get('mcpi_full_revert_x_kpi'), 1)} × KPI → hoàn hết; ĐỎ trong {red} ngày → "
              f"hoàn. Hoàn thang ghi điểm bão hoà = mốc, không vượt trong {sat_days} ngày."),
        rules=[{"kind": "spend_response_lt", "value": cfg["min_spend_response"], "after_days": rw,
                "action": "stop_ladder"},
               {"kind": "cpi7_gt_kpi", "after_last_step_days": hold, "action": "revert_ladder"},
               {"kind": "cpi14_rise_gt_rmax", "window_days": ev, "floor_pct": cfg["revert_rise_floor_pct"],
                "cap_pct": cfg["revert_rise_cap_pct"], "marginal_x_kpi": cfg["marginal_cpi_max_x_kpi"],
                "action": "revert_ladder"},
               {"kind": "mcpi_lo80_gt", "x_kpi": w.get("mcpi_full_revert_x_kpi"), "action": "revert"},
               {"kind": "mcpi_lo80_gt", "x_kpi": w.get("mcpi_half_revert_x_kpi"), "usable_only": True,
                "action": "half_revert"},
               {"kind": "quality_red_within_days", "days": red, "action": "revert"}])
    return exp, rb, evals[-1]


def _make(e: _Env, rule: R, field_: Optional[F], before: Any, after: Any, *, extra: Optional[dict] = None,
          parent_id: Optional[str] = None, fraction: Optional[float] = None, source: str = "policy",
          manual_text: str = "", diag: Optional[Sequence[str]] = None) -> Optional[T.Proposal]:
    """Dựng Proposal + kỳ vọng + điều kiện hoàn. Với tCPA: không bao giờ ra đúng bằng KPI."""
    if field_ is not None and field_ is not F.STATUS:
        b, a = _f(before), _f(after)
        if b is None or a is None or a <= 0:
            return None
        if field_ is F.TARGET_CPA and abs(a - e.kpi) <= _EPS * max(1.0, e.kpi):
            # lệch một bước lưới VỀ PHÍA giá trị cũ (bước nhỏ lại → luôn còn trong trần cứng)
            grid = _grid(e.policy, e.currency, F.TARGET_CPA)
            st = _step_for(a, grid) if grid else None
            a = a + math.copysign(st or e.kpi * 1e-3, b - a)
            after = a
        if abs(a - b) <= _EPS * max(1.0, b):
            return None
    direction = T.direction_of(field_, before, after) if field_ is not None else T.Direction.NONE
    exp, rb, review = _expectation(e, field_, rule, before, after, extra)
    cid = e.campaign.campaign_id
    return T.Proposal(
        product=e.control.product, customer_id=e.campaign.customer_id, campaign_id=cid, app_id=e.campaign.app_id,
        cell=e.campaign.cell, rule_id=rule, field=field_, before=before, after=after,
        step_pct=T.step_pct(field_, before, after) if field_ is not None else None, direction=direction,
        currency=e.currency, evidence=_evidence(e, **(extra or {})), expectation=exp, rollback_condition=rb,
        review_date=review, diag_codes=[T.DiagCode(c) for c in sorted(diag if diag is not None else e.codes)],
        quality_state=e.q.state if e.q else None, campaign_name=e.campaign.name_hint or "",
        parent_id=parent_id, fraction=fraction, manual_text=manual_text,
        is_increase=direction is T.Direction.UP, source=source)


def _fit(e: _Env, field_: F, before: float, after: float) -> Optional[float]:
    a, _ = fit_hard(float(before), float(after), field_, policy=e.policy, currency=e.currency, kpi=e.kpi)
    return a


def _current(e: _Env, field_: F) -> Any:
    if field_ is F.TARGET_CPA:
        return e.m.tcpa
    if field_ is F.DAILY_BUDGET:
        return e.m.budget
    return (e.m.extra or {}).get("status", "ENABLED")


def _near(a: Any, b: Any) -> bool:
    fa, fb = _f(a), _f(b)
    if fa is None or fb is None:
        return str(a).upper() == str(b).upper()
    return abs(fa - fb) <= max(1e-6, 1e-4 * max(abs(fa), abs(fb)))


def _tcpa_guards_ok(e: _Env, after: float) -> Optional[str]:
    """Chống dao động cho đề xuất tCPA (không áp cho phanh/hoàn): ≤ N lần đổi/14 ngày; tránh dải ±x% mức HOÀN."""
    ao = e.policy.get("anti_oscillation") or {}
    recent = [c for c in bot_changes(e.ledger, e.campaign.campaign_id, F.TARGET_CPA)
              if (_days_since(c.ts, e.as_of) or 0) < _TCPA_CHANGES_WINDOW_DAYS]
    if len(recent) >= int(ao.get("max_tcpa_changes_14d") or 0):
        return f"đã đổi tCPA {len(recent)} lần trong 14 ngày"
    band = float(ao.get("avoid_reverted_band_pct") or 0) / 100.0
    days = int(ao.get("avoid_reverted_days") or 0)
    vals: list[float] = []
    if e.mem is not None:
        for rv in e.mem.reverted_values or []:
            if rv.get("field") == F.TARGET_CPA.value and _active_until(rv.get("until"), e.as_of) and _f(rv.get("value")):
                vals.append(float(rv["value"]))
    for a in e.ledger.actions.values():
        p = a.proposal
        if (p.campaign_id == e.campaign.campaign_id and p.field is F.TARGET_CPA
                and a.state is T.ActionState.ROLLED_BACK and _f(p.after)
                and (_days_since(a.executed_at or a.created_at, e.as_of) or 0) <= days):
            vals.append(float(p.after))
    for v in vals:
        if v > 0 and abs(after / v - 1.0) <= band:
            return f"tCPA mới {after:g} nằm trong ±{band * 100:g}% mức từng bị HOÀN ({v:g})"
    return None


def _spacing_block(e: _Env, rules: frozenset) -> Optional[str]:
    days = int(_P(e.policy, "anti_oscillation.r5_r6_spacing_days"))
    for c in reversed(bot_changes(e.ledger, e.campaign.campaign_id, F.TARGET_CPA)):
        if c.rule_id in {r.value for r in rules}:
            s = _days_since(c.ts, e.as_of)
            if s is not None and s < days:
                return f"{c.rule_id} mới cách {s} ngày (cần {days})"
    return None


def _overspend(e: _Env, delta_day: float) -> dict[str, Any]:
    c = e.cellm
    remaining = max(0, int(c.days_in_month) - int(c.days_elapsed))
    if c.projected_month_spend is None or not c.monthly_budget:
        return {"delta_spend_day": _r(delta_day), "projected_after": None, "overspend_amount": None,
                "overspend_pct": None, "days_remaining": remaining}
    proj = float(c.projected_month_spend) + delta_day * remaining
    over = proj - float(c.monthly_budget)
    return {"delta_spend_day": _r(delta_day), "projected_after": _r(proj), "overspend_amount": _r(over),
            "overspend_pct": _r(over / float(c.monthly_budget) * 100.0, 2), "days_remaining": remaining}


# ----------------------------------------------------------------------------- R1
def _cvr(days: Sequence[T.CampaignDay]) -> Optional[float]:
    cl = sum(float(d.clicks or 0) for d in days)
    cv = sum(float(d.conversions or 0) for d in days)
    return cv / cl if cl > 0 else None


def _r1(e: _Env) -> Optional[T.Proposal]:
    m = e.m
    if F.DAILY_BUDGET not in e.levers or not _f(m.budget):
        return None
    budget = float(m.budget)
    if "D08" in e.codes:
        b = e.policy.get("brake") or {}
        x = min(float(b["x_budget"]) * budget, float(b["x_spend7"]) * float(m.spend_avg7))
        floor = float(b["floor_x_tcpa"]) * float(m.tcpa) if _f(m.tcpa) else 0.0
        after = max(x, floor)
        if after >= budget:
            return None
        after = _fit(e, F.DAILY_BUDGET, budget, after)
        cid = e.campaign.campaign_id
        pre = [d for d in e.inputs.days if d.campaign_id == cid and d.date <= m.window_end
               and d.date > m.window_end - timedelta(days=14)]
        return _make(e, R.R1_BRAKE, F.DAILY_BUDGET, budget, after,
                     extra={"d08": e.codes["D08"], "cvr14": _r(_cvr(pre), 6),
                            "live_checked": e.codes["D08"].get("live_zero") is True,
                            "brake_floor": _r(floor)})
    # R1 khôi phục sau phanh
    brakes = [c for c in bot_changes(e.ledger, e.campaign.campaign_id, F.DAILY_BUDGET)
              if c.rule_id == R.R1_BRAKE.value and not c.is_rollback]
    if not brakes:
        return None
    last = brakes[-1]
    act = e.ledger.actions.get(last.action_id or "")
    if act is not None and act.state not in T.APPLIED_STATES:
        return None
    later = [c for c in bot_changes(e.ledger, e.campaign.campaign_id, F.DAILY_BUDGET) if str(c.ts) > str(last.ts)]
    if later:
        return None                                     # đã khôi phục / đổi tiếp sau phanh
    b = e.policy.get("brake") or {}
    n = int(b["restore_ok_days"])
    bdate = _d(last.ts)
    ds = sorted((d for d in e.inputs.days if d.campaign_id == e.campaign.campaign_id and bdate and d.date > bdate
                 and d.date < e.as_of), key=lambda d: d.date)[-n:]
    if len(ds) < n:
        return None
    ev = act.proposal.evidence if act is not None else {}
    pre_cpi = _f(ev.get("cpi14"))
    pre_cvr = _f(ev.get("cvr14"))
    for d in ds:
        conv = float(d.conversions or 0)
        if conv <= 0:
            return None
        if pre_cpi and float(d.cost or 0) / conv > float(b["restore_cpi_x_pre"]) * pre_cpi:
            return None
        cvr = conv / float(d.clicks) if float(d.clicks or 0) > 0 else None
        if pre_cvr and cvr is not None and cvr < (1.0 - float(b["restore_cvr_drop_max"])) * pre_cvr:
            return None
    target = _f(last.before)
    if not target or target <= budget:
        return None
    after = _fit(e, F.DAILY_BUDGET, budget, target)
    return _make(e, R.R1_RESTORE, F.DAILY_BUDGET, budget, after, parent_id=last.action_id,
                 extra={"pre_brake_budget": _r(target), "stable_days": [d.date.isoformat() for d in ds],
                        "pre_cpi14": _r(pre_cpi), "pre_cvr14": _r(pre_cvr, 6)})


# ----------------------------------------------------------------------------- R2
def _cpr3_bad(e: _Env) -> bool:
    q = e.q
    lim = float(_P(e.policy, "pressure.verdict.cpr3_worse_max"))
    c = q.metrics.get("cpr3") if q is not None and isinstance(q.metrics, Mapping) else None
    if isinstance(c, Mapping):
        if str(c.get("state", "")).upper() in ("AMBER", "RED"):
            return True
        rel = _f(c.get("rel"))
        if rel is not None and rel > lim:
            return True
    base = _f((e.m.extra or {}).get("cpr3_baseline"))
    if base and _f(e.m.cpr3) and float(e.m.cpr3) / base - 1.0 > lim:
        return True
    return False


def _red_weeks(e: _Env) -> int:
    q = e.q
    w = _f(q.metrics.get("red_weeks")) if q is not None and isinstance(q.metrics, Mapping) else None
    if w is not None:
        return int(w)
    weeks = {0}
    for a in e.ledger.actions.values():
        p = a.proposal
        if p.campaign_id == e.campaign.campaign_id and p.quality_state is T.QualityState.RED:
            s = _days_since(a.created_at, e.as_of)
            if s is not None and s >= 0:
                weeks.add(s // 7)
    run, k = 0, 0
    while k in weeks:
        run += 1
        k += 1
    return run


def _recent_bot(e: _Env, days: int, pred: Callable[[T.ChangeRecord], bool]) -> list[T.ChangeRecord]:
    out = []
    for c in bot_changes(e.ledger, e.campaign.campaign_id):
        s = _days_since(c.ts, e.as_of)
        if c.is_rollback or s is None or s > days or c.rule_id in {r.value for r in BRAKE_RULES}:
            continue
        st = _state_of(e.ledger, c.action_id)
        if st is not None and st not in T.APPLIED_STATES:
            continue
        if pred(c):
            out.append(c)
    return out


def _r2(e: _Env) -> Optional[T.Proposal]:
    q = e.q
    if q is None or q.state not in (T.QualityState.RED, T.QualityState.AMBER):
        return None
    days = int(_P(e.policy, "quality_rules.red_rollback_days"))
    up = lambda c: T.direction_of(c.field, c.before, c.after) is T.Direction.UP  # noqa: E731
    if q.state is T.QualityState.RED:
        if q.cause is not T.QualityCause.TRAFFIC_QUALITY:
            return None
        if not (_cpr3_bad(e) or "D10" in e.codes):
            return None                                 # không dùng retention làm căn cứ duy nhất
        targets = _recent_bot(e, days, lambda c: up(c) or c.rule_id in {r.value for r in PRESSURE_RULES})
        if targets:
            c = targets[-1]
            f = T.Field(c.field)
            if f not in e.levers or not _near(_current(e, f), c.after):
                return None
            return _make(e, R.R2_QUALITY_ROLLBACK, f, _current(e, f), c.before, parent_id=c.action_id,
                         extra={"rollback_of": c.action_id, "rollback_rule": c.rule_id, "cpr3_bad": _cpr3_bad(e),
                                "junk": "D10" in e.codes, "quality_cause": q.cause.value})
        if _red_weeks(e) >= int(_P(e.policy, "quality_rules.red_persist_weeks_for_cut")) and \
                F.DAILY_BUDGET in e.levers and _f(e.m.budget):
            b = float(e.m.budget)
            after = _fit(e, F.DAILY_BUDGET, b, b * (1.0 + float(_P(e.policy, "quality_rules.red_cut_pct")) / 100.0))
            return _make(e, R.R2_QUALITY_CUT, F.DAILY_BUDGET, b, after,
                         extra={"red_weeks": _red_weeks(e), "quality_cause": q.cause.value})
        return None
    if q.cause in (T.QualityCause.APP_OR_SEASON, T.QualityCause.APP_RELEASE):
        return None                                     # sụt do app/mùa/bản phát hành: đổi giá không chữa (khớp watch)
    targets = _recent_bot(e, days, up)
    if not targets:
        return None
    c = targets[-1]
    f = T.Field(c.field)
    if f is F.STATUS or f not in e.levers or not _near(_current(e, f), c.after):
        return None
    cur = float(_current(e, f))
    after = cur - 0.5 * (float(c.after) - float(c.before))
    return _make(e, R.R2_QUALITY_HALF_ROLLBACK, f, cur, after, parent_id=c.action_id, fraction=0.5,
                 extra={"rollback_of": c.action_id, "rollback_rule": c.rule_id})


# ----------------------------------------------------------------------------- R3
# Chỉ đọc `ok` của phép — GA4_RATIO tự áp chế độ của policy (integrity.ga4_ratio_mode): "correlational" (mặc định, LuongTD
# 12/11/2026) chỉ trượt khi tỉ lệ GA4/Google của camp SỤT so với nền của chính nó; không áp lại dải tuyệt đối ở đây.
_R3_PRECHECKS = (T.IntegrityCheckId.GA4_RATIO, T.IntegrityCheckId.INSTALL_ACTION, T.IntegrityCheckId.CONV_ACTION_HASH)


def _r3(e: _Env, allow_pause: bool = True) -> Optional[T.Proposal]:
    """R3 sửa. `allow_pause=False`: bỏ nhánh tắt camp (R3_PAUSE đang chờ duyệt / bị chặn / bị sàn volume giữ) → rơi
    xuống hạ tCPA hoặc cắt ngân sách (P5, rep_39 §6)."""
    if "D04" not in e.codes:
        return None
    m, rp = e.m, e.policy.get("repair") or {}
    if m.conv7 < float(rp["min_conv7"]):
        return None
    # kiểm trước: tỉ lệ GA4/Google, mã băm conversion, learning, asset bị từ chối
    for chk in e.integrity.checks:
        if chk.check in _R3_PRECHECKS and not chk.ok:
            return None
    if e.integrity.conv_action_changed or m.learning or (m.extra or {}).get("assets_disapproved"):
        return None
    k = e.kpi
    cpi14 = m.cpi14.value
    if allow_pause and cpi14 is not None and cpi14 > float(rp["pause_cpi14_x_kpi"]) * k and \
            m.spend14 >= float(rp["pause_min_spend14_x_kpi"]) * k and F.STATUS in e.levers:
        return _make(e, R.R3_PAUSE, F.STATUS, "ENABLED", "PAUSED",
                     extra={"cpi14_x_kpi": _r(cpi14 / k), "spend14_x_kpi": _r(m.spend14 / k)})
    if m.u7 is None:
        return None
    # Bị target ràng buộc = chi < 80% ngân sách, HOẶC camp đang bám tCPA (binding) mà KHÔNG bị giới hạn ngân sách
    # (vùng xám U7 0,80–0,90): cắt ngân sách một camp đang bị tCPA giữ không chữa CPI — phải hạ tCPA (plan §3.4 R3:
    # "bị ngân sách ràng buộc" mới cắt ngân sách). Stress test 10/11/2026.
    budget_limited = m.budget_state is T.BudgetState.LIMITED
    target_bound = m.u7 < float(rp["u7_target_bound"]) or (m.binding is T.BindingState.BINDING and not budget_limited)
    tcpa_lever = None
    if target_bound:
        if F.TARGET_CPA in e.levers and _f(m.tcpa):
            t = float(m.tcpa)
            after = _fit(e, F.TARGET_CPA, t, t * (1.0 + float(rp["tcpa_step_pct"]) / 100.0))
            if after is None or _tcpa_guards_ok(e, after):
                return None
            return _make(e, R.R3_REPAIR_TCPA, F.TARGET_CPA, t, after, extra={"bound": "target"})
        # camp không được phép đổi tCPA (vd chỉ ngân sách/trạng thái): không im lặng — cắt ngân sách tính trên CHI
        # THỰC để giảm thiệt hại (ngân sách mới < chi hiện tại nên có tác dụng thật) + ghi rõ người nên hạ tCPA trên UI
        tcpa_lever = "not_allowed"
    if F.DAILY_BUDGET not in e.levers or not _f(m.budget):
        return None
    b = float(m.budget)
    target = float(m.spend_avg7) * (1.0 + float(rp["budget_step_pct"]) / 100.0)   # tính trên CHI THỰC
    if target >= b:
        return None
    after = _fit(e, F.DAILY_BUDGET, b, target)
    extra: dict[str, Any] = {"bound": "target" if target_bound else "budget", "base": "spend_avg7"}
    if tcpa_lever:
        extra.update(tcpa_lever=tcpa_lever, manual_hint="Camp bị tCPA giữ nhưng máy không được đổi tCPA: cắt ngân sách "
                     "về dưới chi thực để giảm thiệt hại; người nên hạ tCPA trên giao diện Google Ads.")
    return _make(e, R.R3_REPAIR_BUDGET, F.DAILY_BUDGET, b, after, extra=extra,
                 manual_text=str(extra.get("manual_hint") or ""))


# ----------------------------------------------------------------------------- R4 v3 (ngân sách, §B.3) / R5 / R5b
def _budget_ups(e: _Env, days: int) -> list[T.ChangeRecord]:
    return [c for c in bot_changes(e.ledger, e.campaign.campaign_id, F.DAILY_BUDGET)
            if not c.is_rollback and T.direction_of(c.field, c.before, c.after) is T.Direction.UP
            and (_days_since(c.ts, e.as_of) or 0) < days]


@dataclass
class _BudgetCtx:
    """Số dùng chung của R4_BUDGET_DOWN và R4 tăng cho MỘT camp trong lượt (tính một lần, đệm ở CampaignInputs)."""
    cfg: dict
    down: dict
    points: list                                  # budget_ladder.DayPoint tới D-1
    held: Any                                     # budget_ladder.Held (điều kiện A)
    ladder: Any                                   # budget_ladder.Ladder | None (state phủ phán quyết watch)
    verdict_last: Optional[str]                   # phán quyết thang watch đã ghi (KEEP / STOP / REVERT_*)
    last_up: Optional[tuple[date, float]]         # bước TĂNG gần nhất của bot (ngày, phân số) — nhịp chiều tăng
    last_change: Optional[tuple[date, float]]     # bước ngân sách gần nhất của bot (mọi chiều, |phân số|)
    responses: list                               # [(ngày, phản ứng chi)] các lần tăng 14 ngày qua
    response_block: bool
    precedent: dict                               # stats.precedent_gate
    seed: Optional[dict]                          # stats.saturation_seed (trần mềm từ lịch sử)
    sat_level: Optional[float]                    # điểm bão hoà hiệu lực (min của bộ nhớ + lịch sử)
    sat_why: str
    quality: str                                  # GREEN | MISSING | AMBER | RED (budget_ladder.QUALITIES)
    constrained: bool                             # BUDGET_CONSTRAINED trong ảnh chụp hôm nay


def _v3_cfg(policy: T.PolicyBundle) -> tuple[dict, dict]:
    cfg, down = policy.get("scale_v3"), policy.get("scale_v3_down")
    if not isinstance(cfg, Mapping) or not isinstance(down, Mapping):
        raise T.ConfigError("Chính sách thiếu khối `scale_v3` / `scale_v3_down` (config/uac_autopilot.json).")
    return dict(cfg), dict(down)


def _quality_label(q: Optional[T.QualityVerdict]) -> str:
    """Nhãn chất lượng cho budget_ladder.choose_step, KHỚP classify + G17 (BUD-6): XANH / VÀNG / ĐỎ giữ nguyên; MẤT DỮ
    LIỆU và không có verdict → MISSING (chỉ +10%, §B.3.3 — classify AUTO, G17 ngoại lệ ≤ 10%); CHƯA ĐO CẤP CAMP →
    MISSING (+10%, classify nâng T1, G17 không chặn chiều). THIẾU MẪU / CHƯA CÓ NỀN → không tăng (G17 chỉ cho chiều
    giảm — đề xuất tăng sẽ bị chặn ở bước thi hành, thành phiếu duyệt không bao giờ chạy được)."""
    if q is None:
        return "MISSING"
    return {T.QualityState.GREEN: "GREEN", T.QualityState.AMBER: "AMBER", T.QualityState.RED: "RED",
            T.QualityState.DATA_MISSING: "MISSING", T.QualityState.NOT_MEASURED: "MISSING"}.get(
        q.state, T.QualityState(q.state).value)


def _bot_budget_steps(e: _Env) -> list[tuple[date, float, float]]:
    """Mọi lần bot đổi ngân sách của camp theo sổ máy (cả hoàn / giảm — bước giảm cắt chuỗi thang): (ngày, trước, sau)."""
    out = []
    for c in bot_changes(e.ledger, e.campaign.campaign_id, F.DAILY_BUDGET):
        d, b, a = _d(c.ts), _f(c.before), _f(c.after)
        if d is None or b is None or a is None or b <= 0 or a <= 0:
            continue
        out.append((d, b, a))
    return out


def _ladder_verdict(e: _Env, ladder: Any) -> Optional[str]:
    """Phán quyết thang watch đã ghi lên sổ (WATCH_RESULT detail.numbers.ladder.kind) trên các action thuộc thang —
    lần ghi mới nhất. Phán quyết của lượt này vào sổ sau plan → lượt sau mới đọc được."""
    if ladder is None or not ladder.steps:
        return None
    days = {s[0] for s in ladder.steps}
    best: Optional[tuple[str, str]] = None
    for a in e.ledger.actions.values():
        p = a.proposal
        if p.campaign_id != e.campaign.campaign_id or p.field is not F.DAILY_BUDGET:
            continue
        if _d(a.executed_at) not in days:
            continue
        for w in a.watch or []:
            lad = ((w.get("numbers") or {}).get("ladder") or {}) if isinstance(w, Mapping) else {}
            kind = lad.get("kind") if isinstance(lad, Mapping) else None
            if kind and kind != "NONE":
                key = (str(w.get("ts") or ""), str(kind))
                best = key if best is None or key[0] >= best[0] else best
    return best[1] if best else None


def _constrained(e: _Env) -> bool:
    """`BUDGET_CONSTRAINED` trong campaign.primaryStatusReasons của ảnh chụp HÔM NAY (§B.3.1); không có ảnh chụp
    hôm nay → dòng ngày mới nhất (D-1)."""
    reasons = str((e.inputs.settings or {}).get("campaign.primaryStatusReasons") or "")
    if not reasons:
        rows = sorted((d for d in e.inputs.days if d.date < e.as_of), key=lambda d: d.date)
        if rows and rows[-1].date >= e.as_of - timedelta(days=1):
            reasons = str(rows[-1].primary_status_reasons or "")
    return "BUDGET_CONSTRAINED" in reasons.upper()


def _saturation(e: _Env, cfg: Mapping[str, Any], seed: Optional[dict]) -> tuple[Optional[float], str]:
    """Điểm bão hoà hiệu lực (§B.3.7 mục 2 + 5): (1) bộ nhớ camp `saturation_until` còn hạn → mốc = ngân sách sau lần
    hoàn gần nhất của bot (thang hoàn về mốc; không tìm thấy → ngân sách hiện tại); (2) trần mềm khởi tạo từ lịch sử
    người tăng ngân sách (stats.saturation_seed). Lấy mức thấp hơn. Vượt chỉ qua R4_SCALE_PROPOSE (T1)."""
    lv: list[tuple[float, str]] = []
    if e.mem is not None and _active_until(e.mem.saturation_until, e.as_of):
        rbs = [c for c in bot_changes(e.ledger, e.campaign.campaign_id, F.DAILY_BUDGET)
               if c.is_rollback or str(c.rule_id or "") in {r.value for r in T.ROLLBACK_RULES}]
        lvl = _f(rbs[-1].after) if rbs else _f(e.m.budget)
        if lvl:
            lv.append((float(lvl), f"điểm bão hoà sau lần hoàn thang (tới {str(e.mem.saturation_until)[:10]})"))
    if seed and bool(cfg["saturation_seed_from_history"]):
        lv.append((float(seed["cap"]), "trần mềm từ lịch sử người tăng ngân sách ("
                   + ", ".join(str(x) for x in seed.get("days") or []) + ")"))
    if not lv:
        return None, ""
    return min(lv, key=lambda x: x[0])


def _bctx(e: _Env) -> _BudgetCtx:
    """Điều kiện A, thang, nhịp, phản ứng chi, cổng tiền lệ, điểm bão hoà của camp — tính một lần mỗi lượt."""
    key = (id(e.m), id(e.ledger), id(e.inputs.days), id(e.q), id(e.policy), e.as_of, e.campaign.campaign_id)
    if isinstance(e.inputs.budget_ctx, tuple) and e.inputs.budget_ctx[0] == key:
        return e.inputs.budget_ctx[1]
    cfg, down = _v3_cfg(e.policy)
    try:
        pts = S.budget_points(e.inputs.days, until=e.as_of - timedelta(days=1))
        constrained = bool(cfg["use_budget_constrained"]) and _constrained(e)
        held = BL.budget_held(pts, ratio=float(cfg["hit_ratio"]), min_days=int(cfg["hit_days_min"]),
                              strong_days=int(cfg["hit_days_strong"]), min_data_days=int(cfg["min_data_days"]),
                              min_days_post_change=int(cfg["hit_days_min_post_change"]), constrained_flag=constrained,
                              u7=None, u7_min=float(cfg["u7_min"]),
                              constrained_min_hit_days=int(cfg["constrained_min_hit_days"]))
        steps = _bot_budget_steps(e)
        ladder = BL.current_ladder(steps, pts, now=e.as_of, gap_days=int(cfg["ladder_gap_days"]),
                                   floor_days=int(cfg["anchor_floor_days"]), ladder_max_pct=float(cfg["ladder_max_pct"]))
        verdict = _ladder_verdict(e, ladder)
        if ladder is not None and verdict and ladder.state in ("OPEN", "HOLD"):
            st = {"KEEP": "KEPT", "STOP": "STOPPED", "REVERT_FULL": "REVERTED", "REVERT_HALF": "REVERTED"}.get(verdict)
            if st:
                ladder = dc_replace(ladder, state=st)
        moves = [c for c in bot_changes(e.ledger, e.campaign.campaign_id, F.DAILY_BUDGET) if not c.is_rollback
                 and _d(c.ts) is not None and _f(c.before) and _f(c.after)]
        ups = [c for c in moves if float(c.after) > float(c.before) * (1.0 + 1e-9)]
        last_up = (_d(ups[-1].ts), float(ups[-1].after) / float(ups[-1].before) - 1.0) if ups else None
        last_change = ((_d(moves[-1].ts), abs(float(moves[-1].after) / float(moves[-1].before) - 1.0))
                       if moves else None)
        responses = S.spend_responses(pts, now=e.as_of, window_days=int(cfg["response_window_days"]),
                                      block_days=int(cfg["response_block_days"]))
        rblock = BL.response_block(responses, now=e.as_of, cfg=cfg)
        win = int(cfg["eval_window_days"])
        # BUD-1: cổng tiền lệ đọc chuỗi DÀI (365 + 14 ngày) — chuỗi facts 60 ngày chỉ đo được lần tăng cách 17…46 ngày
        pts_long = (S.budget_points(e.inputs.history, until=e.as_of - timedelta(days=1)) if e.inputs.history
                    else pts)
        events = S.precedent_events(pts_long, as_of=e.as_of, end=e.m.window_end, bot_days=[s[0] for s in steps],
                                    window_days=int(cfg["precedent_window_days"]), pre_days=win, post_days=win,
                                    phi=float(e.m.phi or 1.0))
        prec = S.precedent_gate(events, cpi7=e.m.cpi7.value, kpi=e.kpi, cfg=cfg,
                                portfolio_x=_f(e.policy.get("scale_v3.precedent_portfolio_x")))
        seed = (S.saturation_seed(events, kpi=e.kpi, as_of=e.as_of, window_days=int(cfg["saturation_seed_window_days"]),
                                  min_z=float(_P(e.policy, "metrics.mcpi_min_z")))
                if bool(cfg["saturation_seed_from_history"]) else None)
        lvl, why = _saturation(e, cfg, seed)
    except KeyError as exc:
        raise T.ConfigError(f"Chính sách thiếu khoá ngân sách v3 `{exc.args[0]}` (config/uac_autopilot.json, khối "
                            "scale_v3 / scale_v3_down).") from exc
    bc = _BudgetCtx(cfg=cfg, down=down, points=pts, held=held, ladder=ladder, verdict_last=verdict, last_up=last_up,
                    last_change=last_change, responses=responses, response_block=rblock, precedent=prec, seed=seed,
                    sat_level=lvl, sat_why=why, quality=_quality_label(e.q), constrained=constrained)
    e.inputs.budget_ctx = (key, bc)
    return bc


def _bctx_safe(e: _Env) -> Optional[_BudgetCtx]:
    """_bctx; dữ liệu ngày lỗi / lạ (không phải lỗi cấu hình) → None + ghi chú: luật ngân sách v3 của camp đứng yên
    (đọc lỗi = từ chối cho chiều tăng; giảm ngân sách v3 cũng cần A nên đứng yên) — không làm hỏng lượt của camp khác.
    Thiếu khối / khoá cấu hình → ConfigError đi tiếp (cả engine dừng như mọi khoá chính sách thiếu)."""
    try:
        return _bctx(e)
    except T.ConfigError:
        raise
    except Exception as exc:  # noqa: BLE001
        e.inputs.notes.append(f"luật ngân sách v3 không tính được ({type(exc).__name__}: {exc}) — đứng yên")
        return None


def _v3_evidence(e: _Env, bc: _BudgetCtx) -> dict[str, Any]:
    """Số của luật ngân sách v3 cho evidence (báo cáo + người duyệt đọc; classify đọc khoá phẳng riêng)."""
    h, lad = bc.held, bc.ladder
    return {"budget_v3": {
        "held": h.held, "strong": h.strong, "held_why": h.why, "hit_days": h.hits, "data_days": h.days,
        "since_change": h.since.isoformat() if h.since else None, "util_window": _r(h.u7),
        "constrained": bc.constrained, "quality": bc.quality, "response_block": bc.response_block,
        "responses": [{"day": d.isoformat(), "response": _r(r)} for d, r in bc.responses],
        "ladder": None if lad is None else {
            "anchor": _r(lad.anchor), "start": lad.start.isoformat(), "top": _r(lad.top), "state": lad.state,
            "closed": lad.closed, "next_anchor": _r(lad.next_anchor), "steps": len(lad.steps),
            "verdict": bc.verdict_last},
        "saturation_level": _r(bc.sat_level), "saturation_why": bc.sat_why or None}}


def _r4_down(e: _Env) -> Optional[T.Proposal]:
    """R4_BUDGET_DOWN (§B.3.8): camp ĐANG hết ngân sách (A) mà CPI7_lo80 > KPI → −20%; hoặc CPI7 > 1,10 × min(tCPA, KPI)
    VÀ CPI14 > KPI → −10%. Camp không hết ngân sách → không cắt (đòn bẩy là tCPA, R3). Nhịp 3 / 7 ngày như chiều tăng.
    Lớp: AUTO, cắt > auto_caps.budget_down_pct so với chi thực → T1 (classify)."""
    m = e.m
    if F.DAILY_BUDGET not in e.levers or not _f(m.budget):
        return None
    bc = _bctx_safe(e)
    if bc is None or not bc.held.held:
        return None
    step = BL.down_step(held=bc.held, cpi7=m.cpi7.value, cpi7_lo80=m.cpi7.lo, cpi14=m.cpi14.value, kpi=e.kpi,
                        target=m.tcpa, cfg=bc.down)
    if step is None:
        return None
    if not BL.spacing_ok(bc.last_change, now=e.as_of, cfg=bc.cfg):
        e.inputs.notes.append(f"R4_BUDGET_DOWN khớp ({step * 100:+.0f}%) nhưng chưa đủ nhịp sau bước ngân sách trước "
                              f"({bc.last_change[0].isoformat() if bc.last_change else '—'})")
        return None
    b = float(m.budget)
    after = _fit(e, F.DAILY_BUDGET, b, b * (1.0 + step))
    if after is None or after >= b * (1.0 - 1e-6):
        return None
    return _make(e, R.R4_BUDGET_DOWN, F.DAILY_BUDGET, b, after,
                 extra={**_v3_evidence(e, bc), "down_step_pct": _r(step * 100.0, 2),
                        "threshold": _r(BL.threshold(e.kpi, m.tcpa))})


def _writer_cell_x() -> Optional[float]:
    """Hằng số trần ô của writer (HARD_CELL_DAILY_CEILING_X, §A.5.1 / Z.1 M4) — đọc thẳng module writer như
    classify.hard_caps; đọc lỗi → None (người gọi: không tăng)."""
    try:
        import google_ads_update as W  # writer — chỉ đọc hằng số, không gọi hàm ghi nào
        return float(W.HARD_CELL_DAILY_CEILING_X)
    except Exception:  # noqa: BLE001
        return None


def _cell_room(e: _Env) -> Optional[float]:
    """Ngân sách ngày tối đa camp này còn được theo trần ô của writer: HARD_CELL_DAILY_CEILING_X × kế hoạch tháng ô ÷
    số ngày tháng − Σ ngân sách ngày các camp ENABLED khác của ô (plan() đưa vào CampaignInputs). Engine tính trước để
    đề xuất không bị writer từ chối CELL_CEILING. None khi không có Σ (gọi plan_campaign trực tiếp) hoặc không đọc
    được hằng số / kế hoạch (người gọi phân biệt hai trường hợp)."""
    others = e.inputs.cell_budget_sum
    mb, dim, x = _f(e.cellm.monthly_budget), int(e.cellm.days_in_month or 0), _writer_cell_x()
    if others is None or mb is None or mb <= 0 or dim <= 0 or x is None or e.inputs.cell_budget_unknown:
        return None
    return BL.cell_daily_ceiling(mb, dim, x) - float(others)


def _plan_cap(e: _Env) -> Optional[float]:
    """Kế hoạch tháng của ô × min(1, k LTV/CAC) (§B.3.4; k = cellm.budget_factor của value_guard)."""
    mb = _f(e.cellm.monthly_budget)
    if mb is None:
        return None
    k = _f(e.cellm.budget_factor)
    return mb * min(1.0, k) if k is not None and k > 0 else mb


def _r4_note(e: _Env, bc: _BudgetCtx, rule: R, imp: Optional[dict]) -> str:
    """Câu tiếng Việt cho người duyệt: cổng tiền lệ / ước theo hệ số danh mục / CPI biên ngầm định của thang vừa xong."""
    from uac_autopilot import report as _R   # số kiểu Việt
    cur = e.currency
    pr = bc.precedent or {}
    parts = []
    if pr.get("block"):
        if pr.get("m_camp") is not None:
            parts.append(f"Cổng tiền lệ CPI biên: CPI7 {_R._money(e.m.cpi7.value)} {cur} × hệ số "
                         f"{_R._num(pr.get('m_camp'), 2)} ({pr.get('n')} lần người tăng ngân sách đo được) = CPI biên "
                         f"dự kiến {_R._money(pr.get('expected_mcpi'))} {cur}, vượt ngưỡng {_R._money(pr.get('limit'))}"
                         f" {cur} — không tự tăng, cần PIC ô duyệt.")
        else:
            parts.append(f"Cổng tiền lệ CPI biên: {pr.get('why')} — không tự tăng, cần PIC ô duyệt.")
    elif pr.get("m_camp") is None and pr.get("portfolio_mcpi") is not None:
        parts.append(f"CPI biên ước theo hệ số danh mục {_R._num(e.policy.get('scale_v3.precedent_portfolio_x'), 2)} = "
                     f"{_R._money(pr.get('portfolio_mcpi'))} {cur}, chưa có tiền lệ riêng ({pr.get('n')} lần đo).")
    elif pr.get("m_camp") is not None:
        parts.append(f"CPI biên dự kiến theo tiền lệ của camp {_R._money(pr.get('expected_mcpi'))} {cur} "
                     f"({pr.get('n')} lần đo, trong ngưỡng {_R._money(pr.get('limit'))} {cur}).")
    if imp is not None and imp.get("value") is not None:
        parts.append(f"CPI biên ngầm định của thang vừa xong {_R._money(imp.get('value'))} {cur}"
                     + (" — dưới ngưỡng đo được (Δinstall nhỏ hơn mức thay đổi nhỏ nhất đo được của camp)."
                        if imp.get("below_mde") else "."))
    if rule is R.R4_SCALE_PROPOSE:
        parts.append("Bước vượt thang +" + _R._num(bc.cfg["ladder_max_pct"]) + "% so mốc hoặc qua điểm bão hoà — chỉ đề "
                     "xuất, PIC ô duyệt.")
    return " ".join(parts)


def _r4(e: _Env) -> Optional[T.Proposal]:
    """R4 tăng ngân sách v3 (§B.3.1–B.3.6): A (chỉ ngày sau lần đổi) + B (CPI7 < tCPA, ≤ KPI; CPI14 ≤ KPI) → +10% / +20%
    (choose_step theo chất lượng + A mạnh), nhịp 3 / 7 ngày, thang ≤ +30% so mốc 28 ngày, điểm bão hoà; chạm trần thang
    (đã GIỮ) / bão hoà → R4_SCALE_PROPOSE (T1). Dự phóng vượt kế hoạch × min(1, k) → R4_SCALE_BEYOND. Evidence mang
    `cum28_x` (classify: > × 1,5 → T1) và `precedent_block` (classify: T1). Luỹ kế > × 2,0 → không đề xuất."""
    m = e.m
    if F.DAILY_BUDGET not in e.levers or not _f(m.budget):
        return None
    if e.campaign.registered and e.campaign.purpose == "test":
        return None                                     # camp test không nhận R4 (§D.5; writer TEST_FROZEN)
    bc = _bctx_safe(e)
    if bc is None or not bc.held.held:
        return None
    ok, _why = BL.cpi_gate(cpi7=m.cpi7.value, cpi14=m.cpi14.value, kpi=e.kpi, target=m.tcpa, cfg=bc.cfg)
    if not ok:
        return None
    if bc.response_block:
        e.inputs.notes.append("R4: camp hết ngân sách + CPI đạt nhưng lần tăng gần đây chi không ăn thêm (phản ứng dưới "
                              f"{bc.cfg['min_spend_response']}) — không còn bị ngân sách giữ, không tăng")
        return None
    lad = bc.ladder
    prev = (bc.verdict_last or "NONE") if (lad is not None and lad.closed) else bc.verdict_last
    strong = BL.strong_ok(held=bc.held, cpi7_hi80=m.cpi7.hi, cpi14=m.cpi14.value, kpi=e.kpi, quality=bc.quality,
                          saturated=bc.sat_level is not None, prev_verdict=prev, cfg=bc.cfg)
    step = BL.choose_step(strong=strong, quality=bc.quality, cfg=bc.cfg)
    if step is None:
        if bc.quality in (T.QualityState.INSUFFICIENT.value, T.QualityState.NO_BASELINE.value):
            e.inputs.notes.append(f"R4: chất lượng {T.QUALITY_LABEL_VI[T.QualityState(bc.quality)]} — không tăng ngân "
                                  "sách (chỉ MẤT DỮ LIỆU mới được +10%, §B.3.3)")
        return None
    if not BL.spacing_ok(bc.last_up, now=e.as_of, cfg=bc.cfg):
        return None
    b = float(m.budget)
    s = BL.clamp_to_ladder(step, lad, b, bc.cfg)
    if s is not None and bc.sat_level is not None:
        s = BL.clamp_to_ceiling(s, b, bc.sat_level, bc.cfg)
    rule = R.R4_SCALE_BUDGET
    if s is None and bc.quality != "GREEN":
        # budget BUD-6 (vòng chốt): đề xuất vượt thang (+30%) đòi chất lượng XANH — G17 chỉ cho MẤT DỮ LIỆU bước
        # ≤ quality_missing_max_step_pct, nên đề xuất ở đây chắc chắn bị chặn và chiếm suất "một lệnh / camp / lượt"
        lbl = {"MISSING": "MẤT DỮ LIỆU / chưa đo cấp camp", "AMBER": "VÀNG", "RED": "ĐỎ"}.get(str(bc.quality),
                                                                                         str(bc.quality))
        e.inputs.notes.append(f"R4: thang đã chạm trần mà chất lượng {lbl} — không đề xuất vượt thang (+30% đòi XANH)")
        return None
    if s is None:
        ps = BL.propose_step(held=bc.held, ladder=lad, verdict_last=bc.verdict_last, cfg=bc.cfg, cpi7_hi80=m.cpi7.hi,
                             kpi=e.kpi, saturated=bc.sat_level is not None)
        if ps is None:
            e.inputs.notes.append(f"R4: thang đã chạm trần +{bc.cfg['ladder_max_pct']}% so mốc hoặc chạm điểm bão hoà — "
                                  "chưa đủ điều kiện đề xuất vượt (cần A mạnh, CPI7_hi80 ≤ "
                                  f"{bc.cfg['propose_cpi7_hi80_max_x_kpi']} × KPI, thang được GIỮ)")
            return None
        s, rule = ps, R.R4_SCALE_PROPOSE
    room = _cell_room(e)
    if room is not None and b * (1.0 + s) > room + 1e-6:
        # trần ô của writer (HARD_CELL_DAILY_CEILING_X × kế hoạch ngày): cắt bước cho vừa, còn < min_step → không đề xuất
        s = BL.clamp_to_ceiling(s, b, room, bc.cfg)
        if s is None:
            e.inputs.notes.append("R4: Σ ngân sách ngày các camp đang chạy của ô đã chạm trần ô của writer — không tăng")
            return None
    elif room is None and (e.inputs.cell_budget_sum is not None or e.inputs.cell_budget_unknown):
        unk = e.inputs.cell_budget_unknown
        e.inputs.notes.append("R4: không đọc được trần ô của writer" + (
            f" (không đọc được ngân sách ngày của camp {', '.join(unk)} cùng ô)" if unk else "")
            + " — không tăng (đọc lỗi = từ chối)")
        return None
    after = _fit(e, F.DAILY_BUDGET, b, b * (1.0 + s))
    if after is None or after <= b * (1.0 + 1e-6):
        return None
    if room is not None and after > room + 1e-6:
        grid = _grid(e.policy, e.currency, F.DAILY_BUDGET)
        after = snap(room, grid, "down") if grid else room
        if after <= b * (1.0 + 1e-6):
            return None
    days28 = int(bc.cfg["anchor_floor_days"])
    cum = BL.cum28_x(after, bc.points, now=e.as_of, days=days28)
    ac = e.policy.get("auto_caps") or {}
    gate = BL.cum28_gate(cum, auto_x=float(ac["cum28_budget_auto_x"]), approve_x=float(ac["cum28_budget_total_x"]))
    if gate == "FORBIDDEN":
        e.inputs.notes.append("R4: luỹ kế 28 ngày " + (f"×{cum:.2f}" if cum is not None else "không tính được")
                              + f" vượt trần ×{ac['cum28_budget_total_x']} — không đề xuất")
        return None
    over = _overspend(e, after - b)
    cap = _plan_cap(e)
    within = over["projected_after"] is not None and cap is not None and float(over["projected_after"]) <= cap + 1e-6
    if rule is R.R4_SCALE_BUDGET and not within:
        rule = R.R4_SCALE_BEYOND
    imp = (S.implied_mcpi_window(bc.points, start=lad.start, end=m.window_end, days=int(bc.cfg["eval_window_days"]),
                                 phi=float(m.phi or 1.0)) if lad is not None else None)
    pr = bc.precedent or {}
    extra = {**_v3_evidence(e, bc), **over, "plan_cap": _r(cap), "cum28_x": _r(cum), "cum28_class": gate,
             "floor28": _r(BL.floor28(bc.points, now=e.as_of, days=days28)), "step_pct_target": _r(step * 100.0, 2),
             "step_strong": strong, "ladder_anchor": _r(lad.next_anchor if lad is not None else b),
             "precedent_block": bool(pr.get("block")), "expected_marginal_cpi": _r(pr.get("expected_mcpi")),
             "precedent": {k: (_r(v) if isinstance(v, float) else v) for k, v in pr.items()},
             "implied_mcpi": _r((imp or {}).get("value")), "implied_mcpi_label": (imp or {}).get("label") or None,
             "implied_mcpi_detail": ({k: (_r(v) if isinstance(v, float) else v) for k, v in imp.items()}
                                     if imp is not None else None)}
    note = _r4_note(e, bc, rule, imp)
    if note:
        extra["note_vi"] = note
    return _make(e, rule, F.DAILY_BUDGET, b, after, extra=extra)


def _envelope_share(e: _Env) -> Optional[float]:
    c = e.cellm
    if c.envelope_day is None:
        return None
    own = float(e.m.expected_spend if e.m.expected_spend is not None else e.m.spend_avg7)
    return float(c.envelope_day) - (float(c.expected_spend_day) - own)


def _tcpa_up(e: _Env, step_pct: float, rule: R, extra: Optional[dict] = None) -> Optional[T.Proposal]:
    m = e.m
    t = float(m.tcpa)
    grid = _grid(e.policy, e.currency, F.TARGET_CPA)
    ceiling = min(float(_P(e.policy, "bid_scale.tcpa_new_max_x_kpi")) * e.kpi, e.cap_auto)
    target = t * (1.0 + step_pct / 100.0)
    if target > ceiling:
        target = snap(ceiling, grid, "down") if grid else ceiling
    after = _fit(e, F.TARGET_CPA, t, target)
    if after is None or after <= t * (1.0 + 1e-6) or after > ceiling + _EPS:
        return None
    x = after / t - 1.0
    eps, _src = e.eps_prior
    cpi = m.cpi7.value
    mc = expected_mcpi_tcpa(cpi, x, eps) if cpi is not None else None
    if mc is None or mc > float(_P(e.policy, "scale.mcpi_max_x_kpi")) * e.kpi:
        return None
    if _tcpa_guards_ok(e, after):
        return None
    delta = float(m.spend_avg7) * ((1.0 + x) ** (1.0 + eps) - 1.0)
    return _make(e, rule, F.TARGET_CPA, t, after,
                 extra={"mcpi_expected": _r(mc), "x": _r(x), "auto_cap": _r(e.cap_auto), **_overspend(e, delta),
                        **(extra or {})})


def _r5(e: _Env) -> Optional[T.Proposal]:
    m, bs = e.m, e.policy.get("bid_scale") or {}
    if "D02" not in e.codes or F.TARGET_CPA not in e.levers or not _f(m.tcpa) or m.cpi7.value is None:
        return None
    if m.cpi7.value > float(bs["cpi7_max_x_kpi"]) * e.kpi:
        return None
    if not e.green() or not direction_allowed(e.q, T.Direction.UP, is_pressure=False):
        return None
    if _spacing_block(e, PRESSURE_RULES):
        return None
    # Điều kiện trước: ngân sách là trần chi cứng — ngân sách > phần phong bì hoặc > 1,5 × chi thực → kéo về trước
    if _f(m.budget):
        b = float(m.budget)
        share = _envelope_share(e)
        targets = []
        if b > float(bs["budget_over_spend_trim_x"]) * float(m.spend_avg7):
            targets.append(float(m.spend_avg7) / float(_P(e.policy, "metrics.u7_budget_limited")))
        if share is not None and share > 0 and b > share:
            targets.append(share)
        if targets:
            target = min(targets)
            if F.DAILY_BUDGET not in e.levers or target >= b:
                return None
            after = _fit(e, F.DAILY_BUDGET, b, target)
            return _make(e, R.R5_BUDGET_TRIM, F.DAILY_BUDGET, b, after,
                         extra={"envelope_share": _r(share), "trim_reason": "budget_above_spend_or_share"})
    return _tcpa_up(e, float(bs["tcpa_step_pct"]), R.R5_SCALE_BID)


def _r5b(e: _Env) -> Optional[T.Proposal]:
    """R5b bù volume: CHỈ nhánh tCPA (R5B_VOLUME_TCPA). Nhánh ngân sách R5B_VOLUME_BUDGET bị BỎ (SPEC v3 §B.3.10 —
    volume chậm mà hết ngân sách đã nằm trong A + B của R4 v3)."""
    m, v = e.m, e.policy.get("volume") or {}
    if "D17" not in e.codes:
        return None
    if not e.green() or not direction_allowed(e.q, T.Direction.UP, is_pressure=False):
        return None
    if "D02" in e.codes and F.TARGET_CPA in e.levers and _f(m.tcpa):
        if _spacing_block(e, PRESSURE_RULES):
            return None
        return _tcpa_up(e, float(v["tcpa_step_pct"]), R.R5B_VOLUME_TCPA)
    return None


# ----------------------------------------------------------------------------- R6
def pressure_tier(policy: T.PolicyBundle, installs_per_day: float) -> Optional[dict]:
    tiers = sorted(policy.get("pressure.tiers") or [], key=lambda t: -float(t["min_ipd"]))
    for t in tiers:
        if installs_per_day >= float(t["min_ipd"]):
            return t
    return None


def _r6(e: _Env) -> Optional[T.Proposal]:
    m, pr = e.m, e.policy.get("pressure") or {}
    if F.TARGET_CPA not in e.levers or not _f(m.tcpa):
        return None
    t = float(m.tcpa)
    pull = t > e.cap_auto + _EPS
    if not pull and e.regime not in (T.CellRegime.CPI_DOWN, T.CellRegime.NEUTRAL):
        return None
    if e.inputs.quality_level is T.QualityLevel.CAMPAIGN and not e.green():
        return None
    if not direction_allowed(e.q, T.Direction.DOWN, is_pressure=True):
        return None
    vv = pr.get("verdict") or {}
    if e.mem is not None:
        if _active_until(e.mem.pressure_stop_until, e.as_of):
            return None
        # bộ đếm phán xấu chỉ chặn khi mốc dừng 28 ngày còn hiệu lực hoặc chưa có mốc (plan §3.4: dừng 28 ngày,
        # không phải vĩnh viễn) — mốc đã qua thì bộ đếm hết tác dụng
        if e.mem.bad_verdicts_in_row >= int(vv["stop_after_bad_verdicts"]) and not e.mem.pressure_stop_until:
            return None
    if _spacing_block(e, R5_RULES):
        return None
    floor = tcpa_floor(e.cell, e.plan_month, e.campaign, e.mem, e.policy, as_of=e.as_of) \
        if e.cell is not None and e.plan_month is not None else float(pr["floor_x_kpi"]) * e.kpi
    grid = _grid(e.policy, e.currency, F.TARGET_CPA)
    if pull:
        target = snap(e.cap_auto, grid, "down") if grid else e.cap_auto
        target = max(target, floor)
        after = _fit(e, F.TARGET_CPA, t, target)
        if after is None or after >= t:
            return None
        if _tcpa_guards_ok(e, after):
            return None
        return _make(e, R.R6_PULL_TO_CAP, F.TARGET_CPA, t, after, extra={"floor": _r(floor),
                                                                         "auto_cap": _r(e.cap_auto)})
    # nhịp volume + network không xấu đi
    c = e.cellm
    cheap = c.cpi_mtd is not None and c.cpi_mtd <= float(pr["cheap_cpi_x_kpi"]) * e.kpi
    pace_min = float(pr["pace_min_if_cheap"] if cheap else pr["pace_min"])
    if c.pace is None or c.pace < pace_min:
        return None
    nd = e.inputs.network or {}
    dyp, scvr = _f(nd.get("content_conv_share_delta_pp")), _f(nd.get("search_cvr_rel"))
    if dyp is not None and dyp > float(pr["display_yt_share_max_pp"]):
        return None
    if scvr is not None and scvr < -float(pr["search_cvr_drop_max"]):
        return None
    # thang: volume ròng ≥ 0,85 × lúc bắt đầu thang
    if e.mem is not None and _f((e.mem.ladder_start or {}).get("conv_pd")):
        if m.installs_per_day < float(vv["ladder_min_net_volume"]) * float(e.mem.ladder_start["conv_pd"]):
            return None
    lad = (m.extra or {}).get("ladder") if isinstance(m.extra, Mapping) else None
    if isinstance(lad, Mapping) and lad.get("ok") is False:
        return None                                     # cả thang luỹ kế (có đối chứng) đã trượt → ngừng ép
    eps, eps_src = e.eps_prior
    if eps > float(vv["marginal_eps_max"]):
        return None                                     # prior nằm vùng HOÀN → không bước tiếp
    if m.binding is T.BindingState.SLACK:
        if m.cpi14.value is None:
            return None
        target = max(float(pr["slack_target_x_cpi14"]) * m.cpi14.value, floor,
                     t * (1.0 - float(pr["slack_t1_max_pct"]) / 100.0))
        after = _fit(e, F.TARGET_CPA, t, target)
        if after is None or after >= t * (1.0 - 1e-6) or _tcpa_guards_ok(e, after):
            return None
        return _make(e, R.R6_SLACK, F.TARGET_CPA, t, after, extra={"floor": _r(floor)})
    if m.binding is not T.BindingState.BINDING:
        return None
    tier = pressure_tier(e.policy, m.installs_per_day)
    if tier is None:
        return None                                     # volume thấp: chỉ theo dõi
    cadence = int(tier["cadence_days"])
    last = bot_changes(e.ledger, e.campaign.campaign_id, F.TARGET_CPA)
    if last and (_days_since(last[-1].ts, e.as_of) or 0) < cadence:
        return None
    step = float(tier["step_pct"])
    if eps > float(vv["keep_eps_max"]):
        step = step / 2.0                               # prior vùng BIÊN → nửa bước
    target = max(t * (1.0 + step / 100.0), floor)
    after = _fit(e, F.TARGET_CPA, t, target)
    if after is None or after >= t * (1.0 - 1e-6) or _tcpa_guards_ok(e, after):
        return None
    return _make(e, R.R6_PRESSURE, F.TARGET_CPA, t, after,
                 extra={"floor": _r(floor), "tier_class": tier.get("class"), "tier_min_ipd": tier.get("min_ipd"),
                        "tier_step_pct": tier.get("step_pct"), "cadence_days": cadence,
                        "step_pct_used": _r(step, 3)})


# §B.3.8: R1 → R2 → R3 → R4_BUDGET_DOWN → R4 tăng → R5 → R5b (chỉ tCPA) → R6; luật đầu tiên khớp thắng
_RULES: tuple[Callable[[_Env], Optional[T.Proposal]], ...] = (_r1, _r2, _r3, _r4_down, _r4, _r5, _r5b, _r6)


def _codes_for(cid: str, cell: Optional[str], flags: Sequence[T.Flag]) -> dict[str, dict]:
    out: dict[str, dict] = {}
    for f in flags:
        if f.campaign_id == cid or (f.campaign_id is None and cell is not None and f.cell == cell):
            out.setdefault(f.code.value, dict(f.detail or {}))
    return out


def _env(campaign: T.ManagedCampaign, *, ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle,
         metrics: T.CampaignMetrics, cell: T.CellMetrics, regime: T.CellRegime, quality: Optional[T.QualityVerdict],
         flags: Sequence[T.Flag], integrity: T.IntegrityResult, ledger: T.LedgerState, as_of: date,
         inputs: Optional[CampaignInputs]) -> Optional[_Env]:
    if not cell.valid or not _f(cell.kpi_cpi):
        return None
    cell_decl = control.cells.get(campaign.cell)
    pm = month_plan(control, campaign.cell, cell.month) if cell.month else None
    inp = inputs or CampaignInputs(quality_level=ctx.quality_level)
    return _Env(campaign=campaign, ctx=ctx, control=control, policy=policy, m=metrics, cellm=cell, cell=cell_decl,
                plan_month=pm, regime=regime, q=quality, codes=_codes_for(campaign.campaign_id, campaign.cell, flags),
                integrity=integrity, ledger=ledger, mem=ledger.memory.get(campaign.campaign_id), as_of=as_of,
                kpi=float(cell.kpi_cpi), inputs=inp)


def _pause_waiting(e: _Env) -> Optional[str]:
    """R3_PAUSE của camp đã đề xuất ở NGÀY TRƯỚC, trong approval.renotify_days ngày, mà chưa được duyệt (chờ / hết hạn
    không ai trả lời / bị từ chối / bị chặn) → lý do; None = không chờ. Đề xuất của CHÍNH hôm nay không tính (lượt POLL
    phải lập lại đúng kế hoạch sáng nay — G22); đã duyệt / đang chạy → None (không chen lệnh khác vào camp). Hết
    renotify_days → R3_PAUSE được đề xuất lại (thư nhắc)."""
    days = int(e.policy.get("approval.renotify_days") or 0)
    cid = e.campaign.campaign_id
    for a in e.ledger.actions.values():
        p = a.proposal
        if p.rule_id is not R.R3_PAUSE or p.campaign_id != cid:
            continue
        s = _days_since(a.created_at, e.as_of)
        if s is None or s <= 0 or s >= max(1, days):
            continue
        if a.state in (T.ActionState.PENDING_APPROVAL, T.ActionState.EXPIRED, T.ActionState.REJECTED,
                       T.ActionState.BLOCKED, T.ActionState.VETOED, T.ActionState.STALE):
            return f"{a.action_id} ({a.state.value}) chưa được duyệt"
    return None


def _floor_hold(e: _Env, prop: T.Proposal, fv: Mapping[str, Any]) -> Optional[T.Proposal]:
    """Lệnh giảm volume bị sàn volume giữ lại → việc tay FLOOR_HOLD (MANUAL) mang đủ số để người quyết."""
    from uac_autopilot import report as _R   # định dạng số kiểu Việt (không in float thô)
    cur = e.currency
    fld = prop.field.value if prop.field else ""
    if fv.get("review_hold"):
        txt = (f"Ô {e.campaign.cell} đang chờ xem lại KPI ({fv.get('review_hold')}): lệnh {prop.rule_id.value} "
               f"({_R.FIELD_LABEL.get(fld, fld)} {_R.field_value(fld, prop.before)} → "
               f"{_R.field_value(fld, prop.after)}) của camp {e.campaign.campaign_id} bị giữ lại — CPI "
               f"{_R._money(fv.get('cpi'))} {cur} chưa vượt trần chống đốt tiền {_R._money(fv.get('hard_max_cpi'))} "
               f"{cur}. Máy không siết thêm tới khi người trả lời thư xem lại KPI; người có thể tự quyết lệnh này.")
        floor = {k: _r(v) if isinstance(v, float) else v for k, v in fv.items()}
        return _make(e, R.FLOOR_HOLD, None, prop.before, prop.after, manual_text=txt, diag=[],
                     extra={"held_rule": prop.rule_id.value, "held_field": fld or None, "floor": floor,
                            "review_hold": fv.get("review_hold")})
    txt = (f"Sàn volume ô {e.campaign.cell}: lệnh {prop.rule_id.value} ({_R.FIELD_LABEL.get(fld, fld)} "
           f"{_R.field_value(fld, prop.before)} → {_R.field_value(fld, prop.after)}) bị giữ lại vì volume dự phóng "
           f"{_R._num(fv.get('projected_ipd'), 1)} install/ngày < sàn {_R._num(fv.get('floor_ipd'), 1)} install/ngày, "
           f"trong khi CPI {_R._money(fv.get('cpi'))} {cur} chưa vượt trần chống đốt tiền "
           f"{_R._money(fv.get('hard_max_cpi'))} {cur}. Máy không cắt thêm; người quyết giữ volume ở sàn hay chấp nhận "
           f"volume thấp hơn (sửa min_installs_per_day của ô trong control).")
    floor = {k: _r(v) if isinstance(v, float) else v for k, v in fv.items()}
    p = _make(e, R.FLOOR_HOLD, None, prop.before, prop.after, manual_text=txt, diag=[],
              extra={"held_rule": prop.rule_id.value, "held_field": fld or None, "floor": floor})
    return p


def _gate(e: _Env, prop: T.Proposal, fi: FreezeInfo, hold: Mapping[str, Any]
          ) -> tuple[Optional[T.Proposal], str, Optional[T.Proposal]]:
    """Cổng KPI-không-khả-thi cho một đề xuất → (đề xuất được đi | None, ghi chú, FLOOR_HOLD | None).
    (1) ô đang giữ chờ KPI_REVIEW → luật siết của ô dừng; (2) chặn R0/sổ (permitted); (3) sàn volume: MANUAL →
    FLOOR_HOLD (việc tay + P1), ALLOW_T1 → vẫn đi nhưng bậc T1 (classify đọc evidence.floor_verdict)."""
    if hold.get("hold") and prop.rule_id in KF.HOLD_RULES:
        return _review_hold(e, prop, fi, hold)
    why = permitted(prop, fi)
    if why:
        return None, f"{prop.rule_id.value} khớp nhưng bị chặn: {why}", None
    if hold.get("review_rejected") and not hold.get("review_pending") and prop.rule_id in KF.HOLD_RULES:
        # người đã TỪ CHỐI nâng KPI = phương án (b) "giữ KPI, chấp nhận volume thấp": sàn volume không giữ lệnh siết
        return prop, f"{prop.rule_id.value}: người đã chọn giữ KPI, chấp nhận volume ({hold.get('review_rejected')})", None
    try:
        fv = KF.floor_gate(prop, e.cellm, e.m, policy=e.policy, eps=e.eps_prior[0])
    except T.ConfigError as exc:
        # phanh/giảm không bị chặn bởi tính năng mới khi đọc lỗi (SPEC: fail-closed chỉ cho đường TĂNG / GHI chữ)
        return prop, f"không kiểm được sàn volume ({exc})", None
    if fv is None or fv.get("verdict") in ("ALLOW", "ALLOW_SAFETY"):
        return prop, "", None
    floor = {k: _r(v) if isinstance(v, float) else v for k, v in fv.items()}
    if fv.get("verdict") == "ALLOW_T1":
        prop.evidence = dict(prop.evidence or {}, floor_verdict="ALLOW_T1", floor=floor)
        return prop, f"{prop.rule_id.value} dưới sàn volume nhưng CPI vượt trần chống đốt tiền — cần T1", None
    return None, f"{prop.rule_id.value} bị sàn volume giữ lại", _floor_hold(e, prop, fv)


def _review_hold(e: _Env, prop: T.Proposal, fi: FreezeInfo, hold: Mapping[str, Any]
                 ) -> tuple[Optional[T.Proposal], str, Optional[T.Proposal]]:
    """Ô đang giữ chờ xem lại KPI (phản biện v2 B): luật siết của ô DỪNG nhưng KHÔNG im lặng, và trần chống đốt tiền
    vẫn sống (SPEC B/P2 + bất biến 7):
      · camp CPI14 > hard_max_cpi_x_kpi × KPI và lệnh là sửa CPI (R3_*) → vẫn đi, bậc T1 + P1 VOLUME_FLOOR_BREACH;
      · R3_* còn lại → việc tay FLOOR_HOLD (người quyết, kèm số) thay cho bỏ im;
      · R6_* (ép giá khi đang đạt) → chỉ ghi chú (ngừng ép trong lúc chờ KPI là đúng ý giữ)."""
    why_hold = str(hold.get("hold_why") or "ô đang chờ xem lại KPI")
    note = f"{prop.rule_id.value} dừng: {why_hold}"
    if prop.rule_id in PRESSURE_RULES:
        return None, note, None
    try:
        hard_x = float(KF.params(e.policy)["hard_max_cpi_x_kpi"])
    except (T.ConfigError, KeyError, TypeError, ValueError):
        hard_x = None
    kpi = _f(hold.get("kpi")) or e.kpi
    cpi = (e.m.cpi14.value if e.m is not None and e.m.cpi14 is not None else None) or _f(hold.get("cpi14"))
    hard = hard_x * kpi if hard_x and kpi else None
    try:
        fv = KF.floor_gate(prop, e.cellm, e.m, policy=e.policy, eps=e.eps_prior[0]) or {}
    except T.ConfigError:
        fv = {}
    fv = dict(fv, cpi=cpi, kpi=kpi, hard_max_cpi=hard, review_hold=why_hold)
    floor = {k: _r(v) if isinstance(v, float) else v for k, v in fv.items()}
    if hard is not None and cpi is not None and cpi > hard:
        blocked = permitted(prop, fi)
        if blocked:
            return None, f"{prop.rule_id.value} khớp nhưng bị chặn: {blocked}", None
        prop.evidence = dict(prop.evidence or {}, floor_verdict="ALLOW_T1", floor=floor, review_hold=why_hold)
        return prop, (f"{prop.rule_id.value}: ô đang chờ xem lại KPI nhưng CPI camp vượt trần chống đốt tiền — "
                      "vẫn đề xuất, cần T1"), None
    return None, note, _floor_hold(e, prop, fv)


def _plan_campaign(campaign: T.ManagedCampaign, **kw: Any) -> tuple[Optional[T.Proposal], str]:
    inputs: Optional[CampaignInputs] = kw.get("inputs")
    e = _env(campaign, **kw)
    if e is None:
        return None, "ô không hợp lệ hoặc thiếu KPI tháng — chỉ báo cáo"
    fi = ledger_restrictions(campaign, e.m, e.ledger, as_of=e.as_of, policy=e.policy)
    if inputs is not None and inputs.freeze is not None:
        fi = inputs.freeze.merge(fi) if inputs.freeze is not fi else fi
    hold = e.cellm.feasibility or {}
    notes: list[str] = []

    def _done(out: Optional[T.Proposal]) -> tuple[Optional[T.Proposal], str]:
        return out, "; ".join(n for n in notes if n)

    for rule in _RULES:
        prop = rule(e)
        if prop is None:
            continue
        if prop.rule_id is R.R3_PAUSE:
            waiting = _pause_waiting(e)
            if waiting:
                out, note, held = None, f"R3_PAUSE {waiting} — rơi xuống sửa tCPA/ngân sách", None
            else:
                out, note, held = _gate(e, prop, fi, hold)
            if out is not None:
                notes.append(note)
                return _done(out)
            if held is not None and inputs is not None:
                inputs.held.append(held)
            notes.append(note)
            if held is not None and (held.evidence or {}).get("review_hold"):
                return _done(None)          # ô chờ xem lại KPI: một việc tay cho camp là đủ, không rơi xuống lệnh siết khác
            # P5 (rep_39 §6): tắt camp đang chờ duyệt / bị chặn / bị sàn giữ → hạ tCPA (hoặc cắt ngân sách)
            alt = _r3(e, allow_pause=False)
            if alt is None:
                return _done(None)
            prop = alt
        out, note, held = _gate(e, prop, fi, hold)
        if held is not None and inputs is not None:
            inputs.held.append(held)
        notes.append(note)
        return _done(out)
    return _done(None)


def plan_campaign(campaign: T.ManagedCampaign, *, ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle,
                  metrics: T.CampaignMetrics, cell: T.CellMetrics, regime: T.CellRegime,
                  quality: Optional[T.QualityVerdict], flags: Sequence[T.Flag], integrity: T.IntegrityResult,
                  ledger: T.LedgerState, as_of: date, inputs: Optional[CampaignInputs] = None) -> Optional[T.Proposal]:
    """R1 phanh → R2 chất lượng → R3 sửa → R4_BUDGET_DOWN → R4 tăng ngân sách v3 → R5 scale giá (+ R5_BUDGET_TRIM) →
    R5b bù volume (chỉ tCPA) → R6 ép CPI (bậc theo install/ngày; slack; kéo về trần 0,90 × KPI). `inputs` (tuỳ chọn):
    hạn chế R0 + ngày dữ liệu (luật ngân sách v3 đọc chuỗi ngày chi / ngân sách từ đây — thiếu thì A không đạt) +
    chênh network + ảnh chụp cài đặt hôm nay do plan() dựng; thiếu → chỉ áp hạn chế suy từ sổ."""
    prop, _ = _plan_campaign(campaign, ctx=ctx, control=control, policy=policy, metrics=metrics, cell=cell,
                             regime=regime, quality=quality, flags=flags, integrity=integrity, ledger=ledger,
                             as_of=as_of, inputs=inputs)
    return prop


# ----------------------------------------------------------------------------- toàn sản phẩm
def cell_live_budgets(control: T.ControlFile, bundle: T.FactsBundle, metrics: Mapping[str, T.CampaignMetrics]
                      ) -> dict[str, tuple[str, float]]:
    """{camp: (ô, ngân sách ngày live)} của camp đang chạy tính vào trần ô writer HARD_CELL_DAILY_CEILING_X (R4 tính
    trước): camp control (ngân sách từ chỉ số camp) + camp `unmanaged_assign` của ô (BUD-7 — writer
    cell_terms_from_control cộng cả chúng; ngân sách ngày mới nhất trong bảng sự kiện). Trạng thái chưa đọc được → tính
    là đang chạy (phía an toàn: ít chỗ hơn).

    budget BUD-7 (vòng chốt): ngân sách lấy theo thứ tự chỉ số camp → ảnh chụp cài đặt (settings_latest,
    campaignBudget.amountMicros — như watch._budget_now) → dòng ngày mới nhất. Camp có thể đang ENABLED mà không đọc được
    ngân sách → giá trị None ("không biết"): plan() không tính được Σ ô → R4 không tăng (đọc lỗi = từ chối), không bao
    giờ coi là 0."""
    def budget_of(cid0: str) -> Optional[float]:
        m0 = metrics.get(cid0)
        snap = _f(((bundle.settings_latest or {}).get(cid0) or {}).get("campaignBudget.amountMicros"))
        rows0 = [d for d in bundle.days if d.campaign_id == cid0 and _f(d.budget)]
        return (_f(m0.budget) if m0 is not None else None) or snap or \
            (float(max(rows0, key=lambda d: d.date).budget) if rows0 else None)

    live: dict[str, tuple[str, Optional[float]]] = {}
    for cid0, mc0 in control.campaigns.items():
        st0 = _latest_settings(bundle, cid0)[1]
        if str(st0 or "ENABLED").upper() == "ENABLED":
            rec0 = mc0.struct_record if isinstance(getattr(mc0, "struct_record", None), Mapping) else {}
            b0 = budget_of(str(cid0)) or _f(rec0.get("daily_budget"))   # camp máy tạo chưa vào ảnh chụp: mức lúc tạo
            live[cid0] = (str(mc0.cell), float(b0) if b0 else None)
    for cid0, cell0 in sorted((getattr(control, "unmanaged_assign", None) or {}).items()):
        cid0 = str(cid0)
        if cid0 in live or str(cell0) not in control.cells:
            continue
        st0 = _latest_settings(bundle, cid0)[1]
        if str(st0 or "ENABLED").upper() == "ENABLED":
            b0 = budget_of(cid0)
            live[cid0] = (str(cell0), float(b0) if b0 else None)
    return live


def _latest_settings(bundle: T.FactsBundle, cid: str) -> tuple[list[str], Optional[str], Optional[str]]:
    rows = [d for d in bundle.days if d.campaign_id == cid]
    last = max(rows, key=lambda d: d.date) if rows else None
    labels = list(last.labels) if last is not None else []
    status = last.status if last is not None else None
    prim = last.primary_status if last is not None else None
    snap_row = (bundle.settings_latest or {}).get(cid) or {}
    if snap_row:
        ln = snap_row.get("label_names")
        if ln:
            labels = [x for x in str(ln).split("|") if x]
        status = snap_row.get("campaign.status") or status
        prim = snap_row.get("campaign.primaryStatus") or prim
    return labels, status, prim


def _manual(e: _Env, rule: R, text: str, codes: Sequence[str]) -> T.Proposal:
    p = _make(e, rule, None, None, None, manual_text=text, diag=codes)
    assert p is not None
    return p


_STRENGTH_ORDER = ("POOR", "AVERAGE", "GOOD", "EXCELLENT", "PENDING", "NO_ADS", "UNSPECIFIED", "UNKNOWN")


def _asset_brief(e: _Env, det: Mapping[str, Any]) -> str:
    """Brief R9_ASSET dựng TẤT ĐỊNH từ số asset tuần (m.extra của facts.load_assets) + chi tiết D11/D12: theo từng
    loại asset, thay tối đa ≤ 2/5 headline, ≤ 2/5 description, ≤ 30% ảnh/video (yếu nhất trước, rồi slot chết); asset
    bị từ chối sửa/thay trước; ad strength hiện tại; định dạng thiếu. Chỉ mã asset + số — không chép chữ asset.
    Chủ đề cốt lõi (product_core, SPEC v2 §A): dòng chữ mang chủ đề mà gỡ đi làm camp dưới tối thiểu → GIỮ; D21 → dòng
    "thiếu chủ đề cốt lõi" kèm thuật ngữ khai trong product_core."""
    from uac_autopilot import facts as FX
    ex = e.m.extra or {}
    assets = list(ex.get("assets") or [])
    n_by_type: dict[str, int] = {}
    for a in assets:
        n_by_type[str(a.get("field_type") or "?")] = n_by_type.get(str(a.get("field_type") or "?"), 0) + 1
    cand: dict[str, list[str]] = {}
    for w in sorted(det.get("weak") or [], key=lambda x: (x.get("ipm") is None, x.get("ipm") or 0.0)):
        cand.setdefault(str(w.get("field_type") or "?"), []).append(str(w.get("asset_id")))
    for d in det.get("dead_slots") or []:
        lst = cand.setdefault(str(d.get("field_type") or "?"), [])
        if str(d.get("asset_id")) not in lst:
            lst.append(str(d.get("asset_id")))
    parts = []
    kept_all: list[dict[str, Any]] = []
    for ft in sorted(cand):
        n = n_by_type.get(ft, len(cand[ft]))
        cap = FX.asset_replace_cap(ft, n)
        # chủ đề cốt lõi (product_core): dòng chữ mà gỡ đi làm độ phủ < tối thiểu thì GIỮ (fail-closed khi không
        # kiểm được) — core_text.split_candidates; ảnh/video chọn như cũ
        pick, kept = _CT.split_candidates(e.control, ex, ft, cand[ft], cap,
                                          campaign_id=e.campaign.campaign_id)   # 6.6: camp không role core không ép
        kept_all.extend({**k, "field_type": ft} for k in kept)
        if pick:
            parts.append(f"{ft} thay {len(pick)}/{n} (asset {', '.join(pick)})")
        elif kept and cap > 0:
            parts.append(f"{ft}: {len(cand[ft])} asset yếu nhưng phải giữ (chủ đề cốt lõi) — THÊM mới trước, chưa gỡ")
        else:
            parts.append(f"{ft}: {len(cand[ft])} asset yếu nhưng chỉ có {n} asset — THÊM mới trước, chưa gỡ")
    nets = det.get("networks") or []
    win = ex.get("asset_window") or []
    head = f"Brief xoay asset (số asset {win[0]}→{win[1]})" if len(win) == 2 else "Brief xoay asset"
    lines = [head + ": " + ("; ".join(parts) if parts else "chưa có số asset theo loại — xem IPM theo network") + "."]
    dis = list(ex.get("assets_disapproved") or [])
    if dis:
        lines.append(f"Asset bị từ chối (sửa hoặc thay trước): {', '.join(dis[:10])}"
                     + (f" và {len(dis) - 10} asset khác" if len(dis) > 10 else "") + ".")
    st = ex.get("ad_strength") or {}
    if st:
        order = sorted(st, key=lambda k: _STRENGTH_ORDER.index(k) if k in _STRENGTH_ORDER else len(_STRENGTH_ORDER))
        lines.append("Ad strength hiện tại: " + ", ".join(f"{k} ×{st[k]}" for k in order)
                     + " — đổi xong phải đạt từ GOOD trở lên.")
    if nets:
        lines.append("Creative mỏi theo network: " + ", ".join(
            f"{x.get('network')} IPM {float(x.get('ipm_rel') or 0) * 100:+.0f}%" for x in nets) + ".")
    if kept_all:
        lines.append("Giữ, không gỡ (chủ đề cốt lõi của sản phẩm): " + "; ".join(
            f"{k['field_type']} asset {k['asset_id']} — {k['why']}"
            + (f" ('{', '.join(k['themes'])}')" if k.get("themes") else "") for k in kept_all[:6])
                     + (f" và {len(kept_all) - 6} asset khác" if len(kept_all) > 6 else "") + ".")
    for g in det.get("core_gaps") or []:
        terms = _CT.theme_terms(e.control, str(g.get("theme")))
        lines.append(f"Thiếu chủ đề cốt lõi '{g.get('theme')}': {g.get('field')} có {g.get('have')}/{g.get('min')} "
                     f"dòng tối thiểu — thêm dòng mang chủ đề này"
                     + (f" (thuật ngữ: {', '.join(terms)})" if terms else "") + ".")
    lines.append("Thêm asset mới trước khi gỡ, giữ đủ tỉ lệ khung. Định dạng thiếu: "
                 + (", ".join(det.get("formats_missing") or []) or "không") + ".")
    return " ".join(lines)


def _r9(e: _Env, multi_country_undeclared: bool) -> list[T.Proposal]:
    from uac_autopilot import report as _R   # số kiểu Việt trong chữ việc tay (không in float thô — E1, rep_39 §4)
    out: list[T.Proposal] = []
    c = e.codes
    if "D11" in c or "D12" in c or "D21" in c:
        det = {**c.get("D11", {}), **c.get("D12", {})}
        if "D21" in c:
            det["core_gaps"] = list((c.get("D21") or {}).get("gaps") or [])
        out.append(_manual(e, R.R9_ASSET, _asset_brief(e, det), [x for x in ("D11", "D12", "D21") if x in c]))
    if "D13" in c or multi_country_undeclared:
        det = c.get("D13", {})
        out.append(_manual(e, R.R9_GEO,
                           f"Tách hoặc giới hạn geo: chi ngoài nước mục tiêu "
                           f"{_R._ratio_pct(det.get('offgeo_spend_share'))}, nước "
                           f"CPI cao: {len(det.get('bad_countries') or [])}."
                           + (" Camp nhiều nước nhưng ô không khai đa quốc gia — chỉ đề xuất MANUAL."
                              if multi_country_undeclared else ""), ["D13"] if "D13" in c else []))
    if "D14" in c:
        det = c["D14"]
        out.append(_manual(e, R.R9_FORMAT,
                           f"Định dạng creative: tỉ trọng chi YouTube/Display "
                           f"+{_R._num(det.get('content_spend_share_delta_pp'), 1)} điểm % trong khi CVR "
                           f"{_R._pct(_f(det.get('cvr_rel')) * 100.0 if _f(det.get('cvr_rel')) is not None else None, 1, signed=True)}"
                           f" — xem lại video/ảnh theo network.", ["D14"]))
    if "D15" in c:
        det = c["D15"]
        # SPEC v3 §C.4.1 mục 7: D15 KHÔNG miễn cho camp nào — camp test / chuyên đề máy tạo đã ≥ 50 × tCPA lúc tạo, nên
        # D15 trên chúng nghĩa là ngân sách bị hạ sau đó (đúng lúc cần cảnh báo)
        machine = (" Camp do máy tạo (" + str(e.campaign.purpose) + ") — lúc tạo đã ≥ "
                   + _R._num(det.get("min_x_tcpa"), 0)
                   + " × tCPA, ngân sách đã bị hạ sau đó.") if e.campaign.registered and e.campaign.purpose else ""
        out.append(_manual(e, R.R9_CONSOLIDATE,
                           f"Gộp hoặc cấp vốn camp thiếu ngân sách: ngân sách = {_R._num(det.get('budget_x_tcpa'), 1)}"
                           f" × tCPA." + machine,
                           ["D15"]))
    q = e.q
    if q is not None and q.state is T.QualityState.RED and q.cause is T.QualityCause.TRAFFIC_QUALITY and \
            _red_weeks(e) >= int(_P(e.policy, "quality_rules.red_persist_weeks_for_cut")):
        out.append(_manual(e, R.R9_QUALITY_GOAL,
                           "Thử mục tiêu chất lượng (cần T2): nhân bản camp với goal install của user có khả năng làm "
                           "in-app action, camp cũ và bản nhân mỗi bên một nửa ngân sách trong 28 ngày, chấm bằng "
                           "CPR3 và activated-D3. Không đổi goal tại chỗ.", ["D09"]))
    return out


def _r8(cell_id: str, envs: list[tuple[_Env, FreezeInfo]], policy: T.PolicyBundle) -> list[T.Proposal]:
    ra = policy.get("realloc") or {}
    a_c, b_c = [], []
    for e, fi in envs:
        m = e.m
        if "D01" not in e.codes or F.DAILY_BUDGET not in e.levers or not _f(m.budget) or m.cpi7.value is None:
            continue
        if not e.green():
            continue
        b_c.append((e, fi))
        if m.mcpi is not None and m.mcpi.usable and m.mcpi.value is not None and m.mcpi.value <= e.kpi:
            a_c.append((e, fi))
    if not a_c or not b_c:
        return []
    a, fa = min(a_c, key=lambda x: x[0].m.cpi7.value)
    b, fb = max(b_c, key=lambda x: x[0].m.cpi7.value)
    if a is b or not a.m.cpi7.value < float(ra["cpi_ratio_max"]) * b.m.cpi7.value:
        return []
    bb, ab = float(b.m.budget), float(a.m.budget)
    cut_after = _fit(b, F.DAILY_BUDGET, bb, bb * (1.0 - float(ra["share_pct"]) / 100.0))
    if cut_after is None:
        return []
    moved = bb - cut_after
    add_after = _fit(a, F.DAILY_BUDGET, ab, ab + moved)
    if add_after is None or add_after - ab > moved + _EPS:
        return []
    pair = {"cell": cell_id, "cut_campaign_id": b.campaign.campaign_id, "add_campaign_id": a.campaign.campaign_id,
            "moved": _r(moved), "cpi7_ratio": _r(a.m.cpi7.value / b.m.cpi7.value)}
    cut = _make(b, R.R8_REALLOC_CUT, F.DAILY_BUDGET, bb, cut_after, extra={"r8_pair": {**pair, "role": "CUT"}})
    # cặp dời trong ô: tổng chi không đổi → Δchi/ngày của vế ADD tính là 0 khi phân lớp vượt chi
    add = _make(a, R.R8_REALLOC_ADD, F.DAILY_BUDGET, ab, add_after,
                extra={"r8_pair": {**pair, "role": "ADD"}, "delta_spend_day": 0.0})
    if cut is None or add is None or permitted(cut, fb) or permitted(add, fa):
        return []
    return [cut, add]


def _green_streak(cell_id: str, envs: list[tuple[_Env, FreezeInfo]], ledger: T.LedgerState, as_of: date) -> int:
    """Số kỳ (tuần) XANH liên tiếp của ô: kỳ hiện tại (mọi camp XANH) + các tuần trước có đề xuất mang quality XANH
    và không có đề xuất VÀNG/ĐỎ."""
    if not envs or not all(e.green() for e, _ in envs):
        return 0
    ids = {e.campaign.campaign_id for e, _ in envs}
    weeks: dict[int, set[str]] = {}
    for a in ledger.actions.values():
        p = a.proposal
        if p.campaign_id in ids and p.quality_state is not None:
            s = _days_since(a.created_at, as_of)
            if s is not None and s >= 7:
                weeks.setdefault(s // 7, set()).add(p.quality_state.value)
    run, k = 1, 1
    while k in weeks and weeks[k] == {T.QualityState.GREEN.value}:
        run += 1
        k += 1
    return run


def _envelope(cell_id: str, envs: list[tuple[_Env, FreezeInfo]], regime: T.CellRegime, cellm: T.CellMetrics,
              ledger: T.LedgerState, policy: T.PolicyBundle, as_of: date) -> list[T.Proposal]:
    out: list[T.Proposal] = []
    if not envs or not cellm.valid or not _f(cellm.kpi_cpi) or not _f(cellm.monthly_budget):
        return out
    e0 = envs[0][0]
    k, mb = float(cellm.kpi_cpi), float(cellm.monthly_budget)
    ee = policy.get("envelope_expand") or {}
    if regime is T.CellRegime.CPI_DOWN and cellm.cpi14_hi80 is not None and \
            cellm.cpi14_hi80 <= float(ee["cpi14_hi80_max_x_kpi"]) * k:
        d01 = [e for e, _ in envs if "D01" in e.codes and e.m.mcpi is not None and e.m.mcpi.usable
               and e.m.mcpi.value is not None and e.m.mcpi.value <= k and _f(e.m.budget)]
        streak = _green_streak(cell_id, envs, ledger, as_of)
        if d01 and streak >= int(ee["green_periods"]):
            remaining = max(0, int(cellm.days_in_month) - int(cellm.days_elapsed))
            step = float(_P(policy, "scale.budget_step_pct")) / 100.0
            need = sum(float(e.m.budget) * step for e in d01) * remaining
            pct = need / mb * 100.0
            if pct > 0:
                p = _make(e0, R.ENVELOPE_EXPAND, None, _r(mb, 2), _r(mb + need, 2), diag=["D01"],
                          manual_text=(f"Mở rộng phong bì ô {cell_id}: +{pct:.1f}% trần tháng "
                                       f"({_r(need, 2)} {e0.currency}) cho {len(d01)} camp bị giới hạn ngân sách "
                                       f"với mCPI ≤ KPI; CPI14_hi80 ô = {_r(cellm.cpi14_hi80)}."),
                          extra={"cell": cell_id, "expand_pct": _r(pct, 2), "expand_amount": _r(need, 2),
                                 "green_streak": streak, "campaigns": [e.campaign.campaign_id for e in d01]})
                if p is not None:
                    p.campaign_id, p.customer_id, p.app_id = "", "", ""
                    out.append(p)
    # Ratchet tháng (T3): cuối tháng, CPI thực ≤ 0,85 × KPI, chi ≥ 95% trần, volume đạt kế hoạch
    rt = policy.get("ratchet") or {}
    tail = int((policy.global_ or {}).get("no_auto_increase_last_days_of_month") or 0)
    month_end = int(cellm.days_in_month) - int(cellm.days_elapsed) <= tail
    already = any(a.proposal.rule_id is R.RATCHET and a.proposal.cell == cell_id
                  and str(a.created_at)[:7] == as_of.isoformat()[:7] for a in ledger.actions.values())
    if month_end and not already and cellm.cpi_mtd is not None and cellm.projected_month_spend is not None \
            and cellm.pace is not None and cellm.cpi_mtd <= float(rt["cpi_month_max_x_kpi"]) * k \
            and cellm.projected_month_spend >= float(rt["spend_min_share"]) * mb and cellm.pace >= 1.0:
        cell_decl = e0.control.cells.get(cell_id)
        y, mo = int(cellm.month[:4]), int(cellm.month[5:7])
        nxt = f"{y + (mo // 12)}-{mo % 12 + 1:02d}"
        npm = cell_decl.month_plan(nxt) if cell_decl else None
        season = float(npm.seasonal_factor) if npm is not None else 1.0
        q_start = f"{y}-{((mo - 1) // 3) * 3 + 1:02d}"
        qpm = cell_decl.month_plan(q_start) if cell_decl else None
        q_kpi = float(qpm.kpi_cpi) if qpm is not None else k
        proposed = float(cellm.cpi_mtd) * float(rt["kpi_next_x_cpi"]) * season
        proposed = max(proposed, q_kpi * (1.0 - float(rt["max_cut_per_quarter_pct"]) / 100.0))
        if proposed < k:
            p = _make(e0, R.RATCHET, None, _r(k), _r(proposed), diag=[],
                      manual_text=(f"Ratchet ô {cell_id}: CPI thực tháng {_r(cellm.cpi_mtd)} ≤ "
                                   f"{rt['cpi_month_max_x_kpi']} × KPI → đề xuất KPI tháng {nxt} = {_r(proposed)} "
                                   f"(× {rt['kpi_next_x_cpi']} × hệ số mùa vụ {season})."),
                      extra={"cell": cell_id, "next_month": nxt, "kpi_next": _r(proposed), "seasonal": season,
                             "quarter_kpi": _r(q_kpi)})
            if p is not None:
                p.campaign_id, p.customer_id, p.app_id = "", "", ""
                out.append(p)
    return out


def test_state(ledger: T.LedgerState, cell_ids: Sequence[str], *, as_of: date
               ) -> tuple[set[str], set[str], dict[str, float], str]:
    """Trạng thái test của lượt (giao diện testing_uac của U5, §D.4.1 / §D.5): (id camp / ad group test đang mở — luật
    số không đụng, ô cha có test mở — R8 tắt, {ô: phong bì ngày giữ chỗ}, lỗi). Mốc giờ = 12:00 UTC ngày `as_of`
    (cùng mốc testing_uac.reserved_daily — tất định khi chạy lại). Đọc lỗi → ("", …, lý do): người gọi chặn mọi lệnh
    tăng (đọc lỗi = từ chối cho đường tăng) và tắt R8."""
    try:
        from uac_autopilot import testing_uac as TU
        now = datetime.combine(as_of, dtime(12, 0), tzinfo=timezone.utc)
        frozen = {str(x) for x in TU.frozen_entities_at(ledger, now)}
        cells = {str(x) for x in TU.open_test_cells(ledger, now)}
        reserve = {str(c): float(TU.reserved_daily(str(c), ledger, as_of) or 0.0) for c in cell_ids}
    except Exception as exc:  # noqa: BLE001 — đọc lỗi = từ chối cho đường tăng (người gọi xử lý)
        return set(), set(), {}, f"{type(exc).__name__}: {exc}"
    return frozen, cells, reserve, ""


def plan(ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle, bundle: T.FactsBundle,
         metrics: Mapping[str, T.CampaignMetrics], cells: Mapping[str, T.CellMetrics],
         quality: Mapping[str, T.QualityVerdict], flags: Sequence[T.Flag], integrity: T.IntegrityResult,
         ledger: T.LedgerState, freeze_windows: Sequence[T.FreezeWindow], *, as_of: date) -> T.PlanResult:
    """Toàn sản phẩm: regime từng ô, R0 cho từng camp, plan_campaign, R8 dời ngân sách trong ô (chỉ CPI_DOWN,
    cắt B trước — cặp R8_REALLOC_CUT/R8_REALLOC_ADD), R9 MANUAL, đề xuất mở rộng phong bì + ratchet
    (field=None, vào PlanResult.envelope), INTEGRITY_BRAKE khi app 0 conversion mà vẫn chi.
    Cặp R8: evidence["r8_pair"] nối CUT ↔ ADD; parent_id của ADD do người cấp action_id gán = action_id của CUT."""
    proposals: list[T.Proposal] = []
    manual: list[T.Proposal] = []
    envelope: list[T.Proposal] = []
    frozen: dict[str, list[str]] = {}
    notes: list[str] = []
    regimes: dict[str, T.CellRegime] = {}
    # SPEC v3 §D.4.1 / §D.5: test đang mở — đóng băng luật số trên thực thể test, R8 tắt ở ô cha, phong bì ô cha giữ chỗ
    t_frozen, t_cells, t_reserve, t_err = test_state(ledger, list(control.cells), as_of=as_of)
    if t_err:
        notes.append(f"không đọc được trạng thái test ({t_err}) — mọi camp chỉ giảm / phanh, R8 tắt")
    live_budget = cell_live_budgets(control, bundle, metrics)
    for cell_id in sorted(control.cells):
        cm = cells.get(cell_id)
        if cm is None:
            notes.append(f"ô {cell_id}: thiếu chỉ số ô — chỉ báo cáo")
            continue
        res = float(t_reserve.get(cell_id) or 0.0)
        if res > 0:
            tests = [cid for cid, mc in control.campaigns.items() if mc.cell == cell_id
                     and (cid in t_frozen or (mc.registered and mc.purpose == "test"))]
            t_spend = sum(float((metrics[c].expected_spend if metrics[c].expected_spend is not None
                                 else metrics[c].spend_avg7) or 0.0) for c in tests if c in metrics)
            if S.apply_test_reserve(cm, res, t_spend):
                notes.append(f"ô {cell_id}: phong bì ngày giữ chỗ {_r(res, 2)} cho camp test đang mở (chi camp test "
                             f"{_r(t_spend, 2)}/ngày) — chế độ ô tính trên phần còn lại")
        regimes[cell_id] = cell_regime(cm, ledger.regimes.get(cell_id), policy)
        cm.regime = regimes[cell_id]
        if not cm.valid:
            notes.append(f"ô {cell_id}: không hợp lệ ({cm.invalid_reason}) — chỉ báo cáo")

    net_by: dict[str, list[T.NetworkDay]] = {}
    for r in bundle.network:
        net_by.setdefault(r.campaign_id, []).append(r)
    done: set[str] = set()
    by_cell: dict[str, list[tuple[_Env, FreezeInfo]]] = {}
    integ = policy.get("integrity") or {}

    for cid in sorted(control.campaigns):
        decl = control.campaigns[cid]
        m = metrics.get(cid)
        cm = cells.get(decl.cell)
        if m is None or cm is None:
            frozen[cid] = ["thiếu chỉ số camp/ô — chỉ báo cáo"]
            continue
        labels, status, prim = _latest_settings(bundle, cid)
        fi = _freeze_info(decl, m, integrity, ledger, freeze_windows, labels, as_of=as_of, policy=policy,
                          control=control, status=status, primary_status=prim)
        if cid in t_frozen:
            fi.test_frozen = "camp test đang mở — luật số R3–R6 không đụng, không lệnh tăng (§D.5)"
            fi.reasons.append(fi.test_frozen)
        if t_err:
            fi.down_only = True
            fi.reasons.append("không đọc được trạng thái test — chỉ cho giảm và phanh")
        if fi.reasons:
            frozen[cid] = list(fi.reasons)
        q = _quality_effective(cid, decl.cell, quality)
        inputs = CampaignInputs(freeze=fi, days=[d for d in bundle.days if d.campaign_id == cid],
                                history=[d for d in (getattr(bundle, "_history", None) or []) if d.campaign_id == cid],
                                network=D.network_deltas(net_by.get(cid, []), m.window_end,
                                                         int(_P(policy, "windows.cpi_long_days"))),
                                quality_level=ctx.quality_level,
                                settings=dict((bundle.settings_latest or {}).get(cid) or {}),
                                cell_budget_sum=sum(v or 0.0 for c, (cl, v) in live_budget.items()
                                                    if cl == str(decl.cell) and c != cid),
                                cell_budget_unknown=sorted(c for c, (cl, v) in live_budget.items()
                                                           if cl == str(decl.cell) and c != cid and v is None))
        kw = dict(ctx=ctx, control=control, policy=policy, metrics=m, cell=cm,
                  regime=regimes.get(decl.cell, T.CellRegime.NEUTRAL), quality=q, flags=flags,
                  integrity=integrity, ledger=ledger, as_of=as_of, inputs=inputs)
        e = _env(decl, **kw)
        if e is None:
            frozen.setdefault(cid, []).append("ô không hợp lệ hoặc thiếu KPI tháng — chỉ báo cáo")
            continue
        # INTEGRITY_BRAKE: cả app 0 conversion mà vẫn chi → giữ phanh AUTO
        zero_apps = {str(x) for x in (getattr(integrity, "zero_conv_apps", None) or [])}
        app_hit = (str(decl.app_id) in zero_apps) if zero_apps else bool(integrity.app_zero_conv)
        if integrity.app_zero_conv and app_hit and F.DAILY_BUDGET in e.levers and _f(m.budget) and m.spend_avg7 > 0:
            b = float(m.budget)
            target = max(float(integ["zero_conv_brake_x_spend7"]) * float(m.spend_avg7),
                         float(integ["zero_conv_brake_x_tcpa"]) * float(m.tcpa or 0.0))
            if target < b:
                p = _make(e, R.INTEGRITY_BRAKE, F.DAILY_BUDGET, b, _fit(e, F.DAILY_BUDGET, b, target),
                          source="integrity", extra={"app_zero_conv": True})
                if p is not None and not permitted(p, fi):
                    proposals.append(p)
                    done.add(cid)
                    notes.append(f"{cid}: P1 — cả app 0 conversion mà vẫn chi, giữ phanh")
                    continue
        cell_decl = control.cells.get(decl.cell)
        multi_undeclared = bool(cell_decl and len(cell_decl.countries) > 1 and not cell_decl.multi_country)
        manual.extend(_r9(e, multi_undeclared))
        by_cell.setdefault(decl.cell, []).append((e, fi))
        if multi_undeclared:
            frozen.setdefault(cid, []).append("camp nhiều nước mà ô không khai đa quốc gia — chỉ MANUAL")
            continue
        if str(status or "").upper() == "PAUSED":
            # P5: camp do R3_PAUSE dừng → sau repair.pause_days đề xuất bật lại (T1) — trạng thái PAUSED nằm ngoài
            # danh sách cho phép nên mọi luật khác của camp đứng yên; chỉ luật này xét, với R0 bỏ riêng lý do trạng thái
            fi_re = _freeze_info(decl, m, integrity, ledger, freeze_windows, labels, as_of=as_of, policy=policy,
                                 control=control, status=None, primary_status=prim)
            rp, rnote = _reenable(e, fi_re, bundle)
            if rnote:
                notes.append(f"{cid}: {rnote}")
            if rp is not None:
                proposals.append(rp)
                done.add(cid)
                continue
        prop, note = _plan_campaign(decl, **kw)
        manual.extend(inputs.held)
        if note:
            notes.append(f"{cid}: {note}")
        notes.extend(f"{cid}: {n}" for n in dict.fromkeys(inputs.notes))
        if prop is not None:
            proposals.append(prop)
            done.add(cid)

    value_asked: set[str] = set()
    for cell_id in sorted(by_cell):
        envs = by_cell[cell_id]
        cm = cells[cell_id]
        if regimes.get(cell_id) is T.CellRegime.CPI_DOWN:
            if cell_id in t_cells or t_err:
                # §C.4.1 mục 2 / §D.5: R8 tắt trong ô cha có test mở (đọc lỗi trạng thái test → cũng tắt)
                notes.append(f"ô {cell_id}: R8 tắt — " + ("ô có test đang mở" if cell_id in t_cells
                                                          else "không đọc được trạng thái test"))
            else:
                free = [(e, fi) for e, fi in envs if e.campaign.campaign_id not in done and not fi.test_frozen
                        and not (e.campaign.registered and e.campaign.purpose == "test")]
                pair = _r8(cell_id, free, policy)
                proposals.extend(pair)
                done.update(p.campaign_id for p in pair)
        env_props = _envelope(cell_id, envs, regimes.get(cell_id, T.CellRegime.NEUTRAL), cm, ledger, policy, as_of)
        envelope.extend(_value_gate_envelope(cell_id, env_props, cm, notes))
        kr = _kpi_review(cell_id, envs, cm)
        vg = cm.value_guard or {}
        if kr is not None:
            envelope.append(kr)
            if vg.get("applied") and vg.get("infeasible"):
                value_asked.add(str(vg.get("market")))
        else:
            vr = _value_review(cell_id, envs, cm, ledger, policy, as_of, value_asked)
            if vr is not None:
                envelope.append(vr)
                value_asked.add(str(vg.get("market")))
        hold = (cm.feasibility or {})
        if hold.get("hold"):
            notes.append(f"ô {cell_id}: {hold.get('hold_why')}")
    return T.PlanResult(proposals=proposals, manual=manual, frozen=frozen, regimes=regimes, envelope=envelope,
                        notes=notes)


def _reenable(e: _Env, fi: FreezeInfo, bundle: T.FactsBundle) -> tuple[Optional[T.Proposal], str]:
    """R3_REENABLE: camp đang PAUSED mà lần đổi trạng thái cuối là R3_PAUSE của bot (đã áp), đã qua repair.pause_days
    ngày, người không đổi trạng thái sau đó → đề xuất bật lại (T1: bật/tắt camp luôn cần người). Camp người dừng tay
    → không đụng."""
    cid = e.campaign.campaign_id
    if F.STATUS not in e.levers:
        return None, ""
    ch = bot_changes(e.ledger, cid, F.STATUS)
    if not ch:
        return None, ""
    last = ch[-1]
    if last.rule_id != R.R3_PAUSE.value or str(last.after).upper() != "PAUSED" or last.is_rollback:
        return None, ""
    act = e.ledger.actions.get(last.action_id or "")
    if act is not None and act.state not in T.APPLIED_STATES:
        return None, ""
    since = _days_since(last.ts, e.as_of)
    need = int(_P(e.policy, "repair.pause_days"))
    if since is None or since < need:
        return None, f"camp do R3_PAUSE dừng {since} ngày (bật lại sau {need} ngày)"
    d0 = _d(last.ts)
    for c in bundle.timeline or []:
        dc = _d(c.ts)
        if c.campaign_id == cid and str(getattr(c.field, "value", c.field)) == F.STATUS.value \
                and c.source != "ledger" \
                and c.actor_kind != "bot" and dc is not None and d0 is not None and dc >= d0:
            return None, "người đã đổi trạng thái camp sau khi máy dừng — không tự bật lại"
    prop = _make(e, R.R3_REENABLE, F.STATUS, "PAUSED", "ENABLED", parent_id=last.action_id,
                 extra={"paused_days": since, "pause_action": last.action_id, "pause_days_policy": need,
                        "cell_state": (e.cellm.feasibility or {}).get("state")})
    if prop is None:
        return None, ""
    why = permitted(prop, fi)
    if why:
        return None, f"R3_REENABLE khớp nhưng bị chặn: {why}"
    return prop, ""


def _value_text(vg: Mapping[str, Any]) -> str:
    """Một câu LTV/CAC thị trường cho thư/báo cáo (số định dạng kiểu Việt, không float thô)."""
    from uac_autopilot import report as _R
    return (f"Thị trường {vg.get('market')}: LTV/CAC 28 ngày ({vg.get('window_start')} → {vg.get('window_end')}) "
            f"{_R._num(vg.get('ratio'), 2)} so với mục tiêu {_R._num(vg.get('target'), 2)} (Me/Re thực "
            f"{_R._ratio_pct1(vg.get('me_re'))}"
            + (f", Me/Re KPI {_R._ratio_pct1(vg.get('me_re_kpi'))} × phần chi quảng cáo {_R._ratio_pct1(vg.get('ads_share'))}"
               if vg.get("me_re_kpi") is not None and vg.get("ads_share") is not None else "")
            + f"); hệ số trần chi {_R._num(vg.get('k'), 2)}.")


def _value_gate_envelope(cell_id: str, props: list[T.Proposal], cm: T.CellMetrics, notes: list[str]
                         ) -> list[T.Proposal]:
    """Phanh giá trị LTV/CAC (value_guard) trên đề xuất phong bì của ô: `expand = block` (k < 1, số đọc lỗi/cũ, khối
    control sai khi bật) → bỏ ENVELOPE_EXPAND (ratchet giữ nguyên — đó là hạ KPI); `open` (k > 1) → giữ, kèm căn cứ
    LTV/CAC; `neutral` / chưa khai → như cũ. k > 1 không bao giờ tự nâng phong bì (chỉ mở đường T2 cho người duyệt)."""
    vg = cm.value_guard or {}
    exp = vg.get("expand")
    out: list[T.Proposal] = []
    for p in props:
        if p.rule_id is not R.ENVELOPE_EXPAND:
            out.append(p)
            continue
        if exp == "block":
            notes.append(f"ô {cell_id}: không đề xuất mở rộng phong bì — phanh giá trị LTV/CAC chặn "
                         f"({vg.get('reason') or vg.get('action')})")
            continue
        if exp == "open":
            p.evidence = dict(p.evidence or {})
            p.evidence["value_guard"] = {k: vg.get(k) for k in ("market", "ratio", "target", "r", "k", "as_of")}
            p.manual_text = (p.manual_text + " " + _value_text(vg) + " LTV/CAC cao hơn mục tiêu ủng hộ nới trần tháng."
                             ).strip()
        out.append(p)
    return out


def _value_review(cell_id: str, envs: list[tuple[_Env, FreezeInfo]], cm: T.CellMetrics, ledger: T.LedgerState,
                  policy: T.PolicyBundle, as_of: date, asked: set[str]) -> Optional[T.Proposal]:
    """KPI_REVIEW nêu Me/Re (SPEC v2 §C — chống vòng xoáy cắt mãi): phanh giá trị ĐANG ÁP, r < infeasible_ratio liên
    tiếp infeasible_weeks lần tính → máy đã ngừng cắt trần chi; hỏi người KPI nào thắng (Me/Re hay volume) — T3. Một đề
    xuất / thị trường / tháng: thị trường đã hỏi trong lượt (`asked`), hoặc trên sổ tháng này đã có đề xuất cùng loại đang
    chờ / đã trả lời → không hỏi lại. after = None: DUYET không đổi KPI CPI (không thành kpi_override)."""
    vg = cm.value_guard or {}
    mk = str(vg.get("market") or "")
    if not envs or not vg.get("applied") or not vg.get("infeasible") or not mk or mk in asked:
        return None
    month = f"{as_of:%Y-%m}"
    for act in ledger.actions.values():
        if not KF.is_value_review(act) or KF._month_of_action(act) != month:
            continue
        if str((act.proposal.evidence or {}).get("market") or "") != mk:
            continue
        if act.state in (T.ActionState.PENDING_APPROVAL, T.ActionState.PROPOSED, T.ActionState.REJECTED,
                         T.ActionState.APPROVED) or act.approvals:
            return None
    from uac_autopilot import report as _R
    e0 = envs[0][0]
    try:
        vp = policy.get("value_guard") or {}
        ratio_x, weeks = vp.get("infeasible_ratio"), vp.get("infeasible_weeks")
    except Exception:  # noqa: BLE001
        ratio_x, weeks = None, None
    k = float(cm.kpi_cpi or 0.0)
    text = (f"Xem lại KPI Me/Re thị trường {mk}: " + _value_text(vg)
            + f" Tỉ số ÷ mục tiêu {_R._num(vg.get('r'), 2)} dưới ngưỡng {_R._num(ratio_x, 2)} đã {vg.get('weeks_below')}"
            f" lần tính liền (ngưỡng {_R._num(weeks)} lần) — máy NGỪNG cắt trần chi, giữ hệ số {_R._num(vg.get('k'), 2)};"
            " không tự đổi KPI nào."
            f" (a) Giữ KPI Me/Re, chấp nhận trần tháng × {_R._num(vg.get('k'), 2)} (volume giảm tương ứng)."
            " (b) Sửa mục tiêu LTV/CAC / Me/Re KPI trong khối value_guard của control cho sát thực tế."
            " (c) Tắt phanh giá trị (value_guard.enabled = false) nếu ưu tiên volume tháng này."
            " KPI nào thắng khi Me/Re và volume mâu thuẫn là quyết định T3. DUYET = giữ (a); TUCHOI = người sửa control"
            " theo (b)/(c).")
    p = _make(e0, R.KPI_REVIEW, None, _r(k), None, diag=["D22"], manual_text=text,
              extra={"cell": cell_id, "market": mk, "trigger": KF.VALUE_TRIGGER, "kpi": _r(k), "new_kpi": None,
                     "ltv_cac": vg.get("ratio"), "ltv_cac_target": vg.get("target"), "me_re": vg.get("me_re"),
                     "me_re_kpi": vg.get("me_re_kpi"), "ads_share": vg.get("ads_share"), "k": vg.get("k"),
                     "weeks_below": vg.get("weeks_below"), "value_as_of": vg.get("as_of"), "requires_human": True})
    if p is not None:
        p.campaign_id, p.customer_id, p.app_id = "", "", ""
    return p


def _kpi_review(cell_id: str, envs: list[tuple[_Env, FreezeInfo]], cm: T.CellMetrics) -> Optional[T.Proposal]:
    """KPI_REVIEW (P3, rep_39 §6): ô INFEASIBLE liên tục ≥ review_after_infeasible_days, hoặc cờ UNDERDELIVERY → đề xuất
    xem lại KPI HAI CHIỀU với 3 phương án có số. field=None: DUYET = áp phương án (a) thành kpi_override trên sổ (tới hết
    tháng, ≤ kpi_override_max_x × KPI control); TUCHOI = (b) giữ KPI, chấp nhận volume: luật siết chạy lại về KPI, sàn
    volume không giữ lệnh siết; (c) người sửa ngân sách
    tháng trong control. Máy KHÔNG BAO GIỜ tự nâng KPI. Người đã TUCHOI trong tháng → không hỏi lại tháng đó."""
    fz = cm.feasibility or {}
    under = (fz.get("underdelivery") or {}).get("flag")
    if not envs or not (fz.get("review_due") or under) or fz.get("review_rejected"):
        return None
    opts = fz.get("options") or {}
    if not opts or opts.get("error") or not isinstance(opts.get("options"), Mapping):
        return None
    from uac_autopilot import report as _R   # định dạng số kiểu Việt
    e0 = envs[0][0]
    cur = e0.currency
    k = float(fz.get("kpi") or cm.kpi_cpi or 0.0)
    oa, ob, oc = (opts["options"].get(x) or {} for x in ("a", "b", "c"))
    nk = _f(oa.get("new_kpi"))
    if nk is not None and nk <= k * (1.0 + 1e-6):
        nk = None                                      # đã ở trần kpi_override — không còn phương án nâng
    if nk is None and fz.get("review_answered"):
        return None                                    # người đã trả lời trong tháng, không còn gì mới để hỏi
    rec = opts.get("recommended") if nk is not None or opts.get("recommended") != "a" else "c"
    basis = (opts.get("curve") or {}).get("basis")
    why = (f"KPI không khả thi {fz.get('streak_days')} ngày liên tục" if fz.get("review_due")
           else "thiếu tiêu ngân sách ở KPI (UNDERDELIVERY)")
    lines = [f"Xem lại KPI ô {cell_id}: {why} — CPI 14 ngày {_R._money(fz.get('cpi14'))} {cur} (cận dưới 80% "
             f"{_R._money(fz.get('cpi14_lo80'))}) so với KPI {_R._money(k)} {cur}; volume "
             f"{_R._num(fz.get('ipd7'), 1)} install/ngày, mốc {_R._num(fz.get('baseline_ipd'), 1)}, sàn "
             f"{_R._num(fz.get('floor_ipd'), 1)}."]
    if nk is not None:
        lines.append(f"(a) Nâng KPI lên {_R._money(nk)} {cur} ({_R._pct(oa.get('kpi_up_pct'), 1, signed=True)}"
                     + (", đã kẹp trần" if oa.get("clipped") else "")
                     + (f"; luỹ kế {_R._pct((nk / float(fz['kpi_control']) - 1.0) * 100.0, 1, signed=True)} so với KPI "
                        f"control {_R._money(fz.get('kpi_control'))} {cur}"
                        if _f(fz.get("kpi_control")) and k > float(fz["kpi_control"]) * (1.0 + 1e-6) else "")
                     + f"): volume dự kiến "
                     f"{_R._num(oa.get('volume'), 1)} install/ngày ({_R._pct(oa.get('volume_pct_plan'), 0)} kế hoạch).")
    else:
        lines.append("(a) Không còn phương án nâng KPI trong trần cho phép.")
    lines.append(f"(b) Giữ KPI {_R._money(k)} {cur}, chấp nhận volume ≈ {_R._num(ob.get('volume'), 1)} install/ngày "
                 f"(khoảng 80%: {_R._num(ob.get('volume_lo80'), 1)}–{_R._num(ob.get('volume_hi80'), 1)}; "
                 f"{_R._pct(ob.get('volume_pct_plan'), 0)} kế hoạch).")
    lines.append(f"(c) Giảm ngân sách tháng về {_R._money(oc.get('monthly_budget_new'))} {cur} "
                 f"({_R._pct(oc.get('budget_pct_now'), 0)} trần hiện tại) — người sửa monthly_budget trong control.")
    vg = cm.value_guard or {}
    if vg.get("ratio") is not None and vg.get("target") is not None:
        # nối phanh giá trị (SPEC v2 §C): người duyệt KPI CPI thấy cùng lúc Me/Re thị trường
        lines.append(_value_text(vg) + (" KPI Me/Re cũng không khả thi (máy đã ngừng cắt trần chi)."
                                        if vg.get("applied") and vg.get("infeasible") else ""))
    lines.append(f"Máy khuyến nghị phương án ({rec})"
                 + (" — đường cong chi–CPI là GIẢ ĐỊNH (chưa đủ điểm đo)." if basis == "prior" else ".")
                 + (" DUYET = áp (a) tới hết tháng (kpi_override trên sổ); TUCHOI = (b) giữ KPI, máy siết lại về KPI"
                    " và chấp nhận volume thấp." if nk is not None
                    else " TUCHOI = (b) giữ KPI, máy siết lại về KPI và chấp nhận volume thấp.")
                 + " Trong lúc chờ: giữ ở sàn volume, ngừng luật siết của ô.")
    p = _make(e0, R.KPI_REVIEW, None, _r(k), _r(nk) if nk is not None else None,
              diag=["D19"] if fz.get("review_due") else ["D20"], manual_text=" ".join(lines),
              extra={"cell": cell_id, "kpi": _r(k), "kpi_control": _r(fz.get("kpi_control")), "new_kpi": _r(nk),
                     "kpi_up_pct": _r(oa.get("kpi_up_pct")) if nk is not None else None,
                     # phản biện v2 (B): bậc duyệt tính trên mức nâng LUỸ KẾ so với KPI control (hai lần T2 liền nhau
                     # không được cộng thành một bước cần T3)
                     "kpi_up_pct_vs_control": (_r((nk / float(fz["kpi_control"]) - 1.0) * 100.0)
                                               if nk is not None and _f(fz.get("kpi_control")) else None),
                     "recommended": rec,
                     "trigger": "INFEASIBLE" if fz.get("review_due") else "UNDERDELIVERY",
                     "streak_days": fz.get("streak_days"), "curve_basis": basis,
                     "option_b_volume": _r(ob.get("volume")), "option_c_budget": _r(oc.get("monthly_budget_new")),
                     "requires_human": True,
                     "value_guard": ({k2: vg.get(k2) for k2 in ("market", "ratio", "target", "me_re", "k", "infeasible")}
                                     if vg.get("ratio") is not None and vg.get("target") is not None else None)})
    if p is not None:
        p.campaign_id, p.customer_id, p.app_id = "", "", ""
    return p
