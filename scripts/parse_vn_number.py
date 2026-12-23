"""
Utility: Parse Vietnamese locale numbers from Play Console CSV exports.

Play Console exports (VN locale) use `.` as thousands separator:
  2.760 = 2,760 (not 2.76)
  732.000 = 732,000
  1.004 = 1,004

Usage:
    from parse_vn_number import parse_vn_number, read_play_console_csv

    # Single number
    parse_vn_number("2.760")  # → 2760

    # Read full CSV with correct parsing
    df = read_play_console_csv("path/to/file.csv")
"""

import pandas as pd
import re


def parse_vn_number(s):
    """Parse a Vietnamese locale number string to int.

    Rules:
    - If all groups after first dot are exactly 3 digits: treat dots as thousands separator
      e.g. "2.760" → 2760, "1.234.567" → 1234567
    - Otherwise: try standard float→int conversion
    - NaN/empty → 0
    """
    if pd.isna(s):
        return 0
    s = str(s).strip()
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
    """Parse Vietnamese date format: '1 thg 1, 2025' → datetime."""
    cleaned = str(s).replace('thg ', '').replace(',', '')
    return pd.to_datetime(cleaned, format='%d %m %Y', errors='coerce')


def read_play_console_csv(filepath, market=None):
    """Read a Play Console Store/TrafficType/Keyword CSV with VN locale handling.

    Returns DataFrame with columns: Date, Visitors, Installs, CR, CR_peer, CR_p25, CR_p75, Notes
    Visitors and Installs are correctly parsed as integers.
    """
    df = pd.read_csv(filepath)

    # Standardize column names
    df.columns = ['Date', 'Visitors', 'Installs', 'CR', 'CR_peer', 'CR_p25', 'CR_p75', 'Notes']

    # Parse date
    df['Date'] = df['Date'].apply(parse_vn_date)
    df = df.dropna(subset=['Date'])

    # Parse numbers with VN locale
    df['Visitors'] = df['Visitors'].apply(parse_vn_number)
    df['Installs'] = df['Installs'].apply(parse_vn_number)

    return df


if __name__ == '__main__':
    # Self-test
    assert parse_vn_number("2.760") == 2760
    assert parse_vn_number("732.000") == 732000
    assert parse_vn_number("1.004") == 1004
    assert parse_vn_number("99.005") == 99005
    assert parse_vn_number("3.154") == 3154
    assert parse_vn_number("974.0") == 974  # This is ambiguous but 974.0 has 1-digit after dot → float
    assert parse_vn_number("0") == 0
    assert parse_vn_number("") == 0
    print("All tests passed.")
