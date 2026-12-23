"""
Generate UAQ Report Excel — Google Ads JP Android
Mazii Brand Colors | openpyxl
"""
import openpyxl
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side, GradientFill
)
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import ColorScaleRule, DataBarRule, CellIsRule, FormulaRule
from openpyxl.chart import BarChart, RadarChart, BubbleChart, Reference, Series
from openpyxl.chart.series import SeriesLabel
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'Reports', 'Visual',
                    'uaq-google-ads-jp-android-20260420.xlsx')

# ── Brand Palette ──────────────────────────────────────────────
BLUE    = "1371E2"
BLUE_D  = "0B54C0"
BLUE_L  = "E7F1FC"
GREEN   = "31CC66"
GREEN_L = "EAFAF0"
RED     = "D9362A"
RED_L   = "FBEBEA"
YELLOW  = "FFB700"
YELLOW_L= "FFF8E6"
PURPLE  = "A252D5"
PURPLE_L= "F4EAFA"
BLACK   = "1B1B1A"
GREY_D  = "2D3148"
GREY_L  = "F5F6FA"
WHITE   = "FFFFFF"

# ── Data ───────────────────────────────────────────────────────
HEADERS = [
    "Ad Group", "Active Users", "Eng Time (s)", "Eng Time",
    "Events/Session", "Sessions/User", "First Opens",
    "New User %", "Bounce Rate %", "UAQ Score", "Tier", "Note"
]

DATA = [
    ("Từ điển - ID",                145,   937, "15m37s", 60.96,  7.83,   24,  16.6,  4.3, 100,   "TOP",  ""),
    ("Tiếng Anh - dịch, tra cứu",  2583,  264, "4m24s",  61.47,  7.08,  628,  24.3,  8.2,  90,   "TOP",  ""),
    ("Tiếng Anh - Từ điển",        1714,  389, "6m29s",  51.00, 10.66,  386,  22.5,  9.5,  90,   "TOP",  ""),
    ("VI - Ôn thi JLPT",            169,  344, "5m44s",  42.01, 19.86,    0,   0.0,  4.3,  90,   "TOP",  "★ Retargeting"),
    ("Tiếng Anh - Kanji",           531,  236, "3m56s",  52.97, 12.41,   72,  13.6,  5.5,  80,   "TOP",  ""),
    ("JLPT",                       1062,  603, "10m03s",120.86,  2.86,  917,  86.3,  5.6,  75,   "TOP",  "86% new user"),
    ("Dịch & Tra cứu",              435,  280, "4m40s",  58.61,  5.16,  338,  77.7,  4.3,  67.5, "GOOD", ""),
    ("Học tiếng Nhật",             1135,  339, "5m39s",  53.07,  2.53,  966,  85.1,  5.9,  65,   "GOOD", "85% new user"),
    ("TA - JLPT (mới)",             266,  171, "2m51s",  38.62,  3.45,  121,  45.5, 21.0,  12.5, "LOW",  "⚠ Bounce 21%"),
    ("(not set)",                 77809,  282, "4m42s",  44.20,  8.02, 2414,   3.1, 14.4,  None, "N/A",  "97.5% traffic"),
]

SCORE_BREAKDOWN = [
    ("Ad Group",          "EngTime\n(max 20)", "Events\n(max 20)", "Sessions\n(max 25)", "Bounce\n(max 35)", "UAQ Score\n(max 100)", "Tier"),
    ("Từ điển - ID",               20, 20, 25, 35, 100,  "TOP"),
    ("Tiếng Anh - dịch, tra cứu", 10, 20, 25, 35,  90,  "TOP"),
    ("Tiếng Anh - Từ điển",       20, 10, 25, 35,  90,  "TOP"),
    ("VI - Ôn thi JLPT",          20, 10, 25, 35,  90,  "TOP ★"),
    ("Tiếng Anh - Kanji",         10, 10, 25, 35,  80,  "TOP"),
    ("JLPT",                      20, 20,  0, 35,  75,  "TOP"),
    ("Dịch & Tra cứu",            10, 10,12.5,35, 67.5, "GOOD"),
    ("Học tiếng Nhật",            20, 10,  0, 35,  65,  "GOOD"),
    ("TA - JLPT (mới)",            0,  0,12.5, 0, 12.5, "LOW"),
]

MISSING = [
    ("Priority", "Metric", "Why Needed", "Data Source", "Status"),
    ("🔴 P0", "D1 / D7 / D30 Retention", "Proxy LTV — user có quay lại không?", "GA4 Cohort → filter by ad group", "Missing"),
    ("🔴 P0", "Activation Rate", "% user dùng core feature lần đầu", "Firebase event → GA4 Conversion", "Missing"),
    ("🔴 P0", "Paywall View Rate", "% user đến paywall per ad group", "Firebase 'paywall_view' → GA4", "Missing"),
    ("🟡 P1", "Trial / Sub Conversion Rate", "Ai thực sự trả tiền?", "RevenueCat → GA4 / BigQuery", "Missing"),
    ("🟡 P1", "Feature Depth", "# distinct features used per user", "Firebase aggregation per ad group", "Missing"),
    ("🟡 P1", "CPI per Ad Group", "Quality-Adjusted CPI", "Google Ads → match ad group name", "Missing"),
    ("🔵 P2", "Push Opt-in Rate", "Proxy intent to return", "Firebase Messaging → GA4", "Missing"),
    ("🔵 P2", "Onboarding Completion Rate", "% user finish onboarding flow", "Firebase funnel → GA4", "Missing"),
    ("🔵 P2", "ARPPU / LTV per Ad Group", "Revenue per paying user per group", "RevenueCat cohort + Google Ads", "Missing"),
]

# ── Helpers ────────────────────────────────────────────────────
def fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def font(bold=False, color=WHITE, size=11, name="Montserrat"):
    return Font(bold=bold, color=color, size=size, name=name)

def center():
    return Alignment(horizontal="center", vertical="center", wrap_text=True)

def left():
    return Alignment(horizontal="left", vertical="center", wrap_text=True)

def thin_border(sides="all"):
    t = Side(style="thin", color="D0D5E8")
    if sides == "all":
        return Border(left=t, right=t, top=t, bottom=t)
    if sides == "bottom":
        return Border(bottom=t)
    return Border()

def score_fill(score):
    if score is None:
        return fill(GREY_L)
    if score >= 70:
        return fill(GREEN_L)
    if score >= 50:
        return fill(YELLOW_L)
    return fill(RED_L)

def score_font_color(score):
    if score is None:
        return GREY_D
    if score >= 70:
        return GREEN
    if score >= 50:
        return YELLOW
    return RED

def tier_fill(tier):
    m = {"TOP": GREEN_L, "GOOD": YELLOW_L, "LOW": RED_L, "N/A": GREY_L}
    return fill(m.get(tier, GREY_L))

def tier_font(tier):
    m = {"TOP": GREEN, "GOOD": "B38000", "LOW": RED, "N/A": GREY_D}
    return font(bold=True, color=m.get(tier, GREY_D), size=10)

def bounce_fill(b):
    if b < 10:  return fill(GREEN_L)
    if b < 15:  return fill(YELLOW_L)
    return fill(RED_L)

def bounce_fc(b):
    if b < 10:  return GREEN
    if b < 15:  return "B38000"
    return RED

def eng_fill(t):
    if t > 300: return fill(GREEN_L)
    if t > 180: return fill(YELLOW_L)
    return fill(RED_L)

def eng_fc(t):
    if t > 300: return GREEN
    if t > 180: return "B38000"
    return RED

def sess_fill(s):
    if s > 7:  return fill(GREEN_L)
    if s > 3:  return fill(YELLOW_L)
    return fill(RED_L)

def sess_fc(s):
    if s > 7:  return GREEN
    if s > 3:  return "B38000"
    return RED

def events_fill(e):
    if e > 60:  return fill(GREEN_L)
    if e > 40:  return fill(YELLOW_L)
    return fill(RED_L)

def events_fc(e):
    if e > 60:  return GREEN
    if e > 40:  return "B38000"
    return RED

def set_col_width(ws, col, width):
    ws.column_dimensions[get_column_letter(col)].width = width

def header_row(ws, row, values, bg=BLUE, fg=WHITE, height=30):
    ws.row_dimensions[row].height = height
    for i, v in enumerate(values, 1):
        c = ws.cell(row=row, column=i, value=v)
        c.fill = fill(bg)
        c.font = font(bold=True, color=fg, size=10)
        c.alignment = center()
        c.border = thin_border()

def apply_all_borders(ws, min_row, max_row, min_col, max_col):
    for row in ws.iter_rows(min_row=min_row, max_row=max_row,
                             min_col=min_col, max_col=max_col):
        for c in row:
            c.border = thin_border()

# ══════════════════════════════════════════════════════════════
wb = openpyxl.Workbook()

# ──────────────────────────────────────────────────────────────
# SHEET 1: DASHBOARD
# ──────────────────────────────────────────────────────────────
ws1 = wb.active
ws1.title = "📊 Dashboard"
ws1.sheet_view.showGridLines = False
ws1.sheet_view.zoomScale = 90

# Title block
ws1.merge_cells("A1:L2")
c = ws1["A1"]
c.value = "UAQ DASHBOARD — GOOGLE ADS · JP ANDROID · 20/04/2026"
c.fill = fill(BLUE_D)
c.font = Font(bold=True, color=WHITE, size=16, name="Montserrat")
c.alignment = center()
ws1.row_dimensions[1].height = 18
ws1.row_dimensions[2].height = 18

ws1.merge_cells("A3:L3")
c = ws1["A3"]
c.value = "User Acquisition Quality Framework v1.0  |  Mazii  |  Nguồn: Google Analytics 4  |  Yêu cầu: Leader MKT"
c.fill = fill(BLUE)
c.font = font(bold=False, color=WHITE, size=10)
c.alignment = center()
ws1.row_dimensions[3].height = 20

ws1.row_dimensions[4].height = 10

# KPI Cards row 1 (labels)
kpi_labels = ["TOTAL ACTIVE USERS", "AVG UAQ SCORE", "TOP PERFORMER", "ALERT GROUP"]
kpi_values = ["79,740", "74.4 / 100", "100 — Từ điển ID", "12.5 — TA JLPT (mới)"]
kpi_notes  = ["JP Android · all groups", "9 ad groups · excl. (not set)", "Score 100 · Bounce 4.3%", "⚠ Bounce 21% · Eng 2m51s"]
kpi_colors = [BLUE, "0C458A", GREEN, RED]
kpi_lcolors= [BLUE_L, BLUE_L, GREEN_L, RED_L]

for i, (lbl, val, note, bg, lc) in enumerate(zip(kpi_labels, kpi_values, kpi_notes, kpi_colors, kpi_lcolors)):
    col_start = i * 3 + 1
    col_end   = col_start + 2
    r5 = 5; r6 = 6; r7 = 7; r8 = 8

    ws1.merge_cells(start_row=r5, start_column=col_start, end_row=r5, end_column=col_end)
    c = ws1.cell(row=r5, column=col_start, value=lbl)
    c.fill = fill(bg)
    c.font = font(bold=True, color=WHITE, size=9)
    c.alignment = center()
    ws1.row_dimensions[r5].height = 18

    ws1.merge_cells(start_row=r6, start_column=col_start, end_row=r7, end_column=col_end)
    c = ws1.cell(row=r6, column=col_start, value=val)
    c.fill = fill(lc)
    c.font = Font(bold=True, color=bg, size=18, name="Montserrat")
    c.alignment = center()
    ws1.row_dimensions[r6].height = 22
    ws1.row_dimensions[r7].height = 22

    ws1.merge_cells(start_row=r8, start_column=col_start, end_row=r8, end_column=col_end)
    c = ws1.cell(row=r8, column=col_start, value=note)
    c.fill = fill(lc)
    c.font = Font(color="777777", size=8, name="Montserrat")
    c.alignment = center()
    ws1.row_dimensions[r8].height = 16

ws1.row_dimensions[9].height = 12  # spacer

# Insights
insights = [
    ("⭐ JLPT — Highest Engagement Depth",
     "10m03s avg + 120 events/session — gấp 2–3× nhóm còn lại. Intent học sâu nhất. Nên scale budget & test lookalike.",
     GREEN, GREEN_L),
    ("⚠ TA-JLPT (mới) — Review Ngay",
     "Bounce 21% — cao gấp 4× benchmark. Eng time chỉ 2m51s. Có thể: creative mismatch hoặc audience intent sai.",
     RED, RED_L),
    ("📊 (not set) — Attribution Gap 97.5%",
     "77,809/79,740 users không có attribution. Cần check: UTM params, auto-tagging Google Ads, GA4 data import.",
     BLUE, BLUE_L),
]

for i, (ttl, body, bg, lc) in enumerate(insights):
    col_start = i * 4 + 1
    col_end   = col_start + 3
    r10=10; r11=11; r12=12; r13=13

    ws1.merge_cells(start_row=r10, start_column=col_start, end_row=r10, end_column=col_end)
    c = ws1.cell(row=r10, column=col_start, value=ttl)
    c.fill = fill(bg)
    c.font = font(bold=True, color=WHITE, size=10)
    c.alignment = left()
    ws1.row_dimensions[r10].height = 18

    ws1.merge_cells(start_row=r11, start_column=col_start, end_row=r13, end_column=col_end)
    c = ws1.cell(row=r11, column=col_start, value=body)
    c.fill = fill(lc)
    c.font = Font(color=bg, size=9, name="Montserrat")
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    ws1.row_dimensions[r11].height = 16
    ws1.row_dimensions[r12].height = 16
    ws1.row_dimensions[r13].height = 16

ws1.row_dimensions[14].height = 12

# UAQ Ranking mini-table on dashboard
ws1.merge_cells("A15:L15")
c = ws1["A15"]
c.value = "UAQ SCORE RANKING"
c.fill = fill(GREY_D)
c.font = font(bold=True, color=WHITE, size=11)
c.alignment = center()
ws1.row_dimensions[15].height = 22

ranking_headers = ["Ad Group", "UAQ Score", "Tier", "Eng Time", "Events/Sess", "Sessions/User", "Bounce %", "Active Users", "Note"]
header_row(ws1, 16, ranking_headers, bg=BLUE, fg=WHITE, height=22)

sorted_data = sorted([d for d in DATA if d[9] is not None], key=lambda x: x[9], reverse=True)
sorted_data += [d for d in DATA if d[9] is None]

for ri, row in enumerate(sorted_data, 17):
    name, users, t_sec, t_fmt, evts, sess, fo, nu, bounce, score, tier, note = row
    ws1.row_dimensions[ri].height = 22
    is_notset = score is None

    # Col A: Ad Group
    c = ws1.cell(row=ri, column=1, value=name)
    c.font = Font(bold=True, color=GREY_D if is_notset else BLACK, size=10, name="Montserrat")
    c.alignment = left()
    c.fill = fill(GREY_L if is_notset else WHITE)
    c.border = thin_border()

    # Col B: UAQ Score
    c = ws1.cell(row=ri, column=2, value=score if score else "N/A")
    c.fill = score_fill(score)
    c.font = Font(bold=True, color=score_font_color(score), size=12, name="Montserrat")
    c.alignment = center()
    c.border = thin_border()

    # Col C: Tier
    c = ws1.cell(row=ri, column=3, value=tier)
    c.fill = tier_fill(tier)
    c.font = tier_font(tier)
    c.alignment = center()
    c.border = thin_border()

    # Col D: Eng Time
    c = ws1.cell(row=ri, column=4, value=t_fmt)
    c.fill = eng_fill(t_sec) if not is_notset else fill(GREY_L)
    c.font = Font(color=eng_fc(t_sec) if not is_notset else GREY_D, bold=True, size=10, name="Montserrat")
    c.alignment = center()
    c.border = thin_border()

    # Col E: Events
    c = ws1.cell(row=ri, column=5, value=evts)
    c.fill = events_fill(evts) if not is_notset else fill(GREY_L)
    c.font = Font(color=events_fc(evts) if not is_notset else GREY_D, bold=True, size=10, name="Montserrat")
    c.alignment = center()
    c.border = thin_border()

    # Col F: Sessions/User
    c = ws1.cell(row=ri, column=6, value=sess)
    c.fill = sess_fill(sess) if not is_notset else fill(GREY_L)
    c.font = Font(color=sess_fc(sess) if not is_notset else GREY_D, bold=True, size=10, name="Montserrat")
    c.alignment = center()
    c.border = thin_border()

    # Col G: Bounce
    c = ws1.cell(row=ri, column=7, value=f"{bounce}%")
    c.fill = bounce_fill(bounce) if not is_notset else fill(GREY_L)
    c.font = Font(color=bounce_fc(bounce) if not is_notset else GREY_D, bold=True, size=10, name="Montserrat")
    c.alignment = center()
    c.border = thin_border()

    # Col H: Users
    c = ws1.cell(row=ri, column=8, value=users)
    c.number_format = "#,##0"
    c.font = Font(color=BLACK, size=10, name="Montserrat")
    c.alignment = center()
    c.fill = fill(GREY_L if is_notset else WHITE)
    c.border = thin_border()

    # Col I: Note
    c = ws1.cell(row=ri, column=9, value=note)
    c.font = Font(color=RED if "⚠" in note else (PURPLE if "★" in note else GREY_D), size=9, name="Montserrat")
    c.alignment = left()
    c.fill = fill(GREY_L)
    c.border = thin_border()

# Column widths for Dashboard
widths = [30, 12, 12, 12, 14, 15, 11, 14, 25, 5, 5, 5]
for i, w in enumerate(widths, 1):
    set_col_width(ws1, i, w)

# ──────────────────────────────────────────────────────────────
# SHEET 2: DATA TABLE (full)
# ──────────────────────────────────────────────────────────────
ws2 = wb.create_sheet("📋 Data Table")
ws2.sheet_view.showGridLines = False

ws2.merge_cells("A1:L1")
c = ws2["A1"]
c.value = "DATA TABLE — UAQ Framework · Google Ads JP Android · 20/04/2026"
c.fill = fill(BLUE_D)
c.font = font(bold=True, color=WHITE, size=13)
c.alignment = center()
ws2.row_dimensions[1].height = 28

header_row(ws2, 2, HEADERS, bg=BLUE, fg=WHITE, height=28)

for ri, row in enumerate(DATA, 3):
    name, users, t_sec, t_fmt, evts, sess, fo, nu, bounce, score, tier, note = row
    is_notset = score is None
    ws2.row_dimensions[ri].height = 24

    vals = [name, users, t_sec, t_fmt, evts, sess, fo, f"{nu}%", f"{bounce}%", score if score else "N/A", tier, note]
    for ci, v in enumerate(vals, 1):
        c = ws2.cell(row=ri, column=ci, value=v)
        c.alignment = center() if ci > 1 else left()
        c.border = thin_border()

        if ci == 1:  # Name
            c.font = Font(bold=True, color=BLACK, size=10, name="Montserrat")
            c.fill = fill(GREY_L if is_notset else WHITE)
        elif ci == 3:  # Eng time (s)
            c.fill = eng_fill(t_sec) if not is_notset else fill(GREY_L)
            c.font = Font(color=eng_fc(t_sec) if not is_notset else GREY_D, size=10, name="Montserrat")
        elif ci == 5:  # Events
            c.fill = events_fill(evts) if not is_notset else fill(GREY_L)
            c.font = Font(color=events_fc(evts) if not is_notset else GREY_D, size=10, name="Montserrat")
        elif ci == 6:  # Sessions
            c.fill = sess_fill(sess) if not is_notset else fill(GREY_L)
            c.font = Font(color=sess_fc(sess) if not is_notset else GREY_D, size=10, name="Montserrat")
        elif ci == 9:  # Bounce
            c.fill = bounce_fill(bounce) if not is_notset else fill(GREY_L)
            c.font = Font(bold=True, color=bounce_fc(bounce) if not is_notset else GREY_D, size=10, name="Montserrat")
        elif ci == 10:  # UAQ Score
            c.fill = score_fill(score)
            c.font = Font(bold=True, color=score_font_color(score), size=13, name="Montserrat")
        elif ci == 11:  # Tier
            c.fill = tier_fill(tier)
            c.font = tier_font(tier)
        elif ci == 12:  # Note
            c.font = Font(color=RED if "⚠" in str(note) else (PURPLE if "★" in str(note) else GREY_D), size=9, name="Montserrat")
            c.fill = fill(GREY_L)
        else:
            c.font = Font(color=BLACK, size=10, name="Montserrat")
            c.fill = fill(GREY_L if is_notset else WHITE)

    # Number formats
    ws2.cell(row=ri, column=2).number_format = "#,##0"
    ws2.cell(row=ri, column=3).number_format = "#,##0"
    ws2.cell(row=ri, column=7).number_format = "#,##0"

# Legend
ws2.row_dimensions[14].height = 8
ws2.merge_cells("A15:C15")
ws2["A15"].value = "LEGEND: Conditional Formatting"
ws2["A15"].font = Font(bold=True, color=GREY_D, size=9, name="Montserrat")
ws2["A15"].fill = fill(GREY_L)
ws2["A15"].alignment = left()

legend = [
    ("🟢 GREEN", "Eng > 5min | Events > 60 | Sessions > 7 | Bounce < 10% | Score ≥ 70"),
    ("🟡 YELLOW", "Eng 3–5min | Events 40–60 | Sessions 3–7 | Bounce 10–15% | Score 50–70"),
    ("🔴 RED",   "Eng < 3min | Events < 40 | Sessions < 3 | Bounce > 15% | Score < 50"),
]
for i, (lbl, desc) in enumerate(legend, 16):
    ws2.cell(row=i, column=1, value=lbl).font = Font(size=9, name="Montserrat")
    ws2.merge_cells(start_row=i, start_column=2, end_row=i, end_column=6)
    ws2.cell(row=i, column=2, value=desc).font = Font(color=GREY_D, size=9, name="Montserrat")
    ws2.row_dimensions[i].height = 16

# Col widths
w2 = [30, 14, 12, 10, 14, 14, 12, 10, 12, 12, 10, 22]
for i, w in enumerate(w2, 1):
    set_col_width(ws2, i, w)

# ──────────────────────────────────────────────────────────────
# SHEET 3: UAQ SCORE BREAKDOWN
# ──────────────────────────────────────────────────────────────
ws3 = wb.create_sheet("🧮 UAQ Score")
ws3.sheet_view.showGridLines = False

ws3.merge_cells("A1:G1")
c = ws3["A1"]
c.value = "UAQ SCORE BREAKDOWN — By Dimension"
c.fill = fill(BLUE_D)
c.font = font(bold=True, color=WHITE, size=13)
c.alignment = center()
ws3.row_dimensions[1].height = 28

# Formula box
ws3.merge_cells("A3:G3")
ws3["A3"].value = "📐 FORMULA: UAQ Score = Eng.Time (20%) + Events/Session (20%) + Sessions/User (25%) + Low Bounce (35%)"
ws3["A3"].font = Font(bold=True, color=BLUE_D, size=10, name="Montserrat")
ws3["A3"].fill = fill(BLUE_L)
ws3["A3"].alignment = left()
ws3.row_dimensions[3].height = 22

# Benchmark table
bench_data = [
    ("Dimension",      "Metric",              "Weight", "Score LOW → 0 pts",   "Score MED → 0.5×",  "Score HIGH → 1.0×"),
    ("Engagement",     "Avg Eng Time (s)",    "20%",    "< 180s → 0 pts",     "180–300s → 10 pts", "> 300s → 20 pts"),
    ("Engagement",     "Events / Session",    "20%",    "< 40 → 0 pts",       "40–60 → 10 pts",    "> 60 → 20 pts"),
    ("Retention",      "Sessions / User",     "25%",    "< 3 → 0 pts",        "3–7 → 12.5 pts",   "> 7 → 25 pts"),
    ("Quality Filter", "Bounce Rate",         "35%",    "> 15% → 0 pts",      "10–15% → 17.5 pts", "< 10% → 35 pts"),
]
for ri, row in enumerate(bench_data, 5):
    ws3.row_dimensions[ri].height = 22
    for ci, v in enumerate(row, 1):
        c = ws3.cell(row=ri, column=ci, value=v)
        c.alignment = center() if ci > 1 else left()
        c.border = thin_border()
        if ri == 5:
            c.fill = fill(BLUE)
            c.font = font(bold=True, color=WHITE, size=10)
        else:
            c.fill = fill(WHITE)
            c.font = Font(color=BLACK, size=10, name="Montserrat")

ws3.row_dimensions[10].height = 10

# Tier thresholds
ws3.merge_cells("A11:F11")
ws3["A11"].value = "TIER THRESHOLDS"
ws3["A11"].fill = fill(GREY_D)
ws3["A11"].font = font(bold=True, color=WHITE, size=10)
ws3["A11"].alignment = center()
ws3.row_dimensions[11].height = 20

tier_data = [
    ("Tier", "Score", "Color", "Action"),
    ("TOP",  "≥ 70",  "🟢 Green",  "Scale budget · Test lookalike"),
    ("GOOD", "50–69", "🟡 Yellow", "Monitor & optimize"),
    ("LOW",  "< 50",  "🔴 Red",    "Review creative / Tạm dừng"),
]
for ri, row in enumerate(tier_data, 12):
    ws3.row_dimensions[ri].height = 22
    for ci, v in enumerate(row, 1):
        c = ws3.cell(row=ri, column=ci, value=v)
        c.alignment = center()
        c.border = thin_border()
        if ri == 12:
            c.fill = fill(BLUE)
            c.font = font(bold=True, color=WHITE, size=10)
        elif v == "TOP":
            c.fill = fill(GREEN_L); c.font = Font(bold=True, color=GREEN, size=11, name="Montserrat")
        elif v == "GOOD":
            c.fill = fill(YELLOW_L); c.font = Font(bold=True, color="B38000", size=11, name="Montserrat")
        elif v == "LOW":
            c.fill = fill(RED_L); c.font = Font(bold=True, color=RED, size=11, name="Montserrat")
        else:
            c.fill = fill(WHITE); c.font = Font(color=BLACK, size=10, name="Montserrat")

ws3.row_dimensions[16].height = 10

# Score breakdown table
header_row(ws3, 17, [h for h in SCORE_BREAKDOWN[0]], bg=BLUE, height=28)
for ri, row in enumerate(SCORE_BREAKDOWN[1:], 18):
    ws3.row_dimensions[ri].height = 22
    name_val = row[0]
    eng_t, eng_e, sess_v, bounce_v, total, tier_v = row[1:]
    for ci, v in enumerate(row, 1):
        c = ws3.cell(row=ri, column=ci, value=v)
        c.alignment = center() if ci > 1 else left()
        c.border = thin_border()
        if ci == 1:
            c.font = Font(bold=True, color=BLACK, size=10, name="Montserrat")
            c.fill = fill(WHITE)
        elif ci == 6:  # Total score
            c.fill = score_fill(total)
            c.font = Font(bold=True, color=score_font_color(total), size=13, name="Montserrat")
        elif ci == 7:  # Tier
            tier_clean = tier_v.replace(" ★", "")
            c.fill = tier_fill(tier_clean)
            c.font = tier_font(tier_clean)
        else:
            c.fill = fill(WHITE)
            c.font = Font(color=BLACK, size=11, name="Montserrat")

# Add chart to sheet 3
chart3 = BarChart()
chart3.type = "bar"
chart3.barDir = "bar"
chart3.title = "UAQ Score Ranking"
chart3.style = 10
chart3.y_axis.title = "Ad Group"
chart3.x_axis.title = "Score (0–100)"
chart3.height = 12
chart3.width  = 20

data_ref = Reference(ws3, min_col=6, max_col=6, min_row=17, max_row=26)
cats_ref = Reference(ws3, min_col=1, max_col=1, min_row=18, max_row=26)
chart3.add_data(data_ref, titles_from_data=True)
chart3.set_categories(cats_ref)
ws3.add_chart(chart3, "A28")

# Col widths
w3 = [28, 14, 14, 14, 14, 14, 14]
for i, w in enumerate(w3, 1):
    set_col_width(ws3, i, w)

# ──────────────────────────────────────────────────────────────
# SHEET 4: MISSING METRICS TRACKER
# ──────────────────────────────────────────────────────────────
ws4 = wb.create_sheet("🔲 Missing Metrics")
ws4.sheet_view.showGridLines = False

ws4.merge_cells("A1:E1")
c = ws4["A1"]
c.value = "MISSING METRICS — Cần bổ sung để hoàn thiện UAQ Framework"
c.fill = fill(BLUE_D)
c.font = font(bold=True, color=WHITE, size=13)
c.alignment = center()
ws4.row_dimensions[1].height = 28

ws4.merge_cells("A2:E2")
c = ws4["A2"]
c.value = "Check [ ] khi metric đã được set up. Ưu tiên P0 trước."
c.fill = fill(BLUE_L)
c.font = Font(color=BLUE_D, size=10, name="Montserrat")
c.alignment = left()
ws4.row_dimensions[2].height = 20

header_row(ws4, 3, ["Priority", "Metric", "Why Needed", "Data Source", "Status"], bg=BLUE, height=26)

pri_colors = {"🔴 P0": (RED_L, RED), "🟡 P1": (YELLOW_L, "B38000"), "🔵 P2": (BLUE_L, BLUE)}

for ri, row in enumerate(MISSING[1:], 4):
    pri, metric, why, src, status = row
    ws4.row_dimensions[ri].height = 32
    bg_c, fc_c = pri_colors.get(pri, (GREY_L, GREY_D))

    # Priority
    c = ws4.cell(row=ri, column=1, value=pri)
    c.fill = fill(bg_c)
    c.font = Font(bold=True, color=fc_c, size=10, name="Montserrat")
    c.alignment = center()
    c.border = thin_border()

    # Metric
    c = ws4.cell(row=ri, column=2, value=metric)
    c.fill = fill(bg_c)
    c.font = Font(bold=True, color=BLACK, size=10, name="Montserrat")
    c.alignment = left()
    c.border = thin_border()

    # Why
    c = ws4.cell(row=ri, column=3, value=why)
    c.fill = fill(WHITE)
    c.font = Font(color=BLACK, size=9, name="Montserrat")
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    c.border = thin_border()

    # Source
    c = ws4.cell(row=ri, column=4, value=src)
    c.fill = fill(WHITE)
    c.font = Font(color=BLUE, size=9, name="Montserrat")
    c.alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
    c.border = thin_border()

    # Status checkbox look
    c = ws4.cell(row=ri, column=5, value="☐  " + status)
    c.fill = fill(RED_L)
    c.font = Font(color=RED, bold=True, size=10, name="Montserrat")
    c.alignment = center()
    c.border = thin_border()

w4 = [12, 28, 38, 35, 14]
for i, w in enumerate(w4, 1):
    set_col_width(ws4, i, w)

# ──────────────────────────────────────────────────────────────
# SHEET 5: PIVOT SUMMARY
# ──────────────────────────────────────────────────────────────
ws5 = wb.create_sheet("📈 Pivot Summary")
ws5.sheet_view.showGridLines = False

ws5.merge_cells("A1:H1")
c = ws5["A1"]
c.value = "PIVOT SUMMARY — UAQ Framework | Mazii JP Android"
c.fill = fill(BLUE_D)
c.font = font(bold=True, color=WHITE, size=13)
c.alignment = center()
ws5.row_dimensions[1].height = 28

# By Tier
ws5.merge_cells("A3:H3")
ws5["A3"].value = "SUMMARY BY TIER"
ws5["A3"].fill = fill(GREY_D)
ws5["A3"].font = font(bold=True, color=WHITE, size=11)
ws5["A3"].alignment = center()
ws5.row_dimensions[3].height = 22

by_tier_h = ["Tier", "# Ad Groups", "Total Active Users", "Avg Eng Time (s)", "Avg Events/Sess", "Avg Sessions/User", "Avg Bounce %", "Avg UAQ Score"]
header_row(ws5, 4, by_tier_h, bg=BLUE, height=24)

tier_rows_data = {
    "TOP":  [g for g in DATA if g[10] == "TOP" and g[9] is not None],
    "GOOD": [g for g in DATA if g[10] == "GOOD"],
    "LOW":  [g for g in DATA if g[10] == "LOW"],
}

def avg(lst, idx):
    return round(sum(x[idx] for x in lst) / len(lst), 1) if lst else 0

for ri, (tier_n, grps) in enumerate(tier_rows_data.items(), 5):
    ws5.row_dimensions[ri].height = 22
    vals = [
        tier_n,
        len(grps),
        sum(g[1] for g in grps),
        avg(grps, 2),
        avg(grps, 4),
        avg(grps, 5),
        avg(grps, 8),
        avg(grps, 9),
    ]
    for ci, v in enumerate(vals, 1):
        c = ws5.cell(row=ri, column=ci, value=v)
        c.border = thin_border()
        c.alignment = center()
        if ci == 1:
            c.fill = tier_fill(tier_n)
            c.font = tier_font(tier_n)
        else:
            c.fill = fill(WHITE)
            c.font = Font(color=BLACK, size=10, name="Montserrat")
    ws5.cell(row=ri, column=3).number_format = "#,##0"

# Acquisition vs Retargeting
ws5.row_dimensions[9].height = 10
ws5.merge_cells("A10:H10")
ws5["A10"].value = "ACQUISITION vs RETARGETING"
ws5["A10"].fill = fill(GREY_D)
ws5["A10"].font = font(bold=True, color=WHITE, size=11)
ws5["A10"].alignment = center()
ws5.row_dimensions[10].height = 22

acq_h = ["Type", "# Ad Groups", "Total Users", "Avg Eng Time (s)", "Avg Events/Sess", "Avg Sessions/User", "Avg Bounce %", "Avg UAQ Score"]
header_row(ws5, 11, acq_h, bg=BLUE, height=24)

acq_grps = [g for g in DATA if g[6] > 0 and g[9] is not None]  # First opens > 0 = acquisition
ret_grps = [g for g in DATA if g[6] == 0 and g[9] is not None] # First opens = 0 = retargeting

for ri, (label, grps) in enumerate([("Acquisition", acq_grps), ("Retargeting", ret_grps)], 12):
    ws5.row_dimensions[ri].height = 22
    vals = [label, len(grps), sum(g[1] for g in grps), avg(grps,2), avg(grps,4), avg(grps,5), avg(grps,8), avg(grps,9)]
    for ci, v in enumerate(vals, 1):
        c = ws5.cell(row=ri, column=ci, value=v)
        c.border = thin_border()
        c.alignment = center()
        c.font = Font(color=BLACK, size=10, name="Montserrat")
        c.fill = fill(BLUE_L if label == "Acquisition" else PURPLE_L)
    ws5.cell(row=ri, column=3).number_format = "#,##0"

# New user heavy vs returning
ws5.row_dimensions[15].height = 10
ws5.merge_cells("A16:H16")
ws5["A16"].value = "NEW USER HEAVY (>50% First Opens) vs RETURNING USER"
ws5["A16"].fill = fill(GREY_D)
ws5["A16"].font = font(bold=True, color=WHITE, size=11)
ws5["A16"].alignment = center()
ws5.row_dimensions[16].height = 22

header_row(ws5, 17, acq_h, bg=BLUE, height=24)
nu_heavy = [g for g in DATA if g[7] > 50 and g[9] is not None]
nu_return = [g for g in DATA if g[7] <= 50 and g[9] is not None]

for ri, (label, grps) in enumerate([("New User Heavy (>50%)", nu_heavy), ("Returning User (≤50%)", nu_return)], 18):
    ws5.row_dimensions[ri].height = 22
    vals = [label, len(grps), sum(g[1] for g in grps), avg(grps,2), avg(grps,4), avg(grps,5), avg(grps,8), avg(grps,9)]
    for ci, v in enumerate(vals, 1):
        c = ws5.cell(row=ri, column=ci, value=v)
        c.border = thin_border()
        c.alignment = center()
        c.font = Font(color=BLACK, size=10, name="Montserrat")
        c.fill = fill(GREEN_L if "Returning" in label else YELLOW_L)
    ws5.cell(row=ri, column=3).number_format = "#,##0"

w5 = [26, 14, 16, 16, 16, 18, 14, 16]
for i, w in enumerate(w5, 1):
    set_col_width(ws5, i, w)

# ──────────────────────────────────────────────────────────────
# Freeze panes & sheet order
# ──────────────────────────────────────────────────────────────
for ws in [ws1, ws2, ws3, ws4, ws5]:
    ws.freeze_panes = "A4"

ws1.freeze_panes = "A17"
ws2.freeze_panes = "A3"
ws3.freeze_panes = "A18"
ws4.freeze_panes = "A4"
ws5.freeze_panes = "A5"

# ──────────────────────────────────────────────────────────────
# SAVE
# ──────────────────────────────────────────────────────────────
wb.save(OUT)
print(f"✅ Excel saved: {OUT}")
print(f"   Sheets: {[ws.title for ws in wb.worksheets]}")
