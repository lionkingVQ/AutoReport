"""Build Content Direction workbook (single .xlsx) from 5 source CSVs.

Output: Reports/Social/global_social_inapp_20260424_content-direction_2026-05_2026-07.xlsx
Sheets: README | Overview | Personas Framework | Templates Library | Cross-Persona Interactions | QC Rules
"""

import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.worksheet import Worksheet

CSV_DIR = Path("Reports/Social/global_social_inapp_20260424_content-direction_2026-05_2026-07")
OUT_PATH = Path("Reports/Social/global_social_inapp_20260424_content-direction_2026-05_2026-07.xlsx")

# ---------- Styles ----------
HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
HEADER_FONT = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
TITLE_FONT = Font(name="Calibri", size=18, bold=True, color="1F4E79")
SUBTITLE_FONT = Font(name="Calibri", size=11, italic=True, color="595959")
SECTION_FONT = Font(name="Calibri", size=13, bold=True, color="1F4E79")
META_KEY_FONT = Font(name="Calibri", size=10, bold=True)
BOLD = Font(name="Calibri", size=10, bold=True)
ITALIC = Font(name="Calibri", size=10, italic=True, color="595959")

BORDER_SIDE = Side(border_style="thin", color="BFBFBF")
BORDER = Border(left=BORDER_SIDE, right=BORDER_SIDE, top=BORDER_SIDE, bottom=BORDER_SIDE)
LEFT_WRAP = Alignment(horizontal="left", vertical="top", wrap_text=True)
CENTER_WRAP = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT_CENTER = Alignment(horizontal="left", vertical="center", wrap_text=True)

ARCHETYPE_COLORS = {
    "Sang Nhật làm việc": "FCE4D6",
    "Du học Nhật": "DDEBF7",
    "Đoàn tụ/đời sống": "FFF2CC",
    "Công việc tại VN": "E2EFDA",
    "Chuyên nghiệp N1 (Buddy)": "EDEDED",
    "Chuyên nghiệp N1 (Buddy niche)": "EDEDED",
    "Hobby/passion": "F8CBAD",
}

PILLAR_COLORS = {
    "JLPT Pre": "DDEBF7",
    "Life in JP": "E2EFDA",
    "Motivation": "FCE4D6",
    "Off-topic": "E4DFEC",
}

PRIORITY_COLORS = {
    "P0": "F4CCCC",
    "P1": "FFF2CC",
}

CATEGORY_COLORS = {
    "Variety": "DDEBF7",
    "Authenticity": "FFF2CC",
    "Safety": "F4CCCC",
    "Brand": "E2EFDA",
    "Workflow": "EDEDED",
}

OVERVIEW_SECTION_COLORS = {
    "META": "DDEBF7",
    "GOAL": "FFF2CC",
    "VOLUME": "E2EFDA",
    "FORMAT MIX": "F4B084",
    "PHASE 1 - CAMPAIGN TEASING": "FCE4D6",
    "PHASE 2 - CAMPAIGN BOOMING": "C6E0B4",
    "PHASE 3 - CAMPAIGN SUSTAIN": "FFE699",
    "PHASE 4 - PRE-EXAM INTENSIVE": "F4B084",
    "PHASE 5 - PRE-EXAM FINAL": "E4DFEC",
    "PILLAR": "FCE4D6",
    "POSTING TIME": "EDEDED",
    "ENGAGEMENT": "DDEBF7",
    "KPI": "C6E0B4",
    "RISK MITIGATION": "F4CCCC",
    "WORKFLOW": "EDEDED",
    "NEXT STEP": "FFF2CC",
}


def read_csv(filename: str) -> list[list[str]]:
    """Read CSV with BOM handling."""
    with open(CSV_DIR / filename, encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))


def style_header(ws: Worksheet, row: int, n_cols: int, height: int = 32) -> None:
    for c in range(1, n_cols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = CENTER_WRAP
        cell.border = BORDER
    ws.row_dimensions[row].height = height


def write_title_block(ws: Worksheet, title: str, subtitle: str, n_cols: int) -> int:
    """Write title row 1 + subtitle row 2. Returns next free row (4)."""
    ws.cell(row=1, column=1, value=title).font = TITLE_FONT
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=n_cols)
    ws.cell(row=2, column=1, value=subtitle).font = SUBTITLE_FONT
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=n_cols)
    ws.row_dimensions[1].height = 28
    ws.row_dimensions[2].height = 22
    return 4


def set_widths(ws: Worksheet, widths: dict[int, int]) -> None:
    for col, w in widths.items():
        ws.column_dimensions[get_column_letter(col)].width = w


# ---------- Sheet builders ----------

def build_readme(ws: Worksheet) -> None:
    ws.title = "README"
    ws.cell(row=1, column=1, value="Content Direction — Seeding Cộng đồng In-app Mazii").font = TITLE_FONT
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=6)
    ws.cell(row=2, column=1, value="20 account clone × 720 posts × 12 tuần (T5-T7/2026) — định hướng community + giải cold start").font = SUBTITLE_FONT
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=6)
    ws.row_dimensions[1].height = 30
    ws.row_dimensions[2].height = 22

    # Metadata
    meta = [
        ("Report Date", "24/04/2026"),
        ("Campaign", "Người trong cộng đồng — JLPT T7/2026"),
        ("Scope", "Narrow JLPT T7/2026 — VN-centric — 12 tuần T5-T7/2026"),
        ("Volume", "60 posts/tuần × 12 tuần = ~720 posts | ~1.500-2.000 comments | ~3.600-5.760 likes"),
        ("Phân tích bởi", "Researcher (Claude)"),
        ("Yêu cầu bởi", "Campaign Holder - AnhBTN"),
        ("Linked persona file", "Reports/Research/global_research_personas_20260424_japanese-learners_20-personas.xlsx"),
    ]
    for idx, (k, v) in enumerate(meta):
        r = 4 + idx
        kc = ws.cell(row=r, column=1, value=k)
        kc.font = META_KEY_FONT
        kc.fill = PatternFill("solid", fgColor="DDEBF7")
        kc.alignment = LEFT_CENTER
        kc.border = BORDER
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)
        vc = ws.cell(row=r, column=2, value=v)
        vc.alignment = LEFT_CENTER
        vc.border = BORDER
        ws.row_dimensions[r].height = 22

    # Sheet index
    ws.cell(row=12, column=1, value="Cấu trúc workbook").font = SECTION_FONT
    ws.row_dimensions[12].height = 24

    sheets_idx = [
        ("Overview", "Master strategy: goal, volume, 5 phases, pillar mix, posting time, KPI, workflow PIC."),
        ("Personas Framework", "20 personas × 17 columns: posts/tuần, format mix, tone keywords, writing style, topic %, post time, signature phrases."),
        ("Templates Library", "30 templates (T01-T30): title formula, body structure, CTA, hashtag, 1 example post hoàn chỉnh, best_for_personas, best_for_phase."),
        ("Cross-Persona Interactions", "12 interaction patterns (I01-I12): trigger persona → response persona, example flow đầy đủ, frequency, purpose."),
        ("QC Rules", "20 quality control rules (R01-R20): 5 categories (Variety/Authenticity/Safety/Brand/Workflow), priority P0/P1."),
    ]
    for idx, (sheet, desc) in enumerate(sheets_idx):
        r = 14 + idx
        c1 = ws.cell(row=r, column=1, value=sheet)
        c1.font = BOLD
        c1.fill = PatternFill("solid", fgColor="F2F2F2")
        c1.alignment = LEFT_CENTER
        c1.border = BORDER
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)
        c2 = ws.cell(row=r, column=2, value=desc)
        c2.alignment = LEFT_WRAP
        c2.border = BORDER
        ws.row_dimensions[r].height = 38

    # Color legend
    legend_row = 21
    ws.cell(row=legend_row, column=1, value="Color coding").font = SECTION_FONT
    ws.row_dimensions[legend_row].height = 24

    sub_y = legend_row + 1
    ws.cell(row=sub_y, column=1, value="Personas — theo Archetype:").font = ITALIC
    ws.merge_cells(start_row=sub_y, start_column=1, end_row=sub_y, end_column=6)

    arche_row = sub_y + 1
    col_cursor = 1
    for arche, color in ARCHETYPE_COLORS.items():
        if arche.startswith("Chuyên nghiệp N1 (Buddy niche)"):
            continue
        cell = ws.cell(row=arche_row, column=col_cursor, value=arche)
        cell.fill = PatternFill("solid", fgColor=color)
        cell.alignment = CENTER_WRAP
        cell.border = BORDER
        cell.font = Font(size=9, bold=True)
        col_cursor += 1
    ws.row_dimensions[arche_row].height = 32

    sub_y = arche_row + 2
    ws.cell(row=sub_y, column=1, value="Templates — theo Pillar:").font = ITALIC
    ws.merge_cells(start_row=sub_y, start_column=1, end_row=sub_y, end_column=6)

    pillar_row = sub_y + 1
    col_cursor = 1
    for pillar, color in PILLAR_COLORS.items():
        cell = ws.cell(row=pillar_row, column=col_cursor, value=pillar)
        cell.fill = PatternFill("solid", fgColor=color)
        cell.alignment = CENTER_WRAP
        cell.border = BORDER
        cell.font = Font(size=9, bold=True)
        col_cursor += 1
    ws.row_dimensions[pillar_row].height = 28

    sub_y = pillar_row + 2
    ws.cell(row=sub_y, column=1, value="QC Rules — theo Priority + Category:").font = ITALIC
    ws.merge_cells(start_row=sub_y, start_column=1, end_row=sub_y, end_column=6)

    prio_row = sub_y + 1
    col_cursor = 1
    for prio, color in PRIORITY_COLORS.items():
        cell = ws.cell(row=prio_row, column=col_cursor, value=f"{prio} — {'Critical' if prio == 'P0' else 'Important'}")
        cell.fill = PatternFill("solid", fgColor=color)
        cell.alignment = CENTER_WRAP
        cell.border = BORDER
        cell.font = Font(size=9, bold=True)
        col_cursor += 1
    ws.row_dimensions[prio_row].height = 28

    # Next step
    ns_row = prio_row + 3
    ws.cell(row=ns_row, column=1, value="Next step").font = SECTION_FONT
    ws.row_dimensions[ns_row].height = 24

    next_steps = [
        "1. Chị review 5 sheets nội dung — nếu OK, em làm tiếp Posting Calendar 12 tuần (CSV/Excel) với mapping cụ thể: ngày × giờ × persona × pillar × template_id.",
        "2. Cần chỉnh chỗ nào (volume / voice / topic mix / template angle / QC rules) — em update trước rồi mới làm calendar.",
        "3. Sau khi calendar OK, em có thể viết 10-15 sample posts hoàn chỉnh để team content có reference style chuẩn.",
        "4. Workflow weekly: thứ 6 mỗi tuần — Lương review QC rules + Ánh adjust direction tuần sau.",
    ]
    for idx, s in enumerate(next_steps):
        r = ns_row + 1 + idx
        cell = ws.cell(row=r, column=1, value=s)
        cell.alignment = LEFT_WRAP
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        ws.row_dimensions[r].height = 30

    set_widths(ws, {1: 24, 2: 22, 3: 22, 4: 22, 5: 22, 6: 22})


def build_overview(ws: Worksheet) -> None:
    ws.title = "Overview"
    rows = read_csv("01_overview.csv")
    headers = rows[0]
    data = rows[1:]
    n_cols = len(headers)

    header_row = write_title_block(
        ws,
        "Overview — Master Strategy",
        "Master direction cho 720 posts trong 12 tuần. Đọc trước khi vào các sheet chi tiết.",
        n_cols,
    )

    for i, h in enumerate(headers, 1):
        ws.cell(row=header_row, column=i, value=h.upper())
    style_header(ws, header_row, n_cols)

    for idx, row_data in enumerate(data):
        r = header_row + 1 + idx
        section_key = row_data[0]
        section_color = OVERVIEW_SECTION_COLORS.get(section_key, "FFFFFF")
        for c, v in enumerate(row_data, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.fill = PatternFill("solid", fgColor=section_color)
            cell.alignment = LEFT_WRAP
            cell.border = BORDER
            if c == 1:
                cell.font = BOLD
        # Row height — varied based on content length
        max_len = max(len(str(v)) for v in row_data)
        if max_len > 200:
            ws.row_dimensions[r].height = 60
        elif max_len > 100:
            ws.row_dimensions[r].height = 40
        else:
            ws.row_dimensions[r].height = 22

    set_widths(ws, {1: 28, 2: 32, 3: 70})
    ws.freeze_panes = ws.cell(row=header_row + 1, column=2)


def build_personas(ws: Worksheet) -> None:
    ws.title = "Personas Framework"
    rows = read_csv("02_personas_posting_framework.csv")
    headers = rows[0]
    data = rows[1:]
    n_cols = len(headers)

    header_row = write_title_block(
        ws,
        "Personas Posting Framework — 20 account clone",
        "Per-persona posting profile. Color theo archetype — match với personas Excel.",
        n_cols,
    )

    # Pretty header labels
    label_map = {
        "persona_num": "#",
        "persona_name": "Tên",
        "age": "Tuổi",
        "archetype": "Archetype",
        "jlpt_t7_status": "JLPT T7 status",
        "community_role": "Role community",
        "posts_per_week": "Posts/tuần",
        "format_mix": "Format mix",
        "tone_voice_keywords": "Tone keywords",
        "writing_style": "Writing style",
        "jlpt_pre_pct": "JLPT Pre %",
        "life_in_jp_pct": "Life in JP %",
        "motivation_pct": "Motivation %",
        "off_topic_pct": "Off-topic %",
        "post_time_preferred": "Post time preferred",
        "signature_phrases_dùng": "Signature phrases (dùng)",
        "phrases_avoid_không_dùng": "Phrases avoid (không dùng)",
    }
    for i, h in enumerate(headers, 1):
        ws.cell(row=header_row, column=i, value=label_map.get(h, h))
    style_header(ws, header_row, n_cols)

    archetype_col_idx = headers.index("archetype")
    for idx, row_data in enumerate(data):
        r = header_row + 1 + idx
        archetype = row_data[archetype_col_idx]
        # Match key in ARCHETYPE_COLORS
        color = "FFFFFF"
        for key, c in ARCHETYPE_COLORS.items():
            if key.lower().split(" (")[0] in archetype.lower():
                color = c
                break
        for c, v in enumerate(row_data, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.fill = PatternFill("solid", fgColor=color)
            cell.alignment = LEFT_WRAP
            cell.border = BORDER
            if c == 1:
                cell.font = BOLD
                cell.alignment = CENTER_WRAP
            elif c in (2, 3):
                cell.alignment = LEFT_CENTER
        ws.row_dimensions[r].height = 130

    widths = {1: 5, 2: 14, 3: 6, 4: 22, 5: 18, 6: 30, 7: 11,
              8: 32, 9: 32, 10: 38, 11: 11, 12: 11, 13: 12, 14: 11,
              15: 28, 16: 38, 17: 32}
    set_widths(ws, widths)
    ws.freeze_panes = ws.cell(row=header_row + 1, column=3)


def build_templates(ws: Worksheet) -> None:
    ws.title = "Templates Library"
    rows = read_csv("03_templates_library.csv")
    headers = rows[0]
    data = rows[1:]
    n_cols = len(headers)

    header_row = write_title_block(
        ws,
        "Templates Library — 30 templates (T01-T30)",
        "Bulk-ready templates. Color theo Pillar. example_full_post là 1 mẫu hoàn chỉnh dùng template.",
        n_cols,
    )

    label_map = {
        "template_id": "ID",
        "pillar": "Pillar",
        "persona_type": "Persona type",
        "title_formula": "Title formula",
        "body_structure": "Body structure",
        "cta_engagement": "CTA / Engagement",
        "hashtag_suggestions": "Hashtag",
        "example_full_post": "Example post (full)",
        "best_for_personas": "Best for personas",
        "best_for_phase": "Best for phase",
    }
    for i, h in enumerate(headers, 1):
        ws.cell(row=header_row, column=i, value=label_map.get(h, h))
    style_header(ws, header_row, n_cols)

    pillar_col_idx = headers.index("pillar")
    for idx, row_data in enumerate(data):
        r = header_row + 1 + idx
        pillar = row_data[pillar_col_idx]
        color = PILLAR_COLORS.get(pillar, "FFFFFF")
        for c, v in enumerate(row_data, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.fill = PatternFill("solid", fgColor=color)
            cell.alignment = LEFT_WRAP
            cell.border = BORDER
            if c == 1:
                cell.font = BOLD
                cell.alignment = CENTER_WRAP
            elif c in (2, 3):
                cell.alignment = LEFT_CENTER
        ws.row_dimensions[r].height = 320

    widths = {1: 6, 2: 13, 3: 15, 4: 38, 5: 42, 6: 30, 7: 28, 8: 60, 9: 22, 10: 18}
    set_widths(ws, widths)
    ws.freeze_panes = ws.cell(row=header_row + 1, column=4)


def build_interactions(ws: Worksheet) -> None:
    ws.title = "Cross-Persona Interactions"
    rows = read_csv("04_cross_persona_interactions.csv")
    headers = rows[0]
    data = rows[1:]
    n_cols = len(headers)

    header_row = write_title_block(
        ws,
        "Cross-Persona Interactions — 12 patterns (I01-I12)",
        "Interaction playbook giữa các personas. Mỗi pattern có example flow chi tiết.",
        n_cols,
    )

    label_map = {
        "interaction_id": "ID",
        "name": "Tên pattern",
        "trigger_persona": "Trigger persona",
        "response_persona": "Response persona",
        "interaction_type": "Type",
        "example_flow": "Example flow",
        "frequency": "Frequency",
        "purpose": "Purpose",
    }
    for i, h in enumerate(headers, 1):
        ws.cell(row=header_row, column=i, value=label_map.get(h, h))
    style_header(ws, header_row, n_cols)

    # Color by type
    type_colors_local = {
        "Q&A": "DDEBF7",
        "Solidarity": "FCE4D6",
        "Quiz/Debate": "FFF2CC",
        "Story-Reaction": "E2EFDA",
        "Emotional Support": "F4CCCC",
        "Niche Expert Q&A": "EDEDED",
        "Off-topic Bridge": "E4DFEC",
        "Recurring Helper Series": "DDEBF7",
        "Knowledge Exchange": "C6E0B4",
        "Group Momentum": "FFE699",
        "Encourage Lurker": "FCE4D6",
        "Post-exam Reflection": "F8CBAD",
    }
    type_col_idx = headers.index("interaction_type")
    for idx, row_data in enumerate(data):
        r = header_row + 1 + idx
        itype = row_data[type_col_idx]
        color = type_colors_local.get(itype, "F2F2F2")
        for c, v in enumerate(row_data, 1):
            cell = ws.cell(row=r, column=c, value=v)
            cell.fill = PatternFill("solid", fgColor=color)
            cell.alignment = LEFT_WRAP
            cell.border = BORDER
            if c == 1:
                cell.font = BOLD
                cell.alignment = CENTER_WRAP
        ws.row_dimensions[r].height = 220

    widths = {1: 6, 2: 28, 3: 22, 4: 22, 5: 20, 6: 75, 7: 18, 8: 38}
    set_widths(ws, widths)
    ws.freeze_panes = ws.cell(row=header_row + 1, column=3)


def build_qc(ws: Worksheet) -> None:
    ws.title = "QC Rules"
    rows = read_csv("05_qc_rules.csv")
    headers = rows[0]
    data = rows[1:]
    n_cols = len(headers)

    header_row = write_title_block(
        ws,
        "QC Rules — 20 rules (R01-R20)",
        "Quality control trước & sau publish. Color theo Priority. P0 = critical, P1 = important.",
        n_cols,
    )

    label_map = {
        "rule_id": "ID",
        "category": "Category",
        "rule": "Rule",
        "why": "Why",
        "how_to_check": "How to check",
        "red_flag_examples": "Red flag examples",
        "priority": "Prio",
    }
    for i, h in enumerate(headers, 1):
        ws.cell(row=header_row, column=i, value=label_map.get(h, h))
    style_header(ws, header_row, n_cols)

    prio_col_idx = headers.index("priority")
    cat_col_idx = headers.index("category")
    for idx, row_data in enumerate(data):
        r = header_row + 1 + idx
        prio = row_data[prio_col_idx]
        category = row_data[cat_col_idx]
        priority_color = PRIORITY_COLORS.get(prio, "FFFFFF")
        category_color = CATEGORY_COLORS.get(category, "FFFFFF")
        for c, v in enumerate(row_data, 1):
            cell = ws.cell(row=r, column=c, value=v)
            # Priority column → priority color (stronger). Category col → category color. Rest → light priority
            if c == prio_col_idx + 1:
                cell.fill = PatternFill("solid", fgColor=priority_color)
                cell.font = BOLD
                cell.alignment = CENTER_WRAP
            elif c == cat_col_idx + 1:
                cell.fill = PatternFill("solid", fgColor=category_color)
                cell.alignment = CENTER_WRAP
                cell.font = BOLD
            else:
                cell.fill = PatternFill("solid", fgColor=priority_color)
                cell.alignment = LEFT_WRAP
            cell.border = BORDER
            if c == 1:
                cell.font = BOLD
                cell.alignment = CENTER_WRAP
        ws.row_dimensions[r].height = 100

    widths = {1: 6, 2: 14, 3: 50, 4: 45, 5: 38, 6: 50, 7: 7}
    set_widths(ws, widths)
    ws.freeze_panes = ws.cell(row=header_row + 1, column=3)


def main() -> None:
    wb = Workbook()
    build_readme(wb.active)
    build_overview(wb.create_sheet())
    build_personas(wb.create_sheet())
    build_templates(wb.create_sheet())
    build_interactions(wb.create_sheet())
    build_qc(wb.create_sheet())

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_PATH)
    print(f"Saved: {OUT_PATH}")


if __name__ == "__main__":
    main()
