"""
Upload IMC Plan (NU Organic JP) to Google Sheets — tab "IMC Plan"
Sheet: https://docs.google.com/spreadsheets/d/15st12GQiNHXRVBJhdXzz3ul4AKF3xLjDvuT0Rk3NRuw
SA: sa-workspace.json
"""
import sys
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SA_PATH = ROOT / "config" / "sa-workspace.json"
SPREADSHEET_ID = "15st12GQiNHXRVBJhdXzz3ul4AKF3xLjDvuT0Rk3NRuw"
TARGET_GID = 375986531  # tab "IMC Plan"

try:
    from google.oauth2 import service_account
    from googleapiclient.discovery import build
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "google-auth", "google-api-python-client", "-q"])
    from google.oauth2 import service_account
    from googleapiclient.discovery import build

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
creds = service_account.Credentials.from_service_account_file(str(SA_PATH), scopes=SCOPES)
service = build("sheets", "v4", credentials=creds)
sheets = service.spreadsheets()

meta = sheets.get(spreadsheetId=SPREADSHEET_ID).execute()
sheet_name = next((s["properties"]["title"] for s in meta["sheets"]
                   if s["properties"]["sheetId"] == TARGET_GID), None)
if not sheet_name:
    print(f"Khong tim thay sheet gid={TARGET_GID}"); sys.exit(1)
print(f"Sheet: '{sheet_name}'")

# ── Mazii brand palette (products/MA/product-info/brand-tokens.json) ──────────
def rgb_hex(h):
    h = h.lstrip("#")
    return {"red": int(h[0:2],16)/255, "green": int(h[2:4],16)/255, "blue": int(h[4:6],16)/255}

BLUE       = rgb_hex("1371E2")   # primary
BLUE_DARK  = rgb_hex("0b54c0")
NAVY       = rgb_hex("0c458a")
BLUE_PALE  = rgb_hex("e7f1fc")
GREEN      = rgb_hex("31CC66")
GREEN_DEEP = rgb_hex("1e7c3e")
MINT       = rgb_hex("eafaf0")
YELLOW     = rgb_hex("FFB700")
YELLOW_DK  = rgb_hex("b38000")
CREAM      = rgb_hex("fff8e6")
RED        = rgb_hex("D9362A")
PURPLE     = rgb_hex("A252D5")
LAVENDER   = rgb_hex("f4eafa")
INK        = rgb_hex("1B1B1A")
PAPER      = rgb_hex("FFFFFF")
GRAY_LT    = {"red":0.96,"green":0.96,"blue":0.96}

NCOLS = 4
ROWS, FMT, MERGE = [], [], []

def R(*cells):
    row = list(cells) + [""]*(NCOLS-len(cells))
    ROWS.append(row)
    return len(ROWS) - 1

def BLK(n=1):
    for _ in range(n): ROWS.append([""]*NCOLS)

def M(r,c,rs=1,cs=1):
    MERGE.append({"mergeCells":{"range":{
        "sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+rs,
        "startColumnIndex":c,"endColumnIndex":c+cs},"mergeType":"MERGE_ALL"}})

def F(r,c,rs=1,cs=1,bg=None,fg=None,bold=False,italic=False,
      sz=10,ha="LEFT",va="MIDDLE",wrap=True):
    cf = {"textFormat":{"bold":bold,"italic":italic,"fontSize":sz},
          "horizontalAlignment":ha,"verticalAlignment":va,
          "wrapStrategy":"WRAP" if wrap else "OVERFLOW_CELL"}
    if bg: cf["backgroundColor"]=bg
    if fg: cf["textFormat"]["foregroundColor"]=fg
    FMT.append({"repeatCell":{
        "range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+rs,
                 "startColumnIndex":c,"endColumnIndex":c+cs},
        "cell":{"userEnteredFormat":cf},
        "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,"
                 "userEnteredFormat.horizontalAlignment,userEnteredFormat.verticalAlignment,"
                 "userEnteredFormat.wrapStrategy"}})

def title_row(text, bg=NAVY, fg=PAPER, sz=15):
    r = R(text); M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=bg,fg=fg,bold=True,sz=sz,ha="CENTER")
    return r

def meta_row(text, bg=BLUE_DARK, fg=PAPER, sz=10, ha="CENTER"):
    r = R(text); M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=bg,fg=fg,sz=sz,ha=ha)
    return r

def sec_header(text, bg=BLUE, sz=12):
    r = R(text); M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=bg,fg=PAPER,bold=True,sz=sz,ha="LEFT")
    return r

def sub_header(text, bg=BLUE_PALE, fg=INK, sz=11):
    r = R(text); M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=bg,fg=fg,bold=True,sz=sz,ha="LEFT")
    return r

def label_value_row(label, value, bg_label=BLUE, bg_val=PAPER, alt=False):
    bgv = GRAY_LT if alt else bg_val
    r = R(label, value); M(r,1,1,NCOLS-1)
    F(r,0,1,1,bg=bg_label,fg=PAPER,bold=True,ha="LEFT")
    F(r,1,1,NCOLS-1,bg=bgv)
    return r

def table_header(row, cols_labels, bg=BLUE, widths=None):
    n = len(cols_labels)
    if widths is None:
        base = NCOLS // n
        widths = [base]*(n-1) + [NCOLS-base*(n-1)]
    c = 0
    for lbl,w in zip(cols_labels,widths):
        F(row,c,1,w,bg=bg,fg=PAPER,bold=True,ha="CENTER")
        if w>1: M(row,c,1,w)
        c += w
    return widths

def table_row(cells, widths, alt=False, bold_first=True):
    bg = GRAY_LT if alt else PAPER
    r = R(*cells)
    c = 0
    for i,(cell,w) in enumerate(zip(cells,widths)):
        F(r,c,1,w,bg=bg,bold=(bold_first and i==0),ha="LEFT")
        if w>1: M(r,c,1,w)
        c += w
    return r

# ═══════════════════════════════════════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════════════════════════════════════
title_row("MAZII | CAMPAIGN NU ORGANIC JP — IMC PLAN")
meta_row("Thị trường: Nhật Bản  |  Thời gian: 11–12/2026  |  Yêu cầu bởi: Leader MKT - AnhBTN")
BLK(1)

# ═══════════════════════════════════════════════════════════════════════════
# 1. BỐI CẢNH VÀ MỤC TIÊU
# ═══════════════════════════════════════════════════════════════════════════
sec_header("Bối cảnh và mục tiêu", bg=NAVY)
BLK(1)

bc_rows = [
    ("Bối cảnh", "JP đang ở giai đoạn chặn đà giảm, chưa phải mở rộng: RE (không Admob) giảm 22% YoY (10 tháng đầu 2026). User Ads tăng 50% nhưng CPI Ads cũng tăng 30% nên tăng trưởng từ ads không bù nổi phần Organic mất (-51% YoY) và không bền. Mục tiêu đặt ở mức \"giữ/phục hồi\", chưa đặt tăng trưởng mạnh."),
    ("Thị trường", "JP ưu tiên số 1 (60% doanh thu Mazii toàn cầu), gồm 2 segment mục tiêu: EN (lao động/du học nước ngoài — Indonesia, Myanmar, Nepal) và TW (người Đài Loan định cư/chuyên môn tại Nhật). Triển khai insight cho EN trước; TW vẫn thuộc phạm vi campaign nhưng phần nghiên cứu insight tạm hoãn, bổ sung sau."),
    ("Mục đích campaign", "Phục hồi User Organic JP bằng cách mở kênh tiếp cận tới nhóm đối tượng mới, chưa từng được Mazii truyền thông: lao động/du học nước ngoài (Indonesia, Myanmar, Nepal) và người Đài Loan định cư/chuyên môn tại Nhật."),
    ("Vì sao có campaign này",
     "1) RE JP giảm 22% YoY, gốc rễ là Organic giảm 51% YoY.\n"
     "2) JP chiếm 60% doanh thu — biến động ở đây ảnh hưởng lớn toàn công ty.\n"
     "3) Truyền thông 2026 dồn vào người Việt (tăng chậm, +5%) trong khi Indonesia (+33% YoY), Myanmar (+32% YoY), Nepal (+23% YoY) tăng nhanh hơn nhiều nhưng mới chiếm ước tính ~13% hoạt động trong app.\n"
     "4) Nhóm này có nhu cầu thật sẵn khớp sản phẩm (đọc hiểu giấy tờ/thông báo công việc bằng tiếng Nhật), không phải nhu cầu phải tạo mới."),
    ("Nguyên tắc ngân sách", "Chưa chốt chính thức — mức dự kiến 50 triệu VNĐ (KOL/UGC booking + branding), không có ngân sách paid install riêng. Cần chốt chính thức trước khi vào Master Plan vì ảnh hưởng quy mô KOL book được cho cả 2 segment."),
]
for i,(lbl,val) in enumerate(bc_rows):
    label_value_row(lbl, val, alt=(i%2==1))

BLK(1)
sub_header("Chỉ số ưu tiên", bg=BLUE_PALE)
r = R("Chỉ số (vai trò)","Primary","Stretch","Failure")
table_header(r, ["Chỉ số (vai trò)","Primary","Stretch","Failure"], bg=BLUE, widths=[1,1,1,1])

ci_rows = [
    ("User Organic — riêng phần quy từ nhóm EN (đo qua mã giới thiệu/AppReferrer từng KOL, không gộp vào tổng JP vì tổng đó hơn 75% là người Việt)  —  [Chỉ số số 1]",
     "Để ngỏ — mốc tham chiếu sơ bộ hiện tại ~43 user/ngày (ước tính thô theo tỷ trọng ngôn ngữ dùng app, chưa đo trực tiếp), chốt số thật sau khi mã theo dõi chạy vài ngày đầu",
     "+10-15% khi earned reach tốt",
     "Thấp hơn mốc tham chiếu — xem như chưa tạo tác động"),
    ("CR, ARPPU  —  [Giữ nguyên, không có offer/đổi giá nào trong campaign này]", "—", "—", "—"),
    ("User Organic tổng JP (bối cảnh công ty, không phải KPI riêng campaign)  —  [Theo dõi nền]",
     "Giữ ~325 user/ngày (mức T10/2026), chặn đà giảm mùa vụ tự nhiên (~26% nếu không có gì tác động)",
     "+10-15%",
     "~240 user/ngày"),
]
for i,row in enumerate(ci_rows):
    table_row(row, [1,1,1,1], alt=(i%2==1))

BLK(1)
r = R("Re = User × CR × ARPPU: đòn bẩy duy nhất campaign này tác động là User (qua organic mới), CR/ARPPU giữ nguyên nên không có giả thuyết tăng doanh thu nào ngoài phần User tăng thêm.")
M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=CREAM,italic=True,sz=9)

BLK(2)

# ═══════════════════════════════════════════════════════════════════════════
# 2. CÂU CHUYỆN CỦA CAMPAIGN — TARGET AUDIENCE
# ═══════════════════════════════════════════════════════════════════════════
sec_header("Câu chuyện của campaign — Target Audience", bg=NAVY)
BLK(1)

personas = [
    {
        "name": "1. LAO ĐỘNG NƯỚC NGOÀI TẠI NHẬT",
        "sub": "Gốc: Indonesia (SSW/TITP) + Myanmar (nhánh SSW) + Nepal (nhánh SSW/kỹ sư, ~22,9%)",
        "bg": BLUE, "alt": BLUE_PALE,
        "w5h": [
            ("Who", "20-34 tuổi, diện Thực tập sinh/Kỹ năng đặc định (TITP/SSW), sống rải nhiều tỉnh, không dồn Tokyo"),
            ("What", "Hiểu đúng tiếng Nhật trong tình huống thật tại nơi làm — biển báo, phiếu lương, thông báo công ty, giấy tờ thuế cuối năm"),
            ("When", "Ngay lúc gặp chữ khó trong ca làm; tăng vọt tháng 11 (mùa quyết toán thuế — nenmatsu chousei)"),
            ("Where", "TikTok/Instagram (Indonesia), Facebook + cộng đồng (Myanmar)"),
            ("Why", "Muốn tự chủ, không phụ thuộc người khác giải thích hộ"),
            ("How (rào cản tiếp cận)", "Đã quen Google Lens/Translate miễn phí"),
        ],
        "pain": "Khoảng cách giữa giao tiếp cơ bản và đọc/viết đủ để tự xử lý giấy tờ/thông báo công việc thật",
        "driver": "Trigger tức thì khi gặp chữ khó trong ca làm; theo mùa (nenmatsu chousei T11)",
        "barrier": "Công cụ miễn phí đã \"đủ dùng\" — Mazii phải hơn ở ghi nhớ + ví dụ đúng ngữ cảnh",
        "insight": "Đang muốn chứng tỏ tự chủ, đáng tin trong công việc — sợ bị xem là kém/chậm hiểu mỗi lần phải hỏi lại người khác",
        "mazii": "Tra nhanh + lưu lại + ví dụ đúng ngữ cảnh công việc → tự xử lý một mình, không cần hỏi ai.\nTính năng đang dùng nhiều nhất (GA4, số liệu Indonesia + Myanmar T10/2026 — cấp quốc gia, chưa tách riêng diện SSW/TITP): 1) Tra từ, 2) Dịch văn bản, 3) Sổ tay/Flashcard, 4) Camera/OCR, 5) Luyện thi JLPT (riêng Indonesia tăng +28% so T9).",
        "key_message": "“Không cần hỏi lại — tự mình hiểu ngay.”",
    },
    {
        "name": "2. DU HỌC SINH NƯỚC NGOÀI TẠI NHẬT",
        "sub": "Gốc: Nepal (du học 36,7%) + Myanmar (nhánh du học 20,5%)",
        "bg": GREEN_DEEP, "alt": MINT,
        "w5h": [
            ("Who", "Sinh viên nước ngoài vừa học vừa làm thêm"),
            ("What", "Học tiếng Nhật áp dụng ngay vào lớp/ca làm, tối ưu từng phút ít ỏi, hướng tới cơ hội việc làm/thu nhập tốt hơn"),
            ("When", "Ôn ngay sau giờ học/ca làm; mốc JLPT 06/12/2026"),
            ("Where", "Facebook (nhiều nhất), TikTok/Instagram/WhatsApp cho nhóm trẻ hơn"),
            ("Why", "Muốn cải thiện thu nhập, cơ hội việc làm tốt hơn (động lực kinh tế — đã xác nhận qua nghiên cứu, không chọn khía cạnh chính trị/ổn định của Myanmar để tránh rủi ro)"),
            ("How (rào cản tiếp cận)", "Chưa có bằng chứng chất lượng bản địa hoá (Nepali/Myanmar) đủ tốt"),
        ],
        "pain": "Lo học không tới nơi vì phải chia thời gian cho làm thêm",
        "driver": "Ôn ngay sau ca làm/lớp; nền là mong muốn cải thiện thu nhập/cơ hội việc làm",
        "barrier": "Chất lượng bản địa hoá + WTP chưa đo; động lực học khá mong manh, dễ dao động/bỏ cuộc",
        "insight": "Lo mình học không tới nơi dù đã cố, không dám thừa nhận vì làm thêm là lựa chọn bắt buộc — cần thấy bằng chứng tiến bộ để tin nỗ lực đang dẫn tới cơ hội thật",
        "mazii": "Lưu từ gặp trong ngày + ôn ngắn ngay sau ca làm/lớp → thấy tiến bộ tích luỹ dù ít thời gian.\nTính năng đang dùng nhiều (GA4, số liệu Myanmar T10/2026 — dùng chung vì chưa tách riêng nhánh du học): 1) Tra từ, 2) Dịch văn bản, 3) Luyện thi JLPT. Riêng Nepal: CHƯA có dữ liệu tách theo ngôn ngữ (mẫu quá nhỏ trong GA4, <500 user/ngày) — không giả định giống Myanmar, đây là khoảng trống cần đo thêm.",
        "key_message": "“Từng từ học được, gần hơn một công việc tốt hơn.”",
    },
    {
        "name": "3. NGƯỜI ĐÀI LOAN ĐỊNH CƯ / CHUYÊN MÔN TẠI NHẬT",
        "sub": "60% dân số TW tại JP thuộc diện vĩnh trú + 技人国 chuyên môn — KHÔNG gồm khách du lịch (6,76 triệu lượt/năm nhưng product-fit yếu cho subscription học nghiêm túc)",
        "bg": PURPLE, "alt": LAVENDER,
        "w5h": [
            ("Who", "Đã định cư lâu dài hoặc làm chuyên môn/kỹ thuật, tập trung Tokyo/Kanto, đã biết chữ Hán sẵn"),
            ("What", "Dùng đúng sắc thái trong công việc — email đúng kính ngữ, tránh nhầm nghĩa chữ Hán đồng hình"),
            ("When", "Lúc soạn email/báo cáo cho cấp trên; cao điểm báo cáo công sở cuối năm"),
            ("Where", "Instagram (30,5%) + YouTube (22,8%) — gần như không TikTok (0,6%)"),
            ("Why", "Muốn được xem là đồng nghiệp chuyên nghiệp, đáng tin cậy"),
            ("How (rào cản tiếp cận)", "Đã quen DeepL/ChatGPT/từ điển Nhật-Hoa chuyên dụng"),
        ],
        "pain": "Dùng sai sắc thái/kính ngữ trong công việc mà không tự biết mình sai, vì chữ Hán quen mặt dễ chủ quan",
        "driver": "Ngay lúc soạn email/báo cáo; cao điểm báo cáo cuối năm",
        "barrier": "Chưa xác nhận Mazii xử lý tốt tiếng Hoa phồn thể/kính ngữ — cần QA trước khi cam kết",
        "insight": "Lo dùng sai sắc thái mà không tự biết — vì đồng nghiệp Nhật hiếm khi góp ý thẳng, sợ bị đánh giá thiếu chuyên nghiệp một cách âm thầm",
        "mazii": "Ví dụ phân biệt cách dùng đúng/sai theo ngữ cảnh công sở → chắc chắn trước khi gửi thật (ĐIỀU KIỆN: cần QA xác nhận chất lượng tiếng Hoa phồn thể/kính ngữ trước khi dùng thật).\nTính năng đang dùng nhiều: CHƯA CÓ dữ liệu riêng cho Đài Loan — hệ thống đo hiện gộp chung nhóm ngôn ngữ Hoa với Trung Quốc, mẫu quá nhỏ để tách (đây là khoảng trống, không phải bằng 0).",
        "key_message": "“Biết chữ chưa đủ — dùng đúng mới tính.”\nDòng phụ khi triển khai: “Đồng nghiệp sẽ không nói bạn sai — chỉ âm thầm đánh giá. Chắc đúng trước khi gửi, không đợi ai nhắc.”",
    },
]

# Bảng so sánh 3 persona cạnh nhau (1 cột nhãn + 3 cột persona)
r = R("TỔNG HỢP 3 PERSONA — Campaign NU Organic JP")
M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=NAVY,fg=PAPER,bold=True,sz=12,ha="LEFT")

hdr = R("", personas[0]["name"], personas[1]["name"], personas[2]["name"])
F(hdr,0,1,1,bg=INK,fg=PAPER,bold=True)
for ci,p in enumerate(personas):
    F(hdr,1+ci,1,1,bg=p["bg"],fg=PAPER,bold=True,ha="CENTER",sz=11)

sub_r = R("", personas[0]["sub"], personas[1]["sub"], personas[2]["sub"])
for ci,p in enumerate(personas):
    F(sub_r,1+ci,1,1,bg=p["alt"],italic=True,sz=8)
F(sub_r,0,1,1,bg=INK,fg=PAPER)

def cmp_row(label, key, alt=False, bold_label=True):
    bg_default = GRAY_LT if alt else PAPER
    r = R(label, personas[0][key], personas[1][key], personas[2][key])
    F(r,0,1,1,bg=BLUE,fg=PAPER,bold=bold_label)
    for ci,p in enumerate(personas):
        F(r,1+ci,1,1,bg=bg_default)
    return r

w5h_keys = ["Who","What","When","Where","Why","How (rào cản tiếp cận)"]
for i,k in enumerate(w5h_keys):
    r = R(k, personas[0]["w5h"][i][1], personas[1]["w5h"][i][1], personas[2]["w5h"][i][1])
    bg_default = GRAY_LT if i%2==1 else PAPER
    F(r,0,1,1,bg=BLUE,fg=PAPER,bold=True)
    for ci in range(3):
        F(r,1+ci,1,1,bg=bg_default)

cmp_row("Painpoint", "pain", alt=False)
cmp_row("Driver", "driver", alt=True)
cmp_row("Barrier", "barrier", alt=False)
cmp_row("Insight (điều giấu kín)", "insight", alt=True)
cmp_row("Mazii giúp gì", "mazii", alt=False)

km_r = R("Key Message", personas[0]["key_message"], personas[1]["key_message"], personas[2]["key_message"])
F(km_r,0,1,1,bg=YELLOW,fg=INK,bold=True)
for ci in range(3):
    F(km_r,1+ci,1,1,bg=CREAM,bold=True)

BLK(2)

# ═══════════════════════════════════════════════════════════════════════════
# 3. ĐỐI THỦ CÙNG MÙA
# ═══════════════════════════════════════════════════════════════════════════
sec_header("Đối thủ cùng mùa", bg=NAVY)
BLK(1)
r = R("Nguồn: báo cáo 9 đối thủ (Migii, Todaii, Bunpo, MOJi, Jdict, Yomiwa, Takoboto, Nihongo, MARU + HeyJapan), 16/09/2026 — chỉ phần cùng chủ đề (mùa JLPT T12)")
M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=CREAM,italic=True,sz=9)
BLK(1)

r = R("Đối thủ","Họ làm gì","Mình tham khảo được gì")
w = table_header(r, ["Đối thủ","Họ làm gì","Mình tham khảo được gì"], bg=BLUE, widths=[1,2,1])
comp_rows = [
    ("Migii JLPT", "Đang chạy “JLPT Arena — Road to JLPT December”: gamified thi thử + leaderboard + comment-to-win, 5 vòng, thưởng tiền mặt ở Indonesia", "Đúng mùa với campaign này (JLPT 06/12) — nhưng họ chơi ồn ào/thi đua, Mazii có thể khác biệt bằng góc “ân thầm, riêng tư”"),
    ("Todaii", "Chạy đều IG tiếng Anh ~18,8 bài/tuần, giảm giá -50% always-on, đẩy tính năng AI chat luyện nói", "Họ dồn lực 1 kênh (IG) — kênh Facebook/YouTube vẫn còn trống cho Mazii ở nhóm lao động/TW"),
]
for i,row in enumerate(comp_rows):
    table_row(row, w, alt=(i%2==1))
BLK(1)
r = R("Nhịp chung: cả 2 đối thủ chính đều bám mốc JLPT T12 làm trục truyền thông.\nKhoảng trống: chưa ai nhắm riêng nhóm lao động/du học ngoài-Việt hay nhóm Đài Loan — đây là khoảng trắng Mazii có thể chiếm trước.\nGiới hạn: chỉ đo được trên Instagram công khai, chưa có chi tiêu paid ads hay dữ liệu Facebook/TikTok của đối thủ.")
M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=GRAY_LT,sz=9)
BLK(2)

# ═══════════════════════════════════════════════════════════════════════════
# 4. TRONG APP / PHẦN VIỆC PRODUCT
# ═══════════════════════════════════════════════════════════════════════════
sec_header("Trong app / phần việc Product", bg=NAVY)
BLK(1)
r = R("ĐANG CHỜ — chưa chốt. Flow trải nghiệm trong app (splash, onboarding, tính năng dẫn dắt theo từng persona, cơ chế đẩy sale NU) sẽ được thiết kế sau khi Big Idea tổng thể hoàn tất, dựa trên 3 Key Message đã chốt ở trên. Đây là câu hỏi lớn thứ 2 của Leader MKT, chưa có câu trả lời.")
M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=rgb_hex("FFF3CD"),italic=True,sz=10,ha="LEFT")
BLK(2)

# ═══════════════════════════════════════════════════════════════════════════
# 5. NGUỒN
# ═══════════════════════════════════════════════════════════════════════════
sec_header("Nguồn", bg=NAVY)
BLK(1)
sources = [
    ("Sheet INSIGHT nội bộ — Audience Insights ID/MM/NP/TW (06/11/2026)", "Target audience, pain point, driver/barrier 4 quốc tịch", "T1 — bản ghi nghiên cứu, mức tin hỗn hợp theo mục"),
    ("Hành vi học tiếng Nhật 4 quốc tịch VN/ID/MM/NP", "jp_research_all_20261027_foreign-worker-learning-behavior-vn-id-mm-np.md", "T2 — secondary research, qua The Evil"),
    ("Dữ liệu ngôn ngữ trong app JP (GA4)", "knowledge-base/insights/jp.md — mẫu 4 ngày, kiểm 07/11/2026", "T1 — đo trực tiếp"),
    ("Business Metrics JP", "Raw Data/Business Metrics — Oct 2026 + Nov-Dec 2025 YoY", "T1 — đo trực tiếp"),
    ("Báo cáo 9 đối thủ truyền thông", "global_competitors_all_20260916_truyenthong-9doithu", "T1 — đo trực tiếp qua Graph API, chỉ phủ Instagram"),
    ("Campaign tham chiếu “Sống tốt ở Nhật”", "campaign-kpi-tree_JP_song-tot-o-nhat_20260721-20260821", "T3 — tham khảo mô hình, chưa có kết quả thực tế đo được"),
    ("Nghiên cứu bổ sung động lực Nepal/Myanmar (ISA, JASSO, CESLAM, J-STAGE)", "Do Leader MKT cung cấp, 08/11/2026", "T2 — tổng hợp học thuật/chính thức, qua Leader xác nhận dùng góc kinh tế"),
]
r = R("Nguồn","Đường dẫn / Ghi chú","Mức tin")
w = table_header(r, ["Nguồn","Đường dẫn / Ghi chú","Mức tin"], bg=BLUE, widths=[1,2,1])
for i,row in enumerate(sources):
    table_row(row, w, alt=(i%2==1))

BLK(1)
r = R(f"Dựng bởi Campaign Holder (Claude) | Yêu cầu bởi: Leader MKT - AnhBTN | Cập nhật: 08/11/2026")
M(r,0,1,NCOLS); F(r,0,1,NCOLS,bg=INK,fg=PAPER,italic=True,sz=9,ha="CENTER")

# ── Upload ────────────────────────────────────────────────────────────────
print(f"{len(ROWS)} rows | {len(FMT)} format | {len(MERGE)} merge")

sheets.values().clear(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'").execute()
print("Cleared")

# Unmerge TRƯỚC khi ghi giá trị — ghi vào ô đang merge cũ sẽ làm rơi mất chữ ở các ô không phải top-left
WIPE_ROWS = max(len(ROWS)+20,300)
WIPE_COLS = 15
sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[{"unmergeCells":{"range":{
    "sheetId":TARGET_GID,"startRowIndex":0,"endRowIndex":WIPE_ROWS,
    "startColumnIndex":0,"endColumnIndex":WIPE_COLS}}}]}).execute()
print("Unmerged old ranges")

# Xoá sạch format cũ (màu nền/chữ còn sót từ lần chạy trước, kể cả các cột thừa ngoài NCOLS)
sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[{"repeatCell":{
    "range":{"sheetId":TARGET_GID,"startRowIndex":0,"endRowIndex":WIPE_ROWS,
             "startColumnIndex":0,"endColumnIndex":WIPE_COLS},
    "cell":{"userEnteredFormat":{}},
    "fields":"userEnteredFormat"}}]}).execute()
print("Cleared old formatting")

sheets.values().update(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'!A1",
    valueInputOption="USER_ENTERED", body={"values":ROWS}).execute()
print(f"Wrote {len(ROWS)} rows")

BS=50
for i in range(0,len(MERGE),BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID,body={"requests":MERGE[i:i+BS]}).execute()
print(f"Merged {len(MERGE)}")

for i in range(0,len(FMT),BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID,body={"requests":FMT[i:i+BS]}).execute()
print(f"Formatted {len(FMT)}")

sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID,body={"requests":[
    {"updateDimensionProperties":{"range":{"sheetId":TARGET_GID,"dimension":"COLUMNS","startIndex":i,"endIndex":i+1},"properties":{"pixelSize":px},"fields":"pixelSize"}}
    for i,px in [(0,170),(1,330),(2,330),(3,330)]
]+[
    # Trả cột thừa (E trở đi, còn sót rộng từ lần chạy trước) về mặc định
    {"updateDimensionProperties":{"range":{"sheetId":TARGET_GID,"dimension":"COLUMNS","startIndex":NCOLS,"endIndex":WIPE_COLS},"properties":{"pixelSize":100},"fields":"pixelSize"}}
]+[{"updateSheetProperties":{"properties":{"sheetId":TARGET_GID,"gridProperties":{"frozenRowCount":2}},"fields":"gridProperties.frozenRowCount"}}]}).execute()
print("Column widths + freeze")

print(f"\nXONG: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={TARGET_GID}")
