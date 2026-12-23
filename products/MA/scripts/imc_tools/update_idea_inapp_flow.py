import sys
if sys.platform=="win32": sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
from google.oauth2 import service_account
from googleapiclient.discovery import build

SA_PATH = Path("config/sa-workspace.json")
SPREADSHEET_ID = "15st12GQiNHXRVBJhdXzz3ul4AKF3xLjDvuT0Rk3NRuw"
TARGET_GID = 375986531
creds = service_account.Credentials.from_service_account_file(str(SA_PATH), scopes=["https://www.googleapis.com/auth/spreadsheets"])
service = build("sheets", "v4", credentials=creds)
sheets = service.spreadsheets()
sheet_name = "IMC Plan"

resp = sheets.values().get(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'!A1:D200").execute()
values = resp.get("values", [])

START_TEXT = "Bước"  # header row right after "Product — Idea inapp"
END_TEXT = "Kế hoạch triển khai"

prod_sec_row0 = next(i for i,row in enumerate(values) if row and any(str(c).strip()=="Product — Idea inapp" for c in row))
start0 = prod_sec_row0 + 1  # the 'Buoc'/'Noi dung' header row
end0 = next(i for i in range(start0+1,len(values)) if values[i] and any(str(c).strip()==END_TEXT for c in values[i]))
count = end0 - start0
print(f"Replacing rows {start0+1}..{end0} ({count} rows)")

def rgb_hex(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2],16)/255, "green": int(h[2:4],16)/255, "blue": int(h[4:6],16)/255}
NAVY = rgb_hex("0c458a"); PAPER = rgb_hex("FFFFFF"); INK = rgb_hex("1B1B1A")
GRAY_LT = {"red":0.95,"green":0.96,"blue":0.97}

splash = ('Maziiko tự giới thiệu, đặt đúng vai trò Trợ thủ ngay từ đầu:\n'
          'VN: "Mình là Maziiko — Trợ thủ tiếng Nhật của bạn."\n'
          'EN: "I\'m Maziiko — Your Go-To Japanese Assistant."\n'
          'TW: "我是 Maziiko — 你的日文好幫手！"')

aha_en = ('1 câu chuyện liên tục, mỗi bước 1 chạm/vài giây, luôn có nút Bỏ qua:\n'
          '1) Gõ bàn phím tra 1 chữ dễ → thấy nghĩa\n'
          '2) Gặp Kanji khó không gõ được → vẽ tay tra (nối liền bước 1, đúng hành vi thật: gõ được thì gõ, không thì vẽ)\n'
          '3) Chạm "Lưu" ngay dưới kết quả → vào Sổ tay\n'
          '4) Hệ thống tự hiện 1 thẻ flashcard ôn từ vừa lưu — quẹt 1 cái là xong (không phải cả bài ôn)\n'
          '5) Gặp cả câu/đoạn dài hơn → Dịch văn bản → thấy bản dịch\n'
          '6) Gợi ý nhẹ "Thử nói câu này" → Luyện nói AI, 1 câu ngắn có phản hồi ngay\n'
          '7) 1 câu hỏi nhanh kiểu JLPT (không phải cả đề) — nếm thử Thi thử JLPT\n'
          'Tổng ~30-45 giây nếu làm đủ; bấm "Bỏ qua" giữa chừng vẫn được, không ép đủ 7 bước.')

aha_tw = ('Cùng nguyên tắc 1 câu chuyện liên tục, mỗi bước vài giây, có nút Bỏ qua:\n'
          'Tra từ → Lưu vào Sổ tay → Ôn tập Sổ tay → AI Mode')

emotion = ('VN: "Cuộc sống ở Nhật giờ dễ dàng hơn nhiều rồi — cùng Maziiko tận hưởng trọn vẹn nhé!"\n'
           'EN: "Life in Japan just got a whole lot easier — let\'s make the most of it together with Maziiko!"\n'
           'TW: "在日本的生活，從現在起更輕鬆 — 和 Maziiko 一起好好享受吧！"')

sale = ('🎁 "Quà chào người mới: mở khoá [Sổ tay không giới hạn / Luyện thi JLPT đầy đủ / AI Mode không giới hạn] '
        'miễn phí trong những ngày đầu làm quen với Mazii." — số ngày/cơ chế cụ thể để Monetization chốt, đây chỉ là hướng thông điệp.')

tw_push = ('Push notification nhắc ôn từ đã lưu — vá lỗ hổng rơi rụng đã đo được '
           '(lưu từ tích cực nhưng gần như không quay lại ôn, khác hẳn nhóm EN).')

content = [
    ("T2H", "Bước", "Nội dung"),
    ("T2R", "0. Splash", splash),
    ("T2R", "1. Aha moment — nhóm EN/ID/MY/NE", aha_en),
    ("T2R", "1. Aha moment — nhóm TW", aha_tw),
    ("T2R", "2. Chốt cảm xúc", emotion),
    ("T2R", "3. Sale NU", sale),
    ("T2R", "Riêng Đài Loan", tw_push),
    ("BLANK",),
    ("BLANK",),
]
N = len(content)
print("N=", N)

sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
    {"deleteDimension":{"range":{"sheetId":TARGET_GID,"dimension":"ROWS","startIndex":start0,"endIndex":start0+count}}}
]}).execute()
sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
    {"insertDimension":{"range":{"sheetId":TARGET_GID,"dimension":"ROWS","startIndex":start0,"endIndex":start0+N},"inheritFromBefore":False}}
]}).execute()
print(f"Replaced {count} rows with {N} rows")

ROWS, FMT, MERGE = [], [], []
def abs_row(i): return start0 + i

for i, item in enumerate(content):
    r = abs_row(i)
    kind = item[0]
    if kind == "BLANK":
        ROWS.append(["", "", "", ""])
    elif kind == "T2H":
        a,b = item[1], item[2]
        ROWS.append(["", a, b, ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        for c0,c1 in [(1,2),(2,4)]:
            FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":c0,"endColumnIndex":c1},
                "cell":{"userEnteredFormat":{"backgroundColor":GRAY_LT,"textFormat":{"bold":True,"foregroundColor":NAVY},"wrapStrategy":"WRAP"}},
                "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "T2R":
        a,b = item[1], item[2]
        ROWS.append(["", a, b, ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":True,"foregroundColor":INK},"wrapStrategy":"WRAP","verticalAlignment":"TOP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":False,"foregroundColor":INK},"wrapStrategy":"WRAP","verticalAlignment":"TOP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})

assert len(ROWS)==N
start_a1 = start0 + 1
sheets.values().update(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'!A{start_a1}",
    valueInputOption="USER_ENTERED", body={"values": ROWS}).execute()
print(f"Wrote {len(ROWS)} rows at sheet row {start_a1}")

BS=50
for i in range(0,len(MERGE),BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests": MERGE[i:i+BS]}).execute()
for i in range(0,len(FMT),BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests": FMT[i:i+BS]}).execute()
print("Merged + formatted")

border = {"style":"SOLID","width":1,"color":{"red":0.85,"green":0.86,"blue":0.88}}
sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
    {"updateBorders":{"range":{"sheetId":TARGET_GID,"startRowIndex":start0,"endRowIndex":start0+N-2,"startColumnIndex":1,"endColumnIndex":4},
     "top":border,"bottom":border,"left":border,"right":border,"innerHorizontal":border,"innerVertical":border}}
]}).execute()
sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[{"repeatCell":{
    "range":{"sheetId":TARGET_GID,"startRowIndex":start0,"endRowIndex":start0+N,"startColumnIndex":4,"endColumnIndex":15},
    "cell":{"userEnteredFormat":{}}, "fields":"userEnteredFormat"}}]}).execute()
print("Borders + cleanup done")
print(f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={TARGET_GID}")
