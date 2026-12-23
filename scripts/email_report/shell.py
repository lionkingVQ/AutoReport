"""Khung email báo cáo DÙNG CHUNG (Paid Ads + In-app + loại sau này).

Dựng theo đúng bản Paid Ads W1 Oct đã gửi: banner màu dự án + vạch nhấn 4px, rộng 800px, bảng đầu mail,
mục đánh số, bảng có dòng tổng, ô "giới hạn dữ liệu", bảng đề xuất, chữ ký. Màu KHÔNG khai ở đây —
`palette.load_palette(<MÃ>)` đọc từ brand guideline của sản phẩm.

Định dạng số: kiểu Việt (1.234,5), dấu trừ `−`, Δ viết trong ngoặc sau số: `505 (+109,5%)`.
Ô thiếu số ghi `—`, không bao giờ ghi 0 thay cho "không có".

Dùng:
    pal = load_palette("<MÃ>")
    mail = Email(pal, kicker=f"{GROUP_NAME} · {pal.brand}", title="<Tên báo cáo> <Tuần>",
                 subtitle="<kỳ>, so sánh với <kỳ trước>", role="<Vai trò> (AI)")
    mail.greeting()
    mail.section("1. Tổng quan", "(hint)")
    mail.table([Col("Market", 10), Col("Giá trị", 20, "right")], [Row(["US", "505 (+9%)"])])
    html, text = mail.render_html(), mail.render_text()
"""

from __future__ import annotations

import html as _html
import math
from dataclasses import dataclass, field
from typing import Iterable, Sequence

from email_report.palette import Palette, mix, WHITE

MINUS = "−"
DASH = "—"
GROUP_NAME = "eUp Group"  # agnostic-ok: tên công ty dùng chung mọi sản phẩm
SENDER_NAME = "eUp Agent"  # agnostic-ok: chữ ký chuẩn do Leader chốt, dùng chung mọi sản phẩm


# ── định dạng số kiểu Việt ────────────────────────────────────────────────────
def _missing(value) -> bool:
    return value is None or (isinstance(value, float) and math.isnan(value))


def num(value, decimals: int = 0) -> str:
    """1234.5 → '1.234,5'; thiếu → '—'."""
    if _missing(value):
        return DASH
    text = f"{value:,.{decimals}f}".replace(",", "§").replace(".", ",").replace("§", ".")
    if text.startswith("-") and set(text[1:]) <= set("0,."):  # −0 → 0
        text = text[1:]
    return text.replace("-", MINUS)


def pct(value, decimals: int = 1) -> str:
    return DASH if _missing(value) else f"{num(value, decimals)}%"


def delta_pct(cur, prev, decimals: int = 1) -> str | None:
    """Δ% tương đối so với kỳ trước; kỳ trước 0/thiếu → None (không bịa số)."""
    if _missing(cur) or _missing(prev) or prev == 0:
        return None
    change = (cur / prev - 1) * 100
    return f"{'+' if change > 0 else ''}{num(change, decimals)}%"


def delta_pp(cur, prev, decimals: int = 1, unit: str = " điểm %") -> str | None:
    """Chênh tuyệt đối của MỘT TỈ LỆ (điểm %), không phải Δ% tương đối."""
    if _missing(cur) or _missing(prev):
        return None
    change = cur - prev
    return f"{'+' if change > 0 else ''}{num(change, decimals)}{unit}"


def with_delta(main: str, delta: str | None) -> str:
    return f"{main} ({delta})" if delta else main


# ── ô / dòng / cột ────────────────────────────────────────────────────────────
class Raw(str):
    """Chuỗi đã là HTML hợp lệ — không escape."""


# Sắc báo hiệu (nền nhạt + chữ đậm, tương phản ≥ 6:1 để không chói): đỏ = xấu đi, xanh = tốt lên.
TONE_STYLES = {"bad": ("#FDEBEA", "#9B1C1C"), "good": ("#E3F4E8", "#14612B")}


class Toned(str):
    """Ô có sắc đỏ/xanh để người đọc thấy ngay chỗ bất thường; nội dung vẫn được escape như chuỗi thường."""

    tone = ""


def toned(text: str, tone: str | None) -> str:
    if tone not in TONE_STYLES:
        return text
    cell = Toned(text)
    cell.tone = tone
    return cell


def tone_by_delta(delta: float | None, threshold: float, higher_is_better: bool = True) -> str | None:
    """Đỏ nếu xấu đi quá ngưỡng, xanh nếu tốt lên quá ngưỡng, ngoài ra không tô."""
    if delta is None:
        return None
    worse = delta <= -threshold if higher_is_better else delta >= threshold
    better = delta >= threshold if higher_is_better else delta <= -threshold
    return "bad" if worse else ("good" if better else None)


def bold(text: str) -> Raw:
    return Raw(f"<strong>{_html.escape(text)}</strong>")


@dataclass
class Col:
    label: str
    width: int  # % chiều ngang bảng
    align: str = "left"


@dataclass
class Row:
    cells: Sequence[str]
    kind: str = "normal"  # normal | total (dòng tổng, nền đậm hơn, chữ đậm)
    spans: dict[int, int] = field(default_factory=dict)  # {chỉ số ô: colspan}


def _plain(cell: str) -> str:
    if isinstance(cell, Raw):
        import re

        return _html.unescape(re.sub(r"<[^>]+>", "", cell))
    return str(cell)


# ── khung ─────────────────────────────────────────────────────────────────────
class Email:
    def __init__(self, pal: Palette, kicker: str, title: str, subtitle: str, role: str, subject: str | None = None):
        self.pal, self.kicker, self.title, self.subtitle, self.role = pal, kicker, title, subtitle, role
        self.subject = subject or title
        self._blocks: list[tuple[str, tuple]] = []

    # nội dung
    def greeting(self, text: str = "Chào team,", bold: bool = False) -> None:
        self._blocks.append(("greeting", (text, bold)))

    def section(self, heading: str, hint: str = "") -> None:
        self._blocks.append(("section", (heading, hint)))

    def subheading(self, text: str) -> None:
        self._blocks.append(("subheading", (text,)))

    def table(self, cols: Sequence[Col], rows: Iterable[Row]) -> None:
        self._blocks.append(("table", (list(cols), list(rows))))

    def note(self, text: str) -> None:
        self._blocks.append(("note", (text,)))

    def paragraph(self, text: str) -> None:
        """Đoạn chữ thường (cỡ chữ thân thư) — dùng cho dòng tóm tắt đầu mục."""
        self._blocks.append(("paragraph", (text,)))

    def mark(self) -> int:
        """Vị trí hiện tại trong thân thư — để CHÈN một khối dựng sau (vd mục tóm tắt đặt lên đầu)."""
        return len(self._blocks)

    def splice(self, position: int, other: "Email") -> None:
        """Chèn toàn bộ khối của `other` vào `position` (dựng mục tóm tắt sau cùng nhưng in lên đầu)."""
        self._blocks[position:position] = other._blocks

    def bullets(self, items: Sequence[str]) -> None:
        self._blocks.append(("bullets", (list(items),)))

    def callout(self, text: str) -> None:
        self._blocks.append(("callout", (text,)))

    def raw(self, html: str, text: str = "") -> None:
        """Khối HTML dựng sẵn (thẻ KPI, ảnh biểu đồ nhúng cid…) — `text` là bản thay thế cho bản chữ thuần."""
        self._blocks.append(("raw", (html, text)))

    # ── HTML ──
    def _th(self, col: Col) -> str:
        p = self.pal
        return (
            f'<th style="padding:6px 8px;background:{p.head_bg};color:{p.main_dark};border:1px solid {p.border};'
            f'border-bottom:2px solid {p.main};font-size:12px;text-align:{col.align};width:{col.width}%;overflow-wrap:anywhere;word-break:break-word;">'
            f"{_html.escape(col.label)}</th>"
        )

    def _td(self, content: str, col: Col, kind: str, zebra: bool, span: int = 1) -> str:
        p = self.pal
        background = f"background:{p.head_bg};" if kind == "total" else (f"background:{p.zebra};" if zebra else "")
        tone = getattr(content, "tone", "")
        if tone in TONE_STYLES:
            background = f"background:{TONE_STYLES[tone][0]};color:{TONE_STYLES[tone][1]};font-weight:600;"
        text = content if isinstance(content, Raw) else _html.escape(str(content))
        if kind == "total" and not isinstance(content, Raw) and str(content):
            text = f"<strong>{text}</strong>"
        colspan = f' colspan="{span}"' if span > 1 else ""
        return (
            f'<td{colspan} align="{col.align}" style="padding:6px 8px;border:1px solid {p.border};'
            f'font-size:12.5px;vertical-align:top;overflow-wrap:anywhere;word-break:break-word;{background}">{text}</td>'
        )

    def _table_html(self, cols: list[Col], rows: list[Row]) -> str:
        out = [
            '<table role="presentation" cellpadding="0" cellspacing="0" '
            'style="border-collapse:collapse;width:100%;table-layout:fixed;margin-bottom:6px;">',
            "<tr>" + "".join(self._th(c) for c in cols) + "</tr>",
        ]
        shade = False
        for row in rows:
            if row.kind == "normal":
                shade = not shade
            cells, index = [], 0
            for position, content in enumerate(row.cells):
                span = row.spans.get(position, 1)
                col = cols[index] if index < len(cols) else cols[-1]
                cells.append(self._td(content, col, row.kind, zebra=(row.kind == "normal" and not shade), span=span))
                index += span
            out.append("<tr>" + "".join(cells) + "</tr>")
        out.append("</table>")
        return "\n".join(out)

    def render_html(self) -> str:
        p = self.pal
        parts: list[str] = []
        for kind, args in self._blocks:
            if kind == "greeting":
                text = f"<strong>{_html.escape(args[0])}</strong>" if len(args) > 1 and args[1] else _html.escape(args[0])
                margin = 6 if len(args) > 1 and args[1] else 12  # chào in đậm đi liền đoạn dẫn nên sát hơn
                parts.append(f'<p style="margin:0 0 {margin}px;">{text}</p>')
            elif kind == "section":
                hint = f" {_html.escape(args[1])}" if args[1] else ""
                parts.append(
                    f'<p style="margin:22px 0 6px;"><strong style="color:{p.main_dark};">{_html.escape(args[0])}</strong>{hint}</p>'
                )
            elif kind == "subheading":
                parts.append(f'<p style="margin:14px 0 4px;font-weight:600;color:{p.ink};">{_html.escape(args[0])}</p>')
            elif kind == "table":
                parts.append(self._table_html(*args))
            elif kind == "note":
                parts.append(f'<p style="margin:6px 0 16px;color:{p.muted};font-size:12px;">{_html.escape(args[0])}</p>')
            elif kind == "paragraph":
                parts.append(f'<p style="margin:0 0 12px;">{_html.escape(args[0])}</p>')
            elif kind == "bullets":
                items = "".join(f'<li style="margin-bottom:4px;">{_html.escape(i)}</li>' for i in args[0])
                parts.append(f'<ul style="margin:0 0 14px;padding-left:20px;">{items}</ul>')
            elif kind == "raw":
                parts.append(str(args[0]))
            elif kind == "callout":
                parts.append(
                    f'<p style="margin:0 0 20px;padding:10px 12px;background:{p.accent_tint};border-left:4px solid {p.accent};'
                    f'color:{p.accent_ink};font-style:italic;">{_html.escape(args[0])}</p>'
                )
        signature = (
            f'<div style="margin-top:24px;font-family:\'Times New Roman\',Times,serif;font-size:15px;line-height:1.5;color:{p.ink};">-- <br>'
            f'<span style="color:{p.banner};"><i>Thanks &amp; Best Regards,</i><br><b>{_html.escape(self.role)}</b><br>{SENDER_NAME}</span></div>'
        )
        kicker_color, subtitle_color = mix(p.main, WHITE, 0.80), mix(p.main, WHITE, 0.88)
        return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{_html.escape(self.subject)}</title>
</head>
<body style="margin:0;padding:0;background:{p.bg_outer};font-family:{p.font_stack};color:{p.ink};font-size:14px;line-height:1.6;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{p.bg_outer};">
<tr><td align="center" style="padding:16px 8px;">
<table role="presentation" width="800" cellpadding="0" cellspacing="0" style="max-width:800px;width:100%;background:#FFFFFF;border:1px solid {p.border};">
<tr><td style="background:{p.banner};padding:18px 24px;border-bottom:4px solid {p.accent};">
<div style="font-size:11px;letter-spacing:1px;text-transform:uppercase;color:{kicker_color};">{_html.escape(self.kicker)}</div>
<div style="font-size:19px;font-weight:700;color:#FFFFFF;margin-top:4px;">{_html.escape(self.title)}</div>
<div style="font-size:13px;color:{subtitle_color};margin-top:2px;">{_html.escape(self.subtitle)}</div>
</td></tr>
<tr><td style="padding:22px 24px;">
{chr(10).join(parts)}
{signature}
</td></tr>
</table>
</td></tr>
</table>
</body>
</html>
"""

    # ── bản chữ thuần (thư viện nào không hiện HTML) ──
    def render_text(self) -> str:
        lines: list[str] = [f"{self.title}", f"{self.subtitle}", ""]
        for kind, args in self._blocks:
            if kind == "greeting":
                lines += [args[0], ""]
            elif kind == "section":
                lines += [f"{args[0]} {args[1]}".strip()]
            elif kind == "subheading":
                lines += [args[0]]
            elif kind == "table":
                cols, rows = args
                lines.append(" | ".join(c.label for c in cols))
                for row in rows:
                    lines.append(" | ".join(_plain(c) for c in row.cells))
                lines.append("")
            elif kind in ("note", "paragraph"):
                lines += [args[0], ""]
            elif kind == "bullets":
                lines += [f"- {i}" for i in args[0]] + [""]
            elif kind == "callout":
                lines += [args[0], ""]
            elif kind == "raw" and args[1]:
                lines += [args[1], ""]
        lines += ["-- ", "Thanks & Best Regards,", self.role, SENDER_NAME]
        return "\n".join(lines)
