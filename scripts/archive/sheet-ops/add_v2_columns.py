"""Add 3 cột v2 vào tab Content distribution: post_title_v2 (Y), final_draft_v2 (Z), change_notes (AA)."""
import io
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB

NEW_HEADERS = ["post_title_v2", "final_draft_v2", "change_notes"]


def main():
    ws = open_sheet().worksheet(CONCEPTS_TAB)
    headers = ws.row_values(1)
    print(f"Current headers ({len(headers)}): {headers}")

    # Identify cột bắt đầu add (sau cột cuối hiện tại)
    start_col = len(headers) + 1
    print(f"Will add {len(NEW_HEADERS)} cols starting at col {start_col}")

    # Check if đã có rồi
    for h in NEW_HEADERS:
        if h in headers:
            print(f"  WARN: '{h}' đã tồn tại — skip add")
            return

    # Resize nếu cần
    if ws.col_count < start_col + len(NEW_HEADERS) - 1:
        target_cols = start_col + len(NEW_HEADERS) - 1
        ws.resize(rows=ws.row_count, cols=target_cols)
        print(f"  Resized cols -> {target_cols}")

    # Write headers
    for i, h in enumerate(NEW_HEADERS):
        ws.update_cell(1, start_col + i, h)
        print(f"  Set col {start_col + i} = '{h}'")

    print("Done.")


if __name__ == "__main__":
    main()
