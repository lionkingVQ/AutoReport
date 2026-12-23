"""Build Pillar × Topic × Persona workbook (single sheet, 4 sections).

Output: Reports/Social/global_social_inapp_20260424_pillar-topic-per-persona_2026-05_2026-07.xlsx
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

OUT_PATH = Path("Reports/Social/global_social_inapp_20260424_pillar-topic-per-persona_2026-05_2026-07.xlsx")

# ---------- Styles ----------
HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
TITLE_FONT = Font(name="Calibri", size=18, bold=True, color="1F4E79")
SUBTITLE_FONT = Font(name="Calibri", size=11, italic=True, color="595959")
SECTION_FONT = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
SECTION_FILL = PatternFill("solid", fgColor="305496")
BOLD = Font(name="Calibri", size=10, bold=True)
NORMAL = Font(name="Calibri", size=10)

BORDER_SIDE = Side(border_style="thin", color="BFBFBF")
BORDER = Border(left=BORDER_SIDE, right=BORDER_SIDE, top=BORDER_SIDE, bottom=BORDER_SIDE)
LEFT_WRAP = Alignment(horizontal="left", vertical="top", wrap_text=True)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT_CENTER = Alignment(horizontal="left", vertical="center", wrap_text=True)
RIGHT_CENTER = Alignment(horizontal="right", vertical="center", wrap_text=True)

PILLAR_COLORS = {
    "JLPT Pre": "DDEBF7",
    "Life in JP": "E2EFDA",
    "Motivation": "FCE4D6",
    "Off-topic": "E4DFEC",
    "Hỏi đáp": "FFF2CC",
}

ARCHETYPE_COLORS = {
    "Sang Nhật làm việc": "FCE4D6",
    "Du học Nhật": "DDEBF7",
    "Đoàn tụ/đời sống": "FFF2CC",
    "Công việc tại VN": "E2EFDA",
    "Chuyên nghiệp N1": "EDEDED",
    "Hobby/passion": "F8CBAD",
}

# ---------- Data ----------

PILLARS = [
    {"id": 1, "name": "JLPT Pre", "behavior": "Chia sẻ kiến thức học thi", "format": "Declarative (post chia sẻ)", "pct": "~30%", "posts_12w": "~223 posts", "top": "#5 Cô Mai (30) > #19 Thành Đạt (17) > #1 Minh Anh (14)"},
    {"id": 2, "name": "Life in JP", "behavior": "Chia sẻ về đời sống Nhật / việc làm / du học", "format": "Declarative", "pct": "~22%", "posts_12w": "~160 posts", "top": "#9 Hoàng Nam (13) = #4 Lan Phương (13) > #8 Minh Tú (12) > #11 #12 #13 (11)"},
    {"id": 3, "name": "Motivation", "behavior": "Chia sẻ cảm xúc, peer voice, đếm ngược", "format": "Declarative + emotional", "pct": "~12%", "posts_12w": "~85 posts", "top": "#19 Thành Đạt (14) > #18 Thanh Huyền (13) > #17 Hoài Linh (12)"},
    {"id": 4, "name": "Off-topic", "behavior": "Chia sẻ giải trí (anime / idol / game / văn hóa)", "format": "Declarative", "pct": "~13%", "posts_12w": "~95 posts", "top": "#7 Ngọc Anh (22) = #20 Hữu Phúc (22) > #15 Mỹ Linh (16) > #12 (6)"},
    {"id": 5, "name": "Hỏi đáp", "behavior": "Đặt câu hỏi (Asker) + post tổng hợp giải đáp (Helper Buddy)", "format": "Interrogative (Asker) hoặc Synthesizer (Helper)", "pct": "~23%", "posts_12w": "~165 posts", "top": "#17 Hoài Linh (20) > #3 Thị Hương (17) = #14 Văn Toàn (17) > #5 (15) > #19 (14)"},
]

TOPICS = [
    # JLPT Pre - 14 topics
    ("JP-01", "JLPT Pre", "Hiragana / Katakana cơ bản", "#3 #14 #17 #10", "Share + Q&A"),
    ("JP-02", "JLPT Pre", "Kanji entry level (bộ thủ + nhớ chữ)", "#3 #10 #14 #17", "Share"),
    ("JP-03", "JLPT Pre", "Kanji chuyên ngành (kỹ thuật / y tế / kế toán)", "#4 #8 #13 #16", "Share"),
    ("JP-04", "JLPT Pre", "Ngữ pháp N5", "#3 #10 #14 #17", "Share + Quiz"),
    ("JP-05", "JLPT Pre", "Ngữ pháp N4", "#2 #10 #13 #15 #20", "Share"),
    ("JP-06", "JLPT Pre", "Ngữ pháp N3", "#7 #18 #20 + #5 (helper)", "Share + Quiz"),
    ("JP-07", "JLPT Pre", "Ngữ pháp N2", "#1 #2 #4 #6 #11 #16 #19", "Share + Mock"),
    ("JP-08", "JLPT Pre", "Ngữ pháp N1 (advanced)", "#5 #8 #9", "Share niche"),
    ("JP-09", "JLPT Pre", "Từ vựng theo chủ đề (kinh tế / IT / y tế / kế toán / cơ khí / nhà hàng)", "Tùy chuyên ngành persona", "Share"),
    ("JP-10", "JLPT Pre", "Mock test theo level", "#1 #4 #11 #16 #19 + #5", "Quiz + Q&A"),
    ("JP-11", "JLPT Pre", "Phân tích đề thi cũ (T7/2025, T12/2025)", "#5 #19 + Active T7", "Share"),
    ("JP-12", "JLPT Pre", "Lộ trình ôn thi theo timeline (12 tháng / 6 tháng / 60 ngày)", "#1 #4 #11 #16 #19", "Share"),
    ("JP-13", "JLPT Pre", "Resources (sách / app / web / Mazii features)", "All Active T7", "Share"),
    ("JP-14", "JLPT Pre", "Tips chiến thuật làm bài (Reading / Listening / Writing)", "#5 #19", "Share + Helper"),
    # Life in JP - 8 topics
    ("LJ-01", "Life in JP", "Du học (MEXT / EJU / học bổng)", "#1 #11", "Share"),
    ("LJ-02", "Life in JP", "Việc làm cty Nhật tại VN", "#6 #16", "Share"),
    ("LJ-03", "Life in JP", "Việc làm cty Nhật tại Nhật (kỹ sư / startup)", "#2 #9", "Share"),
    ("LJ-04", "Life in JP", "TTS / Tokutei / EPA — kinh nghiệm thực", "#3 #4 #13 #14", "Peer voice"),
    ("LJ-05", "Life in JP", "Visa & thủ tục giấy tờ", "#2 #4 #10 #13", "Share + Q&A"),
    ("LJ-06", "Life in JP", "Đời sống Nhật (chợ / khám bệnh / hành chính / thuê nhà)", "#10 #13", "Share + Q&A"),
    ("LJ-07", "Life in JP", "Văn hóa & business JP (keigo / nomikai / phong tục)", "#5 #6 #9 #12", "Share"),
    ("LJ-08", "Life in JP", "Ngành nghề chuyên môn (y tế / kế toán / IT / cơ khí / du lịch)", "#4 #8 #16 #2 #13 #12", "Share niche"),
    # Motivation - 7 topics
    ("MO-01", "Motivation", "Peer voice trượt-pass", "#19 (anchor)", "Story"),
    ("MO-02", "Motivation", "Chống cô đơn / tìm đồng đội ôn cùng", "#17 #18 #19", "Emotional"),
    ("MO-03", "Motivation", "Small win / ngày tệ vẫn học", "#18 #19 #17", "Daily story"),
    ("MO-04", "Motivation", "Plan ôn cá nhân & kỷ luật", "#1 #4 #18 #19", "Share"),
    ("MO-05", "Motivation", "Đếm ngược thi & pep talk", "#19 (anchor) + Active T7", "Recurring"),
    ("MO-06", "Motivation", "Tâm sự sau thi", "All Active T7 (W12)", "Reflection"),
    ("MO-07", "Motivation", "Peer voice theo demographic (mẹ bỉm / HS / người đi làm / cựu TTS)", "#18 #17 #13 #19", "Peer voice"),
    # Off-topic - 5 topics
    ("OT-01", "Off-topic", "Anime / manga / VTuber", "#7 (anchor) #15 (cross)", "Entertainment"),
    ("OT-02", "Off-topic", "Idol J-pop / J-rock", "#15 (anchor)", "Entertainment"),
    ("OT-03", "Off-topic", "Game JP / Stream / VTuber", "#20 (anchor) #7 (cross)", "Entertainment"),
    ("OT-04", "Off-topic", "Drama / phim / NHK content", "#19 (rare)", "Entertainment"),
    ("OT-05", "Off-topic", "Văn hóa Nhật (du lịch / ẩm thực / phong tục)", "#12 (anchor HDV)", "Cultural"),
    # Hỏi đáp - 7 topics
    ("QA-01", "Hỏi đáp", "Hỏi ngữ pháp / từ vựng / Kanji theo level", "#3 #10 #14 #17 (entry) #1 #4 #16 #19 (N2)", "Asker — interrogative"),
    ("QA-02", "Hỏi đáp", "Hỏi mock test (post 1 câu, hỏi đáp án + lý do)", "#1 #4 #11 #16 #19", "Asker — interrogative"),
    ("QA-03", "Hỏi đáp", "Hỏi đời sống Nhật / visa / thủ tục", "#10 #13 #14", "Asker — interrogative"),
    ("QA-04", "Hỏi đáp", "Hỏi tình huống business (keigo email / phỏng vấn cty Nhật)", "#2 #6 #16", "Asker — interrogative"),
    ("QA-05", "Hỏi đáp", "Tâm sự cần động viên (asker emotional)", "#17 #18 #19 #10", "Asker — emotional"),
    ("QA-06", "Hỏi đáp", "Hỏi resources / lộ trình", "All Active T7", "Asker — interrogative"),
    ("QA-07", "Hỏi đáp", "Helper post tổng hợp giải đáp (Buddy Mazii series)", "#5 #8 #9 (Buddies)", "Synthesizer — Helper"),
]

PERSONAS = [
    {"num": 1, "name": "Minh Anh", "age": 22, "archetype": "Du học Nhật", "jlpt_t7": "Active (N2)", "role": "Sharer — MEXT journey", "ppw": 3, "p12w": 36,
     "pct_jlpt": 40, "pct_life": 25, "pct_mot": 10, "pct_off": 5, "pct_qa": 20,
     "topics": "JP-07 Ngữ pháp N2 | JP-09 Vocab kinh tế | JP-10 Mock N2 | JP-12 Lộ trình MEXT | JP-13 Resources | LJ-01 Du học MEXT | LJ-08 Ngành Business | MO-04 Plan ôn 12 tháng | MO-05 Đếm ngược thi | OT-05 Văn hóa Tokyo | QA-01 Hỏi ngữ pháp N2 | QA-02 Mock test | QA-06 Resources MEXT",
     "angles": "• JP-07: '〜とともに vs 〜につれて — em thử 5 câu vẫn không phân biệt được'\n• LJ-01: 'Cách viết 研究計画書 cho MEXT — template em đã nộp'\n• QA-02: '[Mock N2] Câu này đáp án nào ạ? Em đoán B nhưng sách bảo C'\n• QA-06: 'Anh chị apply MEXT 2025 — sách N2 nào hợp Business?'"},
    {"num": 2, "name": "Tuấn Kiên", "age": 27, "archetype": "Sang Nhật làm việc", "jlpt_t7": "Active (N2)", "role": "Lurker → Sharer ít", "ppw": 2, "p12w": 24,
     "pct_jlpt": 40, "pct_life": 35, "pct_mot": 5, "pct_off": 5, "pct_qa": 15,
     "topics": "JP-07 Ngữ pháp N2 | JP-09 Vocab IT | JP-14 Tips Listening | LJ-03 Việc làm Tokyo | LJ-05 Visa kỹ sư | LJ-08 IT ngành | OT-03 Game JP rare | QA-04 Phỏng vấn IT cty Nhật | QA-01 Listening business",
     "angles": "• LJ-03: 'Mình vừa phỏng vấn 1 startup Nhật — keigo IT ngược sách giáo khoa'\n• LJ-08: 'Lương Senior Engineer Tokyo ¥8M — sau thuế còn bao nhiêu'\n• QA-04: 'Anh chị phỏng vấn Mercari — họ có hỏi system design tiếng Nhật không?'"},
    {"num": 3, "name": "Thị Hương", "age": 24, "archetype": "Sang Nhật làm việc", "jlpt_t7": "Active (N5/N4)", "role": "Asker — hỏi cơ bản ⭐", "ppw": 3, "p12w": 36,
     "pct_jlpt": 25, "pct_life": 15, "pct_mot": 15, "pct_off": 0, "pct_qa": 45,
     "topics": "JP-01 Hiragana | JP-02 Kanji entry | JP-04 Ngữ pháp N5 | LJ-04 TTS đời sống peer | MO-02 Cô đơn trung tâm phái cử | MO-07 Peer TTS | QA-01 Hỏi Hiragana/Kanji (heavy) | QA-03 Đời sống TTS | QA-05 Tâm sự cô đơn",
     "angles": "• QA-01 (heavy): 'Em là TTS, học 3 tháng — Kanji 人 vs 入 vẫn nhầm'\n• QA-01: 'Hiragana し vs つ vs ち — em viết hoài vẫn không phân biệt'\n• QA-05: 'Em ở trung tâm phái cử HN 3 tháng — cô đơn quá, ai cùng cảnh không?'\n• MO-02: 'Bạn cùng đoàn em pass N5 rồi — em chậm hơn — sợ không kịp'"},
    {"num": 4, "name": "Lan Phương", "age": 26, "archetype": "Sang Nhật làm việc", "jlpt_t7": "Active (N2)", "role": "Sharer — EPA journey", "ppw": 3, "p12w": 36,
     "pct_jlpt": 40, "pct_life": 35, "pct_mot": 10, "pct_off": 0, "pct_qa": 15,
     "topics": "JP-07 Ngữ pháp N2 | JP-03 Kanji y tế | JP-09 Vocab y khoa | JP-10 Mock N2 | LJ-04 EPA peer | LJ-07 Keigo BV | LJ-08 Y tế chuyên ngành | MO-04 Plan EPA 24 tháng | QA-01 Hỏi từ vựng y tế | QA-04 Keigo BV",
     "angles": "• JP-03 + JP-09: 'Top 30 từ vựng 看護用語 mình note tuần này — share cho ai cùng EPA'\n• LJ-04: 'Chương trình EPA — flow đầy đủ từ apply đến nhận lương 6 năm'\n• LJ-08: 'Keigo bệnh nhân già khó hơn keigo bác sĩ — kinh nghiệm thực'\n• QA-01: 'Câu này 看護用語 mình không rõ — anh @[#8 Minh Tú] giúp với?'"},
    {"num": 5, "name": "Cô Mai", "age": 35, "archetype": "Chuyên nghiệp N1", "jlpt_t7": "Không thi (N1)", "role": "Helper + Creator (Buddy chính) ⭐", "ppw": 5, "p12w": 60,
     "pct_jlpt": 50, "pct_life": 10, "pct_mot": 10, "pct_off": 5, "pct_qa": 25,
     "topics": "JP-04 → JP-08 (tất cả level) | JP-11 Phân tích đề | JP-13 Resources | JP-14 Tips chiến thuật | LJ-07 Văn hóa giáo dục | MO-01 Lời nhắn cho người trượt | MO-07 Peer giáo viên | OT-05 Câu chuyện vui dạy học viên | QA-07 Buddy series tổng hợp giải đáp ⭐ weekly",
     "angles": "• QA-07 (recurring weekly): '[Series Buddy Mazii — Tuần 5] 5 câu hỏi N3 grammar được hỏi nhiều — giải đáp'\n• JP-11: 'Phân tích phần Đọc đề N2 T12/2025 — kinh nghiệm chấm bài'\n• JP-04: '[QUIZ TUẦN 3 — N3 ngữ pháp dễ nhầm] 5 câu — ai đáp đúng cô tag tên'\n• MO-01: 'Gửi các em vừa trượt JLPT T12/2025 — cô từng trượt N2 năm 2010'"},
    {"num": 6, "name": "Đức Thắng", "age": 29, "archetype": "Công việc tại VN", "jlpt_t7": "Active (N2)", "role": "Lurker", "ppw": 2, "p12w": 24,
     "pct_jlpt": 45, "pct_life": 30, "pct_mot": 5, "pct_off": 5, "pct_qa": 15,
     "topics": "JP-07 N2 business | JP-09 Vocab công sở | JP-10 Mock N2 | LJ-02 Cty Nhật VN (Panasonic) | LJ-07 Keigo email/Nomikai | QA-04 Keigo email | QA-04 Nomikai small talk",
     "angles": "• JP-09: '30 từ vựng công sở Nhật mình thấy đồng nghiệp Nhật dùng nhiều'\n• LJ-07: 'Email keigo báo trễ deadline — 3 mức độ với 3 cấp sếp khác nhau'\n• QA-04: 'Nomikai sếp Nhật thứ 6 này — nên prepare câu chuyện gì để small talk?'"},
    {"num": 7, "name": "Ngọc Anh", "age": 19, "archetype": "Hobby/passion", "jlpt_t7": "Maybe (N4)", "role": "Creator — anime slang", "ppw": 3, "p12w": 36,
     "pct_jlpt": 25, "pct_life": 5, "pct_mot": 5, "pct_off": 60, "pct_qa": 5,
     "topics": "JP-06 Ngữ pháp N3 qua anime | JP-09 Vocab anime | OT-01 Anime/manga/VTuber (anchor) | OT-02 Idol crossover | QA-01 Hỏi slang anime",
     "angles": "• OT-01: 'Anime [tên] tuần này — câu \"○○○○\" nghĩa là gì + ngữ cảnh'\n• JP-06: '\"お前はもう死んでいる\" — Hokuto no Ken dạy ngữ pháp 〜ている (60s clip)'\n• OT-01: '[Hololive] hôm qua nói \"神回でした\" — 5 slang khác trong stream'"},
    {"num": 8, "name": "Minh Tú", "age": 31, "archetype": "Chuyên nghiệp N1", "jlpt_t7": "Không thi (N1)", "role": "Helper niche y tế ⭐", "ppw": 2, "p12w": 24,
     "pct_jlpt": 25, "pct_life": 50, "pct_mot": 5, "pct_off": 5, "pct_qa": 15,
     "topics": "JP-03 Kanji y tế | JP-09 Vocab y khoa chuyên sâu | LJ-08 Dịch thuật chuyên ngành | LJ-04 EPA cho ai cùng ngành | QA-07 Buddy y tế series (response cho #4)",
     "angles": "• QA-07: 'Series Buddy y tế #1: 30 từ 看護用語 EPA cần biết — Hán-Nhật khác Hán-Việt'\n• LJ-08: 'Cách mình build glossary y tế Nhật-Việt sau 6 năm dịch — Excel + Trados TM'\n• JP-09: 'Top 20 thuật ngữ 病理学 mà N1 thường KHÔNG biết — niche y khoa'"},
    {"num": 9, "name": "Hoàng Nam", "age": 33, "archetype": "Chuyên nghiệp N1", "jlpt_t7": "Không thi (N1)", "role": "Helper niche business ⭐", "ppw": 2, "p12w": 24,
     "pct_jlpt": 20, "pct_life": 55, "pct_mot": 5, "pct_off": 5, "pct_qa": 15,
     "topics": "JP-08 N1 advanced | JP-09 Vocab business 2026 | LJ-03 Cty Nhật Tokyo | LJ-07 Văn hóa business | LJ-08 IT/PM | QA-07 Buddy business series (response cho #2 #6 #16)",
     "angles": "• QA-07: 'Series Buddy business #1: Phỏng vấn cty Nhật — 5 câu hỏi 90% được hỏi'\n• LJ-03: 'Mình làm remote PM cty Nhật từ HN — chia sẻ thuế thu nhập 2 chiều'\n• JP-09 + LJ-07: 'Buzzword business JP 2026 — 生成AI / DX / サステナビリティ'"},
    {"num": 10, "name": "Thu Hằng", "age": 28, "archetype": "Đoàn tụ/đời sống", "jlpt_t7": "Active (N4/N5)", "role": "Asker + Sharer (đoàn tụ) ⭐", "ppw": 3, "p12w": 36,
     "pct_jlpt": 25, "pct_life": 35, "pct_mot": 10, "pct_off": 0, "pct_qa": 30,
     "topics": "JP-01 Hiragana | JP-04 N5 | JP-09 Vocab đời thường | LJ-06 Đời sống Osaka | LJ-05 Visa đoàn tụ | MO-02 Sợ cô đơn | QA-03 Hỏi đời sống Nhật | QA-05 Tâm sự | QA-01 Hỏi entry",
     "angles": "• QA-03: 'Em sang Osaka tháng 9 — đi khám bệnh lần đầu phải làm sao ạ?'\n• QA-05: 'Em xa chồng đã 2 năm sắp đoàn tụ — chị nào sang trước chia sẻ tâm trạng'\n• LJ-06: '20 câu tiếng Nhật phải biết tuần đầu sang Osaka — em note hết'"},
    {"num": 11, "name": "Bảo Trân", "age": 17, "archetype": "Du học Nhật", "jlpt_t7": "Active (N2)", "role": "Sharer — EJU journey", "ppw": 3, "p12w": 36,
     "pct_jlpt": 40, "pct_life": 30, "pct_mot": 10, "pct_off": 0, "pct_qa": 20,
     "topics": "JP-07 N2 | JP-09 Vocab EJU (Toán/Khoa học) | JP-10 Mock | LJ-01 Du học top univ | LJ-08 Ngành Business | MO-04 Plan EJU+N2 | MO-02 Áp lực bố mẹ | QA-02 Mock EJU | QA-06 Resources | QA-05 Áp lực HS",
     "angles": "• LJ-01: 'EJU vs JLPT khác gì — em làm cả 2 đề thử thấy 5 điểm khác biệt lớn'\n• JP-09: 'Vocab Toán bằng tiếng Nhật cho EJU — 50 từ căn bản'\n• QA-05: '17 tuổi mà chọn ngành ĐH Nhật — em phân vân, anh chị cùng cảnh không?'"},
    {"num": 12, "name": "Anh Dũng", "age": 32, "archetype": "Công việc tại VN", "jlpt_t7": "Không thi (N2)", "role": "Creator — văn hóa JP", "ppw": 2, "p12w": 24,
     "pct_jlpt": 15, "pct_life": 45, "pct_mot": 5, "pct_off": 25, "pct_qa": 10,
     "topics": "JP-09 Vocab du lịch | JP-08 Keigo phục vụ (接客) | LJ-07 Văn hóa Nhật/phong tục | LJ-08 HDV du lịch | OT-05 Văn hóa Nhật anchor | OT-04 Drama Nhật | QA-04 Keigo phục vụ tình huống",
     "angles": "• OT-05: 'Một bác Nhật 70 tuổi đã dạy mình \"おもてなし\" là gì — câu chuyện thật trong tour'\n• LJ-07: 'Tại sao người Nhật giao danh thiếp bằng 2 tay — văn hóa 名刺交換'\n• JP-09: '30 từ vựng văn hóa-lịch sử VN bằng tiếng Nhật cho HDV'"},
    {"num": 13, "name": "Quốc Hùng", "age": 34, "archetype": "Sang Nhật làm việc", "jlpt_t7": "Active (N4)", "role": "Sharer — peer voice cựu TTS", "ppw": 3, "p12w": 36,
     "pct_jlpt": 40, "pct_life": 30, "pct_mot": 15, "pct_off": 0, "pct_qa": 15,
     "topics": "JP-03 Kanji kỹ thuật | JP-04 N5/N4 | JP-09 Vocab cơ khí | LJ-04 TTS peer | LJ-05 Visa Tokutei | MO-07 Peer cựu TTS | MO-02 Cô đơn Saitama | QA-03 Visa Tokutei khác TTS | QA-01 Kanji kỹ thuật",
     "angles": "• LJ-04: 'Tokutei khác TTS thế nào — chia sẻ từ cựu TTS sắp đi Tokutei lần 2'\n• LJ-05: 'Visa Tokutei Ginou cơ khí — flow nộp 2026 khác 2024 chỗ nào'\n• MO-02: 'Hồi mình TTS Saitama 2018 — cô đơn 6 tháng đầu — kinh nghiệm cho ai sắp đi'"},
    {"num": 14, "name": "Văn Toàn", "age": 27, "archetype": "Sang Nhật làm việc", "jlpt_t7": "Active (N5/N4)", "role": "Asker — zero base ⭐", "ppw": 3, "p12w": 36,
     "pct_jlpt": 30, "pct_life": 15, "pct_mot": 10, "pct_off": 0, "pct_qa": 45,
     "topics": "JP-01 Hiragana/Katakana | JP-04 N5 | JP-09 Vocab nhà hàng | LJ-04 Tokutei 外食業 | LJ-08 Đầu bếp Nhật | MO-02 Sợ không kịp | MO-07 Peer voice từ #13 | QA-01 Hỏi entry | QA-03 Phục vụ nhà hàng | QA-04 接客日本語",
     "angles": "• QA-01 (heavy): 'Em đầu bếp 5 năm bếp Âu — học hiragana 2 tuần vẫn nhầm し vs つ'\n• QA-04: 'Em chuẩn bị Tokutei 外食業 — \"いらっしゃいませ\" và \"いらっしゃい\" khác gì ạ?'\n• QA-03: 'Anh @[#13 Quốc Hùng] đi Tokutei rồi — Tokutei ăn uống có khác cơ khí?'"},
    {"num": 15, "name": "Mỹ Linh", "age": 21, "archetype": "Hobby/passion", "jlpt_t7": "Maybe (N4)", "role": "Lurker + Off-topic creator", "ppw": 2, "p12w": 24,
     "pct_jlpt": 20, "pct_life": 5, "pct_mot": 5, "pct_off": 65, "pct_qa": 5,
     "topics": "JP-09 Slang teen Nhật | JP-09 Vocab idol fan club | OT-02 Idol J-pop anchor | OT-01 Anime crossover | QA-01 Hỏi slang idol",
     "angles": "• OT-02: '[齋藤飛鳥 卒コン MC] — 5 từ em note được từ live đêm qua'\n• OT-02: 'Order goods Mercari đợt này — 推し ai trong Nogizaka46 mình mua'\n• JP-09: '10 slang teen Nhật idol fan club hay dùng — 推し / 神回 / 卒コン'"},
    {"num": 16, "name": "Bích Ngọc", "age": 30, "archetype": "Công việc tại VN", "jlpt_t7": "Active (N2)", "role": "Asker — kế toán JP ⭐", "ppw": 3, "p12w": 36,
     "pct_jlpt": 35, "pct_life": 25, "pct_mot": 10, "pct_off": 0, "pct_qa": 30,
     "topics": "JP-07 N2 | JP-03 Kanji kế toán | JP-09 Vocab 簿記/決算 | LJ-02 Cty Nhật VN (Nidec/Honda/Canon) | LJ-08 Kế toán | MO-02 30 tuổi chuyển việc | QA-01 Vocab kế toán | QA-04 Phỏng vấn kế toán | QA-06 Resources 日商簿記",
     "angles": "• QA-01: 'Em đọc sách 日商簿記 — \"貸借対照表\" với \"損益計算書\" khác nhau như thế nào?'\n• QA-04: 'Em chuẩn bị apply Nidec VN — anh chị đã làm chia sẻ phỏng vấn dạng nào'\n• LJ-02: 'Lương kế toán Nidec VN ~30M/tháng — chênh 2x cty Việt mình hiện tại'"},
    {"num": 17, "name": "Hoài Linh", "age": 16, "archetype": "Du học Nhật", "jlpt_t7": "Active (N5 lần đầu)", "role": "Asker — newbie hào hứng ⭐", "ppw": 4, "p12w": 48,
     "pct_jlpt": 25, "pct_life": 5, "pct_mot": 25, "pct_off": 5, "pct_qa": 40,
     "topics": "JP-01 Hiragana | JP-02 Kanji entry | JP-04 N5 | LJ-01 Du học (xa) | MO-02 Cô đơn HS | MO-03 7 ngày đầu | MO-07 Peer HS | OT-01 Anime nhẹ | QA-01 Hỏi Hiragana/Kanji entry | QA-05 Cô đơn HS | QA-06 App học HS",
     "angles": "• QA-01 (heavy): 'Em mới học tiếng Nhật 3 tháng — hiragana し vs つ vs ち vẫn nhầm 😅'\n• QA-05: 'Lớp em lớp 10, cả lớp không ai học tiếng Nhật — em một mình ôn N5, hơi cô đơn 🥺'\n• MO-03: '7 ngày đầu tiên em tự học tiếng Nhật — note tay của em đây ✨'"},
    {"num": 18, "name": "Thanh Huyền", "age": 32, "archetype": "Công việc tại VN", "jlpt_t7": "Active (N3)", "role": "Sharer — mẹ bỉm story ⭐", "ppw": 3, "p12w": 36,
     "pct_jlpt": 35, "pct_life": 5, "pct_mot": 35, "pct_off": 5, "pct_qa": 20,
     "topics": "JP-06 N3 | JP-09 Vocab business cơ bản | JP-13 SPR/flashcard | MO-02 Mẹ bỉm cô đơn | MO-03 Small win con sốt vẫn học | MO-07 Peer mẹ bỉm | QA-05 Mẹ bỉm tâm sự | QA-06 Resources mẹ bỉm",
     "angles": "• MO-03: 'Hôm nay con sốt 39 độ thức cả đêm — em vẫn học được 30 phút N3 ngữ pháp 💪'\n• MO-07: 'Plan ôn N3 cho mẹ bỉm 18 tháng con — không hoàn hảo nhưng giữ được 8 tháng'\n• QA-05: 'Có chị mẹ bỉm nào học tiếng Nhật cùng không — lập group đỡ cô đơn 🥺'"},
    {"num": 19, "name": "Thành Đạt", "age": 26, "archetype": "Sang Nhật làm việc", "jlpt_t7": "Active (N2 thi lại)", "role": "Sharer + Asker (trượt-thi lại) ⭐⭐ ANCHOR", "ppw": 4, "p12w": 48,
     "pct_jlpt": 35, "pct_life": 5, "pct_mot": 30, "pct_off": 0, "pct_qa": 30,
     "topics": "JP-07 N2 | JP-11 Phân tích đề T12/2025 | JP-14 Tips Reading | JP-10 Mock | LJ-03 Apply Tokyo cuối 2026 | MO-01 Trượt-pass anchor | MO-02 Cô đơn lần 2 | MO-05 Đếm ngược | MO-04 Plan 60 ngày | QA-02 Mock test | QA-05 Tâm sự trượt | QA-06 Resources sửa weakness",
     "angles": "• MO-01 ⭐⭐: 'Em đã trượt N2 T12/2025 — và đang đứng lên thi lại T7. Ai cùng cảnh comment \"em\"'\n• MO-02: 'Cô đơn khi ôn lần 2 — bạn em đã pass đi nhậu, em ngồi mock test'\n• MO-05: '60 ngày trước thi — anh em cùng pep talk! Em stress như chạy mile 38/42 🔥'\n• JP-11: '75/180 — thiếu 15 điểm phần đọc. Em phân tích chi tiết weak point'"},
    {"num": 20, "name": "Hữu Phúc", "age": 23, "archetype": "Hobby/passion", "jlpt_t7": "Maybe (N3)", "role": "Creator — UGC video streamer", "ppw": 3, "p12w": 36,
     "pct_jlpt": 20, "pct_life": 5, "pct_mot": 10, "pct_off": 60, "pct_qa": 5,
     "topics": "JP-06 N3 đơn giản | JP-09 Vocab game JP | JP-09 Slang chat live | MO-07 Peer streamer Việt | OT-03 Game JP/Stream anchor | OT-01 VTuber Nhật | QA-01 Hỏi slang game JP",
     "angles": "• OT-03: '[Stream Persona 5 đêm qua] 5 slang chat fan Nhật hay dùng — \"草\" không phải là cỏ! 🎮'\n• OT-03: 'Mới collab với 1 VTuber Nhật indie 5K subs — flow tiếp cận thế này'\n• JP-09: 'Slang chat Twitch JP — 草 / 神 / ナイス / ggwp — dùng đúng cảnh'"},
]


# ---------- Helpers ----------

def write_section_header(ws, row, n_cols, title):
    ws.cell(row=row, column=1, value=title)
    cell = ws.cell(row=row, column=1)
    cell.font = SECTION_FONT
    cell.fill = SECTION_FILL
    cell.alignment = Alignment(horizontal="left", vertical="center")
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=n_cols)
    ws.row_dimensions[row].height = 28
    # Apply fill to merged area
    for c in range(2, n_cols + 1):
        ws.cell(row=row, column=c).fill = SECTION_FILL


def write_table_header(ws, row, headers, n_total_cols):
    for i, h in enumerate(headers, 1):
        cell = ws.cell(row=row, column=i, value=h)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = CENTER
        cell.border = BORDER
    # Fill remaining cols (if any) to keep nice background
    for i in range(len(headers) + 1, n_total_cols + 1):
        cell = ws.cell(row=row, column=i)
        cell.fill = PatternFill("solid", fgColor="F2F2F2")
    ws.row_dimensions[row].height = 32


# ---------- Section builders ----------

def build_section_pillars(ws, start_row, n_total_cols):
    title_row = start_row
    write_section_header(ws, title_row, n_total_cols, "📊 SECTION 1 — 5 PILLARS OVERVIEW")

    header_row = title_row + 1
    headers = ["#", "Pillar", "Hành vi", "Format", "% Volume", "Posts/12 tuần", "Top personas đóng góp"]
    write_table_header(ws, header_row, headers, n_total_cols)

    for idx, p in enumerate(PILLARS):
        r = header_row + 1 + idx
        color = PILLAR_COLORS.get(p["name"], "FFFFFF")
        values = [p["id"], p["name"], p["behavior"], p["format"], p["pct"], p["posts_12w"], p["top"]]
        for c, v in enumerate(values, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.fill = PatternFill("solid", fgColor=color)
            cell.alignment = LEFT_CENTER
            cell.border = BORDER
            if c in (1, 5, 6):
                cell.alignment = CENTER
            if c == 2:
                cell.font = BOLD
        ws.row_dimensions[r].height = 38

    return header_row + len(PILLARS) + 1


def build_section_personas(ws, start_row, n_total_cols):
    write_section_header(ws, start_row, n_total_cols, "👥 SECTION 2 — 20 PERSONAS × 5 PILLARS — Pillar split, Topics, Sample post angles")

    header_row = start_row + 1
    headers = ["#", "Tên", "Tuổi", "Archetype", "JLPT T7", "Role community",
               "Posts/tuần", "Posts/12tuần",
               "JLPT Pre %", "Life in JP %", "Motivation %", "Off-topic %", "Hỏi đáp %",
               "Topics tham gia", "Sample post angles"]
    write_table_header(ws, header_row, headers, n_total_cols)

    for idx, p in enumerate(PERSONAS):
        r = header_row + 1 + idx
        color = "FFFFFF"
        for key, c_color in ARCHETYPE_COLORS.items():
            if key.lower() in p["archetype"].lower():
                color = c_color
                break
        values = [p["num"], p["name"], p["age"], p["archetype"], p["jlpt_t7"], p["role"],
                  p["ppw"], p["p12w"],
                  f"{p['pct_jlpt']}%", f"{p['pct_life']}%", f"{p['pct_mot']}%", f"{p['pct_off']}%", f"{p['pct_qa']}%",
                  p["topics"], p["angles"]]
        for c, v in enumerate(values, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.fill = PatternFill("solid", fgColor=color)
            cell.border = BORDER
            if c in (1, 3, 7, 8, 9, 10, 11, 12, 13):
                cell.alignment = CENTER
            else:
                cell.alignment = LEFT_WRAP
            if c == 1:
                cell.font = BOLD
            if c == 13:  # Hỏi đáp % — highlight
                if p["pct_qa"] >= 30:
                    cell.fill = PatternFill("solid", fgColor="FFD966")
                    cell.font = BOLD
        ws.row_dimensions[r].height = 180

    return header_row + len(PERSONAS) + 1


def build_section_topics(ws, start_row, n_total_cols):
    write_section_header(ws, start_row, n_total_cols, "📚 SECTION 3 — 44 TOPICS MASTER LIST")

    header_row = start_row + 1
    headers = ["Topic ID", "Pillar", "Topic", "Personas chính tham gia", "Format"]
    write_table_header(ws, header_row, headers, n_total_cols)

    for idx, t in enumerate(TOPICS):
        r = header_row + 1 + idx
        topic_id, pillar, name, personas, fmt = t
        color = PILLAR_COLORS.get(pillar, "FFFFFF")
        values = [topic_id, pillar, name, personas, fmt]
        for c, v in enumerate(values, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.fill = PatternFill("solid", fgColor=color)
            cell.border = BORDER
            if c in (1, 2):
                cell.alignment = CENTER
                if c == 1:
                    cell.font = BOLD
            else:
                cell.alignment = LEFT_CENTER
        ws.row_dimensions[r].height = 30

    return header_row + len(TOPICS) + 1


def build_section_legend(ws, start_row, n_total_cols):
    write_section_header(ws, start_row, n_total_cols, "🎨 LEGEND — Color coding & Notation")

    rows = [
        ("Color theo Pillar", "(rows trong section Personas + Topics)"),
        ("  • JLPT Pre", "DDEBF7 — xanh nhạt"),
        ("  • Life in JP", "E2EFDA — xanh lá"),
        ("  • Motivation", "FCE4D6 — cam"),
        ("  • Off-topic", "E4DFEC — tím"),
        ("  • Hỏi đáp", "FFF2CC — vàng"),
        ("Highlight % Hỏi đáp ≥ 30%", "FFD966 — vàng đậm bold (Asker dominant)"),
        ("⭐", "Persona key role hoặc Asker/Helper dominant"),
        ("⭐⭐ ANCHOR", "Persona/topic là anchor chính của campaign motivation"),
    ]
    for idx, (k, v) in enumerate(rows):
        r = start_row + 1 + idx
        c1 = ws.cell(row=r, column=1, value=k)
        c1.font = BOLD if "•" not in k else NORMAL
        c1.alignment = LEFT_CENTER
        c1.border = BORDER
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
        c2 = ws.cell(row=r, column=4, value=v)
        c2.alignment = LEFT_CENTER
        c2.border = BORDER
        ws.merge_cells(start_row=r, start_column=4, end_row=r, end_column=n_total_cols)
        ws.row_dimensions[r].height = 22


def main():
    wb = Workbook()
    ws = wb.active
    ws.title = "Pillar × Topic × Persona"

    n_total_cols = 15  # max cols (personas section)

    # Title rows
    ws.cell(row=1, column=1, value="Content Direction — Pillar × Topic per Persona (v2)").font = TITLE_FONT
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=n_total_cols)
    ws.cell(row=2, column=1, value=(
        "5 Pillars × 44 Topics × 20 Personas — campaign 'Người trong cộng đồng' JLPT T7/2026 — "
        "60 posts/tuần × 12 tuần = ~720 posts | Yêu cầu bởi: Campaign Holder AnhBTN | 24/04/2026"
    )).font = SUBTITLE_FONT
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=n_total_cols)
    ws.row_dimensions[1].height = 28
    ws.row_dimensions[2].height = 24

    # Sections
    next_row = 4
    next_row = build_section_pillars(ws, next_row, n_total_cols)
    next_row += 1  # spacing
    next_row = build_section_personas(ws, next_row, n_total_cols)
    next_row += 1
    next_row = build_section_topics(ws, next_row, n_total_cols)
    next_row += 1
    build_section_legend(ws, next_row, n_total_cols)

    # Column widths — optimize for personas section (main)
    widths = {
        1: 5,    # #
        2: 13,   # Tên / Pillar
        3: 6,    # Tuổi
        4: 18,   # Archetype / Hành vi
        5: 16,   # JLPT T7 / Format
        6: 28,   # Role community / Top personas
        7: 11,   # Posts/tuần
        8: 11,   # Posts/12tuần
        9: 11,   # JLPT Pre %
        10: 11,  # Life in JP %
        11: 12,  # Motivation %
        12: 11,  # Off-topic %
        13: 12,  # Hỏi đáp %
        14: 50,  # Topics tham gia
        15: 60,  # Sample post angles
    }
    for col, w in widths.items():
        ws.column_dimensions[get_column_letter(col)].width = w

    # Freeze panes after title + before personas section header
    # Find the personas header row and freeze panes 1 row below
    # We compute this dynamically — but since structure is known, easier to just freeze top 2 rows
    ws.freeze_panes = ws.cell(row=3, column=2)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_PATH)
    print(f"Saved: {OUT_PATH}")


if __name__ == "__main__":
    main()
