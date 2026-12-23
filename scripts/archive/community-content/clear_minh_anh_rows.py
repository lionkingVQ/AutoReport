"""Clear rows có id 'minh-anh-*' trong Content distribution để re-push."""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)

    all_rows = ws.get_all_values()
    target_indices = []
    for idx, row in enumerate(all_rows, start=1):
        if idx == 1:
            continue  # skip header
        if row and row[0].startswith("minh-anh-"):
            target_indices.append(idx)

    if not target_indices:
        print("No minh-anh rows found.")
        return

    for idx in sorted(target_indices, reverse=True):
        ws.delete_rows(idx)
        print(f"  [-] Deleted row {idx}")

    print(f"\nCleared {len(target_indices)} minh-anh row(s).")


if __name__ == "__main__":
    main()
