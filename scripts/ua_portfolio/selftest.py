#!/usr/bin/env python3
"""Bộ tự kiểm của báo cáo danh mục UA — chứng minh cổng kiểm THẬT SỰ bắt được vi phạm.

    python scripts/ua_portfolio/selftest.py --period 2026-07
    python scripts/ua_portfolio/selftest.py --period 2026-07 --fast   # bỏ nhóm mở trình duyệt

VÌ SAO CẦN BỘ NÀY. Một cổng kiểm xanh không nói gì cả nếu chưa ai chứng minh nó biết đỏ. Cách duy
nhất để tin một cổng là ĐỤC LỖ có chủ ý rồi xem nó có kêu — mỗi phép đột biến dưới đây phá đúng
MỘT điều khoản của khuôn báo cáo, và cổng phải đỏ đúng ở điều khoản đó.

Bốn nhóm:

  A · TẤT ĐỊNH        — dựng hai lần trên cùng dữ liệu ra kết quả giống nhau từng byte
                        (nếu không thì mọi phép so sánh phiên bản sau này đều vô nghĩa).
  B · ĐỘT BIẾN KHUÔN  — 6 phép phá cấu trúc trang (mất chương, đổi tên, nhân đôi, hai tab cùng mở,
                        mất ngăn ngôn ngữ, ngăn có dữ liệu mà dựng rỗng).
  C · ĐỘT BIẾN DỮ LIỆU — 8 phép phá luật số (mất mẫu số, tỉ trọng vượt 100% không nhãn, user và chi
                        lệch đối soát chéo, lấy 0 làm số đo, mất kỳ so sánh, so kỳ trên số giả định,
                        mất chip giả định) + 3 phép bỏ trống sổ ghi chú.
  D · ĐỘT BIẾN TRANG THẬT — 3 phép làm hỏng thứ chỉ trình duyệt thấy (bấm tab không đổi, đổi nhóm
                        ngôn ngữ không lọc, trang cuộn ngang ở 390px).
  E · CỔNG CHẶN TÁI DIỄN — một phép đục lỗ cho mỗi phép (9)–(19) của `gate.check_recur`, cộng BỐN
                        PHÉP DƯƠNG. Phép dương có vì một luật im lặng bỏ qua trông y hệt một luật
                        đang chạy tốt: neo chương trỏ sai chỗ, hoặc kỳ này không có ca nào để soi,
                        thì cổng vẫn xanh mà chưa kiểm gì. Ba phép đục lỗ ở nhóm B và C từng tắt
                        đúng theo cách đó khi cấu trúc trang đổi (25/08/2026) — neo bây giờ đọc từ
                        `blocks.STRUCTURE`/`gate.ASA_CHAP`, không gõ tay.

Không phép nào ghi vào bản thật: mọi đột biến chạy trên chuỗi HTML trong bộ nhớ hoặc file tạm.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analysis as A  # noqa: E402
import common as C  # noqa: E402
import blocks as B  # noqa: E402
import data as D  # noqa: E402
import gate as G  # noqa: E402
import run as RUN  # noqa: E402

PASS, FAILM = "✓", "✗"
_res: list = []


def rec(group: str, name: str, ok: bool, detail: str = "") -> bool:
    _res.append((group, name, ok, detail))
    print(f"  {PASS if ok else FAILM} [{group}] {name}" + (f" — {detail}" if detail and not ok else ""))
    return ok


def expect_red(group: str, name: str, errs: list, want: str) -> bool:
    """Đột biến phải làm cổng đỏ ĐÚNG CHỖ — đỏ vì lý do khác cũng là cổng chưa đúng."""
    hit = [e for e in errs if want in e]
    return rec(group, name, bool(hit),
               "cổng KHÔNG kêu" if not errs else f"đỏ nhưng không phải vì '{want}': {errs[0][:90]}")


# ─────────────────────────────────────────────────────────── nhóm A
def group_a(html: str, ctx: dict) -> None:
    again = B.document(copy.deepcopy(ctx))
    rec("A", "dựng hai lần ra cùng một trang", again == html,
        f"lệch {sum(1 for a, b in zip(again, html) if a != b)} ký tự")


# ─────────────────────────────────────────────────────────── nhóm B
CHAP_C = ('<div class="chapter-anchor"><span class="chapter-number">C</span>'
          '<span class="chapter-em">—</span>')


def group_b(html: str, langs: list, ov: dict) -> None:
    base = G.check_shell(html, langs, ov)
    rec("B", "trang thật sự sạch trước khi đục lỗ", not base,
        f"{len(base)} lỗi có sẵn: {base[0][:80] if base else ''}")

    # 1 · mất một chương
    i = html.find(CHAP_C)
    j = html.find("</h2></div>", i)
    expect_red("B", "mất một chương", G.check_shell(html[:i] + html[j + 11:], langs, ov),
               "chương lệch")

    # 2 · đổi tên chương. Tên lấy TỪ BẢNG KHAI, không gõ lại ở đây: cấu trúc đổi 25/08/2026 và
    #     phép đục lỗ gõ tay tên cũ đã im lặng thành no-op (chuỗi không còn trên trang → không đục
    #     được lỗ nào → cổng "không kêu" mà thật ra chẳng có gì để kêu).
    old_name = B.TIERS[1]
    mut = html.replace(f"<h2>{old_name}</h2>", "<h2>Theo nhóm</h2>", 1)
    expect_red("B", "đổi tên chương", G.check_shell(mut, langs, ov), "chương lệch")

    # 3 · nhân đôi một chương
    mut = html.replace(CHAP_C, CHAP_C + "<h2>Mua có kéo được phần tự đến</h2></div>" + CHAP_C, 1)
    expect_red("B", "nhân đôi một chương", G.check_shell(mut, langs, ov), "chương lệch")

    # 4 · hai tab cùng mở
    mut = html.replace('<section class="panel" id="p2" hidden>',
                       '<section class="panel" id="p2">', 1)
    expect_red("B", "hai tab cùng mở sẵn", G.check_shell(mut, langs, ov), "mở sẵn đúng tab")

    # 5 · mất một ngăn ngôn ngữ
    k = html.find('<div class="langpane" data-l="JA"')
    k2 = html.find('<div class="langpane"', k + 10)
    expect_red("B", "mất một ngăn nhóm ngôn ngữ",
               G.check_shell(html[:k] + html[k2:], langs, ov), "thiếu ngăn")

    # 6 · ngăn CÓ dữ liệu mà dựng khuôn rỗng
    pn = G.panes(html)
    ios = pn["ALL"]["panels"]["p2"]["html"]
    empty = ('<section class="panel" id="p2" hidden><div class="chapter"><div class="chapter-anchor">'
             '<span class="chapter-number">A</span><span class="chapter-em">—</span>'
             '<h2>iOS trong kỳ</h2></div></div></section>')
    expect_red("B", "ngăn có dữ liệu mà dựng rỗng", G.check_shell(html.replace(ios, empty, 1),
                                                                 langs, ov), "chương lệch")

    # 7 · tiêu đề trở lại thành câu nhận định của kỳ
    m = re.search(r"<h1>(.*?)</h1>", html, re.S)
    mut = html.replace(m.group(0), "<h1>Danh mục mất 10% user trong tháng</h1>", 1)
    expect_red("B", "tiêu đề không phải tên báo cáo", G.check_shell(mut, langs, ov),
               "tên báo cáo")

    # 8 · mất một trường trong khối đầu trang
    m = re.search(r"<dt>Ngày báo cáo</dt><dd>.*?</dd>", html, re.S)
    expect_red("B", "mất một trường bắt buộc ở đầu trang",
               G.check_shell(html.replace(m.group(0), "", 1), langs, ov), "cần đúng các trường")

    # 9 · nhãn còn nhưng GIÁ TRỊ rỗng (đúng chỗ cổng phải soi)
    mut = re.sub(r"(<dt>Phân tích bởi</dt><dd>).*?(</dd>)", r"\1\2", html, count=1, flags=re.S)
    expect_red("B", "trường đầu trang còn nhãn mà rỗng giá trị",
               G.check_shell(mut, langs, ov), "bỏ trống")

    # 10 · category không có dữ liệu mà vẫn chọn được
    m = re.search(r'<option value="(\w+)" disabled>', html)
    if m:
        mut = html.replace(m.group(0), f'<option value="{m.group(1)}">', 1)
        expect_red("B", "category không có dữ liệu mà vẫn chọn được",
                   G.check_shell(mut, langs, ov), "vẫn chọn được")
    else:
        rec("B", "category không có dữ liệu mà vẫn chọn được", True,
            "kỳ này mọi category đều có dữ liệu")

    # 11 · mất thanh tìm category
    expect_red("B", "mất thanh tìm category",
               G.check_shell(html.replace('id="catq"', 'id="khong-phai-catq"', 1), langs, ov),
               "thanh tìm")

    # 11b · mục lục lệch cấu trúc (bản sao thứ hai của cấu trúc)
    m = re.search(r'<li><a href="#ch-[^"]+"><span class="n">[^<]+</span>[^<]*</a></li>', html)
    expect_red("B", "mục lục lệch cấu trúc", G.check_shell(html.replace(m.group(0), "", 1),
                                                           langs, ov), "mục lục lệch")

    # 11c · ĐẢO thứ tự hai phần: toàn bộ cùng kỳ nhảy lên trước toàn bộ liền kỳ
    #       (luật bố cục Leader MKT chốt 25/08/2026 — cổng phải bắt được, vì danh sách chương
    #        vẫn khớp bảng khai khi chỉ đảo nhãn phần)
    mut = html.replace('data-part="pop"', "@@", 1).replace('data-part="yoy"', 'data-part="pop"', 1)
    mut = mut.replace("@@", 'data-part="yoy"', 1)
    expect_red("B", "đảo thứ tự phần liền kỳ và cùng kỳ", G.check_shell(mut, langs, ov),
               "thứ tự PHẦN")

    # 11d · mất một thanh mở phần
    m = re.search(r'<div class="partbar" data-part="ref".*?</div>\s*</div>', html, re.S)
    if m:
        expect_red("B", "mất thanh mở phần", G.check_shell(html.replace(m.group(0), "", 1),
                                                           langs, ov), "thứ tự PHẦN")
    else:
        rec("B", "mất thanh mở phần", False, "không tìm thấy thanh phần trong trang")

    # 12 · mất dòng noscript (bản tĩnh không nói gì khi tắt JS)
    expect_red("B", "mất dòng noscript",
               G.check_shell(html.replace("<noscript>", "<div>", 1).replace("</noscript>",
                                                                           "</div>", 1),
                             langs, ov), "noscript")


# ─────────────────────────────────────────────────────────── nhóm C
def group_c(html: str, label: str, ov: dict) -> None:
    base = G.check_data(html, label, ov)
    rec("C", "trang thật sự sạch trước khi đục lỗ", not base,
        f"{len(base)} lỗi có sẵn: {base[0][:90] if base else ''}")

    # 7 · phần trăm mất mẫu số — phải đục vào một Ô BẢNG, vì cổng chỉ soi ô số
    m = re.search(r'<td class="l">[+−-][^<]*<span class="sub">\(n=\d+ lát ghép\)</span></td>',
                  html)
    cut = re.sub(r'<span class="sub">\(n=\d+ lát ghép\)</span>', "", m.group(0))
    expect_red("C", "phần trăm mất mẫu số", G.check_data(html.replace(m.group(0), cut, 1),
                                                         label, ov), "không ghi số lát ghép")

    # 8 · tỉ trọng vượt 100% mà không có nhãn cảnh báo
    m = re.search(r'<td class="r">(\d+),(\d)%</td>', html)
    mut = html[:m.start()] + '<td class="r">140,7%</td>' + html[m.end():]
    expect_red("C", "tỉ trọng vượt 100% không nhãn", G.check_data(mut, label, ov),
               "vượt 100%")

    # 9 · số trên trang lệch lát của bộ báo cáo tuần (đối soát chéo)
    ov2 = copy.deepcopy(ov)
    key = next(k for k, v in ov2["slices"].items()
               if (v or {}).get("state") == "ok"
               and isinstance((v.get("total") or {}).get("cur"), (int, float)))
    ov2["slices"][key]["total"]["cur"] += 5000
    expect_red("C", "số trên trang lệch lát báo cáo tuần", G.check_data(html, label, ov2),
               "lệch tổng lát báo cáo tuần")

    # 9b · chi trên trang lệch bản kéo gốc quá 0,5%
    ov3 = copy.deepcopy(ov)
    key = next(k for k, v in ov3["slices"].items()
               if (v or {}).get("state") == "ok"
               and isinstance((v.get("spend") or {}).get("cur"), (int, float))
               and (v["spend"]["cur"] or 0) > 0)
    ov3["slices"][key]["spend"]["cur"] *= 1.5
    expect_red("C", "chi trên trang lệch bản kéo gốc", G.check_data(html, label, ov3),
               "lệch tổng lát báo cáo tuần")

    # 9c · xoá con số chi chưa ghép được khỏi trang (bỏ im lặng)
    import re as _re
    m = _re.search(r"Chi chưa ghép được với số cửa hàng: <b>?([\d.]+,\d)", html)         or _re.search(r"Chi chưa ghép được với số cửa hàng: ([\d.]+,\d)", html)
    if m:
        expect_red("C", "bỏ im lặng chi chưa ghép được",
                   G.check_data(html.replace(m.group(1), "—"), label, ov), "không ghép được")
    else:
        rec("C", "bỏ im lặng chi chưa ghép được", True, "kỳ này không có chi lẻ ngoài lát cửa hàng")

    # 10 · lấy 0 làm số đo cho thứ chưa đo được
    real_rollups = D.rollups

    def fake(ovx, lang):
        r = real_rollups(ovx, lang)
        if lang == "ALL":
            row = dict(next(iter(r["platform"].values())))
            row["organic_n"] = 0
            row["organic_cur"] = 0.0
            r["platform"]["__thu__"] = row
        return r

    D.rollups = fake
    try:
        expect_red("C", "lấy 0 làm số đo", G.check_data(html, label, ov), "phải để trống")
    finally:
        D.rollups = real_rollups

    # 11 · mất khối so kỳ "cùng kỳ năm trước" của một chương
    m = re.search(r'<div class="cmp" data-cmp="yoy">.*?</div>\s*</div>', html, re.S)
    mut = html.replace(m.group(0), "", 1) if m else html
    expect_red("C", "mất khối so cùng kỳ của một chương", G.check_data(mut, label, ov),
               "khối so kỳ")

    # 11b · đảo thứ tự hai khối so kỳ (cùng kỳ lên trước liền kỳ)
    mut = html.replace('data-cmp="pop"', 'data-cmp="TMP"', 1)
    mut = mut.replace('data-cmp="yoy"', 'data-cmp="pop"', 1)
    mut = mut.replace('data-cmp="TMP"', 'data-cmp="yoy"', 1)
    expect_red("C", "đảo thứ tự hai khối so kỳ", G.check_data(mut, label, ov), "khối so kỳ")

    # 11c · khối so kỳ mất nhận xét
    m = re.search(r'<p class="cmp-note">.*?</p>', html, re.S)
    mut = html.replace(m.group(0), '<p class="cmp-note"></p>', 1)
    expect_red("C", "khối so kỳ mất nhận xét", G.check_data(mut, label, ov), "nhận xét")

    # 11d · nhận xét khối so kỳ mất mẫu số
    m = re.search(r'<p class="cmp-note">(.*?)</p>', html, re.S)
    mut = html.replace(m.group(0), '<p class="cmp-note">Giảm nhiều.</p>', 1)
    expect_red("C", "nhận xét khối so kỳ mất mẫu số", G.check_data(mut, label, ov), "mẫu số")

    # 12 · so kỳ trên số giả định
    mut = html.replace('<span class="sub">chờ số thật</span>', "+12,3%", 1)
    expect_red("C", "so kỳ trên số giả định", G.check_data(mut, label, ov),
               "khối giả định có phép so kỳ")

    # 12b · chương của phần cùng kỳ mang khối liền kỳ (trộn hai trục thời gian trong một chỗ).
    #       Số chương đọc TỪ BẢNG KHAI: neo gõ tay "05" đã trôi khi cấu trúc đổi sang sáu tầng
    #       (05 giờ thuộc phần liền kỳ) nên phép đục lỗ tự tắt mà không ai biết.
    yoy_chap = next(c for c, k in B.CMP_CHAPTERS["overview"].items() if k == "yoy")
    seg = G._chapter_html(G.panes(html)["ALL"]["panels"]["p1"]["html"], yoy_chap) or ""
    if 'data-cmp="yoy"' in seg:
        mut = html.replace(seg, seg.replace('data-cmp="yoy"', 'data-cmp="pop"', 1), 1)
        expect_red("C", "chương phần cùng kỳ mang khối liền kỳ", G.check_data(mut, label, ov),
                   "ĐÚNG MỘT khối so kỳ")
    else:
        rec("C", "chương phần cùng kỳ mang khối liền kỳ", False,
            f"không tìm thấy khối yoy ở chương {yoy_chap}")

    # 12c · MƯỢN SỐ: bảng thị phần của nhóm này bị chép sang nhãn của nhóm kia
    pn = G.panes(html)

    def _asa_body(code):
        h = (pn[code]["panels"].get("p1") or {}).get("html", "")
        sg = G._chapter_html(h, G.ASA_CHAP["overview"]) or ""
        i = sg.find(G.ASA_TITLE)
        m = re.search(r"<tbody>.*?</tbody>", sg[i:], re.S) if i >= 0 else None
        return m.group(0) if m else None

    src, dst = _asa_body("JA"), _asa_body("KO")
    if src and dst and src != dst:
        expect_red("C", "bảng thị phần của nhóm khác bị chép sang", G.check_no_borrow(
            html.replace(dst, src, 1)), "GIỐNG HỆT")
    else:
        rec("C", "bảng thị phần của nhóm khác bị chép sang", False,
            "hai nhóm chưa có bảng thị phần khác nhau để thử")

    # 13 · ô giả định mất chip
    mut = html.replace('<span class="chip mock">GIẢ ĐỊNH</span>', "", 1)
    mut = mut.replace("GIẢ ĐỊNH", "ước lượng")
    expect_red("C", "ô giả định mất chip", G.check_data(mut, label, ov), "thiếu chip GIẢ ĐỊNH")

    # 14-16 · sổ ghi chú bỏ trống
    src = C.NOTES_DIR / f"ua-portfolio_{label}.json"
    notes = json.loads(src.read_text(encoding="utf-8"))
    rec("C", "sổ ghi chú của kỳ đầy đủ", not G.check_notes(label),
        "; ".join(G.check_notes(label))[:120])
    with tempfile.TemporaryDirectory() as td:
        real_dir = C.NOTES_DIR
        C.NOTES_DIR = G.C.NOTES_DIR = Path(td)
        try:
            for name, mutate, want in (
                ("bỏ trống hero", lambda n: n.update(hero_statement=""), "hero_statement"),
                ("sai dạng 'Yêu cầu bởi'", lambda n: n.update(yeu_cau_boi="LuongTD"), "Vị trí - Tên"),
                ("thiếu dòng quyết định", lambda n: n.update(quyet_dinh=n["quyet_dinh"][:1]),
                 "quyet_dinh"),
                # 24/08/2026 — chữ của kỳ ĐỦ trường nhưng viết thành đoạn văn thì vẫn không đọc được
                ("câu dẫn hero thành đoạn văn",
                 lambda n: n.update(hero_lead=" ".join([n["hero_lead"]] * 3)), "'hero_lead' dài"),
                ("hero mất dải số chốt", lambda n: n.update(hero_keys=n["hero_keys"][:2]),
                 "'hero_keys' cần 3–5"),
                ("ô số chốt không có con số",
                 lambda n: n["hero_keys"][0].update(so="giảm mạnh"), "phải là một CON SỐ"),
                ("việc cần quyết trở lại thành đoạn văn",
                 lambda n: n.update(quyet_dinh=[str(x) for x in n["quyet_dinh"]]),
                 "là một đoạn văn"),
                ("cảnh báo mất nhãn đứng đầu",
                 lambda n: n.update(canh_bao=[x.get("noi_dung", "") for x in n["canh_bao"]]),
                 "thiếu 'nhan'"),
            ):
                mut = copy.deepcopy(notes)
                mutate(mut)
                (Path(td) / f"ua-portfolio_{label}.json").write_text(
                    json.dumps(mut, ensure_ascii=False), encoding="utf-8")
                expect_red("C", name, G.check_notes(label), want)
        finally:
            C.NOTES_DIR = G.C.NOTES_DIR = real_dir


def group_c_artifact(ctx: dict) -> None:
    """Bản artifact là một BIẾN ĐỔI của trang nên phải tự chứng minh, không thừa hưởng bản nội bộ.

    24/08/2026: phép cắt khối JS của nút đổi nền khớp nguyên văn cả khối, thêm một dòng vào trong
    khối là phép khớp trượt IM LẶNG — nút bị bỏ mà mã gọi nút vẫn còn, JS chết, bản artifact không
    bấm được tab và mọi chương ở dưới trong suốt. Cổng chỉ soi bản nội bộ nên không thấy.
    """
    doc = B.document(copy.deepcopy(ctx))
    art = RUN.to_artifact(doc)
    # Luật cắt (CSS thừa của .themebtn thì vô hại, không tính): không còn PHẦN TỬ nút, và không
    # còn dòng nào ĐI TÌM nút — chính chỗ đó ném lỗi và giết mọi JS phía sau.
    rec("C", "bản artifact cắt hết dấu vết nút đổi nền",
        'id="tt"' not in art and "getElementById('tt')" not in art and "@themebtn" not in art
        and 'class="themebtn"' not in art)
    for name, broken in (("mất mốc cắt @themebtn", doc.replace("/* @themebtn:start", "/* x:start")),
                         ("mất nút đổi nền", doc.replace('id="tt"', 'id="xx"'))):
        try:
            RUN.to_artifact(broken)
            rec("C", f"artifact: {name} → phải báo lỗi", False, "cắt im lặng, không báo gì")
        except SystemExit:
            rec("C", f"artifact: {name} → phải báo lỗi", True)


# ─────────────────────────────────────────────────────────── nhóm E · cổng chặn tái diễn
# Mỗi phép (9)–(19) của `gate.check_recur` khoá đúng MỘT lỗi đã phát hành 25/08/2026, nên mỗi phép
# phải có một phép đục lỗ chứng minh nó biết đỏ. Kèm bốn phép DƯƠNG: một luật im lặng bỏ qua (vì
# neo trỏ sai chỗ, vì dữ liệu không có ca nào để soi) trông y hệt một luật đang chạy tốt — phép
# dương đo rằng thứ luật đó nói là đang canh THẬT SỰ có mặt trên trang của kỳ này.
def _kw_tbody(pn: dict, code: str) -> str | None:
    seg = G._chapter_html((pn[code]["panels"].get("p2") or {}).get("html", ""), G.ASA_KW_CHAP) or ""
    m = re.search(r"<tbody>.*?</tbody>", seg, re.S)
    return m.group(0) if m else None


def _sov_tbody(pn: dict, code: str, pid: str, chap: str) -> str | None:
    seg = G._chapter_html((pn[code]["panels"].get(pid) or {}).get("html", ""), chap) or ""
    i = seg.find(G.ASA_TITLE)
    m = re.search(r"<tbody>.*?</tbody>", seg[i:], re.S) if i >= 0 else None
    return m.group(0) if m else None


def _why_cells(pn: dict) -> list:
    """[(mã nhóm, nền tảng, thị trường, ô “Vì sao”)] của MỌI ô — kể cả ô không có nhãn tầng 3."""
    out = []
    for code, v in pn.items():
        for pid, plat in G.PLAT_PANELS:
            seg = G._chapter_html((v["panels"].get(pid) or {}).get("html", ""), G.WHY_CHAP) or ""
            if ">Vì sao<" not in seg:
                continue
            out += [(code, plat, m, w) for m, w in G._movers_rows(seg)]
    return out


def group_e(html: str, label: str, ov: dict) -> None:  # noqa: C901
    pn = G.panes(html)
    rolls = {c: D.rollups(ov, c) for c in pn}
    base = G.check_recur(html, label, ov)
    if not rec("E", "trang thật sự sạch trước khi đục lỗ", not base,
               f"{len(base)} lỗi có sẵn: {base[0][:110] if base else ''}"):
        return

    # ── 9 · mã sản phẩm trong cột "Vì sao" không thuộc ô đang xét
    all_codes = set(rolls["ALL"]["product"])
    target = next((c for c in pn
                   if c != "ALL" and (all_codes - set(rolls[c]["product"]))
                   and ">Vì sao<" in pn[c]["html"]), None)
    if target:
        alien = sorted(all_codes - set(rolls[target]["product"]))[0]
        pane_src = pn[target]["html"]
        pane_mut = re.sub(r'(<div class="wrapcell"><div><span class="chip t\d">[^<]*</span>)',
                          r"\1 " + alien + " ·", pane_src, count=1)
        expect_red("E", "(9) cột Vì sao nêu sản phẩm không có trong ô",
                   G.check_why_products(html.replace(pane_src, pane_mut, 1), rolls),
                   "không có lát nào trong ô này")
    else:
        rec("E", "(9) cột Vì sao nêu sản phẩm không có trong ô", False,
            "không có ngăn nào vừa có cột Vì sao vừa thiếu một mã sản phẩm để thử")

    # ── 9b · cột "Vì sao" biến mất hẳn thì phép (9) phải kêu là đang chạy rỗng, không im lặng xanh
    expect_red("E", "(9) không còn ô Vì sao nào để soi",
               G.check_why_products(html.replace(">Vì sao<", ">Lý do<"), rolls),
               "đang chạy rỗng")

    # ── 10 · câu lệnh gợi ý mang --product / kéo app ngoài ngăn
    m = re.search(r'<span class="mono">python [^<]*--apps ([A-Za-z0-9,]+)[^<]*</span>', html)
    if m:
        cmd_pane = next(c for c, v in pn.items() if m.group(0) in v["html"])
        # Mã app lấy từ chính bảng gộp của kỳ, không gõ vào đây: gõ một mã cụ thể là đưa token
        # riêng sản phẩm vào tầng dùng chung, và phép thử sẽ chết ngày mã đó rời danh mục.
        any_code = sorted(all_codes)[0]
        expect_red("E", "(10) câu lệnh gợi ý mang cờ --product",
                   G.check_commands(
                       html.replace(m.group(0),
                                    m.group(0).replace("--apps", f"--product {any_code} --apps"), 1),
                       rolls),
                   "mang cờ --product")
        out = sorted(all_codes - set(rolls[cmd_pane]["product"]))
        if out:
            expect_red("E", "(10) câu lệnh gợi ý kéo app ngoài ngăn",
                       G.check_commands(html.replace(m.group(0),
                                                     m.group(0).replace(m.group(1), out[0]), 1),
                                        rolls),
                       "không thuộc ngăn này")
        else:
            rec("E", "(10) câu lệnh gợi ý kéo app ngoài ngăn", False,
                f"ngăn {cmd_pane} chứa mọi mã sản phẩm nên không có app 'ngoài ngăn' để thử")
    else:
        rec("E", "(10) câu lệnh gợi ý mang cờ --product", False,
            "trang không có câu lệnh gợi ý nào mang --apps để thử")

    # ── 11 · bất biến cộng chi theo kênh + số in trên trang
    apps_of = G._apps_by_group(ov)
    real_cs = D.channel_spend

    def fake_cs(S, ch, apps=None):
        # Dựng lại đúng lỗi 25/08/2026: hàm chỉ cộng được lát ĐẦU TIÊN nên chi "cả danh mục" ra
        # bằng chi của một nhóm (2.370,5 thay vì 27.179,5) — số trông hợp lý, sai 11 lần.
        if apps is None:
            first = sorted(g for g, a in apps_of.items() if a)[0]
            return real_cs(S, ch, apps_of[first])
        return real_cs(S, ch, apps)

    D.channel_spend = fake_cs
    try:
        expect_red("E", "(11) chi cả danh mục ≠ tổng chi các nhóm",
                   G.check_channel_sums(html, label, ov), "≠ tổng các nhóm")
    finally:
        D.channel_spend = real_cs
    m = G._SCOPE_ASA_RE.search(html)
    if m:
        expect_red("E", "(11) số chi trên trang lệch spine paid",
                   G.check_channel_sums(html.replace(m.group(0),
                                                     m.group(0).replace(m.group(1), "2.370,5"), 1),
                                        label, ov),
                   "lệch số cộng từ spine paid")
    else:
        rec("E", "(11) số chi trên trang lệch spine paid", False,
            "không tìm thấy ô chi Apple Search Ads trên trang")

    # ── 12 · ngăn "Tất cả" mất hẳn một nhóm CÓ SỐ (và luôn thể: bỏ ngoại lệ ngăn ALL của phép 8)
    dst = _kw_tbody(pn, "ALL")
    src_code = max((c for c in pn if c != "ALL" and _kw_tbody(pn, c)),
                   key=lambda c: len(_kw_tbody(pn, c) or ""), default=None)
    if dst and src_code and _kw_tbody(pn, src_code) != dst:
        mut = html.replace(dst, _kw_tbody(pn, src_code), 1)
        expect_red("E", "(12) bảng từ khoá ngăn Tất cả chỉ còn một nhóm",
                   G.check_all_pane_union(mut, label, ov), "không có dòng nào của nhóm")
        expect_red("E", "(12) ngăn Tất cả trùng khít bảng của một nhóm",
                   G.check_no_borrow(mut), "GIỐNG HỆT")
    else:
        rec("E", "(12) bảng từ khoá ngăn Tất cả chỉ còn một nhóm", False,
            "chưa có hai bảng từ khoá khác nhau để thử")
    labels = C.lang_groups()
    body = _sov_tbody(pn, "ALL", "p1", G.ASA_CHAP["overview"])
    if body:
        seen = [g for g in labels if ((labels[g].get("label") or g) in body)]
        if len(seen) >= 2:
            a_lb = labels[seen[0]].get("label") or seen[0]
            b_lb = labels[seen[1]].get("label") or seen[1]
            expect_red("E", "(12) bảng thị phần ngăn Tất cả vắng một nhóm có số",
                       G.check_all_pane_union(html.replace(body, body.replace(a_lb, b_lb)), label,
                                              ov),
                       "vắng hẳn nhóm")
        else:
            rec("E", "(12) bảng thị phần ngăn Tất cả vắng một nhóm có số", False,
                "ngăn Tất cả chỉ có một nhóm trong bảng thị phần")
    else:
        rec("E", "(12) bảng thị phần ngăn Tất cả vắng một nhóm có số", False,
            "không tìm thấy bảng thị phần ở ngăn Tất cả")

    # ── 13 · số bản ghi cấp danh mục bị nhân lên theo số thị trường
    m = re.search(r"còn\s+(\d+)\s+bản ghi cấp danh mục", html)
    if m:
        wrong = str(int(m.group(1)) * 5)
        expect_red("E", "(13) bản ghi cấp danh mục đếm nhiều lần",
                   G.check_global_records(html.replace(m.group(0),
                                                       m.group(0).replace(m.group(1), wrong), 1),
                                          label),
                   "bản ghi cấp danh mục, sổ của kỳ có")
        expect_red("E", "(13) câu bản ghi cấp danh mục in hai lần",
                   G.check_global_records(html.replace(m.group(0), m.group(0) + " " + m.group(0), 1),
                                          label),
                   "phải đúng một lần cho mỗi nền tảng")
    else:
        rec("E", "(13) bản ghi cấp danh mục đếm nhiều lần", False,
            "kỳ này không có bản ghi cấp danh mục nào để thử")

    # ── 14 · sổ chữ thiếu trường `cate`
    src_notes = C.NOTES_DIR / f"ua-portfolio_{label}.json"
    notes = json.loads(src_notes.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as td:
        real_dir = C.NOTES_DIR
        C.NOTES_DIR = G.C.NOTES_DIR = Path(td)
        try:
            for name, mutate, want in (
                ("(14) mục sổ chữ thiếu 'cate'",
                 lambda n: n["quyet_dinh"][0].pop("cate", None), "thiếu 'cate'"),
                ("(14) mục sổ chữ khai 'cate' lạ",
                 lambda n: n["canh_bao"][0].update(cate=["KHONG_CO_NHOM_NAY"]),
                 "không có trong sổ nhóm"),
                ("(14) khoảng trống dữ liệu trở lại chuỗi trơn",
                 lambda n: n.update(data_gaps=[str(x) for x in n["data_gaps"]]),
                 "không khai được 'cate'"),
            ):
                mut = copy.deepcopy(notes)
                mutate(mut)
                (Path(td) / f"ua-portfolio_{label}.json").write_text(
                    json.dumps(mut, ensure_ascii=False), encoding="utf-8")
                expect_red("E", name, G.check_notes(label), want)
        finally:
            C.NOTES_DIR = G.C.NOTES_DIR = real_dir

    # ── 15 · chương "Việc cần quyết" giống hệt nhau ở mọi ngăn
    segs = {c: G._chapter_html((pn[c]["panels"].get("p1") or {}).get("html", ""), G.DEC_CHAP)
            for c in pn}
    ref = segs.get("ALL")
    if ref and len([c for c, s in segs.items() if s and s != ref]) >= 1:
        mut = html
        for c, s in segs.items():
            if s and s != ref:
                mut = mut.replace(s, ref, 1)
        expect_red("E", "(15) việc cần quyết trùng khít ở mọi ngăn",
                   G.check_notes_by_cate(mut, label), "trùng khít")
    else:
        rec("E", "(15) việc cần quyết trùng khít ở mọi ngăn", False,
            "các ngăn chưa có chương Việc cần quyết khác nhau để thử")

    # ── 16 · độ dài kỳ gõ cứng
    days = G.period_days(label)
    expect_red("E", "(16) tiêu đề khối liền kỳ sai độ dài kỳ",
               G.check_period_days(html.replace(f"so với {days} ngày liền trước",
                                                f"so với {days + 1} ngày liền trước", 1), label),
               "trong khi kỳ")
    expect_red("E", "(16) không tiêu đề nào nói độ dài kỳ",
               G.check_period_days(html.replace(f"so với {days} ngày liền trước", "so với kỳ trước"),
                                   label),
               "không biết hai kỳ có cùng số ngày")

    # ── 17 · ba luật của ô so kỳ (mẫu mỏng / độ phủ / không so được)
    expect_red("E", "(17) ô không so được vẫn in phần trăm",
               G.check_thin_chips(html.replace('— <span class="chip">không so được</span>',
                                               '−12,3% <span class="chip">không so được</span>', 1)),
               "vẫn in phần trăm")
    m = re.search(r'(<td[^>]*>)((?:(?!</td>).)*?<span class="chip">phủ \d+%</span>)', html, re.S)
    if m:
        expect_red("E", "(17) ô độ phủ thấp vẫn in phần trăm",
                   G.check_thin_chips(html.replace(m.group(0), m.group(1) + "−12,3% " + m.group(2),
                                                   1)),
                   "vẫn in phần trăm")
    else:
        rec("E", "(17) ô độ phủ thấp vẫn in phần trăm", False, "kỳ này không có ô độ phủ thấp")
    thin = next((c for c in G.cells(html)
                 if "mẫu mỏng · n=1" in c and "(n=1 lát ghép)" in c
                 and G.PCT_RE.search(re.sub(r"<[^>]+>", "", c))), None)
    if thin:
        expect_red("E", "(17) ô mẫu mỏng mất chip",
                   G.check_thin_chips(html.replace(
                       thin, thin.replace(' <span class="chip">mẫu mỏng · n=1</span>', ""), 1)),
                   "không có chip mẫu mỏng")
    else:
        rec("E", "(17) ô mẫu mỏng mất chip", False, "kỳ này không có ô nào in % trên đúng 1 lát ghép")

    # ── 18 · chương cùng kỳ mọc cột "Vì sao"
    seg = G._chapter_html((pn["ALL"]["panels"].get("p3") or {}).get("html", ""), G.YOY_MOVERS_CHAP)
    if seg and "<thead>" in seg:
        mut_seg = seg.replace("</tr></thead>", '<th scope="col" class="l">Vì sao</th></tr></thead>',
                              1)
        expect_red("E", "(18) bảng cùng kỳ mọc cột Vì sao",
                   G.check_yoy_no_why(html.replace(seg, mut_seg, 1)), "không tồn tại bản ghi")
    else:
        rec("E", "(18) bảng cùng kỳ mọc cột Vì sao", False,
            f"không tìm thấy bảng ở chương {G.YOY_MOVERS_CHAP}")

    # ── 19 · thêm mã màu mới (trần 18 đã kín)
    expect_red("E", "(19) thêm mã màu mới ngoài trần",
               G.check_palette(html.replace("</style>",
                                            ".x1{color:#a13d7e}.x2{color:#3d7ea1}</style>", 1)),
               "Số mã màu")

    # ── 20 · nhãn "chưa quy được" dán lên ô ĐANG CÓ bản ghi riêng
    #     Đây đúng là lỗi mà bản đầu của phép DƯƠNG (a) không thấy được: nó đếm theo NGĂN, nên dời
    #     nhãn từ ô trống sang ô có bản ghi TRONG CÙNG NGĂN không đổi con số nào của nó.
    t1_cell = next((w for _c, _p, _m, w in _why_cells(pn)
                    if G._T1_MARK in w and G._T3_MARK not in w), None)
    if t1_cell:
        expect_red("E", "(20) ô có bản ghi mà vẫn dán nhãn chưa quy được",
                   G.check_tier3_cells(
                       html.replace(t1_cell, t1_cell.replace('<div>', f'<div>{G._T3_MARK} ', 1), 1),
                       rolls, label),
                   "vừa mang nhãn")
        # 20b · thay hẳn nhãn "có bản ghi" bằng "chưa quy được": vế HTML im lặng (không còn hai nhãn
        #       cạnh nhau) nên chỉ vế đối soát SỔ mới bắt được.
        expect_red("E", "(20) ô có bản ghi bị đổi nhãn thành chưa quy được",
                   G.check_tier3_cells(
                       html.replace(t1_cell, t1_cell.replace(G._T1_MARK, G._T3_MARK), 1),
                       rolls, label),
                   "sổ của kỳ có")
    else:
        rec("E", "(20) ô có bản ghi mà vẫn dán nhãn chưa quy được", False,
            "kỳ này không có ô nào mang nhãn “có bản ghi” để thử")
        rec("E", "(20) ô có bản ghi bị đổi nhãn thành chưa quy được", False,
            "kỳ này không có ô nào mang nhãn “có bản ghi” để thử")

    # ── 20c · ĐỤC VÀO SỔ, KHÔNG ĐỤC VÀO TRANG — đường thứ ba, và là đường dựng lại ĐÚNG lỗi gốc.
    #     Hai đòn trên đổi cái NHÃN trên trang. Lỗi thật ngày 03/09/2026 đi theo chiều ngược lại:
    #     trang giữ nguyên, còn SỔ lớn lên. Kỳ 07/2026 lúc phép cũ ra đời có ĐÚNG MỘT mã sản phẩm
    #     (`ops = ['*','MA']`), nên "ngăn có bản ghi" trùng khít "ô có bản ghi"; commit e030e343  agnostic-ok: ví dụ minh hoạ
    #     đưa sổ lên bảy mã và hai vế rời nhau — 6/9 ô tầng 3 bị phép DƯƠNG cũ đếm thành "lọt".
    #     Đòn này thêm MỘT dòng sổ khớp đúng một ô đang mang nhãn “chưa quy được”, tức làm cho cái
    #     nhãn ấy sai đi mà không chạm một ký tự nào của trang.
    t3 = G.tier3_cells(html)
    hit = None
    for code, plat, market, _why in t3:
        prods = sorted(A.products_in_cell(rolls.get(code) or {}, plat, market))
        if prods:
            hit = (code, plat, market, prods[0])
            break
    if hit is None:
        rec("E", "(20) sổ mọc thêm bản ghi khớp đúng ô đang dán nhãn", False,
            "kỳ này không ô tầng 3 nào có sản phẩm để gán bản ghi")
    else:
        code, plat, market, prod = hit
        real = D.load_slices

        def _fat(_label, _real=real, _k=f"{prod}|{market}|{plat}|Google Ads"):
            S = dict(_real(_label))
            po = json.loads(json.dumps(S["paid_ops"]))
            po.setdefault("ops", {})[_k] = [{"date": "07-15", "weeks": [], "short": "bản ghi dựng "
                                             "riêng cho phép đục lỗ", "detail": "", "src": "test"}]
            S["paid_ops"] = po
            return S

        D.load_slices = _fat
        try:
            expect_red("E", "(20) sổ mọc thêm bản ghi khớp đúng ô đang dán nhãn",
                       G.check_tier3_cells(html, rolls, label), "sổ của kỳ có")
        finally:
            D.load_slices = real

    # ══ BỐN PHÉP DƯƠNG — chứng minh luật thật sự có ca để soi trong kỳ này ══
    # (a) nhãn tầng 3 CÓ bật. Trước 25/08/2026 nhãn "chưa quy được" CHƯA BAO GIỜ hiện (0/5 ô ở cả
    #     sáu ngăn) vì luật cũ lấy phân rã số học — tầng 0, "ai dịch" — thay cho câu "vì sao": ô nào
    #     phân rã sạch cũng bị coi là đã giải thích xong. Cổng xanh, trang thì đang mượn lý do của
    #     sản phẩm khác.
    #     Bản đầu của phép này đo theo NGĂN×nền tảng: "nhãn phải bật ở ngăn không có bản ghi mang mã
    #     sản phẩm của mình, và KHÔNG bật ở ngăn có". Hai vế đó chỉ cùng đúng nhờ hình dạng dữ liệu
    #     lúc viết: sổ bản ghi TẦNG 1 của kỳ 07/2026 khi ấy có ĐÚNG MỘT mã (`MA`), nên ngăn nào có
    #     bản ghi thì có ở mọi thị trường. Từ e030e343 sổ có thêm `HA MJ MTK TG TS`, và một ngăn có
    #     bản ghi ở thị trường này mà không có ở thị trường kia thành chuyện thường — 6/9 ô tầng 3
    #     bị đếm thành "lọt" (ZH/Android PH trống cạnh TH có `HA`; KO/Android Other·IN·MX trống cạnh
    #     VN có `MTK`; MULTI/Android Other·MM trống cạnh US·JP·DE có `TS`). Nhãn là nhãn của Ô, nên
    #     đo lại theo ô: phần "bật ĐÚNG CHỖ" giao cho cổng (20), phép dương chỉ giữ phần cổng không
    #     nói được — kỳ này CÓ ca để soi hay không.
    t3 = G.tier3_cells(html)
    off = G.check_tier3_cells(html, rolls, label)
    rec("E", "DƯƠNG · nhãn tầng 3 có bật, và bật đúng từng ô",
        bool(t3) and not off,
        f"{len(t3)} ô bật nhãn ("
        + (" · ".join(f"{c}/{p}/{m}" for c, p, m, _ in t3[:8]) or "không ô nào") + ")"
        + (f" · {len(off)} ô sai chỗ: {off[0][:110]}" if off else ""))

    # (b) bảng từ khoá ngăn "Tất cả" CÓ đủ các nhóm có số
    active = {k.split("|")[0] for k, s in (ov.get("slices") or {}).items()
              if (s or {}).get("state") == "ok"}
    kw = A.asa_keywords(label, "ALL", sorted(active))
    ngroups = len([g for g, n in (kw.get("n_by_cat") or {}).items() if n]) if kw.get("ready") else 0
    have = len([g for g, s in (kw.get("spend_by_cat") or {}).items() if (s or {}).get("all")])
    rec("E", "DƯƠNG · bảng từ khoá ngăn Tất cả có đủ mọi nhóm có số",
        bool(kw.get("ready")) and have >= 2 and ngroups == have,
        f"{ngroups}/{have} nhóm có dòng trong bảng gộp")

    # (c) chi ASA của ngăn "Tất cả" CÓ bằng tổng các nhóm — và lớn hơn hẳn nhóm lớn nhất, tức nó
    #     thật sự là một phép cộng chứ không phải số của một nhóm đội lốt tổng.
    apps_of = G._apps_by_group(ov)
    S = D.load_slices(label)
    whole = D.channel_spend(S, "asa")
    parts = {g: D.channel_spend(S, "asa", a) for g, a in apps_of.items() if a}
    biggest = max(parts.values()) if parts else 0.0
    rec("E", "DƯƠNG · chi ASA cả danh mục bằng tổng các nhóm",
        abs(whole - sum(parts.values())) <= 0.5 and whole > biggest + 0.5,
        f"cả danh mục {whole:,.1f} · tổng nhóm {sum(parts.values()):,.1f} · nhóm lớn nhất "
        f"{biggest:,.1f}")

    # (d) sổ chữ CÓ mục riêng theo category, và chương "Việc cần quyết" thật sự khác nhau giữa ngăn
    per_cate = [x for f in ("quyet_dinh", "canh_bao") for x in (notes.get(f) or [])
                if isinstance(x, dict) and [c for c in (x.get("cate") or []) if c != "ALL"]]
    uniq = len({s for s in segs.values() if s})
    rec("E", "DƯƠNG · sổ chữ có mục riêng category và các ngăn đọc khác nhau",
        bool(per_cate) and uniq >= 2,
        f"{len(per_cate)} mục riêng category · {uniq} bản chương Việc cần quyết khác nhau")


# ─────────────────────────────────────────────────────────── nhóm D
def group_d(html: str, langs: list, ov: dict) -> None:
    with tempfile.TemporaryDirectory() as td:
        base = Path(td) / "goc.html"
        base.write_text(html, encoding="utf-8")
        errs = G.check_dom(base, langs, ov)
        if not rec("D", "trang thật sạch trước khi đục lỗ", not errs,
                   "; ".join(errs)[:140]):
            return

        # 17 · bấm tab không đổi gì
        p = Path(td) / "tab.html"
        p.write_text(html.replace("showTab(t.dataset.p)", "void 0", 1), encoding="utf-8")
        expect_red("D", "bấm tab không đổi khối", G.check_dom(p, langs, ov), "đang hiện")

        # 18 · đổi category không lọc gì
        p = Path(td) / "lang.html"
        p.write_text(html.replace("showLang(sel.value)", "void 0", 1), encoding="utf-8")
        expect_red("D", "đổi category không lọc", G.check_dom(p, langs, ov), "đang hiện")

        # 18b · thanh tìm không lọc
        p = Path(td) / "q.html"
        p.write_text(html.replace("q.addEventListener('input',fillCats)",
                                  "q.addEventListener('input',function(){})", 1),
                     encoding="utf-8")
        expect_red("D", "thanh tìm không lọc danh sách", G.check_dom(p, langs, ov), "không lọc")

        # 18c · lọc không khớp gì thì bỏ luôn lựa chọn đang xem (trang có thể trắng)
        p = Path(td) / "q2.html"
        p.write_text(html.replace(
            "if(!keep.some(function(o){return o.v===cur;})){",
            "if(false){", 1), encoding="utf-8")
        expect_red("D", "lọc không khớp làm mất lựa chọn đang xem",
                   G.check_dom(p, langs, ov), "lựa chọn đang xem")

        # 18d · tắt JS: bản thật phải đọc được, và bản đục lỗ phải đỏ.
        ok_p = Path(td) / "nojs_ok.html"
        ok_p.write_text(html, encoding="utf-8")
        errs = G.check_dom_nojs(ok_p)
        rec("D", "tắt JS trang thật vẫn đọc được", not errs, "; ".join(errs)[:140])
        bad_p = Path(td) / "nojs_bad.html"
        bad_p.write_text(html.replace("html.js .reveal{", ".reveal{", 1), encoding="utf-8")
        expect_red("D", "tắt JS mà trang trắng", G.check_dom_nojs(bad_p), "không đọc được")

        # 19 · trang cuộn ngang ở 390px
        p = Path(td) / "wide.html"
        p.write_text(html.replace('<div class="catbar"',
                                  '<div style="width:3000px;height:2px"></div><div class="catbar"',
                                  1), encoding="utf-8")
        expect_red("D", "trang cuộn ngang ở 390px", G.check_dom(p, langs, ov), "cuộn ngang")


# ─────────────────────────────────────────────────────────── chạy
def main(argv=None) -> int:
    from period import Period
    ap = argparse.ArgumentParser(description="Tự kiểm cổng của báo cáo danh mục UA")
    ap.add_argument("--period", required=True)
    ap.add_argument("--fast", action="store_true", help="bỏ nhóm D (mở trình duyệt)")
    a = ap.parse_args(argv)
    spec = RUN.resolve_spec(a.period)
    P = Period.from_iso_week(spec)
    label = P.label
    print(f"Tự kiểm cổng báo cáo danh mục · kỳ {label}")
    ctx = RUN.build_ctx(spec, label, P)
    html = B.document(copy.deepcopy(ctx))
    ov = D.load_slices(label)["ov"]
    group_a(html, ctx)
    group_b(html, ctx["langs"], ov)
    group_c(html, label, ov)
    group_c_artifact(ctx)
    group_e(html, label, ov)
    if not a.fast:
        group_d(html, ctx["langs"], ov)
    bad = [r for r in _res if not r[2]]
    print(f"\n{len(_res) - len(bad)}/{len(_res)} phép kiểm đạt"
          + (f" · {len(bad)} phép KHÔNG đạt" if bad else " · cổng biết đỏ đúng chỗ"))
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
