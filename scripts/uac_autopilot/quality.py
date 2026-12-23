"""quality — chất lượng user (R1, R3, thời lượng phiên, event/user) theo camp, quy nguyên nhân. Chủ: quality.

Hợp đồng: contract.md §4.6 + §3.7 (cột = types.QUALITY_COLUMNS). Nguồn:
- cấp camp: product.raw_dir("GA4", "uac_quality", code=code) / f"{code}_uac_quality_<start>_<end>.csv"
  (do scripts/uac_quality_extract.py ghi). Định nghĩa active-day: config/ga4_event_classes.json → `_default`.
- cấp ô (sản phẩm không có GA4 gắn camp): productPerf ngày `Raw Data/Product Performance Metrics/<năm>/
  <MÃ>_productPerf_daily_<năm>.csv` — tên chỉ số giữ nguyên văn nguồn (`R1 Rate1`, …), chỉ CHỌN ô, không cộng tỉ lệ.
Cohort gom theo tuần T2–CN không chồng lấn; nền = 8 tuần trước của chính camp; n < quality.min_n_state → THIẾU MẪU;
NHỊP TUẦN (LuongTD chốt 07/11/2026): bảng GA4 chỉ kéo 1 lần/tuần (lượt QUALITY, mặc định thứ Năm 13:45) — tuần chấm
= types.quality_verdict_week: tuần sẵn sàng (CN + 4 ≤ as_of) nếu đã kéo đủ 7 ngày, ngược lại tuần bắt buộc
(CN + quality.week_staleness_days ≤ as_of). Verdict của một tuần áp cho mọi ngày tới khi tuần sau được kéo;
cổng R1/R3 chỉ bật khi pool ≥ quality.pool_min_n trong ≤ pool_max_days ngày cohort. Trong cửa sổ lịch → tối đa VÀNG.

Quy ước đọc số (plan §4):
- Đếm NGƯỜI, không cộng tỉ lệ: tỉ lệ tuần = Σ người giữ chân ÷ Σ n của các dòng ĐÃ CHÍN (cohort + k ngày ≤ ngày
  bảng GA4 có ở lúc trích = ngày `extracted_at` − 1). Ô trống (chưa chín / không đo) = None, không phải 0.
- z = (p̂ − p₀)/√(p₀(1−p₀)/n + τ²), τ² = phương sai giữa các tuần nền (stats.binom_z, stats.between_week_var).
- VÀNG: z ≤ −2 và R1 tương đối ≤ −10%, tuyệt đối ≥ 1,5 điểm % (R3 −15% / 1,0) · ĐỎ: z ≤ −3 và R1 ≤ −20%
  (R3 ≤ −25%), hoặc VÀNG 2 tuần liền, hoặc D10 (onboarding ≤ 0,5 × trung vị nền). Holm cho R1/R3/onboarding.
- CUSUM phía giảm trên phần dư R1 theo ngày đã hiệu chỉnh thứ (stats.cusum_dow) — chỉ đẩy VÀNG khi mức sụt
  tương đối cũng qua ngưỡng VÀNG. Thời lượng/event/phiên D0: z bền (MAD), giảm ≥ 25% chỉ đẩy VÀNG.
- Trạng thái gán bằng z THÔ (để bước quy nguyên nhân thấy được organic cùng sụt); z trên CHÊNH LỆCH với organic
  cùng thị trường (`z_diff`) được tính và ghi kèm. Trong cửa sổ lịch (mọi FreezeWindow giao tuần cohort, đúng phạm
  vi ô) trạng thái tối đa là VÀNG.
- Quy nguyên nhân: APP_OR_SEASON (organic cùng thị trường sụt cùng dấu, z ≤ −1,5, mức sụt tương đối ≥ 50% của
  UAC) → APP_RELEASE (> 50% cohort ở bản app mới nhất, bản đó là mới so với nền và gánh mức sụt) →
  TRAFFIC_QUALITY (kèm phân rã shift-share tỉ lệ / cơ cấu trên ad group × nước).
"""
from __future__ import annotations

import csv
import dataclasses
import re
import statistics
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import stats as S  # noqa: E402

GROUP_UAC = "uac"
GROUP_ORGANIC = "organic_play"
QUALITY_FAMILY = ("GA4", "uac_quality")
PERF_FAMILY = "Product Performance Metrics"
PERF_R1 = "R1 Rate1"                # tên cột nguyên văn của nguồn
PERF_NEW_USER = "New User1"
PERF_TOTAL_TOKENS = frozenset({"_ALL", "ALL"})   # dòng tổng giả của nguồn — luôn bỏ
PERF_PLATFORM = {T.Platform.ANDROID: "Android", T.Platform.IOS: "iOS"}
GA4_LAG_DAYS = 1                    # bảng GA4 ngày D-1 về trong ngày D
R3_DAYS = 3
EVIDENCE_TIER = "T2"                # quan sát từ chỉ số (analysis-integrity, cổng 2)

# metric → (cột, số ngày cần chín, chiều xấu: -1 = giảm là xấu, +1 = tăng là xấu)
_BINOM: dict[str, tuple[str, int, int]] = {
    "r1": ("r1_users", 1, -1),
    "r3": ("r3_users", 3, -1),
    "onboarding": ("onboarding_users", 0, -1),
    "bounce": ("bounce_users", 0, +1),
    "app_remove_d0": ("app_remove_d0_users", 0, +1),
}
_AUX: dict[str, str] = {
    "d0_active_events": "d0_active_events_median",
    "d0_engagement_ms": "d0_engagement_ms_median",
    "d0_sessions": "d0_sessions_median",
}
_HOLM_SET = ("r1", "r3", "onboarding")
_SEV = {T.QualityState.GREEN: 0, T.QualityState.AMBER: 1, T.QualityState.RED: 2}
_TRAFFIC_LIKE = (T.QualityCause.TRAFFIC_QUALITY, T.QualityCause.UNATTRIBUTED, T.QualityCause.NONE)
_DOWN_ONLY = (T.QualityState.INSUFFICIENT, T.QualityState.DATA_MISSING, T.QualityState.NO_BASELINE)

# Tham số chưa có trong bộ khoá policy chuẩn — giá trị mặc định là quy ước thống kê, policy ghi đè được.
_OPTIONAL_DEFAULTS: dict[str, Any] = {
    "quality.holm_alpha": 0.05,
    "quality.min_baseline_weeks": 4,
    "quality.onboarding": {"amber": {"z": -2.0, "rel": -0.10}},
    "quality.aux_rate_amber_rel": 0.25,
    "quality.aux_rate_amber_z": -3.0,   # tỉ lệ nền thấp (bounce, app_remove): +25% chỉ ~2,5σ → cần z chặt hơn
    "quality.release_other_min_n": 100,
    "diagnose.d10_onboarding_x_median": 0.5,
}


# ============================================================================ tiện ích chung
def _req(policy: T.PolicyBundle, key: str) -> Any:
    v = policy.get(key) if policy is not None else None
    if v is None:
        raise T.ConfigError(f"Chính sách thiếu khoá `{key}` (config/uac_autopilot.json) — cổng chất lượng không chạy.")
    return v


def _opt(policy: Optional[T.PolicyBundle], key: str) -> Any:
    v = policy.get(key) if policy is not None else None
    return _OPTIONAL_DEFAULTS[key] if v is None else v


def week_monday(d: date) -> date:
    return d - timedelta(days=d.weekday())


def eval_week(as_of: date) -> date:
    """Tuần cohort (T2) mới nhất đã chín R3: CN của tuần ≤ as_of − (trễ GA4 + 3 ngày) — = types.quality_ready_week."""
    return T.quality_ready_week(as_of)


def staleness_days(policy: Optional[T.PolicyBundle]) -> int:
    """quality.week_staleness_days (policy) — thiếu thì mặc định của types."""
    v = policy.get("quality.week_staleness_days") if policy is not None else None
    return int(v) if v is not None else T.QUALITY_WEEK_STALENESS_DEFAULT


def verdict_week(as_of: date, rows: Sequence[T.QualityRow], policy: Optional[T.PolicyBundle]
                 ) -> tuple[date, date, bool]:
    """(tuần chấm, tuần bắt buộc, đủ 7 ngày?) — xem types.quality_verdict_week."""
    return T.quality_verdict_week(as_of, rows, staleness_days(policy))


def _week_label(d: date) -> str:
    return d.isoformat()


def _extracted_day(r: T.QualityRow) -> Optional[date]:
    try:
        return date.fromisoformat(str(r.extracted_at or "")[:10])
    except ValueError:
        return None


def _mature(r: T.QualityRow, k: int) -> bool:
    if k <= 0:
        return True
    ed = _extracted_day(r)
    return ed is None or r.cohort_date + timedelta(days=k) <= ed - timedelta(days=GA4_LAG_DAYS)


def _count(rows: Iterable[T.QualityRow], metric: str) -> tuple[int, int]:
    field_, k, _ = _BINOM[metric]
    u = n = 0
    for r in rows:
        v = getattr(r, field_, None)
        if v is None or not r.n or r.n <= 0 or not _mature(r, k):
            continue
        u += int(v)
        n += int(r.n)
    return u, n


def _wmedian(pairs: Sequence[tuple[float, float]]) -> Optional[float]:
    """Trung vị có trọng số (giá trị, trọng số). Trung vị các dòng ≈ trung vị cohort (không cộng được trung vị)."""
    pts = sorted((float(v), float(w)) for v, w in pairs if v is not None and w and w > 0)
    if not pts:
        return None
    tot = sum(w for _, w in pts)
    acc = 0.0
    for v, w in pts:
        acc += w
        if acc >= tot / 2.0:
            return v
    return pts[-1][0]


def _aux_value(rows: Iterable[T.QualityRow], field_: str) -> Optional[float]:
    return _wmedian([(getattr(r, field_, None), r.n) for r in rows])


def _norm_country(s: Any) -> str:
    txt = str(s or "").strip()
    if not txt:
        return ""
    try:
        import registry as _reg  # noqa: WPS433
        code = _reg.normalize_market(txt)
    except Exception:  # noqa: BLE001 — gốc giả/không có markets.json → giữ nguyên
        code = None
    return (code or txt).upper()


def _version_key(v: str) -> tuple:
    parts = re.split(r"[.\-_ ]+", str(v or "").strip())
    out = []
    for p in parts:
        out.append((0, int(p), "") if p.isdigit() else (1, 0, p))
    return tuple(out)


def _worst(states: Iterable[T.QualityState]) -> T.QualityState:
    best = T.QualityState.GREEN
    for s in states:
        if s in _SEV and _SEV[s] > _SEV[best]:
            best = s
    return best


def _round(x: Optional[float], nd: int = 6) -> Optional[float]:
    return None if x is None else round(float(x), nd)


# ============================================================================ nguồn + năng lực
def quality_dir(code: str) -> Path:
    import product as _product  # noqa: WPS433
    return _product.raw_dir(*QUALITY_FAMILY, code=code)


def _perf_files(code: str, years: Optional[Iterable[int]] = None) -> list[Path]:
    import product as _product  # noqa: WPS433
    base = _product.raw_dir(PERF_FAMILY, code=code)
    if not base.exists():
        return []
    files = sorted(base.glob(f"*/{code}_productPerf_daily_*.csv"))
    if years is not None:
        ys = {str(y) for y in years}
        files = [f for f in files if f.parent.name in ys]
    return [_product.assert_owner(f, code) for f in files]


def capability(ctx: T.ProductCtx, control: T.ControlFile) -> T.QualityLevel:
    """CAMPAIGN khi có nguồn gắn camp (ga4_dataset hoặc control.quality_sources) — tỉ lệ gắn đo ở attach_rate;
    CELL khi chỉ có productPerf; NONE khi không có gì."""
    if ctx.ga4_dataset or (control.quality_sources or []):
        return T.QualityLevel.CAMPAIGN
    if _perf_files(ctx.code):
        return T.QualityLevel.CELL
    return T.QualityLevel.NONE


def _int_or_none(v: Any) -> Optional[int]:
    if v is None:
        return None
    s = str(v).strip()
    if not s:
        return None
    try:
        return int(round(float(s)))
    except ValueError:
        return None


def _float_or_none(v: Any) -> Optional[float]:
    if v is None:
        return None
    s = str(v).strip()
    if not s:
        return None
    try:
        return float(s)
    except ValueError:
        return None


def row_from_dict(d: Mapping[str, Any]) -> T.QualityRow:
    """Một dòng CSV → QualityRow. Ô trống của chỉ số đếm = None (chưa chín / không đo), KHÔNG phải 0."""
    return T.QualityRow(
        cohort_date=date.fromisoformat(str(d["cohort_date"]).strip()[:10]),
        traffic_group=str(d.get("traffic_group") or "").strip(),
        campaign_id=str(d.get("campaign_id") or "").strip(),
        ad_group=str(d.get("ad_group") or "").strip(),
        country=_norm_country(d.get("country")),
        platform=str(d.get("platform") or "").strip().upper(),
        app_version=str(d.get("app_version") or "").strip(),
        n=_int_or_none(d.get("n")) or 0,
        r1_users=_int_or_none(d.get("r1_users")),            # type: ignore[arg-type]
        r3_users=_int_or_none(d.get("r3_users")),            # type: ignore[arg-type]
        r7_users=_int_or_none(d.get("r7_users")),            # type: ignore[arg-type]
        onboarding_users=_int_or_none(d.get("onboarding_users")),   # type: ignore[arg-type]
        bounce_users=_int_or_none(d.get("bounce_users")),    # type: ignore[arg-type]
        app_remove_d0_users=_int_or_none(d.get("app_remove_d0_users")),  # type: ignore[arg-type]
        d0_active_events_median=_float_or_none(d.get("d0_active_events_median")),
        d0_engagement_ms_median=_float_or_none(d.get("d0_engagement_ms_median")),
        d0_sessions_median=_float_or_none(d.get("d0_sessions_median")),
        active_rule=str(d.get("active_rule") or "").strip(),
        extracted_at=str(d.get("extracted_at") or "").strip(),
    )


def row_key(r: T.QualityRow) -> tuple:
    return (r.cohort_date, r.traffic_group, r.campaign_id, r.ad_group, r.country, r.platform, r.app_version)


def dedupe_rows(rows: Iterable[T.QualityRow]) -> list[T.QualityRow]:
    """Khoá = (cohort_date, nhóm, camp, ad group, nước, nền tảng, bản app); giữ dòng có extracted_at MỚI nhất
    (lượt trích sau có cohort đã chín hơn)."""
    best: dict[tuple, T.QualityRow] = {}
    for r in rows:
        k = row_key(r)
        cur = best.get(k)
        if cur is None or str(r.extracted_at) >= str(cur.extracted_at):
            best[k] = r
    return sorted(best.values(), key=lambda r: (r.cohort_date, r.traffic_group, r.campaign_id, r.ad_group,
                                                r.country, r.platform, r.app_version))


def load_quality_rows(code: str, start: date, end: date) -> list[T.QualityRow]:
    """Đọc MỌI file `<MÃ>_uac_quality_*.csv` của chính sản phẩm (tích luỹ), khử trùng theo khoá, lọc cohort trong
    [start, end]. Không có thư mục/file → []. File mang mã sản phẩm khác → lỗi (product.assert_owner)."""
    import product as _product  # noqa: WPS433
    d = quality_dir(code)
    if not d.exists():
        return []
    rows: list[T.QualityRow] = []
    for f in sorted(d.glob(f"{code}_uac_quality_*.csv")):
        _product.assert_owner(f, code)
        try:
            with open(f, encoding="utf-8-sig", newline="") as fh:
                rd = csv.DictReader(fh)
                missing = [c for c in ("cohort_date", "traffic_group", "campaign_id", "n")
                           if c not in (rd.fieldnames or [])]
                if missing:
                    raise T.DataError(f"File chất lượng {f.name} thiếu cột {', '.join(missing)} "
                                      "(khuôn types.QUALITY_COLUMNS).")
                for d_ in rd:
                    try:
                        r = row_from_dict(d_)
                    except (KeyError, ValueError):
                        continue
                    if start <= r.cohort_date <= end:
                        rows.append(r)
        except (UnicodeDecodeError, csv.Error) as exc:
            # AGN-INT-2 (vòng chốt): file hỏng byte → DataError (run.py coi như không có số chất lượng cấp camp)
            raise T.DataError(f"File chất lượng {f.name} hỏng, không đọc được ({type(exc).__name__}).") from exc
    return dedupe_rows(rows)


def attach_rate(rows: Sequence[T.QualityRow], bundle: T.FactsBundle) -> dict[str, float]:
    """campaign_id → (user GA4 gắn camp ÷ install Google). < quality.attach_rate_min → coi như cấp ô.

    Chỉ so trên các ngày CÓ ở cả hai nguồn (ngày cohort GA4 ∩ ngày đã chín của bảng sự kiện)."""
    ga4_days = {r.cohort_date for r in rows if r.traffic_group == GROUP_UAC}
    limit = bundle.data_through
    inst: dict[str, float] = defaultdict(float)
    days_by_c: dict[str, set] = defaultdict(set)
    for d in bundle.days:
        if d.date not in ga4_days or (limit is not None and d.date > limit):
            continue
        inst[d.campaign_id] += float(d.installs or 0.0)
        days_by_c[d.campaign_id].add(d.date)
    users: dict[str, float] = defaultdict(float)
    for r in rows:
        if r.traffic_group != GROUP_UAC or r.cohort_date not in days_by_c.get(r.campaign_id, ()):
            continue
        users[r.campaign_id] += float(r.n or 0)
    return {cid: round(users.get(cid, 0.0) / v, 4) for cid, v in inst.items() if v > 0}


# ============================================================================ chấm một đơn vị
def _index_weeks(rows: Iterable[T.QualityRow]) -> dict[date, list[T.QualityRow]]:
    out: dict[date, list[T.QualityRow]] = defaultdict(list)
    for r in rows:
        out[week_monday(r.cohort_date)].append(r)
    return out


def _concat(weeks: Mapping[date, list[T.QualityRow]], mondays: Iterable[date]) -> list[T.QualityRow]:
    out: list[T.QualityRow] = []
    for m in mondays:
        out.extend(weeks.get(m, []))
    return out


def _binom_eval(metric: str, cur: Sequence[T.QualityRow], base: Sequence[Sequence[T.QualityRow]]) -> dict[str, Any]:
    u, n = _count(cur, metric)
    out: dict[str, Any] = {"users": u, "n": n, "p": _round(u / n) if n else None}
    pairs = [x for x in (_count(b, metric) for b in base) if x[1] > 0]
    out["base_weeks"] = len(pairs)
    if not n or not pairs:
        return out
    u0, n0 = sum(a for a, _ in pairs), sum(b for _, b in pairs)
    p0 = u0 / n0
    tau2 = S.between_week_var([a / b for a, b in pairs], [b for _, b in pairs])
    p = u / n
    z = S.binom_z(p, p0, n, tau2)
    sign = _BINOM[metric][2]
    zb = None if z is None else (z if sign < 0 else -z)          # z theo chiều XẤU (âm = xấu đi)
    out.update({"p0": _round(p0), "n0": n0, "tau2": _round(tau2, 8), "z": _round(z, 4), "z_bad": _round(zb, 4),
                "rel": _round(p / p0 - 1.0) if p0 > 0 else None, "abs_pp": _round((p - p0) * 100.0, 4),
                "p_value": _round(S.norm_sf(-zb), 8) if zb is not None else None,
                "base_rates": [_round(a / b) for a, b in pairs]})
    return out


def _aux_eval(field_: str, cur: Sequence[T.QualityRow], base: Sequence[Sequence[T.QualityRow]]) -> dict[str, Any]:
    x = _aux_value(cur, field_)
    series = [v for v in (_aux_value(b, field_) for b in base) if v is not None]
    out: dict[str, Any] = {"x": x, "base_weeks": len(series)}
    if x is None or len(series) < 3:
        return out
    med = statistics.median(series)
    out.update({"median0": med, "rel": _round(x / med - 1.0) if med > 0 else None,
                "robust_z": _round(S.robust_z(x, series), 4)})
    return out


def _org_diff(m: Mapping[str, Any], o: Mapping[str, Any]) -> Optional[float]:
    """z trên chênh lệch UAC − organic cùng thị trường (plan §4 mùa vụ)."""
    need = ("p", "p0", "n")
    if any(m.get(k) in (None, 0) for k in need) or any(o.get(k) in (None, 0) for k in need):
        return None
    p0, q0 = float(m["p0"]), float(o["p0"])
    if not (0 < p0 < 1 and 0 < q0 < 1):
        return None
    var = (p0 * (1 - p0) / m["n"] + float(m.get("tau2") or 0.0) + q0 * (1 - q0) / o["n"] + float(o.get("tau2") or 0.0))
    if var <= 0:
        return None
    return ((float(m["p"]) - p0) - (float(o["p"]) - q0)) / var ** 0.5


def _rate_state(m: Mapping[str, Any], th: Mapping[str, Any]) -> T.QualityState:
    z, rel, ab = m.get("z"), m.get("rel"), m.get("abs_pp")
    if z is None or rel is None:
        return T.QualityState.GREEN
    red, amber = th.get("red") or {}, th.get("amber") or {}
    if red and z <= float(red["z"]) and rel <= float(red["rel"]):
        return T.QualityState.RED
    if amber and z <= float(amber["z"]) and rel <= float(amber["rel"]) and -(ab or 0.0) >= float(amber.get("abs_pp", 0.0)):
        return T.QualityState.AMBER
    return T.QualityState.GREEN


def _daily_r1(rows: Iterable[T.QualityRow]) -> list[tuple[date, float]]:
    by: dict[date, list[T.QualityRow]] = defaultdict(list)
    for r in rows:
        by[r.cohort_date].append(r)
    pts = []
    for d in sorted(by):
        u, n = _count(by[d], "r1")
        if n > 0:
            pts.append((d, u / n))
    return pts


def _raw_state(weeks: Mapping[date, list[T.QualityRow]], week: date, policy: T.PolicyBundle, *,
               organic_weeks: Optional[Mapping[date, list[T.QualityRow]]] = None,
               anchor_mondays: Sequence[date] = ()) -> dict[str, Any]:
    """Trạng thái THÔ của một đơn vị (camp + chuỗi thay thế, hoặc gộp ô) cho tuần `week` — chưa áp luật
    VÀNG 2 tuần liền, chưa chặn mùa vụ, chưa quy nguyên nhân."""
    min_n = int(_req(policy, "quality.min_n_state"))
    pool_min = int(_req(policy, "quality.pool_min_n"))
    pool_days = int(_req(policy, "quality.pool_max_days"))
    bw = int(_req(policy, "quality.baseline_weeks"))
    min_bw = int(_opt(policy, "quality.min_baseline_weeks"))
    cur7 = weeks.get(week, [])
    n_week = sum(int(r.n or 0) for r in cur7)
    res: dict[str, Any] = {"week": week, "n": n_week, "metrics": {}, "reasons": [], "gate": False,
                           "sample_weeks": [week], "base_weeks": []}
    if n_week < min_n:
        res["state"] = T.QualityState.INSUFFICIENT
        res["reasons"].append(f"Tuần cohort {week:%d/%m}: n = {n_week} < {min_n} — chưa gán trạng thái (THIẾU MẪU).")
        return res
    # ---- cổng R1/R3: pool ≥ pool_min trong ≤ pool_days ngày cohort
    sample = [week]
    _, n_r1 = _count(cur7, "r1")
    if n_r1 >= pool_min:
        gate = True
    else:
        gate = False
        if pool_days >= 14:
            prev = week - timedelta(days=7)
            _, n14 = _count(cur7 + weeks.get(prev, []), "r1")
            if n14 >= pool_min:
                gate, sample = True, [prev, week]
    first = min(sample)
    base_m = [first - timedelta(days=7 * i) for i in range(bw, 0, -1)]
    base_w = [week - timedelta(days=7 * i) for i in range(bw, 0, -1)]
    base_rows = [weeks.get(m, []) for m in base_m]
    base_rows_w = [weeks.get(m, []) for m in base_w]
    present = [b for b in base_rows_w if sum(int(r.n or 0) for r in b) > 0]
    res.update({"gate": gate, "sample_weeks": sample, "base_weeks": [m for m in base_w if weeks.get(m)]})
    if len(present) < min_bw or sum(int(r.n or 0) for b in present for r in b) < min_n:
        res["state"] = T.QualityState.NO_BASELINE
        res["reasons"].append(f"Nền chỉ có {len(present)} tuần cohort (cần ≥ {min_bw} trong {bw} tuần trước) — CHƯA CÓ NỀN.")
        return res
    sample_rows = _concat(weeks, sample)
    metrics: dict[str, dict[str, Any]] = {}
    for m in ("r1", "r3"):
        metrics[m] = _binom_eval(m, sample_rows if gate else cur7, base_rows if gate else base_rows_w)
        metrics[m]["gate"] = gate
        metrics[m]["sample_days"] = 7 * len(sample) if gate else 7
    for m in ("onboarding", "bounce", "app_remove_d0"):
        metrics[m] = _binom_eval(m, cur7, base_rows_w)
    for m, f in _AUX.items():
        metrics[m] = _aux_eval(f, cur7, base_rows_w)
    if organic_weeks:
        o_sample = _concat(organic_weeks, sample if gate else [week])
        o_base = [organic_weeks.get(x, []) for x in (base_m if gate else base_w)]
        for m in ("r1", "r3"):
            o = _binom_eval(m, o_sample, o_base)
            metrics[m]["organic"] = {k: o.get(k) for k in ("p", "p0", "n", "z", "rel")}
            metrics[m]["z_diff"] = _round(_org_diff(metrics[m], o), 4)
    if anchor_mondays:
        a_rows = _concat(weeks, anchor_mondays)
        for m in ("r1", "r3"):
            u, n = _count(a_rows, m)
            if n > 0 and metrics[m].get("p") is not None:
                pa = u / n
                metrics[m]["p_anchor"] = _round(pa)
                metrics[m]["rel_anchor"] = _round(metrics[m]["p"] / pa - 1.0) if pa > 0 else None
    # ---- Holm cho R1/R3/onboarding (chỉ các chỉ số đang được chấm)
    alpha = float(_opt(policy, "quality.holm_alpha"))
    pv = {m: metrics[m].get("p_value") for m in _HOLM_SET
          if metrics[m].get("p_value") is not None and (m == "onboarding" or gate)}
    holm = S.holm(pv, alpha) if pv else {}
    for m in pv:
        metrics[m]["holm_reject"] = bool(holm.get(m))
    states: list[T.QualityState] = []
    reasons: list[str] = res["reasons"]
    thr = {"r1": _req(policy, "quality.r1"), "r3": _req(policy, "quality.r3")}
    for m in ("r1", "r3"):
        st = _rate_state(metrics[m], thr[m]) if gate else T.QualityState.GREEN
        if st is not T.QualityState.GREEN and not metrics[m].get("holm_reject"):
            reasons.append(f"{m.upper()} sụt nhưng không qua hiệu chỉnh Holm (α = {alpha}) — giữ XANH.")
            st = T.QualityState.GREEN
        metrics[m]["state"] = st.value
        if st is not T.QualityState.GREEN:
            mm = metrics[m]
            reasons.append(f"{m.upper()} {mm['p'] * 100:.1f}% so với nền {mm['p0'] * 100:.1f}% "
                           f"({mm['rel'] * 100:+.1f}%, z = {mm['z']:.2f}, n = {mm['n']}) → {T.QUALITY_LABEL_VI[st]}.")
        states.append(st)
    if not gate:
        reasons.append(f"Pool R1 chưa đạt {pool_min} user trong ≤ {pool_days} ngày cohort — chỉ dùng chỉ báo sớm "
                       "(onboarding, bounce, event D0, app_remove D0) và R1/R3 gộp cấp ô.")
    # onboarding: VÀNG theo z + Holm; ĐỎ theo D10
    ob = metrics["onboarding"]
    ob_state = T.QualityState.GREEN
    oth = (_opt(policy, "quality.onboarding") or {}).get("amber") or {}
    if (ob.get("z_bad") is not None and ob.get("holm_reject") and ob["z_bad"] <= float(oth.get("z", -2.0))
            and (ob.get("rel") or 0.0) <= float(oth.get("rel", -0.10))):
        ob_state = T.QualityState.AMBER
        reasons.append(f"Onboarding {ob['p'] * 100:.1f}% so với nền {ob['p0'] * 100:.1f}% (z = {ob['z']:.2f}) → VÀNG.")
    d10 = float(_opt(policy, "diagnose.d10_onboarding_x_median"))
    if ob.get("p") is not None and ob.get("base_rates"):
        med0 = statistics.median(ob["base_rates"])
        if med0 > 0 and ob["p"] <= d10 * med0:
            ob_state = T.QualityState.RED
            ob["d10"] = True
            reasons.append(f"D10: onboarding {ob['p'] * 100:.1f}% ≤ {d10:g} × trung vị nền {med0 * 100:.1f}% → ĐỎ.")
    ob["state"] = ob_state.value
    states.append(ob_state)
    primary: list[T.QualityState] = list(states)      # R1/R3/onboarding (+ CUSUM bên dưới) — chỉ số "tự hành động"
    # bounce / app_remove D0: tăng là xấu — chỉ đẩy VÀNG
    aux_rate = float(_opt(policy, "quality.aux_rate_amber_rel"))
    aux_rate_z = float(_opt(policy, "quality.aux_rate_amber_z"))
    amber_z = float((thr["r1"].get("amber") or {}).get("z", -2.0))
    for m in ("bounce", "app_remove_d0"):
        mm = metrics[m]
        st = T.QualityState.GREEN
        if mm.get("z_bad") is not None and mm["z_bad"] <= aux_rate_z and (mm.get("rel") or 0.0) >= aux_rate:
            st = T.QualityState.AMBER
            reasons.append(f"{m} {mm['p'] * 100:.1f}% so với nền {mm['p0'] * 100:.1f}% ({mm['rel'] * 100:+.1f}%) → VÀNG.")
        mm["state"] = st.value
        states.append(st)
    # thời lượng / event / phiên D0: z bền, giảm ≥ 25% chỉ đẩy VÀNG
    aux_drop = float(_req(policy, "quality.aux_drop_amber"))
    for m in _AUX:
        mm = metrics[m]
        st = T.QualityState.GREEN
        rel, rz = mm.get("rel"), mm.get("robust_z")
        if rel is not None and rel <= aux_drop and (rz is None or rz <= amber_z):
            st = T.QualityState.AMBER
            reasons.append(f"{m} giảm {rel * 100:.0f}% so với trung vị 8 tuần (z bền = "
                           f"{'—' if rz is None else f'{rz:.2f}'}) → tối đa VÀNG.")
        mm["state"] = st.value
        states.append(st)
    # CUSUM R1 theo ngày (hiệu chỉnh thứ) — chỉ khi cổng R1 bật
    if gate:
        cz = _req(policy, "quality.cusum")
        base_pts = _daily_r1(_concat(weeks, base_m))
        cur_pts = _daily_r1(sample_rows)
        cs = {"alarm": False}
        if len(base_pts) >= 14 and cur_pts:
            cs = S.cusum_dow(base_pts + cur_pts, baseline_n=len(base_pts), k=float(cz["k"]), h=float(cz["h"]))
        metrics["cusum_r1"] = {"alarm": bool(cs.get("alarm")), "max": _round(cs.get("max"), 4),
                               "base_days": len(base_pts), "days": len(cur_pts)}
        r1_amber_rel = float((thr["r1"].get("amber") or {}).get("rel", -0.10))
        if cs.get("alarm") and (metrics["r1"].get("rel") or 0.0) <= r1_amber_rel:
            states.append(T.QualityState.AMBER)
            primary.append(T.QualityState.AMBER)
            reasons.append("CUSUM phần dư R1 theo ngày báo động (đã hiệu chỉnh thứ trong tuần) → tối thiểu VÀNG.")
    res["metrics"] = metrics
    res["state"] = _worst(states)
    # VÀNG chỉ do chỉ số phụ (bounce, app_remove D0, thời lượng/event/phiên D0): plan §4 "chỉ đẩy lên VÀNG, không tự
    # hành động" → chỉ cấm tăng; không leo ĐỎ theo "VÀNG 2 tuần", không kích hoạt hoàn/phán xấu
    res["aux_only"] = res["state"] is T.QualityState.AMBER and _worst(primary) is T.QualityState.GREEN
    return res


def _unit_rows(rows: Sequence[T.QualityRow], ids: set[str]) -> list[T.QualityRow]:
    return [r for r in rows if r.traffic_group == GROUP_UAC and r.campaign_id in ids]


def _organic_for(organic: Sequence[T.QualityRow], countries: set[str], platforms: set[str]) -> list[T.QualityRow]:
    return [r for r in organic if r.traffic_group == GROUP_ORGANIC
            and (not countries or r.country in countries) and (not platforms or r.platform in platforms)]


def assess_campaign(rows: Sequence[T.QualityRow], campaign_id: str, *, week_start: date, policy: T.PolicyBundle,
                    organic: Sequence[T.QualityRow], season_capped: bool = False,
                    lineage_ids: Iterable[str] = (), anchor_end: Optional[date] = None) -> T.QualityVerdict:
    """VÀNG: z ≤ −2 và R1 rel ≤ −10%, abs ≥ 1,5 điểm % (R3 −15% / 1,0) · ĐỎ: z ≤ −3 và R1 ≤ −20% (R3 ≤ −25%),
    hoặc VÀNG 2 tuần liền, hoặc D10. Holm cho R1/R3/onboarding; CUSUM; thời lượng/event dùng z bền chỉ đẩy VÀNG.

    `lineage_ids` = camp cũ trong chuỗi `replaces` (nền tính chung). `anchor_end` (tuỳ chọn) = ngày kích hoạt
    autopilot → mốc đông cứng = 8 tuần trước ngày đó (chỉ báo cáo + lý do, không đổi trạng thái)."""
    week = week_monday(week_start)
    ids = {str(campaign_id)} | {str(x) for x in lineage_ids if x}
    unit = _unit_rows(rows, ids)
    weeks = _index_weeks(unit)
    bw = int(_req(policy, "quality.baseline_weeks"))
    win_lo = week - timedelta(days=7 * (bw + 2))
    countries = {r.country for r in unit if r.cohort_date >= win_lo and r.country}
    platforms = {r.platform for r in unit if r.cohort_date >= win_lo and r.platform}
    org = _organic_for(organic, countries, platforms)
    org_weeks = _index_weeks(org) if org else None
    anchor_m: list[date] = []
    if anchor_end is not None:
        a_end = week_monday(anchor_end)
        anchor_m = [a_end - timedelta(days=7 * i) for i in range(bw, 0, -1)]
    cur = _raw_state(weeks, week, policy, organic_weeks=org_weeks, anchor_mondays=anchor_m)
    state: T.QualityState = cur["state"]
    reasons = list(cur["reasons"])
    aux_only = bool(cur.get("aux_only"))
    if state is T.QualityState.AMBER and not aux_only:
        prev = _raw_state(weeks, week - timedelta(days=7), policy, organic_weeks=org_weeks)
        if (prev["state"] is T.QualityState.RED
                or (prev["state"] is T.QualityState.AMBER and not prev.get("aux_only"))):
            state = T.QualityState.RED
            reasons.append(f"VÀNG 2 tuần liền (tuần {week - timedelta(days=7):%d/%m} cũng "
                           f"{T.QUALITY_LABEL_VI[prev['state']]}) → ĐỎ.")
    metrics = dict(cur["metrics"])
    for m in ("r1", "r3"):
        ra = (metrics.get(m) or {}).get("rel_anchor")
        red_rel = float(((_req(policy, f"quality.{m}")).get("red") or {}).get("rel", -0.20))
        if ra is not None and ra <= red_rel:
            reasons.append(f"{m.upper()} thấp hơn mốc trước autopilot {ra * 100:+.1f}% — nền 8 tuần có thể đã trôi.")
    metrics["unit"] = {"ids": sorted(ids), "countries": sorted(countries), "platforms": sorted(platforms),
                       "sample_weeks": [_week_label(x) for x in cur["sample_weeks"]],
                       "base_weeks": [_week_label(x) for x in cur["base_weeks"]], "gate": cur["gate"]}
    flags: dict[str, Any] = {}
    if "IOS" in platforms:
        flags["ios_proposal_only"] = True
        reasons.append("iOS: chất lượng chỉ để đề xuất, không tự hành động.")
    if aux_only and state is T.QualityState.AMBER:
        flags["aux_only"] = True
        reasons.append("VÀNG chỉ do chỉ số phụ — chỉ cấm tăng, không tự hoàn/không leo ĐỎ.")
    metrics["flags"] = flags
    capped = bool(season_capped)
    if capped and state is T.QualityState.RED:
        state = T.QualityState.AMBER
        reasons.append("Trong cửa sổ lịch mùa vụ → trạng thái tối đa VÀNG.")
    return T.QualityVerdict(campaign_id=str(campaign_id), cell=None, level=T.QualityLevel.CAMPAIGN, state=state,
                            cause=T.QualityCause.NONE, week=_week_label(week), n=int(cur["n"]), metrics=metrics,
                            shift_share={}, season_capped=capped, evidence_tier=EVIDENCE_TIER, reasons=reasons)


# ============================================================================ quy nguyên nhân
def _primary_metric(v: T.QualityVerdict) -> str:
    order = [m for m in ("r1", "r3", "onboarding") if (v.metrics.get(m) or {}).get("state") in ("AMBER", "RED")]
    if order:
        return order[0]
    return "r1"


def shift_share(rows: Sequence[T.QualityRow], campaign_id: str, week_start: date, base_weeks: int, *,
                ids: Iterable[str] = (), sample_weeks: Optional[Sequence[date]] = None) -> dict:
    """Phân rã phần do TỈ LỆ vs phần do CƠ CẤU trên ad group (× nước nếu camp đa quốc gia).

    Δp = Σ s⁰ᵢ(rᵢ − r⁰ᵢ) [tỉ lệ] + Σ (sᵢ − s⁰ᵢ) r⁰ᵢ [cơ cấu] + Σ (sᵢ − s⁰ᵢ)(rᵢ − r⁰ᵢ) [tương tác] — cộng ĐÚNG bằng
    tổng. Phân khúc mới (không có ở nền) lấy r⁰ = tỉ lệ nền chung; phân khúc đã tắt lấy r = r⁰."""
    uid = {str(campaign_id)} | {str(x) for x in ids if x}
    unit = _unit_rows(rows, uid)
    wk = week_monday(week_start)
    sample = [week_monday(x) for x in (sample_weeks or [wk])]
    first = min(sample)
    base_m = [first - timedelta(days=7 * i) for i in range(int(base_weeks), 0, -1)]
    s_set, b_set = set(sample), set(base_m)
    multi = len({r.country for r in unit if week_monday(r.cohort_date) in s_set | b_set and r.country}) > 1
    by = ["ad_group", "country"] if multi else ["ad_group"]

    def seg(r: T.QualityRow) -> str:
        return f"{r.ad_group or '(không rõ)'} · {r.country}" if multi else (r.ad_group or "(không rõ)")

    cur_rows = [r for r in unit if week_monday(r.cohort_date) in s_set]
    base_rows = [r for r in unit if week_monday(r.cohort_date) in b_set]
    out: dict[str, Any] = {"by": by, "week": wk.isoformat(), "sample_weeks": [x.isoformat() for x in sample],
                           "base_weeks": [x.isoformat() for x in base_m], "metrics": {}}
    cur_n: dict[str, int] = defaultdict(int)
    base_n: dict[str, int] = defaultdict(int)
    for r in cur_rows:
        cur_n[seg(r)] += int(r.n or 0)
    for r in base_rows:
        base_n[seg(r)] += int(r.n or 0)
    out["new_segments"] = sorted(k for k in cur_n if cur_n[k] > 0 and base_n.get(k, 0) == 0)
    out["stopped_segments"] = sorted(k for k in base_n if base_n[k] > 0 and cur_n.get(k, 0) == 0)
    for metric in ("r1", "r3"):
        cg: dict[str, list[T.QualityRow]] = defaultdict(list)
        bg: dict[str, list[T.QualityRow]] = defaultdict(list)
        for r in cur_rows:
            cg[seg(r)].append(r)
        for r in base_rows:
            bg[seg(r)].append(r)
        cu = {k: _count(v, metric) for k, v in cg.items()}
        bu = {k: _count(v, metric) for k, v in bg.items()}
        N1 = sum(n for _, n in cu.values())
        N0 = sum(n for _, n in bu.values())
        if N1 <= 0 or N0 <= 0:
            out["metrics"][metric] = {"available": False}
            continue
        p1 = sum(u for u, _ in cu.values()) / N1
        p0 = sum(u for u, _ in bu.values()) / N0
        segs = []
        rate = mix = inter = 0.0
        for k in sorted(set(cu) | set(bu)):
            u1, n1 = cu.get(k, (0, 0))
            u0, n0 = bu.get(k, (0, 0))
            s1, s0 = n1 / N1, n0 / N0
            r0 = u0 / n0 if n0 > 0 else p0
            r1 = u1 / n1 if n1 > 0 else r0
            a, b, c = s0 * (r1 - r0), (s1 - s0) * r0, (s1 - s0) * (r1 - r0)
            rate, mix, inter = rate + a, mix + b, inter + c
            segs.append({"segment": k, "n": n1, "n0": n0, "share": round(s1, 6), "share0": round(s0, 6),
                         "rate": round(r1, 6), "rate0": round(r0, 6), "rate_effect": round(a, 8),
                         "mix_effect": round(b, 8), "interaction": round(c, 8)})
        segs.sort(key=lambda x: x["rate_effect"] + x["mix_effect"] + x["interaction"])
        out["metrics"][metric] = {"available": True, "p": round(p1, 6), "p0": round(p0, 6),
                                  "total": round(p1 - p0, 8), "rate": round(rate, 8), "mix": round(mix, 8),
                                  "interaction": round(inter, 8), "segments": segs}
    return out


def _org_compare(metric: str, org: Sequence[T.QualityRow], sample: Sequence[date],
                 base: Sequence[date]) -> dict[str, Any]:
    ow = _index_weeks(org)
    return _binom_eval(metric, _concat(ow, sample), [ow.get(m, []) for m in base])


def attribute(verdict: T.QualityVerdict, rows: Sequence[T.QualityRow], organic: Sequence[T.QualityRow], *,
              policy: T.PolicyBundle) -> T.QualityVerdict:
    """APP_OR_SEASON (organic cùng thị trường sụt cùng dấu, z ≤ −1,5, ≥ 50% mức sụt) → APP_RELEASE (> 50% cohort ở
    bản mới nhất) → TRAFFIC_QUALITY (kèm shift_share)."""
    if verdict.state not in (T.QualityState.AMBER, T.QualityState.RED) or not verdict.week:
        return dataclasses.replace(verdict, cause=T.QualityCause.NONE)
    unit = verdict.metrics.get("unit") or {}
    ids = set(unit.get("ids") or [verdict.campaign_id or ""])
    week = date.fromisoformat(verdict.week)
    sample = [date.fromisoformat(x) for x in (unit.get("sample_weeks") or [verdict.week])]
    bw = int(_req(policy, "quality.baseline_weeks"))
    first = min(sample)
    base_m = [first - timedelta(days=7 * i) for i in range(bw, 0, -1)]
    countries = set(unit.get("countries") or [])
    platforms = set(unit.get("platforms") or [])
    metric = _primary_metric(verdict)
    if metric == "onboarding":
        sample, base_m = [week], [week - timedelta(days=7 * i) for i in range(bw, 0, -1)]
    m = verdict.metrics.get(metric) or {}
    rel_u = m.get("rel")
    reasons = list(verdict.reasons)
    evid: dict[str, Any] = {"metric": metric, "rel_uac": rel_u}
    # 1) organic cùng thị trường
    org = _organic_for(organic, countries, platforms)
    o = _org_compare(metric, org, sample, base_m) if org else {}
    evid["organic"] = {k: o.get(k) for k in ("p", "p0", "n", "z", "rel")}
    oz, orel = o.get("z"), o.get("rel")
    org_z = float(_req(policy, "quality.organic_z"))
    share = float(_req(policy, "quality.organic_share_of_drop"))
    if (rel_u is not None and rel_u < 0 and oz is not None and orel is not None and orel < 0
            and oz <= org_z and orel <= share * rel_u):
        reasons.append(f"Organic cùng thị trường cũng sụt ({orel * 100:+.1f}%, z = {oz:.2f}) ≥ {share:.0%} mức sụt "
                       f"UAC ({rel_u * 100:+.1f}%) → do APP/MÙA: không hành động UA, báo Product.")
        metrics = dict(verdict.metrics, attribution=evid)
        return dataclasses.replace(verdict, cause=T.QualityCause.APP_OR_SEASON, metrics=metrics, reasons=reasons)
    # 2) bản app mới nhất
    unit_rows = _unit_rows(rows, ids)
    s_set = set(sample)
    cur = [r for r in unit_rows if week_monday(r.cohort_date) in s_set]
    base = [r for r in unit_rows if week_monday(r.cohort_date) in set(base_m)]
    versions = {r.app_version for r in cur if r.app_version}
    rel_share = float(_req(policy, "quality.release_share"))
    if versions:
        newest = max(versions, key=_version_key)
        # tỉ trọng bản mới đo trên TUẦN CHẤM (verdict.week), không trên mẫu gộp nhiều tuần: camp nhỏ phải gộp 2 tuần
        # cho đủ n thì bản vừa phát hành ở tuần cuối chỉ chiếm ~50% mẫu gộp dù chiếm 100% tuần chấm → bị quy nhầm cho
        # chất lượng traffic (stress test 10/11/2026)
        cur_w = [r for r in cur if week_monday(r.cohort_date) == week] or cur
        n_cur = sum(int(r.n or 0) for r in cur_w)
        n_new = sum(int(r.n or 0) for r in cur_w if r.app_version == newest)
        n_base = sum(int(r.n or 0) for r in base)
        n_base_new = sum(int(r.n or 0) for r in base if r.app_version == newest)
        share_new = n_new / n_cur if n_cur else 0.0
        share_base = n_base_new / n_base if n_base else 0.0
        p0 = m.get("p0")
        u_new, nn = _count([r for r in cur if r.app_version == newest], metric)
        u_oth, no = _count([r for r in cur if r.app_version != newest], metric)
        th_rel = float(((_req(policy, "quality.r1")).get("amber") or {}).get("rel", -0.10))
        if metric == "r3":
            th_rel = float(((_req(policy, "quality.r3")).get("amber") or {}).get("rel", -0.15))
        rel_new = (u_new / nn / p0 - 1.0) if (nn and p0) else None
        rel_oth = (u_oth / no / p0 - 1.0) if (no and p0) else None
        evid["release"] = {"newest": newest, "share": round(share_new, 4), "share_base": round(share_base, 4),
                           "rel_newest": _round(rel_new), "rel_other": _round(rel_oth), "n_other": no}
        other_min = int(_opt(policy, "quality.release_other_min_n"))
        concentrated = rel_new is not None and rel_new <= th_rel and (no < other_min or (rel_oth is not None
                                                                                         and rel_oth > th_rel))
        if share_new > rel_share and share_base < rel_share and concentrated:
            reasons.append(f"Sụt tập trung ở bản app mới nhất {newest} ({share_new:.0%} cohort, "
                           f"{rel_new * 100:+.1f}%) → APP_RELEASE: không hành động UA, báo Product.")
            metrics = dict(verdict.metrics, attribution=evid)
            return dataclasses.replace(verdict, cause=T.QualityCause.APP_RELEASE, metrics=metrics, reasons=reasons)
    # 3) chất lượng traffic + shift-share
    ss = shift_share(rows, verdict.campaign_id or next(iter(ids)), week, bw, ids=ids, sample_weeks=sample)
    mm = (ss.get("metrics") or {}).get(metric if metric in ("r1", "r3") else "r1") or {}
    if mm.get("available"):
        reasons.append(f"Quy về CHẤT LƯỢNG TRAFFIC: Δ{metric.upper()} = {mm['total'] * 100:+.2f} điểm % — do tỉ lệ "
                       f"{mm['rate'] * 100:+.2f}, do cơ cấu {mm['mix'] * 100:+.2f}, tương tác {mm['interaction'] * 100:+.2f}.")
    else:
        reasons.append("Quy về CHẤT LƯỢNG TRAFFIC (không đủ dữ liệu ad group để phân rã).")
    if ss.get("new_segments") or ss.get("stopped_segments"):
        reasons.append(f"Ad group vừa bật: {', '.join(ss.get('new_segments') or []) or '—'}; vừa tắt: "
                       f"{', '.join(ss.get('stopped_segments') or []) or '—'}.")
    metrics = dict(verdict.metrics, attribution=evid)
    return dataclasses.replace(verdict, cause=T.QualityCause.TRAFFIC_QUALITY, shift_share=ss, metrics=metrics,
                               reasons=reasons)


# ============================================================================ toàn sản phẩm
def _scope_match(scope: str, cell_id: Optional[str], cell: Optional[T.Cell]) -> bool:
    s = str(scope or "").strip()
    if not s or s.upper() == "ALL":
        return True
    if cell_id and s == cell_id:
        return True
    if cell is None:
        return False
    keys = {_norm_country(cell.market)} | {_norm_country(c) for c in (cell.countries or [])}
    return _norm_country(s) in keys


def _season_capped(windows: Sequence[T.FreezeWindow], week: date, cell_id: Optional[str],
                   cell: Optional[T.Cell]) -> list[str]:
    end = week + timedelta(days=6)
    return [w.why for w in windows if w.start <= end and w.end >= week and _scope_match(w.scope, cell_id, cell)]


def _lineage_ids(cid: str, control: T.ControlFile, bundle: Optional[T.FactsBundle]) -> set[str]:
    ids: set[str] = set()
    mc = control.campaigns.get(cid)
    if mc is not None:
        ids |= {str(x) for x in (mc.replaces or [])}
    if bundle is not None and bundle.lineage:
        root = bundle.lineage.get(cid, cid)
        ids |= {k for k, v in bundle.lineage.items() if v == root}
    ids.discard(cid)
    return ids


def _activation_day(control: T.ControlFile) -> Optional[date]:
    raw = getattr(control.activation, "requested_at", None)
    if not raw:
        return None
    try:
        return date.fromisoformat(str(raw)[:10])
    except ValueError:
        return None


def _missing(cid: Optional[str], cell: Optional[str], level: T.QualityLevel, week: date, why: str,
             state: T.QualityState = T.QualityState.DATA_MISSING) -> T.QualityVerdict:
    return T.QualityVerdict(campaign_id=cid, cell=cell, level=level, state=state, week=_week_label(week),
                            evidence_tier=EVIDENCE_TIER, reasons=[why])


def _from_cell(cid: str, cell_id: str, cv: Optional[T.QualityVerdict], week: date, why: str) -> T.QualityVerdict:
    """Verdict camp lấy từ cấp ô: ô XANH → CHƯA ĐO CẤP CAMP (mức tự quyết theo no_campaign_quality_policy);
    ô xấu/thiếu → mang nguyên trạng thái hạn chế của ô."""
    if cv is None:
        return _missing(cid, cell_id, T.QualityLevel.NONE, week, why + " Không có nguồn cấp ô → MẤT DỮ LIỆU.")
    st = T.QualityState.NOT_MEASURED if cv.state is T.QualityState.GREEN else cv.state
    return T.QualityVerdict(campaign_id=cid, cell=cell_id, level=T.QualityLevel.CELL, state=st, cause=cv.cause,
                            week=cv.week, n=cv.n, metrics={"cell": {"state": cv.state.value}},
                            season_capped=cv.season_capped, evidence_tier=EVIDENCE_TIER,
                            reasons=[why] + list(cv.reasons))


def assess_all(ctx: T.ProductCtx, control: T.ControlFile, policy: T.PolicyBundle, bundle: T.FactsBundle, *,
               as_of: date, freeze_windows: Sequence[T.FreezeWindow] = (),
               rows: Optional[Sequence[T.QualityRow]] = None) -> dict[str, T.QualityVerdict]:
    """campaign_id → verdict cho mọi camp được quản; khoá "cell:<ô>" cho verdict cấp ô. Sản phẩm không có nguồn cấp
    camp → verdict level=CELL/NONE (state NOT_MEASURED hoặc theo cell_quality)."""
    week = eval_week(as_of)          # cấp ô / không đo: productPerf theo ngày, tuần sẵn sàng
    level = capability(ctx, control)
    out: dict[str, T.QualityVerdict] = {}
    bw = int(_req(policy, "quality.baseline_weeks"))
    cells_q: Optional[dict[str, T.QualityVerdict]] = None

    def cell_level() -> dict[str, T.QualityVerdict]:
        nonlocal cells_q
        if cells_q is None:
            cq = cell_quality(ctx.code, control, policy, as_of=as_of)
            for cid_, v in cq.items():
                why = _season_capped(freeze_windows, week, cid_, control.cells.get(cid_))
                if why:
                    st = T.QualityState.AMBER if v.state is T.QualityState.RED else v.state
                    cq[cid_] = dataclasses.replace(v, state=st, season_capped=True,
                                                   reasons=v.reasons + [f"Cửa sổ lịch ({'; '.join(why)}) → tối đa VÀNG."])
            cells_q = cq
        return cells_q

    if level is T.QualityLevel.NONE:
        for cid, mc in control.campaigns.items():
            out[cid] = _missing(cid, mc.cell, T.QualityLevel.NONE, week,
                                "Sản phẩm chưa có nguồn chất lượng (không GA4 gắn camp, không productPerf) → MẤT DỮ LIỆU: chỉ cho giảm.")
        for cell_id in control.cells:
            out[f"cell:{cell_id}"] = _missing(None, cell_id, T.QualityLevel.NONE, week,
                                              "Không có productPerf của ô → MẤT DỮ LIỆU.")
        return out
    if level is T.QualityLevel.CELL:
        cq = cell_level()
        for cell_id, v in cq.items():
            out[f"cell:{cell_id}"] = v
        for cid, mc in control.campaigns.items():
            out[cid] = _from_cell(cid, mc.cell, cq.get(mc.cell), week,
                                  "Chưa có chất lượng cấp camp — dùng cầu dao R1 cấp ô (productPerf).")
        return out

    # ---- CAMPAIGN (GA4 kéo theo TUẦN: tuần chấm = tuần sẵn sàng đã kéo đủ, ngược lại tuần bắt buộc)
    act = _activation_day(control)
    lo = week - timedelta(days=7 * (bw + 4))
    if act is not None:
        lo = min(lo, week_monday(act) - timedelta(days=7 * bw))
    if rows is None:
        rows = load_quality_rows(ctx.code, lo, as_of)
    week, _required, week_has_data = verdict_week(as_of, rows, policy)
    uac = [r for r in rows if r.traffic_group == GROUP_UAC]
    organic = [r for r in rows if r.traffic_group == GROUP_ORGANIC]
    att_min = float(_req(policy, "quality.attach_rate_min"))
    att = attach_rate(uac, bundle) if (bundle is not None and bundle.days) else {}
    correlational = T.ga4_ratio_mode(policy) == "correlational"
    week_has_data = week_has_data and any(week <= r.cohort_date <= week + timedelta(days=6) for r in uac)
    # gộp ô (GA4) — dùng cho chỉ báo sớm khi camp chưa đủ pool
    for cell_id, cell in control.cells.items():
        ids: set[str] = set()
        for cid, mc in control.campaigns.items():
            if mc.cell == cell_id:
                ids |= {cid} | _lineage_ids(cid, control, bundle)
        if not ids or not week_has_data:
            out[f"cell:{cell_id}"] = _missing(None, cell_id, T.QualityLevel.CELL, week,
                                              "Không có dòng GA4 của tuần cohort cho ô này → MẤT DỮ LIỆU.")
            continue
        why = _season_capped(freeze_windows, week, cell_id, cell)
        first, *rest = sorted(ids)
        v = assess_campaign(uac, first, week_start=week, policy=policy, organic=organic, season_capped=bool(why),
                            lineage_ids=rest)
        if v.state in (T.QualityState.AMBER, T.QualityState.RED):
            v = attribute(v, uac, organic, policy=policy)
        out[f"cell:{cell_id}"] = dataclasses.replace(v, campaign_id=None, cell=cell_id, level=T.QualityLevel.CELL,
                                                     reasons=["Gộp GA4 các camp của ô."] + v.reasons
                                                     + ([f"Cửa sổ lịch: {'; '.join(why)}."] if why else []))
    for cid, mc in control.campaigns.items():
        cell = control.cells.get(mc.cell)
        if not week_has_data:
            out[cid] = _missing(cid, mc.cell, T.QualityLevel.CAMPAIGN, week,
                                f"Bảng chất lượng GA4 chưa có đủ 7 ngày cohort tuần {week:%d/%m}–"
                                f"{week + timedelta(days=6):%d/%m} (lượt kéo tuần chưa chạy/lỗi) → MẤT DỮ LIỆU: chỉ "
                                "cho giảm.")
            continue
        rate = att.get(cid)
        att_note = ""
        if rate is not None and rate < att_min:
            cq = cell_level() if _perf_files(ctx.code) else {}
            cv = cq.get(mc.cell)
            # chế độ tương quan (LuongTD 12/11/2026): tỉ lệ gắn thấp là bình thường — tự nó KHÔNG được chặn lệnh. Ô không
            # có số (không file / thiếu mẫu / chưa nền) → dùng chất lượng GA4 của chính camp, ghi rõ chỉ là tương quan
            if not (correlational and (cv is None or cv.state in _DOWN_ONLY)):
                out[cid] = _from_cell(cid, mc.cell, cv, week,
                                      f"Tỉ lệ gắn camp GA4 {rate:.0%} < {att_min:.0%} — coi như chất lượng cấp ô.")
                continue
            att_note = (f"Tỉ lệ gắn camp GA4 {rate:.0%} < {att_min:.0%} nhưng cấp ô không có số ("
                        f"{T.QUALITY_LABEL_VI[cv.state] if cv is not None else 'không có nguồn cấp ô'}) — dùng chất "
                        "lượng GA4 của chính camp, chỉ mang tính tương quan.")
        why = _season_capped(freeze_windows, week, mc.cell, cell)
        v = assess_campaign(uac, cid, week_start=week, policy=policy, organic=organic, season_capped=bool(why),
                            lineage_ids=_lineage_ids(cid, control, bundle), anchor_end=act)
        if att_note:
            v = dataclasses.replace(v, reasons=[att_note] + v.reasons)
        if why:
            v = dataclasses.replace(v, reasons=v.reasons + [f"Cửa sổ lịch: {'; '.join(why)}."])
        if rate is not None:
            v.metrics["attach_rate"] = {"value": rate, "min": att_min}
        cv = out.get(f"cell:{mc.cell}")
        gate = (v.metrics.get("unit") or {}).get("gate")
        if (not gate and cv is not None and v.state in (T.QualityState.GREEN,)
                and cv.state in (T.QualityState.AMBER, T.QualityState.RED)
                and cv.cause in _TRAFFIC_LIKE):
            v = dataclasses.replace(v, state=T.QualityState.AMBER,
                                    reasons=v.reasons + [f"R1/R3 gộp cấp ô đang {T.QUALITY_LABEL_VI[cv.state]} "
                                                         "(camp chưa đủ pool) → VÀNG."])
        if cell is not None and cell.platform is T.Platform.IOS:
            v.metrics.setdefault("flags", {})["ios_proposal_only"] = True
        v = dataclasses.replace(v, cell=mc.cell)
        if v.state in (T.QualityState.AMBER, T.QualityState.RED):
            v = attribute(v, uac, organic, policy=policy)
        if v.state is T.QualityState.RED and v.cause is T.QualityCause.TRAFFIC_QUALITY:
            v.metrics["red_weeks"] = _red_streak(uac, organic, cid, week, policy, cell=cell, freeze_windows=freeze_windows,
                                                 mc_cell=mc.cell, lineage=_lineage_ids(cid, control, bundle), act=act)
        out[cid] = v
    return out


def _red_streak(uac: Sequence[T.QualityRow], organic: Sequence[T.QualityRow], cid: str, week: date,
                policy: T.PolicyBundle, *, cell: Optional[T.Cell], freeze_windows: Sequence[T.FreezeWindow],
                mc_cell: str, lineage: Iterable[str], act: Optional[date]) -> int:
    """Số tuần cohort ĐỎ do traffic liên tiếp tính tới tuần chấm (tuần chấm = 1), chấm lại các tuần trước TỪ DỮ LIỆU
    (tất định, tái lập được) thay vì đếm action trên sổ — tuần ĐỎ mà máy không đề xuất gì cho camp vẫn phải được tính
    (plan §3.4 R2 "ĐỎ kéo 2 tuần" / R9 thử mục tiêu chất lượng). Chỉ chấm tới mức cần (quality_rules.red_persist_weeks_for_cut)."""
    need = int(policy.get("quality_rules.red_persist_weeks_for_cut", 2) or 2)
    n = 1
    lin = list(lineage)
    while n < need:
        w = week - timedelta(days=7 * n)
        if not any(w <= r.cohort_date <= w + timedelta(days=6) for r in uac):
            break
        why = _season_capped(freeze_windows, w, mc_cell, cell)
        v = assess_campaign(uac, cid, week_start=w, policy=policy, organic=organic, season_capped=bool(why),
                            lineage_ids=lin, anchor_end=act)
        if v.state is not T.QualityState.RED:
            break
        if attribute(v, uac, organic, policy=policy).cause is not T.QualityCause.TRAFFIC_QUALITY:
            break
        n += 1
    return n


# ============================================================================ cấp ô (productPerf)
def _read_perf(code: str, years: Iterable[int]) -> list[dict[str, str]]:
    """AGN-INT-2 (vòng chốt): file productPerf hỏng byte / sai CSV → T.DataError nêu tên file (cell_quality coi là MẤT
    DỮ LIỆU — chỉ cho giảm), không để UnicodeDecodeError thô làm sập cả lượt."""
    rows: list[dict[str, str]] = []
    for f in _perf_files(code, years):
        try:
            with open(f, encoding="utf-8-sig", newline="") as fh:
                rows.extend(csv.DictReader(fh))
        except (UnicodeDecodeError, csv.Error) as exc:
            raise T.DataError(f"File productPerf hỏng, không đọc được: {Path(f).name} ({type(exc).__name__}) — kéo "
                              "lại.") from exc
    return rows


def cell_quality(code: str, control: T.ControlFile, policy: T.PolicyBundle, *, as_of: date) -> dict[str, T.QualityVerdict]:
    """Cầu dao R1 cấp ô từ productPerf (thị trường × nền tảng của ô). Không có file → DATA_MISSING.

    Bẫy nguồn (commands-cookbook): bỏ dòng tổng giả `_All`/`All`; TỈ LỆ KHÔNG CỘNG — chỉ CHỌN đúng ô
    (Market = thị trường của ô, Platform = Android|iOS), giá trị tuần = TRUNG VỊ `R1 Rate1` các ngày trong tuần
    (không cộng, không bình quân gia quyền tự chế); n tuần = Σ `New User1` (đếm người mới, cộng được)."""
    week = eval_week(as_of)
    bw = int(_req(policy, "quality.baseline_weeks"))
    min_n = int(_req(policy, "quality.min_n_state"))
    min_bw = int(_opt(policy, "quality.min_baseline_weeks"))
    lo = week - timedelta(days=7 * bw)
    hi = week + timedelta(days=6)
    out: dict[str, T.QualityVerdict] = {}
    try:
        raw = _read_perf(code, range(lo.year, hi.year + 1))
    except T.DataError as exc:
        for cell_id in control.cells:
            out[cell_id] = _missing(None, cell_id, T.QualityLevel.CELL, week, f"{exc} → MẤT DỮ LIỆU: chỉ cho giảm.")
        return out
    if not raw:
        for cell_id in control.cells:
            out[cell_id] = _missing(None, cell_id, T.QualityLevel.CELL, week,
                                    "Không có productPerf ngày trên đĩa → MẤT DỮ LIỆU: chỉ cho giảm.")
        return out
    thr = _req(policy, "quality.r1")
    amber, red = thr.get("amber") or {}, thr.get("red") or {}
    for cell_id, cell in control.cells.items():
        mk = _norm_country(cell.market)
        plat = PERF_PLATFORM.get(cell.platform, str(cell.platform.value))
        by_week: dict[date, list[float]] = defaultdict(list)
        n_week: dict[date, float] = defaultdict(float)
        seen = False
        for d in raw:
            m_raw = str(d.get("Market") or "").strip()
            p_raw = str(d.get("Platform") or "").strip()
            if m_raw.upper() in PERF_TOTAL_TOKENS or p_raw.upper() in PERF_TOTAL_TOKENS:
                continue
            if _norm_country(m_raw) != mk or p_raw.lower() != plat.lower():
                continue
            try:
                day = date.fromisoformat(str(d.get("Date") or "")[:10])
            except ValueError:
                continue
            if not (lo <= day <= hi):
                continue
            seen = True
            wk = week_monday(day)
            r1 = _float_or_none(d.get(PERF_R1))
            nu = _float_or_none(d.get(PERF_NEW_USER))
            if nu:
                n_week[wk] += nu
            if r1 is not None and (nu or 0) > 0:
                by_week[wk].append(r1)
        if not seen:
            out[cell_id] = _missing(None, cell_id, T.QualityLevel.CELL, week,
                                    f"productPerf không có dòng {cell.market} × {plat} → MẤT DỮ LIỆU.")
            continue
        n = int(n_week.get(week, 0))
        metrics: dict[str, dict[str, Any]] = {"r1": {"source": f"productPerf `{PERF_R1}` (trung vị ngày)", "n": n}}
        if n < min_n or not by_week.get(week):
            out[cell_id] = T.QualityVerdict(campaign_id=None, cell=cell_id, level=T.QualityLevel.CELL,
                                            state=T.QualityState.INSUFFICIENT, week=_week_label(week), n=n,
                                            metrics=metrics, evidence_tier=EVIDENCE_TIER,
                                            reasons=[f"Ô {cell_id}: `{PERF_NEW_USER}` tuần = {n} < {min_n} → THIẾU MẪU."])
            continue
        base = [statistics.median(by_week[week - timedelta(days=7 * i)]) for i in range(bw, 0, -1)
                if by_week.get(week - timedelta(days=7 * i))]
        if len(base) < min_bw:
            out[cell_id] = T.QualityVerdict(campaign_id=None, cell=cell_id, level=T.QualityLevel.CELL,
                                            state=T.QualityState.NO_BASELINE, week=_week_label(week), n=n,
                                            metrics=metrics, evidence_tier=EVIDENCE_TIER,
                                            reasons=[f"Ô {cell_id}: nền productPerf chỉ {len(base)} tuần → CHƯA CÓ NỀN."])
            continue
        x = statistics.median(by_week[week])
        med = statistics.median(base)
        rel = x / med - 1.0 if med > 0 else None
        rz = S.robust_z(x, base)
        ab = (x - med) * 100.0
        metrics["r1"].update({"p": round(x, 6), "p0": round(med, 6), "rel": _round(rel), "abs_pp": round(ab, 4),
                              "robust_z": _round(rz, 4), "base_weeks": len(base)})
        st = T.QualityState.GREEN
        if rel is not None:
            if red and rel <= float(red["rel"]) and (rz is None or rz <= float(red["z"])):
                st = T.QualityState.RED
            elif (amber and rel <= float(amber["rel"]) and -ab >= float(amber.get("abs_pp", 0.0))
                  and (rz is None or rz <= float(amber["z"]))):
                st = T.QualityState.AMBER
        metrics["r1"]["state"] = st.value
        reasons = [f"Ô {cell_id}: `{PERF_R1}` tuần {week:%d/%m} = {x * 100:.1f}% so với trung vị {len(base)} tuần "
                   f"{med * 100:.1f}% ({(rel or 0) * 100:+.1f}%) → {T.QUALITY_LABEL_VI[st]}."]
        if cell.platform is T.Platform.IOS:
            metrics["flags"] = {"ios_proposal_only": True}
        out[cell_id] = T.QualityVerdict(campaign_id=None, cell=cell_id, level=T.QualityLevel.CELL, state=st,
                                        cause=T.QualityCause.UNATTRIBUTED if st is not T.QualityState.GREEN
                                        else T.QualityCause.NONE, week=_week_label(week), n=n, metrics=metrics,
                                        evidence_tier=EVIDENCE_TIER, reasons=reasons)
    return out


# ============================================================================ hệ quả lên hành động
def direction_allowed(verdict: Optional[T.QualityVerdict], direction: T.Direction, *, is_pressure: bool,
                      is_rollback_down: bool = False) -> bool:
    """Bảng §4: XANH mọi hướng · VÀNG cấm tăng · ĐỎ(traffic) cấm tăng + cấm ép · ĐỎ(app/mùa) chỉ cấm tăng ·
    THIẾU MẪU/MẤT DỮ LIỆU/CHƯA CÓ NỀN chỉ giảm/phanh/hoàn chiều giảm · None = như MẤT DỮ LIỆU.

    CHƯA ĐO CẤP CAMP (ô XANH, sản phẩm không có GA4 gắn camp) không chặn chiều — mức tự quyết của lệnh tăng/ép do
    classify đọc `no_campaign_quality_policy`. Chiều NONE (không đổi chi) luôn qua."""
    d = T.Direction(direction)
    if d is T.Direction.NONE:
        return True
    state = verdict.state if verdict is not None else T.QualityState.DATA_MISSING
    cause = verdict.cause if verdict is not None else T.QualityCause.NONE
    if d is T.Direction.UP:
        return state in (T.QualityState.GREEN, T.QualityState.NOT_MEASURED)
    # DOWN
    if state is T.QualityState.RED and cause in _TRAFFIC_LIKE and is_pressure and not is_rollback_down:
        return False
    return True


# ============================================================================ hiệu chỉnh ngưỡng
def calibrate(rows: Sequence[T.QualityRow], policy: T.PolicyBundle, *, days: int = 90) -> dict:
    """Chạy lại 90 ngày không có thay đổi → tỉ lệ báo động giả/camp-tuần (mục tiêu ≤ quality.target_false_alarm).

    Mỗi (camp, tuần T2–CN đã chín R3) trong `days` ngày cuối được chấm như lượt thật (không chặn mùa vụ); mẫu số =
    camp-tuần có trạng thái (XANH/VÀNG/ĐỎ), báo động = VÀNG hoặc ĐỎ."""
    uac = [r for r in rows if r.traffic_group == GROUP_UAC]
    organic = [r for r in rows if r.traffic_group == GROUP_ORGANIC]
    target = float(_req(policy, "quality.target_false_alarm"))
    if not uac:
        return {"campaign_weeks": 0, "alarms": 0, "false_alarm_rate": None, "target": target, "ok": False,
                "by_campaign": {}, "no_state": 0, "weeks": []}
    last = max(r.cohort_date for r in uac)
    ext = max((d for d in (_extracted_day(r) for r in uac) if d is not None), default=last + timedelta(days=4))
    last_ok = min(last, ext - timedelta(days=GA4_LAG_DAYS + R3_DAYS))
    end_mon = week_monday(last_ok) if last_ok.weekday() == 6 else week_monday(last_ok) - timedelta(days=7)
    start_mon = week_monday(last_ok - timedelta(days=int(days) - 1))
    weeks: list[date] = []
    m = max(start_mon, week_monday(min(r.cohort_date for r in uac)))
    while m <= end_mon:
        weeks.append(m)
        m += timedelta(days=7)
    by_c: dict[str, dict[str, Any]] = {}
    total = alarms = no_state = 0
    for cid in sorted({r.campaign_id for r in uac}):
        c_alarm = c_total = 0
        states = []
        for wk in weeks:
            v = assess_campaign(uac, cid, week_start=wk, policy=policy, organic=organic)
            states.append(v.state.value)
            if v.state in (T.QualityState.GREEN, T.QualityState.AMBER, T.QualityState.RED):
                c_total += 1
                if v.state is not T.QualityState.GREEN:
                    c_alarm += 1
            else:
                no_state += 1
        total += c_total
        alarms += c_alarm
        by_c[cid] = {"campaign_weeks": c_total, "alarms": c_alarm,
                     "rate": round(c_alarm / c_total, 4) if c_total else None, "states": states}
    rate = round(alarms / total, 4) if total else None
    return {"campaign_weeks": total, "alarms": alarms, "false_alarm_rate": rate, "target": target,
            "ok": rate is not None and rate <= target, "by_campaign": by_c, "no_state": no_state,
            "weeks": [w.isoformat() for w in weeks]}
