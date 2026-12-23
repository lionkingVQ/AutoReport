# -*- coding: utf-8 -*-
"""
Extract Business Metrics for UA Health Review T1+T2/2026.
Outputs summary tables for 3 periods:
  - Current:  T1+T2/2026 (Jan 1 - Feb 28, 2026)
  - PoP:      T11+T12/2025 (Nov 1 - Dec 31, 2025)
  - YoY:      T1+T2/2025 (Jan 1 - Feb 28, 2025)
"""

import sys
import io
import os
import warnings
import pandas as pd
import numpy as np

# Force UTF-8 output on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
warnings.filterwarnings('ignore')

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MARKETS = ['JP', 'VN', 'TW', 'ID', 'US']
PLATFORMS = ['iOS', 'Adr']

# Period definitions
PERIODS = {
    'T1+T2/2026': ('2026-01-01', '2026-02-28'),
    'T11+T12/2025': ('2025-11-01', '2025-12-31'),
    'T1+T2/2025': ('2025-01-01', '2025-02-28'),
}

# Columns to SUM over period
SUM_COLS = [
    'Re', 'IAP', 'Admob', 'Mobile', 'Web',
    'Số đơn', 'FO',
    'User tổng', 'New User Tổng', 'Returning User',
    'User Ads', 'User Organic',
    'ME tổng', 'ME Ads Install',
]


def load_file(market, platform, year):
    """Load a Business Metrics xlsx file and return DataFrame with parsed dates."""
    if year == 2026:
        fname = f'MA_busMetrics_{market}_{platform}_Q1_2026.csv'
        fpath = os.path.join(BASE, 'Raw Data', 'Business Metrics', '2026', fname)
    else:
        fname = f'MA_busMetrics_{market}_{platform}_{year}.csv'
        fpath = os.path.join(BASE, 'Raw Data', 'Business Metrics', str(year), fname)

    if not os.path.exists(fpath):
        return None

    df = pd.read_csv(fpath)

    # Parse Date column - drop rows where Date is NaN or text (filter metadata rows)
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df = df.dropna(subset=['Date'])

    # Ensure numeric columns
    for col in SUM_COLS:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    return df


def extract_period(df, start, end):
    """Filter DataFrame to date range [start, end] inclusive and sum metrics."""
    if df is None or df.empty:
        return None

    start_dt = pd.Timestamp(start)
    end_dt = pd.Timestamp(end)

    mask = (df['Date'] >= start_dt) & (df['Date'] <= end_dt)
    period_df = df[mask]

    if period_df.empty:
        return None

    result = {'days': len(period_df)}
    for col in SUM_COLS:
        if col in period_df.columns:
            result[col] = period_df[col].sum(skipna=True)
        else:
            result[col] = 0.0

    # Derived metrics (calculated, not averaged)
    user_total = result.get('New User Tổng', 0)
    so_don = result.get('Số đơn', 0)
    re = result.get('Re', 0)
    me_total = result.get('ME tổng', 0)
    me_ads = result.get('ME Ads Install', 0)
    user_ads = result.get('User Ads', 0)

    result['%CR'] = (so_don / user_total * 100) if user_total > 0 else 0.0
    result['Me/Re'] = (me_total / re * 100) if re > 0 else 0.0
    result['CPI'] = (me_ads / user_ads) if user_ads > 0 else 0.0
    result['ARPPU'] = (re / so_don) if so_don > 0 else 0.0

    return result


def pct_change(current, previous):
    """Calculate percentage change, return None if previous is 0 or None."""
    if previous is None or current is None:
        return None
    if previous == 0:
        return None if current == 0 else float('inf')
    return ((current - previous) / abs(previous)) * 100


def fmt_num(val, decimals=0):
    """Format number with thousands separator."""
    if val is None or (isinstance(val, float) and np.isnan(val)):
        return '-'
    if decimals == 0:
        return f'{val:,.0f}'
    return f'{val:,.{decimals}f}'


def fmt_pct(val):
    """Format percentage change."""
    if val is None:
        return '-'
    if val == float('inf'):
        return '+inf'
    sign = '+' if val > 0 else ''
    return f'{sign}{val:.1f}%'


def main():
    # Collect all data
    all_data = {}

    for market in MARKETS:
        for platform in PLATFORMS:
            key = f'{market}_{platform}'

            # Determine which files to load
            # 2026 Q1 file has Jan-Mar 2026 data
            # 2025 file has full year 2025 data
            df_2026 = load_file(market, platform, 2026)
            df_2025 = load_file(market, platform, 2025)

            results = {}
            for period_name, (start, end) in PERIODS.items():
                if '2026' in period_name:
                    results[period_name] = extract_period(df_2026, start, end)
                else:
                    results[period_name] = extract_period(df_2025, start, end)

            all_data[key] = results

    # ============================================================
    # OUTPUT: Summary tables
    # ============================================================

    period_names = ['T1+T2/2026', 'T11+T12/2025', 'T1+T2/2025']
    display_metrics = [
        ('Re', 'Re (Revenue)', 0),
        ('IAP', 'IAP', 0),
        ('Admob', 'Admob', 0),
        ('Mobile', 'Purchase Mobile', 0),
        ('Web', 'Purchase Web', 0),
        ('New User Tổng', 'New User Total', 0),
        ('User Ads', 'User Ads', 0),
        ('User Organic', 'User Organic', 0),
        ('Returning User', 'Returning User', 0),
        ('Số đơn', 'Số đơn (Orders)', 0),
        ('FO', 'FO', 0),
        ('ME tổng', 'ME Total', 0),
        ('ME Ads Install', 'ME Ads Install', 0),
        ('%CR', '%CR (Orders/NewUser)', 2),
        ('Me/Re', 'Me/Re %', 1),
        ('CPI', 'CPI (Ads)', 0),
        ('ARPPU', 'ARPPU', 0),
    ]

    print('=' * 120)
    print('BUSINESS METRICS SUMMARY — UA Health Review T1+T2/2026')
    print('Periods: Current (T1+T2/2026) | PoP (T11+T12/2025) | YoY (T1+T2/2025)')
    print('=' * 120)

    for market in MARKETS:
        print(f'\n{"#" * 100}')
        print(f'# MARKET: {market}')
        print(f'{"#" * 100}')

        for platform in PLATFORMS:
            key = f'{market}_{platform}'
            results = all_data[key]

            current = results.get('T1+T2/2026')
            pop = results.get('T11+T12/2025')
            yoy = results.get('T1+T2/2025')

            if current is None:
                print(f'\n  {platform}: NO DATA for T1+T2/2026')
                continue

            days_cur = current.get('days', 0) if current else 0
            days_pop = pop.get('days', 0) if pop else 0
            days_yoy = yoy.get('days', 0) if yoy else 0

            print(f'\n  --- {market} / {platform} ---')
            print(f'  Days: Current={days_cur} | PoP={days_pop} | YoY={days_yoy}')
            print()

            # Header
            hdr = f'  {"Metric":<25} {"T1+T2/2026":>18} {"T11+T12/2025":>18} {"PoP%":>10} {"T1+T2/2025":>18} {"YoY%":>10}'
            print(hdr)
            print('  ' + '-' * (len(hdr) - 2))

            for col_key, col_label, decimals in display_metrics:
                val_cur = current.get(col_key) if current else None
                val_pop = pop.get(col_key) if pop else None
                val_yoy = yoy.get(col_key) if yoy else None

                pop_chg = pct_change(val_cur, val_pop)
                yoy_chg = pct_change(val_cur, val_yoy)

                line = f'  {col_label:<25} {fmt_num(val_cur, decimals):>18} {fmt_num(val_pop, decimals):>18} {fmt_pct(pop_chg):>10} {fmt_num(val_yoy, decimals):>18} {fmt_pct(yoy_chg):>10}'
                print(line)

    # ============================================================
    # CROSS-MARKET TOTALS (sum all markets per platform)
    # ============================================================
    print(f'\n\n{"=" * 120}')
    print('CROSS-MARKET TOTALS')
    print(f'{"=" * 120}')

    for platform in PLATFORMS:
        print(f'\n  === ALL MARKETS / {platform} ===')

        # Aggregate
        totals = {}
        for period_name in period_names:
            agg = {}
            for col_key, _, _ in display_metrics:
                if col_key in ('%CR', 'Me/Re', 'CPI', 'ARPPU'):
                    continue  # Will recalculate
                agg[col_key] = 0.0
            agg['days'] = 0

            any_data = False
            for market in MARKETS:
                key = f'{market}_{platform}'
                r = all_data[key].get(period_name)
                if r:
                    any_data = True
                    for col_key in agg:
                        if col_key in r:
                            val = r[col_key]
                            if val is not None and not (isinstance(val, float) and np.isnan(val)):
                                agg[col_key] += val

            if not any_data:
                totals[period_name] = None
                continue

            # Recalculate derived
            user_total = agg.get('New User Tổng', 0)
            so_don = agg.get('Số đơn', 0)
            re = agg.get('Re', 0)
            me_total = agg.get('ME tổng', 0)
            me_ads = agg.get('ME Ads Install', 0)
            user_ads = agg.get('User Ads', 0)

            agg['%CR'] = (so_don / user_total * 100) if user_total > 0 else 0.0
            agg['Me/Re'] = (me_total / re * 100) if re > 0 else 0.0
            agg['CPI'] = (me_ads / user_ads) if user_ads > 0 else 0.0
            agg['ARPPU'] = (re / so_don) if so_don > 0 else 0.0

            totals[period_name] = agg

        current = totals.get('T1+T2/2026')
        pop = totals.get('T11+T12/2025')
        yoy = totals.get('T1+T2/2025')

        if current is None:
            print('    NO DATA')
            continue

        hdr = f'  {"Metric":<25} {"T1+T2/2026":>18} {"T11+T12/2025":>18} {"PoP%":>10} {"T1+T2/2025":>18} {"YoY%":>10}'
        print(hdr)
        print('  ' + '-' * (len(hdr) - 2))

        for col_key, col_label, decimals in display_metrics:
            val_cur = current.get(col_key) if current else None
            val_pop = pop.get(col_key) if pop else None
            val_yoy = yoy.get(col_key) if yoy else None

            pop_chg = pct_change(val_cur, val_pop)
            yoy_chg = pct_change(val_cur, val_yoy)

            line = f'  {col_label:<25} {fmt_num(val_cur, decimals):>18} {fmt_num(val_pop, decimals):>18} {fmt_pct(pop_chg):>10} {fmt_num(val_yoy, decimals):>18} {fmt_pct(yoy_chg):>10}'
            print(line)

    # ============================================================
    # GRAND TOTAL (all markets + all platforms)
    # ============================================================
    print(f'\n\n{"=" * 120}')
    print('GRAND TOTAL (ALL MARKETS, ALL PLATFORMS: iOS + Adr)')
    print(f'{"=" * 120}')

    grand = {}
    for period_name in period_names:
        agg = {}
        for col_key, _, _ in display_metrics:
            if col_key in ('%CR', 'Me/Re', 'CPI', 'ARPPU'):
                continue
            agg[col_key] = 0.0

        any_data = False
        for market in MARKETS:
            for platform in PLATFORMS:
                key = f'{market}_{platform}'
                r = all_data[key].get(period_name)
                if r:
                    any_data = True
                    for col_key in agg:
                        if col_key in r:
                            val = r[col_key]
                            if val is not None and not (isinstance(val, float) and np.isnan(val)):
                                agg[col_key] += val

        if not any_data:
            grand[period_name] = None
            continue

        user_total = agg.get('New User Tổng', 0)
        so_don = agg.get('Số đơn', 0)
        re = agg.get('Re', 0)
        me_total = agg.get('ME tổng', 0)
        me_ads = agg.get('ME Ads Install', 0)
        user_ads = agg.get('User Ads', 0)

        agg['%CR'] = (so_don / user_total * 100) if user_total > 0 else 0.0
        agg['Me/Re'] = (me_total / re * 100) if re > 0 else 0.0
        agg['CPI'] = (me_ads / user_ads) if user_ads > 0 else 0.0
        agg['ARPPU'] = (re / so_don) if so_don > 0 else 0.0

        grand[period_name] = agg

    current = grand.get('T1+T2/2026')
    pop = grand.get('T11+T12/2025')
    yoy = grand.get('T1+T2/2025')

    hdr = f'  {"Metric":<25} {"T1+T2/2026":>18} {"T11+T12/2025":>18} {"PoP%":>10} {"T1+T2/2025":>18} {"YoY%":>10}'
    print(hdr)
    print('  ' + '-' * (len(hdr) - 2))

    for col_key, col_label, decimals in display_metrics:
        val_cur = current.get(col_key) if current else None
        val_pop = pop.get(col_key) if pop else None
        val_yoy = yoy.get(col_key) if yoy else None

        pop_chg = pct_change(val_cur, val_pop)
        yoy_chg = pct_change(val_cur, val_yoy)

        line = f'  {col_label:<25} {fmt_num(val_cur, decimals):>18} {fmt_num(val_pop, decimals):>18} {fmt_pct(pop_chg):>10} {fmt_num(val_yoy, decimals):>18} {fmt_pct(yoy_chg):>10}'
        print(line)

    print(f'\n{"=" * 120}')
    print('END OF REPORT')
    print(f'{"=" * 120}')


if __name__ == '__main__':
    main()
