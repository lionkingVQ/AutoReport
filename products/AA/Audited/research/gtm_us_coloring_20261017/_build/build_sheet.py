#!/usr/bin/env python3
"""Dựng Google Sheet từ spec JSON bằng service account (ghi vào Shared Drive).

Dùng:
  python -I -X utf8 build_sheet.py --spec spec.json --sa "D:/eUp Workspace/arch/config/sa-workspace.json" \
      [--parent <folderId|driveId>] [--sheet-id <id>]   # có --sheet-id thì dựng lại file đó (xoá tab cũ)

Spec:
{
 "title": "...",
 "tabs": [
   {"name": "Quyết định", "widths": [180, 320, ...], "freeze": 0,
    "rows": [ {"cells": ["a","b"], "style": "title|subtitle|section|header|body|note|input", "height": 21 }, ... ],
    "numfmt": [ {"range": "B5:B9", "pattern": "$#,##0.00"} ],
    "validation_note": null }
 ]
}
Ô bắt đầu bằng "=" được ghi dạng công thức (USER_ENTERED).
"""
import argparse
import json
import sys

from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/drive", "https://www.googleapis.com/auth/spreadsheets"]

RGB = lambda h: {"red": int(h[1:3], 16) / 255, "green": int(h[3:5], 16) / 255, "blue": int(h[5:7], 16) / 255}

STYLES = {
    "title":    dict(bold=True, size=16, bg=None, fg="#1A1A1A", wrap=False),
    "subtitle": dict(bold=False, italic=True, size=10, bg=None, fg="#555555", wrap=False),
    "section":  dict(bold=True, size=12, bg="#DCE6F2", fg="#14324F", wrap=False),
    "header":   dict(bold=True, size=10, bg="#EDEFF2", fg="#1A1A1A", wrap=True, border=True),
    "body":     dict(bold=False, size=10, bg=None, fg="#1A1A1A", wrap=True),
    "note":     dict(bold=False, italic=True, size=9, bg=None, fg="#666666", wrap=True),
    "input":    dict(bold=False, size=10, bg="#FFF7D6", fg="#1A1A1A", wrap=True),   # ô nhập giả định
    "total":    dict(bold=True, size=10, bg="#F3F3F3", fg="#1A1A1A", wrap=True),
}


def services(sa_path):
    creds = service_account.Credentials.from_service_account_file(sa_path, scopes=SCOPES)
    drive = build("drive", "v3", credentials=creds, cache_discovery=False)
    sheets = build("sheets", "v4", credentials=creds, cache_discovery=False)
    return drive, sheets


def a1_col(n):  # 0 -> A
    s = ""
    n += 1
    while n:
        n, r = divmod(n - 1, 26)
        s = chr(65 + r) + s
    return s


def parse_a1(rng):
    """'B5:C9' -> (row0, row1_excl, col0, col1_excl)"""
    import re
    m = re.match(r"^([A-Z]+)(\d+):([A-Z]+)(\d+)$", rng)
    if not m:
        raise ValueError(f"range không hợp lệ: {rng}")

    def col(x):
        n = 0
        for ch in x:
            n = n * 26 + (ord(ch) - 64)
        return n - 1
    return int(m.group(2)) - 1, int(m.group(4)), col(m.group(1)), col(m.group(3)) + 1


def create_sheet(drive, title, parent):
    body = {"name": title, "mimeType": "application/vnd.google-apps.spreadsheet", "parents": [parent]}
    f = drive.files().create(body=body, fields="id,webViewLink", supportsAllDrives=True).execute()
    return f["id"], f["webViewLink"]


def build_spec_requests(sheet_meta_ids, spec):
    """Trả (requests, value_data). sheet_meta_ids: list sheetId theo thứ tự tab."""
    reqs = []
    values = []
    for tab, sid in zip(spec["tabs"], sheet_meta_ids):
        rows = tab["rows"]
        ncols = max((len(r["cells"]) for r in rows), default=1)
        # độ rộng cột
        for i, w in enumerate(tab.get("widths", [])):
            reqs.append({"updateDimensionProperties": {
                "range": {"sheetId": sid, "dimension": "COLUMNS", "startIndex": i, "endIndex": i + 1},
                "properties": {"pixelSize": w}, "fields": "pixelSize"}})
        # freeze
        reqs.append({"updateSheetProperties": {
            "properties": {"sheetId": sid, "gridProperties": {"frozenRowCount": tab.get("freeze", 0)}},
            "fields": "gridProperties.frozenRowCount"}})
        # giá trị
        grid = []
        for r in rows:
            cells = list(r["cells"]) + [""] * (ncols - len(r["cells"]))
            grid.append(cells)
        values.append({"range": f"'{tab['name']}'!A1", "values": grid})
        # định dạng theo dòng
        for ri, r in enumerate(rows):
            st = STYLES.get(r.get("style", "body"), STYLES["body"])
            fmt = {
                "textFormat": {"bold": st.get("bold", False), "italic": st.get("italic", False),
                               "fontSize": st.get("size", 10), "foregroundColor": RGB(st["fg"])},
                "verticalAlignment": "TOP",
                "wrapStrategy": "WRAP" if st.get("wrap") else "OVERFLOW_CELL",
            }
            fields = "userEnteredFormat(textFormat,verticalAlignment,wrapStrategy"
            if st.get("bg"):
                fmt["backgroundColor"] = RGB(st["bg"])
                fields += ",backgroundColor"
            if st.get("border"):
                fmt["borders"] = {"bottom": {"style": "SOLID", "color": RGB("#9AA0A6")}}
                fields += ",borders"
            fields += ")"
            reqs.append({"repeatCell": {
                "range": {"sheetId": sid, "startRowIndex": ri, "endRowIndex": ri + 1,
                          "startColumnIndex": 0, "endColumnIndex": ncols},
                "cell": {"userEnteredFormat": fmt}, "fields": fields}})
            if r.get("height"):
                reqs.append({"updateDimensionProperties": {
                    "range": {"sheetId": sid, "dimension": "ROWS", "startIndex": ri, "endIndex": ri + 1},
                    "properties": {"pixelSize": r["height"]}, "fields": "pixelSize"}})
        # định dạng số
        for nf in tab.get("numfmt", []):
            r0, r1, c0, c1 = parse_a1(nf["range"])
            reqs.append({"repeatCell": {
                "range": {"sheetId": sid, "startRowIndex": r0, "endRowIndex": r1,
                          "startColumnIndex": c0, "endColumnIndex": c1},
                "cell": {"userEnteredFormat": {"numberFormat": {"type": nf.get("type", "NUMBER"),
                                                                "pattern": nf["pattern"]}}},
                "fields": "userEnteredFormat.numberFormat"}})
        # ô nhập giả định (tô vàng) theo danh sách range
        for rng in tab.get("input_ranges", []):
            r0, r1, c0, c1 = parse_a1(rng)
            reqs.append({"repeatCell": {
                "range": {"sheetId": sid, "startRowIndex": r0, "endRowIndex": r1,
                          "startColumnIndex": c0, "endColumnIndex": c1},
                "cell": {"userEnteredFormat": {"backgroundColor": RGB(STYLES["input"]["bg"])}},
                "fields": "userEnteredFormat.backgroundColor"}})
    return reqs, values


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--sa", required=True)
    ap.add_argument("--parent", default=None, help="id thư mục/Shared Drive để tạo file mới")
    ap.add_argument("--sheet-id", default=None, help="dựng lại file đã có")
    a = ap.parse_args()

    spec = json.load(open(a.spec, encoding="utf-8"))
    drive, sheets = services(a.sa)

    if a.sheet_id:
        sid, link = a.sheet_id, f"https://docs.google.com/spreadsheets/d/{a.sheet_id}/edit"
    else:
        if not a.parent:
            sys.exit("thiếu --parent khi tạo file mới")
        sid, link = create_sheet(drive, spec["title"], a.parent)

    meta = sheets.spreadsheets().get(spreadsheetId=sid, fields="sheets(properties(sheetId,title))").execute()
    existing = [s["properties"] for s in meta["sheets"]]

    # bước 1: tạo đủ tab (đặt tên tạm để tránh trùng), xoá tab thừa
    pre = []
    names = [t["name"] for t in spec["tabs"]]
    # đổi tên tab hiện có thành tên tạm
    for i, p in enumerate(existing):
        pre.append({"updateSheetProperties": {"properties": {"sheetId": p["sheetId"], "title": f"__tmp{i}"},
                                              "fields": "title"}})
    sheets.spreadsheets().batchUpdate(spreadsheetId=sid, body={"requests": pre}).execute() if pre else None
    reqs = []
    keep = []
    for i, n in enumerate(names):
        if i < len(existing):
            keep.append(existing[i]["sheetId"])
            reqs.append({"updateSheetProperties": {"properties": {"sheetId": existing[i]["sheetId"], "title": n},
                                                   "fields": "title"}})
        else:
            reqs.append({"addSheet": {"properties": {"title": n}}})
    for p in existing[len(names):]:
        reqs.append({"deleteSheet": {"sheetId": p["sheetId"]}})
    res = sheets.spreadsheets().batchUpdate(spreadsheetId=sid, body={"requests": reqs}).execute()
    meta = sheets.spreadsheets().get(spreadsheetId=sid, fields="sheets(properties(sheetId,title))").execute()
    by_title = {s["properties"]["title"]: s["properties"]["sheetId"] for s in meta["sheets"]}
    ids = [by_title[n] for n in names]

    # bước 2: xoá nội dung/định dạng cũ rồi ghi mới
    clear = [{"updateCells": {"range": {"sheetId": i}, "fields": "userEnteredValue,userEnteredFormat"}} for i in ids]
    sheets.spreadsheets().batchUpdate(spreadsheetId=sid, body={"requests": clear}).execute()

    reqs, values = build_spec_requests(ids, spec)
    # ghi giá trị trước (USER_ENTERED để công thức chạy), rồi định dạng
    sheets.spreadsheets().values().batchUpdate(
        spreadsheetId=sid, body={"valueInputOption": "USER_ENTERED", "data": values}).execute()
    # chia nhỏ request định dạng cho khỏi quá lớn
    for i in range(0, len(reqs), 400):
        sheets.spreadsheets().batchUpdate(spreadsheetId=sid, body={"requests": reqs[i:i + 400]}).execute()

    print(json.dumps({"spreadsheetId": sid, "url": link, "tabs": names}, ensure_ascii=False))


if __name__ == "__main__":
    main()
