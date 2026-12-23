"""
Utility: Read App Store Connect iOS CSV exports (Impression, ProductPageView, Install).

ASC exports have:
- 4 header rows (app name, source type, start/end date, blank)
- Columns: Date, then one column per country (in French)
- Date format: DD/MM/YYYY

Country mapping (French → market code):
    Japon → JP, Vietnam → VN, Taïwan → TW, Indonésie → ID, États-Unis → US

Usage:
    from read_asc_ios import read_asc_ios, asc_funnel

    # Read single file
    df = read_asc_ios("Raw Data/UA/ASO/App Store Connect/Impression/Impression_iOS_StoreSearch_2025_Q1-2026.csv")
    # Returns: Date, JP, VN, TW, ID, US columns (daily values)

    # Build complete funnel per source per market
    funnel = asc_funnel(period_start="2026-01-01", period_end="2026-02-28")
    # Returns dict: {(market, source): {impressions, ppv, installs, ppv_rate, install_cr}}
"""

import os
import pandas as pd

import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parents[1] / "scripts"))
from registry import market_codes, asc_name_map  # noqa: E402


# Tên cột export App Store Connect (tiếng Pháp) → mã thị trường. Đọc registry.
COUNTRY_MAP = asc_name_map()

ASC_BASE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    'Raw Data', 'UA', 'ASO', 'App Store Connect'
)

SOURCES = ['StoreSearch', 'Browse', 'AppReferrer', 'WebReferrer']
METRICS = ['Impression', 'ProductPageView', 'Install']


def read_asc_ios(filepath):
    """Read an ASC iOS CSV file. Returns DataFrame with Date + market code columns."""
    df = pd.read_csv(filepath, skiprows=4)
    date_col = df.columns[0]
    df[date_col] = pd.to_datetime(df[date_col], format='%d/%m/%Y', errors='coerce')
    df = df.dropna(subset=[date_col]).rename(columns={date_col: 'Date'})

    result = df[['Date']].copy()
    for country_fr, market in COUNTRY_MAP.items():
        matching = [c for c in df.columns if country_fr in c]
        if matching:
            result[market] = pd.to_numeric(df[matching[0]], errors='coerce').fillna(0).astype(int)
        else:
            result[market] = 0

    return result


def asc_funnel(period_start=None, period_end=None, markets=None):
    """Build complete ASC iOS funnel per source per market.

    Args:
        period_start: str 'YYYY-MM-DD' or None for all
        period_end: str 'YYYY-MM-DD' or None for all
        markets: list of market codes or None for all 5

    Returns:
        dict: {(market, source): {impressions, ppv, installs, ppv_rate, install_cr}}
    """
    if markets is None:
        markets = list(COUNTRY_MAP.values())

    results = {}

    for source in SOURCES:
        data = {}
        for metric in METRICS:
            filepath = os.path.join(ASC_BASE, metric,
                                    f'{metric}_iOS_{source}_2025_Q1-2026.csv')
            if not os.path.exists(filepath):
                continue
            df = read_asc_ios(filepath)

            if period_start:
                df = df[df['Date'] >= period_start]
            if period_end:
                df = df[df['Date'] <= period_end]

            for market in markets:
                if market in df.columns:
                    key = (market, source)
                    if key not in data:
                        data[key] = {}
                    data[key][metric] = int(df[market].sum())

        for key, metrics_dict in data.items():
            imp = metrics_dict.get('Impression', 0)
            ppv = metrics_dict.get('ProductPageView', 0)
            inst = metrics_dict.get('Install', 0)
            results[key] = {
                'impressions': imp,
                'ppv': ppv,
                'installs': inst,
                'ppv_rate': ppv / imp * 100 if imp else 0,
                'install_cr': inst / ppv * 100 if ppv else 0,
            }

    return results


if __name__ == '__main__':
    print("ASC iOS Funnel — T1+T2/2026:\n")
    funnel = asc_funnel('2026-01-01', '2026-02-28')
    for (market, source), m in sorted(funnel.items()):
        print(f"  {market} {source}: Imp={m['impressions']:,} PPV={m['ppv']:,} "
              f"Install={m['installs']:,} PPV Rate={m['ppv_rate']:.1f}% "
              f"Install CR={m['install_cr']:.1f}%")

    print("\n\nASC iOS Funnel — T1+T2/2025:\n")
    funnel25 = asc_funnel('2025-01-01', '2025-02-28')
    for (market, source), m in sorted(funnel25.items()):
        print(f"  {market} {source}: Imp={m['impressions']:,} PPV={m['ppv']:,} "
              f"Install={m['installs']:,} PPV Rate={m['ppv_rate']:.1f}% "
              f"Install CR={m['install_cr']:.1f}%")
