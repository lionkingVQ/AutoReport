#!/usr/bin/env python3
"""Máy tính cho báo cáo phân tích đối thủ từ data Sensor Tower.

Đọc CSV do scripts/sensortower_pull.py sinh ra → tính toàn bộ số cho báo cáo:
  * chuỗi tháng theo từng thị trường: downloads, revenue, DAU, thời lượng dùng,
    session, retention D1/D7/D30, cơ cấu nguồn install
  * phát hiện ĐỘT BIẾN (spike) trên chuỗi ngày: rolling median + MAD, gom thành episode
  * EVENT STUDY: mỗi thay đổi trên store → so baseline D-21..D-1 với D+1..D+7 và
    D+8..D+28, khử yếu tố chung bằng nhóm đối chứng (difference-in-differences),
    gắn mức tin cậy 🟢/🟡/⚠️
  * chỉ số mùa vụ: month-of-year index theo thị trường
Xuất 1 file JSON cho artifact + 1 bản tóm tắt .md để đọc nhanh.

Chạy:
    python scripts/competitor_analysis.py                      # mặc định 2023-01-01 → hôm nay
    python scripts/competitor_analysis.py --start 2023-01-01 --end 2026-07-31
    python scripts/competitor_analysis.py --out scratchpad/competitor_bundle.json
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import statistics as st
import sys
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path
from typing import Any

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import market_codes, asc_name_map  # noqa: E402
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

REPO = Path(__file__).resolve().parents[1]
DATA_ROOT = raw_dir("Market Metrics", code=PROJECT)
DATA_DIRS = sorted(DATA_ROOT.glob("*/SensorTower"))

MARKETS = market_codes()

# nhãn app gọn + phân tầng (A trực tiếp, B cùng thị trường khác job, C theo dõi, X nội bộ eUp)
APP_BOOK: dict[str, dict[str, str]] = {
    "Mazii": {"tier": "self", "pub": "Mastering Japanese"},
    "Migii": {"tier": "eup", "pub": "eUp Group"},
    "Todaii": {"tier": "eup", "pub": "eUp Group"},
    "HeyJapan": {"tier": "eup", "pub": "eUp Group"},
    "Bunpo": {"tier": "A", "pub": "Bunpo"},
    "LingoDeer": {"tier": "B", "pub": "LingoDeer"},
    "Takoboto": {"tier": "A", "pub": "Takoboto"},
    "MOJi辞書": {"tier": "A", "pub": "Hugecore"},
    "MARU": {"tier": "A", "pub": "Overdreamer (iOS only)"},
    "MaruMori": {"tier": "C", "pub": "Lucien Bos (ra 04/2026)"},
    "Yomiwa": {"tier": "A", "pub": "Nomad AI"},
    "Duolingo": {"tier": "B", "pub": "Duolingo"},
}

NAME_PATTERNS: list[tuple[str, str]] = [
    (r"mazii", "Mazii"),
    (r"migii", "Migii"),
    (r"todaii", "Todaii"),
    (r"heyjapan|hey japan", "HeyJapan"),
    (r"bunpo", "Bunpo"),
    (r"lingodeer", "LingoDeer"),
    (r"takoboto", "Takoboto"),
    (r"moji", "MOJi辞書"),
    (r"marumori|maru mori", "MaruMori"),
    (r"^maru|maru:", "MARU"),
    (r"yomiwa", "Yomiwa"),
    (r"duolingo", "Duolingo"),
]

# thay đổi store đáng coi là "sự kiện" + nhóm tác động kỳ vọng
EVENT_TYPES: dict[str, dict[str, Any]] = {
    "version": {"label": "Bản cập nhật", "kind": "product"},
    "screenshot": {"label": "Đổi ảnh screenshot", "kind": "marketing"},
    "icon": {"label": "Đổi icon", "kind": "marketing"},
    "name": {"label": "Đổi tên app", "kind": "marketing"},
    "subtitle": {"label": "Đổi subtitle", "kind": "marketing"},
    "description": {"label": "Đổi mô tả", "kind": "marketing"},
    "short_description": {"label": "Đổi mô tả ngắn", "kind": "marketing"},
    "promo_text": {"label": "Đổi promo text", "kind": "marketing"},
    "price": {"label": "Đổi giá", "kind": "monetization"},
    "top_in_app_purchase": {"label": "Đổi cơ cấu gói / giá IAP", "kind": "monetization"},
    "category": {"label": "Đổi category", "kind": "marketing"},
    "custom_product_pages": {"label": "Đổi Custom Product Page", "kind": "marketing"},
    "feature_graphic": {"label": "Đổi feature graphic", "kind": "marketing"},
    "content_rating": {"label": "Đổi content rating", "kind": "other"},
    "minimum_os_version": {"label": "Đổi OS tối thiểu", "kind": "product"},
    "supported_language": {"label": "Đổi ngôn ngữ hỗ trợ", "kind": "product"},
}
# Hai loại dưới đây Sensor Tower ghi nhận gần như hằng ngày và KHÔNG phải hành động chủ ý của
# publisher (danh sách Custom Product Page và bảng xếp hạng gói IAP tự xê dịch theo doanh số).
# Cho phép chúng ĐI KÈM một gói thay đổi, nhưng KHÔNG cho phép chúng tự mở một gói mới —
# nếu không, chuỗi thay đổi rả rích sẽ nối liền nhau thành một "gói" dài hàng năm và
# mọi mốc thay đổi ở giai đoạn sau biến mất khỏi biểu đồ.
NOISE_TYPES = {"custom_product_pages", "top_in_app_purchase"}
CLUSTER_GAP_DAYS = 5        # cách nhau quá ngần này thì tách gói
CLUSTER_MAX_SPAN_DAYS = 14  # một gói không được dài quá ngần này

METRICS_FOR_EVENTS = ["units", "dau", "revenue", "time_spent", "session_duration", "session_count"]
# chỉ số retention chỉ có theo tháng → đo riêng ở độ phân giải tháng
METRICS_MONTHLY_FOR_EVENTS = ["ret_d1", "ret_d7"]
# nền tối thiểu để % có nghĩa (đơn vị gốc: revenue = cent/ngày, time = giây)
EVENT_BASE_FLOOR = {"units": 8.0, "dau": 80.0, "revenue": 2000.0,
                    "time_spent": 30.0, "session_duration": 20.0, "session_count": 0.5,
                    "ret_d1": 0.02, "ret_d7": 0.01}

# mùa vụ đã verify trong knowledge-base/insights/global.md
SEASON_NOTES = {
    "jlpt": {"label": "Kỳ thi JLPT", "months": [7, 12], "peak_before": [[4, 5, 6], [9, 10, 11]]},
    "holiday": {
        "JP": "Golden Week (cuối T4–đầu T5), Obon (T8), nghỉ đông (cuối T12–đầu T1)",
        "VN": "Tết Nguyên Đán (T1–T2, di chuyển)",
        "TW": "Tết Nguyên Đán (T1–T2, di chuyển)",
        "ID": "Eid/Lebaran (cuối Ramadan) — chỉ Eid là nghỉ thật",
        "US": "nghỉ đông cuối T12",
    },
}


# ---------------------------------------------------------------- đọc CSV


# app id → nhãn, dùng khi CSV không có tên (vd app iOS-only mà Sensor Tower không trả tên)
ID_LABELS = {
    "1208009110": "MARU",          # MARU: Learn Japanese Hiragana (Overdreamer) — iOS only
    "58b686950211a646cb000a65": "MARU",
}


def label_of(row: dict) -> str | None:
    """Nhãn app cho 1 dòng CSV: ưu tiên tên, không có thì tra theo app id."""
    lab = canon(row.get("app_name", ""))
    if lab:
        return lab
    for key in ("app_id", "unified_app_id"):
        v = str(row.get(key) or "")
        if v in ID_LABELS:
            return ID_LABELS[v]
    return None


def canon(name: str) -> str | None:
    low = (name or "").lower()
    for pat, label in NAME_PATTERNS:
        if re.search(pat, low):
            return label
    return None


def num(v: Any) -> float | None:
    if v in (None, "", "None"):
        return None
    try:
        f = float(v)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(f) else f


def read_all(glob: str) -> list[dict]:
    rows: list[dict] = []
    files = [f for d in DATA_DIRS for f in sorted(d.glob(glob))]
    for f in files:
        with f.open(encoding="utf-8-sig", newline="") as fh:
            for r in csv.DictReader(fh):
                r["_src"] = f.name
                rows.append(r)
    return rows


def month_of(d: str) -> str:
    return (d or "")[:7]


# ---------------------------------------------------------------- chuỗi số


def build_series(start: str, end: str) -> tuple[dict, dict, dict]:
    """Trả (daily, monthly, meta).

    daily[market][app][metric][YYYY-MM-DD] = giá trị (gộp iOS+Android)
    monthly[market][app][metric][YYYY-MM] = giá trị
    """
    daily: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(dict)))
    monthly: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(dict)))
    per_os: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: defaultdict(dict))))
    meta = {"apps": set(), "markets": set(), "rows_daily": 0, "rows_monthly": 0}

    # --- daily (cộng iOS + Android, bỏ hàng unified để không đếm 2 lần)
    add_metrics = ["units", "revenue", "dau"]
    avg_metrics = ["time_spent", "session_duration", "session_count"]
    tmp_avg: dict = defaultdict(list)

    seen_daily: set[tuple] = set()
    for r in read_all("st_metrics_daily_*.csv"):
        if r.get("os") == "unified":
            continue
        app = label_of(r)
        mk, d = r.get("country"), r.get("date", "")
        if not app or mk not in MARKETS or not (start <= d <= end):
            continue
        key = (mk, app, r.get("os"), r.get("app_id"), d)
        if key in seen_daily:                    # cùng app × ngày đã có từ file khác → bỏ
            continue
        seen_daily.add(key)
        meta["apps"].add(app)
        meta["markets"].add(mk)
        meta["rows_daily"] += 1
        for m in add_metrics:
            v = num(r.get(m))
            if v is not None:
                daily[mk][app][m][d] = daily[mk][app][m].get(d, 0.0) + v
        # usage: bình quân trên user → weighted theo dau nếu có, không thì trung bình đơn giản
        dv = num(r.get("dau")) or 0
        for m in avg_metrics:
            v = num(r.get(m))
            if v is not None:
                tmp_avg[(mk, app, m, d)].append((v, dv))
        for m in ("total_session_count", "total_time_spent"):
            v = num(r.get(m))
            if v is not None:
                daily[mk][app][m][d] = daily[mk][app][m].get(d, 0.0) + v
        per_os[mk][app][r.get("os", "?")]["units"][d] = num(r.get("units"))

    for (mk, app, m, d), pairs in tmp_avg.items():
        wsum = sum(w for _, w in pairs)
        daily[mk][app][m][d] = (sum(v * w for v, w in pairs) / wsum) if wsum else st.fmean(v for v, _ in pairs)

    # --- monthly từ file monthly (có mau/rpd/arpdau)
    for r in read_all("st_metrics_monthly_*.csv"):
        if r.get("os") == "unified":
            continue
        app = label_of(r)
        mk, d = r.get("country"), r.get("date", "")
        if not app or mk not in MARKETS or not (start <= d <= end):
            continue
        meta["rows_monthly"] += 1
        mo = month_of(d)
        for m in ("units", "revenue", "mau"):
            v = num(r.get(m))
            if v is not None:
                monthly[mk][app][m][mo] = monthly[mk][app][m].get(mo, 0.0) + v

    # --- monthly từ daily (dau, usage, revenue, units) để chắc chắn có chuỗi đủ
    for mk in daily:
        for app in daily[mk]:
            for m in add_metrics + ["total_session_count", "total_time_spent"]:
                bucket: dict[str, float] = defaultdict(float)
                for d, v in daily[mk][app].get(m, {}).items():
                    bucket[month_of(d)] += v
                for mo, v in bucket.items():
                    monthly[mk][app][f"{m}_sum"][mo] = v
            for m in add_metrics + avg_metrics:
                bucket_v: dict[str, list[float]] = defaultdict(list)
                for d, v in daily[mk][app].get(m, {}).items():
                    bucket_v[month_of(d)].append(v)
                for mo, vals in bucket_v.items():
                    monthly[mk][app][f"{m}_avg"][mo] = st.fmean(vals)

    # --- retention (đã theo tháng) — gộp iOS+Android bằng trung bình các dòng có số
    ret_pool: dict[tuple, list[float]] = defaultdict(list)
    for r in read_all("st_retention_*.csv"):
        app = label_of(r)
        mk, mo = r.get("country"), (r.get("month") or month_of(r.get("start_date", "")))
        if not app or mk not in MARKETS or not mo or not (start[:7] <= mo <= end[:7]):
            continue
        # ưu tiên hàng per-store; gộp bằng trung bình có trọng số dau nếu có, tạm dùng trung bình
        for d in (1, 7, 30):
            v = num(r.get(f"retention_d{d}"))
            if v is None:
                continue
            ret_pool[(mk, app, f"ret_d{d}", mo)].append(v)

    for (mk, app, key, mo), vals in ret_pool.items():
        monthly[mk][app][key][mo] = st.fmean(vals)

    # --- channels (nguồn install, theo tháng)
    uai_name: dict[str, str] = {}
    for r in read_all("st_entities_*.csv"):
        app = label_of(r)
        if app and r.get("unified_app_id"):
            uai_name[r["unified_app_id"]] = app
    seen_ch: set[tuple] = set()
    for r in read_all("st_channels_*.csv"):
        app = label_of(r) or uai_name.get(r.get("unified_app_id", ""))
        mk, d = r.get("country"), r.get("date", "")
        if not app or mk not in MARKETS or not (start <= d <= end):
            continue
        if (mk, app, d) in seen_ch:
            continue
        seen_ch.add((mk, app, d))
        mo = month_of(d)
        for col in ("organic_abs", "organic_browse_abs", "organic_search_abs",
                    "paid_abs", "paid_search_abs", "browser_abs"):
            v = num(r.get(col))
            if v is not None:
                monthly[mk][app][col][mo] = monthly[mk][app][col].get(mo, 0.0) + v

    # --- install base / open rate
    for r in read_all("st_installbase_*.csv"):
        app = label_of(r)
        mk, d = r.get("country"), r.get("date", "")
        if not app or mk not in MARKETS or not (start <= d <= end):
            continue
        mo = month_of(d)
        for col in ("install_base", "open_rate", "install_penetration", "usage_penetration"):
            v = num(r.get(col))
            if v is None:
                continue
            prev = monthly[mk][app].setdefault(f"{col}_list", {}).setdefault(mo, [])
            prev.append(v)
    for mk in monthly:
        for app in monthly[mk]:
            for col in ("install_base", "open_rate", "install_penetration", "usage_penetration"):
                lst = monthly[mk][app].pop(f"{col}_list", None)
                if lst:
                    for mo, vals in lst.items():
                        monthly[mk][app][col][mo] = st.fmean(vals)

    # --- impression share
    for r in read_all("st_impression_*.csv"):
        app = label_of(r) or uai_name.get(r.get("unified_app_id", ""))
        mk, d = r.get("country"), r.get("date", "")
        if not app or mk not in MARKETS or not (start <= d <= end):
            continue
        mo = month_of(d)
        v = num(r.get("impression_share"))
        if v is not None:
            monthly[mk][app].setdefault("impr_share_list", {}).setdefault(mo, []).append(v)
    for mk in monthly:
        for app in monthly[mk]:
            lst = monthly[mk][app].pop("impr_share_list", None)
            if lst:
                for mo, vals in lst.items():
                    monthly[mk][app]["impression_share"][mo] = st.fmean(vals)

    meta["apps"] = sorted(meta["apps"])
    meta["markets"] = sorted(meta["markets"])
    return daily, monthly, meta


# ---------------------------------------------------------------- spike


# sàn tuyệt đối theo chỉ số — dưới ngưỡng này chuỗi quá nhỏ, nhiễu không phải tín hiệu
SPIKE_FLOOR = {"units": 15.0, "dau": 150.0, "revenue": 1500.0}
SPIKE_TOP_N = 10


def detect_spikes(series: dict[str, float], win: int = 28, k: float = 5.0,
                  min_ratio: float = 2.0, min_abs: float = 15.0) -> list[dict]:
    """Đột biến = vượt (median + k×MAD) của cửa sổ trước, và ≥ min_ratio × median."""
    days = sorted(series)
    if len(days) < win + 7:
        return []
    flags: list[tuple[str, float, float]] = []
    for i in range(win, len(days)):
        hist = [series[d] for d in days[i - win:i] if series[d] is not None]
        cur = series[days[i]]
        if cur is None or len(hist) < win // 2:
            continue
        med = st.median(hist)
        mad = st.median([abs(h - med) for h in hist]) or (st.pstdev(hist) if len(hist) > 1 else 0)
        if med < min_abs:
            continue
        thr = med + k * (mad if mad else med * 0.25)
        if cur > thr and cur >= min_ratio * med:
            flags.append((days[i], cur, med))
    # gom ngày liền nhau thành episode
    episodes: list[dict] = []
    for d, cur, med in flags:
        if episodes and (date.fromisoformat(d) - date.fromisoformat(episodes[-1]["end"])).days <= 3:
            ep = episodes[-1]
            ep["end"] = d
            ep["days"] += 1
            if cur > ep["peak_value"]:
                ep["peak_value"], ep["peak_date"] = cur, d
            ep["baseline"] = (ep["baseline"] + med) / 2
        else:
            episodes.append({"start": d, "end": d, "days": 1, "peak_date": d,
                             "peak_value": cur, "baseline": med})
    for ep in episodes:
        ep["ratio"] = round(ep["peak_value"] / ep["baseline"], 2) if ep["baseline"] else None
        ep["peak_value"] = round(ep["peak_value"], 1)
        ep["baseline"] = round(ep["baseline"], 1)
    keep = [e for e in episodes
            if (e["ratio"] or 0) >= 2.5 or ((e["ratio"] or 0) >= min_ratio and e["days"] >= 2)]
    keep.sort(key=lambda e: (e["ratio"] or 0) * min(e["days"], 5), reverse=True)
    return keep[:SPIKE_TOP_N]


# ---------------------------------------------------------------- event study


def window_mean(series: dict[str, float], d0: date, a: int, b: int) -> float | None:
    vals = []
    for off in range(a, b + 1):
        v = series.get((d0 + timedelta(days=off)).isoformat())
        if v is not None:
            vals.append(v)
    need = max(3, int((b - a + 1) * 0.5))
    return st.fmean(vals) if len(vals) >= need else None


def clean_text(t: str) -> str:
    t = re.sub(r"<[^>]{1,20}>", " ", t or "")
    t = t.replace("\\n", " ").replace("\n", " ").replace("\r", " ")
    return re.sub(r"\s{2,}", " ", t).strip()


def load_events(start: str, end: str) -> list[dict]:
    events: list[dict] = []
    for r in read_all("st_update_changes_*.csv"):
        app = label_of(r)
        mk, d, ct = r.get("country"), (r.get("date") or "")[:10], r.get("change_type", "")
        if not app or mk not in MARKETS or not (start <= d <= end) or ct not in EVENT_TYPES:
            continue
        events.append({
            "date": d, "app": app, "market": mk, "type": ct,
            "type_label": EVENT_TYPES[ct]["label"], "kind": EVENT_TYPES[ct]["kind"],
            "os": r.get("os", ""), "summary": clean_text(r.get("summary"))[:400],
            "before": clean_text(r.get("before"))[:300], "after": clean_text(r.get("after"))[:300],
        })
    # gộp trùng: cùng app × market × ngày × loại (iOS + Android báo cùng lúc)
    seen: dict[tuple, dict] = {}
    for e in events:
        key = (e["app"], e["market"], e["date"], e["type"])
        if key in seen:
            if len(e["summary"]) > len(seen[key]["summary"]):
                seen[key]["summary"] = e["summary"]
            seen[key]["os"] = "both"
        else:
            seen[key] = e
    return sorted(seen.values(), key=lambda x: (x["market"], x["date"]))


def prev_month(mo: str) -> str:
    y, m = int(mo[:4]), int(mo[5:7])
    return f"{y - 1}-12" if m == 1 else f"{y}-{m - 1:02d}"


def month_effect(monthly: dict, market: str, app: str, metric: str, mo: str,
                 exclude: set[str]) -> dict | None:
    """So tháng có sự kiện với tháng trước, khử bằng nhóm đối chứng (độ phân giải tháng)."""
    ser = monthly.get(market, {}).get(app, {}).get(metric, {})
    p0, p1 = ser.get(prev_month(mo)), ser.get(mo)
    if not p0 or p1 is None or p0 <= 0 or p0 < EVENT_BASE_FLOOR.get(metric, 0):
        return None
    d = (p1 - p0) / p0 * 100
    ctrl = []
    for other in monthly.get(market, {}):
        if other == app or other in exclude:
            continue
        s2 = monthly[market][other].get(metric, {})
        a0, a1 = s2.get(prev_month(mo)), s2.get(mo)
        if a0 and a1 is not None and a0 > 0:
            ctrl.append((a1 - a0) / a0 * 100)
    c = st.median(ctrl) if ctrl else None
    net = (d - c) if c is not None else None
    return {"pre": round(p0 * 100, 2), "post7": None, "post28": round(p1 * 100, 2),
            "delta7_pct": round(d, 1), "delta28_pct": None,
            "control7_pct": round(c, 1) if c is not None else None, "control28_pct": None,
            "net7_pct": round(net, 1) if net is not None else None, "net28_pct": None,
            "n_control": len(ctrl), "resolution": "month",
            "confidence": ("likely" if (net is not None and abs(net) >= 10 and len(ctrl) >= 3)
                           else "assumption")}


def cluster_events(events: list[dict], window: int = CLUSTER_GAP_DAYS,
                   max_span: int = CLUSTER_MAX_SPAN_DAYS) -> list[dict]:
    """Gộp các thay đổi của CÙNG app × CÙNG thị trường thành "gói thay đổi".

    Ba luật:
      1. Cách nhau ≤`window` ngày thì cùng gói (store thường ship version + ảnh + mô tả cùng lúc).
      2. Một gói không dài quá `max_span` ngày — quá thì mở gói mới, kể cả khi vẫn liền mạch.
      3. Loại trong NOISE_TYPES không được MỞ gói mới, chỉ được đi kèm gói đang mở. Đây là các
         trường Sensor Tower cập nhật gần như hằng ngày và không phải hành động của publisher.
    """
    by_app: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for e in events:
        by_app[(e["market"], e["app"])].append(e)
    out: list[dict] = []
    for (mkt, app), lst in by_app.items():
        lst.sort(key=lambda x: x["date"])
        cur: list[dict] = []
        cur_start: date | None = None
        for e in lst:
            d = date.fromisoformat(e["date"])
            if cur:
                gap = (d - date.fromisoformat(cur[-1]["date"])).days
                span = (d - cur_start).days if cur_start else 0
                if gap <= window and span <= max_span:
                    cur.append(e)
                    continue
                out.append(_merge_cluster(cur, mkt, app))
                cur = []
                cur_start = None
            if e["type"] in NOISE_TYPES:
                continue                      # nhiễu không được mở gói mới
            cur = [e]
            cur_start = d
        if cur:
            out.append(_merge_cluster(cur, mkt, app))
    return sorted(out, key=lambda x: (x["market"], x["date"]))


def _merge_cluster(group: list[dict], market: str, app: str) -> dict:
    types = list(dict.fromkeys(g["type"] for g in group))
    main_types = [t for t in types if t not in NOISE_TYPES] or types
    labels = list(dict.fromkeys(EVENT_TYPES[t]["label"] for t in main_types))
    kinds = {EVENT_TYPES[t]["kind"] for t in main_types}
    kind = ("monetization" if "monetization" in kinds
            else "product" if "product" in kinds
            else "marketing" if "marketing" in kinds else "other")
    label = " + ".join(labels[:3]) + (f" +{len(labels) - 3}" if len(labels) > 3 else "")
    summary = next((g["summary"] for g in group if g.get("summary")), "")
    ver = next((g for g in group if g["type"] == "version"), None)
    return {
        "date": group[0]["date"], "date_end": group[-1]["date"], "app": app, "market": market,
        "type": main_types[0], "types": main_types, "n_changes": len(group),
        "n_noise": sum(1 for g in group if g["type"] in NOISE_TYPES),
        "type_label": label, "kind": kind,
        "os": "both" if len({g["os"] for g in group}) > 1 else group[0]["os"],
        "summary": summary[:400],
        "before": (ver or group[0]).get("before", "")[:200],
        "after": (ver or group[0]).get("after", "")[:200],
    }


def event_study(daily: dict, events: list[dict], min_effect: float = 10.0,
                monthly: dict | None = None) -> list[dict]:
    by_market_app_date: dict[tuple[str, str], set[str]] = defaultdict(set)
    for e in events:
        by_market_app_date[(e["market"], e["app"])].add(e["date"])

    out: list[dict] = []
    for e in events:
        d0 = date.fromisoformat(e["date"])
        # confound: có GÓI thay đổi khác của cùng app SÁT cửa sổ đo (D-5..D+10).
        # Cửa sổ hẹp vì nhịp thay đổi thật của các app là 2-4 gói/tháng — nếu loại cả ±3 tuần
        # thì không còn quan sát nào. Chốt 🟢 vẫn phải qua thêm bài kiểm "lặp lại có hướng".
        others = by_market_app_date[(e["market"], e["app"])] - {e["date"]}
        confounded = any(-5 <= (date.fromisoformat(o) - d0).days <= 10 for o in others)

        rec = {**e, "confounded": confounded, "effects": {}}
        for metric in METRICS_FOR_EVENTS:
            ser = daily.get(e["market"], {}).get(e["app"], {}).get(metric, {})
            if not ser:
                continue
            pre = window_mean(ser, d0, -21, -1)
            p1 = window_mean(ser, d0, 1, 7)
            p2 = window_mean(ser, d0, 8, 28)
            if not pre or pre <= 0 or p1 is None:
                continue
            if pre < EVENT_BASE_FLOOR.get(metric, 0):
                continue
            d1 = (p1 - pre) / pre * 100
            d2 = ((p2 - pre) / pre * 100) if p2 is not None else None

            # nhóm đối chứng: app khác cùng thị trường, không có sự kiện trong D-14..D+28
            ctrl: list[float] = []
            ctrl2: list[float] = []
            ctrl_apps: list[str] = []
            for other_app in daily.get(e["market"], {}):
                if other_app == e["app"]:
                    continue
                dates = by_market_app_date[(e["market"], other_app)]
                if any(-7 <= (date.fromisoformat(o) - d0).days <= 14 for o in dates):
                    continue
                s2 = daily[e["market"]][other_app].get(metric, {})
                pre_c = window_mean(s2, d0, -21, -1)
                p1_c = window_mean(s2, d0, 1, 7)
                p2_c = window_mean(s2, d0, 8, 28)
                if pre_c and pre_c > 0 and p1_c is not None:
                    ctrl.append((p1_c - pre_c) / pre_c * 100)
                    ctrl_apps.append(other_app)
                    if p2_c is not None:
                        ctrl2.append((p2_c - pre_c) / pre_c * 100)
            c1 = st.median(ctrl) if ctrl else None
            c2 = st.median(ctrl2) if ctrl2 else None
            net1 = (d1 - c1) if c1 is not None else None
            net2 = (d2 - c2) if (d2 is not None and c2 is not None) else None

            conf = "assumption"
            if net1 is not None and abs(net1) >= min_effect and not confounded and len(ctrl) >= 3:
                same_dir = net2 is not None and (net1 > 0) == (net2 > 0) and abs(net2) >= min_effect * 0.6
                conf = "likely" if not same_dir else "verified_candidate"
            rec["effects"][metric] = {
                "pre": round(pre, 1), "post7": round(p1, 1),
                "post28": round(p2, 1) if p2 is not None else None,
                "delta7_pct": round(d1, 1), "delta28_pct": round(d2, 1) if d2 is not None else None,
                "control7_pct": round(c1, 1) if c1 is not None else None,
                "control28_pct": round(c2, 1) if c2 is not None else None,
                "net7_pct": round(net1, 1) if net1 is not None else None,
                "net28_pct": round(net2, 1) if net2 is not None else None,
                "n_control": len(ctrl), "confidence": conf,
            }
        # retention: chỉ có theo tháng → so tháng sự kiện với tháng trước.
        # Mỗi app × tháng chỉ gắn cho GÓI ĐẦU TIÊN của tháng đó (nếu không sẽ ra nhiều dòng giống nhau).
        first_pkg_of_month = min(
            (x["date"] for x in events
             if x["market"] == e["market"] and x["app"] == e["app"] and x["date"][:7] == e["date"][:7]),
            default=e["date"])
        if monthly and first_pkg_of_month == e["date"]:
            same_month_apps = {e2["app"] for e2 in events
                               if e2["market"] == e["market"] and e2["date"][:7] == e["date"][:7]}
            for metric in METRICS_MONTHLY_FOR_EVENTS:
                ef = month_effect(monthly, e["market"], e["app"], metric, e["date"][:7], same_month_apps)
                if ef and ef["net7_pct"] is not None:
                    rec["effects"][metric] = ef
        if rec["effects"]:
            out.append(rec)
    return out


def promote_repeats(studies: list[dict], min_effect: float = 10.0) -> None:
    """🟢 chỉ khi loại sự kiện đó lặp lại ≥2 lần cùng chiều (cùng thị trường)."""
    tally: dict[tuple[str, str, str], list[float]] = defaultdict(list)
    for s in studies:
        for m, ef in s["effects"].items():
            if ef["confidence"] in ("likely", "verified_candidate") and ef["net7_pct"] is not None:
                tally[(s["market"], s["type"], m)].append(ef["net7_pct"])
    for s in studies:
        for m, ef in s["effects"].items():
            if ef.get("resolution") == "month":
                continue
            if ef["confidence"] != "verified_candidate":
                ef["confidence"] = {"likely": "likely"}.get(ef["confidence"], ef["confidence"])
                continue
            arr = tally[(s["market"], s["type"], m)]
            same = [x for x in arr if (x > 0) == (ef["net7_pct"] > 0) and abs(x) >= min_effect]
            ef["repeats"] = len(same)
            ef["confidence"] = "verified" if len(same) >= 2 else "likely"


# ---------------------------------------------------------------- mùa vụ


def creatives_summary(start: str, end: str) -> dict:
    """Creative quảng cáo đang chạy: theo app × network, số nhóm creative + độ sống + creative mới theo tháng.

    Lưu ý: file creatives của Sensor Tower gộp danh sách nước trong 1 cột (một creative có thể chạy
    nhiều nước) → không tách được theo từng thị trường. Vì vậy phần này để ở mức TOÀN BỘ nhóm nước
    đã kéo, và ghi rõ như vậy trên trang.
    """
    uai_name: dict[str, str] = {}
    for r in read_all("st_entities_*.csv"):
        app = label_of(r)
        if app and r.get("unified_app_id"):
            uai_name[r["unified_app_id"]] = app
    by_app: dict[str, dict] = defaultdict(lambda: {"groups": set(), "networks": defaultdict(int),
                                                  "life": [], "new_by_month": defaultdict(int),
                                                  "countries": set(), "n_rows": 0})
    for r in read_all("st_creatives_*.csv"):
        app = label_of(r) or uai_name.get(r.get("unified_app_id", ""))
        if not app:
            continue
        first, last = (r.get("grouped_creative_first_seen_at") or "")[:10], (r.get("grouped_creative_last_seen_at") or "")[:10]
        if not first or not (start <= first <= end):
            continue
        a = by_app[app]
        a["n_rows"] += 1
        a["groups"].add(r.get("grouped_creative_id"))
        net = r.get("network") or "?"
        a["networks"][net] += 1
        for c in (r.get("countries") or "").split(","):
            if c.strip():
                a["countries"].add(c.strip())
        if last:
            try:
                a["life"].append((date.fromisoformat(last) - date.fromisoformat(first)).days)
            except ValueError:
                pass
        a["new_by_month"][first[:7]] += 1
    out = {}
    for app, a in by_app.items():
        out[app] = {
            "n_groups": len(a["groups"]), "n_rows": a["n_rows"],
            "networks": dict(sorted(a["networks"].items(), key=lambda kv: -kv[1])),
            "median_life_days": round(st.median(a["life"])) if a["life"] else None,
            "max_life_days": max(a["life"]) if a["life"] else None,
            "new_by_month": dict(sorted(a["new_by_month"].items())),
            "countries": sorted(a["countries"]),
        }
    return dict(sorted(out.items(), key=lambda kv: -kv[1]["n_groups"]))


def overlap_summary(top_n: int = 8) -> dict:
    """Giao thoa tệp user: % user app mình cũng dùng app khác (kỳ gần nhất đã chốt)."""
    out: dict = defaultdict(lambda: defaultdict(list))
    seen: set[tuple] = set()
    for r in read_all("st_overlap_*.csv"):
        app = canon(r.get("app_name", ""))
        mk = r.get("country")
        if not app or mk not in MARKETS:
            continue
        other = r.get("other_app_name") or r.get("other_unified_id") or ""
        share = num(r.get("share_users_also_using"))
        if share is None or not other:
            continue
        key = (mk, app, other)
        if key in seen:
            continue
        seen.add(key)
        out[mk][app].append({
            "other": other[:60], "other_is_tracked": canon(other) or "",
            "share": round(share * 100, 2),
            "prev": (round(num(r.get("share_previous_period")) * 100, 2)
                     if num(r.get("share_previous_period")) is not None else None),
            "mult": num(r.get("likelihood_multiplier")),
            "period": f"{r.get('start_date', '')} → {r.get('end_date', '')}",
        })
    res: dict = {}
    for mk, apps in out.items():
        res[mk] = {a: sorted(v, key=lambda x: -x["share"])[:top_n] for a, v in apps.items()}
    return res


def patterns(studies: list[dict], min_n: int = 3) -> dict:
    """Gom theo (thị trường, loại thay đổi, chỉ số): lặp lại mấy lần, tác động trung vị bao nhiêu.

    Đây là bảng "playbook" — loại thay đổi nào làm nhiều lần vẫn cho tác động cùng chiều.
    Một gói thay đổi có nhiều loại → tính cho từng loại trong gói.
    """
    acc: dict[tuple, dict] = {}
    for s_ in studies:
        for t in s_.get("types", [s_["type"]]):
            for metric, ef in s_["effects"].items():
                if ef["net7_pct"] is None:
                    continue
                key = (s_["market"], t, metric)
                a = acc.setdefault(key, {"nets": [], "n_conf": 0, "n_confounded": 0})
                a["nets"].append(ef["net7_pct"])
                if ef["confidence"] in ("verified", "likely"):
                    a["n_conf"] += 1
                if s_["confounded"]:
                    a["n_confounded"] += 1
    out: dict[str, list] = defaultdict(list)
    for (mk, t, metric), a in acc.items():
        nets = a["nets"]
        if len(nets) < min_n:
            continue
        pos = sum(1 for x in nets if x > 0)
        out[mk].append({
            "type": t, "type_label": EVENT_TYPES.get(t, {}).get("label", t),
            "kind": EVENT_TYPES.get(t, {}).get("kind", "other"), "metric": metric,
            "n": len(nets), "n_signal": a["n_conf"], "n_confounded": a["n_confounded"],
            "median_net7": round(st.median(nets), 1),
            "share_positive": round(pos / len(nets) * 100),
            "p25": round(sorted(nets)[len(nets) // 4], 1),
            "p75": round(sorted(nets)[max(0, len(nets) * 3 // 4 - 1)], 1),
        })
    # xếp: loại có HƯỚNG RÕ (lệch ≥12 điểm so với 50/50) lên trước, rồi theo độ lớn tác động
    for mk in out:
        for r in out[mk]:
            r["directional"] = abs(r["share_positive"] - 50) >= 12 and r["n"] >= 6
        out[mk].sort(key=lambda x: (x["directional"], abs(x["median_net7"]), x["n_signal"]), reverse=True)
    return dict(out)


def regrade_with_patterns(studies: list[dict], pat: dict, min_n: int = 5,
                          consistency: float = 60.0) -> tuple[int, int]:
    """Hạ 🟢 xuống 🟡 nếu loại thay đổi đó KHÔNG có hướng rõ ràng.

    Lý do: bản cập nhật thường xuyên có trung vị tác động ≈0% và ~50% số lần dương —
    tức là "app vừa ra bản mới" tự nó không đẩy chỉ số. Một cú nhích ≥10% ở một lần
    riêng lẻ trong tình huống đó là nhiễu, không phải bằng chứng. Chỉ giữ 🟢 khi cùng
    loại thay đổi × cùng chỉ số có hướng nhất quán (≥60% số lần cùng dấu) trên ≥5 lần đo.
    """
    idx: dict[tuple, dict] = {}
    for mk, rows in pat.items():
        for r in rows:
            idx[(mk, r["type"], r["metric"])] = r
    kept = demoted = 0
    for s_ in studies:
        for metric, ef in s_["effects"].items():
            if ef["confidence"] != "verified":
                continue
            best = None
            for t in s_.get("types", [s_["type"]]):
                r = idx.get((s_["market"], t, metric))
                if not r or r["n"] < min_n:
                    continue
                share = r["share_positive"] if ef["net7_pct"] > 0 else 100 - r["share_positive"]
                if best is None or share > best[0]:
                    best = (share, r)
            if best and best[0] >= consistency:
                ef["pattern_share"] = best[0]
                ef["pattern_n"] = best[1]["n"]
                kept += 1
            else:
                ef["confidence"] = "likely"
                ef["demoted_reason"] = ("loại thay đổi này không có hướng rõ ràng khi lặp lại"
                                        if best else "chưa đủ số lần đo cùng loại để xác nhận hướng")
                demoted += 1
    return kept, demoted


def seasonality(monthly: dict) -> dict:
    """Chỉ số mùa vụ bằng tỷ-lệ-trên-trung-bình-động 12 tháng (ratio-to-moving-average).

    Không lấy trực tiếp giá trị tháng chia trung bình cả kỳ — làm vậy thì app đang đi xuống
    sẽ khiến các tháng cuối kỳ trông như "mùa thấp" (lẫn xu hướng vào mùa vụ). Chia cho
    trung bình động 12 tháng quanh chính tháng đó thì xu hướng bị triệt, còn lại phần mùa.
    """
    out: dict = {}
    for mk in monthly:
        per_metric: dict[str, dict[int, list[float]]] = defaultdict(lambda: defaultdict(list))
        for app in monthly[mk]:
            for metric in ("units_sum", "dau_avg"):
                ser = {k: v for k, v in monthly[mk][app].get(metric, {}).items() if v}
                months = sorted(ser)
                if len(months) < 18:          # cần ≥18 tháng mới tách được mùa khỏi xu hướng
                    continue
                for i, mo in enumerate(months):
                    lo, hi = i - 6, i + 6
                    if lo < 0 or hi >= len(months):
                        continue
                    window = [ser[months[j]] for j in range(lo, hi + 1)]
                    ma = st.fmean(window)
                    if ma <= 0:
                        continue
                    try:
                        m_idx = int(mo[5:7])
                    except ValueError:
                        continue
                    per_metric[metric][m_idx].append(ser[mo] / ma * 100)
        res = {}
        for metric, d in per_metric.items():
            vals = {m: round(st.median(v), 1) for m, v in sorted(d.items()) if len(v) >= 3}
            # chuẩn hoá lại để trung bình 12 tháng = 100
            if vals:
                mean = st.fmean(vals.values())
                if mean > 0:
                    vals = {m: round(v / mean * 100, 1) for m, v in vals.items()}
            res[metric] = vals
            res[metric + "_n"] = {m: len(v) for m, v in sorted(d.items())}
        out[mk] = res
    return out


# ---------------------------------------------------------------- tổng hợp


def summarize_market(mk: str, daily: dict, monthly: dict, studies: list[dict]) -> dict:
    apps = sorted(monthly.get(mk, {}))
    totals = {}
    for app in apps:
        m = monthly[mk][app]
        dl = sum(v for v in m.get("units_sum", {}).values())
        rev = sum(v for v in m.get("revenue_sum", {}).values())
        dau_ser = m.get("dau_avg", {})
        dau_last = None
        if dau_ser:
            last_mo = sorted(dau_ser)[-1]
            dau_last = dau_ser[last_mo]
        ret = {f"d{d}": (st.fmean([v for v in m.get(f"ret_d{d}", {}).values() if v is not None])
                         if m.get(f"ret_d{d}") else None) for d in (1, 7, 30)}
        usage = {k: (st.fmean([v for v in m.get(k, {}).values() if v is not None]) if m.get(k) else None)
                 for k in ("time_spent_avg", "session_duration_avg", "session_count_avg")}
        org = sum(m.get("organic_abs", {}).values())
        paid = sum(m.get("paid_abs", {}).values()) + sum(m.get("paid_search_abs", {}).values())
        brw = sum(m.get("browser_abs", {}).values())
        tot_ch = org + paid + brw
        mau_ser = m.get("mau", {})
        mau_last = mau_ser[sorted(mau_ser)[-1]] if mau_ser else None
        totals[app] = {
            "tier": APP_BOOK.get(app, {}).get("tier", "?"),
            "mau_last_month": round(mau_last) if mau_last else None,
            "downloads": round(dl), "revenue_usd": round(rev / 100, 0) if rev else 0,
            "dau_last_month": round(dau_last) if dau_last else None,
            "retention": {k: (round(v * 100, 1) if v is not None else None) for k, v in ret.items()},
            "usage_min": {
                "per_day": round(usage["time_spent_avg"] / 60, 1) if usage["time_spent_avg"] else None,
                "per_session": round(usage["session_duration_avg"] / 60, 1) if usage["session_duration_avg"] else None,
                "sessions_per_day": round(usage["session_count_avg"], 2) if usage["session_count_avg"] else None,
            },
            "channel_mix_pct": ({
                "organic": round(org / tot_ch * 100, 1),
                "paid": round(paid / tot_ch * 100, 1),
                "browser": round(brw / tot_ch * 100, 1),
            } if tot_ch else None),
            "install_base_last": (round(sorted(monthly[mk][app].get("install_base", {}).items())[-1][1])
                                  if monthly[mk][app].get("install_base") else None),
            "open_rate_avg": (round(st.fmean([v for v in monthly[mk][app]["open_rate"].values() if v]) * 100, 2)
                              if monthly[mk][app].get("open_rate") else None),
        }
    ev = [s for s in studies if s["market"] == mk]
    return {"apps": totals, "n_events": len(ev)}


def weekly_from_daily(daily: dict,
                      metrics: tuple[str, ...] = ("units", "dau", "revenue",
                                                  "time_spent", "session_duration", "session_count")) -> dict:
    """Gom chuỗi ngày thành tuần (mốc = thứ Hai) để nhúng vào artifact mà không nặng."""
    out: dict = defaultdict(lambda: defaultdict(lambda: defaultdict(dict)))
    for mk in daily:
        for app in daily[mk]:
            for m in metrics:
                bucket: dict[str, list[float]] = defaultdict(list)
                for d, v in daily[mk][app].get(m, {}).items():
                    dd = date.fromisoformat(d)
                    wk = (dd - timedelta(days=dd.weekday())).isoformat()
                    bucket[wk].append(v)
                for wk, vals in sorted(bucket.items()):
                    # units/revenue: tổng tuần; dau: trung bình tuần
                    out[mk][app][m][wk] = (round(sum(vals), 1) if m in ("units", "revenue")
                                           else round(st.fmean(vals), 2))
    return out


def build_artifact_payload(bundle: dict, weekly: dict) -> dict:
    """Payload nhẹ cho trang artifact: monthly + weekly + events + spikes + tổng hợp."""
    keep_monthly = ("units_sum", "revenue_sum", "dau_avg", "mau", "time_spent_avg",
                    "session_duration_avg", "session_count_avg", "ret_d1", "ret_d7", "ret_d30",
                    "organic_abs", "organic_browse_abs", "organic_search_abs", "paid_abs",
                    "paid_search_abs", "browser_abs", "install_base", "open_rate", "impression_share")
    def rnd(m_: str, v):
        if v is None:
            return None
        if m_ in ("ret_d1", "ret_d7", "ret_d30", "open_rate", "install_penetration",
                  "usage_penetration", "impression_share"):
            return round(v, 5)
        return round(v, 1) if abs(v) < 100 else round(v)

    monthly = {mk: {app: {m: {k: rnd(m, v) for k, v in ser.items()}
                          for m, ser in metrics.items() if m in keep_monthly}
                    for app, metrics in apps.items()}
               for mk, apps in bundle["monthly"].items()}
    def slim_effects(effects: dict) -> dict:
        """Giữ tối đa 5 chỉ số mạnh nhất mỗi gói; bỏ field rỗng; làm gọn số."""
        items = []
        for m_, f in effects.items():
            if f.get("net7_pct") is None:
                continue
            rank = abs(f["net7_pct"]) + (1000 if f["confidence"] == "verified"
                                         else 500 if f["confidence"] == "likely" else 0)
            items.append((rank, m_, f))
        items.sort(reverse=True)
        out_: dict = {}
        for _, m_, f in items[:5]:
            g = {k: v for k, v in f.items() if v is not None}
            out_[m_] = g
        return out_

    ev = []
    for e in bundle["events"]:
        best = None
        for m, ef in e["effects"].items():
            if ef["net7_pct"] is None:
                continue
            score = abs(ef["net7_pct"]) + (100 if ef["confidence"] == "verified" else 50 if ef["confidence"] == "likely" else 0)
            if best is None or score > best[0]:
                best = (score, m)
        ev.append({
            "date": e["date"], "date_end": e.get("date_end"), "app": e["app"], "market": e["market"],
            "type": e["type"], "types": e.get("types", [e["type"]]), "n_changes": e.get("n_changes", 1),
            "type_label": e["type_label"], "kind": e["kind"], "os": e["os"],
            "summary": e["summary"][:170],
            "confounded": e["confounded"], "headline_metric": best[1] if best else None,
            "effects": slim_effects(e["effects"]),
        })
    # trim: mỗi thị trường giữ tối đa TOP_EVENTS gói theo |tác động thuần| lớn nhất,
    # nhưng LUÔN giữ mọi gói có tín hiệu (verified/likely) — và ghi rõ đã bỏ bao nhiêu.
    TOP_EVENTS = 260
    kept: list[dict] = []
    dropped: dict[str, int] = defaultdict(int)
    by_mk: dict[str, list[dict]] = defaultdict(list)
    for e in ev:
        by_mk[e["market"]].append(e)
    for mk, lst in by_mk.items():
        def score(x: dict) -> float:
            best = 0.0
            for m_, f in (x.get("effects") or {}).items():
                if f.get("net7_pct") is None:
                    continue
                bonus = 1000 if f["confidence"] == "verified" else 500 if f["confidence"] == "likely" else 0
                best = max(best, abs(f["net7_pct"]) + bonus)
            return best
        lst.sort(key=score, reverse=True)
        kept.extend(lst[:TOP_EVENTS])
        dropped[mk] = max(0, len(lst) - TOP_EVENTS)
    ev = sorted(kept, key=lambda x: (x["market"], x["date"]))

    return {
        "meta": {**bundle["meta"], "events_dropped": dict(dropped),
                 "events_total": sum(len(v) for v in by_mk.values())},
        "monthly": monthly,
        "weekly": {mk: {app: dict(m) for app, m in apps.items()} for mk, apps in weekly.items()},
        "events": ev,
        "spikes": bundle["spikes"],
        "seasonality": bundle["seasonality"],
        "patterns": bundle.get("patterns", {}),
        "creatives": bundle.get("creatives", {}),
        "overlap": bundle.get("overlap", {}),
        "per_market": bundle["per_market"],
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Tính số cho báo cáo phân tích đối thủ.")
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus; xem config/projects.json). Tương đương biến môi trường PROJECT_CODE.")
    ap.add_argument("--start", default="2023-01-01")
    ap.add_argument("--end", default=date.today().isoformat())
    ap.add_argument("--out", default="scratchpad/competitor_bundle.json")
    ap.add_argument("--min-effect", type=float, default=10.0)
    a = ap.parse_args()

    print("[đọc] " + ", ".join(str(d.relative_to(REPO)) for d in DATA_DIRS))
    daily, monthly, meta = build_series(a.start, a.end)
    print(f"[chuỗi] {len(meta['apps'])} app × {len(meta['markets'])} thị trường "
          f"| {meta['rows_daily']} dòng daily, {meta['rows_monthly']} dòng monthly")

    raw_events = load_events(a.start, a.end)
    events = cluster_events(raw_events)
    print(f"[sự kiện] {len(raw_events)} thay đổi store → {len(events)} gói thay đổi "
          f"(gộp các thay đổi cách nhau ≤5 ngày của cùng app)")
    studies = event_study(daily, events, a.min_effect, monthly)
    promote_repeats(studies, a.min_effect)
    n_ver = sum(1 for s in studies for ef in s["effects"].values() if ef["confidence"] == "verified")
    n_lik = sum(1 for s in studies for ef in s["effects"].values() if ef["confidence"] == "likely")
    print(f"[event study] {len(studies)} sự kiện đo được | 🟢 {n_ver} | 🟡 {n_lik}")

    spikes: dict = defaultdict(lambda: defaultdict(dict))
    n_sp = 0
    for mk in daily:
        for app in daily[mk]:
            for metric in ("units", "dau", "revenue"):
                eps = detect_spikes(daily[mk][app].get(metric, {}),
                                    min_abs=SPIKE_FLOOR.get(metric, 15.0))
                if eps:
                    spikes[mk][app][metric] = eps
                    n_sp += len(eps)
    print(f"[đột biến] {n_sp} episode")

    pat = patterns(studies)
    kept, demoted = regrade_with_patterns(studies, pat)
    print(f"[playbook] " + " · ".join(f"{mk}: {len(v)} cặp" for mk, v in sorted(pat.items())))
    print(f"[siết 🟢] giữ {kept}, hạ xuống 🟡 {demoted} "
          f"(vì loại thay đổi đó lặp lại mà không có hướng rõ ràng)")
    ovl = overlap_summary()
    if ovl:
        print("[overlap] " + " · ".join(f"{mk}: {len(v)} app" for mk, v in sorted(ovl.items())))
    crea = creatives_summary(a.start, a.end)
    if crea:
        print("[creative] " + " · ".join(f"{k}: {v['n_groups']} nhóm" for k, v in list(crea.items())[:6]))
    seas = seasonality(monthly)
    per_market = {mk: summarize_market(mk, daily, monthly, studies) for mk in MARKETS if mk in monthly}

    def ser_out(d: dict) -> dict:
        return {mk: {app: {m: dict(sorted(v.items())) for m, v in metrics.items()}
                     for app, metrics in apps.items()} for mk, apps in d.items()}

    bundle = {
        "meta": {
            "generated_from": "Sensor Tower (ước lượng)",
            "period": {"start": a.start, "end": a.end},
            "apps": meta["apps"], "markets": meta["markets"],
            "app_book": APP_BOOK, "season_notes": SEASON_NOTES,
            "event_types": EVENT_TYPES,
            "notes": [
                "Số Sensor Tower là ƯỚC LƯỢNG, dùng để so tương đối trong cùng kỳ.",
                "revenue quy đổi từ cent USD sang USD ở phần tổng hợp.",
                "time_spent/session_duration gốc là giây, đã đổi sang phút ở phần tổng hợp.",
                "Retention gộp iOS+Android bằng trung bình khi có cả hai.",
            ],
        },
        "monthly": ser_out(monthly),
        "daily": ser_out(daily),
        "spikes": {mk: {app: v for app, v in apps.items()} for mk, apps in spikes.items()},
        "events": studies,
        "seasonality": seas,
        "patterns": pat,
        "creatives": crea,
        "overlap": ovl,
        "per_market": per_market,
    }

    out = REPO / a.out
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(bundle, ensure_ascii=False), encoding="utf-8")
    size = out.stat().st_size / 1024 / 1024
    print(f"[xuất] {out.relative_to(REPO)} ({size:.1f} MB)")

    # bản gọn (bỏ chuỗi daily) để agent phân tích đọc
    slim = {k: v for k, v in bundle.items() if k != "daily"}
    slim_path = out.with_name(out.stem + "_slim.json")
    slim_path.write_text(json.dumps(slim, ensure_ascii=False), encoding="utf-8")
    print(f"[xuất] {slim_path.relative_to(REPO)} ({slim_path.stat().st_size / 1024:.0f} KB)")

    # payload cho artifact (monthly + weekly, không có daily)
    weekly = weekly_from_daily(daily)
    art = build_artifact_payload(bundle, weekly)
    art_path = out.with_name("competitor_artifact.json")
    art_path.write_text(json.dumps(art, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"[xuất] {art_path.relative_to(REPO)} ({art_path.stat().st_size / 1024:.0f} KB)")

    # tách theo thị trường cho agent phân tích từng thị trường
    for mk in bundle["per_market"]:
        one = {
            "meta": bundle["meta"], "market": mk,
            "monthly": art["monthly"].get(mk, {}),
            "events": [e for e in art["events"] if e["market"] == mk],
            "spikes": bundle["spikes"].get(mk, {}),
            "seasonality": bundle["seasonality"].get(mk, {}),
            "patterns": bundle.get("patterns", {}).get(mk, []),
            "creatives_all_markets": bundle.get("creatives", {}),
            "overlap": bundle.get("overlap", {}).get(mk, {}),
            "summary": bundle["per_market"][mk],
        }
        pth = out.parent / f"competitor_{mk}.json"
        pth.write_text(json.dumps(one, ensure_ascii=False), encoding="utf-8")
        print(f"[xuất] {pth.relative_to(REPO)} ({pth.stat().st_size / 1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
