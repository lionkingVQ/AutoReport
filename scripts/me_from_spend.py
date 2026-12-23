#!/usr/bin/env python3
"""Đối chiếu `ME tổng` của BusMetrics (Power BI) với CHI TIÊU THẬT trên các nền tảng quảng cáo, theo NGÀY.

    python scripts/me_from_spend.py --product <MÃ> --start 2026-04-01 --end 2026-10-18

Vì sao có script này: `ME tổng` trong BusMetrics = Σ chi tiêu các nền tảng quảng cáo + Thuế, nhưng người nhập
số ME bên Power BI trễ nhiều ngày (đo 19/10/2026: một sản phẩm có ME tới 01/10 trong khi Meta/TikTok đã có số tới 12/10+).
Script ghép chi tiêu thật từng nền tảng (Meta, TikTok, AppLovin, Google Ads, Apple Search Ads — đều quy VND) rồi
dựng cột `me_tong_theo_spend` để điền chỗ ngày BusMetrics còn thiếu.

KHÔNG sửa Raw Data (dữ liệu thô bất biến). Kết quả ghi ở products/<MÃ>/Audited/ua/me_from_spend_<start>_<end>.csv.

Quy ước:
  * Meta, TikTok, Google Ads: lấy từ file gộp paid_ads_<MÃ>_{fb,tiktok,gg}_cleaned.csv (VND).
  * Apple Search Ads: asa_campaign_daily_usd_*.csv (USD) × tỷ giá NGÀY (Raw Data/FX/usdvnd_daily.csv, ngày thiếu lấy ngày gần nhất).
  * AppLovin: applovin_ua_<MÃ>_*.csv (USD, scripts/applovin_pull.py) × tỷ giá NGÀY.
  * `me_tong_theo_spend` = Σ chi tiêu 5 nền tảng, CHƯA gồm Thuế. `thue_bm` lấy từ BusMetrics khi có; ngày chưa có BusMetrics
    thì `thue_uoc_tinh` = Σ chi tiêu × tỉ lệ Thuế/chi tiêu của các ngày đã có BusMetrics trong 90 ngày gần nhất (cờ `thue_la_uoc_tinh`=1).
  * Nền tảng mà file nguồn dừng sớm hơn `--end` được ghi ở cột `kenh_thieu_du_lieu` của dòng đó.
"""
from __future__ import annotations

import argparse
import glob
import sys
from pathlib import Path

import pandas as pd

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import focus, product_root, raw_dir, paid_spine_read_path  # noqa: E402

FALLBACK_FX = 25974.0


def read_spine(channel: str, code: str) -> pd.Series:
    p = paid_spine_read_path(channel, code)
    if not p.exists():
        return pd.Series(dtype=float)
    d = pd.read_csv(p)
    d["d"] = pd.to_datetime(d["date"])
    return d.groupby("d")["spend"].sum()


def read_usd_files(files: list[str], date_col: str, spend_col: str, fx: pd.Series) -> pd.Series:
    if not files:
        return pd.Series(dtype=float)
    d = pd.concat([pd.read_csv(f) for f in files], ignore_index=True).drop_duplicates()
    d["d"] = pd.to_datetime(d[date_col])
    usd = d.groupby("d")[spend_col].sum()
    rate = fx.reindex(usd.index.union(fx.index)).sort_index().ffill().reindex(usd.index).fillna(FALLBACK_FX)
    return usd * rate


def read_bm(code: str) -> pd.DataFrame:
    base = raw_dir("Business Metrics", code=code)
    fs = [f for f in glob.glob(str(base / "*" / f"{code}_busMetrics_*_*_Q*_*.csv"))]
    if not fs:
        return pd.DataFrame()
    d = pd.concat([pd.read_csv(f) for f in fs], ignore_index=True)
    d["d"] = pd.to_datetime(d["Date"])
    return d.groupby("d")[["ME tổng", "ME Ads Install", "ME Ads Non-Install", "Thuế"]].sum()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", help="mã sản phẩm (mặc định: sản phẩm đang focus)")
    ap.add_argument("--start", required=True)
    ap.add_argument("--end", required=True)
    args = ap.parse_args()
    code = (args.product or focus()).upper()

    fx_path = raw_dir("FX") / "usdvnd_daily.csv"
    fxd = pd.read_csv(fx_path)
    fx = fxd.set_index(pd.to_datetime(fxd["date"]))["rate"]

    paid = raw_dir("UA", "Paid Ads", "Cleaned", code=code)
    asa_files = sorted(glob.glob(str(paid / f"asa_campaign_daily_usd_{code}_2025-01-01_*.csv")))
    applovin_files = sorted(glob.glob(str(raw_dir("UA", "Paid Ads", "AppLovin", code=code) / f"applovin_ua_{code}_*.csv")))
    series = {
        "meta": read_spine("fb", code),
        "tiktok": read_spine("tiktok", code),
        "google": read_spine("gg", code),
        "asa": read_usd_files(asa_files[-1:], "date", "spend", fx),            # file ASA phủ cả giai đoạn → lấy bản mới nhất
        "applovin": read_usd_files(applovin_files[-1:], "day", "cost", fx),    # lấy lượt kéo có ngày cuối mới nhất (các lượt kéo trùng ngày nên không gộp)
    }
    last = {k: (v.index.max().date().isoformat() if len(v) else "—") for k, v in series.items()}

    idx = pd.date_range(args.start, args.end, freq="D")
    df = pd.DataFrame({f"spend_{k}": v.reindex(idx) for k, v in series.items()}, index=idx)
    for k, v in series.items():
        df[f"spend_{k}"] = df[f"spend_{k}"].fillna(0.0)
    df["spend_tong"] = df[[f"spend_{k}" for k in series]].sum(axis=1)
    df["me_tong_theo_spend"] = df["spend_tong"].round(0)

    bm = read_bm(code)
    df["me_tong_bm"] = bm["ME tổng"].reindex(idx) if len(bm) else float("nan")
    df["thue_bm"] = bm["Thuế"].reindex(idx) if len(bm) else float("nan")
    has_bm = bm["ME tổng"].reindex(idx).fillna(0) > 0 if len(bm) else pd.Series(False, index=idx)
    ref = df[has_bm].tail(90)
    rate = (ref["thue_bm"].sum() / ref["spend_tong"].sum()) if len(ref) and ref["spend_tong"].sum() else 0.0
    df["thue_la_uoc_tinh"] = (~has_bm).astype(int)
    df["thue_uoc_tinh"] = (df["spend_tong"] * rate).round(0).where(~has_bm, df["thue_bm"])
    df["me_tong_gom_thue"] = (df["me_tong_theo_spend"] + df["thue_uoc_tinh"]).round(0)
    df["chenh_bm_tru_spend_tru_thue"] = (df["me_tong_bm"] - df["spend_tong"] - df["thue_bm"]).where(has_bm)
    ends = args.end
    df["kenh_thieu_du_lieu"] = [
        ",".join(k for k, v in last.items() if v == "—" or v < d.date().isoformat()) for d in idx
    ]

    out = product_root(code) / "Audited" / "ua"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"me_from_spend_{args.start}_{args.end}.csv"
    df.index.name = "date"
    df.round(0).to_csv(path, encoding="utf-8")

    m = df.groupby(df.index.to_period("M"))[["me_tong_bm", "spend_meta", "spend_tiktok", "spend_applovin", "spend_google", "spend_asa", "me_tong_theo_spend", "me_tong_gom_thue"]].sum(min_count=1)
    pd.set_option("display.width", 220)
    print("Ngày cuối của từng nguồn chi tiêu:", last)
    print(f"Tỉ lệ Thuế/chi tiêu dùng để ước tính ngày chưa có BusMetrics: {rate:.4f} (90 ngày gần nhất có BusMetrics)")
    print((m / 1e6).round(2).to_string())
    print("Đã ghi:", path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

