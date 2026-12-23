"""
Generate Excel note-taking workbook for TW User Interviews (Mazii)
Output: products/<MÃ>/Reports/Research/tw_interview_notetaking_20260422.xlsx (chạy với PROJECT_CODE=<MÃ>)

Sheets:
  1. Guide (3 ngôn ngữ)        — tham khảo khi phỏng vấn
  2. Template ghi chú (1 form) — copy thành P01–P12
  3. P01 … P07                 — 7 form sẵn (tối thiểu recommended)
  4. Synthesis                 — raw aggregation sau tất cả phỏng vấn
"""

import openpyxl
from openpyxl.styles import (
    Font, PatternFill, Alignment, Border, Side, GradientFill
)
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from copy import copy

# ─────────────────────────────────────────────────────────────────────────────
# DATA
# ─────────────────────────────────────────────────────────────────────────────

QUESTIONS = [
    # id, section, routing, VN, EN, ZH, theme, time_min, note_for_interviewer
    (
        "S1", "Screening", "🔵 ALL",
        "Bạn có đang dùng hoặc đã từng dùng ứng dụng Mazii trên điện thoại không?",
        "Are you currently using or have you previously used the Mazii app on your phone?",
        "您目前有在使用，或曾經使用過 Mazii 這個 App 嗎？",
        "—", 1,
        "Pass: đã tải & mở ≥1 lần trong 6 tháng. Fail → dừng lịch sự."
    ),
    (
        "S2", "Screening", "🔵 ALL",
        "Bạn đang dùng gói miễn phí hay gói Premium của Mazii?",
        "Are you on the free plan or a Premium subscription of Mazii?",
        "您目前使用的是 Mazii 的免費版，還是付費的 Premium 方案？",
        "—", 0.5,
        "Ghi nhận: Premium / Free / Không chắc (→ hỏi thêm: 有每個月在付費嗎？)"
    ),
    (
        "S3", "Screening", "🔵 ALL",
        "Bạn đã dùng Mazii khoảng bao lâu rồi?",
        "How long have you been using Mazii?",
        "您使用 Mazii 大概多久了？",
        "—", 0.5,
        "Phân nhóm: < 1 tháng / 1–6 tháng / 6–12 tháng / > 1 năm"
    ),
    (
        "W1", "Warm-up", "🔵 ALL",
        "Bạn có thể kể ngắn gọn về bản thân không? Đang làm gì, học gì — không cần chi tiết.",
        "Could you briefly tell me about yourself? What do you do for work or study — just a quick overview.",
        "可以簡單介紹一下自己嗎？現在在做什麼工作或是在念書——不用太詳細，我只是想多了解您一點。",
        "T6", 2,
        "Ghi nhanh: nghề nghiệp, tuổi ước tính, city."
    ),
    (
        "W2", "Warm-up", "🔵 ALL",
        "Bạn học tiếng Nhật từ khi nào và đang ở mức nào rồi? Gần đây bạn hay dùng tiếng Nhật trong tình huống nào?",
        "When did you start learning Japanese and what level are you at now? What situations do you use Japanese in recently?",
        "您是從什麼時候開始學日文的，目前大約是什麼程度？最近在哪些情況下會用到日文？",
        "T6", 5,
        "Probe: JLPT? Level? App khác không? — Không hỏi sâu WHY ở đây, để Section C."
    ),
    (
        "A1", "Section A · Hành vi học", "🔵 ALL",
        "Bạn còn nhớ lần đầu tiên mở Mazii, bạn làm gì không? Sau đó bạn có dùng tiếp hay đóng app lại?",
        "Do you remember what you did the very first time you opened Mazii? Did you continue using it after that or close it?",
        "您還記得第一次打開 Mazii 的時候，做了什麼嗎？之後有繼續用，還是就把 App 關掉了？",
        "T1", 4,
        "⭐ Câu QUAN TRỌNG NHẤT — tìm aha moment. Probe: 第一次用完有沒有想繼續用的感覺？"
    ),
    (
        "A2", "Section A · Hành vi học", "🔵 ALL",
        "Gần đây bạn thường mở Mazii trong tình huống nào? Bao lâu mở một lần và mỗi lần dùng khoảng bao lâu?",
        "In what situations do you typically open Mazii these days? How often do you open it and how long do you usually use it?",
        "您最近通常是在什麼情況下打開 Mazii？多久開一次，每次大概用多久？",
        "T2", 3,
        "Phân biệt: passive use (tra từ khi cần) vs active use (chủ động mở để học). Hai nhóm → implication khác nhau."
    ),
    (
        "A3", "Section A · Hành vi học", "🔵 ALL",
        "Trong Mazii, bạn hay dùng tính năng nào nhất? Có tính năng nào bạn thấy 'nghe có vẻ hay' nhưng chưa thử không?",
        "Which feature in Mazii do you use the most? Is there any feature that sounds interesting but you haven't tried yet?",
        "在 Mazii 裡，您最常用哪個功能？有沒有哪個功能看起來不錯，但您一直還沒有試過？",
        "T2", 4,
        "Probe nếu dùng flashcard: 單字本存了多少字？有固定複習嗎？"
    ),
    (
        "A4", "Section A · Hành vi học", "🔵 ALL",
        "Có điều gì trong app khiến bạn muốn mở lại không? Ngược lại, có lúc nào bạn định mở Mazii nhưng lại không mở?",
        "Is there anything in the app that makes you want to come back and open it again? Conversely, have there been times when you almost opened Mazii but didn't?",
        "App 裡有沒有什麼讓您會想再打開看看？反過來，有沒有本來想打開 Mazii，但最後還是沒開的時候？",
        "T3", 4,
        "Tích hợp: hook + friction + notification. Probe: Mazii 有傳通知嗎？感覺怎樣？"
    ),
    (
        "A5", "Section A · Hành vi học", "🟡 FREE",
        "Bạn đã từng cân nhắc nâng lên Premium chưa? Điều gì khiến bạn chưa làm?",
        "Have you ever considered upgrading to Premium? What has stopped you?",
        "您有考慮過升級到付費的 Premium 嗎？是什麼讓您還沒有升級？",
        "T4", 3,
        "KHÔNG nhắc giá trước. Nếu user hỏi → mới nói: 一個月 NT$150. Probe: 免費夠用嗎？被限制到了哪裡？"
    ),
    (
        "A6", "Section A · Hành vi học", "🟢 PREMIUM",
        "Điều gì khiến bạn quyết định mua Premium? Sau khi mua, hành vi dùng app của bạn có thay đổi không?",
        "What made you decide to upgrade to Premium? After buying, did your usage change at all?",
        "是什麼讓您決定購買 Premium？買了之後，您使用 App 的方式有沒有改變？",
        "T4", 3,
        "Probe: tính năng nào bị block? Kể với bạn bè: trị đáng không?"
    ),
    (
        "B1", "Section B · Feedback", "🔵 ALL",
        "Điều bạn thích nhất ở Mazii là gì? Ngoài Mazii, bạn có dùng công cụ nào khác để học tiếng Nhật không — và mỗi cái bạn dùng để làm gì?",
        "What do you like most about Mazii? Besides Mazii, do you use any other tools to learn Japanese — and what do you use each one for?",
        "您最喜歡 Mazii 的哪一點？除了 Mazii 之外，有沒有在用其他學日文的工具——每個工具您分別用來做什麼？",
        "T5", 4,
        "KHÔNG hỏi 'Mazii tốt hơn X không?'. Để user tự nhắc tên đối thủ. Probe: 最不可或缺的工具？"
    ),
    (
        "B2", "Section B · Feedback", "🔵 ALL",
        "Có điều gì trong app mà bạn hay cảm thấy bực bội hoặc mất thời gian không? Cho dù nhỏ cũng được.",
        "Is there anything in the app that frustrates you or takes more time than it should? Even small things count.",
        "App 裡有沒有什麼讓您覺得有點煩，或是每次都要多花一點時間的地方？就算是小事也可以說。",
        "T3", 3,
        "Normalize trước: 我們在找需要改進的地方，批評對我們非常有幫助。"
    ),
    (
        "B3", "Section B · Feedback", "🔵 ALL",
        "Nếu Mazii có thể làm thêm một điều để giúp bạn học tiếng Nhật tốt hơn — điều đó là gì? Hiện tại bạn đang giải quyết nhu cầu đó bằng cách nào?",
        "If Mazii could do one more thing to help you learn Japanese better — what would it be? How are you currently solving that need?",
        "如果 Mazii 可以多做一件事，讓您學日文更有效果——您希望是什麼？您現在是怎麼解決這個需求的？",
        "T5", 3,
        "Probe: app khác đã làm được chưa? Tại sao chức năng này quan trọng?"
    ),
    (
        "B4", "Section B · Feedback", "🔵 ALL",
        "Nhìn lại lần đầu dùng Mazii, có điều gì bạn ước mình biết trước không? Hoặc có điều gì bạn tìm mà không thấy?",
        "Looking back at your first time using Mazii, is there anything you wish you'd known earlier? Or anything you were looking for but couldn't find?",
        "回想第一次使用 Mazii，有沒有什麼您希望當時就知道的？或是找了但找不到的東西？",
        "T1", 3,
        "Khác A1 (hành vi) → câu này khai thác knowledge gap & missing guidance."
    ),
    (
        "C1", "Section C · Confirm TA", "🔵 ALL",
        "Mục tiêu dài hạn của bạn với tiếng Nhật là gì? Tiếng Nhật có ảnh hưởng đến định hướng nghề nghiệp của bạn không?",
        "What's your long-term goal with Japanese? Does it affect your career direction in any way?",
        "您學日文的長期目標是什麼？日文對您的職涯方向有沒有什麼影響？",
        "T6", 3,
        "Phân biệt: Anime/Culture vs JLPT Career vs Pre-JP (muốn sang Nhật). 3 nhóm → implication khác."
    ),
    (
        "C2", "Section C · Confirm TA", "🔵 ALL",
        "Bạn có bạn bè hay người quen đang dùng tiếng Nhật trong công việc, hoặc đang sống ở Nhật không? Điều đó có ảnh hưởng đến bạn không?",
        "Do you have friends or acquaintances using Japanese in their work, or living in Japan? Does that affect you at all?",
        "您有沒有朋友或認識的人在工作中用到日文，或是已經在日本生活？這對您有沒有什麼影響？",
        "T6", 2,
        "Probe: 看到他們的狀況，您有什麼感覺？ — Đây là FOMO signal probe."
    ),
    (
        "C3", "Section C · Confirm TA", "🔵 ALL",
        "Bạn đã từng đến Nhật chưa? Có kế hoạch nào liên quan đến Nhật trong tương lai không?",
        "Have you been to Japan before? Any Japan-related plans for the future?",
        "您有去過日本嗎？對於日本，未來有沒有什麼計畫？",
        "T6", 2,
        "Probe nếu có kế hoạch: 日文在那個計畫裡重要嗎？Probe nếu chưa: 有沒有想過在日本工作或生活呢？"
    ),
    (
        "CL1", "Closing", "🔵 ALL",
        "Có điều gì về Mazii bạn muốn nói mà tôi chưa hỏi không? Và nếu có thể nhắn một tin cho đội ngũ Mazii — bạn sẽ nói gì?",
        "Is there anything about Mazii you'd like to mention that I haven't asked? And if you could send one message to the Mazii team — what would it be?",
        "關於 Mazii，有沒有什麼您想說、但我還沒問到的？如果可以傳一則訊息給 Mazii 的團隊，您會說什麼？",
        "T5", 3,
        "Câu mở để user dẫn dắt. Thường ra insight bất ngờ nhất."
    ),
    (
        "CL2", "Closing", "🔵 ALL",
        "Cảm ơn bạn rất nhiều! Chúng tôi có thể liên hệ lại trong tương lai nếu cần thêm thông tin không?",
        "Thank you so much! Would it be okay if we reached out to you again in the future with follow-up questions?",
        "非常感謝您！未來如果有需要進一步了解，我們可以再聯絡您嗎？",
        "—", 0.5,
        "Lấy contact nếu đồng ý. Kết thúc lịch sự."
    ),
]

HYPOTHESES = [
    ("H1", "Career anxiety là driver học tiếng Nhật cho TW gen Z", "C1, C2", "Tier B", "Confirm"),
    ("H2", "FOMO ('bạn ở Tokyo') là emotional trigger", "C2, C3", "Tier B", "Confirm hoặc weaker"),
    ("H3", "Mazii dùng chủ yếu như dictionary, không learning app", "A2, A3", "Tier B (usage data)", "Cần clarify"),
    ("H4", "D1 thấp vì không có aha moment trong first session", "A1, B4", "Tier C", "Cần discover"),
    ("H5", "Giá TW$150/tháng được coi là hợp lý", "A5", "Chưa có evidence", "Unknown"),
    ("H6", "User TW dị ứng tone tô hồng", "B1, tone trong session", "Tier B", "Confirm qua observation"),
]

THEMES = {
    "T1": "Activation & aha moment",
    "T2": "Use case thực tế",
    "T3": "Hook & friction",
    "T4": "Premium value perception",
    "T5": "Job-to-be-done",
    "T6": "Persona validation",
}

# ─────────────────────────────────────────────────────────────────────────────
# STYLE HELPERS
# ─────────────────────────────────────────────────────────────────────────────

BLUE_DARK   = "1B3A5C"
BLUE_MID    = "2E6DA4"
BLUE_LIGHT  = "D6E4F0"
BLUE_PALE   = "EBF4FB"
GREEN_DARK  = "1E6635"
GREEN_LIGHT = "D5F0DC"
ORANGE_DARK = "7B3F00"
ORANGE_LIGHT= "FDEBD0"
YELLOW_PALE = "FFFDE7"
GRAY_BG     = "F5F5F5"
WHITE       = "FFFFFF"
RED_LIGHT   = "FDECEA"

def hfont(bold=False, size=11, color="000000", italic=False):
    return Font(name="Calibri", bold=bold, size=size, color=color, italic=italic)

def hfill(hex_color):
    return PatternFill(fill_type="solid", fgColor=hex_color)

def halign(h="left", v="center", wrap=False):
    return Alignment(horizontal=h, vertical=v, wrap_text=wrap)

def hborder(all_sides="thin"):
    s = Side(style=all_sides)
    return Border(left=s, right=s, top=s, bottom=s)

def set_col_width(ws, col_letter, width):
    ws.column_dimensions[col_letter].width = width

def header_row(ws, row, cols, bg=BLUE_DARK, fg=WHITE, size=11, bold=True):
    for c, val in enumerate(cols, 1):
        cell = ws.cell(row=row, column=c, value=val)
        cell.font = hfont(bold=bold, size=size, color=fg)
        cell.fill = hfill(bg)
        cell.alignment = halign("center", "center", wrap=True)
        cell.border = hborder()

def data_cell(ws, row, col, value, bg=WHITE, wrap=True, bold=False, align="left", size=10):
    cell = ws.cell(row=row, column=col, value=value)
    cell.font = hfont(bold=bold, size=size)
    cell.fill = hfill(bg)
    cell.alignment = halign(align, "top", wrap=wrap)
    cell.border = hborder()
    return cell

def merge_section_header(ws, row, ncols, label, bg=BLUE_MID):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncols)
    cell = ws.cell(row=row, column=1, value=label)
    cell.font = hfont(bold=True, size=11, color=WHITE)
    cell.fill = hfill(bg)
    cell.alignment = halign("left", "center")
    cell.border = hborder()

# ─────────────────────────────────────────────────────────────────────────────
# SHEET 1 — GUIDE (3 ngôn ngữ)
# ─────────────────────────────────────────────────────────────────────────────

def build_guide_sheet(wb):
    ws = wb.active
    ws.title = "📋 Guide"
    ws.sheet_view.showGridLines = False

    # Title
    ws.merge_cells("A1:I1")
    c = ws["A1"]
    c.value = "Interview Guide — Người dùng Đài Loan · Mazii App · 22/04/2026"
    c.font = hfont(bold=True, size=14, color=WHITE)
    c.fill = hfill(BLUE_DARK)
    c.alignment = halign("center", "center")
    ws.row_dimensions[1].height = 30

    ws.merge_cells("A2:I2")
    c = ws["A2"]
    c.value = "Yêu cầu bởi: Performance — DucND  |  Framework: BJ Fogg B=MAP + JTBD  |  ~55 phút / buổi"
    c.font = hfont(size=10, italic=True, color=WHITE)
    c.fill = hfill(BLUE_MID)
    c.alignment = halign("center", "center")
    ws.row_dimensions[2].height = 18

    # Header
    cols = ["ID", "Phần", "Routing", "🇻🇳 Tiếng Việt", "🇬🇧 English",
            "🇹🇼 繁體中文 (hỏi chính)", "Theme", "Phút", "Ghi chú cho interviewer"]
    header_row(ws, 3, cols)
    ws.row_dimensions[3].height = 22

    SECTION_COLORS = {
        "Screening":            ("D5DCF0", BLUE_DARK),
        "Warm-up":              ("D5EFE4", GREEN_DARK),
        "Section A · Hành vi học": ("FFF9C4", "7B6000"),
        "Section B · Feedback": ("FCE4EC", "880E4F"),
        "Section C · Confirm TA": ("E8F5E9", "1B5E20"),
        "Closing":              ("F3E5F5", "4A148C"),
    }

    prev_section = None
    data_row = 4

    for q in QUESTIONS:
        qid, section, routing, vn, en, zh, theme, mins, note = q

        if section != prev_section:
            merge_section_header(ws, data_row, 9,
                                 f"  ▶  {section}",
                                 bg=SECTION_COLORS[section][0])
            ws.row_dimensions[data_row].height = 18
            data_row += 1
            prev_section = section

        row_bg = SECTION_COLORS[section][0]
        row_bg_light = row_bg  # keep same tint

        # routing color
        if "PREMIUM" in routing:
            rt_bg, rt_fg = "D5F0DC", GREEN_DARK
        elif "FREE" in routing:
            rt_bg, rt_fg = "FFF9C4", "7B6000"
        else:
            rt_bg, rt_fg = BLUE_PALE, BLUE_DARK

        cells_data = [
            (qid, row_bg, True, "center", 10),
            (section, row_bg, False, "left", 9),
            (routing, rt_bg, True, "center", 9),
            (vn,  WHITE, False, "left", 9),
            (en,  WHITE, False, "left", 9),
            (zh,  WHITE, False, "left", 10),
            (theme, BLUE_PALE if theme != "—" else GRAY_BG, True, "center", 10),
            (mins, GRAY_BG, False, "center", 9),
            (note, YELLOW_PALE, False, "left", 9),
        ]

        for col_i, (val, bg, bold, align, sz) in enumerate(cells_data, 1):
            data_cell(ws, data_row, col_i, val, bg=bg, bold=bold, align=align, size=sz)

        ws.row_dimensions[data_row].height = 50
        data_row += 1

    # col widths
    widths = [6, 20, 12, 40, 40, 46, 8, 6, 45]
    for i, w in enumerate(widths, 1):
        set_col_width(ws, get_column_letter(i), w)

    ws.freeze_panes = "A4"

# ─────────────────────────────────────────────────────────────────────────────
# SHEET 2 — NOTE TEMPLATE
# ─────────────────────────────────────────────────────────────────────────────

def build_note_sheet(wb, sheet_name="📝 Template", participant_id="__"):
    ws = wb.create_sheet(sheet_name)
    ws.sheet_view.showGridLines = False

    # ── Metadata header ──────────────────────────────────────────────────────
    meta_labels = [
        ("A1", "Participant ID"),  ("B1", participant_id),
        ("C1", "Premium / Free"),  ("D1", ""),
        ("E1", "Thời gian dùng"),  ("F1", ""),
        ("A2", "Ngày phỏng vấn"),  ("B2", ""),
        ("C2", "Persona nhóm"),    ("D2", ""),  # Pre-JP / JLPT / Culture
        ("E2", "Người phỏng vấn"), ("F2", ""),
    ]
    for addr, val in meta_labels:
        c = ws[addr]
        c.value = val
        is_label = not any(c in "BDF" for c in addr[0])
        c.font = hfont(bold=True if is_label else False, size=10,
                       color=WHITE if is_label else "000000")
        c.fill = hfill(BLUE_DARK if is_label else BLUE_PALE)
        c.alignment = halign("left", "center")
        c.border = hborder()

    ws.row_dimensions[1].height = 18
    ws.row_dimensions[2].height = 18

    # merge label+value pairs
    for col_letter in ["B", "D", "F"]:
        ws.merge_cells(f"{col_letter}1:{col_letter}1")

    # ── Column header ─────────────────────────────────────────────────────────
    note_cols = [
        "ID", "Section", "Routing",
        "🇹🇼 Câu hỏi (繁體中文)",
        "Response / Quote (ghi nguyên văn)",
        "Keyword / Insight",
        "Theme", "Evidence\nTier",
        "Follow-up\ncần không?"
    ]
    header_row(ws, 3, note_cols, bg=BLUE_DARK, fg=WHITE, size=10)
    ws.row_dimensions[3].height = 30

    # ── Data rows ─────────────────────────────────────────────────────────────
    SECTION_COLORS = {
        "Screening":            "D5DCF0",
        "Warm-up":              "D5EFE4",
        "Section A · Hành vi học": "FFF9C4",
        "Section B · Feedback": "FCE4EC",
        "Section C · Confirm TA": "E8F5E9",
        "Closing":              "F3E5F5",
    }

    dv_tier = DataValidation(
        type="list",
        formula1='"✅ Verified,🟡 Likely,⚠️ Assumption,—"',
        allow_blank=True,
        showDropDown=False
    )
    ws.add_data_validation(dv_tier)

    dv_yn = DataValidation(
        type="list",
        formula1='"Có,Không"',
        allow_blank=True,
        showDropDown=False
    )
    ws.add_data_validation(dv_yn)

    prev_section = None
    data_row = 4

    for q in QUESTIONS:
        qid, section, routing, vn, en, zh, theme, mins, note = q

        if section != prev_section:
            merge_section_header(ws, data_row, 9,
                                 f"  ▶  {section}",
                                 bg=SECTION_COLORS[section])
            ws.row_dimensions[data_row].height = 16
            data_row += 1
            prev_section = section

        sec_bg = SECTION_COLORS[section]

        # routing color
        if "PREMIUM" in routing:
            rt_bg = "D5F0DC"
        elif "FREE" in routing:
            rt_bg = "FFF9C4"
        else:
            rt_bg = BLUE_PALE

        # Pre-fill cells
        data_cell(ws, data_row, 1, qid, bg=sec_bg, bold=True, align="center")
        data_cell(ws, data_row, 2, section, bg=sec_bg, size=8, align="left")
        data_cell(ws, data_row, 3, routing, bg=rt_bg, bold=True, align="center", size=9)
        data_cell(ws, data_row, 4, zh, bg=WHITE, size=10)

        # Empty input cells
        data_cell(ws, data_row, 5, "", bg=WHITE)          # Response/Quote
        data_cell(ws, data_row, 6, "", bg=BLUE_PALE)       # Keyword/Insight
        data_cell(ws, data_row, 7, theme if theme != "—" else "", bg=YELLOW_PALE if theme != "—" else GRAY_BG,
                  bold=False, align="center", size=9)
        data_cell(ws, data_row, 8, "—", bg=GRAY_BG, align="center")  # Evidence Tier (dropdown)
        data_cell(ws, data_row, 9, "Không", bg=GRAY_BG, align="center", size=9)  # Follow-up

        # Apply dropdowns
        dv_tier.sqref = dv_tier.sqref
        tier_addr = f"H{data_row}"
        dv_tier.add(tier_addr)
        yn_addr = f"I{data_row}"
        dv_yn.add(yn_addr)

        ws.row_dimensions[data_row].height = 55
        data_row += 1

    # ── Observation / Tổng thể ─────────────────────────────────────────────
    data_row += 1
    ws.merge_cells(start_row=data_row, start_column=1, end_row=data_row, end_column=9)
    c = ws.cell(row=data_row, column=1, value="📌 OBSERVATION TỔNG THỂ (viết ngay sau buổi phỏng vấn — trong 30 phút)")
    c.font = hfont(bold=True, size=11, color=WHITE)
    c.fill = hfill(BLUE_MID)
    c.alignment = halign("left", "center")
    c.border = hborder()
    ws.row_dimensions[data_row].height = 20
    data_row += 1

    obs_labels = [
        "Persona nhóm (Pre-JP / JLPT career / Anime-Culture):",
        "Aha moment có xảy ra không? (A1)",
        "Passive hay Active user? (A2)",
        "Hook chính là gì? (A4)",
        "Pain point / friction lớn nhất: (B2)",
        "JTBD — app được thuê để làm gì? (B1/B3)",
        "Quote đáng nhớ nhất (nguyên văn 繁體中文):",
        "Hypothesis nào đã CONFIRM / DENY?",
    ]
    for label in obs_labels:
        ws.merge_cells(start_row=data_row, start_column=1, end_row=data_row, end_column=2)
        data_cell(ws, data_row, 1, label, bg=YELLOW_PALE, bold=True, size=9)
        ws.merge_cells(start_row=data_row, start_column=3, end_row=data_row, end_column=9)
        data_cell(ws, data_row, 3, "", bg=WHITE)
        ws.row_dimensions[data_row].height = 20
        data_row += 1

    # col widths
    widths = [6, 22, 13, 44, 50, 34, 10, 12, 13]
    for i, w in enumerate(widths, 1):
        set_col_width(ws, get_column_letter(i), w)

    ws.freeze_panes = "D4"
    return ws

# ─────────────────────────────────────────────────────────────────────────────
# SHEET — SYNTHESIS (after all interviews)
# ─────────────────────────────────────────────────────────────────────────────

def build_synthesis_sheet(wb):
    ws = wb.create_sheet("📊 Synthesis")
    ws.sheet_view.showGridLines = False

    ws.merge_cells("A1:H1")
    c = ws["A1"]
    c.value = "TW User Interview Synthesis — Tổng hợp sau tất cả phỏng vấn"
    c.font = hfont(bold=True, size=14, color=WHITE)
    c.fill = hfill(BLUE_DARK)
    c.alignment = halign("center", "center")
    ws.row_dimensions[1].height = 28

    # ── Theme aggregation ─────────────────────────────────────────────────────
    row = 3
    merge_section_header(ws, row, 8, "  AFFINITY MAP — Themes", bg=BLUE_MID)
    ws.row_dimensions[row].height = 18
    row += 1

    theme_headers = ["Theme", "Tên", "Findings (điền sau phỏng vấn)", "Tần suất (X/N)", "Evidence Tier", "So What?", "Therefore → Action", "Owner"]
    header_row(ws, row, theme_headers)
    ws.row_dimensions[row].height = 22
    row += 1

    THEME_BG = ["D6E4F0", "D5EFE4", "FFF9C4", "FCE4EC", "E8F5E9", "F3E5F5"]
    for i, (k, v) in enumerate(THEMES.items()):
        bg = THEME_BG[i % len(THEME_BG)]
        for col in range(1, 9):
            val = k if col == 1 else (v if col == 2 else "")
            bold = col <= 2
            data_cell(ws, row, col, val, bg=bg, bold=bold, align="left" if col > 1 else "center")
        ws.row_dimensions[row].height = 45
        row += 1

    # ── Hypothesis validation ─────────────────────────────────────────────────
    row += 1
    merge_section_header(ws, row, 8, "  HYPOTHESES VALIDATION", bg=BLUE_MID)
    ws.row_dimensions[row].height = 18
    row += 1

    hyp_headers = ["H#", "Hypothesis", "Probe qua", "Prior Confidence", "Expected", "Kết quả (sau phỏng vấn)", "Evidence (n=?)", "Updated Tier"]
    header_row(ws, row, hyp_headers)
    ws.row_dimensions[row].height = 22
    row += 1

    for h in HYPOTHESES:
        hid, hyp, probes, conf, expected = h
        for col in range(1, 9):
            val = [hid, hyp, probes, conf, expected, "", "", ""][col-1]
            bold = col == 1
            bg = YELLOW_PALE if col <= 5 else WHITE
            data_cell(ws, row, col, val, bg=bg, bold=bold)
        ws.row_dimensions[row].height = 35
        row += 1

    # ── Persona tally ─────────────────────────────────────────────────────────
    row += 1
    merge_section_header(ws, row, 8, "  PERSONA TALLY", bg=BLUE_MID)
    ws.row_dimensions[row].height = 18
    row += 1

    persona_headers = ["Persona", "Premium (n)", "Free (n)", "Tổng", "% tổng", "Key difference vs original hypothesis", "", ""]
    header_row(ws, row, persona_headers)
    ws.row_dimensions[row].height = 22
    row += 1

    personas = ["Pre-JP Journey (muốn sang Nhật)", "JLPT Career (cần JLPT cho CV)", "Anime/Culture Learner", "Khác"]
    for p in personas:
        data_cell(ws, row, 1, p, bg=BLUE_PALE, bold=True)
        for col in range(2, 9):
            data_cell(ws, row, col, "", bg=WHITE)
        ws.row_dimensions[row].height = 25
        row += 1

    # ── Key findings ──────────────────────────────────────────────────────────
    row += 1
    merge_section_header(ws, row, 8, "  KEY FINDINGS (Layer 1 — Quyết định)", bg=BLUE_MID)
    ws.row_dimensions[row].height = 18
    row += 1

    finding_headers = ["#", "Finding (Thấy gì?)", "Quan trọng vì sao?", "Therefore → Nên làm gì?", "Evidence Tier", "KB entry cần update?", "Owner", "Priority"]
    header_row(ws, row, finding_headers)
    ws.row_dimensions[row].height = 22
    row += 1

    for i in range(1, 7):
        data_cell(ws, row, 1, f"F{i}", bg=BLUE_PALE, bold=True, align="center")
        for col in range(2, 9):
            data_cell(ws, row, col, "", bg=WHITE)
        ws.row_dimensions[row].height = 45
        row += 1

    # col widths
    widths = [8, 38, 32, 36, 14, 22, 12, 10]
    for i, w in enumerate(widths, 1):
        set_col_width(ws, get_column_letter(i), w)

    ws.freeze_panes = "B2"

# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────

def main():
    wb = openpyxl.Workbook()

    # Sheet 1: Guide
    build_guide_sheet(wb)

    # Sheet 2: Template blank
    build_note_sheet(wb, sheet_name="📝 Template", participant_id="__")

    # Sheets P01–P07 (7 participant sheets)
    for i in range(1, 8):
        pid = f"P{i:02d}"
        build_note_sheet(wb, sheet_name=pid, participant_id=pid)

    # Synthesis sheet
    build_synthesis_sheet(wb)

    import product  # noqa: E402

    out_path = str(product.reports_dir("Research", ensure=True) / "tw_interview_notetaking_20260422.xlsx")
    wb.save(out_path)
    print(f"✅  Saved: {out_path}")

if __name__ == "__main__":
    main()
