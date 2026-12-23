"""Push v2 cols (post_title_v2 Y, final_draft_v2 Z, change_notes AA) lên sheet."""
import io
import json
import sys
import time
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB

V2_PATH = Path(__file__).resolve().parent.parent / "Raw Data" / "_filtered" / "concepts_v2_transformed.json"


def main():
    transformed = json.load(open(V2_PATH, encoding="utf-8"))
    ws = open_sheet().worksheet(CONCEPTS_TAB)
    headers = ws.row_values(1)
    title_col = headers.index("post_title_v2") + 1  # Y = 25
    body_col = headers.index("final_draft_v2") + 1   # Z = 26
    notes_col = headers.index("change_notes") + 1    # AA = 27

    print(f"Cols: post_title_v2=col{title_col}, final_draft_v2=col{body_col}, change_notes=col{notes_col}")

    # Build batch update payload
    batch = []
    pushed = 0
    for t in transformed:
        r = t["_row"]
        # Push hết — kể cả nếu v2 = "" (giữ blank cho row không thay đổi)
        batch.append({"range": gspread_a1(r, title_col), "values": [[t["post_title_v2"]]]})
        batch.append({"range": gspread_a1(r, body_col), "values": [[t["final_draft_v2"]]]})
        batch.append({"range": gspread_a1(r, notes_col), "values": [[t["change_notes"]]]})
        if t["_changed"] or t["change_notes"]:
            pushed += 1

    print(f"Total cells to write: {len(batch)} (rows with content: {pushed})")

    # gspread batch_update — chia chunk ~50 ranges/lần để tránh limit
    chunk_size = 60
    for i in range(0, len(batch), chunk_size):
        chunk = batch[i : i + chunk_size]
        ws.batch_update(chunk, value_input_option="RAW")
        print(f"  Pushed chunk {i // chunk_size + 1}/{(len(batch) + chunk_size - 1) // chunk_size}")
        time.sleep(0.3)

    print(f"\nDone. Updated {pushed} rows with v2 content.")


def gspread_a1(row: int, col: int) -> str:
    """Convert (row, col) -> A1 notation. col=1→A, 25→Y, 26→Z, 27→AA."""
    letters = ""
    n = col
    while n > 0:
        n, rem = divmod(n - 1, 26)
        letters = chr(ord("A") + rem) + letters
    return f"{letters}{row}"


if __name__ == "__main__":
    main()
