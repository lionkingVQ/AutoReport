"""Inspect existing tabs trong Mazii content sheet — peek headers + sample rows.

Usage:
    python scripts/inspect_sheet_tabs.py
"""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet


def main():
    sheet = open_sheet()
    print(f"Sheet: {sheet.title}\n")

    for ws in sheet.worksheets():
        print(f"=== Tab: '{ws.title}' (id={ws.id}) ===")
        # Get first 5 rows
        try:
            data = ws.get_values("A1:Z5")
            for i, row in enumerate(data, 1):
                row_clean = [c[:80] + "..." if len(c) > 80 else c for c in row]
                # Filter empty trailing cells
                while row_clean and not row_clean[-1]:
                    row_clean.pop()
                print(f"  Row {i}: {row_clean}")
            print(f"  Total cols used (row 1): {len([c for c in data[0] if c]) if data else 0}")
        except Exception as e:
            print(f"  ERROR reading: {e}")
        print()


if __name__ == "__main__":
    main()
