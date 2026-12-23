#!/usr/bin/env python3
"""Đường đọc DÙNG CHUNG cho chi phí chung cấp THỊ TRƯỜNG của BusMetrics.

Bốn khoản `ME Booking` · `ME Branding` · `ME Tool` · `Lương NS` không gán được xuống nền
tảng. Nguồn Power BI xuất chúng LẶP NGUYÊN GIÁ trên cả ba nền tảng của cùng một thị trường,
nên `parse_busmetrics_v2.py` tách hẳn sang `{PROJECT}_busMetrics_Overhead_{năm}.csv` (hạt
Date × Thị trường) và để cột trong file thị trường × nền tảng TRỐNG.

VÌ SAO PHẢI CÓ MODULE NÀY: sau lượt tách, KHÔNG script phân tích nào đọc file Overhead —
`grep "busMetrics_Overhead" scripts/` chỉ trúng hai bên GHI. Hệ quả đo được: cột
`ME Booking`/`ME Branding` toàn NaN, `pandas.sum()` trả 0, và mọi báo cáo in "0" như thể
"đo được bằng 0". Riêng một sản phẩm đang hoạt động, năm 2025, là 584.835.614 đồng biến mất
im lặng. Đặt đường đọc ở MỘT chỗ để hai công cụ tiêu thụ (`extract_bm_period.py`,
`cost_effectiveness_panel.py`) không tự viết hai bộ đọc rồi trôi khỏi nhau.

LUẬT CỨNG — sai là lệch số, không phải chuyện phong cách:

1. **Chỉ cộng ở tầng THỊ TRƯỜNG (hoặc toàn sản phẩm), KHÔNG rải xuống nền tảng.** Rải xuống
   ba nền tảng là dựng lại đúng lỗi nhân ba mà lượt tách vừa gỡ. Phép khép sổ đo trên đĩa
   (một sản phẩm, 2025): Σ ME tổng nền tảng 3.610.526.131 + Σ Overhead 584.835.614 =
   4.195.361.745, bằng ĐÚNG TỪNG ĐỒNG `ME tổng` trong `{PROJECT}_busMetrics_MeTotals_{năm}.csv`.
2. **Thiếu file → trả `None` kèm cảnh báo, không im lặng trả 0.** Đây chính là lớp lỗi đang
   sửa: số vẫn ra, vẫn đẹp, chỉ là thiếu.
3. **Không tự gộp `ME Tool` / `Lương NS`.** Hai khoản này chỉ có ở cấp công ty (nguồn dồn
   toàn bộ vào một thị trường; đo 2026: `Lương NS` 750.285.094 nằm hết ở `Other`) — cộng
   chúng vào một thị trường cụ thể là gán sai chủ. Module trả cả bốn cột, bên gọi tự chọn.
4. **Cùng bẫy ngày với bộ đọc BM:** file cũ ghi `2026-01-01 00:00:00`, file mới ghi
   `2026-04-01`. pandas suy một format từ dòng đầu rồi ép cả cột → dòng khác format thành
   NaT và BIẾN MẤT KHÔNG BÁO LỖI. Vì vậy luôn `format="mixed"`.

Dùng:
    import sys; sys.path.insert(0, "scripts")
    from lib.overhead import load_overhead, load_overhead_years, overhead_totals

    df, warn = load_overhead(year=2026)                     # sản phẩm đang focus
    df, warns = load_overhead_years(years=[2025, 2026])      # gộp nhiều năm
    overhead_totals(df, market="JP")        # {'ME Booking': …, 'ME Branding': …, …}

CLI (tự kiểm nhanh trên dữ liệu thật):
    python scripts/lib/overhead.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd  # noqa: E402

from product import file_prefix, focus, raw_dir  # noqa: E402

# Tên cột giữ NGUYÊN VĂN của nguồn — dịch đi là mất đường đối chiếu với BI.
MARKET_COL = "Thị trường"
OVERHEAD_COLS = ["ME Booking", "ME Branding", "ME Tool", "Lương NS"]
# Hai khoản gán được theo thị trường (đo T7/2025: JP 36,7tr · VN 1,5tr · ID 2,96tr).
# `ME Tool`/`Lương NS` chỉ có cấp công ty → không nằm trong nhóm này.
MARKET_LEVEL_COLS = ["ME Booking", "ME Branding"]


def overhead_stem(code: str | None = None, year: int | str = "") -> str:
    return f"{file_prefix(code)}busMetrics_Overhead_{year}"


def overhead_path(code: str | None = None, year: int | str = "") -> Path | None:
    """Đường dẫn file Overhead của một năm. Ưu tiên CSV tại chỗ → CSV mirror → xlsx.

    Giữ ĐÚNG thứ tự ưu tiên của `extract_bm_period._resolve_stem`: hai bộ đọc cùng một cây
    file mà xếp thứ tự khác nhau thì có ngày chúng đọc hai bản khác nhau của cùng một năm.
    """
    stem = overhead_stem(code, year)
    y = str(year)
    for base in (raw_dir("Business Metrics", code=code),
                 raw_dir("_csv", "Business Metrics", code=code)):
        p = base / y / f"{stem}.csv"
        if p.exists():
            return p
    x = raw_dir("Business Metrics", code=code) / y / f"{stem}.xlsx"
    return x if x.exists() else None


def overhead_years(code: str | None = None) -> list[int]:
    """Các năm CÓ file Overhead trên đĩa (đọc từ cây thư mục, không đoán theo lịch)."""
    base = raw_dir("Business Metrics", code=code)
    if not base.exists():
        return []
    years = []
    for ydir in sorted(base.glob("[0-9][0-9][0-9][0-9]")):
        if overhead_path(code, ydir.name) is not None:
            years.append(int(ydir.name))
    return years


def _read(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, encoding="utf-8") if path.suffix == ".csv" else pd.read_excel(path)
    if "Date" not in df.columns or MARKET_COL not in df.columns:
        raise ValueError(
            f"{path.name} thiếu cột 'Date' hoặc '{MARKET_COL}' — không phải khuôn Overhead"
        )
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce", format="mixed")
    df = df.dropna(subset=["Date"]).copy()
    df[MARKET_COL] = df[MARKET_COL].astype(str).str.strip()
    for c in OVERHEAD_COLS:
        # Cột vắng ⇒ giữ NaN (chưa đo), KHÔNG fillna(0): 0 đọc thành "đo được bằng 0".
        df[c] = pd.to_numeric(df[c], errors="coerce") if c in df.columns else pd.NA
    return df[["Date", MARKET_COL] + OVERHEAD_COLS]


def load_overhead(code: str | None = None, year: int | str = "") -> tuple[pd.DataFrame | None, str | None]:
    """Đọc file Overhead của MỘT năm. Trả `(df, cảnh_báo)`; thiếu file → `(None, lý do)`."""
    code = code or focus()
    path = overhead_path(code, year)
    if path is None:
        return None, (
            f"thiếu {overhead_stem(code, year)}.csv — ME chỉ gồm phần quảng cáo, Me/Re "
            "không so được với báo cáo trước lượt tách chi phí chung (commit 054e82c8)"
        )
    try:
        return _read(path), None
    except Exception as exc:
        return None, f"không đọc được {path.name}: {exc}"


def load_overhead_years(code: str | None = None,
                        years: list | tuple | None = None) -> tuple[pd.DataFrame | None, list[str]]:
    """Gom Overhead của nhiều năm thành một chuỗi. `years=None` → mọi năm có trên đĩa."""
    code = code or focus()
    if years is None:
        years = overhead_years(code)
    frames, warns = [], []
    for y in years:
        df, warn = load_overhead(code, y)
        if warn:
            warns.append(warn)
        if df is not None and not df.empty:
            frames.append(df)
    if not frames:
        return None, warns
    out = pd.concat(frames, ignore_index=True).sort_values("Date").reset_index(drop=True)
    return out, warns


def overhead_totals(df: pd.DataFrame | None, market: str | None = None,
                    start=None, end=None, cols: list | None = None) -> dict:
    """Tổng từng khoản trong lát (thị trường, kỳ). `market=None` → cộng MỌI thị trường.

    Giá trị `None` nghĩa là KHÔNG CÓ DÒNG NÀO trong lát — khác hẳn `0.0` (có dòng, số 0).
    Bên hiển thị phải giữ được khác biệt đó, vì "0" đọc thành "đo được bằng 0".
    """
    cols = cols or OVERHEAD_COLS
    if df is None or df.empty:
        return {c: None for c in cols}
    d = df
    if market is not None:
        d = d[d[MARKET_COL] == market]
    if start is not None:
        d = d[d["Date"] >= pd.Timestamp(start)]
    if end is not None:
        d = d[d["Date"] <= pd.Timestamp(end)]
    if d.empty:
        return {c: None for c in cols}
    out = {}
    for c in cols:
        s = pd.to_numeric(d[c], errors="coerce")
        out[c] = float(s.sum()) if s.notna().any() else None
    return out


def unmapped_markets(df: pd.DataFrame | None, known: list | tuple | set) -> dict:
    """Thị trường có trong Overhead mà KHÔNG có trong registry — kèm số tiền bị treo.

    Vì sao phải khai ra: im lặng bỏ những dòng này đúng bằng loại lỗi đang sửa (tiền biến
    mất mà không ai thấy). Bên gọi chọn gộp vào nhóm `Other` hay bỏ, nhưng PHẢI ghi số.
    """
    if df is None or df.empty:
        return {}
    known = {str(k) for k in known}
    d = df[~df[MARKET_COL].isin(known)]
    if d.empty:
        return {}
    out = {}
    for m, g in d.groupby(MARKET_COL):
        out[str(m)] = {c: (float(pd.to_numeric(g[c], errors="coerce").sum())
                           if pd.to_numeric(g[c], errors="coerce").notna().any() else None)
                       for c in OVERHEAD_COLS}
    return out


def _selftest() -> int:
    """Tự kiểm trên dữ liệu THẬT của sản phẩm đang focus (không chạm mạng, không ghi đĩa)."""
    code = focus()
    fails = []
    years = overhead_years(code)
    print(f"[overhead] sản phẩm {code} · năm có file Overhead: {years or '(chưa có)'}")
    if not years:
        print("[overhead] chưa có file Overhead nào — không kết luận được gì, đừng đọc là 'bằng 0'")
        return 0
    df, warns = load_overhead_years(code, years)
    for w in warns:
        print(f"[overhead] LƯU Ý: {w}")
    if df is None:
        fails.append("có file mà đọc ra rỗng")
    else:
        tot = overhead_totals(df)
        print(f"[overhead] tổng mọi năm: " + " · ".join(f"{k}={v:,.0f}" if v is not None else f"{k}=—"
                                                        for k, v in tot.items()))
        for y in years:
            dy, _ = load_overhead(code, y)
            t = overhead_totals(dy)
            print(f"[overhead]   {y}: " + " · ".join(f"{k}={v:,.0f}" if v is not None else f"{k}=—"
                                                     for k, v in t.items()))
        # Lát rỗng phải trả None, KHÔNG trả 0 — đây là chính lớp lỗi module này đi sửa.
        if any(v is not None for v in overhead_totals(df, market="__khong_ton_tai__").values()):
            fails.append("lát rỗng phải trả None cho mọi khoản, không được trả 0")
    missing, warn = load_overhead(code, 1999)
    if missing is not None or not warn:
        fails.append("năm không có file phải trả (None, cảnh báo)")
    for f in fails:
        print(f"[overhead] FAIL: {f}", file=sys.stderr)
    if fails:
        return 1
    print("[overhead] selftest OK")
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:
                pass
    raise SystemExit(_selftest())
