#!/usr/bin/env python3
"""Email ngày "<Tên SP> UAC Autopilot [DDMM]" — khuôn trên scripts/email_report/shell.py. Chủ: report.

Hợp đồng: contract.md §4.15 + §3.8. Đầu vào DUY NHẤT là uac_autopilot.types.DecisionsDoc (+ markdown diễn giải
của Claude nếu có, + bảng mã HOAN do người gọi cấp — mã không có trong decisions JSON). Chỉ DỰNG thư (subject,
html, text); gửi là việc của người gọi trên runner qua send_email.build_autopilot_message + send_built_message.
Nội dung: thẻ KPI (chi vs nhịp phong bì, CPI vs KPI và vs trần AUTO, install vs kế hoạch) · chế độ từng ô ·
đã chạy (kèm mã HOAN) · đã tự hoàn · AUTO đang chờ (hạn VETO) · chờ duyệt · chất lượng + quy nguyên nhân +
tầng bằng chứng · camp đóng băng + lý do · MDE theo camp · bảng theo dõi đề xuất cũ (.claude/rules/email-report.md).
Tên chỉ số giữ nguyên văn nguồn (CPI, tCPA, R1, R3, User Ads). Không tên sản phẩm gõ cứng: tên lấy từ doc
(doc lấy từ registry), thiếu thì đọc config/projects.json; màu từ brand guideline của sản phẩm, thiếu thì bảng màu
trung tính (không mượn màu sản phẩm khác).

Chế độ chỉ đề xuất (P0.5 / SHADOW, `doc["report_only"]`): cùng khuôn, mọi việc mang nhãn "đề xuất", không có cột HOAN.

Dựng tay để soi (không gửi):
    python scripts/email_report/uac_daily.py --decisions <json> --out-dir <thư mục> [--narrative <md>] [--attachment <md>]
    → <thư mục>/uac_daily.html + uac_daily.txt + uac_daily.json
    python scripts/email_report/uac_daily.py --selftest
"""
from __future__ import annotations

import argparse
import html as _html
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any, Mapping, Optional, Sequence

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from email_report.palette import Palette, load_palette, mix  # noqa: E402
from email_report.shell import Col, Email, GROUP_NAME, Raw, Row, toned  # noqa: E402
from uac_autopilot import report as R  # noqa: E402
from uac_autopilot import types as T  # noqa: E402

ROLE = "UAC Autopilot (AI)"
# Bảng màu TRUNG TÍNH — chỉ dùng khi sản phẩm chưa khai brand guideline (không mượn màu sản phẩm khác).
_NEUTRAL_MAIN, _NEUTRAL_INK = "#4A5868", "#222222"


def _neutral_palette(code: str, brand: str) -> Palette:
    main = _NEUTRAL_MAIN
    head_bg = mix(main, "#FFFFFF", 0.88)
    return Palette(code=code, brand=brand, main=main, banner=mix(main, "#000000", 0.15), main_dark=mix(main, "#000000", 0.35),
                   head_bg=head_bg, border=mix(main, "#FFFFFF", 0.72), zebra=mix(main, "#FFFFFF", 0.96),
                   bg_outer=mix(main, "#FFFFFF", 0.97), accent=main, accent_tint=head_bg,
                   accent_ink=mix(main, "#000000", 0.55), ink=_NEUTRAL_INK, muted=mix(_NEUTRAL_INK, "#FFFFFF", 0.30),
                   font_stack="'Segoe UI',Arial,Helvetica,sans-serif",
                   notes=["sản phẩm chưa khai brand guideline → bảng màu trung tính"], sources={})


def palette_for(code: str, brand: str) -> Palette:
    try:
        return load_palette(code)
    except Exception:  # noqa: BLE001 — thiếu guideline: màu trung tính, không lùi về màu sản phẩm khác
        return _neutral_palette(code, brand)


def _product_name(doc: Mapping) -> str:
    name = doc.get("product_name")
    if name:
        return str(name)
    code = doc.get("product")
    if not code:
        raise T.ConfigError("JSON quyết định thiếu mã sản phẩm — không dựng được tiêu đề thư.")
    import registry
    try:
        return str(registry.project(str(code)).get("name") or code)
    except Exception as e:  # noqa: BLE001
        raise T.ConfigError(f"Không đọc được tên sản phẩm {code} trong config/projects.json: {e}") from e


def subject_for(doc: Mapping) -> str:
    """f"{doc['product_name']} UAC Autopilot [{DDMM của as_of}]"."""
    as_of = R._parse_day(doc.get("as_of"))
    if as_of is None:
        raise T.DataError("JSON quyết định thiếu as_of — không dựng được tiêu đề thư.")
    return f"{_product_name(doc)} UAC Autopilot [{as_of:%d%m}]"


# ── khối dựng ────────────────────────────────────────────────────────────────
_GOOD, _BAD = ("#E3F4E8", "#14612B"), ("#FDEBEA", "#9B1C1C")


def _card(pal: Palette, label: str, value: str, sub: str, tone: Optional[str]) -> str:
    colour = {"good": _GOOD[1], "bad": _BAD[1]}.get(tone or "", pal.muted)
    return (f'<td width="33%" style="padding:0 4px;vertical-align:top;"><table role="presentation" width="100%" cellpadding="0" '
            f'cellspacing="0" style="background:{pal.head_bg};border:1px solid {pal.border};border-radius:6px;"><tr>'
            f'<td style="padding:10px 12px;"><div style="font-size:11px;color:{pal.muted};text-transform:uppercase;'
            f'letter-spacing:.6px;">{_html.escape(label)}</div>'
            f'<div style="font-size:22px;font-weight:700;color:{pal.ink};line-height:1.25;">{_html.escape(value)}</div>'
            f'<div style="font-size:12px;font-weight:600;color:{colour};">{_html.escape(sub)}</div></td></tr></table></td>')


def kpi_cards(doc: Mapping, pal: Palette) -> tuple[Raw, str]:
    """Mỗi ô một hàng 3 thẻ — không gộp CPI chéo ô/thị trường."""
    cur = R._cur(doc)
    blocks, texts = [], []
    for c in doc.get("cells") or []:
        cell = R.cell_label(c.get("cell"))
        if not c.get("valid", True):
            blocks.append(f'<p style="margin:6px 0;color:{pal.muted};font-size:12.5px;"><strong>{_html.escape(cell)}</strong>: '
                          f'ô không hợp lệ — {_html.escape(str(c.get("invalid_reason") or ""))}</p>')
            texts.append(f"{cell}: ô không hợp lệ — {c.get('invalid_reason')}")
            continue
        b = c.get("b_ratio")
        spend_tone = "bad" if isinstance(b, (int, float)) and b > 1 else None
        spend_sub = (f"kế hoạch MTD {R._money(c.get('spend_plan_mtd'))} · trần tháng {R._money(c.get('monthly_budget'))}"
                     f" · B={R._num(b, 2)}")
        cpi, kpi, cap = c.get("cpi_mtd"), c.get("kpi_cpi"), c.get("auto_ceiling_cpi")
        cpi_tone = None
        if isinstance(cpi, (int, float)) and isinstance(kpi, (int, float)):
            cpi_tone = "bad" if cpi > kpi else ("good" if isinstance(cap, (int, float)) and cpi <= cap else None)
        cpi_sub = f"KPI {R._money(kpi)} · trần AUTO {R._money(cap)}"
        pace = c.get("pace")
        inst_tone = ("good" if pace >= 1 else "bad") if isinstance(pace, (int, float)) else None
        inst_sub = f"kế hoạch MTD {R._num(c.get('installs_plan_mtd'))} · nhịp {R._num(pace, 2)}"
        cards = (_card(pal, f"Chi tháng ({cur})", R._money(c.get("spend_mtd")), spend_sub, spend_tone)
                 + _card(pal, "CPI tháng", R._money(cpi), cpi_sub, cpi_tone)
                 + _card(pal, "Install tháng", R._num(c.get("installs_mtd")), inst_sub, inst_tone))
        blocks.append(f'<p style="margin:10px 0 4px;font-weight:600;color:{pal.ink};">{_html.escape(cell)}'
                      f'<span style="font-weight:400;color:{pal.muted};"> · {_html.escape(str(c.get("mode") or "—"))}'
                      f' · chế độ ô {_html.escape(str(c.get("regime") or "—"))}</span></p>'
                      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 -4px 6px;'
                      'width:calc(100% + 8px);"><tr>' + cards + "</tr></table>")
        texts.append(f"{cell}: Chi tháng {R._money(c.get('spend_mtd'))} {cur} ({spend_sub}); CPI tháng {R._money(cpi)} "
                     f"({cpi_sub}); Install tháng {R._num(c.get('installs_mtd'))} ({inst_sub})")
    if not blocks:
        return Raw(f'<p style="color:{pal.muted};">Engine chưa tính chỉ số ô ở lượt này.</p>'), "Engine chưa tính chỉ số ô."
    return Raw("".join(blocks)), "\n".join(texts)


def _action_rows(rows: Sequence[Mapping[str, Any]], *, last: str = "", tokens: Optional[Mapping[str, str]] = None,
                 report_only: bool = False) -> list[Row]:
    out = []
    applied = {s.value for s in T.APPLIED_STATES}
    for v in rows:
        change = R.change_text(v) if v.get("field") else (v.get("manual_text") or "—")
        cells = [R.display_id(v), R.cell_label(v.get("cell")), str(v.get("campaign_name") or v.get("campaign_id") or "—"),
                 str(v.get("rule_id") or "—"), change, R.evidence_text(v.get("evidence"), limit=3),
                 R.expectation_text(v.get("expectation"))]
        if last == "veto":
            cells.append(str(v.get("veto_deadline") or "—")[:16].replace("T", " "))
        elif last == "approve":
            cells.append(f"{v.get('action_class') or '—'} · hạn {str(v.get('expires_at') or '—')[:16].replace('T', ' ')}")
        elif last == "hoan":
            tok = (tokens or {}).get(str(v.get("action_id") or ""))
            if tok and T.TOKEN_RE.match(str(tok)) and v.get("state") in applied:
                cells.append(f"HOAN {v.get('action_id')} {tok}")
            else:
                cells.append(R.state_label(v.get("state")))
        elif last == "state":
            cells.append("đề xuất" if report_only else R.state_label(v.get("state")))
        elif last == "reason":
            reasons = [g.get("reason") or g.get("label") for g in (v.get("guards_blocked") or [])]
            cells.append("; ".join(r for r in reasons if r) or R.state_label(v.get("state")))
        out.append(Row(cells))
    return out


_ACT_COLS = [Col("Mã", 11), Col("Ô", 10), Col("Camp", 13), Col("Luật", 11), Col("Thay đổi", 16), Col("Căn cứ", 13),
             Col("Kỳ vọng / mốc rà", 14)]


def _act_cols(last_label: str) -> list[Col]:
    return _ACT_COLS + [Col(last_label, 12)]


def _narrative_lines(md: str) -> list[str]:
    out = []
    for line in R.sanitize_narrative(md).splitlines():
        s = line.strip()
        if not s or s.startswith("<!--"):
            continue
        s = s.lstrip("#").strip() if s.startswith("#") else s
        s = s[2:].strip() if s.startswith(("- ", "* ")) else s
        out.append(s.replace("**", "").replace("`", ""))
    return out


def build_email(doc: Mapping, *, narrative_md: Optional[str] = None, hoan_tokens: Optional[Mapping[str, str]] = None,
                attachment: Optional[Path] = None,
                test_tokens: Optional[Mapping[str, str]] = None) -> tuple[str, str, str]:
    """(subject, html, text) dựng bằng shell.Email + palette. Không gửi. `test_tokens` = {mã test: mã HOAN} của test
    đang mở (SPEC v3 §D.8 — mục "Thử nghiệm nội dung"; mã chỉ nằm trong thư, không vào JSON / sổ)."""
    if doc.get("schema") != T.DECISIONS_SCHEMA:
        raise T.DataError(f"JSON quyết định sai schema: {doc.get('schema')!r}")
    code, name = str(doc.get("product")), _product_name(doc)
    subject = subject_for(doc)
    as_of = R._parse_day(doc.get("as_of")) or date.today()
    mode = doc.get("mode") or {}
    report_only = bool(doc.get("report_only") or mode.get("report_only"))
    pal = palette_for(code, name)
    eff = R.MODE_LABEL_VI.get(str(mode.get("effective")), str(mode.get("effective")))
    sub = (f"Ngày {as_of:%d/%m/%Y} · dữ liệu tới {doc.get('data_through') or '—'} · chế độ {eff} · tiền {R._cur(doc)}")
    title = "UAC Autopilot — báo cáo ngày" + (" (chỉ đề xuất)" if report_only else "")
    mail = Email(pal, kicker=f"{GROUP_NAME} · {name}", title=title, subtitle=sub, role=ROLE, subject=subject)
    mail.greeting("Chào team,")
    chot = R._chot(doc)
    if chot:
        mail.callout(chot[0].replace("- **Tình hình:** ", "").replace("**", ""))
    if report_only:
        mail.paragraph("Chế độ chỉ đề xuất: không có lệnh nào được thực thi trên Google Ads. Mỗi dòng bên dưới là đề xuất "
                       "của engine để PIC chấm đồng ý/không.")
    mail.bullets([line[2:].replace("**", "") for line in chot[1:]])

    alerts = list(doc.get("alerts") or [])
    if alerts:
        mail.section("Cảnh báo", "(P1 xử lý trước)")
        mail.table([Col("Mức", 8), Col("Mã", 18), Col("Nội dung", 74)],
                   [Row([toned(str(a.get("p")), "bad" if a.get("p") == "P1" else None), str(a.get("code")),
                         str(a.get("text"))]) for a in alerts])

    n = 0

    def sec(title_: str, hint: str = "") -> None:
        nonlocal n
        n += 1
        mail.section(f"{n}. {title_}", hint)

    sec("Thẻ KPI theo ô", "(tháng tới nay, mỗi ô so với KPI và kế hoạch của chính nó)")
    cards_html, cards_text = kpi_cards(doc, pal)
    mail.raw(cards_html, cards_text)

    sec("Chế độ từng ô")
    mail.table([Col("Ô", 22), Col("Chế độ", 22), Col("Chế độ ô", 14), Col("B", 10), Col("Hợp lệ", 32)],
               [Row([R.cell_label(c.get("cell")), str(c.get("mode") or "—"), str(c.get("regime") or "—"),
                     R._num(c.get("b_ratio"), 2), "có" if c.get("valid", True) else f"không — {c.get('invalid_reason')}"])
                for c in doc.get("cells") or []] or [Row(["—"] * 5)])
    mail.note("Lý do chế độ: " + "; ".join(str(r) for r in (mode.get("reasons") or [])))

    views = R._views
    if report_only:
        rows = views(doc, "shadow") + views(doc, "pending_approval") + views(doc, "pending_veto")
        sec("Đề xuất của engine (chưa chạy)", f"({len(rows)} đề xuất)")
        if rows:
            mail.table(_act_cols("Trạng thái"), _action_rows(rows, last="state", report_only=True))
        else:
            mail.paragraph("Không có đề xuất nào trong lượt này.")
    else:
        sec("Đã chạy", "(bản ghi cài đặt trong sổ; cột cuối là lệnh hoàn — trả lời thư này đúng dòng đó để hoàn)")
        rows = views(doc, "executed")
        if rows:
            mail.table(_act_cols("Lệnh hoàn"), _action_rows(rows, last="hoan", tokens=hoan_tokens))
        else:
            mail.paragraph("Không có lệnh nào chạy trong 24 giờ qua.")
        sec("Đã tự hoàn")
        rows = views(doc, "auto_rolled_back")
        if rows:
            mail.table(_act_cols("Trạng thái"), _action_rows(rows, last="state"))
        else:
            mail.paragraph("Không có.")
        sec("AUTO đang chờ", "(chạy khi hết hạn VETO nếu không ai VETO)")
        rows = views(doc, "pending_veto")
        if rows:
            mail.table(_act_cols("Hạn VETO"), _action_rows(rows, last="veto"))
        else:
            mail.paragraph("Không có.")
        sec("Đang chờ duyệt", "(thư xin duyệt gửi riêng, kèm mã)")
        rows = views(doc, "pending_approval")
        if rows:
            mail.table(_act_cols("Lớp · hạn"), _action_rows(rows, last="approve"))
        else:
            mail.paragraph("Không có.")
        if views(doc, "shadow"):
            sec("Đề xuất chỉ báo cáo (SHADOW)")
            mail.table(_act_cols("Trạng thái"), _action_rows(views(doc, "shadow"), last="state"))
    trows = list(((doc.get("testing") or {}).get("rows")) or [])
    if trows:
        # SPEC v3 §D.8: mỗi test một dòng (ngày x / y, chi / trần, CPI [CI80] so KPI, chất lượng, ngày chấm) + lệnh dừng
        from uac_autopilot import testing_uac as _TU
        lines = _TU.mail_lines(trows, currency=R._cur(doc), tokens=None if report_only else test_tokens)
        if lines:
            sec("Thử nghiệm nội dung", "(dừng một test: trả lời thư này đúng dòng HOAN của test đó)")
            mail.bullets([x[2:] if x.startswith("- ") else x for x in lines])
    rows = views(doc, "manual")
    if rows:
        sec("Việc tay (MANUAL)", "(người làm trên giao diện Google Ads)")
        mail.table(_act_cols("Trạng thái"), _action_rows(rows, last="state", report_only=report_only))
    rows = views(doc, "forbidden") + views(doc, "blocked")
    if rows:
        sec("CẤM / bị chặn / lỗi")
        mail.table(_act_cols("Lý do"), _action_rows(rows, last="reason"))

    q = doc.get("quality") or {}
    sec("Chất lượng user (R1, R3)", f"(mức đo: {q.get('level') or '—'})")
    cwl = R.cohort_week_line(q)
    if cwl:
        mail.paragraph(cwl)
    verdicts = q.get("verdicts") or []
    if verdicts:
        mail.table([Col("Đơn vị", 18), Col("Trạng thái", 13), Col("Quy nguyên nhân", 17), Col("Tầng bằng chứng", 12),
                    Col("n", 8, "right"), Col("Lý do", 32)],
                   [Row([f"camp {v.get('campaign_id')}" if v.get("campaign_id") else f"ô {R.cell_label(v.get('cell'))}",
                         toned(str(v.get("state_vi") or v.get("state")),
                               "bad" if v.get("state") == "RED" else ("good" if v.get("state") == "GREEN" else None)),
                         str(v.get("cause") or "—"), str(v.get("evidence_tier") or "—"), R._num(v.get("n")),
                         "; ".join(v.get("reasons") or []) or "—"]) for v in verdicts])
    else:
        mail.paragraph("Lượt này engine chưa chấm chất lượng.")

    frozen = [c for c in (doc.get("campaigns") or []) if c.get("frozen")]
    sec("Camp đang đóng băng")
    if frozen:
        mail.table([Col("Camp", 30), Col("Ô", 20), Col("Lý do", 50)],
                   [Row([str(c.get("name") or c.get("campaign_id")), R.cell_label(c.get("cell")),
                         "; ".join(c.get("frozen") or [])]) for c in frozen])
    else:
        mail.paragraph("Không có camp nào đang đóng băng.")

    sec("MDE theo camp", "(thay đổi CPI7 nhỏ hơn mức này là nhiễu)")
    mde = doc.get("mde") or []
    if mde:
        mail.table([Col("Camp", 32), Col("Ô", 20), Col("MDE CPI7", 14, "right"), Col("Install/ngày", 17, "right"),
                    Col("CPI7", 17, "right")],
                   [Row([str(m.get("name") or m.get("campaign_id")), R.cell_label(m.get("cell")),
                         R._pct(m.get("mde_rel") * 100.0 if isinstance(m.get("mde_rel"), (int, float)) else None, 0),
                         R._num(m.get("installs_per_day"), 1), R._money(m.get("cpi7"))]) for m in mde])
    else:
        mail.paragraph("Engine chưa tính chỉ số camp ở lượt này.")

    sec("Kết quả theo dõi các đề xuất đã đặt", "(mục tiêu / kết quả / kết luận)")
    fu = doc.get("followups") or []
    if fu:
        mail.table([Col("Mã", 13), Col("Camp", 17), Col("Thay đổi", 18), Col("Mục tiêu", 20), Col("Kết quả", 16),
                    Col("Kết luận", 16)],
                   [Row([str(f.get("action_id") or "—"), str(f.get("campaign_name") or f.get("campaign_id")),
                         str(f.get("change") or "—"), str(f.get("target") or "—"), str(f.get("result") or "—"),
                         str(f.get("verdict") or "—")]) for f in fu])
    else:
        mail.paragraph("Chưa có đề xuất nào tới mốc rà.")

    if narrative_md:
        lines = _narrative_lines(narrative_md)
        if lines:
            sec("Diễn giải của Claude", "(chữ diễn giải; số và lệnh do engine sinh)")
            mail.bullets(lines[:30])

    notes = []
    gaps = doc.get("data_gaps") or []
    if gaps:
        notes.append("Khoảng trống dữ liệu: " + "; ".join(f"{g.get('field')} ({g.get('source')})" for g in gaps) + ".")
    if attachment:
        notes.append(f"Báo cáo đầy đủ (bảng số theo ô, cờ chẩn đoán, ghi chú phương pháp) nằm ở file đính kèm "
                     f"{Path(attachment).name}.")
    notes.append(f"Lượt chạy {doc.get('run_id')} · {doc.get('slot')}. Số do engine tất định tính; chữ diễn giải không "
                 "bao giờ thành tham số ghi.")
    mail.note(" ".join(notes))
    return subject, mail.render_html(), mail.render_text()


def build_files(doc: Mapping, out_dir: Path, *, narrative_md: Optional[str] = None,
                attachment: Optional[Path] = None) -> dict[str, Path]:
    """Dựng ra đĩa để soi (không mã HOAN — mã chỉ có trong bộ nhớ của runner lúc gửi)."""
    subject, html, text = build_email(doc, narrative_md=narrative_md, attachment=attachment)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = {"html": out_dir / "uac_daily.html", "txt": out_dir / "uac_daily.txt", "json": out_dir / "uac_daily.json"}
    paths["html"].write_text(html, encoding="utf-8")
    paths["txt"].write_text(text, encoding="utf-8")
    meta = {"subject": subject, "product": doc.get("product"), "as_of": doc.get("as_of"), "run_id": doc.get("run_id"),
            "report_only": bool(doc.get("report_only")), "attachment": str(attachment) if attachment else None,
            "counts": {b: len(R._views(doc, b)) for b in T.DECISION_ACTION_BUCKETS}}
    paths["json"].write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    return paths


def selftest() -> int:
    """Offline: dựng thư từ một DecisionsDoc tổng hợp; kiểm có đủ mục, không lộ token ngoài cột HOAN."""
    from uac_autopilot import fakes
    from uac_autopilot._selftests import selftest_report as st
    import tempfile
    with tempfile.TemporaryDirectory(prefix="uac_daily_selftest_") as tmp:
        res = st.run_email_checks(Path(tmp))
    for f in res.failures:
        print(f"  ✗ {f}")
    print(f"uac_daily selftest: {res.passed}/{res.total} {'ĐẠT' if res.passed == res.total and res.total else 'TRƯỢT'}")
    _ = fakes  # bảo đảm nạp được đồ giả (không mạng)
    return 0 if res.passed == res.total and res.total else 1


def main(argv: Optional[list[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="Dựng email ngày UAC Autopilot (chỉ dựng, không gửi)")
    ap.add_argument("--decisions", help="Đường dẫn JSON quyết định (uac-decisions/1)")
    ap.add_argument("--out-dir", help="Thư mục ghi uac_daily.html/.txt/.json")
    ap.add_argument("--narrative", help="File markdown diễn giải của Claude (tuỳ chọn)")
    ap.add_argument("--attachment", help="Đường dẫn báo cáo .md sẽ đính kèm (chỉ để ghi tên trong thư)")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if not a.decisions or not a.out_dir:
        ap.error("cần --decisions và --out-dir (hoặc --selftest)")
    doc = json.loads(Path(a.decisions).read_text(encoding="utf-8"))
    narrative_md = Path(a.narrative).read_text(encoding="utf-8") if a.narrative else None
    paths = build_files(doc, Path(a.out_dir), narrative_md=narrative_md,
                        attachment=Path(a.attachment) if a.attachment else None)
    for k, p in paths.items():
        print(f"{k}: {p}")
    return 0


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    sys.exit(main())
