#!/usr/bin/env python3
"""Cổng kiểm báo cáo danh mục UA — ba tầng, mỗi tầng bắt một loại lỗi khác.

    python scripts/ua_portfolio/gate.py --period 2026-07
    python scripts/ua_portfolio/gate.py --period 2026-07 --no-dom     # bỏ tầng trình duyệt

VÌ SAO BA TẦNG. Trang này là một khuôn tĩnh: mọi nhãn ("Liền kỳ", "GIẢ ĐỊNH", "có bản ghi") nằm
trong mã dựng nên chúng CÓ MẶT bất kể dữ liệu kỳ đó ra sao. Tìm chuỗi văn bản chỉ chứng minh
"khuôn còn nguyên". Vì vậy:

  T1 · KHUÔN     — chương đúng tên, đúng thứ tự, ĐÚNG SỐ LẦN, cho từng nhóm ngôn ngữ đang bật.
                   Bảng khai duy nhất là `blocks.STRUCTURE`, không gõ lại ở đây.
  T2 · DỮ LIỆU   — soi SỐ, không soi nhãn: mọi phần trăm phải kèm mẫu số; tỉ số phải tính trên
                   tập lát có đủ tử và mẫu (nếu không thì ra "tỉ trọng mua 105,6%"); ô chưa đo
                   được phải để trống chứ không lấy 0; số giả định phải mang chip và không có
                   phép so kỳ; và ĐỐI SOÁT CHÉO tổng User với chính lát của bộ báo cáo tuần.
  T2c · TÁI DIỄN — phép (9)–(20), soi QUAN HỆ GIỮA CÁC NGĂN: số đứng dưới nhãn của ngăn này có
                   thuộc về ngăn này không. Bảy lỗi "trang nói cả danh mục nhưng phần chi tiết chỉ
                   nói về một nhóm" (25/08/2026) lọt sạch T1+T2+T3 vì khuôn còn nguyên và tổng vẫn
                   khớp; chỉ bất biến cộng theo nhóm và phép soi mã sản phẩm trong cột chữ mới bắt.
  T3 · TRANG THẬT — mở trang bằng trình duyệt, bấm từng tab và đổi từng nhóm ngôn ngữ, đọc DOM
                   sau khi JS chạy. Đây là tầng duy nhất nói được điều gì về thứ NGƯỜI ĐỌC thấy:
                   đúng một tab hiện, đúng một nhóm hiện, số KPI đổi theo nhóm, không lỗi JS,
                   ở 390px trang không cuộn ngang.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analysis as A  # noqa: E402
import blocks as B  # noqa: E402
import common as C  # noqa: E402
import data as D  # noqa: E402
import metric_labels as ML  # noqa: E402

PASS, FAILM, WARN = "✓", "✗", "⚠"


# ─────────────────────────────────────────────────────────── tách pane khỏi trang
def panes(html: str) -> dict:
    """{mã nhóm ngôn ngữ: {'html':…, 'hidden':bool, 'panels': {id: html}}} — cắt theo thẻ mở."""
    out = {}
    marks = [(m.start(), m.group(1), bool(m.group(2)))
             for m in re.finditer(r'<div class="langpane" data-l="([A-Z]+)"( hidden)?>', html)]
    for i, (pos, code, hidden) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else html.find("<footer", pos)
        chunk = html[pos:end if end > 0 else len(html)]
        panels = {}
        for m in re.finditer(r'<section class="panel" id="(p\d)"( hidden)?>', chunk):
            j = m.start()
            nxt = chunk.find('<section class="panel"', j + 10)
            panels[m.group(1)] = {"html": chunk[j:nxt if nxt > 0 else len(chunk)],
                                  "hidden": bool(m.group(2))}
        out[code] = {"html": chunk, "hidden": hidden, "panels": panels}
    return out


def num_vn(text: str):
    """'104.501' -> 104501.0 · '—' -> None. Trang viết số kiểu Việt, đối soát phải đọc đúng kiểu."""
    t = re.sub(r"<[^>]+>", "", text or "").strip()
    if not re.fullmatch(r"-?[\d.]+(?:,\d+)?", t):
        return None
    return float(t.replace(".", "").replace(",", "."))


def kpi_value(pane_html: str, label: str):
    """Giá trị ô đầu bảng có nhãn `label` — số NGƯỜI ĐỌC THẤY, không phải số engine tính lại."""
    m = re.search(r'<span class="kpi-value">([^<]*)</span><span class="kpi-label">'
                  + re.escape(label) + r'\s*·', pane_html)
    return num_vn(m.group(1)) if m else None


def row_value(panel_html: str, label: str):
    """Giá trị cột 'Kỳ này' của dòng bảng có nhãn `label`."""
    m = re.search(r'<td class="l">' + re.escape(label) + r'</td><td class="r">([^<]*)</td>',
                  panel_html)
    return num_vn(m.group(1)) if m else None


def cells(html: str) -> list:
    """Nội dung mọi ô <td> trong trang — T2 chỉ soi ô số, không soi văn xuôi."""
    return re.findall(r"<td[^>]*>(.*?)</td>", html, re.S)


# ─────────────────────────────────────────────────────────── T1 · khuôn
def has_data(ov: dict) -> dict:
    """{(nhóm ngôn ngữ, nền tảng): có lát nào không} — quyết định pane nào ĐƯỢC PHÉP rỗng."""
    lm = C.lang_of_product()
    out: dict = {}
    for k, sl in (ov.get("slices") or {}).items():
        if (sl or {}).get("state") != "ok":
            continue
        code, plat, _m = C.slice_key(k)
        out[("ALL", plat)] = True
        g = lm.get(code)
        if g:
            out[(g, plat)] = True
    return out


def check_shell(html: str, langs: list, ov: dict) -> list:
    err = []
    hd = has_data(ov)
    pn = panes(html)
    active = [L["code"] for L in langs if L["active"]]
    if not active:
        return ["[khuôn] không có nhóm ngôn ngữ nào dựng được — trang rỗng"]
    for code in active:
        if code not in pn:
            err.append(f"[khuôn] thiếu ngăn nhóm ngôn ngữ {code}")
    for code in pn:
        if code not in active:
            err.append(f"[khuôn] có ngăn {code} nhưng nhóm đó không bật")
    vis = [c for c, v in pn.items() if not v["hidden"]]
    if vis != ["ALL"]:
        err.append(f"[khuôn] phải mở sẵn đúng nhóm 'Tất cả', đang mở: {vis or 'không có nhóm nào'}")
    for code, v in pn.items():
        want_ids = {"p1", "p2", "p3"}
        if set(v["panels"]) != want_ids:
            err.append(f"[khuôn] ngăn {code} có tab {sorted(v['panels'])}, cần {sorted(want_ids)}")
            continue
        shown = [k for k, p in v["panels"].items() if not p["hidden"]]
        if shown != ["p1"]:
            err.append(f"[khuôn] ngăn {code}: phải mở sẵn đúng tab Tổng quan, đang mở {shown}")
        for pid, kind, plat in (("p1", "overview", ""), ("p2", "platform", "iOS"),
                                ("p3", "platform", "Android")):
            if plat and not hd.get((code, plat)):
                spec = list(B.STRUCTURE_EMPTY[kind])       # rỗng ĐÚNG LUẬT: nhóm không có lát
            else:
                spec = list(B.STRUCTURE[kind]) + (B.STRUCTURE_EXTRA.get(plat, []) if plat else [])
            want = [(n, t.format(plat=plat)) for n, t, _p in spec]
            got = B.chapters(v["panels"][pid]["html"])
            if got != want:
                err.append(f"[khuôn] ngăn {code}/{pid}: chương lệch — cần {want}, ra {got}")
            err += check_parts(v["panels"][pid]["html"], spec, f"{code}/{pid}", plat)
    nbtn = len(re.findall(r'<button class="tab" ', html))
    if nbtn != 3:
        err.append(f"[khuôn] cần đúng 3 nút tab, có {nbtn}")

    # ── tiêu đề: TÊN BÁO CÁO cố định, không phải câu nhận định của kỳ
    h1 = re.findall(r"<h1>(.*?)</h1>", html, re.S)
    if len(h1) != 1:
        err.append(f"[khuôn] trang phải có đúng một <h1>, có {len(h1)}")
    elif not re.sub(r"<[^>]+>", "", h1[0]).strip().startswith(B.REPORT_NAME):
        err.append(f"[khuôn] tiêu đề phải bắt đầu bằng tên báo cáo cố định "
                   f"“{B.REPORT_NAME}”, đang là “{re.sub(r'<[^>]+>', '', h1[0])[:60]}”")

    # ── khối 5 trường bắt buộc: soi GIÁ TRỊ, không soi nhãn
    mh = re.search(r'<dl class="meta-head">(.*?)</dl>', html, re.S)
    if not mh:
        err.append("[khuôn] thiếu khối thông tin bắt buộc ngay dưới tiêu đề (`dl.meta-head`)")
    else:
        pairs = re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", mh.group(1), re.S)
        got = [re.sub(r"<[^>]+>", "", k).strip() for k, _ in pairs]
        if got != list(B.META_FIELDS):
            err.append(f"[khuôn] khối đầu trang cần đúng các trường {list(B.META_FIELDS)}, "
                       f"đang có {got}")
        for k, v in pairs:
            txt = re.sub(r"<[^>]+>", "", v).strip()
            name = re.sub(r"<[^>]+>", "", k).strip()
            if not txt:
                err.append(f"[khuôn] trường “{name}” ở đầu trang bỏ trống")
            elif "<" in txt or ">" in txt or txt.upper() in ("TODO", "N/A", "—"):
                err.append(f"[khuôn] trường “{name}” còn chỗ trống mẫu: {txt[:40]!r}")

    # ── bộ chọn category: dropdown thật + thanh tìm
    nsel = len(re.findall(r'<select id="cat"', html))
    if nsel != 1:
        err.append(f"[khuôn] cần đúng một dropdown chọn category, có {nsel}")
    opts = re.findall(r'<option value="([A-Z]+)"([^>]*)>(.*?)</option>', html)
    if len(opts) != len(langs):
        err.append(f"[khuôn] dropdown cần {len(langs)} category, có {len(opts)}")
    sel_now = [c for c, a, _ in opts if "selected" in a]
    if sel_now != ["ALL"]:
        err.append(f"[khuôn] dropdown phải mở sẵn “Tất cả”, đang chọn {sel_now}")
    off = {L["code"] for L in langs if not L["active"]}
    for code, attrs, label in opts:
        if code in off and "disabled" not in attrs:
            err.append(f"[khuôn] category {code} không có dữ liệu mà vẫn chọn được")
        if code in off and "không có dữ liệu" not in label:
            err.append(f"[khuôn] category {code} bị vô hiệu hoá mà không nói lý do")
    if 'id="catq"' not in html:
        err.append("[khuôn] thiếu thanh tìm category")
    if "<noscript" not in html:
        err.append("[khuôn] thiếu dòng <noscript> nói trang hiện gì khi tắt JavaScript")

    # ── dải số chốt ở hero: có trong sổ mà không ra trang thì người đọc vẫn thấy đoạn văn
    hk = re.findall(r'<li class="hkey"><b>([^<]*)</b>', html)
    if len(hk) < 3:
        err.append(f"[khuôn] hero chỉ có {len(hk)} số chốt (cần ≥3) — dải số là thứ thay cho đoạn "
                   "văn ở đầu trang")
    elif [x for x in hk if not any(c.isdigit() for c in x)]:
        err.append("[khuôn] có ô số chốt ở hero không chứa con số nào")

    # ── mục lục là BẢN SAO THỨ HAI của cấu trúc: phải khớp số chương và đúng thứ tự
    toc = re.findall(r'<li><a href="#ch-([^"]+)"><span class="n">([^<]+)</span>', html)
    want = [n for n, _t, _p in B.STRUCTURE["overview"]]
    if [a for a, _ in toc] != want:
        err.append(f"[khuôn] mục lục lệch cấu trúc — cần {want}, đang là {[a for a, _ in toc]}")
    return err


# ─────────────────────────────────────────────────────────── T2 · dữ liệu
PCT_RE = re.compile(r"[+−-]\d+(?:,\d+)?%")
MIX_RE = re.compile(r"^(\d+(?:,\d+)?)%")


def check_parts(pane_html: str, spec: list, where: str, plat: str = "") -> list:
    """Luật bố cục quan trọng nhất (Leader MKT chốt 25/08/2026): TOÀN BỘ phép so liền kỳ đứng
    trước, TOÀN BỘ phép so cùng kỳ năm trước đứng sau, rồi mới tới phần không phụ thuộc phép so.

    Kiểm hai điều mà phép so danh sách chương KHÔNG bắt được: (a) thanh mở phần có đủ và đúng thứ
    tự; (b) mỗi chương nằm dưới đúng thanh phần đã khai — chương so cùng kỳ lọt lên phần liền kỳ
    thì danh sách chương vẫn khớp, chỉ có người đọc là lãnh đủ.
    """
    err = []
    want_parts, want_of = [], {}
    for n, _t, part in spec:
        want_of[n] = part
        if not want_parts or want_parts[-1] != part:
            want_parts.append(part)
    got_parts = B.part_order(pane_html)
    if got_parts != want_parts:
        return [f"[khuôn] {where}: thứ tự PHẦN phải là {want_parts}, đang là {got_parts} — toàn bộ "
                "liền kỳ trước, toàn bộ cùng kỳ sau"]
    # đi dọc trang: mỗi chương thuộc thanh phần gần nhất phía trên nó
    marks = []
    for m in re.finditer(r'<div class="partbar" data-part="(\w+)"'
                         r'|<span class="chapter-number">([^<]+)</span>', pane_html):
        marks.append((m.group(1), m.group(2)))
    cur = None
    for part, chap in marks:
        if part:
            cur = part
            continue
        c = (chap or "").strip()
        if c in want_of and want_of[c] != cur:
            err.append(f"[khuôn] {where}: chương {c} phải nằm trong phần '{want_of[c]}', đang nằm "
                       f"trong phần '{cur}'")
    return err


def check_data(html: str, label: str, ov: dict | None = None) -> list:
    err = []

    # (1) mọi phần trăm CHÊNH LỆCH trong ô số phải kèm mẫu số — không mẫu số thì không phần trăm
    bad = [c for c in cells(html)
           if PCT_RE.search(re.sub(r"<[^>]+>", "", c)) and "n=" not in c and 'class="chip' not in c]
    if bad:
        err.append(f"[dữ liệu] {len(bad)} ô có phần trăm so kỳ mà không ghi số lát ghép: "
                   f"{re.sub(r'<[^>]+>', '', bad[0])[:70]}")

    # (2) tỉ trọng mua không thể vượt 100% — dấu hiệu tử số và mẫu số đo trên hai tập lát khác nhau
    for c in cells(html):
        t = re.sub(r"<[^>]+>", "", c).strip()
        m = MIX_RE.match(t)
        # Ô "đóng góp vào Δ tổng" (`class="d …"`) ĐƯỢC PHÉP vượt 100%: khi các dòng dịch chuyển
        # ngược chiều nhau, một dòng có thể giải thích hơn 100% mức thay đổi ròng còn dòng khác
        # kéo lại. Luật vượt-100% chỉ áp cho tỉ trọng trên tổng (Paid Share).
        if m and float(m.group(1).replace(".", "").replace(",", ".")) > 100.5                 and "chip warn" not in c and 'class="d ' not in c:
            err.append(f"[dữ liệu] tỉ trọng vượt 100% ({t[:28]}) mà không có chip cảnh báo — hoặc "
                       "tử số và mẫu số khác tập lát, hoặc thiếu nhãn 'kênh tự báo > cửa hàng'")
            break

    ov = ov if ov is not None else D.load_slices(label)["ov"]
    sl = ov.get("slices") or {}

    # (3) ĐỐI SOÁT CHÉO — so SỐ IN TRÊN TRANG với tổng cộng tay từ chính file lát của bộ tuần.
    #     Phải lấy số trên trang, không lấy lại số của engine: engine với engine thì hai bên cùng
    #     sai một kiểu vẫn khớp nhau, và cổng chỉ chứng minh "hàm gộp bằng chính nó".
    hand = {"total": 0.0, "ads": 0.0, "organic": 0.0, "spend": 0.0}
    hand_plat: dict = {}
    for k, sl in (ov.get("slices") or {}).items():
        if (sl or {}).get("state") != "ok":
            continue
        _c, plat, _m = C.slice_key(k)
        for f in hand:
            v = (sl.get(f) or {}).get("cur")
            if isinstance(v, (int, float)):
                hand[f] += v
                hand_plat.setdefault(plat, dict.fromkeys(hand, 0.0))[f] += v
    pn = panes(html)
    allp = pn.get("ALL") or {}
    shown = kpi_value(allp.get("html", ""), ML.en("total"))
    if shown is None:
        err.append("[dữ liệu] không đọc được số User tổng trên trang để đối soát")
    elif abs(shown - hand["total"]) > 0.5:
        err.append(f"[dữ liệu] User tổng trên trang ({shown:,.0f}) lệch tổng lát báo cáo tuần "
                   f"({hand['total']:,.0f})")
    # chi quảng cáo: ô đầu bảng ghi theo TRIỆU VND, một chữ số thập phân → so theo tỉ lệ 0,5%
    sp_shown = kpi_value(allp.get("html", ""), ML.en("spend"))
    if sp_shown is None:
        err.append("[dữ liệu] không đọc được ô Chi quảng cáo trên trang để đối soát")
    elif hand["spend"] and abs(sp_shown * 1e6 - hand["spend"]) / hand["spend"] > 0.005:
        err.append(f"[dữ liệu] chi trên trang ({sp_shown:,.1f} triệu) lệch tổng lát báo cáo tuần "
                   f"({hand['spend'] / 1e6:,.1f} triệu) quá 0,5%")
    for pid, plat in (("p2", "iOS"), ("p3", "Android")):
        want = (hand_plat.get(plat) or {}).get("total")
        got = row_value((allp.get("panels", {}).get(pid) or {}).get("html", ""), ML.en("total"))
        if want is None:
            continue
        if got is None:
            err.append(f"[dữ liệu] không đọc được User tổng của {plat} trên trang")
        elif abs(got - want) > 0.5:
            err.append(f"[dữ liệu] User tổng {plat} trên trang ({got:,.0f}) lệch lát tuần "
                       f"({want:,.0f})")

    # (3b) CHI ĐÃ TRẢ MÀ KHÔNG GHÉP ĐƯỢC phải hiện trên trang. Spine của báo cáo chỉ giữ chi ở lát
    #      có số cửa hàng, nên chỗ nào cửa hàng chưa phát hành số thì tiền đã chi lặng lẽ rơi ra
    #      (đo tháng 7/2026: 507,7 triệu VND = 39% tổng chi). Cổng đối soát với spine PAID — nguồn
    #      độc lập với spine ov — rồi đòi trang phải NÓI RA con số đó.
    try:
        S_all = D.load_slices(label)
        fx = C.num((S_all["ov"].get("_fx") or {}).get("cur"), 1.0)
        unp = D.unpaired_spend(S_all, fx, "ALL")
    except Exception as e:  # noqa: BLE001
        err.append(f"[dữ liệu] không đối soát được chi với spine paid: {e}")
        unp = {}
    if unp.get("paid_total") and (unp.get("vnd") or 0) / unp["paid_total"] > 0.005:
        want = f"{unp['vnd'] / 1e6:,.1f}".replace(",", "␣").replace(".", ",").replace("␣", ".")
        if want not in html:
            err.append(f"[dữ liệu] {unp['vnd'] / 1e6:,.1f} triệu VND chi đã trả không ghép được "
                       f"với lát cửa hàng nào ({unp['vnd'] / unp['paid_total'] * 100:.0f}% tổng "
                       "chi) mà trang không nói ra con số đó — cấm bỏ im lặng")

    # (4) TRỐNG khác 0 — kiểm ở TẦNG SỐ. Đếm chữ "0" trong trang là sai: nhiều ô 0 là số thật
    #     (thị trường không chi đồng nào). Bất biến đúng là: không lát nào đo được thì ô phải VẮNG
    #     khoá, để bộ dựng in "—". Có khoá bằng 0 tức là ai đó đã lấy 0 làm số đo.
    for lang in ["ALL"] + list(C.lang_groups()):
        roll = D.rollups(ov, lang)
        for name, table in roll.items():
            for cell, row in (table or {}).items():
                for f in ("organic", "ads", "total", "spend"):
                    if not row.get(f"{f}_n") and f"{f}_cur" in row:
                        err.append(f"[dữ liệu] {lang}/{name}/{cell}: {f} không có lát nào đo được "
                                   f"mà vẫn có giá trị {row[f'{f}_cur']} — phải để trống")

    # (5) mọi tỉ số của kỳ so sánh phải có mẫu số cặp ghép (>0) hoặc hiện "—".
    #     Bản trước dùng biến `roll` RÒ ra từ vòng lặp của phép (4) nên chỉ kiểm đúng nhóm ngôn ngữ
    #     CUỐI CÙNG — một cổng xanh mà không kiểm thứ nó nói là đang kiểm (sửa 25/08/2026).
    for lang in ["ALL"] + list(C.lang_groups()):
        r_lang = D.rollups(ov, lang)
        for plat in ("iOS", "Android"):
            row = (r_lang["platform"] or {}).get(plat) or {}
            for other in ("pop", "yoy"):
                if C.mix(row, other) is not None and not C.ratio_pairs_n(row, "ads", "total", other):
                    err.append(f"[dữ liệu] {lang}/{plat}: tỉ trọng mua kỳ {other} có số mà không "
                               "có cặp lát ghép nào")

    # (6) số giả định: mọi ô mock mang chip GIẢ ĐỊNH và trong khối đó không có phép so kỳ
    if 'class="mockcell"' in html:
        blocks_mock = re.findall(r'<div class="fig-block">(?:(?!</div>).)*?mockcell.*?</div>',
                                 html, re.S)
        for blk in blocks_mock:
            if "GIẢ ĐỊNH" not in blk:
                err.append("[dữ liệu] khối có ô giả định nhưng thiếu chip GIẢ ĐỊNH")
                break
            if PCT_RE.search(re.sub(r"<[^>]+>", "", blk)):
                err.append("[dữ liệu] khối giả định có phép so kỳ — không dựng xu hướng trên số "
                           "giả định")
                break

    # (7) KHỐI SO KỲ: sau khi tách ba phần, mỗi chương mang ĐÚNG MỘT khối và phải đúng loại đã
    #     khai (chương phần "pop" mang khối pop). Bản trước là "hai khối trong cùng một chương";
    #     luật đổi vì bố cục đổi, nhưng điều được bảo vệ thì không đổi: không trộn hai trục thời
    #     gian trong một chỗ, và mỗi khối phải có nhận xét riêng sinh từ số.
    hd = has_data(ov)
    for code, v in panes(html).items():
        for pid, kind, plat in (("p1", "overview", ""), ("p2", "platform", "iOS"),
                                ("p3", "platform", "Android")):
            if plat and not hd.get((code, plat)):
                continue
            h = (v["panels"].get(pid) or {}).get("html", "")
            for chap, want_cmp in B.CMP_CHAPTERS.get(kind, {}).items():
                seg = _chapter_html(h, chap)
                if seg is None:
                    err.append(f"[dữ liệu] ngăn {code}/{pid}: không tìm được chương {chap}")
                    continue
                got = re.findall(r'<div class="cmp" data-cmp="(\w+)"', seg)
                if got != [want_cmp]:
                    err.append(f"[dữ liệu] ngăn {code}/{pid} chương {chap}: phải có ĐÚNG MỘT khối "
                               f"so kỳ loại '{want_cmp}', đang là {got}")
                notes = re.findall(r'<p class="cmp-note">(.*?)</p>', seg, re.S)
                if len(notes) != 1:
                    err.append(f"[dữ liệu] ngăn {code}/{pid} chương {chap}: có {len(notes)} nhận "
                               f"xét cho 1 khối so kỳ")
                for t in notes:
                    plain = re.sub(r"<[^>]+>", "", t).strip()
                    if not plain:
                        err.append(f"[dữ liệu] ngăn {code}/{pid} chương {chap}: khối so kỳ không "
                                   "có nhận xét")
                    elif not (re.search(r"(n=\d+|\d+\s*lát)", t)
                              or "không ghép được" in plain.lower()):
                        err.append(f"[dữ liệu] ngăn {code}/{pid} chương {chap}: nhận xét khối so "
                                   "kỳ không ghi mẫu số")

    return err


def _chapter_html(pane_html: str, chap: str) -> str | None:
    """Đoạn HTML của MỘT chương trong một pane — cắt từ điểm neo chương này tới chương kế."""
    m = re.search(r'<span class="chapter-number">' + re.escape(chap) + r'</span>', pane_html)
    if not m:
        return None
    nxt = re.search(r'<span class="chapter-number">', pane_html[m.end():])
    return pane_html[m.start():m.end() + (nxt.start() if nxt else len(pane_html))]


# ─────────────────────────────────────────────────────────── T2b · sổ ghi chú của kỳ
NOTE_TEXT = ("tieu_de", "ky_chinh", "so_den_ngay", "yeu_cau_boi", "phan_tich_boi",
             "hero_statement", "hero_lead")
NOTE_LIST = {"quyet_dinh": 3, "canh_bao": 3, "data_gaps": 1}
REQ_BY = re.compile(r"^.+ - .+$")


def chap_of(kind: str, needle: str, part: str | None = None) -> str:
    """Số chương mang tên chứa `needle`, TRA TỪ `blocks.STRUCTURE` thay vì gõ số vào cổng.

    Neo gõ tay là cách một cổng tự tắt mà không ai biết: cấu trúc đổi 25/08/2026 (tab Tổng quan 15
    chương theo phép phân rã sáu tầng, tab nền tảng A–K) làm neo cũ `09` / `E` / `G` trỏ vào chỗ
    KHÔNG CÒN bảng nào — `_chapter_html` trả một đoạn không có `<tbody>`, phép so bị `continue` bỏ
    qua, cổng vẫn xanh mà chưa soi một bảng ASA nào. Neo sai NGUY HIỂM HƠN không có cổng vì nó
    trông như đang canh. Không khớp đúng một chương thì dừng ngay lúc nạp, không dựng tiếp.
    """
    rows = list(B.STRUCTURE[kind])
    if kind == "platform":
        rows += [r for extra in B.STRUCTURE_EXTRA.values() for r in extra]
    got = [n for n, t, p in rows if needle in t and (part is None or p == part)]
    if len(got) != 1:
        raise SystemExit(f"[cổng] neo chương đã trôi: '{needle}' khớp {got} chương trong "
                         f"blocks.STRUCTURE['{kind}'] — sửa neo trong gate.py trước khi chạy tiếp")
    return got[0]


# Neo của ba bảng ASA: bảng thị phần ở tab Tổng quan, bảng thị phần ở tab nền tảng, bảng từ khoá
# (chỉ tab iOS — Apple là nơi duy nhất phát hành thị phần hiển thị cho campaign kiểu App).
ASA_CHAP = {"overview": chap_of("overview", "Thị phần trong ngách"),
            "platform": chap_of("platform", "Vị thế trong ngách")}
ASA_KW_CHAP = chap_of("platform", "Từ khoá cần biết")
ASA_TITLE = "Thị phần hiển thị trên App Store theo nhóm ý định từ khoá"


def check_no_borrow(html: str) -> list:
    """Hai NHÓM NGÔN NGỮ khác nhau không được hiện bảng thị phần giống hệt nhau.

    Lỗi thật đã phát hành 23/08/2026: khối ASA đọc một file không mang tên nhóm, nên cả sáu ngăn
    (Tất cả · Nhật · Trung · Hàn · Đức · Đa ngữ) hiện CÙNG 12 dòng của bốn app tiếng Nhật. Không
    ai thấy bằng mắt vì ngăn nào cũng có số. Đây là vi phạm luật KHÔNG MƯỢN của repo, và cổng
    trước đó không có một phép kiểm nào chạm tới ASA.

    Ngăn "Tất cả" KHÔNG còn được miễn (bỏ ngoại lệ 25/08/2026). Chính ngoại lệ đó để lọt lỗi thứ
    hai: bảng từ khoá ngăn "Tất cả" là **20/20 dòng của đúng MỘT nhóm** (`<tbody>` trùng khít ngăn
    riêng của nhóm đó) vì vòng chọn dòng `break` ngay ở nhóm đầu tiên. "Gộp các nhóm" mà ra đúng
    bảng của một nhóm thì không phải phép gộp — nó là phép mượn, và phải đỏ.
    """
    err = []
    # Ba bảng đều đọc từ dữ liệu ASA theo nhóm, nên cả ba đều có thể mượn số của nhau.
    for pid, chap, title, what in (("p1", ASA_CHAP["overview"], ASA_TITLE, "BẢNG THỊ PHẦN"),
                                   ("p2", ASA_CHAP["platform"], ASA_TITLE, "BẢNG THỊ PHẦN (iOS)"),
                                   ("p2", ASA_KW_CHAP, "", "BẢNG TỪ KHOÁ (iOS)")):
        seen: dict = {}
        for code, v in panes(html).items():
            h = (v["panels"].get(pid) or {}).get("html", "")
            seg = _chapter_html(h, chap) or ""
            # Cắt từ ĐÚNG tiêu đề bảng cần soi: chương thị phần còn một bảng số giả định cấp danh
            # mục, bảng đó giống nhau ở mọi nhóm là ĐÚNG (đã mang nhãn GIẢ ĐỊNH).
            i = seg.find(title) if title else 0
            m = re.search(r"<tbody>(.*?)</tbody>", seg[i:], re.S) if i >= 0 else None
            if not m:
                continue
            body = re.sub(r"\s+", " ", m.group(1)).strip()
            if len(body) < 40:
                continue
            if body in seen:
                err.append(f"[dữ liệu] ngăn {code} và ngăn {seen[body]} hiện {what} GIỐNG HỆT "
                           "nhau — số của nhóm này đang đứng dưới nhãn của nhóm kia (KHÔNG MƯỢN)")
            else:
                seen[body] = code
    return err


def check_notes(label: str) -> list:
    """Chữ của kỳ phải ĐẦY, không chỉ có khuôn. Trang dựng được với sổ rỗng nên phải kiểm ở đây."""
    err = []
    p = C.NOTES_DIR / f"ua-portfolio_{label}.json"
    if not p.exists():
        return [f"[ghi chú] thiếu {p} — chạy run.py --new rồi điền chữ của kỳ"]
    n = json.loads(p.read_text(encoding="utf-8"))
    for k in NOTE_TEXT:
        if not str(n.get(k) or "").strip():
            err.append(f"[ghi chú] trường '{k}' còn trống")
    if not REQ_BY.match(str(n.get("yeu_cau_boi") or "")):
        err.append("[ghi chú] 'yeu_cau_boi' phải theo dạng 'Vị trí - Tên'")
    for k, least in NOTE_LIST.items():
        got = [x for x in (n.get(k) or []) if str(x).strip()]
        if len(got) < least:
            err.append(f"[ghi chú] '{k}' cần ít nhất {least} dòng, có {len(got)}")
    err += check_readable(n)
    return err


# ── chữ của kỳ phải ĐỌC ĐƯỢC, không chỉ đầy đủ
# 24/08/2026: bản trước có đủ mọi trường nhưng nhồi 6 câu và 8 con số vào một đoạn ở hero, mỗi việc
# cần quyết là một đoạn 4–6 câu. Leader MKT: "viết thành đoạn văn nên rất khó đọc". Đủ trường KHÔNG
# bằng đọc được, nên độ dài và cấu trúc phải có cổng — không thì kỳ sau lại lùi về đoạn văn.
def check_readable(n: dict) -> list:
    err = []
    lead = str(n.get("hero_lead") or "")
    if len(lead) > B.LEAD_MAX:
        err.append(f"[ghi chú] 'hero_lead' dài {len(lead)} ký tự, trần {B.LEAD_MAX} — số chốt đưa "
                   "xuống 'hero_keys', phép so nhiều chiều đưa vào 'hero_bang', đừng viết thành đoạn")
    if lead.count(". ") + lead.count("? ") > 2:
        err.append("[ghi chú] 'hero_lead' quá 3 câu — câu dẫn ở hero là 1–2 câu")
    keys = n.get("hero_keys") or []
    if not 3 <= len(keys) <= 5:
        err.append(f"[ghi chú] 'hero_keys' cần 3–5 số chốt, có {len(keys)}")
    for i, k in enumerate(keys, 1):
        if not isinstance(k, dict) or not str(k.get("so") or "").strip():
            err.append(f"[ghi chú] hero_keys[{i}] thiếu 'so'")
            continue
        if not any(c.isdigit() for c in str(k["so"])):
            err.append(f"[ghi chú] hero_keys[{i}] ô 'so' phải là một CON SỐ, đang là "
                       f"'{k['so'][:40]}'")
        if len(str(k.get("nhan") or "")) > 140:
            err.append(f"[ghi chú] hero_keys[{i}] nhãn dài quá 140 ký tự — nhãn là một mệnh đề")
    for i, x in enumerate(n.get("quyet_dinh") or [], 1):
        if not isinstance(x, dict):
            err.append(f"[ghi chú] quyet_dinh[{i}] là một đoạn văn — phải tách thành "
                       "'viec' + 'so' + 'quyet' + 'biet_dung'")
            continue
        for f in ("viec", "quyet", "biet_dung"):
            v = str(x.get(f) or "").strip()
            if not v:
                err.append(f"[ghi chú] quyet_dinh[{i}] thiếu '{f}'")
            elif len(v) > B.DFIELD_MAX:
                err.append(f"[ghi chú] quyet_dinh[{i}]['{f}'] dài {len(v)} ký tự, trần "
                           f"{B.DFIELD_MAX} — bằng chứng số đưa sang 'so'")
        if not (x.get("so") or []):
            err.append(f"[ghi chú] quyet_dinh[{i}] thiếu 'so' — mỗi việc cần quyết phải có số làm "
                       "bằng chứng")
    for i, x in enumerate(n.get("canh_bao") or [], 1):
        if not isinstance(x, dict) or not str(x.get("nhan") or "").strip():
            err.append(f"[ghi chú] canh_bao[{i}] thiếu 'nhan' — cảnh báo phải có nhãn đứng đầu để "
                       "quét mắt")
        elif len(str(x["nhan"])) > 80:
            err.append(f"[ghi chú] canh_bao[{i}] nhãn dài quá 80 ký tự")
    err += check_cate_field(n)
    return err


# ── (14) MỌI mục của sổ chữ phải khai `cate`
# Thiếu trường này thì bộ dựng phải đoán, và cách đoán nào cũng sai một kiểu: coi là "cấp danh mục"
# thì việc viết cho một nhóm hiện ở cả sáu ngăn (đúng lỗi 25/08/2026 — người đọc ngăn nhóm A đọc
# nguyên văn một việc cần quyết viết cho nhóm B); coi là "thuộc mọi nhóm" thì còn tệ hơn. Trường
# này rẻ (một danh sách mã) nên bắt khai, đừng bắt máy đoán.
CATE_FIELDS = ("quyet_dinh", "canh_bao", "data_gaps")


def check_cate_field(n: dict) -> list:
    err = []
    known = set(C.lang_groups()) | {"ALL"}
    for field in CATE_FIELDS:
        for i, x in enumerate(n.get(field) or [], 1):
            if not isinstance(x, dict):
                err.append(f"[ghi chú] {field}[{i}] là chuỗi trơn nên không khai được 'cate' — "
                           "mỗi mục phải là một khối có trường 'cate'")
                continue
            cs = x.get("cate")
            if not cs:
                err.append(f"[ghi chú] {field}[{i}] thiếu 'cate' — khai ['ALL'] nếu là mục cấp "
                           "danh mục, hoặc liệt kê mã category mà mục này nói về")
                continue
            if isinstance(cs, str):
                cs = [cs]
            bad = [c for c in cs if c not in known]
            if bad:
                err.append(f"[ghi chú] {field}[{i}] khai 'cate' {bad} không có trong sổ nhóm "
                           f"({sorted(known)})")
    return err


# ────────────────────────────────────── T2c · CỔNG CHẶN TÁI DIỄN · phép (9)–(20)
# Bảy lỗi "trang nói CẢ DANH MỤC nhưng phần chi tiết chỉ nói về MỘT nhóm" (phát hành 25/08/2026)
# lọt qua sạch cả ba tầng cũ: khuôn còn nguyên, tổng vẫn khớp lát, trình duyệt vẫn bấm được. Chúng
# chỉ hiện ra khi soi QUAN HỆ giữa các ngăn — số đứng dưới nhãn của ngăn này có thuộc về ngăn này
# không. Mỗi phép dưới đây khoá đúng MỘT lỗi đã phát hành và có một phép đục lỗ trong `selftest.py`;
# phép (1)–(7) nằm ở `check_data`, phép (8) là `check_no_borrow`.
_ROW_RE = re.compile(r"<tr>(.*?)</tr>", re.S)
_CELL_RE = re.compile(r"<td[^>]*>(.*?)</td>", re.S)
# Mã sản phẩm trong ô "Vì sao" luôn đứng ngay sau chip tầng: `…</span> MJ · Ngừng chi …`.
_WHY_CODE_RE = re.compile(r"</span>\s*((?=[A-Z0-9]*[A-Z])[A-Z0-9]{2,5})\s*·")
_CMD_RE = re.compile(r'<span class="mono">(python [^<]*)</span>')
_APPS_RE = re.compile(r"--apps\s+([A-Za-z0-9,]+)")
_GLOB_RE = re.compile(r"còn\s+(\d+)\s+bản ghi cấp danh mục")
_SCOPE_ASA_RE = re.compile(r"Chi Apple Search Ads phần ghép được \(USD\)</td>"
                           r'<td class="r">([^<]*)</td>')
_DAYS_RE = re.compile(r"so với (\d+) ngày liền trước")
# Neo chương: tra từ bảng khai, không gõ số — xem `chap_of`.
WHY_CHAP = chap_of("platform", "vì sao", "pop")            # bảng dịch chuyển có cột "vì sao"
YOY_MOVERS_CHAP = chap_of("platform", "Thị trường nào tăng giảm", "yoy")   # cùng tầng, kỳ năm trước
DEC_CHAP = chap_of("overview", "Việc cần quyết")
PLAT_PANELS = (("p2", "iOS"), ("p3", "Android"))


def period_days(label: str) -> int:
    """Số ngày của kỳ, đọc từ CHÍNH nhãn kỳ — nguồn độc lập với `ctx['days']` của bộ dựng."""
    a, b = label.split("_")[:2]
    from datetime import date
    d0 = date(*(int(x) for x in a.split("-")))
    d1 = date(*(int(x) for x in b.split("-")))
    return (d1 - d0).days + 1


def _movers_rows(seg: str) -> list:
    """[(thị trường, ô 'Vì sao')] của bảng dịch chuyển thị trường trong một chương."""
    out = []
    for r in _ROW_RE.findall(seg):
        cs = _CELL_RE.findall(r)
        if len(cs) < 2 or "wrapcell" not in cs[-1]:
            continue
        out.append((re.sub(r"<[^>]+>", "", cs[0]).strip(), cs[-1]))
    return out


def check_why_products(html: str, rolls: dict) -> list:
    """(9) Mã sản phẩm trong cột "Vì sao" phải CÓ MẶT trong đúng ô (nền tảng × thị trường) đó.

    Tập hợp lệ dựng từ bảng gộp `platform_market_product` — bảng đã lọc theo nhóm đang xem, nên nó
    là câu trả lời duy nhất đúng cho "ô này gồm sản phẩm nào". Đo 25/08/2026 trước khi sửa: bốn ngăn
    nhóm ngôn ngữ trên Android có **15/15 dòng** gán cho một mã sản phẩm KHÔNG thuộc nhóm nào trong
    bốn ngăn đó, có dòng ghi "Sản phẩm kéo = TG −680" ngay cạnh "có bản ghi MA". Cổng cũ không chạm
    tới cột này nên nó xanh suốt.
    """
    err, n_cells = [], 0
    for code, v in panes(html).items():
        roll = rolls.get(code) or {}
        for pid, plat in PLAT_PANELS:
            seg = _chapter_html((v["panels"].get(pid) or {}).get("html", ""), WHY_CHAP) or ""
            if ">Vì sao<" not in seg:
                continue
            for market, why in _movers_rows(seg):
                n_cells += 1
                allow = A.products_in_cell(roll, plat, market)
                bad = sorted(set(_WHY_CODE_RE.findall(why)) - allow)
                if bad:
                    err.append(f"[tái diễn] ngăn {code}/{plat}/{market}: cột “Vì sao” nêu sản phẩm "
                               f"{bad} không có lát nào trong ô này (ô gồm "
                               f"{sorted(allow) or 'chưa có sản phẩm nào'}) — bản ghi mang mã sản "
                               "phẩm chỉ được làm lý do cho ô có sản phẩm đó")
    if not n_cells:
        err.append("[tái diễn] không tìm thấy ô “Vì sao” nào trên trang — phép kiểm sản phẩm trong "
                   f"cột lý do đang chạy rỗng (neo chương '{WHY_CHAP}' còn đúng không?)")
    return err


def check_commands(html: str, rolls: dict) -> list:
    """(10) Câu lệnh gợi ý không được mang `--product`, và mã app sau `--apps` phải thuộc ngăn.

    `asa_category_sov.py` khai `--product` là tuỳ chọn và đọc/ghi trong phạm vi danh mục, nên cờ đó
    không đổi kết quả — nó chỉ in ra MỘT mã app cố định ở mọi ngăn, tức là mã sai ở năm ngăn trong
    sáu. Người đọc copy câu lệnh đó rồi kéo nhầm phạm vi.
    """
    err = []
    for cmd in _CMD_RE.findall(html):
        if "--product" in cmd:
            err.append(f"[tái diễn] câu lệnh gợi ý mang cờ --product: “{cmd[:100]}” — bộ này chạy "
                       "ở phạm vi danh mục, cờ đó chỉ in ra một mã app cố định cho mọi ngăn")
    for code, v in panes(html).items():
        allow = set(rolls.get(code, {}).get("product") or {})
        for cmd in _CMD_RE.findall(v["html"]):
            m = _APPS_RE.search(cmd)
            if not m:
                continue
            bad = sorted({a for a in m.group(1).split(",") if a} - allow)
            if bad:
                err.append(f"[tái diễn] ngăn {code}: câu lệnh gợi ý kéo app {bad} không thuộc ngăn "
                           f"này (ngăn có {sorted(allow)}) — “{cmd[:90]}”")
    return err


def _apps_by_group(ov: dict) -> dict:
    """{mã nhóm: [mã sản phẩm CÓ LÁT trong kỳ]} — chỉ sản phẩm thật sự có số, như bộ dựng."""
    active = {k.split("|")[0] for k, v in (ov.get("slices") or {}).items()
              if (v or {}).get("state") == "ok"}
    return {g: [a for a in (spec.get("apps") or []) if a in active]
            for g, spec in C.lang_groups().items()}


def check_channel_sums(html: str, label: str, ov: dict) -> list:
    """(11) BẤT BIẾN CỘNG: chi của cả danh mục = tổng chi của các nhóm, cho từng kênh.

    Lỗi 25/08/2026 vi phạm nặng nhất ở đây: `channel_spend` đặt trùng tên biến cho *tập sản phẩm*
    và *bảng alias kênh*, nên từ lát thứ hai trở đi phép so là "mã sản phẩm nằm trong tập tên kênh"
    → luôn `continue`. Hàm chỉ cộng đúng lát ĐẦU TIÊN: trang ghi chi ASA cả danh mục **2.370,5 USD**
    trong khi số thật là **27.179,5** — và ghi đúng bằng số của nhóm đầu bảng, nên nhìn vẫn hợp lý.
    Bất biến cộng bắt loại lỗi này ngay cả khi không ai biết số đúng là bao nhiêu.

    Sau đó đối soát SỐ IN TRÊN TRANG với chính hàm đó (dung sai 0,5 vì trang in USD tròn đơn vị).
    """
    err = []
    S = D.load_slices(label)
    apps_of = _apps_by_group(ov)
    for ch in sorted(D.CHANNEL_ALIASES):
        whole = D.channel_spend(S, ch)
        parts = {g: D.channel_spend(S, ch, a) for g, a in apps_of.items() if a}
        tot = sum(parts.values())
        if abs(whole - tot) > 0.5:
            err.append(f"[tái diễn] chi kênh {ch}: cả danh mục {whole:,.1f} ≠ tổng các nhóm "
                       f"{tot:,.1f} ({ {g: round(v, 1) for g, v in parts.items()} }) — hoặc hàm "
                       "cộng chi bỏ sót lát, hoặc có sản phẩm đang chi mà không thuộc nhóm nào")
    for code, v in panes(html).items():
        m = _SCOPE_ASA_RE.search(v["html"])
        if not m:
            err.append(f"[tái diễn] ngăn {code} không in ô “Chi Apple Search Ads phần ghép được” "
                       "trong khối phạm vi — không có gì để đối soát với spine paid")
            continue
        shown = num_vn(m.group(1))
        if code == "ALL":
            want = D.channel_spend(S, "asa")
        else:
            ap = apps_of.get(code) or []
            want = D.channel_spend(S, "asa", ap) if ap else 0.0
        if shown is None or abs(shown - want) > 0.5:
            err.append(f"[tái diễn] ngăn {code}: chi Apple Search Ads trên trang "
                       f"{m.group(1).strip()} lệch số cộng từ spine paid ({want:,.1f} USD)")
    return err


def check_all_pane_union(html: str, label: str, ov: dict) -> list:
    """(12) Ngăn "Tất cả" phải có ít nhất MỘT dòng của MỖI nhóm CÓ SỐ.

    Ngăn "Tất cả" là phép GỘP, nên nhóm nào có số mà vắng mặt ở đó là bảng đang nói dối về phạm vi.
    Đo 25/08/2026: bảng từ khoá ngăn "Tất cả" là 20/20 dòng của một nhóm vì vòng chọn dòng `break`
    ngay ở nhóm đầu tiên, còn hai nhóm kia biến mất — mà `check_no_borrow` khi đó lại MIỄN ngăn
    "Tất cả" nên không ai kêu.
    """
    err = []
    active = {k.split("|")[0] for k, v in (ov.get("slices") or {}).items()
              if (v or {}).get("state") == "ok"}
    apps_all = sorted(active)
    labels = C.lang_groups()
    allpane = (panes(html).get("ALL") or {}).get("panels") or {}

    a = A.asa_share(label, "ALL", apps_all)
    if a.get("ready"):
        want_g = sorted({r.get("_nhom") for r in a["by_category"] if r.get("_nhom")})
        for pid, chap in (("p1", ASA_CHAP["overview"]), ("p2", ASA_CHAP["platform"])):
            seg = _chapter_html((allpane.get(pid) or {}).get("html", ""), chap) or ""
            i = seg.find(ASA_TITLE)
            m = re.search(r"<tbody>(.*?)</tbody>", seg[i:], re.S) if i >= 0 else None
            if not m:
                err.append(f"[tái diễn] ngăn Tất cả/{pid} chương {chap}: không thấy bảng thị phần "
                           "để soi độ phủ nhóm")
                continue
            miss = [g for g in want_g
                    if ((labels.get(g) or {}).get("label") or g) not in m.group(1)]
            if miss:
                err.append(f"[tái diễn] ngăn Tất cả/{pid}: bảng thị phần vắng hẳn nhóm {miss} "
                           "trong khi nhóm đó CÓ số — ngăn gộp phải có ít nhất một dòng mỗi nhóm")

    kw = A.asa_keywords(label, "ALL", apps_all)
    if kw.get("ready"):
        seg = _chapter_html((allpane.get("p2") or {}).get("html", ""), ASA_KW_CHAP) or ""
        m = re.search(r"<tbody>(.*?)</tbody>", seg, re.S)
        body = m.group(1) if m else ""
        if not body:
            err.append(f"[tái diễn] ngăn Tất cả: không thấy bảng từ khoá ở chương {ASA_KW_CHAP}")
        else:
            for g in sorted(g for g, s in (kw.get("spend_by_cat") or {}).items()
                            if (s or {}).get("all")):
                rows_g = [r for r in (kw.get("rows") or []) if r.get("nhom") == g]
                on_page = [r for r in rows_g if f'>{B.esc(str(r.get("kw") or ""))}<' in body]
                if not on_page:
                    lb = (labels.get(g) or {}).get("label") or g
                    err.append(f"[tái diễn] ngăn Tất cả: bảng từ khoá không có dòng nào của nhóm "
                               f"{lb} trong khi nhóm này chi "
                               f"{kw['spend_by_cat'][g]['all']:,.0f} USD — hạn ngạch theo nhóm "
                               "không chạy, bảng gộp đang là bảng của một nhóm")
    return err


def check_global_records(html: str, label: str) -> list:
    """(13) Bản ghi cấp danh mục: đếm MỘT LẦN cho mỗi nền tảng, và trang phải in đúng con số đó.

    Khoá `*|*|*` khớp mọi thị trường, nên cộng nó qua từng dòng thị trường là nhân lên đúng số thị
    trường: trang từng ghi "còn 80 bản ghi cấp danh mục" trong khi sổ chỉ có 16 (16 × 5 thị trường),
    và con số sai đó nằm giống hệt nhau ở cả sáu ngăn nên trông rất giống một sự thật.
    """
    err = []
    S = D.load_slices(label)
    want = {p: A.count_global(S["paid_ops"], S["aso_ops"], p) for p in D.PLATFORMS}
    for code, v in panes(html).items():
        for pid, plat in PLAT_PANELS:
            h = (v["panels"].get(pid) or {}).get("html", "")
            seg = _chapter_html(h, WHY_CHAP) or ""
            if ">Vì sao<" not in seg:
                continue        # ngăn không có lát trên nền tảng này thì không có bảng để chú thích
            txt = re.sub(r"<[^>]+>", "", seg)
            hits = _GLOB_RE.findall(txt)
            none_said = "Không có bản ghi cấp danh mục nào" in txt
            if len(hits) + (1 if none_said else 0) != 1:
                err.append(f"[tái diễn] ngăn {code}/{plat}: câu về bản ghi cấp danh mục xuất hiện "
                           f"{len(hits) + (1 if none_said else 0)} lần trong chương — phải đúng một "
                           "lần cho mỗi nền tảng, không phải một lần mỗi thị trường")
                continue
            got = int(hits[0]) if hits else 0
            if got != want[plat]:
                err.append(f"[tái diễn] ngăn {code}/{plat}: trang ghi {got} bản ghi cấp danh mục, "
                           f"sổ của kỳ có {want[plat]} — con số này khớp mọi thị trường nên chỉ "
                           "được đếm một lần cho cả nền tảng")
    return err


def check_notes_by_cate(html: str, label: str) -> list:
    """(15) Sổ chữ có mục riêng theo category thì chương "Việc cần quyết" phải KHÁC nhau giữa ngăn.

    Đo 25/08/2026: chương này trùng khít MD5 ở cả sáu ngăn vì bộ dựng đọc thẳng sổ cấp danh mục,
    không có tham số nhóm — người đọc ngăn của nhóm A đọc nguyên văn một việc cần quyết viết cho
    nhóm B. Phép này chỉ bật khi sổ THẬT SỰ có mục riêng nhóm: sổ toàn mục cấp danh mục thì sáu ngăn
    giống nhau là đúng bản chất, ép khác đi mới là bịa.
    """
    import hashlib
    err = []
    p = C.NOTES_DIR / f"ua-portfolio_{label}.json"
    if not p.exists():
        return []
    n = json.loads(p.read_text(encoding="utf-8"))
    per_cate = [x for f in ("quyet_dinh", "canh_bao") for x in (n.get(f) or [])
                if isinstance(x, dict) and [c for c in (x.get("cate") or []) if c != "ALL"]]
    if not per_cate:
        return []
    segs = {}
    for code, v in panes(html).items():
        seg = _chapter_html((v["panels"].get("p1") or {}).get("html", ""), DEC_CHAP)
        if seg is None:
            err.append(f"[tái diễn] ngăn {code}: không tìm được chương {DEC_CHAP} (Việc cần quyết)")
            continue
        segs[code] = hashlib.md5(re.sub(r"\s+", " ", seg).encode("utf-8")).hexdigest()
    if len(segs) > 1 and len(set(segs.values())) == 1:
        err.append(f"[tái diễn] chương “Việc cần quyết” trùng khít ở cả {len(segs)} ngăn trong khi "
                   f"sổ của kỳ có {len(per_cate)} mục khai riêng category — khối chữ đang không lọc "
                   "theo ngăn đang xem")
    return err


def check_period_days(html: str, label: str) -> list:
    """(16) Tiêu đề khối liền kỳ phải nói ĐÚNG số ngày của kỳ, không gõ cứng.

    Đuôi tiêu đề từng gõ cứng "31 ngày liền trước", nên mọi kỳ 30 ngày (tháng 4, 6, 9, 11) in sai
    độ dài kỳ — sai ở đúng chỗ người đọc dùng để biết hai kỳ có so được với nhau không.
    """
    days = period_days(label)
    got = sorted(set(_DAYS_RE.findall(html)))
    if not got:
        return ["[tái diễn] không tiêu đề khối liền kỳ nào nói độ dài kỳ — người đọc không biết hai "
                "kỳ có cùng số ngày hay không"]
    bad = [g for g in got if int(g) != days]
    return ([f"[tái diễn] tiêu đề khối liền kỳ ghi {bad} ngày trong khi kỳ {label} dài {days} ngày "
             "— độ dài kỳ phải đọc từ kỳ, không gõ cứng"] if bad else [])


def check_thin_chips(html: str) -> list:
    """(17) Ba luật của ô so kỳ, soi TRÊN TRANG chứ không hỏi lại hàm dựng.

    Mẫu mỏng và độ phủ là hai tín hiệu khác nhau và chỉ một cái chặn `%`:
      * `n_pair == 0` → in `—` kèm chip *không so được*, TUYỆT ĐỐI không có phần trăm (quy về 0 là
        bịa một phép so: "không đo được" khác "không đổi");
      * độ phủ < 60% → chặn `%`, in mức chênh tuyệt đối — đây chính là chỗ đã đẻ ra "iOS +317% cùng
        kỳ" khi cửa hàng chỉ ghép được 5/24 lát;
      * `n_pair ≤ 2` vẫn được in `%` (nó là số thật của đúng hai lát đó) nhưng phải mang chip mẫu
        mỏng, để không ai đọc nó như mức của cả tầng.
    """
    err = []
    for c in cells(html):
        plain = re.sub(r"<[^>]+>", "", c)
        has_pct = bool(PCT_RE.search(plain))
        if "không so được" in c and has_pct:
            err.append("[tái diễn] ô mang chip “không so được” mà vẫn in phần trăm: "
                       f"{plain.strip()[:70]} — không ghép được lát nào thì không có phép so nào")
            break
    for c in cells(html):
        plain = re.sub(r"<[^>]+>", "", c)
        m = re.search(r"phủ (\d+)%", plain)
        if m and PCT_RE.search(plain):
            err.append(f"[tái diễn] ô độ phủ {m.group(1)}% (dưới {int(B.MIN_COVER)}%) vẫn in phần "
                       f"trăm: {plain.strip()[:70]} — phần ghép quá mỏng thì phần trăm nói dối")
            break
    for c in cells(html):
        plain = re.sub(r"<[^>]+>", "", c)
        if (PCT_RE.search(plain) and re.search(r"\(n=[12] lát ghép\)", plain)
                and "mẫu mỏng" not in plain):
            err.append(f"[tái diễn] ô in phần trăm trên 1–2 lát ghép mà không có chip mẫu mỏng: "
                       f"{plain.strip()[:70]}")
            break
    return err


def check_yoy_no_why(html: str) -> list:
    """(18) Chương cùng kỳ của tab nền tảng KHÔNG được có cột "Vì sao".

    Sổ `*_ops.json` của bộ tuần chỉ ghi bản ghi CỦA KỲ NÀY; không tồn tại bản ghi của cùng kỳ năm
    trước. Dựng cột đó ở đây là lấy bản ghi tháng này giải thích chênh lệch của mười hai tháng —
    bịa bằng chứng, và bịa theo kiểu người đọc không thể phát hiện.
    """
    err = []
    for code, v in panes(html).items():
        for pid, plat in PLAT_PANELS:
            seg = _chapter_html((v["panels"].get(pid) or {}).get("html", ""), YOY_MOVERS_CHAP) or ""
            if ">Vì sao<" in seg:
                err.append(f"[tái diễn] ngăn {code}/{plat} chương {YOY_MOVERS_CHAP}: bảng cùng kỳ "
                           "có cột “Vì sao” — không tồn tại bản ghi cài đặt của kỳ năm trước")
    return err


def check_palette(html: str) -> list:
    """(19) Không thêm mã màu: gọi lại chính phép đếm của `visual_lint`, không viết phép thứ hai.

    Trần 18 mã màu / 3 hue đã kín. Viết lại phép đếm ở đây là dựng bản sao thứ hai của một luật —
    hai bản sẽ trôi khỏi nhau đúng vào lúc ai đó nới trần ở một chỗ.
    """
    import visual_lint as VL
    rep = VL.Report()
    clean = re.sub(r"<script[^>]*type=[\"']application/json[\"'][^>]*>.*?</script>", "",
                   html, flags=re.S | re.I)
    VL.check_color(clean, rep)
    return [f"[tái diễn] {i['id']} {i['check']}: {i['detail']}"
            for i in rep.failures if i["id"] in ("G2", "G2b")]


# Nhãn tầng đọc lại từ `render.TIER_CHIP` (blocks nhập render là `R`) — gõ chuỗi ở đây là dựng bản
# sao thứ hai của một luật, và hai bản sẽ trôi khỏi nhau đúng vào lúc ai đó đổi chữ trên nhãn.
_T1_MARK = B.R.TIER_CHIP[1]
_T3_MARK = B.R.TIER_CHIP[3]


def tier3_cells(html: str) -> list:
    """[(mã nhóm, nền tảng, thị trường, ô “Vì sao”)] của mọi Ô đang bật nhãn "chưa quy được"."""
    out = []
    for code, v in panes(html).items():
        for pid, plat in PLAT_PANELS:
            seg = _chapter_html((v["panels"].get(pid) or {}).get("html", ""), WHY_CHAP) or ""
            if ">Vì sao<" not in seg:
                continue
            for market, why in _movers_rows(seg):
                if _T3_MARK in why:
                    out.append((code, plat, market, why))
    return out


def check_tier3_cells(html: str, rolls: dict, label: str) -> list:
    """(20) Nhãn "chưa quy được" là nhãn của Ô (nền tảng × thị trường), KHÔNG phải của ngăn.

    `analysis.reasons_for` bật nhãn tầng 3 cho từng ô, khi ô đó không có bản ghi tầng 1 nào thuộc
    sản phẩm CÓ MẶT trong chính nó. Một ngăn có bản ghi ở thị trường này mà không có ở thị trường
    kia là chuyện thường: kỳ 07/2026 có 9 ô bật nhãn, trong đó 6 ô nằm trong ngăn mà một thị
    trường KHÁC của cùng ngăn đang có bản ghi riêng (ZH/Android: PH trống trong khi TH có `HA` ·
    KO/Android: Other/IN/MX trống trong khi VN có `MTK` · MULTI/Android: Other/MM trống trong khi
    US/JP/DE có `TS`). Vì vậy phép kiểm phải hỏi TỪNG Ô, và hỏi đúng hai câu:

      * ô nào bật nhãn "chưa quy được" thì KHÔNG được đồng thời mang nhãn "có bản ghi" — hai nhãn
        này phủ định nhau, đọc cạnh nhau là trang tự cãi chính mình (vế này soi thẳng trên HTML,
        không cần sổ nên không thể hỏng cùng lúc với sổ);
      * ô nào bật nhãn "chưa quy được" thì SỔ của kỳ phải thật sự không có bản ghi tầng 1 nào khớp
        ô đó và thuộc sản phẩm có mặt trong ô — vế đảo là: ô CÓ bản ghi riêng thì cấm dán nhãn.

    Phép này KHÔNG nói gì về chiều ngược lại ("không có bản ghi ⇒ phải bật nhãn"): còn một vế nữa
    là quan sát tầng 2 kèm ngưỡng phân rã, nằm trọn trong `reasons_for`; chép lại ngưỡng đó ở đây
    là dựng bản sao thứ hai của cùng một luật.
    """
    err = []
    S = D.load_slices(label)
    for code, v in panes(html).items():
        roll = rolls.get(code) or {}
        for pid, plat in PLAT_PANELS:
            seg = _chapter_html((v["panels"].get(pid) or {}).get("html", ""), WHY_CHAP) or ""
            if ">Vì sao<" not in seg:
                continue
            for market, why in _movers_rows(seg):
                if _T3_MARK not in why:
                    continue
                if _T1_MARK in why:
                    err.append(f"[tái diễn] ngăn {code}/{plat}/{market}: ô vừa mang nhãn “chưa quy "
                               "được” vừa mang nhãn “có bản ghi” — hai nhãn phủ định nhau, ô có "
                               "bản ghi thì đã quy được")
                own = A.records(S["paid_ops"], S["aso_ops"], plat, market, 1,
                                allow_products=A.products_in_cell(roll, plat, market))
                if own:
                    who = sorted({r["product"] for r in own if r["product"]}) or ["cấp danh mục"]
                    err.append(f"[tái diễn] ngăn {code}/{plat}/{market}: ô dán nhãn “chưa quy "
                               f"được” trong khi sổ của kỳ có {len(own)} bản ghi tầng 1 khớp ô này "
                               f"và thuộc sản phẩm có mặt trong ô ({who})")
    return err


def check_recur(html: str, label: str, ov: dict) -> list:
    """Chạy cả nhóm phép (9)–(20). Bảng gộp dựng MỘT lần cho mỗi ngăn rồi dùng chung."""
    rolls = {code: D.rollups(ov, code) for code in panes(html)}
    err = check_why_products(html, rolls)
    err += check_commands(html, rolls)
    err += check_channel_sums(html, label, ov)
    err += check_all_pane_union(html, label, ov)
    err += check_global_records(html, label)
    err += check_notes_by_cate(html, label)
    err += check_period_days(html, label)
    err += check_thin_chips(html)
    err += check_yoy_no_why(html)
    err += check_palette(html)
    err += check_tier3_cells(html, rolls, label)
    return err


# ─────────────────────────────────────────────────────────── T3 · trang thật
DOM_JS = r"""
() => {
  const qa = (s, r) => [...(r||document).querySelectorAll(s)];
  const vis = e => !!(e && e.offsetParent !== null);
  const pane = qa('.langpane').filter(vis);
  const out = {langs: pane.map(p => p.dataset.l), panels: [], chapters: [], kpi: []};
  pane.forEach(p => {
    qa(':scope > .panel', p).filter(vis).forEach(s => out.panels.push(s.id));
    qa(':scope > .panel', p).filter(vis).forEach(s => {
      out.chapters = qa('.chapter-anchor h2', s).filter(vis).map(h => h.textContent.trim());
    });
    out.kpi = qa('.kpi-zone .kpi-value', p).filter(vis).map(v => v.textContent.trim());
  });
  out.tabOn = qa('.tab[aria-selected="true"]').map(b => b.textContent.trim());
  const sel = document.getElementById('cat');
  out.catValue = sel ? sel.value : null;
  out.catCount = sel ? sel.options.length : 0;
  out.catOff = sel ? qa('option[disabled]', sel).map(o => o.value) : [];
  out.catNote = (document.querySelector('.cat-count')||{}).textContent || '';
  out.scopeCat = (document.getElementById('scope-cat')||{}).textContent || '';
  out.meta = qa('.meta-head dd').map(d => (d.textContent||'').trim());
  out.wide = document.documentElement.scrollWidth > window.innerWidth + 1;
  return out;
}
"""


def check_artifact(doc_artifact: str, tmp_dir: Path) -> list:
    """Soi BẢN ARTIFACT trên trình duyệt — bản nội bộ xanh KHÔNG chứng minh bản artifact chạy.

    Bản artifact là một biến đổi của trang (cắt nút đổi nền, đổi khối theme), nên nó có thể chết JS
    trong khi bản nội bộ vẫn tốt. Ngày 24/08/2026 đúng chuyện đó: phép cắt khối JS trượt im lặng,
    `btn` thành null, `label()` ném lỗi và mọi đoạn JS sau đó chết — bấm tab không ăn, 98 chương ở
    dưới trong suốt vì hiệu ứng hiện dần không bao giờ được bật. Cổng chỉ soi bản nội bộ nên không
    thấy gì. Từ nay soi cả hai.
    """
    err: list = []
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[artifact] không mở được trình duyệt: {e}"]
    # Artifact được nhúng vào khung doctype/head/body ở phía claude.ai — dựng lại đúng khung đó.
    head = ('<!doctype html><html lang="vi"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1"></head><body>')
    page_html = head + doc_artifact + "</body></html>"
    f = tmp_dir / "artifact_check.html"
    f.write_text(page_html, encoding="utf-8")
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 1000})
        js_err: list = []
        page.on("pageerror", lambda e: js_err.append(str(e)))
        page.goto(f.resolve().as_uri())
        page.wait_for_timeout(400)
        # Hiệu ứng hiện dần bật theo tầm nhìn, nên phải CUỘN HẾT TRANG rồi mới đếm — đếm ngay khi
        # mở trang thì chương ở dưới còn trong suốt một cách hợp lệ.
        for _ in range(200):
            done = page.evaluate("() => { const y = window.scrollY; window.scrollBy(0, 800); "
                                 "return window.scrollY === y; }")
            page.wait_for_timeout(20)
            if done:
                break
        page.evaluate("() => window.scrollTo(0, 0)")
        page.wait_for_timeout(700)
        d = page.evaluate("""() => {
          const qa = s => [...document.querySelectorAll(s)];
          /* Chỉ đếm chương ĐANG được trình bày: chương của tab khác và của category chưa chọn
             nằm trong khối hidden nên không bao giờ vào tầm nhìn — đếm cả chúng thì cổng đỏ oan. */
          const ch = qa(".chapter").filter(c => c.offsetParent !== null);
          return {
            chapters: ch.length,
            shown: ch.filter(c => +getComputedStyle(c).opacity > 0.5).length,
            tabs: qa(".tab").length,
            themebtn: qa(".themebtn").length,
            cat: !!document.getElementById("cat"),
          };
        }""")
        if js_err:
            err.append(f"[artifact] JS chết ngay khi mở trang: {js_err[0][:140]} — mọi thứ phía sau "
                       "câu lỗi không chạy (không bấm được tab, chương ở dưới không hiện)")
        if d["themebtn"]:
            err.append("[artifact] vẫn còn nút đổi nền — bản artifact không có control này")
        if not d["cat"]:
            err.append("[artifact] mất bộ chọn category")
        if d["chapters"] and d["shown"] < d["chapters"]:
            err.append(f"[artifact] cuộn hết trang mà chỉ {d['shown']}/{d['chapters']} chương của "
                       "tab đang mở hiện ra — hiệu ứng hiện dần không được bật, người đọc thấy "
                       "khoảng trắng")
        # bấm sang tab iOS: phải đổi panel thật
        if d["tabs"] == 3:
            page.click('.tab[data-p="p2"]')
            page.wait_for_timeout(150)
            shown = page.evaluate("() => [...document.querySelectorAll('.panel')]"
                                  ".filter(p => p.offsetParent !== null).map(p => p.id)")
            if shown != ["p2"]:
                err.append(f"[artifact] bấm tab iOS mà panel đang hiện là {shown} — không bấm được "
                           "sang tab khác")
        else:
            err.append(f"[artifact] cần đúng 3 nút tab, có {d['tabs']}")
        br.close()
    return err


def check_dom_nojs(html_path: Path) -> list:
    """Mở trang với JS TẮT: bản tĩnh phải đọc được.

    Đây là phép kiểm duy nhất bắt được lỗi "ẩn nội dung để chờ hiệu ứng hiện dần": nếu hiệu ứng
    ẩn nội dung vô điều kiện thì tắt JS là trang trắng, mà luật của báo cáo này là bản tĩnh phải
    đọc được (ảnh chụp gửi đi, in ra giấy, trình duyệt chặn script).
    """
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[trang] không mở được trình duyệt: {e}"]
    err = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        ctx = br.new_context(java_script_enabled=False, viewport={"width": 1440, "height": 1000})
        page = ctx.new_page()
        page.goto(html_path.resolve().as_uri())
        d = page.evaluate("""() => {
          const vis = e => !!(e && e.offsetParent !== null);
          const qa = s => [...document.querySelectorAll(s)];
          const seen = qa('.langpane').filter(vis);
          const chap = qa('.chapter-anchor h2').filter(vis);
          const op = qa('.chapter').map(c => getComputedStyle(c).opacity).filter(o => +o < 0.5);
          return {panes: seen.length, chapters: chap.length, faded: op.length};
        }""")
        if d["panes"] != 1:
            err.append(f"[trang] tắt JS: phải hiện đúng một ngăn, đang hiện {d['panes']} — "
                       "không đọc được")
        if d["chapters"] < 5:
            err.append(f"[trang] tắt JS: chỉ thấy {d['chapters']} chương — không đọc được")
        if d["faded"]:
            err.append(f"[trang] tắt JS: {d['faded']} chương còn bị làm mờ (opacity < 0,5) — "
                       "không đọc được")
        br.close()
    return err


def check_dom(html_path: Path, langs: list, ov: dict) -> list:
    err: list = []
    hd = has_data(ov)
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:  # pragma: no cover
        return [f"[trang] không mở được trình duyệt: {e} — chạy `python setup.py` rồi kiểm lại"]
    active = [L["code"] for L in langs if L["active"]]
    inactive = [L["code"] for L in langs if not L["active"]]
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 1000})
        js_err: list = []
        page.on("pageerror", lambda e: js_err.append(str(e)))
        page.goto(html_path.resolve().as_uri())
        page.wait_for_selector(".langpane", timeout=20000)

        seen_kpi = {}
        for code in active:
            page.select_option("#cat", code)
            page.wait_for_timeout(60)
            for i, pid in enumerate(("p1", "p2", "p3")):
                page.click(f'.tab[data-p="{pid}"]')
                page.wait_for_timeout(60)
                d = page.evaluate(DOM_JS)
                if d["langs"] != [code]:
                    err.append(f"[trang] chọn nhóm {code} nhưng đang hiện {d['langs']}")
                if d["panels"] != [pid]:
                    err.append(f"[trang] {code}: bấm tab {i + 1} nhưng đang hiện {d['panels']}")
                nch = len(d["chapters"])
                plat = {"p2": "iOS", "p3": "Android"}.get(pid, "")
                if pid == "p1":
                    want = len(B.STRUCTURE["overview"])
                elif not hd.get((code, plat)):
                    want = len(B.STRUCTURE_EMPTY["platform"])
                else:
                    want = (len(B.STRUCTURE["platform"])
                            + len(B.STRUCTURE_EXTRA.get(plat, [])))
                if nch != want:
                    err.append(f"[trang] {code}/{pid}: hiện {nch} chương, cần {want}")
                if len(d["tabOn"]) != 1:
                    err.append(f"[trang] {code}/{pid}: {len(d['tabOn'])} nút tab đang bật")
                if d["catValue"] != code:
                    err.append(f"[trang] {code}: dropdown đang ở {d['catValue']}")
                if not all((x or "").strip() for x in d["meta"]):
                    err.append("[trang] khối thông tin đầu trang có ô rỗng khi xem trên trang thật")
            seen_kpi[code] = page.evaluate(DOM_JS)["kpi"]
        if len(active) > 1:
            uniq = {tuple(v) for v in seen_kpi.values()}
            if len(uniq) == 1:
                err.append("[trang] đổi nhóm ngôn ngữ mà số đầu bảng không đổi — bộ chọn không "
                           "thật sự lọc")
        if len(seen_kpi.get("ALL") or []) < 4:
            err.append(f"[trang] hàng số đầu bảng chỉ có {len(seen_kpi.get('ALL') or [])} ô")
        off = set(page.evaluate(DOM_JS)["catOff"])
        for code in inactive:
            if code not in off:
                err.append(f"[trang] category {code} không có lát nào mà vẫn chọn được")

        # ── thanh tìm: lọc thật, không làm mất lựa chọn đang xem, Escape trả lại danh sách
        page.select_option("#cat", "ALL")
        page.wait_for_timeout(40)
        full = page.evaluate(DOM_JS)["catCount"]
        page.fill("#catq", "nhat")
        page.wait_for_timeout(80)
        d = page.evaluate(DOM_JS)
        if d["catCount"] >= full:
            err.append(f"[trang] gõ vào thanh tìm mà danh sách category không lọc "
                       f"({d['catCount']}/{full})")
        if d["catValue"] != "ALL":
            err.append("[trang] lọc xong mất lựa chọn đang xem — trang có thể trắng")
        page.fill("#catq", "zzzz-khong-co")
        page.wait_for_timeout(80)
        d = page.evaluate(DOM_JS)
        if "không có category nào khớp" not in (d["catNote"] or ""):
            err.append("[trang] lọc không khớp gì mà không nói ra")
        if d["catValue"] != "ALL":
            err.append("[trang] lọc không khớp gì mà bỏ luôn lựa chọn đang xem")
        page.fill("#catq", "")
        page.wait_for_timeout(80)
        if page.evaluate(DOM_JS)["catCount"] != full:
            err.append("[trang] xoá thanh tìm mà danh sách category không trở lại đủ")
        # ── bàn phím: gõ rồi Enter phải đổi được pane, không cần chuột
        if len(active) > 1:
            other = next((c for c in active if c != "ALL"), None)
            lbl = C.lang_label(other)
            page.fill("#catq", lbl.split()[-1])
            page.wait_for_timeout(60)
            page.focus("#catq")
            page.keyboard.press("Enter")
            page.wait_for_timeout(80)
            d = page.evaluate(DOM_JS)
            if d["langs"] != [other] and d["catValue"] != other:
                err.append(f"[trang] gõ tên category rồi Enter không chuyển được sang {other}")
            if d["scopeCat"] and lbl.split()[-1].lower() not in d["scopeCat"].lower():
                err.append("[trang] khối đầu trang không cập nhật category đang xem")
            page.fill("#catq", "")
            page.select_option("#cat", "ALL")
            page.wait_for_timeout(60)
        page.set_viewport_size({"width": 390, "height": 900})
        page.wait_for_timeout(120)
        if page.evaluate(DOM_JS)["wide"]:
            err.append("[trang] ở 390px trang cuộn ngang — bảng/biểu phải tự cuộn trong khung")
        br.close()
    if js_err:
        err.append(f"[trang] lỗi JS khi mở trang: {js_err[0][:120]}")
    return err


# ─────────────────────────────────────────────────────────── chạy
def run(html_path: Path, label: str, langs: list, dom: bool = True,
        verbose: bool = True, artifact: str | None = None) -> list:
    html = html_path.read_text(encoding="utf-8")
    ov = D.load_slices(label)["ov"]
    err = check_shell(html, langs, ov)
    err += check_data(html, label, ov)
    err += check_no_borrow(html)
    err += check_recur(html, label, ov)
    err += check_notes(label)
    if dom:
        err += check_dom(html_path, langs, ov)
        err += check_dom_nojs(html_path)
        if artifact:
            import tempfile
            with tempfile.TemporaryDirectory() as td:
                err += check_artifact(artifact, Path(td))
    if verbose:
        n = len(err)
        print(f"  {PASS if not n else FAILM} cổng kiểm: "
              + ("khuôn + dữ liệu + trang thật đều sạch" if not n else f"{n} lỗi"))
        for e in err:
            print(f"    {FAILM} {e}")
        declare_provenance(label)
    # Kết luận phải RA FILE, không chỉ ra màn hình — xem `write_result`.
    p = write_result(html_path, label, err, D.slice_freshness(label))
    if verbose:
        print(f"  {PASS} kết quả cổng của kỳ đã ghi: {p.relative_to(C.ROOT).as_posix()}")
    return err


# ─────────────────────────────────────────────── khai độ tươi của nguồn (cổng D6)

def declare_provenance(label: str) -> dict:
    """KHAI lát này dựng từ đời nào của kho thô — không phải một phép kiểm đỏ/xanh.

    Ba tầng cổng ở trên chỉ đối chiếu TRANG với LÁT; chưa tầng nào hỏi lát có còn khớp kho
    dữ liệu thô không. Nên một báo cáo dựng lại từ lát cũ vẫn nhận đủ dấu "sạch" — đúng lỗ
    hổng đo được 26/08/2026 trên kỳ 2026-07.

    Phép đối chiếu nằm ở `data.slice_freshness`: nó băm lại TỪNG file nguồn ghi trong khối
    `_provenance` của lát, bằng chính hàm băm-sau-chuẩn-hoá-xuống-dòng của bộ tuần. Nên câu
    in ra dưới đây nêu được đích danh nguồn nào đã đổi, không chỉ "hình như cũ".

    VÌ SAO KHÔNG LÀM CỔNG ĐỎ: lát cũ KHÔNG có nghĩa số trên trang sai; nó có nghĩa số đó là
    số của một đời dữ liệu cũ hơn — quyết định dựng lại lát là của người chạy (dựng lại đổi
    số của cả báo cáo tuần). Cổng đỏ ở đây sẽ chặn cả việc in lại y nguyên một bản đã trình.
    Vì vậy: luôn nói ra, không bao giờ tự chặn.
    """
    f = D.slice_freshness(label)
    tt = f.get("trang_thai")
    if tt == "khop":
        print(f"  {PASS} nguồn — provenance: khớp · {f.get('n_nguon') or 0} file thô còn nguyên "
              f"nội dung (lát dựng {D.ngay_vn(f['dung_luc'])})"
              + (" · bộ dựng tuần đang sửa dở" if f.get("weekly_dirty") else ""))
    elif tt == "lech":
        print(f"  {WARN} nguồn — provenance: lệch · lát dựng {D.ngay_vn(f['dung_luc'])} không còn "
              f"khớp kho thô, trang này mang số của đời dữ liệu cũ:")
        for ly in f.get("ly_do") or []:
            print(f"      · {ly}")
    else:
        for ly in f.get("ly_do") or ["không rõ"]:
            print(f"  {WARN} nguồn — provenance: không xác minh được · {ly}")
    for gc in f.get("ghi_chu") or []:
        print(f"      · ghi chú: {gc}")
    return f


# ─────────────────────────────────────── file kết quả của kỳ (cổng D6, mục 5)

#: Kết quả cổng của mỗi kỳ nằm trong thư mục con của kho trang, cùng lối đặt tên với
#: `_notes/` và `_mock/` — không rải file JSON lẫn vào giữa các bản HTML.
RESULT_DIR = "_gate"


def result_path(label: str) -> Path:
    """Đường dẫn file kết quả cổng của MỘT kỳ."""
    return C.VISUAL / RESULT_DIR / f"portfolio_{label}.json"


def write_result(html_path: Path, label: str, err: list, prov: dict) -> Path:
    """Ghi kết quả cổng + dấu vết nguồn của kỳ ra đĩa. Trả đường dẫn file đã ghi.

    VÌ SAO PHẢI RA FILE, KHÔNG CHỈ IN MÀN HÌNH. Kết luận "trang này dựng từ đời dữ liệu nào"
    chỉ có giá trị nếu bản đã xuất MANG THEO nó: người mở trang vào tuần sau không có màn
    hình của lượt chạy hôm nay, và một dòng đã cuộn qua thì không ai đối chiếu lại được. Bộ
    báo cáo tuần đã làm đúng vậy (`gate.json` của kỳ, khoá `provenance`); đây là bản tương
    ứng cho báo cáo danh mục.

    BA GIÁ TRỊ CHO `provenance`, KHÔNG HAI: "không xác minh được" (lát cũ chưa mang sổ nguồn)
    khác hẳn "khớp". Trộn hai thứ đó lại là cấp con dấu cho thứ chưa ai kiểm.

    KHÔNG GHI GIỜ KIỂM vào file này — cùng lý do bộ tuần để giờ dựng ở `build-stamp.json`
    riêng: dữ liệu không đổi thì file kết quả phải giống nhau từng byte giữa hai lượt chạy,
    nếu không nó hiện "đã sửa" ở `git status` sau mỗi lần chạy và không ai tách được nhiễu
    với thay đổi thật.
    """
    M = D.weekly_manifest()
    rec = {
        "ky": label,
        "trang": html_path.name,
        "ket_luan": "đạt" if not err else "chưa đạt",
        "so_loi": len(err),
        "loi": list(err[:40]),
        "provenance": {"khop": "khớp", "lech": "lệch"}.get(prov.get("trang_thai"),
                                                           "không xác minh được"),
        "provenance_chi_tiet": {k: v for k, v in prov.items() if not k.startswith("_")},
        # Băm SAU CHUẨN HOÁ XUỐNG DÒNG: bản HTML nằm trong git, băm nguyên byte sẽ đổi sau
        # mỗi lần checkout trên máy cấu hình khác dù nội dung y hệt.
        "trang_sha256_lf": (M.sha256_lf(html_path)[0] if M and html_path.exists() else None),
    }
    p = result_path(label)
    p.parent.mkdir(parents=True, exist_ok=True)
    # `newline="\n"` là bắt buộc: `.gitattributes` khai LF cho file văn bản, ghi CRLF là để
    # file hiện "đã sửa" vĩnh viễn trong `git status`.
    p.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n",
                 encoding="utf-8", newline="\n")
    return p


def main(argv=None) -> int:
    import run as RUN
    ap = argparse.ArgumentParser(description="Cổng kiểm báo cáo danh mục UA")
    ap.add_argument("--period", required=True)
    ap.add_argument("--html")
    ap.add_argument("--no-dom", action="store_true")
    a = ap.parse_args(argv)
    from period import Period
    spec = RUN.resolve_spec(a.period)
    P = Period.from_iso_week(spec)
    label = P.label
    if a.html:
        p = Path(a.html)
    else:
        ym = label[:7].replace("-", "")
        p = C.VISUAL / f"all_visual_ua_{ym}_portfolio_{label}.html"
    if not p.exists():
        print(f"Chưa có trang {p} — chạy `python scripts/ua_portfolio/run.py --period {a.period}`")
        return 2
    langs = RUN.build_ctx(spec, label, P)["langs"]
    return 1 if run(p, label, langs, dom=not a.no_dom) else 0


if __name__ == "__main__":
    raise SystemExit(main())
