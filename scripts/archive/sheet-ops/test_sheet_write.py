"""Test write 1 row sample concept vào Content distribution tab.

Usage:
    python scripts/test_sheet_write.py
"""
import io
import sys
from datetime import datetime

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB, SHEET_ID


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)

    # Sample concept Minh Anh — Concept 2 (n2-resource-ask)
    sample_draft = (
        "Hi ace, em sv năm 4 Ngoại thương đang luyện N2 chuẩn bị MEXT 2026 ngành Business ạ. "
        "Mock N2 lần gần nhất em được 78/180 huhu :v yếu nhất khúc đọc hiểu kinh tế/business kiểu mấy "
        "từ chuyên ngành như 株主, 配当, M&A em mãi ko thuộc luôn. [TEST ROW — XÓA SAU KHI VERIFY]"
    )

    test_row = [
        "TEST-001",                          # A: id
        "1",                                 # B: persona_id
        "Minh Anh",                          # C: persona_name
        "du-hoc-nhat",                       # D: cohort
        "JLPT Pre",                          # E: pillar
        "JP-09",                             # F: topic_id (Vocab kinh tế)
        "n2-resource-ask",                   # G: concept_name
        "1",                                 # H: sequence
        sample_draft,                        # I: final_draft
        "",                                  # J: char_count (auto formula)
        "ask",                               # K: hook_angle
        "comment",                           # L: engagement_target
        "2026-05-07",                        # M: date_rec (YYYY-MM-DD)
        "20:30",                             # N: time_rec (HH:MM 24h)
        "draft",                             # O: status
        "",                                  # P: user_reviewed_at
        "",                                  # Q: posted_at
        "",                                  # R: link_to_post
        "",                                  # S: comments
        "",                                  # T: saves
        "",                                  # U: likes
        f"TEST WRITE — {datetime.now().isoformat(timespec='seconds')} — xóa row này sau verify",  # V: notes
    ]

    ws.append_row(test_row, value_input_option="USER_ENTERED")

    # Apply char_count formula to row vừa append
    next_row = len(ws.get_all_values())  # row mới nhất
    ws.update_acell(f"J{next_row}", f'=IF(I{next_row}="","",LEN(I{next_row}))')

    print(f"OK -- Test row appended at row {next_row}")
    print(f"View: https://docs.google.com/spreadsheets/d/{SHEET_ID}/edit#gid={ws.id}")
    print(f"\nVerify trên sheet:")
    print(f"  - Row {next_row} có 22 cột data")
    print(f"  - Cột J (char_count) auto fill ~430 chars")
    print(f"  - Cột M (date_rec) = 2026-05-07, N (time_rec) = 20:30 (24h)")
    print(f"  - Cột R (link_to_post) empty (sẽ fill khi user post)")
    print(f"  - Run delete_test_rows.py sau verify để cleanup")


if __name__ == "__main__":
    main()
