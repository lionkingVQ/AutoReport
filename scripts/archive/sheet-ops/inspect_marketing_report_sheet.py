"""Inspect structure of the Marketing Report sheet (LuongTD's personal report).

Sheet ID: 1BGcxiCSKz5BK3hCMJs_WOPMO78exEM_LIK486fO3TtM
Target gid: 1077960694

Usage:
    python scripts/inspect_marketing_report_sheet.py
"""
import io
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import gspread
from google.oauth2.service_account import Credentials

SHEET_ID = "1BGcxiCSKz5BK3hCMJs_WOPMO78exEM_LIK486fO3TtM"
TARGET_GID = 1077960694
SERVICE_ACCOUNT_PATH = Path(__file__).resolve().parent.parent / "config" / "google-service-account.json"
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def main():
    creds = Credentials.from_service_account_file(str(SERVICE_ACCOUNT_PATH), scopes=SCOPES)
    client = gspread.authorize(creds)
    print(f"Opening sheet: {SHEET_ID}")
    sheet = client.open_by_key(SHEET_ID)
    print(f"OK -- Title: {sheet.title}")

    worksheets = sheet.worksheets()
    print(f"\nWorksheets ({len(worksheets)}):")
    target_ws = None
    for ws in worksheets:
        marker = "  <-- target gid" if ws.id == TARGET_GID else ""
        print(f"  - '{ws.title}' (gid={ws.id}, rows={ws.row_count}, cols={ws.col_count}){marker}")
        if ws.id == TARGET_GID:
            target_ws = ws

    if target_ws is None:
        print(f"\nWARNING -- gid {TARGET_GID} not found, using first tab")
        target_ws = worksheets[0]

    print(f"\n=== Tab '{target_ws.title}' content preview ===")
    # Read first 40 rows, first 15 cols
    all_values = target_ws.get_all_values()
    print(f"Total rows with data: {len(all_values)}")

    # Print first 5 rows (headers area)
    print("\n--- First 5 rows (headers area) ---")
    for i, row in enumerate(all_values[:5], start=1):
        padded = (row + [""] * 15)[:15]
        print(f"R{i}: " + " | ".join(f"{c[:25]:25}" for c in padded))

    # Print column A (row labels) for first 40 rows
    print("\n--- Column A (row labels) first 40 rows ---")
    for i, row in enumerate(all_values[:40], start=1):
        if row and row[0].strip():
            print(f"  A{i}: {row[0]}")

    # Print rows around the bottom (recent fills)
    if len(all_values) > 10:
        print("\n--- Last 10 rows ---")
        start = max(0, len(all_values) - 10)
        for i, row in enumerate(all_values[start:], start=start + 1):
            padded = (row + [""] * 8)[:8]
            print(f"R{i}: " + " | ".join(f"{c[:20]:20}" for c in padded))


if __name__ == "__main__":
    main()
