"""Setup tab 'Content distribution' với 22-col schema headers + format + data validation.

Chỉ chạy khi init tab hoặc khi schema thay đổi. Sau đó scripts khác push concepts vào dùng schema này.

Usage:
    python scripts/setup_distribution_tab.py            # interactive (prompt confirm)
    python scripts/setup_distribution_tab.py --force    # auto-override (CI / migration)
"""
import io
import sys

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2]))  # scripts/ root (kept shared libs)
from sheet_config import open_sheet, CONCEPTS_TAB, CONCEPTS_HEADERS, MAZII_COMMUNITY_TOPICS

FORCE = "--force" in sys.argv


def column_letter(n):
    """1 -> A, 26 -> Z, 27 -> AA, etc."""
    result = ""
    while n > 0:
        n, r = divmod(n - 1, 26)
        result = chr(65 + r) + result
    return result


def main():
    sheet = open_sheet()
    ws = sheet.worksheet(CONCEPTS_TAB)

    # Check existing headers
    existing = ws.row_values(1)
    if existing == CONCEPTS_HEADERS:
        print(f"OK -- Headers already match. Tab '{CONCEPTS_TAB}' ready.")
        return

    if existing:
        print(f"WARNING -- Existing headers detected (will be overwritten):")
        print(f"  Old: {existing}")
        print(f"  New: {CONCEPTS_HEADERS}")
        if not FORCE:
            confirm = input("Override headers? (yes/no): ").strip().lower()
            if confirm != "yes":
                print("Aborted.")
                return
        else:
            print("[--force flag] Overriding without prompt.")

    # Write headers
    last_col_letter = column_letter(len(CONCEPTS_HEADERS))  # V (22 cols)
    ws.update(values=[CONCEPTS_HEADERS], range_name=f"A1:{last_col_letter}1")
    print(f"  [+] Headers written A1:{last_col_letter}1 ({len(CONCEPTS_HEADERS)} cols)")

    # Format header row: bold + background
    ws.format(f"A1:{last_col_letter}1", {
        "textFormat": {"bold": True, "foregroundColor": {"red": 1, "green": 1, "blue": 1}},
        "backgroundColor": {"red": 0.2, "green": 0.3, "blue": 0.5},
        "horizontalAlignment": "CENTER",
    })
    print(f"  [+] Header row formatted (bold white text on dark blue)")

    # Freeze top row
    sheet.batch_update({"requests": [{
        "updateSheetProperties": {
            "properties": {"sheetId": ws.id, "gridProperties": {"frozenRowCount": 1}},
            "fields": "gridProperties.frozenRowCount"
        }
    }]})
    print(f"  [+] Top row frozen")

    # Set char_count formula in row 2 (template, will copy down when data added)
    # J2 = =IF(I2="","",LEN(I2))
    # ws.update_acell("J2", '=IF(I2="","",LEN(I2))')

    # Data validation cho cột H (hook_angle), L (engagement_target), N (status)
    # Use batch_update format
    validation_requests = []

    # hook_angle (col K, index 10)
    validation_requests.append({
        "setDataValidation": {
            "range": {"sheetId": ws.id, "startRowIndex": 1, "endRowIndex": 1000,
                      "startColumnIndex": 10, "endColumnIndex": 11},
            "rule": {
                "condition": {
                    "type": "ONE_OF_LIST",
                    "values": [{"userEnteredValue": v} for v in
                               ["ask", "vulnerability", "utility", "tag-mechanic", "story"]]
                },
                "showCustomUi": True,
                "strict": False,
            }
        }
    })

    # engagement_target (col L, index 11)
    validation_requests.append({
        "setDataValidation": {
            "range": {"sheetId": ws.id, "startRowIndex": 1, "endRowIndex": 1000,
                      "startColumnIndex": 11, "endColumnIndex": 12},
            "rule": {
                "condition": {
                    "type": "ONE_OF_LIST",
                    "values": [{"userEnteredValue": v} for v in ["comment", "save", "both"]]
                },
                "showCustomUi": True,
                "strict": False,
            }
        }
    })

    # status (col O, index 14 — shifted +1 do thêm date_rec/time_rec split)
    validation_requests.append({
        "setDataValidation": {
            "range": {"sheetId": ws.id, "startRowIndex": 1, "endRowIndex": 1000,
                      "startColumnIndex": 14, "endColumnIndex": 15},
            "rule": {
                "condition": {
                    "type": "ONE_OF_LIST",
                    "values": [{"userEnteredValue": v} for v in
                               ["draft", "pending review", "approved", "posted", "archived", "rejected"]]
                },
                "showCustomUi": True,
                "strict": False,
            }
        }
    })

    # Format date_rec (col M, index 12) as DATE YYYY-MM-DD
    validation_requests.append({
        "repeatCell": {
            "range": {"sheetId": ws.id, "startRowIndex": 1, "endRowIndex": 1000,
                      "startColumnIndex": 12, "endColumnIndex": 13},
            "cell": {"userEnteredFormat": {"numberFormat": {"type": "DATE", "pattern": "yyyy-mm-dd"}}},
            "fields": "userEnteredFormat.numberFormat",
        }
    })

    # Format time_rec (col N, index 13) as TIME 24h HH:mm
    validation_requests.append({
        "repeatCell": {
            "range": {"sheetId": ws.id, "startRowIndex": 1, "endRowIndex": 1000,
                      "startColumnIndex": 13, "endColumnIndex": 14},
            "cell": {"userEnteredFormat": {"numberFormat": {"type": "TIME", "pattern": "HH:mm"}}},
            "fields": "userEnteredFormat.numberFormat",
        }
    })

    # community_topic (col W, index 22) — Mazii Community 17 topics
    validation_requests.append({
        "setDataValidation": {
            "range": {"sheetId": ws.id, "startRowIndex": 1, "endRowIndex": 1000,
                      "startColumnIndex": 22, "endColumnIndex": 23},
            "rule": {
                "condition": {
                    "type": "ONE_OF_LIST",
                    "values": [{"userEnteredValue": v} for v in MAZII_COMMUNITY_TOPICS]
                },
                "showCustomUi": True,
                "strict": False,
            }
        }
    })

    sheet.batch_update({"requests": validation_requests})
    print(f"  [+] Data validation set cho cột K (hook_angle), L (engagement_target), O (status), W (community_topic — 17 Mazii topics)")
    print(f"  [+] Format: M (date_rec) = yyyy-mm-dd, N (time_rec) = HH:mm 24h")

    print(f"\nDone. Tab '{CONCEPTS_TAB}' ready với 24-col schema.")
    print(f"View: https://docs.google.com/spreadsheets/d/{ws.spreadsheet.id}/edit#gid={ws.id}")


if __name__ == "__main__":
    main()
