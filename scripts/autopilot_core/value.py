#!/usr/bin/env python3
"""value — LTV/CAC cấp THỊ TRƯỜNG cho UAC + ASA Autopilot (lõi dùng chung, KHÔNG import engine nào).

Định nghĩa GIỮ ĐÚNG như repo (`scripts/powerbi_api_pull.py`: `LTV/CAC = Re ÷ ME tổng`), nên LTV/CAC luôn bằng
`1 ÷ Me/Re` của cùng kỳ — KHÔNG phải LTV theo nhóm cài. Cấp tính = thị trường (Σ các nền tảng khai trong
`value_guard.platforms`); cửa sổ mặc định 28 ngày kết thúc ở D − settle_lag_days (3) — doanh thu Android theo
ngày bị nguồn dồn qua lại giữa các ngày (đo MA Q4/2026: Σ|ΔRe|/ΣRe 14,6 % theo ngày, tổng tháng lệch −0,3 %),
nên KHÔNG BAO GIỜ dùng tỉ số theo ngày.

Bốn hàm chính (khảo sát: rep_37; đặc tả: SPEC §C):
  * `ltv_cac(code, market, window_end, window_days, revenue_basis, cost_basis, platforms)` →
    {ratio, re, me, days_covered, stale_days, ok, reasons, …}. `ratio` = None khi đọc lỗi (fail-closed):
    thiếu ngày ở nền tảng có chi, BusMetrics cũ hơn cửa sổ, ME = 0, thiếu/cũ file Overhead khi cost_basis cần.
    Số hiển thị khi lỗi nằm ở `ratio_raw`.
  * `derive_target(value_guard_cfg, market, month)` → mục tiêu LTV/CAC theo thứ tự ưu tiên:
      1. `targets[market][YYYY-MM]` (rồi `[YYYY]`) — khai thẳng;
      2. `derive_from_me_re.me_re_kpi[market][YYYY-MM|YYYY]` → `1 ÷ (Me/Re_KPI × s)`, với `s` = `ads_share`
         (phần của Me KPI thuộc đúng `cost_basis`). `kpi_me_basis ≠ cost_basis` mà thiếu `ads_share` →
         ConfigError — KHÔNG âm thầm dùng 1/Me/Re (lệch 27 % JP, 56 % VN trên số thật MA).
  * `factor(r, prev_k, cv, policy)` → hệ số trần chi k_m: vùng chết `max(band_min, band_cv_mult × CV28)`,
    `k = k_prev · exp(gain · ln r / (1 − ê))`, bước ≤ step_max_pct, kẹp [max(k_min, min_spend_x_plan), k_max];
    r thiếu (stale) → giữ k cũ tối đa stale_max_days rồi về 1,0, mọi đường nới bị chặn; r < infeasible_ratio
    liên tiếp infeasible_weeks tuần → ngừng cắt thêm, cờ `infeasible` (nối sang luồng KPI không khả thi).
  * `build_pull_command(code, as_of)` → lệnh `powerbi_api_pull.py --product <MÃ> --start as_of−35 --end as_of−1`
    (CHỈ dựng chuỗi lệnh, không chạy — job tuần trên runner mới chạy).

Đường đọc file: BusMetrics qua `scripts/product.py` (`raw_dir("Business Metrics")` → mirror `_csv` → chỉ CSV),
file cả-năm thắng file quý (giống `extract_bm_period.find_bm_files`, tránh cộng trùng); chi phí chung qua
`scripts/lib/overhead.py` (đường đọc duy nhất của repo) — CHỈ cộng `ME Booking` + `ME Branding` của thị trường,
KHÔNG cộng `ME Tool`/`Lương NS` (cấp công ty) và KHÔNG rải xuống nền tảng. Tên cột giữ nguyên văn nguồn.

Không ghi đĩa, không gọi mạng. Selftest tự chứa dựng sản phẩm giả ZZ trong thư mục tạm:
    python scripts/autopilot_core/value.py --selftest
Đối chiếu số thật (chỉ đọc):
    python scripts/autopilot_core/value.py --product <MÃ> --market <TT> --end 2026-10-31 --days 31 [--cost-basis …]
"""
from __future__ import annotations

import csv
import json
import math
import re
import statistics
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Iterable, Mapping, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

# ------------------------------------------------------------------------------------------------ hằng số
REVENUE_BASES = ("re", "re_no_admob")
COST_BASES = ("ads_only", "ads_plus_market_overhead")
# Cơ sở chi phí của KPI Me (Me KPI của sản phẩm thường gồm Lương NS/Tool/Booking/Branding/Thuế = "total_me").
KPI_ME_BASES = ("total_me",) + COST_BASES
DEFAULT_PLATFORMS = ("iOS", "Adr", "Web")
# Tên nền tảng NGUYÊN VĂN của nguồn BusMetrics (định nghĩa dùng chung, không phải giá trị sản phẩm) — value_guard.platforms
# chỉ nhận các tên này (phản biện v2 C: khai 'Android' thay 'Adr' làm nền tảng đó âm thầm biến mất khỏi LTV/CAC).
BUSMETRICS_PLATFORMS = ("iOS", "Adr", "Web")
# Nền tảng CHỈ có doanh thu (không chi quảng cáo theo định nghĩa nguồn): vắng file = không phát sinh. Nền tảng khác
# khai trong platforms mà vắng file = ĐỌC LỖI (bỏ đi sẽ thổi phồng LTV/CAC → mở nới chi sai).
REVENUE_ONLY_PLATFORMS = frozenset({"Web"})

# Tên cột nguyên văn của nguồn BusMetrics.
COL_DATE, COL_RE, COL_ADMOB, COL_ME = "Date", "Re", "Admob", "ME tổng"

# Khoá policy `_default.value_guard` (giá trị mặc định nằm ở config/uac_autopilot.json + config/asa_autopilot.json,
# KHÔNG ở đây — thiếu khoá → ConfigError, không lùi về số trong mã).
POLICY_KEYS = ("window_days", "settle_lag_days", "band_min", "band_cv_mult", "gain", "elasticity_prior",
               "step_max_pct", "k_min", "k_max", "infeasible_ratio", "infeasible_weeks", "stale_max_days",
               "min_spend_x_plan")
# Gợi ý chiều SIẾT cho TIGHTEN_RULES của mỗi engine (engine sở hữu luật; đây chỉ là một nguồn để hai engine
# không trôi khỏi nhau). ge = chỉ được tăng; le = chỉ được giảm; eq = định nghĩa đo, giữ nguyên.
TIGHTEN_DIRECTION = {
    "window_days": "eq", "settle_lag_days": "ge", "band_min": "ge", "band_cv_mult": "ge", "gain": "le",
    "elasticity_prior": "eq", "step_max_pct": "le", "k_min": "ge", "k_max": "le", "infeasible_ratio": "ge",
    "infeasible_weeks": "le", "stale_max_days": "le", "min_spend_x_plan": "ge",
}
PULL_LOOKBACK_DAYS = 35      # job tuần kéo lại [as_of−35, as_of−1]: phủ cửa sổ 28 ngày + 3 ngày trễ + biên dồn số
CV_LOOKBACK_DAYS = 90        # CV của tỉ số 28 ngày đo trên 90 điểm cuối (rep_37 §1)
CV_MIN_POINTS = 30           # ít hơn → không có CV (vùng chết rơi về band_min)

_PERIOD_RE = re.compile(r"^\d{4}(-(0[1-9]|1[0-2]))?$")
_ISO_DATE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})")


class ConfigError(ValueError):
    """Khối `value_guard` (control) hoặc `_default.value_guard` (policy) sai — engine bắt và bỏ tính năng
    (fail-closed: không nới chi), không được lùi về giá trị đoán."""


# ------------------------------------------------------------------------------------------------ tiện ích
def _as_date(x: Any, name: str = "ngày") -> date:
    if isinstance(x, datetime):
        return x.date()
    if isinstance(x, date):
        return x
    try:
        return date.fromisoformat(str(x).strip()[:10])
    except Exception as e:  # noqa: BLE001
        raise ValueError(f"{name} không hợp lệ: {x!r}") from e


def _num(x: Any) -> Optional[float]:
    """Ô CSV → float; rỗng / không phải số / NaN / vô cực → None (ô trống ≠ đo được bằng 0)."""
    if x is None:
        return None
    s = str(x).strip()
    if not s:
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    return v if math.isfinite(v) else None


def _is_pos_num(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(float(x)) and float(x) > 0


def _period_keys(month: Any) -> tuple[str, str]:
    """'YYYY-MM' | date | 'YYYY-MM-DD' → ('YYYY-MM', 'YYYY')."""
    if isinstance(month, (date, datetime)):
        d = month if isinstance(month, date) else month.date()
        return f"{d.year:04d}-{d.month:02d}", f"{d.year:04d}"
    s = str(month).strip()
    m = re.match(r"^(\d{4})-(\d{2})", s)
    if not m or not (1 <= int(m.group(2)) <= 12):
        raise ValueError(f"tháng không hợp lệ: {month!r} (cần 'YYYY-MM')")
    return f"{m.group(1)}-{m.group(2)}", m.group(1)


def _lookup(table: Any, market: str, month: Any) -> Optional[tuple[float, str, str]]:
    """table[market] là số (áp mọi kỳ) hoặc {YYYY-MM|YYYY: số}. Trả (giá trị, khoá, hạt) hoặc None."""
    if not isinstance(table, Mapping) or market not in table:
        return None
    node = table[market]
    if isinstance(node, (int, float)) and not isinstance(node, bool):
        return float(node), "*", "all"
    if not isinstance(node, Mapping):
        return None
    mk, yk = _period_keys(month)
    if mk in node:
        return float(node[mk]), mk, "month"
    if yk in node:
        return float(node[yk]), yk, "year"
    return None


# ------------------------------------------------------------------------------------------------ cấu hình
def validate_cfg(cfg: Any) -> list[str]:
    """Kiểm khối `value_guard` của control. Trả danh sách lỗi (rỗng = hợp lệ). Không đọc đĩa."""
    errs: list[str] = []
    if cfg is None:
        return errs
    if not isinstance(cfg, Mapping):
        return ["value_guard phải là object"]
    enabled = cfg.get("enabled", False)
    if not isinstance(enabled, bool):
        errs.append("value_guard.enabled phải là true/false")
    if cfg.get("metric", "ltv_cac") != "ltv_cac":
        errs.append("value_guard.metric chỉ nhận 'ltv_cac'")
    if cfg.get("scope", "market") != "market":
        errs.append("value_guard.scope chỉ nhận 'market' (Me/Re theo nền tảng lệch nhau quá xa để đặt mục tiêu)")
    rb, cb = cfg.get("revenue_basis"), cfg.get("cost_basis")
    if rb is not None or enabled:
        if rb not in REVENUE_BASES:
            errs.append(f"value_guard.revenue_basis phải là một trong {list(REVENUE_BASES)} (đang: {rb!r})")
    if cb is not None or enabled:
        if cb not in COST_BASES:
            errs.append(f"value_guard.cost_basis phải là một trong {list(COST_BASES)} (đang: {cb!r})")
    plats = cfg.get("platforms")
    if plats is not None or enabled:
        if (not isinstance(plats, list) or not plats or not all(isinstance(p, str) and p.strip() for p in plats)
                or len(set(plats)) != len(plats)):
            errs.append("value_guard.platforms phải là danh sách tên nền tảng (không rỗng, không trùng)")
        else:
            bad = [p for p in plats if p not in BUSMETRICS_PLATFORMS]
            if bad:
                errs.append(f"value_guard.platforms chỉ nhận tên nền tảng của BusMetrics {list(BUSMETRICS_PLATFORMS)} "
                            f"(sai: {bad})")
    targets = cfg.get("targets")
    if targets is not None:
        errs += _validate_table(targets, "value_guard.targets", lo=0.0, hi=None, allow_scalar=False)
    der = cfg.get("derive_from_me_re")
    if der is not None:
        if not isinstance(der, Mapping):
            errs.append("value_guard.derive_from_me_re phải là object")
        else:
            kpi = der.get("me_re_kpi")
            if not isinstance(kpi, Mapping) or not kpi:
                errs.append("value_guard.derive_from_me_re.me_re_kpi phải có ít nhất một thị trường")
            else:
                errs += _validate_table(kpi, "value_guard.derive_from_me_re.me_re_kpi", lo=0.0, hi=10.0,
                                        allow_scalar=False)
            kb = der.get("kpi_me_basis")
            if kb not in KPI_ME_BASES:
                errs.append(f"value_guard.derive_from_me_re.kpi_me_basis phải là một trong {list(KPI_ME_BASES)} "
                            f"(đang: {kb!r}) — không khai thì không biết Me KPI gồm những khoản nào")
            krb = der.get("kpi_re_basis", "re")
            if krb not in REVENUE_BASES:
                errs.append(f"value_guard.derive_from_me_re.kpi_re_basis phải là một trong {list(REVENUE_BASES)}")
            elif rb in REVENUE_BASES and krb != rb:
                errs.append(f"value_guard: KPI Me/Re tính trên doanh thu '{krb}' nhưng revenue_basis là '{rb}' — "
                            "hai cơ sở doanh thu khác nhau thì không quy đổi được")
            share = der.get("ads_share")
            if share is not None:
                errs += _validate_table(share, "value_guard.derive_from_me_re.ads_share", lo=0.0, hi=1.0,
                                        allow_scalar=True)
            if kb in KPI_ME_BASES and cb in COST_BASES and kb != cb and isinstance(kpi, Mapping):
                share_tab = share if isinstance(share, Mapping) else {}
                miss = sorted(m for m in kpi if m not in share_tab)
                if miss:
                    errs.append(f"value_guard: Me KPI tính trên '{kb}' khác cost_basis '{cb}' nên BẮT BUỘC khai "
                                f"derive_from_me_re.ads_share cho {', '.join(miss)} (không âm thầm dùng 1/Me/Re)")
            if not str(der.get("source") or "").strip():
                errs.append("value_guard.derive_from_me_re.source phải ghi nguồn KPI (file + mục)")
    if enabled is True and not targets and not der:
        errs.append("value_guard bật mà thiếu cả targets lẫn derive_from_me_re — không có mục tiêu để so")
    return errs


def _validate_table(tab: Any, name: str, *, lo: float, hi: Optional[float], allow_scalar: bool) -> list[str]:
    errs: list[str] = []
    if not isinstance(tab, Mapping):
        return [f"{name} phải là object {{thị_trường: …}}"]

    def _ok(v: Any) -> bool:
        return _is_pos_num(v) and float(v) > lo and (hi is None or float(v) <= hi)
    rng = f"({lo:g}, {hi:g}]" if hi is not None else f"> {lo:g}"
    for m, node in tab.items():
        if str(m).startswith("_"):
            continue
        if isinstance(node, Mapping):
            for k, v in node.items():
                if str(k).startswith("_"):
                    continue
                if not _PERIOD_RE.match(str(k)):
                    errs.append(f"{name}.{m}: kỳ '{k}' phải là 'YYYY-MM' hoặc 'YYYY'")
                elif not _ok(v):
                    errs.append(f"{name}.{m}.{k} phải là số {rng} (đang: {v!r})")
        elif allow_scalar:
            if not _ok(node):
                errs.append(f"{name}.{m} phải là số {rng} (đang: {node!r})")
        else:
            errs.append(f"{name}.{m} phải là object {{'YYYY-MM'|'YYYY': số}}")
    return errs


def check_cfg(cfg: Any) -> None:
    errs = validate_cfg(cfg)
    if errs:
        raise ConfigError("; ".join(errs))


def derive_target(value_guard_cfg: Mapping, market: str, month: Any) -> Optional[dict]:
    """Mục tiêu LTV/CAC của (thị trường, tháng). None = thị trường/tháng không khai (engine coi như không có
    phanh giá trị cho ô đó). Khai sai → ConfigError."""
    cfg = value_guard_cfg
    check_cfg(cfg)
    if not isinstance(cfg, Mapping):
        return None
    hit = _lookup(cfg.get("targets"), market, month)
    if hit is not None:
        v, key, gran = hit
        return {"target": v, "source": "targets", "key": key, "granularity": gran, "me_re_kpi": None,
                "ads_share": None, "formula": "khai thẳng"}
    der = cfg.get("derive_from_me_re")
    if not isinstance(der, Mapping):
        return None
    kh = _lookup(der.get("me_re_kpi"), market, month)
    if kh is None:
        return None
    me_re, key, gran = kh
    kb, cb = der.get("kpi_me_basis"), cfg.get("cost_basis")
    if kb == cb:
        share, sformula = 1.0, "1 ÷ Me/Re KPI (cùng cơ sở chi phí)"
    else:
        sh = _lookup(der.get("ads_share"), market, month)
        if sh is None:
            raise ConfigError(f"value_guard: thiếu ads_share cho {market} {_period_keys(month)[0]} khi kpi_me_basis "
                              f"'{kb}' ≠ cost_basis '{cb}' — không âm thầm dùng 1/Me/Re")
        share, sformula = sh[0], "1 ÷ (Me/Re KPI × ads_share)"
    return {"target": 1.0 / (me_re * share), "source": "derive_from_me_re", "key": key, "granularity": gran,
            "me_re_kpi": me_re, "ads_share": share, "formula": sformula,
            "kpi_source": str(der.get("source") or "")}


# ------------------------------------------------------------------------------------------------ đọc dữ liệu
def _bm_location(code: str, base_dir: Optional[Path]) -> tuple[list[Path], str, Optional[str]]:
    """(các thư mục gốc BusMetrics theo thứ tự ưu tiên, tiền tố tên file, mã đã chuẩn hoá cho lib.overhead)."""
    from registry import product_code_shape
    norm = product_code_shape(code)
    if norm is None:
        raise ValueError(f"mã sản phẩm sai hình dạng: {code!r}")
    if base_dir is not None:
        return [Path(base_dir)], f"{norm}_", None
    import product
    bases = [product.raw_dir("Business Metrics", code=norm)]
    try:
        bases.append(product.raw_dir("_csv", "Business Metrics", code=norm))
    except Exception:  # noqa: BLE001 — mirror là tuỳ chọn
        pass
    return bases, product.file_prefix(norm), norm


def _resolve(bases: list[Path], year: int, stem: str) -> Optional[Path]:
    for b in bases:
        p = b / str(year) / f"{stem}.csv"
        if p.exists():
            return p
    return None


def _platform_files(bases: list[Path], prefix: str, market: str, plat: str, year: int) -> list[Path]:
    """File cả-năm THẮNG file quý (có cả hai mà gom cả hai = cộng trùng nguyên năm)."""
    full = _resolve(bases, year, f"{prefix}busMetrics_{market}_{plat}_{year}")
    if full is not None:
        return [full]
    out = []
    for q in (1, 2, 3, 4):
        p = _resolve(bases, year, f"{prefix}busMetrics_{market}_{plat}_Q{q}_{year}")
        if p is not None:
            out.append(p)
    return out


def _parse_date(s: Any) -> Optional[date]:
    m = _ISO_DATE_RE.match(str(s or "").strip())   # nhận cả '2026-01-01 00:00:00' lẫn '2026-04-01'
    if not m:
        return None
    try:
        return date.fromisoformat(m.group(1))
    except ValueError:
        return None


def _read_platform(paths: list[Path]) -> dict:
    rows: dict[date, dict] = {}
    dups: list[str] = []
    bad = 0
    any_cost = False
    for p in paths:
        with open(p, encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                d = _parse_date(r.get(COL_DATE))
                if d is None:
                    if any(str(v or "").strip() for v in r.values()):
                        bad += 1
                    continue
                if d in rows:
                    dups.append(d.isoformat())
                me = _num(r.get(COL_ME))
                if me is not None and me != 0:
                    any_cost = True
                rows[d] = {"re": _num(r.get(COL_RE)), "admob": _num(r.get(COL_ADMOB)), "me": me}
    return {"rows": rows, "dups": dups, "bad_rows": bad, "has_cost": any_cost,
            "latest": max(rows) if rows else None, "files": [str(p) for p in paths]}


def _load_overhead(code_norm: Optional[str], bases: list[Path], prefix: str, years: Iterable[int]) -> tuple[Any, list[str]]:
    """Chi phí chung qua lib.overhead (đường đọc duy nhất). Trả (DataFrame | None, lý do lỗi)."""
    from lib import overhead as OH
    import pandas as pd
    frames, reasons = [], []
    for y in years:
        if code_norm is not None:
            df, warn = OH.load_overhead(code_norm, y)
        else:
            p = _resolve(bases, y, f"{prefix}busMetrics_Overhead_{y}")
            if p is None:
                df, warn = None, f"thiếu {prefix}busMetrics_Overhead_{y}.csv"
            else:
                try:
                    df, warn = OH._read(p), None
                except Exception as e:  # noqa: BLE001
                    df, warn = None, f"không đọc được {p.name}: {e}"
        if df is None:
            reasons.append(f"chi phí chung năm {y}: {warn}")
        else:
            frames.append(df)
    if reasons or not frames:
        return None, reasons or ["không có file chi phí chung"]
    return pd.concat(frames, ignore_index=True), []


def _coverage_months_ok(bases: list[Path], start: date, end: date) -> bool:
    """Sổ `_pull_coverage.json` (powerbi_api_pull ghi) chứng minh mọi tháng của [start, end] đã kéo tới ≥ end?"""
    for b in bases:
        p = b / "_pull_coverage.json"
        if not p.exists():
            continue
        try:
            cov = json.loads(p.read_text(encoding="utf-8"))
        except Exception:  # noqa: BLE001
            return False
        d = date(start.year, start.month, 1)
        while d <= end:
            ent = cov.get(f"{d.year:04d}-{d.month:02d}") or {}
            ct = _parse_date(ent.get("covered_to"))
            nxt = date(d.year + (d.month == 12), d.month % 12 + 1, 1)
            need = min(end, nxt - timedelta(days=1))
            if ct is None or ct < need:
                return False
            d = nxt
        return True
    return False


def _collect(code: str, market: str, start: date, end: date, revenue_basis: str, cost_basis: str,
             platforms: Iterable[str], base_dir: Optional[Path]) -> dict:
    if revenue_basis not in REVENUE_BASES:
        raise ValueError(f"revenue_basis phải là một trong {REVENUE_BASES}")
    if cost_basis not in COST_BASES:
        raise ValueError(f"cost_basis phải là một trong {COST_BASES}")
    plats = [str(p) for p in platforms]
    if not plats:
        raise ValueError("platforms rỗng")
    bases, prefix, code_norm = _bm_location(code, base_dir)
    years = list(range(start.year, end.year + 1))
    reasons: list[str] = []
    per: dict[str, dict] = {}
    for p in plats:
        files: list[Path] = []
        for y in years:
            files += _platform_files(bases, prefix, market, p, y)
        per[p] = _read_platform(files) if files else {"rows": {}, "dups": [], "bad_rows": 0, "has_cost": False,
                                                      "latest": None, "files": []}
    present = [p for p in plats if per[p]["files"]]
    absent = [p for p in plats if not per[p]["files"]]
    cost_plats = [p for p in present if per[p]["has_cost"]]
    if not present:
        reasons.append(f"không có file BusMetrics nào của {market} cho {', '.join(plats)}")
    else:
        miss_cost = [p for p in absent if p not in REVENUE_ONLY_PLATFORMS]
        if miss_cost:
            reasons.append(f"thiếu file BusMetrics của {market}·{', '.join(miss_cost)} (nền tảng khai trong "
                           "platforms) — không tính LTV/CAC thiếu nền tảng")
    for p in present:
        if per[p]["dups"]:
            reasons.append(f"{market}·{p}: trùng ngày {', '.join(sorted(set(per[p]['dups']))[:3])}")
        if per[p]["bad_rows"]:
            reasons.append(f"{market}·{p}: {per[p]['bad_rows']} dòng có ngày không đọc được")
    # Ngày được tính là ĐỦ khi mọi nền tảng CÓ CHI đều có dòng của ngày đó (nền tảng chỉ có doanh thu — Web —
    # vắng dòng = không phát sinh, không chặn). Nền tảng có chi xác định trên TOÀN file đã đọc, không chỉ trong
    # cửa sổ: file bị cắt cụt trước cửa sổ vẫn bị đòi đủ ngày.
    guard = cost_plats or present
    oh_df = None
    oh_cols = ("ME Booking", "ME Branding")
    oh_latest = None
    if cost_basis == "ads_plus_market_overhead":
        oh_df, oh_reasons = _load_overhead(code_norm, bases, prefix, years)
        reasons += oh_reasons
        if oh_df is not None and not oh_df.empty:
            oh_latest = oh_df["Date"].max().date()
    oh_by_day: dict[date, float] = {}
    if oh_df is not None:
        import pandas as pd
        from lib.overhead import MARKET_COL
        sl = oh_df[(oh_df[MARKET_COL] == market) & (oh_df["Date"] >= pd.Timestamp(start))
                   & (oh_df["Date"] <= pd.Timestamp(end))]
        for _, r in sl.iterrows():
            v = 0.0
            for c in oh_cols:
                x = pd.to_numeric(r.get(c), errors="coerce")
                if pd.notna(x):
                    v += float(x)
            d = r["Date"].date()
            oh_by_day[d] = oh_by_day.get(d, 0.0) + v
    days: dict[date, dict] = {}
    d = start
    while d <= end:
        re_v = me_v = 0.0
        for p in present:
            row = per[p]["rows"].get(d)
            if row is None:
                continue
            r_ = row["re"] or 0.0
            if revenue_basis == "re_no_admob":
                r_ -= row["admob"] or 0.0
            re_v += r_
            me_v += row["me"] or 0.0
        covered = bool(guard) and all(d in per[p]["rows"] for p in guard)
        days[d] = {"re": re_v, "me_ads": me_v, "oh": oh_by_day.get(d, 0.0), "covered": covered}
        d += timedelta(days=1)
    latest_src = [per[p]["latest"] for p in guard if per[p]["latest"] is not None]
    latest = min(latest_src) if latest_src else None
    return {"days": days, "per": per, "present": present, "absent": absent, "cost_platforms": cost_plats,
            "latest": latest, "reasons": reasons, "overhead_loaded": oh_df is not None, "overhead_latest": oh_latest,
            "bases": bases}


# ------------------------------------------------------------------------------------------------ LTV/CAC
def ltv_cac(code: str, market: str, window_end: Any, window_days: int = 28, revenue_basis: str = "re",
            cost_basis: str = "ads_only", platforms: Iterable[str] = DEFAULT_PLATFORMS, *,
            base_dir: Optional[Path] = None) -> dict:
    """LTV/CAC = Σ Re ÷ Σ ME của thị trường trong [window_end − window_days + 1, window_end].

    Trả {ratio, re, me, days_covered, stale_days, ok, reasons, ratio_raw, me_ads, me_overhead, window_start,
    window_end, window_days, revenue_basis, cost_basis, platforms_used, platforms_absent, cost_platforms}.
    `ratio` CHỈ có số khi ok (đủ ngày, không cũ, ME > 0, chi phí chung đọc được nếu cần) — đọc lỗi = None.
    `base_dir` chỉ cho selftest (thư mục "Business Metrics" của sản phẩm giả); bình thường đi qua product.py."""
    end = _as_date(window_end, "window_end")
    n = int(window_days)
    if n < 1:
        raise ValueError("window_days phải ≥ 1")
    start = end - timedelta(days=n - 1)
    c = _collect(code, market, start, end, revenue_basis, cost_basis, platforms, base_dir)
    reasons = list(c["reasons"])
    days = c["days"]
    re_sum = sum(x["re"] for x in days.values())
    me_ads = sum(x["me_ads"] for x in days.values())
    me_oh = sum(x["oh"] for x in days.values()) if cost_basis == "ads_plus_market_overhead" else 0.0
    me = me_ads + me_oh
    covered = sum(1 for x in days.values() if x["covered"])
    latest = c["latest"]
    stale = None if latest is None else max(0, (end - latest).days)
    if covered < n:
        miss = [d.isoformat() for d, x in days.items() if not x["covered"]]
        reasons.append(f"cửa sổ thiếu {n - covered}/{n} ngày ở nền tảng có chi ({', '.join(miss[:3])}"
                       f"{'…' if len(miss) > 3 else ''})")
    if stale is None:
        reasons.append("không xác định được ngày dữ liệu mới nhất")
    elif stale > 0:
        reasons.append(f"BusMetrics mới tới {latest.isoformat()}, cũ hơn cuối cửa sổ {stale} ngày")
    if cost_basis == "ads_plus_market_overhead" and c["overhead_loaded"]:
        ol = c["overhead_latest"]
        if (ol is None or ol < end) and not _coverage_months_ok(c["bases"], start, end):
            reasons.append(f"chi phí chung mới tới {ol.isoformat() if ol else '—'}, chưa phủ tới {end.isoformat()}")
    if me <= 0:
        reasons.append("ME = 0 trong cửa sổ — không có chi để chia (LTV/CAC vô nghĩa)")
    ratio_raw = (re_sum / me) if me > 0 else None
    ok = ratio_raw is not None and not reasons
    return {
        "ratio": ratio_raw if ok else None, "ratio_raw": ratio_raw, "re": re_sum, "me": me, "me_ads": me_ads,
        "me_overhead": me_oh if cost_basis == "ads_plus_market_overhead" else None,
        "days_covered": covered, "stale_days": stale, "ok": ok, "reasons": reasons,
        "market": market, "window_start": start.isoformat(), "window_end": end.isoformat(), "window_days": n,
        "revenue_basis": revenue_basis, "cost_basis": cost_basis, "platforms_used": c["present"],
        "platforms_absent": c["absent"], "cost_platforms": c["cost_platforms"],
        "latest": latest.isoformat() if latest else None,
    }


def cv_28d(code: str, market: str, end: Any, *, window_days: int = 28, lookback_days: int = CV_LOOKBACK_DAYS,
           revenue_basis: str = "re", cost_basis: str = "ads_only", platforms: Iterable[str] = DEFAULT_PLATFORMS,
           base_dir: Optional[Path] = None, min_points: int = CV_MIN_POINTS) -> dict:
    """Hệ số biến thiên (độ lệch chuẩn mẫu ÷ trung bình) của tỉ số cửa sổ `window_days` ngày, đo trên các điểm
    cuối trong `lookback_days` ngày kết thúc ở `end`. Chỉ lấy cửa sổ đủ ngày và ME > 0. Ít hơn `min_points`
    điểm → cv None (vùng chết rơi về band_min). Trả {cv, n, mean}."""
    e = _as_date(end, "end")
    w, lb = int(window_days), int(lookback_days)
    s = e - timedelta(days=lb + w - 2)
    c = _collect(code, market, s, e, revenue_basis, cost_basis, platforms, base_dir)
    days = c["days"]
    keys = sorted(days)
    ratios: list[float] = []
    use_oh = cost_basis == "ads_plus_market_overhead" and c["overhead_loaded"]
    if cost_basis == "ads_plus_market_overhead" and not c["overhead_loaded"]:
        return {"cv": None, "n": 0, "mean": None}
    for i in range(w - 1, len(keys)):
        win = [days[k] for k in keys[i - w + 1:i + 1]]
        if not all(x["covered"] for x in win):
            continue
        me = sum(x["me_ads"] + (x["oh"] if use_oh else 0.0) for x in win)
        if me <= 0:
            continue
        ratios.append(sum(x["re"] for x in win) / me)
    if len(ratios) < max(2, int(min_points)):
        return {"cv": None, "n": len(ratios), "mean": (statistics.fmean(ratios) if ratios else None)}
    mu = statistics.fmean(ratios)
    return {"cv": (statistics.stdev(ratios) / mu) if mu > 0 else None, "n": len(ratios), "mean": mu}


def window_for(as_of: Any, policy: Any) -> tuple[date, int]:
    """(window_end = as_of − settle_lag_days, window_days) theo policy."""
    a = _as_date(as_of, "as_of")
    return a - timedelta(days=int(_pol(policy, "settle_lag_days"))), int(_pol(policy, "window_days"))


# ------------------------------------------------------------------------------------------------ hệ số k
_MISSING = object()


def _pol(policy: Any, key: str) -> Any:
    """Đọc khoá value_guard từ: dict phẳng · dict có khối 'value_guard' · đối tượng có .get('value_guard.<k>', d)."""
    if isinstance(policy, Mapping):
        if key in policy:
            return policy[key]
        vg = policy.get("value_guard")
        if isinstance(vg, Mapping) and key in vg:
            return vg[key]
    getter = getattr(policy, "get", None)
    if callable(getter) and not isinstance(policy, Mapping):
        v = getter(f"value_guard.{key}", _MISSING)
        if v is not _MISSING and v is not None:
            return v
    raise ConfigError(f"policy thiếu value_guard.{key} (mặc định khai ở khối _default của config autopilot)")


def validate_policy(policy: Any) -> list[str]:
    errs: list[str] = []
    vals: dict[str, float] = {}
    for k in POLICY_KEYS:
        try:
            v = _pol(policy, k)
        except ConfigError as e:
            errs.append(str(e))
            continue
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)):
            errs.append(f"value_guard.{k} phải là số (đang: {v!r})")
            continue
        vals[k] = float(v)
    if errs:
        return errs
    if not (0 < vals["k_min"] <= 1.0 <= vals["k_max"]):
        errs.append("value_guard: cần 0 < k_min ≤ 1 ≤ k_max")
    if not (0 < vals["gain"] <= 1):
        errs.append("value_guard.gain phải trong (0, 1]")
    if not (0 <= vals["elasticity_prior"] < 1):
        errs.append("value_guard.elasticity_prior phải trong [0, 1)")
    if not (0 < vals["step_max_pct"] < 100):
        errs.append("value_guard.step_max_pct phải trong (0, 100)")
    if vals["band_min"] < 0 or vals["band_cv_mult"] < 0:
        errs.append("value_guard.band_min / band_cv_mult không được âm")
    if not (0 < vals["infeasible_ratio"] < 1):
        errs.append("value_guard.infeasible_ratio phải trong (0, 1)")
    if vals["infeasible_weeks"] < 1 or vals["window_days"] < 7 or vals["settle_lag_days"] < 0:
        errs.append("value_guard: infeasible_weeks ≥ 1, window_days ≥ 7, settle_lag_days ≥ 0")
    if vals["stale_max_days"] < 0:
        errs.append("value_guard.stale_max_days không được âm")
    if not (0 <= vals["min_spend_x_plan"] <= 1):
        errs.append("value_guard.min_spend_x_plan phải trong [0, 1]")
    return errs


def factor(r: Optional[float], prev_k: Optional[float], cv: Optional[float], policy: Any, *,
           stale_for_days: Optional[int] = 0, weeks_below: int = 0) -> dict:
    """Hệ số trần chi k_m cho thị trường m.

    r = LTV/CAC_28d ÷ mục tiêu (None khi đọc lỗi). prev_k = k lần trước (None/không hợp lệ → 1,0). cv = CV28
    của 90 ngày (None → vùng chết = band_min). stale_for_days = số ngày đã không có r hợp lệ (None = không rõ →
    coi như quá hạn). weeks_below = số tuần LIỀN TRƯỚC có r < infeasible_ratio (engine lưu từ sổ).

    Trả {k, prev_k, r, g, band, action, expand ('open'|'block'|'neutral'), stale, infeasible, weeks_below, reason}.
    `expand`: 'open' (k > 1, dữ liệu tươi) mở đường nới sẵn có; 'block' (k < 1 hoặc dữ liệu lỗi) chặn mọi đường nới;
    'neutral' (k = 1) không đổi hành vi engine. k nhân vào TRẦN CHI (phong bì), không vào trần CPI."""
    errs = validate_policy(policy)
    if errs:
        raise ConfigError("; ".join(errs))
    P = {k: float(_pol(policy, k)) for k in POLICY_KEYS}
    lo, hi = max(P["k_min"], P["min_spend_x_plan"]), P["k_max"]

    def clamp(x: float) -> float:
        return min(hi, max(lo, x))
    try:
        pk = float(prev_k) if prev_k is not None else 1.0
    except (TypeError, ValueError):
        pk = 1.0
    if not math.isfinite(pk) or pk <= 0:
        pk = 1.0
    base = clamp(pk)
    wb = max(0, int(weeks_below or 0))
    out = {"prev_k": pk, "r": r, "g": None, "band": None, "stale": False, "infeasible": False, "weeks_below": wb}
    valid_r = isinstance(r, (int, float)) and not isinstance(r, bool) and math.isfinite(float(r)) and float(r) > 0
    if not valid_r:
        out["stale"] = True
        if stale_for_days is not None and int(stale_for_days) <= P["stale_max_days"]:
            k, action = base, "STALE_HOLD"
            reason = (f"chưa có LTV/CAC hợp lệ ({int(stale_for_days)} ngày ≤ {P['stale_max_days']:g}) — giữ hệ số cũ, "
                      "chặn mọi đường nới")
        else:
            k, action = 1.0, "STALE_RESET"
            reason = ("chưa có LTV/CAC hợp lệ quá hạn — về ngân sách kế hoạch (hệ số 1,0), chặn mọi đường nới")
        out.update(k=round(k, 4), action=action, expand="block", reason=reason)
        return out
    rf = float(r)
    g = math.log(rf)
    band = max(P["band_min"], P["band_cv_mult"] * float(cv)) if (
        isinstance(cv, (int, float)) and not isinstance(cv, bool) and math.isfinite(float(cv)) and cv >= 0) else P["band_min"]
    below = rf < P["infeasible_ratio"]
    streak = wb + 1 if below else 0
    out.update(g=g, band=band, weeks_below=streak)
    if abs(g) <= band:
        k, action = base, "HOLD_BAND"
        reason = f"tỉ số ÷ mục tiêu = {rf:.2f}, trong vùng chết ±{band:.2f} (log) — giữ hệ số"
    else:
        step = P["gain"] * g / (1.0 - P["elasticity_prior"])
        smax = P["step_max_pct"] / 100.0
        raw = base * math.exp(step)
        raw = min(base * (1 + smax), max(base * (1 - smax), raw))
        k = clamp(raw)
        action = "ADJUST_UP" if k > base else ("ADJUST_DOWN" if k < base else "AT_LIMIT")
        reason = f"tỉ số ÷ mục tiêu = {rf:.2f} ngoài vùng chết ±{band:.2f} — chỉnh hệ số {base:.2f} → {k:.2f}"
    if below and streak >= P["infeasible_weeks"]:
        out["infeasible"] = True
        if k < base:
            k, action = base, "INFEASIBLE_HOLD"
            reason = (f"tỉ số ÷ mục tiêu < {P['infeasible_ratio']:.2f} đã {streak} tuần liên tiếp — ngừng cắt thêm, "
                      "báo KPI Me/Re không khả thi (xem lại KPI)")
    expand = "open" if k > 1.0 + 1e-9 else ("block" if k < 1.0 - 1e-9 else "neutral")
    out.update(k=round(k, 4), action=action, expand=expand, reason=reason)
    return out


def assess(code: str, market: str, as_of: Any, value_guard_cfg: Mapping, policy: Any, *,
           prev_k: Optional[float] = None, stale_for_days: Optional[int] = 0, weeks_below: int = 0,
           base_dir: Optional[Path] = None) -> dict:
    """Một bước tuần cho một thị trường: cửa sổ theo policy → ltv_cac → CV28 → mục tiêu tháng của cuối cửa sổ →
    factor. Engine ghi kết quả vào sổ (để dải trễ/stale/weeks_below đọc lại từ sổ). Không có mục tiêu → k 1,0
    trung tính (`target` None)."""
    check_cfg(value_guard_cfg)
    end, n = window_for(as_of, policy)
    rb, cb = value_guard_cfg["revenue_basis"], value_guard_cfg["cost_basis"]
    plats = value_guard_cfg["platforms"]
    lv = ltv_cac(code, market, end, n, rb, cb, plats, base_dir=base_dir)
    tgt = derive_target(value_guard_cfg, market, end)
    if tgt is None:
        return {"market": market, "ltv_cac": lv, "target": None, "cv": None, "r": None,
                "factor": {"k": 1.0, "action": "NO_TARGET", "expand": "neutral", "stale": False, "infeasible": False,
                           "weeks_below": 0, "reason": "thị trường chưa khai mục tiêu LTV/CAC — không áp phanh giá trị"}}
    cv = cv_28d(code, market, end, window_days=n, revenue_basis=rb, cost_basis=cb, platforms=plats, base_dir=base_dir)
    r = (lv["ratio"] / tgt["target"]) if lv["ratio"] is not None else None
    f = factor(r, prev_k, cv["cv"], policy, stale_for_days=(0 if r is not None else stale_for_days),
               weeks_below=weeks_below)
    return {"market": market, "ltv_cac": lv, "target": tgt, "cv": cv, "r": r, "factor": f}


# ------------------------------------------------------------------------------------------------ lệnh kéo
def build_pull_command(code: str, as_of: Any, *, python: Optional[str] = None,
                       lookback_days: int = PULL_LOOKBACK_DAYS) -> list[str]:
    """Lệnh kéo BusMetrics cho job tuần: `powerbi_api_pull.py --product <MÃ> --start as_of−35 --end as_of−1`
    (theo mẫu quality_pull_command). CHỈ dựng danh sách đối số — không chạy; chỉ runner được chạy."""
    from registry import product_code_shape
    norm = product_code_shape(code)
    if norm is None:
        raise ValueError(f"mã sản phẩm sai hình dạng: {code!r}")
    a = _as_date(as_of, "as_of")
    if int(lookback_days) < 2:
        raise ValueError("lookback_days phải ≥ 2")
    return [python or sys.executable, f"{_SCRIPTS}/powerbi_api_pull.py", "--product", norm,
            "--start", (a - timedelta(days=int(lookback_days))).isoformat(),
            "--end", (a - timedelta(days=1)).isoformat()]


# ================================================================================================ selftest
_BM_HEADER = ["Date", "Re", "IAP", "Admob", "Mobile", "Web", "Số đơn", "User tổng", "User Ads", "ME tổng",
              "ME Ads Install", "ME Booking", "ME Branding", "Thuế", "Me/Re", "LTV/CAC"]


def _write_bm(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=_BM_HEADER)
        w.writeheader()
        for r in rows:
            w.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in _BM_HEADER})


def _days(a: date, b: date) -> list[date]:
    out, d = [], a
    while d <= b:
        out.append(d)
        d += timedelta(days=1)
    return out


def _gen(a: date, b: date, re_: Optional[float], me: Optional[float], admob: Optional[float] = None,
         skip: Iterable[date] = (), datefmt: str = "%Y-%m-%d", override: Optional[dict] = None) -> list[dict]:
    skip_s, rows = set(skip), []
    for d in _days(a, b):
        if d in skip_s:
            continue
        rr, mm = re_, me
        if override and d in override:
            rr = override[d]
        rows.append({"Date": datetime(d.year, d.month, d.day).strftime(datefmt), "Re": rr, "Admob": admob,
                     "ME tổng": mm})
    return rows


def _quarter_split(rows: list[dict]) -> dict[int, list[dict]]:
    out: dict[int, list[dict]] = {}
    for r in rows:
        d = _parse_date(r["Date"])
        out.setdefault((d.month - 1) // 3 + 1, []).append(r)
    return out


def _build_zz(root: Path, *, with_overhead: bool = True, adr_shift: bool = True) -> Path:
    """Sản phẩm giả ZZ: thư mục 'Business Metrics' với M1 (iOS/Adr/Web), M2 (ME = 0), M3 (Adr thủng ngày),
    M4 (file cả-năm + file quý cùng năm), Overhead năm 2026. Trả thư mục 'Business Metrics'."""
    bm = root / "products" / "ZZ" / "Raw Data" / "Business Metrics"
    y = bm / "2026"
    a, b = date(2026, 6, 1), date(2026, 11, 9)
    shift = {date(2026, 10, 10): 900.0, date(2026, 10, 11): 100.0} if adr_shift else None   # Σ 2 ngày = 1000
    series = {
        ("M1", "iOS"): _gen(a, b, 1000.0, 200.0, admob=300.0, datefmt="%Y-%m-%d %H:%M:%S"),  # khuôn ngày cũ
        ("M1", "Adr"): _gen(a, b, 500.0, 250.0, admob=100.0, override=shift),
        ("M1", "Web"): _gen(a, b, 100.0, None, skip=[date(2026, 10, 20), date(2026, 10, 21)]),  # Web vắng = 0
        ("M2", "iOS"): _gen(a, b, 300.0, 0.0),
        ("M2", "Adr"): _gen(a, b, 200.0, None),
        ("M3", "iOS"): _gen(a, b, 1000.0, 200.0),
        ("M3", "Adr"): _gen(a, b, 500.0, 250.0, skip=[date(2026, 10, 15)]),
    }
    for (m, p), rows in series.items():
        for q, part in _quarter_split(rows).items():
            _write_bm(y / f"ZZ_busMetrics_{m}_{p}_Q{q}_2026.csv", part)  # agnostic-ok: fixture sản phẩm giả ZZ trong thư mục tạm
    # M4: có CẢ file cả-năm lẫn file quý → chỉ đọc file cả-năm (không cộng trùng)
    full = _gen(a, b, 400.0, 100.0)
    _write_bm(y / "ZZ_busMetrics_M4_iOS_2026.csv", full)  # agnostic-ok: fixture sản phẩm giả ZZ trong thư mục tạm
    for q, part in _quarter_split(full).items():
        _write_bm(y / f"ZZ_busMetrics_M4_iOS_Q{q}_2026.csv", part)  # agnostic-ok: fixture sản phẩm giả ZZ trong thư mục tạm
    if with_overhead:
        with open(y / "ZZ_busMetrics_Overhead_2026.csv", "w", encoding="utf-8", newline="") as fh:  # agnostic-ok: fixture sản phẩm giả ZZ trong thư mục tạm
            w = csv.writer(fh)
            w.writerow(["Date", "Thị trường", "ME Booking", "ME Branding", "ME Tool", "Lương NS"])
            for d in _days(a, b):
                w.writerow([d.isoformat(), "Other", "", "", "", 5000])          # cấp công ty — không vào M1
            w.writerow(["2026-10-05", "M1", 1400, "", 999, ""])                  # Tool không được cộng
            w.writerow(["2026-10-25", "M1", "", 700, "", 888])                   # Lương NS không được cộng
            w.writerow(["2026-08-01", "M1", 50000, "", "", ""])                  # ngoài cửa sổ
    return bm


def selftest() -> int:
    import shutil
    import tempfile
    ok_n, bad = 0, []

    def chk(label: str, cond: Any, detail: Any = "") -> None:
        nonlocal ok_n
        if cond:
            ok_n += 1
        else:
            bad.append(label)
            print(f"  FAIL {label}" + (f" — {detail}" if detail != "" else ""))

    def approx(x: Any, y: float, tol: float = 1e-9) -> bool:
        return isinstance(x, (int, float)) and abs(float(x) - y) <= tol * max(1.0, abs(y))

    tmp = Path(tempfile.mkdtemp(prefix="value_selftest_"))
    try:
        bm = _build_zz(tmp / "a")
        bm_noshift = _build_zz(tmp / "b", adr_shift=False)
        bm_nooh = _build_zz(tmp / "c", with_overhead=False)
        P3 = ["iOS", "Adr", "Web"]
        we = date(2026, 10, 31)

        # ---- ltv_cac: công thức Σ Re ÷ Σ ME, cấp thị trường
        r = ltv_cac("ZZ", "M1", we, 28, "re", "ads_only", P3, base_dir=bm)
        exp_re = 28 * 1000 + 28 * 500 + 26 * 100      # Web vắng 2 ngày trong cửa sổ = không phát sinh
        exp_me = 28 * 450.0
        chk("M1: đủ 28 ngày, không cũ, ok", r["ok"] and r["days_covered"] == 28 and r["stale_days"] == 0, r)
        chk("M1: re/me/ratio = Σ Re ÷ Σ ME tổng (iOS+Adr+Web)", approx(r["re"], exp_re) and approx(r["me"], exp_me)
            and approx(r["ratio"], exp_re / exp_me), (r["re"], r["me"], r["ratio"]))
        chk("Web chỉ có doanh thu: vắng dòng không chặn, không tính là nền tảng có chi",
            r["cost_platforms"] == ["iOS", "Adr"] and "Web" in r["platforms_used"], r["cost_platforms"])
        chk("cửa sổ = [cuối − 27, cuối]", r["window_start"] == "2026-10-04" and r["window_end"] == "2026-10-31")
        chk("ngày khuôn cũ '2026-01-01 00:00:00' vẫn đọc được (iOS)", r["days_covered"] == 28)

        # ---- ngày Android bị dồn doanh thu: tổng cửa sổ bất biến, tỉ số ngày thì vọt
        r0 = ltv_cac("ZZ", "M1", we, 28, base_dir=bm_noshift)
        chk("ngày Adr bị dồn doanh thu: Σ 28 ngày không đổi", approx(r["ratio"], r0["ratio"]) and approx(r["re"], r0["re"]))
        d10 = ltv_cac("ZZ", "M1", date(2026, 10, 10), 1, platforms=["Adr"], base_dir=bm)
        d11 = ltv_cac("ZZ", "M1", date(2026, 10, 11), 1, platforms=["Adr"], base_dir=bm)
        chk("…còn tỉ số theo NGÀY thì lệch ×1,8 / ×0,2 (vì thế không dùng số ngày)",
            approx(d10["ratio"], 900 / 250) and approx(d11["ratio"], 100 / 250), (d10["ratio"], d11["ratio"]))

        # ---- cơ sở doanh thu / chi phí
        rn = ltv_cac("ZZ", "M1", we, 28, "re_no_admob", "ads_only", P3, base_dir=bm)
        chk("re_no_admob = Σ(Re − Admob)", approx(rn["re"], exp_re - 28 * 400) and rn["ok"], rn["re"])
        ro = ltv_cac("ZZ", "M1", we, 28, "re", "ads_plus_market_overhead", P3, base_dir=bm)
        chk("ads_plus_market_overhead: + Booking + Branding CỦA M1 trong cửa sổ (không Tool/Lương NS, không rải nền tảng)",
            approx(ro["me_overhead"], 2100.0) and approx(ro["me"], exp_me + 2100.0) and ro["ok"], ro)
        rx = ltv_cac("ZZ", "M1", we, 28, "re", "ads_plus_market_overhead", P3, base_dir=bm_nooh)
        chk("thiếu file Overhead khi cost_basis cần → ratio None, nêu lý do",
            rx["ratio"] is None and not rx["ok"] and any("chi phí chung" in x for x in rx["reasons"]), rx["reasons"])
        rxa = ltv_cac("ZZ", "M1", we, 28, "re", "ads_only", P3, base_dir=bm_nooh)
        chk("ads_only không cần file Overhead", rxa["ok"])

        # ---- ME = 0
        r2 = ltv_cac("ZZ", "M2", we, 28, base_dir=bm)
        chk("ô ME = 0 → ratio None (không vô cực), ok False, lý do ME = 0",
            r2["ratio"] is None and r2["ratio_raw"] is None and not r2["ok"] and any("ME = 0" in x for x in r2["reasons"]),
            r2)
        chk("M2 không có Web → nằm ở platforms_absent", r2["platforms_absent"] == ["Web"], r2["platforms_absent"])
        # phản biện v2 (C): nền tảng có chi khai trong platforms mà vắng file = đọc lỗi (không âm thầm bỏ → thổi phồng)
        r4a = ltv_cac("ZZ", "M4", we, 28, "re", "ads_only", P3, base_dir=bm)
        chk("M4 chỉ có iOS mà platforms khai cả Adr → ratio None, lý do thiếu file Adr (Web vắng vẫn không chặn)",
            r4a["ratio"] is None and not r4a["ok"] and any("thiếu file BusMetrics" in x and "Adr" in x and "Web" not in x
                                                            for x in r4a["reasons"]), r4a["reasons"])
        r4b = ltv_cac("ZZ", "M4", we, 28, "re", "ads_only", ["iOS", "Web"], base_dir=bm)
        chk("M4 khai đúng iOS + Web (Web vắng) → vẫn tính được", r4b["ok"] and r4b["ratio"] is not None, r4b["reasons"])
        chk("validate_cfg: tên nền tảng ngoài BusMetrics ('Android') → lỗi",
            any("BusMetrics" in e for e in validate_cfg({"enabled": False, "platforms": ["iOS", "Android", "Web"]}))
            and not any("BusMetrics" in e for e in validate_cfg({"enabled": False, "platforms": ["iOS", "Adr"]})))

        # ---- thiếu ngày ở nền tảng có chi
        r3 = ltv_cac("ZZ", "M3", we, 28, base_dir=bm)
        chk("Adr thủng 1 ngày trong cửa sổ → days_covered 27, ratio None",
            r3["days_covered"] == 27 and r3["ratio"] is None and r3["ratio_raw"] is not None, r3)
        r3b = ltv_cac("ZZ", "M3", date(2026, 10, 14), 28, base_dir=bm)
        chk("cửa sổ không chứa ngày thủng → ok", r3b["ok"] and r3b["days_covered"] == 28)

        # ---- stale
        rs = ltv_cac("ZZ", "M1", date(2026, 11, 12), 28, base_dir=bm)
        chk("dữ liệu tới 09/11, cuối cửa sổ 12/11 → stale_days 3, ratio None",
            rs["stale_days"] == 3 and rs["ratio"] is None and rs["days_covered"] == 25, rs)

        # ---- file cả-năm thắng file quý
        r4 = ltv_cac("ZZ", "M4", we, 28, platforms=["iOS"], base_dir=bm)
        chk("có cả file cả-năm lẫn file quý → chỉ đọc file cả-năm (không cộng trùng)",
            approx(r4["re"], 28 * 400.0) and approx(r4["ratio"], 4.0), r4)

        # ---- không file nào
        r5 = ltv_cac("ZZ", "M9", we, 28, base_dir=bm)
        chk("thị trường không có file → ratio None + lý do", r5["ratio"] is None and r5["reasons"], r5)

        # ---- đối số sai
        for label, kw in (("revenue_basis lạ", {"revenue_basis": "gross"}), ("cost_basis lạ", {"cost_basis": "x"}),
                          ("mã sai dạng", {"code": "../MA"}), ("window_days 0", {"window_days": 0})):
            args = {"code": "ZZ", "market": "M1", "window_end": we, "base_dir": bm}
            args.update(kw)
            try:
                ltv_cac(**args)
                chk(f"{label} → ValueError", False)
            except ValueError:
                chk(f"{label} → ValueError", True)

        # ---- CV28
        cvc = cv_28d("ZZ", "M4", we, platforms=["iOS"], base_dir=bm)
        chk("CV28 chuỗi phẳng = 0 trên đủ 90 điểm", cvc["n"] == 90 and approx(cvc["cv"], 0.0, 1e-12), cvc)
        cvs = cv_28d("ZZ", "M1", we, base_dir=bm)
        chk("CV28 có dao động khi Web vắng ngày → > 0", cvs["cv"] is not None and cvs["cv"] > 0, cvs)
        cvm = cv_28d("ZZ", "M3", we, base_dir=bm)
        chk("CV28 bỏ các cửa sổ chứa ngày thủng 15/10 (17 cửa sổ kết thúc 15–31/10)", cvm["n"] == 90 - 17, cvm)
        chk("CV28 ME = 0 → không có điểm", cv_28d("ZZ", "M2", we, base_dir=bm)["cv"] is None)

        # ---- derive_target
        base_cfg = {"enabled": True, "metric": "ltv_cac", "scope": "market", "revenue_basis": "re",
                    "cost_basis": "ads_only", "platforms": P3}
        c1 = dict(base_cfg, targets={"M1": {"2026-12": 7.2, "2026": 6.0}},
                  derive_from_me_re={"me_re_kpi": {"M1": {"2026-12": 0.191}, "M2": {"2026": 0.186}},
                                     "kpi_me_basis": "total_me", "ads_share": {"M1": 0.729, "M2": 0.438},
                                     "source": "giả lập"})
        t = derive_target(c1, "M1", "2026-12")
        chk("ưu tiên 1: targets tháng khai thẳng", t["target"] == 7.2 and t["source"] == "targets"
            and t["granularity"] == "month", t)
        t = derive_target(c1, "M1", date(2026, 11, 3))
        chk("targets: không có tháng → lùi khoá năm (ghi rõ hạt 'year')", t["target"] == 6.0 and t["granularity"] == "year", t)
        t = derive_target(c1, "M2", "2026-12")
        chk("ưu tiên 2: suy từ Me/Re KPI × ads_share = 1/(0,186×0,438)", approx(t["target"], 1 / (0.186 * 0.438))
            and t["source"] == "derive_from_me_re" and t["ads_share"] == 0.438, t)
        c2 = dict(base_cfg, derive_from_me_re={"me_re_kpi": {"M1": {"2026": 0.191}}, "kpi_me_basis": "total_me",
                                                "ads_share": {"M1": 0.729}, "source": "giả lập"})
        chk("JP-giả: 1/(0,191×0,729) ≈ 7,18 (không phải 1/0,191 = 5,24)",
            round(derive_target(c2, "M1", "2026-12")["target"], 2) == 7.18)
        c3 = dict(base_cfg, derive_from_me_re={"me_re_kpi": {"M1": {"2026": 0.2}}, "kpi_me_basis": "ads_only",
                                                "source": "giả lập"})
        chk("cùng cơ sở chi phí → 1/Me/Re, không cần ads_share", approx(derive_target(c3, "M1", "2026-05")["target"], 5.0))
        chk("thị trường/tháng chưa khai → None", derive_target(c1, "M7", "2026-12") is None
            and derive_target(c3, "M1", "2025-12") is None)
        bad_cfgs = {
            "khác cơ sở mà thiếu ads_share → ConfigError (không âm thầm 1/Me/Re)":
                dict(base_cfg, derive_from_me_re={"me_re_kpi": {"M1": {"2026": 0.191}}, "kpi_me_basis": "total_me",
                                                  "source": "x"}),
            "ads_share thiếu riêng một thị trường → ConfigError":
                dict(base_cfg, derive_from_me_re={"me_re_kpi": {"M1": {"2026": 0.2}, "M2": {"2026": 0.2}},
                                                  "kpi_me_basis": "total_me", "ads_share": {"M1": 0.7}, "source": "x"}),
            "bật mà thiếu cả targets lẫn derive → ConfigError": dict(base_cfg),
            "kpi_me_basis thiếu → ConfigError":
                dict(base_cfg, derive_from_me_re={"me_re_kpi": {"M1": {"2026": 0.2}}, "source": "x"}),
            "KPI Re có Admob mà revenue_basis bỏ Admob → ConfigError":
                dict(base_cfg, revenue_basis="re_no_admob",
                     derive_from_me_re={"me_re_kpi": {"M1": {"2026": 0.2}}, "kpi_me_basis": "ads_only", "source": "x"}),
            "ads_share > 1 → ConfigError":
                dict(base_cfg, derive_from_me_re={"me_re_kpi": {"M1": {"2026": 0.2}}, "kpi_me_basis": "total_me",
                                                  "ads_share": {"M1": 1.3}, "source": "x"}),
            "mục tiêu âm → ConfigError": dict(base_cfg, targets={"M1": {"2026-12": -2}}),
            "kỳ sai khuôn → ConfigError": dict(base_cfg, targets={"M1": {"12/2026": 3}}),
            "derive thiếu nguồn → ConfigError":
                dict(base_cfg, derive_from_me_re={"me_re_kpi": {"M1": {"2026": 0.2}}, "kpi_me_basis": "ads_only"}),
            "cost_basis lạ → ConfigError": dict(base_cfg, cost_basis="all", targets={"M1": {"2026": 3}}),
            "platforms rỗng → ConfigError": dict(base_cfg, platforms=[], targets={"M1": {"2026": 3}}),
        }
        for label, cfg in bad_cfgs.items():
            try:
                derive_target(cfg, "M1", "2026-12")
                chk(label, False)
            except ConfigError:
                chk(label, True)
        chk("tắt + rỗng → hợp lệ (tính năng mặc định tắt)", validate_cfg({"enabled": False}) == [] and validate_cfg(None) == [])

        # ---- factor
        pol = {"window_days": 28, "settle_lag_days": 3, "band_min": 0.10, "band_cv_mult": 1.0, "gain": 0.5,
               "elasticity_prior": 0.24, "step_max_pct": 15, "k_min": 0.70, "k_max": 1.20, "infeasible_ratio": 0.6,
               "infeasible_weeks": 4, "stale_max_days": 7, "min_spend_x_plan": 0.6}
        f = factor(1.05, 1.0, None, pol)
        chk("trong vùng chết (|ln 1,05| ≤ 0,10) → giữ k, trung tính", f["k"] == 1.0 and f["action"] == "HOLD_BAND"
            and f["expand"] == "neutral", f)
        f = factor(1.25, 1.0, 0.30, pol)
        chk("vùng chết theo CV: band = max(0,10; 1,0×0,30) → r 1,25 vẫn giữ", f["action"] == "HOLD_BAND"
            and approx(f["band"], 0.30), f)
        f = factor(1.5, 1.0, None, pol)
        chk("r 1,5 → bước kẹp +15 % → k 1,15, mở đường nới", f["k"] == 1.15 and f["expand"] == "open"
            and f["action"] == "ADJUST_UP", f)
        f = factor(1.15, 1.0, None, pol)
        exp_k = math.exp(0.5 * math.log(1.15) / 0.76)
        chk("r 1,15 → k = exp(gain·ln r/(1−ê)) (chưa chạm bước tối đa)", approx(f["k"], round(exp_k, 4), 1e-9), f)
        f = factor(0.8, 1.0, None, pol)
        chk("r 0,8 → k ≈ 0,8635 < 1, chặn nới", approx(f["k"], round(math.exp(0.5 * math.log(0.8) / 0.76), 4))
            and f["expand"] == "block", f)
        f = factor(0.5, 0.72, None, pol)
        chk("kẹp sàn k_min 0,70", f["k"] == 0.70, f)
        pol_floor = dict(pol, k_min=0.5, min_spend_x_plan=0.6)
        chk("sàn = max(k_min, min_spend_x_plan)", factor(0.3, 0.62, None, pol_floor)["k"] == 0.6)
        chk("kẹp trần k_max 1,20", factor(2.0, 1.18, None, pol)["k"] == 1.2)
        f = factor(None, 1.15, None, pol, stale_for_days=3)
        chk("stale ≤ stale_max_days → giữ k cũ, chặn nới (kể cả k > 1)", f["k"] == 1.15 and f["expand"] == "block"
            and f["action"] == "STALE_HOLD" and f["stale"], f)
        f = factor(None, 0.8, None, pol, stale_for_days=8)
        chk("stale quá hạn → về 1,0, chặn nới", f["k"] == 1.0 and f["expand"] == "block" and f["action"] == "STALE_RESET", f)
        chk("stale không rõ số ngày → coi như quá hạn", factor(None, 0.8, None, pol, stale_for_days=None)["k"] == 1.0)
        chk("r vô cực / 0 / âm → nhánh stale", all(factor(x, 1.0, None, pol, stale_for_days=1)["stale"]
                                                   for x in (float("inf"), 0.0, -1.0, float("nan"))))
        f = factor(0.5, 0.9, None, pol, weeks_below=3)
        chk("r < 0,6 tuần thứ 4 liên tiếp → ngừng cắt, cờ infeasible", f["k"] == 0.9 and f["infeasible"]
            and f["action"] == "INFEASIBLE_HOLD" and f["weeks_below"] == 4, f)
        f = factor(0.5, 0.9, None, pol, weeks_below=2)
        chk("tuần thứ 3 → vẫn cắt", f["k"] < 0.9 and not f["infeasible"] and f["weeks_below"] == 3, f)
        chk("r hồi trên ngưỡng → đếm tuần về 0", factor(0.9, 0.9, None, pol, weeks_below=5)["weeks_below"] == 0)
        chk("prev_k hỏng (None/NaN/0) → coi như 1,0", all(factor(1.0, x, None, pol)["k"] == 1.0
                                                          for x in (None, float("nan"), 0, "x")))
        chk("policy lồng {'value_guard': {...}} đọc được", factor(1.5, 1.0, None, {"value_guard": pol})["k"] == 1.15)

        class _Bundle:
            def __init__(self, params: dict) -> None:
                self.params = params

            def get(self, dotted: str, default: Any = None) -> Any:
                cur: Any = self.params
                for part in dotted.split("."):
                    if not isinstance(cur, Mapping) or part not in cur:
                        return default
                    cur = cur[part]
                return cur
        chk("PolicyBundle kiểu engine (.get dotted) đọc được", factor(1.5, 1.0, None, _Bundle({"value_guard": pol}))["k"] == 1.15)
        for label, p2 in (("policy thiếu khoá → ConfigError", {k: v for k, v in pol.items() if k != "gain"}),
                          ("k_min > 1 → ConfigError", dict(pol, k_min=1.1)),
                          ("ê ≥ 1 → ConfigError", dict(pol, elasticity_prior=1.0)),
                          ("khoá là chuỗi → ConfigError", dict(pol, gain="0.5"))):
            try:
                factor(1.0, 1.0, None, p2)
                chk(label, False)
            except ConfigError:
                chk(label, True)
        chk("POLICY_KEYS đều có chiều siết gợi ý", set(POLICY_KEYS) == set(TIGHTEN_DIRECTION))

        # ---- assess (một bước tuần)
        cfg_a = dict(base_cfg, targets={"M1": {"2026-10": exp_re / exp_me / 1.5}, "M2": {"2026": 3.0}})
        a = assess("ZZ", "M1", date(2026, 11, 3), cfg_a, pol, prev_k=1.0, base_dir=bm)
        chk("assess: cửa sổ kết thúc as_of − 3, mục tiêu lấy theo THÁNG của cuối cửa sổ, r 1,5 → k 1,15", a["ltv_cac"]["window_end"] == "2026-10-31"
            and approx(a["r"], 1.5) and a["factor"]["k"] == 1.15, a)
        a = assess("ZZ", "M2", date(2026, 11, 3), cfg_a, pol, prev_k=1.1, stale_for_days=10, base_dir=bm)
        chk("assess: ME = 0 → stale quá hạn → 1,0 + chặn nới", a["r"] is None and a["factor"]["k"] == 1.0
            and a["factor"]["expand"] == "block", a["factor"])
        a = assess("ZZ", "M3", date(2026, 11, 3), cfg_a, pol, base_dir=bm)
        chk("assess: chưa khai mục tiêu → k 1,0 trung tính", a["target"] is None and a["factor"]["expand"] == "neutral")
        chk("window_for: (as_of − 3, 28)", window_for(date(2026, 11, 10), pol) == (date(2026, 11, 7), 28))

        # ---- lệnh kéo
        cmd = build_pull_command("zz", date(2026, 11, 10), python="py")
        chk("lệnh kéo: powerbi_api_pull.py --product ZZ --start as_of−35 --end as_of−1",
            cmd[0] == "py" and cmd[1].endswith("powerbi_api_pull.py") and cmd[2:] ==
            ["--product", "ZZ", "--start", "2026-10-06", "--end", "2026-11-09"], cmd)
        chk("lệnh kéo: file script có thật", Path(cmd[1]).exists())
        try:
            build_pull_command("../MA", date(2026, 11, 10))
            chk("lệnh kéo: mã sai dạng → ValueError", False)
        except ValueError:
            chk("lệnh kéo: mã sai dạng → ValueError", True)

        # ---- cách ly
        src = Path(__file__).read_text(encoding="utf-8")
        chk("không import engine", not re.search(r"^\s*(from|import)\s+(uac_autopilot|asa_autopilot)\b", src, re.M))
        chk("không gọi tiến trình con / mạng", not re.search(r"^\s*(import|from)\s+(subprocess|urllib|requests|socket)\b",
                                                            src, re.M))
    except Exception as e:  # noqa: BLE001
        import traceback
        chk("selftest chạy hết", False, f"{type(e).__name__}: {e}\n{traceback.format_exc(limit=5)}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    total = ok_n + len(bad)
    print(f"[value] selftest: {ok_n}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


def _cli(argv: list[str]) -> int:
    import argparse
    ap = argparse.ArgumentParser(description="LTV/CAC cấp thị trường (chỉ đọc).")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--product")
    ap.add_argument("--market")
    ap.add_argument("--end", help="ngày cuối cửa sổ (YYYY-MM-DD)")
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--revenue-basis", default="re", choices=REVENUE_BASES)
    ap.add_argument("--cost-basis", default="ads_only", choices=COST_BASES)
    ap.add_argument("--platforms", default=",".join(DEFAULT_PLATFORMS))
    ap.add_argument("--cv", action="store_true", help="in thêm CV28 của 90 ngày")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not (a.product and a.market and a.end):
        ap.error("cần --product, --market, --end (hoặc --selftest)")
    plats = [p.strip() for p in a.platforms.split(",") if p.strip()]
    r = ltv_cac(a.product, a.market, a.end, a.days, a.revenue_basis, a.cost_basis, plats)
    if a.cv:
        r["cv28"] = cv_28d(a.product, a.market, a.end, window_days=a.days, revenue_basis=a.revenue_basis,
                           cost_basis=a.cost_basis, platforms=plats)
    print(json.dumps(r, ensure_ascii=False, indent=2, default=str))
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    sys.exit(_cli(sys.argv[1:]))
