"""
Fix: value cells in the 'Chien luoc hanh dong' section render with invisible
text (white-on-white) because the previous format write omitted textFormat,
so cells inherited a stale white foreground. This re-applies FULL correct
formatting (always explicit foregroundColor) to the exact same rows, using
the same content-type sequence as the write script. Values/merges untouched.
"""
import sys
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SA_PATH = ROOT / "config" / "sa-workspace.json"
SPREADSHEET_ID = "15st12GQiNHXRVBJhdXzz3ul4AKF3xLjDvuT0Rk3NRuw"
TARGET_GID = 375986531

from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
creds = service_account.Credentials.from_service_account_file(str(SA_PATH), scopes=SCOPES)
service = build("sheets", "v4", credentials=creds)
sheets = service.spreadsheets()

meta = sheets.get(spreadsheetId=SPREADSHEET_ID).execute()
sheet_name = next(s["properties"]["title"] for s in meta["sheets"] if s["properties"]["sheetId"] == TARGET_GID)

resp = sheets.values().get(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'!A1:D400").execute()
values = resp.get("values", [])

HEADER_TEXT = "Chiến lược hành động"
NEXT_HEADER_TEXT = "Nguồn"
header_row0 = next(i for i,row in enumerate(values) if row and any(str(c).strip()==HEADER_TEXT for c in row))
next_header_row0 = next(i for i in range(header_row0+1,len(values)) if values[i] and any(str(c).strip()==NEXT_HEADER_TEXT for c in values[i]))
old_content_start0 = header_row0 + 1
print(f"Content range: sheet rows {old_content_start0+1}..{next_header_row0}")

def rgb_hex(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2],16)/255, "green": int(h[2:4],16)/255, "blue": int(h[4:6],16)/255}

NAVY = rgb_hex("0c458a"); BLUE = rgb_hex("1371E2"); BLUE_PALE = rgb_hex("e7f1fc")
YELLOW_BG = rgb_hex("FFF3CD"); PAPER = rgb_hex("FFFFFF"); INK = rgb_hex("1B1B1A")

# Same content-type sequence as replace_imc_action_strategy.py (must match exactly, in order)
content = [
    ("BLANK",),
    ("SEC", None), ("LV", None, None), ("LV", None, None), ("LV", None, None),
    ("BLANK",),
    ("SEC", None), ("V1", None),
    ("BLANK",),
    ("SEC", None), ("LV", None, None), ("LV", None, None), ("LV", None, None),
    ("LV", None, None), ("LV", None, None), ("LV", None, None),
    ("BLANK",),
    ("SEC", None), ("TBLHDR", None), ("TBLROW", None), ("TBLROW", None),
    ("BLANK",),
    ("LV", None, None), ("LV", None, None), ("LV", None, None), ("WARN", None, None),
    ("BLANK",),
]

FMT = []
for i, item in enumerate(content):
    r = old_content_start0 + i
    kind = item[0]
    if kind == "BLANK":
        continue
    elif kind == "SEC":
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":BLUE,"textFormat":{"bold":True,"fontSize":11,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "V1":
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":False,"foregroundColor":INK},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "LV":
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":BLUE,"textFormat":{"bold":True,"foregroundColor":PAPER},"wrapStrategy":"WRAP","verticalAlignment":"MIDDLE"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":False,"foregroundColor":INK},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "WARN":
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":rgb_hex("D9362A"),"textFormat":{"bold":True,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":YELLOW_BG,"textFormat":{"bold":False,"foregroundColor":INK},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "TBLHDR":
        for c in range(1,3):
            FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":c,"endColumnIndex":c+1},
                "cell":{"userEnteredFormat":{"backgroundColor":BLUE,"textFormat":{"bold":True,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
                "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "TBLROW":
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":BLUE_PALE,"textFormat":{"bold":True,"foregroundColor":INK},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":BLUE_PALE,"textFormat":{"bold":False,"foregroundColor":INK},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})

print(f"FMT requests: {len(FMT)}")
BS = 50
for i in range(0, len(FMT), BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests": FMT[i:i+BS]}).execute()
print("Done")
print(f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={TARGET_GID}")
