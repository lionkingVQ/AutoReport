"""guards — 33 chốt chặn G01–G31 (§5 plan) + G32_STRUCT / G33_TEST (SPEC v3) của ASA Autopilot, HÀM THUẦN, fail-closed.

    results = check(action, gctx, Phase.PLAN)              # đủ 33 GuardResult, không dừng sớm
    results = check(action, gctx, Phase.EXECUTE, live=st)  # live = EntityState từ client.get (bắt buộc với SET)
    outcome(results) -> GuardOutcome                       # BLOCK > DEFER > PASS

Luật chung:
- Đọc lỗi / thiếu dữ liệu = BLOCK. Guard không áp dụng cho loại action → PASS kèm detail "n/a: …".
- Pha PLAN: phần cần số live (G06 adamId live, G08 tiền tệ live, G09 tồn tại live, G18 so-và-đặt) PASS kèm
  "chờ pha EXECUTE"; G03/G05 chỉ xét ở EXECUTE. G03 = máy GIỮ khoá (ASA, sản phẩm) (D3); G05 = file đường ghi sửa dở →
  chỉ phanh/hoàn/giảm chiều DOWN (D5); G04 = mã KHOÁ (control + người duyệt) khớp ACTIVATE (D5).
- Hành động PHANH (chiều DOWN + luật phanh/hoàn) đi qua được G10 (toàn vẹn trượt), G17 (chất lượng), G19 (giờ),
  G21 (trần chi tháng) — máy luôn phải giảm/hoàn được khi số xấu.
- Chiều NONE được xử như UP (model.Direction: "guard xử như UP nếu nghi ngờ").
- Trần cứng đọc trễ từ scripts/asa_update.py (HARD_*); import lỗi ⇒ BLOCK (không tự đặt số dự phòng).

Không mã sản phẩm / thị trường / KPI nào trong file này: mọi số đọc từ policy, control, allocation, facts."""
from __future__ import annotations

import importlib
import json
import math
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot.model import (  # noqa: E402
    Action, ActionClass, ApprovalTier, Direction, EntityKind, EntityRef, EntityState, Field, GuardId,
    GuardOutcome, GuardResult, Mode, Op, Phase, QualityState, RuleId,
)

# ----------------------------------------------------------------------------------------------- hằng số nội bộ
EPS = 1e-9
MONEY_EPS = 0.005                      # so tiền: lệch < nửa xu coi như bằng
FRESH_SECONDS = 300                    # G23: GET trước ≤ 5 phút
CLOCK_SKEW_SECONDS = 60
HARD_NAMES = ("HARD_BID_STEP", "HARD_CPA_STEP", "HARD_BUDGET_STEP", "HARD_BID_MAX_X_KPI",
              "HARD_CPA_MAX_X_KPI", "HARD_MONTH_CEILING")
WRITER_MODULE = "asa_update"
KILL_MODULE = "asa_autopilot.core.kill"

# Luật PHANH (chiều DOWN mới được miễn G10/G17/G19/G21) và luật HOÀN.
BRAKE_RULES = frozenset({RuleId.R1_BRAKE, RuleId.R2_QUALITY, RuleId.R3_REPAIR, RuleId.R4_HEADROOM,
                         RuleId.R6_SQUEEZE, RuleId.R7_PACING, RuleId.S2_NEGATIVE, RuleId.S6_PAUSE_LOSER,
                         RuleId.SELFCHECK}) | M.ROLLBACK_RULES
# Phanh KHẨN: miễn cooldown / chống dao động / hạn mức số (an toàn phải luôn chạy được).
URGENT_RULES = frozenset({RuleId.R1_BRAKE, RuleId.R2_QUALITY}) | M.ROLLBACK_RULES
# G10 (cổng toàn vẹn trượt — kể cả 'mailbox': "lượt chỉ phanh/giảm", owner 11/11/2026): ngoài phanh/hoàn còn cho lệnh
# GIẢM CHI chiều DOWN của v3 mà planner vẫn lập khi cổng trượt — phanh / đóng camp test (T_BRAKE, T_CLOSE; gồm lệnh tạm
# dừng test của DUNG HOAN — testing_asa.stop_all) và giảm ngân sách đối xứng (R5_BUDGET_DOWN). Chỉ G10 dùng tập này
# (G13 sàn bid / G21 không đổi). S12_DEDUPE không ở đây: structure.run khi cổng trượt chỉ lập S2 / S6.
INTEGRITY_DOWN_RULES = BRAKE_RULES | frozenset({RuleId.T_BRAKE, RuleId.T_CLOSE, RuleId.R5_BUDGET_DOWN})
BID_FIELDS = frozenset({Field.BID, Field.DEFAULT_BID})
ALLOWED_STATUS = frozenset({"ENABLED", "PAUSED"})
DELETE_WORDS = frozenset({"DELETED", "DELETE", "REMOVED", "REMOVE"})
TIER_RANK = {ApprovalTier.NONE: 0, ApprovalTier.LEADER: 1, ApprovalTier.OWNER: 2}

# Trường của SET hợp lệ theo loại thực thể. SPEC v3: negative đổi được trạng thái (F3 — "gỡ" = tạm dừng, không xoá);
# camp máy tạo đổi được endTime (hạn phía nền tảng, I18 — writer kiểm trần test / chỉ camp máy tạo).
FIELD_KINDS = {
    Field.BID: {EntityKind.KEYWORD},
    Field.DEFAULT_BID: {EntityKind.ADGROUP},
    Field.CPA_GOAL: {EntityKind.ADGROUP},
    Field.DAILY_BUDGET: {EntityKind.CAMPAIGN},
    Field.STATUS: {EntityKind.CAMPAIGN, EntityKind.ADGROUP, EntityKind.KEYWORD, EntityKind.AD, EntityKind.NEGATIVE},
    Field.SEARCH_MATCH: {EntityKind.ADGROUP},
    Field.END_TIME: {EntityKind.CAMPAIGN},
}
# SPEC v3: luật đổi khung mới (G32) — dựng khuôn (S5), tách camp (S10), negative chéo (S11), khử trùng (S12), tách đối
# tượng (S8, F6) — và luật test (G33, testing_asa.fund_check).
STRUCT_V3_RULES = frozenset({RuleId.S5_NEW_CAMPAIGN, RuleId.S8_AUDIENCE, RuleId.S10_SPLIT, RuleId.S11_CROSS_NEG,
                             RuleId.S12_DEDUPE})
MARKET_OPT_IN = {RuleId.S5_NEW_CAMPAIGN: "allow_create", RuleId.S10_SPLIT: "allow_split",
                 RuleId.S11_CROSS_NEG: "allow_cross_negative"}
# Tên camp máy tạo (cùng mẫu writer MACHINE_CAMPAIGN_NAME_RE — kiểm lại ở guard để lỗi lộ ra từ pha PLAN)
MACHINE_CAMPAIGN_NAME = re.compile(r"^(\[TEST\] )?[A-Z][A-Z0-9]_[A-Z0-9]{2,8}_(BRAND|COMPETITOR|CATEGORY|ADVANTAGE|"
                                   r"DISCOVERY)(_[a-z_]{1,16})?_ap([0-9a-f]{8})$")
# Trường bắt buộc của payload CREATE theo loại (mỗi phần tử = các tên thay thế được nhau).
CREATE_REQUIRED = {
    EntityKind.CAMPAIGN: (("name",), ("adamId", "adam_id"), ("countriesOrRegions", "countries"),
                          ("dailyBudgetAmount", "daily_budget"), ("status",)),
    EntityKind.ADGROUP: (("name",), ("defaultBidAmount", "default_bid"), ("status",)),
    EntityKind.KEYWORD: (("text",), ("matchType", "match_type"), ("bidAmount", "bid")),
    EntityKind.NEGATIVE: (("text",), ("matchType", "match_type")),
    EntityKind.AD: (("name",), ("productPageId", "creativeId", "cpp_id")),
}
PAYLOAD_MONEY_KEYS = ("dailyBudgetAmount", "daily_budget", "defaultBidAmount", "default_bid", "bidAmount", "bid",
                      "cpaGoal", "cpa_goal")
# Tên trường trong change history Apple → Field.
APPLE_FIELD = {"bidamount": "bid", "bid": "bid", "defaultbidamount": "default_bid", "default_bid": "default_bid",
               "cpagoal": "cpa_goal", "cpa_goal": "cpa_goal", "dailybudgetamount": "daily_budget",
               "daily_budget": "daily_budget", "status": "status", "automatedkeywordsoptin": "search_match",
               "search_match": "search_match"}


class GuardError(Exception):
    """Đọc lỗi / thiếu dữ liệu → guard BLOCK với chính câu này."""


# ----------------------------------------------------------------------------------------------- ngữ cảnh


@dataclass
class GuardContext:
    bundle: Any                       # model.Bundle
    ctx: Any                          # model.RunContext
    facts: Any                        # model.Facts
    alloc: Any                        # model.Allocation
    quality: dict                     # market → {"state": QualityState, "detail": dict}
    ledger_state: Any                 # core.ledger.LedgerState
    memory: Any                       # model.Memory
    siblings: Any                     # DataFrame[market, keyword, app_code, campaign_id, bid]
    today_counts: dict                # core.ledger.count_on_day(...)
    org_count: int                    # số lệnh ghi cả org hôm nay (account_state.org_write_count)
    approvals: dict                   # action_id|group_id → {handle, tier, ts, ceiling_pct}
    # G03 (D3, 14/11/2026): máy này GIỮ khoá (ASA, sản phẩm) còn hạn trong sổ khoá chung (claims.holds) VÀ giữ khoá
    # lượt cục bộ (run_lock). Tên trường giữ như cũ để bên gọi không vỡ — nghĩa mới là "holder_ok".
    runner_ok: bool
    # G05 (D5): không file "đường ghi" nào sửa dở / chưa theo dõi (config.write_path_state(code)["ok"])
    worktree_ok: bool
    plan_actions: list = field(default_factory=list)   # kế hoạch hôm nay (đã xét guard trước action này)
    live_fetched_at: Optional[datetime] = None          # thời điểm GET live (G23)
    kill_file: Optional[Path] = None                    # mặc định paths.kill_file(product)
    # SPEC v3 — tuỳ chọn (thiếu = như v2): dòng sổ ĐÃ kiểm chuỗi băm (G32 generation_allowed, G33 test); Diag của lượt
    # (G32: camp A17 "tên lệch keyword" chỉ được giảm)
    lines: Optional[list] = None
    diags: list = field(default_factory=list)
    # G05 (D5): file đường ghi đang bẩn (config.write_path_state(code)["dirty"]) — để guard / báo cáo nêu tên file
    worktree_dirty: list = field(default_factory=list)


# ----------------------------------------------------------------------------------------------- tiện ích


def _r(gid: GuardId, outcome: GuardOutcome, detail: str = "") -> GuardResult:
    return GuardResult(gid, outcome, detail)


def _ok(gid: GuardId, detail: str = "") -> GuardResult:
    return _r(gid, GuardOutcome.PASS, detail)


def _block(gid: GuardId, detail: str) -> GuardResult:
    return _r(gid, GuardOutcome.BLOCK, detail)


def _na(gid: GuardId, why: str) -> GuardResult:
    return _ok(gid, f"n/a: {why}")


def _pol(gctx: GuardContext, dotted: str) -> Any:
    v = gctx.bundle.p(dotted, None)
    if v is None:
        raise GuardError(f"policy thiếu '{dotted}'")
    return v


def _gpol(gctx: GuardContext, key: str) -> Any:
    v = gctx.bundle.p(f"global.{key}", None)
    if v is None:
        v = gctx.bundle.p(key, None)
    if v is None:
        raise GuardError(f"policy thiếu 'global.{key}'")
    return v


def _num(v: Any, what: str) -> float:
    if isinstance(v, bool) or v is None:
        raise GuardError(f"{what} không phải số ({v!r})")
    if isinstance(v, dict) and "amount" in v:
        v = v["amount"]
    try:
        x = float(v)
    except (TypeError, ValueError) as e:
        raise GuardError(f"{what} không phải số ({v!r})") from e
    if not math.isfinite(x):
        raise GuardError(f"{what} không hữu hạn ({v!r})")
    return x


def _is_number(v: Any) -> bool:
    if isinstance(v, bool) or v is None:
        return False
    try:
        return math.isfinite(float(v["amount"] if isinstance(v, dict) and "amount" in v else v))
    except (TypeError, ValueError, KeyError):
        return False


def _dt(v: Any) -> Optional[datetime]:
    if v is None or v == "":
        return None
    if isinstance(v, datetime):
        return v if v.tzinfo else v.replace(tzinfo=timezone.utc)
    if isinstance(v, date):
        return datetime(v.year, v.month, v.day, tzinfo=timezone.utc)
    s = str(v).strip().replace("Z", "+00:00")
    d = datetime.fromisoformat(s)
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _now(gctx: GuardContext) -> datetime:
    n = _dt(getattr(gctx.ctx, "now", None))
    if n is None:
        raise GuardError("ctx.now trống")
    return n


def _tz(gctx: GuardContext):
    from zoneinfo import ZoneInfo
    name = getattr(gctx.bundle, "timezone", None)
    if not name:
        raise GuardError("bundle.timezone trống")
    try:
        return ZoneInfo(name)
    except Exception as e:  # noqa: BLE001
        raise GuardError(f"múi giờ lạ '{name}'") from e


def _local(gctx: GuardContext, d: Optional[datetime] = None) -> datetime:
    return (d or _now(gctx)).astimezone(_tz(gctx))


def _norm_text(s: Any) -> str:
    return re.sub(r"\s+", " ", str(s or "").strip().lower())


def _norm_status(s: Any) -> str:
    v = str(s or "").strip().upper()
    return "ENABLED" if v == "ACTIVE" else v


def _same_value(a: Any, b: Any) -> bool:
    if _is_number(a) and _is_number(b):
        return abs(_num(a, "a") - _num(b, "b")) < MONEY_EPS
    if isinstance(a, str) or isinstance(b, str):
        return _norm_status(a) == _norm_status(b)
    return a == b


def _is_up(a: Action) -> bool:
    return a.direction in (Direction.UP, Direction.NONE)


def _is_brake(a: Action) -> bool:
    return a.direction == Direction.DOWN and a.rule_id in BRAKE_RULES


def _ekey(a: Action) -> str:
    return a.entity.key()


def _campaign_key(ref: EntityRef) -> str:
    return EntityRef(EntityKind.CAMPAIGN, ref.campaign_id).key()


def _adgroup_key(ref: EntityRef) -> Optional[str]:
    return EntityRef(EntityKind.ADGROUP, ref.campaign_id, ref.adgroup_id).key() if ref.adgroup_id else None


def _entities(gctx: GuardContext) -> dict:
    ents = getattr(gctx.facts, "entities", None)
    if not isinstance(ents, dict):
        raise GuardError("facts.entities không đọc được")
    return ents


def _payload(a: Action) -> dict:
    return a.create_payload or (a.after if isinstance(a.after, dict) else {}) or {}


def _pget(p: dict, names: tuple) -> Any:
    for n in names:
        if n in p and p[n] not in (None, "", [], ()):
            return p[n]
    return None


def _action_text(a: Action, gctx: GuardContext) -> str:
    if a.entity.text:
        return _norm_text(a.entity.text)
    t = _pget(_payload(a), ("text",))
    if t:
        return _norm_text(t)
    st = _entities(gctx).get(_ekey(a))
    return _norm_text(st.name) if st is not None else ""


def _market(a: Action, gctx: GuardContext) -> str:
    if a.cell:
        try:
            return M.CellKey.parse(a.cell).market
        except Exception as e:  # noqa: BLE001
            raise GuardError(f"cell lạ '{a.cell}'") from e
    st = _entities(gctx).get(_campaign_key(a.entity))
    if st is not None and st.market:
        return st.market
    c = _pget(_payload(a), ("countriesOrRegions", "countries"))
    if isinstance(c, (list, tuple)) and len(c) == 1:
        return str(c[0])
    raise GuardError("không xác định được thị trường của action")


def _quality_of(gctx: GuardContext, market: str) -> tuple[QualityState, dict]:
    q = (gctx.quality or {}).get(market)
    if q is None:
        return QualityState.DATA_MISSING, {}
    if isinstance(q, dict):
        st, detail = q.get("state"), q.get("detail") or {}
    else:
        st, detail = q, {}
    try:
        return QualityState(st.value if isinstance(st, QualityState) else st), detail
    except ValueError:
        return QualityState.DATA_MISSING, detail


def _passed_before(a: Action, gctx: GuardContext) -> list[Action]:
    """Action trong kế hoạch hôm nay (khác chính nó) đã qua guard — hoặc chỉ vướng G02 (SHADOW) để báo cáo đúng."""
    out = []
    for x in gctx.plan_actions or []:
        if x is a or (x.action_id and x.action_id == a.action_id):
            continue
        if not x.guards:
            continue
        bad = {g.gid for g in x.guards if g.outcome != GuardOutcome.PASS}
        if bad <= {GuardId.G02_MODE}:
            out.append(x)
    return out


def _ledger_actions(gctx: GuardContext) -> dict:
    st = gctx.ledger_state
    if st is None:
        raise GuardError("ledger_state trống")
    acts = getattr(st, "actions")
    if not isinstance(acts, dict):
        raise GuardError("ledger_state.actions không đọc được")
    return acts


def _la_field(d: dict) -> str:
    f = d.get("field")
    return f.value if isinstance(f, Field) else str(f or "")


def _la_key(d: dict) -> str:
    k = d.get("entity_key")
    if k:
        return str(k)
    e = d.get("entity") or {}
    try:
        return EntityRef(EntityKind(e.get("kind")), str(e.get("campaign_id")), e.get("adgroup_id"),
                         e.get("keyword_id"), e.get("text"), e.get("match_type")).key()
    except Exception:  # noqa: BLE001
        return ""


def _la_state(d: dict) -> str:
    s = d.get("state")
    return s.value if hasattr(s, "value") else str(s or "")


def _la_rule(d: dict) -> str:
    r = d.get("rule_id")
    return r.value if hasattr(r, "value") else str(r or "")


def _executed_history(gctx: GuardContext, ekey: str, fld: Field) -> list[tuple[datetime, dict]]:
    """Lần bot đã ghi thật (executed_at có) trên cùng entity+field, cũ → mới."""
    out = []
    for d in _ledger_actions(gctx).values():
        if not isinstance(d, dict) or _la_key(d) != ekey or _la_field(d) != fld.value:
            continue
        ts = _dt(d.get("executed_at"))
        if ts is None:
            continue
        out.append((ts, d))
    out.sort(key=lambda t: t[0])
    return out


def _hard() -> dict[str, float]:
    """Trần cứng của writer (scripts/asa_update.py). Import lỗi / thiếu hằng số → GuardError (fail-closed)."""
    try:
        mod = importlib.import_module(WRITER_MODULE)
    except Exception as e:  # noqa: BLE001
        raise GuardError(f"không import được trần cứng writer ({WRITER_MODULE}): {type(e).__name__}") from e
    out = {}
    for n in HARD_NAMES:
        v = getattr(mod, n, None)
        if not _is_number(v) or float(v) <= 0:
            raise GuardError(f"writer thiếu hằng số {n}")
        out[n] = float(v)
    return out


_CACHE: dict[str, tuple[float, Any]] = {}


def _read_json(path: Path) -> Any:
    try:
        mt = path.stat().st_mtime
    except OSError as e:
        raise GuardError(f"không thấy {path.name}") from e
    key = str(path.resolve())
    hit = _CACHE.get(key)
    if hit and hit[0] == mt:
        return hit[1]
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as e:  # noqa: BLE001
        raise GuardError(f"không đọc được {path.name}: {e}") from e
    _CACHE[key] = (mt, data)
    return data


def _repo_root() -> Path:
    from asa_autopilot import paths
    return paths.repo_root()


def _proj_after_pct(a: Action, gctx: GuardContext) -> float:
    al = gctx.alloc
    if al is None:
        raise GuardError("allocation trống")
    budget = _num(al.budget_month, "budget_month")
    if budget <= 0:
        raise GuardError("budget_month ≤ 0")
    return (_num(al.projection_month, "projection_month") + _delta(a)) / budget


def _delta(a: Action) -> float:
    d = _num(a.month_spend_delta, "month_spend_delta")
    if _is_up(a) and a.direction == Direction.UP and d <= 0 and a.is_experiment:
        d = _num(a.experiment_cost_cap, "experiment_cost_cap")
    return d


def _tier_cap(gctx: GuardContext, tier: ApprovalTier) -> float:
    if tier == ApprovalTier.LEADER:
        return _num(_pol(gctx, "budget.leader_ceiling_pct"), "leader_ceiling_pct")
    if tier == ApprovalTier.OWNER:
        return _num(_pol(gctx, "budget.owner_ceiling_pct"), "owner_ceiling_pct")
    return 0.0


def _approval(a: Action, gctx: GuardContext) -> tuple[Optional[float], str]:
    """Duyệt hợp lệ cho action → (trần được duyệt hiệu lực, ""), hoặc (None, lý do)."""
    src = dict(getattr(gctx.ledger_state, "approvals", None) or {}) if gctx.ledger_state is not None else {}
    src.update(gctx.approvals or {})
    ap = None
    for k in (a.group_id, a.action_id):
        if k and k in src:
            ap = src[k]
            break
    if not isinstance(ap, dict):
        return None, "chưa có duyệt"
    try:
        tier = ApprovalTier(ap.get("tier").value if hasattr(ap.get("tier"), "value") else str(ap.get("tier")))
    except ValueError:
        return None, f"bậc duyệt lạ {ap.get('tier')!r}"
    need = a.tier if a.tier != ApprovalTier.NONE else ApprovalTier.LEADER
    if TIER_RANK[tier] < TIER_RANK[need]:
        return None, f"bậc duyệt {tier.value} < cần {need.value}"
    handle = str(ap.get("handle") or "")
    appr = (gctx.bundle.control or {}).get("approvers") or {}
    allowed = set(appr.get("owner") or [])
    if tier == ApprovalTier.LEADER:
        allowed |= set(appr.get("leader") or [])
    if tier == ApprovalTier.OWNER:
        allowed = set(appr.get("owner") or [])
    if not handle or handle not in allowed:
        return None, f"người duyệt '{handle}' không có trong control.approvers bậc {tier.value}"
    ts = _dt(ap.get("ts"))
    if ts is None:
        return None, "duyệt thiếu thời điểm"
    ttl = _num(_pol(gctx, "budget.approval_ttl_hours"), "approval_ttl_hours")
    now = _now(gctx)
    if now - ts > timedelta(hours=ttl) or ts - now > timedelta(seconds=CLOCK_SKEW_SECONDS):
        return None, f"duyệt hết hạn ({ttl:g} giờ)"
    if not _is_number(ap.get("ceiling_pct")):
        return None, "duyệt thiếu ceiling_pct"
    eff = min(_num(ap.get("ceiling_pct"), "ceiling_pct"), _tier_cap(gctx, tier))
    return eff, ""


def _cpt28(a: Action, gctx: GuardContext) -> Optional[float]:
    df = getattr(gctx.facts, "daily", None)
    key = _ekey(a)
    if df is not None and len(df) and {"entity_key", "date", "taps", "spend"} <= set(df.columns):
        import pandas as pd
        as_of = gctx.facts.as_of
        d = pd.to_datetime(df["date"]).dt.date
        m = (df["entity_key"] == key) & (d > as_of - timedelta(days=28)) & (d <= as_of)
        taps, spend = float(df.loc[m, "taps"].sum()), float(df.loc[m, "spend"].sum())
        if taps > 0 and spend > 0:
            return spend / taps
    v = (a.evidence or {}).get("cpt28")
    return float(v) if _is_number(v) and float(v) > 0 else None


def _avg_spend7(a: Action, gctx: GuardContext) -> Optional[float]:
    df = getattr(gctx.facts, "daily", None)
    key = _campaign_key(a.entity)
    if df is not None and len(df) and {"entity_key", "date", "spend"} <= set(df.columns):
        import pandas as pd
        as_of = gctx.facts.as_of
        d = pd.to_datetime(df["date"]).dt.date
        m = (df["entity_key"] == key) & (d > as_of - timedelta(days=7)) & (d <= as_of)
        if "level" in df.columns:
            m &= df["level"] == "campaign"
        s = float(df.loc[m, "spend"].sum())
        if s > 0:
            return s / 7.0
    v = (a.evidence or {}).get("spend_avg7")
    return float(v) if _is_number(v) and float(v) > 0 else None


def _kpi_market(gctx: GuardContext, market: str) -> float:
    by = (gctx.bundle.control or {}).get("kpi_cpi_by_market") or {}
    v = by.get(market, gctx.bundle.kpi_cpi)
    k = _num(v, "kpi_cpi")
    if k <= 0:
        raise GuardError("kpi_cpi ≤ 0")
    return k


def _days_in_month(d: date) -> int:
    nxt = date(d.year + (d.month // 12), d.month % 12 + 1, 1)
    return (nxt - date(d.year, d.month, 1)).days


# ----------------------------------------------------------------------------------------------- 31 guard


def g01_kill(a, gctx, phase, live):
    G = GuardId.G01_KILL
    if gctx.bundle.mode == Mode.OFF:
        return _block(G, "mode OFF")
    pol = gctx.bundle.policy or {}
    if (pol.get("global") or {}).get("kill_switch"):
        return _block(G, "policy.global.kill_switch đang bật")
    if gctx.ledger_state is None:
        raise GuardError("ledger_state trống")
    if getattr(gctx.ledger_state, "killed"):
        return _block(G, f"sổ ghi DỪNG: {getattr(gctx.ledger_state, 'kill_reason', '')}")
    kf = gctx.kill_file
    if kf is None:
        from asa_autopilot import paths
        kf = paths.kill_file(gctx.bundle.product)
    if Path(kf).exists():
        return _block(G, "có file KILL")
    try:
        kill = importlib.import_module(KILL_MODULE)
    except Exception as e:  # noqa: BLE001
        raise GuardError(f"không import được core.kill: {type(e).__name__}") from e
    killed, why = kill.is_killed(policy=pol, state=gctx.ledger_state, kill_file=Path(kf))
    if killed:
        return _block(G, f"DỪNG: {why}")
    return _ok(G)


def g02_mode(a, gctx, phase, live):
    G = GuardId.G02_MODE
    m = gctx.bundle.mode
    if m == Mode.LIVE and getattr(gctx.ctx, "mode", Mode.LIVE) in (Mode.LIVE, None):
        return _ok(G, "LIVE")
    if m == Mode.SHADOW or getattr(gctx.ctx, "mode", None) == Mode.SHADOW:
        return _block(G, "SHADOW")
    return _block(G, f"mode {getattr(m, 'value', m)}")


def _ctx_holds(ctx: Any) -> bool:
    """RunContext: máy giữ khoá (ASA, sản phẩm). Trường mới `holds_claim` (nếu bên gọi đặt) thắng; không có → trường
    cũ `is_runner` (run.py đặt = claims.holds từ 14/11/2026)."""
    v = getattr(ctx, "holds_claim", None)
    if v is None:
        v = getattr(ctx, "is_runner", False)
    return v is True


def g03_runner(a, gctx, phase, live):
    """G03 (D3): chỉ máy đang GIỮ khoá (ASA, sản phẩm) còn hạn trong sổ khoá chung + giữ khoá lượt cục bộ mới ghi.
    Không giữ khoá = chế độ báo cáo (như máy không phải runner trước đây)."""
    G = GuardId.G03_RUNNER
    if phase == Phase.PLAN:
        return _ok(G, "chỉ xét ở pha EXECUTE")
    code = getattr(gctx.bundle, "product", "?")
    if not gctx.runner_ok:
        return _block(G, f"máy này không giữ khoá ASA {code} còn hạn (sổ khoá chung) hoặc chưa giữ khoá lượt — chỉ báo cáo")
    if not _ctx_holds(gctx.ctx) and not getattr(gctx.ctx, "fake_client", False):
        return _block(G, f"lượt không chạy với khoá ASA {code} của máy này (ctx) — chỉ báo cáo")
    return _ok(G, f"máy giữ khoá ASA {code}")


def g04_activation(a, gctx, phase, live):
    G = GuardId.G04_ACTIVATION
    if gctx.bundle.activated is not True:
        return _block(G, "control / người duyệt chưa khớp dòng ACTIVATE (mã khoá — cần KICHHOAT)")
    return _ok(G)


def g05_worktree(a, gctx, phase, live):
    """G05 (D5): file "đường ghi" (mã engine, writer, cấu hình autopilot, control của sản phẩm) đang sửa dở / chưa theo
    dõi → lượt đó CHỈ cho phanh/hoàn/giảm chi chiều DOWN (cùng tập với G10), nêu tên file. Không còn ràng buộc commit
    lúc kích hoạt; docs / dữ liệu / báo cáo không tính (config.write_path_state)."""
    G = GuardId.G05_WORKTREE
    if phase == Phase.PLAN:
        return _ok(G, "chỉ xét ở pha EXECUTE")
    if gctx.worktree_ok:
        return _ok(G)
    files = [str(x) for x in (getattr(gctx, "worktree_dirty", None) or [])]
    what = (", ".join(files[:5]) + (f" (+{len(files) - 5})" if len(files) > 5 else "")) if files else         "không xác định được (git status đọc lỗi)"
    if a.direction == Direction.DOWN and a.rule_id in INTEGRITY_DOWN_RULES:
        return _ok(G, f"file đường ghi đang sửa dở ({what}) nhưng là phanh/hoàn/giảm chi chiều DOWN")
    return _block(G, f"file đường ghi đang sửa dở / chưa commit: {what} — lượt này chỉ giảm/phanh/DUNG")


def g06_product(a, gctx, phase, live):
    G = GuardId.G06_PRODUCT
    b, f = gctx.bundle, gctx.facts
    if not b.adam_id or not b.org_id:
        raise GuardError("bundle thiếu adam_id/org_id")
    if f is None:
        raise GuardError("facts trống")
    if str(f.product) != str(b.product) or str(f.adam_id) != str(b.adam_id) or str(f.org_id) != str(b.org_id):
        return _block(G, "facts không cùng (sản phẩm, org, adamId) với bundle")
    if a.product != b.product:
        return _block(G, f"action thuộc sản phẩm {a.product}, bundle {b.product}")
    if a.op == Op.CREATE and a.entity.kind == EntityKind.CAMPAIGN:
        adam = _pget(_payload(a), ("adamId", "adam_id"))
        if str(adam) != str(b.adam_id):
            return _block(G, f"payload adamId {adam} ≠ adamId sản phẩm")
        return _ok(G, "payload adamId khớp")
    ents = _entities(gctx)
    camp = ents.get(_campaign_key(a.entity))
    if camp is None:
        if a.op == Op.CREATE and _group_creates(a, gctx, EntityKind.CAMPAIGN):
            return _ok(G, "camp cha do chính nhóm này tạo")
        if a.op == Op.SET and a.group_id and _group_creates(a, gctx, EntityKind.CAMPAIGN):
            return _group_created_live(G, phase, live, adam=b.adam_id)
        return _block(G, "không thấy camp trong facts")
    if str(camp.adam_id) != str(b.adam_id):
        return _block(G, f"camp thuộc adamId {camp.adam_id}, không phải sản phẩm")
    if phase == Phase.PLAN:
        return _ok(G, "facts khớp; live chờ pha EXECUTE")
    if a.op == Op.SET and live is None:
        return _block(G, "pha EXECUTE thiếu live")
    if live is not None:
        if live.adam_id is not None and str(live.adam_id) != str(b.adam_id):
            return _block(G, f"live adamId {live.adam_id} ≠ adamId sản phẩm")
        if live.ref.kind == EntityKind.CAMPAIGN and live.adam_id is None:
            return _block(G, "live camp thiếu adamId")
    return _ok(G)


def g07_allowlist(a, gctx, phase, live):
    G = GuardId.G07_ALLOWLIST
    ctrl = gctx.bundle.control or {}
    scope = ctrl.get("scope") or {}
    market = _market(a, gctx)
    if a.op == Op.CREATE and a.entity.kind == EntityKind.CAMPAIGN:
        allowed_m = list(ctrl.get("new_campaign_markets") or scope.get("markets") or [])
        try:                    # SPEC v3: thị trường opt-in dựng khuôn (structure.markets ⊆ phạm vi quản, load_control)
            from asa_autopilot import config as _CFG
            allowed_m += [m for m in _CFG.structure_markets(ctrl) if m not in allowed_m]
        except Exception as e:  # noqa: BLE001
            raise GuardError(f"control.structure không đọc được: {e}") from e
        if not allowed_m:
            raise GuardError("control thiếu new_campaign_markets/scope.markets")
        if market not in allowed_m:
            return _block(G, f"thị trường {market} ngoài new_campaign_markets")
        return _ok(G, "thị trường camp mới trong phạm vi")
    cid = str(a.entity.campaign_id)
    ids = [str(x) for x in scope.get("campaign_ids") or []]
    if ids and cid not in ids and not (a.op == Op.CREATE and _group_creates(a, gctx, EntityKind.CAMPAIGN)):
        return _block(G, f"camp {cid} ngoài scope.campaign_ids")
    if cid in [str(x) for x in scope.get("exclude_campaign_ids") or []]:
        return _block(G, f"camp {cid} nằm trong exclude_campaign_ids")
    markets = list(scope.get("markets") or [])
    if not markets:
        import registry
        markets = list(registry.project(gctx.bundle.product).get("markets") or [])
    if not markets:
        raise GuardError("không xác định được thị trường được quản")
    if market not in markets:
        return _block(G, f"thị trường {market} ngoài phạm vi quản")
    sib = gctx.siblings
    if sib is None:
        raise GuardError("bảng app anh em (siblings) trống")
    if len(sib) and "campaign_id" in sib.columns and cid in set(sib["campaign_id"].astype(str)):
        return _block(G, f"camp {cid} thuộc app khác cùng org")
    if a.rule_id not in M.ROLLBACK_RULES and a.rule_id != RuleId.MANUAL_ORDER:
        # Camp chưa phân loại (chủ sở hữu chốt 11/11/2026, thay luật 07/11 "vẫn được phanh"): máy KHÔNG đụng —
        # không tăng, không giảm, không dừng, không đổi khung. Hai nguồn: ô của lệnh và loại camp trong facts; một
        # trong hai UNKNOWN ⇒ BLOCK. Miễn: luật hoàn lệnh cũ của chính máy (trả về mức trước lệnh) + lệnh người.
        # Gộp với SPEC v3 §C.5 / ASA-4: lối "tăng ở camp UNKNOWN thành NEEDS_APPROVAL (LEADER) thì cho qua" KHÔNG còn —
        # duyệt một đề xuất của máy không phải lệnh người; muốn máy quản thì khai loại (control.campaigns[] /
        # campaign_types). Camp khai `mixed` / A17 vẫn đi LEADER (structure.post_classify + G32).
        es = _entities(gctx).get(_campaign_key(a.entity))
        if M.CampaignType.UNKNOWN in (_camp_ctype(a, gctx), getattr(es, "ctype", None)):
            return _block(G, f"camp {cid} chưa phân loại loại camp (UNKNOWN) — máy không đụng (không tăng, không giảm, "
                             "không dừng); chỉ hoàn lệnh cũ của chính máy")
    return _ok(G)


def _camp_ctype(a: Action, gctx: GuardContext) -> Optional[M.CampaignType]:
    if a.cell and "|" in a.cell:
        try:
            return M.CellKey.parse(a.cell).ctype
        except (ValueError, KeyError):
            return M.CampaignType.UNKNOWN
    es = _entities(gctx).get(_campaign_key(a.entity))
    if es is not None:
        return es.ctype
    if a.op == Op.CREATE and _group_creates(a, gctx, EntityKind.CAMPAIGN):
        return None                                   # camp mới trong cùng nhóm: loại lấy từ payload (G07 ở trên)
    return M.CampaignType.UNKNOWN


def g08_currency(a, gctx, phase, live):
    G = GuardId.G08_CURRENCY
    cur = gctx.bundle.currency
    ctrl_cur = (gctx.bundle.control or {}).get("currency")
    if not cur:
        raise GuardError("bundle thiếu currency")
    if ctrl_cur and ctrl_cur != cur:
        return _block(G, f"control {ctrl_cur} ≠ bundle {cur}")
    if gctx.facts is None or gctx.facts.currency != cur:
        return _block(G, f"facts {getattr(gctx.facts, 'currency', None)} ≠ {cur}")
    camp = _entities(gctx).get(_campaign_key(a.entity))
    if camp is not None and camp.currency and camp.currency != cur:
        return _block(G, f"camp tính bằng {camp.currency} ≠ {cur}")
    pc = _payload(a)
    for k in PAYLOAD_MONEY_KEYS:
        v = pc.get(k)
        if isinstance(v, dict) and v.get("currency") and v["currency"] != cur:
            return _block(G, f"payload {k} bằng {v['currency']} ≠ {cur}")
    if phase == Phase.PLAN:
        return _ok(G, "facts khớp; live chờ pha EXECUTE")
    if a.op == Op.SET and live is None:
        return _block(G, "pha EXECUTE thiếu live")
    if live is not None:
        if live.currency and live.currency != cur:
            return _block(G, f"live tính bằng {live.currency} ≠ {cur}")
        if live.ref.kind == EntityKind.CAMPAIGN and a.field in M.MONEY_FIELDS and not live.currency:
            return _block(G, "live camp thiếu currency")
    return _ok(G)


def _group_creates(a: Action, gctx: GuardContext, kind: EntityKind) -> bool:
    """Thực thể cha `kind` do một action trước trong cùng nhóm nguyên tử tạo (kế hoạch hôm nay hoặc sổ)."""
    if not a.group_id:
        return False
    for x in gctx.plan_actions or []:
        if (x is not a and x.group_id == a.group_id and x.group_seq < a.group_seq and x.op == Op.CREATE
                and x.entity.kind == kind):
            return True
    try:
        acts = _ledger_actions(gctx)
    except GuardError:
        return False
    for d in acts.values():
        if (isinstance(d, dict) and d.get("group_id") == a.group_id and int(d.get("group_seq") or 0) < a.group_seq
                and str(d.get("op")) in ("CREATE", "Op.CREATE")
                and str((d.get("entity") or {}).get("kind")) == kind.value):
            return True
    return False


def _group_created_self(a: Action, gctx: GuardContext) -> bool:
    """SET trên CHÍNH thực thể mà một bước trước của nhóm nguyên tử này tạo (S5: tạo camp/ad group PAUSED → đọc lại →
    bật ở bước sau). Thực thể chưa có trong snapshot hôm nay — kiểm bằng live ở pha EXECUTE."""
    return a.op == Op.SET and bool(a.group_id) and _group_creates(a, gctx, a.entity.kind)


def _group_created_live(G, phase, live, *, adam: Optional[str] = None):
    if phase == Phase.PLAN:
        return _ok(G, "thực thể do chính nhóm nguyên tử này tạo ở bước trước — kiểm live ở pha EXECUTE")
    if live is None or live.deleted:
        return _block(G, "pha EXECUTE: thực thể nhóm vừa tạo không đọc lại được")
    if live.status is not None and _norm_status(live.status) not in ALLOWED_STATUS:
        return _block(G, f"live ở trạng thái lạ {live.status!r}")
    if adam is not None and live.ref.kind == EntityKind.CAMPAIGN and str(live.adam_id) != str(adam):
        return _block(G, f"live adamId {live.adam_id} ≠ adamId sản phẩm")
    return _ok(G, "thực thể nhóm vừa tạo: live khớp")


def g09_entity_state(a, gctx, phase, live):
    G = GuardId.G09_ENTITY_STATE
    ents = _entities(gctx)
    ref = a.entity
    if a.op == Op.CREATE:
        if ref.kind == EntityKind.CAMPAIGN:
            return _na(G, "tạo camp mới")
        camp = ents.get(_campaign_key(ref))
        if camp is None:
            if not _group_creates(a, gctx, EntityKind.CAMPAIGN):
                return _block(G, "camp cha không tồn tại")
        elif camp.deleted:
            return _block(G, "camp cha đã bị xoá")
        if ref.kind in (EntityKind.KEYWORD, EntityKind.AD) or (ref.kind == EntityKind.NEGATIVE and ref.adgroup_id):
            agk = _adgroup_key(ref)
            if agk is None:
                return _block(G, "thiếu adgroup_id cho thực thể con")
            ag = ents.get(agk)
            if ag is None and not _group_creates(a, gctx, EntityKind.ADGROUP):
                return _block(G, "ad group cha không tồn tại")
            if ag is not None and ag.deleted:
                return _block(G, "ad group cha đã bị xoá")
        if ref.kind in (EntityKind.KEYWORD, EntityKind.NEGATIVE):
            text = _action_text(a, gctx)
            mt = str(ref.match_type or _pget(_payload(a), ("matchType", "match_type")) or "").upper()
            for st in ents.values():
                r = st.ref
                if (r.kind == ref.kind and r.campaign_id == ref.campaign_id and r.adgroup_id == ref.adgroup_id
                        and not st.deleted and _norm_text(r.text or st.name) == text
                        and str(r.match_type or "").upper() == mt):
                    return _block(G, f"đã có {ref.kind.value} '{text}' {mt}")
        return _ok(G, "thực thể cha tồn tại")
    st = ents.get(_ekey(a))
    if st is None and _group_created_self(a, gctx):
        return _group_created_live(G, phase, live)
    if st is None:
        return _block(G, "thực thể không có trong snapshot hôm nay")
    if st.deleted:
        return _block(G, "thực thể đã bị xoá")
    camp = ents.get(_campaign_key(ref))
    if camp is None or camp.deleted:
        return _block(G, "camp không tồn tại hoặc đã bị xoá")
    if _norm_status(camp.status) not in ALLOWED_STATUS:
        return _block(G, f"camp ở trạng thái lạ {camp.status!r}")
    agk = _adgroup_key(ref)
    if agk and ref.kind != EntityKind.ADGROUP:
        ag = ents.get(agk)
        if ag is None or ag.deleted:
            return _block(G, "ad group không tồn tại hoặc đã bị xoá")
    if phase == Phase.PLAN:
        return _ok(G, "snapshot OK; live chờ pha EXECUTE")
    if live is None:
        return _block(G, "pha EXECUTE thiếu live (thực thể biến mất?)")
    if live.deleted:
        return _block(G, "live: thực thể đã bị xoá")
    if live.ref.key() != _ekey(a):
        return _block(G, f"live là {live.ref.key()}, không phải {_ekey(a)}")
    if live.status is not None and _norm_status(live.status) not in ALLOWED_STATUS:
        return _block(G, f"live ở trạng thái lạ {live.status!r}")
    return _ok(G)


def g10_integrity(a, gctx, phase, live):
    G = GuardId.G10_INTEGRITY
    if gctx.facts is None:
        raise GuardError("facts trống")
    if gctx.facts.integrity_ok:
        return _ok(G)
    bad = [k for k, v in (gctx.facts.integrity or {}).items() if k != "_ok" and isinstance(v, dict) and not v.get("ok")]
    if a.direction == Direction.DOWN and a.rule_id in INTEGRITY_DOWN_RULES:
        return _ok(G, f"cổng toàn vẹn trượt ({', '.join(bad) or '?'}) nhưng là phanh/hoàn/giảm chi chiều DOWN")
    return _block(G, f"cổng toàn vẹn trượt ({', '.join(bad) or '?'}) — chỉ cho phanh/giảm chi chiều DOWN")


def g11_hold(a, gctx, phase, live):
    G = GuardId.G11_HOLD
    tok = M.HOLD_TOKEN.lower()
    ents = _entities(gctx)
    ref = a.entity
    keys = [_campaign_key(ref), _adgroup_key(ref), _ekey(a)]
    holds = {str(h) for h in (gctx.bundle.control or {}).get("hold") or []}
    for k in keys:
        if k and k in holds:
            return _block(G, f"control.hold chứa {k}")
    names = [(k, ents.get(k).name if k and ents.get(k) is not None else "") for k in keys]
    if live is not None:
        names.append(("live", live.name))
    pn = _pget(_payload(a), ("name",))
    if pn:
        names.append(("payload", pn))
    for k, n in names:
        if n and tok in str(n).lower():
            return _block(G, f"tên {k} có '{M.HOLD_TOKEN}'")
    return _ok(G)


def _human_edits(gctx: GuardContext) -> list[dict]:
    st = gctx.ledger_state
    if st is None:
        raise GuardError("ledger_state trống")
    out = [dict(h) for h in getattr(st, "human_edits") or []]
    ch = getattr(gctx.facts, "changes", None)
    if ch is not None and len(ch):
        need = {"entity_key", "is_bot", "ts", "field"}
        if not need <= set(ch.columns):
            raise GuardError(f"facts.changes thiếu cột {sorted(need - set(ch.columns))}")
        for row in ch[~ch["is_bot"].astype(bool)].to_dict("records"):
            out.append({"entity_key": row.get("entity_key"), "field": row.get("field"), "ts": row.get("ts"),
                        "old": row.get("old_value"), "new": row.get("new_value")})
    return out


def _edit_field(v: Any) -> Optional[str]:
    if v is None or (isinstance(v, float) and math.isnan(v)) or v == "":
        return None
    s = v.value if isinstance(v, Field) else str(v)
    return APPLE_FIELD.get(s.replace(".", "").replace("_", "").lower(), APPLE_FIELD.get(s.lower(), s.lower()))


def g12_human(a, gctx, phase, live):
    G = GuardId.G12_HUMAN
    now = _now(gctx)
    same = _num(_pol(gctx, "human_freeze_days.same_lever"), "same_lever")
    other = _num(_pol(gctx, "human_freeze_days.other_lever"), "other_lever")
    revert_win = _num(gctx.bundle.p("rules.oscillation.avoid_reverted_level_days", 28), "avoid_reverted_level_days")
    ek = _ekey(a)
    ancestors = {k for k in (_campaign_key(a.entity), _adgroup_key(a.entity)) if k and k != ek}
    fv = a.field.value
    for h in _human_edits(gctx):
        hk = str(h.get("entity_key") or "")
        ts = _dt(h.get("ts"))
        if ts is None:
            raise GuardError("dòng người sửa thiếu thời điểm")
        age = (now - ts).total_seconds() / 86400.0
        hf = _edit_field(h.get("field"))
        if hk == ek:
            if hf is None or hf == fv:
                if age < same:
                    return _block(G, f"người sửa {fv} {age:.1f} ngày trước (đóng băng {same:g} ngày)")
                if (a.op == Op.SET and age < max(revert_win, same) and h.get("old") is not None
                        and _same_value(h.get("old"), a.after)):
                    return _block(G, f"không sửa ngược người: đặt lại {a.after} = giá trị trước khi người sửa")
            elif age < other:
                return _block(G, f"người sửa {hf} {age:.1f} ngày trước (đòn khác, đóng băng {other:g} ngày)")
        elif hk in ancestors and age < other:
            return _block(G, f"người sửa thực thể cha {hk} {age:.1f} ngày trước (đóng băng {other:g} ngày)")
    return _ok(G)


def g13_cooldown(a, gctx, phase, live):
    G = GuardId.G13_COOLDOWN
    if a.op == Op.CREATE:
        return _na(G, "tạo mới")
    if a.field == Field.END_TIME:
        return _na(G, "hạn phía nền tảng — writer kiểm trần test / số ngày")
    if a.rule_id in URGENT_RULES:
        return _ok(G, "phanh khẩn/hoàn được miễn cooldown")
    days = _num(_pol(gctx, f"cooldown_days.{a.field.value}"), f"cooldown_days.{a.field.value}")
    after_rb = _num(_pol(gctx, "cooldown_days.after_rollback"), "cooldown_days.after_rollback")
    hist = _executed_history(gctx, _ekey(a), a.field)
    if not hist:
        return _ok(G)
    ts, d = hist[-1]
    rolled = bool(d.get("rolled_back_by")) or _la_rule(d) in {r.value for r in M.ROLLBACK_RULES}
    need = max(days, after_rb) if rolled else days
    age = (_now(gctx) - ts).total_seconds() / 86400.0
    if a.field == Field.DAILY_BUDGET and (a.evidence or {}).get("budget_v3"):
        # SPEC v3 §B.3.6 / §B.4: lệnh ngân sách v3 đi theo nhịp thang 3 / 7 ngày (policy.budget_v3 đã kiểm), không theo
        # cooldown 7 ngày; cooldown sau MỌI lần hoàn trong after_rollback ngày vẫn áp (bàn giao A4 → Z)
        now = _now(gctx)
        for hts, hd in hist:
            if ((bool(hd.get("rolled_back_by")) or _la_rule(hd) in {r.value for r in M.ROLLBACK_RULES})
                    and (now - hts).total_seconds() / 86400.0 < after_rb):
                return _block(G, f"bot hoàn {a.field.value} {(now - hts).total_seconds() / 86400.0:.1f} ngày trước "
                                 f"(cooldown sau hoàn {after_rb:g} ngày)")
        return _ok(G, "bước thang ngân sách v3 — nhịp 3 / 7 ngày ở policy")
    if age < need:
        return _block(G, f"bot đổi {a.field.value} {age:.1f} ngày trước (cooldown {need:g} ngày)")
    return _ok(G)


def _policy_step(a: Action, gctx: GuardContext, hard: float) -> float:
    if a.rule_id in M.ROLLBACK_RULES or a.rule_id in URGENT_RULES or a.rule_id in (RuleId.MANUAL_ORDER, RuleId.SELFCHECK):
        return hard
    f = a.field
    if a.direction == Direction.DOWN:
        if f in BID_FIELDS:
            tiers = _pol(gctx, "rules.R4_headroom.tiers")
            vals = [abs(_num(_pol(gctx, "rules.R3_repair.hard_step"), "R3.hard_step")),
                    abs(_num(_pol(gctx, "rules.R3_repair.step"), "R3.step")),
                    abs(_num(_pol(gctx, "rules.R6_squeeze.step"), "R6.step")),
                    abs(_num(_pol(gctx, "rules.R7_pacing.cut_step"), "R7.cut_step"))]
            vals += [abs(_num(t[1], "R4.tier")) for t in tiers]
            return max(vals)
        if f == Field.CPA_GOAL:
            return abs(_num(_pol(gctx, "rules.R3_repair.hard_step"), "R3.hard_step"))
        if f == Field.DAILY_BUDGET:
            return abs(_num(_pol(gctx, "rules.R7_pacing.cut_step"), "R7.cut_step"))
    else:
        if f in BID_FIELDS or f == Field.CPA_GOAL:
            return abs(_num(_pol(gctx, "rules.R5_scale.bid_step"), "R5.bid_step"))
        if f == Field.DAILY_BUDGET:
            # SPEC v3 §B.4: G14 nới — AUTO ≤ bước mạnh (20%); lệnh ĐÃ là NEEDS_APPROVAL (đề xuất > 20%) ≤ trần cứng
            # writer (50%) — người duyệt quyết, writer vẫn chặn trên 50%
            if a.cls == ActionClass.NEEDS_APPROVAL:
                return hard
            strong = gctx.bundle.p("rules.R5_scale.budget_step_strong", None)
            if strong is not None:
                return abs(_num(strong, "R5.budget_step_strong"))
            return abs(_num(_pol(gctx, "rules.R5_scale.budget_step"), "R5.budget_step"))
    raise GuardError(f"không có trần bước policy cho {f.value}")


def g14_step_cap(a, gctx, phase, live):
    G = GuardId.G14_STEP_CAP
    if a.op != Op.SET or a.field not in M.MONEY_FIELDS:
        return _na(G, "không phải đổi số tiền")
    hard = _hard()
    hard_step = {Field.BID: hard["HARD_BID_STEP"], Field.DEFAULT_BID: hard["HARD_BID_STEP"],
                 Field.CPA_GOAL: hard["HARD_CPA_STEP"], Field.DAILY_BUDGET: hard["HARD_BUDGET_STEP"]}[a.field]
    before = _num(a.before, "before")
    after = _num(a.after, "after")
    if before <= 0:
        return _block(G, "before ≤ 0 — không tính được bước")
    step = (after - before) / before
    if a.step_pct is not None and abs(_num(a.step_pct, "step_pct") - step) > 0.001:
        return _block(G, f"step_pct {a.step_pct} lệch bước thực {step:+.4f} (lỗi đơn vị?)")
    if (step > EPS and a.direction == Direction.DOWN) or (step < -EPS and a.direction == Direction.UP):
        return _block(G, f"chiều {a.direction.value} trái dấu bước {step:+.2%}")
    cap = min(_policy_step(a, gctx, hard_step), hard_step)
    if abs(step) > cap + 1e-6:
        return _block(G, f"bước {step:+.2%} vượt trần {cap:.0%} (policy ≤ trần cứng {hard_step:.0%})")
    return _ok(G, f"bước {step:+.2%} ≤ {cap:.0%}")


def g15_abs_cap(a, gctx, phase, live):
    G = GuardId.G15_ABS_CAP
    pc = _payload(a)
    money: list[tuple[Field, float]] = []
    if a.op == Op.SET and a.field in M.MONEY_FIELDS:
        money.append((a.field, _num(a.after, "after")))
    elif a.op == Op.CREATE:
        for f, names in ((Field.BID, ("bidAmount", "bid")), (Field.DEFAULT_BID, ("defaultBidAmount", "default_bid")),
                         (Field.CPA_GOAL, ("cpaGoal", "cpa_goal")),
                         (Field.DAILY_BUDGET, ("dailyBudgetAmount", "daily_budget"))):
            v = _pget(pc, names)
            if v is not None:
                money.append((f, _num(v, names[0])))
    if (not money and a.op == Op.SET and a.field == Field.STATUS and a.entity.kind == EntityKind.CAMPAIGN
            and _norm_status(a.after) == "ENABLED" and _norm_status(a.before) != "ENABLED"):
        # BẬT camp đang tạm dừng = thêm cả ngân sách ngày của nó vào Σ ngân sách ngày (A4) — kiểm như tăng ngân sách
        src = live if live is not None else _entities(gctx).get(_campaign_key(a.entity))
        bud = getattr(src, "daily_budget", None) if src is not None else None
        if bud is None and a.group_id:      # camp vừa tạo trong cùng nhóm nguyên tử (S5): ngân sách lấy từ payload tạo
            for x in gctx.plan_actions or []:
                if x.group_id == a.group_id and x.op == Op.CREATE and x.entity.kind == EntityKind.CAMPAIGN:
                    bud = _pget(_payload(x), ("dailyBudgetAmount", "daily_budget"))
                    break
        if not _is_number(bud):
            raise GuardError(f"bật camp {a.entity.campaign_id}: không đọc được ngân sách ngày")
        if gctx.alloc is None:
            raise GuardError("allocation trống")
        r = _budget_cap(a, gctx, _num(bud, "daily_budget"), _hard(), enabling=True)
        return _block(G, f"bật camp: {r}") if r else _ok(G, f"bật camp: Σ ngân sách ngày (+{float(bud):.2f}) trong trần")
    if not money:
        return _na(G, "không có số tiền")
    hard = _hard()
    market = _market(a, gctx)
    kpi = _kpi_market(gctx, market)
    cap_x = _num(_pol(gctx, "allocation.cell_kpi_cap_x_kpi"), "cell_kpi_cap_x_kpi")
    al = gctx.alloc
    if al is None:
        raise GuardError("allocation trống")
    notes = []
    for f, val in money:
        if f in BID_FIELDS or f == Field.CPA_GOAL:
            x = hard["HARD_CPA_MAX_X_KPI"] if f == Field.CPA_GOAL else hard["HARD_BID_MAX_X_KPI"]
            ck = (al.cell_kpi or {}).get(a.cell) if a.cell else None
            if (not _is_number(ck) or float(ck) <= 0) and (a.op == Op.CREATE or _group_created_self(a, gctx)) \
                    and a.cell and _is_number(kpi) and float(kpi) > 0:
                ck = float(kpi)          # ô MỚI (camp/ad group vừa tạo): chưa có KPI ô → KPI thị trường (như allocate)
            if not _is_number(ck) or float(ck) <= 0:
                unk = " (camp chưa phân loại — ô UNKNOWN không có KPI ô)" \
                    if _camp_ctype(a, gctx) == M.CampaignType.UNKNOWN else ""
                return _block(G, f"thiếu KPI ô {a.cell}{unk}")
            lim = min(x * float(ck), x * kpi * cap_x)
            if val > lim + EPS:
                cur = a.before if a.op == Op.SET else None
                if a.direction == Direction.DOWN and _is_number(cur) and val < float(cur) - EPS:
                    # chỉ GIẢM từ mức đang trên trần: luôn cho phép (writer cũng cho) — phanh không bị kẹt
                    notes.append(f"{f.value} giảm {float(cur):.2f} → {val:.2f} (vẫn trên trần {lim:.2f})")
                    continue
                return _block(G, f"{f.value} {val:.2f} > trần {lim:.2f} ({x:g} × KPI ô {float(ck):.2f})")
            floor = (getattr(gctx.memory, "bid_floor", None) or {}).get(_ekey(a)) if gctx.memory is not None else None
            if (f in BID_FIELDS and a.direction == Direction.DOWN and not _is_brake(a) and _is_number(floor)
                    and val < float(floor) - EPS):
                return _block(G, f"bid {val:.2f} dưới sàn đã học {float(floor):.2f}")
            notes.append(f"{f.value} ≤ {lim:.2f}")
        elif f == Field.DAILY_BUDGET:
            if a.direction == Direction.DOWN:
                notes.append("ngân sách giảm")
                continue
            r = _budget_cap(a, gctx, val, hard)
            if r:
                return _block(G, r)
            notes.append("Σ ngân sách ngày trong trần")
    return _ok(G, "; ".join(notes))


def _group_budget_cut(a: Action, gctx: GuardContext) -> float:
    """Σ phần HẠ ngân sách ngày (before − after) của các bước SET daily_budget chiều DOWN TRƯỚC `a` trong cùng nhóm
    nguyên tử — ngân sách DI TRÚ (S10 / dựng khuôn có keyword di trú: hạ gốc → đọc lại khớp → bật camp mới bằng đúng
    phần đã hạ, SPEC v3 §C.4.2 mục 1). Nhóm chạy tuần tự: bước bật chỉ chạy khi bước hạ đã EXECUTED (đọc lại khớp)."""
    if not a.group_id:
        return 0.0
    cut = 0.0
    for x in gctx.plan_actions or []:
        if (x is a or x.group_id != a.group_id or x.group_seq >= a.group_seq or x.op != Op.SET
                or x.field != Field.DAILY_BUDGET or x.direction != Direction.DOWN):
            continue
        if _is_number(x.before) and _is_number(x.after):
            cut += max(0.0, float(x.before) - float(x.after))
    return cut


def _budget_cap(a: Action, gctx: GuardContext, val: float, hard: dict, enabling: bool = False) -> str:
    al = gctx.alloc
    ents = _entities(gctx)
    budget_m = _num(al.budget_month, "budget_month")
    cut = _group_budget_cut(a, gctx)
    if a.op == Op.CREATE:
        pct = _num(_pol(gctx, "structure.new_campaign.start_daily_budget_pct_month"), "start_daily_budget_pct_month")
        if val > pct * budget_m + EPS and val > cut + MONEY_EPS:
            return f"ngân sách ngày khởi điểm {val:.2f} > {pct:.0%} ngân sách tháng"
    own = _campaign_key(a.entity) if a.op == Op.SET else None
    camps = [s for s in ents.values() if s.ref.kind == EntityKind.CAMPAIGN and not s.deleted
             and _norm_status(s.status) == "ENABLED" and s.ref.key() != own]
    for s in camps:
        if not _is_number(s.daily_budget):
            raise GuardError(f"camp {s.ref.campaign_id} thiếu ngân sách ngày")
    total = sum(float(s.daily_budget) for s in camps) + val - cut
    allowed = max(_num(al.auto_ceiling_pct, "auto_ceiling_pct"), _approval(a, gctx)[0] or 0.0)
    allowed = min(allowed, hard["HARD_MONTH_CEILING"])
    month_day = _local(gctx).date()
    lim = hard["HARD_MONTH_CEILING"] * allowed * budget_m / _days_in_month(month_day)
    if total > lim + EPS:
        return f"Σ ngân sách ngày {total:.2f} > {lim:.2f} ({hard['HARD_MONTH_CEILING']:g} × trần tháng/ngày)"
    cap = (al.cell_daily_cap or {}).get(a.cell) if a.cell else None
    if cap is None:
        if a.op == Op.CREATE or enabling:
            return ""                     # ô chưa có lịch sử chi (camp mới): Σ toàn sản phẩm ở trên đã kiểm
        return f"thiếu trần ngân sách ngày của ô {a.cell}"
    in_cell = [s for s in camps if s.market and a.cell and M.CellKey(s.market, s.ctype).key() == a.cell]
    cell_total = sum(float(s.daily_budget) for s in in_cell) + val
    if cell_total > _num(cap, "cell_daily_cap") + EPS:
        return f"Σ ngân sách ngày ô {a.cell} {cell_total:.2f} > trần ô {float(cap):.2f}"
    return ""


def _struct_kind(a: Action) -> Optional[tuple[str, str, bool]]:
    """(nhãn, dotted policy, theo tuần?) — hạn mức đổi khung."""
    r = a.rule_id
    if r == RuleId.S1_HARVEST:
        if a.entity.kind == EntityKind.ADGROUP:
            return "harvest-adgroup", "structure.harvest.max_new_adgroups_per_day", False
        if a.entity.kind == EntityKind.NEGATIVE:
            return None                      # vế negative của cặp harvest — đếm theo vế keyword
        return "harvest", "structure.harvest.max_per_day", False
    if r == RuleId.S5_NEW_CAMPAIGN and not (a.op == Op.CREATE and a.entity.kind == EntityKind.CAMPAIGN):
        return None                          # hạn mức đếm CAMP mới; ad group/từ khoá/bật trong cùng nhóm không tính
    # SPEC v3 §C.4.3 — hạn mức riêng của S10 (KHÔNG chung trần S5), S11, S12; S8 đếm ad group tạo (cả nhóm là một việc)
    if r == RuleId.S10_SPLIT:
        if a.op == Op.CREATE and a.entity.kind == EntityKind.CAMPAIGN:
            return "split-campaign", "structure.split.max_campaigns_week", True
        if a.op == Op.CREATE and a.entity.kind == EntityKind.KEYWORD:
            return "split-keyword", "structure.split.max_keywords_day", False
        return None
    if r == RuleId.S8_AUDIENCE and not (a.op == Op.CREATE and a.entity.kind == EntityKind.ADGROUP):
        return None
    if r in M.TEST_RULES:
        return None                          # test: trần ở G33 (testing_asa.fund_check)
    table = {RuleId.S2_NEGATIVE: ("negative", "structure.negative.max_per_day", False),
             RuleId.S11_CROSS_NEG: ("cross_negative", "structure.cross_negative.max_per_day", False),
             RuleId.S12_DEDUPE: ("dedupe", "structure.dedupe.max_per_day", False),
             RuleId.S3_MATCH_TYPE: ("match_type", "structure.match_type.max_per_day", False),
             RuleId.S4_SEARCH_MATCH: ("search_match", "structure.search_match.max_per_day", False),
             RuleId.S5_NEW_CAMPAIGN: ("new_campaign", "structure.new_campaign.max_per_week", True),
             RuleId.S6_PAUSE_LOSER: ("pause_loser", "structure.pause_loser.max_per_day", False),
             RuleId.S7_CPP: ("cpp", "structure.cpp.max_per_day", False),
             RuleId.S8_AUDIENCE: ("audience", "structure.audience.max_per_week", True)}
    return table.get(r)


def _struct_label_of(rule: str, kind: str, op: str) -> Optional[str]:
    try:
        x = Action("", "", RuleId(rule), EntityRef(EntityKind(kind), ""), Field.EXISTENCE,
                   Op(op) if op in ("SET", "CREATE") else Op.SET, None, None, Direction.NONE, None)
    except ValueError:
        return None
    sk = _struct_kind(x)
    return sk[0] if sk else None


def g16_rate(a, gctx, phase, live):
    G = GuardId.G16_RATE
    tc = gctx.today_counts
    if not isinstance(tc, dict):
        raise GuardError("today_counts trống")
    # Pha EXECUTE: executor đã cộng từng lệnh ĐÃ ÁP vào today_counts/org_count (_bump_counts) — cộng thêm danh sách
    # "đã qua guard lúc lập kế hoạch" sẽ đếm trùng (lỗi thấy trên số thật 07/11/2026: 36 lệnh bị đếm thành 40+).
    passed = _passed_before(a, gctx) if phase == Phase.PLAN else []
    ek = _ekey(a)
    # 1) ≤ N lệnh / thực thể / ngày (hoàn được miễn để luôn trả được giá trị cũ)
    if a.rule_id not in M.ROLLBACK_RULES and not _group_created_self(a, gctx):
        # (bật thực thể mà chính nhóm nguyên tử vừa tạo PAUSED không tính là "đổi lần hai" — cùng một việc tạo-rồi-bật)
        per = _num(_pol(gctx, "rate.max_changes_per_entity_day"), "max_changes_per_entity_day")
        n = int((tc.get("by_entity") or {}).get(ek, 0)) + sum(1 for x in passed if _ekey(x) == ek)
        if n + 1 > per:
            return _block(G, f"thực thể đã đổi {n} lần hôm nay (≤ {per:g}/ngày)")
    # 2) ≤ N lệnh số / sản phẩm / ngày
    numeric = a.op == Op.SET and a.field in M.MONEY_FIELDS and a.rule_id not in M.STRUCTURE_RULES
    if numeric and a.rule_id not in URGENT_RULES:
        lim = _num(_pol(gctx, "rate.max_numeric_per_product_day"), "max_numeric_per_product_day")
        n = int(tc.get("numeric", 0)) + sum(1 for x in passed if x.op == Op.SET and x.field in M.MONEY_FIELDS
                                             and x.rule_id not in M.STRUCTURE_RULES)
        if n + 1 > lim:
            return _block(G, f"đã {n} lệnh số hôm nay (≤ {lim:g})")
    # 3) hạn mức đổi khung
    sk = _struct_kind(a) if a.rule_id in M.STRUCTURE_RULES else None
    if sk:
        label, dotted, weekly = sk
        lim = _num(_pol(gctx, dotted), dotted)
        now = _now(gctx)
        today = _local(gctx).date()
        n = 0
        for d in _ledger_actions(gctx).values():
            if not isinstance(d, dict):
                continue
            ts = _dt(d.get("executed_at"))
            if ts is None:
                continue
            if weekly:
                if (now - ts) >= timedelta(days=7):
                    continue
            elif _local(gctx, ts).date() != today:
                continue
            if _struct_label_of(_la_rule(d), str((d.get("entity") or {}).get("kind")), str(d.get("op"))) == label:
                n += 1
        n += sum(1 for x in passed if (_struct_kind(x) or (None,))[0] == label)
        if n + 1 > lim:
            return _block(G, f"hạn mức {label}: đã {n} (≤ {lim:g}/{'tuần' if weekly else 'ngày'})")
    # 4) ≤ M lệnh / org / ngày, chừa quota cho phanh/hoàn/chiều DOWN
    org_max = _num(_gpol(gctx, "max_writes_per_org_day"), "max_writes_per_org_day")
    reserve = _num(_gpol(gctx, "api_quota_reserve_for_safety"), "api_quota_reserve_for_safety")
    if not _is_number(gctx.org_count):
        raise GuardError("org_count không đọc được")
    safety = a.direction == Direction.DOWN or a.rule_id in BRAKE_RULES
    lim = org_max if safety else org_max - reserve
    n = int(gctx.org_count) + len(passed)
    if n + 1 > lim:
        return _block(G, f"org đã {n} lệnh hôm nay (trần {lim:g}{'' if safety else ', chừa quota cho phanh'})")
    return _ok(G)


def g17_quality(a, gctx, phase, live):
    G = GuardId.G17_QUALITY
    if not _is_up(a):
        return _ok(G, "chiều DOWN")
    market = _market(a, gctx)
    st, detail = _quality_of(gctx, market)
    note = f"chất lượng {market} GREEN"
    if st == QualityState.DATA_MISSING and a.rule_id == RuleId.R5_SCALE and a.field == Field.DAILY_BUDGET \
            and a.direction == Direction.UP and (getattr(a, "evidence", None) or {}).get("budget_v3"):
        # budget BUD-5 — SPEC v3 §B.3.3 qua §B.4 (giả định §I.2): chất lượng MẤT DỮ LIỆU vẫn cho bước ngân sách v3 ≤
        # rules.R5_scale.quality_missing_max_step (mặc định 10%); bước lớn hơn vẫn đòi XANH. Policy siết bằng 0.
        cap = gctx.bundle.p("rules.R5_scale.quality_missing_max_step", None)
        try:
            step = abs(_num(a.after, "after") / _num(a.before, "before") - 1.0)
        except (GuardError, ZeroDivisionError):
            step = math.inf
        if not (_is_number(cap) and float(cap) > 0 and step <= float(cap) + 1e-9):
            return _block(G, f"chất lượng {market} = {st.value} — bước ngân sách {step:.1%} vượt mức cho phép khi mất "
                             f"dữ liệu chất lượng ({float(cap) if _is_number(cap) else 0.0:.0%})")
        note = f"chất lượng {market} {st.value}: bước ngân sách {step:.1%} ≤ {float(cap):.0%} (mất dữ liệu chất lượng)"
    elif st != QualityState.GREEN:
        return _block(G, f"chất lượng {market} = {st.value} — chỉ cho chiều DOWN")
    gap = detail.get("user_ads_gap")
    max_gap = _num(_pol(gctx, "integrity.user_ads_max_gap"), "user_ads_max_gap")
    if _is_number(gap) and abs(float(gap)) > max_gap:
        return _block(G, f"lệch installs ASA ↔ User Ads {float(gap):.1%} > {max_gap:.0%}")
    ua = (getattr(gctx.facts, "integrity", None) or {}).get("user_ads")
    if isinstance(ua, dict) and ua.get("ok") is False:
        return _block(G, f"đối chiếu User Ads trượt: {ua.get('detail', '')}")
    return _ok(G, note)


def g18_cas(a, gctx, phase, live):
    G = GuardId.G18_CAS
    if a.op != Op.SET:
        return _na(G, "tạo mới")
    if phase == Phase.PLAN:
        return _ok(G, "chờ pha EXECUTE")
    if live is None:
        return _block(G, "pha EXECUTE thiếu live")
    cur = live.value(a.field)
    if cur is None and a.before is not None:
        return _block(G, f"live không có {a.field.value}")
    if not _same_value(cur, a.before):
        return _block(G, f"so-và-đặt lệch: live {cur!r} ≠ before {a.before!r}")
    return _ok(G, "live == before")


def _in_hours(hour: int, hours: list) -> bool:
    hs = [int(h) for h in hours]
    if len(hs) == 2 and hs[0] < hs[1]:
        return hs[0] <= hour < hs[1]          # [bắt đầu, kết thúc) theo giờ local org
    return hour in hs


def _seasonal_hit(gctx: GuardContext, market: str, day: date) -> Optional[str]:
    cal = _read_json(_repo_root() / "config" / "seasonal_calendar.json")
    rows = (cal.get("markets") or {}).get(market)
    if rows is None:
        return None
    kinds = gctx.bundle.p("schedule.seasonal_kinds", None)
    max_span = gctx.bundle.p("schedule.seasonal_max_span_days", 7)
    for m in rows:
        if kinds is not None and m.get("loai_moc") not in kinds:
            continue
        stt = str(m.get("trang_thai") or "")
        if not (stt.startswith("đã công bố") or stt.startswith("suy từ quy luật")):
            continue
        try:
            s, e = date.fromisoformat(m["ngay_bat_dau"]), date.fromisoformat(m["ngay_ket_thuc"])
        except Exception as ex:  # noqa: BLE001
            raise GuardError(f"lịch mùa vụ {market} có ngày lỗi") from ex
        if (e - s).days > float(max_span):
            continue
        if s <= day <= e:
            return f"{m.get('ten_moc', '?')} ({s.isoformat()}→{e.isoformat()})"
    return None


def g19_time(a, gctx, phase, live):
    G = GuardId.G19_TIME
    if not _is_up(a):
        return _ok(G, "chiều DOWN")
    hours = _pol(gctx, "schedule.up_hours_local")
    wds = _pol(gctx, "schedule.up_weekdays")
    loc = _local(gctx)
    if loc.weekday() not in [int(w) for w in wds] or not _in_hours(loc.hour, hours):
        return _r(G, GuardOutcome.DEFER, f"ngoài khung giờ tăng chi ({loc:%a %H:%M} giờ org; khung {hours})")
    if gctx.bundle.p("schedule.seasonal_freeze_blocks_up", False):
        hit = _seasonal_hit(gctx, _market(a, gctx), loc.date())
        if hit:
            return _r(G, GuardOutcome.DEFER, f"lịch mùa vụ: {hit}")
    return _ok(G)


def g20_magnitude(a, gctx, phase, live):
    G = GuardId.G20_MAGNITUDE
    if a.op != Op.SET or a.field not in M.MONEY_FIELDS:
        return _na(G, "không phải đổi số tiền")
    before, after = _num(a.before, "before"), _num(a.after, "after")
    if before <= 0 or after <= 0:
        return _block(G, "giá trị ≤ 0")
    ratio = after / before
    if not 0.02 <= ratio <= 50:
        return _block(G, f"độ lớn {ratio:.3g} × giá trị cũ ngoài [0,02; 50] (lỗi đơn vị?)")
    if a.field in BID_FIELDS:
        cpt = _cpt28(a, gctx)
        if cpt is None:
            if _is_up(a):
                return _block(G, "không có CPT 28 ngày để kiểm độ lớn bid")
            return _ok(G, "không có CPT28; chiều DOWN chỉ kiểm tỉ lệ")
        lo = _num(_pol(gctx, "magnitude.bid_min_x_cpt28"), "bid_min_x_cpt28") * cpt
        hi = _num(_pol(gctx, "magnitude.bid_max_x_cpt28"), "bid_max_x_cpt28") * cpt
        if not lo - EPS <= after <= hi + EPS:
            if a.direction == Direction.DOWN and after < before - EPS and after >= lo - EPS:
                # đang GIẢM từ mức trên dải về gần dải: không phải lỗi đơn vị — cho phanh chạy
                return _ok(G, f"bid giảm {before:.2f} → {after:.2f} (trên dải [{lo:.2f}; {hi:.2f}] nhưng đi xuống)")
            return _block(G, f"bid {after:.2f} ngoài [{lo:.2f}; {hi:.2f}] (CPT28 {cpt:.2f})")
        return _ok(G, f"bid trong [{lo:.2f}; {hi:.2f}]")
    if a.field == Field.DAILY_BUDGET:
        avg = _avg_spend7(a, gctx)
        if avg is None:
            if _is_up(a):
                return _block(G, "không có chi TB 7 ngày để kiểm độ lớn ngân sách")
            return _ok(G, "không có chi TB; chiều DOWN chỉ kiểm tỉ lệ")
        lo = _num(_pol(gctx, "magnitude.budget_min_x_avg"), "budget_min_x_avg") * avg
        hi = _num(_pol(gctx, "magnitude.budget_max_x_avg"), "budget_max_x_avg") * avg
        if not lo - EPS <= after <= hi + EPS:
            if a.direction == Direction.DOWN and after < before - EPS and after >= lo - EPS:
                return _ok(G, f"ngân sách giảm {before:.2f} → {after:.2f} (đi xuống về dải)")
            return _block(G, f"ngân sách {after:.2f} ngoài [{lo:.2f}; {hi:.2f}] (chi TB {avg:.2f})")
        return _ok(G)
    return _ok(G, "tỉ lệ hợp lý")


def g21_budget_ceiling(a, gctx, phase, live):
    G = GuardId.G21_BUDGET_CEILING
    hard = _hard()
    delta = _delta(a)
    if _is_brake(a) and delta <= 0:
        return _ok(G, "phanh chiều DOWN (không tăng dự phóng)")
    if a.direction == Direction.UP and delta <= 0:
        return _block(G, "lệnh tăng chi thiếu ước tính Δ spend tháng")
    pct = _proj_after_pct(a, gctx)
    al = gctx.alloc
    hard_pct = min(_num(al.hard_ceiling_pct, "hard_ceiling_pct"), hard["HARD_MONTH_CEILING"])
    if delta <= 0:
        return _ok(G, f"không tăng dự phóng ({pct:.0%})")
    if pct > hard_pct + EPS:
        return _block(G, f"dự phóng tháng {pct:.0%} > trần cứng {hard_pct:.0%}")
    # Trần chung = mức TỰ VƯỢT; mức đã duyệt chỉ áp cho đúng action/nhóm trong phạm vi thư DUYET (_approval)
    allowed = _num(al.auto_ceiling_pct, "auto_ceiling_pct")
    if pct <= allowed + EPS:
        return _ok(G, f"dự phóng {pct:.0%} ≤ mức tự vượt {allowed:.0%}")
    eff, why = _approval(a, gctx)
    if eff is not None and pct <= min(eff, hard_pct) + EPS:
        return _ok(G, f"dự phóng {pct:.0%} ≤ mức đã duyệt {min(eff, hard_pct):.0%}")
    return _block(G, f"dự phóng {pct:.0%} > trần đang được phép {allowed:.0%}"
                     + (f" và mức đã duyệt {eff:.0%}" if eff is not None else f" ({why})"))


def g22_approval(a, gctx, phase, live):
    G = GuardId.G22_APPROVAL
    if a.cls == ActionClass.FORBIDDEN:
        return _block(G, "CẤM")
    if a.cls != ActionClass.NEEDS_APPROVAL:
        return _na(G, "không cần duyệt")
    eff, why = _approval(a, gctx)
    if eff is None:
        return _block(G, f"chờ duyệt: {why}")
    pct = _proj_after_pct(a, gctx)
    if pct > eff + EPS:
        return _block(G, f"chờ duyệt: dự phóng {pct:.0%} > mức duyệt hiệu lực {eff:.0%}")
    ek = _ekey(a)
    same = [x for x in gctx.plan_actions or [] if _ekey(x) == ek and x.field == a.field and x.direction == a.direction]
    if not same:
        return _block(G, "chờ duyệt: kế hoạch hôm nay không còn sinh đúng việc đã duyệt (STALE)")
    return _ok(G, f"đã duyệt tới {eff:.0%}")


def g23_payload(a, gctx, phase, live):
    G = GuardId.G23_PAYLOAD
    ref = a.entity
    if not ref.campaign_id and not (a.op == Op.CREATE and ref.kind == EntityKind.CAMPAIGN):
        return _block(G, "thiếu campaign_id")
    if a.op == Op.SET:
        if a.field == Field.EXISTENCE:
            return _block(G, "SET không dùng trường existence")
        if ref.kind not in FIELD_KINDS.get(a.field, set()):
            return _block(G, f"{a.field.value} không áp cho {ref.kind.value}")
        if ref.kind in (EntityKind.ADGROUP, EntityKind.KEYWORD, EntityKind.AD) and not ref.adgroup_id:
            return _block(G, "thiếu adgroup_id")
        if ref.kind in (EntityKind.KEYWORD, EntityKind.AD, EntityKind.NEGATIVE) and not ref.keyword_id:
            return _block(G, "thiếu id thực thể")
        if a.field == Field.END_TIME:
            if not isinstance(a.after, str) or _dt(a.after) is None:
                return _block(G, f"end_time phải là thời điểm ISO ({a.after!r})")
        elif a.field in M.MONEY_FIELDS:
            if not _is_number(a.after) or _num(a.after, "after") <= 0:
                return _block(G, f"giá trị tiền không hợp lệ {a.after!r}")
        elif a.field == Field.STATUS:
            if not isinstance(a.after, str) or _norm_status(a.after) not in ALLOWED_STATUS:
                return _block(G, f"status {a.after!r} ∉ ENABLED/PAUSED")
        elif a.field == Field.SEARCH_MATCH:
            if not isinstance(a.after, bool):
                return _block(G, f"search_match phải là bool ({a.after!r})")
        if _same_value(a.before, a.after):
            return _block(G, "after = before (không đổi gì)")
    elif a.op == Op.CREATE:
        if a.field != Field.EXISTENCE:
            return _block(G, "CREATE phải dùng trường existence")
        pc = _payload(a)
        if not pc:
            return _block(G, "CREATE thiếu payload")
        for names in CREATE_REQUIRED.get(ref.kind, ()):
            if _pget(pc, names) is None:
                return _block(G, f"payload {ref.kind.value} thiếu '{names[0]}'")
        for k in PAYLOAD_MONEY_KEYS:
            if k in pc and pc[k] is not None and (not _is_number(pc[k]) or _num(pc[k], k) <= 0):
                return _block(G, f"payload {k} không hợp lệ")
        st = _pget(pc, ("status",))
        if st is not None and _norm_status(st) not in ALLOWED_STATUS:
            return _block(G, f"payload status {st!r} ∉ ENABLED/PAUSED")
        if ref.kind == EntityKind.NEGATIVE and str(_pget(pc, ("matchType", "match_type"))).upper() != "EXACT":
            return _block(G, "negative chỉ được Exact")
        if ref.kind in (EntityKind.KEYWORD, EntityKind.AD) and not ref.adgroup_id:
            return _block(G, "thiếu adgroup_id")
    else:
        return _block(G, f"op lạ {a.op!r}")
    if phase == Phase.EXECUTE:
        if a.op == Op.SET and live is None:
            return _block(G, "pha EXECUTE thiếu live")
        ts = gctx.live_fetched_at or (live.modified_at if live is not None else None)
        t = _dt(ts) if ts is not None else None
        if a.op == Op.SET or t is not None:
            if t is None:
                return _block(G, "không rõ thời điểm GET live")
            age = (_now(gctx) - t).total_seconds()
            if age > FRESH_SECONDS or age < -CLOCK_SKEW_SECONDS:
                return _block(G, f"GET live cách {age / 60:.1f} phút (> 5 phút)")
    return _ok(G)


def g24_idempotent(a, gctx, phase, live):
    G = GuardId.G24_IDEMPOTENT
    acts = _ledger_actions(gctx)
    applied = {s.value for s in M.APPLIED_STATES}
    stop = applied | {M.ActionState.UNKNOWN.value, M.ActionState.READBACK_MISMATCH.value,
                      M.ActionState.ROLLED_BACK.value}
    if not a.action_id:
        return _block(G, "thiếu action_id")
    d = acts.get(a.action_id)
    if isinstance(d, dict) and _la_state(d) in stop:
        return _block(G, f"action_id đã ở {_la_state(d)}")
    if a.parent_action_id and a.rule_id in M.ROLLBACK_RULES:
        p = acts.get(a.parent_action_id)
        if not isinstance(p, dict) or _la_state(p) not in applied:
            return _block(G, "action cha chưa từng áp — không có gì để hoàn")
        if p.get("rolled_back_by") and p.get("rolled_back_by") != a.action_id:
            return _block(G, f"action cha đã được hoàn bởi {p.get('rolled_back_by')}")
    if phase == Phase.PLAN:
        return _ok(G)
    if not isinstance(d, dict):
        return _block(G, "sổ chưa có action này (thiếu dòng INTENT)")
    hist = d.get("history") or []
    events = {(h.get("event") if isinstance(h, dict) else str(h)) for h in hist}
    if M.LedgerEvent.INTENT.value not in events and _la_state(d) != M.ActionState.INTENT.value:
        return _block(G, "thiếu dòng INTENT trong sổ")
    if a.group_id and a.group_seq > 0:
        prev = [x for x in acts.values() if isinstance(x, dict) and x.get("group_id") == a.group_id
                and int(x.get("group_seq") or 0) == a.group_seq - 1]
        if not prev or not any(_la_state(x) in applied for x in prev):
            return _block(G, f"bước {a.group_seq - 1} của nhóm {a.group_id} chưa EXECUTED")
    return _ok(G)


def g25_oscillation(a, gctx, phase, live):
    G = GuardId.G25_OSCILLATION
    if a.op != Op.SET:
        return _na(G, "tạo mới")
    if a.rule_id in URGENT_RULES:
        return _ok(G, "phanh khẩn/hoàn được miễn")
    no_rev = _num(_pol(gctx, "rules.oscillation.no_reverse_days"), "no_reverse_days")
    max_bid = _num(_pol(gctx, "rules.oscillation.max_bid_changes_14d"), "max_bid_changes_14d")
    avoid = _num(_pol(gctx, "rules.oscillation.avoid_reverted_level_days"), "avoid_reverted_level_days")
    now = _now(gctx)
    ek = _ekey(a)
    hist = _executed_history(gctx, ek, a.field)
    for ts, d in hist:
        age = (now - ts).total_seconds() / 86400.0
        dr = str(d.get("direction") or "")
        if age < no_rev and dr in ("UP", "DOWN") and a.direction.value in ("UP", "DOWN") and dr != a.direction.value:
            return _block(G, f"đổi ngược chiều trong {no_rev:g} ngày (lần trước {dr}, {age:.1f} ngày)")
    if a.field in BID_FIELDS:
        n = sum(1 for ts, _ in hist if (now - ts) < timedelta(days=14))
        if n + 1 > max_bid:
            return _block(G, f"đã đổi bid {n} lần/14 ngày (≤ {max_bid:g})")
    levels = list(((getattr(gctx.memory, "reverted_levels", None) or {}) if gctx.memory is not None else {})
                  .get(f"{ek}|{a.field.value}", []))
    for ts, d in hist:
        if d.get("rolled_back_by") and (now - ts) < timedelta(days=avoid) and d.get("after") is not None:
            levels.append(d.get("after"))
    for lv in levels:
        if _same_value(lv, a.after):
            return _block(G, f"mức {a.after} từng bị hoàn trong {avoid:g} ngày")
    return _ok(G)


def g26_rounding(a, gctx, phase, live):
    G = GuardId.G26_ROUNDING
    vals = []
    if a.op == Op.SET and a.field in M.MONEY_FIELDS:
        vals.append(("after", a.after))
    elif a.op == Op.CREATE:
        pc = _payload(a)
        vals += [(k, pc[k]) for k in PAYLOAD_MONEY_KEYS if k in pc and pc[k] is not None]
    if not vals:
        return _na(G, "không có số tiền")
    for k, v in vals:
        x = _num(v, k)
        if abs(round(x, 2) - x) > EPS:
            return _block(G, f"{k} {x!r} chưa làm tròn 0,01")
    raw = (a.evidence or {}).get("after_raw", (a.evidence or {}).get("after_unrounded"))
    if a.op == Op.SET and _is_up(a) and raw is not None:
        if _num(a.after, "after") > _num(raw, "after_raw") + EPS:
            return _block(G, f"làm tròn LÊN {raw} → {a.after} ở lệnh tăng chi (phải làm tròn xuống)")
    return _ok(G)


def g27_sibling_overlap(a, gctx, phase, live):
    G = GuardId.G27_SIBLING_OVERLAP
    kw_up = _is_up(a) and (
        (a.op == Op.SET and a.entity.kind == EntityKind.KEYWORD and a.field in (Field.BID, Field.STATUS))
        or (a.op == Op.CREATE and a.entity.kind == EntityKind.KEYWORD))
    if not kw_up:
        return _na(G, "không phải tăng chi trên từ khoá")
    sib = gctx.siblings
    if sib is None:
        raise GuardError("bảng app anh em (siblings) trống")
    text = _action_text(a, gctx)
    if not text:
        raise GuardError("không đọc được chữ từ khoá")
    market = _market(a, gctx)
    if not len(sib):
        return _ok(G, "không app anh em nào bid cùng từ khoá")
    for c in ("market", "keyword", "app_code"):
        if c not in sib.columns:
            raise GuardError(f"siblings thiếu cột {c}")
    m = (sib["market"].astype(str) == market) & (sib["keyword"].map(_norm_text) == text) & \
        (sib["app_code"].astype(str) != str(gctx.bundle.product))
    if not m.any():
        return _ok(G)
    apps = ", ".join(sorted(set(sib.loc[m, "app_code"].astype(str))))
    ev = a.evidence or {}
    mc, sc = ev.get("marginal_cpi"), ev.get("sibling_marginal_cpi")
    if _is_number(mc) and _is_number(sc) and float(sc) > 0 and float(mc) <= 0.8 * float(sc) + EPS:
        return _ok(G, f"trùng {apps} nhưng CPI biên {float(mc):.2f} ≤ 0,8 × {float(sc):.2f}")
    return _block(G, f"app anh em ({apps}) đang bid '{text}' ở {market}; cần CPI biên thấp hơn ≥ 20%")


def _brand_patterns(gctx: GuardContext) -> tuple[list, list]:
    """(brand CHỦ, brand ANH EM). Chủ = token + owner_brand_aliases + sibling_brand_aliases của chính mã; anh em = của
    mọi mã khác TRỪ token trùng nguyên văn token brand chủ (F1, SPEC v3 — cùng luật writer / diagnose.load_brands)."""
    code = str(gctx.bundle.product)
    pf = _read_json(_repo_root() / "config" / "asa_portfolio.json")
    own_src: list[str] = []
    sib_src: list[str] = []
    for k, v in (pf.get("owner_brand_aliases") or {}).items():
        (own_src if k == code else sib_src).append(v)
    for k, v in (pf.get("sibling_brand_aliases") or {}).items():
        (own_src if k == code else sib_src).append(v)
    import registry
    codes = list(registry.project_codes())
    own_toks = {str(t).strip().lower() for t in (registry.project(code).get("brand_tokens") or [])
                if str(t).strip()} if code in codes else set()
    for c in codes:
        toks = [str(t).strip() for t in (registry.project(c).get("brand_tokens") or []) if str(t).strip()]
        for t in toks:
            if c != code and t.lower() in own_toks:
                continue                     # F1: token anh em trùng nguyên văn token brand chủ → không là anh em
            (own_src if c == code else sib_src).append(re.escape(t.lower()))
    try:
        own = [re.compile(s, re.I) for s in own_src if s]
        sib = [re.compile(s, re.I) for s in sib_src if s]
    except re.error as e:
        raise GuardError(f"alias brand lỗi regex: {e}") from e
    return own, sib


def _longest(patterns: list, text: str) -> int:
    best = 0
    for p in patterns:
        for m in p.finditer(text):
            best = max(best, len(m.group(0)))
    return best


def g28_brand(a, gctx, phase, live):
    """Negative không bao giờ trúng brand chủ / anh em (khớp thô, phía an toàn). Tăng chi từ khoá: chặn brand app anh
    em theo luật KHỚP DÀI NHẤT (F1) — đoạn khớp anh em dài hơn hẳn đoạn khớp brand chủ ("<brand> <tên app anh em>")."""
    G = GuardId.G28_BRAND
    kind = a.entity.kind
    neg = kind == EntityKind.NEGATIVE and (a.op == Op.CREATE or (a.field == Field.STATUS
                                                                and _norm_status(a.after) == "ENABLED"))
    kw = kind == EntityKind.KEYWORD and _is_up(a)
    if not (neg or kw):
        return _na(G, "không phải negative / tăng chi từ khoá")
    text = _action_text(a, gctx)
    if not text:
        raise GuardError("không đọc được chữ từ khoá")
    own, sib = _brand_patterns(gctx)
    if neg:
        if any(p.search(text) for p in own):
            return _block(G, f"negative '{text}' khớp brand chính mình")
        if any(p.search(text) for p in sib):
            return _block(G, f"negative '{text}' khớp brand app anh em")
        return _ok(G)
    ls = _longest(sib, text)
    if ls > 0 and ls > _longest(own, text):
        return _block(G, f"từ khoá '{text}' là brand app anh em (khớp dài nhất)")
    return _ok(G)


def g29_experiment_budget(a, gctx, phase, live):
    G = GuardId.G29_EXPERIMENT_BUDGET
    if not a.is_experiment:
        return _na(G, "không phải thứ mới")
    al = gctx.alloc
    if al is None:
        raise GuardError("allocation trống")
    cost = _num(a.experiment_cost_cap, "experiment_cost_cap")
    if cost <= 0:
        return _block(G, "thứ mới thiếu trần tiêu (experiment_cost_cap)")
    used = _num(al.experiment_spend_mtd, "experiment_spend_mtd")
    cap = _num(al.experiment_cap, "experiment_cap")
    # SPEC v3 §D.10 quỹ chung: chi thứ mới (quỹ thám hiểm của máy + test theo yêu cầu) ≤ testing.max_share_month ×
    # ngân sách tháng; test theo yêu cầu GIỮ CHỖ TRƯỚC → quỹ thám hiểm còn = min(quỹ thử nghiệm, trần chung − cam kết
    # test đang mở). Thiếu sổ (gctx.lines None — người gọi kiểu v2 không truyền) → không có test nào được biết, giữ v2.
    note = ""
    reserved = _test_reserved(gctx)
    if reserved > 0:
        share = _num(_pol(gctx, "testing.max_share_month"), "testing.max_share_month")
        common = share * _num(al.budget_month, "budget_month") - reserved
        if common < cap:
            note = f" (quỹ chung {share:.0%} trừ test giữ chỗ {reserved:.2f})"
            cap = max(0.0, common)
    pending = sum(float(x.experiment_cost_cap or 0) for x in _passed_before(a, gctx) if x.is_experiment)
    total = used + pending + cost
    if total > cap + EPS:
        return _block(G, f"quỹ thử nghiệm {total:.2f} > {cap:.2f} (đã dùng {used:.2f}, chờ {pending:.2f}){note}")
    return _ok(G, f"quỹ thử nghiệm {total:.2f}/{cap:.2f}{note}")


def _test_reserved(gctx: GuardContext) -> float:
    """Cam kết tiền (USD, tháng này) của test ASA đang mở — phần giữ chỗ trước của quỹ chung §D.10. Không có test đang
    mở → 0. Có test đang mở mà testing_asa chưa cho hàm tính cam kết (`reserved_month`) hoặc tính lỗi → GuardError
    (đọc lỗi = từ chối)."""
    if gctx.lines is None:
        return 0.0
    from asa_autopilot import testing_asa as TA
    try:
        if not TA.open_tests(gctx.lines, now=_now(gctx)):
            return 0.0
    except Exception as e:  # noqa: BLE001
        raise GuardError(f"không đọc được test đang mở: {e}") from e
    fn = getattr(TA, "reserved_month", None)
    if not callable(fn):
        raise GuardError("có test đang mở nhưng chưa tính được cam kết test (testing_asa.reserved_month)")
    try:
        v = float(fn(gctx.lines, now=_now(gctx), bundle=gctx.bundle))
    except Exception as e:  # noqa: BLE001
        raise GuardError(f"không tính được cam kết test: {e}") from e
    if v != v or v < 0:
        raise GuardError(f"cam kết test không hợp lệ: {v!r}")
    return v


def g30_create_paused(a, gctx, phase, live):
    G = GuardId.G30_CREATE_PAUSED
    if a.op not in (Op.SET, Op.CREATE):
        return _block(G, f"op lạ {a.op!r} — chỉ SET/CREATE")
    pc = _payload(a)
    if any(pc.get(k) for k in ("delete", "deleted", "remove")):
        return _block(G, "CẤM xoá thực thể")
    if isinstance(a.after, str) and a.after.strip().upper() in DELETE_WORDS:
        return _block(G, "CẤM xoá thực thể")
    st = _pget(pc, ("status",))
    if st is not None and str(st).strip().upper() in DELETE_WORDS:
        return _block(G, "CẤM xoá thực thể")
    if a.op == Op.CREATE and a.entity.kind in (EntityKind.CAMPAIGN, EntityKind.ADGROUP):
        if _norm_status(st) != "PAUSED":
            return _block(G, f"{a.entity.kind.value} mới phải tạo PAUSED (payload {st!r})")
        return _ok(G, "tạo ở PAUSED")
    return _ok(G)


def g31_product_core(a, gctx, phase, live):
    """Đặc tính cốt lõi sản phẩm (product_core.json — SPEC v2 §A, rep_38 §4.2 bước 5).

    BLOCK khi: dừng keyword / dừng ad group / dừng camp / negative làm độ phủ keyword hay chủ đề cốt lõi ở thị trường
    < tối thiểu (và giảm so với trước); negative trùng keyword cốt lõi (trừ negative S1 đi cặp keyword Exact cùng chữ);
    hạ bid keyword cốt lõi xuống dưới sàn cốt lõi — ÁP CẢ luật phanh/hạ bid (R3/R4/R6…), khác G15 (sàn memory chỉ cho
    lệnh không phải phanh). Thiếu/sai product_core → BLOCK mọi lệnh gỡ/giảm từ khoá (fail-closed); lệnh khác PASS.
    Luật hoàn (W/Q_REVERT) trả bid về mức cũ: miễn sàn (trả lại trạng thái trước lệnh của máy), vẫn xét độ phủ. Lệnh
    người ra trực tiếp (DUNG HOAN) không bị chặn — đặc tính cốt lõi chặn MÁY."""
    G = GuardId.G31_PRODUCT_CORE
    from asa_autopilot import pcore as PCX
    if a.rule_id in PCX.HUMAN_RULES:
        return _na(G, "lệnh người ra trực tiếp")
    facts = gctx.facts
    _entities(gctx)
    scope = PCX.removal_scope(a, facts)
    bid_down = PCX.is_bid_down(a)
    if scope is None and not bid_down:
        return _na(G, "không gỡ/giảm từ khoá")
    if scope is not None and not scope[1] and scope[0] != "negative":
        return _na(G, f"{scope[0]}: không chứa từ khoá nào")
    core = getattr(gctx.bundle, "core", None)
    if core is None:
        if bid_down and a.rule_id in M.ROLLBACK_RULES:
            return _na(G, "hoàn bid về mức cũ")
        why = getattr(gctx.bundle, "core_reason", "") or "thiếu đặc tính cốt lõi sản phẩm"
        return _block(G, f"không có đặc tính cốt lõi hợp lệ — không gỡ/giảm từ khoá ({why[:200]})")
    if scope is not None:
        viol = PCX.violations(core, facts, a, _passed_before(a, gctx))
        if viol:
            return _block(G, "; ".join(PCX.violation_text(v) for v in viol)[:400])
        if not bid_down:
            return _ok(G, f"{scope[0]}: độ phủ cốt lõi vẫn đủ")
    if a.rule_id in M.ROLLBACK_RULES:
        return _ok(G, "hoàn bid về mức cũ (miễn sàn cốt lõi)")
    text = _action_text(a, gctx)
    mkt = _market(a, gctx)
    if not core.is_protected(text, mkt):
        return _ok(G, "không phải keyword cốt lõi")
    hard = _hard()
    kpi_m = _num(_kpi_market(gctx, mkt), "KPI thị trường")
    fl = PCX.floor(core, facts, _ekey(a), text, mkt, hard_cap=hard["HARD_BID_MAX_X_KPI"] * kpi_m)
    val = _num(a.after, "bid đích")
    if fl is None or fl.value is None:
        return _ok(G, "keyword cốt lõi chưa có sàn (thiếu CPT 28 ngày / min_usd)")
    if val < float(fl.value) - EPS:
        return _block(G, f"bid {val:.2f} < sàn cốt lõi {float(fl.value):.2f} của '{text}' ở {mkt} "
                         f"({', '.join(fl.rule_ids)})" + (" — sàn cốt lõi vượt trần cứng (CORE_UNFUNDABLE)"
                                                           if fl.unfundable else ""))
    return _ok(G, f"bid {val:.2f} ≥ sàn cốt lõi {float(fl.value):.2f}")


def _structops():
    from autopilot_core import structops as SO   # noqa: PLC0415 — lõi chung (không import engine)
    return SO


def g32_struct(a, gctx, phase, live):
    """SPEC v3 G32_STRUCT (§A.8, §C.4.2, I4, I8):
    (1) "chỉ giảm" cho camp khai `mixed` và camp A17 (loại suy từ tên lệch keyword): lệnh TĂNG không phải đổi khung /
        hoàn mà chưa ở lớp NEEDS_APPROVAL → BLOCK (phải qua duyệt LEADER — G22 xét duyệt).
    (2) Lệnh đổi khung mới (S5 dựng khuôn, S8, S10, S11, S12): policy `structure.enabled` (S8: `structure.audience.
        enabled`) phải bật cho lệnh TẠO / BẬT / tăng; thị trường phải opt-in `control.structure.markets[M].<cờ>` — chưa
        opt-in thì chỉ đi được khi đã là NEEDS_APPROVAL (ngoài khuôn → LEADER).
    (3) Lệnh TẠO camp: tên khớp mẫu tên máy, đuôi ap<intent8> = intent_key của lệnh = `_intent_key` của payload, mã
        sản phẩm trong tên đúng; tên chưa có trong dữ liệu live (có rồi → đăng ký, không tạo lại).
    (4) Lệnh TẠO mang intent_key: ý định chuẩn tắc (evidence.intent + generation) băm lại khớp; thế hệ = số thế hệ đã
        tạo + 1; structops.generation_allowed (≤ regen_max_generations, khoá regen_relock_days sau khi thua). Không có
        sổ (gctx.lines) → BLOCK (đọc lỗi = từ chối)."""
    G = M.GuardIdV3.G32_STRUCT
    ents = _entities(gctx)
    up = _is_up(a)
    if up and a.rule_id not in M.STRUCTURE_RULES and a.rule_id not in M.ROLLBACK_RULES \
            and a.rule_id not in (RuleId.MANUAL_ORDER, RuleId.SELFCHECK):
        camp = ents.get(_campaign_key(a.entity))
        from asa_autopilot import diagnose as D
        why = ""
        if camp is not None and getattr(camp, "mixed", False):
            why = "camp khai mixed (trộn loại)"
        elif str(a.entity.campaign_id) in D.a17_campaigns(gctx.diags or []):
            why = "camp có loại suy từ tên nhưng keyword thuộc loại khác (A17)"
        if why and a.cls != ActionClass.NEEDS_APPROVAL:
            return _block(G, f"{why} — chỉ được giảm; lệnh tăng phải qua duyệt LEADER")
    if a.rule_id not in STRUCT_V3_RULES:
        return _na(G, "không phải lệnh đổi khung v3")
    grows = a.op == Op.CREATE or up
    if a.rule_id == RuleId.S8_AUDIENCE:
        if grows and gctx.bundle.p("structure.audience.enabled", None) is not True:
            return _block(G, "S8 đang tắt (structure.audience.enabled = false)")
    elif grows and gctx.bundle.p("structure.enabled", None) is not True:
        return _block(G, "policy structure.enabled đang tắt — không tạo / bật thứ mới")
    flag = MARKET_OPT_IN.get(a.rule_id)
    if flag and (grows or a.rule_id == RuleId.S11_CROSS_NEG):
        from asa_autopilot import config as _CFG
        try:
            mk = _CFG.structure_markets(gctx.bundle.control or {})
        except Exception as e:  # noqa: BLE001
            raise GuardError(f"control.structure không đọc được: {e}") from e
        m = _market(a, gctx)
        if not (mk.get(m) or {}).get(flag) and a.cls != ActionClass.NEEDS_APPROVAL:
            return _block(G, f"thị trường {m} chưa opt-in structure.markets.{m}.{flag} — ngoài khuôn, cần duyệt LEADER")
    if a.op == Op.CREATE and a.entity.kind == EntityKind.CAMPAIGN:
        pc = _payload(a)
        name = str(_pget(pc, ("name",)) or "")
        mm = MACHINE_CAMPAIGN_NAME.match(name)
        if not mm:
            return _block(G, f"tên camp '{name}' không theo mẫu tên máy <MKT>_<MÃ>_<LOẠI>[_<kc>]_ap<intent8>")
        body = name[len(mm.group(1) or ""):]
        if body.split("_")[1] != str(gctx.bundle.product):
            return _block(G, f"mã sản phẩm trong tên '{name}' khác {gctx.bundle.product}")
        if not a.intent_key or mm.group(4) != str(a.intent_key)[:8]:
            return _block(G, "đuôi ap<intent8> của tên không khớp intent_key của lệnh")
        if str(pc.get("_intent_key") or "") != str(a.intent_key):
            return _block(G, "payload thiếu / lệch _intent_key")
        for s in ents.values():
            if s.ref.kind == EntityKind.CAMPAIGN and str(s.name or "") == name:
                return _block(G, f"tên '{name}' đã có (camp {s.ref.campaign_id}) — đăng ký, không tạo lại")
    if a.op == Op.CREATE and a.intent_key:
        SO = _structops()
        ev = a.evidence or {}
        base, gen = ev.get("intent"), ev.get("generation")
        if not isinstance(base, dict) or isinstance(gen, bool) or not isinstance(gen, int):
            return _block(G, "lệnh tạo thiếu ý định chuẩn tắc (evidence.intent / generation)")
        try:
            if SO.intent_key({**base, "generation": gen}) != a.intent_key:
                return _block(G, "intent_key không khớp ý định chuẩn tắc")
        except ValueError as e:
            raise GuardError(f"ý định lỗi: {e}") from e
        if gctx.lines is None:
            raise GuardError("không có dòng sổ để kiểm thế hệ tạo (generation_allowed)")
        done = SO.generation(gctx.lines, base)
        if gen != done + 1:
            return _block(G, f"thế hệ {gen} lệch sổ (đã có {done} thế hệ)")
        ok, why = SO.generation_allowed(gctx.lines, base, now=_now(gctx),
                                        max_generations=int(_num(_pol(gctx, "structure.regen_max_generations"),
                                                                 "regen_max_generations")),
                                        relock_days=int(_num(_pol(gctx, "structure.regen_relock_days"),
                                                             "regen_relock_days")))
        if not ok:
            return _block(G, why)
        if a.entity.kind == EntityKind.CAMPAIGN and gen > 1:
            why = _g32_prev_alive(SO, a, gctx, ents, base, gen)
            if why:
                return _block(G, why)
    return _ok(G)


def _g32_prev_alive(SO, a, gctx, ents: dict, base: dict, gen: int) -> str:
    """nodelete F1 (vòng chốt) — lớp chặn thứ hai, ĐỘC LẬP với lượt lập kế hoạch: tạo camp thế hệ `gen` chỉ khi mọi
    thế hệ trước của cùng ý định đã dừng vì thua (structops._loser_stops), hoặc camp của thế hệ đó có trong dữ liệu
    thực thể và đã bị người xoá / người tạm dừng (khi control bật rebuild_after_human_pause). Thế hệ trước vắng mặt
    trong dữ liệu (ảnh chụp cũ / đọc lỗi) → từ chối. Trả lý do ("" = cho qua)."""
    b = {k: v for k, v in dict(base).items() if k != "generation"}
    rebuild = bool(((gctx.bundle.control or {}).get("structure") or {}).get("rebuild_after_human_pause"))
    human: Optional[set] = None
    for rec, _ts in SO._records(gctx.lines):  # noqa: SLF001
        g = rec.get("generation")
        if isinstance(g, bool) or not isinstance(g, int) or g >= gen or rec.get("kind") not in SO.CAMPAIGN_KINDS:
            continue
        if rec.get("intent_key") != SO.intent_key({**b, "generation": g}) or SO._loser_stops(gctx.lines, rec):  # noqa: SLF001
            continue
        cid = str(rec.get("campaign_id") or "")
        key = EntityRef(EntityKind.CAMPAIGN, cid).key()
        e = ents.get(key)
        if e is not None and getattr(e, "deleted", False):
            continue
        if e is not None and rebuild and str(getattr(e, "status", "") or "").upper() == "PAUSED":
            if human is None:
                human = {str(h.get("entity_key") or "") for h in _human_edits(gctx)
                         if _edit_field(h.get("field")) in (None, "status")}
            if key in human:
                continue
        where = "không có trong dữ liệu thực thể (đọc lỗi)" if e is None else \
            f"trạng thái {str(getattr(e, 'status', '') or '?').upper()}"
        return (f"thế hệ {g} (camp {cid}) của cùng ý định chưa dừng vì thua — {where}; không tạo thế hệ {gen} "
                "(chống camp trùng)")
    return ""


def g33_test(a, gctx, phase, live):
    """SPEC v3 G33_TEST (§D.10): lệnh thuộc một test → testing_asa.fund_check (trạng thái test, cam kết ≤ 20% phần
    chia thị trường, quỹ chung với quỹ thám hiểm, phiếu còn khớp plan_sha256); lệnh khác → PASS."""
    G = M.GuardIdV3.G33_TEST
    from asa_autopilot import testing_asa as TA
    res = TA.fund_check(a, gctx)
    if not isinstance(res, GuardResult) or res.gid != G:
        raise GuardError("testing_asa.fund_check trả kết quả lạ")
    return res


GUARDS: dict[Any, Callable] = {
    GuardId.G01_KILL: g01_kill, GuardId.G02_MODE: g02_mode, GuardId.G03_RUNNER: g03_runner,
    GuardId.G04_ACTIVATION: g04_activation, GuardId.G05_WORKTREE: g05_worktree, GuardId.G06_PRODUCT: g06_product,
    GuardId.G07_ALLOWLIST: g07_allowlist, GuardId.G08_CURRENCY: g08_currency,
    GuardId.G09_ENTITY_STATE: g09_entity_state, GuardId.G10_INTEGRITY: g10_integrity, GuardId.G11_HOLD: g11_hold,
    GuardId.G12_HUMAN: g12_human, GuardId.G13_COOLDOWN: g13_cooldown, GuardId.G14_STEP_CAP: g14_step_cap,
    GuardId.G15_ABS_CAP: g15_abs_cap, GuardId.G16_RATE: g16_rate, GuardId.G17_QUALITY: g17_quality,
    GuardId.G18_CAS: g18_cas, GuardId.G19_TIME: g19_time, GuardId.G20_MAGNITUDE: g20_magnitude,
    GuardId.G21_BUDGET_CEILING: g21_budget_ceiling, GuardId.G22_APPROVAL: g22_approval,
    GuardId.G23_PAYLOAD: g23_payload, GuardId.G24_IDEMPOTENT: g24_idempotent,
    GuardId.G25_OSCILLATION: g25_oscillation, GuardId.G26_ROUNDING: g26_rounding,
    GuardId.G27_SIBLING_OVERLAP: g27_sibling_overlap, GuardId.G28_BRAND: g28_brand,
    GuardId.G29_EXPERIMENT_BUDGET: g29_experiment_budget, GuardId.G30_CREATE_PAUSED: g30_create_paused,
    GuardId.G31_PRODUCT_CORE: g31_product_core,
    M.GuardIdV3.G32_STRUCT: g32_struct, M.GuardIdV3.G33_TEST: g33_test,
}
assert list(GUARDS) == list(GuardId) + list(M.GuardIdV3), \
    "GUARDS phải đủ G01–G31 (GuardId) rồi G32–G33 (GuardIdV3) theo đúng thứ tự enum"


# ----------------------------------------------------------------------------------------------- công khai


def check(action: Action, gctx: GuardContext, phase: Phase, live: Optional[EntityState] = None) -> list[GuardResult]:
    """Đánh giá ĐỦ 33 guard (G01–G31 + G32–G33 của SPEC v3, không dừng sớm). Guard ném lỗi → BLOCK kèm lý do (đọc
    lỗi = từ chối)."""
    phase = Phase(phase)
    out: list[GuardResult] = []
    for gid, fn in GUARDS.items():
        try:
            res = fn(action, gctx, phase, live)
            if not isinstance(res, GuardResult) or res.gid != gid:
                res = _block(gid, "guard trả kết quả lạ")
        except GuardError as e:
            res = _block(gid, f"đọc lỗi: {e}")
        except Exception as e:  # noqa: BLE001
            res = _block(gid, f"đọc lỗi: {type(e).__name__}: {e}")
        out.append(res)
    return out


def outcome(results: list[GuardResult]) -> GuardOutcome:
    """BLOCK nếu có BLOCK; DEFER nếu có DEFER; ngược lại PASS. Danh sách rỗng = BLOCK (fail-closed)."""
    if not results:
        return GuardOutcome.BLOCK
    outs = {r.outcome for r in results}
    if GuardOutcome.BLOCK in outs:
        return GuardOutcome.BLOCK
    if GuardOutcome.DEFER in outs:
        return GuardOutcome.DEFER
    return GuardOutcome.PASS


__all__ = ["GuardContext", "GuardError", "check", "outcome", "GUARDS", "BRAKE_RULES", "URGENT_RULES"]
