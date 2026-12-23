"""Export JLPT test-taker psychology report to .docx"""

from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import os

doc = Document()

# --- Page margins ---
for section in doc.sections:
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

style = doc.styles['Normal']
font = style.font
font.name = 'Calibri'
font.size = Pt(11)
font.color.rgb = RGBColor(0x33, 0x33, 0x33)

# --- Helper functions ---
def add_heading_styled(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0x1a, 0x56, 0x8f)
    return h

def add_table(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Light Grid Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Header
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.bold = True
                run.font.size = Pt(10)
    # Rows
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = val
            for p in cell.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(10)
    return table

def add_bullet(text, bold_prefix=None):
    p = doc.add_paragraph(style='List Bullet')
    if bold_prefix:
        run_b = p.add_run(bold_prefix)
        run_b.bold = True
        run_b.font.size = Pt(11)
        run_n = p.add_run(text)
        run_n.font.size = Pt(11)
    else:
        run = p.add_run(text)
        run.font.size = Pt(11)

def add_body(text):
    p = doc.add_paragraph(text)
    p.paragraph_format.space_after = Pt(6)

def add_bold_body(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)

# ============================================================
# TITLE
# ============================================================
title = doc.add_heading('Tâm lý, hành vi, động lực & rào cản của người sắp thi JLPT — còn 2 tháng', level=0)
for run in title.runs:
    run.font.color.rgb = RGBColor(0x1a, 0x56, 0x8f)

# --- Report metadata table ---
meta_table = doc.add_table(rows=5, cols=2)
meta_table.style = 'Light Grid Accent 1'
meta_data = [
    ("Report Date", "16/04/2026"),
    ("Period", "Giai đoạn T5-T6 trước kỳ thi JLPT T7/2026"),
    ("Nguồn dữ liệu", "KB insights (global.md, vn.md, jp.md, id.md), User Personas (04-user-insights-personas.md), Indonesia User Research, Social VN JLPT analysis, Campaign Master Plan JLPT T7/2026"),
    ("Phân tích bởi", "Researcher"),
    ("Yêu cầu bởi", "Campaign Holder - AnhBTN"),
]
for i, (label, value) in enumerate(meta_data):
    cell_l = meta_table.rows[i].cells[0]
    cell_l.text = label
    for p in cell_l.paragraphs:
        for run in p.runs:
            run.bold = True
            run.font.size = Pt(10)
    cell_r = meta_table.rows[i].cells[1]
    cell_r.text = value
    for p in cell_r.paragraphs:
        for run in p.runs:
            run.font.size = Pt(10)

doc.add_paragraph()  # spacing

# ============================================================
# 1. TÂM LÝ
# ============================================================
add_heading_styled('1. TÂM LÝ — 3 trạng thái chính xen kẽ', level=1)

add_heading_styled('a) Urgency + Anxiety (Lo lắng cấp tính)', level=2)
add_bullet('"Còn 2 tháng mà chưa ôn xong" — cảm giác thời gian chạy nhanh hơn khả năng hấp thụ')
add_bullet('So sánh bản thân với người khác trên group/forum: "người ta ôn xong rồi, mình vẫn chưa nhớ Kanji"')
add_bullet('', bold_prefix='Đặc biệt N3-N1: ')
add_body('Khối lượng kiến thức lớn → cảm giác "biển học mênh mông" càng tăng khi deadline gần')

add_heading_styled('b) Self-doubt (Nghi ngờ bản thân)', level=2)
add_bullet('Làm đề thử → điểm thấp → hoang mang: "Có nên thi không hay bỏ kỳ này?"')
add_bullet('Từ KB Indonesia insight: 50-60% fail JLPT N5, tỷ lệ fossilization 95% ở N3-N2 → nhiều người đã từng trượt, nỗi sợ trượt lại rất thực')
add_bullet('Tâm lý "sunk cost": đã đóng lệ phí thi, đã nói với mọi người → áp lực phải đi thi dù chưa sẵn sàng')

add_heading_styled('c) Burst of motivation (Động lực bùng nổ ngắn hạn)', level=2)
add_bullet('Deadline effect: 2 tháng đủ gần để "thấy ngày thi" nhưng đủ xa để "còn kịp nếu cố"')
add_bullet('', bold_prefix='Conversion window mạnh nhất: ')
add_body('Người học sẵn sàng chi tiền cho tool/khóa học nếu thấy "có thể giúp mình đỗ"')

# ============================================================
# 2. HÀNH VI
# ============================================================
add_heading_styled('2. HÀNH VI — Thay đổi rõ rệt so với giai đoạn bình thường', level=1)

add_table(
    ["Hành vi", "Giai đoạn bình thường", "Còn 2 tháng trước thi"],
    [
        ["Tra từ", "Rải rác, khi gặp từ mới", "Tăng 2-3x, tra theo danh sách Kanji/từ vựng N-level"],
        ["Flashcard", "Ôn lẻ tẻ hoặc bỏ dở", "Ôn hàng ngày, streak quan trọng, sợ quên"],
        ["Làm đề", "Hiếm khi", "Săn đề thi thử, đặc biệt Listening + Reading"],
        ["Thời gian học/ngày", "15-30 phút", "60-120 phút, có người 3-4 tiếng cuối tuần"],
        ["Hành vi xã hội", "Đọc content giải trí tiếng Nhật", "Tìm kiếm tips, chiến thuật thi, lịch ôn mẫu"],
        ["Hành vi mua", "Cân nhắc kỹ", "Quyết định nhanh nếu thấy ROI rõ (đỗ/trượt)"],
        ["Tương tác app", "Browse features", "Tập trung vào JLPT-specific features: mock test, grammar, listening"],
    ]
)

doc.add_paragraph()
add_bold_body('Từ KB data: JLPT content trên social VN đạt ER 2.78% (ổn định nhất), 21.9 shares/bài (2.27x trung bình page) — cho thấy người ôn thi chủ động chia sẻ content hữu ích cho bạn cùng ôn.')

# ============================================================
# 3. ĐỘNG LỰC
# ============================================================
add_heading_styled('3. ĐỘNG LỰC — Phân theo segment', level=1)

add_body('Dựa trên User Personas và Research Indonesia:')

add_table(
    ["Segment", "Động lực cốt lõi khi còn 2 tháng", "Mức sẵn sàng chi tiền"],
    [
        ["Đi XKLĐ/SSW (VN, ID)", "JLPT N4+ là điều kiện bắt buộc để xin visa → thi trượt = lùi 6 tháng kế hoạch sống", "Rất cao — đầu tư cho tương lai"],
        ["Đang sống tại Nhật (VN expats)", "N3→N2 = tăng lương, đổi visa, thăng tiến. Chỉ có 2 cơ hội/năm", "Cao (500-1000 JPY/tháng)"],
        ["Sinh viên/học sinh (ID, VN)", "Điểm số, CV, hoặc yêu cầu tốt nghiệp. Áp lực từ thầy cô/gia đình", "Trung bình — phụ thuộc cha mẹ"],
        ["Hobby learner (TW, US)", "Chứng minh bản thân, milestone cá nhân, \"anime mà không cần sub\"", "Trung bình-cao nếu thấy value rõ"],
        ["Career tại công ty Nhật (ID, VN)", "JLPT N2-N1 = điều kiện ứng tuyển/thăng chức", "Cao — ROI rõ ràng"],
    ]
)

doc.add_paragraph()
add_bold_body('Insight quan trọng: Với segment XKLĐ/SSW và career, JLPT không phải "nice to have" mà là gate — trượt kỳ này = mất 6 tháng cơ hội sống và thu nhập. Đây là lý do conversion rate cao nhất ở giai đoạn này.')

# ============================================================
# 4. RÀO CẢN
# ============================================================
add_heading_styled('4. RÀO CẢN — 5 rào cản lớn nhất khi còn 2 tháng', level=1)

barriers = [
    ("Rào cản 1: Không biết ôn gì trước",
     [
         "Kanji, ngữ pháp, từ vựng, đọc hiểu, nghe — quá nhiều thứ, không đủ thời gian",
         "Cần: Lộ trình ôn thi rõ ràng, ưu tiên hóa theo trọng số điểm thi",
     ]),
    ("Rào cản 2: Quên nhanh hơn học",
     [
         '"Hôm qua nhớ 50 từ, hôm nay quên 30" — đặc biệt Kanji và từ vựng N2-N1',
         "Từ KB: đây là pain point #1 được nhắc đến (\"vocabulary retention\")",
         "Cần: Hệ thống SRS (spaced repetition) hiệu quả, nhắc ôn đúng lúc",
     ]),
    ("Rào cản 3: Listening — điểm yếu phổ biến nhất",
     [
         "Nghe đề thi thật khác xa nghe anime/drama",
         "Tốc độ nói nhanh, giọng formal, không có phụ đề",
         "Cần: Luyện nghe dạng đề thi, tăng dần tốc độ",
     ]),
    ("Rào cản 4: Cô đơn trong hành trình ôn thi",
     [
         "Ôn một mình → dễ bỏ cuộc khi nản",
         "Không có ai đo lường tiến độ, không ai \"push\" khi lười",
         'Từ campaign research: concept "Không Ai Đi Một Mình" ra đời chính từ insight này',
         "Cần: Cộng đồng, accountability partner, gamification (streak, leaderboard)",
     ]),
    ("Rào cản 5: Chi phí cơ hội",
     [
         "Người đi làm: ôn thi = hy sinh thời gian nghỉ ngơi, gia đình",
         "Sinh viên: ôn thi JLPT vs ôn thi trường → conflict thời gian",
         "Cần: Học mọi lúc mọi nơi (mobile-first), micro-learning phù hợp lịch bận",
     ]),
]

for title, bullets in barriers:
    add_heading_styled(title, level=2)
    for b in bullets:
        add_bullet(b)

# ============================================================
# 5. HÀNH TRÌNH CẢM XÚC
# ============================================================
add_heading_styled('5. HÀNH TRÌNH CẢM XÚC THEO TUẦN (Countdown 8 tuần)', level=1)

add_table(
    ["Giai đoạn", "Cảm xúc", "Biểu hiện"],
    [
        ["Tuần 8-7 (T5 đầu)", "Quyết tâm cao", '"Bắt đầu ôn nghiêm túc!"'],
        ["Tuần 6-5 (T5 cuối)", "Reality check", "Làm đề thử, thấy gap lớn"],
        ["Tuần 4-3 (T6 đầu)", "Khủng hoảng giữa kỳ", '"Chắc trượt rồi"'],
        ["Tuần 2-1 (T6 cuối)", "Final sprint", "Ôn dồn, ít ngủ, focus cao"],
        ["Tuần thi", "Lo lắng + chấp nhận", '"Được đến đâu hay đến đó"'],
    ]
)

doc.add_paragraph()
add_bold_body('Tuần 6-5 và 4-3 là giai đoạn nguy hiểm nhất — đây là lúc dropout rate cao nhất. Content/feature cần giữ chân mạnh nhất ở giai đoạn này (motivation, progress tracking, "bạn không đơn độc").')

# ============================================================
# 6. TÓM TẮT & GỢI Ý ỨNG DỤNG
# ============================================================
add_heading_styled('6. TÓM TẮT & GỢI Ý ỨNG DỤNG', level=1)

add_body('Người còn 2 tháng trước JLPT đang ở trạng thái "sẵn sàng hành động nhất trong năm": vừa đủ lo để chi tiền, vừa đủ thời gian để tin mình còn kịp.')

add_body('Rào cản lớn nhất không phải kiến thức — mà là:')
add_bullet('', bold_prefix='Không biết ưu tiên gì ')
add_body('→ cần lộ trình rõ ràng')
add_bullet('', bold_prefix='Cô đơn khi ôn ')
add_body('→ cần cộng đồng, accountability')

add_body('App/content/campaign nào giải quyết được 2 điều này sẽ convert mạnh nhất trong giai đoạn T5-T6.')

add_heading_styled('Ứng dụng theo touchpoint', level=2)

add_table(
    ["Touchpoint", "Insight ứng dụng"],
    [
        ["Social content", "Tips ôn thi, chiến thuật phân bổ thời gian, minigame quiz → share rate cao nhất"],
        ["Push notification", "Nhắc ôn hàng ngày, streak motivation, countdown ngày thi"],
        ["In-app", "JLPT study plan, mock test, progress tracker nổi bật"],
        ["Paid ads", 'Peer voice: "Còn 2 tháng, bắt đầu từ đâu?" — trigger urgency + solution'],
        ["Paywall", "Thời điểm vàng upsell: mock test, lộ trình ôn thi, listening practice"],
        ["Campaign", "Community-driven: ôn thi cùng nhau, challenge, leaderboard"],
    ]
)

# ============================================================
# SAVE
# ============================================================
output_path = os.path.join(
    r"c:\Users\HP\Documents\mazii-strategy\Reports\Research",
    "research-jlpt-test-taker-psychology-2-months-20260416.docx"
)
doc.save(output_path)
print(f"Saved: {output_path}")
