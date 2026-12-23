"""Push batch rewrites lên sheet (overwrite v2 cols).

Usage: python scripts/push_batch_rewrites.py <path_to_batch_json>
JSON shape: {"rewrites": {"<row>": {"post_title_v2", "final_draft_v2", "change_notes"}}}
"""
import io
import json
import sys
import time
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))

from sheet_config import open_sheet, CONCEPTS_TAB


def gspread_a1(row: int, col: int) -> str:
    letters = ""
    n = col
    while n > 0:
        n, rem = divmod(n - 1, 26)
        letters = chr(ord("A") + rem) + letters
    return f"{letters}{row}"


def main(json_path):
    payload = json.load(open(json_path, encoding="utf-8"))
    rewrites = payload["rewrites"]
    ws = open_sheet().worksheet(CONCEPTS_TAB)
    headers = ws.row_values(1)
    title_col = headers.index("post_title_v2") + 1
    body_col = headers.index("final_draft_v2") + 1
    notes_col = headers.index("change_notes") + 1

    batch = []
    for row_str, data in rewrites.items():
        r = int(row_str)
        batch.append({"range": gspread_a1(r, title_col), "values": [[data["post_title_v2"]]]})
        batch.append({"range": gspread_a1(r, body_col), "values": [[data["final_draft_v2"]]]})
        batch.append({"range": gspread_a1(r, notes_col), "values": [[data["change_notes"]]]})

    print(f"Pushing {len(rewrites)} row(s) = {len(batch)} cells...")
    chunk_size = 60
    for i in range(0, len(batch), chunk_size):
        chunk = batch[i : i + chunk_size]
        ws.batch_update(chunk, value_input_option="RAW")
        print(f"  chunk {i // chunk_size + 1}/{(len(batch) + chunk_size - 1) // chunk_size}")
        time.sleep(0.3)
    print(f"Done. Rows: {sorted(int(k) for k in rewrites)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python push_batch_rewrites.py <batch_json_path>")
        sys.exit(1)
    main(sys.argv[1])
