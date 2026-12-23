#!/usr/bin/env python3
"""Tầng SỐ của tab ASO trong báo cáo tuần — mỗi lát = 1 sản phẩm x 1 store x 1 thị trường.

CẤU TRÚC KHOÁ CỨNG (đừng sửa để phục vụ một tuần cụ thể — nội dung tuần nằm ở week-notes):
  - phễu 3 tầng: lượt hiển thị -> lượt xem trang -> lượt tải, cho cả 3 kỳ cur/pop/yoy
  - tách theo NGUỒN lưu lượng của từng store (App Store 4 nguồn, Play 2 nguồn)
  - chuỗi 8 tuần: tổng + từng nguồn (store nào có bảng chéo nguồn x thị trường)
  - nhịp mùa vụ đo bằng CHÍNH lát đó năm trước (tuần liền trước -> tuần cùng kỳ)
  - số ngày có dữ liệu của từng kỳ (để biết chuỗi bị cắt hay không)

Chạy:
    python scripts/ua_weekly/build_aso.py --week 2026-W28
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import re
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import product  # noqa: E402
from common import ASO_DIR as ASO
from common import (REPORT_DIR, main_product, market_of, market_pool_meta, markets,
                    name_order, product_codes, product_names, resolve_market_pool,
                    trend_days, utf8_stdout, vn_num)
import manifest
from notes import load as load_notes
from period import TREND_WEEKS, Period
from period import iso_week as iso
from period import week_start as wk_start

utf8_stdout()

IOS_SRC = ["StoreSearch", "Browse", "AppReferrer", "WebReferrer"]
ADR_SRC = ["Search", "Explore", "AdsReferrals", "OtherSrc"]
# Tên nguồn trong kho báo cáo hàng loạt của Google -> khoá dùng trong báo cáo.
ADR_SRC_GCS = {
    "Google Play search": "Search",
    "Google Play explore": "Explore",
    "Ads and referrals": "AdsReferrals",
    "Other": "OtherSrc",
}
VN_MONTH = {f"thg {i}": i for i in range(1, 13)}


def vn_date(s):
    m = re.match(r"(\d+)\s+(thg \d+),\s*(\d{4})", (s or "").strip())
    return date(int(m.group(3)), VN_MONTH[m.group(2)], int(m.group(1))) if m else None


FLOOR_NOTE = ("Google chỉ ghi nhận một thị trường trong ngày khi thị trường đó đạt tối thiểu "
              "50 lượt xem trang; ngày nào thấp hơn bị dồn vào nhóm “Khác”. Vì vậy thị trường nhỏ "
              "có thể trông như mất 99% dù thực tế chỉ tụt xuống dưới ngưỡng.")


def state_override(nt, prod, plat, mkt):
    """Lát bị chặn vì lý do NGOÀI dữ liệu — khai trong week-notes.slice_states."""
    st = nt.get("slice_states") or {}
    for a in (prod, "*"):
        for b in (plat, "*"):
            for c in (mkt, "*"):
                hit = st.get(f"{a}|{b}|{c}")
                if hit:
                    return dict(hit)
    return None


def blank():
    return {"impr": 0.0, "ppv": 0.0, "inst": 0.0}


def bump(store, key, **kw):
    c = store.setdefault(key, blank())
    for k, v in kw.items():
        c[k] += v


# ── iOS: cube ngày × thị trường × nguồn × chỉ số ───────────────────────────
def ios_daily(code=None, rec=None):
    """Số iOS của MỘT sản phẩm. `code=None` = sản phẩm đang focus.

    Bắt buộc nhận `code`: đọc một thư mục rồi dùng cho mọi sản phẩm nghĩa là app nào
    cũng hiện số của app chính — sai kiểu này không crash và trông hoàn toàn hợp lý
    trên báo cáo (đã xảy ra: 5 sản phẩm cùng ra một dãy số iOS).

    Thứ tự gộp lấy từ TÊN file (`common.name_order`), KHÔNG từ giờ sửa file: một thư
    mục có tới 8 bản xuất chồng cửa sổ nhau cho cùng một chỉ số, và `git pull` đặt lại
    giờ sửa nên máy khác gộp ra số khác. Xem `common.name_window`.
    """
    folder = product.raw_dir("UA", "ASO", "App Store Connect", code=code)
    out = defaultdict(dict)  # (metric, src) -> {date: {mkt: val}}
    for metric in ("Impression", "ProductPageView", "Install"):
        for src in IOS_SRC:
            for p in name_order(glob.glob(str(folder / metric / f"{metric}_iOS_{src}_api*.csv"))):
                n, lo, hi = 0, None, None
                with open(p, encoding="utf-8-sig") as fh:
                    rd = csv.DictReader(fh)
                    cols = [c for c in (rd.fieldnames or []) if c and c != "Date"]
                    for row in rd:
                        d = (row.get("Date") or "").strip()
                        if not re.match(r"\d{4}-\d{2}-\d{2}", d):
                            continue
                        n += 1
                        lo = d if lo is None else min(lo, d)
                        hi = d if hi is None else max(hi, d)
                        cell = out[(metric, src)].setdefault(d, {})
                        for c in cols:
                            raw = row[c]
                            # Ô TRỐNG = "bản xuất này KHÔNG đo ngày đó" (App Store Connect chỉ
                            # giữ ~7 tháng trong bản ONGOING). Ghi 0 vào đây là xoá số thật của
                            # bản xuất khác trong cùng thư mục — đo 23/08/2026: nửa 2025 của
                            # phễu iOS bị về 0 nên so cùng kỳ đọc thành +302%.
                            if raw is None or str(raw).strip() == "":
                                continue
                            try:
                                cell[c.strip()] = float(raw)
                            except (TypeError, ValueError):
                                pass
                if rec:
                    rec.add(p, "asc", rows=n, dmin=lo, dmax=hi, product=code or main_product())
    return out


# ── Android: bản xuất giao diện theo nguồn (toàn thị trường) ───────────────
def adr_source_daily(rec=None):
    out = defaultdict(dict)
    for tag in ADR_SRC:
        for p in name_order(glob.glob(str(ASO / "Play Console/TrafficType"
                                          / f"PPV+Install_Adr_{tag}_Daily_*.csv"))):
            n, lo, hi = 0, None, None
            with open(p, encoding="utf-8-sig") as fh:
                for row in csv.reader(fh):
                    d = vn_date(row[0] if row else "")
                    if not d or len(row) < 3:
                        continue
                    n += 1
                    ds = d.isoformat()
                    lo = ds if lo is None else min(lo, ds)
                    hi = ds if hi is None else max(hi, ds)
                    out[tag][ds] = (vn_num(row[1]), vn_num(row[2]),
                                    row[7].strip() if len(row) > 7 else "")
            if rec:
                rec.add(p, "play_ui", rows=n, dmin=lo, dmax=hi, product=main_product())
    return out


# ── Android: kho báo cáo hàng loạt, tách theo NGUỒN (toàn thị trường, theo app) ──
def adr_source_gcs(folder: Path, rec=None, code=None):
    """{nguồn: {ngày: (lượt xem trang, lượt tải)}} — của CHÍNH app đang xét.

    Vì sao không dùng bản xuất giao diện: bản đó phải bấm tay từng app nên chỉ có app
    chính và thường trễ vài tuần (bản đang có dừng ở 31/07/2026, tức tuần báo cáo bị
    trống nguồn). Kho báo cáo hàng loạt có sẵn cho MỌI app và cập nhật cùng nhịp với
    bảng theo thị trường. Đánh đổi: kho này không có bảng chéo nguồn × thị trường,
    nên phần tách nguồn của Android vẫn là số TOÀN THỊ TRƯỜNG (sources_scope=global).
    """
    out = defaultdict(dict)
    acc = defaultdict(lambda: [0.0, 0.0])
    for p in name_order(glob.glob(str(folder / "PlayGCS_StorePerf_byTrafficSource_Daily_*.csv"))):
        n, lo, hi = 0, None, None
        with open(p, encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                key = ADR_SRC_GCS.get((r.get("Traffic source") or "").strip())
                if not key:
                    continue
                d = (r.get("Date") or "")[:10]
                if not re.match(r"\d{4}-\d{2}-\d{2}", d):
                    continue
                n += 1
                lo = d if lo is None else min(lo, d)
                hi = d if hi is None else max(hi, d)
                cell = acc[(key, d)]
                cell[0] += float(r.get("Store listing visitors") or 0)
                cell[1] += float(r.get("Store listing acquisitions") or 0)
        if rec:
            rec.add(p, "play_gcs_src", rows=n, dmin=lo, dmax=hi, product=code or main_product())
    for (key, d), (vis, acq) in acc.items():
        out[key][d] = (vis, acq)
    return out


# ── Android: bản xuất tự động theo thị trường (mọi nguồn) ──────────────────
def adr_country_daily(folder: Path, rec=None, code=None):
    out = defaultdict(lambda: defaultdict(lambda: [0.0, 0.0]))
    for p in name_order(glob.glob(str(folder / "PlayGCS_StorePerf_byCountry_Daily_*.csv"))):
        n, lo, hi = 0, None, None
        with open(p, encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                cell = out[r["Date"]][r["Country / region"].strip()]
                cell[0] += float(r["Store listing visitors"] or 0)
                cell[1] += float(r["Store listing acquisitions"] or 0)
                n += 1
                d = r["Date"]
                lo = d if lo is None else min(lo, d)
                hi = d if hi is None else max(hi, d)
        if rec:
            rec.add(p, "play_gcs", rows=n, dmin=lo, dmax=hi, product=code or main_product())
    return out


def build(P, nt, rec=None):
    resolve_market_pool(P)
    CUR, POP, YOY = P.cur, P.pop, P.yoy
    MAIN = main_product()
    PRODUCTS = product_names()
    IOS_MKT = markets()
    # nhịp mùa vụ năm trước: tuần liền trước kỳ cùng-kỳ -> chính kỳ cùng-kỳ
    YOY_PREV = (YOY[0] - timedelta(days=7), YOY[0] - timedelta(days=1))

    def per_of(d):
        return P.of(d)

    def per_yoy_of(d):
        if YOY_PREV[0] <= d <= YOY_PREV[1]:
            return "prev"
        if YOY[0] <= d <= YOY[1]:
            return "same"
        return None

    ios_by_prod = {}
    for code in product_codes():
        series = ios_daily(code, rec=rec)
        if series:
            ios_by_prod[code] = series
    asrc = adr_source_daily(rec=rec)   # bản xuất giao diện: chỉ để lấy GHI CHÚ PHÁT HÀNH
    asrc_gcs = {}                      # kho báo cáo hàng loạt: tách nguồn, theo từng app
    actry = {}
    for code in product_codes():
        # Bố cục đa sản phẩm: mỗi sản phẩm có cây dữ liệu riêng products/<MÃ>/.
        # Bản cũ để app thứ hai trong thư mục con của app thứ nhất — giữ làm bản rớt về.
        folder = product.raw_dir("UA", "ASO", "Play Console", "GCS", code=code)
        if not folder.exists():
            folder = ASO / "Play Console/GCS" if code == MAIN else ASO / "Play Console/GCS" / code
        if folder.exists():
            actry[code] = adr_country_daily(folder, rec=rec, code=code)
            asrc_gcs[code] = adr_source_gcs(folder, rec=rec, code=code)

    trend_from = P.trend_from
    mkey = {"Impression": "impr", "ProductPageView": "ppv", "Install": "inst"}

    # ---- iOS: funnel + sources + trend theo từng thị trường
    ios_fun = {}      # (mkt, per) -> cell
    ios_s25 = {}      # (mkt, w27|w28) -> cell
    ios_d25 = {}      # (mkt, w27|w28) -> set ngày có số
    ios_src = {}      # (mkt, src, per) -> cell
    ios_trend = {}    # (mkt, week) -> cell
    ios_trend_src = {}  # (mkt, src, week) -> cell
    ios_days = {}     # (mkt, per) -> set ngày có số
    for prod, series_all in ios_by_prod.items():
        for (metric, src), series in series_all.items():
            f = mkey[metric]
            for ds, per_mkt in series.items():
                d = date.fromisoformat(ds)
                p = per_of(d)
                for mkt, val in per_mkt.items():
                    if mkt not in IOS_MKT:
                        continue
                    if p:
                        bump(ios_fun, (prod, mkt, p), **{f: val})
                        bump(ios_src, (prod, mkt, src, p), **{f: val})
                        ios_days.setdefault((prod, mkt, p), set()).add(ds)
                    q = per_yoy_of(d)
                    if q:
                        bump(ios_s25, (prod, mkt, q), **{f: val})
                        ios_d25.setdefault((prod, mkt, q), set()).add(ds)
                    if trend_from <= d <= CUR[1]:
                        bump(ios_trend, (prod, mkt, iso(d)), **{f: val})
                        bump(ios_trend_src, (prod, mkt, src, iso(d)), **{f: val})

    # ---- Android: nguồn (toàn thị trường) + thị trường (mọi nguồn) + trend
    adr_src_agg, adr_src_trend = {}, {}
    releases = []
    rel_trend = {}    # ngày -> {ghi chú phát hành} trong cửa sổ 8 tuần
    # Ghi chú phát hành chỉ có trong bản xuất giao diện (kho hàng loạt không mang cột này).
    for src, series in asrc.items():
        for ds, (vis, acq, note) in series.items():
            d = date.fromisoformat(ds)
            if note and (POP[0] <= d <= CUR[1]):
                releases.append((ds, note))
            if note and trend_from <= d <= CUR[1]:
                rel_trend.setdefault(ds, set()).add(note.strip())
    # Tách nguồn: lấy từ kho báo cáo hàng loạt, RIÊNG cho từng app.
    for prod, series_all in asrc_gcs.items():
        for src, series in series_all.items():
            for ds, (vis, acq) in series.items():
                d = date.fromisoformat(ds)
                p = per_of(d)
                if p:
                    bump(adr_src_agg, (prod, src, p), ppv=vis, inst=acq)
                if trend_from <= d <= CUR[1]:
                    bump(adr_src_trend, (prod, src, iso(d)), ppv=vis, inst=acq)

    adr_fun, adr_trend, adr_s25, adr_d25 = {}, {}, {}, {}
    adr_days = {}     # (prod, mkt, per) -> set ngày Google có ghi nhận thị trường này
    for prod, series in actry.items():
        for ds, per_mkt in series.items():
            d = date.fromisoformat(ds)
            p = per_of(d)
            for raw_mkt, (vis, acq) in per_mkt.items():
                # Bản xuất Play đã tự gộp nước nhỏ vào "Other"/"ZZ", nhưng phần còn lại
                # vẫn là mã nước thật — nếu để nguyên thì tab ASO có lát mà tab Overview
                # và Paid không có, và không lát nào ghép được với nhau. Dồn theo CÙNG
                # danh sách thị trường của kỳ để ba tab nói cùng một bộ lát.
                mkt = market_of(raw_mkt)
                if p:
                    bump(adr_fun, (prod, mkt, p), ppv=vis, inst=acq)
                    adr_days.setdefault((prod, mkt, p), set()).add(ds)
                q = per_yoy_of(d)
                if q:
                    bump(adr_s25, (prod, mkt, q), ppv=vis, inst=acq)
                    adr_d25.setdefault((prod, mkt, q), set()).add(ds)
                if trend_from <= d <= CUR[1]:
                    bump(adr_trend, (prod, mkt, iso(d)), ppv=vis, inst=acq)

    weeks = sorted({w for (_, _, w) in ios_trend} | {w for (_, _, w) in adr_trend})[-TREND_WEEKS:]

    def cell(store, key):
        return store.get(key, blank())

    def seas_of(prev, same, d_prev=0, d_same=0):
        """Nhịp "tuần liền trước -> tuần cùng kỳ" của CHÍNH lát đó, năm trước.

        days = số ngày có số; đủ 7/7 cả hai tuần mới được dùng làm mốc khử mùa vụ.
        """
        if not prev["inst"] or not same["inst"]:
            return None
        return {"prev": round(prev["inst"], 1), "same": round(same["inst"], 1),
                "pct": round((same["inst"] - prev["inst"]) / prev["inst"] * 100, 1),
                "days_prev": d_prev, "days_same": d_same}

    slices = {}

    # iOS slices
    for prod in product_codes():
        for mkt in IOS_MKT:
            k = f"{prod}|iOS|{mkt}"
            forced = state_override(nt, prod, "iOS", mkt)
            if forced:
                slices[k] = forced
                continue
            fun = {p: cell(ios_fun, (prod, mkt, p)) for p in ("cur", "pop", "yoy")}
            if not fun["cur"]["inst"] and not fun["cur"]["ppv"]:
                slices[k] = {"state": "nodata", "note": "Không có số cho lát này."}
                continue
            slices[k] = {
                "state": "ok",
                "scope": "organic",
                "funnel": fun,
                "has_impr": True,
                "floor_note": FLOOR_NOTE,
            "sources": [{"source": s, **{p: cell(ios_src, (prod, mkt, s, p)) for p in ("cur", "pop", "yoy")}}
                            for s in IOS_SRC],
                "sources_scope": "country",
                "trend": [{"w": w, **cell(ios_trend, (prod, mkt, w)),
                           "s": {sr: cell(ios_trend_src, (prod, mkt, sr, w)) for sr in IOS_SRC}} for w in weeks],
                "seasonal": seas_of(cell(ios_s25, (prod, mkt, "prev")), cell(ios_s25, (prod, mkt, "same")),
                                    len(ios_d25.get((prod, mkt, "prev"), ())), len(ios_d25.get((prod, mkt, "same"), ()))),
                "days": {p: len(ios_days.get((prod, mkt, p), ())) for p in ("cur", "pop", "yoy")},
                "quality": "ok",
            }

    # Android slices
    for prod in product_codes():
        mkts = sorted({m for (p, m, _) in adr_fun if p == prod})
        for mkt in mkts:
            k = f"{prod}|Android|{mkt}"
            forced = state_override(nt, prod, "Android", mkt)
            if forced:
                slices[k] = forced
                continue
            fun = {p: cell(adr_fun, (prod, mkt, p)) for p in ("cur", "pop", "yoy")}
            if not fun["cur"]["ppv"] and not fun["cur"]["inst"]:
                continue
            src = None
            if any(k[0] == prod for k in adr_src_agg):
                src = [{"source": s, **{p: cell(adr_src_agg, (prod, s, p)) for p in ("cur", "pop", "yoy")}}
                       for s in ADR_SRC]
            slices[k] = {
                "state": "ok",
                "scope": "alltraffic",
                "funnel": fun,
                "has_impr": False,
                "sources": src,
                "sources_scope": "global" if src else None,
                # Tỷ trọng của CHÍNH lát này trong rổ mà bảng nguồn đang mô tả. Bảng nguồn
                # Android là số TOÀN THỊ TRƯỜNG (Play không cấp bảng chéo thị trường ×
                # nguồn), nên nếu không nói tỷ trọng thì một câu "phần dịch lớn nhất là X"
                # sinh ra ở mức toàn cầu sẽ được đọc như nguyên nhân của thị trường đang
                # xem — kể cả khi hai bên ngược chiều nhau. Đo trên kỳ 01–07/08/2026:
                # trung vị tỷ trọng chỉ 6,4%, có lát 0,1%.
                "src_pool_share": (
                    round((fun["cur"]["inst"] or 0.0)
                          / sum((x["cur"].get("inst") or 0.0) for x in src) * 100, 1)
                    if src and sum((x["cur"].get("inst") or 0.0) for x in src) else None),
                "trend": [{"w": w, **cell(adr_trend, (prod, mkt, w))} for w in weeks],
                "trend_src_note": "Bản xuất của Google không có bảng chéo nguồn × thị trường, nên chuỗi tuần của lát Android chỉ có đường tổng.",
                "seasonal": seas_of(cell(adr_s25, (prod, mkt, "prev")), cell(adr_s25, (prod, mkt, "same")),
                                    len(adr_d25.get((prod, mkt, "prev"), ())), len(adr_d25.get((prod, mkt, "same"), ()))),
                "days": {p: len(adr_days.get((prod, mkt, p), ())) for p in ("cur", "pop", "yoy")},
                "quality": ("bucket" if mkt in ("Other", "ZZ")
                            else ("truncated" if min(len(adr_days.get((prod, mkt, p), ())) for p in ("cur", "pop")) < 7
                                  or len(adr_days.get((prod, mkt, "yoy"), ())) not in (0, 7)
                                  else "ok")),
                "note": None if src else "Bản xuất của Google dồn hết lưu lượng của app này vào nhóm “Khác” (app còn nhỏ) nên tuần này không tách được theo nguồn.",
            }

    def rel_short(notes):
        """Ghi chú phát hành của Google rất dài — rút thành nhãn ngắn để in lên chart."""
        started, inc, halted, done = {}, {}, set(), set()
        for t in notes:
            for chunk in re.split(r"(?<=\.)\s+", t):
                m = re.search(r"\((\d+\.\d+\.\d+)\)", chunk)
                ver = m.group(1) if m else None
                pct = re.search(r"(\d+)%", chunk)
                low = chunk.lower()
                if not ver:
                    continue
                if "started rollout" in low:
                    started[ver] = pct.group(1) if pct else None
                elif "increased rollout" in low or "updated rollout" in low:
                    cur = inc.get(ver)
                    now = int(pct.group(1)) if pct else 0
                    inc[ver] = max(cur or 0, now)
                elif "halted" in low:
                    halted.add(ver)
                elif "completed" in low or "full rollout" in low:
                    done.add(ver)
        parts = []
        for v_, pc in sorted(started.items()):
            parts.append(f"Mở bản {v_}" + (f" ({pc}%)" if pc else ""))
        for v_, pc in sorted(inc.items()):
            if v_ in started and pc and started[v_]:
                continue
            parts.append(f"Bản {v_} lên {pc}%")
        for v_ in sorted(halted):
            parts.append(f"Dừng bản {v_}")
        for v_ in sorted(done):
            parts.append(f"Bản {v_} phủ 100%")
        return " · ".join(parts) if parts else "Phát hành bản mới"

    rel_out = [{"date": d, "label": rel_short(v), "platform": "Android", "product": MAIN,
                "raw": " ".join(sorted(v))[:300]}
               for d, v in sorted(rel_trend.items())]

    payload = {
        "releases": rel_out,
        "meta": {
            **P.as_meta(),
            "weeks": weeks,
            "products": PRODUCTS,
            "requested_by": nt["requested_by"],
            "analyst": "Claude · ua-aso-specialist",
            "report_date": nt["report_date"],
            "floor_note": FLOOR_NOTE,
            "sources": list((nt.get("sources") or {}).get("aso") or []),
        },
        # Cùng danh sách thị trường với hai file lát kia — cổng kiểm so ba bản, lệch là đỏ.
        "_markets": market_pool_meta(),
        "_trend_days": trend_days(P),
        "slices": slices,
    }
    return payload


def main(argv=None):
    ap = argparse.ArgumentParser(description="Tầng số của tab ASO trong báo cáo tuần UA")
    ap.add_argument("--week", default=None,
                    help="tuần ISO, vd 2026-W28 (mặc định: tuần vừa kết thúc)")
    ap.add_argument("--out", default=None,
                    help="thư mục ghi payload (mặc định Portfolio/Reports/UA/weekly/<tuần>)")
    a = ap.parse_args(argv)
    P = Period.from_iso_week(a.week) if a.week else Period.latest_complete()
    nt = load_notes(P.label)
    rec = manifest.Recorder("build_aso")
    payload = build(P, nt, rec=rec)
    slices = payload["slices"]
    weeks = payload["meta"]["weeks"]
    OUT = Path(a.out) if a.out else (REPORT_DIR / P.label)
    OUT.mkdir(parents=True, exist_ok=True)
    rec.write(OUT)
    # Dấu vết nguồn đi THEO file lát (không chỉ nằm ở data_manifest.json bên cạnh): báo
    # cáo danh mục chỉ đọc ba file lát, nên nó phải cầm được bằng chứng "lát này dựng từ
    # tập file thô nào" ngay trong thứ nó đọc.
    payload[manifest.PROV_KEY] = rec.provenance()
    p = OUT / "aso_slices.json"
    p.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    print("Ghi", p, "|", len(slices), "lát |", len(weeks), "tuần trend")
    ok = [k for k, v in slices.items() if v.get("state") == "ok"]
    print("Lát có số:", len(ok))
    for k in ok[:6]:
        f = slices[k]["funnel"]
        print(f"   {k:22s} inst cur/pop/yoy {f['cur']['inst']:.0f}/{f['pop']['inst']:.0f}/{f['yoy']['inst']:.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
