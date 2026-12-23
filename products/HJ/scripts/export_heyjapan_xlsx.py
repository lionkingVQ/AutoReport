"""
Export HeyJapan NU Diagnostic → Excel (.xlsx) với charts
Output: Reports/Visual/heyjapan-nu-diagnostic-apr2026.xlsx
"""

import xlsxwriter
import os

OUTPUT = os.path.join(os.path.dirname(__file__), '..', 'Reports', 'Visual', 'heyjapan-nu-diagnostic-apr2026.xlsx')

wb = xlsxwriter.Workbook(OUTPUT)

# ── Màu thương hiệu ──────────────────────────────────────────────
BLUE      = '#1371E2'
BLUE_DK   = '#0c458a'
BLUE_LT   = '#e7f1fc'
RED       = '#D9362A'
RED_LT    = '#fbebea'
YELLOW    = '#FFB700'
YELLOW_LT = '#fff8e6'
GREEN     = '#31CC66'
GREEN_LT  = '#eafaf0'
PURPLE    = '#A252D5'
PURPLE_LT = '#f4eafa'
GRAY      = '#64748b'
GRAY_LT   = '#f8fafc'
BLACK     = '#1B1B1A'
WHITE     = '#ffffff'
BORDER    = '#e2e8f0'

# ── Format factory ───────────────────────────────────────────────
def fmt(props):
    defaults = {'font_name': 'Calibri', 'font_size': 10, 'valign': 'vcenter'}
    defaults.update(props)
    return wb.add_format(defaults)

# Shared formats
hdr_blue  = fmt({'bold': True, 'font_color': WHITE, 'bg_color': BLUE_DK,
                 'font_size': 11, 'align': 'center', 'border': 1, 'border_color': BLUE_DK})
hdr_gray  = fmt({'bold': True, 'font_color': WHITE, 'bg_color': GRAY,
                 'font_size': 10, 'align': 'center', 'border': 1, 'border_color': GRAY})
cell_def  = fmt({'border': 1, 'border_color': BORDER, 'text_wrap': True})
cell_ctr  = fmt({'border': 1, 'border_color': BORDER, 'align': 'center', 'text_wrap': True})
cell_bold = fmt({'bold': True, 'border': 1, 'border_color': BORDER, 'text_wrap': True})
cell_wrap = fmt({'border': 1, 'border_color': BORDER, 'text_wrap': True, 'valign': 'top'})

likely_fmt  = fmt({'bold': True, 'font_color': '#7c4a00', 'bg_color': YELLOW_LT,
                   'border': 1, 'border_color': YELLOW, 'align': 'center', 'text_wrap': True})
assume_fmt  = fmt({'bold': True, 'font_color': GRAY, 'bg_color': GRAY_LT,
                   'border': 1, 'border_color': BORDER, 'align': 'center', 'text_wrap': True})
reject_fmt  = fmt({'bold': True, 'font_color': '#166534', 'bg_color': GREEN_LT,
                   'border': 1, 'border_color': GREEN, 'align': 'center', 'text_wrap': True})

title_fmt = fmt({'bold': True, 'font_size': 14, 'font_color': BLUE_DK})
sub_fmt   = fmt({'font_size': 10, 'font_color': GRAY})
section_fmt = fmt({'bold': True, 'font_size': 11, 'font_color': WHITE, 'bg_color': BLUE,
                   'border': 1, 'border_color': BLUE})

p0_fmt  = fmt({'bold': True, 'font_color': WHITE, 'bg_color': RED, 'border': 1, 'border_color': RED, 'align': 'center'})
p1_fmt  = fmt({'bold': True, 'font_color': WHITE, 'bg_color': BLUE, 'border': 1, 'border_color': BLUE, 'align': 'center'})
done_fmt = fmt({'font_color': GRAY, 'bg_color': GRAY_LT, 'border': 1, 'border_color': BORDER, 'align': 'center'})

rank_strong = fmt({'bold': True, 'font_color': '#166534', 'bg_color': GREEN_LT,
                   'border': 1, 'border_color': GREEN, 'align': 'center'})
rank_good   = fmt({'bold': True, 'font_color': '#1e40af', 'bg_color': BLUE_LT,
                   'border': 1, 'border_color': BLUE, 'align': 'center'})
rank_weak   = fmt({'bold': True, 'font_color': '#92400e', 'bg_color': YELLOW_LT,
                   'border': 1, 'border_color': YELLOW, 'align': 'center'})
rank_miss   = fmt({'bold': True, 'font_color': WHITE, 'bg_color': RED,
                   'border': 1, 'border_color': RED, 'align': 'center'})

# ────────────────────────────────────────────────────────────────
# SHEET 1 — Tổng quan & Giả thuyết
# ────────────────────────────────────────────────────────────────
ws1 = wb.add_worksheet('1. Giả thuyết')
ws1.set_zoom(90)
ws1.set_tab_color(YELLOW)

ws1.set_column('A:A', 5)
ws1.set_column('B:B', 22)
ws1.set_column('C:C', 32)
ws1.set_column('D:D', 40)
ws1.set_column('E:E', 38)
ws1.set_column('F:F', 18)
ws1.set_column('G:G', 42)
ws1.set_column('H:H', 38)

# Title block
ws1.merge_range('A1:H1', 'HEYJAPAN — PHÂN TÍCH ROOT CAUSE: NU DROP TỪ 12/04/2026', title_fmt)
ws1.set_row(0, 28)
ws1.merge_range('A2:H2', 'Report Date: 17/04/2026  |  App: com.eup.heyjapan  |  Phân tích bởi: UA & ASO Specialist  |  Yêu cầu bởi: UA - TrungDT', sub_fmt)
ws1.set_row(1, 18)

ws1.write('A4', '', section_fmt)
ws1.merge_range('B4:H4', 'PHÂN TÍCH GIẢ THUYẾT', section_fmt)
ws1.set_row(3, 20)

headers1 = ['ID', 'Giả thuyết', 'Cơ chế', 'Evidence ủng hộ', 'Evidence phản bác', 'Confidence', 'Kết luận', 'Action']
for c, h in enumerate(headers1):
    ws1.write(4, c, h, hdr_blue)
ws1.set_row(4, 20)

hypotheses = [
    ('H1', 'App Update Review Process',
     'Khi submit update lên Google Play, app đi qua review pipeline 1–2 ngày. Play Store giảm phân phối tạm thời trong thời gian review.',
     '(1) lastUpdatedOn = Apr 13 → published 1 ngày AFTER NU drop\n(2) Reviews 13–15/04 tích cực, không có crash\n(3) Pattern phổ biến với mọi app update',
     'Không có data trực tiếp xác nhận review process bắt đầu 12/04',
     '🟡 Likely', 'Nguyên nhân khả năng cao nhất. NU sẽ phục hồi 18–20/04 sau khi Play Store index lại app mới.',
     'Verify ngày 20/04: nếu NU fill back = xác nhận H1', likely_fmt),
    ('H2', 'Data Lag của Play Console',
     'Play Console xử lý dữ liệu có độ trễ 1–3 ngày. Data 14–17/04 chưa đầy đủ khi xem ngày 17/04 → drop ở cuối chart là artifact.',
     '(1) Behavior đã biết của Play Console\n(2) Drop xuất hiện đột ngột ở cực phải chart — dấu hiệu điển hình của incomplete data\n(3) Keyword rankings 17/04 vẫn mạnh',
     'Không thể phân biệt data lag vs drop thực chỉ từ chart',
     '🟡 Likely', 'Yếu tố khuếch đại H1. Drop nhìn "sâu hơn" thực tế vì data chưa đủ.',
     'Xem lại chart ngày 20/04 — data sẽ fill back nếu đây là lag', likely_fmt),
    ('H3', 'Bug Impact on Install Quality Signals',
     'Bug 05/04 (katakana hiển thị trong hiragana lessons) tăng early uninstall rate → Play Store giảm visibility nhẹ.',
     '(1) Review 1★ ngày 05/04 báo bug rõ ràng\n(2) Developer xác nhận và hứa fix',
     '(1) Rating tổng thể 4.60★ ổn định\n(2) 77% reviews 5★\n(3) Các review khác tháng 4 đều 4–5★\n(4) Không có data uninstall rate',
     '⚠️ Assumption', 'Yếu tố nền có thể đóng góp nhỏ. Cần internal uninstall data để xác nhận.',
     'Kiểm tra uninstall rate internal (Adjust SDK) tháng 4/2026', assume_fmt),
    ('H4', 'Keyword Ranking Drop',
     'Keyword ranking giảm → ít hiện trong search results → ít Visitors → ít installs.',
     'Không có bằng chứng ủng hộ',
     '(1) learn japanese US: #3\n(2) japanese learning US: #2\n(3) 日本語学習 JP: #3\n(4) học tiếng nhật VN: #1 — tất cả vẫn mạnh\n(5) Keyword drop thường gây giảm dài, không đột ngột 1 ngày',
     '❌ Bác bỏ', 'Không phải nguyên nhân NU drop ngắn hạn 12/04.',
     'Không cần action liên quan drop này. Action riêng cho keyword gap (A3)', reject_fmt),
    ('H5', 'Seasonal / External Factor',
     'Sự kiện bên ngoài (lễ tết, competitor action, algorithm update) gây giảm demand.',
     'Không tìm thấy bằng chứng',
     '(1) Không có lễ tết lớn 12/04 ở US/JP/VN/ID/TW\n(2) Không có Play Store algorithm update 12/04/2026\n(3) Không có competitor action lớn được ghi nhận',
     '❌ Loại trừ', 'Không phải nguyên nhân.',
     'Không cần action', reject_fmt),
]

for r, (hid, gia_thuyet, co_che, ev_pos, ev_neg, conf, ket_luan, action, conf_fmt) in enumerate(hypotheses):
    row = 5 + r
    ws1.write(row, 0, hid, cell_ctr)
    ws1.write(row, 1, gia_thuyet, cell_bold)
    ws1.write(row, 2, co_che, cell_wrap)
    ws1.write(row, 3, ev_pos, cell_wrap)
    ws1.write(row, 4, ev_neg, cell_wrap)
    ws1.write(row, 5, conf, conf_fmt)
    ws1.write(row, 6, ket_luan, cell_wrap)
    ws1.write(row, 7, action, cell_wrap)
    ws1.set_row(row, 80)

# Kết luận tổng hợp
ws1.set_row(10, 10)
ws1.merge_range('A12:H12', 'KẾT LUẬN TỔNG HỢP', section_fmt)
ws1.set_row(11, 20)

conclusions = [
    ('Nguyên nhân khả năng cao nhất', 'H1 + H2: Update review process + data lag (tác động kết hợp)'),
    ('Có đáng lo không?', 'Chưa — pattern bình thường với app update, cần theo dõi đến 20/04'),
    ('Deadline verify', '20/04/2026 — xem lại Play Console chart'),
    ('Nếu 21/04 vẫn giảm', 'Escalate: cần traffic source breakdown + keyword history + uninstall rate'),
]
lbl_fmt = fmt({'bold': True, 'font_color': BLUE_DK, 'border': 1, 'border_color': BORDER, 'bg_color': BLUE_LT})
val_fmt = fmt({'border': 1, 'border_color': BORDER, 'text_wrap': True})
for i, (lbl, val) in enumerate(conclusions):
    ws1.write(12 + i, 0, '', val_fmt)
    ws1.merge_range(12 + i, 1, 12 + i, 2, lbl, lbl_fmt)
    ws1.merge_range(12 + i, 3, 12 + i, 7, val, val_fmt)
    ws1.set_row(12 + i, 20)

# Chart — Confidence bar
chart1 = wb.add_chart({'type': 'bar'})
conf_data = [
    ['H1 — Update Review',   90],
    ['H2 — Data Lag',        85],
    ['H3 — Bug Impact',      35],
    ['H4 — Keyword Drop',     5],
    ['H5 — External Factor',  5],
]
# Write hidden data for chart (column J, K)
ws1.write('J1', 'Giả thuyết', hdr_gray)
ws1.write('K1', 'Confidence (%)', hdr_gray)
conf_colors = ['#FFB700', '#FFB700', '#64748b', '#31CC66', '#31CC66']
for i, (name, val) in enumerate(conf_data):
    ws1.write(1 + i, 9, name)
    ws1.write(1 + i, 10, val)

chart1.add_series({
    'name':       'Confidence',
    'categories': ['1. Giả thuyết', 1, 9, 5, 9],
    'values':     ['1. Giả thuyết', 1, 10, 5, 10],
    'fill':       {'colors': conf_colors},
    'gap':        60,
    'data_labels': {'value': True, 'num_format': '0"%"'},
})
chart1.set_title({'name': 'Confidence Score từng giả thuyết'})
chart1.set_x_axis({'name': 'Confidence (%)', 'min': 0, 'max': 100,
                   'major_gridlines': {'visible': True, 'line': {'color': BORDER}}})
chart1.set_y_axis({'reverse': True})
chart1.set_legend({'none': True})
chart1.set_size({'width': 480, 'height': 260})
chart1.set_chartarea({'border': {'color': BORDER}, 'fill': {'color': WHITE}})
chart1.set_plotarea({'fill': {'color': GRAY_LT}})
ws1.insert_chart('J8', chart1, {'x_offset': 0, 'y_offset': 0})

# ────────────────────────────────────────────────────────────────
# SHEET 2 — Timeline
# ────────────────────────────────────────────────────────────────
ws2 = wb.add_worksheet('2. Timeline')
ws2.set_zoom(90)
ws2.set_tab_color(BLUE)

ws2.set_column('A:A', 22)
ws2.set_column('B:B', 55)
ws2.set_column('C:C', 18)
ws2.set_column('D:D', 30)
ws2.set_column('E:E', 35)

ws2.merge_range('A1:E1', 'TIMELINE SỰ KIỆN — 05/04 → 17/04/2026', title_fmt)
ws2.set_row(0, 28)

type_fmts = {
    'BUG':            fmt({'bold': True, 'font_color': WHITE, 'bg_color': RED, 'border': 1, 'border_color': RED, 'align': 'center'}),
    'RESPONSE':       fmt({'bold': True, 'font_color': WHITE, 'bg_color': PURPLE, 'border': 1, 'border_color': PURPLE, 'align': 'center'}),
    'UPDATE SUBMIT':  fmt({'bold': True, 'font_color': WHITE, 'bg_color': GRAY, 'border': 1, 'border_color': GRAY, 'align': 'center'}),
    'DROP OBSERVED':  fmt({'bold': True, 'font_color': WHITE, 'bg_color': RED, 'border': 1, 'border_color': RED, 'align': 'center'}),
    'UPDATE PUBLISH': fmt({'bold': True, 'font_color': WHITE, 'bg_color': BLUE, 'border': 1, 'border_color': BLUE, 'align': 'center'}),
    'REVIEW OK':      fmt({'bold': True, 'font_color': WHITE, 'bg_color': GREEN, 'border': 1, 'border_color': GREEN, 'align': 'center'}),
    'ANALYSIS':       fmt({'bold': True, 'font_color': WHITE, 'bg_color': BLUE_DK, 'border': 1, 'border_color': BLUE_DK, 'align': 'center'}),
    'CHECKPOINT':     fmt({'bold': True, 'font_color': BLACK, 'bg_color': YELLOW, 'border': 1, 'border_color': YELLOW, 'align': 'center'}),
}

ws2.write('A3', 'Ngày', hdr_blue)
ws2.write('B3', 'Sự kiện', hdr_blue)
ws2.write('C3', 'Loại', hdr_blue)
ws2.write('D3', 'Nguồn', hdr_blue)
ws2.write('E3', 'Ghi chú', hdr_blue)
ws2.set_row(2, 20)

timeline = [
    ('05/04/2026', 'Review 1★: "App is broken — katakana showing in hiragana lessons"', 'BUG', 'Play Store reviews — EN', 'Bug core feature → ảnh hưởng UX'),
    ('05/04/2026', 'Developer reply: "We are fixing the bug and will update our app"', 'RESPONSE', 'Play Store reviews', 'Xác nhận bug được biết đến'),
    ('11–12/04/2026\n[Hypothesis]', 'Update v3.5.0 submitted cho Google Play review', 'UPDATE SUBMIT', 'Suy luận từ lastUpdatedOn = Apr 13', '1–2 ngày Google review'),
    ('12/04/2026', 'NU bắt đầu giảm (theo Play Console)', 'DROP OBSERVED', 'Play Console screenshot — user cung cấp', 'Điểm khởi đầu điều tra'),
    ('13/04/2026', 'App v3.5.0 published', 'UPDATE PUBLISH', 'Play Store API: lastUpdatedOn = Apr 13, 2026', '1 ngày sau NU drop → correlation chính'),
    ('13/04/2026', 'Reviews tiếp tục tích cực: "love this app", "pretty good"', 'REVIEW OK', 'Play Store reviews (4–5★)', 'Không có crash/bug sau update'),
    ('14/04/2026', 'Reviews: "better than duolingo", "cutest way for learning japanese"', 'REVIEW OK', 'Play Store reviews (4–5★)', 'Tốt'),
    ('15/04/2026', 'Reviews: "very useful app", "it is tricky, overall I like it"', 'REVIEW OK', 'Play Store reviews (4★)', 'Tốt'),
    ('17/04/2026', 'Keyword rankings verified — vẫn mạnh (xem Tab 3)', 'ANALYSIS', 'Play Store API — ASO Specialist', 'Loại trừ H4'),
    ('20/04/2026\n[PLANNED]', 'Verify Play Console chart — NU đã fill back chưa?', 'CHECKPOINT', '–', 'Nếu fill back → H1+H2 xác nhận. Nếu vẫn thấp → escalate'),
]

for r, (ngay, sk, loai, nguon, ghi_chu) in enumerate(timeline):
    row = 3 + r
    row_h = 35 if '\n' in ngay else 25
    ws2.write(row, 0, ngay, cell_ctr)
    ws2.write(row, 1, sk, cell_wrap)
    ws2.write(row, 2, loai, type_fmts.get(loai, cell_ctr))
    ws2.write(row, 3, nguon, cell_wrap)
    ws2.write(row, 4, ghi_chu, cell_wrap)
    ws2.set_row(row, row_h)

# Correlation box
ws2.set_row(13, 10)
ws2.merge_range('A15:E15', 'CORRELATION CHÍNH', section_fmt)
ws2.set_row(14, 20)
ws2.merge_range('A16:E16',
    'NU drop ngày 12/04 → App published 13/04 (1 ngày sau) → Delay khớp với Google Play review process (1–2 ngày).\n'
    'What\'s New = TRỐNG trên tất cả 5 markets → Bỏ lỡ cơ hội indexing keyword + maintenance signal.',
    fmt({'border': 1, 'border_color': YELLOW, 'bg_color': YELLOW_LT, 'text_wrap': True, 'valign': 'top', 'font_size': 10, 'bold': True}))
ws2.set_row(15, 45)

# Decision tree
ws2.set_row(16, 10)
ws2.merge_range('A18:E18', 'QUYẾT ĐỊNH NGÀY 20/04/2026', section_fmt)
ws2.set_row(17, 20)
decision_rows = [
    ('Nếu NU fill back → bình thường', 'H1 + H2 xác nhận. Đóng case. Triển khai A2–A5.', GREEN_LT, '#166534'),
    ('Nếu NU vẫn thấp sau 20/04', 'Escalate: lấy traffic source breakdown + keyword history + uninstall rate.', RED_LT, RED),
]
for i, (cond, action, bg, fg) in enumerate(decision_rows):
    r = 18 + i
    ws2.write(r, 0, '→ ' + cond, fmt({'bold': True, 'font_color': fg, 'bg_color': bg, 'border': 1, 'border_color': bg, 'text_wrap': True}))
    ws2.merge_range(r, 1, r, 4, action, fmt({'font_color': fg, 'bg_color': bg, 'border': 1, 'border_color': bg, 'text_wrap': True}))
    ws2.set_row(r, 28)

# ────────────────────────────────────────────────────────────────
# SHEET 3 — Keyword Rankings
# ────────────────────────────────────────────────────────────────
ws3 = wb.add_worksheet('3. Keyword Rankings')
ws3.set_zoom(90)
ws3.set_tab_color(GREEN)

ws3.set_column('A:A', 22)
ws3.set_column('B:B', 10)
ws3.set_column('C:C', 10)
ws3.set_column('D:D', 14)
ws3.set_column('E:E', 22)
ws3.set_column('F:F', 20)
ws3.set_column('G:G', 30)

ws3.merge_range('A1:G1', 'KEYWORD RANKINGS — Snapshot 17/04/2026', title_fmt)
ws3.set_row(0, 28)
ws3.merge_range('A2:G2', 'Dữ liệu: Play Store API (google-play-scraper). Rankings xác nhận ngày 17/04/2026.', sub_fmt)

ws3.write('A4', 'Từ khoá', hdr_blue)
ws3.write('B4', 'Market', hdr_blue)
ws3.write('C4', 'Language', hdr_blue)
ws3.write('D4', 'Rank hiện tại', hdr_blue)
ws3.write('E4', 'Đánh giá', hdr_blue)
ws3.write('F4', 'Nguyên nhân drop?', hdr_blue)
ws3.write('G4', 'Ghi chú', hdr_blue)
ws3.set_row(3, 20)

keywords = [
    ('học tiếng nhật', 'VN', 'vi', '#1', 'Dominant ✓', 'Không', '#1 — rất mạnh', rank_strong),
    ('tiếng nhật', 'VN', 'vi', '#1', 'Dominant ✓', 'Không', '#1', rank_strong),
    ('japanese', 'VN', 'vi', '#1', 'Dominant ✓', 'Không', '#1', rank_strong),
    ('japanese learning', 'US', 'en', '#2', 'Strong ✓', 'Không', '#2', rank_strong),
    ('japanese app', 'US', 'en', '#2', 'Strong ✓', 'Không', '#2', rank_strong),
    ('learn japanese', 'US', 'en', '#3', 'Strong ✓', 'Không', '#3', rank_strong),
    ('nihongo', 'US', 'en', '#4', 'Good', 'Không', '#4', rank_good),
    ('日本語学習', 'JP', 'ja', '#3', 'Strong ✓', 'Không', '#3', rank_strong),
    ('日本語勉強', 'JP', 'ja', '#3', 'Strong ✓', 'Không', '#3', rank_strong),
    ('日本語アプリ', 'JP', 'ja', '#4', 'Good', 'Không', '#4', rank_good),
    ('japanese', 'JP', 'en', '#4', 'Good', 'Không', '#4', rank_good),
    ('learn japanese', 'JP', 'en', '#3', 'Strong ✓', 'Không', '#3', rank_strong),
    ('japanese vocabulary', 'US', 'en', '#20', 'Moderate', 'Không', '#20', rank_good),
    ('hiragana', 'US', 'en', '#30', 'Yếu — borderline', 'Không — vấn đề trung hạn', 'Barely top 30', rank_weak),
    ('katakana', 'US', 'en', '>30', 'Thiếu ⚠', 'Không — vấn đề trung hạn', 'Core feature không rank', rank_miss),
    ('ひらがな', 'JP', 'ja', '>30', 'Thiếu ⚠', 'Không — vấn đề trung hạn', 'Core feature, JP Title chưa localize', rank_miss),
    ('カタカナ', 'JP', 'ja', '>30', 'Thiếu ⚠', 'Không — vấn đề trung hạn', 'Core feature, JP Title chưa localize', rank_miss),
    ('JLPT', 'US', 'en', '>30', 'Thiếu', 'Không — vấn đề trung hạn', 'Understandable (không phải JLPT app)', rank_weak),
]

for r, (kw, market, lang, rank, eval_, is_cause, note, rank_fmt) in enumerate(keywords):
    row = 4 + r
    ws3.write(row, 0, kw, cell_def)
    ws3.write(row, 1, market, cell_ctr)
    ws3.write(row, 2, lang, cell_ctr)
    ws3.write(row, 3, rank, rank_fmt)
    ws3.write(row, 4, eval_, cell_def)
    ws3.write(row, 5, is_cause, cell_ctr)
    ws3.write(row, 6, note, cell_def)
    ws3.set_row(row, 20)

# Chart — keyword rankings (numeric, inverted)
chart3 = wb.add_chart({'type': 'bar'})
kw_chart_data = [
    ('học tiếng nhật (VN)', 1),
    ('tiếng nhật (VN)', 1),
    ('japanese learning (US)', 2),
    ('japanese app (US)', 2),
    ('learn japanese (US)', 3),
    ('nihongo (US)', 4),
    ('日本語学習 (JP)', 3),
    ('learn japanese (JP)', 3),
    ('japanese vocabulary (US)', 20),
    ('hiragana (US)', 30),
]
# Write chart data columns I, J
ws3.write('I1', 'Keyword', hdr_gray)
ws3.write('J1', 'Rank (thấp hơn = tốt hơn)', hdr_gray)
kw_colors = []
for i, (name, rank_n) in enumerate(kw_chart_data):
    ws3.write(1 + i, 8, name)
    ws3.write(1 + i, 9, rank_n)
    if rank_n <= 3:
        kw_colors.append(GREEN)
    elif rank_n <= 5:
        kw_colors.append(BLUE)
    else:
        kw_colors.append(YELLOW)

chart3.add_series({
    'name':       'Rank',
    'categories': ['3. Keyword Rankings', 1, 8, 10, 8],
    'values':     ['3. Keyword Rankings', 1, 9, 10, 9],
    'fill':       {'colors': kw_colors},
    'gap':        55,
    'data_labels': {'value': True},
})
chart3.set_title({'name': 'Keyword Rankings — Top keywords (Rank thấp hơn = tốt hơn)'})
chart3.set_x_axis({'name': 'Rank Position', 'min': 0, 'max': 32, 'reverse': False,
                   'major_gridlines': {'visible': True, 'line': {'color': BORDER}}})
chart3.set_y_axis({'reverse': True})
chart3.set_legend({'none': True})
chart3.set_size({'width': 560, 'height': 340})
chart3.set_chartarea({'border': {'color': BORDER}, 'fill': {'color': WHITE}})
chart3.set_plotarea({'fill': {'color': GRAY_LT}})
ws3.insert_chart('I3', chart3)

# Legend box
ws3.write('I15', '● Xanh lá = Top 3 (rất mạnh)', fmt({'font_color': '#166534', 'bg_color': GREEN_LT, 'border': 1, 'border_color': GREEN}))
ws3.write('I16', '● Xanh dương = #4–5 (tốt)', fmt({'font_color': '#1e40af', 'bg_color': BLUE_LT, 'border': 1, 'border_color': BLUE}))
ws3.write('I17', '● Vàng = #20–30 (trung bình)', fmt({'font_color': '#92400e', 'bg_color': YELLOW_LT, 'border': 1, 'border_color': YELLOW}))
ws3.write('I18', '● Đỏ = >30 (thiếu)', fmt({'font_color': WHITE, 'bg_color': RED, 'border': 1, 'border_color': RED}))

# ────────────────────────────────────────────────────────────────
# SHEET 4 — ASO Quick-Scan
# ────────────────────────────────────────────────────────────────
ws4 = wb.add_worksheet('4. ASO Quick-Scan')
ws4.set_zoom(90)
ws4.set_tab_color(PURPLE)

ws4.set_column('A:A', 20)
ws4.set_column('B:B', 32)
ws4.set_column('C:C', 28)
ws4.set_column('D:D', 22)
ws4.set_column('E:E', 22)
ws4.set_column('F:F', 22)
ws4.set_column('G:G', 38)

ws4.merge_range('A1:G1', 'ASO QUICK-SCAN — HeyJapan Play Store (tất cả markets)', title_fmt)
ws4.set_row(0, 28)
ws4.merge_range('A2:G2', 'Snapshot 17/04/2026 — Phát hiện trong quá trình điều tra, không phải audit đầy đủ', sub_fmt)

ws4.write('A4', 'Field', hdr_blue)
ws4.write('B4', 'US / EN', hdr_blue)
ws4.write('C4', 'JP', hdr_blue)
ws4.write('D4', 'VN', hdr_blue)
ws4.write('E4', 'ID', hdr_blue)
ws4.write('F4', 'TW', hdr_blue)
ws4.write('G4', 'Vấn đề nghiêm trọng?', hdr_blue)
ws4.set_row(3, 20)

ok_fmt   = fmt({'bg_color': GREEN_LT, 'font_color': '#166534', 'border': 1, 'border_color': GREEN, 'text_wrap': True})
warn_fmt = fmt({'bg_color': YELLOW_LT, 'font_color': '#92400e', 'border': 1, 'border_color': YELLOW, 'text_wrap': True})
bad_fmt  = fmt({'bg_color': RED_LT, 'font_color': RED, 'border': 1, 'border_color': RED, 'text_wrap': True, 'bold': True})

aso_rows = [
    ('Title',
     '"Learn Japanese: HeyJapan" (24/50)', '"Learn Japanese: HeyJapan" (24/50)', 'Học tiếng Nhật cơ bản HeyJapan (30/50) ✓', 'Belajar Bahasa Jepang HeyJapan (30/50) ✓', '學習 日語: HeyJapan (15/50)',
     'JP chưa localize → không rank ひらがな/カタカナ', [cell_def, bad_fmt, ok_fmt, ok_fmt, warn_fmt, bad_fmt]),
    ('Short Description',
     'Hiragana - Katakana & ... (67/80)', 'ひらがな・カタカナ... (31/80) — 39% quota', '... (78/80) ✓', '... (48/80) — 60%', '... (32/80) — 40%',
     'JP và TW đang bỏ phí quota 50–60%', [cell_def, warn_fmt, ok_fmt, warn_fmt, warn_fmt, bad_fmt]),
    ('Description length',
     '1,761/4,000 (44%)', '865/4,000 (22%) ⚠', '2,828/4,000 (71%) ✓', '3,116/4,000 (78%) ✓', '749/4,000 (19%) ⚠⚠',
     'JP và TW cực thấp — cần expand urgently', [warn_fmt, bad_fmt, ok_fmt, ok_fmt, bad_fmt, bad_fmt]),
    ("What's New",
     '❌ TRỐNG', '❌ TRỐNG', '❌ TRỐNG', '❌ TRỐNG', '❌ TRỐNG',
     'Tất cả 5 markets đều trống — lãng phí update 13/04', [bad_fmt, bad_fmt, bad_fmt, bad_fmt, bad_fmt, bad_fmt]),
    ('Video',
     '❌ Không có', '❌ Không có', '❌ Không có', '❌ Không có', '❌ Không có',
     'Chưa có video trên bất kỳ market nào', [bad_fmt, bad_fmt, bad_fmt, bad_fmt, bad_fmt, warn_fmt]),
    ('Screenshots',
     '24 screenshots', '24 screenshots', '16 screenshots', '16 screenshots', '8 screenshots ⚠',
     'TW chỉ 8 screenshots — thiếu so với US/JP', [ok_fmt, ok_fmt, ok_fmt, ok_fmt, warn_fmt, warn_fmt]),
    ('Similar Apps',
     'EMPTY ⚠', 'EMPTY ⚠', 'EMPTY ⚠', 'EMPTY ⚠', 'EMPTY ⚠',
     'Thuật toán không nhận diện semantic cluster → ảnh hưởng browse/explore traffic', [bad_fmt, bad_fmt, bad_fmt, bad_fmt, bad_fmt, bad_fmt]),
    ('Rating',
     '4.60★ (245.965 lượt)', '4.60★', '4.76★', '4.83★', '4.80★',
     'Rating health tốt — không phải vấn đề', [ok_fmt, ok_fmt, ok_fmt, ok_fmt, ok_fmt, ok_fmt]),
]

for r, (field, us, jp, vn, idd, tw, issue, cell_fmts) in enumerate(aso_rows):
    row = 4 + r
    ws4.write(row, 0, field, cell_bold)
    ws4.write(row, 1, us, cell_fmts[0])
    ws4.write(row, 2, jp, cell_fmts[1])
    ws4.write(row, 3, vn, cell_fmts[2])
    ws4.write(row, 4, idd, cell_fmts[3])
    ws4.write(row, 5, tw, cell_fmts[4])
    ws4.write(row, 6, issue, cell_fmts[5])
    ws4.set_row(row, 30)

# Description quota bar chart
ws4.set_row(12, 10)
ws4.merge_range('A14:G14', 'Biểu đồ: % Description quota đã dùng theo market', section_fmt)
ws4.set_row(13, 20)

quota_markets = ['US/EN', 'JP', 'VN', 'ID', 'TW']
quota_pcts    = [44, 22, 71, 78, 19]
quota_colors  = [YELLOW, RED, GREEN, GREEN, RED]

chart4 = wb.add_chart({'type': 'column'})
ws4.write('I1', 'Market', hdr_gray)
ws4.write('J1', 'Description %', hdr_gray)
for i, (m, p) in enumerate(zip(quota_markets, quota_pcts)):
    ws4.write(1 + i, 8, m)
    ws4.write(1 + i, 9, p)

chart4.add_series({
    'name':       'Description Quota (%)',
    'categories': ['4. ASO Quick-Scan', 1, 8, 5, 8],
    'values':     ['4. ASO Quick-Scan', 1, 9, 5, 9],
    'fill':       {'colors': quota_colors},
    'data_labels': {'value': True, 'num_format': '0"%"'},
    'gap':        60,
})
chart4.add_series({
    'name':   'Target (65%)',
    'categories': ['4. ASO Quick-Scan', 1, 8, 5, 8],
    'values':     ['4. ASO Quick-Scan', 6, 9, 10, 9],  # dummy all-65 row
    'type':   'line',
    'line':   {'color': BLUE_DK, 'dash_type': 'dash', 'width': 1.5},
    'marker': {'type': 'none'},
})
# Write the 65% target values for line series
for i in range(5):
    ws4.write(6 + i, 9, 65)

chart4.set_title({'name': 'Description Quota — % đã sử dụng (Target: ≥65%)'})
chart4.set_y_axis({'name': '%', 'min': 0, 'max': 100,
                   'major_gridlines': {'visible': True, 'line': {'color': BORDER}}})
chart4.set_legend({'position': 'top'})
chart4.set_size({'width': 440, 'height': 260})
chart4.set_chartarea({'border': {'color': BORDER}, 'fill': {'color': WHITE}})
chart4.set_plotarea({'fill': {'color': GRAY_LT}})
ws4.insert_chart('A14', chart4, {'x_offset': 5, 'y_offset': 5})

# Rating histogram
chart5 = wb.add_chart({'type': 'bar'})
rating_labels = ['5★', '4★', '3★', '2★', '1★']
rating_vals   = [189160, 34934, 11339, 2381, 8061]
rating_colors = [GREEN, '#22c35e', YELLOW, YELLOW, RED]

ws4.write('L1', 'Rating', hdr_gray)
ws4.write('M1', 'Count', hdr_gray)
for i, (lbl, val) in enumerate(zip(rating_labels, rating_vals)):
    ws4.write(1 + i, 11, lbl)
    ws4.write(1 + i, 12, val)

chart5.add_series({
    'name':       'Ratings',
    'categories': ['4. ASO Quick-Scan', 1, 11, 5, 11],
    'values':     ['4. ASO Quick-Scan', 1, 12, 5, 12],
    'fill':       {'colors': rating_colors},
    'data_labels': {'value': True, 'num_format': '#,##0'},
    'gap':        55,
})
chart5.set_title({'name': 'Rating Distribution (245.965 total)'})
chart5.set_x_axis({'major_gridlines': {'visible': True, 'line': {'color': BORDER}}})
chart5.set_y_axis({'reverse': True})
chart5.set_legend({'none': True})
chart5.set_size({'width': 440, 'height': 260})
chart5.set_chartarea({'border': {'color': BORDER}, 'fill': {'color': WHITE}})
chart5.set_plotarea({'fill': {'color': GRAY_LT}})
ws4.insert_chart('H14', chart5, {'x_offset': 5, 'y_offset': 5})

# ────────────────────────────────────────────────────────────────
# SHEET 5 — Action Plan
# ────────────────────────────────────────────────────────────────
ws5 = wb.add_worksheet('5. Action Plan')
ws5.set_zoom(90)
ws5.set_tab_color(RED)

ws5.set_column('A:A', 5)
ws5.set_column('B:B', 18)
ws5.set_column('C:C', 28)
ws5.set_column('D:D', 50)
ws5.set_column('E:E', 16)
ws5.set_column('F:F', 20)
ws5.set_column('G:G', 28)
ws5.set_column('H:H', 14)

ws5.merge_range('A1:H1', 'ACTION PLAN — HeyJapan NU Diagnostic', title_fmt)
ws5.set_row(0, 28)

ws5.write('A3', '#', hdr_blue)
ws5.write('B3', 'Priority', hdr_blue)
ws5.write('C3', 'Action', hdr_blue)
ws5.write('D3', 'Chi tiết', hdr_blue)
ws5.write('E3', 'Deadline', hdr_blue)
ws5.write('F3', 'Phụ thuộc', hdr_blue)
ws5.write('G3', 'Kỳ vọng', hdr_blue)
ws5.write('H3', 'Status', hdr_blue)
ws5.set_row(2, 20)

actions = [
    ('A1', 'P0 — Khẩn', 'Verify Play Console chart ngày 20/04',
     'Xem lại chart NU. Nếu fill back → H1+H2 xác nhận. Nếu vẫn thấp → escalate (cần traffic source breakdown + keyword history + uninstall rate).',
     '20/04/2026', 'Không có', 'Xác nhận hoặc loại trừ H1+H2', 'Chưa làm'),
    ('A2', 'P0 — Ngay hôm nay', "Thêm What's New cho update 13/04 — TẤT CẢ markets",
     'Play Console → App releases → Edit release notes.\nJP: 「ひらがなレッスンの表示バグを修正。」\nEN: "Fixed hiragana/katakana display bug."\nVN: "Sửa lỗi hiển thị ひらがな/カタカナ."\nID: "Memperbaiki bug tampilan hiragana/katakana."\nTW: 「修正平假名/片假名顯示錯誤。」',
     '17/04/2026 — hôm nay', 'Không có', 'Keyword indexing + maintenance signal cho thuật toán', 'Chưa làm'),
    ('A3', 'P1 — Sprint này', 'Localize JP Title',
     'Hiện tại: "Learn Japanese: HeyJapan" (English, 24/50).\nĐề xuất: 「HeyJapan（ヘイジャパン）日本語学習・ひらがなカタカナ」\nLý do: VN và ID đã localize — JP chưa. Có thể là lý do không rank ひらがな/カタカナ.',
     'Tuần này', 'JP native reviewer', 'Rank ひらがな/カタカナ trong JP', 'Chưa làm'),
    ('A4', 'P1 — Sprint này', 'Expand JP Description (22% → 65%+)',
     '865/4.000 chars là cực thấp. Thêm features JP-specific, keywords tự nhiên, social proof.',
     'Tuần này', 'JP native reviewer', 'Cải thiện keyword coverage JP', 'Chưa làm'),
    ('A5', 'P1 — Sprint này', 'Expand TW Description (19% → 60%+)',
     '749/4.000 chars — thấp nhất. TW có 8 screenshots (ít) + description ngắn = double weakness.',
     'Tuần này', 'TW native reviewer', 'Cải thiện coverage TW', 'Chưa làm'),
]

for r, (aid, prio, action, detail, deadline, dep, expect, status) in enumerate(actions):
    row = 3 + r
    prio_f = p0_fmt if 'P0' in prio else p1_fmt
    ws5.write(row, 0, aid, cell_ctr)
    ws5.write(row, 1, prio, prio_f)
    ws5.write(row, 2, action, cell_bold)
    ws5.write(row, 3, detail, cell_wrap)
    ws5.write(row, 4, deadline, cell_ctr)
    ws5.write(row, 5, dep, cell_ctr)
    ws5.write(row, 6, expect, cell_wrap)
    ws5.write(row, 7, status, done_fmt)
    ws5.set_row(row, 65)

# Data Gaps
ws5.set_row(8, 10)
ws5.merge_range('A10:H10', 'DATA GAPS — Cần để kết luận chính xác hơn', section_fmt)
ws5.set_row(9, 20)

ws5.write('A11', 'Data cần', hdr_gray)
ws5.merge_range('B11:D11', 'Lấy ở đâu', hdr_gray)
ws5.merge_range('E11:F11', 'Lý do cần', hdr_gray)
ws5.write('G11', 'Priority', hdr_gray)
ws5.set_row(10, 20)

gaps = [
    ('Traffic source breakdown (Search / Explore / Referral / Paid) ngày 10–17/04',
     'Play Console → Acquire users → Store performance',
     'Xác định chính xác traffic source nào drop → phân biệt organic vs paid vs browse', 'High', BLUE),
    ('Keyword ranking history ngày 10–17/04',
     'Play Console → Grow → Store performance → Organic keywords',
     'Xác nhận 100% không có keyword loss → loại trừ hoàn toàn H4', 'High', BLUE),
    ('Internal uninstall rate tháng 4/2026',
     'Adjust SDK / Firebase (internal data)',
     'Verify H3 — bug 05/04 có ảnh hưởng đáng kể đến chất lượng install signal không', 'Medium', YELLOW),
    ('Store Listing Visitors vs Installs ngày 12–17/04',
     'Play Console → Acquire users → Store performance',
     'Phân biệt: drop từ Visitors (organic reach) hay CR (conversion rate) — 2 vấn đề khác nhau', 'High', BLUE),
]
pri_fmts_gap = {
    'High':   fmt({'bold': True, 'font_color': WHITE, 'bg_color': BLUE, 'border': 1, 'border_color': BLUE, 'align': 'center'}),
    'Medium': fmt({'bold': True, 'font_color': BLACK, 'bg_color': YELLOW, 'border': 1, 'border_color': YELLOW, 'align': 'center'}),
}
for r, (data, source, reason, pri, _) in enumerate(gaps):
    row = 11 + r
    ws5.write(row, 0, data, cell_wrap)
    ws5.merge_range(row, 1, row, 3, source, cell_wrap)
    ws5.merge_range(row, 4, row, 5, reason, cell_wrap)
    ws5.write(row, 6, pri, pri_fmts_gap[pri])
    ws5.set_row(row, 40)

# Action priority donut chart
ws5.set_row(15, 10)
ws5.merge_range('A17:H17', 'Biểu đồ: Phân bổ Actions theo Priority', section_fmt)
ws5.set_row(16, 20)

chart6 = wb.add_chart({'type': 'pie'})
ws5.write('J1', 'Priority', hdr_gray)
ws5.write('K1', 'Count', hdr_gray)
ws5.write('J2', 'P0 — Khẩn'); ws5.write('K2', 2)
ws5.write('J3', 'P1 — Sprint này'); ws5.write('K3', 3)
chart6.add_series({
    'name':       'Actions',
    'categories': ['5. Action Plan', 1, 9, 2, 9],
    'values':     ['5. Action Plan', 1, 10, 2, 10],
    'data_labels': {'percentage': True, 'category': True, 'separator': '\n'},
    'fill':       {'colors': [RED, BLUE]},
})
chart6.set_title({'name': 'Action Priority Mix'})
chart6.set_style(10)
chart6.set_legend({'position': 'bottom'})
chart6.set_size({'width': 340, 'height': 240})
chart6.set_chartarea({'border': {'color': BORDER}, 'fill': {'color': WHITE}})
ws5.insert_chart('A17', chart6, {'x_offset': 5, 'y_offset': 5})

# ────────────────────────────────────────────────────────────────
# Close
# ────────────────────────────────────────────────────────────────
wb.close()
print(f'✅ Exported: {os.path.abspath(OUTPUT)}')
