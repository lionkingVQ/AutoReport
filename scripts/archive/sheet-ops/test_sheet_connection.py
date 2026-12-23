"""Test Google Sheet connection — verify authentication + read structure.

Usage:
    python scripts/test_sheet_connection.py
"""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB, CONCEPTS_HEADERS, SHEET_ID


def main():
    print(f"Connecting to Sheet ID: {SHEET_ID}")
    sheet = open_sheet()
    print(f"OK -- Connected to: {sheet.title}")

    worksheets = sheet.worksheets()
    print(f"\nWorksheets ({len(worksheets)}):")
    for ws in worksheets:
        print(f"  - '{ws.title}' (id={ws.id}, rows={ws.row_count}, cols={ws.col_count})")

    # Check 'concepts' tab
    print(f"\nLooking for tab '{CONCEPTS_TAB}'...")
    try:
        ws = sheet.worksheet(CONCEPTS_TAB)
        headers = ws.row_values(1)
        print(f"  OK -- Tab '{CONCEPTS_TAB}' exists")
        print(f"  Current headers: {headers}")
        if headers == CONCEPTS_HEADERS:
            print(f"  OK -- Headers match expected schema (17 columns)")
        else:
            print(f"  MISMATCH -- Headers different from expected:")
            print(f"    Expected: {CONCEPTS_HEADERS}")
            print(f"    Got:      {headers}")
            print(f"  Run setup_sheet.py to auto-fix.")
    except Exception as e:
        print(f"  Tab '{CONCEPTS_TAB}' NOT found.")
        print(f"  Run setup_sheet.py to auto-create.")
        print(f"  Error detail: {type(e).__name__}: {e}")

    print(f"\nSheet URL: https://docs.google.com/spreadsheets/d/{SHEET_ID}")


if __name__ == "__main__":
    main()
