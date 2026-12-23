#!/usr/bin/env python3
"""Sổ ghi chú của MỘT tuần — phần nội dung thay đổi theo tuần, tách khỏi phần cấu trúc.

VÌ SAO TÁCH: cấu trúc báo cáo phải giống nhau tuần này qua tuần khác (mục nào, cột nào,
nhãn nào, quy tắc bằng chứng nào). Nội dung thì tuần nào cũng khác (thao tác đã làm, sự
kiện mùa vụ, chiến dịch bị loại, mốc dữ liệu). Trước đây hai thứ này nằm lẫn trong code,
nên mỗi tuần sửa code = cấu trúc trôi. Từ nay:

  scripts/ua_weekly/*.py                      = CẤU TRÚC — khoá cứng, sửa phải có lý do
  Portfolio/Reports/UA/weekly/<tuần>/week-notes.json    = NỘI DUNG tuần đó — điền mới mỗi tuần

Tạo file cho tuần mới:
    python scripts/ua_weekly/notes.py --new 2026-W29

Trường bắt buộc (thiếu là báo lỗi, KHÔNG lặng lẽ dùng giá trị tuần trước):
    week, report_date, requested_by

Ba luật bằng chứng áp cho `ops` / `obs` (xem .claude/skills/_shared/analysis-integrity.md):
  1. Vào `ops` (“Thao tác đã triển khai”) CHỈ khi có BẢN GHI cài đặt: giá trị cũ → mới,
     hoặc dấu vết do người thao tác để lại (sổ đẩy store, change history, snapshot gian hàng).
  2. Thứ suy ra từ chỉ số (chi tiêu giảm, lượt tải tụt) vào `obs` — KHÔNG được gọi là
     thao tác. Chi tiêu giảm có thể chỉ là không tiêu hết ngân sách.
  3. Mỗi mục phải có `src` nói RA CHỖ lấy được. Không có nguồn thì không được vào file.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

from common import REPORT_DIR, utf8_stdout
from period import Period

REQUIRED = ("week", "report_date", "requested_by")

TEMPLATE = {
    "_doc": "Nội dung riêng của tuần này. Cấu trúc báo cáo nằm trong scripts/ua_weekly/ — "
            "KHÔNG sửa code để đổi nội dung tuần, điền vào đây.",
    "week": "",
    "report_date": "",
    "requested_by": "",
    "sources": {
        "_doc": "Ghi chú CÁCH ĐỌC từng nguồn, in ở phần “Nguồn dữ liệu” của header, dưới "
                "nhãn “Ghi chú cách đọc nguồn (người viết)”. KHÔNG gõ mốc 'số có đến ngày X' "
                "ở đây — mốc đó tự sinh từ sổ nguồn (data_manifest.json); gõ thêm là có hai "
                "mốc trái nhau trên cùng trang, và cổng kiểm chặn khi mốc gõ tay cũ hơn dữ "
                "liệu quá 7 ngày.",
        "aso": [],
        "paid": [],
        "overview": [],
    },
    "seasonal": {
        "_doc": "Mốc mùa vụ dùng để khử mùa khi so liền kỳ. Ngày phải lấy từ nguồn CÓ NGÀY "
                "(trang chính thức của kỳ thi / lịch nghỉ lễ quốc gia) và kiểm thứ trong tuần.",
        "label": "",
        "date": "",
        "prev_year_date": "",
        "note": "",
        "none_reason": "",
    },
    "fx_usd_vnd": {
        "_doc": "Tỷ giá bình quân từng kỳ, lấy bằng: python scripts/fx_rate.py --avg <từ> <đến>. "
                "Bảng của tab Paid giữ đơn vị gốc từng kênh; tỷ giá dùng cho card + chart tỷ "
                "trọng chi của tab đó, và cho TOÀN BỘ số tiền của tab Overview (tab đó phải "
                "cộng được chi của nhiều kênh khác đơn vị mới ra chi phí trên mỗi user).",
        "cur": None, "pop": None, "yoy": None, "weeks": {},
    },
    "slice_states": {
        "_doc": "Lát chưa có số vì lý do NGOÀI dữ liệu (app mới mở báo cáo, store chưa sinh số). "
                "Khoá: 'MÃDỰÁN|Store|ThịTrường', dùng * cho mọi.",
    },
    "excluded_campaigns": [],
    "aso_ops": [],
    "aso_obs": [],
    "paid_ops": [],
    "paid_obs": [],
}


def path_for(week: str) -> Path:
    return REPORT_DIR / week / "week-notes.json"


def _strip_doc(obj):
    if isinstance(obj, dict):
        return {k: _strip_doc(v) for k, v in obj.items() if k != "_doc"}
    if isinstance(obj, list):
        return [_strip_doc(x) for x in obj]
    return obj


DATE_RX = re.compile(r"(\d{2}/\d{2}/\d{4}|\d{4}-\d{2}-\d{2})")


def _as_date(s):
    """Nhận cả `dd/mm/yyyy` (cách viết của sổ ghi chú) và `yyyy-mm-dd`."""
    s = (s or "").strip()
    for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            continue
    return None


WD_VI = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy", "Chủ nhật"]


def validate(data: dict, week: str, P=None) -> list:
    """Soi NỘI DUNG sổ ghi chú, không chỉ soi trường có mặt hay không.

    Vì sao cần: bản cũ chỉ đòi 3 trường (`week`, `report_date`, `requested_by`); mọi
    thứ còn lại để trống vẫn dựng ra bản "xanh cổng kiểm". Nhưng hợp đồng cấu trúc
    lại bắt buộc: mỗi dòng nguồn phải có mốc ngày · phải có mốc mùa vụ để khử mùa ·
    mỗi thao tác phải có nguồn bản ghi · phải có tỷ giá cho thẻ tỷ trọng chi. Không
    kiểm những thứ đó thì chất lượng tuần này khác tuần khác mà cổng vẫn xanh.

    Trả danh sách vấn đề (rỗng = đạt).
    """
    err = []

    for k in REQUIRED:
        if not data.get(k):
            err.append(f"thiếu trường bắt buộc `{k}`")
    if data.get("week") and data["week"] != week:
        err.append(f"ghi week={data['week']!r} nhưng đang chạy tuần {week!r}")
    if data.get("report_date") and not _as_date(data["report_date"]):
        err.append(f"`report_date` = {data['report_date']!r} không đọc được (dd/mm/yyyy)")

    # ── mốc mùa vụ: phải có, hoặc phải nói RÕ vì sao tuần này không có ────────
    sea = data.get("seasonal") or {}
    has_reason = bool((sea.get("none_reason") or "").strip())
    if not (sea.get("label") and sea.get("date")):
        if not has_reason:
            err.append("`seasonal` chưa khai: cần `label` + `date` (+ `prev_year_date`), "
                       "hoặc khai `none_reason` nói rõ tuần này không có mốc mùa vụ nào")
    # Khai `none_reason` KHÔNG được miễn soi ngày: nếu trong file vẫn còn ngày thì ngày đó
    # sẽ đi vào phần diễn giải mùa vụ, và một ngày gõ sai năm/sai tháng trôi qua cổng.
    if has_reason and (str(sea.get("date") or "").strip() or str(sea.get("label") or "").strip()):
        err.append("`seasonal` khai CẢ `none_reason` LẪN `label`/`date` — mâu thuẫn: kỳ này có "
                   "mốc mùa vụ thì bỏ `none_reason`, không có thì xoá `label`/`date`")
    if str(sea.get("date") or "").strip() or str(sea.get("prev_year_date") or "").strip():
        d0 = _as_date(sea["date"])
        if d0 is None:
            err.append(f"`seasonal.date` = {sea['date']!r} không đọc được (dd/mm/yyyy)")
        d1 = _as_date(sea.get("prev_year_date") or "")
        if sea.get("prev_year_date") and d1 is None:
            err.append(f"`seasonal.prev_year_date` = {sea['prev_year_date']!r} không đọc được")
        # Biên rộng 21 ngày ở cả hai đầu: mốc mùa vụ hợp lệ có thể nằm NGAY SAU tuần
        # đang xét (giải thích nhịp tuần tới) hoặc ngay trước cửa sổ. Cái cần bắt là
        # gõ SAI NĂM / SAI THÁNG — lệch cỡ đó thì vượt xa biên này.
        if d0 and P is not None:
            lo, hi = P.trend_from - timedelta(days=21), P.cur[1] + timedelta(days=21)
            if not (lo <= d0 <= hi):
                err.append(f"`seasonal.date` {sea['date']} lệch quá xa cửa sổ đang xét "
                           f"({P.trend_from} → {P.cur[1]}, biên ±21 ngày) — kiểm lại năm/tháng")
        if d0 and d1 and P is not None:
            lo = P.yoy[0] - timedelta(days=28)
            hi = P.yoy[1] + timedelta(days=28)
            if not (lo <= d1 <= hi):
                err.append(f"`seasonal.prev_year_date` {sea['prev_year_date']} không nằm quanh "
                           f"kỳ cùng kỳ ({P.yoy[0]} → {P.yoy[1]}, biên ±28 ngày)")
        if d0 and d1 and abs((d0 - d1).days - 365) > 40:
            err.append(f"`seasonal.date` và `prev_year_date` cách nhau "
                       f"{(d0 - d1).days} ngày — mốc cùng kỳ năm trước phải cách ~365 ngày")

    # ── tỷ giá: thẻ tỷ trọng chi quy về một đơn vị nên thiếu là số sai, không trống ──
    fx = data.get("fx_usd_vnd") or {}
    for k in ("cur", "pop"):
        v = fx.get(k)
        if not isinstance(v, (int, float)) or not v or v <= 0:
            err.append(f"`fx_usd_vnd.{k}` chưa có số dương — lấy bằng "
                       "`python scripts/fx_rate.py --avg <từ> <đến>`")

    # ── dòng nguồn do người viết ──────────────────────────────────────────────
    # KHÔNG đòi mỗi dòng phải có mốc ngày: nhiều dòng ở đây là ghi chú CÁCH ĐỌC
    # (“thao tác gian hàng đọc từ ghi chú phát hành…”), không phải một bản xuất có
    # mốc. Mốc “số có đến ngày X” giờ do sổ nguồn tự sinh (`manifest.source_lines`)
    # và được cổng kiểm soi trên dữ liệu đã dựng. Ở đây chỉ chặn dòng rỗng.
    src = data.get("sources") or {}
    for tab in ("aso", "paid", "overview"):
        for i, line in enumerate(src.get(tab) or []):
            if not str(line or "").strip():
                err.append(f"`sources.{tab}[{i}]` là dòng rỗng")

    # ── thao tác: KHÔNG có nguồn bản ghi thì không được vào bảng thao tác ────
    for field, need in (("aso_ops", ("date", "label")), ("paid_ops", ("date", "label", "channel"))):
        for i, it in enumerate(data.get(field) or []):
            if not isinstance(it, dict):
                err.append(f"`{field}[{i}]` không phải một mục có trường")
                continue
            for k in need:
                if not str(it.get(k) or "").strip():
                    err.append(f"`{field}[{i}]` thiếu `{k}`")
            s = str(it.get("src") or "").strip()
            if not s:
                err.append(f"`{field}[{i}]` thiếu `src` (nguồn bản ghi) — "
                           f"{str(it.get('label'))[:50]!r}. Không có bản ghi thì chuyển sang "
                           f"`{field.replace('_ops', '_obs')}`")
            elif "suy từ" in s.lower():
                err.append(f"`{field}[{i}]` có `src` = {s[:50]!r}: thứ suy từ chỉ số phải nằm ở "
                           f"`{field.replace('_ops', '_obs')}`, không phải bảng thao tác")

    # ── quan sát: cũng cần ngày + nhãn (nguồn thì được phép là suy diễn) ─────
    for field in ("aso_obs", "paid_obs"):
        for i, it in enumerate(data.get(field) or []):
            if not isinstance(it, dict):
                err.append(f"`{field}[{i}]` không phải một mục có trường")
                continue
            for k in ("date", "label"):
                if not str(it.get(k) or "").strip():
                    err.append(f"`{field}[{i}]` thiếu `{k}`")

    for i, c in enumerate(data.get("excluded_campaigns") or []):
        if not str(c if isinstance(c, str) else (c.get("name") if isinstance(c, dict) else "")).strip():
            err.append(f"`excluded_campaigns[{i}]` rỗng")

    return err


def seasonal_weekday_note(data: dict) -> str | None:
    """Câu in ra để người làm tự soi thứ trong tuần của hai mốc mùa vụ.

    KHÔNG tự phán đúng/sai: kỳ thi theo quy luật (Chủ nhật) thì hai năm phải cùng thứ,
    còn lễ theo ngày dương (13/08) thì lệch thứ là bình thường. Máy in ra, người quyết.
    """
    sea = data.get("seasonal") or {}
    d0, d1 = _as_date(sea.get("date") or ""), _as_date(sea.get("prev_year_date") or "")
    if not (d0 and d1):
        return None
    same = "cùng thứ" if d0.weekday() == d1.weekday() else "KHÁC thứ"
    return (f"Mốc mùa vụ “{sea.get('label')}”: {sea['date']} là {WD_VI[d0.weekday()]}, "
            f"{sea['prev_year_date']} là {WD_VI[d1.weekday()]} ({same}). "
            "Sự kiện theo quy luật (kỳ thi Chủ nhật) phải cùng thứ; lễ theo ngày dương thì không.")


def load(week: str, strict: bool = True, P=None) -> dict:
    p = path_for(week)
    if not p.exists():
        raise SystemExit(
            f"Thiếu sổ ghi chú tuần: {p.relative_to(REPORT_DIR.parent.parent).as_posix()}\n"
            f"Tạo bằng: python scripts/ua_weekly/notes.py --new {week}"
        )
    data = _strip_doc(json.loads(p.read_text(encoding="utf-8")))
    for k, v in TEMPLATE.items():
        data.setdefault(k, _strip_doc(v))
    if strict:
        err = validate(data, week, P)
        if err:
            lines = "\n".join(f"   · {e}" for e in err)
            raise SystemExit(f"{p.name} chưa đạt ({len(err)} điểm):\n{lines}")
    return data


def new(week: str) -> Path:
    P = Period.from_iso_week(week)
    p = path_for(P.label)
    if p.exists():
        raise SystemExit(f"Đã có {p} — không ghi đè.")
    p.parent.mkdir(parents=True, exist_ok=True)
    tpl = json.loads(json.dumps(TEMPLATE, ensure_ascii=False))
    tpl["week"] = P.label
    p.write_text(json.dumps(tpl, ensure_ascii=False, indent=2), encoding="utf-8")
    return p


def main() -> int:
    utf8_stdout()
    ap = argparse.ArgumentParser(description="Sổ ghi chú tuần của báo cáo UA")
    ap.add_argument("--new", metavar="TUẦN", help="tạo file trống cho tuần (vd 2026-W29)")
    ap.add_argument("--check", metavar="TUẦN", help="kiểm file của tuần đã đủ trường chưa")
    a = ap.parse_args()
    if a.new:
        print("Đã tạo", new(a.new))
        return 0
    if a.check:
        P = Period.from_iso_week(a.check)
        d = load(a.check, P=P)
        note = seasonal_weekday_note(d)
        print(f"OK {a.check} | {len(d['aso_ops'])} thao tác ASO · {len(d['aso_obs'])} sự kiện ASO"
              f" · {len(d['paid_ops'])} thao tác paid · {len(d['excluded_campaigns'])} chiến dịch bị loại")
        if note:
            print("  ·", note)
        return 0
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
