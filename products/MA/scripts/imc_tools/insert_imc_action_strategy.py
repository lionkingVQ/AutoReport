"""
Insert "Chiến lược hành động" (Marketing + Product) + "Kế hoạch triển khai" content
into the IMC Plan tab, WITHOUT touching any existing approved rows.
Strategy: find the placeholder row by TEXT (not hardcoded row number), insertDimension
to push everything below it down, write new content only into the inserted rows,
then clear the old placeholder text (now shifted down) since it's superseded.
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

# 1) Read full current content
resp = sheets.values().get(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'!A1:D300").execute()
values = resp.get("values", [])
print(f"Current rows: {len(values)}")

PLACEHOLDER = "ĐANG CHỜ — chưa chốt"
placeholder_row0 = None  # 0-indexed
for i, row in enumerate(values):
    if row and any(PLACEHOLDER in str(c) for c in row):
        placeholder_row0 = i
        break

if placeholder_row0 is None:
    print("KHONG TIM THAY placeholder row — dung lai, khong doan."); sys.exit(1)
print(f"Placeholder found at 0-indexed row {placeholder_row0} (sheet row {placeholder_row0+1})")

# ── Content rows to insert (label, value) or ("SEC", text) or ("SUB", text) or ("BLANK",) ──
def rgb_hex(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2],16)/255, "green": int(h[2:4],16)/255, "blue": int(h[4:6],16)/255}

NAVY = rgb_hex("0c458a"); BLUE = rgb_hex("1371E2"); BLUE_PALE = rgb_hex("e7f1fc")
YELLOW_BG = rgb_hex("FFF3CD"); PAPER = rgb_hex("FFFFFF"); INK = rgb_hex("1B1B1A")
GRAY_LT = {"red":0.96,"green":0.96,"blue":0.96}

content = [
    ("SEC", "Marketing"),
    ("BLANK",),
    ("SUB", "1. Key Hook — Booking UGC/KOC"),
    ("LV", "Nguyên tắc chọn người", "KOC/UGC phải là hình mẫu đối tượng hướng tới; nội dung phải THỂ HIỆN hình mẫu đó (không chỉ review app)."),
    ("LV", "Hình mẫu từng nhóm (đề xuất bổ sung — chị mới đưa ví dụ nhóm Lao động)",
     "- Lao động: nhân viên giỏi, được sếp/đồng nghiệp tin tưởng, giao vị trí quản lý — nhờ nỗ lực bản thân + Mazii hỗ trợ (ví dụ gốc của chị)\n"
     "- Du học sinh: đã cân bằng học + làm thêm, đang tiến gần hơn công việc chính thức/thu nhập tốt hơn — \"sắp đổi đời nhờ kiên trì\", không phải \"học giỏi\" chung chung\n"
     "- Đài Loan: đồng nghiệp đáng tin, viết email/báo cáo chuẩn mực, được xem là chuyên nghiệp — không ai biết họ từng lo viết sai"),
    ("LV", "Cách booking", "Mass, không giới hạn lĩnh vực nghề nghiệp cụ thể → tăng brand awareness, cho thấy số đông đang dùng Mazii ở JP"),
    ("LV", "Cách dẫn tính năng", "Qua sharing kinh nghiệm cá nhân của chính KOC/UGC — không quảng cáo tính năng trực diện"),
    ("BLANK",),
    ("SUB", "2. Partnership/Spark Ads — tiêu chí chọn video"),
    ("LV", "Tiêu chí (đề xuất bổ sung thêm 2 lớp lọc ngoài ngưỡng view của chị, để tránh chọn nhầm video câu view)",
     "- Ngưỡng view tối thiểu: 7.000 view (giữ đề xuất của chị), áp riêng theo từng nền tảng vì baseline khác nhau (TikTok/Reels dễ đạt hơn YouTube)\n"
     "- Bổ sung: tỷ lệ tương tác (like+comment)/view phải ngang mức trung bình của chính KOC đó — tránh chọn nhầm video view cao nhưng tương tác bất thường thấp (dấu hiệu view ảo)\n"
     "- Bổ sung: quét nhanh top comment, loại video có phản hồi tiêu cực/nghi ngờ rõ về app\n"
     "- Thời điểm xét duyệt: trong 48-72h sau đăng — đạt ngưỡng càng sớm càng phản ánh đúng organic pull mạnh"),
    ("BLANK",),
    ("SEC", "Product"),
    ("BLANK",),
    ("SUB", "1. Splash"),
    ("V1", "\"Welcome to Japan\" với mascot Maziiko chào đón — tạo cảm giác đồng hành, tin cậy, tương lai tốt đẹp. Đề xuất: splash dùng 1 bản chung cho mọi ngôn ngữ (không cá nhân hoá ở bước này) vì tính năng #1 (Tra từ) giống nhau ở mọi nhóm — cá nhân hoá bắt đầu từ Aha moment."),
    ("SUB", "2. Thiết kế Aha moment — chia theo ngôn ngữ app"),
    ("LV", "Vì sao chia theo ngôn ngữ, không theo persona", "Hệ thống chỉ tự động nhận diện được ngôn ngữ app, chưa phân biệt được lao động/du học trong cùng ngôn ngữ — nên chia 2 nhánh kỹ thuật, không phải 3 nhánh persona"),
    ("LV", "Nhánh EN, ID, MY, NE", "Demo tra 1 chữ/thông báo thật (ví dụ trung tính, phù hợp cả lao động lẫn du học vì Tra từ là tính năng chung #1 của cả 2)"),
    ("LV", "Nhánh TW", "Demo khác hẳn: không phải \"tra chữ không biết\" mà \"kiểm tra sắc thái/kính ngữ trước khi gửi\", dùng AI Mode làm trọng tâm thay vì Tra từ cơ bản"),
    ("SUB", "3. Sau Aha moment — đẩy NU"),
    ("V1", "Thông điệp sale xuất hiện NGAY SAU khi user vừa trải nghiệm xong Aha moment thật, không đẩy ngay ở splash. Cơ chế giá/ưu đãi cụ thể cần phối hợp đội Monetization — IMC chỉ nêu ý tưởng thời điểm & thông điệp, không chốt mức giá."),
    ("BLANK",),
    ("SEC", "Kế hoạch triển khai"),
    ("BLANK",),
    ("V1", "Chỉ có 1 hoạt động chính (Booking UGC/KOC) nên kế hoạch gọn theo 2 phase."),
    ("TBLHDR", ["Phase", "Thời gian (đề xuất)", "Mục tiêu"]),
    ("TBLROW", ["Preparing", "Tuần 1-2", "Chốt KOC, brief nội dung, duyệt kịch bản"]),
    ("TBLROW", ["Booming", "Tuần 3 đến hết T12", "Đăng bài, theo dõi view, bật Spark Ads cho video đạt ngưỡng, quanh mốc JLPT 06/12"]),
    ("BLANK",),
    ("SUB", "Mục tiêu (4 chỉ số)"),
    ("V1",
     "- User Organic: theo bảng Chỉ số ưu tiên đã chốt ở trên\n"
     "- Total view: cần Social Booking cho đơn giá/view trung bình mỗi KOC theo từng thị trường (ID/MY/NE/TW) để tính mốc cụ thể — chưa đủ căn cứ để tự đặt số\n"
     "- Budget: 70 triệu (50M Booking + 20M Spark Ads) — đã chốt\n"
     "- Số KOC & số video: phụ thuộc đơn giá thực tế từng thị trường — đề xuất Social Booking báo giá trước khi chốt số lượng"),
    ("BLANK",),
    ("SUB", "Action"),
    ("LV", "Marketing",
     "- Social Booking: tìm & chốt KOC đúng hình mẫu từng nhóm, brief nội dung theo đúng Key Hook\n"
     "- Social: theo dõi view, áp tiêu chí Spark Ads, set up mã AppReferrer riêng từng KOC để đo Organic quy về"),
    ("LV", "Product",
     "- Thiết kế/build Aha moment theo 2 nhánh ngôn ngữ (EN group / TW)\n"
     "- Xác nhận AI Mode xử lý tốt tiếng Hoa phồn thể trước khi dùng cho nhánh TW (điều kiện đã nêu ở phần Mazii giúp gì)\n"
     "- Thiết kế thông điệp sale NU xuất hiện sau Aha moment"),
    ("BLANK",),
    ("WARN", "Rủi ro cần lưu ý", "Timeline từ lúc duyệt đến hết T12 khá gấp — booking KOC thường cần 7-14 ngày chuẩn bị (hợp đồng, brief, duyệt nội dung). Cần xác nhận tiến độ booking ngay để kịp vào Phase Booming trước mốc JLPT 06/12."),
    ("BLANK",),
]

N = len(content)
print(f"Rows to insert: {N}")

# 2) Insert N blank rows BEFORE the placeholder row (pushes everything from there down, untouched)
sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[
    {"insertDimension":{"range":{"sheetId":TARGET_GID,"dimension":"ROWS",
        "startIndex":placeholder_row0,"endIndex":placeholder_row0+N},"inheritFromBefore":False}}
]}).execute()
print(f"Inserted {N} blank rows at row {placeholder_row0+1}")

# 3) Build values + formatting for the newly inserted rows (starting at placeholder_row0, 0-indexed)
NCOLS = 4
ROWS = []
FMT = []
MERGE = []

def abs_row(i): return placeholder_row0 + i  # 0-indexed sheet row for content index i

for i, item in enumerate(content):
    r = abs_row(i)
    kind = item[0]
    if kind == "BLANK":
        ROWS.append(["", "", "", ""])
    elif kind == "SEC":
        ROWS.append(["", item[1], "", ""])
        MERGE.append({"mergeCells":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},"mergeType":"MERGE_ALL"}})
        FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":1,"endColumnIndex":4},
            "cell":{"userEnteredFormat":{"backgroundColor":NAVY,"textFormat":{"bold":True,"fontSize":13,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
            "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "SUB":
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
        for c in range(1,4):
            FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":c,"endColumnIndex":c+1},
                "cell":{"userEnteredFormat":{"backgroundColor":BLUE,"textFormat":{"bold":True,"foregroundColor":PAPER},"wrapStrategy":"WRAP"}},
                "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,userEnteredFormat.wrapStrategy"}})
    elif kind == "TBLROW":
        cols = item[1]
        ROWS.append([""] + cols)
        for c in range(1,4):
            FMT.append({"repeatCell":{"range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+1,"startColumnIndex":c,"endColumnIndex":c+1},
                "cell":{"userEnteredFormat":{"backgroundColor":BLUE_PALE,"wrapStrategy":"WRAP"}},
                "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.wrapStrategy"}})

assert len(ROWS) == N

# 4) Write values into the newly inserted rows only
start_a1 = placeholder_row0 + 1  # 1-indexed sheet row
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

# 5) Clear the OLD placeholder text, now shifted down by N rows (it is superseded by new content)
old_row0_now = placeholder_row0 + N  # 0-indexed new location of the old placeholder row
old_row_a1 = old_row0_now + 1
sheets.values().update(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'!B{old_row_a1}",
    valueInputOption="RAW", body={"values": [[""]]}).execute()
print(f"Cleared old placeholder text at shifted row {old_row_a1}")

print(f"\nXONG: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={TARGET_GID}")
