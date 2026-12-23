"""
Replace the "Chiến lược hành động" section content (between its header and the
following "Nguồn" header) with the FINAL approved version. Does NOT touch any
row outside that bounded range — everything above (Bối cảnh, Chỉ số ưu tiên,
Target Audience & Brand Role, Đối thủ cùng mùa) and the "Nguồn" section below
stay completely untouched.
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

header_row0 = None
for i, row in enumerate(values):
    if row and any(str(c).strip() == HEADER_TEXT for c in row):
        header_row0 = i
        break
if header_row0 is None:
    print("KHONG TIM THAY header 'Chien luoc hanh dong' — dung lai."); sys.exit(1)

next_header_row0 = None
for i in range(header_row0+1, len(values)):
    row = values[i]
    if row and any(str(c).strip() == NEXT_HEADER_TEXT for c in row):
        next_header_row0 = i
        break
if next_header_row0 is None:
    print("KHONG TIM THAY header 'Nguon' sau do — dung lai."); sys.exit(1)

print(f"'{HEADER_TEXT}' header at 0-idx row {header_row0} (sheet row {header_row0+1})")
print(f"'{NEXT_HEADER_TEXT}' header at 0-idx row {next_header_row0} (sheet row {next_header_row0+1})")

old_content_start0 = header_row0 + 1  # first row AFTER the "Chien luoc hanh dong" header
old_content_count = next_header_row0 - old_content_start0  # rows to remove (old content, keep both headers)
print(f"Old content rows to remove: {old_content_count} (rows {old_content_start0+1}..{next_header_row0})")

# ── Final approved content (SEC/SUB/LV/V1/WARN/TBLHDR/TBLROW) ──
def rgb_hex(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2],16)/255, "green": int(h[2:4],16)/255, "blue": int(h[4:6],16)/255}

NAVY = rgb_hex("0c458a"); BLUE = rgb_hex("1371E2"); BLUE_PALE = rgb_hex("e7f1fc")
YELLOW_BG = rgb_hex("FFF3CD"); PAPER = rgb_hex("FFFFFF")

content = [
    ("BLANK",),
    ("SEC", "Marketing — Booking UGC/KOC"),
    ("LV", "Nhóm & hình mẫu",
     "Gộp ID/MY/NE thành 1 nhóm booking KOC/UGC nói tiếng Anh (thực thi gọn); Đài Loan là nhóm riêng.\n"
     "- Nhóm nói tiếng Anh: hình mẫu nhân viên/du học sinh được tin tưởng, giao việc quan trọng, tiến gần hơn công việc chính thức\n"
     "- Đài Loan: hình mẫu đồng nghiệp chuẩn mực, chuyên nghiệp"),
    ("LV", "Công thức nội dung bắt buộc — 3 nhịp (để hàng loạt video nhỏ vẫn cộng dồn thành đúng 1 hình ảnh thương hiệu \"Trợ thủ\", không rời rạc)",
     "1. Tình huống khó — đúng nỗi lo từng nhóm (sợ bị xem kém khi phải hỏi lại / sợ học không tới nơi / sợ viết sai mà không ai nói)\n"
     "2. Trợ thủ âm thầm — Mazii xuất hiện đúng lúc, demo đúng hành vi tra THẬT đã đo được: vẽ tay với nhóm nói tiếng Anh (không phải Camera/OCR — họ hiếm dùng), AI Mode kiểm tra kính ngữ với Đài Loan (không phải tra từ cơ bản)\n"
     "3. Được công nhận — kết quả cụ thể (được sếp tin tưởng/giao việc, gần hơn việc chính thức, được xem là chuyên nghiệp); KOC gọi thẳng Mazii là \"trợ thủ tiếng Nhật\" trong lời thoại/caption, không nói \"app dịch\" chung chung"),
    ("LV", "Vận hành", "Ngân sách 50M — 70% nhiều KOC nhỏ (mass) + 30% vài KOC mũi nhọn có câu chuyện sâu (đề xuất). Ra hàng 2-3 đợt, dò hướng trước khi dồn ngân sách (đề xuất)."),
    ("BLANK",),
    ("SEC", "Marketing — Partnership/Spark Ads"),
    ("V1",
     "- Ngưỡng 7.000 view/video, riêng theo nền tảng\n"
     "- Thêm lọc tương tác ngang mức trung bình kênh + quét bình luận tiêu cực (đề xuất, tránh chọn nhầm video view ảo)\n"
     "- Duyệt trong 48-72h sau đăng"),
    ("BLANK",),
    ("SEC", "Product — Idea inapp (theo đúng trình tự user trải nghiệm)"),
    ("LV", "1. Splash", "\"Welcome to Japan\" + Maziiko chào đón, kèm dòng đúng Brand Role — \"Trợ thủ tiếng Nhật của bạn đã sẵn sàng.\" Dùng chung 1 bản mọi ngôn ngữ."),
    ("LV", "2. Phân luồng 1 chạm", "\"Bạn đang đi làm hay đi học ở Nhật?\" cho nhóm nói tiếng Anh (đề xuất — tách Lao động/Du học); Đài Loan vào thẳng nhánh riêng. Không kịp build thì fallback theo ngôn ngữ (dự phòng)."),
    ("LV", "3. Aha moment có kịch bản cụ thể",
     "Hiện sẵn 1 tình huống mẫu đúng nhóm — lao động: ảnh thông báo công ty có Kanji khó, mời vẽ tay tra ngay; du học: 1 câu trong bài học; Đài Loan: 1 câu email cần kiểm tra kính ngữ qua AI Mode (dự phòng nếu AI Mode chưa QA xong tiếng Hoa phồn thể: dùng lại demo tra từ như nhóm nói tiếng Anh). User tự thao tác thật, thấy kết quả tức thì — đây là lúc \"trợ thủ\" xuất hiện thật."),
    ("LV", "4. Dẫn tiếp vào tính năng #2", "Sổ tay (lao động) / Luyện thi JLPT (du học) / AI Mode không giới hạn (Đài Loan), kèm dòng nối Brand Role — \"Mỗi lần tra là trợ thủ đang âm thầm giúp bạn tự tin hơn.\""),
    ("LV", "5. Sale NU", "Xuất hiện ngay sau bước 4, thông điệp gắn đúng tính năng vừa trải nghiệm — giá/ưu đãi để Monetization chốt."),
    ("LV", "6. Riêng Đài Loan", "Thêm push notification nhắc ôn từ đã lưu — vá đúng lỗ hổng rơi rụng đã đo được (lưu từ tích cực nhưng gần như không quay lại ôn, khác hẳn nhóm còn lại)."),
    ("BLANK",),
    ("SEC", "Kế hoạch triển khai"),
    ("TBLHDR", ["Phase", "Việc chính", ""]),
    ("TBLROW", ["Preparing (Tuần 1-2)", "Chốt KOC đợt 1, duyệt kịch bản đúng công thức 3 nhịp + cảnh hành vi thật, smoke-test mã AppReferrer trước khi book hàng loạt", ""]),
    ("TBLROW", ["Booming (Tuần 3 – hết T12)", "Ra hàng theo đợt, bật Spark Ads cho video đạt ngưỡng, canh quanh JLPT 06/12", ""]),
    ("BLANK",),
    ("LV", "Mục tiêu", "User Organic (theo Chỉ số ưu tiên đã chốt) · Budget 70M (đã chốt, 70/30 trong khoản Booking) · Total view & Số KOC/video — chờ Social Booking báo giá thực tế (tạm chia 70% nhóm nói tiếng Anh/30% Đài Loan theo quy mô cơ hội)"),
    ("LV", "Action Marketing", "Chốt KOC theo đúng hình mẫu + công thức 3 nhịp + cảnh hành vi thật · chia đợt booking · theo dõi view, áp tiêu chí Spark Ads · gắn mã AppReferrer riêng từng KOC"),
    ("LV", "Action Product", "Quyết có làm câu hỏi phân luồng onboarding không · xác nhận AI Mode QA xong tiếng Hoa phồn thể chưa · build push notification ôn từ cho Đài Loan · thiết kế thông điệp sale theo tính năng"),
    ("WARN", "Rủi ro", "Timeline gấp — cần chốt sớm 2 việc (phân luồng onboarding, AI Mode QA) trong tuần đầu để không trễ Phase Booming."),
    ("BLANK",),
]

N = len(content)
print(f"New content rows: {N}")

# 1) Delete old content rows (between the two headers), shifting "Nguon" section up
if old_content_count > 0:
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
        {"deleteDimension":{"range":{"sheetId":TARGET_GID,"dimension":"ROWS",
            "startIndex":old_content_start0,"endIndex":old_content_start0+old_content_count}}}
    ]}).execute()
    print(f"Deleted {old_content_count} old rows")

# 2) Insert N blank rows at the same position for new content
sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
    {"insertDimension":{"range":{"sheetId":TARGET_GID,"dimension":"ROWS",
        "startIndex":old_content_start0,"endIndex":old_content_start0+N},"inheritFromBefore":False}}
]}).execute()
print(f"Inserted {N} new rows")

NCOLS = 4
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
            "cell":{"userEnteredFormat":{"backgroundColor":BLUE,"textFormat":{"bold":True,"fontSize":11,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "V1":
        ROWS.append(["", item[1], "", ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.wrapStrategy"}})
    elif kind == "LV":
        label, value = item[1], item[2]
        ROWS.append(["", label, value, ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":BLUE,"textFormat":{"bold":True,"foregroundColor":PAPER},"wrapStrategy":"WRAP","verticalAlignment":"MIDDLE"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy,userEnteredFormat.verticalAlignment"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":PAPER,"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.wrapStrategy"}})
    elif kind == "WARN":
        label, value = item[1], item[2]
        ROWS.append(["", label, value, ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":rgb_hex("D9362A"),"textFormat":{"bold":True,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":YELLOW_BG,"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.wrapStrategy"}})
    elif kind == "TBLHDR":
        cols = item[1]
        ROWS.append([""] + cols)
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        for c in range(1,3):
            FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":c,"endColumnIndex":c+1},
                "cell":{"userEnteredFormat":{"backgroundColor":BLUE,"textFormat":{"bold":True,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
                "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "TBLROW":
        cols = item[1]
        ROWS.append([""] + cols)
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":2},
            "cell":{"userEnteredFormat":{"backgroundColor":BLUE_PALE,"textFormat":{"bold":True},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":2,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":BLUE_PALE,"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.wrapStrategy"}})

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

print(f"\nXONG: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={TARGET_GID}")
