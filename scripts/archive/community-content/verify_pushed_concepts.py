"""Verify concepts đã push lên sheet — check id + sequence + char_count + final_draft preview."""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)

    rows = ws.get_all_values()
    headers = rows[0]
    data_rows = rows[1:]

    print(f"Tab: {CONCEPTS_TAB} — {len(data_rows)} concept rows\n")

    for r_idx, row in enumerate(data_rows, 2):
        # Map row to dict
        d = dict(zip(headers, row))
        print(f"=== Row {r_idx}: {d['id']} ===")
        print(f"  persona: #{d['persona_id']} {d['persona_name']} ({d['cohort']})")
        print(f"  pillar: {d['pillar']}  |  topic_id: {d['topic_id']}")
        print(f"  concept: {d['concept_name']}  |  sequence: {d['sequence']}")
        print(f"  hook: {d['hook_angle']}  |  target: {d['engagement_target']}")
        print(f"  schedule: {d['date_rec']} {d['time_rec']}")
        print(f"  status: {d['status']}")
        print(f"  char_count: {d['char_count']}")
        # Preview first 200 chars of final_draft
        draft_preview = d['final_draft'][:200].replace("\n", " ⏎ ")
        print(f"  draft preview: {draft_preview}...")
        print()


if __name__ == "__main__":
    main()
