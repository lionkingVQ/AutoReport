"""
Create offer-test-tracker_T5-2026.xlsx
Sheet 1: Pricing Calculator (dynamic input cells with formulas)
Sheet 2: Weekly Tracker (team fills weekly)
"""

import openpyxl
from openpyxl.styles import (
    PatternFill, Font, Alignment, Border, Side, numbers
)
from openpyxl.utils import get_column_letter
from openpyxl.styles.numbers import FORMAT_PERCENTAGE_00
import os

OUTPUT_PATH = "Reports/Business/offer-test-tracker_T5-2026.xlsx"

# Colors
YELLOW_INPUT = "FFFF00"      # input cells
BLUE_HEADER = "1F4E79"       # dark blue header
LIGHT_BLUE = "BDD7EE"        # light blue subheader
GREEN_FORMULA = "E2EFDA"     # formula result cells
ORANGE_WARN = "FCE4D6"       # warning/guardrail
WHITE = "FFFFFF"
GRAY_LIGHT = "F2F2F2"

def thin_border():
    thin = Side(style="thin", color="CCCCCC")
    return Border(left=thin, right=thin, top=thin, bottom=thin)

def header_font(white=True):
    return Font(bold=True, color="FFFFFF" if white else "000000", size=10)

def make_header_fill(hex_color):
    return PatternFill(fill_type="solid", fgColor=hex_color)

def input_fill():
    return PatternFill(fill_type="solid", fgColor=YELLOW_INPUT)

def formula_fill():
    return PatternFill(fill_type="solid", fgColor=GREEN_FORMULA)

def set_col_width(ws, col_letter, width):
    ws.column_dimensions[col_letter].width = width

def merge_header(ws, cell_range, value, bg_color=BLUE_HEADER, text_color="FFFFFF", bold=True):
    ws.merge_cells(cell_range)
    top_left = ws[cell_range.split(":")[0]]
    top_left.value = value
    top_left.font = Font(bold=bold, color=text_color, size=11)
    top_left.fill = PatternFill(fill_type="solid", fgColor=bg_color)
    top_left.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def create_pricing_calculator(wb):
    ws = wb.create_sheet("Pricing Calculator")
    ws.sheet_view.showGridLines = True

    # Title
    merge_header(ws, "A1:J1", "PRICING CALCULATOR — Introductory Offer Config 5", BLUE_HEADER)
    ws.row_dimensions[1].height = 28

    # Subtitle note
    ws["A2"] = "Ô màu vàng = nhập tay  |  Ô màu xanh = tự tính  |  Config 5: Annual sub + Pay Upfront 3T intro"
    ws["A2"].font = Font(italic=True, size=9, color="595959")
    ws.merge_cells("A2:J2")
    ws.row_dimensions[2].height = 16

    # ---- SECTION 1: Input parameters ----
    merge_header(ws, "A4:J4", "PHẦN 1 — INPUT (nhập giá thực tế per market)", LIGHT_BLUE, "1F4E79")
    ws.row_dimensions[4].height = 20

    headers_in = ["Market", "Lifetime Price", "Monthly Full Price", "Annual Full Price", "Discount Intro %"]
    col_letters_in = ["A", "B", "C", "D", "E"]
    for i, (h, c) in enumerate(zip(headers_in, col_letters_in)):
        cell = ws[f"{c}5"]
        cell.value = h
        cell.font = Font(bold=True, size=9)
        cell.fill = make_header_fill("2F75B6")
        cell.font = Font(bold=True, color="FFFFFF", size=9)
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = thin_border()
    ws.row_dimensions[5].height = 28

    markets = [
        ("JP (¥)", 5300, 1699, 2700, 0.40),
        ("TW (TW$)", 1200, 150, 560, 0.40),
        ("VN (₫)", 699000, 69000, 419000, 0.40),
        ("ID (Rp)", "", "", "", 0.40),
        ("US ($)", "", "", "", 0.40),
    ]
    market_rows = list(range(6, 6 + len(markets)))

    for r, (mkt, lt, mo, an, disc) in zip(market_rows, markets):
        ws[f"A{r}"] = mkt
        ws[f"A{r}"].font = Font(bold=True, size=9)
        ws[f"A{r}"].alignment = Alignment(horizontal="center")

        for col, val in [("B", lt), ("C", mo), ("D", an)]:
            cell = ws[f"{col}{r}"]
            cell.value = val if val != "" else None
            cell.fill = input_fill()
            cell.alignment = Alignment(horizontal="right")
            cell.border = thin_border()
            cell.number_format = "#,##0"

        cell_disc = ws[f"E{r}"]
        cell_disc.value = disc
        cell_disc.fill = input_fill()
        cell_disc.alignment = Alignment(horizontal="center")
        cell_disc.border = thin_border()
        cell_disc.number_format = "0%"

        ws[f"A{r}"].border = thin_border()
        ws.row_dimensions[r].height = 18

    # ---- SECTION 2: Calculated outputs ----
    merge_header(ws, "A12:J12", "PHẦN 2 — OUTPUT (tự động tính từ input trên)", LIGHT_BLUE, "1F4E79")
    ws.row_dimensions[12].height = 20

    out_headers = [
        "Market", "Intro 3T Price\n(Monthly×3×(1-disc%))",
        "Original 3T Price\n(Monthly×3)",
        "Year 1 Total\n(Intro + Annual)",
        "Year 2 Cumulative\n(+Annual Year 2)",
        "Lifetime Price\n(reference)",
        "Year 1 vs Lifetime",
        "Year 2 vs Lifetime",
        "LTV break-even",
        "ARPPU gap Year 1"
    ]
    out_cols = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]

    for h, c in zip(out_headers, out_cols):
        cell = ws[f"{c}13"]
        cell.value = h
        cell.font = Font(bold=True, color="FFFFFF", size=8)
        cell.fill = make_header_fill("2E75B6")
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border()
    ws.row_dimensions[13].height = 40

    # Output rows — formulas reference input section (rows 6-10)
    out_rows = list(range(14, 14 + len(markets)))
    for r_out, r_in in zip(out_rows, market_rows):
        # A: Market label (copy from input)
        ws[f"A{r_out}"] = f"=A{r_in}"
        ws[f"A{r_out}"].font = Font(bold=True, size=9)
        ws[f"A{r_out}"].alignment = Alignment(horizontal="center")

        # B: Intro 3T = C_in × 3 × (1 - E_in)
        ws[f"B{r_out}"] = f"=IF(C{r_in}=\"\",\"\",C{r_in}*3*(1-E{r_in}))"
        ws[f"B{r_out}"].number_format = "#,##0"

        # C: Original 3T = C_in × 3
        ws[f"C{r_out}"] = f"=IF(C{r_in}=\"\",\"\",C{r_in}*3)"
        ws[f"C{r_out}"].number_format = "#,##0"

        # D: Year 1 total = Intro 3T + Annual
        ws[f"D{r_out}"] = f"=IF(B{r_out}=\"\",\"\",B{r_out}+D{r_in})"
        ws[f"D{r_out}"].number_format = "#,##0"

        # E: Year 2 cumulative = Year 1 + Annual
        ws[f"E{r_out}"] = f"=IF(D{r_out}=\"\",\"\",D{r_out}+D{r_in})"
        ws[f"E{r_out}"].number_format = "#,##0"

        # F: Lifetime (reference from input)
        ws[f"F{r_out}"] = f"=IF(B{r_in}=\"\",\"\",B{r_in})"
        ws[f"F{r_out}"].number_format = "#,##0"

        # G: Year 1 vs Lifetime = (Year1 - Lifetime) / Lifetime
        ws[f"G{r_out}"] = f'=IF(OR(D{r_out}="",F{r_out}=""),"",(D{r_out}-F{r_out})/F{r_out})'
        ws[f"G{r_out}"].number_format = "+0.0%;-0.0%;0.0%"

        # H: Year 2 vs Lifetime
        ws[f"H{r_out}"] = f'=IF(OR(E{r_out}="",F{r_out}=""),"",(E{r_out}-F{r_out})/F{r_out})'
        ws[f"H{r_out}"].number_format = "+0.0%;-0.0%;0.0%"

        # I: Break-even note (text)
        ws[f"I{r_out}"] = f'=IF(G{r_out}="","",IF(G{r_out}>=0,"Year 1","Year 2+"))'

        # J: ARPPU gap Year 1 (vs Lifetime)
        ws[f"J{r_out}"] = f'=IF(OR(D{r_out}="",F{r_out}=""),"",(D{r_out}-F{r_out}))'
        ws[f"J{r_out}"].number_format = "+#,##0;-#,##0;0"

        for col in out_cols:
            cell = ws[f"{col}{r_out}"]
            cell.fill = formula_fill()
            cell.border = thin_border()
            cell.alignment = Alignment(horizontal="right")
        ws[f"A{r_out}"].alignment = Alignment(horizontal="center")
        ws[f"I{r_out}"].alignment = Alignment(horizontal="center")
        ws.row_dimensions[r_out].height = 18

    # ---- SECTION 3: Revenue neutrality ----
    merge_header(ws, "A21:J21", "PHẦN 3 — REVENUE NEUTRALITY (ARPPU giảm X% → đơn phải tăng bao nhiêu?)", LIGHT_BLUE, "1F4E79")
    ws.row_dimensions[21].height = 20

    ws["A22"] = "ARPPU giảm %"
    ws["B22"] = "Đơn phải tăng tối thiểu %"
    ws["C22"] = "Formula: 1/(1-X%)-1"
    for c in ["A", "B", "C"]:
        ws[f"{c}22"].font = Font(bold=True, size=9)
        ws[f"{c}22"].fill = make_header_fill("2E75B6")
        ws[f"{c}22"].font = Font(bold=True, color="FFFFFF", size=9)
        ws[f"{c}22"].alignment = Alignment(horizontal="center")
        ws[f"{c}22"].border = thin_border()

    neutrality_data = [0.10, 0.20, 0.25, 0.30, 0.40]
    for i, pct in enumerate(neutrality_data):
        r = 23 + i
        ws[f"A{r}"] = pct
        ws[f"A{r}"].number_format = "0%"
        ws[f"A{r}"].fill = input_fill()
        ws[f"B{r}"] = f"=1/(1-A{r})-1"
        ws[f"B{r}"].number_format = "0.0%"
        ws[f"B{r}"].fill = formula_fill()
        ws[f"C{r}"] = f"=TEXT(B{r},\"0.0%\")&\" uplift required\""
        ws[f"C{r}"].fill = formula_fill()
        for c in ["A", "B", "C"]:
            ws[f"{c}{r}"].border = thin_border()
            ws[f"{c}{r}"].alignment = Alignment(horizontal="center")
        ws.row_dimensions[r].height = 16

    # Column widths
    widths = {"A": 14, "B": 20, "C": 20, "D": 18, "E": 20, "F": 16, "G": 16, "H": 16, "I": 14, "J": 16}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w

    # Legend
    r_leg = 30
    ws[f"A{r_leg}"] = "LEGEND:"
    ws[f"A{r_leg}"].font = Font(bold=True, size=9)
    ws[f"B{r_leg}"] = "Ô màu vàng"
    ws[f"B{r_leg}"].fill = input_fill()
    ws[f"B{r_leg}"].border = thin_border()
    ws[f"C{r_leg}"] = "→ Nhập tay (input)"
    ws[f"D{r_leg}"] = "Ô màu xanh nhạt"
    ws[f"D{r_leg}"].fill = formula_fill()
    ws[f"D{r_leg}"].border = thin_border()
    ws[f"E{r_leg}"] = "→ Tự tính (formula)"
    ws.row_dimensions[r_leg].height = 16


def create_weekly_tracker(wb):
    ws = wb.create_sheet("Weekly Tracker")

    # Title
    merge_header(ws, "A1:L1", "WEEKLY TRACKER — Introductory Offer Test T5/2026 (JP + TW)", BLUE_HEADER)
    ws.row_dimensions[1].height = 28

    ws["A2"] = "Điền mỗi tuần từ BM daily data  |  Guardrail: Lifetime giảm >10% PoP → escalate ngay  |  Highlight đỏ nếu vượt guardrail"
    ws["A2"].font = Font(italic=True, size=9, color="595959")
    ws.merge_cells("A2:L2")

    # ---- JP Section ----
    merge_header(ws, "A4:L4", "MARKET: JP (Android + iOS)", "2E75B6")
    ws.row_dimensions[4].height = 20

    tracker_headers = [
        "Week\n(Start Date)", "Platform",
        "Lifetime\nOrders",
        "Lifetime\nOrders (prev wk)",
        "Lifetime PoP %",
        "Annual Sub\nNew Orders",
        "Annual Sub\nRenewal Orders",
        "IAP Revenue\nTotal",
        "ARPPU\n(IAP Rev / Orders)",
        "paywall_shown\n(GA4)",
        "Sub CR %\n(Sub orders / paywall_shown)",
        "Notes"
    ]
    col_letters = [get_column_letter(i) for i in range(1, len(tracker_headers) + 1)]

    for i, (h, c) in enumerate(zip(tracker_headers, col_letters)):
        cell = ws[f"{c}5"]
        cell.value = h
        cell.font = Font(bold=True, color="FFFFFF", size=8)
        cell.fill = make_header_fill("2F75B6")
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border()
    ws.row_dimensions[5].height = 42

    # JP data rows (weeks 1-8)
    jp_start_row = 6
    for i in range(8):
        r = jp_start_row + i
        ws[f"A{r}"] = f"Week {i+1}"
        ws[f"B{r}"].value = "iOS + Adr"

        # C, F, G, H, J: input yellow
        for col in ["C", "F", "G", "H", "J"]:
            ws[f"{col}{r}"].fill = input_fill()
            ws[f"{col}{r}"].alignment = Alignment(horizontal="right")
            ws[f"{col}{r}"].number_format = "#,##0"

        # D: prev week (manual or formula from above row C)
        ws[f"D{r}"].fill = input_fill()
        ws[f"D{r}"].alignment = Alignment(horizontal="right")
        ws[f"D{r}"].number_format = "#,##0"
        if i > 0:
            ws[f"D{r}"] = f"=C{r-1}"
            ws[f"D{r}"].fill = formula_fill()

        # E: PoP % = (C - D) / D
        ws[f"E{r}"] = f'=IF(OR(C{r}="",D{r}="",D{r}=0),"",(C{r}-D{r})/D{r})'
        ws[f"E{r}"].number_format = "+0.0%;-0.0%;0.0%"
        ws[f"E{r}"].fill = formula_fill()

        # I: ARPPU = H / (C + F + G)
        ws[f"I{r}"] = f'=IF(OR(H{r}="",C{r}=""),"",H{r}/(C{r}+IF(F{r}="",0,F{r})+IF(G{r}="",0,G{r})))'
        ws[f"I{r}"].number_format = "#,##0"
        ws[f"I{r}"].fill = formula_fill()

        # K: Sub CR = F / J
        ws[f"K{r}"] = f'=IF(OR(F{r}="",J{r}="",J{r}=0),"",F{r}/J{r})'
        ws[f"K{r}"].number_format = "0.00%"
        ws[f"K{r}"].fill = formula_fill()

        # L: notes
        ws[f"L{r}"].fill = PatternFill(fill_type="solid", fgColor=GRAY_LIGHT)

        for c in col_letters:
            ws[f"{c}{r}"].border = thin_border()
            if not ws[f"{c}{r}"].alignment.horizontal:
                ws[f"{c}{r}"].alignment = Alignment(horizontal="center")
        ws[f"A{r}"].alignment = Alignment(horizontal="center")
        ws.row_dimensions[r].height = 18

    # ---- TW Section ----
    tw_header_row = jp_start_row + 8 + 1
    merge_header(ws, f"A{tw_header_row}:L{tw_header_row}", "MARKET: TW (Android + iOS)", "2E75B6")
    ws.row_dimensions[tw_header_row].height = 20

    tw_col_header_row = tw_header_row + 1
    for i, (h, c) in enumerate(zip(tracker_headers, col_letters)):
        cell = ws[f"{c}{tw_col_header_row}"]
        cell.value = h
        cell.font = Font(bold=True, color="FFFFFF", size=8)
        cell.fill = make_header_fill("2F75B6")
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = thin_border()
    ws.row_dimensions[tw_col_header_row].height = 42

    tw_start_row = tw_col_header_row + 1
    for i in range(8):
        r = tw_start_row + i
        ws[f"A{r}"] = f"Week {i+1}"
        ws[f"B{r}"].value = "iOS + Adr"

        for col in ["C", "F", "G", "H", "J"]:
            ws[f"{col}{r}"].fill = input_fill()
            ws[f"{col}{r}"].alignment = Alignment(horizontal="right")
            ws[f"{col}{r}"].number_format = "#,##0"

        ws[f"D{r}"].fill = input_fill()
        ws[f"D{r}"].alignment = Alignment(horizontal="right")
        ws[f"D{r}"].number_format = "#,##0"
        if i > 0:
            ws[f"D{r}"] = f"=C{r-1}"
            ws[f"D{r}"].fill = formula_fill()

        ws[f"E{r}"] = f'=IF(OR(C{r}="",D{r}="",D{r}=0),"",(C{r}-D{r})/D{r})'
        ws[f"E{r}"].number_format = "+0.0%;-0.0%;0.0%"
        ws[f"E{r}"].fill = formula_fill()

        ws[f"I{r}"] = f'=IF(OR(H{r}="",C{r}=""),"",H{r}/(C{r}+IF(F{r}="",0,F{r})+IF(G{r}="",0,G{r})))'
        ws[f"I{r}"].number_format = "#,##0"
        ws[f"I{r}"].fill = formula_fill()

        ws[f"K{r}"] = f'=IF(OR(F{r}="",J{r}="",J{r}=0),"",F{r}/J{r})'
        ws[f"K{r}"].number_format = "0.00%"
        ws[f"K{r}"].fill = formula_fill()

        ws[f"L{r}"].fill = PatternFill(fill_type="solid", fgColor=GRAY_LIGHT)

        for c in col_letters:
            ws[f"{c}{r}"].border = thin_border()
        ws[f"A{r}"].alignment = Alignment(horizontal="center")
        ws.row_dimensions[r].height = 18

    # ---- Guardrail summary section ----
    guard_row = tw_start_row + 8 + 1
    merge_header(ws, f"A{guard_row}:L{guard_row}", "GUARDRAIL CHECKLIST (kiểm tra mỗi tuần)", ORANGE_WARN, "7B2C00")
    ws.row_dimensions[guard_row].height = 20

    guardrails = [
        ("JP Lifetime orders PoP", ">-10%", "Nếu giảm >10% → pause intro offer, analyze"),
        ("TW Lifetime orders PoP", ">-10%", "Nếu giảm >10% → pause intro offer, analyze"),
        ("IAP Revenue tổng JP PoP", ">-5%", "Nếu giảm >5% → escalate"),
        ("Support tickets surprise charge JP+TW", "<5/tuần", "Nếu >5 → update micro-copy ngay"),
        ("Sub orders uptake sau 4 tuần", ">+5% vs baseline", "Nếu <5% tăng → review discount (thử -50%)"),
        ("Cancel rate trước Day 91", "<50% intro cohort", "Nếu >50% → pause, analyze onboarding"),
    ]
    g_headers = ["Metric", "Threshold", "Action nếu vi phạm"]
    for i, h in enumerate(g_headers):
        c = col_letters[i]
        cell = ws[f"{c}{guard_row+1}"]
        cell.value = h
        cell.font = Font(bold=True, size=9)
        cell.fill = make_header_fill("C65911")
        cell.font = Font(bold=True, color="FFFFFF", size=9)
        cell.alignment = Alignment(horizontal="center")
        cell.border = thin_border()
    ws.merge_cells(f"C{guard_row+1}:{col_letters[-1]}{guard_row+1}")

    for i, (metric, threshold, action) in enumerate(guardrails):
        r = guard_row + 2 + i
        ws[f"A{r}"] = metric
        ws[f"B{r}"] = threshold
        ws[f"C{r}"] = action
        ws.merge_cells(f"C{r}:{col_letters[-1]}{r}")
        for c in ["A", "B", "C"]:
            ws[f"{c}{r}"].border = thin_border()
            ws[f"{c}{r}"].alignment = Alignment(wrap_text=True)
            ws[f"{c}{r}"].fill = PatternFill(fill_type="solid", fgColor=ORANGE_WARN)
        ws.row_dimensions[r].height = 16

    # Column widths for tracker
    tracker_widths = {
        "A": 12, "B": 12, "C": 12, "D": 12, "E": 12,
        "F": 14, "G": 14, "H": 16, "I": 14, "J": 14,
        "K": 12, "L": 24
    }
    for col, w in tracker_widths.items():
        ws.column_dimensions[col].width = w


def main():
    # Ensure output directory exists
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    wb = openpyxl.Workbook()
    # Remove default sheet
    default_sheet = wb.active
    wb.remove(default_sheet)

    create_pricing_calculator(wb)
    create_weekly_tracker(wb)

    # Sheet tab colors
    wb["Pricing Calculator"].sheet_properties.tabColor = "2E75B6"
    wb["Weekly Tracker"].sheet_properties.tabColor = "538135"

    wb.save(OUTPUT_PATH)
    print(f"Created: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
