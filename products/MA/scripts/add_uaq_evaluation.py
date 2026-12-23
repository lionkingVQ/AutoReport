"""
Thêm sheet Nhận Xét & Đánh Giá Hiệu Quả vào UAQ Excel
"""
import os
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Reports', 'Visual',
                    'uaq-google-ads-jp-android-20260420.xlsx')

# ── Palette (Mazii Brand) ──────────────────────────────────────
BLUE_D = "0B54C0"; BLUE = "1371E2"; BLUE_L = "E7F1FC"
GREEN  = "31CC66"; GREEN_L = "EAFAF0"
RED    = "D9362A"; RED_L   = "FBEBEA"
YELLOW = "FFB700"; YELLOW_L= "FFF8E6"
PURPLE = "A252D5"; PURPLE_L= "F4EAFA"
GREY_D = "4A5568"; GREY_L  = "F5F6FA"; WHITE = "FFFFFF"; BLACK = "1B1B1A"

def fill(hex_): return PatternFill("solid", fgColor=hex_)
def font(bold=False, color=WHITE, size=10, italic=False):
    return Font(bold=bold, color=color, size=size, name="Montserrat", italic=italic)
def center(wrap=False): return Alignment(horizontal="center", vertical="center", wrap_text=wrap)
def left(wrap=True):    return Alignment(horizontal="left",   vertical="center", wrap_text=wrap)
def side(): return Side(style="thin", color="D0D5E8")
def border(): return Border(left=side(), right=side(), top=side(), bottom=side())

def cell(ws, row, col, value="", bg=WHITE, fc=BLACK, bold=False, sz=10,
         align="left", wrap=True, italic=False, num_fmt=None):
    c = ws.cell(row=row, column=col, value=value)
    c.fill  = fill(bg)
    c.font  = Font(bold=bold, color=fc, size=sz, name="Montserrat", italic=italic)
    c.alignment = Alignment(
        horizontal=align, vertical="center", wrap_text=wrap
    )
    c.border = border()
    if num_fmt:
        c.number_format = num_fmt
    return c

def merge_cell(ws, r1, c1, r2, c2, value="", bg=WHITE, fc=BLACK,
               bold=False, sz=10, align="left", wrap=True, italic=False):
    ws.merge_cells(start_row=r1, start_column=c1, end_row=r2, end_column=c2)
    c = ws.cell(row=r1, column=c1, value=value)
    c.fill  = fill(bg)
    c.font  = Font(bold=bold, color=fc, size=sz, name="Montserrat", italic=italic)
    c.alignment = Alignment(horizontal=align, vertical="center", wrap_text=wrap)
    return c

def row_h(ws, row, h): ws.row_dimensions[row].height = h
def col_w(ws, col, w): ws.column_dimensions[get_column_letter(col)].width = w

# ── Evaluation Data ────────────────────────────────────────────
# Fields: (ad_group, score, tier, verdict, strengths, weaknesses, root_cause, action, priority, budget_direction)
EVAL = [
    (
        "Từ điển - ID", 100, "TOP",
        "Chất lượng cao nhất toàn campaign. User gắn kết sâu, tần suất quay lại tốt.",
        "• Eng time 15m37s — cao nhất\n• Events/session 60.96 — deep engagement\n• Sessions/user 7.83 — quay lại nhiều lần\n• Bounce 4.3% — thấp nhất",
        "• Volume rất thấp (145 users)\n• Có thể là niche audience đặc thù (người học ID → JP)\n• Chưa verify D7/D30 retention",
        "User dùng app như công cụ học hàng ngày. Intent rõ ràng (từ điển ID). Volume thấp do audience pool nhỏ.",
        "✅ Giữ nguyên creative hiệu quả\n✅ Test scale budget 1.5–2× để tìm ngưỡng bão hòa\n✅ Build lookalike audience từ nhóm này\n📋 Cần: D7 retention để confirm LTV",
        "🔺 Scale budget", "TĂNG"
    ),
    (
        "Tiếng Anh - dịch, tra cứu", 90, "TOP",
        "Hiệu quả tốt. User tra từ Anh–Nhật nhiều lần, có intent học rõ ràng.",
        "• Events/session 61.47 — cao nhất nhóm có volume lớn\n• Sessions/user 7.08 — returning tốt\n• Bounce 8.2% — trong ngưỡng tốt\n• Volume 2,583 — cao, có thể scale",
        "• Eng time 4m24s — ở ngưỡng medium\n• 24% new user → có thể là retargeting mix\n• Chưa rõ monetization rate",
        "User học tiếng Anh–Nhật, dùng tính năng dịch nhiều. Session ngắn hơn JLPT vì hành vi look-up (tra nhanh, không study dài).",
        "✅ Duy trì budget hiện tại\n✅ Test creative tập trung vào use-case 'học từ song ngữ'\n📋 Cần: Paywall view rate từ nhóm này",
        "➡ Giữ nguyên", "GIỮ"
    ),
    (
        "Tiếng Anh - Từ điển", 90, "TOP",
        "Hiệu quả ổn định. User có hành vi học từ vựng theo chiều sâu.",
        "• Sessions/user 10.66 — cao, loyalty tốt\n• Eng time 6m29s — engagement sâu\n• Bounce 9.5% — trong ngưỡng\n• Volume 1,714 — có thể scale",
        "• Events/session 51 — ở ngưỡng medium\n• 22.5% new user → mix acquisition/retention\n• Chưa rõ feature depth (flashcard? kanji?)",
        "User học từ điển tiếng Anh có thể là người học đa ngôn ngữ hoặc đang học JLPT qua tiếng Anh. Sessions/user cao cho thấy loyalty.",
        "✅ Duy trì budget\n✅ Test upsell trong creative: 'Học từ vựng JLPT bằng tiếng Anh'\n✅ A/B test creative nhắm feature flashcard",
        "➡ Giữ nguyên", "GIỮ"
    ),
    (
        "VI - Ôn thi JLPT ★", 90, "TOP",
        "⚠ LƯU Ý: Đây là RETARGETING campaign (First opens = 0). Sessions/user cao do user đã cài sẵn — KHÔNG so sánh trực tiếp với acquisition.",
        "• Sessions/user 19.86 — cao nhất toàn bộ (power users)\n• Bounce 4.3% — thấp\n• Eng time 5m44s — tốt\n• 100% returning user",
        "• First opens = 0: không đo được acquisition quality\n• Volume thấp (169 users)\n• Không biết paywall conversion rate từ nhóm này",
        "Đây là retargeting campaign nhắm user VI đã cài app. Sessions/user cao vì đây là user active. Score 90 phản ánh chất lượng engagement, không phải acquisition.",
        "✅ Tiếp tục retargeting — engagement tốt\n✅ ƯU TIÊN: Đo paywall CR từ nhóm này (đây là high-intent users)\n✅ Test push upsell subscription tới segment này\n⚠ Không tính vào KPI acquisition chung",
        "📊 Optimize riêng", "ĐO PAYWALL CR"
    ),
    (
        "Tiếng Anh - Kanji", 80, "TOP",
        "Hiệu quả tốt. User có intent học Kanji chuyên sâu, loyalty cao.",
        "• Sessions/user 12.41 — cao, quay lại nhiều\n• Bounce 5.5% — rất thấp\n• 86% returning user → loyalty tốt",
        "• Eng time 3m56s — ở ngưỡng medium-low\n• Events/session 52.97 — medium\n• Volume 531 — trung bình\n• First opens chỉ 72 — acquisition rate thấp",
        "User học Kanji có đặc thù session ngắn nhưng quay lại nhiều lần (spaced repetition behavior). Phù hợp với flashcard/kanji study pattern.",
        "✅ Duy trì budget\n✅ Creative test: nhấn mạnh 'học Kanji mỗi ngày 5 phút'\n✅ Tận dụng loyalty → test upsell JLPT prep bundle",
        "➡ Giữ nguyên", "GIỮ"
    ),
    (
        "JLPT", 75, "TOP",
        "⚠ Score 75 thấp hơn nhóm TOP khác do Sessions/user thấp — nhưng đây là artifact của 86% new user, KHÔNG phải tín hiệu chất lượng kém.",
        "• Eng time 10m03s — cao thứ 2 (chỉ sau Từ điển ID)\n• Events/session 120.86 — CAO NHẤT, gấp 2–3× nhóm khác\n• Bounce 5.6% — thấp\n• Volume 1,062 — khá\n• Intent rõ ràng nhất (ôn thi JLPT)",
        "• Sessions/user 2.86 — thấp do 86% new user (acquisition-heavy)\n• Cần D7 retention để confirm quality thực sự\n• CPI cao hơn các nhóm?",
        "Sessions/user thấp KHÔNG phải vấn đề — đây là campaign acquisition mới, user chưa có lịch sử dùng app. Engagement trong session (10m+, 120 events) cho thấy quality rất cao. Đây là signal mạnh nhất của intent học.",
        "🔺 ĐỀ XUẤT SCALE MẠNH nhất trong toàn bộ campaign\n✅ Test lookalike từ JLPT audience\n✅ Test creative tập trung vào 'JLPT N5/N4/N3 test prep'\n📋 URGENT: Lấy D7 retention để validate\n✅ Nếu D7 ≥ 20% → tăng budget 2–3×",
        "🔺🔺 Scale mạnh nhất", "TĂNG MẠNH"
    ),
    (
        "Dịch & Tra cứu", 67.5, "GOOD",
        "Hiệu quả trung bình. User dùng tính năng dịch nhanh, intent học không sâu bằng nhóm JLPT.",
        "• Bounce 4.3% — thấp tốt\n• Events/session 58.61 — gần ngưỡng tốt\n• Eng time 4m40s — medium",
        "• Sessions/user 5.16 — medium\n• 77.7% new user → chưa rõ retention\n• Intent có thể là 'dịch nhanh' vs 'học có chủ đích'",
        "User có hành vi look-up/dịch tức thời hơn là học có lộ trình. Sessions/user medium cho thấy chưa có loyalty mạnh.",
        "➡ Giữ nguyên budget\n✅ Test creative: chuyển focus từ 'dịch nhanh' sang 'học từ qua ngữ cảnh'\n📋 Cần: Feature depth — user có dùng flashcard không?\n⚠ Nếu D7 retention thấp → cân nhắc giảm budget",
        "➡ Theo dõi thêm", "GIỮ"
    ),
    (
        "Học tiếng Nhật", 65, "GOOD",
        "Hiệu quả trung bình. Cần theo dõi D7 retention trước khi quyết định budget vì 85% là new user.",
        "• Eng time 5m39s — tốt\n• Bounce 5.9% — thấp\n• Events/session 53.07 — medium-good",
        "• Sessions/user 2.53 — thấp nhất sau JLPT-mới (do 85% new user)\n• 85.1% new user → retention chưa rõ\n• Ad group generic nhất → targeting có thể rộng quá",
        "Ad group name chung 'Học tiếng Nhật' → audience targeting có thể quá rộng, bao gồm cả người tò mò lẫn người học nghiêm túc. Eng time tốt nhưng Sessions/user thấp tạo mâu thuẫn cần verify.",
        "⚠ CHƯA TĂNG budget khi chưa có D7 retention\n✅ Test audience narrowing: 'Học JLPT N5' thay vì broad\n✅ Split test creative để phân khúc intent\n📋 Cần: D7 retention sau 2 tuần để quyết định",
        "⏸ Chờ data", "CHỜ D7"
    ),
    (
        "TA - JLPT (mới)", 12.5, "LOW",
        "❌ HIỆU QUẢ KÉM. Bounce rate 21% là tín hiệu nghiêm trọng. Cần dừng và review toàn bộ trước khi tiếp tục.",
        "• Sessions/user 3.45 — medium (tín hiệu duy nhất tương đối)",
        "• Bounce rate 21.0% — CAO NHẤT, gấp 4× benchmark\n• Eng time 2m51s — thấp nhất\n• Events/session 38.62 — thấp nhất\n• UAQ Score 12.5 — thấp nhất toàn campaign",
        "3 giả thuyết (theo xác suất):\n1. Creative mismatch: Ad hứa hẹn content X nhưng app landing khác → user thoát ngay\n2. Audience sai: Target audience không phù hợp intent JLPT\n3. Landing page: Deep link không hoạt động đúng → user vào màn hình sai",
        "⛔ ĐỀ XUẤT TẠM DỪNG NGAY để tránh lãng phí budget\n🔍 AUDIT: So sánh creative message vs app onboarding flow\n🔍 CHECK: Deep link destination có đúng không?\n🔍 TEST: Audience targeting — có overlap với 'JLPT' campaign không?\n✅ Nếu muốn tiếp tục: rebuild với creative mới, test audience hẹp hơn",
        "⛔ Tạm dừng ngay", "DỪNG"
    ),
]

# Overall assessment
OVERALL = {
    "tong_ket": (
        "Tổng thể JP Android Google Ads có 6/9 ad groups đạt TOP (score ≥70), "
        "2/9 GOOD, 1/9 LOW. Tuy nhiên có 2 vấn đề cần xử lý ngay:\n"
        "1. Attribution gap: 97.5% traffic nằm trong '(not set)' — không thể đánh giá quality phần lớn chi tiêu.\n"
        "2. TA-JLPT (mới) cần tạm dừng."
    ),
    "uu_tien_hanh_dong": [
        ("🔴 NGAY (tuần này)",   "Tạm dừng TA-JLPT (mới). Fix attribution gap (UTM/auto-tagging)."),
        ("🟡 NGẮN HẠN (2 tuần)", "Lấy D7 retention cho JLPT và Học tiếng Nhật. Scale budget JLPT nếu D7 ≥ 20%."),
        ("🟢 TRUNG HẠN (tháng)", "Build lookalike từ Từ điển-ID và JLPT. Đo paywall CR per ad group. Test JLPT bundle creative."),
    ],
    "budget_direction": [
        ("TĂNG MẠNH",  "JLPT",                   "Events/session cao nhất (120.86), intent học sâu nhất"),
        ("TĂNG",       "Từ điển - ID",             "Score 100, chất lượng cao nhất — test scale"),
        ("GIỮ",        "TA Từ điển, TA Dịch-tra cứu, TA Kanji", "Hiệu quả ổn định, duy trì"),
        ("CHỜ D7",     "Học tiếng Nhật",           "Eng time tốt nhưng cần confirm retention"),
        ("DỪNG",       "TA - JLPT (mới)",          "Bounce 21%, UAQ 12.5 — lãng phí budget"),
        ("ĐO RIÊNG",   "VI - Ôn thi JLPT",        "Retargeting — đo paywall CR không đo acquisition"),
    ],
}

# ── Open & add sheet ───────────────────────────────────────────
wb = openpyxl.load_workbook(FILE)

# Remove existing sheet if re-running
for name in ["🗒️ Đánh Giá", "Đánh Giá"]:
    if name in wb.sheetnames:
        del wb[name]

ws = wb.create_sheet("🗒️ Đánh Giá", 1)  # Insert as 2nd sheet
ws.sheet_view.showGridLines = False
ws.sheet_view.zoomScale = 90

ROW = 1  # running row counter

# ── Title ──────────────────────────────────────────────────────
merge_cell(ws, ROW, 1, ROW, 10, "NHẬN XÉT & ĐÁNH GIÁ HIỆU QUẢ — Google Ads JP Android",
           bg=BLUE_D, fc=WHITE, bold=True, sz=15, align="center")
row_h(ws, ROW, 32); ROW += 1

merge_cell(ws, ROW, 1, ROW, 10,
           "UAQ Framework v1.0  |  Mazii  |  20/04/2026  |  Yêu cầu: Leader MKT",
           bg=BLUE, fc=WHITE, sz=10, align="center")
row_h(ws, ROW, 20); ROW += 2  # +1 spacer

# ── Overall Scorecard ──────────────────────────────────────────
merge_cell(ws, ROW, 1, ROW, 10, "SCORECARD TỔNG QUAN",
           bg=GREY_D, fc=WHITE, bold=True, sz=11, align="center")
row_h(ws, ROW, 22); ROW += 1

scorecard = [
    ("Ad Groups đạt TOP (≥70)",  "6 / 9",  GREEN, GREEN_L),
    ("Ad Groups đạt GOOD (50–69)","2 / 9",  YELLOW, YELLOW_L),
    ("Ad Groups LOW (<50)",       "1 / 9",  RED, RED_L),
    ("Attribution gap",           "97.5%",  RED, RED_L),
    ("Avg UAQ Score",             "74.4",   BLUE, BLUE_L),
    ("Top performer",             "Từ điển ID — 100", GREEN, GREEN_L),
]

for i in range(0, len(scorecard), 3):
    for j, (lbl, val, fc_, bg_) in enumerate(scorecard[i:i+3]):
        col_s = j * 3 + 1
        merge_cell(ws, ROW, col_s, ROW, col_s+2, lbl,
                   bg=bg_, fc=GREY_D, sz=9, align="center")
        merge_cell(ws, ROW+1, col_s, ROW+2, col_s+2, val,
                   bg=bg_, fc=fc_, bold=True, sz=16, align="center")
        row_h(ws, ROW, 18); row_h(ws, ROW+1, 22); row_h(ws, ROW+2, 22)
    ROW += 3
ROW += 1  # spacer

# ── Ưu tiên hành động ─────────────────────────────────────────
merge_cell(ws, ROW, 1, ROW, 10, "ƯU TIÊN HÀNH ĐỘNG",
           bg=GREY_D, fc=WHITE, bold=True, sz=11, align="center")
row_h(ws, ROW, 22); ROW += 1

pri_bg = {"🔴 NGAY (tuần này)": (RED_L, RED), "🟡 NGẮN HẠN (2 tuần)": (YELLOW_L, "B38000"), "🟢 TRUNG HẠN (tháng)": (GREEN_L, GREEN)}
for label, action in OVERALL["uu_tien_hanh_dong"]:
    bg_, fc_ = pri_bg.get(label, (GREY_L, GREY_D))
    merge_cell(ws, ROW, 1, ROW, 2, label, bg=bg_, fc=fc_, bold=True, sz=10, align="center")
    merge_cell(ws, ROW, 3, ROW, 10, action, bg=WHITE, fc=BLACK, sz=10, wrap=True)
    row_h(ws, ROW, 28); ROW += 1
ROW += 1

# ── Budget Direction table ─────────────────────────────────────
merge_cell(ws, ROW, 1, ROW, 10, "KHUYẾN NGHỊ NGÂN SÁCH",
           bg=GREY_D, fc=WHITE, bold=True, sz=11, align="center")
row_h(ws, ROW, 22); ROW += 1

bud_headers = ["Hướng", "Ad Group", "Lý do"]
for ci, h in enumerate(bud_headers, 1):
    cell(ws, ROW, ci if ci < 3 else 3, h, bg=BLUE, fc=WHITE, bold=True, sz=10, align="center", wrap=False)
# merge col 3 onward as "Lý do"
ws.merge_cells(start_row=ROW, start_column=3, end_row=ROW, end_column=10)
ws.cell(row=ROW, column=3).value = "Lý do"
ws.cell(row=ROW, column=3).fill = fill(BLUE)
ws.cell(row=ROW, column=3).font = Font(bold=True, color=WHITE, size=10, name="Montserrat")
ws.cell(row=ROW, column=3).alignment = center()
row_h(ws, ROW, 22); ROW += 1

bud_colors = {
    "TĂNG MẠNH": (RED_L,    RED),
    "TĂNG":      (GREEN_L,  GREEN),
    "GIỮ":       (BLUE_L,   BLUE),
    "CHỜ D7":    (YELLOW_L, "B38000"),
    "DỪNG":      (RED_L,    RED),
    "ĐO RIÊNG":  (PURPLE_L, PURPLE),
}
for direction, ag, reason in OVERALL["budget_direction"]:
    bg_, fc_ = bud_colors.get(direction, (GREY_L, GREY_D))
    cell(ws, ROW, 1, direction, bg=bg_, fc=fc_, bold=True, sz=10, align="center")
    cell(ws, ROW, 2, ag, bg=bg_, fc=BLACK, sz=10, align="left")
    ws.merge_cells(start_row=ROW, start_column=3, end_row=ROW, end_column=10)
    c = ws.cell(row=ROW, column=3, value=reason)
    c.fill = fill(WHITE); c.font = Font(color=GREY_D, size=10, name="Montserrat")
    c.alignment = left(); c.border = border()
    row_h(ws, ROW, 22); ROW += 1
ROW += 1

# ── Tổng kết ──────────────────────────────────────────────────
merge_cell(ws, ROW, 1, ROW, 10, "NHẬN XÉT TỔNG KẾT",
           bg=GREY_D, fc=WHITE, bold=True, sz=11, align="center")
row_h(ws, ROW, 22); ROW += 1
merge_cell(ws, ROW, 1, ROW+3, 10, OVERALL["tong_ket"],
           bg=BLUE_L, fc=BLUE_D, sz=10, wrap=True)
row_h(ws, ROW, 22); row_h(ws, ROW+1, 22); row_h(ws, ROW+2, 22); row_h(ws, ROW+3, 22)
ROW += 5

# ═══════════════════════════════════════════════════════════════
# PER AD GROUP TABLE
# ═══════════════════════════════════════════════════════════════
merge_cell(ws, ROW, 1, ROW, 10,
           "NHẬN XÉT CHI TIẾT TỪNG AD GROUP",
           bg=BLUE_D, fc=WHITE, bold=True, sz=13, align="center")
row_h(ws, ROW, 28); ROW += 1

PER_HEADERS = ["Ad Group", "Score", "Tier", "Nhận xét tổng quan",
               "Điểm mạnh", "Điểm yếu", "Nguyên nhân / Giả thuyết",
               "Khuyến nghị hành động", "Ưu tiên", "Hướng NS"]
col_widths_per = [28, 8, 8, 36, 30, 30, 34, 38, 20, 12]
col_spans      = [1,  1, 1, 2,  2,  2,  2,  2,  1,  1]   # visual merge hint (not real merge)

SCORE_TIER_BG = {"TOP": GREEN, "GOOD": "B38000", "LOW": RED, "N/A": GREY_D}
SCORE_TIER_FG = {"TOP": GREEN_L, "GOOD": YELLOW_L, "LOW": RED_L, "N/A": GREY_L}

# Header row for per-ag table
col_cursor = 1
for i, (h, cw) in enumerate(zip(PER_HEADERS, col_widths_per)):
    cell(ws, ROW, col_cursor, h, bg=BLUE, fc=WHITE, bold=True, sz=9, align="center")
    col_w(ws, col_cursor, cw)
    col_cursor += 1
row_h(ws, ROW, 28); ROW += 1

pri_colors = {
    "🔺🔺 Scale mạnh nhất": (RED_L,    RED),
    "🔺 Scale budget":      (GREEN_L,  GREEN),
    "➡ Giữ nguyên":        (BLUE_L,   BLUE),
    "📊 Optimize riêng":   (PURPLE_L, PURPLE),
    "⏸ Chờ data":          (YELLOW_L, "B38000"),
    "⛔ Tạm dừng ngay":    (RED_L,    RED),
}
bud_row_colors = {
    "TĂNG MẠNH": (RED_L, RED),
    "TĂNG":      (GREEN_L, GREEN),
    "GIỮ":       (BLUE_L, BLUE),
    "ĐO PAYWALL CR": (PURPLE_L, PURPLE),
    "CHỜ D7":    (YELLOW_L, "B38000"),
    "DỪNG":      (RED_L, RED),
}

for (ag, score, tier, verdict, strengths, weaknesses, root, action, priority, budget) in EVAL:
    # Decide row height based on content length
    max_lines = max(
        len(v.split("\n")) for v in [verdict, strengths, weaknesses, root, action]
    )
    h = max(40, min(max_lines * 18, 130))

    # BG alternating
    is_low  = tier == "LOW"
    is_warn = "⚠" in verdict
    row_bg  = RED_L if is_low else (YELLOW_L if is_warn else WHITE)

    sc_bg = SCORE_TIER_FG.get(tier, GREY_L)
    sc_fc = SCORE_TIER_BG.get(tier, GREY_D)
    pb, pf = pri_colors.get(priority, (GREY_L, GREY_D))
    bb, bf = bud_row_colors.get(budget, (GREY_L, GREY_D))

    vals = [
        (ag,        row_bg, BLACK,  True,  10, "left"),
        (score,     sc_bg,  sc_fc,  True,  14, "center"),
        (tier,      sc_bg,  sc_fc,  True,  11, "center"),
        (verdict,   row_bg, BLACK,  False, 9,  "left"),
        (strengths, GREEN_L, "1A6B37", False, 9, "left"),
        (weaknesses,RED_L,  "7A1A1A", False, 9, "left"),
        (root,      YELLOW_L,"6B4700",False, 9, "left"),
        (action,    BLUE_L, BLUE_D, False, 9,  "left"),
        (priority,  pb,     pf,     True,  9,  "left"),
        (budget,    bb,     bf,     True,  10, "center"),
    ]
    for ci, (v, bg_, fc_, bld, sz_, al_) in enumerate(vals, 1):
        cell(ws, ROW, ci, v, bg=bg_, fc=fc_, bold=bld, sz=sz_, align=al_, wrap=True)

    row_h(ws, ROW, h)
    ROW += 1

# ── Column widths (final pass) ─────────────────────────────────
final_widths = [28, 8, 8, 36, 30, 30, 34, 38, 20, 12]
for i, w in enumerate(final_widths, 1):
    col_w(ws, i, w)

ws.freeze_panes = "A4"

# ── Save ───────────────────────────────────────────────────────
wb.save(FILE)
print(f"✅ Sheet '🗒️ Đánh Giá' added — saved to {FILE}")
print(f"   Total sheets: {wb.sheetnames}")
