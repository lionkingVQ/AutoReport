"""diagnose — chẩn đoán A01–A16 của ASA Autopilot (plan §4) + hàm dùng chung cho policy.py / structure.py.

    diagnose(facts, alloc, quality, bundle) -> list[model.Diag]

Mỗi Diag.detail chứa SỐ làm căn cứ (đã làm tròn để in). Ngưỡng đọc từ policy qua bundle.p(...); vài ngưỡng
chẩn đoán thuần (không sinh lệnh ghi) là hằng số có chú thích nguồn plan.

Product-agnostic: không mã sản phẩm / thị trường / KPI trong code. Alias brand đọc config/asa_portfolio.json qua
registry.repo_root(); brand_tokens qua registry.project(). Thiếu khai báo → model.ConfigError (người gọi fail-closed).
"""
from __future__ import annotations

import json
import math
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable, Optional

import pandas as pd

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402

# ------------------------------------------------------------------------------------- hằng số chẩn đoán (plan §4)
BUDGET_HIT_RATIO = 0.95          # A01: chi ≥ 0,95 × ngân sách ngày = "chạm ngân sách"
A02_LO_X_KPI = 1.10              # A02: CPI14 cận dưới 80% > 1,10 × KPI ô
A12_YIELD_DROP = 0.30            # A12: yield giảm ≥ 30% 14v14
A12_IMPR_BAND = (0.80, 1.25)     # A12: impression "ổn" = tỉ lệ 14v14 trong dải này
A12_MIN_INSTALLS_PRIOR = 10      # A12: kỳ trước đủ mẫu
A06_BIND_X_GOAL = 0.90           # A06: CPI14 ≥ 0,9 × CPA goal = goal đang ghìm
A15_BUDGET_X_KPI = 10.0          # A15: ngân sách ngày < 10 × KPI ô = quá mỏng để học
HUMAN_LOOKBACK_DAYS = 14         # A11
Z80 = 1.28                       # khoảng tin cậy 80% hai phía cho CPI

APPLIED = {s.value for s in M.APPLIED_STATES} | {M.ActionState.ROLLED_BACK.value}

FIELD_ALIASES = {
    "bid": M.Field.BID.value, "bidamount": M.Field.BID.value, "bid_amount": M.Field.BID.value,
    "default_bid": M.Field.DEFAULT_BID.value, "defaultbidamount": M.Field.DEFAULT_BID.value,
    "cpa_goal": M.Field.CPA_GOAL.value, "cpagoal": M.Field.CPA_GOAL.value,
    "daily_budget": M.Field.DAILY_BUDGET.value, "dailybudgetamount": M.Field.DAILY_BUDGET.value,
    "dailybudget": M.Field.DAILY_BUDGET.value,
    "status": M.Field.STATUS.value, "servingstatus": M.Field.STATUS.value,
    "search_match": M.Field.SEARCH_MATCH.value, "automatedkeywordsoptin": M.Field.SEARCH_MATCH.value,
}


# ===================================================================================== định dạng số kiểu Việt
def fnum(x: Any, nd: int = 2) -> str:
    """3.1 → "3,10"; 1234.5 → "1.234,50" (dấu phẩy thập phân, dấu chấm hàng nghìn)."""
    try:
        v = float(x)
    except (TypeError, ValueError):
        return "—"
    if math.isnan(v) or math.isinf(v):
        return "—"
    s = f"{abs(v):,.{nd}f}".replace(",", "§").replace(".", ",").replace("§", ".")
    return ("-" if v < 0 and s.strip("0,.") else "") + s


def fint(x: Any) -> str:
    try:
        return fnum(round(float(x)), 0)
    except (TypeError, ValueError):
        return "—"


def fpct(frac: Any) -> str:
    """0.1 → "10"; 0.125 → "12,5" (không kèm dấu %)."""
    try:
        v = abs(float(frac)) * 100
    except (TypeError, ValueError):
        return "—"
    return fnum(v, 0 if abs(v - round(v)) < 1e-6 else 1)


# ===================================================================================== làm tròn tiền an toàn
def round_down(x: float) -> float:
    return math.floor(float(x) * 100 + 1e-7) / 100


def round_up(x: float) -> float:
    return math.ceil(float(x) * 100 - 1e-7) / 100


def norm(text: Any) -> str:
    return re.sub(r"\s+", " ", str(text or "")).strip().lower()


def _f(x: Any, default: float = 0.0) -> float:
    try:
        v = float(x)
        return default if math.isnan(v) else v
    except (TypeError, ValueError):
        return default


# ===================================================================================== trần cứng writer
_HARD_FALLBACK = {
    # Giá trị plan A4 — CHỈ dùng khi scripts/asa_update.py chưa có hằng số tương ứng (writer vẫn là lớp cuối).
    "bid_step": 0.25, "cpa_step": 0.20, "budget_step": 0.50, "bid_x_kpi": 1.0, "cpa_x_kpi": 1.2,
    "mag_min": 0.02, "mag_max": 50.0, "month_x_budget": 1.50,
}
_HARD_NAMES = {
    "bid_step": ("HARD_BID_STEP", "HARD_BID_STEP_PCT", "HARD_MAX_BID_STEP"),
    "cpa_step": ("HARD_CPA_STEP", "HARD_CPA_GOAL_STEP", "HARD_CPA_STEP_PCT", "HARD_MAX_CPA_STEP"),
    "budget_step": ("HARD_BUDGET_STEP", "HARD_DAILY_BUDGET_STEP", "HARD_BUDGET_STEP_PCT", "HARD_MAX_BUDGET_STEP"),
    "bid_x_kpi": ("HARD_BID_X_KPI", "HARD_BID_MAX_X_KPI", "HARD_MAX_BID_X_KPI"),
    "cpa_x_kpi": ("HARD_CPA_X_KPI", "HARD_CPA_GOAL_X_KPI", "HARD_CPA_MAX_X_KPI", "HARD_MAX_CPA_X_KPI"),
    "mag_min": ("HARD_MAG_MIN", "HARD_MAGNITUDE_MIN", "HARD_MIN_RATIO"),
    "mag_max": ("HARD_MAG_MAX", "HARD_MAGNITUDE_MAX", "HARD_MAX_RATIO"),
    "month_x_budget": ("HARD_MONTH_X_BUDGET", "HARD_MONTH_CEILING_PCT", "HARD_CEILING_PCT", "HARD_MONTH_CEILING"),
}


def hard_limits() -> dict[str, float]:
    """Trần cứng: ưu tiên hằng số HARD_* của writer (import trễ); thiếu tên nào dùng fallback plan A4 cho tên đó."""
    out = dict(_HARD_FALLBACK)
    try:
        import asa_update  # type: ignore
    except Exception:  # noqa: BLE001 — writer chưa có → fallback
        return out
    for key, names in _HARD_NAMES.items():
        for n in names:
            v = getattr(asa_update, n, None)
            if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0:
                out[key] = float(v)
                break
    return out


# ===================================================================================== thống kê
def cpi_ci(spend: float, installs: float, z: float = Z80) -> tuple[Optional[float], float, float]:
    """(cpi, lo, hi). Ưu tiên stats.cpi_ci; chưa có thì xấp xỉ Poisson trên số install."""
    try:
        from asa_autopilot import stats  # type: ignore
        r = stats.cpi_ci(float(spend), float(installs), z=z)
        if isinstance(r, tuple) and len(r) == 3:
            return r[0], _f(r[1], 0.0), _f(r[2], math.inf)
    except Exception:  # noqa: BLE001
        pass
    spend, n = float(spend), float(installs)
    if n <= 0:
        return None, (spend if spend > 0 else 0.0), math.inf
    sd = math.sqrt(n)
    n_hi, n_lo = n + z * sd, n - z * sd
    return spend / n, spend / n_hi, (spend / n_lo if n_lo > 0 else math.inf)


# ===================================================================================== khung nhìn dữ kiện
def df_or_empty(x: Any) -> pd.DataFrame:
    return x if isinstance(x, pd.DataFrame) else pd.DataFrame()


def _with_d(df: pd.DataFrame, alt: str = "period_start") -> pd.DataFrame:
    df = df.copy()
    col = "date" if "date" in df.columns else (alt if alt in df.columns else None)
    if col is None or df.empty:
        df["_d"] = pd.Series([], dtype=object) if df.empty else None
        return df
    df["_d"] = pd.to_datetime(df[col], errors="coerce").dt.date
    return df


NUM_COLS = ("impressions", "taps", "installs", "spend")
INFO_COLS = ("campaign_id", "adgroup_id", "keyword_id", "keyword", "match_type", "market", "ctype")


def cell_key(market: Any, ctype: Any) -> Optional[str]:
    if market is None or (isinstance(market, float) and math.isnan(market)) or not str(market):
        return None
    ct = ctype.value if isinstance(ctype, M.CampaignType) else str(ctype or "UNKNOWN").upper()
    try:
        return M.CellKey(str(market), M.CampaignType(ct)).key()
    except ValueError:
        return M.CellKey(str(market), M.CampaignType.UNKNOWN).key()


def cell_market(cell: Optional[str]) -> Optional[str]:
    return cell.split("|", 1)[0] if cell and "|" in cell else None


def cell_ctype(cell: Optional[str]) -> str:
    return cell.split("|", 1)[1] if cell and "|" in cell else M.CampaignType.UNKNOWN.value


class View:
    """Gộp dữ kiện theo cửa sổ ngày (kết thúc ở facts.as_of). Có cache."""

    def __init__(self, facts: M.Facts):
        self.facts = facts
        self.as_of: date = facts.as_of
        self.daily = _with_d(df_or_empty(facts.daily))
        for c in NUM_COLS:
            if c in self.daily.columns:
                self.daily[c] = pd.to_numeric(self.daily[c], errors="coerce").fillna(0.0)
        self.st = _with_d(df_or_empty(facts.searchterms))
        for c in NUM_COLS:
            if c in self.st.columns:
                self.st[c] = pd.to_numeric(self.st[c], errors="coerce").fillna(0.0)
        if "search_term" in self.st.columns:
            self.st["_term"] = self.st["search_term"].map(norm)
        self.sov = _with_d(df_or_empty(facts.sov))
        if "search_term" in self.sov.columns:
            self.sov["_term"] = self.sov["search_term"].map(norm)
        self._cache: dict[tuple, Any] = {}

    # ---------------------------------------------------------------- cửa sổ
    def _win(self, df: pd.DataFrame, days: int, offset: int = 0) -> pd.DataFrame:
        if df.empty or "_d" not in df.columns:
            return df.iloc[0:0]
        end = self.as_of - timedelta(days=offset)
        start = end - timedelta(days=days)
        m = df["_d"].map(lambda d: d is not None and not pd.isna(d) and start < d <= end)
        return df[m.astype(bool)]

    def agg(self, level: str, days: int, offset: int = 0) -> pd.DataFrame:
        """Bảng theo entity_key: impressions, taps, installs, spend (+ cột thông tin đầu tiên)."""
        k = ("agg", level, days, offset)
        if k in self._cache:
            return self._cache[k]
        df = self.daily
        if not df.empty and "level" in df.columns:
            df = df[df["level"].astype(str).str.lower() == level]
        df = self._win(df, days, offset)
        if df.empty or "entity_key" not in df.columns:
            out = pd.DataFrame(columns=list(NUM_COLS) + list(INFO_COLS))
        else:
            agg: dict[str, Any] = {c: "sum" for c in NUM_COLS if c in df.columns}
            agg.update({c: "first" for c in INFO_COLS if c in df.columns})
            out = df.groupby("entity_key", sort=True).agg(agg)
            for c in NUM_COLS:
                if c not in out.columns:
                    out[c] = 0.0
        self._cache[k] = out
        return out

    def stat(self, level: str, key: str, days: int, offset: int = 0) -> dict[str, float]:
        t = self.agg(level, days, offset)
        if key in t.index:
            r = t.loc[key]
            return {c: _f(r.get(c)) for c in NUM_COLS}
        return {c: 0.0 for c in NUM_COLS}

    def daily_series(self, level: str, key: str, days: int) -> dict[date, float]:
        df = self.daily
        if df.empty or "entity_key" not in df.columns:
            return {}
        if "level" in df.columns:
            df = df[df["level"].astype(str).str.lower() == level]
        df = self._win(df[df["entity_key"] == key], days)
        return {d: _f(v) for d, v in df.groupby("_d")["spend"].sum().items()} if not df.empty else {}

    def cell_stats(self, days: int, offset: int = 0) -> dict[str, dict[str, float]]:
        """Ô → tổng (ưu tiên dòng campaign; không có thì cộng dòng keyword)."""
        k = ("cell", days, offset)
        if k in self._cache:
            return self._cache[k]
        out: dict[str, dict[str, float]] = {}
        for level in ("campaign", "adgroup", "keyword"):
            t = self.agg(level, days, offset)
            if len(t):
                for _, r in t.iterrows():
                    ck = cell_key(r.get("market"), r.get("ctype"))
                    if ck is None:
                        continue
                    acc = out.setdefault(ck, {c: 0.0 for c in NUM_COLS})
                    for c in NUM_COLS:
                        acc[c] += _f(r.get(c))
                break
        self._cache[k] = out
        return out

    def st_window(self, days: int) -> pd.DataFrame:
        return self._win(self.st, days)

    def share(self, market: Any, text: Any, days: int = 14) -> Optional[float]:
        """Share hiển thị (share_mid TB) của truy vấn = chữ từ khoá ở thị trường đó; None nếu không có."""
        if self.sov.empty or "_term" not in self.sov.columns:
            return None
        df = self._win(self.sov, days)
        if df.empty:
            return None
        df = df[(df["market"].astype(str) == str(market)) & (df["_term"] == norm(text))]
        if df.empty:
            return None
        if "share_mid" in df.columns and df["share_mid"].notna().any():
            s = pd.to_numeric(df["share_mid"], errors="coerce")
        else:
            s = (pd.to_numeric(df.get("share_low"), errors="coerce") +
                 pd.to_numeric(df.get("share_high"), errors="coerce")) / 2
        s = s.dropna()
        return float(s.mean()) if len(s) else None


# ===================================================================================== thực thể
def entities_of(facts: M.Facts, kind: M.EntityKind) -> list[tuple[str, M.EntityState]]:
    ents = facts.entities or {}
    return sorted(((k, e) for k, e in ents.items() if e.ref.kind == kind), key=lambda kv: kv[0])


def campaign_of(facts: M.Facts, cid: Any) -> Optional[M.EntityState]:
    return (facts.entities or {}).get(f"C:{cid}")


def adgroup_of(facts: M.Facts, cid: Any, agid: Any) -> Optional[M.EntityState]:
    return (facts.entities or {}).get(f"C:{cid}/A:{agid}")


def entity_market_ctype(facts: M.Facts, e: M.EntityState) -> tuple[Optional[str], str]:
    mkt, ct = e.market, e.ctype
    if (not mkt or ct == M.CampaignType.UNKNOWN) and e.ref.kind != M.EntityKind.CAMPAIGN:
        c = campaign_of(facts, e.ref.campaign_id)
        if c is not None:
            mkt = mkt or c.market
            ct = c.ctype if ct == M.CampaignType.UNKNOWN else ct
    return mkt, (ct.value if isinstance(ct, M.CampaignType) else str(ct))


def is_enabled(e: Optional[M.EntityState]) -> bool:
    return e is not None and not e.deleted and str(e.status or "").upper() in ("ENABLED", "ACTIVE")


def kpi_market(bundle: M.Bundle, market: Optional[str]) -> float:
    by = (bundle.control or {}).get("kpi_cpi_by_market") or {}
    if market and market in by:
        return float(by[market])
    return float(bundle.kpi_cpi)


def kpi_target(alloc: Optional[M.Allocation], bundle: M.Bundle, market: Optional[str]) -> float:
    """KPI thị trường máy NHẮM (control + kpi_override người đã duyệt, qua alloc.kpi_by_market). Trần cứng KHÔNG dùng
    hàm này — trần đo trên kpi_market (control)."""
    by = getattr(alloc, "kpi_by_market", None) or {}
    if market and isinstance(by.get(market), (int, float)) and by[market] > 0:
        return float(by[market])
    return kpi_market(bundle, market)


def kpi_cell(alloc: Optional[M.Allocation], bundle: M.Bundle, cell: Optional[str]) -> float:
    if alloc is not None and cell and alloc.cell_kpi.get(cell):
        return float(alloc.cell_kpi[cell])
    return kpi_target(alloc, bundle, cell_market(cell))


def quality_state(quality: Optional[dict], market: Optional[str]) -> M.QualityState:
    q = (quality or {}).get(market) if market else None
    if q is None:
        return M.QualityState.DATA_MISSING
    st = q.get("state") if isinstance(q, dict) else q
    try:
        return st if isinstance(st, M.QualityState) else M.QualityState(str(st))
    except ValueError:
        return M.QualityState.DATA_MISSING


def exact_adgroups(facts: M.Facts, cid: Any) -> list[M.EntityState]:
    """Ad group "Exact" của camp: tên chứa 'exact', hoặc có từ khoá và mọi từ khoá đều EXACT, không bật Search Match."""
    out = []
    ents = facts.entities or {}
    for k, e in entities_of(facts, M.EntityKind.ADGROUP):
        if str(e.ref.campaign_id) != str(cid) or e.deleted:
            continue
        if "exact" in (e.name or "").lower():
            out.append(e)
            continue
        kws = [x for x in ents.values() if x.ref.kind == M.EntityKind.KEYWORD
               and str(x.ref.campaign_id) == str(cid) and str(x.ref.adgroup_id) == str(e.ref.adgroup_id)]
        if kws and all(str(x.ref.match_type or "").upper() == "EXACT" for x in kws) and not e.search_match:
            out.append(e)
    return out


def keyword_texts(facts: M.Facts, market: Optional[str] = None, *, exact_only: bool = False) -> set[str]:
    out = set()
    for _, e in entities_of(facts, M.EntityKind.KEYWORD):
        if e.deleted:
            continue
        if exact_only and str(e.ref.match_type or "").upper() != "EXACT":
            continue
        mkt, _ = entity_market_ctype(facts, e)
        if market is None or mkt == market:
            out.add(norm(e.ref.text or e.name))
    return out


def negative_texts(facts: M.Facts, cid: Any) -> set[str]:
    return {norm(e.ref.text or e.name) for _, e in entities_of(facts, M.EntityKind.NEGATIVE)
            if str(e.ref.campaign_id) == str(cid) and not e.deleted}


# ===================================================================================== sổ (đọc LedgerState kiểu vịt)
def parse_ts(x: Any) -> Optional[datetime]:
    if x is None or x == "":
        return None
    if isinstance(x, datetime):
        return x if x.tzinfo else x.replace(tzinfo=timezone.utc)
    if isinstance(x, date):
        return datetime(x.year, x.month, x.day, tzinfo=timezone.utc)
    try:
        d = datetime.fromisoformat(str(x).replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def ledger_actions(ledger_state: Any) -> list[dict]:
    acts = getattr(ledger_state, "actions", None)
    if acts is None and isinstance(ledger_state, dict):
        acts = ledger_state.get("actions")
    return list((acts or {}).values()) if isinstance(acts, dict) else list(acts or [])


def action_entity_key(a: dict) -> Optional[str]:
    if a.get("entity_key"):
        return a["entity_key"]
    ent = a.get("entity") or {}
    if not ent:
        return None
    try:
        ref = M.EntityRef(kind=M.EntityKind(ent.get("kind")), campaign_id=str(ent.get("campaign_id")),
                          adgroup_id=ent.get("adgroup_id"), keyword_id=ent.get("keyword_id"),
                          text=ent.get("text"), match_type=ent.get("match_type"))
        return ref.key()
    except Exception:  # noqa: BLE001
        return None


def _val(x: Any) -> Any:
    return x.value if hasattr(x, "value") else x


def executed_actions(ledger_state: Any) -> list[dict]:
    """Action đã thật sự áp (có executed_at hoặc state thuộc nhóm đã áp)."""
    out = []
    for a in ledger_actions(ledger_state):
        st = str(_val(a.get("state")) or "")
        if a.get("executed_at") or st in APPLIED:
            out.append(a)
    return out


def exec_time(a: dict) -> Optional[datetime]:
    return parse_ts(a.get("executed_at") or a.get("ts"))


def executed_on(ledger_state: Any, key: str, fld: str, since: datetime) -> list[dict]:
    out = []
    for a in executed_actions(ledger_state):
        t = exec_time(a)
        if t is None or t < since:
            continue
        if action_entity_key(a) == key and str(_val(a.get("field"))) == fld:
            out.append(a)
    return sorted(out, key=lambda a: exec_time(a) or since)


def human_edits(facts: M.Facts, ledger_state: Any, since: datetime) -> list[dict]:
    """Gộp người sửa từ sổ (HUMAN_EDIT) và change history (is_bot=False)."""
    out: list[dict] = []
    for h in (getattr(ledger_state, "human_edits", None) or []):
        t = parse_ts(h.get("ts"))
        if t is not None and t >= since:
            out.append({"entity_key": h.get("entity_key"), "field": FIELD_ALIASES.get(norm(h.get("field")).replace(" ", ""),
                                                                                       h.get("field")), "ts": t})
    ch = df_or_empty(facts.changes)
    if not ch.empty and "is_bot" in ch.columns:
        for _, r in ch[~ch["is_bot"].astype(bool)].iterrows():
            t = parse_ts(r.get("ts")) or parse_ts(r.get("date"))
            if t is None or t < since:
                continue
            key = r.get("entity_key")
            if not key or (isinstance(key, float) and math.isnan(key)):
                continue
            fld = FIELD_ALIASES.get(norm(r.get("field")).replace(" ", ""), str(r.get("field") or ""))
            out.append({"entity_key": str(key), "field": fld, "ts": t, "old": r.get("old_value"),
                        "new": r.get("new_value"), "by": r.get("modified_by")})
    return out


# ===================================================================================== brand (config/asa_portfolio.json)
def longest_match(patterns: Iterable[re.Pattern], text: str) -> int:
    """Độ dài đoạn khớp dài nhất của bộ mẫu trên `text` (0 = không khớp) — luật F1 (SPEC v3 §A.6.1)."""
    best = 0
    for p in patterns:
        for m in p.finditer(str(text or "")):
            best = max(best, len(m.group(0)))
    return best


@dataclass
class Brands:
    owner: list[re.Pattern] = field(default_factory=list)      # brand CHỦ: token + owner/sibling alias của chính mã
    others: list[re.Pattern] = field(default_factory=list)     # brand app anh em (mọi mã khác, trừ token trùng chủ)
    rival: list[re.Pattern] = field(default_factory=list)      # brand đối thủ

    def is_owner(self, t: str) -> bool:
        """Chữ trúng BẤT KỲ mẫu brand chủ nào (khớp thô — dùng để CẤM negative / đếm brand)."""
        return any(p.search(t) for p in self.owner)

    def is_sibling(self, t: str) -> bool:
        """F1 khớp dài nhất: là brand app anh em khi đoạn khớp anh em DÀI HƠN hẳn đoạn khớp brand chủ ("<brand> <tên
        app anh em>" → anh em; "<brand> <từ chung>" → brand chủ). Cùng luật với writer (asa_update._is_sibling)."""
        ls = longest_match(self.others, t)
        return ls > 0 and ls > longest_match(self.owner, t)

    def is_owner_brand(self, t: str) -> bool:
        """Brand chủ theo F1: trúng mẫu brand chủ và KHÔNG bị luật khớp dài nhất xếp sang app anh em."""
        return self.is_owner(t) and not self.is_sibling(t)

    def touches_sibling(self, t: str) -> bool:
        """Chữ trúng BẤT KỲ mẫu app anh em nào (khớp thô — dùng để cấm negative, phía an toàn)."""
        return any(p.search(t) for p in self.others)

    def is_family(self, t: str) -> bool:
        return self.is_owner(t) or self.touches_sibling(t)

    def is_rival(self, t: str) -> bool:
        return any(p.search(t) for p in self.rival)


def _compile(rx: Any) -> Optional[re.Pattern]:
    if not rx or not isinstance(rx, str):
        return None
    try:
        return re.compile(rx, re.IGNORECASE)
    except re.error:
        return re.compile(re.escape(rx), re.IGNORECASE)


def load_brands(code: str) -> Brands:
    """Brand chủ = brand_tokens(code) + owner_brand_aliases[code] + sibling_brand_aliases[code]; brand anh em = token /
    alias của MỌI mã khác — trừ token trùng NGUYÊN VĂN token brand chủ (F1: hai app cùng khai một token → app anh em
    chỉ được nhận qua alias dài hơn của nó; quyết định anh em theo luật khớp dài nhất `Brands.is_sibling`). Đồng bộ với
    writer (asa_update._brand_patterns) và guards._brand_patterns. rival_brand_terms là đối thủ. Không đọc được hoặc
    không có mẫu brand chủ → ConfigError."""
    import registry  # type: ignore
    path = registry.repo_root() / "config" / "asa_portfolio.json"
    try:
        cfg = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as e:  # noqa: BLE001
        raise M.ConfigError(f"không đọc được config/asa_portfolio.json: {e}") from e
    b = Brands()
    for key in ("owner_brand_aliases", "sibling_brand_aliases"):
        for c, rx in (cfg.get(key) or {}).items():
            p = _compile(rx)
            if p is not None:
                (b.owner if c == code else b.others).append(p)
    rv = cfg.get("rival_brand_terms")
    for rx in ([rv] if isinstance(rv, str) else (rv or [])):
        p = _compile(rx)
        if p is not None:
            b.rival.append(p)
    try:
        codes = registry.project_codes()
    except Exception:  # noqa: BLE001
        codes = [code]
    own_toks = {str(t).strip().lower() for t in (registry.project_field_or_none("brand_tokens", code) or [])
                if str(t).strip()} if code in codes else set()
    for c in codes:
        toks = registry.project_field_or_none("brand_tokens", c) or []
        for t in toks if isinstance(toks, list) else [toks]:
            if not t or not str(t).strip():
                continue
            if c != code and str(t).strip().lower() in own_toks:
                continue                         # F1: token anh em trùng nguyên văn token brand chủ → không là anh em
            (b.owner if c == code else b.others).append(re.compile(re.escape(str(t).strip()), re.IGNORECASE))
    if not b.owner:
        raise M.ConfigError(f"Chưa khai brand của {code} (owner_brand_aliases / brand_tokens) — không xét negative/harvest.")
    return b


# ===================================================================================== định tuyến search term (§C.4.2)
@dataclass
class Route:
    """Kết quả route_term: ctype = loại camp đích (CampaignType) hoặc None = BỎ (không hái). `queued` = keyword bảo vệ
    chờ dựng camp ADVANTAGE (tạm vào CATEGORY); `key_content` = content theme khớp (ad group mang K trong CATEGORY)."""
    ctype: Optional[M.CampaignType]
    why: str
    key_content: Optional[str] = None
    queued: bool = False
    step: int = 0


class Router:
    """Ngữ cảnh tất định cho route_term (SPEC v3 §C.4.2 mục 2): brand chủ / anh em (F1), đối thủ (rival_brand_terms ∪
    keyword ENABLED của camp COMPETITOR đã khai / máy tạo), keyword bảo vệ + content theme của product_core, thị trường
    đã có camp ADVANTAGE đang chạy. Không gọi LLM, không đọc mạng."""

    def __init__(self, brands: Optional[Brands], core: Any = None, *, rival_kw: Optional[dict] = None,
                 advantage_markets: Optional[set] = None):
        self.brands = brands
        self.core = core
        self.rival_kw = {str(m): set(v) for m, v in (rival_kw or {}).items()}
        self.advantage_markets = {str(m) for m in (advantage_markets or set())}

    def route(self, term: Any, market: Any) -> Route:
        t, mkt = norm(term), str(market or "")
        R_ = M.CampaignType
        core = self.core
        if not t:
            return Route(None, "chữ rỗng", step=0)
        if core is not None:
            forb = core.forbidden_hits(t, "asa_harvest")
            if forb:
                return Route(None, f"trúng chữ cấm của sản phẩm ({'; '.join(forb)[:120]})", step=1)
        if self.brands is not None and self.brands.is_sibling(t):
            return Route(None, "brand app anh em (khớp dài nhất)", step=2)
        if self.brands is not None and self.brands.is_owner(t):
            return Route(R_.BRAND, "brand chủ", step=3)
        if (self.brands is not None and self.brands.is_rival(t)) or t in self.rival_kw.get(mkt, set()):
            return Route(R_.COMPETITOR, "đối thủ", step=4)
        if core is not None and core.is_protected(t, mkt):
            if mkt in self.advantage_markets:
                return Route(R_.ADVANTAGE, "keyword bảo vệ (lợi thế)", step=5)
            return Route(R_.GENERIC, "keyword bảo vệ — chưa có camp ADVANTAGE ở thị trường: tạm vào CATEGORY, chờ "
                                     "dựng", queued=True, step=5)
        if core is not None:
            for th in getattr(core, "content_themes", None) or []:
                if th.hit(t, None):
                    return Route(R_.GENERIC, f"content theme '{th.name}'", key_content=th.name, step=6)
        return Route(R_.GENERIC, "chung", step=7)

    def is_brand(self, term: Any, market: Any = None) -> bool:
        """Term `route_term` xếp vào BRAND (dùng để LOẠI khỏi KPI ô Discovery / phép chấm test, §C.4.2 mục 3)."""
        r = self.route(term, market)
        return r.ctype == M.CampaignType.BRAND


def make_router(facts: Optional[M.Facts], bundle: Optional[M.Bundle], *, brands: Optional[Brands] = None,
                core: Any = None) -> Router:
    """Router từ dữ kiện + bundle. brands None → nạp load_brands (lỗi → None: bước brand bị bỏ, phía gọi tự fail-closed);
    core None → bundle.core. Keyword đối thủ = keyword ENABLED (không xoá) của camp COMPETITOR có loại khai báo / máy
    tạo; thị trường ADVANTAGE = có camp ADVANTAGE đang bật."""
    if brands is None and bundle is not None:
        try:
            brands = load_brands(bundle.product)
        except Exception:  # noqa: BLE001
            brands = None
    if core is None and bundle is not None:
        core = getattr(bundle, "core", None)
    rival_kw: dict[str, set] = {}
    adv: set[str] = set()
    # loại camp do người khai (campaigns[].type hoặc campaign_types theo id) hoặc máy tạo — không phải loại đoán
    pinned = (M.CtypeSource.DECLARED.value, M.CtypeSource.CONTROL.value, M.CtypeSource.CREATED.value)
    if facts is not None:
        for _k, c in entities_of(facts, M.EntityKind.CAMPAIGN):
            mkt, ct = entity_market_ctype(facts, c)
            if ct == M.CampaignType.ADVANTAGE.value and is_enabled(c) and mkt:
                adv.add(str(mkt))
        for _k, e in entities_of(facts, M.EntityKind.KEYWORD):
            if e.deleted or not is_enabled(e):
                continue
            camp = campaign_of(facts, e.ref.campaign_id)
            if camp is None or camp.ctype != M.CampaignType.COMPETITOR or \
                    str(getattr(camp, "ctype_source", "")) not in pinned:
                continue
            mkt, _ct = entity_market_ctype(facts, e)
            rival_kw.setdefault(str(mkt or ""), set()).add(norm(e.ref.text or e.name))
    return Router(brands, core, rival_kw=rival_kw, advantage_markets=adv)


def route_term(term: Any, market: Any, router: Optional[Router] = None, *, facts: Optional[M.Facts] = None,
               bundle: Optional[M.Bundle] = None) -> Route:
    """SPEC v3 §C.4.2 mục 2 — loại camp đích của một search term ở thị trường, điều kiện khớp trước thắng:
    1 chữ cấm (asa_harvest) → bỏ · 2 brand app anh em (khớp dài nhất) → bỏ · 3 brand chủ → BRAND · 4 đối thủ
    (rival_brand_terms ∪ keyword camp COMPETITOR đã khai) → COMPETITOR · 5 keyword bảo vệ → ADVANTAGE (chưa có camp
    ADVANTAGE → CATEGORY + hàng chờ) · 6 content theme K → CATEGORY (ad group K) · 7 còn lại → CATEGORY.
    `router` dựng sẵn bằng make_router (khuyên dùng — một lần mỗi lượt); không có thì dựng từ facts + bundle."""
    r = router if router is not None else make_router(facts, bundle)
    return r.route(term, market)


def exclude_brand_terms(df: pd.DataFrame, router: Router, *, term_col: str = "search_term",
                        market_col: str = "market") -> pd.DataFrame:
    """Bỏ các dòng search term mà route_term xếp vào BRAND — KPI ô Discovery và phép chấm test ASA tính trên phần còn lại
    (§C.4.2 mục 3, §D.6). Thiếu cột → trả nguyên (người gọi tự kiểm)."""
    if df is None or df.empty or term_col not in df.columns:
        return df
    mk = df[market_col] if market_col in df.columns else pd.Series([None] * len(df), index=df.index)
    keep = [not router.is_brand(t, m) for t, m in zip(df[term_col], mk)]
    return df[pd.Series(keep, index=df.index).astype(bool)]


# ===================================================================================== ứng viên dùng chung (A07/A08 ↔ S1/S2)
def harvest_source(st: pd.DataFrame) -> pd.DataFrame:
    """Nguồn hái (SPEC v3 §C.4.2 mục 2): search term của ad group có Broad hoặc Search Match ở MỌI ô — dòng của camp
    DISCOVERY, dòng nguồn AUTO (Search Match) hoặc dòng của keyword BROAD. Dòng keyword Exact không phải nguồn."""
    if st.empty:
        return st
    m = pd.Series(False, index=st.index)
    if "ctype" in st.columns:
        m |= st["ctype"].astype(str).str.upper() == M.CampaignType.DISCOVERY.value
    if "source" in st.columns:
        m |= st["source"].astype(str).str.upper() == "AUTO"
    if "match_type" in st.columns:
        m |= st["match_type"].astype(str).str.upper() == "BROAD"
    return st[m]


def harvest_candidates(facts: M.Facts, alloc: Optional[M.Allocation], bundle: M.Bundle,
                       brands: Optional[Brands], view: Optional[View] = None,
                       router: Optional[Router] = None) -> list[dict]:
    """Search term của ad group Broad / Search Match (harvest_source): ≥ min_installs_28d install, CPI28 ≤
    cpi_x_kpi_target × KPI ô đích, chưa là từ khoá. Ô đích theo route_term khi có `router` (đối thủ → COMPETITOR, keyword
    bảo vệ → ADVANTAGE / CATEGORY + hàng chờ, brand anh em / chữ cấm → bỏ); không có router → brand chủ → BRAND, còn
    lại → CATEGORY (GENERIC) như v2."""
    v = view or View(facts)
    st = v.st_window(28)
    if st.empty or "_term" not in st.columns:
        return []
    min_inst = _f(bundle.p("structure.harvest.min_installs_28d", 5), 5)
    x_target = _f(bundle.p("structure.harvest.cpi_x_kpi_target", 0.90), 0.90)
    st = harvest_source(st)
    if st.empty:
        return []
    g = st.groupby(["market", "_term", "campaign_id"], sort=True)[list(NUM_COLS)].sum().reset_index()
    out = []
    for _, r in g.iterrows():
        term, mkt = r["_term"], str(r["market"])
        if not term or term in ("(other)", "other", "none"):
            continue
        inst, spend, taps = _f(r["installs"]), _f(r["spend"]), _f(r["taps"])
        if inst < min_inst or inst <= 0:
            continue
        route = router.route(term, mkt) if router is not None else None
        if route is not None and route.ctype is None:
            continue
        owner = bool(brands and brands.is_owner_brand(term)) if route is None else route.ctype == M.CampaignType.BRAND
        if route is not None:
            target_ct = route.ctype.value
        else:
            target_ct = M.CampaignType.BRAND.value if owner else M.CampaignType.GENERIC.value
        tcell = cell_key(mkt, target_ct)
        k = kpi_cell(alloc, bundle, tcell)
        cpi = spend / inst
        if cpi > x_target * k:
            continue
        if term in keyword_texts(facts, mkt):
            continue
        out.append({"market": mkt, "term": term, "source_campaign_id": str(r["campaign_id"]), "installs28": inst,
                    "spend28": spend, "taps28": taps, "cpi28": cpi, "cpt28": (spend / taps if taps > 0 else None),
                    "target_ctype": target_ct, "target_cell": tcell, "kpi_cell": k, "owner_brand": owner,
                    "key_content": route.key_content if route is not None else None,
                    "queued": bool(route.queued) if route is not None else False,
                    "route_why": route.why if route is not None else ""})
    return sorted(out, key=lambda c: (c["cpi28"], -c["installs28"], c["term"]))


def waste_terms(facts: M.Facts, alloc: Optional[M.Allocation], bundle: M.Bundle,
                view: Optional[View] = None) -> list[dict]:
    """Search term chi 28 ngày ≥ spend_x_kpi × KPI ô, 0 install, ≥ min_taps tap (theo camp)."""
    v = view or View(facts)
    days = int(_f(bundle.p("structure.negative.window_days", 28), 28))
    st = v.st_window(days)
    if st.empty or "_term" not in st.columns:
        return []
    sx = _f(bundle.p("structure.negative.spend_x_kpi", 2.0), 2.0)
    min_taps = _f(bundle.p("structure.negative.min_taps", 20), 20)
    g = st.groupby(["market", "ctype", "campaign_id", "_term"], sort=True)[list(NUM_COLS)].sum().reset_index()
    out = []
    for _, r in g.iterrows():
        term = r["_term"]
        if not term or term in ("(other)", "other", "none"):
            continue
        cell = cell_key(r["market"], r["ctype"])
        k = kpi_cell(alloc, bundle, cell)
        if _f(r["installs"]) > 0 or _f(r["spend"]) < sx * k or _f(r["taps"]) < min_taps:
            continue
        out.append({"market": str(r["market"]), "cell": cell, "campaign_id": str(r["campaign_id"]), "term": term,
                    "spend28": _f(r["spend"]), "taps28": _f(r["taps"]), "kpi_cell": k})
    return sorted(out, key=lambda c: (-c["spend28"], c["term"]))


# ===================================================================================== loại camp lệch keyword (A17)
A17_SHARE = 0.60            # §C.4.2 mục 6: ≥ 60% chi keyword 28 ngày thuộc loại khác loại suy từ tên
A17_CODE = "A17"


def name_type_mismatch(facts: M.Facts, bundle: Optional[M.Bundle], view: Optional[View] = None,
                       router: Optional[Router] = None) -> list[M.Diag]:
    """Camp ENABLED có loại suy TỪ TÊN (ctype_source = name) mà ≥ A17_SHARE chi keyword 28 ngày thuộc MỘT loại khác
    (route_term) → Diag A17 (P2): camp chỉ được giảm, báo cáo đề xuất khai `campaigns[].type`. Không có chi keyword /
    không dựng được router → không kết luận (không Diag)."""
    v = view or View(facts)
    try:
        r = router or make_router(facts, bundle)
    except Exception:  # noqa: BLE001
        return []
    t = v.agg("keyword", 28)
    if t is None or not len(t):
        return []
    by_camp: dict[str, dict[str, float]] = {}
    for key, e in entities_of(facts, M.EntityKind.KEYWORD):
        if e.deleted or key not in t.index:
            continue
        sp = _f(t.loc[key].get("spend"))
        if sp <= 0:
            continue
        mkt, _ct = entity_market_ctype(facts, e)
        if _ct == M.CampaignType.DISCOVERY.value and str(e.ref.match_type or "").upper() != "EXACT":
            # structure R6: keyword Broad là đúng việc của camp Discovery — route_term không bao giờ trả DISCOVERY nên
            # không được đếm thành "loại khác" (chỉ keyword EXACT trong camp Discovery mới là dấu hiệu tên lệch)
            lab = M.CampaignType.DISCOVERY.value
        else:
            rt = r.route(e.ref.text or e.name, mkt).ctype
            lab = rt.value if rt is not None else "DROP"
        acc = by_camp.setdefault(str(e.ref.campaign_id), {})
        acc[lab] = acc.get(lab, 0.0) + sp
    out: list[M.Diag] = []
    for cid, acc in sorted(by_camp.items()):
        c = campaign_of(facts, cid)
        if c is None or not is_enabled(c) or str(getattr(c, "ctype_source", "")) != M.CtypeSource.NAME.value:
            continue
        tot = sum(acc.values())
        if tot <= 0:
            continue
        lab, sp = max(acc.items(), key=lambda kv: (kv[1], kv[0]))
        if lab == c.ctype.value or lab == "DROP" or sp / tot < A17_SHARE - 1e-9:
            continue
        mkt, ct = entity_market_ctype(facts, c)
        out.append(_d(A17_CODE, c.ref.key(), cell_key(mkt, ct), "P2", campaign_id=cid, name_type=ct,
                      keyword_type=lab, share=sp / tot, spend28=tot,
                      note="tên nói một loại, keyword nói loại khác — camp chỉ được giảm; đề xuất khai "
                           "campaigns[].type trong control"))
    return out


def a17_campaigns(diags: Iterable[Any]) -> set[str]:
    """campaign_id của các camp bị A17 (tên lệch keyword) trong danh sách Diag."""
    out = set()
    for d in diags or ():
        if getattr(d, "code", None) == A17_CODE:
            cid = (getattr(d, "detail", None) or {}).get("campaign_id")
            if cid:
                out.add(str(cid))
    return out


# ===================================================================================== chẩn đoán
def _d(code: str, key: Optional[str], cell: Optional[str], pr: str, **detail: Any) -> M.Diag:
    clean = {k: (round(v, 4) if isinstance(v, float) and not math.isinf(v) else v) for k, v in detail.items()}
    return M.Diag(code=code, entity_key=key, cell=cell, priority=pr, detail=clean)


def diagnose(facts: M.Facts, alloc: Optional[M.Allocation], quality: Optional[dict], bundle: M.Bundle) -> list[M.Diag]:
    v = View(facts)
    out: list[M.Diag] = []

    # A13 — dữ liệu thiếu (cổng toàn vẹn)
    if not facts.integrity_ok:
        failed = {k: (val.get("detail", "") if isinstance(val, dict) else str(val))
                  for k, val in (facts.integrity or {}).items()
                  if k != "_ok" and not (isinstance(val, dict) and val.get("ok"))}
        out.append(_d("A13", None, None, "P1", failed=failed or {"_ok": "cổng toàn vẹn chưa đạt"}))

    # A14 — chất lượng VÀNG/ĐỎ
    for mkt in sorted((quality or {}).keys()):
        qs = quality_state(quality, mkt)
        if qs in (M.QualityState.AMBER, M.QualityState.RED):
            q = quality[mkt]
            out.append(_d("A14", None, None, "P1" if qs == M.QualityState.RED else "P2", market=mkt,
                          state=qs.value, **({"q": q.get("detail")} if isinstance(q, dict) else {})))

    # A16 — nhịp chi lệch kế hoạch
    if alloc is not None and alloc.budget_month > 0:
        under = _f(bundle.p("budget.pacing_push_under_pct", 0.85), 0.85)
        if alloc.projection_pct > alloc.allowed_ceiling_pct + 1e-9:
            out.append(_d("A16", None, None, "P1", direction="over", projection_month=alloc.projection_month,
                          projection_pct=alloc.projection_pct, allowed_pct=alloc.allowed_ceiling_pct))
        elif alloc.projection_pct < under:
            out.append(_d("A16", None, None, "P3", direction="under", projection_month=alloc.projection_month,
                          projection_pct=alloc.projection_pct, under_pct=under))

    cells14 = v.cell_stats(14)
    # A02 — CPI ô vượt KPI ô
    for cell, s in sorted(cells14.items()):
        k = kpi_cell(alloc, bundle, cell)
        cpi, lo, hi = cpi_ci(s["spend"], s["installs"])
        if s["installs"] > 0 and lo > A02_LO_X_KPI * k:
            out.append(_d("A02", None, cell, "P1", cpi14=cpi, lo80=lo, hi80=hi, kpi_cell=k, installs14=s["installs"],
                          spend14=s["spend"], ratio=(cpi / k if cpi else None)))

    capped_days = int(_f(bundle.p("rules.R5_scale.budget_capped_days", 4), 4))
    for key, c in entities_of(facts, M.EntityKind.CAMPAIGN):
        if not is_enabled(c):
            continue
        mkt, ct = entity_market_ctype(facts, c)
        cell = cell_key(mkt, ct)
        k = kpi_cell(alloc, bundle, cell)
        # A01 — camp chạm ngân sách
        if c.daily_budget:
            ser = v.daily_series("campaign", key, 7)
            hit = sum(1 for sp in ser.values() if sp >= BUDGET_HIT_RATIO * c.daily_budget)
            if hit >= capped_days:
                out.append(_d("A01", key, cell, "P2", days_capped=hit, of_days=7, daily_budget=c.daily_budget,
                              avg_spend7=(sum(ser.values()) / 7.0)))
            # A15 — ngân sách quá mỏng
            if c.daily_budget < A15_BUDGET_X_KPI * k:
                out.append(_d("A15", key, cell, "P3", daily_budget=c.daily_budget, kpi_cell=k,
                              min_budget=A15_BUDGET_X_KPI * k))
        # A03 (cấp camp)
        s = v.stat("campaign", key, 14)
        if s["installs"] <= 0 and s["spend"] >= _f(bundle.p("rules.R1_brake.spend_x_kpi_cell", 2.0)) * k \
                and s["taps"] >= _f(bundle.p("rules.R1_brake.min_taps", 10)):
            out.append(_d("A03", key, cell, "P1", level="campaign", spend14=s["spend"], taps14=s["taps"], installs14=0,
                          kpi_cell=k))

    # Từ khoá: A03, A04, A05, A12
    tiers = bundle.p("rules.R4_headroom.tiers", [[0.85, -0.20]]) or [[0.85, -0.20]]
    share_hi = min(_f(t[0]) for t in tiers)
    min_ratio = _f(bundle.p("rules.R4_headroom.min_bid_over_cpt", 2.5), 2.5)
    share_lo = _f(bundle.p("rules.R5_scale.share_max", 0.50), 0.50)
    cheap_x = _f(bundle.p("rules.R5_scale.cpi7_x_kpi_cell", 0.85), 0.85)
    sx = _f(bundle.p("rules.R1_brake.spend_x_kpi_cell", 2.0), 2.0)
    min_taps = _f(bundle.p("rules.R1_brake.min_taps", 10), 10)
    for key, e in entities_of(facts, M.EntityKind.KEYWORD):
        if not is_enabled(e):
            continue
        mkt, ct = entity_market_ctype(facts, e)
        cell = cell_key(mkt, ct)
        k = kpi_cell(alloc, bundle, cell)
        s14 = v.stat("keyword", key, 14)
        s28 = v.stat("keyword", key, 28)
        if s14["installs"] <= 0 and s14["spend"] >= sx * k and s14["taps"] >= min_taps:
            out.append(_d("A03", key, cell, "P1", level="keyword", spend14=s14["spend"], taps14=s14["taps"], installs14=0,
                          kpi_cell=k))
        sh = v.share(mkt, e.ref.text or e.name)
        cpt28 = s28["spend"] / s28["taps"] if s28["taps"] > 0 else None
        if sh is not None and e.bid and cpt28 and sh >= share_hi and e.bid / cpt28 >= min_ratio:
            out.append(_d("A04", key, cell, "P2", share=sh, bid=e.bid, cpt28=cpt28, bid_over_cpt=e.bid / cpt28))
        cpi28 = s28["spend"] / s28["installs"] if s28["installs"] > 0 else None
        if sh is not None and sh < share_lo and cpi28 is not None and cpi28 <= cheap_x * k:
            out.append(_d("A05", key, cell, "P2", share=sh, cpi28=cpi28, kpi_cell=k, installs28=s28["installs"]))
        prev = v.stat("keyword", key, 14, offset=14)
        if prev["installs"] >= A12_MIN_INSTALLS_PRIOR and prev["impressions"] > 0 and s14["impressions"] > 0:
            ratio_impr = s14["impressions"] / prev["impressions"]
            y_prev = prev["installs"] / prev["impressions"]
            y_now = s14["installs"] / s14["impressions"]
            if A12_IMPR_BAND[0] <= ratio_impr <= A12_IMPR_BAND[1] and y_prev > 0 and y_now <= (1 - A12_YIELD_DROP) * y_prev:
                out.append(_d("A12", key, cell, "P2", yield_now=y_now, yield_prev=y_prev, change=y_now / y_prev - 1,
                              impr_ratio=ratio_impr))

    # A06 — CPA goal ràng buộc
    for key, ag in entities_of(facts, M.EntityKind.ADGROUP):
        if not is_enabled(ag) or not ag.cpa_goal:
            continue
        s = v.stat("adgroup", key, 14)
        if s["installs"] > 0 and s["spend"] / s["installs"] >= A06_BIND_X_GOAL * ag.cpa_goal:
            mkt, ct = entity_market_ctype(facts, ag)
            out.append(_d("A06", key, cell_key(mkt, ct), "P3", cpa_goal=ag.cpa_goal, cpi14=s["spend"] / s["installs"],
                          installs14=s["installs"]))

    # A07 / A08 / A10 — search term
    try:
        brands: Optional[Brands] = load_brands(facts.product)
    except Exception:  # noqa: BLE001 — chẩn đoán vẫn chạy, chỉ thiếu phân loại brand
        brands = None
    for c in harvest_candidates(facts, alloc, bundle, brands, v):
        out.append(_d("A07", None, c["target_cell"], "P2", term=c["term"], market=c["market"],
                      installs28=c["installs28"], spend28=c["spend28"], cpi28=c["cpi28"], kpi_cell=c["kpi_cell"],
                      source_campaign_id=c["source_campaign_id"]))
    for w in waste_terms(facts, alloc, bundle, v):
        out.append(_d("A08", f"C:{w['campaign_id']}", w["cell"], "P1", term=w["term"], spend28=w["spend28"],
                      taps28=w["taps28"], installs28=0, kpi_cell=w["kpi_cell"]))
    if brands is not None:
        st = v.st_window(28)
        if not st.empty and "_term" in st.columns and "ctype" in st.columns:
            leak = st[st["ctype"].astype(str).str.upper().isin([M.CampaignType.GENERIC.value,
                                                                M.CampaignType.DISCOVERY.value])]
            leak = leak[leak["_term"].map(brands.is_owner)]
            if not leak.empty:
                for (mkt, ct), g in leak.groupby(["market", "ctype"], sort=True):
                    out.append(_d("A10", None, cell_key(mkt, ct), "P1", spend28=float(g["spend"].sum()),
                                  installs28=float(g["installs"].sum()),
                                  terms=sorted(set(g["_term"]))[:10]))

    # A09 — chồng lấn app anh em
    sib = df_or_empty(facts.sibling_kw)
    if not sib.empty and {"market", "keyword"} <= set(sib.columns):
        sib = sib.assign(_kw=sib["keyword"].map(norm))
        for key, e in entities_of(facts, M.EntityKind.KEYWORD):
            if not is_enabled(e):
                continue
            mkt, ct = entity_market_ctype(facts, e)
            hit = sib[(sib["market"].astype(str) == str(mkt)) & (sib["_kw"] == norm(e.ref.text or e.name))]
            if not hit.empty:
                out.append(_d("A09", key, cell_key(mkt, ct), "P2", keyword=norm(e.ref.text or e.name),
                              sibling_apps=sorted(set(hit["app_code"].astype(str))) if "app_code" in hit else [],
                              sibling_bid_max=(float(pd.to_numeric(hit.get("bid"), errors="coerce").max())
                                               if "bid" in hit else None), own_bid=e.bid))

    # A17 (SPEC v3 §C.4.2 mục 6 "A14 tên nói X, keyword nói Y" — mã A14 đã dùng cho chất lượng): camp loại suy TỪ TÊN
    # mà ≥ 60% chi keyword 28 ngày thuộc loại khác (route_term) → chỉ được giảm + đề xuất khai campaigns[].type
    out.extend(name_type_mismatch(facts, bundle, v))

    # A11 — người sửa
    since = datetime(facts.as_of.year, facts.as_of.month, facts.as_of.day, tzinfo=timezone.utc) - timedelta(
        days=HUMAN_LOOKBACK_DAYS)
    seen = set()
    for h in human_edits(facts, None, since):
        sig = (h["entity_key"], h["field"])
        if sig in seen:
            continue
        seen.add(sig)
        out.append(_d("A11", h["entity_key"], None, "P3", field=h["field"], ts=h["ts"].isoformat(),
                      old=h.get("old"), new=h.get("new")))
    return out
