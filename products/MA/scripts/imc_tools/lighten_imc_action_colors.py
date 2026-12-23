"""
Format-only fix: the table restructure used too many stacked dark-blue bars
(SEC navy + SUB blue + T2H dark-blue all similar weight) -> looks heavy/
oppressive. Lighten hierarchy: SEC stays navy (rare, top-level only), SUB
loses its color bar (plain bold text on white), T2H/T3H become pale gray
(not dark blue), T2R/T3R label column becomes plain white+bold (not
saturated blue-pale). No values/merges touched, only backgroundColor/
textFormat on the same already-written rows.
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
start0 = header_row0 + 1
end0 = next_header_row0
print(f"Range: sheet rows {start0+1}..{end0}")

def rgb_hex(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2],16)/255, "green": int(h[2:4],16)/255, "blue": int(h[4:6],16)/255}

NAVY = rgb_hex("0c458a"); PAPER = rgb_hex("FFFFFF"); INK = rgb_hex("1B1B1A")
GRAY_LT = {"red":0.95,"green":0.96,"blue":0.97}
RED = rgb_hex("D9362A"); YELLOW_BG = rgb_hex("FFF3CD")

# Known literal texts to classify each row by its column-B value (exact match from the content we wrote)
SEC_TEXTS = {"Marketing — Booking UGC/KOC","Marketing — Partnership/Spark Ads","Product — Idea inapp","Kế hoạch triển khai"}
SUB_TEXTS = {
    "Hình mẫu theo nhóm",
    "Công thức nội dung bắt buộc — 3 nhịp (để hàng loạt video nhỏ vẫn cộng dồn thành đúng 1 hình ảnh thương hiệu \"Trợ thủ\", không rời rạc)",
}
T2H_TEXTS = {"Nhóm","Nhịp","Vận hành booking","Tiêu chí","Bước","Mục tiêu","Bộ phận"}
T3H_TEXTS = {"Phase"}
WARN_TEXTS = {"Rủi ro"}

requests = []
for i in range(start0, end0):
    row = values[i] if i < len(values) else []
    b = str(row[1]).strip() if len(row) > 1 else ""
    if not b:
        continue
    if b in SEC_TEXTS:
        continue  # keep navy as-is, it's the correct top-level divider
    if b in SUB_TEXTS:
        requests.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":i,"endRowIndex":i+1,"startColumnIndex":1,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":True,"fontSize":10,"foregroundColor":NAVY,"italic":True},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
        continue
    if b in WARN_TEXTS:
        continue  # keep red/yellow, meant to stand out
    if b in T2H_TEXTS or b in T3H_TEXTS:
        # table header row: pale gray, not dark blue
        ncols = 3 if b in T3H_TEXTS else 2
        for c in range(1, 1+ncols):
            requests.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":i,"endRowIndex":i+1,"startColumnIndex":c,"endColumnIndex":c+1},
                "cell":{"userEnteredFormat":{"backgroundColor":GRAY_LT,"textFormat":{"bold":True,"foregroundColor":NAVY},"wrapStrategy":"WRAP"}},
                "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
        continue
    # otherwise: a data row (T2R/T3R) — label column (B, or B+C for T3R) = plain white + bold ink, no saturated bg
    is_t3r = len(row) > 3 and str(row[3]).strip() != "" and b not in T2H_TEXTS
    ncols_label = 2 if is_t3r else 1
    requests.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":i,"endRowIndex":i+1,"startColumnIndex":1,"endColumnIndex":1+ncols_label},
        "cell":{"userEnteredFormat":{"backgroundColor":GRAY_LT,"textFormat":{"bold":True,"foregroundColor":INK},"wrapStrategy":"WRAP","verticalAlignment":"TOP"}},
        "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})

print(f"Requests: {len(requests)}")
BS = 50
for i in range(0, len(requests), BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests": requests[i:i+BS]}).execute()
print("Done")
print(f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={TARGET_GID}")
