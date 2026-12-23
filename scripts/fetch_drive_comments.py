"""Fetch threaded comments (Drive API) + cell notes (Sheets API) cho file Content distribution.

Threaded comments = comment dạng "thảo luận" (chuột phải > Comment).
Cell notes = note đính cell (chuột phải > Insert note).

Output: Raw Data/_filtered/sheet_comments_dump.json + console preview.
"""
import io
import json
import sys
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
sys.path.insert(0, str(Path(__file__).resolve().parent))
from product import file_prefix, focus, raw_dir  # noqa: E402


# Đường dẫn dữ liệu đi qua bộ giải phạm vi sản phẩm (scripts/product.py): gõ cứng
# "Raw Data/..." nghĩa là sản phẩm thứ hai đọc/ghi đúng chỗ của sản phẩm thứ nhất.
PROJECT = focus()

from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

from sheet_config import SERVICE_ACCOUNT_PATH, SHEET_ID, SCOPES, CONCEPTS_TAB

OUT = raw_dir("_filtered", "sheet_comments_dump.json", code=PROJECT)


def col_idx_to_letter(idx):
    """0-based index -> A, B, ..., Z, AA..."""
    letters = ""
    n = idx
    while True:
        letters = chr(ord("A") + n % 26) + letters
        n = n // 26 - 1
        if n < 0:
            break
    return letters


def main():
    creds = Credentials.from_service_account_file(str(SERVICE_ACCOUNT_PATH), scopes=SCOPES)

    # === 1. Drive comments (threaded) ===
    drive = build("drive", "v3", credentials=creds)
    print("Fetching Drive threaded comments...")
    drive_comments = []
    page_token = None
    while True:
        resp = drive.comments().list(
            fileId=SHEET_ID,
            fields="comments(id,content,quotedFileContent,anchor,author,createdTime,modifiedTime,resolved,replies(id,content,author,createdTime)),nextPageToken",
            pageSize=100,
            pageToken=page_token,
            includeDeleted=False,
        ).execute()
        drive_comments.extend(resp.get("comments", []))
        page_token = resp.get("nextPageToken")
        if not page_token:
            break

    print(f"  Found {len(drive_comments)} threaded comment thread(s).")

    # === 2. Cell notes (Sheets API) ===
    sheets = build("sheets", "v4", credentials=creds)
    print(f"\nFetching cell notes from ALL tabs...")
    meta = sheets.spreadsheets().get(
        spreadsheetId=SHEET_ID,
        fields="sheets(properties(title,sheetId,gridProperties),data(rowData(values(note,formattedValue,userEnteredValue))))",
    ).execute()

    cell_notes = []
    for sh in meta.get("sheets", []):
        title = sh["properties"]["title"]
        tab_count = 0
        for r_idx, row in enumerate(sh.get("data", [{}])[0].get("rowData", [])):
            for c_idx, cell in enumerate(row.get("values", [])):
                if cell.get("note"):
                    cell_notes.append({
                        "tab": title,
                        "row": r_idx + 1,
                        "col": col_idx_to_letter(c_idx),
                        "col_idx": c_idx,
                        "note": cell["note"],
                        "value_preview": (cell.get("formattedValue", "") or "")[:120],
                    })
                    tab_count += 1
        print(f"  [{title}] {tab_count} note(s)")
    print(f"  TOTAL: {len(cell_notes)} cell note(s).")

    # === Console preview ===
    if drive_comments:
        print("\n=== Sample threaded comment ===")
        c = drive_comments[0]
        print(f"  Anchor: {c.get('anchor')}")
        print(f"  Quoted: {(c.get('quotedFileContent') or {}).get('value', '')[:120]}")
        print(f"  Author: {(c.get('author') or {}).get('displayName')}")
        print(f"  Content: {c.get('content', '')[:300]}")
        print(f"  Replies: {len(c.get('replies', []))}")
        print(f"  Resolved: {c.get('resolved')}")

    if cell_notes:
        print("\n=== Sample cell note ===")
        n = cell_notes[0]
        print(f"  {n['col']}{n['row']} (value: {n['value_preview']})")
        print(f"  Note: {n['note'][:300]}")

    # === Dump ===
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({
            "drive_comments_count": len(drive_comments),
            "cell_notes_count": len(cell_notes),
            "drive_comments": drive_comments,
            "cell_notes": cell_notes,
        }, f, ensure_ascii=False, indent=2)
    print(f"\nDumped -> {OUT}")


if __name__ == "__main__":
    main()
