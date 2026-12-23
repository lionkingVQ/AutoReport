"""
Extract ASO data for UA Report — T1+T2/2026
Outputs summary tables for 3 periods:
  - Current: T1+T2/2026 (Jan 1 - Feb 28, 2026)
  - PoP: T11+T12/2025 (Nov 1 - Dec 31, 2025)
  - YoY: T1+T2/2025 (Jan 1 - Feb 28, 2025)

Platforms: iOS (App Store Connect) + Android (Play Console Store)
Markets: JP, VN, TW, ID, US
"""

import pandas as pd
import os
import sys
import io
import warnings
warnings.filterwarnings('ignore')

# Fix Windows console encoding
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# ─── CONFIG ──────────────────────────────────────────────────────────────────

BASE = r"d:\Mazii Project\Mazii_MKT\Raw Data\UA\ASO"
ASC_BASE = os.path.join(BASE, "App Store Connect")
PC_BASE = os.path.join(BASE, "Play Console", "Store")

MARKETS = ['JP', 'VN', 'TW', 'ID', 'US']
SOURCES = ['StoreSearch', 'Browse', 'AppReferrer', 'WebReferrer']
METRICS_IOS = ['Impression', 'ProductPageView', 'Install']

# ASC column name mapping: market code → list of possible French country name fragments
# We match case-insensitively on the column name. Order matters: first match wins.
MARKET_COL_FRAGMENTS = {
    'JP': ['Japon'],
    'VN': ['Vietnam'],
    'TW': ['wan', 'Taiwan'],  # Taïwan (with ï) or Taiwan — but must exclude Botswana/Rwanda
    'ID': ['Indon'],          # Indonésie
    'US': ['tats-Unis', 'Unis'],  # États-Unis
}

# Period definitions
PERIODS = {
    'Current (T1+T2/2026)': ('2026-01-01', '2026-02-28'),
    'PoP (T11+T12/2025)': ('2025-11-01', '2025-12-31'),
    'YoY (T1+T2/2025)': ('2025-01-01', '2025-02-28'),
}


# ─── iOS: App Store Connect ─────────────────────────────────────────────────

def find_market_column(columns, market_code):
    """Find the column matching a market in ASC French-named columns.

    Special handling for TW: match 'wan' but exclude Botswana/Rwanda/Eswatini.
    """
    fragments = MARKET_COL_FRAGMENTS[market_code]

    # Exclusion list for ambiguous fragments
    exclude_words = {
        'TW': ['botswana', 'rwanda', 'eswatini'],
    }
    excludes = exclude_words.get(market_code, [])

    for fragment in fragments:
        frag_lower = fragment.lower()
        for col in columns:
            col_lower = col.lower()
            if frag_lower in col_lower:
                # Check exclusions
                if any(ex in col_lower for ex in excludes):
                    continue
                return col
    return None


def read_asc_file(metric, source):
    """Read an ASC CSV file, skip metadata rows, parse dates.

    ASC file structure:
      Row 0: Nom,...
      Row 1: Type de source,...
      Row 2: Date de début,...
      Row 3: Date de fin,...
      Row 4: (blank)
      Row 5: Date, Country1, Country2, ...  ← actual header
      Row 6+: data
    """
    folder = metric if metric != 'ProductPageView' else 'ProductPageView'
    filename = f"{metric}_iOS_{source}_2025_Q1-2026.csv"
    filepath = os.path.join(ASC_BASE, folder, filename)

    if not os.path.exists(filepath):
        print(f"  WARNING: File not found: {filepath}")
        return None

    # Find the header row by scanning first 10 lines
    header_row = None
    with open(filepath, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f):
            if line.strip().startswith('Date,') or line.strip().startswith('Date\t'):
                header_row = i
                break
            if i > 15:
                break

    if header_row is None:
        print(f"  WARNING: Cannot find header row in {filepath}")
        return None

    # Read with correct skiprows
    df = pd.read_csv(filepath, skiprows=header_row, low_memory=False)

    # Drop rows where Date is NaN or empty
    df = df.dropna(subset=['Date'])
    df = df[df['Date'].astype(str).str.strip() != '']

    # Parse date DD/MM/YYYY
    df['Date'] = pd.to_datetime(df['Date'], format='%d/%m/%Y', errors='coerce')
    df = df.dropna(subset=['Date'])

    return df


def extract_ios_data():
    """Extract iOS ASO data for all sources × markets × periods."""
    results = {}  # {period: {market: {source: {metric: value}}}}

    for period_name, (start, end) in PERIODS.items():
        start_dt = pd.Timestamp(start)
        end_dt = pd.Timestamp(end)
        results[period_name] = {}

        for market in MARKETS:
            results[period_name][market] = {}

            for source in SOURCES:
                source_data = {}

                for metric in METRICS_IOS:
                    df = read_asc_file(metric, source)
                    if df is None:
                        source_data[metric] = 0
                        continue

                    # Find the column for this market
                    col = find_market_column(df.columns, market)
                    if col is None:
                        print(f"  WARNING: No column for {market} in {metric}_{source}")
                        source_data[metric] = 0
                        continue

                    # Filter by date range
                    mask = (df['Date'] >= start_dt) & (df['Date'] <= end_dt)
                    filtered = df.loc[mask, col]

                    # Convert to numeric and sum
                    source_data[metric] = pd.to_numeric(filtered, errors='coerce').fillna(0).sum()

                results[period_name][market][source] = source_data

    return results


# ─── Android: Play Console Store ────────────────────────────────────────────

def parse_vn_number(s):
    """Parse Vietnamese locale number. Dots = thousands separator."""
    if pd.isna(s):
        return 0
    s = str(s).strip().strip('"')
    if not s:
        return 0

    parts = s.split('.')
    if len(parts) > 1 and all(len(p) == 3 for p in parts[1:]):
        return int(s.replace('.', ''))

    try:
        return int(float(s))
    except (ValueError, TypeError):
        return 0


def parse_vn_date(s):
    """Parse Vietnamese date: '1 thg 1, 2025' → datetime."""
    s = str(s).strip().strip('"')
    cleaned = s.replace('thg ', '').replace(',', '')
    return pd.to_datetime(cleaned, format='%d %m %Y', errors='coerce')


def read_play_console_store(market):
    """Read Play Console Store Daily CSV for a market."""
    filename = f"PPV+Install_Adr_Store_{market}_Daily_2025_Q1-2026.csv"
    filepath = os.path.join(PC_BASE, filename)

    if not os.path.exists(filepath):
        print(f"  WARNING: File not found: {filepath}")
        return None

    df = pd.read_csv(filepath)

    # Standardize columns — always 8 columns:
    # Date, Visitors, Installs, CR, CR_peer, CR_p25, CR_p75, Notes
    if len(df.columns) >= 8:
        df.columns = ['Date', 'Visitors', 'Installs', 'CR', 'CR_peer', 'CR_p25', 'CR_p75', 'Notes']
    elif len(df.columns) == 7:
        df.columns = ['Date', 'Visitors', 'Installs', 'CR', 'CR_peer', 'CR_p25', 'CR_p75']
        df['Notes'] = ''
    else:
        print(f"  WARNING: Unexpected column count ({len(df.columns)}) in {filepath}")
        return None

    # Parse dates
    df['Date'] = df['Date'].apply(parse_vn_date)
    df = df.dropna(subset=['Date'])

    # Parse VN-locale numbers
    df['Visitors'] = df['Visitors'].apply(parse_vn_number)
    df['Installs'] = df['Installs'].apply(parse_vn_number)

    return df


def extract_android_data():
    """Extract Android Play Console Store data for all markets × periods."""
    results = {}  # {period: {market: {Visitors: N, Installs: N}}}

    for period_name, (start, end) in PERIODS.items():
        start_dt = pd.Timestamp(start)
        end_dt = pd.Timestamp(end)
        results[period_name] = {}

        for market in MARKETS:
            df = read_play_console_store(market)
            if df is None:
                results[period_name][market] = {'Visitors': 0, 'Installs': 0}
                continue

            mask = (df['Date'] >= start_dt) & (df['Date'] <= end_dt)
            filtered = df.loc[mask]

            results[period_name][market] = {
                'Visitors': int(filtered['Visitors'].sum()),
                'Installs': int(filtered['Installs'].sum()),
            }

    return results


# ─── OUTPUT ──────────────────────────────────────────────────────────────────

def pct(a, b):
    """Calculate percentage, return string."""
    if b == 0:
        return "N/A"
    return f"{a / b * 100:.2f}%"


def fmt(n):
    """Format number with comma separator."""
    return f"{int(n):,}"


def delta_pct(current, compare):
    """Calculate % change."""
    if compare == 0:
        return "N/A"
    return f"{(current - compare) / compare * 100:+.1f}%"


def print_ios_tables(ios_data):
    """Print iOS summary tables."""
    print("\n" + "=" * 120)
    print("iOS — APP STORE CONNECT — ASO Summary")
    print("=" * 120)

    period_names = list(PERIODS.keys())
    current = period_names[0]
    pop = period_names[1]
    yoy = period_names[2]

    # === Per-Market Detail ===
    for market in MARKETS:
        print(f"\n{'─' * 100}")
        print(f"  iOS — {market}")
        print(f"{'─' * 100}")

        # Header
        print(f"{'Source':<16} {'Metric':<14} {'':>3} {current:>22} {pop:>22} {'vs PoP':>10} {yoy:>22} {'vs YoY':>10}")
        print(f"{'─' * 16} {'─' * 14} {'':>3} {'─' * 22} {'─' * 22} {'─' * 10} {'─' * 22} {'─' * 10}")

        # Per-source rows
        for source in SOURCES:
            cur_d = ios_data[current][market][source]
            pop_d = ios_data[pop][market][source]
            yoy_d = ios_data[yoy][market][source]

            imp_c = cur_d['Impression']
            ppv_c = cur_d['ProductPageView']
            ins_c = cur_d['Install']

            imp_p = pop_d['Impression']
            ppv_p = pop_d['ProductPageView']
            ins_p = pop_d['Install']

            imp_y = yoy_d['Impression']
            ppv_y = yoy_d['ProductPageView']
            ins_y = yoy_d['Install']

            source_label = source[:15]
            print(f"{source_label:<16} {'Impressions':<14} {'':>3} {fmt(imp_c):>22} {fmt(imp_p):>22} {delta_pct(imp_c, imp_p):>10} {fmt(imp_y):>22} {delta_pct(imp_c, imp_y):>10}")
            print(f"{'':<16} {'PPV':<14} {'':>3} {fmt(ppv_c):>22} {fmt(ppv_p):>22} {delta_pct(ppv_c, ppv_p):>10} {fmt(ppv_y):>22} {delta_pct(ppv_c, ppv_y):>10}")
            print(f"{'':<16} {'Installs':<14} {'':>3} {fmt(ins_c):>22} {fmt(ins_p):>22} {delta_pct(ins_c, ins_p):>10} {fmt(ins_y):>22} {delta_pct(ins_c, ins_y):>10}")
            print(f"{'':<16} {'PPV Rate':<14} {'':>3} {pct(ppv_c, imp_c):>22} {pct(ppv_p, imp_p):>22} {'':>10} {pct(ppv_y, imp_y):>22} {'':>10}")
            print(f"{'':<16} {'Install CR':<14} {'':>3} {pct(ins_c, ppv_c):>22} {pct(ins_p, ppv_p):>22} {'':>10} {pct(ins_y, ppv_y):>22} {'':>10}")
            print()

        # Totals for this market (all sources combined)
        total_imp_c = sum(ios_data[current][market][s]['Impression'] for s in SOURCES)
        total_ppv_c = sum(ios_data[current][market][s]['ProductPageView'] for s in SOURCES)
        total_ins_c = sum(ios_data[current][market][s]['Install'] for s in SOURCES)

        total_imp_p = sum(ios_data[pop][market][s]['Impression'] for s in SOURCES)
        total_ppv_p = sum(ios_data[pop][market][s]['ProductPageView'] for s in SOURCES)
        total_ins_p = sum(ios_data[pop][market][s]['Install'] for s in SOURCES)

        total_imp_y = sum(ios_data[yoy][market][s]['Impression'] for s in SOURCES)
        total_ppv_y = sum(ios_data[yoy][market][s]['ProductPageView'] for s in SOURCES)
        total_ins_y = sum(ios_data[yoy][market][s]['Install'] for s in SOURCES)

        print(f"  {'ALL SOURCES':<14} {'Impressions':<14} {'':>3} {fmt(total_imp_c):>22} {fmt(total_imp_p):>22} {delta_pct(total_imp_c, total_imp_p):>10} {fmt(total_imp_y):>22} {delta_pct(total_imp_c, total_imp_y):>10}")
        print(f"  {'':<14} {'PPV':<14} {'':>3} {fmt(total_ppv_c):>22} {fmt(total_ppv_p):>22} {delta_pct(total_ppv_c, total_ppv_p):>10} {fmt(total_ppv_y):>22} {delta_pct(total_ppv_c, total_ppv_y):>10}")
        print(f"  {'':<14} {'Installs':<14} {'':>3} {fmt(total_ins_c):>22} {fmt(total_ins_p):>22} {delta_pct(total_ins_c, total_ins_p):>10} {fmt(total_ins_y):>22} {delta_pct(total_ins_c, total_ins_y):>10}")
        print(f"  {'':<14} {'PPV Rate':<14} {'':>3} {pct(total_ppv_c, total_imp_c):>22} {pct(total_ppv_p, total_imp_p):>22} {'':>10} {pct(total_ppv_y, total_imp_y):>22} {'':>10}")
        print(f"  {'':<14} {'Install CR':<14} {'':>3} {pct(total_ins_c, total_ppv_c):>22} {pct(total_ins_p, total_ppv_p):>22} {'':>10} {pct(total_ins_y, total_ppv_y):>22} {'':>10}")

    # === Cross-Market Summary (All Sources aggregated) ===
    print(f"\n{'=' * 120}")
    print(f"  iOS — CROSS-MARKET SUMMARY (All Sources)")
    print(f"{'=' * 120}")
    print(f"{'Market':<8} {'Metric':<14} {'':>3} {current:>22} {pop:>22} {'vs PoP':>10} {yoy:>22} {'vs YoY':>10}")
    print(f"{'─' * 8} {'─' * 14} {'':>3} {'─' * 22} {'─' * 22} {'─' * 10} {'─' * 22} {'─' * 10}")

    grand_imp_c = grand_ppv_c = grand_ins_c = 0
    grand_imp_p = grand_ppv_p = grand_ins_p = 0
    grand_imp_y = grand_ppv_y = grand_ins_y = 0

    for market in MARKETS:
        total_imp_c = sum(ios_data[current][market][s]['Impression'] for s in SOURCES)
        total_ppv_c = sum(ios_data[current][market][s]['ProductPageView'] for s in SOURCES)
        total_ins_c = sum(ios_data[current][market][s]['Install'] for s in SOURCES)

        total_imp_p = sum(ios_data[pop][market][s]['Impression'] for s in SOURCES)
        total_ppv_p = sum(ios_data[pop][market][s]['ProductPageView'] for s in SOURCES)
        total_ins_p = sum(ios_data[pop][market][s]['Install'] for s in SOURCES)

        total_imp_y = sum(ios_data[yoy][market][s]['Impression'] for s in SOURCES)
        total_ppv_y = sum(ios_data[yoy][market][s]['ProductPageView'] for s in SOURCES)
        total_ins_y = sum(ios_data[yoy][market][s]['Install'] for s in SOURCES)

        grand_imp_c += total_imp_c; grand_ppv_c += total_ppv_c; grand_ins_c += total_ins_c
        grand_imp_p += total_imp_p; grand_ppv_p += total_ppv_p; grand_ins_p += total_ins_p
        grand_imp_y += total_imp_y; grand_ppv_y += total_ppv_y; grand_ins_y += total_ins_y

        print(f"{market:<8} {'Impressions':<14} {'':>3} {fmt(total_imp_c):>22} {fmt(total_imp_p):>22} {delta_pct(total_imp_c, total_imp_p):>10} {fmt(total_imp_y):>22} {delta_pct(total_imp_c, total_imp_y):>10}")
        print(f"{'':<8} {'PPV':<14} {'':>3} {fmt(total_ppv_c):>22} {fmt(total_ppv_p):>22} {delta_pct(total_ppv_c, total_ppv_p):>10} {fmt(total_ppv_y):>22} {delta_pct(total_ppv_c, total_ppv_y):>10}")
        print(f"{'':<8} {'Installs':<14} {'':>3} {fmt(total_ins_c):>22} {fmt(total_ins_p):>22} {delta_pct(total_ins_c, total_ins_p):>10} {fmt(total_ins_y):>22} {delta_pct(total_ins_c, total_ins_y):>10}")
        print(f"{'':<8} {'PPV Rate':<14} {'':>3} {pct(total_ppv_c, total_imp_c):>22} {pct(total_ppv_p, total_imp_p):>22} {'':>10} {pct(total_ppv_y, total_imp_y):>22} {'':>10}")
        print(f"{'':<8} {'Install CR':<14} {'':>3} {pct(total_ins_c, total_ppv_c):>22} {pct(total_ins_p, total_ppv_p):>22} {'':>10} {pct(total_ins_y, total_ppv_y):>22} {'':>10}")
        print()

    # Grand total
    print(f"{'TOTAL':<8} {'Impressions':<14} {'':>3} {fmt(grand_imp_c):>22} {fmt(grand_imp_p):>22} {delta_pct(grand_imp_c, grand_imp_p):>10} {fmt(grand_imp_y):>22} {delta_pct(grand_imp_c, grand_imp_y):>10}")
    print(f"{'':<8} {'PPV':<14} {'':>3} {fmt(grand_ppv_c):>22} {fmt(grand_ppv_p):>22} {delta_pct(grand_ppv_c, grand_ppv_p):>10} {fmt(grand_ppv_y):>22} {delta_pct(grand_ppv_c, grand_ppv_y):>10}")
    print(f"{'':<8} {'Installs':<14} {'':>3} {fmt(grand_ins_c):>22} {fmt(grand_ins_p):>22} {delta_pct(grand_ins_c, grand_ins_p):>10} {fmt(grand_ins_y):>22} {delta_pct(grand_ins_c, grand_ins_y):>10}")
    print(f"{'':<8} {'PPV Rate':<14} {'':>3} {pct(grand_ppv_c, grand_imp_c):>22} {pct(grand_ppv_p, grand_imp_p):>22} {'':>10} {pct(grand_ppv_y, grand_imp_y):>22} {'':>10}")
    print(f"{'':<8} {'Install CR':<14} {'':>3} {pct(grand_ins_c, grand_ppv_c):>22} {pct(grand_ins_p, grand_ppv_p):>22} {'':>10} {pct(grand_ins_y, grand_ppv_y):>22} {'':>10}")


def print_android_tables(adr_data):
    """Print Android summary tables."""
    print("\n\n" + "=" * 120)
    print("ANDROID — PLAY CONSOLE STORE — ASO Summary")
    print("=" * 120)

    period_names = list(PERIODS.keys())
    current = period_names[0]
    pop = period_names[1]
    yoy = period_names[2]

    print(f"\n{'Market':<8} {'Metric':<14} {'':>3} {current:>22} {pop:>22} {'vs PoP':>10} {yoy:>22} {'vs YoY':>10}")
    print(f"{'─' * 8} {'─' * 14} {'':>3} {'─' * 22} {'─' * 22} {'─' * 10} {'─' * 22} {'─' * 10}")

    grand_vis_c = grand_ins_c = 0
    grand_vis_p = grand_ins_p = 0
    grand_vis_y = grand_ins_y = 0

    for market in MARKETS:
        vis_c = adr_data[current][market]['Visitors']
        ins_c = adr_data[current][market]['Installs']
        vis_p = adr_data[pop][market]['Visitors']
        ins_p = adr_data[pop][market]['Installs']
        vis_y = adr_data[yoy][market]['Visitors']
        ins_y = adr_data[yoy][market]['Installs']

        grand_vis_c += vis_c; grand_ins_c += ins_c
        grand_vis_p += vis_p; grand_ins_p += ins_p
        grand_vis_y += vis_y; grand_ins_y += ins_y

        print(f"{market:<8} {'Visitors':<14} {'':>3} {fmt(vis_c):>22} {fmt(vis_p):>22} {delta_pct(vis_c, vis_p):>10} {fmt(vis_y):>22} {delta_pct(vis_c, vis_y):>10}")
        print(f"{'':<8} {'Installs':<14} {'':>3} {fmt(ins_c):>22} {fmt(ins_p):>22} {delta_pct(ins_c, ins_p):>10} {fmt(ins_y):>22} {delta_pct(ins_c, ins_y):>10}")
        print(f"{'':<8} {'Store CR':<14} {'':>3} {pct(ins_c, vis_c):>22} {pct(ins_p, vis_p):>22} {'':>10} {pct(ins_y, vis_y):>22} {'':>10}")
        print()

    # Grand total
    print(f"{'TOTAL':<8} {'Visitors':<14} {'':>3} {fmt(grand_vis_c):>22} {fmt(grand_vis_p):>22} {delta_pct(grand_vis_c, grand_vis_p):>10} {fmt(grand_vis_y):>22} {delta_pct(grand_vis_c, grand_vis_y):>10}")
    print(f"{'':<8} {'Installs':<14} {'':>3} {fmt(grand_ins_c):>22} {fmt(grand_ins_p):>22} {delta_pct(grand_ins_c, grand_ins_p):>10} {fmt(grand_ins_y):>22} {delta_pct(grand_ins_c, grand_ins_y):>10}")
    print(f"{'':<8} {'Store CR':<14} {'':>3} {pct(grand_ins_c, grand_vis_c):>22} {pct(grand_ins_p, grand_vis_p):>22} {'':>10} {pct(grand_ins_y, grand_vis_y):>22} {'':>10}")


# ─── Source Contribution Table ───────────────────────────────────────────────

def print_source_contribution(ios_data):
    """Print iOS source contribution for current period per market."""
    print("\n\n" + "=" * 120)
    print("iOS — SOURCE CONTRIBUTION (Current: T1+T2/2026)")
    print("=" * 120)

    current = list(PERIODS.keys())[0]

    for market in MARKETS:
        total_imp = sum(ios_data[current][market][s]['Impression'] for s in SOURCES)
        total_ppv = sum(ios_data[current][market][s]['ProductPageView'] for s in SOURCES)
        total_ins = sum(ios_data[current][market][s]['Install'] for s in SOURCES)

        print(f"\n  {market}:")
        print(f"  {'Source':<16} {'Impressions':>14} {'%':>7} {'PPV':>14} {'%':>7} {'Installs':>14} {'%':>7} {'PPV Rate':>10} {'Install CR':>10}")
        print(f"  {'─' * 16} {'─' * 14} {'─' * 7} {'─' * 14} {'─' * 7} {'─' * 14} {'─' * 7} {'─' * 10} {'─' * 10}")

        for source in SOURCES:
            d = ios_data[current][market][source]
            imp = d['Impression']
            ppv = d['ProductPageView']
            ins = d['Install']

            imp_share = f"{imp / total_imp * 100:.1f}%" if total_imp > 0 else "N/A"
            ppv_share = f"{ppv / total_ppv * 100:.1f}%" if total_ppv > 0 else "N/A"
            ins_share = f"{ins / total_ins * 100:.1f}%" if total_ins > 0 else "N/A"

            print(f"  {source:<16} {fmt(imp):>14} {imp_share:>7} {fmt(ppv):>14} {ppv_share:>7} {fmt(ins):>14} {ins_share:>7} {pct(ppv, imp):>10} {pct(ins, ppv):>10}")

        print(f"  {'TOTAL':<16} {fmt(total_imp):>14} {'100%':>7} {fmt(total_ppv):>14} {'100%':>7} {fmt(total_ins):>14} {'100%':>7} {pct(total_ppv, total_imp):>10} {pct(total_ins, total_ppv):>10}")


# ─── MAIN ────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    print("Extracting iOS ASO data (App Store Connect)...")
    ios_data = extract_ios_data()

    print("\nExtracting Android ASO data (Play Console Store)...")
    adr_data = extract_android_data()

    print("\n" + "=" * 120)
    print("  ASO DATA EXTRACTION — T1+T2/2026 UA REPORT")
    print("  Periods: Current (T1+T2/2026) vs PoP (T11+T12/2025) vs YoY (T1+T2/2025)")
    print("  Markets: JP, VN, TW, ID, US")
    print("=" * 120)

    print_ios_tables(ios_data)
    print_android_tables(adr_data)
    print_source_contribution(ios_data)

    # Notes
    print("\n" + "=" * 120)
    print("NOTES:")
    print("=" * 120)
    print("1. iOS Install CR > 100% (esp. StoreSearch): Normal ASC behavior. Users can install")
    print("   directly from search results without visiting the product page (no PPV counted).")
    print("   Install CR = Installs / PPV is therefore not a true funnel conversion for StoreSearch.")
    print("   For StoreSearch, use PPV Rate + raw Install count as the primary metrics.")
    print("2. iOS PPV Rate = ProductPageView / Impressions (how many viewers click into the page).")
    print("3. Android Store CR = Installs / Store Visitors (true funnel conversion).")
    print("4. Play Console numbers parsed with VN locale (dots = thousands separators).")
    print("5. Periods: Current = 59 days (Jan 1 - Feb 28, 2026), PoP = 61 days (Nov 1 - Dec 31, 2025),")
    print("   YoY = 59 days (Jan 1 - Feb 28, 2025). PoP has 2 extra days; minor impact on totals.")

    print("\n\nDone.")
