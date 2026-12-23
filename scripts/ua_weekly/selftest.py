#!/usr/bin/env python3
"""Bộ tự kiểm của báo cáo tuần UA — chứng minh cổng kiểm THẬT SỰ bắt được vi phạm.

    python scripts/ua_weekly/selftest.py --week 2026-W28
    python scripts/ua_weekly/selftest.py --week 2026-W28 --fast   # bỏ nhóm dựng-lại

Vì sao cần bộ này. Một cổng kiểm xanh không nói gì cả nếu chưa ai chứng minh nó biết
đỏ. Cổng cũ là ví dụ: nó tìm chuỗi văn bản nằm trong khuôn trang, nên luôn xanh, và
không ai phát hiện suốt thời gian nó chạy. Cách duy nhất để tin một cổng là ĐỤC LỖ
có chủ ý rồi xem nó có kêu — mỗi phép đột biến dưới đây là một điều khoản của hợp
đồng cấu trúc bị phá đúng một chỗ.

Bốn nhóm:

  A · TẤT ĐỊNH   — sắp file theo tên không phụ thuộc giờ sửa / thứ tự đầu vào;
                   dựng hai lần cùng dữ liệu ra kết quả giống nhau từng byte.
  B · ĐỘT BIẾN KHUÔN   — 10 phép phá cấu trúc trang (có 3 phép riêng cho tab
                   Overview), cổng phải đỏ.
  C · ĐỘT BIẾN DỮ LIỆU — 8 phép phá luật bằng chứng / kỳ so sánh / sổ nguồn / ô chọn.
  D · ĐỘT BIẾN SỔ GHI CHÚ — 11 phép bỏ trống thứ hợp đồng bắt buộc.
  E · MỐC ĐỘ PHỦ — 2 phép: đỏ khi mốc người viết đã cũ, KHÔNG báo oan ngày văn xuôi.

Mỗi phép chạy trong thư mục tạm, KHÔNG đụng bản thật.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
from datetime import date
from pathlib import Path

import gate
import notes as notes_mod
import render
from common import REPORT_DIR, name_order, name_window, utf8_stdout
from period import Period

utf8_stdout()

PASS, FAIL = "✓", "✗"
_results: list = []


def rec(group: str, name: str, ok: bool, detail: str = "") -> bool:
    _results.append((group, name, ok, detail))
    print(f"  {PASS if ok else FAIL} [{group}] {name}" + (f" — {detail}" if detail and not ok else ""))
    return ok


# ══════════════════════════════════════════════ A · tất định
def test_name_window() -> None:
    cases = [
        ("x_2026-07-01_2026-07-31.csv", (date(2026, 7, 1), date(2026, 7, 31))),
        ("x_ongoing_2026-07-01_latest.csv", (date(2026, 7, 1), date.max)),
        ("x_api_2026-04_2026-06.csv", (date(2026, 4, 1), date(2026, 6, 30))),
        ("x_api_2025-01_latest.csv", (date(2025, 1, 1), date.max)),
        ("x_2025_Q1-2026.csv", (date(2025, 1, 1), date(2026, 12, 31))),
        ("x_khong_co_ngay.csv", None),
    ]
    bad = [(n, name_window(n), want) for n, want in cases if name_window(n) != want]
    rec("A", "đọc được cửa sổ ngày từ 5 dạng tên file", not bad, str(bad[:2]))


def test_name_order_stable(tmp: Path) -> None:
    """Xáo trộn thứ tự đầu vào VÀ giờ sửa file — thứ tự ra phải y nguyên."""
    import random
    names = ["m_2025_Q1-2026.csv", "m_api_2025-01_latest.csv", "m_api_2026-04_2026-06.csv",
             "m_api_ongoing_2026-06-24_2026-07-14.csv", "m_api_ongoing_2026-07-01_2026-07-31.csv",
             "m_api_ongoing_2026-07-01_latest.csv", "m_api_ongoing_2026-08-01_2026-08-05.csv"]
    d = tmp / "order"
    d.mkdir(parents=True, exist_ok=True)
    paths = []
    for n in names:
        p = d / n
        p.write_text("x", encoding="utf-8")
        paths.append(str(p))
    base = [Path(x).name for x in name_order(paths)]

    rng = random.Random(7)
    outs = []
    for round_ in range(4):
        shuffled = paths[:]
        rng.shuffle(shuffled)
        # đổi giờ sửa file theo hướng NGƯỢC LẠI thứ tự đúng — nếu code còn dùng mtime
        # thì đây là lúc nó lộ ra
        for i, p in enumerate(reversed(base)):
            os.utime(d / p, (1_700_000_000 + i * 1000, 1_700_000_000 + i * 1000))
        outs.append([Path(x).name for x in name_order(shuffled)])
    ok = all(o == base for o in outs)
    rec("A", "thứ tự gộp file không phụ thuộc giờ sửa / thứ tự đầu vào", ok,
        f"base={base} khác={[o for o in outs if o != base][:1]}")

    # bản pull lại cho cửa sổ GẦN hơn phải được áp SAU (thắng ở ngày nó phủ)
    i_hist = base.index("m_2025_Q1-2026.csv")
    i_late = base.index("m_api_ongoing_2026-07-01_latest.csv")
    rec("A", "bản pull lại gần đây áp sau bản lịch sử dài",
        i_hist < i_late, f"lịch sử ở {i_hist}, bản mới ở {i_late}")


def _build_into(week: str, out: Path) -> None:
    import importlib
    for name in ("build_aso", "build_paid", "build_ov", "ops_aso", "ops_paid",
                 "short_paid"):
        rc = importlib.import_module(name).main(["--week", week, "--out", str(out)])
        assert rc == 0, f"chặng {name} lỗi"
    rc = importlib.import_module("render").main(["--week", week, "--dir", str(out)])
    assert rc == 0, "chặng render lỗi"


def test_determinism(week: str, tmp: Path) -> None:
    """Dựng hai lần từ cùng dữ liệu → mọi file ra phải giống nhau từng byte."""
    a, b = tmp / "det_a", tmp / "det_b"
    for d in (a, b):
        d.mkdir(parents=True, exist_ok=True)
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        _build_into(week, a)
        _build_into(week, b)
    files = sorted(p.name for p in a.glob("*") if p.is_file())
    diff = [f for f in files
            if not (b / f).exists() or (a / f).read_bytes() != (b / f).read_bytes()]
    # Hai khoá VÔ HẠI được phép khác giữa hai lượt dựng — bỏ qua đúng chúng, không hơn:
    #   · data_manifest.json → danh sách "đã bị ghi lại" (lần 2 so với chính lần 1);
    #   · *_slices.json      → `_provenance.built_at`, tức GIỜ DỰNG. Phần còn lại của sổ
    #     nguồn (đường dẫn, mã băm, số byte, băm cây bộ dựng) VẪN bị so từng ký tự, nên
    #     phép kiểm này vẫn bắt được mọi thứ nó vốn bắt: hai lượt dựng đọc hai tập file
    #     khác nhau là đỏ ngay.
    import manifest as _mf

    def _no_built_at(d):
        p = (d or {}).get(_mf.PROV_KEY)
        if isinstance(p, dict):
            p.pop("built_at", None)
        return d

    real = []
    for f in diff:
        if f == "data_manifest.json":
            ja = json.loads((a / f).read_text(encoding="utf-8")).get("stages")
            jb = json.loads((b / f).read_text(encoding="utf-8")).get("stages")
            if ja != jb:
                real.append(f)
        elif f.endswith("_slices.json"):
            ja = _no_built_at(json.loads((a / f).read_text(encoding="utf-8")))
            jb = _no_built_at(json.loads((b / f).read_text(encoding="utf-8")))
            if ja != jb:
                real.append(f)
        else:
            real.append(f)
    rec("A", f"dựng lại cùng dữ liệu ra kết quả giống nhau ({len(files)} file)",
        not real, f"khác: {real}")


# ══════════════════════════════════════════════ khung chạy đột biến
class Sandbox:
    """Bản sao thư mục tuần trong ổ tạm — đục lỗ ở đây, không đụng bản thật."""

    def __init__(self, src: Path, tmp: Path, tag: str):
        self.dir = tmp / f"mut_{tag}"
        if self.dir.exists():
            shutil.rmtree(self.dir)
        shutil.copytree(src, self.dir)
        for f in ("gate.json", "GATE-FAILED.md", "build-stamp.json"):
            (self.dir / f).unlink(missing_ok=True)

    @property
    def html(self) -> Path:
        return self.dir / gate.HTML_NAME

    def load(self, name: str) -> dict:
        return json.loads((self.dir / name).read_text(encoding="utf-8"))

    def save(self, name: str, obj) -> None:
        (self.dir / name).write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")

    def rerender(self, week: str) -> None:
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            render.main(["--week", week, "--dir", str(self.dir)])

    def run_gate(self, notes: dict, deep: bool, slices: int = 0) -> list:
        err = gate.check_shell(self.html.read_text(encoding="utf-8"), render.anchors())
        err += gate.check_data(self.dir, notes)
        if deep:
            derr, _ = gate.check_dom(self.html, self.dir, render.SECTIONS, max_slices=slices)
            err += derr
        return err


def mut(group: str, name: str, src: Path, tmp: Path, week: str, notes: dict,
        fn, deep: bool = False, tag: str | None = None, slices: int = 0) -> None:
    """Áp một phép đột biến rồi đòi cổng phải ĐỎ.

    `slices=0` = soi mọi lát ở tầng trang thật. Cần thiết cho các phép phá bảng thao
    tác: nhiều lát không có thao tác nào nên soi vài lát đầu có thể không gặp bảng đó.
    """
    sb = Sandbox(src, tmp, tag or f"{group}{len(_results)}")
    try:
        fn(sb)
    except Exception as e:                                     # pragma: no cover
        rec(group, name, False, f"không áp được phép đột biến: {e}")
        return
    err = sb.run_gate(notes, deep=deep, slices=slices)
    rec(group, name, bool(err), "cổng vẫn XANH — không bắt được vi phạm này")


# ══════════════════════════════════════════════ B · đột biến khuôn
def group_b(src: Path, tmp: Path, week: str, notes: dict) -> None:
    def drop_src_col(sb):
        t = sb.html.read_text(encoding="utf-8")
        sb.html.write_text(t.replace("'Ngày','Thao tác','Nguồn bản ghi'", "'Ngày','Thao tác'"),
                           encoding="utf-8")

    def swap_sections(sb):
        t = sb.html.read_text(encoding="utf-8")
        a = render.view_html("aso")
        secs = a.split("\n\n")
        assert len(secs) == 3
        sb.html.write_text(t.replace(a, "\n\n".join([secs[0], secs[2], secs[1]])), encoding="utf-8")

    def dup_section(sb):
        t = sb.html.read_text(encoding="utf-8")
        one = render.view_html("aso").split("\n\n")[0]
        sb.html.write_text(t.replace(one, one + "\n\n" + one, 1), encoding="utf-8")

    def drop_block(sb):
        t = sb.html.read_text(encoding="utf-8")
        sb.html.write_text(t.replace('<div class="blk"><h3>Sự kiện ngoài</h3>'
                                     '<div id="asoObs"></div></div>', "", 1), encoding="utf-8")

    def nest_obs(sb):
        """Đưa khối quan sát trở lại BÊN TRONG bảng thao tác — lỗi cấu trúc bản cũ."""
        t = sb.html.read_text(encoding="utf-8")
        t = t.replace("document.getElementById('asoObs').innerHTML =",
                      "document.getElementById('acts').insertAdjacentHTML('beforeend',"
                      "'<div class=\"blk\"><h3>Sự kiện ngoài</h3></div>');"
                      "document.getElementById('asoObs').innerHTML =", 1)
        sb.html.write_text(t, encoding="utf-8")

    def swap_sections_ov(sb):
        """Đảo thứ tự mục của tab Overview — tab thứ ba cũng phải bị soi thứ tự."""
        t = sb.html.read_text(encoding="utf-8")
        a = render.view_html("ov")
        secs = a.split("\n\n")
        assert len(secs) == 3
        sb.html.write_text(t.replace(a, "\n\n".join([secs[0], secs[2], secs[1]])), encoding="utf-8")

    def drop_block_ov(sb):
        t = sb.html.read_text(encoding="utf-8")
        blk = '<div class="blk"><h3>Quan sát</h3><div id="ovObs"></div></div>'
        assert t.count(blk) == 1, "không tìm được khối quan sát của tab Overview"
        sb.html.write_text(t.replace(blk, "", 1), encoding="utf-8")

    def blank_ov_obs(sb):
        """Khối quan sát của tab Overview còn tiêu đề nhưng bị dựng RỖNG, không một
        dòng nào nói là “không có quan sát nào” — đúng loại lỗ mà khuôn tĩnh che được."""
        t = sb.html.read_text(encoding="utf-8")
        a = "function goOv(){ovSummary();ovTable();ovCross();ovActs();ovChart();}"
        assert a in t, "không tìm được hàm dựng tab Overview"
        sb.html.write_text(t.replace(
            a, "function goOv(){ovSummary();ovTable();ovCross();ovActs();"
               "document.getElementById('ovObs').innerHTML='';ovChart();}", 1),
            encoding="utf-8")

    def blank_header(sb):
        d = sb.load("aso_slices.json")
        d["meta"]["requested_by"] = ""
        sb.save("aso_slices.json", d)
        sb.rerender(week)

    def empty_period_tables(sb):
        """Hai bảng so sánh còn TIÊU ĐỀ nhưng không còn dòng số nào.

        Đây chính là thứ cổng cũ không thể thấy: chuỗi "So liền kỳ" nằm trong khuôn
        nên luôn tìm ra, dù bảng bên dưới trống trơn.
        """
        t = sb.html.read_text(encoding="utf-8")
        marker = "<tbody>${body(mode)}</tbody>"
        assert marker in t, "không tìm được chỗ dựng thân bảng so sánh"
        sb.html.write_text(t.replace(marker, "<tbody></tbody>", 1), encoding="utf-8")

    mut("B", "bỏ cột “Nguồn bản ghi” khỏi bảng thao tác", src, tmp, week, notes,
        drop_src_col, deep=True, tag="b1", slices=0)
    mut("B", "đảo thứ tự mục 2 và mục 3", src, tmp, week, notes, swap_sections, tag="b2")
    mut("B", "nhân bản một mục thành hai", src, tmp, week, notes, dup_section, tag="b3")
    # slices=0 (soi MỌI lát) cho mọi phép phá thứ của tab ASO/Paid: thứ tự lát bắt
    # đầu bằng tab Overview nên soi vài lát đầu sẽ không gặp tab bị phá → xanh giả.
    mut("B", "xoá hẳn khối “Sự kiện ngoài”", src, tmp, week, notes, drop_block,
        deep=True, tag="b4", slices=0)
    mut("B", "lồng khối quan sát vào trong bảng thao tác", src, tmp, week, notes,
        nest_obs, deep=True, tag="b5", slices=0)
    mut("B", "để trống giá trị “Yêu cầu bởi” ở header", src, tmp, week, notes,
        blank_header, deep=True, tag="b6", slices=2)
    mut("B", "bảng so sánh còn tiêu đề nhưng không còn dòng số", src, tmp, week, notes,
        empty_period_tables, deep=True, tag="b7", slices=0)
    mut("B", "đảo thứ tự mục của tab Overview", src, tmp, week, notes,
        swap_sections_ov, tag="b8")
    mut("B", "xoá một khối của tab Overview", src, tmp, week, notes, drop_block_ov,
        deep=True, tag="b9", slices=2)
    mut("B", "khối quan sát của tab Overview rỗng mà không nói rõ", src, tmp, week, notes,
        blank_ov_obs, deep=True, tag="b10", slices=2)


# ══════════════════════════════════════════════ C · đột biến dữ liệu
def group_c(src: Path, tmp: Path, week: str, notes: dict) -> None:
    def strip_src(sb):
        d = sb.load("paid_ops.json")
        k = next(iter(d["ops"]))
        d["ops"][k][0]["src"] = ""
        sb.save("paid_ops.json", d)

    def infer_as_op_paid(sb):
        d = sb.load("paid_ops.json")
        k = next(iter(d["ops"]))
        d["ops"][k][0]["src"] = "suy từ chi tiêu theo ngày"
        sb.save("paid_ops.json", d)

    def infer_as_op_aso(sb):
        """Tab ASO — bản cổng cũ KHÔNG soi tab này, nên đây là lỗ đã tồn tại.

        Tuần thật dùng để selftest có thể KHÔNG có thao tác ASO nào ghi nhận (sản
        phẩm nhỏ, tuần không ai đụng gian hàng) — `aso_ops.json["ops"]` rỗng thì
        không có gì để đột biến. Tự chèn một mục giả lập trước khi đột biến, để phép
        kiểm không phụ thuộc tuần thật đang có bao nhiêu thao tác.
        """
        d = sb.load("aso_ops.json")
        if not d["ops"]:
            d["ops"]["__selftest__|iOS|US"] = [
                {"date": "2026-01-01", "label": "selftest fixture", "detail": "", "src": "ghi chú thủ công"}
            ]
        k = next(iter(d["ops"]))
        d["ops"][k][0]["src"] = "suy từ chỉ số lượt tải"
        sb.save("aso_ops.json", d)

    def drop_yoy(sb):
        d = sb.load("aso_slices.json")
        for k, v in d["slices"].items():
            if (v or {}).get("state") == "ok":
                v["funnel"].pop("yoy", None)
                break
        sb.save("aso_slices.json", d)

    def kill_manifest(sb):
        (sb.dir / "data_manifest.json").unlink(missing_ok=True)

    def unreachable_paid(sb):
        """Trả ô chọn về cách dựng CŨ (chỉ từ khoá lát ASO) → lát chỉ có số quảng cáo
        biến mất khỏi danh sách chọn. Đây đúng là lỗi đã đo được trên bản cũ."""
        d = sb.load("paid_slices.json")
        k = next(k for k, v in d["slices"].items() if (v or {}).get("state") == "ok")
        d["slices"]["ZZZ|iOS|XX"] = json.loads(json.dumps(d["slices"][k]))
        sb.save("paid_slices.json", d)
        sb.rerender(week)
        t = sb.html.read_text(encoding="utf-8")
        t = t.replace("const keys=[...new Set([...Object.keys(SL),...Object.keys(PAID),"
                      "...Object.keys(D.ov||{})])];",
                      "const keys=Object.keys(SL);", 1)
        assert "const keys=Object.keys(SL);" in t, "không đặt lại được cách dựng ô chọn cũ"
        sb.html.write_text(t, encoding="utf-8")

    def wipe_manifest_dates(sb):
        d = json.loads((sb.dir / "data_manifest.json").read_text(encoding="utf-8"))
        for st in d.get("stages", {}).values():
            for r in st.get("sources", []):
                r["date_min"] = r["date_max"] = None
        (sb.dir / "data_manifest.json").write_text(json.dumps(d, ensure_ascii=False),
                                                   encoding="utf-8")

    def excluded_mismatch(sb):
        """Payload mang một chiến dịch bị loại mà sổ ghi chú KHÔNG khai.

        Đặt `_excluded = []` không phải phép đục lỗ hợp lệ: kỳ nào không có chiến dịch bị
        loại thì sổ và payload vẫn khớp ở 0, cổng xanh là ĐÚNG. Phải làm cho hai bên LỆCH
        nhau mới chứng minh được cổng biết đếm — và lệch theo chiều này cũng là vi phạm
        thật: báo cáo khoe một mục bị loại mà không ai khai.
        """
        d = sb.load("paid_slices.json")
        d["_excluded"] = list(d.get("_excluded") or []) + [
            {"campaign": "ZZZ_selftest_excluded", "ly_do": "phép đục lỗ của bộ tự kiểm"}]
        sb.save("paid_slices.json", d)

    mut("C", "thao tác paid không có nguồn bản ghi", src, tmp, week, notes, strip_src, tag="c1")
    mut("C", "thao tác paid lấy nguồn là suy diễn", src, tmp, week, notes, infer_as_op_paid, tag="c2")
    mut("C", "thao tác ASO lấy nguồn là suy diễn", src, tmp, week, notes, infer_as_op_aso, tag="c3")
    mut("C", "lát ASO mất kỳ cùng kỳ năm trước", src, tmp, week, notes, drop_yoy, tag="c4")
    mut("C", "xoá sổ nguồn", src, tmp, week, notes, kill_manifest, tag="c5")
    mut("C", "lát Paid có số nhưng không chọn được", src, tmp, week, notes,
        unreachable_paid, deep=True, tag="c6", slices=2)
    mut("C", "sổ nguồn không còn mốc “số có đến ngày X”", src, tmp, week, notes,
        wipe_manifest_dates, tag="c7")
    def axis_mismatch(sb):
        """Một file lát khai danh sách thị trường khác hai file kia."""
        d = sb.load("paid_slices.json")
        m = dict(d.get("_markets") or {})
        m["named"] = list(m.get("named") or [])[:-1] or ["JP"]
        d["_markets"] = m
        sb.save("paid_slices.json", d)

    def axis_missing(sb):
        """Không file lát nào khai danh sách thị trường của kỳ (bộ dựng cũ)."""
        for name in ("aso_slices.json", "paid_slices.json", "ov_slices.json"):
            d = sb.load(name)
            d.pop("_markets", None)
            sb.save(name, d)

    def axis_stray(sb):
        """Một lát mang thị trường ngoài danh sách đã khai."""
        d = sb.load("ov_slices.json")
        k = next(iter(d["slices"]))
        prod, store, _ = k.split("|")
        d["slices"][f"{prod}|{store}|ZW"] = dict(d["slices"][k])
        sb.save("ov_slices.json", d)

    mut("C", "số chiến dịch bị loại ở sổ và ở payload lệch nhau", src, tmp, week, notes,
        excluded_mismatch, tag="c8")
    mut("C", "ba file lát khai ba danh sách thị trường khác nhau", src, tmp, week, notes,
        axis_mismatch, tag="c9")
    mut("C", "không file lát nào khai danh sách thị trường của kỳ", src, tmp, week, notes,
        axis_missing, tag="c10")
    mut("C", "lát mang thị trường ngoài danh sách của kỳ", src, tmp, week, notes,
        axis_stray, tag="c11")


# ══════════════════════════════════════════════ D · đột biến sổ ghi chú
def group_d(week: str, notes: dict) -> None:
    P = Period.from_iso_week(week)

    def op(d: dict, field: str) -> dict:
        """Mục thao tác đầu tiên; tuần không khai mục nào thì tạo một mục hợp lệ để đục.

        Cần thiết vì có tuần `paid_ops` rỗng — phép kiểm phải chạy được ở mọi tuần,
        không phụ thuộc tuần đó tình cờ có bao nhiêu mục.
        """
        lst = d.setdefault(field, [])
        if not lst:
            base = {"date": "2026-08-05", "label": "Mục dựng để tự kiểm",
                    "src": "change history của kênh"}
            if field == "paid_ops":
                base["channel"] = "Google Ads"
            lst.append(base)
        return lst[0]

    def check(name: str, fn) -> None:
        d = json.loads(json.dumps(notes, ensure_ascii=False))
        fn(d)
        err = notes_mod.validate(d, week, P)
        rec("D", name, bool(err), "sổ ghi chú vẫn được coi là ĐẠT")

    rec("D", "sổ ghi chú thật của tuần này ĐẠT",
        not notes_mod.validate(notes, week, P), str(notes_mod.validate(notes, week, P)[:2]))
    check("bỏ trống mốc mùa vụ (không khai none_reason)",
          lambda d: d.update(seasonal={"label": "", "date": ""}))
    check("mốc mùa vụ gõ sai năm",
          lambda d: d["seasonal"].update(date="05/07/2024"))
    check("mốc cùng kỳ năm trước lệch hẳn khỏi kỳ",
          lambda d: d["seasonal"].update(prev_year_date="06/01/2025"))
    check("thiếu tỷ giá kỳ hiện tại", lambda d: d["fx_usd_vnd"].update(cur=None))
    check("thao tác ASO trong sổ không khai nguồn",
          lambda d: op(d, "aso_ops").update(src=""))
    check("thao tác paid trong sổ khai nguồn là suy diễn",
          lambda d: op(d, "paid_ops").update(src="suy từ chi tiêu"))
    check("mục thao tác thiếu ngày", lambda d: op(d, "aso_ops").update(date=""))
    check("mục thao tác paid thiếu kênh", lambda d: op(d, "paid_ops").update(channel=""))
    check("dòng nguồn rỗng", lambda d: d["sources"]["aso"].append("  "))
    check("`report_date` không đọc được", lambda d: d.update(report_date="22 thg 8"))


def group_e(src: Path, tmp: Path, week: str, notes: dict) -> None:
    """Mốc "số có đến ngày X" trong dòng người viết bị cũ so với dữ liệu thật."""
    import copy

    def stale(sb):
        pass  # không đục file, chỉ đục sổ ghi chú truyền vào

    sb = Sandbox(src, tmp, "e1")
    nt = copy.deepcopy(notes)
    nt.setdefault("sources", {}).setdefault("aso", []).append(
        "App Store Connect — bản xuất theo ngày; số có đến 01/01/2026")
    err = sb.run_gate(nt, deep=False)
    rec("E", "dòng nguồn người viết ghi mốc đã cũ 7 tháng", bool(err),
        "cổng vẫn XANH — không bắt được mốc cũ")

    sb2 = Sandbox(src, tmp, "e2")
    nt2 = copy.deepcopy(notes)
    nt2.setdefault("sources", {}).setdefault("paid", []).append(
        "Meta — bản pull API; lát Facebook của file gộp phồng ×2 từ 01/04/2026")
    err2 = sb2.run_gate(nt2, deep=False)
    rec("E", "ngày văn xuôi (không phải mốc độ phủ) KHÔNG bị báo oan", not err2,
        f"bị báo oan: {err2[:1]}")


# ══════════════════════════════════════════════ chạy
def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Tự kiểm bộ dựng báo cáo tuần UA")
    ap.add_argument("--week", default=None, help="tuần ISO đã dựng, vd 2026-W28")
    ap.add_argument("--fast", action="store_true", help="bỏ nhóm dựng-lại (nhóm A chậm nhất)")
    a = ap.parse_args(argv)
    P = Period.from_iso_week(a.week) if a.week else Period.latest_complete()
    week = P.label
    src = REPORT_DIR / week
    if not (src / gate.HTML_NAME).exists():
        print(f"Chưa có bản dựng cho {week} — chạy trước: "
              f"python scripts/ua_weekly/run.py --week {week}")
        return 2
    notes = notes_mod.load(week, strict=False)

    tmp = Path(tempfile.mkdtemp(prefix="uaweekly_selftest_"))
    print(f"Tự kiểm báo cáo tuần {week} · bản thật: {src}")
    print(f"Ổ tạm: {tmp}\n")
    try:
        print("A · TẤT ĐỊNH")
        test_name_window()
        test_name_order_stable(tmp)
        if not a.fast:
            test_determinism(week, tmp)

        print("\nA2 · ĐỐI CHỨNG DƯƠNG (bản thật phải XANH)")
        sb = Sandbox(src, tmp, "control")
        err = sb.run_gate(notes, deep=True, slices=0)
        rec("A2", "bản thật qua cả ba tầng cổng", not err, str(err[:3]))

        print("\nB · ĐỘT BIẾN KHUÔN — cổng phải ĐỎ")
        group_b(src, tmp, week, notes)

        print("\nC · ĐỘT BIẾN DỮ LIỆU — cổng phải ĐỎ")
        group_c(src, tmp, week, notes)

        print("\nD · ĐỘT BIẾN SỔ GHI CHÚ — kiểm tra phải ĐỎ")
        group_d(week, notes)

        print("\nE · MỐC ĐỘ PHỦ — đỏ khi cũ, KHÔNG báo oan ngày văn xuôi")
        group_e(src, tmp, week, notes)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    bad = [r for r in _results if not r[2]]
    print(f"\n{'─' * 72}")
    print(f"Tổng: {len(_results)} phép kiểm · đạt {len(_results) - len(bad)} · chưa đạt {len(bad)}")
    for g, n, _ok, d in bad:
        print(f"  {FAIL} [{g}] {n}" + (f" — {d}" if d else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
