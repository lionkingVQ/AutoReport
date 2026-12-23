"""Convert markdown report to .docx preserving structure."""
import re
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = r"d:\eUp\Mazii\mazii-strategy\Reports\Research\vn_research_all_20260420_jft-journey-psychology.md"
DST = r"d:\eUp\Mazii\mazii-strategy\Reports\Research\vn_research_all_20260420_jft-journey-psychology.docx"


def set_cell_shading(cell, color_hex):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), color_hex)
    tc_pr.append(shd)


def add_inline_runs(paragraph, text):
    """Parse bold **x**, italic *x*, inline code `x`, markdown link [t](u)."""
    pattern = re.compile(r'(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`|\[[^\]]+\]\([^)]+\))')
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            paragraph.add_run(text[pos:m.start()])
        token = m.group(0)
        if token.startswith('**'):
            r = paragraph.add_run(token[2:-2])
            r.bold = True
        elif token.startswith('`'):
            r = paragraph.add_run(token[1:-1])
            r.font.name = 'Consolas'
            r.font.size = Pt(10)
        elif token.startswith('['):
            m2 = re.match(r'\[([^\]]+)\]\(([^)]+)\)', token)
            if m2:
                r = paragraph.add_run(m2.group(1))
                r.font.color.rgb = RGBColor(0x1F, 0x49, 0x7D)
                r.underline = True
        elif token.startswith('*'):
            r = paragraph.add_run(token[1:-1])
            r.italic = True
        pos = m.end()
    if pos < len(text):
        paragraph.add_run(text[pos:])


def parse_table_rows(lines, start_idx):
    """Parse markdown table starting at start_idx. Returns (rows, end_idx)."""
    rows = []
    i = start_idx
    while i < len(lines) and '|' in lines[i]:
        line = lines[i].strip()
        if not line:
            break
        if re.match(r'^\|?[\s\-:|]+\|?$', line) and set(line.replace('|', '').replace(' ', '')) <= {'-', ':'}:
            i += 1
            continue
        cells = [c.strip() for c in line.strip('|').split('|')]
        rows.append(cells)
        i += 1
    return rows, i


def main():
    with open(SRC, encoding='utf-8') as f:
        content = f.read()

    doc = Document()

    # Set default font
    style = doc.styles['Normal']
    style.font.name = 'Calibri'
    style.font.size = Pt(11)

    # Page margins
    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2)
        section.right_margin = Cm(2)

    lines = content.split('\n')
    i = 0
    in_code_block = False
    code_buffer = []

    while i < len(lines):
        line = lines[i]
        stripped = line.rstrip()

        # Code fence
        if stripped.startswith('```'):
            if in_code_block:
                # close
                p = doc.add_paragraph()
                r = p.add_run('\n'.join(code_buffer))
                r.font.name = 'Consolas'
                r.font.size = Pt(9)
                p.paragraph_format.left_indent = Cm(0.5)
                code_buffer = []
                in_code_block = False
            else:
                in_code_block = True
            i += 1
            continue

        if in_code_block:
            code_buffer.append(line)
            i += 1
            continue

        # Headings
        if stripped.startswith('# '):
            p = doc.add_heading(stripped[2:], level=0)
            i += 1
            continue
        if stripped.startswith('## '):
            doc.add_heading(stripped[3:], level=1)
            i += 1
            continue
        if stripped.startswith('### '):
            doc.add_heading(stripped[4:], level=2)
            i += 1
            continue
        if stripped.startswith('#### '):
            doc.add_heading(stripped[5:], level=3)
            i += 1
            continue

        # Horizontal rule
        if stripped in ('---', '***', '___'):
            p = doc.add_paragraph()
            pPr = p._p.get_or_add_pPr()
            pBdr = OxmlElement('w:pBdr')
            bottom = OxmlElement('w:bottom')
            bottom.set(qn('w:val'), 'single')
            bottom.set(qn('w:sz'), '6')
            bottom.set(qn('w:space'), '1')
            bottom.set(qn('w:color'), '999999')
            pBdr.append(bottom)
            pPr.append(pBdr)
            i += 1
            continue

        # Table
        if '|' in stripped and i + 1 < len(lines) and re.match(r'^\|?[\s\-:|]+\|?$', lines[i + 1].strip()):
            rows, new_i = parse_table_rows(lines, i)
            if rows:
                ncols = max(len(r) for r in rows)
                tbl = doc.add_table(rows=len(rows), cols=ncols)
                tbl.style = 'Light Grid Accent 1'
                tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
                for r_idx, row in enumerate(rows):
                    for c_idx in range(ncols):
                        cell = tbl.rows[r_idx].cells[c_idx]
                        cell.text = ''
                        cell_text = row[c_idx] if c_idx < len(row) else ''
                        p = cell.paragraphs[0]
                        add_inline_runs(p, cell_text)
                        if r_idx == 0:
                            for run in p.runs:
                                run.bold = True
                            set_cell_shading(cell, 'D9E2F3')
                doc.add_paragraph()
            i = new_i
            continue

        # Bullet list
        if re.match(r'^[\-\*] ', stripped):
            p = doc.add_paragraph(style='List Bullet')
            add_inline_runs(p, stripped[2:])
            i += 1
            continue

        # Numbered list
        if re.match(r'^\d+\. ', stripped):
            p = doc.add_paragraph(style='List Number')
            add_inline_runs(p, re.sub(r'^\d+\. ', '', stripped))
            i += 1
            continue

        # Blockquote
        if stripped.startswith('> '):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1)
            r = p.add_run(stripped[2:])
            r.italic = True
            r.font.color.rgb = RGBColor(0x55, 0x55, 0x55)
            i += 1
            continue

        # Blank line
        if not stripped:
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        add_inline_runs(p, stripped)
        i += 1

    doc.save(DST)
    print(f"Saved: {DST}")


if __name__ == '__main__':
    main()
