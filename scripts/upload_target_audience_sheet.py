"""
Upload Target Audience Research Report (v2 — revised) to Google Sheets
Sheet: https://docs.google.com/spreadsheets/d/1ttHJIQcqY3O9Nos85d8cJ8MBiRX8Ft_d1y_3F-JcapQ
SA: sa-workspace.json
"""
import sys, os
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SA_PATH = ROOT / "config" / "sa-workspace.json"
SPREADSHEET_ID = "1ttHJIQcqY3O9Nos85d8cJ8MBiRX8Ft_d1y_3F-JcapQ"
TARGET_GID = 954021154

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
    print(f"❌ Không tìm thấy sheet gid={TARGET_GID}"); sys.exit(1)
print(f"✅ Sheet: '{sheet_name}'")

# ── Color palette ─────────────────────────────────────────────────────────────
def rgb(r,g,b): return {"red":r/255,"green":g/255,"blue":b/255}

NAVY       = rgb(13,71,161)
BLUE_HDR   = rgb(21,101,192)
BLUE_DIM   = rgb(30,136,229)
BLUE_ALT   = rgb(227,242,253)
BLUE_TBL   = rgb(100,181,246)
ORANGE_HDR = rgb(230,81,0)
ORANGE_DIM = rgb(251,140,0)
ORANGE_ALT = rgb(255,243,224)
ORANGE_TBL = rgb(255,183,77)
GREEN_HDR  = rgb(21,128,61)
GREEN_ALT  = rgb(232,245,233)
GREEN_TBL  = rgb(129,199,132)
PURPLE_HDR = rgb(69,39,160)
PURPLE_ALT = rgb(237,231,246)
TEAL_HDR   = rgb(0,77,64)
TEAL_ALT   = rgb(224,242,241)
RED_DRV    = rgb(183,28,28)
WHITE      = rgb(255,255,255)
LIGHT_GRAY = rgb(245,245,245)
GRAY_FG    = rgb(55,71,79)
RED_ROW    = rgb(255,235,238)
DARK_TEXT  = rgb(33,33,33)

ROWS, FMT, MERGE = [], [], []

def R(*cells):
    ROWS.append(list(cells))
    return len(ROWS) - 1

def BLK(n=1):
    for _ in range(n): ROWS.append([""])

def M(r,c,rs=1,cs=1):
    MERGE.append({"mergeCells":{"range":{
        "sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+rs,
        "startColumnIndex":c,"endColumnIndex":c+cs},"mergeType":"MERGE_ALL"}})

def F(r,c,rs=1,cs=1,bg=None,fg=None,bold=False,italic=False,
      sz=10,ha="LEFT",va="MIDDLE",wrap=True,borders=None):
    cf = {"textFormat":{"bold":bold,"italic":italic,"fontSize":sz},
          "horizontalAlignment":ha,"verticalAlignment":va,
          "wrapStrategy":"WRAP" if wrap else "OVERFLOW_CELL"}
    if bg: cf["backgroundColor"]=bg
    if fg: cf["textFormat"]["foregroundColor"]=fg
    if borders: cf["borders"]=borders
    FMT.append({"repeatCell":{
        "range":{"sheetId":TARGET_GID,"startRowIndex":r,"endRowIndex":r+rs,
                 "startColumnIndex":c,"endColumnIndex":c+cs},
        "cell":{"userEnteredFormat":cf},
        "fields":"userEnteredFormat.backgroundColor,userEnteredFormat.textFormat,"
                 "userEnteredFormat.horizontalAlignment,userEnteredFormat.verticalAlignment,"
                 "userEnteredFormat.wrapStrategy"}})

# ── Helper: section header ────────────────────────────────────────────────────
def sec(text, bg, sz=11, bold=True):
    r = R(text,"","","","")
    M(r,0,1,5); F(r,0,1,5,bg=bg,fg=WHITE,bold=bold,sz=sz,ha="LEFT")
    return r

def seg_header(text, bg):
    r = R(text,"","","","")
    M(r,0,1,5); F(r,0,1,5,bg=bg,fg=WHITE,bold=True,sz=13,ha="CENTER")

def tbl_hdr(row, bg, cols=(1,1,3)):
    a,b,c = cols
    F(row,0,1,a,bg=bg,bold=True)
    F(row,a,1,b,bg=bg,bold=True,ha="CENTER")
    F(row,a+b,1,c,bg=bg,bold=True)
    if b>1: M(row,a,1,b)
    if c>1: M(row,a+b,1,c)

def tbl_row(row, bg, a_bold=False, span_col2=True):
    F(row,0,1,1,bg=bg,bold=a_bold)
    F(row,1,1,1,bg=bg,ha="CENTER",bold=True)
    if span_col2: M(row,2,1,3); F(row,2,1,3,bg=bg)
    else: F(row,2,1,3,bg=bg)

def driver_row(row, bg_d, bg_b):
    M(row,0,1,2); M(row,2,1,3)
    F(row,0,1,2,bg=bg_d); F(row,2,1,3,bg=bg_b)

# ═══════════════════════════════════════════════════════════════════════════════
# HEADER
# ═══════════════════════════════════════════════════════════════════════════════
r=R("🎯  NGHIÊN CỨU ĐỐI TƯỢNG MỤC TIÊU — CAMPAIGN TRUYỀN THÔNG THƯƠNG HIỆU MAZII Q3/2026","","","","")
M(r,0,1,5); F(r,0,1,5,bg=NAVY,fg=WHITE,bold=True,sz=14,ha="CENTER")

r=R("📅  Campaign: 15/07 – 31/08/2026","","📋  Yêu cầu bởi: Campaign Holder - AnhBTN","","📆  05/07/2026")
M(r,0,1,2); M(r,2,1,2)
F(r,0,1,2,bg=BLUE_HDR,fg=WHITE,sz=10); F(r,2,1,2,bg=BLUE_HDR,fg=WHITE,sz=10,ha="CENTER"); F(r,4,1,1,bg=BLUE_HDR,fg=WHITE,sz=10,ha="RIGHT")

r=R("🏭  Brief 07/2026 — 2 segment đang làm việc tại Nhật: A-VN (Người Việt SSW/TITP) + B-EN (Filipino/Nepali/Indonesian/Myanmar SSW/TITP). Segment C (tham khảo) = Người Việt chuẩn bị sang Nhật (brief trước).","","","","")
M(r,0,1,5); F(r,0,1,5,bg=rgb(21,101,192),fg=WHITE,sz=10,ha="CENTER")

BLK(1)

# ═══════════════════════════════════════════════════════════════════════════════
# SEGMENT A — NGƯỜI ĐANG LÀM VIỆC TẠI NHẬT
# ═══════════════════════════════════════════════════════════════════════════════
seg_header("🇯🇵  SEGMENT A — NGƯỜI ĐANG LÀM VIỆC TẠI NHẬT  (SSW / TITP / ESD, Lao động chân tay)", BLUE_HDR)

r=R("📊  QUY MÔ: 336.196 SSW workers tại Nhật (06/2025, +18,2% YoY) | Tổng 2,3 triệu lao động nước ngoài (kỷ lục). Người Việt = 44,2% SSW (~148.500 người + ~200.000 TITP). Nhóm English-proficient: Philippines ~82.000, Nepal ~142.000 tổng, Indonesia ~70.000 SSW, Myanmar ~35.000 SSW.","","","","")
M(r,0,1,5); F(r,0,1,5,bg=BLUE_DIM,fg=WHITE,bold=False,sz=10)

BLK(1)

# ─── A1: NGƯỜI VIỆT ───────────────────────────────────────────────────────────
sec("👥  SUB-SEGMENT A1 — NGƯỜI VIỆT  (Vietnamese SSW/TITP)", BLUE_HDR, sz=11)

# Psychographic A1
sec("🧠  1. PSYCHOGRAPHIC", BLUE_DIM, sz=10)
r=R("  Chiều","Tóm tắt","Chi tiết / Evidence","",""); tbl_hdr(r, BLUE_TBL)
data=[
("💰  Động lực gốc","Tài chính & trách nhiệm gia đình","80% thực tập sinh Việt vay nợ để đi, TB JPY 540K (~90 triệu VNĐ). Mục tiêu: trả nợ, gửi tiền về, mua nhà. Không phải lựa chọn tự do."),
("😰  Tâm lý chủ đạo","Sợ mất mặt — áp lực làng xã",'"Điện thoại từ nhà về hỏi tháng này gửi được bao nhiêu là gánh nặng nhất." (VnExpress). Đi Nhật về không có tiền = thất bại công khai.'),
("🎯  Mindset TITP","Ngắn hạn — kiếm tiền tối đa 3–5 năm","Ít quan tâm phát triển dài hạn. Tỷ lệ bỏ trốn: 9.753 người năm 2023, phần lớn trong năm đầu."),
("📈  Mindset SSW","Trung–dài hạn — ổn định & thăng tiến","Được đổi việc. Tiếng Nhật = BẮT BUỘC để tăng lương, gia hạn visa, chuyển SSW-2 (đưa gia đình sang)."),
("❤️  Giá trị sống","Hy sinh hiện tại cho tương lai gia đình",'"Đi vì bố mẹ, vì em." Cộng đồng đồng hương cùng nhà trọ = nguồn hỗ trợ tinh thần duy nhất.'),
]
for i,(a,b,c) in enumerate(data):
    bg=BLUE_ALT if i%2==0 else WHITE
    r=R(a,b,c,"",""); tbl_row(r,bg,a_bold=True)

BLK(1)

# Behavioral A1
sec("📱  2. BEHAVIORAL", BLUE_DIM, sz=10)
r=R("  Hành vi","Tóm tắt","Chi tiết / Evidence","",""); tbl_hdr(r, BLUE_TBL)
data=[
("⏰  Thời điểm dùng điện thoại","19h–23h + cuối tuần","Peak tối sau ca làm. Trên tàu đi làm sáng. Android chiếm đa số (giá rẻ hơn iPhone)."),
("📲  TikTok","Giải trí chính + cộng đồng VN@JP","Xem content người Việt ở Nhật chia sẻ cuộc sống, tips sống sót. ReAct Asia: TikTok là kênh bày tỏ bức xúc & kết nối cộng đồng lao động di cư."),
("💬  Facebook + Zalo","Giao tiếp gia đình","Video call về nhà là ritual không thể thiếu. Facebook groups người Việt ở Nhật (100K+ members)."),
("🔍  Apps dùng thường xuyên","Mazii, Google Maps, LINE, Smiles Wallet","Mazii là app từ điển phổ biến nhất với người Việt tại Nhật. Smiles Wallet chuyển tiền về VN."),
("📸  Hành vi tra từ","OCR camera tức thì — số 1 use case","Chụp biển hiệu, tài liệu, bao bì → tra nghĩa ngay. KB nội bộ: OCR là killer use case #1 cho foreigners tại JP (Reddit r/japanlife, GaijinPot đồng thuận)."),
]
for i,(a,b,c) in enumerate(data):
    bg=BLUE_ALT if i%2==0 else WHITE
    r=R(a,b,c,"",""); tbl_row(r,bg,a_bold=True)

BLK(1)

# Painpoint A1
sec("😣  3. PAINPOINT", BLUE_DIM, sz=10)
r=R("  Painpoint","Mức độ","Chi tiết / Evidence","",""); tbl_hdr(r, BLUE_TBL)
data=[
("⚠️  Không đọc được tài liệu an toàn lao động","Nghiêm trọng","Biển báo máy móc, quy trình sản xuất toàn Kanji. Lao động nước ngoài bị tai nạn lao động gấp ĐÔI người Nhật — language barrier là risk factor chính (PMC)."),
("⚠️  Không hiểu sếp la → không sửa được","Nghiêm trọng","Căng thẳng leo thang. Không tự bảo vệ quyền lợi: không đọc được hợp đồng, phiếu lương → bị trả thấp hơn thực tế."),
("⚠️  Cô đơn — sức khỏe tâm thần","Nghiêm trọng","PMC 2024: 45,9% có lo âu nhẹ–nặng; 32,7% có trầm cảm trung bình–nặng. Cô đơn là yếu tố chính. Cultural stigma → không dám xin hỗ trợ."),
("🔶  Cuộc sống hàng ngày","Cao","Siêu thị: không đọc nhãn thực phẩm. Bệnh viện: không giải thích được triệu chứng. Thủ tục hành chính: toàn tiếng Nhật."),
("🔶  Áp lực tài chính dai dẳng","Cao","Nhiều người vẫn trả nợ sau 1–2 năm. Đồng Yên yếu 2022–2026 làm giá trị tiết kiệm gửi về giảm 10–20%."),
]
for i,(a,b,c) in enumerate(data):
    bg=BLUE_ALT if i%2==0 else WHITE
    r=R(a,b,c,"",""); tbl_row(r,bg,a_bold=True)

BLK(1)

# Driver & Barrier A1
sec("🚀  4. DRIVER & BARRIER đối với Mazii", BLUE_DIM, sz=10)
r=R("✅  DRIVER — Điều thúc đẩy","","🚫  BARRIER — Điều cản trở","","")
M(r,0,1,2); M(r,2,1,3)
F(r,0,1,2,bg=rgb(27,94,32),fg=WHITE,bold=True,ha="CENTER"); F(r,2,1,3,bg=RED_DRV,fg=WHITE,bold=True,ha="CENTER")
db=[
("🔥 Nhu cầu tra từ tức thì tại chỗ (OCR, reply sếp)\n→ Rất cao","😴 Kiệt sức sau ca làm 8–10 tiếng — không còn năng lượng học tối\n→ Rất cao (Barrier #1)"),
("💵 Tăng lương khi giỏi tiếng Nhật\n→ Cao","❌ App không sát thực tế nhà máy (tiếng Nhật lịch sự ≠ khẩu lệnh tại xưởng)\n→ Cao"),
("🏆 Tự chủ — không nhờ người khác (đọc đơn thuốc, hiểu hóa đơn)\n→ Cao","💭 Niềm tin 'N4 là đủ rồi' — thiếu động lực học thêm\n→ Trung bình"),
("📜 Upgrade visa TITP → SSW-2 (cần JLPT N3)\n→ Trung bình","💸 Chi phí Premium: ¥5.300 = 2,8% lương tháng TITP\n→ Trung bình"),
]
for i,(d,b) in enumerate(db):
    r=R(d,"",b,"",""); driver_row(r, GREEN_ALT if i%2==0 else WHITE, RED_ROW if i%2==0 else WHITE)

BLK(2)

# ─── SEGMENT B-EN: ENGLISH-SPEAKING WORKERS ─────────────────────────────────
BLK(2)
seg_header("🌏  SEGMENT B-EN — NGƯỜI NÓI TIẾNG ANH  (Filipino / Nepali / Indonesian / Myanmar SSW/TITP)", GREEN_HDR)

r=R("🎯  TẠI SAO QUAN TRỌNG VỚI MAZII?  Nhóm này ~200.000–300.000 lao động blue-collar tại Nhật (tương đương 40–50% cộng đồng Việt). Mazii GẦN NHƯ VÔ DANH với nhóm này — không tìm thấy mention nào trong community forum Philippines, Nepal, Indonesia. Duolingo thống trị vì không có đối thủ — không phải vì tốt.","","","","")
M(r,0,1,5); F(r,0,1,5,bg=GREEN_TBL,bold=True,sz=10)

BLK(1)

# Quy mô
sec("📊  Phân bổ quốc tịch (06/2025)", GREEN_HDR, sz=10)
r=R("  Quốc gia","Quy mô tại Nhật","English proficiency","Đặc điểm nổi bật","")
F(r,0,1,1,bg=GREEN_TBL,bold=True); F(r,1,1,1,bg=GREEN_TBL,bold=True,ha="CENTER"); F(r,2,1,1,bg=GREEN_TBL,bold=True); F(r,3,1,2,bg=GREEN_TBL,bold=True); M(r,3,1,2)
countries=[
("🇵🇭  Philippines","~32.600 SSW\n(MHLW xác nhận)","Cao — EF EPI #20–28\n(tiếng Anh = ngôn ngữ chính thức)","OFW culture: có POEA, quy trình chuẩn. Experienced, well-networked."),
("🇳🇵  Nepal","~142.000 tổng\n(ước tính — chưa MHLW riêng)","Trung bình–cao\n(giáo dục hệ Anh)","Cộng đồng TikTok Nepal@Japan rất mạnh."),
("🇮🇩  Indonesia","~70.000 SSW\n(ước tính MHLW)","Trung bình","WhatsApp ~90% penetration. Lương Nhật cao gấp 10×."),
("🇲🇲  Myanmar","~35.600 SSW\n(MHLW 2024)","Thấp","Tăng 60× từ 2021–2023. Thêm yếu tố thoát bất ổn chính trị."),
]
for i,(a,b,c,d) in enumerate(countries):
    bg=GREEN_ALT if i%2==0 else WHITE
    r=R(a,b,c,d,""); M(r,3,1,2)
    F(r,0,1,1,bg=bg,bold=True); F(r,1,1,1,bg=bg,ha="CENTER"); F(r,2,1,1,bg=bg); F(r,3,1,2,bg=bg)

BLK(1)

# Điểm cốt lõi — The English Wall (structural fact, not mindset)
r=R("🧱  'THE ENGLISH WALL' — ĐIỂM CỐT LÕI: TIẾNG ANH KHÔNG CÓ GIÁ TRỊ TẠI WORKPLACE NHẬT BLUE-COLLAR","","","","")
M(r,0,1,5); F(r,0,1,5,bg=rgb(74,20,140),fg=WHITE,bold=True,sz=11)

r=R("Dù English proficiency cao (Philippines EF EPI #20–28), tại blue-collar workplace Nhật: người Nhật tỉnh lẻ = EF EPI #96 (cuối bảng toàn cầu). Biển an toàn, lệnh giám sát, form bệnh viện, hợp đồng lao động — toàn tiếng Nhật. Nhóm B-EN phải học tiếng Nhật từ đầu, không có lợi thế gì so với người Việt. Đây là sự thật cấu trúc của thị trường Nhật, không phải kỳ vọng sai của người đi. (EF EPI 2024)","","","","")
M(r,0,1,5); F(r,0,1,5,bg=PURPLE_ALT,sz=10)

r=R("  Tình huống","Tiếng Anh có giúp?","Hậu quả","","")
M(r,2,1,3); F(r,0,1,1,bg=GREEN_TBL,bold=True); F(r,1,1,1,bg=GREEN_TBL,bold=True,ha="CENTER"); F(r,2,1,3,bg=GREEN_TBL,bold=True)
wall=[
("🏭  Giao tiếp với giám sát tại nhà máy","❌ Không","Người Nhật tỉnh lẻ gần như không nói tiếng Anh. EF EPI 2024 #96."),
("⚠️  Tài liệu an toàn lao động, biển báo máy","❌ Không","Toàn tiếng Nhật. Language barrier → nguy cơ tai nạn cao hơn (PMC)."),
("🏥  Bệnh viện tại tỉnh lẻ","❌ Không","Bác sĩ không nói tiếng Anh. Form điền bằng tiếng Nhật."),
("🏦  Thủ tục hành chính, ngân hàng","❌ Không","Toàn tiếng Nhật. Không ngoại lệ."),
("👥  Giao tiếp với migrant workers khác","✅ Có ích","English = lingua franca giữa Filipino/Nepali/Indonesian — nhưng không giúp khi giao tiếp với hệ thống Nhật."),
]
for i,(a,b,c) in enumerate(wall):
    bg=GREEN_ALT if i%2==0 else WHITE; col_b = rgb(200,230,201) if "✅" in b else rgb(255,205,210)
    r=R(a,b,c,"",""); M(r,2,1,3)
    F(r,0,1,1,bg=bg,bold=True); F(r,1,1,1,bg=col_b,ha="CENTER",bold=True); F(r,2,1,3,bg=bg)

r=R("⚡  CƠ HỘI: Không một app nào đang nói message này với English-speaking migrant workers tại Nhật. Mazii positioning: 'Your English is great. It just doesn't work here. Mazii does.'","","","","")
M(r,0,1,5); F(r,0,1,5,bg=rgb(74,20,140),fg=WHITE,bold=True,sz=10)

BLK(1)

# Psychographic B-EN
sec("🧠  1. PSYCHOGRAPHIC", GREEN_HDR, sz=10)
r=R("  Chiều","Chi tiết","","",""); M(r,1,1,4); tbl_hdr(r, GREEN_TBL, cols=(1,4,0))
psych_ben=[
("💰  Động lực kinh tế","Lương Nhật cao 8–10× quê nhà — driver chính không phân biệt quốc tịch. Chi phí migration VN cao nhất (JPY 688.143 — Japan ISA 2022) → người Việt áp lực nợ nặng hơn."),
("🌟  OFW culture (Philippines)","POEA cung cấp orientation bài bản trước xuất cảnh. Experienced, well-networked. Không bỡ ngỡ như người lần đầu đi."),
("💪  Resilience-first","Chấp nhận điều kiện khó khăn cao — mục tiêu tài chính rõ ràng là nguồn động lực chính."),
("⚡  Myanmar: yếu tố chính trị","Ngoài kinh tế, còn muốn thoát bất ổn sau đảo chính 2021. Dễ tổn thương hơn về tâm lý."),
("👥  Kết nối cộng đồng","Phụ thuộc mạng lưới đồng hương — đặc biệt quan trọng với Indonesia (khoảng cách văn hóa lớn) và Myanmar (ít hỗ trợ nhà nước)."),
]
for i,(a,b) in enumerate(psych_ben):
    bg=GREEN_ALT if i%2==0 else WHITE
    r=R(a,b,"","",""); M(r,1,1,4); F(r,0,1,1,bg=bg,bold=True); F(r,1,1,4,bg=bg)

BLK(1)

# Behavioral A2
sec("📱  2. BEHAVIORAL", GREEN_HDR, sz=10)
r=R("  Hành vi","Filipino","Nepali","Indonesian / Myanmar","")
F(r,0,1,1,bg=GREEN_TBL,bold=True); F(r,1,1,1,bg=GREEN_TBL,bold=True,ha="CENTER"); F(r,2,1,1,bg=GREEN_TBL,bold=True,ha="CENTER"); F(r,3,1,2,bg=GREEN_TBL,bold=True,ha="CENTER"); M(r,3,1,2)
beh_a2=[
("📱  Social media #1","Facebook (penetration cao nhất ĐNA) + TikTok","TikTok rất mạnh — cộng đồng Nepali@Japan có lượng content TikTok lớn","WhatsApp ~90% (Indo) + Facebook (Myanmar)"),
("📞  Liên lạc gia đình","Messenger / Facebook Video","Messenger / Viber","WhatsApp"),
("💬  LINE","Bắt buộc (giao tiếp sếp/employer Nhật)","Bắt buộc","Bắt buộc"),
("📚  App học tiếng Nhật đang dùng","Duolingo + JFT Official Materials — phổ biến nhưng thiếu workplace content","Duolingo, LingoDeer","Duolingo (không có app nào tốt hơn)"),
("🔍  Mazii","Gần như chưa biết đến","Gần như chưa biết đến","Gần như chưa biết đến"),
]
for i,(a,b,c,d) in enumerate(beh_a2):
    bg=GREEN_ALT if i%2==0 else WHITE
    r=R(a,b,c,d,""); M(r,3,1,2); F(r,0,1,1,bg=bg,bold=True); F(r,1,1,1,bg=bg); F(r,2,1,1,bg=bg); F(r,3,1,2,bg=bg)

BLK(1)

# Pain points — B-EN verified
sec("😣  3. PAINPOINT", GREEN_HDR, sz=10)
r=R("  Lớp","Painpoint","Nguồn / Tier","",""); tbl_hdr(r, GREEN_TBL)
pain_ben=[
("🗣️  Ngôn ngữ","Tiếng Anh không có giá trị tại workplace Nhật: biển báo, lệnh giám sát, giấy tờ y tế — toàn tiếng Nhật","EF EPI 2024 — Tier A"),
("⚠️  An toàn lao động","Lao động nước ngoài nguy cơ tai nạn cao hơn do rào cản ngôn ngữ — không đọc được tài liệu an toàn","PMC Occupational Safety — Tier A"),
("📋  Quyền lao động (TITP)","TITP workers dễ bị vi phạm hợp đồng, làm thêm giờ không được trả — khó khiếu nại khi không biết tiếng Nhật","IOM Labour Migration Japan Oct 2025 — Tier A"),
("🏠  Nhà ở","Phân biệt đối xử cho thuê — nhiều nơi từ chối cho người nước ngoài","Japan Times / OECD 2024 — Tier A"),
("🏥  Y tế","Bệnh viện tỉnh lẻ gần như không có staff tiếng Anh; thủ tục bảo hiểm y tế bằng tiếng Nhật","Structural — Tier B"),
("😔  Sức khỏe tâm thần","Cô đơn + cách ly xã hội kép (không biết tiếng Nhật, không có người Nhật nói tiếng Anh). PMC 2024: 45,9% lao động VN có lo âu nhẹ–nặng (dữ liệu VN, áp dụng tương tự).","PMC 2024 — Tier B cho EN segment"),
("📝  Hành chính","Đăng ký cư trú, tài khoản ngân hàng, gia hạn visa — toàn tiếng Nhật","Structural — Tier B"),
]
for i,(a,b,c) in enumerate(pain_ben):
    bg=GREEN_ALT if i%2==0 else WHITE
    r=R(a,b,c,"",""); M(r,2,1,3); F(r,0,1,1,bg=bg,bold=True); F(r,1,1,1,bg=bg); F(r,2,1,3,bg=bg,italic=True,ha="CENTER")

BLK(1)

# Driver & Barrier A2
sec("🚀  DRIVER & BARRIER — English-speaking workers", GREEN_HDR, sz=10)
r=R("✅  DRIVER — Điều thúc đẩy dùng Mazii","","🚫  BARRIER — Điều cản trở","","")
M(r,0,1,2); M(r,2,1,3)
F(r,0,1,2,bg=rgb(27,94,32),fg=WHITE,bold=True,ha="CENTER"); F(r,2,1,3,bg=RED_DRV,fg=WHITE,bold=True,ha="CENTER")
db=[
("🔥 'English Wall' moment: frustration tuần đầu → cần giải pháp thay thế ngay\n→ Rất cao","📉 Mazii gần như vô danh — không biết đến app này\n→ Rất cao (Barrier #1)"),
("📸 OCR camera — feature mà Duolingo không có; critical cho biển hiệu nhà máy\n→ Rất cao","🌐 Thiếu UI tiếng mẹ đẻ (Tagalog/Nepali/Hindi/Bengali)\n→ Cao"),
("🗣️ Luyện nói AI — không app nào có tính năng này cho nhóm này\n→ Cao","😴 Kiệt sức sau ca làm — cùng barrier với người Việt\n→ Cao"),
("🤝 Đã dùng tiếng Anh để giao tiếp với nhau → app cần UI tiếng Anh ổn\n→ Trung bình","💸 Chi phí Premium — nhưng thấp hơn người Việt do migration cost thấp hơn\n→ Trung bình"),
]
for i,(d,b) in enumerate(db):
    r=R(d,"",b,"",""); driver_row(r, GREEN_ALT if i%2==0 else WHITE, RED_ROW if i%2==0 else WHITE)

BLK(2)

# ═══════════════════════════════════════════════════════════════════════════════
# SEGMENT B
# ═══════════════════════════════════════════════════════════════════════════════
seg_header("✈️  SEGMENT B — NGƯỜI VIỆT CHUẨN BỊ SANG NHẬT  (Xuất cảnh T9–T11/2026, SSW/TITP Lao động chân tay)", ORANGE_HDR)

r=R("🌏  SEGMENT B: Người chuẩn bị sang Nhật lần đầu — đang đứng trước bước ngoặt lớn nhất cuộc đời. Họ không chỉ cần học tiếng: họ cần chuẩn bị tâm lý, kỹ năng sống và phản xạ thực tế cho một nơi xa lạ hoàn toàn.","","","","")
M(r,0,1,5); F(r,0,1,5,bg=ORANGE_DIM,fg=WHITE,bold=True,sz=10)

BLK(1)

# Psychographic B
sec("🧠  1. PSYCHOGRAPHIC (Tâm lý người lần đầu sang Nhật)", ORANGE_DIM, sz=10)
r=R("  Chiều","Tóm tắt","Chi tiết","",""); tbl_hdr(r, ORANGE_TBL)
data=[
("😊😰  Cảm xúc chủ đạo","Háo hức xen lẫn lo sợ thực sự",'"Cơ hội cuộc đời" vs "không biết chờ đợi gì phía trước." Hầu hết chưa từng đặt chân ra nước ngoài — mọi thứ đều là ẩn số.'),
("💸  Áp lực tài chính từ trước khi bay","Đã bỏ ra TB 115 triệu VNĐ, nhiều gia đình vay nợ","Phí môi giới + học phí tiếng Nhật + vé máy bay. Gia đình hy sinh nhiều — không thể về tay trắng."),
("🏠  Lần đầu thực sự xa nhà","Chưa từng sống xa gia đình dài ngày","Phần lớn thanh niên tỉnh lẻ chưa từng tự lo cho bản thân. Nhớ nhà là nỗi lo thực tế, xuất hiện từ trước khi bay."),
("🌟  Mindset","Đây là cơ hội đổi đời — không thể bỏ lỡ hay thất bại","Với người trẻ tỉnh lẻ thiếu cơ hội trong nước, đây là bước ngoặt định mệnh. Sợ thất bại trước mặt cả gia đình, làng xóm."),
("👥  Nguồn hỗ trợ tinh thần","Bạn cùng trung tâm đào tạo = người thân nhất giai đoạn này","Chia sẻ lo lắng, tips, đồng hành trong giai đoạn chờ bay. Người đã đi trước = nguồn thông tin tin cậy số 1."),
]
for i,(a,b,c) in enumerate(data):
    bg=ORANGE_ALT if i%2==0 else WHITE
    r=R(a,b,c,"",""); tbl_row(r,bg,a_bold=True)

BLK(1)

# Behavioral B
sec("📱  2. BEHAVIORAL (Giai đoạn chuẩn bị trước khi bay)", ORANGE_DIM, sz=10)
r=R("  Hành vi","Tóm tắt","Chi tiết","",""); tbl_hdr(r, ORANGE_TBL)
data=[
("📱  Tiêu thụ content chính","Xem thực tế cuộc sống ở Nhật — không phải học tiếng","TikTok/YouTube: 'ngày đầu ở Nhật thực tế như thế nào', 'ký túc xá ra sao', 'sếp Nhật tính cách thế nào', 'ăn gì ở Nhật'. Muốn hình dung được cuộc sống sắp tới."),
("🔍  Tìm kiếm thông tin","Thực tế > lý thuyết, cụ thể > trừu tượng","Google/TikTok: 'đi Nhật cần chuẩn bị gì', 'quy tắc ký túc xá', 'người Nhật tính cách thế nào', 'phân loại rác ở Nhật'. Sợ bị sốc văn hóa và làm sai hơn sợ không biết tiếng."),
("👥  Tin vào ai nhất","Người đã đi hơn bất kỳ brochure hay công ty nào","1 video review thực tế từ người đang ở Nhật > 10 brochure môi giới. Câu hỏi thường gặp trong group: 'Anh/chị dùng app gì bên đó? Có tiện không?'"),
("💬  Cộng đồng online","Group Facebook/Zalo XKLĐ + bạn cùng batch","Hỏi kinh nghiệm, tìm người cùng chuyến bay, chia sẻ lo lắng và giấy tờ. Kênh thông tin tin cậy nhất."),
("📲  Apps đang chuẩn bị","Google Translate, Google Maps — chưa biết Mazii tồn tại","Chưa có ai nhắc đến Mazii trong cộng đồng XKLĐ. Đây là khoảng trắng tiếp cận lớn nhất của campaign."),
]
for i,(a,b,c) in enumerate(data):
    bg=ORANGE_ALT if i%2==0 else WHITE
    r=R(a,b,c,"",""); tbl_row(r,bg,a_bold=True)

BLK(1)

# Painpoint B
sec("😣  3. PAINPOINT (Nỗi lo khi lần đầu đặt chân đến Nhật)", ORANGE_DIM, sz=10)
r=R("  Painpoint","Mức độ","Chi tiết","",""); tbl_hdr(r, ORANGE_TBL)
pain_b=[
("⚠️  Không biết xử lý tình huống bất ngờ bằng tiếng Nhật","Nghiêm trọng","Ốm đau, tai nạn lao động, bị sếp la mắng — những tình huống không thể chờ, không có ai bên cạnh để nhờ. Lần đầu phải tự xử lý mà không có kinh nghiệm."),
("⚠️  Không hiểu văn hóa làm việc Nhật","Nghiêm trọng","Thứ bậc đàn anh-đàn em, quy tắc ngầm không ai nói thẳng, cách phản hồi khi bị la. Sai 1 lần có thể bị đánh giá mãi. Không có kinh nghiệm nào để chuẩn bị từ trước."),
("⚠️  Cô đơn và nhớ nhà ngay từ những ngày đầu","Nghiêm trọng","Lần đầu xa gia đình dài ngày, không có người thân. Hàng rào ngôn ngữ khiến không kết bạn được với người Nhật xung quanh. PMC 2024: 45,9% lao động VN có lo âu nhẹ-nặng."),
("🔶  Không hình dung được cuộc sống hàng ngày","Cao","Ăn gì, đi đâu, mua sắm ở đâu, phân loại rác, đi làm bằng gì, quy tắc ký túc xá — mọi thứ đều mới hoàn toàn và không ai chỉ trước."),
("🔶  Thiếu kỹ năng sống độc lập","Cao","Nhiều người chưa từng tự nấu ăn, quản lý tiền, xử lý giấy tờ hành chính. Nhật Bản = lần đầu phải tự lo tất cả, trong một hệ thống hoàn toàn xa lạ."),
("🔶  Áp lực không được thất bại","Cao","Gia đình đã vay nợ, hy sinh nhiều. 'Về tay trắng' = thất bại công khai trước làng xóm và gia đình. Áp lực này có từ trước khi bay."),
]
for i,(a,b,c) in enumerate(pain_b):
    bg=ORANGE_ALT if i%2==0 else WHITE
    r=R(a,b,c,"",""); tbl_row(r,bg,a_bold=True)

BLK(1)

# Driver & Barrier B
sec("🚀  4. DRIVER & BARRIER", ORANGE_DIM, sz=10)
r=R("✅  DRIVER — Điều thúc đẩy dùng Mazii","","🚫  BARRIER — Điều cản trở","","")
M(r,0,1,2); M(r,2,1,3)
F(r,0,1,2,bg=rgb(27,94,32),fg=WHITE,bold=True,ha="CENTER"); F(r,2,1,3,bg=RED_DRV,fg=WHITE,bold=True,ha="CENTER")
db=[
("📸 OCR tra biển hiệu, ký hiệu, tài liệu tức thì — không cần gõ, chỉ cần chụp\n→ Rất cao","💭 'Sang đó tự khắc quen' — không thấy cần chuẩn bị trước\n→ Cao (Barrier #1)"),
("👥 Social proof từ người đã đi: 'Mazii giúp tôi không bị sốc tuần đầu'\n→ Cao","🌪️ Cognitive overload trước bay: lo giấy tờ, gia đình, đồ đạc — chưa có bandwidth nghĩ đến app\n→ Cao"),
("🗣️ Luyện nói AI — tập phản xạ trước khi phải đối mặt với người Nhật thật\n→ Cao","📱 Không biết Mazii tồn tại — chưa ai nhắc đến trong cộng đồng XKLĐ\n→ Cao (khoảng trắng lớn nhất)"),
("⚡ Urgency 'prep window': còn vài tuần trước khi bay — mỗi ngày chuẩn bị là lợi thế thực tế\n→ Trung bình–Cao","📉 Info overload: quá nhiều lời khuyên, không biết chuẩn bị gì cho đúng\n→ Trung bình"),
]
for i,(d,b) in enumerate(db):
    r=R(d,"",b,"",""); driver_row(r, GREEN_ALT if i%2==0 else WHITE, RED_ROW if i%2==0 else WHITE)

BLK(2)

# ═══════════════════════════════════════════════════════════════════════════════
# SO SÁNH TỔNG HỢP
# ═══════════════════════════════════════════════════════════════════════════════
seg_header("🔄  BẢNG SO SÁNH TỔNG HỢP: A-VN / B-EN / C (Tham khảo)", PURPLE_HDR)

r=R("  Chiều","Seg A-VN — Người Việt @Nhật","Seg B-EN — English @Nhật","Seg C (Tham khảo) — VN chuẩn bị bay","")
F(r,0,1,1,bg=rgb(103,58,183),fg=WHITE,bold=True)
F(r,1,1,1,bg=BLUE_HDR,fg=WHITE,bold=True,ha="CENTER")
F(r,2,1,1,bg=GREEN_HDR,fg=WHITE,bold=True,ha="CENTER")
F(r,3,1,2,bg=ORANGE_HDR,fg=WHITE,bold=True,ha="CENTER"); M(r,3,1,2)

compare=[
("💭 Cảm xúc chủ đạo","Mệt mỏi + cô đơn + áp lực tiền","Cô đơn + tiếng Anh không giúp được tại workplace","Háo hức xen lo sợ — chưa biết chờ đợi gì phía trước"),
("🎯 Nhu cầu tiếng Nhật","Tức thì & thực tế — dùng ngay trong ca làm","Tức thì — phải học từ zero bất kể English giỏi","Chuẩn bị phản xạ thực tế cho tuần đầu ở một nơi xa lạ"),
("🔥 Driver mạnh nhất","Tăng lương, tự chủ, OCR tra từ tại chỗ","OCR tức thì + Luyện nói AI từ interface tiếng Anh","Social proof từ người đi trước + bớt bỡ ngỡ thực tế ngay tuần đầu"),
("🚫 Barrier mạnh nhất","Kiệt sức sau ca, app không sát thực tế xưởng","Mazii vô danh; thói quen Duolingo","Không biết Mazii tồn tại, 'sang đó tự khắc quen', cognitive overload"),
("📣 Kênh tiếp cận","TikTok VN@JP, Facebook cộng đồng VN ở Nhật","TikTok Filipino/Nepali Japan, Facebook Groups","TikTok VN, YouTube, Group Facebook/Zalo XKLĐ"),
("⭐ Feature #1 của Mazii","OCR camera (tra biển hiệu, tài liệu ngay lập tức)","OCR + Luyện nói AI (không có app nào khác cho use case này)","OCR + Luyện nói AI — bộ đôi sống sót cho tuần đầu tiên ở Nhật"),
("💬 Tone message","Empathy + đồng hành. Peer Voice.","'Your English is great. It just doesn't work here.'","Empathy cho 'lần đầu xa nhà' + urgency nhẹ. Peer Voice từ người đã trải qua."),
]
for i,(dim,a,b,c) in enumerate(compare):
    bg=PURPLE_ALT if i%2==0 else WHITE
    r=R(dim,a,b,c,""); M(r,3,1,2); F(r,0,1,1,bg=bg,bold=True); F(r,1,1,1,bg=bg); F(r,2,1,1,bg=bg); F(r,3,1,2,bg=bg)

BLK(2)

# ═══════════════════════════════════════════════════════════════════════════════
# INSIGHTS ĐẮT GIÁ
# ═══════════════════════════════════════════════════════════════════════════════
seg_header("💎  INSIGHTS ĐẮT GIÁ — Campaign Hook (4 Insights chiến lược)", TEAL_HDR)

insights=[
("⚔️  INSIGHT 1: 'Tiếng Nhật là Vũ Khí, không phải Kỹ năng'",
 "UNIVERSAL — Áp dụng cho cả 3 sub-segment",
 'Người lao động phổ thông không học tiếng Nhật vì muốn "phát triển bản thân." Họ học vì tiếng Nhật là VŨ KHÍ SINH TỒN: an toàn (đọc biển báo → không bị tai nạn), bảo vệ quyền lợi (đọc hợp đồng → không bị ăn chặn), thăng tiến (N3 → lương cao hơn), thoát cô đơn (nói được → được tôn trọng).\n\nREFRAME CAMPAIGN: Mazii không phải app "học tiếng Nhật" — Mazii là VŨ KHÍ của người lao động ở Nhật. Cảm xúc chủ đạo: DIGNITY + AGENCY (tự trọng + tự chủ), không phải "học để tiến bộ."'),
("🧱  INSIGHT 2: 'The English Wall' (Segment B-EN — English-speaking workers)",
 "Cơ hội positioning CHƯA AI KHAI THÁC",
 'Nhóm B-EN có English proficiency cao — nhưng Nhật Bản là một trong số ít quốc gia nơi tiếng Anh không giúp gì tại blue-collar workplace. Đây là sự thật CẤU TRÚC của thị trường Nhật (EF EPI 2024 #96), không phải kỳ vọng sai của người đi. Filipino workers có OFW orientation bài bản — họ không naive. Nhưng thực tế vẫn vậy: mọi tài liệu lao động, lệnh sếp, form bệnh viện đều bằng tiếng Nhật.\n\nMESSAGE: "Your English is great. It just doesn\'t work here. Mazii does."\n\nKHOẢNG TRẮNG: Không một app nào đang nói message này với EN-speaking migrant workers tại Nhật. Mazii = ứng viên duy nhất (OCR + Luyện nói AI + interface tiếng Anh).'),
("🎤  INSIGHT 3: 'Biết tiếng Nhật ≠ Sẵn sàng giao tiếp thực tế — The Speaking Gap' (Segment B)",
 "Segment B — Người chuẩn bị sang Nhật lần đầu",
 'Người chuẩn bị sang Nhật thường nghĩ "mình đã học tiếng Nhật là đủ rồi." Nhưng tiếng Nhật học trong lớp/app = chậm, chuẩn mực, có thời gian suy nghĩ. Tiếng Nhật ngoài xưởng, nhà máy = sếp nói nhanh, rút gọn, khẩu lệnh, phương ngữ, không chờ bạn.\n\nGAP này chưa app nào address cho người Việt lao động phổ thông chuẩn bị sang Nhật. Luyện nói AI của Mazii là đúng sản phẩm, đúng thời điểm — khi người dùng đang trong giai đoạn có thời gian chuẩn bị nhưng chưa biết chuẩn bị gì.\n\nMESSAGE: "Bạn biết tiếng Nhật. Nhưng khi sếp nói với tốc độ gấp đôi và rút ngắn câu — bạn có hiểu không?"\nHoặc: "Tuần đầu ở Nhật — bạn sẽ không có thời gian để học lúc đó. Hãy luyện ngay bây giờ."'),
("🗓️  INSIGHT 4: 'Tuần Đầu Nhật Bản Quyết Định Tất Cả'",
 "UNIVERSAL — Đặc biệt powerful cho Segment B (timing trùng với prep window)",
 'Nghiên cứu và community insights đồng thuận: 1–3 tháng đầu tại Nhật quyết định toàn bộ quỹ đạo. Người giao tiếp được từ ngày đầu: ít tai nạn lao động, ít bỏ trốn (9.753 người Việt bỏ trốn năm 2023, phần lớn trong năm đầu), lương và cơ hội tốt hơn, ít trầm cảm.\n\nCHO SEGMENT B: Campaign 15/07–31/08 = PREP WINDOW — mỗi phút luyện nói AI bây giờ = đầu tư trực tiếp vào tuần đầu tiên quan trọng nhất.\n\nMESSAGE: "Tuần đầu tiên ở Nhật — anh sẽ không có thời gian để học. Hãy chuẩn bị bây giờ."'),
]

for i,(title,scope,body) in enumerate(insights):
    bg=TEAL_ALT if i%2==0 else WHITE
    r_t=R(title,"","","",""); M(r_t,0,1,5); F(r_t,0,1,5,bg=TEAL_HDR,fg=WHITE,bold=True,sz=11)
    r_s=R(scope,"","","",""); M(r_s,0,1,5); F(r_s,0,1,5,bg=GREEN_TBL,bold=True,sz=10)
    r_b=R(body,"","","",""); M(r_b,0,1,5); F(r_b,0,1,5,bg=bg,sz=10)
    BLK(1)

BLK(1)

# Định hướng content
seg_header("🎬  ĐỊNH HƯỚNG NỘI DUNG CAMPAIGN — Tổng hợp cho Campaign Holder", TEAL_HDR)
r=R("  Segment","Hero Message","Feature #1","Content Angle","Tone")
F(r,0,1,1,bg=rgb(0,77,64),fg=WHITE,bold=True); F(r,1,1,1,bg=rgb(0,77,64),fg=WHITE,bold=True); F(r,2,1,1,bg=rgb(0,77,64),fg=WHITE,bold=True); F(r,3,1,1,bg=rgb(0,77,64),fg=WHITE,bold=True); F(r,4,1,1,bg=rgb(0,77,64),fg=WHITE,bold=True)
content_dir=[
("🇻🇳  A-VN — Người Việt @Nhật","Mazii — vũ khí của người đang làm việc ở Nhật","OCR camera (tra biển hiệu, tài liệu an toàn tức thì)","Tình huống thật: sếp la, biển báo không đọc được → Mazii giải quyết ngay","Empathetic. Peer Voice. Không motivational sáo rỗng."),
("🌏  B-EN — English @Nhật","Your English is great. It just doesn't work here. Mazii does.","OCR + Luyện nói AI (không app nào khác có đủ 2 feature này)","The English Wall: tiếng Anh giỏi nhưng không giúp ích tại workplace Nhật → Mazii là cầu nối","Direct, honest. English copy. Không cần dịch."),
("✈️  C (Tham khảo) — VN chuẩn bị bay","Tuần đầu tiên ở Nhật — bạn sẽ không có thời gian để học lúc đó. Hãy chuẩn bị ngay bây giờ.","OCR camera + Luyện nói AI — bộ đôi sống sót cho tuần đầu tiên","Empathy 'lần đầu xa nhà'. Social proof từ người đã đi: 'Nhờ Mazii tuần đầu tôi không bị sốc'.","Peer Voice. Đồng cảm nỗi lo lần đầu + urgency nhẹ. Không motivational sáo rỗng."),
]
for i,(seg,msg,feat,angle,tone) in enumerate(content_dir):
    bg=TEAL_ALT if i%2==0 else WHITE
    r=R(seg,msg,feat,angle,tone)
    F(r,0,1,1,bg=bg,bold=True); F(r,1,1,1,bg=bg); F(r,2,1,1,bg=bg,italic=True); F(r,3,1,1,bg=bg); F(r,4,1,1,bg=bg)

BLK(1)

r=R("📚  NGUỒN THAM KHẢO CHÍNH: JMA Journal 2025 | PMC 2024 (mental health + occupational accidents) | IOM 2025 | OECD 2024 | Sage Journals 2025 | JCSH 2025 | Japan Times 2026 | East Asia Forum 2024 | VnExpress | The Vietnamese Magazine 07/2025 | EF EPI 2024 | TokuteiGino.edu.vn | POEA | Nippon.com | KB nội bộ Mazii","","","","")
M(r,0,1,5); F(r,0,1,5,bg=GRAY_FG,fg=WHITE,italic=True,sz=9)

# ── Upload ────────────────────────────────────────────────────────────────────
print(f"📝 {len(ROWS)} rows | {len(FMT)} format | {len(MERGE)} merge")

sheets.values().clear(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'").execute()
print("✅ Cleared")

sheets.values().update(spreadsheetId=SPREADSHEET_ID, range=f"'{sheet_name}'!A1",
    valueInputOption="USER_ENTERED", body={"values":ROWS}).execute()
print(f"✅ Wrote {len(ROWS)} rows")

sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID, body={"requests":[{"unmergeCells":{"range":{
    "sheetId":TARGET_GID,"startRowIndex":0,"endRowIndex":len(ROWS)+5,
    "startColumnIndex":0,"endColumnIndex":5}}}]}).execute()

BS=50
for i in range(0,len(MERGE),BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID,body={"requests":MERGE[i:i+BS]}).execute()
print(f"✅ Merged {len(MERGE)}")

for i in range(0,len(FMT),BS):
    sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID,body={"requests":FMT[i:i+BS]}).execute()
print(f"✅ Formatted {len(FMT)}")

sheets.batchUpdate(spreadsheetId=SPREADSHEET_ID,body={"requests":[
    {"updateDimensionProperties":{"range":{"sheetId":TARGET_GID,"dimension":"COLUMNS","startIndex":i,"endIndex":i+1},"properties":{"pixelSize":px},"fields":"pixelSize"}}
    for i,px in [(0,270),(1,220),(2,340),(3,180),(4,160)]
]+[{"updateSheetProperties":{"properties":{"sheetId":TARGET_GID,"gridProperties":{"frozenRowCount":4}},"fields":"gridProperties.frozenRowCount"}}]}).execute()
print("✅ Column widths + freeze")

print(f"\n🎉 XONG: https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/edit#gid={TARGET_GID}")
