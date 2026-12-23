"""Pull tất cả content trong Content distribution + comment/notes của reviewer.
Output: list những row đã có review (status hoặc notes có data).
"""
import io
import json
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB

OUT = Path(__file__).resolve().parent.parent / "Raw Data" / "_filtered" / "review_comments_dump.json"


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)
    rows = ws.get_all_values()
    headers = rows[0]
    data = rows[1:]

    print(f"Headers ({len(headers)}): {headers}")
    print(f"Total data rows: {len(data)}")

    status_counts = {}
    reviewed = []
    for r_idx, row in enumerate(data, 2):
        d = dict(zip(headers, row))
        d["_row"] = r_idx
        s = (d.get("status", "") or "").strip().lower()
        status_counts[s or "(empty)"] = status_counts.get(s or "(empty)", 0) + 1
        notes = (d.get("notes", "") or "").strip()
        # Coi là 'reviewed' nếu có notes hoặc status != draft/empty
        if notes or s not in ("", "draft", "pending review"):
            reviewed.append(d)

    print("\nStatus distribution:")
    for k, v in sorted(status_counts.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")

    # Filter có notes (= comment review thực sự)
    with_notes = [c for c in reviewed if (c.get("notes") or "").strip()]
    print(f"\nReviewed (status changed OR has notes): {len(reviewed)}")
    print(f"  └─ With notes (real reviewer comment): {len(with_notes)}")

    # Sample đầu tiên
    if with_notes:
        print(f"\n=== First reviewed entry (row {with_notes[0]['_row']}) ===")
        for k, v in with_notes[0].items():
            if k.startswith("_"):
                continue
            preview = (v or "")[:200].replace("\n", " ⏎ ")
            if preview:
                print(f"  {k}: {preview}")

    # Dump full
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"headers": headers, "reviewed_with_notes": with_notes, "all_reviewed": reviewed}, f, ensure_ascii=False, indent=2)
    print(f"\nDumped -> {OUT}")


if __name__ == "__main__":
    main()
