"""Thư báo cáo tuần (HTML + chữ thuần) dựng bằng khung `scripts/email_report/` từ kết quả của `report.build()`.

Cùng một bộ số với tin chat nhưng bảng là bảng HTML có màu: xanh = tốt lên/đạt mục tiêu, đỏ = xấu đi/hụt mục tiêu (hướng tốt-xấu
theo từng chỉ số: chi phí, CPI, Me/Re muốn GIẢM; còn lại muốn TĂNG; chi phí quảng cáo không tô màu). Màu thương hiệu đọc từ brand guideline
của sản phẩm (`email_report.palette.load_palette`). Gửi là bước riêng: `run.py email` (xem docs trong run.py).
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))
from chat_bot import data as D  # noqa: E402
from chat_bot import report as R  # noqa: E402
import registry  # noqa: E402
from email_report.palette import Palette, PaletteError, load_palette  # noqa: E402
from email_report.shell import GROUP_NAME, Col, Email, Row, bold  # noqa: E402

ROLE = "Weekly Report Specialist (AI)"
# 7 cột của bảng chỉ số: nhãn rộng nhất, các cột số hẹp hơn (tổng 100%)
WIDTHS = [28, 13, 12, 9, 13, 13, 12]


def neutral_palette(code: str) -> Palette:
    """Bảng màu TRUNG TÍNH khi sản phẩm chưa khai màu thương hiệu (cùng bảng của thư phễu paywall) — không mượn màu sản phẩm khác."""
    return Palette(
        code=code, brand=registry.project(code).get("name", code), main="#3D5A80", banner="#2B3F5C", main_dark="#2B3F5C",
        head_bg="#E8EDF3", border="#CBD5E1", zebra="#F6F8FA", bg_outer="#F1F3F5", accent="#3D5A80", accent_tint="#E8EDF3",
        accent_ink="#1F2D40", ink="#1F2933", muted="#5B6770", font_stack="Arial,Helvetica,sans-serif",
        notes=["sản phẩm chưa khai màu thương hiệu → dùng bảng màu trung tính"],
    )


def _cols(headers: list) -> list[Col]:
    return [Col(h, WIDTHS[i] if i < len(WIDTHS) else 10, "left" if i == 0 else "right") for i, h in enumerate(headers)]


def _rows(rows: list, ncols: int) -> list[Row]:
    out = []
    for r in rows:
        if isinstance(r, str):  # dòng tiêu đề nhóm trải hết bề ngang
            out.append(Row([bold(r)] + [""] * (ncols - 1), spans={0: ncols}))
        else:
            out.append(Row(list(r), kind="total" if str(r[0]).startswith("TỔNG") else "normal"))
    return out


def subject_of(name: str, a, b) -> str:
    return f"{name} Weekly Report ({a.day:02d}-{b.day:02d}/{b.month:02d}/{b.year})" if a.month == b.month else \
        f"{name} Weekly Report ({a.day:02d}/{a.month:02d}-{b.day:02d}/{b.month:02d}/{b.year})"


def compose(code: str, name: str, res: dict) -> tuple[str, str, str]:
    """→ (tiêu đề thư, HTML, chữ thuần)."""
    a, b = res["week"]
    win = res["windows"]
    ref = lambda k: f"{D.vn(win[k][0])}–{D.vn(win[k][1])}" + (f"/{win[k][1].year}" if k == "yoy" else "")  # noqa: E731
    try:
        pal = load_palette(code)
    except PaletteError:
        pal = neutral_palette(code)
    subject = subject_of(name, a, b)
    mail = Email(pal, kicker=f"{GROUP_NAME} · {pal.brand}", title=f"Báo cáo tuần {D.vn(a)}–{D.vn(b)}/{b.year}",
                 subtitle=f"Chủ Nhật–Thứ Bảy · so với tuần trước {ref('wow')}, cùng kỳ tháng trước {ref('mom')}, cùng kỳ năm trước {ref('yoy')}",
                 role=ROLE, subject=subject)
    mail.greeting()
    if res.get("headline"):
        mail.paragraph(res["headline"])
    mail.note("MT = mục tiêu tuần trong file Kế hoạch" + (f" ({res['kpi_block']})" if res.get("kpi_block") else "") +
              ". Δ = chênh so với kỳ đó (đp = điểm phần trăm); — = chưa có số. Xanh = tốt lên hoặc đạt mục tiêu, đỏ = xấu đi hoặc hụt mục tiêu.")
    for blk in res["blocks"]:
        if blk.title == R.ADVICE_TITLE:
            continue  # đề xuất dựng riêng ở dưới (bảng 5 cột)
        mail.section(blk.title)
        for p in blk.parts:
            if isinstance(p, R.Tbl):
                if p.caption:
                    mail.subheading(p.caption)
                mail.table(_cols(p.headers), _rows(p.rows, len(p.headers)))
            else:
                mail.paragraph(p)
    mail.section("5. Đề xuất cải tiến", "(gợi ý tự động từ số liệu tuần — người phụ trách duyệt trước khi làm)")
    if res["advice"]:
        mail.table([Col("#", 4), Col("Mảng", 11), Col("Đề xuất", 33), Col("Căn cứ (số)", 27), Col("Mốc đánh giá", 25)],
                   [Row([str(i), it["area"], it["action"], it["basis"], it["milestone"]]) for i, it in enumerate(res["advice"], 1)])
    else:
        mail.paragraph("Không có chỉ số nào chạm ngưỡng cảnh báo tuần này: giữ nhịp hiện tại.")
    if res["limits"]:
        mail.section("Lưu ý về dữ liệu")
        mail.bullets(res["limits"])
    return subject, mail.render_html(), mail.render_text()
