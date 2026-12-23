"""guards — G01–G26 (§6 của plan), hàm THUẦN trên (Action, GuardContext). Chủ: guards.

Hợp đồng: contract.md §4.10. Mỗi guard trả types.GuardResult(guard_id, outcome PASS|BLOCK|DEFER, reason VI,
detail số, phase). ĐỌC LỖI = TỪ CHỐI: trường cần thiếu trong GuardContext (None) → BLOCK, không bao giờ PASS.
Guard không ghi gì, không đọc file, không gọi mạng (dữ liệu live do executor đặt vào gctx.live /
gctx.live_change_events trước pha EXECUTE). Executor chạy lại TOÀN BỘ EXECUTE_GUARDS ngay trước khi ghi —
máy chạy lịch ngoài Claude nên hook không bảo vệ.

Ghi chú hiện thực:
- Mỗi guard nhận thêm tham số tuỳ chọn `phase` (mặc định: EXECUTE khi gctx.live có giá trị, ngược lại PLAN) —
  tương thích chữ ký hợp đồng `(Action, GuardContext)`.
- Mọi ngoại lệ trong một guard (thiếu trường, sai kiểu, khoá chính sách vắng) thành BLOCK của chính guard đó.
- Không hàm nào đọc đồng hồ: thời điểm = gctx.run.now, ngày dữ liệu = gctx.run.as_of.
- Trạng thái camp/nhãn đọc qua `_setting`: `gctx.settings[cid]` (nếu integrator thêm), rồi
  `CampaignMetrics.extra` (khoá ngắn hoặc tên cột gốc của pull), rồi `gctx.live`.
- Giá trị riêng sản phẩm (tiền tệ, KPI, người duyệt…) chỉ đọc từ policy/control/ctx lúc chạy.
- `worktree_state()` / `worktree_dirty_files()` (không phải guard) chạy git để run.py điền gctx.worktree_clean /
  worktree_commit / thuộc tính gắn thêm `worktree_dirty` (danh sách file ĐƯỜNG GHI đang sửa dở); `runner` tiêm được.

Nhiều máy (14/11/2026 — D3/D5/D7):
- G03 = máy đang GIỮ KHOÁ (GG, sản phẩm) trong sổ khoá chung (run.is_runner = config.holds_claim, tên trường cũ) + không
  chạy thử + giữ khoá lượt chạy cục bộ. Thuộc tính gắn thêm `gctx.claim_hold` (claims.HoldResult) có thì kiểm thêm khoá
  còn hạn tại run.now (khoá hết hạn giữa lượt → chặn). Không còn so host/user cố định.
- G04 = mã KHOÁ (config.LOCK_KEYS: control_sha + approvers_sha) khớp dòng CONTROL_ACTIVATE; engine/policy đổi không
  chặn (mã kiểm toán). Khối `activation` của control không còn xét. Thuộc tính gắn thêm `gctx.engine_selfcheck` = False
  (mã engine đổi, tự kiểm chưa đạt) → chỉ lệnh giảm / phanh / dừng.
- G05 = KHÔNG còn ràng buộc commit. Chỉ file ĐƯỜNG GHI (WRITE_PATH_*) đang sửa dở / chưa theo dõi mới tính; bẩn hoặc
  không đọc được git → lượt đó CHỈ cho lệnh chiều giảm / phanh / hoàn chiều giảm / lệnh dừng của người (DUNG HOAN),
  lý do nêu tên file. docs / dữ liệu / báo cáo không chặn gì.
- G16 / G24: trần cấp tài khoản (caps.per_account_day) và quota API (global.api_ops_daily_budget + phần an toàn) chia
  cho số máy đang giữ khoá trên cùng tài khoản / cùng quota — thuộc tính gắn thêm `gctx.account_holders`
  ({customer_id: số máy}) và `gctx.api_holders` (int) do run.py điền từ config.account_holders / config.api_holders;
  thiếu = 1 máy. Trần hiệu lực = max(1, floor(trần / số máy)) (config.shared_cap).

SPEC v3 (LuongTD cấp quyền 11/11/2026 — tạo / tạm dừng / bật lại; KHÔNG BAO GIỜ xoá), §A.5.3-f:
- `gctx.control` là bản HIỆU LỰC (config.effective_control): camp máy tạo đăng ký qua STRUCT_CREATED nằm trong
  `campaigns` → G07 nhận; G15 tính camp đăng ký vào ô của nó, bỏ `ignore`, cộng tải `unmanaged_assign` (run.py).
- Lệnh CẤU TRÚC (đòn tạo / trạng thái ad group, ad / hạn camp, hoặc luật đổi khung trên status camp) chạy bộ riêng
  STRUCT_*_GUARDS = G01–G06, G08, G10, G12, G13, G16, G18, G19, G21–G24 + G28 (cổng đổi khung) + G29 (lệnh test);
  G15 + G21 chỉ có tác dụng với lệnh BẬT (tạo ở trạng thái không chi tiền). Lệnh tiền của luật test (giảm ngân sách
  camp test…) đi bộ thường + G29.
- G28 / G29 chưa có trong T.GuardId (types.py thuộc gói U2 — ghi chú bàn giao cho gói Z): tới khi có, kết quả của hai
  guard này mang guard_id của guard KHÔNG nằm trong bộ cấu trúc (G09 cho G28 — "hình dạng nguồn qua G09"; G14 cho G29 —
  trần) để dòng sổ đọc lại được (ledger chỉ nhận T.GuardId); lý do luôn mở đầu bằng "G28" / "G29". Có enum thật thì
  tự dùng enum thật (`getattr`), không phải sửa gì ở đây.
- `gctx.tree` (thuộc tính gắn thêm như `settings`, run.py gán từ facts `with_tree=True`): cây live camp → ad group →
  ad dùng cho tên đích, số ad group / camp, media thuộc sản phẩm, "cái cuối cùng". Thiếu → lệnh tạo / bật bị chặn
  (đọc lỗi = từ chối); tạm dừng không bị chặn vì thiếu cây.
"""
from __future__ import annotations

import calendar
import dataclasses
import functools
import math
import re
import subprocess
import sys
from datetime import date, datetime, time as dtime, timedelta, timezone
from decimal import ROUND_CEILING, ROUND_FLOOR, Decimal
from pathlib import Path
from typing import Any, Callable, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402

GuardFn = Callable[[T.Action, T.GuardContext], T.GuardResult]

G = T.GuardId
# Thứ tự chạy = thứ tự liệt kê (rẻ trước). Pha EXECUTE gồm mọi guard pha PLAN + guard live.
PLAN_GUARDS: tuple[T.GuardId, ...] = (G.G01, G.G02, G.G04, G.G06, G.G07, G.G10, G.G11, G.G12, G.G13, G.G25,
                                      G.G16, G.G26, G.G14, G.G15, G.G20, G.G17, G.G19, G.G21)
EXECUTE_GUARDS: tuple[T.GuardId, ...] = PLAN_GUARDS + (G.G03, G.G05, G.G08, G.G09, G.G18, G.G22, G.G23, G.G24)
# Lệnh THAY CHỮ (Field.TEXT_ASSETS, SPEC v2 §E): bộ guard riêng — guard tiền/trạng thái (G09, G11–G15, G17, G18, G20,
# G25, G26) không áp; G27 kiểm hình dạng lệnh + bộ kiểm chữ + nhịp thay + người không sửa ad + so-và-đặt danh sách live.
TEXT_PLAN_GUARDS: tuple[T.GuardId, ...] = (G.G01, G.G02, G.G04, G.G06, G.G07, G.G10, G.G27, G.G16, G.G19, G.G21)
TEXT_EXECUTE_GUARDS: tuple[T.GuardId, ...] = TEXT_PLAN_GUARDS + (G.G03, G.G05, G.G08, G.G22, G.G23, G.G24)

# G28 (cổng đổi khung) / G29 (lệnh test) — enum thật khi gói Z thêm vào T.GuardId; tới lúc đó mượn mã của guard KHÔNG
# chạy trong bộ cấu trúc (xem docstring) để dòng sổ đọc lại được.
G28_ID: T.GuardId = getattr(T.GuardId, "G28", G.G09)
G29_ID: T.GuardId = getattr(T.GuardId, "G29", G.G14)
G28_LABEL = "G28 Đổi khung (khuôn khai báo, trần số lượng, nguồn, tên đích, chữ, media)"
G29_LABEL = "G29 Thử nghiệm nội dung (trạng thái test, cam kết ≤ 20% ô cha, phiếu đã xác nhận)"
# Lệnh cấu trúc: G15 / G21 / G19 tự trả PASS cho lệnh không làm tăng chi (tạo ở trạng thái PAUSED, tạm dừng).
STRUCT_PLAN_GUARDS: tuple[Any, ...] = (G.G01, G.G02, G.G04, G.G06, G.G07, G.G10, G.G12, G.G13, G.G16, "G28", "G29",
                                       G.G15, G.G19, G.G21)
STRUCT_EXECUTE_GUARDS: tuple[Any, ...] = STRUCT_PLAN_GUARDS + (G.G03, G.G05, G.G08, G.G18, G.G22, G.G23, G.G24)
API_OPS_PER_STRUCT_WRITE = 15   # đọc cây (5) + tìm tên + validate + ghi + đọc lại (§A.5.1, quota G24)

R = T.RuleId
HOLD_LABEL = "claude-hold"                         # nhãn camp → dừng mọi ghi (G01)
SAFETY_RULES = frozenset({R.R1_BRAKE, R.INTEGRITY_BRAKE, R.PACING_CUT})       # phanh
PRESSURE_RULES = frozenset({R.R6_PRESSURE, R.R6_PULL_TO_CAP, R.R6_SLACK})       # "ép giá"
R5_RULES = frozenset({R.R5_SCALE_BID})
# SPEC v3 §B.3.6: luật ngân sách v3 (thang + giảm đối xứng) — cùng tập với policy.BUDGET_V3_RULES
_BUDGET_V3_RULES = frozenset({R.R4_SCALE_BUDGET, R.R4_SCALE_BEYOND, R.R4_SCALE_PROPOSE, R.R4_BUDGET_DOWN})
HUMAN_ORDER_RULES = frozenset({R.EMAIL_ROLLBACK, R.STOP_ROLLBACK, R.MANUAL_ORDER})  # không do plan sinh lại
_S = T.ActionState
EXECUTED_LIKE = frozenset(T.APPLIED_STATES | {_S.ROLLED_BACK, _S.REVERTED_BY_HUMAN, _S.UNKNOWN,
                                               _S.READBACK_MISMATCH})
WRITE_COUNTED = frozenset(EXECUTED_LIKE | {_S.INTENT})
API_OPS_PER_WRITE = 6          # đọc live + validate + ghi + 2 lượt đọc lại + change_event
MONEY_EPS = 0.005              # so tiền: lệch < nửa đơn vị nhỏ nhất của writer (0,01)
VALIDATE_MAX_AGE_S = 300       # G23: validate_only trong 5 phút
CLOCK_SKEW_S = 60
_HASH_KEYS = ("control_sha", "policy_sha", "engine_sha", "approvers_sha")
LOCK_KEYS = ("control_sha", "approvers_sha")    # = config.LOCK_KEYS (D5) — guard không import config
_WEEKDAYS = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")
_SHA1_RE = re.compile(r"^[0-9a-f]{40}$")
_MISSING = object()


class _Deny(Exception):
    """Đọc lỗi / thiếu dữ liệu → guard trả BLOCK với lý do này."""

    def __init__(self, reason: str, **detail: Any):
        super().__init__(reason)
        self.detail = detail


# ============================================================================ khung kết quả
def _r(outcome: T.GuardOutcome, reason: str = "", **detail: Any) -> T.GuardResult:
    return T.GuardResult(guard_id=G.G01, outcome=outcome, reason=reason, detail=T.to_jsonable(detail))


def _ok(**detail: Any) -> T.GuardResult:
    return _r(T.GuardOutcome.PASS, "", **detail)


def _no(reason: str, **detail: Any) -> T.GuardResult:
    return _r(T.GuardOutcome.BLOCK, reason, **detail)


def _later(reason: str, **detail: Any) -> T.GuardResult:
    return _r(T.GuardOutcome.DEFER, reason, **detail)


def _phase_of(g: T.GuardContext, phase: Optional[T.Phase]) -> T.Phase:
    if phase is not None:
        return T.Phase(phase)
    return T.Phase.EXECUTE if getattr(g, "live", None) is not None else T.Phase.PLAN


def _guard(gid: T.GuardId, label_: Optional[str] = None):
    """Bọc một guard: ngoại lệ → BLOCK của chính guard đó (đọc lỗi = từ chối); gắn guard_id + phase. `label_` (tuỳ
    chọn) thay nhãn của T.GUARD_LABEL_VI (G28 / G29 khi còn mượn mã — xem docstring module)."""
    def deco(fn: Callable[[T.Action, T.GuardContext, T.Phase], T.GuardResult]):
        @functools.wraps(fn)
        def wrapper(a: T.Action, g: T.GuardContext, phase: Optional[T.Phase] = None) -> T.GuardResult:
            try:
                ph = _phase_of(g, phase)
            except Exception:  # noqa: BLE001
                ph = T.Phase.PLAN
            label = label_ or T.GUARD_LABEL_VI.get(gid.value, gid.value)
            try:
                out = fn(a, g, ph)
            except _Deny as e:
                out = T.GuardResult(gid, T.GuardOutcome.BLOCK, f"{label}: {e}", T.to_jsonable(e.detail))
            except Exception as e:  # noqa: BLE001 — đọc lỗi = từ chối
                out = T.GuardResult(gid, T.GuardOutcome.BLOCK,
                                    f"{label}: đọc dữ liệu lỗi ({type(e).__name__}: {e}) — từ chối.",
                                    {"error": f"{type(e).__name__}: {e}"})
            if not isinstance(out, T.GuardResult):
                out = T.GuardResult(gid, T.GuardOutcome.BLOCK, f"{label}: guard không trả kết quả — từ chối.")
            out.guard_id = gid
            out.phase = ph
            if out.outcome is not T.GuardOutcome.PASS and not out.reason:
                out.reason = f"{label}: không đạt."
            elif label_ and out.outcome is not T.GuardOutcome.PASS and not out.reason.startswith(label_.split(" ")[0]):
                out.reason = f"{label_.split(' ')[0]}: {out.reason}"   # G28 / G29 nhận ra được dù mượn mã
            return out
        wrapper.guard_id = gid  # type: ignore[attr-defined]
        return wrapper
    return deco


# ============================================================================ tiện ích đọc dữ liệu
def _prop(a: T.Action) -> T.Proposal:
    p = getattr(a, "proposal", None)
    if p is None:
        raise _Deny("action không có đề xuất.")
    return p


def _field(p: T.Proposal) -> T.Field:
    if p.field is None:
        raise _Deny("đề xuất không có trường ghi (việc MANUAL) — không có gì để ghi.")
    return T.Field(p.field)


def _is_money(f: T.Field) -> bool:
    return f in (T.Field.TARGET_CPA, T.Field.DAILY_BUDGET)


def _num(x: Any, what: str) -> float:
    try:
        v = float(x)
    except (TypeError, ValueError):
        raise _Deny(f"thiếu/sai số `{what}` ({x!r}).") from None
    if not math.isfinite(v):
        raise _Deny(f"`{what}` không hữu hạn ({x!r}).")
    return v


def _dir(p: T.Proposal) -> T.Direction:
    """Chiều theo TÁC ĐỘNG LÊN CHI, tính lại từ số (không tin trường direction)."""
    if p.field is None:
        return T.Direction.NONE
    return T.direction_of(p.field, p.before, p.after)


def _rule(p: T.Proposal) -> Optional[T.RuleId]:
    try:
        return T.RuleId(p.rule_id)
    except (ValueError, TypeError):
        return None


def _is_brake(p: T.Proposal) -> bool:
    return _rule(p) in SAFETY_RULES


def _is_rollback(p: T.Proposal) -> bool:
    return _rule(p) in T.ROLLBACK_RULES


def _is_pressure(p: T.Proposal) -> bool:
    return _rule(p) in PRESSURE_RULES


def _human_mail_stop(p: T.Proposal) -> bool:
    """Tạm dừng thực thể test theo lệnh thư của NGƯỜI (HOAN <mã test> / DUNG HOAN → testing_uac.pause_proposals,
    source = "email", luật T_*) — chiều giảm, đã là lời duyệt của chính người đó (approvals kiểm mã + lớp)."""
    return (_dir(p) is T.Direction.DOWN and str(getattr(p, "source", "") or "") == "email"
            and _rule(p) in T.TEST_RULES)


def _is_safety_down(p: T.Proposal) -> bool:
    """Phanh / hoàn chiều giảm / cắt nhịp — chiều an toàn. Hoàn CHỮ (khôi phục danh sách cũ) cũng là chiều an toàn."""
    if p.field is not None and T.is_text_field(p.field):
        return _is_rollback(p)
    return _dir(p) is T.Direction.DOWN and (_is_brake(p) or _is_rollback(p))


def _is_text_swap(p: T.Proposal) -> bool:
    """Lệnh thay chữ CHIỀU TỚI (không phải hoàn) — xử như lệnh tăng về cửa sổ VETO + dead-man."""
    return p.field is not None and T.is_text_field(p.field) and _rule(p) is T.RuleId.TEXT_SWAP


def _is_create(p: T.Proposal) -> bool:
    """Lệnh TẠO (nhân bản camp / tạo ad group) — lớp AUTO đi cửa sổ VETO như lệnh tăng (§A.8)."""
    return p.field is not None and T.Field(p.field) in T.CREATE_FIELDS


def _cls(a: T.Action) -> T.ActionClass:
    c = getattr(a, "classification", None)
    if c is None or c.action_class is None:
        raise _Deny("action chưa được phân lớp.")
    return T.ActionClass(c.action_class)


def _now(g: T.GuardContext) -> datetime:
    now = getattr(g.run, "now", None)
    if not isinstance(now, datetime) or now.tzinfo is None:
        raise _Deny("thời điểm lượt chạy (run.now) thiếu hoặc không có múi giờ.")
    return now


def _wall_now(g: T.GuardContext) -> datetime:
    """Giờ THẬT lúc guard chạy (SAFETY-6): gctx.wall_clock (tiêm được) → đồng hồ của sổ khoá
    (autopilot_core.claims._utcnow — selftest hai máy ghim cùng đồng hồ giả) → datetime.now(UTC)."""
    fn = getattr(g, "wall_clock", None)
    if callable(fn):
        v = fn()
        if isinstance(v, datetime) and v.tzinfo is not None:
            return v
    try:
        from autopilot_core import claims as _CL   # noqa: WPS433 — chỉ đọc đồng hồ
        v = _CL._utcnow()
        if isinstance(v, datetime) and v.tzinfo is not None:
            return v
    except Exception:  # noqa: BLE001
        pass
    return datetime.now(timezone.utc)


def _as_of(g: T.GuardContext) -> date:
    d = getattr(g.run, "as_of", None)
    if not isinstance(d, date):
        raise _Deny("ngày dữ liệu (run.as_of) thiếu.")
    return d


def _code(g: T.GuardContext) -> str:
    code = getattr(g.ctx, "code", None)
    if not code:
        raise _Deny("thiếu mã sản phẩm trong ProductCtx.")
    return code


def _pol(g: T.GuardContext, dotted: str) -> Any:
    v = g.policy.get(dotted, _MISSING)
    if v is _MISSING or v is None:
        raise _Deny(f"thiếu khoá chính sách `{dotted}` trong config/uac_autopilot.json.")
    return v


def _glob(g: T.GuardContext, key: str) -> Any:
    gl = g.policy.global_
    if not isinstance(gl, dict) or key not in gl:
        raise _Deny(f"thiếu khoá `global.{key}` trong config/uac_autopilot.json.")
    return gl[key]


def _int_ge1(x: Any) -> int:
    try:
        v = int(x)
    except (TypeError, ValueError):
        raise _Deny(f"số máy giữ khoá sai dạng ({x!r}).") from None
    if v < 1:
        raise _Deny(f"số máy giữ khoá phải ≥ 1 ({x!r}).")
    return v


def _holders_for(g: T.GuardContext, customer_id: str) -> int:
    """D7: số máy đang giữ khoá trên các sản phẩm dùng chung tài khoản (gctx.account_holders do run.py gắn). Thiếu
    thuộc tính / thiếu tài khoản → 1 (máy này)."""
    m = getattr(g, "account_holders", None)
    if not isinstance(m, dict):
        return 1
    v = m.get(str(customer_id))
    return 1 if v is None else _int_ge1(v)


def _api_holders(g: T.GuardContext) -> int:
    v = getattr(g, "api_holders", None)
    return 1 if v is None else _int_ge1(v)


def _shared_cap(cap: Any, holders: int) -> int:
    """max(1, floor(trần / số máy)) — cùng công thức config.shared_cap (guard không import config)."""
    c = _num(cap, "trần")
    return max(1, int(math.floor(c / max(1, int(holders)) + 1e-9)))


def _metrics(g: T.GuardContext, cid: str) -> T.CampaignMetrics:
    ms = g.metrics
    if ms is None:
        raise _Deny("không có bảng chỉ số camp (metrics).")
    m = ms.get(cid)
    if m is None:
        raise _Deny(f"không có chỉ số của camp {cid}.")
    return m


def _cell(g: T.GuardContext, p: T.Proposal) -> T.Cell:
    if not p.cell:
        raise _Deny("đề xuất không gắn ô.")
    c = g.control.cells.get(p.cell)
    if c is None:
        raise _Deny(f"ô {p.cell} không có trong control file.")
    return c


def _month_plan(g: T.GuardContext, p: T.Proposal) -> T.PlanMonth:
    cell = _cell(g, p)
    month = _as_of(g).strftime("%Y-%m")
    pm = cell.month_plan(month)
    if pm is None:
        raise _Deny(f"ô {p.cell} chưa khai kế hoạch tháng {month} (ô không còn hiệu lực).")
    if _num(pm.kpi_cpi, "kpi_cpi") <= 0 or _num(pm.monthly_budget, "monthly_budget") <= 0:
        raise _Deny(f"kế hoạch tháng {month} của ô {p.cell} có KPI/trần ≤ 0.")
    return pm


def _live(g: T.GuardContext) -> dict[str, Any]:
    lv = g.live
    if not isinstance(lv, dict):
        raise _Deny("pha EXECUTE nhưng chưa đọc live camp (gctx.live trống).")
    return lv


def _live_value(lv: dict[str, Any], f: T.Field) -> Any:
    """Giá trị LIVE của đòn (executor._read_live dựng `lv`). Đòn cấu trúc: ad group / ad → dict {ad_group_id[, ad_id],
    status} (khuôn before / after của hợp đồng I5); lệnh tạo → {"found": id thực thể trùng tên đích | None};
    hạn camp → "YYYY-MM-DD" | None."""
    if f is T.Field.TARGET_CPA:
        return _num(lv.get("tcpa_micros"), "live.tcpa_micros") / 1_000_000
    if f is T.Field.DAILY_BUDGET:
        return _num(lv.get("budget_micros"), "live.budget_micros") / 1_000_000
    if f in T.ENTITY_STATUS_FIELDS:
        key = "ad_group" if f is T.Field.AD_GROUP_STATUS else "ad"
        ent = lv.get(key)
        if not isinstance(ent, dict) or not ent.get("status"):
            raise _Deny(f"pha EXECUTE nhưng chưa đọc live {key} của lệnh trạng thái.")
        out = {"ad_group_id": str(ent.get("ad_group_id") or ""), "status": str(ent.get("status")).upper()}
        if f is T.Field.AD_STATUS:
            out["ad_id"] = str(ent.get("ad_id") or "")
        return out
    if f in T.CREATE_FIELDS:
        if "target_found" not in lv:
            raise _Deny("pha EXECUTE nhưng chưa tìm tên đích của lệnh tạo trên live.")
        return {"found": lv.get("target_found")}
    if f is T.Field.END_DATE:
        if "end_date" not in lv:
            raise _Deny("live không có hạn (end_date_time) của camp.")
        v = lv.get("end_date")
        return str(v)[:10] if v else None
    st = lv.get("status")
    if not st:
        raise _Deny("live không có trạng thái camp.")
    return str(st).upper()


def _sha_of(v: Any) -> str:
    """spec_sha256 của giá trị lệnh tạo (dict after {spec, spec_sha256, intent_key} / dict spec / chuỗi băm)."""
    if isinstance(v, dict):
        if v.get("spec_sha256"):
            return str(v["spec_sha256"])
        if isinstance(v.get("spec"), dict):
            return T.spec_sha256(v["spec"])
        return T.spec_sha256(v)
    return str(v or "")


def _same(f: T.Field, a: Any, b: Any) -> bool:
    if f is T.Field.TEXT_ASSETS:
        from uac_autopilot import copy_gate as CG
        from uac_autopilot import text_swap as TS
        ta, tb = TS.texts_of(a), TS.texts_of(b)
        if ta is None or tb is None:
            raise _Deny("danh sách chữ sai dạng.")
        return [CG.key(x) for x in ta] == [CG.key(x) for x in tb]
    if f is T.Field.STATUS:
        return str(a or "").upper() == str(b or "").upper()
    if f in T.ENTITY_STATUS_FIELDS:
        da = a if isinstance(a, dict) else {"status": a}
        db = b if isinstance(b, dict) else {"status": b}
        for k in ("ad_group_id", "ad_id"):
            if da.get(k) and db.get(k) and str(da[k]) != str(db[k]):
                return False
        return str(da.get("status") or "").upper() == str(db.get("status") or "").upper()
    if f in T.CREATE_FIELDS:
        return _sha_of(a) == _sha_of(b) and bool(_sha_of(a))
    if f is T.Field.END_DATE:
        return str(a or "")[:10] == str(b or "")[:10]
    return abs(_num(a, "giá trị") - _num(b, "giá trị")) < MONEY_EPS


_SETTING_ALIASES = {
    "labels": ("labels", "label_names"),
    "status": ("status", "campaign.status"),
    "primary_status": ("primary_status", "campaign.primaryStatus"),
    "bidding_system_status": ("bidding_system_status", "bidding_strategy_system_status",
                              "campaign.biddingStrategySystemStatus"),
}


def _setting(g: T.GuardContext, cid: str, key: str) -> Any:
    """Cài đặt camp theo snapshot: gctx.settings[cid] → metrics.extra (/extra['settings']) → live. Không có → _MISSING."""
    names = _SETTING_ALIASES.get(key, (key,))
    sources: list[Any] = []
    st = getattr(g, "settings", None)
    if isinstance(st, dict):
        sources.append(st.get(cid))
    m = (g.metrics or {}).get(cid) if g.metrics is not None else None
    if m is not None and isinstance(m.extra, dict):
        sources.append(m.extra)
        sources.append(m.extra.get("settings"))
    if isinstance(g.live, dict) and str(g.live.get("id", cid)) == str(cid):
        sources.append(g.live)
    for src in sources:
        if isinstance(src, dict):
            for n in names:
                if n in src and src[n] is not None:
                    return src[n]
    if key == "status":
        # camp máy tạo hôm nay chưa có trong ảnh chụp cài đặt: trạng thái lấy từ cây live (facts.load_tree)
        node = _tree_camp(g, cid)
        if node is not None and node.status:
            return node.status
    return _MISSING


def _tree(g: T.GuardContext) -> Optional[T.LiveTree]:
    t = getattr(g, "tree", None)
    return t if isinstance(t, T.LiveTree) else None


def _tree_camp(g: T.GuardContext, cid: str) -> Optional[T.LiveCampaign]:
    t = _tree(g)
    return (t.campaigns or {}).get(str(cid)) if t is not None else None


def _is_struct(p: T.Proposal) -> bool:
    """Lệnh cấu trúc: đòn cấu trúc (tạo / trạng thái ad group, ad / hạn camp) hoặc luật đổi khung / test trên trạng thái
    camp (bật / tạm dừng camp máy tạo). Lệnh TIỀN của luật test đi bộ guard thường (+ G29)."""
    if p.field is None:
        return False
    f = T.Field(p.field)
    return f in T.STRUCT_FIELDS or (f is T.Field.STATUS and _rule(p) in T.STRUCT_RULES)


def _camp_budget(g: T.GuardContext, cid: str) -> float:
    """Ngân sách ngày của một camp trong ô: chỉ số camp → cây live → bản ghi STRUCT_CREATED (camp máy tạo chưa có dòng
    chi nào). Không có → _Deny (đọc lỗi = từ chối)."""
    m = (g.metrics or {}).get(cid) if g.metrics is not None else None
    if m is not None and m.budget is not None:
        return _num(m.budget, f"budget camp {cid}")
    node = _tree_camp(g, cid)
    if node is not None and node.budget is not None:
        return _num(node.budget, f"ngân sách (cây live) camp {cid}")
    mc = (g.control.campaigns or {}).get(cid)
    rec = getattr(mc, "struct_record", None) if mc is not None else None
    if isinstance(rec, dict) and rec.get("daily_budget") is not None:
        return _num(rec.get("daily_budget"), f"ngân sách lúc tạo camp {cid}")
    raise _Deny(f"không đọc được ngân sách ngày của camp {cid}.")


def _labels(v: Any) -> list[str]:
    if v is _MISSING or v is None:
        return []
    if isinstance(v, str):
        parts = re.split(r"[|,]", v)
    else:
        parts = [str(x) for x in v]
    return [x.strip() for x in parts if x and x.strip()]


# ---- thời gian
def _tz(name: Optional[str]):
    if not name:
        raise _Deny("thiếu tên múi giờ.")
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(name)
    except Exception:  # noqa: BLE001 — máy thiếu dữ liệu múi giờ: chỉ nhận dạng lệch cố định
        n = name.strip()
        if n.upper() in ("UTC", "ETC/UTC", "GMT", "ETC/GMT", "Z"):
            return timezone.utc
        m = re.fullmatch(r"(?i)etc/gmt([+-])(\d{1,2})", n)
        if m:  # POSIX: Etc/GMT-7 = UTC+7
            hours = int(m.group(2)) * (-1 if m.group(1) == "+" else 1)
            return timezone(timedelta(hours=hours))
        m = re.fullmatch(r"(?:UTC)?([+-])(\d{2}):?(\d{2})", n)
        if m:
            sign = 1 if m.group(1) == "+" else -1
            return timezone(sign * timedelta(hours=int(m.group(2)), minutes=int(m.group(3))))
        raise _Deny(f"không nhận dạng được múi giờ `{name}`.") from None


def _parse_ts(s: Any) -> datetime:
    if isinstance(s, datetime):
        return s if s.tzinfo else s.replace(tzinfo=timezone.utc)
    if isinstance(s, date):
        return datetime(s.year, s.month, s.day, tzinfo=timezone.utc)
    if not isinstance(s, str) or not s.strip():
        raise _Deny(f"mốc thời gian rỗng/sai ({s!r}).")
    txt = s.strip().replace("Z", "+00:00")
    try:
        dt = datetime.fromisoformat(txt)
    except ValueError:
        raise _Deny(f"mốc thời gian sai định dạng ({s!r}).") from None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def _is_date_only(s: Any) -> bool:
    return isinstance(s, str) and bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", s.strip()))


def _until_active(until: Any, g: T.GuardContext) -> bool:
    """Mốc 'tới khi' còn hiệu lực? Ngày trần (YYYY-MM-DD) = hết ngày đó theo ngày dữ liệu."""
    if until in (None, ""):
        return False
    if _is_date_only(until) or (isinstance(until, date) and not isinstance(until, datetime)):
        d = until if isinstance(until, date) else date.fromisoformat(until.strip())
        return _as_of(g) <= d
    return _now(g) < _parse_ts(until)


def _account_tz(g: T.GuardContext):
    return _tz(getattr(g.control, "time_zone", None))


def _account_day(ts: Any, g: T.GuardContext) -> date:
    return _parse_ts(ts).astimezone(_account_tz(g)).date()


def _age_days(ts: Any, g: T.GuardContext) -> float:
    return (_now(g) - _parse_ts(ts)).total_seconds() / 86400.0


# ---- sổ
def _changes(g: T.GuardContext, cid: str, field_: Optional[T.Field] = None) -> list[T.ChangeRecord]:
    led = g.ledger
    if led is None:
        raise _Deny("không có trạng thái sổ (LedgerState).")
    out = []
    for c in led.changes or []:
        if str(c.campaign_id) != str(cid):
            continue
        if field_ is not None and T.Field(c.field) is not field_:
            continue
        out.append(c)
    return sorted(out, key=lambda c: _parse_ts(c.ts))


def _is_bot(c: T.ChangeRecord) -> bool:
    return str(c.actor_kind).lower() == "bot"


def _change_dir(c: T.ChangeRecord) -> T.Direction:
    return T.direction_of(c.field, c.before, c.after)


def _bot_writes(g: T.GuardContext, exclude_id: Optional[str]) -> list[tuple[str, str, datetime]]:
    """(action_id, campaign_id, ts) mọi lần ghi của bot đã/đang chạy (sổ action + ChangeRecord bot)."""
    led = g.ledger
    if led is None:
        raise _Deny("không có trạng thái sổ (LedgerState).")
    seen: set[str] = set()
    out = []
    for aid, act in (led.actions or {}).items():
        if aid == exclude_id:
            continue
        if T.ActionState(act.state) not in WRITE_COUNTED:
            continue
        ts = act.executed_at or act.created_at
        out.append((aid, str(act.proposal.campaign_id), _parse_ts(ts)))
        seen.add(aid)
    for c in led.changes or []:
        if _is_bot(c) and c.action_id not in seen and c.action_id != exclude_id:
            out.append((c.action_id or "", str(c.campaign_id), _parse_ts(c.ts)))
    return out


# ---- chính sách tiện dụng
@functools.lru_cache(maxsize=1)
def _writer_caps() -> dict[str, float]:
    """Trần cứng là HẰNG SỐ của writer — guard đọc để báo sớm; writer vẫn là chốt cuối."""
    import google_ads_update as gau  # noqa: PLC0415
    return {"tcpa_step": float(gau.MAX_TCPA_STEP), "budget_step": float(gau.MAX_BUDGET_STEP),
            "tcpa_kpi": float(gau.MAX_TCPA_KPI_RATIO)}


def _rounding_steps(policy: T.PolicyBundle, currency: str, field_: T.Field) -> list[tuple[Optional[float], float]]:
    """Qua config.rounding_steps; khi module config chưa hiện thực (stub) thì đọc trực tiếp policy.params.rounding
    (cùng hình `[[ngưỡng_trên|null, bước], …]`). Tiền tệ/trường không khai → ConfigError."""
    try:
        from uac_autopilot import config as _config  # noqa: PLC0415
        return [(None if t is None else float(t), float(s)) for t, s in _config.rounding_steps(policy, currency, field_)]
    except NotImplementedError:
        pass
    cur = str(currency or "").strip().upper()
    table = (policy.params.get("rounding") or {}).get(cur) if isinstance(policy.params, dict) else None
    rows = (table or {}).get(T.Field(field_).value) if isinstance(table, dict) else None
    if not rows:
        raise T.ConfigError(f"Chưa khai luật làm tròn cho tiền tệ {cur or '?'} / trường {T.Field(field_).value} "
                            "trong config/uac_autopilot.json → rounding.")
    out = []
    for row in rows:
        thr, step = row[0], row[1]
        step = float(step)
        if step <= 0:
            raise T.ConfigError(f"Bước làm tròn {cur}/{T.Field(field_).value} phải > 0.")
        out.append((None if thr is None else float(thr), step))
    out.sort(key=lambda x: math.inf if x[0] is None else x[0])
    if out[-1][0] is not None:
        raise T.ConfigError(f"Luật làm tròn {cur}/{T.Field(field_).value} thiếu dòng cuối ngưỡng null.")
    return out


def _step_for(value: float, steps: list[tuple[Optional[float], float]]) -> float:
    for thr, step in steps:
        if thr is None or value < thr:
            return step
    return steps[-1][1]


def _round_value(after: float, before: float, steps: list[tuple[Optional[float], float]]) -> float:
    """Tăng → tròn XUỐNG; giảm → tròn LÊN (về phía giá trị trước). Không bao giờ đổi chiều: lỡ vượt qua
    giá trị trước thì trả đúng giá trị trước (no-op — G26 sẽ chặn)."""
    if after == before:
        return after
    step = _step_for(after, steps)
    q = Decimal(repr(float(after))) / Decimal(repr(step))
    mode = ROUND_FLOOR if after > before else ROUND_CEILING
    val = float(q.to_integral_value(rounding=mode) * Decimal(repr(step)))
    if after > before and val < before:
        return before
    if after < before and val > before:
        return before
    return val


def _direction_allowed(verdict: Optional[T.QualityVerdict], direction: T.Direction, *, is_pressure: bool,
                       is_rollback_down: bool) -> tuple[bool, str]:
    """quality.direction_allowed (hàm dùng chung với policy). Khi module quality còn là stub → bảng §4 dự phòng."""
    try:
        from uac_autopilot import quality as _quality  # noqa: PLC0415
        return bool(_quality.direction_allowed(verdict, direction, is_pressure=is_pressure,
                                               is_rollback_down=is_rollback_down)), "quality"
    except NotImplementedError:
        return _direction_allowed_table(verdict, direction, is_pressure=is_pressure,
                                        is_rollback_down=is_rollback_down), "guards_table"


def _direction_allowed_table(verdict: Optional[T.QualityVerdict], direction: T.Direction, *, is_pressure: bool,
                             is_rollback_down: bool) -> bool:
    """Bảng §4 plan (dự phòng tới khi quality.direction_allowed có): XANH mọi hướng · VÀNG cấm tăng ·
    ĐỎ(traffic) cấm tăng + cấm ép · ĐỎ(app/mùa) chỉ cấm tăng · THIẾU MẪU/MẤT DỮ LIỆU/CHƯA CÓ NỀN (và None)
    chỉ giảm/phanh/hoàn chiều giảm · CHƯA ĐO CẤP CAMP: không chặn (lớp duyệt do classify nâng)."""
    d = T.Direction(direction)
    state = T.QualityState.DATA_MISSING if verdict is None else T.QualityState(verdict.state)
    if d is T.Direction.NONE:
        return True
    if state is T.QualityState.GREEN or state is T.QualityState.NOT_MEASURED:
        return True
    if state is T.QualityState.AMBER:
        return d is T.Direction.DOWN
    if state is T.QualityState.RED:
        cause = T.QualityCause(verdict.cause) if verdict is not None else T.QualityCause.NONE
        if cause in (T.QualityCause.APP_OR_SEASON, T.QualityCause.APP_RELEASE):
            return d is T.Direction.DOWN
        return d is T.Direction.DOWN and not is_pressure
    # INSUFFICIENT / DATA_MISSING / NO_BASELINE
    return d is T.Direction.DOWN and (not is_pressure or is_rollback_down)


# ============================================================================ làm tròn (G26)
def round_safe(proposal: T.Proposal, currency: str, policy: T.PolicyBundle) -> T.Proposal:
    """G26: làm tròn `after` về phía AN TOÀN theo bảng làm tròn của tiền tệ live (giảm: tròn lên; tăng: tròn
    xuống — không bao giờ vượt trần sau làm tròn), tính lại step_pct. Trả bản sao; tiền tệ chưa khai → ConfigError."""
    p = proposal
    if p.field is None or T.Field(p.field) in (T.Field.STATUS, T.Field.TEXT_ASSETS) or T.is_struct_field(p.field):
        return dataclasses.replace(p)       # không phải tiền: không làm tròn (đòn cấu trúc giữ nguyên giá trị)
    f = T.Field(p.field)
    steps = _rounding_steps(policy, currency, f)
    try:
        before, after = float(p.before), float(p.after)
    except (TypeError, ValueError):
        raise T.DataError(f"Đề xuất camp {p.campaign_id}: giá trị trước/sau không phải số "
                          f"({p.before!r} → {p.after!r}).") from None
    if not (math.isfinite(before) and math.isfinite(after)):
        raise T.DataError(f"Đề xuất camp {p.campaign_id}: giá trị không hữu hạn.")
    val = _round_value(after, before, steps)
    d = T.direction_of(f, before, val)
    return dataclasses.replace(p, after=val, step_pct=T.step_pct(f, before, val), direction=d,
                               is_increase=d is T.Direction.UP)


# ============================================================================ chạy guard
def evaluate(action: T.Action, gctx: T.GuardContext, phase: T.Phase) -> list[T.GuardResult]:
    """Chạy PLAN_GUARDS hoặc EXECUTE_GUARDS; KHÔNG dừng ở guard đầu tiên (báo cáo cần đủ danh sách guard chạm)."""
    ph = T.Phase(phase)
    p = getattr(action, "proposal", None)
    if p is not None and p.field is not None and T.is_text_field(p.field):
        ids: tuple[Any, ...] = TEXT_EXECUTE_GUARDS if ph is T.Phase.EXECUTE else TEXT_PLAN_GUARDS
    elif p is not None and _is_struct(p):
        ids = STRUCT_EXECUTE_GUARDS if ph is T.Phase.EXECUTE else STRUCT_PLAN_GUARDS
    else:
        ids = EXECUTE_GUARDS if ph is T.Phase.EXECUTE else PLAN_GUARDS
        if p is not None and _rule(p) in T.TEST_RULES:
            ids = ids + ("G29",)          # lệnh tiền của luật test (giảm ngân sách camp test…)
    return [(_V3_GUARDS[gid] if isinstance(gid, str) and gid in _V3_GUARDS else GUARDS[gid])(action, gctx, ph)
            for gid in ids]


def run_all(action: T.Action, gctx: T.GuardContext,
            phase: T.Phase) -> tuple[list[T.GuardResult], Optional[T.GuardResult]]:
    """(mọi kết quả, kết quả không đạt ĐẦU TIÊN theo thứ tự chạy hoặc None)."""
    results = evaluate(action, gctx, phase)
    first = next((r for r in results if r.outcome is not T.GuardOutcome.PASS), None)
    return results, first


# ============================================================================ G01–G26
@_guard(G.G01)
def g01_kill(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Kill switch: global.kill_switch · control mode OFF · nhãn claude-hold · KILL trong sổ · DUNG email · run.py kill.
    Phanh/hoàn chiều giảm KHÔNG được miễn G01 (kill = không ghi gì)."""
    p = _prop(a)
    ks = _glob(g, "kill_switch")
    if not isinstance(ks, bool):
        return _no(f"công tắc dừng toàn cục đọc không ra đúng/sai ({ks!r}) — coi như đang dừng.", source="global")
    if ks:
        return _no("công tắc dừng toàn cục đang BẬT (global.kill_switch).", source="global")
    if T.Mode.parse(g.control.mode) is T.Mode.OFF:
        return _no("control file của sản phẩm đặt mode = OFF.", source="control_off")
    led = g.ledger
    if led is None:
        raise _Deny("không có trạng thái sổ — không biết có lệnh DỪNG hay không.")
    if not led.chain_ok:
        return _no("chuỗi băm của sổ hỏng — sản phẩm bị DỪNG tới khi đối soát.", source="ledger")
    k = led.kill
    if k is None:
        raise _Deny("trạng thái DỪNG trong sổ không đọc được.")
    if k.active:
        src = {"email": "lệnh DUNG qua email", "cli": "lệnh dừng từ dòng lệnh", "label": f"nhãn {HOLD_LABEL}",
               "global": "công tắc toàn cục", "control_off": "control mode OFF"}.get(k.source, "dòng KILL trong sổ")
        return _no(f"sản phẩm đang DỪNG ({src}; phạm vi {k.scope or '?'}; lý do: {k.reason or '—'}).",
                   source=k.source or "ledger", scope=k.scope, since=k.since, by=k.by)
    labels = _setting(g, p.campaign_id, "labels")
    if phase is T.Phase.EXECUTE:
        # pha thực thi: nhãn LIVE bắt buộc (người gắn claude-hold sau lượt kéo số); gộp với ảnh chụp (phía chặt)
        live = g.live if isinstance(g.live, dict) and str(g.live.get("id", p.campaign_id)) == str(p.campaign_id) \
            else None
        if live is None or live.get("labels") is None:
            raise _Deny(f"không đọc được nhãn LIVE của camp {p.campaign_id} — không loại được nhãn {HOLD_LABEL}.")
        labels = _labels(live.get("labels")) + (_labels(labels) if labels is not _MISSING else [])
    if labels is _MISSING:
        raise _Deny(f"không đọc được nhãn của camp {p.campaign_id} — không loại được nhãn {HOLD_LABEL}.")
    if HOLD_LABEL in {x.lower() for x in _labels(labels)}:
        return _no(f"camp {p.campaign_id} đang gắn nhãn {HOLD_LABEL}.", source="label")
    return _ok()


@_guard(G.G02)
def g02_mode(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Chế độ hiệu lực cho phép lớp hành động (SHADOW/OFF chặn mọi ghi)."""
    p = _prop(a)
    cls = _cls(a)
    if cls in (T.ActionClass.MANUAL, T.ActionClass.FORBIDDEN):
        return _no(f"lớp {cls.value} không bao giờ được ghi tự động.", action_class=cls.value)
    if g.effective_mode is None:
        raise _Deny("thiếu chế độ hiệu lực.")
    layers = [T.Mode.parse(g.effective_mode), T.Mode.parse(g.control.mode)]
    mc = g.control.campaigns.get(p.campaign_id)
    if mc is not None:
        layers.append(T.Mode.parse(mc.mode))
    mode = T.mode_min(*layers)
    if mode in (T.Mode.OFF, T.Mode.SHADOW):
        return _no(f"chế độ hiệu lực là {mode.value} — chỉ báo cáo, không ghi.", mode=mode.value)
    # Pha PLAN không chặn: ở APPROVE, lớp AUTO đi vào PENDING_APPROVAL (thư xin duyệt) — chặn ở PLAN làm mọi lệnh AUTO
    # thành BLOCKED, không ai được hỏi, P2 "duyệt rồi chạy" không chạy được lệnh AUTO nào (stress test 10/11/2026).
    # Điều kiện "phải có DUYET/HOAN" chỉ áp ngay trước khi ghi.
    if mode is T.Mode.APPROVE and cls is T.ActionClass.AUTO and not _is_safety_down(p) and phase is T.Phase.EXECUTE:
        approved = any(T.ApprovalVerb(x.verb) in (T.ApprovalVerb.DUYET, T.ApprovalVerb.HOAN)
                       for x in (a.approvals or []))
        if not approved:
            return _no("chế độ APPROVE: hành động lớp AUTO cần DUYET/HOAN trước khi chạy.", mode=mode.value)
    return _ok(mode=mode.value, action_class=cls.value)


def _lease_until(hold: Any) -> Optional[datetime]:
    claim = getattr(hold, "claim", None) if not isinstance(hold, dict) else hold.get("claim")
    raw = (claim or {}).get("lease_until") if isinstance(claim, dict) else None
    if not raw:
        return None
    try:
        dt = datetime.fromisoformat(str(raw).replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


@_guard(G.G03)
def g03_runner(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Máy đang GIỮ KHOÁ (GG, sản phẩm) còn hạn (sổ khoá chung — run.is_runner = config.holds_claim) + không chạy thử
    + giữ khoá độc quyền của lượt (g.lock_held). `gctx.claim_hold` (gắn thêm) có thì khoá phải ok và còn hạn lúc
    run.now — pha EXECUTE so với giờ THẬT lúc ghi (max(run.now, _wall_now) — SAFETY-6: lượt dài 20–45 phút kéo số mở
    khi khoá còn vài phút không được ghi sau khi khoá hết hạn / máy khác đã takeover)."""
    run = g.run
    if not run.is_runner or run.dry_run:
        return _no("máy này không giữ khoá sản phẩm (sổ khoá autopilot-claims) hoặc lượt chạy thử — chỉ báo cáo.",
                   holder=run.is_runner, dry_run=run.dry_run)
    hold = getattr(g, "claim_hold", None)
    if hold is not None:
        ok = hold.get("ok") if isinstance(hold, dict) else getattr(hold, "ok", False)
        if not ok:
            why = hold.get("reason") if isinstance(hold, dict) else getattr(hold, "reason", "")
            return _no(f"máy này không còn giữ khoá sản phẩm: {why or 'sổ khoá từ chối'}.")
        until = _lease_until(hold)
        t = _now(g)
        if until is not None and phase is T.Phase.EXECUTE:
            t = max(t, _wall_now(g))
        if until is not None and t >= until:
            return _no(f"khoá sản phẩm của máy này đã hết hạn lúc {until.isoformat()} — gia hạn (lượt MAIN) rồi mới ghi.",
                       lease_until=until.isoformat(), checked_at=t.isoformat())
    if g.lock_held is not True:
        return _no("không giữ khoá độc quyền của lượt chạy.")
    return _ok()


@_guard(G.G04)
def g04_activation(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Kích hoạt ACTIVE theo mã KHOÁ (LOCK_KEYS: control_sha + approvers_sha = dòng CONTROL_ACTIVATE cuối của sổ);
    engine_sha / policy_sha là mã kiểm toán — đổi không chặn (D5). Ô còn hiệu lực (plan tháng có khai)."""
    p = _prop(a)
    act = g.activation
    if act is None:
        raise _Deny("không có trạng thái kích hoạt.")
    status = T.ActivationStatus(act.status)
    if status is not T.ActivationStatus.ACTIVE:
        return _no(f"sản phẩm chưa ở trạng thái kích hoạt ({status.value}).", status=status.value,
                   mismatched=list(act.mismatched or []))
    led_act = act.ledger or {}
    bad = []
    for k in LOCK_KEYS:
        c, l_ = (act.computed or {}).get(k), led_act.get(k)
        if not (isinstance(c, str) and T.SHA256_RE.match(c) and c == l_):
            bad.append(k)
    st_act = g.ledger.activation if g.ledger is not None else None
    if st_act is not None:
        bad += [k for k in LOCK_KEYS if st_act.get(k) != (act.computed or {}).get(k) and k not in bad]
    if g.control.sha and g.control.sha != (act.computed or {}).get("control_sha") and "control_sha" not in bad:
        bad.append("control_sha")
    if bad:
        return _no(f"mã khoá kích hoạt lệch so với lần kích hoạt: {', '.join(bad)} — về SHADOW tới KICHHOAT.",
                   mismatched=bad)
    pm = _month_plan(g, p)
    cm = (g.cells or {}).get(p.cell) if g.cells is not None else None
    if cm is not None and not cm.valid:
        return _no(f"ô {p.cell} không hợp lệ: {cm.invalid_reason or '—'}.", cell=p.cell)
    # D5: mã engine đổi → tự kiểm (SELFCHECK). Thuộc tính gắn thêm `gctx.engine_selfcheck` (run.py): None = không theo
    # dõi / đã đạt từ trước; True = đạt; False = chưa đạt / quá giờ / đang chờ → lượt này CHỈ giảm / phanh / dừng
    sc = getattr(g, "engine_selfcheck", None)
    if sc is False and not _write_down_ok(p):
        return _no("mã engine vừa đổi mà tự kiểm (SELFCHECK) chưa đạt — lượt này chỉ cho lệnh giảm / phanh / dừng.",
                   engine_selfcheck=False)
    return _ok(month=pm.month)


def _write_down_ok(p: T.Proposal) -> bool:
    """Lệnh được chạy khi worktree đường ghi bẩn (D5): chiều GIẢM chi (giảm ngân sách / hạ tCPA / tạm dừng), phanh,
    hoàn chiều giảm (kể cả hoàn chữ), lệnh dừng của người qua thư."""
    return _is_safety_down(p) or _human_mail_stop(p) or _dir(p) is T.Direction.DOWN


@_guard(G.G05)
def g05_worktree(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """File ĐƯỜNG GHI (mã engine/lõi/writer, config autopilot, control của sản phẩm) không sửa dở. KHÔNG còn ràng buộc
    commit (D5 — pull code mới là chạy ngay). Bẩn / không đọc được git → lượt này chỉ cho lệnh chiều giảm / phanh /
    dừng; lý do nêu tên file. File ngoài đường ghi (docs, dữ liệu, báo cáo) không tính."""
    p = _prop(a)
    dirty = getattr(g, "worktree_dirty", None)
    files = sorted({str(x) for x in dirty}) if isinstance(dirty, (list, tuple, set, frozenset)) else None
    clean = g.worktree_clean
    if clean is True and not files:
        return _ok(commit=(g.worktree_commit or "").strip().lower() or None)
    if clean is None and files is None:
        why = "chưa đọc được trạng thái git của worktree"
    elif files:
        more = f" (+{len(files) - 5} file)" if len(files) > 5 else ""
        why = "file đường ghi đang sửa dở / chưa commit: " + ", ".join(files[:5]) + more
    else:
        why = "worktree có file đường ghi đang sửa dở / chưa commit"
    if _write_down_ok(p):
        return _ok(exempt="chiều giảm / phanh / dừng chạy được khi worktree bẩn", dirty=files or [], note=why)
    return _no(f"{why} — lượt này chỉ cho lệnh giảm / phanh / dừng.", dirty=files or [])


@_guard(G.G06)
def g06_scope(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Sản phẩm phân giải chặt; tài khoản thuộc sản phẩm; header đúng (direct_accounts)."""
    p = _prop(a)
    code = _code(g)
    others = {"đề xuất": p.product, "control": g.control.product, "lượt chạy": g.run.product,
              "chính sách": g.policy.product}
    wrong = [k for k, v in others.items() if v != code]
    if wrong:
        return _no(f"mã sản phẩm không khớp ({', '.join(wrong)} ≠ {code}).", **{k: v for k, v in others.items()})
    if not g.ctx.autopilot_enabled:
        return _no(f"sản phẩm {code} chưa bật autopilot trong config/projects.json.")
    m = T.ACTION_ID_RE.match(a.action_id or "")
    if not m or m.group(1) != code:
        return _no(f"mã hành động {a.action_id!r} sai dạng hoặc không thuộc sản phẩm {code}.")
    cust = str(p.customer_id or "")
    if not T.CUSTOMER_ID_RE.match(cust):
        return _no(f"tài khoản {cust!r} sai dạng.")
    accounts = set(g.ctx.accounts or [])
    ctrl_accounts = set(g.control.accounts or [])
    if cust not in accounts:
        return _no(f"tài khoản {cust} không thuộc sản phẩm {code} theo config/projects.json.")
    if cust not in ctrl_accounts:
        return _no(f"tài khoản {cust} không khai trong control file của {code}.")
    if g.ctx.direct_accounts is None:
        raise _Deny("không đọc được danh sách tài khoản đăng nhập trực tiếp (header).")
    return _ok(direct_access=cust in set(g.ctx.direct_accounts))


@_guard(G.G07)
def g07_allowlist(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """(tài khoản, camp, app_id) có trong control (bản HIỆU LỰC: kể cả camp máy tạo đăng ký qua STRUCT_CREATED); app_id
    live thuộc sản phẩm; đòn bẩy ∈ allowed_levers. Lệnh tạo: camp của lệnh = camp NGUỒN / camp CHỨA (ô của thực thể mới
    có thể khác ô nguồn — G28 kiểm ô đích)."""
    p = _prop(a)
    f = _field(p)
    mc = g.control.campaigns.get(p.campaign_id)
    if mc is None:
        why = f"camp {p.campaign_id} không có trong danh sách cho phép của control file."
        if str(p.campaign_id) in set(getattr(g.control, "unmanaged_assign", None) or {}):
            why = f"camp {p.campaign_id} khai ở unmanaged_assign — chỉ tính tải, máy không ghi."
        return _no(why)
    if str(mc.customer_id) != str(p.customer_id):
        return _no(f"camp {p.campaign_id} khai ở tài khoản {mc.customer_id}, đề xuất ghi tài khoản {p.customer_id}.")
    if str(mc.app_id) != str(p.app_id):
        return _no(f"camp {p.campaign_id} khai app {mc.app_id}, đề xuất mang app {p.app_id}.")
    if mc.cell != p.cell and f not in T.CREATE_FIELDS:
        return _no(f"camp {p.campaign_id} khai ở ô {mc.cell}, đề xuất gắn ô {p.cell}.")
    if str(p.app_id) not in (g.ctx.app_ids or {}):
        return _no(f"app {p.app_id} không thuộc sản phẩm {_code(g)}.")
    levers = {T.Field(x) for x in (mc.allowed_levers or [])}
    if f not in levers:
        return _no(f"đòn bẩy {f.value} không nằm trong allowed_levers của camp {p.campaign_id}.",
                   allowed=[x.value for x in levers])
    if phase is T.Phase.EXECUTE:
        lv = _live(g)
        if str(lv.get("id") or "") != str(p.campaign_id):
            return _no(f"live trả camp {lv.get('id')!r}, không phải {p.campaign_id}.")
        live_app = str(lv.get("app_id") or "")
        if not live_app or live_app != str(p.app_id) or live_app not in (g.ctx.app_ids or {}):
            return _no(f"app live của camp ({live_app or '?'}) không khớp/không thuộc sản phẩm.", live_app=live_app)
    return _ok(lever=f.value)


@_guard(G.G08)
def g08_currency(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    p = _prop(a)
    lv = _live(g)
    live_cur = str(lv.get("currency") or "").strip().upper()
    if not live_cur:
        raise _Deny("không đọc được tiền tệ live của tài khoản.")
    ctl = str(g.control.currency or "").strip().upper()
    prop_cur = str(p.currency or "").strip().upper()
    if not ctl:
        raise _Deny("control file không khai tiền tệ.")
    if live_cur != ctl or prop_cur != ctl:
        return _no(f"tiền tệ lệch: live {live_cur}, control {ctl}, đề xuất {prop_cur or '?'}.",
                   live=live_cur, control=ctl, proposal=prop_cur)
    return _ok(currency=live_cur)


@_guard(G.G09)
def g09_campaign_shape(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """ENABLED (trừ lệnh bật), ngân sách không dùng chung, TARGET_CPA, goal install."""
    p = _prop(a)
    f = _field(p)
    lv = _live(g)
    st = str(lv.get("status") or "").upper()
    if not st:
        raise _Deny("live không có trạng thái camp.")
    if st == "REMOVED":
        return _no("camp đã bị xoá.")
    allowed = [str(x).upper() for x in _pol(g, "eligibility.allowed_statuses")]
    if f is T.Field.STATUS and _dir(p) is T.Direction.UP:
        if st != "PAUSED":
            return _no(f"lệnh bật camp nhưng camp đang {st}.", status=st)
    elif st not in allowed:
        return _no(f"camp đang {st}, không thuộc trạng thái cho phép ({', '.join(allowed)}).", status=st)
    bidding = str(lv.get("bidding") or "")
    if bidding not in [str(x) for x in _pol(g, "eligibility.bidding")]:
        return _no(f"chiến lược giá thầu {bidding or '?'} không được phép.", bidding=bidding)
    if lv.get("portfolio"):
        return _no("camp dùng chiến lược giá thầu danh mục — đổi sẽ lan sang camp khác.")
    goal = str(lv.get("goal") or "")
    if goal not in [str(x) for x in _pol(g, "eligibility.goal_types")]:
        return _no(f"mục tiêu {goal or '?'} không phải install.", goal=goal)
    if not lv.get("budget_resource"):
        return _no("camp không có ngân sách riêng.")
    refs = lv.get("budget_reference_count")
    if refs is None:
        raise _Deny("không đọc được số camp dùng ngân sách này.")
    if bool(lv.get("budget_explicitly_shared")) or int(refs) != 1:
        return _no(f"ngân sách dùng chung ({refs} camp).", refs=refs)
    return _ok()


@_guard(G.G10)
def g10_integrity(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Qua cổng toàn vẹn hôm nay; trượt → chỉ chiều trong integrity.allowed_directions."""
    p = _prop(a)
    ir = g.integrity
    if ir is None:
        raise _Deny("chưa có kết quả cổng toàn vẹn của lượt này.")
    if ir.product != _code(g):
        return _no(f"kết quả cổng toàn vẹn thuộc sản phẩm {ir.product}, không phải {_code(g)}.")
    if ir.as_of != _as_of(g):
        return _no(f"kết quả cổng toàn vẹn của ngày {ir.as_of}, không phải hôm nay ({_as_of(g)}).")
    d = _dir(p)
    allowed = {T.Direction(x) for x in (ir.allowed_directions or [])}
    failed = [c.check.value if isinstance(c.check, T.IntegrityCheckId) else str(c.check)
              for c in (ir.checks or []) if not c.ok]
    if ir.conv_action_changed and (d is T.Direction.UP or _is_pressure(p)):
        return _no("cấu hình conversion_action vừa đổi — chặn tăng và ép giá.", failed=failed)
    if d is T.Direction.UP and (not ir.passed or T.Direction.UP not in allowed):
        return _no("cổng toàn vẹn hôm nay không đạt — chỉ cho giảm và phanh.", failed=failed)
    if d is T.Direction.DOWN and T.Direction.DOWN not in allowed:
        return _no("cổng toàn vẹn không cho cả chiều giảm.", failed=failed)
    return _ok(passed=ir.passed, failed=failed)


@_guard(G.G11)
def g11_status(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """primary_status trong danh sách cho phép; learning → chỉ giảm."""
    p = _prop(a)
    f = _field(p)
    d = _dir(p)
    try:
        m = _metrics(g, p.campaign_id)
    except _Deny:
        # chiều GIẢM (tạm dừng / hạ): learning chỉ chặn chiều tăng nên không cần chỉ số — camp máy tạo vừa bật chưa có
        # số ngày nào vẫn tạm dừng được (HOAN / DUNG HOAN cùng ngày). Chiều tăng: đọc lỗi = từ chối (tích hợp Z)
        if d is not T.Direction.DOWN:
            raise
        m = None
    status = _setting(g, p.campaign_id, "status")
    primary = _setting(g, p.campaign_id, "primary_status")
    bss = _setting(g, p.campaign_id, "bidding_system_status")
    if status is _MISSING:
        raise _Deny(f"không đọc được trạng thái camp {p.campaign_id}.")
    if primary is _MISSING:
        raise _Deny(f"không đọc được primary_status của camp {p.campaign_id}.")
    status, primary = str(status).upper(), str(primary).upper()
    if f is T.Field.STATUS and d is T.Direction.UP:
        if status != "PAUSED":
            return _no(f"lệnh bật camp nhưng camp đang {status}.", status=status)
    elif f is T.Field.STATUS and d is T.Direction.DOWN:
        # tạm dừng: ảnh chụp cài đặt (kéo lúc 10:00) có thể còn PAUSED khi camp vừa được bật trong ngày — G18 so-và-đặt
        # trên giá trị LIVE quyết; camp live đã dừng → ALREADY_APPLIED (tích hợp Z, SPEC v3 HOAN / DUNG HOAN cùng ngày)
        pass
    elif status not in [str(x).upper() for x in _pol(g, "eligibility.allowed_statuses")]:
        return _no(f"camp đang {status} — trạng thái không cho phép.", status=status)
    if primary in [str(x).upper() for x in _pol(g, "eligibility.blocked_primary_status")]:
        return _no(f"primary_status {primary} — camp không đủ điều kiện để đổi.", primary_status=primary)
    learning = bool(m is not None and m.learning) or primary == "LEARNING" or (
        bss is not _MISSING and str(bss).upper().startswith("LEARNING"))
    if learning and d is not T.Direction.DOWN:
        return _no("camp đang learning — chỉ cho phép giảm.", learning_days=getattr(m, "learning_days", None))
    return _ok(learning=learning, primary_status=primary)


_ASSET_HINTS = ("ASSET", "AD_GROUP", "AD ")


def _event_lever(e: T.ChangeEventRow) -> str:
    rt = str(e.resource_type or "").upper()
    cf = str(e.changed_fields or "").lower()
    if rt == "CAMPAIGN_BUDGET" or "amount_micros" in cf:
        return T.Field.DAILY_BUDGET.value
    if "target_cpa" in cf:
        return T.Field.TARGET_CPA.value
    if rt == "CAMPAIGN" and re.search(r"(^|[,|\s])status($|[,|\s])", cf):
        return T.Field.STATUS.value
    if any(h in rt for h in _ASSET_HINTS):
        return "asset"
    return "other"


def _freeze_days(lever: str, f: T.Field, g: T.GuardContext) -> float:
    """Ma trận đóng băng sau sửa ngoài bot: cùng đòn 14 ngày, đòn kia 3 ngày, asset/ad group → tCPA 3 ngày.
    SPEC v3 §A.5.3-f: lệnh cấu trúc (tạo / trạng thái ad group, ad / hạn) — người vừa sửa tay camp (kể cả asset / ad
    group) trong human_other_lever ngày → không đổi khung camp đó."""
    if lever == f.value:
        return float(_pol(g, "cooldown_days.human_lever"))
    if lever == "asset":
        if T.is_struct_field(f):
            return float(_pol(g, "cooldown_days.human_other_lever"))
        return float(_pol(g, "cooldown_days.human_asset_tcpa")) if f is T.Field.TARGET_CPA else 0.0
    return float(_pol(g, "cooldown_days.human_other_lever"))


@_guard(G.G12)
def g12_human(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Người sửa → đóng băng theo đòn bẩy (14 ngày đòn đó, 3 ngày đòn kia; asset/ad group → tCPA 3 ngày);
    HUMAN_OWNED; không bao giờ sửa ngược giá trị người đặt; pha EXECUTE soi thêm g.live_change_events."""
    p = _prop(a)
    f = _field(p)
    cid = p.campaign_id
    led = g.ledger
    if led is None:
        raise _Deny("không có trạng thái sổ.")
    # SPEC v3: tạm dừng thực thể con (ad group / ad) / rút ngắn hạn là chiều giảm — đóng băng của ĐÒN KHÁC không chặn
    safety = _is_safety_down(p) or (T.is_struct_field(f) and f not in T.CREATE_FIELDS
                                    and _dir(p) is T.Direction.DOWN)
    if f"{cid}|{f.value}" in (led.human_owned or {}):
        return _no(f"đòn bẩy {f.value} của camp {cid} đang HUMAN_OWNED — chờ nhãn claude-release.",
                   since=led.human_owned[f"{cid}|{f.value}"])
    for key in (f"{cid}|{f.value}", f"{cid}|*"):
        until = (led.lever_frozen_until or {}).get(key)
        if until and _until_active(until, g):
            if safety and key.endswith("|*"):
                continue
            return _no(f"đòn bẩy {f.value} của camp {cid} đang đóng băng tới {until} do người sửa.", until=until)
    rid = _rule(p)
    if rid is not None:
        until = (led.rule_disabled_until or {}).get(f"{cid}|{rid.value}")
        if until and _until_active(until, g):
            return _no(f"luật {rid.value} đã bị tắt cho camp {cid} tới {until} (người sửa ngược nhiều lần).",
                       until=until)
    win = float(_pol(g, "anti_oscillation.reverse_window_days"))
    for c in _changes(g, cid):
        if _is_bot(c):
            continue
        age = _age_days(c.ts, g)
        lever = T.Field(c.field).value
        days = _freeze_days(lever, f, g)
        if age < days and not (safety and lever != f.value):
            return _no(f"người vừa sửa {lever} của camp {cid} ({age:.1f} ngày trước) — đóng băng {days:g} ngày.",
                       lever=lever, age_days=round(age, 2))
        if T.Field(c.field) is f and age < win and c.before is not None and _same(f, p.after, c.before) \
                and not _same(f, p.before, c.before):
            return _no(f"đề xuất đặt lại đúng giá trị người đã bỏ ({c.before}) — không sửa ngược giá trị người đặt.",
                       human_before=c.before, human_after=c.after)
    if phase is T.Phase.EXECUTE:
        evs = g.live_change_events
        if evs is None:
            raise _Deny("pha EXECUTE nhưng chưa đọc change_event live của camp.")
        for e in evs:
            if str(e.campaign_id) != str(cid) or e.is_bot:
                continue
            lever = _event_lever(e)
            age = _age_days(e.ts, g)
            days = _freeze_days(lever, f, g)
            if age < days and not (safety and lever != f.value):
                return _no(f"change_event live: có sửa ngoài bot ({lever}, {e.client_type}) {age:.1f} ngày trước — "
                           f"đóng băng {days:g} ngày.", lever=lever, client_type=e.client_type,
                           age_days=round(age, 2))
    return _ok()


@_guard(G.G13)
def g13_cooldown(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """tCPA = max(7 ngày, đủ 100 conversion), 14 ngày nếu < 15 install/ngày; ngân sách 7 ngày; sau hoàn 14 ngày.
    Phanh và hoàn được miễn cooldown (vẫn tính vào G16)."""
    p = _prop(a)
    f = _field(p)
    cid = p.campaign_id
    led = g.ledger
    if led is None:
        raise _Deny("không có trạng thái sổ.")
    rid = _rule(p)
    if rid is not None:
        key = f"{cid}|{rid.value}|{_dir(p).value}"
        until = (led.suppressed_until or {}).get(key)
        if until and _until_active(until, g):
            return _no(f"đề xuất cùng luật/chiều cho camp {cid} đã bị TỪ CHỐI — không đề xuất lại tới {until}.",
                       until=until)
    if _is_brake(p) or _is_rollback(p):
        return _ok(exempt="phanh/hoàn")
    hist = _changes(g, cid, f)
    after_rb = float(_pol(g, "cooldown_days.after_rollback"))
    for c in hist:
        if c.is_rollback and _age_days(c.ts, g) < after_rb:
            return _no(f"camp {cid} vừa được hoàn {f.value} ({_age_days(c.ts, g):.1f} ngày) — chờ {after_rb:g} ngày.")
    if not hist:
        return _ok(last_change=None)
    last = hist[-1]
    age = _age_days(last.ts, g)
    if f is T.Field.TARGET_CPA:
        m = _metrics(g, cid)
        ipd = _num(m.installs_per_day, "installs_per_day")
        low_ipd = float(_pol(g, "cooldown_days.low_volume_ipd"))
        if ipd < low_ipd:
            need = float(_pol(g, "cooldown_days.tcpa_low_volume"))
            if age < need:
                return _no(f"cooldown tCPA (volume thấp {ipd:.1f} install/ngày): {age:.1f}/{need:g} ngày.",
                           age_days=round(age, 2))
            return _ok(age_days=round(age, 2))
        need = float(_pol(g, "cooldown_days.tcpa"))
        min_conv = float(_pol(g, "cooldown_days.tcpa_min_conv_since"))
        conv_since = m.extra.get("conv_since_last_tcpa_change") if isinstance(m.extra, dict) else None
        conv_since = _num(conv_since, "conv_since_last_tcpa_change") if conv_since is not None else ipd * age
        if age < need or conv_since < min_conv:
            return _no(f"cooldown tCPA: {age:.1f}/{need:g} ngày, {conv_since:.0f}/{min_conv:g} conversion từ lần đổi cuối.",
                       age_days=round(age, 2), conv_since=round(conv_since, 1))
        return _ok(age_days=round(age, 2), conv_since=round(conv_since, 1))
    if f is T.Field.DAILY_BUDGET:
        need = float(_pol(g, "cooldown_days.budget"))
        if (rid is R.R1_RESTORE and _is_bot(last) and str(last.rule_id or "") == R.R1_BRAKE.value
                and (not p.parent_id or str(last.action_id or "") == str(p.parent_id))):
            # khôi phục sau phanh R1 (plan R1: 2 ngày ổn) — không chờ cooldown 7 ngày tính từ chính lần phanh
            return _ok(exempt="khôi phục sau phanh R1", age_days=round(age, 2))
        if (rid in _BUDGET_V3_RULES and _is_bot(last) and str(last.rule_id or "") in {r.value for r in _BUDGET_V3_RULES}):
            # SPEC v3 §B.3.6: bước trong thang ngân sách v3 (và R4_BUDGET_DOWN) đi theo nhịp 3 / 7 ngày của luật
            # (policy.spacing_ok), không theo cooldown ngân sách 7 ngày; cooldown sau hoàn đã kiểm ở trên (after_rollback)
            return _ok(exempt="bước thang ngân sách v3 (nhịp 3 / 7 ngày ở policy)", age_days=round(age, 2))
        if age < need:
            return _no(f"cooldown ngân sách: {age:.1f}/{need:g} ngày từ lần đổi cuối.", age_days=round(age, 2))
    return _ok(age_days=round(age, 2))


@_guard(G.G14)
def g14_caps(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Trần AUTO (auto_caps) + trần cứng (≤ 50% ngân sách, ≤ 20% tCPA, tCPA ≤ 1,2 × KPI) + luỹ kế 28 ngày."""
    p = _prop(a)
    f = _field(p)
    cls = _cls(a)
    d = _dir(p)
    exempt = _is_brake(p) or _is_rollback(p)
    if f is T.Field.STATUS or T.is_struct_field(f):
        # SPEC v3 §A.8: tạm dừng = AUTO (ngoại lệ "cái cuối cùng" do classify nâng T1); BẬT ở lớp AUTO chỉ cho thực thể
        # máy tạo (luật đổi khung / test, phân lớp như tăng ngân sách — I3). Đòn cấu trúc khác không có trần số ở đây.
        if (f is T.Field.STATUS and d is T.Direction.UP and cls is T.ActionClass.AUTO and not exempt
                and _rule(p) not in T.STRUCT_RULES):
            return _no("bật camp ở lớp AUTO chỉ dành cho thực thể máy tạo (tối thiểu T1).")
        return _ok()
    before, after = _num(p.before, "before"), _num(p.after, "after")
    if before <= 0 or after <= 0:
        return _no(f"giá trị trước/sau phải > 0 ({before} → {after}).")
    step = after / before - 1.0
    caps = _writer_caps()
    hard = caps["tcpa_step"] if f is T.Field.TARGET_CPA else caps["budget_step"]
    if abs(step) > hard + 1e-9:
        return _no(f"bước {step * 100:+.2f}% vượt trần cứng ±{hard * 100:g}%.", step_pct=round(step * 100, 2))
    detail: dict[str, Any] = {"step_pct": round(step * 100, 2)}
    if f is T.Field.TARGET_CPA:
        kpi = _num(_month_plan(g, p).kpi_cpi, "kpi_cpi")
        x_kpi = after / kpi
        detail["x_kpi"] = round(x_kpi, 4)
        if x_kpi > caps["tcpa_kpi"] + 1e-9:
            return _no(f"tCPA {after:g} = {x_kpi:.3f} × KPI, vượt trần cứng {caps['tcpa_kpi']:g} × KPI.", **detail)
        if d is T.Direction.UP:
            tier_cap = {T.ActionClass.AUTO: float(_pol(g, "value.auto_tcpa_cap_x_kpi")),
                        T.ActionClass.T1: float(_pol(g, "tiers.t1_tcpa_max_x_kpi")),
                        T.ActionClass.T2: float(_pol(g, "tiers.t2_tcpa_max_x_kpi")),
                        T.ActionClass.T3: float(_pol(g, "tiers.t3_tcpa_max_x_kpi"))}.get(cls)
            if tier_cap is None or x_kpi > tier_cap + 1e-9:
                return _no(f"tCPA {x_kpi:.3f} × KPI vượt trần của lớp {cls.value} ({tier_cap} × KPI).", **detail)
    if cls is T.ActionClass.AUTO and not exempt:
        if f is T.Field.DAILY_BUDGET and d is T.Direction.UP:
            cap = float(_pol(g, "auto_caps.budget_up_pct")) / 100
            if step > cap + 1e-9:
                return _no(f"tăng ngân sách {step * 100:+.2f}% vượt trần AUTO +{cap * 100:g}%.", **detail)
        elif f is T.Field.DAILY_BUDGET and d is T.Direction.DOWN:
            cap = float(_pol(g, "auto_caps.budget_down_pct")) / 100
            m = _metrics(g, p.campaign_id)
            spend = _num(m.spend_avg7, "spend_avg7")
            base = min(before, spend) if spend > 0 else before
            cut = max(0.0, (base - after) / base) if base > 0 else 0.0
            detail["cut_vs_spend_pct"] = round(cut * 100, 2)
            if cut > cap + 1e-9:
                return _no(f"cắt ngân sách {cut * 100:.2f}% (tính trên chi thực) vượt trần AUTO {cap * 100:g}%.",
                           **detail)
        elif f is T.Field.TARGET_CPA and d is T.Direction.UP:
            cap = float(_pol(g, "auto_caps.tcpa_up_pct")) / 100
            if step > cap + 1e-9:
                return _no(f"tăng tCPA {step * 100:+.2f}% vượt trần AUTO +{cap * 100:g}%.", **detail)
        elif f is T.Field.TARGET_CPA and d is T.Direction.DOWN:
            cap = float(_pol(g, "pressure.slack_auto_max_pct")) / 100
            if -step > cap + 1e-9:
                return _no(f"hạ tCPA {step * 100:+.2f}% vượt trần AUTO −{cap * 100:g}%.", **detail)
    if exempt:
        return _ok(**detail)
    cum = after / before
    for c in _changes(g, p.campaign_id, f):
        if _is_bot(c) and _age_days(c.ts, g) < 28 and c.before not in (None, "") and c.after not in (None, ""):
            b, af = _num(c.before, "before"), _num(c.after, "after")
            if b > 0 and af > 0:
                cum *= af / b
    detail["cum28_ratio"] = round(cum, 4)
    if f is T.Field.TARGET_CPA:
        auto_cap = float(_pol(g, "auto_caps.cum28_tcpa_auto_pct")) / 100
        total_cap = float(_pol(g, "auto_caps.cum28_tcpa_total_pct")) / 100
        dev = abs(cum - 1.0)
        if dev > total_cap + 1e-9:
            return _no(f"luỹ kế 28 ngày tCPA {(cum - 1) * 100:+.1f}% vượt trần tổng ±{total_cap * 100:g}%.", **detail)
        if cls is T.ActionClass.AUTO and dev > auto_cap + 1e-9:
            return _no(f"luỹ kế 28 ngày tCPA {(cum - 1) * 100:+.1f}% vượt trần AUTO ±{auto_cap * 100:g}%.", **detail)
    elif d is T.Direction.UP:
        auto_x = float(_pol(g, "auto_caps.cum28_budget_auto_x"))
        total_x = float(_pol(g, "auto_caps.cum28_budget_total_x"))
        if cum > total_x + 1e-9:
            return _no(f"luỹ kế 28 ngày ngân sách ×{cum:.2f} vượt trần tổng ×{total_x:g}.", **detail)
        if cls is T.ActionClass.AUTO and cum > auto_x + 1e-9:
            return _no(f"luỹ kế 28 ngày ngân sách ×{cum:.2f} vượt trần AUTO ×{auto_x:g}.", **detail)
    return _ok(**detail)


def _tcpa_floor(g: T.GuardContext, p: T.Proposal) -> tuple[float, dict[str, float]]:
    cell = _cell(g, p)
    kpi = _num(_month_plan(g, p).kpi_cpi, "kpi_cpi")
    parts = {"x_kpi": float(_pol(g, "pressure.floor_x_kpi")) * kpi}
    if cell.tcpa_floor is not None:
        parts["cell"] = _num(cell.tcpa_floor, "tcpa_floor")
    # cùng nguồn với policy.tcpa_floor: CPI28 trước autopilot của CAMP, thiếu mới lấy của ô
    mc = (g.control.campaigns or {}).get(str(p.campaign_id)) if g.control is not None else None
    pre = (mc.pre_autopilot or {}).get("cpi28") if mc is not None else None
    if pre in (None, "", 0):
        pre = cell.pre_autopilot_cpi
    if pre not in (None, "", 0):
        parts["pre_autopilot"] = float(_pol(g, "pressure.floor_x_pre_autopilot_cpi")) * _num(
            pre, "pre_autopilot_cpi")
    mem = (g.ledger.memory or {}).get(p.campaign_id) if g.ledger is not None else None
    if mem is not None and mem.floor_memory is not None and _until_active(mem.floor_memory_until, g):
        parts["memory"] = _num(mem.floor_memory, "floor_memory")
    return max(parts.values()), parts


def spend_delta_day(p: T.Proposal, m: Optional[T.CampaignMetrics]) -> float:
    """Chi/ngày tăng thêm ước tính của một lệnh (G15 dự phóng tháng; executor cộng dồn sau mỗi lệnh đã áp).
    Ngân sách: after − before · tCPA: min(ngân sách, chi TB 7 ngày) × ((1+x)^(1+ε) − 1), trần ở ngân sách · bật camp:
    cả ngân sách. Thiếu số → _Deny (đọc lỗi = từ chối).

    SPEC v3 (I3): lệnh tạo → 0 (tạo ở trạng thái không chi tiền); lệnh của luật đổi khung / test và đòn cấu trúc (bật
    camp / ad group máy tạo, gia hạn) → `evidence.delta_spend_day` do luật tính (camp: ngân sách ngày live; ad group
    trong camp đang chạy: max(0, ngân sách camp − chi TB 7 ngày)) — thiếu → _Deny, không bao giờ coi là 0."""
    f = _field(p)
    if f in T.CREATE_FIELDS:
        return 0.0
    if T.is_struct_field(f) or (f is T.Field.STATUS and _rule(p) in T.STRUCT_RULES):
        return _num((p.evidence or {}).get("delta_spend_day"), "evidence.delta_spend_day")
    if m is None:
        raise _Deny(f"không có chỉ số của camp {p.campaign_id}.")
    if f is T.Field.DAILY_BUDGET:
        return _num(p.after, "after") - _num(p.before, "before")
    if f is T.Field.TARGET_CPA:
        x = _num(p.after, "after") / _num(p.before, "before") - 1.0
        eps = max(0.0, _num(m.eps_hat, "eps_hat"))
        spend = _num(m.spend_avg7, "spend_avg7")
        budget = _num(m.budget, "budget") if m.budget is not None else math.inf
        base = min(budget, spend)
        delta_day = base * ((1.0 + x) ** (1.0 + eps) - 1.0)
        if math.isfinite(budget):
            delta_day = min(delta_day, max(0.0, budget - base))
        return delta_day
    return _num(m.budget, "budget")


@_guard(G.G15)
def g15_absolute(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Sàn tCPA; Σ ngân sách ngày ≤ trần ngày; dự phóng tháng ≤ trần; ngân sách < 50 × tCPA chỉ chặn lệnh TĂNG."""
    p = _prop(a)
    f = _field(p)
    d = _dir(p)
    cls = _cls(a)
    cid = p.campaign_id
    if f is T.Field.TARGET_CPA and d is T.Direction.DOWN:
        floor, parts = _tcpa_floor(g, p)
        after = _num(p.after, "after")
        if after < floor - 1e-9:
            return _no(f"tCPA {after:g} dưới sàn {floor:g}.", floor=floor, parts=parts)
    if d is not T.Direction.UP:
        return _ok()
    pm = _month_plan(g, p)
    if g.cells is None or p.cell not in g.cells:
        raise _Deny(f"không có chỉ số ô {p.cell} để kiểm trần ngày/tháng.")
    cm = g.cells[p.cell]
    loose = list(getattr(cm, "unassigned_unmanaged", None) or [])
    if loose and not _is_rollback(p):       # lệnh hoàn chỉ trả về giá trị trước lần đổi của bot
        return _no(f"camp người quản cùng nền tảng chưa gán được vào ô ({', '.join(loose[:5])}) — chi của chúng chưa "
                   f"tính vào trần ô {p.cell}; chỉ cho giảm.", unassigned=loose)
    # camp máy tạo (đăng ký qua STRUCT_CREATED) có thể chưa có dòng chi nào → không bắt buộc chỉ số camp cho lệnh bật /
    # gia hạn của luật đổi khung (Δ chi lấy từ evidence.delta_spend_day, ngân sách từ cây live / bản ghi tạo)
    m = (g.metrics or {}).get(cid) if g.metrics is not None else None
    if m is None and not (_is_struct(p) or T.is_struct_field(f)):
        m = _metrics(g, cid)
    as_of = _as_of(g)
    dim = calendar.monthrange(as_of.year, as_of.month)[1]
    # (1) Σ ngân sách ngày của ô ≤ trần ngày (lệnh đổi ngân sách / bật camp). Camp của ô = control hiệu lực (gồm camp
    # máy tạo); camp `ignore` không có trong control; camp `unmanaged_assign` nằm trong unmanaged_load của ô (run.py)
    if f in (T.Field.DAILY_BUDGET, T.Field.STATUS):
        if pm.daily_budget_ceiling is not None:
            ceiling = _num(pm.daily_budget_ceiling, "daily_budget_ceiling")
        else:
            ceiling = _num(pm.monthly_budget, "monthly_budget") / dim * float(_pol(g, "regime.envelope_front_load_x"))
        total = _num(cm.unmanaged_load, "unmanaged_load")
        for ocid, mc in g.control.campaigns.items():
            if mc.cell != p.cell:
                continue
            if ocid == cid:
                if f is T.Field.DAILY_BUDGET:
                    total += _num(p.after, "after")
                else:
                    total += _camp_budget(g, ocid)
                continue
            st = _setting(g, ocid, "status")
            if st is not _MISSING and str(st).upper() != "ENABLED":
                continue
            total += _camp_budget(g, ocid)
        if total > ceiling + 1e-6:
            return _no(f"Σ ngân sách ngày của ô {p.cell} sau đổi = {total:,.2f} vượt trần ngày {ceiling:,.2f}.",
                       sum_budgets=round(total, 2), ceiling=round(ceiling, 2))
    # (2) dự phóng tháng ≤ trần (T2/T3 được vượt trong biên duyệt của lớp)
    remaining = max(0, int(cm.days_in_month or dim) - int(cm.days_elapsed or 0))
    if cm.projected_month_spend is not None:
        projected = _num(cm.projected_month_spend, "projected_month_spend")
    else:
        projected = _num(cm.spend_mtd, "spend_mtd") + remaining * _num(cm.expected_spend_day, "expected_spend_day")
    before = p.before
    delta_day = spend_delta_day(p, m)
    if _is_struct(p) or T.is_struct_field(f):
        # money F3: phần giữ chỗ của camp test đã nằm trong dự phóng ô (stats.apply_test_reserve) → không cộng lần hai;
        # gia hạn (T_EXTEND): chi của camp test đang chạy đã nằm trong dự phóng ô (vòng chốt)
        delta_day -= T.test_reserve_offset(p, cm) + T.extend_offset(p, cm, m)
    after_proj = projected + remaining * max(0.0, delta_day)
    allowance = {T.ActionClass.T2: float(_pol(g, "tiers.t2_overspend_max_pct")),
                 T.ActionClass.T3: float(_pol(g, "tiers.t3_overspend_max_pct"))}.get(cls, 0.0) / 100
    cap = _num(pm.monthly_budget, "monthly_budget") * (1.0 + allowance)
    eff = getattr(cm, "monthly_budget_eff", None)
    if cls is T.ActionClass.AUTO and eff is not None:
        # money F1: MỌI lệnh tăng tự chạy (AUTO) — bật / gia hạn thực thể máy tạo / test VÀ R4 (vòng chốt) — trong phong
        # bì LTV/CAC: kế hoạch × min(1, k) (SPEC §B.3.4), cùng mức R4 dùng lúc lập kế hoạch. Ở pha EXECUTE dự phóng đã
        # cộng dồn các lệnh chạy trước trong ô (executor.advance_context) → không vượt phong bì k mà không ai duyệt
        cap = min(cap, _num(eff, "monthly_budget_eff"))
    if after_proj > cap + 1e-6:
        return _no(f"dự phóng chi tháng của ô {p.cell} sau đổi = {after_proj:,.2f} vượt trần {cap:,.2f} "
                   f"(lớp {cls.value}).", projected=round(after_proj, 2), cap=round(cap, 2))
    # (3) ngân sách < k × tCPA: chỉ chặn lệnh tăng làm tỉ lệ xấu đi
    k = float(_pol(g, "diagnose.d15_budget_x_tcpa"))
    if f is T.Field.TARGET_CPA and m is not None and m.budget is not None:
        budget = _num(m.budget, "budget")
        r_before = budget / _num(before, "before")
        r_after = budget / _num(p.after, "after")
        if r_after < k and r_after < r_before:
            return _no(f"ngân sách chỉ bằng {r_after:.1f} × tCPA mới (< {k:g}×) — không tăng tCPA.",
                       budget_x_tcpa=round(r_after, 2))
    return _ok(projected=round(after_proj, 2), cap=round(cap, 2))


@_guard(G.G16)
def g16_rate(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """≤ 1/camp/ngày, ≤ 5/sản phẩm/ngày, ≤ 10/tài khoản/ngày (account_state), ≤ 40% camp được quản đổi trong 3 ngày."""
    p = _prop(a)
    if _is_safety_down(p):
        # miễn TRƯỚC khi đếm: phanh/hoàn chiều giảm không bao giờ bị chặn vì bộ đếm (hay vì đọc bộ đếm lỗi)
        return _ok(exempt="phanh/hoàn chiều giảm")
    if _human_mail_stop(p):
        # lệnh dừng của NGƯỜI qua thư (HOAN <mã test> / DUNG HOAN → tạm dừng thực thể test, SPEC v3 I8): chiều giảm,
        # không chờ bộ đếm (tích hợp Z)
        return _ok(exempt="lệnh dừng của người qua thư (HOAN / DUNG HOAN)")
    as_of = _as_of(g)
    now = _now(g)
    writes = _bot_writes(g, a.action_id)
    prod_today = sum(1 for _, _, ts in writes if _account_day(ts, g) == as_of)
    # SPEC v3 (tích hợp Z): lệnh TẠO (nhân bản / tạo ad group) mang campaign_id của camp nguồn / camp chứa nhưng không
    # đổi đòn bẩy nào của camp đó (thực thể mới ở trạng thái không chi tiền) → không tính vào "≤ 1 / camp / ngày" và
    # nhịp "camp được đổi trong 3 ngày"; vẫn tính vào trần sản phẩm / tài khoản (trần tạo riêng ở G28 + writer)
    creates = {aid for aid, act in (g.ledger.actions or {}).items()
               if act.proposal.field is not None and T.Field(act.proposal.field) in T.CREATE_FIELDS}
    writes = [w for w in writes if w[0] not in creates]
    camp_today = sum(1 for _, c, ts in writes if c == str(p.campaign_id) and _account_day(ts, g) == as_of)
    if g.account_changes_today is None or p.customer_id not in g.account_changes_today:
        raise _Deny(f"không đọc được bộ đếm cấp tài khoản {p.customer_id} hôm nay.")
    acct_today = int(g.account_changes_today[p.customer_id])
    # D7: trần cấp tài khoản dùng chung nhiều máy → mỗi máy max(1, floor(trần / số máy giữ khoá trên tài khoản))
    holders = _holders_for(g, p.customer_id)
    acct_cap = _shared_cap(_pol(g, "caps.per_account_day"), holders)
    stagger_days = 3
    recent = {c for _, c, ts in writes if (now - ts).total_seconds() < stagger_days * 86400}
    managed = len(g.control.campaigns or {})
    allowed_camps = max(1, math.floor(float(_pol(g, "caps.stagger_share_3d")) * managed + 1e-9))
    detail = {"campaign_today": camp_today, "product_today": prod_today, "account_today": acct_today,
              "account_cap": acct_cap, "account_holders": holders,
              "changed_3d": sorted(recent | {str(p.campaign_id)}), "allowed_3d": allowed_camps}
    acct_why = (f"tài khoản {p.customer_id} đã đổi {acct_today} lần hôm nay trên máy này (trần {acct_cap}"
                + (f" = trần tài khoản chia {holders} máy đang giữ khoá" if holders > 1 else "") + ").")
    # SAFETY-7: pha EXECUTE có bộ đếm CHUNG (lịch sử thay đổi live của Google — lệnh ghi qua API của MỌI máy hôm nay,
    # executor.account_api_writes_today) → trần ĐẦY ĐỦ của tài khoản áp lên bộ đếm chung (máy vào sau / bàn giao giữa
    # ngày / máy kia rời đi không làm vượt trần ngày); trần chia số máy vẫn áp lên bộ đếm của chính máy
    live_m = getattr(g, "account_changes_live", None)
    live_n = live_m.get(str(p.customer_id)) if (phase is T.Phase.EXECUTE and isinstance(live_m, dict)) else None
    full_cap = int(_pol(g, "caps.per_account_day"))
    if live_n is not None:
        detail.update(account_today_all_machines=int(live_n), account_cap_all_machines=full_cap)
        if int(live_n) + 1 > full_cap:
            acct_why = (f"tài khoản {p.customer_id} đã có {int(live_n)} lần ghi qua API hôm nay trên MỌI máy (lịch sử "
                        f"thay đổi của Google; trần tài khoản {full_cap}).")
            acct_today = max(acct_today, acct_cap)          # chặn qua cùng nhánh so trần bên dưới
    if p.field is not None and T.Field(p.field) in T.CREATE_FIELDS:
        # lệnh tạo: chỉ trần sản phẩm / tài khoản (không đổi camp nguồn — xem trên)
        if prod_today + 1 > int(_pol(g, "caps.per_product_day")):
            return _no(f"sản phẩm đã đổi {prod_today} lần hôm nay.", **detail)
        if acct_today + 1 > acct_cap:
            return _no(acct_why, **detail)
        return _ok(exempt="lệnh tạo không đổi camp nguồn", **detail)
    if camp_today + 1 > int(_pol(g, "caps.per_campaign_day")):
        return _no(f"camp {p.campaign_id} đã đổi {camp_today} lần hôm nay.", **detail)
    if prod_today + 1 > int(_pol(g, "caps.per_product_day")):
        return _no(f"sản phẩm đã đổi {prod_today} lần hôm nay.", **detail)
    if acct_today + 1 > acct_cap:
        return _no(acct_why, **detail)
    if len(recent | {str(p.campaign_id)}) > allowed_camps:
        return _no(f"đã có {len(recent)} camp được đổi trong {stagger_days} ngày — vượt {allowed_camps}/{managed} camp.",
                   **detail)
    if p.field is not None and T.Field(p.field) in T.ENTITY_STATUS_FIELDS and _dir(p) is T.Direction.UP:
        # lệnh trạng thái ad group / ad (SPEC v3 §A.9): trần riêng theo sản phẩm / ngày (policy siết hơn writer);
        # tạm dừng không bị trần policy chặn (writer vẫn có trần cứng MAX_STRUCT_STATUS_WRITES_1D)
        cap = int(_pol(g, "structure.caps.status_writes_1d"))
        n = 0
        for aid, act in (g.ledger.actions or {}).items():
            if aid == a.action_id or T.ActionState(act.state) not in WRITE_COUNTED or act.proposal.field is None:
                continue
            if T.Field(act.proposal.field) in T.ENTITY_STATUS_FIELDS and \
                    _account_day(act.executed_at or act.created_at, g) == as_of:
                n += 1
        detail["struct_status_today"] = n
        if n + 1 > cap:
            return _no(f"đã có {n} lệnh trạng thái ad group / ad hôm nay (trần policy {cap}).", **detail)
    return _ok(**detail)


@_guard(G.G17)
def g17_quality(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """quality.direction_allowed(verdict, direction, is_pressure)."""
    p = _prop(a)
    if g.quality is None:
        raise _Deny("không có bảng chất lượng.")
    d = _dir(p)
    v = g.quality.get(p.campaign_id)
    cell_v = g.quality.get(f"cell:{p.cell}") if p.cell else None
    use = v
    if (v is None or T.QualityState(v.state) is T.QualityState.NOT_MEASURED) and cell_v is not None:
        use = cell_v
    policy_nc = str(getattr(g.control, "no_campaign_quality_policy", "") or "").upper()
    camp_level = use is not None and T.QualityLevel(use.level) is T.QualityLevel.CAMPAIGN
    if policy_nc == "BLOCK" and not camp_level and (d is T.Direction.UP or _is_pressure(p)):
        return _no("sản phẩm không có chất lượng cấp camp và control đặt no_campaign_quality_policy = BLOCK.")
    rb_down = _is_rollback(p) and d is T.Direction.DOWN
    ok, src = _direction_allowed(use, d, is_pressure=_is_pressure(p), is_rollback_down=rb_down)
    state = T.QualityState(use.state).value if use is not None else T.QualityState.DATA_MISSING.value
    label = T.QUALITY_LABEL_VI.get(T.QualityState(state), state)
    if not ok and d is T.Direction.UP and _rule(p) in (R.R4_SCALE_BUDGET, R.R4_SCALE_BEYOND) \
            and T.QualityState(state) is T.QualityState.DATA_MISSING:
        # SPEC v3 §B.3.3 (giả định §I.2 mục 5): chất lượng MẤT DỮ LIỆU vẫn cho bước tăng ngân sách ≤
        # scale_v3.quality_missing_max_step_pct (mặc định 10%); +20% vẫn đòi XANH. Policy siết bằng giá trị 0.
        # budget BUD-6 (vòng chốt): cùng ngoại lệ cho R4_SCALE_BEYOND (bước +10% vượt kế hoạch × min(1, k) — classify
        # đã nâng bậc duyệt T2/T3; G17 không được chặn chết lệnh policy đề xuất). R4_SCALE_PROPOSE (+30%) không có.
        cap = g.policy.get("scale_v3.quality_missing_max_step_pct")
        try:
            step = abs(_num(p.after, "after") / _num(p.before, "before") - 1.0) * 100.0
        except _Deny:
            step = math.inf
        if cap is not None and float(cap) > 0 and step <= float(cap) + 1e-9:
            return _ok(state=state, source=src, missing_step_pct=round(step, 2), missing_cap_pct=float(cap))
    if not ok:
        return _no(f"trạng thái chất lượng {label} không cho phép chiều {d.value}"
                   f"{' (ép giá)' if _is_pressure(p) else ''}.", state=state, source=src)
    return _ok(state=state, source=src)


@_guard(G.G18)
def g18_cas(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """So-và-đặt: giá trị live (g.live) == proposal.before; lệch → BLOCK (executor ghi ABORTED, lập lại)."""
    p = _prop(a)
    f = _field(p)
    lv = _live(g)
    if str(lv.get("id") or p.campaign_id) != str(p.campaign_id):
        return _no(f"live trả camp {lv.get('id')!r}, không phải {p.campaign_id}.")
    live_val = _live_value(lv, f)
    if f in T.CREATE_FIELDS:
        # SPEC v3 §A.5.3-f: "tên đích chưa tồn tại" (before.absent) — có rồi → đã áp / trùng tên, không tạo lần hai (I4)
        absent = str((p.before or {}).get("absent") or "") if isinstance(p.before, dict) else ""
        if not absent:
            raise _Deny("lệnh tạo không ghi tên đích (before.absent).")
        found = live_val.get("found")
        if found:
            return _no(f"tên đích '{absent}' đã tồn tại trên live (id {found}) — không tạo lần hai.",
                       found=found, already_applied=True)
        return _ok(target_absent=absent)
    if f in T.ENTITY_STATUS_FIELDS:
        key = "ad_group" if f is T.Field.AD_GROUP_STATUS else "ad"
        ent = lv.get(key) or {}
        if str(ent.get("campaign_id") or "") != str(p.campaign_id):
            return _no(f"{key} live thuộc camp {ent.get('campaign_id')!r}, không phải {p.campaign_id} — huỷ.")
        if str(ent.get("status") or "").upper() == "REMOVED":
            return _no(f"{key} live đã bị xoá (REMOVED) — không đổi trạng thái.")
    if not _same(f, live_val, p.before):
        return _no(f"giá trị live {live_val} khác giá trị trước đã lập kế hoạch {p.before} — huỷ, lập lại.",
                   live=live_val, planned_before=p.before, already_applied=_same(f, live_val, p.after))
    return _ok(live=live_val)


def _in_window(w: T.FreezeWindow, day: date, cell_id: Optional[str], market: Optional[str]) -> bool:
    if not (w.start <= day <= w.end):
        return False
    scope = str(w.scope or "").strip()
    return scope.upper() == "ALL" or scope == cell_id or (market is not None and scope == market)


def _holiday(day: date, holidays: Iterable[Any]) -> bool:
    for h in holidays or []:
        if isinstance(h, str) and h.strip()[:10] == day.isoformat():
            return True
        if isinstance(h, dict):
            if str(h.get("date") or "")[:10] == day.isoformat():
                return True
            fr, to = h.get("from"), h.get("to")
            if fr and to and date.fromisoformat(str(fr)[:10]) <= day <= date.fromisoformat(str(to)[:10]):
                return True
    return False


def _hhmm(s: str) -> dtime:
    hh, mm = str(s).strip().split(":")[:2]
    return dtime(int(hh), int(mm))


@_guard(G.G19)
def g19_time(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Tăng chỉ global.increase_window ngày làm việc; không tự tăng T6–CN, ngày lễ, 2 ngày cuối tháng → DEFER.
    Lịch đóng băng chặn mọi lệnh hoàn LÀM TĂNG CHI. Giảm/phanh/dừng/hoàn chiều giảm: mọi lúc."""
    p = _prop(a)
    d = _dir(p)
    cls = _cls(a)
    if g.freeze_windows is None:
        raise _Deny("không đọc được lịch đóng băng.")
    day = _as_of(g)
    cell = g.control.cells.get(p.cell) if p.cell else None
    market = cell.market if cell is not None else None
    hits = [w for w in g.freeze_windows if _in_window(w, day, p.cell, market)]
    if d is not T.Direction.UP:
        hard = [w for w in hits if not w.blocks_increase_only]
        if hard and not _is_safety_down(p):
            w = hard[0]
            return _no(f"lịch đóng băng {w.why} ({w.start}→{w.end}) chặn mọi thay đổi trừ phanh/hoàn.",
                       window=w.why)
        return _ok(direction=d.value)
    if hits:
        w = hits[0]
        kind = "lệnh hoàn làm tăng chi" if _is_rollback(p) else "lệnh tăng"
        return _no(f"lịch đóng băng {w.why} ({w.start}→{w.end}) chặn {kind}.", window=w.why,
                   start=w.start, end=w.end)
    now = _now(g).astimezone(_tz(_glob(g, "schedule_tz")))
    today = now.date()
    if today.weekday() >= 5 or _holiday(today, _glob(g, "holidays")):
        return _later("hôm nay không phải ngày làm việc — lệnh tăng chờ ngày làm việc kế tiếp.",
                      local=now.isoformat(timespec="minutes"))
    win = _glob(g, "increase_window")
    start, end = _hhmm(win[0]), _hhmm(win[1])
    if not (start <= now.time().replace(tzinfo=None) < end):
        return _later(f"lệnh tăng chỉ chạy {win[0]}–{win[1]} ngày làm việc.", local=now.isoformat(timespec="minutes"))
    if cls is T.ActionClass.AUTO:
        wd = _WEEKDAYS[today.weekday()]
        if wd in [str(x).upper() for x in _glob(g, "no_auto_increase_weekdays")]:
            return _later(f"không tự tăng vào {wd} — chờ ngày khác hoặc duyệt tay.", weekday=wd)
        n_last = int(_glob(g, "no_auto_increase_last_days_of_month"))
        # xét CẢ ngày theo lịch chạy lẫn ngày dữ liệu theo múi giờ tài khoản (as_of — tháng kế hoạch/G15 dùng ngày
        # này): một trong hai rơi vào N ngày cuối tháng là hoãn
        for dd in (today, day):
            dim = calendar.monthrange(dd.year, dd.month)[1]
            if dd.day > dim - n_last:
                return _later(f"không tự tăng trong {n_last} ngày cuối tháng.", day=dd.day, month=f"{dd:%Y-%m}")
    return _ok(local=now.isoformat(timespec="minutes"))


@_guard(G.G20)
def g20_magnitude(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """tCPA mới trong sanity.tcpa_x_cpi28 × CPI28; ngân sách trong sanity.budget_x_spend_avg × chi TB."""
    p = _prop(a)
    f = _field(p)
    if f is T.Field.STATUS or T.is_struct_field(f):
        return _ok()
    m = _metrics(g, p.campaign_id)
    after = _num(p.after, "after")
    if f is T.Field.TARGET_CPA:
        lo, hi = [float(x) for x in _pol(g, "sanity.tcpa_x_cpi28")]
        ref = _num(m.cpi28, "cpi28")
        what = "CPI28"
    else:
        lo, hi = [float(x) for x in _pol(g, "sanity.budget_x_spend_avg")]
        ref = _num(m.spend_avg7, "spend_avg7")
        what = "chi TB 7 ngày"
    if ref <= 0:
        raise _Deny(f"{what} của camp {p.campaign_id} = {ref} — không kiểm được độ lớn.")
    x = after / ref
    if not (lo - 1e-9 <= x <= hi + 1e-9):
        return _no(f"giá trị mới {after:g} = {x:.3f} × {what}, ngoài dải hợp lý {lo:g}–{hi:g} (nghi lỗi đơn vị).",
                   ratio=round(x, 4), ref=ref)
    return _ok(ratio=round(x, 4))


@_guard(G.G21)
def g21_dead_man(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """global.dead_man_days không người duyệt nào tương tác → AUTO tăng thành cần duyệt (BLOCK lớp AUTO tăng)."""
    p = _prop(a)
    cls = _cls(a)
    days = float(_glob(g, "dead_man_days"))
    last = g.ledger.last_approver_activity if g.ledger is not None else None
    age = _age_days(last, g) if last else math.inf
    stale = age > days
    if stale and cls is T.ActionClass.AUTO and (_dir(p) is T.Direction.UP or _is_text_swap(p)):
        return _no(f"{days:g} ngày không người duyệt nào tương tác — lệnh AUTO tăng phải chờ duyệt.",
                   last_activity=last, age_days=None if math.isinf(age) else round(age, 2))
    return _ok(stale=stale, last_activity=last)


def _approver_tier(g: T.GuardContext, handle: str) -> Optional[T.ActionClass]:
    best = None
    for tier, handles in (g.control.approver_tiers or {}).items():
        try:
            t = T.ActionClass(tier)
        except ValueError:
            continue
        if handle in (handles or []) and (best is None or T.TIER_RANK[t] > T.TIER_RANK[best]):
            best = t
    return best


def _struct_key(p: T.Proposal) -> Any:
    """Thực thể / ý định đích của lệnh cấu trúc (G22: kế hoạch hôm nay phải sinh lại ĐÚNG thực thể, không chỉ cùng camp)."""
    if p.field is None:
        return None
    f = T.Field(p.field)
    if f in T.CREATE_FIELDS:
        return str((p.after or {}).get("intent_key") or "") if isinstance(p.after, dict) else ""
    if f in T.ENTITY_STATUS_FIELDS:
        v = p.after if isinstance(p.after, dict) else {}
        return (str(v.get("ad_group_id") or ""), str(v.get("ad_id") or ""))
    return None


def _plan_still_generates(p: T.Proposal, plan: Iterable[T.Proposal]) -> bool:
    d = _dir(p)
    for q in plan:
        if (str(q.campaign_id) == str(p.campaign_id) and q.field is not None and p.field is not None
                and T.Field(q.field) is T.Field(p.field) and _rule(q) == _rule(p) and _dir(q) is d
                and _struct_key(q) == _struct_key(p)):
            return True
    return False


@_guard(G.G22)
def g22_fresh(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Duyệt hợp lệ, còn hạn; kế hoạch hôm nay (g.todays_plan) VẪN sinh đúng luật + chiều đó; không → STALE."""
    p = _prop(a)
    cls = _cls(a)
    now = _now(g)
    state = T.ActionState(a.state)
    if state not in (_S.APPROVED, _S.INTENT):
        return _no(f"action đang ở trạng thái {state.value}, chưa được phép chạy.", state=state.value)
    if not a.expires_at:
        raise _Deny("action không có hạn (expires_at).")
    if now >= _parse_ts(a.expires_at):
        return _no(f"action đã hết hạn lúc {a.expires_at}.", expires_at=a.expires_at)
    recs = list(a.approvals or [])
    if any(T.ApprovalVerb(r.verb) in (T.ApprovalVerb.VETO, T.ApprovalVerb.TUCHOI) for r in recs):
        return _no("action đã bị VETO/TUCHOI.")
    if cls in (T.ActionClass.T1, T.ActionClass.T2, T.ActionClass.T3):
        ok_rec = None
        # lệnh hoàn do người ra qua thư (HOAN / DUNG HOAN) đã là lời duyệt của chính người đó (approvals kiểm mã+lớp)
        human_verbs = {T.ApprovalVerb.DUYET}
        if _rule(p) in HUMAN_ORDER_RULES:
            human_verbs |= {T.ApprovalVerb.HOAN, T.ApprovalVerb.DUNG_HOAN}
        for r in recs:
            if T.ApprovalVerb(r.verb) not in human_verbs:
                continue
            tier = _approver_tier(g, r.by_handle)
            if tier is None or not T.tier_at_least(tier, cls):
                continue
            if _parse_ts(r.at) > now + timedelta(seconds=CLOCK_SKEW_S):
                continue
            ok_rec = r
            break
        if ok_rec is None:
            return _no(f"chưa có DUYET hợp lệ của người đủ cấp {cls.value}.", action_class=cls.value)
    elif cls is T.ActionClass.AUTO and (_dir(p) is T.Direction.UP or _is_text_swap(p) or _is_create(p)) \
            and not _is_rollback(p):
        if not a.veto_deadline:
            raise _Deny("AUTO tăng / thay chữ / tạo nhưng không có hạn phủ quyết (veto_deadline).")
        if now < _parse_ts(a.veto_deadline):
            return _no(f"còn trong cửa sổ phủ quyết tới {a.veto_deadline}.", veto_deadline=a.veto_deadline)
    elif cls not in (T.ActionClass.AUTO,):
        return _no(f"lớp {cls.value} không chạy được.")
    if _rule(p) in HUMAN_ORDER_RULES or _human_mail_stop(p):
        return _ok(plan_check="miễn (lệnh của người)")
    if g.todays_plan is None:
        raise _Deny("chưa có kế hoạch hôm nay để đối chiếu.")
    if not _plan_still_generates(p, g.todays_plan):
        return _no("kế hoạch hôm nay không còn sinh đúng luật + chiều này — STALE.", rule=_rule(p).value
                   if _rule(p) else None)
    return _ok()


@_guard(G.G23)
def g23_validated(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """validate_only đã qua trên đúng payload trong 5 phút (g.validate_result, g.validated_at)."""
    p = _prop(a)
    f = _field(p)
    vr = g.validate_result
    if vr is None or g.validated_at is None:
        raise _Deny("chưa có kết quả validate_only.")
    now = _now(g)
    va = _parse_ts(g.validated_at)
    age = (now - va).total_seconds()
    if age > VALIDATE_MAX_AGE_S or age < -CLOCK_SKEW_S:
        return _no(f"validate_only cách đây {age:.0f} giây (> {VALIDATE_MAX_AGE_S} giây).", age_s=round(age))
    if vr.writer_outcome != "DRY_RUN_OK" or int(vr.exit_code) != 0:
        return _no(f"validate_only không đạt ({vr.writer_outcome}, mã {vr.exit_code}).",
                   outcome=vr.writer_outcome)
    rec = vr.writer_record or {}
    if str(rec.get("validate") or "") != "OK":
        return _no("bản ghi writer không xác nhận validate OK.")
    mism = []
    if (vr.action_id or rec.get("action_id")) != a.action_id:
        mism.append("action_id")
    if str(rec.get("campaign_id") or "") != str(p.campaign_id):
        mism.append("campaign_id")
    if str(rec.get("field") or "") != f.value:
        mism.append("field")
    if rec.get("after") is None or not _same(f, rec.get("after"), p.after):
        mism.append("after")
    if mism:
        return _no(f"payload đã validate khác payload sắp ghi ({', '.join(mism)}).", mismatched=mism)
    return _ok(age_s=round(age))


@_guard(G.G24)
def g24_wal_quota(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Đã có dòng INTENT; còn quota API (phần an toàn chỉ cho phanh/hoàn/dừng); action_id chưa thực thi."""
    p = _prop(a)
    led = g.ledger
    if led is None:
        raise _Deny("không có trạng thái sổ.")
    rec = (led.actions or {}).get(a.action_id)
    rec_state = T.ActionState(rec.state) if rec is not None else None
    if rec_state in EXECUTED_LIKE:
        return _no(f"action {a.action_id} đã thực thi ({rec_state.value}) — không ghi lần hai.",
                   state=rec_state.value)
    if any(c.action_id == a.action_id for c in (led.changes or []) if c.action_id):
        return _no(f"sổ đã có thay đổi gắn action {a.action_id} — không ghi lần hai.")
    if not (T.ActionState(a.state) is _S.INTENT or rec_state is _S.INTENT):
        return _no("chưa ghi dòng ý định (INTENT) vào sổ trước khi ghi.")
    if g.api_ops_left is None:
        raise _Deny("không đọc được quota API còn lại.")
    left = int(g.api_ops_left)
    reserve = int(_glob(g, "api_ops_reserved_safety"))
    holders = _api_holders(g)
    if holders > 1:
        # D7: quota API dùng chung (developer token) → mỗi máy dùng phần max(1, floor(quota / số máy)); phần an toàn
        # chia cùng tỉ lệ. Đã dùng trên máy này = quota − còn lại (account_state đếm theo máy).
        budget = int(_glob(g, "api_ops_daily_budget"))
        used = max(0, budget - left)
        share = _shared_cap(budget, holders)
        left = max(0, share - used)
        reserve = min(reserve, int(math.floor(reserve / holders + 1e-9)))
    per = API_OPS_PER_STRUCT_WRITE if (p.field is not None and T.is_struct_field(p.field)) else API_OPS_PER_WRITE
    need = per if _is_safety_down(p) else per + reserve
    if left < need:
        return _no(f"quota API còn {left} lượt, cần {need} (đã giữ {reserve} cho phanh/hoàn/dừng"
                   + (f"; quota chia {holders} máy đang giữ khoá" if holders > 1 else "") + ").",
                   left=left, need=need, api_holders=holders)
    return _ok(left=left, need=need, api_holders=holders)


@_guard(G.G25)
def g25_oscillation(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Đổi ngược chiều trong 28 ngày → nâng T1 (BLOCK nếu lớp đang AUTO) · ≤ 2 lần đổi tCPA/14 ngày (tính cả hoàn) ·
    R5↔R6 cách 21 ngày · không đặt tCPA trong ±3% mức từng bị HOÀN trong 28 ngày."""
    p = _prop(a)
    f = _field(p)
    cls = _cls(a)
    d = _dir(p)
    if _is_safety_down(p):
        return _ok(exempt="phanh/hoàn chiều giảm")
    rev_days = float(_pol(g, "anti_oscillation.reverse_window_days"))
    bot = [c for c in _changes(g, p.campaign_id) if _is_bot(c)]
    same = [c for c in bot if T.Field(c.field) is f]
    if not _is_rollback(p) and cls is T.ActionClass.AUTO:
        for c in reversed(same):
            if _age_days(c.ts, g) < rev_days:
                cd = _change_dir(c)
                if cd is not T.Direction.NONE and d is not T.Direction.NONE and cd is not d:
                    return _no(f"đổi ngược chiều {f.value} trong {rev_days:g} ngày — cần tối thiểu T1.",
                               last_change=c.ts)
                break
    if f is T.Field.TARGET_CPA:
        n14 = sum(1 for c in same if _age_days(c.ts, g) < 14)
        cap = int(_pol(g, "anti_oscillation.max_tcpa_changes_14d"))
        if n14 >= cap:
            return _no(f"camp đã đổi tCPA {n14} lần trong 14 ngày (tối đa {cap}, tính cả hoàn).", count=n14)
    rid = _rule(p)
    spacing = float(_pol(g, "anti_oscillation.r5_r6_spacing_days"))
    opposite = PRESSURE_RULES if rid in R5_RULES else (R5_RULES if rid in PRESSURE_RULES else frozenset())
    if opposite:
        hits = [c for c in bot if c.rule_id and c.rule_id in {r.value for r in opposite}
                and _age_days(c.ts, g) < spacing]
        for act in (g.ledger.actions or {}).values():
            if act.action_id == a.action_id or T.ActionState(act.state) not in EXECUTED_LIKE:
                continue
            if str(act.proposal.campaign_id) == str(p.campaign_id) and _rule(act.proposal) in opposite:
                ts = act.executed_at or act.created_at
                if _age_days(ts, g) < spacing:
                    hits.append(act)  # type: ignore[arg-type]
        if hits:
            return _no(f"R5 và R6 trên cùng camp phải cách nhau {spacing:g} ngày.")
    if f is T.Field.TARGET_CPA and not _is_rollback(p):
        band = float(_pol(g, "anti_oscillation.avoid_reverted_band_pct")) / 100
        days = float(_pol(g, "anti_oscillation.avoid_reverted_days"))
        after = _num(p.after, "after")
        reverted: list[float] = []
        mem = (g.ledger.memory or {}).get(p.campaign_id)
        for rv in (mem.reverted_values if mem is not None else []) or []:
            if str(rv.get("field")) == f.value and rv.get("value") is not None and \
                    (not rv.get("until") or _until_active(rv.get("until"), g)):
                reverted.append(_num(rv["value"], "reverted.value"))
        for act in (g.ledger.actions or {}).values():
            if T.ActionState(act.state) is not _S.ROLLED_BACK or str(act.proposal.campaign_id) != str(p.campaign_id):
                continue
            if act.proposal.field is None or T.Field(act.proposal.field) is not f:
                continue
            ts = act.executed_at or act.created_at
            if _age_days(ts, g) < days:
                reverted.append(_num(act.proposal.after, "after"))
        for v in reverted:
            if v > 0 and abs(after / v - 1.0) <= band + 1e-9:
                return _no(f"tCPA {after:g} nằm trong ±{band * 100:g}% mức {v:g} từng bị HOÀN.", reverted=v)
    return _ok()


@_guard(G.G26)
def g26_rounding(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """`after` đã được round_safe làm tròn đúng bước của tiền tệ live và không vượt trần sau làm tròn."""
    p = _prop(a)
    f = _field(p)
    d = _dir(p)
    if p.direction is not None and T.Direction(p.direction) is not d:
        return _no(f"chiều khai ({T.Direction(p.direction).value}) khác chiều tính từ số ({d.value}).")
    if f in T.CREATE_FIELDS:
        return _ok()                      # lệnh tạo không đổi giá trị tiền (chiều NONE theo định nghĩa)
    if d is T.Direction.NONE:
        return _no("giá trị sau bằng giá trị trước (sau làm tròn không còn thay đổi) — không ghi.")
    if f is T.Field.STATUS or T.is_struct_field(f):
        return _ok()
    cur = str(p.currency or g.control.currency or "").strip().upper()
    if not cur:
        raise _Deny("không biết tiền tệ để làm tròn.")
    try:
        steps = _rounding_steps(g.policy, cur, f)
    except T.ConfigError as e:
        return _no(str(e), currency=cur)
    before, after = _num(p.before, "before"), _num(p.after, "after")
    want = _round_value(after, before, steps)
    if abs(want - after) > 1e-9 * max(1.0, abs(after)):
        return _no(f"giá trị {after!r} chưa làm tròn về phía an toàn theo bước {_step_for(after, steps):g} {cur} "
                   f"(đúng: {want!r}).", expected=want, currency=cur)
    return _ok(step=_step_for(after, steps), currency=cur)


@_guard(G.G27)
def g27_text(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Lệnh ghi chữ (Field.TEXT_ASSETS): hình dạng (5 dòng, đổi đúng 1, cùng ad + loại) · camp khai text_languages ·
    chiều tới: policy bật, cổng toàn vẹn đạt, bộ kiểm chữ tất định (copy_gate.writer_check — bộ từ brand safety,
    product_core, copy_policy, ngôn ngữ, độ phủ chủ đề), nhịp thay theo ad, người không sửa camp/ad gần đây · pha
    EXECUTE: ad live ENABLED, không đang duyệt, đúng camp, danh sách live = danh sách trước. Lệnh hoàn chữ chỉ kiểm
    hình dạng + so-và-đặt (khôi phục chữ cũ không bị bộ kiểm chặn). Không phải lệnh chữ → không áp dụng."""
    from uac_autopilot import copy_gate as CG
    from uac_autopilot import text_swap as TS
    p = _prop(a)
    f = _field(p)
    if f is not T.Field.TEXT_ASSETS:
        return _ok(applies=False)
    rid = _rule(p)
    if rid is not T.RuleId.TEXT_SWAP and rid not in T.ROLLBACK_RULES:
        return _no(f"luật {rid.value if rid else '?'} không được ghi chữ (chỉ TEXT_SWAP + lệnh hoàn chữ).")
    b = p.before if isinstance(p.before, dict) else {}
    af = p.after if isinstance(p.after, dict) else {}
    tb, ta = TS.texts_of(b), TS.texts_of(af)
    if tb is None or ta is None:
        return _no("danh sách chữ trước/sau sai dạng.")
    ad_id, ft = str(b.get("ad_id") or ""), str(b.get("field_type") or "").upper()
    if not ad_id.isdigit() or ad_id != str(af.get("ad_id") or "") or ft != str(af.get("field_type") or "").upper() \
            or ft not in T.TEXT_FIELD_TYPES:
        return _no("lệnh chữ phải cùng MỘT ad + MỘT loại dòng (HEADLINE/DESCRIPTION) ở trước và sau.")
    _removed, _added, errs = CG.swap_shape(tb, ta)
    if errs:
        return _no("; ".join(errs))
    mc = g.control.campaigns.get(p.campaign_id)
    if mc is None or not list(mc.text_languages or []):
        return _no(f"camp {p.campaign_id} chưa khai text_languages — không ghi chữ.")
    if rid is T.RuleId.TEXT_SWAP:
        if not bool(_pol(g, "text_swap.enabled")):
            return _no("policy text_swap.enabled = false.")
        ir = g.integrity
        if ir is None:
            raise _Deny("chưa có kết quả cổng toàn vẹn của lượt này.")
        if not ir.passed:
            return _no("cổng toàn vẹn hôm nay không đạt — không thay chữ (số chấm sau thay sẽ không tin được).")
        led = g.ledger
        if led is None:
            raise _Deny("không có trạng thái sổ.")
        # SPEC v3 §C.4.1 mục 6 (U6): ad group của ad + chữ đang chạy của cả ad group (độ phủ key content theo ad group)
        ev = p.evidence or {}
        ag_id = ev.get("ad_group_id")
        if phase is T.Phase.EXECUTE and isinstance((g.live or {}).get("ad"), dict):
            ag_id = (g.live or {})["ad"].get("ad_group_id") or ag_id
        scope = ev.get("ad_group_scope_before")
        scope = [tuple(x) for x in scope if isinstance(x, (list, tuple)) and len(x) == 2] \
            if isinstance(scope, list) else None
        why = CG.writer_check(g.control, campaign_id=p.campaign_id, field_type=ft, before=tb, after=ta,
                              blacklist=TS.blacklist(led), policy=g.policy,
                              ad_group_id=str(ag_id) if ag_id else None, ad_group_scope_before=scope)
        if why:
            return _no("bộ kiểm chữ từ chối: " + "; ".join(why[:4]), reasons=why[:8])
        as_of = _as_of(g)
        quiet = TS._human_quiet(led, p.campaign_id, as_of, int(_pol(g, "text_swap.human_quiet_days")))
        if quiet:
            return _no(quiet + ".")
        per_ad = int(_pol(g, "text_swap.max_swaps_per_ad_days"))
        for x in TS.text_actions(led, p.campaign_id):
            if x.action_id == a.action_id or x.proposal.rule_id is not T.RuleId.TEXT_SWAP \
                    or x.state not in TS.SWAP_COUNTED or x.state in TS.LIVE_STATES - {T.ActionState.INTENT}:
                continue
            d = TS._d(x.executed_at or x.created_at)
            if str((x.proposal.evidence or {}).get("ad_id")) == ad_id and d is not None and (as_of - d).days < per_ad:
                return _no(f"ad {ad_id} đã có lượt thay chữ {x.action_id} trong {per_ad} ngày.", other=x.action_id)
        if phase is T.Phase.EXECUTE:
            evs = g.live_change_events
            if evs is None:
                raise _Deny("pha EXECUTE nhưng chưa đọc change_event live của camp.")
            qd = float(_pol(g, "text_swap.human_quiet_days"))
            for e in evs:
                if str(e.campaign_id) != str(p.campaign_id) or e.is_bot:
                    continue
                age = _age_days(e.ts, g)
                if age < qd:
                    return _no(f"change_event live: có sửa ngoài bot trên camp {age:.1f} ngày trước — không thay chữ.",
                               client_type=e.client_type)
    if rid is T.RuleId.WATCH_ROLLBACK and not bool((p.evidence or {}).get("safety")):
        # hoàn chữ theo KẾT QUẢ CHẤM (không phải Google từ chối dòng mới): người sửa ad sau lệnh gốc → không hoàn
        # (phản biện v2 E). Hoàn qua thư (EMAIL_ROLLBACK) / DUNG HOAN do người ra lệnh → không xét.
        led = g.ledger
        if led is None:
            raise _Deny("không có trạng thái sổ.")
        parent = (led.actions or {}).get(str(p.parent_id or ""))
        t_par = TS._ts_utc(parent.executed_at) if parent is not None else None
        if t_par is None:
            raise _Deny(f"không đọc được giờ thực thi của lệnh gốc {p.parent_id} — không hoàn chữ theo kết quả chấm.")
        hum = TS.human_ad_edit_after(led, p.campaign_id, t_par)
        if hum:
            return _no(f"người đã sửa ad camp {p.campaign_id} lúc {hum[:16]} sau lệnh gốc — không hoàn chữ.")
        if phase is T.Phase.EXECUTE:
            evs = g.live_change_events
            if evs is None:
                raise _Deny("pha EXECUTE nhưng chưa đọc change_event live của camp.")
            from uac_autopilot import reconcile as RC
            for e in evs:
                if str(e.campaign_id) != str(p.campaign_id) or e.is_bot or RC.lever_of(e) != "asset":
                    continue
                et = e.ts if e.ts.tzinfo else e.ts.replace(tzinfo=timezone.utc)
                if et > t_par:
                    return _no("change_event live: có sửa ad/asset ngoài bot trên camp sau lệnh gốc — không hoàn chữ.",
                               client_type=e.client_type)
    if phase is T.Phase.EXECUTE:
        lv = _live(g)
        ad = lv.get("ad") if isinstance(lv.get("ad"), dict) else None
        if ad is None:
            raise _Deny(f"pha EXECUTE nhưng chưa đọc live ad {ad_id}.")
        if str(ad.get("ad_id") or "") != ad_id or str(ad.get("campaign_id") or "") != str(p.campaign_id):
            return _no(f"ad live {ad.get('ad_id')!r} không thuộc camp {p.campaign_id}.")
        if str(ad.get("status") or "").upper() != "ENABLED":
            return _no(f"ad {ad_id} đang {ad.get('status')!r} — chỉ thay chữ ad đang chạy.")
        if str(ad.get("review_status") or "").upper() in ("REVIEW_IN_PROGRESS", "UNDER_REVIEW"):
            return _no(f"ad {ad_id} đang được Google duyệt — chờ duyệt xong.")
        live = ad.get("headlines" if ft == "HEADLINE" else "descriptions")
        if not isinstance(live, list) or sorted(CG.key(x) for x in live) != sorted(CG.key(x) for x in tb):
            return _no("danh sách chữ live khác danh sách trước đã lên kế hoạch — huỷ, lập lại kế hoạch.")
    return _ok(ad_id=ad_id, field_type=ft)


# ============================================================================ G28 / G29 (SPEC v3)
def _source_shape_errors(lv: dict[str, Any], g: T.GuardContext) -> list[str]:
    """Hình dạng camp NGUỒN / camp CHỨA đọc live (khuôn G09, không xét trạng thái): chiến lược giá thầu được phép,
    không danh mục, goal install, ngân sách riêng."""
    out = []
    if str(lv.get("status") or "").upper() == "REMOVED":
        out.append("camp đã bị xoá")
    bidding = str(lv.get("bidding") or "")
    if bidding not in [str(x) for x in _pol(g, "eligibility.bidding")]:
        out.append(f"chiến lược giá thầu {bidding or '?'} không được phép")
    if lv.get("portfolio"):
        out.append("camp dùng chiến lược giá thầu danh mục")
    goal = str(lv.get("goal") or "")
    if goal not in [str(x) for x in _pol(g, "eligibility.goal_types")]:
        out.append(f"mục tiêu {goal or '?'} không phải install")
    refs = lv.get("budget_reference_count")
    if not lv.get("budget_resource") or refs is None or bool(lv.get("budget_explicitly_shared")) or int(refs) != 1:
        out.append("camp không có ngân sách riêng")
    return out


def _test_id_of(p: T.Proposal, g: T.GuardContext) -> Optional[str]:
    """Mã test của lệnh: evidence.test_id → spec.test_id → camp đăng ký purpose test."""
    tid = (p.evidence or {}).get("test_id")
    if not tid and isinstance(p.after, dict) and isinstance(p.after.get("spec"), dict):
        tid = p.after["spec"].get("test_id")
    if not tid:
        mc = (g.control.campaigns or {}).get(str(p.campaign_id))
        if mc is not None and mc.registered and mc.purpose == "test":
            tid = mc.test_id
    return str(tid).upper() if tid else None


def _test_plan(g: T.GuardContext, tid: str) -> dict[str, Any]:
    """TEST_PLAN mới nhất của test trên sổ (phần sổ đã kiểm chuỗi) — {} nếu không có."""
    plans = [ln.get("detail") or {} for ln in (getattr(g.ledger, "test_lines", None) or [])
             if ln.get("event") == T.LedgerEvent.TEST_PLAN.value
             and str((ln.get("detail") or {}).get("test_id") or "").upper() == tid]
    return dict(plans[-1]) if plans else {}


def _ag_text_errors(g: T.GuardContext, ag: dict[str, Any], *, terms: Any) -> list[str]:
    from uac_autopilot import config as _config
    from uac_autopilot import copy_gate as CG
    ad = ag.get("ad") if isinstance(ag.get("ad"), dict) else {}
    kc = list(ag.get("key_content") or [])
    lang = str(ag.get("language") or "")
    text_min = (_config.structure_create(g.control).get("ad_group") or {}).get("text_min")
    return CG.new_ad_group_check(g.control, k=kc, lang=lang, headlines=list(ad.get("headlines") or []),
                                 descriptions=list(ad.get("descriptions") or []), terms=terms, text_min=text_min)


@_guard(G28_ID, G28_LABEL)
def g28_struct(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Cổng ĐỔI KHUNG (SPEC v3 §A.5.3-f). Lệnh TẠO: policy `structure.enabled`; opt-in của ô — hoặc lệnh đã ở bậc ≥ T1
    (DUYET, G22 kiểm ở pha ghi); camp nguồn / camp chứa được quản (control hiệu lực) + đòn bẩy; spec khớp nguồn (I13 —
    app, loại, camp nguồn / chứa); trần số lượng policy (siết hơn writer — vượt policy cần ≥ T1, vượt writer luôn chặn);
    chữ qua copy_gate (anchor theo key content; test: thuật ngữ của TEST_PLAN); media thuộc sản phẩm (cây live); tên
    đích chưa có (cây live; pha ghi: tìm tên trên live — G18); ≤ MAX_AD_GROUPS_PER_CAMPAIGN theo cây; pha ghi: hình
    dạng nguồn (khuôn G09) + trạng thái / learning của nguồn (G11). Lệnh BẬT / gia hạn thực thể máy tạo: policy bật +
    thực thể thuộc đúng camp (cây live). Tạm dừng / rút ngắn hạn: không bị chặn (chiều giảm)."""
    from uac_autopilot import classify as C
    from uac_autopilot import facts as FA
    p = _prop(a)
    f = _field(p)
    cls = _cls(a)
    d = _dir(p)
    if not (_is_struct(p) or _rule(p) in T.STRUCT_RULES):
        return _ok(applies=False)
    if f not in T.CREATE_FIELDS and d is not T.Direction.UP:
        return _ok(applies="giảm")       # tạm dừng / rút ngắn: tính năng mới không chặn chiều giảm
    if g.policy.get("structure.enabled") is not True:
        return _no("policy structure.enabled ≠ true — máy không tạo / bật thực thể đổi khung.")
    mc = (g.control.campaigns or {}).get(str(p.campaign_id))
    if mc is None:
        return _no(f"camp {p.campaign_id} không được quản (control hiệu lực).")
    if str(mc.customer_id) != str(p.customer_id) or str(mc.app_id) != str(p.app_id):
        return _no(f"camp {p.campaign_id}: tài khoản / app của đề xuất lệch control.")
    if f not in {T.Field(x) for x in (mc.allowed_levers or [])}:
        return _no(f"đòn {f.value} không nằm trong allowed_levers của camp {p.campaign_id}.")
    tree = _tree(g)
    if f not in T.CREATE_FIELDS:
        if f in T.ENTITY_STATUS_FIELDS:
            ag_id, _ad = C.entity_of(p)
            node = _tree_camp(g, str(p.campaign_id))
            if node is None or tree is None:
                raise _Deny(f"không có cây live của camp {p.campaign_id} — không kiểm được ad group đích.")
            if str(ag_id or "") not in node.ad_groups:
                return _no(f"ad group {ag_id} không thuộc camp {p.campaign_id} theo cây live.")
        return _ok(applies="bật")
    # ---- lệnh tạo
    spec = C.spec_of(p)
    errs = T.validate_struct_values(f, p.before, p.after, campaign_id=str(p.campaign_id))
    if errs:
        return _no("lệnh tạo sai hợp đồng: " + "; ".join(errs[:3]))
    if spec.get("product") not in (None, _code(g)):
        return _no(f"spec của sản phẩm {spec.get('product')!r}, không phải {_code(g)}.")
    parent_key = "source_campaign_id" if f is T.Field.CAMPAIGN_CLONE else "campaign_id"
    if str(spec.get(parent_key) or "") != str(p.campaign_id):
        return _no(f"spec.{parent_key} = {spec.get(parent_key)!r} khác camp của lệnh {p.campaign_id}.")
    exp = spec.get("expect_source") if isinstance(spec.get("expect_source"), dict) else {}
    if f is T.Field.CAMPAIGN_CLONE and str(exp.get("app_id") or "") != str(mc.app_id):
        return _no("spec.expect_source.app_id phải bằng app của camp nguồn trong control (I13).")
    forb, soft = C.create_scope(p, g.control, g.policy)
    if forb:
        return _no(forb)
    if soft and cls is T.ActionClass.AUTO:
        return _no(soft + " — lớp AUTO không được tạo ngoài khuôn.")
    try:
        hard_why, soft_cap = C.create_cap_verdict(f, spec, g.ledger, _as_of(g), g.policy)
    except (T.ConfigError, ValueError) as e:
        raise _Deny(f"không kiểm được trần số lượng tạo: {e}") from None
    if hard_why:
        return _no(hard_why + ".")
    if soft_cap and cls is T.ActionClass.AUTO:
        return _no(soft_cap + " — lớp AUTO phải trong trần policy.")
    if tree is None:
        raise _Deny("không có cây live (facts with_tree) — không kiểm được tên đích / media / số ad group.")
    ags = [x for x in (spec.get("ad_groups") or []) if isinstance(x, dict)]
    if not ags:
        return _no("spec không có ad group nào.")
    target = T.spec_target_name(f, spec) or ""
    if f is T.Field.CAMPAIGN_CLONE:
        dup = [c for c in tree.campaigns.values() if c.name == target]
        if dup:
            return _no(f"tên camp đích '{target}' đã có (camp {dup[0].campaign_id}) — đề xuất đăng ký, không tạo lại.")
    else:
        node = tree.campaigns.get(str(p.campaign_id))
        if node is None:
            raise _Deny(f"cây live không có camp chứa {p.campaign_id}.")
        if any(x.name == target for x in node.ad_groups.values()):
            return _no(f"camp {p.campaign_id} đã có ad group tên '{target}'.")
        hard = C.struct_hard_caps()
        n_after = len(node.ad_groups) + len(ags)
        pol_cap = int(_pol(g, "structure.caps.per_campaign_ad_groups"))
        if n_after > int(hard["per_campaign"]):
            return _no(f"camp {p.campaign_id} sẽ có {n_after} ad group > trần writer {hard['per_campaign']}.")
        if n_after > pol_cap and cls is T.ActionClass.AUTO:
            return _no(f"camp {p.campaign_id} sẽ có {n_after} ad group > trần policy {pol_cap} — lớp AUTO không tạo.")
    media = FA.product_media(tree)
    terms = None
    if str(spec.get("purpose") or "") == "test":
        plan = _test_plan(g, str(spec.get("test_id") or "").upper())
        pl = plan.get("plan") if isinstance(plan.get("plan"), dict) else {}
        terms = pl.get("terms") or ((pl.get("content") or {}).get("required_terms") if isinstance(
            pl.get("content"), dict) else None)
        if not terms:
            raise _Deny("lệnh tạo test nhưng sổ không có thuật ngữ của TEST_PLAN.")
    for i, ag in enumerate(ags):
        ad = ag.get("ad") if isinstance(ag.get("ad"), dict) else {}
        imgs = [str(x) for x in ad.get("images") or []]
        vids = [str(x) for x in ad.get("youtube_videos") or []]
        foreign = [x for x in imgs if x not in media["images"]] + [x for x in vids if x not in media["videos"]]
        if foreign:
            return _no(f"ad group {i + 1}: asset không thuộc sản phẩm (I15): {', '.join(foreign[:3])}.")
        why = _ag_text_errors(g, ag, terms=terms)
        if why:
            return _no(f"ad group {i + 1}: bộ kiểm chữ từ chối: " + "; ".join(why[:3]), reasons=why[:8])
    if phase is T.Phase.EXECUTE:
        lv = _live(g)
        if str(lv.get("id") or "") != str(p.campaign_id):
            return _no(f"live trả camp {lv.get('id')!r}, không phải camp nguồn / chứa {p.campaign_id}.")
        bad = _source_shape_errors(lv, g)
        if bad:
            return _no("camp nguồn / chứa không đúng hình dạng: " + "; ".join(bad) + ".")
        if f is T.Field.CAMPAIGN_CLONE and str(lv.get("app_id") or "") != str(exp.get("app_id") or ""):
            return _no("app live của camp nguồn khác spec.expect_source (CLONE_MISMATCH).")
        # G11 trên camp NGUỒN / CHỨA (không áp cho thực thể chưa tồn tại): thêm ad group vào camp ĐANG CHẠY phải qua
        # trạng thái / learning của camp đó; camp chứa đang PAUSED (camp máy tạo chưa bật) và camp nguồn của lệnh
        # nhân bản (chỉ được đọc, không đổi) thì không — trạng thái REMOVED đã chặn ở hình dạng nguồn
        if f is T.Field.AD_GROUP_CREATE and str(lv.get("status") or "").upper() == "ENABLED":
            r11 = g11_status(a, g, phase)
            if not r11.passed:
                return _no(f"camp chứa: {r11.reason}")
    return _ok(ad_groups=len(ags), target=target)


@_guard(G29_ID, G29_LABEL)
def g29_test(a: T.Action, g: T.GuardContext, phase: T.Phase) -> T.GuardResult:
    """Lệnh TEST (SPEC v3 §D.10; luật T_* và bật thực thể có test_id): test ở trạng thái đúng (mở: CONFIRMED; bật /
    gia hạn: CONFIRMED…EXTENDED); phiếu đã xác nhận còn khớp plan_sha256 của TEST_PLAN mới nhất; ≤ max_open_per_cell
    test mở / ô, ≤ max_open_per_product / sản phẩm; cam kết test của ô cha (structops.test_commitment — cùng hàm writer,
    gồm test dạng ad group, chi chưa đọc được = ngân sách × ngày đã chạy) SAU lệnh ≤ testing.max_share_month × ngân
    sách tháng ô. Lệnh giảm / tạm dừng / rút ngắn: không bị chặn. Đọc lỗi → từ chối."""
    from autopilot_core import structops as S
    from uac_autopilot import classify as C
    from uac_autopilot import ledger as L
    p = _prop(a)
    f = _field(p)
    d = _dir(p)
    rid = _rule(p)
    tid = _test_id_of(p, g)
    if not (rid in T.TEST_RULES or (rid in T.STRUCT_RULES and tid)):
        return _ok(applies=False)
    if f not in T.CREATE_FIELDS and d is not T.Direction.UP:
        return _ok(applies="giảm")
    if not tid:
        return _no("lệnh test không mang test_id.")
    led = g.ledger
    if led is None:
        raise _Deny("không có trạng thái sổ.")
    now = _now(g)
    recs = {r["test_id"]: r for r in L.test_records(led, now=now)}
    t = recs.get(tid)
    if t is None:
        return _no(f"test {tid} không có trên sổ máy.")
    # testing F2: lệnh TẠO của T_MERGE (ad group gộp, dựng khi test THẮNG / hết 42 ngày) sinh lúc test RUNNING…JUDGED;
    # lệnh mở T_OPEN được duyệt ở lượt sau khi review() đã ghi TEST_OPEN (OPENING) vẫn phải chạy được ở pha EXECUTE
    if f in T.CREATE_FIELDS and rid is T.RuleId.T_MERGE:
        want: tuple[str, ...] = ("RUNNING", "EXTENDED", "JUDGED")
    elif f in T.CREATE_FIELDS:
        want = ("CONFIRMED", "OPENING")
    else:
        want = ("CONFIRMED", "OPENING", "RUNNING", "EXTENDED", "JUDGED")
    if t["state"] not in want:
        return _no(f"test {tid} đang {t['state']} — lệnh này cần trạng thái {'/'.join(want)}.", state=t["state"])
    confirms = [ln.get("detail") or {} for ln in (led.test_lines or [])
                if ln.get("event") == T.LedgerEvent.TEST_CONFIRM.value
                and str((ln.get("detail") or {}).get("test_id") or "").upper() == tid]
    plan = _test_plan(g, tid)
    if not confirms or not plan or str(confirms[-1].get("plan_sha256") or "") != str(plan.get("plan_sha256") or ""):
        return _no(f"phiếu của test {tid} chưa được xác nhận hoặc đã đổi sau khi xác nhận (plan_sha256).")
    if rid is T.RuleId.T_MERGE:
        # testing F2 (vòng chốt): gộp không tăng cam kết test — lệnh dựng ad group gộp tạo PAUSED, lệnh chuyển bật một ad
        # group THƯỜNG của camp cha và tạm dừng camp test cùng lượt (phong bì ô / G15 vẫn xét phần chi). Áp trần 20% ở đây
        # làm lệnh gộp bị chặn lặp mỗi lượt khi ngân sách ô tháng mới nhỏ hơn → test kẹt JUDGED mãi
        return _ok(test_id=tid, merge=True)
    cell_id = str(t.get("cell") or p.cell or "")
    cell = g.control.cells.get(cell_id)
    if cell is None:
        raise _Deny(f"ô cha {cell_id!r} của test không có trong control.")
    pm = cell.month_plan(_as_of(g).strftime("%Y-%m"))
    if pm is None or not pm.monthly_budget:
        raise _Deny(f"ô cha {cell_id} chưa khai ngân sách tháng — không tính được trần cam kết test.")
    if f in T.CREATE_FIELDS and rid is not T.RuleId.T_MERGE:      # gộp không mở test mới
        others = [x for x in L.open_tests(led, now=now) if x["test_id"] != tid]
        per_cell = int(_pol(g, "testing.max_open_per_cell"))
        per_prod = int(_pol(g, "testing.max_open_per_product"))
        n_cell = sum(1 for x in others if x.get("cell") == cell_id)
        if n_cell + 1 > per_cell:
            return _no(f"ô {cell_id} đã có {n_cell} test mở (tối đa {per_cell}).")
        if len(others) + 1 > per_prod:
            return _no(f"sản phẩm đã có {len(others)} test mở (tối đa {per_prod}).")
    tests = [dict(x) for x in L.tests_for_commitment(led, now=now, cell=cell_id)]
    mine = next((x for x in tests if str(x.get("id")) == tid), None)
    today = now.astimezone(timezone.utc).date().isoformat()
    if mine is None:
        spec = C.spec_of(p)
        split_ag = (f is T.Field.AD_GROUP_CREATE) or str(t.get("kind")) == "ad_group"
        mine = {"id": tid, "kind": "ad_group" if split_ag else "campaign",
                "daily_budget": spec.get("daily_budget", t.get("daily_budget")),
                "test_budget_total": spec.get("test_budget_total", t.get("test_budget_total")),
                "start": today, "end_date": spec.get("end_date") or t.get("end_date"), "closed_on": None}
        tests.append(mine)
    if f is T.Field.END_DATE:
        mine["end_date"] = str(p.after)[:10]           # gia hạn: cam kết tính tới hạn MỚI
    try:
        total = S.test_commitment(tests, now=now, spent={})
    except ValueError as e:
        raise _Deny(f"không tính được cam kết test: {e}") from None
    cap = float(_pol(g, "testing.max_share_month")) * _num(pm.monthly_budget, "monthly_budget")
    if total > cap + 1e-6:
        return _no(f"cam kết test của ô {cell_id} sau lệnh = {total:,.2f} > {float(_pol(g, 'testing.max_share_month')):.0%}"
                   f" ngân sách tháng ô ({cap:,.2f}).", commitment=round(total, 2), cap=round(cap, 2))
    return _ok(test_id=tid, commitment=round(total, 2), cap=round(cap, 2))


_V3_GUARDS: dict[str, GuardFn] = {"G28": g28_struct, "G29": g29_test}


GUARDS: dict[T.GuardId, GuardFn] = {
    G.G01: g01_kill, G.G02: g02_mode, G.G03: g03_runner, G.G04: g04_activation, G.G05: g05_worktree,
    G.G06: g06_scope, G.G07: g07_allowlist, G.G08: g08_currency, G.G09: g09_campaign_shape,
    G.G10: g10_integrity, G.G11: g11_status, G.G12: g12_human, G.G13: g13_cooldown, G.G14: g14_caps,
    G.G15: g15_absolute, G.G16: g16_rate, G.G17: g17_quality, G.G18: g18_cas, G.G19: g19_time,
    G.G20: g20_magnitude, G.G21: g21_dead_man, G.G22: g22_fresh, G.G23: g23_validated, G.G24: g24_wal_quota,
    G.G25: g25_oscillation, G.G26: g26_rounding, G.G27: g27_text,
}


# ============================================================================ worktree (cho run.py / executor)
def _code_root() -> Path:
    """Gốc worktree chứa CHÍNH mã đang chạy (không theo registry.repo_root — gốc giả của selftest không đổi nó)."""
    return Path(__file__).resolve().parents[2]


# File ĐƯỜNG GHI (D5): sửa dở / chưa theo dõi ở đây → lượt đó chỉ giảm / phanh / dừng. Ngoài tập này (docs, .claude,
# dữ liệu kéo số, báo cáo, KB, products/ trừ control) KHÔNG làm bẩn.
WRITE_PATH_DIRS = ("scripts/uac_autopilot/", "scripts/asa_autopilot/", "scripts/autopilot_core/")
WRITE_PATH_FILES = ("scripts/google_ads_update.py", "scripts/google_ads_creds.py", "scripts/asa_update.py",
                    "scripts/send_email.py", "scripts/mail_imap.py", "scripts/lib/overhead.py", "config/projects.json")
_CONFIG_AUTOPILOT_RE = re.compile(r"^config/[^/]*autopilot[^/]*\.json$")
# control + đặc tính cốt lõi của sản phẩm (cả hai băm trong control_sha — khoá kích hoạt)
_PRODUCT_CONTROL_RE = re.compile(r"^products/([^/]+)/product-info/ua-campaign-specs/"
                                 r"(google_uac_control|product_core)\.json$")
_RUNTIME_UNTRACKED_PREFIXES = ("scripts/sql/_autogen_",)
_RUNTIME_DATA_PREFIXES = ("products/", "Portfolio/")   # giữ tên cũ (mã ngoài gói còn đọc) — dữ liệu lúc chạy


def is_write_path(path: str, product: Optional[str] = None) -> bool:
    """Đường dẫn (tương đối gốc repo, dấu /) thuộc tập ĐƯỜNG GHI của D5? `product` có → chỉ control / product_core của
    đúng sản phẩm đó; None → control của mọi sản phẩm."""
    rel = str(path or "").replace("\\", "/").strip().strip('"')
    while rel.startswith("./"):
        rel = rel[2:]
    if not rel or rel.startswith(_RUNTIME_UNTRACKED_PREFIXES) or _os_junk(rel):
        return False
    if rel.startswith(WRITE_PATH_DIRS) or rel in WRITE_PATH_FILES or _CONFIG_AUTOPILOT_RE.match(rel):
        return True
    m = _PRODUCT_CONTROL_RE.match(rel)
    return bool(m) and (product is None or m.group(1).upper() == str(product).upper())


def _os_junk(rel: str) -> bool:
    """File rác Finder (.DS_Store, ._*, .AppleDouble/, .LSOverride) — không phải code, không làm "bẩn" đường ghi (máy
    Mac; autopilot_core.runner.is_os_junk)."""
    try:
        from autopilot_core.runner import is_os_junk   # noqa: WPS433
    except Exception:  # noqa: BLE001
        return False
    return is_os_junk(rel)


def _porcelain_paths(line: str) -> list[str]:
    body = line[3:] if len(line) > 3 else ""
    return [x.strip().strip('"') for x in body.split(" -> ")] if body.strip() else []


def _runtime_path(porcelain_line: str) -> bool:
    """Dòng `git status --porcelain` KHÔNG đụng đường ghi nào (đổi tên: cả hai đầu)."""
    paths = _porcelain_paths(porcelain_line)
    return bool(paths) and not any(is_write_path(x) for x in paths)


def _git_runner(root: Optional[Path], runner: Callable[..., Any], timeout: float) -> Callable[..., Optional[str]]:
    base = str(root or _code_root())

    def _git(*args: str) -> Optional[str]:
        try:
            cp = runner(["git", "-C", base, *args], capture_output=True, text=True, timeout=timeout)
        except Exception:  # noqa: BLE001
            return None
        if getattr(cp, "returncode", 1) != 0:
            return None
        return str(getattr(cp, "stdout", "") or "")
    return _git


def worktree_dirty_files(root: Optional[Path] = None, *, product: Optional[str] = None,
                         runner: Callable[..., Any] = subprocess.run, timeout: float = 30.0) -> Optional[list[str]]:
    """File ĐƯỜNG GHI (is_write_path) đang sửa / thêm / xoá / đổi tên / chưa theo dõi — run.py gắn vào
    gctx.worktree_dirty để G05 nêu tên file. Lỗi git → None (G05: lượt đó chỉ giảm / phanh / dừng)."""
    _git = _git_runner(root, runner, timeout)
    specs = ["scripts", "config"] + ([f"products/{str(product).upper()}/product-info/ua-campaign-specs"] if product
                                     else ["products"])
    out = _git("status", "--porcelain", "--untracked-files=all", "--", *specs)
    if out is None:
        return None
    files: set[str] = set()
    for ln in out.splitlines():
        if not ln.strip():
            continue
        for x in _porcelain_paths(ln):
            if is_write_path(x, product):
                files.add(x.replace("\\", "/"))
    return sorted(files)


def worktree_state(root: Optional[Path] = None, *, product: Optional[str] = None,
                   runner: Callable[..., Any] = subprocess.run,
                   timeout: float = 30.0) -> tuple[Optional[bool], Optional[str]]:
    """(sạch?, commit HEAD) — run.py điền gctx.worktree_clean / worktree_commit. Sạch = không file ĐƯỜNG GHI nào
    sửa dở / chưa theo dõi (worktree_dirty_files); commit chỉ để ghi sổ / hiển thị (G05 không còn đối chiếu commit —
    D5). Lỗi git bất kỳ → (None, None)."""
    _git = _git_runner(root, runner, timeout)
    head = _git("rev-parse", "HEAD")
    files = worktree_dirty_files(root, product=product, runner=runner, timeout=timeout)
    if head is None or files is None:
        return None, None
    commit = head.strip().lower()
    if not _SHA1_RE.match(commit):
        return None, None
    return (not files), commit
