"""feasible — nối lõi `autopilot_core.feasibility` vào ASA Autopilot (SPEC v2 mục B · rep_39 §6 P1–P5).

KPI CPI người đưa có thể KHÔNG đạt được trong vận hành thật. Một UA giỏi không cắt volume về 0 vô hạn: phát hiện, giữ
sàn volume, báo người kèm CPI khả thi + đường cong chi–CPI, đề xuất xem lại KPI — và KHÔNG BAO GIỜ tự nâng KPI.

    params(bundle)                         khối policy `feasibility` (đã kiểm) — lõi + khoá riêng engine
    decisions(lines, bundle, now, today)   quyết định KPI người đã duyệt trên sổ (KPI_OVERRIDE / KPI_DECISION)
    assess(facts, bundle, state, alloc, dec, now, today)
                                           trạng thái khả thi THEO THỊ TRƯỜNG (FEASIBLE / AT_RISK / INFEASIBLE),
                                           mốc + sàn volume, volume sụp, hạn xem lại KPI, cờ UNDERDELIVERY
    hold_and_floor(actions, feas, …)       P2 + P3: lệnh siết của thị trường KPI không khả thi → HOLD; lệnh giảm
                                           volume đưa thị trường dưới sàn → không chạy (MANUAL) trừ chống đốt tiền
    keep_control(actions, facts, state, …) P5: giữ ≥ 1 thực thể không đổi mỗi (ô × cấp) làm đối chứng cho watch
    reviews(feas, dec, lines, bundle, alloc, now, today)
                                           đề xuất xem lại KPI HAI CHIỀU (nâng khi bất khả thi ≥ 7 ngày / siết khi
                                           CPI thấp xa KPI) — mỗi phương án một mã DUYET riêng
    alerts(feas)                           cảnh báo P1 (volume sụp — thư khẩn 1 lần/tuần/thị trường; KPI không khả
                                           thi, giữ sàn, thiếu tiêu — trong báo cáo)

Vì sao THEO THỊ TRƯỜNG (không theo ô thị trường × loại camp): KPI người đưa là KPI thị trường (control.kpi_cpi /
kpi_cpi_by_market); KPI ô là phân bổ nội bộ của máy (λ × CPI28) — ô Competitor đắt hơn KPI là bình thường.

Mốc volume (volume_floor_x_baseline × mốc = sàn): install/ngày CAO NHẤT của các khối 7 ngày trong
baseline_lookback_days (mặc định 56) ngày dữ liệu — không trôi theo đà sụp trong 8 tuần — kẹp ≤ baseline_peak_cap_x ×
khối ở bách phân vị 75 (một tuần khuyến mãi/mùa vụ không nâng sàn lên trên volume bình thường); control ghi đè
`feasibility.min_installs_per_day.<THỊ TRƯỜNG>`.

Giữ không tự hết hiệu lực: đề xuất NÂNG KPI đã gửi mà chưa ai quyết (pending_reviews) hoặc ngày trước đã INFEASIBLE →
bước siết coi như BỊ CHẶN (lõi assess_cell blocked=True) — trong lúc giữ máy không siết nên số bước siết tụt dần,
không được để chính việc giữ làm thị trường về AT_RISK rồi siết hàng loạt lại.

Chống đốt tiền: thực thể bị siết có CPI (của CHÍNH nó) > hard_max_cpi_x_kpi × KPI thị trường VÀ >
burn_vs_market_cpi_x × CPI của thị trường (ngoại lai thật — KPI đặt quá thấp làm MỌI thứ ≈ 2 × KPI, không được biến
tất cả thành "đốt tiền") → vẫn được siết khi HOLD / dưới sàn (ASA không có bậc T1 duyệt lệnh giảm — chạy kèm cảnh báo
P1).

Quyết định KPI: thư [ASA-DUYET] "xem lại KPI" có mỗi phương án một mã AS-<MÃ>-<YYYYMMDD>-9<tt><p> (tt = thứ tự thị
trường, p: 1 nâng KPI · 2 chấp nhận volume · 3 giảm ngân sách tháng · 4 siết KPI). DUYET đúng mã HMAC + đúng bậc →
dòng KPI_OVERRIDE / KPI_DECISION trên sổ (chuỗi băm HMAC), hiệu lực tới hết tháng; đọc lại luôn kẹp ≤
kpi_override_max_x × KPI control và ≥ (1 − kpi_down_max_pct) × KPI control; KPI control đổi → override hết hiệu lực.
Nâng KPI cần bậc OWNER. Trần cứng (bid ≤ 1,0 × KPI, CPA goal ≤ 1,2 × KPI) vẫn đo trên KPI control."""
from __future__ import annotations

import calendar
import math
import sys
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import diagnose as D  # noqa: E402
from asa_autopilot.diagnose import fnum, fpct, round_down, round_up  # noqa: E402
from autopilot_core import feasibility as F  # noqa: E402

R = M.RuleId
DOWN = M.Direction.DOWN
INFEASIBLE, AT_RISK, FEASIBLE = F.INFEASIBLE, F.AT_RISK, F.FEASIBLE
# Lệnh SIẾT = giảm volume vì CPI (không phải phanh an toàn chi-mà-0-install): R3/R6/R7-do-CPI/S6 + S4 tắt Search Match
# (CPI > 1,3 × KPI ô) + S3 dừng bản Broad (CPI > KPI ô; gói nguyên tử với bản Exact — xét theo CẢ gói).
TIGHTEN_RULES = frozenset({R.R3_REPAIR, R.R6_SQUEEZE, R.R7_PACING, R.S6_PAUSE_LOSER, R.S4_SEARCH_MATCH,
                           R.S3_MATCH_TYPE})
GROUP_TIGHTEN_RULES = frozenset({R.S3_MATCH_TYPE})
SAFE_RULES = frozenset({R.R1_BRAKE, R.R7_PACING, R.Q_REVERT, R.W_REVERT, R.W_HALF_REVERT, R.CMD_REVERT,
                        R.SELFCHECK, R.MANUAL_ORDER})
REVIEW_KIND = "KPI_REVIEW"
ENGINE_DEFAULTS: dict[str, Any] = {
    "enabled": True, "burn_vs_market_cpi_x": 1.5, "baseline_lookback_days": 56, "baseline_peak_cap_x": 1.5,
    "review_ttl_days": 7, "review_renotify_days": 7,
    "kpi_down_margin": 0.15, "kpi_down_max_pct": 30, "kpi_down_min_pace": 0.95,
    "collapse_volume_x_baseline": 0.5, "collapse_zero_spend_days": 3, "collapse_min_share": 0.05,
}
OPTION_DIGIT = {("UP", "A"): 1, ("UP", "B"): 2, ("UP", "C"): 3, ("DOWN", "A"): 4}
OPTION_TIER = {("UP", "A"): M.ApprovalTier.OWNER, ("UP", "B"): M.ApprovalTier.LEADER,
               ("UP", "C"): M.ApprovalTier.LEADER, ("DOWN", "A"): M.ApprovalTier.LEADER}
OPTION_VI = {("UP", "A"): "nâng KPI tới CPI khả thi (đã kẹp mức tăng)",
             ("UP", "B"): "giữ KPI, chấp nhận volume thấp hơn (máy giữ ở sàn, không siết thêm)",
             ("UP", "C"): "giảm ngân sách tháng về mức chi được ở KPI",
             ("DOWN", "A"): "siết KPI về mức CPI đang đạt bền vững"}


# ----------------------------------------------------------------------------------------------- tham số
def params(bundle: M.Bundle) -> dict[str, Any]:
    """Khối policy `feasibility` đã gộp mặc định lõi + khoá riêng engine. Sai kiểu → ConfigError (không đoán)."""
    raw = bundle.p("feasibility", {}) or {}
    if not isinstance(raw, dict):
        raise M.ConfigError("policy.feasibility phải là object")
    try:
        out: dict[str, Any] = dict(F.params(raw))
    except ValueError as e:
        raise M.ConfigError(f"policy.{e}") from e
    for k, d in ENGINE_DEFAULTS.items():
        v = raw.get(k, d)
        if isinstance(d, bool):
            if not isinstance(v, bool):
                raise M.ConfigError(f"policy.feasibility.{k} phải là true/false")
        elif isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)) or float(v) < 0:
            raise M.ConfigError(f"policy.feasibility.{k} phải là số ≥ 0 (nhận {v!r})")
        out[k] = v
    return out


def floor_override(bundle: M.Bundle, market: str) -> Optional[float]:
    """control.feasibility.min_installs_per_day.<THỊ TRƯỜNG> (> 0) — sàn volume người khai, ghi đè mốc × hệ số."""
    blk = ((bundle.control or {}).get("feasibility") or {}).get("min_installs_per_day") or {}
    v = blk.get(market) if isinstance(blk, dict) else None
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 else None


# ----------------------------------------------------------------------------------------------- thời gian
def _local(t: datetime, tz: str) -> date:
    try:
        from zoneinfo import ZoneInfo
        return t.astimezone(ZoneInfo(tz or "UTC")).date()
    except Exception:  # noqa: BLE001
        return t.astimezone(timezone.utc).date()


def month_end_utc(today: date, tz: str) -> datetime:
    """Hết tháng của `today` theo múi giờ org (00:00 ngày mùng 1 tháng sau, quy về UTC)."""
    nxt = (today.replace(day=28) + timedelta(days=4)).replace(day=1)
    try:
        from zoneinfo import ZoneInfo
        return datetime.combine(nxt, time(0, 0), tzinfo=ZoneInfo(tz or "UTC")).astimezone(timezone.utc)
    except Exception:  # noqa: BLE001
        return datetime.combine(nxt, time(0, 0), tzinfo=timezone.utc)


def _ts(v: Any) -> Optional[datetime]:
    try:
        t = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


# ----------------------------------------------------------------------------------------------- quyết định trên sổ
def _approver_ok(bundle: M.Bundle, handle: Any, tier: Any) -> bool:
    appr = (bundle.control or {}).get("approvers") or {}
    owner, leader = set(appr.get("owner") or []), set(appr.get("leader") or [])
    t = str(getattr(tier, "value", tier) or "").upper()
    if t == M.ApprovalTier.OWNER.value:
        return str(handle or "") in owner
    if t == M.ApprovalTier.LEADER.value:
        return str(handle or "") in (owner | leader)
    return False


def decisions(lines: Iterable[dict], bundle: M.Bundle, *, now: datetime, today: date) -> dict[str, Any]:
    """Quyết định KPI còn hiệu lực trong THÁNG `today` (múi giờ org): {kpi: {thị trường: {...}}, accept: {...},
    budget: số|None, decided: {thị trường: dòng}, invalid: [lý do]}. Dòng sai (người duyệt không còn trong control,
    KPI control đã đổi, hết hạn, nâng KPI mà không phải OWNER) bị bỏ — đọc lỗi = không áp."""
    P = params(bundle)
    month = today.strftime("%Y-%m")
    out: dict[str, Any] = {"kpi": {}, "accept": {}, "budget": None, "decided": {}, "invalid": []}
    for rec in lines or []:
        ev = str(rec.get("event") or "")
        if ev not in (M.LedgerEvent.KPI_OVERRIDE.value, M.LedgerEvent.KPI_DECISION.value):
            continue
        if str(rec.get("product") or "") != bundle.product or str(rec.get("month") or "") != month:
            continue
        exp = _ts(rec.get("expires_at"))
        if exp is None or exp <= now:
            continue
        mkt = str(rec.get("market") or "")
        if not _approver_ok(bundle, rec.get("handle"), rec.get("tier")):
            out["invalid"].append(f"{ev} {mkt}: người duyệt {rec.get('handle')!r} không còn đủ bậc trong control")
            continue
        if ev == M.LedgerEvent.KPI_OVERRIDE.value:
            kc = D.kpi_market(bundle, mkt or None)
            try:
                v, kc_rec = float(rec.get("kpi")), float(rec.get("kpi_control"))
            except (TypeError, ValueError):
                out["invalid"].append(f"{ev} {mkt}: số KPI không đọc được")
                continue
            if not mkt or abs(kc_rec - kc) > 1e-6 or v <= 0 or not math.isfinite(v):
                out["invalid"].append(f"{ev} {mkt}: KPI control đã đổi ({fnum(kc_rec)} → {fnum(kc)}) — hết hiệu lực")
                continue
            if v > kc + 1e-9 and str(rec.get("tier")) != M.ApprovalTier.OWNER.value:
                out["invalid"].append(f"{ev} {mkt}: nâng KPI cần bậc OWNER")
                continue
            hi = float(P["kpi_override_max_x"]) * kc
            lo = (1.0 - float(P["kpi_down_max_pct"]) / 100.0) * kc
            out["kpi"][mkt] = {"kpi": round(min(max(v, lo), hi), 4), "kpi_control": kc, "handle": rec.get("handle"),
                               "expires_at": rec.get("expires_at"), "review_id": rec.get("review_id"),
                               "direction": rec.get("direction"), "seq": rec.get("seq")}
        else:
            opt = str(rec.get("option") or "")
            if opt == "B" and mkt:
                out["accept"][mkt] = {"accept_ipd": rec.get("accept_ipd"), "handle": rec.get("handle"),
                                      "expires_at": rec.get("expires_at"), "review_id": rec.get("review_id")}
            elif opt == "C":
                try:
                    b = float(rec.get("budget_new"))
                except (TypeError, ValueError):
                    out["invalid"].append(f"{ev} C: ngân sách không đọc được")
                    continue
                if b > 0 and math.isfinite(b):
                    out["budget"] = b if out["budget"] is None else min(out["budget"], b)
            else:
                continue
        if mkt:
            out["decided"][mkt] = {"event": ev, "option": rec.get("option") or "A", "review_id": rec.get("review_id"),
                                   "handle": rec.get("handle"), "ts": rec.get("ts")}
    out["pending"] = pending_reviews(lines, bundle, now=now, decided=out["decided"], P=P)
    return out


def pending_reviews(lines: Iterable[dict], bundle: M.Bundle, *, now: datetime, decided: dict,
                    P: Optional[dict] = None) -> dict[str, dict]:
    """Thị trường đang CHỜ người xem lại KPI (P3 "trong lúc chờ: HOLD tại sàn"): đã có đề xuất NÂNG KPI (dòng NOTIFIED
    scope KPI_REVIEW, chiều UP) gửi trong `review_renotify_days × 2 + review_ttl_days` ngày gần nhất mà CHƯA có quyết
    định nào cho lần xem lại đó (và thị trường chưa quyết trong tháng). Trả {thị trường: {review_id, first_ts, last_ts}}.

    Vì sao cần: trong lúc giữ, máy không siết nữa nên số bước siết trong cửa sổ tụt dưới min_tighten_steps — nếu chỉ
    đếm bước, thị trường tự rơi về AT_RISK, việc giữ bị gỡ và máy lại siết hàng loạt dù chưa ai quyết. Đề xuất đang chờ
    = "bước siết bị chặn" (lõi assess_cell blocked=True)."""
    P = P or params(bundle)
    lines = list(lines or [])
    since = now - timedelta(days=2 * float(P["review_renotify_days"]) + float(P["review_ttl_days"]))
    done = {str(rec.get("review_id")) for rec in lines
            if rec.get("event") in (M.LedgerEvent.KPI_OVERRIDE.value, M.LedgerEvent.KPI_DECISION.value)
            and rec.get("product") == bundle.product and rec.get("review_id")}
    out: dict[str, dict] = {}
    for rec in lines:
        if rec.get("event") != M.LedgerEvent.NOTIFIED.value or rec.get("product") != bundle.product:
            continue
        sc = rec.get("scope") or {}
        if not isinstance(sc, dict) or sc.get("kind") != REVIEW_KIND or str(sc.get("direction")) != "UP":
            continue
        mkt, rid, t = str(sc.get("market") or ""), str(sc.get("review_id") or ""), _ts(rec.get("ts"))
        if not mkt or t is None or t < since or t > now or rid in done or mkt in (decided or {}):
            continue
        cur = out.setdefault(mkt, {"review_id": rid, "first_ts": t, "last_ts": t})
        cur["first_ts"], cur["last_ts"] = min(cur["first_ts"], t), max(cur["last_ts"], t)
        if t >= cur["last_ts"]:
            cur["review_id"] = rid
    return {m: {"review_id": v["review_id"], "first_ts": v["first_ts"].isoformat(timespec="seconds"),
                "last_ts": v["last_ts"].isoformat(timespec="seconds")} for m, v in out.items()}


# ----------------------------------------------------------------------------------------------- dữ liệu
def _market_series(facts: M.Facts) -> dict[str, list[tuple[date, float, float]]]:
    """Chuỗi (ngày, chi, install) cấp camp theo thị trường — chỉ camp ĐÃ phân loại (ô máy quản)."""
    df = getattr(facts, "daily", None)
    out: dict[str, list[tuple[date, float, float]]] = {}
    if df is None or not len(df) or "level" not in df.columns:
        return out
    d = df[(df["level"] == "campaign") & (df["ctype"].astype(str) != M.CampaignType.UNKNOWN.value)]
    d = d[(d["market"].astype(str) != "") & d["market"].notna()]
    if not len(d):
        return out
    g = d.groupby(["market", "date"])[["spend", "installs"]].sum()
    for (mkt, day), r in g.iterrows():
        dd = day if isinstance(day, date) else date.fromisoformat(str(day)[:10])
        out.setdefault(str(mkt), []).append((dd, max(0.0, float(r["spend"])), max(0.0, float(r["installs"]))))
    for mkt in out:
        out[mkt].sort()
    return out


def _data_end(series: dict[str, list], as_of: date) -> date:
    ends = [rows[-1][0] for rows in series.values() if rows]
    return min(as_of, max(ends)) if ends else as_of


def baseline_ipd(rows: list[tuple[date, float, float]], end: date, lookback: int,
                 peak_cap_x: Optional[float] = None) -> Optional[float]:
    """Mốc volume: install/ngày cao nhất của các khối 7 ngày (đủ ≥ 4 ngày có dòng) trong `lookback` ngày tới `end`,
    kẹp ≤ peak_cap_x × khối ở bách phân vị 75 (nội suy dưới) — một tuần đỉnh lẻ (khuyến mãi, mùa vụ, đợt scale)
    không đẩy sàn lên trên volume bình thường trong cả 8 tuần, còn đà sụp chiếm < 3/4 cửa sổ vẫn không kéo mốc xuống.
    peak_cap_x None = không kẹp (đỉnh thuần)."""
    have = {r[0]: r for r in rows}
    blocks: list[float] = []
    for k in range(max(1, int(lookback) // 7)):
        hi = end - timedelta(days=7 * k)
        days = [have[hi - timedelta(days=i)] for i in range(7) if (hi - timedelta(days=i)) in have]
        if len(days) < 4 or sum(x[1] for x in days) <= 0:
            continue
        blocks.append(sum(x[2] for x in days) / len(days))
    if not blocks:
        return None
    best = max(blocks)
    if peak_cap_x is not None and peak_cap_x > 0:
        srt = sorted(blocks)
        ref = srt[int(math.floor(0.75 * (len(srt) - 1)))]
        best = min(best, float(peak_cap_x) * ref)
    return best


def _ipd(rows: list[tuple[date, float, float]], end: date, days: int) -> float:
    lo = end - timedelta(days=days - 1)
    return sum(r[2] for r in rows if lo <= r[0] <= end) / float(days)


def _spend_pd(rows: list[tuple[date, float, float]], end: date, days: int) -> float:
    lo = end - timedelta(days=days - 1)
    return sum(r[1] for r in rows if lo <= r[0] <= end) / float(days)


def _action_market(a: dict, facts: M.Facts) -> Optional[str]:
    m = D.cell_market(a.get("cell"))
    if m:
        return m
    e = (facts.entities or {}).get(D.action_entity_key(a) or "")
    return D.entity_market_ctype(facts, e)[0] if e is not None else None


def _is_tighten(a: dict) -> bool:
    rule = str(D._val(a.get("rule_id")))
    if rule not in {r.value for r in TIGHTEN_RULES} or str(D._val(a.get("direction"))) != DOWN.value:
        return False
    ev = a.get("evidence") or {}
    if ev.get("experiment_id"):
        return False                                          # thứ mới thua (A8) — không phải siết volume sẵn có
    if rule == R.R7_PACING.value:
        try:
            return float(ev.get("excess") or 0.0) <= 0.0       # R7 do CPI > KPI (không phải vượt trần ngân sách)
        except (TypeError, ValueError):
            return False
    return True


def _exec_days(state: Any, facts: M.Facts, tz: str) -> tuple[dict[str, list[date]], dict[str, list[date]]]:
    """(thị trường → ngày có bước SIẾT đã áp, thị trường → mọi ngày đổi bid/ngân sách/trạng thái đã áp)."""
    tight: dict[str, set[date]] = {}
    change: dict[str, set[date]] = {}
    for a in D.executed_actions(state):
        t = D.exec_time(a)
        mkt = _action_market(a, facts)
        if t is None or not mkt or a.get("rolled_back_by"):
            continue
        d = _local(t, tz)
        if str(D._val(a.get("field"))) in (M.Field.BID.value, M.Field.DEFAULT_BID.value, M.Field.CPA_GOAL.value,
                                            M.Field.DAILY_BUDGET.value, M.Field.STATUS.value):
            change.setdefault(mkt, set()).add(d)
        if _is_tighten(a):
            tight.setdefault(mkt, set()).add(d)
    return ({m: sorted(v) for m, v in tight.items()}, {m: sorted(v) for m, v in change.items()})


# ----------------------------------------------------------------------------------------------- P1 đánh giá
def assess(facts: M.Facts, bundle: M.Bundle, state: Any, alloc: Optional[M.Allocation], dec: dict, *,
           now: datetime, today: date) -> dict[str, Any]:
    """Đánh giá khả thi theo thị trường + cờ thiếu tiêu cấp sản phẩm. Dict JSON được (không inf/NaN)."""
    P = params(bundle)
    out: dict[str, Any] = {"enabled": bool(P["enabled"]), "markets": {}, "underdelivery": None,
                           "params": {k: P[k] for k in ("volume_floor_x_baseline", "hard_max_cpi_x_kpi",
                                                        "review_after_infeasible_days", "kpi_override_max_x",
                                                        "kpi_up_max_pct", "min_days")}}
    if not P["enabled"] or facts is None:
        return out
    from asa_autopilot import policy as POL
    series = _market_series(facts)
    end = _data_end(series, facts.as_of)
    out["data_end"] = end.isoformat()
    tz = bundle.timezone
    tight, change = _exec_days(state, facts, tz)
    lag = (today - facts.as_of).days
    nhist = int(P["review_after_infeasible_days"])
    look = int(P["lookback_days"])
    excl_all = [] if facts.integrity_ok else ["integrity_gate"]
    pend = pending_removed(state, facts, bundle, None, end)
    for mkt, rows in sorted(series.items()):
        kc = D.kpi_market(bundle, mkt)
        k = D.kpi_target(alloc, bundle, mkt)
        base = baseline_ipd(rows, end, int(P["baseline_lookback_days"]), float(P["baseline_peak_cap_x"]))
        floor = F.volume_floor(baseline_ipd=base, policy=P, min_installs_per_day=floor_override(bundle, mkt))
        hist: list[dict] = []
        cur: Optional[dict] = None
        # Đang chờ người xem lại KPI (đề xuất NÂNG chưa quyết) → bước siết coi như BỊ CHẶN (lõi blocked=True): máy giữ
        # ở sàn nên số bước siết tụt theo thời gian, không được để chính việc giữ làm thị trường "khả thi lại".
        pend_rv = (dec.get("pending") or {}).get(mkt) if mkt not in (dec.get("decided") or {}) else None
        pend_from = _local(_ts(pend_rv["first_ts"]), tz) if pend_rv and _ts(pend_rv.get("first_ts")) else None
        prev_state: Optional[str] = None
        for off in range(nhist - 1, -1, -1):
            d_end = end - timedelta(days=off)
            run_day = d_end + timedelta(days=lag)
            steps = len([x for x in tight.get(mkt, []) if run_day - timedelta(days=look) < x <= run_day])
            excl = list(excl_all)
            if mkt in POL.seasonal_frozen_markets(run_day):
                excl.append("seasonal_freeze")
            # bị chặn: đề xuất xem lại đang chờ (từ ngày gửi) HOẶC ngày trước đã INFEASIBLE (đang giữ — không siết thêm)
            blocked = bool((pend_from is not None and run_day >= pend_from) or prev_state == INFEASIBLE)
            r = F.assess_cell(rows, kpi=k, tighten_steps=steps, blocked=blocked, baseline_ipd=base, exclusions=excl,
                              policy=P, as_of=d_end)
            hist.append({"day": d_end.isoformat(), "state": r["state"]})
            prev_state = r["raw_state"]
            cur = r
        assert cur is not None
        streak = F.infeasible_streak(hist)
        ipd7 = _ipd(rows, end, 7)
        zero = int(cur.get("zero_spend_days") or 0)
        collapse_vol = base is not None and base > 0 and ipd7 < float(P["collapse_volume_x_baseline"]) * base
        collapse_zero = base is not None and base > 0 and zero >= int(P["collapse_zero_spend_days"])
        month_start = today.replace(day=1)
        w28 = F.cpi_window([r_ for r_ in rows if end - timedelta(days=27) <= r_[0] <= end and r_[1] > 0],
                           z80=P["z80"], phi=P["phi"])
        m = {"market": mkt, "kpi": k, "kpi_control": kc, "kpi_source": "override" if mkt in (dec.get("kpi") or {})
             else "control", "state": cur["state"], "raw_state": cur["raw_state"], "label_vi": cur["label_vi"],
             "reasons": cur["reasons"], "excluded": cur["excluded"], "n_days": cur["n_days"],
             "cpi14": cur["window"]["cpi"], "cpi14_lo80": cur["window"]["cpi_lo80"],
             "cpi14_hi80": cur["window"]["cpi_hi80"], "installs14": cur["window"]["installs"],
             "spend14": cur["window"]["spend"], "cpi_x_kpi": cur["cpi_x_kpi"],
             "cpi28": w28["cpi"], "cpi28_hi80": w28["cpi_hi80"], "days28": w28["days"],
             "net_volume_ratio": cur["net_volume_ratio"], "tighten_steps": cur["tighten_steps"],
             "blocked": bool(cur.get("blocked")), "pending_review": pend_rv,
             "zero_spend_days": zero, "baseline_ipd": base, "floor_ipd": floor, "ipd7": ipd7,
             "pending_removed_ipd": pend.get(mkt, 0.0),
             "spend7_pd": _spend_pd(rows, end, 7),
             "spend_mtd": sum(r_[1] for r_ in rows if month_start <= r_[0] <= end),
             "collapse": bool(collapse_vol or collapse_zero),
             "collapse_reason": ("zero_spend" if collapse_zero else "volume") if (collapse_vol or collapse_zero) else None,
             "infeasible_streak": streak, "history": hist,
             "review_due": streak >= nhist and not cur["excluded"],
             "accepted": mkt in (dec.get("accept") or {})}
        cv = F.fit_curve(F.points_from_segments(rows, change.get(mkt, []), policy=P), policy=P)
        m["curve"] = cv.to_dict()
        m["_curve"] = cv
        out["markets"][mkt] = m
    # Thị trường rất nhỏ (mốc < collapse_min_share × Σ mốc của sản phẩm) sụp → không phải P1 (nhiễu): giữ số, bỏ cờ
    tot = sum(float(m.get("baseline_ipd") or 0.0) for m in out["markets"].values())
    for m in out["markets"].values():
        if m["collapse"] and tot > 0 and float(m.get("baseline_ipd") or 0.0) < float(P["collapse_min_share"]) * tot:
            m["collapse"], m["collapse_small"] = False, True
    out["underdelivery"] = underdelivery_product(series, bundle, alloc, end, P, change)
    return out


def underdelivery_product(series: dict[str, list], bundle: M.Bundle, alloc: Optional[M.Allocation], end: date,
                          P: dict, change: dict[str, list]) -> Optional[dict]:
    """P4 cấp sản phẩm: chỉ xét khi CPI tháng ≤ KPI (chi thiếu mà CPI vẫn trong KPI — không phải ca KPI bất khả thi).
    Nhịp/ngày = chi ngày ÷ (ngân sách tháng đó × K ÷ số ngày tháng) — K = hệ số giá trị LTV/CAC đang áp (alloc.value_factor,
    chỉ phần CẮT k < 1): máy cắt chi vì LTV/CAC kém thì không được tự coi đó là "thiếu tiêu" rồi đề xuất nâng KPI."""
    if alloc is None or (alloc.cpi_mtd is not None and alloc.cpi_mtd > alloc.kpi_target):
        return None
    from asa_autopilot import config, stats
    tot: dict[date, list[float]] = {}
    for rows in series.values():
        for d, sp, ins in rows:
            acc = tot.setdefault(d, [0.0, 0.0])
            acc[0] += sp
            acc[1] += ins
    if not tot:
        return None
    vk = getattr(alloc, "value_factor", None)
    kf = min(1.0, float(vk)) if isinstance(vk, (int, float)) and math.isfinite(float(vk)) and vk > 0 else 1.0
    pace = []
    for d in sorted(tot):
        if d > end or d <= end - timedelta(days=28):
            continue
        try:
            bud = config.resolve_budget(bundle.control, d.strftime("%Y-%m"))
        except M.ConfigError:
            continue
        plan = bud * kf / calendar.monthrange(d.year, d.month)[1]
        pace.append((d, tot[d][0] / plan if plan > 0 else None))
    rows = [(d, v[0], v[1]) for d, v in sorted(tot.items())]

    def win(lo: date, hi: date) -> tuple[float, float]:
        return (sum(r[1] for r in rows if lo <= r[0] <= hi), sum(r[2] for r in rows if lo <= r[0] <= hi))
    sa, ia = win(end - timedelta(days=27), end - timedelta(days=14))
    sb, ib = win(end - timedelta(days=13), end)
    mg = stats.marginal_cpi(sa, ia, sb, ib)
    days = sorted({d for v in change.values() for d in v})
    cv = F.fit_curve(F.points_from_segments(rows, days, policy=P), policy=P)
    dim = calendar.monthrange(end.year, end.month)[1]
    try:
        res = F.underdelivery(pace, kpi=alloc.kpi_target, mcpi_lo80=(mg or {}).get("lo"), curve=cv,
                              spend_pd_now=_spend_pd(rows, end, 7), plan_daily_spend=float(bundle.budget_month) * kf / dim,
                              policy=P)
    except ValueError:
        return None
    res["plan_daily_spend"] = float(bundle.budget_month) * kf / dim
    res["value_factor"] = kf if kf < 1.0 else None
    res["spend7_pd"] = _spend_pd(rows, end, 7)
    return F.clean(res)


# ----------------------------------------------------------------------------------------------- P2 + P3 hold / sàn
def _entity_level(a: M.Action) -> str:
    return {M.EntityKind.KEYWORD: "keyword", M.EntityKind.ADGROUP: "adgroup"}.get(a.entity.kind, "campaign")


def _removed_ipd(a: M.Action, v: D.View, memory: Optional[M.Memory]) -> float:
    """Install/ngày ước mất nếu chạy lệnh (7 ngày gần nhất của thực thể): dừng → toàn bộ; hạ bid/CPA goal x% → x% ×
    độ co giãn của ô (bộ nhớ, mặc định 1); cắt ngân sách dưới chi TB 7 ngày → phần chi bị cắt."""
    if a.field == M.Field.SEARCH_MATCH:
        # tắt Search Match chỉ mất phần install đến từ truy vấn AUTO của ad group (28 ngày), không phải cả ad group
        ev = a.evidence or {}
        x = ev.get("auto_installs28")
        if isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(float(x)):
            return max(0.0, float(x)) / 28.0 if a.after is False else 0.0
    st = v.stat(_entity_level(a), a.entity.key(), 7)
    ipd = float(st["installs"]) / 7.0
    if ipd <= 0:
        return 0.0
    if a.field == M.Field.SEARCH_MATCH:
        return ipd if a.after is False else 0.0
    if a.field == M.Field.STATUS:
        return ipd if str(a.after).upper() == "PAUSED" else 0.0
    try:
        before, after = float(a.before), float(a.after)
    except (TypeError, ValueError):
        return ipd
    if before <= 0:
        return 0.0
    if a.field == M.Field.DAILY_BUDGET:
        sp7 = float(st["spend"]) / 7.0
        return ipd * max(0.0, 1.0 - after / sp7) if sp7 > after else 0.0
    e = ((memory.elasticity if memory else None) or {}).get(a.cell or "")
    eps = float(e) if isinstance(e, (int, float)) and e > 0 else 1.0
    return min(ipd, ipd * eps * max(0.0, 1.0 - after / before))


def _entity_cpi(a: M.Action, v: D.View) -> Optional[float]:
    ev = a.evidence or {}
    if a.field == M.Field.SEARCH_MATCH and "auto_spend28" in ev:          # S4: CPI của phần AUTO (Search Match)
        try:
            sp, ins = float(ev.get("auto_spend28") or 0.0), float(ev.get("auto_installs28") or 0.0)
        except (TypeError, ValueError):
            return None
        return sp / ins if ins > 0 else None
    for k in ("cpi28", "cpi14"):
        x = ev.get(k)
        if isinstance(x, (int, float)) and not isinstance(x, bool) and x > 0:
            return float(x)
    days = 28 if a.rule_id == R.S6_PAUSE_LOSER else 14
    st = v.stat(_entity_level(a), a.entity.key(), days)
    return float(st["spend"]) / float(st["installs"]) if st["installs"] > 0 else None


def is_burn(a: M.Action, cpi_e: Optional[float], m: dict, P: dict) -> bool:
    """Chống đốt tiền: thực thể 0 install mà có chi, hoặc CPI của nó > hard_max_cpi_x_kpi × KPI thị trường VÀ >
    burn_vs_market_cpi_x × CPI 14 ngày của thị trường (ngoại lai thật). S6 đã tự xét (evidence.anti_burn, CPI 28
    ngày) — dùng nguyên kết luận đó."""
    if a.rule_id == R.S6_PAUSE_LOSER and "anti_burn" in (a.evidence or {}):
        return bool(a.evidence["anti_burn"])
    if cpi_e is None:
        return True
    mc = m.get("cpi14")
    over_kpi = cpi_e > float(P["hard_max_cpi_x_kpi"]) * float(m["kpi"])
    return over_kpi and (mc is None or cpi_e > float(P["burn_vs_market_cpi_x"]) * float(mc))


def pending_removed(state: Any, facts: M.Facts, bundle: M.Bundle, memory: Optional[M.Memory],
                    data_end: date) -> dict[str, float]:
    """Install/ngày của các lệnh SIẾT đã áp mà dữ liệu (trễ) chưa phản ánh đủ — theo thị trường. Mỗi lệnh: lượng mất
    ước theo nhịp TRƯỚC lệnh × phần 7 ngày cuối chưa có số sau lệnh."""
    v = D.View(facts)
    out: dict[str, float] = {}
    for a in D.executed_actions(state):
        if not _is_tighten(a) or a.get("rolled_back_by"):
            continue
        t = D.exec_time(a)
        mkt = _action_market(a, facts)
        if t is None or not mkt:
            continue
        d = _local(t, bundle.timezone)
        present = min(7, max(0, (data_end - d).days + 1))
        frac = 1.0 - present / 7.0
        if frac <= 0:
            continue
        ent = a.get("entity") or {}
        try:
            kind = M.EntityKind(str(D._val(ent.get("kind"))))
            fld = M.Field(str(D._val(a.get("field"))))
        except ValueError:
            continue
        lvl = {M.EntityKind.KEYWORD: "keyword", M.EntityKind.ADGROUP: "adgroup"}.get(kind, "campaign")
        off = max(0, (facts.as_of - d).days + 1)
        st = v.stat(lvl, D.action_entity_key(a) or "", 7, off)
        ipd = float(st["installs"]) / 7.0
        if ipd <= 0:
            continue
        if fld == M.Field.STATUS:
            rem = ipd if str(a.get("after")).upper() == "PAUSED" else 0.0
        else:
            try:
                before, after = float(a.get("before")), float(a.get("after"))
            except (TypeError, ValueError):
                continue
            if before <= 0:
                continue
            if fld == M.Field.DAILY_BUDGET:
                sp7 = float(st["spend"]) / 7.0
                rem = ipd * max(0.0, 1.0 - after / sp7) if sp7 > after else 0.0
            else:
                e = ((memory.elasticity if memory else None) or {}).get(str(a.get("cell") or ""))
                eps = float(e) if isinstance(e, (int, float)) and e > 0 else 1.0
                rem = min(ipd, ipd * eps * max(0.0, 1.0 - after / before))
        out[mkt] = out.get(mkt, 0.0) + rem * frac
    return out


def hold_and_floor(actions: list[M.Action], feas: dict, facts: M.Facts, bundle: M.Bundle,
                   memory: Optional[M.Memory], skipped: list) -> list[M.Action]:
    """Lọc lệnh SIẾT (R3/R6/R7 do CPI/S6/S4 tắt Search Match/S3 dừng bản Broad — không phải thử nghiệm A8, không
    phải phanh an toàn):
      · thị trường INFEASIBLE (hoặc người đã chấp nhận volume — phương án b) → HOLD: không siết thêm;
      · lệnh đưa install/ngày dự phóng (7 ngày) của thị trường xuống dưới sàn → không chạy (MANUAL — người quyết);
      · ngoại lệ chống đốt tiền: CPI của chính thực thể > hard_max_cpi_x_kpi × KPI thị trường (hoặc 0 install) → vẫn
        chạy, ghi evidence.feasibility + cảnh báo P1.
    Gói nguyên tử S3 (tạo Exact → dừng Broad) xét theo CẢ gói: bước dừng Broad bị giữ / dưới sàn → bỏ cả gói (không
    để lại bản Exact mồ côi chạy song song Broad ngoài ý định). Gói khác (S1, thử nghiệm…) không phải siết volume.
    Ghi kết quả vào feas.markets[*].held / floor_blocked / burn_allowed (cho báo cáo + cảnh báo)."""
    if not feas or not feas.get("enabled"):
        return actions
    P = params(bundle)
    v = D.View(facts)
    cum: dict[str, float] = {}

    def judge(a: M.Action, m: dict, mkt: str, tail: str = "") -> bool:
        """True = được chạy. Ghi skipped / held / floor_blocked / burn_allowed như cũ."""
        key = a.entity.key()
        cpi_e = _entity_cpi(a, v)
        hard = float(P["hard_max_cpi_x_kpi"]) * float(m["kpi"])
        burn = is_burn(a, cpi_e, m, P)
        # Trong lúc CHỜ người xem lại KPI (đề xuất nâng đã gửi, chưa quyết): giữ tại sàn kể cả khi cận dưới CPI của
        # một ngày nhiễu xuống sát KPI (AT_RISK) — không để máy siết lại giữa hai lần nhắc (SPEC B P3).
        waiting = bool(m.get("pending_review")) and m["state"] in (INFEASIBLE, AT_RISK)
        hold = m["state"] == INFEASIBLE or bool(m.get("accepted")) or waiting
        if hold and not burn:
            if m.get("accepted") and m["state"] != INFEASIBLE:
                why = "người đã chấp nhận volume thấp (phương án b)"
            elif m["state"] != INFEASIBLE:
                why = f"đang chờ người xem lại KPI thị trường {mkt} (đề xuất đã gửi, chưa ai quyết)"
            else:
                why = (f"KPI thị trường {mkt} không khả thi (CPI 14 ngày cận lạc quan "
                       f"{fnum(m.get('cpi14_lo80'))} USD > KPI {fnum(m['kpi'])} USD)")
            skipped.append({"entity_key": key, "rule_id": a.rule_id.value,
                            "reason_vi": f"{a.rule_id.value}: giữ tại sàn — {why}; chờ người xem lại KPI{tail}"})
            m.setdefault("held", []).append(key)
            return False
        removed = _removed_ipd(a, v, memory)
        if a.rule_id in GROUP_TIGHTEN_RULES:
            # S3: bản Exact giữ phần đúng chữ — chỉ phần chi lệch term (offterm_share) mất đi khi dừng Broad
            sh = (a.evidence or {}).get("offterm_share")
            if isinstance(sh, (int, float)) and not isinstance(sh, bool) and 0 <= float(sh) <= 1:
                removed *= float(sh)
        proj = F.project_volume(float(m["ipd7"]) - float(m.get("pending_removed_ipd") or 0.0) - cum.get(mkt, 0.0),
                                removed_ipd=removed)
        fc = F.floor_check(projected_ipd=proj, floor_ipd=m.get("floor_ipd"), cpi=cpi_e, kpi=float(m["kpi"]),
                           policy=P)
        if fc["verdict"] == "MANUAL":
            skipped.append({"entity_key": key, "rule_id": a.rule_id.value,
                            "reason_vi": f"{a.rule_id.value}: đưa install/ngày dự phóng của {mkt} về "
                                         f"{fnum(proj, 1)} < sàn {fnum(m.get('floor_ipd'), 1)} — không tự chạy, người "
                                         f"quyết (CPI thực thể {fnum(cpi_e)} USD ≤ {fnum(hard)} USD trần chống đốt "
                                         f"tiền){tail}"})
            m.setdefault("floor_blocked", []).append(key)
            return False
        if hold or fc["verdict"] == "ALLOW_T1":
            a.evidence["feasibility"] = {"verdict": fc["verdict"] if not hold else "HOLD_BURN",
                                         "entity_cpi": cpi_e, "hard_max_cpi": hard, "projected_ipd": proj,
                                         "floor_ipd": m.get("floor_ipd")}
            m.setdefault("burn_allowed", []).append(key)
        cum[mkt] = cum.get(mkt, 0.0) + removed
        return True

    def market_of(a: M.Action) -> tuple[Optional[str], Optional[dict]]:
        mkt = D.cell_market(a.cell)
        return mkt, (feas.get("markets") or {}).get(mkt or "")

    def tight(a: M.Action) -> bool:
        return _is_tighten({"rule_id": a.rule_id.value, "direction": a.direction.value, "evidence": a.evidence})

    # Gói nguyên tử có bước siết volume (S3): phán quyết một lần theo bước siết, áp cho cả gói.
    group_ok: dict[str, bool] = {}
    out: list[M.Action] = []
    for a in actions:
        if a.group_id:
            gid = a.group_id
            if gid not in group_ok:
                members = [x for x in actions if x.group_id == gid]
                heads = [x for x in members if x.rule_id in GROUP_TIGHTEN_RULES and tight(x)]
                ok = True
                for x in heads:
                    mkt, m = market_of(x)
                    if m is not None and not judge(x, m, mkt, " — bỏ cả gói (không tạo bản Exact)"):
                        ok = False
                        break
                group_ok[gid] = ok
            if group_ok[gid]:
                out.append(a)
            continue
        mkt, m = market_of(a)
        if m is None or not tight(a):
            out.append(a)
            continue
        if judge(a, m, mkt):
            out.append(a)
    return out


# ----------------------------------------------------------------------------------------------- P5 đối chứng
def keep_control(actions: list[M.Action], facts: M.Facts, state: Any, bundle: M.Bundle, *, now: datetime,
                 skipped: list) -> list[M.Action]:
    """Mỗi (ô × cấp thực thể) có ≥ 2 thực thể đang chạy (bật, có chi 14 ngày): nếu lệnh hôm nay (không phải phanh an
    toàn / hoàn / nhóm nguyên tử) đổi HẾT các thực thể chưa bị đổi trong cửa sổ theo dõi → bỏ lệnh trên thực thể chi
    ít nhất để nó làm đối chứng (watch không rơi vào KHÔNG ĐỐI CHỨNG)."""
    v = D.View(facts)
    win = int(bundle.p("watch.window_days", 14) or 14)
    recent = {D.action_entity_key(a) for a in D.executed_actions(state)
              if (D.exec_time(a) or now) >= now - timedelta(days=win)}
    level_kind = {"keyword": M.EntityKind.KEYWORD, "adgroup": M.EntityKind.ADGROUP, "campaign": M.EntityKind.CAMPAIGN}
    active: dict[tuple[str, str], set[str]] = {}
    for lvl, kind in level_kind.items():
        for key, e in D.entities_of(facts, kind):
            if not D.is_enabled(e) or v.stat(lvl, key, 14)["spend"] <= 0:
                continue
            mkt, ct = D.entity_market_ctype(facts, e)
            cell = D.cell_key(mkt, ct)
            if cell:
                active.setdefault((cell, lvl), set()).add(key)
    touch: dict[tuple[str, str], list[M.Action]] = {}
    for a in actions:
        if a.rule_id in SAFE_RULES or a.group_id or a.op != M.Op.SET or not a.cell:
            continue
        g = (a.cell, _entity_level(a))
        if a.entity.key() in active.get(g, set()):
            touch.setdefault(g, []).append(a)
    drop: set[int] = set()
    for g, acts in touch.items():
        act = active.get(g, set())
        pool = act - recent
        if len(act) < 2 or not pool or not pool <= {a.entity.key() for a in acts}:
            continue
        cands = [a for a in acts if a.entity.key() in pool]
        a0 = min(cands, key=lambda a: (v.stat(g[1], a.entity.key(), 14)["spend"], a.entity.key()))
        drop.add(id(a0))
        skipped.append({"entity_key": a0.entity.key(), "rule_id": a0.rule_id.value,
                        "reason_vi": f"{a0.rule_id.value}: giữ làm thực thể ĐỐI CHỨNG của ô {g[0]} (mọi thực thể khác "
                                     "cùng cấp đang/sắp bị đổi) — để chấm được kết quả các thay đổi"})
    return [a for a in actions if id(a) not in drop]


# ----------------------------------------------------------------------------------------------- P3 đề xuất xem lại KPI
def review_id(code: str, today: date, idx: int, direction: str, option: str) -> str:
    return f"{M.ACTION_PREFIX}-{code}-{today.strftime('%Y%m%d')}-9{idx % 100:02d}{OPTION_DIGIT[(direction, option)]}"


def review_since(lines: Iterable[dict], now: datetime, days: float) -> datetime:
    """Mốc "đã gửi phiếu xem lại KPI gần đây": now − review_renotify_days. Bàn giao máy (MAIL-ACTIVATION-3, 15/11/2026):
    phiếu ĐỨNG TRƯỚC dòng IMPORT cuối là của máy giữ khoá trước (mã DUYET ký khoá máy cũ — máy này không kiểm được) ⇒
    không tính là "đã gửi gần đây": mốc dời tới lúc nhập sổ → máy này gửi phiếu mới ngay nếu còn cần."""
    since = now - timedelta(days=float(days))
    imp_at = max((t for t in (_ts(r.get("ts")) for r in lines or [] if r.get("event") == "IMPORT") if t is not None),
                 default=None)
    return imp_at if imp_at is not None and imp_at > since else since


def _notified_recent(lines: Iterable[dict], code: str, market: str, since: datetime) -> bool:
    for rec in lines or []:
        if rec.get("event") != M.LedgerEvent.NOTIFIED.value or rec.get("product") != code:
            continue
        sc = rec.get("scope") or {}
        if sc.get("kind") != REVIEW_KIND or sc.get("market") != market:
            continue
        t = _ts(rec.get("ts"))
        if t is not None and t >= since:
            return True
    return False


def reviews(feas: dict, dec: dict, lines: Iterable[dict], bundle: M.Bundle, alloc: Optional[M.Allocation], *,
            now: datetime, today: date) -> list[dict]:
    """Đề xuất xem lại KPI theo thị trường. NÂNG (UP): INFEASIBLE liên tục ≥ review_after_infeasible_days — 3 phương
    án có số (lõi kpi_review_options; phương án c tính lại ở cấp SẢN PHẨM). SIẾT (DOWN): FEASIBLE ≥ min_days, cận
    trên 80% CPI 14 VÀ 28 ngày (đủ 28 ngày có chi) ≤ (1 − kpi_down_margin) × KPI, dự phóng chi ≥ kpi_down_min_pace × ngân sách, không sụp. Bỏ
    thị trường đã quyết trong tháng / đã gửi trong review_renotify_days ngày. Mỗi phương án một scope DUYET."""
    if not feas or not feas.get("enabled") or alloc is None:
        return []
    P = params(bundle)
    lines = list(lines or [])
    code = bundle.product
    ttl = min(now + timedelta(days=float(P["review_ttl_days"])), month_end_utc(today, bundle.timezone))
    since = review_since(lines, now, float(P["review_renotify_days"]))
    dim = calendar.monthrange(today.year, today.month)[1]
    days_left = dim - today.day + 1
    budget = float(bundle.budget_month)
    buf = float(bundle.p("budget.cpi_buffer_x_kpi", 0.95) or 0.95)
    out: list[dict] = []
    mkts = sorted((feas.get("markets") or {}).keys())
    for idx, mkt in enumerate(mkts, start=1):
        m = feas["markets"][mkt]
        if mkt in (dec.get("decided") or {}) or _notified_recent(lines, code, mkt, since):
            continue
        k, kc = float(m["kpi"]), float(m["kpi_control"])
        opts: dict[str, dict] = {}
        direction = None
        if m.get("review_due") and m.get("baseline_ipd"):
            direction = "UP"
            cv = m.get("_curve")
            try:
                ro = F.kpi_review_options(kpi=k, volume_plan_ipd=float(m["baseline_ipd"]),
                                          curve=cv if cv is not None and cv.usable else None, kpi_control=kc,
                                          cpi_now=m.get("cpi14"), ipd_now=(m.get("installs14") or 0) / 14.0 or None,
                                          monthly_budget=budget, days_in_month=dim, spend_mtd=alloc.spend_mtd,
                                          days_left=days_left, policy=P)
            except ValueError:
                continue
            a, b = ro["options"]["a"], ro["options"]["b"]
            if a.get("new_kpi") is not None:
                nk = round_down(float(a["new_kpi"]))
                if nk > k + 0.005:
                    opts["A"] = {"kpi_new": nk, "kpi_up_pct": (nk / k - 1.0), "clipped": bool(a.get("clipped")),
                                 "volume": a.get("volume"), "volume_lo80": a.get("volume_lo80"),
                                 "volume_hi80": a.get("volume_hi80")}
            x = b.get("volume")
            if x is not None and x >= 0:
                opts["B"] = {"accept_ipd": float(x), "volume_lo80": b.get("volume_lo80"),
                             "volume_hi80": b.get("volume_hi80"), "spend_pd": b.get("spend_pd")}
                rest_now = days_left * float(m.get("spend7_pd") or 0.0)
                nb = float(alloc.projection_month) - rest_now + days_left * float(x) * k
                nb = round_down(max(float(alloc.spend_mtd), nb))
                if nb < budget - 0.005:
                    opts["C"] = {"budget_new": nb, "budget_now": budget, "budget_pct": nb / budget if budget else None}
            info = {"feasible_cpi": (ro.get("feasible") or {}).get("cpi"),
                    "feasible_cpi_lo80": (ro.get("feasible") or {}).get("cpi_lo80"),
                    "feasible_cpi_hi80": (ro.get("feasible") or {}).get("cpi_hi80"),
                    "curve_basis": (ro.get("curve") or {}).get("basis"), "epsilon": (ro.get("curve") or {}).get("epsilon"),
                    "epsilon_ci": (ro.get("curve") or {}).get("epsilon_ci"), "recommended": ro.get("recommended")}
        elif (m.get("state") == FEASIBLE and not m.get("collapse") and int(m.get("days28") or 0) >= 28
              and m.get("cpi28_hi80") is not None and m.get("cpi14_hi80") is not None
              and max(float(m["cpi28_hi80"]), float(m["cpi14_hi80"])) <= (1.0 - float(P["kpi_down_margin"])) * k
              and float(alloc.projection_pct) >= float(P["kpi_down_min_pace"]) and m.get("kpi_source") == "control"):
            direction = "DOWN"
            hi = max(float(m["cpi28_hi80"]), float(m["cpi14_hi80"]))
            nk = max(round_up(hi / buf), round_up((1.0 - float(P["kpi_down_max_pct"]) / 100.0) * k))
            if nk < k - 0.005:
                opts["A"] = {"kpi_new": nk, "kpi_down_pct": (1.0 - nk / k)}
            info = {"cpi28_hi80": m.get("cpi28_hi80"), "cpi14_hi80": m.get("cpi14_hi80"),
                    "projection_pct": alloc.projection_pct}
        if not direction or not opts:
            continue
        props = []
        for opt in sorted(opts):
            pid = review_id(code, today, idx, direction, opt)
            tier = OPTION_TIER[(direction, opt)].value
            scope = {"verb": "DUYET", "kind": REVIEW_KIND, "product": code, "proposal_id": pid,
                     "review_id": review_id(code, today, idx, direction, "A")[:-1], "market": mkt,
                     "direction": direction, "option": opt, "kpi_control": kc, "kpi_now": k,
                     "month": today.strftime("%Y-%m"), "tier": tier,
                     "expires_at": ttl.isoformat(timespec="seconds"),
                     **{kk: vv for kk, vv in opts[opt].items() if kk in ("kpi_new", "budget_new", "accept_ipd")}}
            props.append({"proposal_id": pid, "option": opt, "tier": tier, "scope": scope,
                          "label_vi": OPTION_VI[(direction, opt)], **opts[opt]})
        out.append(F.clean({"market": mkt, "direction": direction, "kpi": k, "kpi_control": kc,
                            "cpi14": m.get("cpi14"), "cpi14_lo80": m.get("cpi14_lo80"),
                            "cpi14_hi80": m.get("cpi14_hi80"), "baseline_ipd": m.get("baseline_ipd"),
                            "ipd7": m.get("ipd7"), "infeasible_streak": m.get("infeasible_streak"),
                            "expires_at": ttl.isoformat(timespec="seconds"), "proposals": props, **info}))
    return out


def decision_entry(scope: dict, *, handle: str, now: datetime, tz: str) -> tuple[str, dict]:
    """(sự kiện, trường) của dòng sổ khi người DUYET một phương án xem lại KPI. Hạn = hết tháng của đề xuất."""
    try:
        y, mo = (int(x) for x in str(scope.get("month")).split("-"))
        end = month_end_utc(date(y, mo, 1), tz)
    except (TypeError, ValueError):
        end = now
    base = {"market": scope.get("market"), "month": scope.get("month"), "review_id": scope.get("review_id"),
            "proposal_id": scope.get("proposal_id"), "direction": scope.get("direction"),
            "option": scope.get("option"), "handle": handle, "tier": scope.get("tier"),
            "kpi_control": scope.get("kpi_control"), "expires_at": end.isoformat(timespec="seconds")}
    if scope.get("option") == "A":
        return M.LedgerEvent.KPI_OVERRIDE.value, {**base, "kpi": scope.get("kpi_new")}
    if scope.get("option") == "B":
        return M.LedgerEvent.KPI_DECISION.value, {**base, "accept_ipd": scope.get("accept_ipd")}
    return M.LedgerEvent.KPI_DECISION.value, {**base, "budget_new": scope.get("budget_new")}


def review_decided(lines: Iterable[dict], code: str, review: Any) -> bool:
    for rec in lines or []:
        if rec.get("event") in (M.LedgerEvent.KPI_OVERRIDE.value, M.LedgerEvent.KPI_DECISION.value) \
                and rec.get("product") == code and review and rec.get("review_id") == review:
            return True
    return False


# ----------------------------------------------------------------------------------------------- cảnh báo
def _week(today: date) -> str:
    y, w, _ = today.isocalendar()
    return f"{y}-W{w:02d}"


def alerts(feas: dict, *, today: date) -> list[dict]:
    """Cảnh báo P1: volume sụp (thư khẩn, khoá thị trường × tuần — tối đa 1 thư/tuần/thị trường); KPI không khả thi /
    giữ sàn / chống đốt tiền / thiếu tiêu (trong báo cáo ngày)."""
    out: list[dict] = []
    if not feas or not feas.get("enabled"):
        return out
    for mkt, m in sorted((feas.get("markets") or {}).items()):
        if m.get("collapse"):
            if m.get("collapse_reason") == "zero_spend":
                txt = f"Volume {mkt} sụp: {m['zero_spend_days']} ngày liên tục không chi đồng nào (mốc {fnum(m['baseline_ipd'], 1)} install/ngày)"
            else:
                txt = (f"Volume {mkt} sụp: {fnum(m['ipd7'], 1)} install/ngày trong 7 ngày = "
                       f"{fpct(m['ipd7'] / m['baseline_ipd'])}% mốc {fnum(m['baseline_ipd'], 1)} install/ngày")
            if m.get("state") == INFEASIBLE:
                txt += f" — KPI {fnum(m['kpi'])} USD không khả thi"
            out.append({"kind": "VOLUME_SUP", "urgent": True, "priority": "P1", "market": mkt,
                        "subject": f"collapse:{mkt}:{_week(today)}",
                        "text": txt + " — máy giữ sàn, không siết thêm; người xem lại KPI / ngân sách"})
        if m.get("state") == INFEASIBLE:
            out.append({"kind": "KPI_KHA_THI", "priority": "P1", "market": mkt, "subject": f"infeasible:{mkt}",
                        "text": f"KPI {mkt} {fnum(m['kpi'])} USD không khả thi: CPI 14 ngày {fnum(m.get('cpi14'))} USD "
                                f"(cận lạc quan {fnum(m.get('cpi14_lo80'))} USD) sau {m.get('tighten_steps')} bước siết; "
                                f"liên tục {m.get('infeasible_streak')} ngày — máy giữ ở sàn, chờ người xem lại KPI"})
        if m.get("floor_blocked"):
            out.append({"kind": "SAN_VOLUME", "priority": "P1", "market": mkt, "subject": f"floor:{mkt}",
                        "text": f"Giữ sàn volume {mkt} ({fnum(m.get('floor_ipd'), 1)} install/ngày): "
                                f"{len(m['floor_blocked'])} lệnh siết không tự chạy — người quyết"})
        if m.get("burn_allowed"):
            out.append({"kind": "CHONG_DOT_TIEN", "priority": "P1", "market": mkt, "subject": f"burn:{mkt}",
                        "text": f"{mkt}: {len(m['burn_allowed'])} lệnh siết vẫn chạy dù thị trường dưới sàn / KPI không "
                                f"khả thi vì CPI thực thể > {fnum(feas['params']['hard_max_cpi_x_kpi'])} × KPI "
                                "(chống đốt tiền)"})
    ud = feas.get("underdelivery") or {}
    if ud.get("flag"):
        mx = ud.get("max_spend_pd_at_kpi")
        out.append({"kind": "THIEU_TIEU", "priority": "P1", "subject": "underdelivery",
                    "text": f"Thiếu tiêu ngân sách {ud.get('pace_streak_days')} ngày liên tục: chi thêm không mua được "
                            f"install dưới KPI (CPI biên cận dưới {fnum(ud.get('marginal_cpi_lo80'))} USD)"
                            + (f"; chi tối đa ở KPI ≈ {fnum(mx)} USD/ngày = {fnum(ud.get('max_spend_pct_plan'), 0)}% kế hoạch"
                               if mx is not None and ud.get("max_spend_pct_plan") is not None else "")
                            + " — người chọn nâng KPI hoặc giảm ngân sách tháng"})
    return out


def public(feas: Optional[dict]) -> Optional[dict]:
    """Bản JSON được của kết quả đánh giá (bỏ đối tượng Curve)."""
    if not feas:
        return feas
    mk = {m: {k: v for k, v in d.items() if not k.startswith("_")} for m, d in (feas.get("markets") or {}).items()}
    return F.clean({**{k: v for k, v in feas.items() if k != "markets"}, "markets": mk})
