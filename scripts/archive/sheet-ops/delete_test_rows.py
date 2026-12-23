"""Delete test rows trong Content distribution tab (any row có id starting với 'TEST-')."""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)

    # Get all rows
    all_rows = ws.get_all_values()
    test_row_indices = []
    for idx, row in enumerate(all_rows, start=1):
        if idx == 1:
            continue  # skip header
        if row and row[0].startswith("TEST-"):
            test_row_indices.append(idx)

    if not test_row_indices:
        print("No test rows found.")
        return

    # Delete from bottom up to maintain indices
    for idx in sorted(test_row_indices, reverse=True):
        ws.delete_rows(idx)
        print(f"  [-] Deleted row {idx}")

    print(f"\nDeleted {len(test_row_indices)} test row(s).")


if __name__ == "__main__":
    main()
