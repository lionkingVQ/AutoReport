"""Dump toàn bộ content distribution rows (105 rows × 24 cols) ra JSON để xử lý local."""
import io
import json
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB

OUT = Path(__file__).resolve().parent.parent / "Raw Data" / "_filtered" / "concepts_full_dump.json"


def main():
    ws = open_sheet().worksheet(CONCEPTS_TAB)
    rows = ws.get_all_values()
    headers = rows[0]
    data = []
    for r_idx, row in enumerate(rows[1:], 2):
        d = dict(zip(headers, row))
        d["_row"] = r_idx
        data.append(d)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"headers": headers, "rows": data}, f, ensure_ascii=False, indent=2)
    print(f"Dumped {len(data)} rows -> {OUT}")
    print(f"Reviewed (col P non-empty): {sum(1 for d in data if (d.get('user_reviewed_at') or '').strip())}")


if __name__ == "__main__":
    main()
