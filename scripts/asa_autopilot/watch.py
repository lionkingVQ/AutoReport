"""watch — chấm mọi thay đổi đã áp khi đủ cửa sổ: GIỮ / BIÊN / HOÀN (+ tự sinh lệnh hoàn).

    evaluate(facts, ledger_state, bundle, *, today) -> list[WatchResult]

Cách chấm (plan §6, policy.watch):
- Chỉ xét action đã áp (EXECUTED / ALREADY_APPLIED), chưa bị hoàn, chưa có WATCH_RESULT CUỐI, và đã qua
  `eval_after_days` tính từ ngày chạy (múi giờ org) tới `today`. Không chấm chính các lệnh hoàn (ROLLBACK_RULES).
- Cửa sổ TRƯỚC = 14 ngày trước ngày chạy; cửa sổ SAU = từ ngày chạy + 1, dài min(14, số ngày dữ liệu đã có),
  cắt sớm nếu cùng thực thể × trường có lệnh khác chạy sau đó (tránh lẫn tác động). So bằng TRUNG BÌNH NGÀY.
- Đối chứng = thực thể CÙNG Ô, CÙNG CẤP, không bị máy đổi (chính nó hoặc camp/ad group cha) và không bị
  người sửa trong khung trước+sau. Không có đối chứng ⇒ NO_CONTROL (không học, không hoàn).
- Lệnh tăng chi (UP): CPI biên ròng = Δspend ròng ÷ Δinstall ròng (ròng = trừ phần đối chứng tự biến động);
  > revert_full_marginal_x_kpi × KPI ô ⇒ REVERT; > revert_half_marginal_x_kpi × KPI ô ⇒ MARGINAL (hoàn nửa).
- Lệnh giảm chi (DOWN) / trung tính: install ròng giảm > revert_min_cpi_delta mà CPI ròng không giảm ⇒ REVERT;
  giảm > keep_max_cpi_delta mà CPI ròng không giảm tương xứng ⇒ MARGINAL (giữ, bộ nhớ ghi sàn).
- Thay đổi bid theo chiều GIẢM: thêm tín hiệu phụ `asa_bid_watch.verdict()` (ΔCPT, Δimpr, Δinstall; chỉ khi
  cửa sổ trước ≥ MIN_BASE_TAPS lượt bấm): ĐỎ ⇒ REVERT, VÀNG ⇒ ít nhất MARGINAL. KHÔNG áp cho bid TĂNG — bộ
  ngưỡng đó hiệu chỉnh cho lệnh hạ bid; tăng bid thì CPT tăng là cơ chế, phép CPI biên ở trên đã chấm.
- Tạm dừng / negative (thực thể không còn số sau khi đổi): chấm ở cấp Ô (cả ô trước vs sau), không đối chứng.
- Thứ mới (is_experiment): chấm `win_condition`; thua (sau eval ngày, hoặc sớm khi tiêu ≥ spend_x_kpi × KPI mà
  CPI > cpi_x_kpi × KPI) ⇒ lệnh S6_PAUSE_LOSER tạm dừng thực thể. SPEC v3: win_condition chuẩn hoá MỘT lược đồ
  {eval_days, kill_spend_x_kpi, kill_cpi_x_kpi, max_cpi_x_kpi, min_installs} (normalize_win_condition), đọc cả bản cũ.
- SPEC v3 §B.4: thang ngân sách R5 của bot chấm bằng budget_ladder.ladder_verdict (ladder_results) — CPI7 > KPI ô sau
  bước cuối hoặc CPI14 tăng quá clamp(r_max, 5%, 15%) ⇒ W_REVERT cả thang về mốc + điểm bão hoà. Test key content
  chấm ở testing_asa (CI80, loại term BRAND), không ở đây.
- REVERT ⇒ lệnh W_REVERT (before = after cũ, after = before cũ, chiều tính lại theo chi tiêu); MARGINAL của lệnh
  UP trên trường tiền ⇒ W_HALF_REVERT về giữa. CHỈ hoàn khi giá trị hiện biết (facts.entities) vẫn = after cũ;
  người đã sửa / không biết giá trị hiện tại ⇒ không hoàn, ghi note.

Số và câu lý do tất định (cùng sổ + cùng facts ⇒ cùng kết quả). Không gọi mạng, không ghi file.
run.py ghi mỗi WatchResult vào sổ bằng `ledger.entry("WATCH_RESULT", product=..., **ledger_fields(wr))`.
"""
from __future__ import annotations

import math
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from typing import Any, Callable, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402

FINAL_VERDICTS = frozenset({M.Verdict.KEEP, M.Verdict.MARGINAL, M.Verdict.REVERT, M.Verdict.NO_CONTROL})
BID_FIELDS = frozenset({M.Field.BID, M.Field.DEFAULT_BID})
WATCHABLE_STATES = frozenset({M.ActionState.EXECUTED.value, M.ActionState.ALREADY_APPLIED.value})
CHANGED_STATES = frozenset(s.value for s in (M.ActionState.EXECUTED, M.ActionState.ALREADY_APPLIED,
                                             M.ActionState.VERIFIED, M.ActionState.ROLLED_BACK,
                                             M.ActionState.REVERTED_BY_HUMAN))
LEVEL_OF_KIND = {M.EntityKind.CAMPAIGN: "campaign", M.EntityKind.ADGROUP: "adgroup",
                 M.EntityKind.KEYWORD: "keyword", M.EntityKind.AD: "adgroup", M.EntityKind.NEGATIVE: "keyword"}
BEFORE_DAYS = 14
MAX_AFTER_DAYS = 14
_EPS = 1e-9


# ----------------------------------------------------------------------------------------------- tiện ích chung


def fmt(x: Any, d: int = 2) -> str:
    """Số kiểu Việt: dấu phẩy thập phân, dấu chấm hàng nghìn."""
    if x is None:
        return "—"
    if isinstance(x, float) and (math.isinf(x) or math.isnan(x)):
        return "∞" if (isinstance(x, float) and math.isinf(x)) else "—"
    s = f"{float(x):,.{d}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def pct(x: Optional[float], d: int = 0) -> str:
    if x is None or (isinstance(x, float) and (math.isinf(x) or math.isnan(x))):
        return "—"
    return f"{'+' if x >= 0 else '−'}{fmt(abs(x) * 100, d)}%"


def tzinfo_of(tz: str):
    if not tz or tz.upper() in ("UTC", "ETC/UTC", "Z"):
        return timezone.utc
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(tz)
    except Exception as e:  # noqa: BLE001
        raise M.ConfigError(f"múi giờ org không đọc được: {tz!r} ({e})") from e


def parse_ts(v: Any) -> Optional[datetime]:
    if v is None or v == "":
        return None
    if isinstance(v, datetime):
        return v if v.tzinfo else v.replace(tzinfo=timezone.utc)
    if isinstance(v, date):
        return datetime(v.year, v.month, v.day, tzinfo=timezone.utc)
    try:
        s = str(v).strip().replace("Z", "+00:00")
        d = datetime.fromisoformat(s)
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except Exception:  # noqa: BLE001
        return None


def local_day(ts: datetime, tz: str) -> date:
    return ts.astimezone(tzinfo_of(tz)).date()


def _get(obj: Any, name: str, default: Any = None) -> Any:
    if isinstance(obj, dict):
        return obj.get(name, default)
    return getattr(obj, name, default)


def _enum(cls, v: Any, default=None):
    if isinstance(v, cls):
        return v
    try:
        return cls(v)
    except Exception:  # noqa: BLE001
        return default


def _num(v: Any) -> Optional[float]:
    try:
        if v is None or v == "":
            return None
        f = float(v)
        return None if math.isnan(f) else f
    except Exception:  # noqa: BLE001
        return None


def norm_status(v: Any) -> Optional[str]:
    if v is None:
        return None
    s = str(v).strip().upper()
    return {"ACTIVE": "ENABLED", "ENABLED": "ENABLED", "RUNNING": "ENABLED", "PAUSED": "PAUSED",
            "PAUSE": "PAUSED", "INACTIVE": "PAUSED"}.get(s, s)


def same_value(field: M.Field, a: Any, b: Any) -> bool:
    if field in M.MONEY_FIELDS:
        fa, fb = _num(a), _num(b)
        if fa is None or fb is None:
            return fa is None and fb is None
        return abs(fa - fb) <= 0.005 + _EPS
    if field == M.Field.STATUS:
        return norm_status(a) == norm_status(b)
    if field == M.Field.SEARCH_MATCH:
        return _as_bool(a) == _as_bool(b)
    return a == b


def _as_bool(v: Any) -> Optional[bool]:
    if v is None:
        return None
    if isinstance(v, bool):
        return v
    s = str(v).strip().lower()
    if s in ("true", "1", "yes", "on"):
        return True
    if s in ("false", "0", "no", "off"):
        return False
    return None


def spend_direction(field: M.Field, before: Any, after: Any) -> M.Direction:
    """Chiều CHI TIÊU của việc đổi field từ before → after."""
    if field in M.MONEY_FIELDS:
        fb, fa = _num(before), _num(after)
        if fb is None or fa is None:
            return M.Direction.UP          # nghi ngờ → xử như UP (guard chặt hơn)
        return M.Direction.UP if fa > fb else M.Direction.DOWN
    if field == M.Field.STATUS:
        return M.Direction.UP if norm_status(after) == "ENABLED" else M.Direction.DOWN
    if field == M.Field.SEARCH_MATCH:
        return M.Direction.UP if _as_bool(after) else M.Direction.DOWN
    return M.Direction.NONE


def ref_from_dict(e: dict[str, Any]) -> M.EntityRef:
    def s(v):
        return None if v in (None, "") else str(v)
    return M.EntityRef(kind=M.EntityKind(e["kind"]), campaign_id=str(e["campaign_id"]),
                       adgroup_id=s(e.get("adgroup_id")), keyword_id=s(e.get("keyword_id")),
                       text=e.get("text"), match_type=e.get("match_type"))


def history_of(a: dict[str, Any]) -> list[dict[str, Any]]:
    return list(a.get("history") or [])


def watch_lines(a: dict[str, Any]) -> list[dict[str, Any]]:
    return [h for h in history_of(a) if h.get("event") == M.LedgerEvent.WATCH_RESULT.value]


def line_field(line: dict[str, Any], name: str, default: Any = None) -> Any:
    """Đọc một trường của dòng sổ — chấp nhận dạng phẳng hoặc lồng trong metrics/payload."""
    if name in line:
        return line[name]
    for sub in ("metrics", "payload", "data"):
        d = line.get(sub)
        if isinstance(d, dict) and name in d:
            return d[name]
    return default


def has_final_watch(a: dict[str, Any]) -> bool:
    for h in watch_lines(a):
        fin = line_field(h, "final")
        if fin is None:
            v = _enum(M.Verdict, line_field(h, "verdict"))
            fin = v in FINAL_VERDICTS
        if fin:
            return True
    return False


def executed_at(a: dict[str, Any]) -> Optional[datetime]:
    ts = parse_ts(a.get("executed_at"))
    if ts:
        return ts
    for h in history_of(a):
        if h.get("event") in (M.LedgerEvent.EXECUTED.value, M.LedgerEvent.ALREADY_APPLIED.value):
            ts = parse_ts(h.get("ts"))
            if ts:
                return ts
    return None


def created_id(a: dict[str, Any]) -> Optional[str]:
    for src in [a] + history_of(a)[::-1]:
        v = src.get("created_id") or (src.get("write") or {}).get("created_id") if isinstance(src, dict) else None
        if v:
            return str(v)
    return None


def effective_ref(a: dict[str, Any]) -> Optional[M.EntityRef]:
    """Ref của thực thể action đụng tới; với CREATE dùng id Apple trả về (created_id)."""
    try:
        ref = ref_from_dict(a["entity"])
    except Exception:  # noqa: BLE001
        return None
    if _enum(M.Op, a.get("op")) == M.Op.CREATE:
        cid = created_id(a)
        if not cid:
            return None
        if ref.kind == M.EntityKind.CAMPAIGN:
            ref = M.EntityRef(ref.kind, cid)
        elif ref.kind == M.EntityKind.ADGROUP:
            ref = M.EntityRef(ref.kind, ref.campaign_id, cid)
        else:
            ref = M.EntityRef(ref.kind, ref.campaign_id, ref.adgroup_id, cid, ref.text, ref.match_type)
    return ref


# ----------------------------------------------------------------------------------------------- số theo cửa sổ


def _daily(facts: Any):
    import pandas as pd
    df = _get(facts, "daily")
    if df is None or len(df) == 0:
        return pd.DataFrame(columns=["date", "level", "entity_key", "campaign_id", "adgroup_id", "keyword_id",
                                     "market", "ctype", "impressions", "taps", "installs", "spend"])
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"]).dt.date
    for c in ("entity_key", "campaign_id", "adgroup_id", "keyword_id", "level", "market", "ctype"):
        if c in df.columns:
            df[c] = df[c].astype(object).where(df[c].notna(), "").astype(str)
        else:
            df[c] = ""
    for c in ("impressions", "taps", "installs", "spend"):
        df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0.0) if c in df.columns else 0.0
    df["cell"] = df["market"] + "|" + df["ctype"]
    return df


def summarize(rows, start: date, end: date) -> dict[str, float]:
    days = max((end - start).days + 1, 0)
    if days == 0 or rows is None or len(rows) == 0:
        sub = None
    else:
        sub = rows[(rows["date"] >= start) & (rows["date"] <= end)]
    out = {"days": float(days)}
    for c in ("installs", "spend", "taps", "impressions"):
        out[c] = float(sub[c].sum()) if sub is not None and len(sub) else 0.0
        out[c + "_pd"] = out[c] / days if days else 0.0
    out["cpi"] = out["spend"] / out["installs"] if out["installs"] > 0 else None
    out["cpt"] = out["spend"] / out["taps"] if out["taps"] > 0 else None
    return out


def _ratio(a: float, b: float) -> Optional[float]:
    return a / b if b > _EPS else None


def entity_rows(df, ref: M.EntityRef):
    lvl = LEVEL_OF_KIND.get(ref.kind, "keyword")
    key = ref.key()
    sub = df[(df["level"] == lvl) & (df["entity_key"] == key)]
    if len(sub) == 0:                                   # dự phòng: khớp theo id
        if ref.kind == M.EntityKind.KEYWORD and ref.keyword_id:
            sub = df[(df["level"] == lvl) & (df["keyword_id"] == str(ref.keyword_id))]
        elif ref.kind == M.EntityKind.ADGROUP and ref.adgroup_id:
            sub = df[(df["level"] == lvl) & (df["adgroup_id"] == str(ref.adgroup_id))]
        elif ref.kind == M.EntityKind.CAMPAIGN:
            sub = df[(df["level"] == lvl) & (df["campaign_id"] == str(ref.campaign_id))]
    return sub


# ----------------------------------------------------------------------------------------------- tín hiệu phụ asa_bid_watch

_BID_WATCH: dict[str, Any] = {}


def load_bid_verdict(product: str) -> tuple[Optional[Callable], Decimal]:
    """Import trễ scripts/asa_bid_watch.py (verdict + MIN_BASE_TAPS). Module đó chốt sản phẩm lúc import
    (product.focus) nên đặt tạm PROJECT_CODE = sản phẩm đang chấm. Lỗi import ⇒ (None, 300): bỏ tín hiệu phụ."""
    if "mod" not in _BID_WATCH:
        saved = os.environ.get("PROJECT_CODE")
        os.environ["PROJECT_CODE"] = product
        try:
            import asa_bid_watch as bw  # noqa: WPS433
            _BID_WATCH["mod"] = bw
        except BaseException:  # noqa: BLE001  (module cũ gọi SystemExit khi thiếu khai báo)
            _BID_WATCH["mod"] = None
        finally:
            if saved is None:
                os.environ.pop("PROJECT_CODE", None)
            else:
                os.environ["PROJECT_CODE"] = saved
    bw = _BID_WATCH["mod"]
    if bw is None:
        return None, Decimal("300")
    return bw.verdict, Decimal(str(getattr(bw, "MIN_BASE_TAPS", 300)))


def _dec(x: Optional[float]) -> Optional[Decimal]:
    return None if x is None else Decimal(str(round(x, 6)))


# ----------------------------------------------------------------------------------------------- id lệnh hoàn


def _next_id(state: Any, code: str, day: date, taken: set[str]) -> str:
    try:
        from asa_autopilot.core import ledger as L
        nid = L.next_action_id(state, code, day, prefix=M.ACTION_PREFIX, taken=tuple(taken))
        if nid and nid not in taken:
            return nid
    except Exception:  # noqa: BLE001  (core chưa dựng / chữ ký khác → bộ sinh cục bộ cùng khuôn)
        pass
    base = f"{M.ACTION_PREFIX}-{code}-{day:%Y%m%d}-"
    used = set(taken) | set((_get(state, "actions") or {}).keys())
    n = 0
    for k in used:
        m = re.match(re.escape(base) + r"(\d+)$", str(k))
        if m:
            n = max(n, int(m.group(1)))
    return f"{base}{n + 1:02d}"


# ----------------------------------------------------------------------------------------------- KPI ô


def cell_kpi(a: dict[str, Any], bundle: Any) -> float:
    ev = a.get("evidence") or {}
    for k in ("kpi_cell", "cell_kpi"):
        v = _num(ev.get(k))
        if v and v > 0:
            return v
    cell = a.get("cell") or ""
    market = cell.split("|", 1)[0] if cell else ""
    by_mkt = (_get(bundle, "control") or {}).get("kpi_cpi_by_market") or {}
    v = _num(by_mkt.get(market)) if market else None
    if v and v > 0:
        return v
    v = _num(_get(bundle, "kpi_cpi"))
    if not v or v <= 0:
        raise M.ConfigError("thiếu KPI CPI (control.kpi_cpi) — watch không chấm được")
    return v


def _p(bundle: Any, dotted: str, default: Any) -> Any:
    fn = getattr(bundle, "p", None)
    if callable(fn):
        return fn(dotted, default)
    cur: Any = _get(bundle, "policy") or {}
    for part in dotted.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return default
        cur = cur[part]
    return cur


# ----------------------------------------------------------------------------------------------- tập "bị đổi"


def _changed_marks(state: Any, tz: str) -> list[dict[str, Any]]:
    out = []
    for aid, a in (_get(state, "actions") or {}).items():
        if str(a.get("state")) not in CHANGED_STATES:
            continue
        ts = executed_at(a)
        ref = effective_ref(a)
        if ts is None or ref is None:
            continue
        out.append({"id": aid, "day": local_day(ts, tz), "ts": ts, "key": ref.key(), "kind": ref.kind,
                    "cid": ref.campaign_id, "agid": ref.adgroup_id, "field": a.get("field")})
    return out


def _human_marks(state: Any, tz: str) -> list[dict[str, Any]]:
    out = []
    for h in (_get(state, "human_edits") or []):
        ts = parse_ts(h.get("ts"))
        if ts is not None:
            out.append({"key": str(h.get("entity_key") or ""), "day": local_day(ts, tz), "field": h.get("field")})
    return out


def _touched(marks, hmarks, *, key: str, cid: str, agid: str, start: date, end: date) -> bool:
    for m in marks:
        if not (start <= m["day"] <= end):
            continue
        if m["key"] == key:
            return True
        if m["kind"] == M.EntityKind.CAMPAIGN and m["cid"] == cid:
            return True
        if m["kind"] == M.EntityKind.ADGROUP and agid and m["agid"] == agid:
            return True
    for h in hmarks:
        if start <= h["day"] <= end and (h["key"] == key or key.startswith(h["key"] + "/")):
            return True
    return False


# ----------------------------------------------------------------------------------------------- phán


def _order(v: M.Verdict) -> int:
    return {M.Verdict.KEEP: 0, M.Verdict.MARGINAL: 1, M.Verdict.REVERT: 2}.get(v, -1)


def _judge_numeric(a, bundle, ref, field, direction, df, b0, b1, a0, a1, marks, hmarks, kpi, bid_verdict):
    """Trả (verdict, metrics, lý do ngắn)."""
    min_inst = float(_p(bundle, "watch.min_installs", 10))
    keep_max = float(_p(bundle, "watch.keep_max_cpi_delta", 0.10))
    rev_min = float(_p(bundle, "watch.revert_min_cpi_delta", 0.25))
    full_x = float(_p(bundle, "rules.R5_scale.revert_full_marginal_x_kpi", 1.20))
    half_x = float(_p(bundle, "rules.R5_scale.revert_half_marginal_x_kpi", 1.00))

    after_v = a.get("after")
    cell_mode = (field == M.Field.STATUS and norm_status(after_v) == "PAUSED" and direction == M.Direction.DOWN) \
        or (_enum(M.Op, a.get("op")) == M.Op.CREATE and ref.kind == M.EntityKind.NEGATIVE)
    lvl = LEVEL_OF_KIND.get(ref.kind, "keyword")
    cell = a.get("cell") or ""
    if cell_mode:
        subj = df[(df["level"] == lvl) & (df["cell"] == cell)] if cell else df.iloc[0:0]
    else:
        subj = entity_rows(df, ref)
    sb, sa = summarize(subj, b0, b1), summarize(subj, a0, a1)
    m: dict[str, Any] = {"mode": "cell" if cell_mode else "entity", "kpi_cell": kpi,
                         "window_before": [b0.isoformat(), b1.isoformat()],
                         "window_after": [a0.isoformat(), a1.isoformat()],
                         "installs_before": sb["installs"], "installs_after": sa["installs"],
                         "spend_before": round(sb["spend"], 2), "spend_after": round(sa["spend"], 2),
                         "cpi_before": None if sb["cpi"] is None else round(sb["cpi"], 4),
                         "cpi_after": None if sa["cpi"] is None else round(sa["cpi"], 4),
                         "cpt_before": None if sb["cpt"] is None else round(sb["cpt"], 4),
                         "cpt_after": None if sa["cpt"] is None else round(sa["cpt"], 4),
                         "impressions_before": sb["impressions"], "impressions_after": sa["impressions"]}

    # đủ mẫu? (lệnh UP tiêu nhiều mà install ít cũng là bằng chứng đủ)
    if sb["installs"] < min_inst or (sa["installs"] < min_inst and sa["spend"] < min_inst * kpi):
        return M.Verdict.INSUFFICIENT, m, (f"install trước {fmt(sb['installs'], 0)} / sau {fmt(sa['installs'], 0)}"
                                           f" < {fmt(min_inst, 0)} — chưa đủ mẫu")

    # đối chứng
    if cell_mode:
        r_inst = r_spend = r_cpi = 1.0
        m["control_n"] = 0
    else:
        key = ref.key()
        same = df[(df["level"] == lvl) & (df["cell"] == cell) & (df["entity_key"] != key)] if cell else df.iloc[0:0]
        ctrl_keys = []
        for ek, g in same.groupby("entity_key"):
            row = g.iloc[0]
            if _touched(marks, hmarks, key=ek, cid=str(row["campaign_id"]), agid=str(row["adgroup_id"]),
                        start=b0, end=a1):
                continue
            ctrl_keys.append(ek)
        ctrl = same[same["entity_key"].isin(ctrl_keys)]
        cb, ca = summarize(ctrl, b0, b1), summarize(ctrl, a0, a1)
        r_inst, r_spend = _ratio(ca["installs_pd"], cb["installs_pd"]), _ratio(ca["spend_pd"], cb["spend_pd"])
        m["control_n"] = len(ctrl_keys)
        m["control_installs_before"], m["control_installs_after"] = cb["installs"], ca["installs"]
        m["control_spend_before"], m["control_spend_after"] = round(cb["spend"], 2), round(ca["spend"], 2)
        if not ctrl_keys or r_inst is None or r_spend is None or cb["cpi"] is None or ca["cpi"] is None:
            return M.Verdict.NO_CONTROL, m, "không có thực thể đối chứng cùng ô không bị đổi"
        r_cpi = ca["cpi"] / cb["cpi"]
        m["control_delta_installs"] = round(r_inst - 1.0, 4)
        m["control_delta_spend"] = round(r_spend - 1.0, 4)
        m["control_delta_cpi"] = round(r_cpi - 1.0, 4)

    exp_inst = sb["installs_pd"] * r_inst
    exp_spend = sb["spend_pd"] * r_spend
    net_inst = sa["installs_pd"] - exp_inst
    net_spend = sa["spend_pd"] - exp_spend
    net_inst_pct = net_inst / exp_inst if exp_inst > _EPS else None
    net_cpi = None
    if sb["cpi"] and sa["cpi"] is not None:
        net_cpi = (sa["cpi"] / sb["cpi"]) / r_cpi - 1.0
    elif sb["cpi"] and sa["installs"] == 0 and sa["spend"] > 0:
        net_cpi = float("inf")
    m.update({"net_d_installs_pd": round(net_inst, 4), "net_d_spend_pd": round(net_spend, 4),
              "net_d_installs_pct": None if net_inst_pct is None else round(net_inst_pct, 4),
              "net_d_cpi": None if net_cpi is None or math.isinf(net_cpi) else round(net_cpi, 4)})

    if direction == M.Direction.UP:
        if net_spend <= _EPS:
            m["marginal_cpi"] = None
            v, why = M.Verdict.KEEP, "chi ròng không tăng — không phát sinh phần tiền thêm"
        else:
            mcpi = net_spend / net_inst if net_inst > _EPS else float("inf")
            m["marginal_cpi"] = None if math.isinf(mcpi) else round(mcpi, 4)
            m["marginal_x_kpi"] = None if math.isinf(mcpi) else round(mcpi / kpi, 4)
            tag = (f"CPI biên ròng {fmt(mcpi)} USD = {fmt(mcpi / kpi)} × KPI ô {fmt(kpi)} USD"
                   if not math.isinf(mcpi) else "chi ròng tăng mà install ròng không tăng (CPI biên vô hạn)")
            if mcpi > full_x * kpi:
                v, why = M.Verdict.REVERT, f"{tag} > {fmt(full_x)} × KPI"
            elif mcpi > half_x * kpi:
                v, why = M.Verdict.MARGINAL, f"{tag} > {fmt(half_x)} × KPI"
            else:
                v, why = M.Verdict.KEEP, f"{tag} ≤ {fmt(half_x)} × KPI"
    else:
        drop = -(net_inst_pct or 0.0)
        cpi_not_down = net_cpi is None or net_cpi >= 0
        tag = f"install ròng {pct(net_inst_pct)}, CPI ròng {pct(net_cpi) if net_cpi is not None and not math.isinf(net_cpi) else '—'}"
        if drop > rev_min and cpi_not_down:
            v, why = M.Verdict.REVERT, f"{tag}: install giảm > {pct(rev_min)} mà CPI không giảm"
        elif drop > keep_max and (net_cpi is None or net_cpi > -keep_max):
            v, why = M.Verdict.MARGINAL, f"{tag}: install giảm > {pct(keep_max)}, CPI giảm không tương xứng"
        else:
            v, why = M.Verdict.KEEP, tag

    # tín hiệu phụ cho lệnh HẠ bid
    if field in BID_FIELDS and direction == M.Direction.DOWN and not cell_mode and bid_verdict is not None:
        fn, min_taps = bid_verdict
        if fn is not None and Decimal(str(sb["taps"])) >= min_taps:
            d_cpt = (sa["cpt"] / sb["cpt"] - 1.0) if sb["cpt"] and sa["cpt"] is not None else None
            d_impr = _ratio(sa["impressions_pd"], sb["impressions_pd"])
            d_new = _ratio(sa["installs_pd"], sb["installs_pd"])
            try:
                bv, reasons = fn(_dec(d_cpt), _dec(None if d_impr is None else d_impr - 1.0),
                                 _dec(None if d_new is None else d_new - 1.0), None)
            except Exception as e:  # noqa: BLE001
                bv, reasons = "", [f"lỗi tín hiệu phụ: {e}"]
            m["bid_watch"] = {"verdict": bv, "reasons": list(reasons),
                              "d_cpt": None if d_cpt is None else round(d_cpt, 4)}
            if bv == "ĐỎ" and _order(v) < _order(M.Verdict.REVERT):
                v, why = M.Verdict.REVERT, f"{why}; asa_bid_watch ĐỎ ({'; '.join(reasons)})"
            elif bv == "VÀNG" and _order(v) < _order(M.Verdict.MARGINAL):
                v, why = M.Verdict.MARGINAL, f"{why}; asa_bid_watch VÀNG ({'; '.join(reasons)})"
        elif fn is not None:
            m["bid_watch"] = {"verdict": None, "reasons": [f"lượt bấm trước {fmt(sb['taps'], 0)} < {min_taps}"]}
    return v, m, why


WIN_KEYS = ("eval_days", "kill_spend_x_kpi", "kill_cpi_x_kpi", "max_cpi_x_kpi", "min_installs")


def normalize_win_condition(wc: Any, kpi: Optional[float] = None) -> dict[str, Any]:
    """win_condition về MỘT lược đồ {eval_days, kill_spend_x_kpi, kill_cpi_x_kpi, max_cpi_x_kpi, min_installs} (SPEC v3
    §A.6.3 — sửa lệch khoá). Đọc cả bản cũ structure.win(): {metric, max (CPI tuyệt đối = KPI ô lúc tạo),
    eval_after_days, kill{spend_x_kpi, cpi_x_kpi, kpi}, on_fail} — `max` đổi sang bội số của KPI lúc tạo (kill.kpi, không
    có thì `kpi` truyền vào). Khoá thiếu → None (bên gọi lấy mặc định policy)."""
    wc = dict(wc or {}) if isinstance(wc, dict) else {}
    kill = wc.get("kill") if isinstance(wc.get("kill"), dict) else {}

    def first(*vals: Any) -> Optional[float]:
        for v in vals:
            x = _num(v)
            if x is not None:
                return x
        return None
    out: dict[str, Any] = {"eval_days": first(wc.get("eval_days"), wc.get("eval_after_days")),
                           "kill_spend_x_kpi": first(wc.get("kill_spend_x_kpi"), kill.get("spend_x_kpi")),
                           "kill_cpi_x_kpi": first(wc.get("kill_cpi_x_kpi"), kill.get("cpi_x_kpi")),
                           "max_cpi_x_kpi": first(wc.get("max_cpi_x_kpi")),
                           "min_installs": first(wc.get("min_installs"))}
    if out["max_cpi_x_kpi"] is None and _num(wc.get("max")) is not None:
        base = first(kill.get("kpi"), kpi)
        if base and base > 0:
            out["max_cpi_x_kpi"] = round(float(_num(wc.get("max"))) / base, 6)
    if out["eval_days"] is not None:
        out["eval_days"] = int(out["eval_days"])
    return out


def _judge_experiment(a, bundle, ref, df, start: date, end: date, elapsed: int, kpi: float):
    """Chấm thứ mới theo win_condition (lược đồ chuẩn hoá — đọc cả khoá mới lẫn khoá cũ của structure.win). Trả
    (verdict|None nếu chưa tới lúc, metrics, lý do)."""
    wc = normalize_win_condition(a.get("win_condition"), kpi)
    eval_days = int(wc.get("eval_days") or a.get("eval_after_days") or _p(bundle, "structure.new_thing_eval_days", 14))
    kill_spend_x = float(wc.get("kill_spend_x_kpi") or _p(bundle, "structure.new_thing_kill.spend_x_kpi", 5.0))
    kill_cpi_x = float(wc.get("kill_cpi_x_kpi") or _p(bundle, "structure.new_thing_kill.cpi_x_kpi", 1.5))
    max_cpi_x = float(wc.get("max_cpi_x_kpi") or 1.0)
    min_inst = float(wc.get("min_installs") if wc.get("min_installs") is not None else 1)
    rows = entity_rows(df, ref)
    s = summarize(rows, start, end) if end >= start else summarize(None, start, start)
    cpi = s["cpi"]
    m = {"mode": "experiment", "kpi_cell": kpi, "eval_days": eval_days, "elapsed_days": elapsed,
         "installs_after": s["installs"], "spend_after": round(s["spend"], 2),
         "cpi_after": None if cpi is None else round(cpi, 4), "win_condition": {
             "eval_days": eval_days, "max_cpi_x_kpi": max_cpi_x, "min_installs": min_inst,
             "kill_spend_x_kpi": kill_spend_x, "kill_cpi_x_kpi": kill_cpi_x}}
    cpi_txt = f"CPI {fmt(cpi)} USD" if cpi is not None else "0 install"
    if s["spend"] >= kill_spend_x * kpi and (cpi is None or cpi > kill_cpi_x * kpi):
        return M.Verdict.REVERT, m, (f"đã tiêu {fmt(s['spend'])} USD ≥ {fmt(kill_spend_x, 1)} × KPI ô {fmt(kpi)} USD, "
                                     f"{cpi_txt} > {fmt(kill_cpi_x, 1)} × KPI — thua sớm")
    if elapsed < eval_days:
        return None, m, "chưa tới ngày chấm"
    if s["installs"] < min_inst:
        return M.Verdict.REVERT, m, f"{fmt(s['installs'], 0)} install sau {eval_days} ngày < {fmt(min_inst, 0)} — không đạt"
    if cpi is not None and cpi > max_cpi_x * kpi:
        return M.Verdict.REVERT, m, f"{cpi_txt} > {fmt(max_cpi_x)} × KPI ô {fmt(kpi)} USD sau {eval_days} ngày — không đạt"
    return M.Verdict.KEEP, m, f"{cpi_txt}, {fmt(s['installs'], 0)} install sau {eval_days} ngày — đạt"


def _rollback_action(a, bundle, state, ref, field, *, rule: M.RuleId, new_after: Any, cur_value: Any,
                     reason: str, metrics: dict, day: date, taken: set[str]) -> M.Action:
    before = cur_value
    direction = spend_direction(field, before, new_after)
    step = None
    if field in M.MONEY_FIELDS and _num(before):
        step = round((float(new_after) - float(before)) / float(before), 4)
    aid = _next_id(state, _get(bundle, "product"), day, taken)
    taken.add(aid)
    return M.Action(
        action_id=aid, product=_get(bundle, "product"), rule_id=rule, entity=ref, field=field, op=M.Op.SET,
        before=before, after=new_after, direction=direction, cell=a.get("cell"), step_pct=step,
        reason_vi=reason, evidence={k: v for k, v in metrics.items() if not isinstance(v, (dict, list))},
        expectation={"metric": "cpi", "note": "trả về mức trước thay đổi"},
        eval_after_days=int(_p(bundle, "cooldown_days.after_rollback", 14)),
        parent_action_id=a.get("action_id"))


def _round_safe(x: float, direction: M.Direction) -> float:
    """Làm tròn 0,01 USD về phía an toàn: giảm chi → làm tròn xuống; tăng chi → làm tròn xuống (ít tiền hơn)."""
    return math.floor(x * 100 + _EPS) / 100.0


def evaluate(facts: Any, ledger_state: Any, bundle: Any, *, today: date,
             bid_verdict: Optional[tuple] = None) -> list[M.WatchResult]:
    """Chấm các action đã áp đủ cửa sổ. `bid_verdict` = (fn, min_taps) chỉ để selftest tiêm; mặc định import
    trễ scripts/asa_bid_watch.py."""
    tz = _get(bundle, "timezone") or "UTC"
    df = _daily(facts)
    as_of = _get(facts, "as_of") or today
    if isinstance(as_of, datetime):
        as_of = as_of.date()
    actions = _get(ledger_state, "actions") or {}
    marks = _changed_marks(ledger_state, tz)
    hmarks = _human_marks(ledger_state, tz)
    entities = _get(facts, "entities") or {}
    if bid_verdict is None and bool(_p(bundle, "watch.use_bid_watch_verdict", True)):
        bid_verdict = load_bid_verdict(_get(bundle, "product"))
    taken: set[str] = set()
    results: list[M.WatchResult] = []

    for aid in sorted(actions):
        a = dict(actions[aid])
        a.setdefault("action_id", aid)
        if str(a.get("state")) not in WATCHABLE_STATES or a.get("rolled_back_by"):
            continue
        rule = _enum(M.RuleId, a.get("rule_id"))
        if rule is None or rule in M.ROLLBACK_RULES:
            continue
        if has_final_watch(a):
            continue
        ts = executed_at(a)
        field = _enum(M.Field, a.get("field"))
        ref = effective_ref(a)
        if ts is None or field is None or ref is None:
            continue
        xday = local_day(ts, tz)
        elapsed = (today - xday).days
        is_exp = bool(a.get("is_experiment"))
        eval_after = int(a.get("eval_after_days") or _p(bundle, "watch.window_days", 14))
        if not is_exp and elapsed < eval_after:
            continue
        kpi = cell_kpi(a, bundle)
        a0 = xday + timedelta(days=1)
        a1 = min(xday + timedelta(days=MAX_AFTER_DAYS), as_of)
        nxt = [mk["day"] for mk in marks if mk["id"] != aid and mk["key"] == ref.key()
               and str(mk["field"]) == field.value and mk["day"] > xday]
        if nxt:
            a1 = min(a1, min(nxt) - timedelta(days=1))
        b0, b1 = xday - timedelta(days=BEFORE_DAYS), xday - timedelta(days=1)

        if is_exp:
            v, m, why = _judge_experiment(a, bundle, ref, df, a0, as_of, elapsed, kpi)
            if v is None:
                continue
            m.update({"final": True, "rule_id": rule.value, "experiment": True})
            wr = M.WatchResult(action_id=aid, verdict=v, metrics=m)
            if v == M.Verdict.REVERT:
                cur = entities.get(ref.key())
                cur_status = norm_status(cur.status) if cur is not None else None
                if cur is None:
                    wr.note_vi = f"Thứ mới thua ({why}) nhưng không thấy trạng thái hiện tại — không tự dừng."
                elif cur_status != "ENABLED":
                    wr.note_vi = f"Thứ mới thua ({why}); thực thể đang {cur_status} — không cần dừng."
                else:
                    reason = f"Thứ mới {aid} không đạt điều kiện thắng: {why}. Tạm dừng (không xoá)."
                    wr.rollback = _rollback_action(a, bundle, ledger_state, ref, M.Field.STATUS,
                                                   rule=M.RuleId.S6_PAUSE_LOSER, new_after="PAUSED",
                                                   cur_value="ENABLED", reason=reason, metrics=m, day=today,
                                                   taken=taken)
                    wr.note_vi = reason
            else:
                wr.note_vi = f"Thứ mới {aid} đạt: {why}."
            results.append(wr)
            continue

        if a1 < a0:
            v, m, why = M.Verdict.INSUFFICIENT, {}, "chưa có ngày dữ liệu nào sau thay đổi"
        else:
            direction = _enum(M.Direction, a.get("direction")) or spend_direction(field, a.get("before"), a.get("after"))
            v, m, why = _judge_numeric(a, bundle, ref, field, direction, df, b0, b1, a0, a1, marks, hmarks, kpi,
                                       bid_verdict)
        final = v in FINAL_VERDICTS or elapsed >= 2 * eval_after
        m.update({"final": final, "rule_id": rule.value, "experiment": False, "elapsed_days": elapsed})
        wr = M.WatchResult(action_id=aid, verdict=v, metrics=m)
        old_before, old_after = a.get("before"), a.get("after")
        direction = _enum(M.Direction, a.get("direction")) or spend_direction(field, old_before, old_after)
        head = (f"{rule.value} {field.value} {fmt(_num(old_before)) if field in M.MONEY_FIELDS else old_before}"
                f" → {fmt(_num(old_after)) if field in M.MONEY_FIELDS else old_after}")
        cpi_txt = (f"CPI {fmt(m.get('cpi_before'))} → {fmt(m.get('cpi_after'))} USD, install "
                   f"{fmt(m.get('installs_before'), 0)} → {fmt(m.get('installs_after'), 0)}") if m else ""

        want_rb = None
        if v == M.Verdict.REVERT:
            want_rb = (M.RuleId.W_REVERT, old_before)
        elif v == M.Verdict.MARGINAL and direction == M.Direction.UP and field in M.MONEY_FIELDS:
            fb, fa = _num(old_before), _num(old_after)
            if fb is not None and fa is not None:
                want_rb = (M.RuleId.W_HALF_REVERT, _round_safe((fb + fa) / 2.0, M.Direction.DOWN))
        if want_rb and _enum(M.Op, a.get("op")) == M.Op.CREATE:
            wr.note_vi = f"{head}: {v.value} ({why}) — thực thể tạo mới không tự hoàn bằng SET, cần xem."
            want_rb = None
        if want_rb:
            cur = entities.get(ref.key())
            cur_val = cur.value(field) if cur is not None else None
            if cur is None:
                wr.note_vi = f"{head}: {v.value} ({why}); không thấy giá trị hiện tại — không tự hoàn."
                m["rollback_skipped"] = "unknown_current"
            elif not same_value(field, cur_val, old_after):
                wr.note_vi = (f"{head}: {v.value} ({why}); giá trị hiện tại {cur_val} ≠ {old_after} "
                              f"(người đã sửa) — không tự hoàn.")
                m["rollback_skipped"] = "human_changed"
            else:
                rb_rule, target = want_rb
                tv = fmt(_num(target)) if field in M.MONEY_FIELDS else target
                reason = (f"Hoàn {aid} ({head}): {why}; {cpi_txt}. Đặt lại {field.value} = {tv}"
                          f"{' (giữa trước/sau)' if rb_rule == M.RuleId.W_HALF_REVERT else ''}.")
                wr.rollback = _rollback_action(a, bundle, ledger_state, ref, field, rule=rb_rule, new_after=target,
                                               cur_value=cur_val, reason=reason, metrics=m, day=today, taken=taken)
                wr.note_vi = reason
        if not wr.note_vi:
            wr.note_vi = f"{head}: {v.value} — {why}" + (f"; {cpi_txt}" if cpi_txt else "") + "."
        results.append(wr)
    busy = {wr.rollback.entity.key() for wr in results if wr.rollback is not None}
    results.extend(ladder_results(facts, ledger_state, bundle, today=today, df=df, entities=entities, taken=taken,
                                  busy=busy))
    return results


# ----------------------------------------------------------------------------------------------- thang ngân sách v3


def _camp_days(df, key: str) -> dict[date, tuple[float, float]]:
    if df is None or not len(df):
        return {}
    sub = df[(df["level"] == "campaign") & (df["entity_key"] == key)]
    return {d: (float(g["spend"].sum()), float(g["installs"].sum())) for d, g in sub.groupby("date")}


def _win(days: dict, lo: date, hi: date) -> tuple[float, float, int]:
    s = i = 0.0
    n = 0
    for d, (sp, ins) in days.items():
        if lo <= d <= hi:
            s, i, n = s + sp, i + ins, n + 1
    return s, i, n


def _ladder_judged(steps: list[dict]) -> bool:
    for a in steps:
        for h in watch_lines(a):
            m = line_field(h, "metrics")
            if isinstance(m, dict) and m.get("ladder"):
                return True
    return False


def ladder_results(facts: Any, ledger_state: Any, bundle: Any, *, today: date, df: Any = None,
                   entities: Optional[dict] = None, taken: Optional[set] = None,
                   busy: Optional[set] = None) -> list[M.WatchResult]:
    """SPEC v3 §B.4 (+ §B.3.7 mục 1–2) — chấm THANG ngân sách R5 của bot (budget_ladder.ladder_verdict, so KPI ô):
    +7 ngày sau bước cuối CPI7 > KPI, hoặc lúc chấm (14 ngày sau bước đầu, 14v14) CPI14 tăng quá
    clamp(r_max, sàn, trần) → HOÀN toàn bộ thang về mốc (W_REVERT, chiều giảm, AUTO). Kết quả REVERT ghi trên lệnh
    tăng ĐẦU thang → bộ nhớ đặt điểm bão hoà = ngân sách trước thang (memory.budget_saturation). STOP / KEEP không ghi
    dòng (policy tự chấm lại tất định). Chỉ hoàn khi ngân sách hiện tại = đỉnh thang (người đã sửa → không hoàn)."""
    try:
        from asa_autopilot import policy as P
        from autopilot_core import budget_ladder as BL
        cfg = P.budget_cfg(bundle)
    except Exception:  # noqa: BLE001 — policy thiếu khoá v3: không chấm thang (phán quyết mCPI từng bước vẫn chạy)
        return []
    tz = _get(bundle, "timezone") or "UTC"
    df = _daily(facts) if df is None else df
    entities = entities if entities is not None else (_get(facts, "entities") or {})
    taken = taken if taken is not None else set()
    as_of = _get(facts, "as_of") or today
    if isinstance(as_of, datetime):
        as_of = as_of.date()
    by_camp: dict[str, list[dict]] = {}
    for aid, a in sorted((_get(ledger_state, "actions") or {}).items()):
        if str(a.get("rule_id")) != M.RuleId.R5_SCALE.value or str(a.get("field")) != M.Field.DAILY_BUDGET.value:
            continue
        if str(a.get("state")) not in CHANGED_STATES or a.get("rolled_back_by"):
            continue
        ref = effective_ref(a)
        if ref is None or ref.kind != M.EntityKind.CAMPAIGN:
            continue
        by_camp.setdefault(ref.key(), []).append(dict(a, action_id=aid))
    out: list[M.WatchResult] = []
    for key, steps in sorted(by_camp.items()):
        if key in (busy or set()):
            continue
        ent = entities.get(key)
        cur = _num(getattr(ent, "daily_budget", None)) if ent is not None else None
        if cur is None:
            continue
        cid = str((steps[0].get("entity") or {}).get("campaign_id") or "")
        events = P.budget_history(facts, ledger_state, key, cid, tz)
        days = _camp_days(df, key)
        pts = [BL.DayPoint(d, days[d][0] if d in days else None, P.budget_at(d, events, cur),
                           days[d][1] if d in days else None)
               for d in (today - timedelta(days=i) for i in range(41, -1, -1))]
        lad = BL.current_ladder([(d, o, n) for d, o, n, bot in events if bot], pts, now=today,
                                gap_days=int(cfg["ladder_gap_days"]), floor_days=int(cfg["anchor_floor_days"]),
                                ladder_max_pct=float(cfg["ladder_max_pct"]))
        if lad is None or not lad.steps or lad.state in ("REVERTED", "STOPPED"):
            continue
        # budget BUD-4: chỉ xét lệnh của THANG HIỆN TẠI — lệnh đầu của thang cũ (đã chấm HOÀN, dòng ladder ghi trên nó,
        # còn lệnh hoàn chỉ đánh ROLLED_BACK lệnh cuối) không được làm mọi thang sau của camp "đã chấm" vĩnh viễn
        lad_days = {d for d, _o, _n in lad.steps}
        cur_steps = sorted((a for a in steps if executed_at(a) is not None
                            and local_day(executed_at(a), tz) in lad_days), key=lambda a: executed_at(a))
        if not cur_steps or _ladder_judged(cur_steps):
            continue
        first = next((a for a in cur_steps if local_day(executed_at(a), tz) == lad.steps[0][0]), None)
        if first is None:
            continue
        kpi = cell_kpi(first, bundle)
        st = lad.start
        s7, i7, _n7 = _win(days, as_of - timedelta(days=6), as_of)
        sb, ib, nb = _win(days, st - timedelta(days=14), st - timedelta(days=1))
        sa, ia, na = _win(days, st + timedelta(days=1), min(as_of, st + timedelta(days=14)))
        pre = sb / ib if ib > 0 else None
        post = sa / ia if ia > 0 else None
        ds = (sa / na) / (sb / nb) - 1.0 if na and nb and sb > 0 else None
        ld, lo_b, hi_b = lad.steps[-1]
        w = int(cfg["response_window_days"])
        rb, _x, rnb = _win(days, ld - timedelta(days=w), ld - timedelta(days=1))
        ra, _y, rna = _win(days, ld + timedelta(days=1), ld + timedelta(days=w))
        resp = BL.spend_response(rb / rnb, ra / rna, lo_b, hi_b) if rnb and rna and as_of >= ld + timedelta(days=w) \
            else None
        v = BL.ladder_verdict(lad, now=today, cpi7_after=(s7 / i7 if i7 > 0 else None), cpi14_pre=pre,
                              cpi14_after=post, delta_spend=ds, kpi=kpi, response3=resp, mcpi_lo80=None,
                              mcpi_usable=False, cfg=cfg)
        if v.kind != "REVERT_FULL":
            continue
        m: dict[str, Any] = {"mode": "ladder", "ladder": True, "ladder_verdict": v.kind, "final": True,
                             "rule_id": M.RuleId.R5_SCALE.value, "experiment": False, "kpi_cell": kpi,
                             "anchor": lad.anchor, "top": lad.top, "steps": len(lad.steps),
                             **{k: (round(x, 4) if isinstance(x, float) else x) for k, x in (v.numbers or {}).items()}}
        wr = M.WatchResult(action_id=str(first["action_id"]), verdict=M.Verdict.REVERT, metrics=m)
        head = f"Thang ngân sách {key}: {fmt(lad.anchor)} → {fmt(lad.top)} USD ({len(lad.steps)} bước)"
        if abs(cur - lad.top) > 0.005:
            wr.note_vi = (f"{head} bị chấm HOÀN ({v.why}) nhưng ngân sách hiện tại {fmt(cur)} ≠ đỉnh thang "
                          f"{fmt(lad.top)} USD (người đã sửa) — không tự hoàn.")
            m["rollback_skipped"] = "human_changed"
        else:
            target = _round_safe(float(lad.anchor), M.Direction.DOWN)
            reason = (f"{head}: {v.why} → hoàn toàn bộ thang về mốc {fmt(target)} USD; ghi điểm bão hoà "
                      f"{fmt(target)} USD (vượt chỉ qua đề xuất duyệt).")
            ref = M.EntityRef(M.EntityKind.CAMPAIGN, cid)
            wr.rollback = _rollback_action(cur_steps[-1], bundle, ledger_state, ref, M.Field.DAILY_BUDGET,
                                           rule=M.RuleId.W_REVERT, new_after=target, cur_value=cur, reason=reason,
                                           metrics=m, day=today, taken=taken)
            wr.note_vi = reason
        out.append(wr)
    return out


def ledger_fields(wr: M.WatchResult, action: Optional[dict[str, Any]] = None) -> dict[str, Any]:
    """Trường cho dòng sổ WATCH_RESULT (run.py: ledger.entry("WATCH_RESULT", product=..., **ledger_fields(wr, a))).
    memory.derive đọc đúng các trường này."""
    a = action or {}
    out = {"action_id": wr.action_id, "verdict": wr.verdict.value, "final": bool(wr.metrics.get("final", True)),
           "metrics": dict(wr.metrics), "note_vi": wr.note_vi,
           "rollback_action_id": wr.rollback.action_id if wr.rollback else None}
    for k in ("rule_id", "cell", "field", "direction", "before", "after", "step_pct", "entity_key"):
        if k in a:
            out[k] = a[k]
    return out
