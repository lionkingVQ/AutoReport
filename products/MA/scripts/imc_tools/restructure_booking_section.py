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

def rgb_hex(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2],16)/255, "green": int(h[2:4],16)/255, "blue": int(h[4:6],16)/255}
NAVY = rgb_hex("0c458a"); PAPER = rgb_hex("FFFFFF"); INK = rgb_hex("1B1B1A")
BLUE_PALE = rgb_hex("e7f1fc"); GRAY_FOOT = {"red":0.46,"green":0.46,"blue":0.46}

OLD_START0 = 53  # row 54
OLD_COUNT = 21   # rows 54..74

content = [
    ("SEC", "Marketing — Booking UGC/KOC"),
    ("SUBH", "Hình mẫu KOC/UGC"),
    ("T2R", "EN (gồm ID, MY, NE)", "Nhân viên/du học sinh được tin tưởng, giao việc quan trọng, tiến gần hơn công việc chính thức"),
    ("T2R", "TW", "Đồng nghiệp chuẩn mực, chuyên nghiệp"),
    ("BLANK",),
    ("SUBH", "Nội dung booking"),
    ("T2R", "1. Tình huống khó", "Đúng nỗi lo từng nhóm — sợ bị xem kém khi phải hỏi lại / sợ học không tới nơi / sợ viết sai mà không ai nói"),
    ("T2R", "2. Trợ thủ âm thầm", "Mazii xuất hiện đúng lúc, demo đúng hành vi tra THẬT đã đo được: vẽ tay (nhóm EN — không phải Camera/OCR, họ hiếm dùng) · AI Mode kiểm tra kính ngữ (TW — không phải tra từ cơ bản)"),
    ("T2R", "3. Được công nhận", "Kết quả cụ thể: được sếp tin tưởng/giao việc, gần hơn việc chính thức, được xem là chuyên nghiệp. KOC gọi thẳng Mazii là \"trợ thủ tiếng Nhật\" trong lời thoại/caption, không nói \"app dịch\" chung chung"),
    ("FOOT", "Mục đích: để hàng loạt video nhỏ vẫn cộng dồn thành đúng 1 hình ảnh thương hiệu \"Trợ thủ\", không rời rạc."),
    ("BLANK",),
    ("SUBH", "Vận hành"),
    ("T2R", "Số lượng KOC/UGC", "Chưa chốt — chờ Social Booking báo giá thực tế theo từng thị trường (EN/TW) mới tính được số cụ thể"),
    ("T2R", "Số video", "Phụ thuộc số KOC — mỗi KOC tối thiểu 1 video đúng công thức 3 nhịp ở trên"),
    ("T2R", "Ngân sách", "50 triệu — 70% nhiều KOC nhỏ (mass) + 30% vài KOC mũi nhọn có câu chuyện sâu (đề xuất)"),
    ("T2R", "Lịch launching", "2-3 đợt, dò hướng trước khi dồn ngân sách (đề xuất) — chi tiết theo Phase ở mục Kế hoạch triển khai bên dưới"),
    ("BLANK",),
    ("SUBH", "Partnership Ads/Spark Ads"),
    ("T2R", "Ngưỡng view", "Tối thiểu 7.000 view/video, riêng theo từng nền tảng"),
    ("T2R", "Lọc chất lượng (đề xuất)", "Tỷ lệ tương tác ngang mức trung bình kênh + quét bình luận tiêu cực — tránh chọn nhầm video view ảo"),
    ("T2R", "Thời điểm duyệt", "48-72h sau đăng"),
    ("BLANK",),
]
N = len(content)
print("N=", N)

sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
    {"deleteDimension":{"range":{"sheetId":TARGET_GID,"dimension":"ROWS","startIndex":OLD_START0,"endIndex":OLD_START0+OLD_COUNT}}}
]}).execute()
sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
    {"insertDimension":{"range":{"sheetId":TARGET_GID,"dimension":"ROWS","startIndex":OLD_START0,"endIndex":OLD_START0+N},"inheritFromBefore":False}}
]}).execute()
print(f"Replaced {OLD_COUNT} rows with {N} rows")

ROWS, FMT, MERGE = [], [], []
def abs_row(i): return OLD_START0 + i

for i, item in enumerate(content):
    r = abs_row(i)
    kind = item[0]
    if kind == "BLANK":
        ROWS.append(["", "", "", ""])
    elif kind == "SEC":
        ROWS.append(["", item[1], "", ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":NAVY,"textFormat":{"bold":True,"fontSize":12,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "SUBH":
        ROWS.append(["", item[1], "", ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":BLUE_PALE,"textFormat":{"bold":True,"fontSize":11,"foregroundColor":NAVY},"wrapStrategy":"WRAP"}},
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
    elif kind == "FOOT":
        ROWS.append(["", item[1], "", ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":False,"fontSize":9,"foregroundColor":GRAY_FOOT,"italic":True},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})

assert len(ROWS)==N
start_a1 = OLD_START0 + 1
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
    {"updateBorders":{"range":{"sheetId":TARGET_GID,"startRowIndex":OLD_START0,"endRowIndex":OLD_START0+N,"startColumnIndex":1,"endColumnIndex":4},
     "top":border,"bottom":border,"left":border,"right":border,"innerHorizontal":border,"innerVertical":border}}
]}).execute()

sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[{"repeatCell":{
    "range":{"sheetId":TARGET_GID,"startRowIndex":OLD_START0,"endRowIndex":OLD_START0+N,"startColumnIndex":4,"endColumnIndex":15},
    "cell":{"userEnteredFormat":{}}, "fields":"userEnteredFormat"}}]}).execute()
print("Borders + cleanup done")
print(f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={TARGET_GID}")
