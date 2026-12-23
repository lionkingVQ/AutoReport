"""
Polish 'Chien luoc hanh dong' + 'Ke hoach trien khai': fold redundant caption
rows into table headers, fix the broken empty-cell header, move long
explanations to small italic footnotes below their table. Same safe
delete+insert+write+format pattern scoped only to this section.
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
print(f"Sheet: '{sheet_name}'")

resp = sheets.values().get(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'!A1:D400").execute()
values = resp.get("values", [])
print(f"Current rows: {len(values)}")

HEADER_TEXT = "Chiến lược hành động"
NEXT_HEADER_TEXT = "Nguồn"
header_row0 = next(i for i,row in enumerate(values) if row and any(str(c).strip()==HEADER_TEXT for c in row))
next_header_row0 = next(i for i in range(header_row0+1,len(values)) if values[i] and any(str(c).strip()==NEXT_HEADER_TEXT for c in values[i]))
old_content_start0 = header_row0 + 1
old_content_count = next_header_row0 - old_content_start0
print(f"Replacing rows {old_content_start0+1}..{next_header_row0} ({old_content_count} rows)")

def rgb_hex(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2],16)/255, "green": int(h[2:4],16)/255, "blue": int(h[4:6],16)/255}

NAVY = rgb_hex("0c458a"); PAPER = rgb_hex("FFFFFF"); INK = rgb_hex("1B1B1A")
GRAY_LT = {"red":0.95,"green":0.96,"blue":0.97}
GRAY_FOOT = {"red":0.46,"green":0.46,"blue":0.46}
RED = rgb_hex("D9362A"); YELLOW_BG = rgb_hex("FFF3CD")

content = [
    ("BLANK",),
    ("SEC", "Marketing — Booking UGC/KOC"),
    ("T2H", "Nhóm", "Hình mẫu mong muốn trong nội dung"),
    ("T2R", "Nói tiếng Anh (ID/MY/NE gộp chung)", "Nhân viên/du học sinh được tin tưởng, giao việc quan trọng, tiến gần hơn công việc chính thức"),
    ("T2R", "Đài Loan", "Đồng nghiệp chuẩn mực, chuyên nghiệp"),
    ("BLANK",),
    ("T2H", "Nhịp nội dung", "Mỗi video phải có đủ 3 nhịp này"),
    ("T2R", "1. Tình huống khó", "Đúng nỗi lo từng nhóm — sợ bị xem kém khi phải hỏi lại / sợ học không tới nơi / sợ viết sai mà không ai nói"),
    ("T2R", "2. Trợ thủ âm thầm", "Mazii xuất hiện đúng lúc, demo đúng hành vi tra THẬT đã đo được: vẽ tay (nhóm nói tiếng Anh — không phải Camera/OCR, họ hiếm dùng) · AI Mode kiểm tra kính ngữ (Đài Loan — không phải tra từ cơ bản)"),
    ("T2R", "3. Được công nhận", "Kết quả cụ thể: được sếp tin tưởng/giao việc, gần hơn việc chính thức, được xem là chuyên nghiệp. KOC gọi thẳng Mazii là \"trợ thủ tiếng Nhật\" trong lời thoại/caption, không nói \"app dịch\" chung chung"),
    ("FOOT", "Mục đích: để hàng loạt video nhỏ vẫn cộng dồn thành đúng 1 hình ảnh thương hiệu \"Trợ thủ\", không rời rạc."),
    ("BLANK",),
    ("T2H", "Vận hành booking", "Chi tiết"),
    ("T2R", "Ngân sách 50M (đề xuất)", "70% nhiều KOC nhỏ (mass) + 30% vài KOC mũi nhọn có câu chuyện sâu"),
    ("T2R", "Nhịp ra hàng (đề xuất)", "2-3 đợt, dò hướng trước khi dồn ngân sách"),
    ("BLANK",),
    ("SEC", "Marketing — Partnership/Spark Ads"),
    ("T2H", "Tiêu chí", "Chi tiết"),
    ("T2R", "Ngưỡng view", "Tối thiểu 7.000 view/video, riêng theo từng nền tảng"),
    ("T2R", "Lọc chất lượng (đề xuất)", "Tỷ lệ tương tác ngang mức trung bình kênh + quét bình luận tiêu cực — tránh chọn nhầm video view ảo"),
    ("T2R", "Thời điểm duyệt", "48-72h sau đăng"),
    ("BLANK",),
    ("SEC", "Product — Idea inapp"),
    ("T2H", "Bước", "Nội dung"),
    ("T2R", "1. Splash", "\"Welcome to Japan\" + Maziiko chào đón, kèm \"Trợ thủ tiếng Nhật của bạn đã sẵn sàng.\" Dùng chung 1 bản mọi ngôn ngữ"),
    ("T2R", "2. Phân luồng 1 chạm (đề xuất)", "\"Bạn đang đi làm hay đi học ở Nhật?\" cho nhóm nói tiếng Anh — tách Lao động/Du học. Không kịp build thì fallback theo ngôn ngữ (dự phòng)"),
    ("T2R", "3. Aha moment", "Tình huống mẫu đúng nhóm: lao động — ảnh thông báo công ty có Kanji khó, vẽ tay tra ngay; du học — 1 câu trong bài học; Đài Loan — 1 câu email kiểm tra kính ngữ qua AI Mode (dự phòng: dùng lại demo tra từ nếu AI Mode chưa QA xong tiếng Hoa phồn thể)"),
    ("T2R", "4. Dẫn vào tính năng #2", "Sổ tay (lao động) / Luyện thi JLPT (du học) / AI Mode không giới hạn (Đài Loan), kèm \"Mỗi lần tra là trợ thủ đang âm thầm giúp bạn tự tin hơn.\""),
    ("T2R", "5. Sale NU", "Xuất hiện ngay sau bước 4, thông điệp gắn đúng tính năng vừa trải nghiệm — giá/ưu đãi để Monetization chốt"),
    ("T2R", "6. Riêng Đài Loan", "Push notification nhắc ôn từ đã lưu — vá lỗ hổng rơi rụng đã đo được (lưu từ tích cực nhưng gần như không quay lại ôn)"),
    ("BLANK",),
    ("SEC", "Kế hoạch triển khai"),
    ("T3H", "Phase", "Thời gian", "Việc chính"),
    ("T3R", "Preparing", "Tuần 1-2", "Chốt KOC đợt 1, duyệt kịch bản đúng công thức 3 nhịp + cảnh hành vi thật, smoke-test mã AppReferrer trước khi book hàng loạt"),
    ("T3R", "Booming", "Tuần 3 – hết T12", "Ra hàng theo đợt, bật Spark Ads cho video đạt ngưỡng, canh quanh JLPT 06/12"),
    ("BLANK",),
    ("T2H", "Mục tiêu", "Giá trị"),
    ("T2R", "User Organic", "Theo Chỉ số ưu tiên đã chốt"),
    ("T2R", "Budget", "70M — đã chốt (70/30 trong khoản Booking)"),
    ("T2R", "Total view & Số KOC/video", "Chờ Social Booking báo giá thực tế — tạm chia 70% nhóm nói tiếng Anh/30% Đài Loan theo quy mô cơ hội"),
    ("BLANK",),
    ("T2H", "Bộ phận", "Việc cần làm"),
    ("T2R", "Marketing", "Chốt KOC theo hình mẫu + công thức 3 nhịp + cảnh hành vi thật · chia đợt booking · theo dõi view, áp tiêu chí Spark Ads · gắn mã AppReferrer riêng từng KOC"),
    ("T2R", "Product", "Quyết câu hỏi phân luồng onboarding · xác nhận AI Mode QA xong tiếng Hoa phồn thể chưa · build push notification ôn từ Đài Loan · thiết kế thông điệp sale theo tính năng"),
    ("BLANK",),
    ("WARN", "Rủi ro", "Timeline gấp — cần chốt sớm 2 việc (phân luồng onboarding, AI Mode QA) trong tuần đầu để không trễ Phase Booming."),
    ("BLANK",),
]

N = len(content)
print(f"New content rows: {N}")

if old_content_count > 0:
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
        {"deleteDimension":{"range":{"sheetId":TARGET_GID,"dimension":"ROWS",
            "startIndex":old_content_start0,"endIndex":old_content_start0+old_content_count}}}
    ]}).execute()
    print(f"Deleted {old_content_count} old rows")

sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
    {"insertDimension":{"range":{"sheetId":TARGET_GID,"dimension":"ROWS",
        "startIndex":old_content_start0,"endIndex":old_content_start0+N},"inheritFromBefore":False}}
]}).execute()
print(f"Inserted {N} new rows")

ROWS = []
FMT = []
MERGE = []

def abs_row(i): return old_content_start0 + i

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
    elif kind == "FOOT":
        ROWS.append(["", item[1], "", ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":False,"fontSize":9,"foregroundColor":GRAY_FOOT,"italic":True},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "T2H":
        a, b = item[1], item[2]
        ROWS.append(["", a, b, ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        for c0,c1 in [(1,2),(2,4)]:
            FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":c0,"endColumnIndex":c1},
                "cell":{"userEnteredFormat":{"backgroundColor":GRAY_LT,"textFormat":{"bold":True,"foregroundColor":NAVY},"wrapStrategy":"WRAP"}},
                "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "T2R":
        a, b = item[1], item[2]
        ROWS.append(["", a, b, ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":True,"foregroundColor":INK},"wrapStrategy":"WRAP","verticalAlignment":"TOP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":False,"foregroundColor":INK},"wrapStrategy":"WRAP","verticalAlignment":"TOP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})
    elif kind == "T3H":
        a, b, c = item[1], item[2], item[3]
        ROWS.append(["", a, b, c])
        for col in range(1,4):
            FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":col,"endColumnIndex":col+1},
                "cell":{"userEnteredFormat":{"backgroundColor":GRAY_LT,"textFormat":{"bold":True,"foregroundColor":NAVY},"wrapStrategy":"WRAP"}},
                "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "T3R":
        a, b, c = item[1], item[2], item[3]
        ROWS.append(["", a, b, c])
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":True,"foregroundColor":INK},"wrapStrategy":"WRAP","verticalAlignment":"TOP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})
        for col in range(2,4):
            FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":col,"endColumnIndex":col+1},
                "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"textFormat":{"bold":False,"foregroundColor":INK},"wrapStrategy":"WRAP","verticalAlignment":"TOP"}},
                "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})
    elif kind == "WARN":
        a, b = item[1], item[2]
        ROWS.append(["", a, b, ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":RED,"textFormat":{"bold":True,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":YELLOW_BG,"textFormat":{"bold":False,"foregroundColor":INK},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})

assert len(ROWS) == N

start_a1 = old_content_start0 + 1
sheets.values().update(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'!A{start_a1}",
    valueInputOption="USER_ENTERED", body={"values": ROWS}).execute()
print(f"Wrote {len(ROWS)} rows starting at sheet row {start_a1}")

BS = 50
for i in range(0, len(MERGE), BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests": MERGE[i:i+BS]}).execute()
print(f"Merged {len(MERGE)}")
for i in range(0, len(FMT), BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests": FMT[i:i+BS]}).execute()
print(f"Formatted {len(FMT)}")

# Clean stray formatting on columns E+ for just this new range (defensive, matches earlier recurring bug)
sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[{"repeatCell":{
    "range":{"sheetId":TARGET_GID,"startRowIndex":old_content_start0,"endRowIndex":old_content_start0+N,
             "startColumnIndex":4,"endColumnIndex":15},
    "cell":{"userEnteredFormat":{}},
    "fields":"userEnteredFormat"}}]}).execute()
print("Cleared stray format on columns E+ for this range")

print(f"\nXONG: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={TARGET_GID}")
