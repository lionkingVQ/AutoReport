"""Add 2 cột email + access_key vào Personas tab — cho user đồng ý Mazii auto-post.

Personas tab hiện có:
- Row 1: title
- Row 2: subtitle
- Row 5: archetype legend
- Row 7: headers (cols B-S: # / Tên / Tuổi / Location / Nghề nghiệp / Archetype /
  Mục đích học / Level hiện tại / Target / Timeline / Pain points / Learning behavior /
  Budget/tháng / Commitment / Paywall trigger / Content angle / Role trong community /
  Topic post/hỏi in-app)
- Row 8-27: 20 personas data

Em add 2 cols mới sau "Topic post/hỏi in-app":
- Col T (header row 7): "email" — email user (để Mazii noti khi content sẵn sàng review)
- Col U (header row 7): "access_key" — token user generate để authorize Mazii
  auto-post lên Mazii Community in-app sau khi approve content.
  Nếu empty = user CHƯA opt-in auto-post, Mazii chỉ remind user tự post.

Usage:
    python scripts/add_personas_consent_cols.py
"""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet


PERSONAS_TAB = "Personas"
HEADER_ROW = 7  # Row có headers existing
NEW_HEADERS = ["email", "access_key"]
START_COL = "T"  # Col mới sau "Topic post/hỏi in-app" (col S)


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(PERSONAS_TAB)

    # Check existing row 7 cols
    headers_row = ws.row_values(HEADER_ROW)
    print(f"Current row {HEADER_ROW} headers ({len(headers_row)} cols):")
    for i, h in enumerate(headers_row, 1):
        print(f"  Col {chr(64+i)}: '{h}'")

    # Last existing col index
    last_col_idx = len(headers_row)
    new_col_T = chr(65 + last_col_idx)      # next col after last
    new_col_U = chr(65 + last_col_idx + 1)

    print(f"\nAdding new headers:")
    print(f"  Col {new_col_T}{HEADER_ROW}: '{NEW_HEADERS[0]}'")
    print(f"  Col {new_col_U}{HEADER_ROW}: '{NEW_HEADERS[1]}'")

    # Write new headers
    ws.update(
        values=[NEW_HEADERS],
        range_name=f"{new_col_T}{HEADER_ROW}:{new_col_U}{HEADER_ROW}",
    )

    # Format new headers same style as existing (try to match — bold + colored)
    ws.format(f"{new_col_T}{HEADER_ROW}:{new_col_U}{HEADER_ROW}", {
        "textFormat": {"bold": True},
        "horizontalAlignment": "CENTER",
    })

    print(f"\nDone. Personas tab now có {last_col_idx + 2} cols.")
    print(f"View: https://docs.google.com/spreadsheets/d/{ws.spreadsheet.id}/edit#gid={ws.id}")
    print(f"\nNote:")
    print(f"  - email: input email user để Mazii noti khi content sẵn sàng review")
    print(f"  - access_key: token user generate để Mazii auto-post (sau approve)")
    print(f"  - Nếu access_key empty = user CHƯA opt-in auto-post, Mazii chỉ remind user tự post")


if __name__ == "__main__":
    main()
