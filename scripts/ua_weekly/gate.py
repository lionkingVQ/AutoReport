#!/usr/bin/env python3
"""Cổng kiểm cấu trúc của báo cáo tuần UA — ba tầng, mỗi tầng bắt một loại lỗi khác.

VÌ SAO VIẾT LẠI. Cổng cũ tìm chuỗi văn bản trong file HTML. Nhưng toàn bộ trang là
MỘT khuôn tĩnh: mọi nhãn — "Nguồn bản ghi", "Quan sát từ chi tiêu", "So liền kỳ",
"So cùng kỳ năm trước" — nằm trong đoạn mã dựng trang, nên chúng CÓ MẶT trong file
bất kể dữ liệu tuần đó ra sao. Nói cách khác cổng cũ chỉ chứng minh "khuôn còn
nguyên", rồi in ra câu như thể đã chứng minh "báo cáo có đủ hai bảng so sánh và có
khối quan sát tách riêng". Một tuần mà bảng cùng kỳ rỗng, bảng thao tác không có
dòng nào, hay mốc dữ liệu bị bỏ trống vẫn qua cổng.

Ba tầng:

  T1 · KHUÔN   — điểm neo mục/khối, đúng thứ tự, ĐÚNG SỐ LẦN. Điểm neo lấy từ
                 `render.anchors()` (nguồn cấu trúc duy nhất), không gõ lại.
  T2 · DỮ LIỆU — soi 6 tầng payload + sổ ghi chú + sổ nguồn: mọi thao tác có nguồn
                 bản ghi, không mục "suy từ" nào nằm trong bảng thao tác (CẢ hai tab
                 có bảng thao tác riêng), mỗi lát có số phải có đủ ba kỳ, mọi lát có
                 số phải CHỌN ĐƯỢC bằng ô chọn, mỗi tab có ít nhất một dòng nguồn
                 mang mốc ngày.
  T3 · TRANG THẬT — mở trang bằng trình duyệt, đi qua từng lát của CẢ BA tab, đọc DOM
                 sau khi JS dựng: có đúng 3 mục theo thứ tự, có CẢ hai bảng so sánh và
                 mỗi bảng có dòng số, khối quan sát tách khỏi bảng thao tác, bảng thao
                 tác có cột "Nguồn bản ghi" khi có dòng, header 5 trường có GIÁ TRỊ.
                 Đây là tầng duy nhất nói được điều gì về thứ NGƯỜI ĐỌC thấy.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

HTML_NAME = "weekly-ua-report.html"
LAYERS = ("aso_slices.json", "paid_slices.json", "ov_slices.json", "aso_ops.json",
          "paid_ops.json", "paid_short.json")

# Tab nào lấy bảng thao tác / khối quan sát từ khối nào trên trang.
ACT_HOST = {"ov": "ovActs", "aso": "acts", "paid": "pActs"}
OBS_HOST = {"ov": "ovObs", "aso": "asoObs", "paid": "paidObs"}
CHART_HOST = {"ov": "ovChart", "aso": "chart", "paid": "pChart"}


# ─────────────────────────────────────────────── T1 · khuôn
def check_shell(html: str, anchors: list) -> list:
    err = []
    # thứ tự
    pos = -1
    for a in anchors:
        i = html.find(a, pos + 1)
        if i < 0:
            err.append(f"[khuôn] thiếu mục/khối: {a[:60]}")
        elif i < pos:
            err.append(f"[khuôn] sai thứ tự: {a[:60]} đứng trước mục lẽ ra ở trên nó")
        else:
            pos = i
    # số lần xuất hiện — chống nhân bản một mục thành hai (cổng cũ không bắt được)
    from collections import Counter
    want = Counter(anchors)
    for a, n in want.items():
        got = html.count(a)
        if got != n:
            err.append(f"[khuôn] “{a[:44]}” xuất hiện {got} lần, phải {n} lần")
    for name, needle in (("ô chọn thị trường", 'id="mkRow"'), ("hai tab", 'id="segTab"'),
                         ("chân trang", 'id="foot"')):
        if needle not in html:
            err.append(f"[khuôn] thiếu {name}")
    return err


# Nhận diện họ nguồn từ chữ người viết — cụ thể trước, chung sau.
_FAMILY = [
    ("giao diện theo nguồn", ("play_ui",)),
    ("lượt cài trên thiết bị", ("play_gcs_install",)),
    ("tự động theo nguồn", ("play_gcs_src",)),
    ("tự động theo thị trường", ("play_gcs",)),
    ("app store connect", ("asc",)),
    ("apple search ads", ("asa", "asa_bid")),
    ("google ads", ("google_ads", "google_ads_history")),
    ("play console", ("play_ui", "play_gcs", "play_gcs_src", "play_gcs_install")),
    ("google play", ("play_ui", "play_gcs", "play_gcs_src", "play_gcs_install")),
    ("tiktok", ("tiktok",)),
    ("meta", ("meta",)),
]
# Chỉ soi ngày được TRÌNH BÀY NHƯ MỐC DỮ LIỆU. Ngày khác trong câu là văn xuôi
# (ví dụ "lát Facebook của file gộp phồng ×2 từ 01/04/2026" — đó là mốc một lỗi dữ
# liệu, không phải mốc độ phủ) nên soi mọi ngày sẽ báo oan.
_VINTAGE = re.compile(r"số\s+có\s+đến\s*(?:ngày\s*)?(\d{2}/\d{2}/\d{4}|\d{4}-\d{2}-\d{2})",
                      re.IGNORECASE)


def _stale_vintage(notes: dict, book: dict) -> list:
    """Mốc "số có đến ngày X" người viết không được CŨ HƠN mốc đo được quá 7 ngày.

    Lỗi đã gặp trên bản thật: dòng người viết còn ghi "số có đến 05/08/2026" trong khi
    dữ liệu đã tới 20/08 — người đọc tin dòng chữ rồi kết luận báo cáo thiếu 15 ngày.
    Mốc thật giờ tự sinh từ sổ nguồn, nên dòng người viết chỉ còn là chỗ dễ lệch.
    """
    import manifest as _mf
    from datetime import date as _date

    per_kind: dict[str, str] = {}
    for r in _mf.all_sources(book):
        k, v = r.get("kind"), r.get("date_max")
        if k and v:
            per_kind[k] = max(per_kind.get(k, ""), v)
    if not per_kind:
        return []

    def parse(s: str):
        s = s.strip()
        for fmt in ("%d/%m/%Y", "%Y-%m-%d"):
            try:
                from datetime import datetime
                return datetime.strptime(s, fmt).date()
            except ValueError:
                continue
        return None

    out = []
    for tab in ("aso", "paid", "overview"):
        for i, line in enumerate((notes.get("sources") or {}).get(tab) or []):
            txt = str(line)
            m = _VINTAGE.search(txt)
            if not m:
                continue
            said = parse(m.group(1))
            if said is None:
                continue
            low = txt.lower()
            kinds = next((ks for key, ks in _FAMILY if key in low), None)
            if not kinds:
                continue
            got = [per_kind[k] for k in kinds if k in per_kind]
            if not got:
                continue
            newest = _date.fromisoformat(max(got))
            if (newest - said).days > 7:
                out.append(
                    f"[nguồn] `sources.{tab}[{i}]` ghi “số có đến {m.group(1)}” nhưng dữ liệu "
                    f"đã tới {newest} (lệch {(newest - said).days} ngày) — bỏ mốc khỏi dòng "
                    f"ghi chú (mốc thật đã tự sinh từ sổ nguồn) hoặc cập nhật lại.")
    return out


# ─────────────────────────────────────────────── T2 · dữ liệu
def check_data(week_dir: Path, notes: dict) -> list:
    err = []
    for f in LAYERS:
        if not (week_dir / f).exists():
            err.append(f"[dữ liệu] thiếu tầng {f}")
    if err:
        return err

    def js(name):
        return json.loads((week_dir / name).read_text(encoding="utf-8"))

    aso, paid, ov = js("aso_slices.json"), js("paid_slices.json"), js("ov_slices.json")
    aops, pops = js("aso_ops.json"), js("paid_ops.json")

    # (a) luật bằng chứng — áp cho CẢ HAI tab. Bản cũ chỉ soi paid_ops, nên một mục
    #     "suy từ chỉ số" ở tab ASO vẫn vào được bảng thao tác mà cổng vẫn xanh.
    for tab, book in (("ASO", aops), ("Paid", pops)):
        for key, items in (book.get("ops") or {}).items():
            for it in items:
                src = (it.get("src") or "").strip()
                short = (it.get("short") or "")[:60]
                if not src:
                    err.append(f"[bằng chứng] thao tác {tab} không có nguồn bản ghi: {key} · {short}")
                elif "suy từ" in src.lower():
                    err.append(f"[bằng chứng] thao tác {tab} lấy nguồn là suy diễn "
                               f"({src}): {key} · {short} — phải nằm ở khối quan sát")
        for key, items in (book.get("obs") or {}).items():
            for it in items:
                if not (it.get("short") or "").strip():
                    err.append(f"[bằng chứng] quan sát {tab} không có nhãn: {key}")

    # (b) lát có số phải có đủ ba kỳ — thiếu kỳ nào thì một trong hai bảng so sánh rỗng
    for k, v in (aso.get("slices") or {}).items():
        if (v or {}).get("state") != "ok":
            continue
        fun = v.get("funnel") or {}
        for per in ("cur", "pop", "yoy"):
            if per not in fun:
                err.append(f"[dữ liệu] lát ASO {k} thiếu kỳ `{per}` — bảng so sánh sẽ rỗng")
        if not v.get("trend"):
            err.append(f"[dữ liệu] lát ASO {k} không có chuỗi tuần (mục 2 rỗng)")
    # Tab Overview: `total`/`organic` ĐƯỢC PHÉP là None ở một kỳ (kỳ đó không đo được
    # phần tự nhiên — thà để trống hơn lấy 0). Nhưng KHÓA của cả ba kỳ phải có mặt,
    # không thì bảng so sánh không dựng được ô nào.
    for k, v in (ov.get("slices") or {}).items():
        if (v or {}).get("state") != "ok":
            continue
        for field in ("total", "ads", "organic", "share", "spend"):
            cell = v.get(field)
            if not isinstance(cell, dict):
                err.append(f"[dữ liệu] lát Overview {k} thiếu khối `{field}`")
                continue
            for per in ("cur", "pop", "yoy"):
                if per not in cell:
                    err.append(f"[dữ liệu] lát Overview {k} · `{field}` thiếu kỳ `{per}` "
                               "— bảng so sánh sẽ rỗng")
        if not v.get("trend"):
            err.append(f"[dữ liệu] lát Overview {k} không có chuỗi tuần (mục 2 rỗng)")
        if not v.get("basis"):
            err.append(f"[dữ liệu] lát Overview {k} không ghi mẫu số (`basis`) — "
                       "trang phải in ra User tổng của lát này dựng từ đâu")

    for k, v in (paid.get("slices") or {}).items():
        if (v or {}).get("state") != "ok":
            continue
        chans = v.get("channels") or []
        if not chans:
            err.append(f"[dữ liệu] lát Paid {k} có state=ok nhưng không có kênh nào")
        for c in chans:
            for per in ("cur", "pop", "yoy"):
                if per not in c:
                    err.append(f"[dữ liệu] lát Paid {k} · kênh {c.get('channel')} "
                               f"thiếu kỳ `{per}`")

    # (c) khoá lát phải đúng dạng — sai dạng thì ô chọn tách sai và lát biến mất im lặng.
    #     Còn "mọi lát có số phải CHỌN ĐƯỢC" thì phải hỏi chính trang (tầng T3): ở đây
    #     mà tự dựng lại tập khoá thì phép kiểm thành vòng tròn, luôn đúng, vô nghĩa.
    for k in (set(aso.get("slices") or {}) | set(paid.get("slices") or {})
              | set(ov.get("slices") or {})):
        if len(k.split("|")) != 3:
            err.append(f"[ô chọn] khoá lát sai dạng: {k!r} (phải là SẢNPHẨM|Store|ThịTrường)")

    # (c2) TRỤC THỊ TRƯỜNG: ba file lát phải khai CÙNG một danh sách, và mọi khoá lát phải
    #      nằm trong danh sách đó (cộng hai rổ gộp). Danh sách do dữ liệu của kỳ quyết
    #      (`common.resolve_market_pool`), nên một file lát cũ trộn với file mới là chuyện
    #      xảy ra được — và trộn trục thị trường thì không ai thấy bằng mắt.
    axes = {n: tuple((b.get("_markets") or {}).get("named") or ())
            for n, b in (("aso", aso), ("paid", paid), ("ov", ov))}
    named = {n: v for n, v in axes.items() if v}
    if not named:
        err.append("[thị trường] không file lát nào khai `_markets` — dựng lại kỳ này "
                   "(bộ dựng cũ không ghi danh sách thị trường của kỳ)")
    elif len(set(named.values())) > 1:
        err.append("[thị trường] ba file lát khai danh sách khác nhau: "
                   + " · ".join(f"{n}={list(v)}" for n, v in named.items()))
    else:
        pool = set(next(iter(named.values()))) | {"Other", "ZZ"}
        bad = sorted({k.split("|")[2] for k in
                      (set(aso.get("slices") or {}) | set(paid.get("slices") or {})
                       | set(ov.get("slices") or {}))
                      if len(k.split("|")) == 3 and k.split("|")[2] not in pool})
        if bad:
            err.append(f"[thị trường] lát mang thị trường ngoài danh sách của kỳ: {bad} — "
                       "một trong ba file lát dựng bằng danh sách khác")

    # (d) mốc dữ liệu: mỗi tab phải có ít nhất một dòng nguồn TỰ SINH mang mốc ngày
    import manifest
    book = manifest.load(week_dir)
    if not book.get("stages"):
        err.append("[nguồn] chưa có sổ nguồn `data_manifest.json` — chạy lại các chặng build")
    else:
        auto = manifest.source_lines(book)
        for tab in ("aso", "paid"):
            lines = auto.get(tab) or []
            if not lines:
                err.append(f"[nguồn] tab {tab} không có nguồn nào trong sổ — "
                           "chặng build không đọc được file nào?")
            dated = [x for x in lines if re.search(r"\d{4}-\d{2}-\d{2}", x)]
            if lines and not dated:
                err.append(f"[nguồn] tab {tab}: không dòng nguồn nào có mốc “số có đến ngày X”")

        err += _stale_vintage(notes, book)

    # (e) chiến dịch bị loại: có khai trong sổ thì phải chảy được ra payload
    ex_notes = notes.get("excluded_campaigns") or []
    ex_data = paid.get("_excluded") or []
    if len(ex_notes) != len(ex_data):
        err.append(f"[dữ liệu] `excluded_campaigns`: sổ ghi chú khai {len(ex_notes)} mục "
                   f"nhưng payload mang {len(ex_data)} — phần khai không tới được báo cáo")

    # (f) lát của chặng build_bus (tab Business của báo cáo DANH MỤC)
    err += check_bus(week_dir)

    return err


# ───────────────────────────── T2c · lát Business (chặng build_bus)
#: Ba khối của `bus_slices.json` → (vị trí mang `*` trong khoá, trường `me`, cấu phần
#: của `me` Ở CHÍNH KHỐI ĐÓ). Bảng này là hợp đồng cộng-khít mà tab Business dựa vào:
#: bổ theo cơ cấu chi phí thì Σ node con phải bằng node cha ở MỌI tầng, không dung sai.
BUS_BLOCKS = {
    "cells": ((), "me", ("me_ads_i", "me_ads_ni", "me_tax")),
    "markets": ((1,), "me", ("me_book", "me_brand")),
    "products": ((1, 2), "me", ("me_tool", "me_hr")),
}
#: Hai đẳng thức của khối `cells` — cấu phần doanh thu phải cộng khít TUYỆT ĐỐI (chúng là
#: MỘT phép đo được tách cột, khác hẳn cặp Paid/Organic vốn là hai phép đo khác nhau).
BUS_REV = ("iap", "admob", "mobile", "web")
#: `Transfer` NGHIỆP VỤ = IAP + Mobile — node cha của `Transfer = User Tổng × %CR_Tổng × ARPPU`.
#: Gõ lại hai cấu phần ở đây là CỐ Ý: cổng phải là ĐƯỜNG THỨ HAI tới cùng con số, không phải một
#: lời gọi lại hằng của bộ dựng — nhập `build_bus.TRANSFER_PARTS` vào thì cổng chỉ còn kiểm chính nó.
BUS_TRANSFER = ("iap", "mobile")
#: Trường ĐÃ BỎ khỏi gói và phải Ở NGUYÊN trạng thái bỏ. Gõ lại danh sách ở đây thay vì nhập
#: `build_bus.DROPPED_FIELDS` là CỐ Ý, cùng lý do với `BUS_TRANSFER` ngay trên: cổng phải là đường
#: thứ hai tới cùng một điều khoản. Nhập từ bộ dựng vào thì bộ dựng bỏ trường khỏi bảng khai của
#: chính nó là cổng cũng lặng lẽ thôi canh trường đó.
BUS_DROPPED = ("re_nonad",)
#: Nền tảng KHÔNG có user trong sổ nội bộ (4.426/4.426 dòng Web rỗng `User tổng`), nên `orders_app`
#: — mẫu số cùng phạm vi của `%CR_Tổng` — phải VẮNG ở lát này và BẰNG `orders` ở mọi lát còn lại.
BUS_WEB_PLATFORM = "Web"


def check_bus(week_dir: Path) -> list:
    """Lát Business: đơn vị · khoá · ba kỳ · và ba đẳng thức cộng-khít.

    Vì sao kiểm ở đây chứ không tin bộ dựng: `build_bus.py` kiểm số NGUỒN trước khi làm
    tròn; cổng này kiểm chính CÁI FILE mà báo cáo danh mục sẽ đọc, sau khi làm tròn. Hai
    phép khác nhau — bản trước của repo đã trả giá đúng chỗ "tin bộ dựng, không soi
    artifact": lát dựng bằng bộ mã cũ vẫn qua cổng và vẫn ghi đè 54 bảng bằng số cũ.
    """
    p = week_dir / "bus_slices.json"
    if not p.exists():
        return [f"[Business] thiếu {p.name} — kỳ này dựng trước khi có chặng `build_bus`; "
                f"chạy `python scripts/ua_weekly/run.py --week {week_dir.name} "
                f"--only build_bus` rồi kiểm lại"]
    try:
        bus = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"[Business] {p.name} không đọc được: {e}"]

    err = []
    if bus.get("_unit") != "VND":
        err.append(f"[Business] `_unit` phải là VND, đang là {bus.get('_unit')!r}")
    if "_fx" in bus:
        # Business Metrics đã ở VND. Có bảng tỷ giá ở đây nghĩa là ai đó quy đổi lần hai.
        err.append("[Business] gói có khoá `_fx` — sổ nội bộ đã ở VND, quy đổi thêm là "
                   "nhân tỷ giá lần thứ hai")
    for key in ("_coverage", "_reconcile", "_fields"):
        if key not in bus:
            err.append(f"[Business] thiếu khối `{key}`")

    for r in ((bus.get("_reconcile") or {}).get("dong") or []):
        if r.get("lech_dong"):
            err.append(f"[Business] khép sổ {r.get('san_pham')} {r.get('thang')} lệch "
                       f"{r['lech_dong']:,} đồng so với oracle MeTotals")
    loai = set((bus.get("_coverage") or {}).get("san_pham_loai_vi_thang_cut") or {})

    for block, (star_at, me_field, me_parts) in BUS_BLOCKS.items():
        rows = bus.get(block)
        if not isinstance(rows, dict):
            err.append(f"[Business] thiếu khối `{block}`")
            continue
        for k, v in rows.items():
            parts = k.split("|")
            if len(parts) != 3:
                err.append(f"[Business] khoá lát sai dạng: {k!r} (phải ba thành phần)")
                continue
            if parts[0] in loai:
                err.append(f"[Business] lát {k} thuộc sản phẩm bị loại vì tháng cụt — "
                           "nó phải KHÔNG có mặt trong payload")
            for i in star_at:
                if parts[i] != "*":
                    err.append(f"[Business] khoá {k!r}: khối `{block}` không có chiều thứ "
                               f"{i + 1}, phải ghi `*` ở đó")
            if parts[2] == "Total":
                err.append(f"[Business] lát {k} mang nhóm gộp 'Total' — file nhóm đó là "
                           "khuôn CŨ đã nhúng sẵn Booking+Branding, cộng thêm là đội đôi")
            for f, cell in v.items():
                if f == "state":
                    continue
                if not isinstance(cell, dict) or set(cell) != {"cur", "pop", "yoy"}:
                    err.append(f"[Business] lát {k} · trường `{f}` phải có đúng ba kỳ "
                               "cur/pop/yoy")
                    continue
                for per, x in cell.items():
                    if x is not None and not isinstance(x, int):
                        # Số nguyên đồng cộng trong JavaScript cho kết quả BẰNG NHAU bất
                        # kể thứ tự; số thực thì không, và cổng của trang đòi lệch = 0.
                        err.append(f"[Business] lát {k} · `{f}.{per}` = {x!r} không phải "
                                   "số nguyên đồng")

            # TRƯỜNG ĐÃ BỎ PHẢI Ở NGUYÊN TRẠNG THÁI BỎ — soi MỘT LẦN mỗi lát, không nằm trong
            # vòng lặp ba kỳ dưới (một khoá thừa không phải ba lỗi khác nhau).
            # `re_nonad` bị bỏ 28/08/2026: không phải điểm đầu (`explore_blocks.BIZ_ROOTS`), không
            # nằm trong `parts` của chiều nào (`remix` bổ `transfer|web|admob`), không có mặt
            # trong `explore.DERIVED_BUS` lẫn `BUS_RATIO_PAIRS` — 16.378 byte KHÔNG AI ĐỌC, và
            # đúng bằng phần đẩy gói nhúng lên 164.381 byte, tức vượt trần 163.840 đúng 541 byte.
            # Phép cũ ở đây so giá trị của nó với `re − admob`; phép mới đòi nó VẮNG. Cổng đổi
            # việc chứ không mất đi — và phép mới canh đúng lớp lỗi còn sống, vì trường không ai
            # đọc thì rất dễ quay lại theo đường "thêm cho đủ bộ".
            for _f in BUS_DROPPED:
                if _f in v:
                    err.append(f"[Business] lát {k} · trường `{_f}` đã quay lại gói — nó bị bỏ vì "
                               f"KHÔNG người tiêu thụ nào đọc, mà nó chiếm 16.378 byte và đẩy gói "
                               f"nhúng vượt trần 160 KB. Bỏ nó khỏi `build_bus.CELL_FIELDS`, "
                               f"đừng nới trần.")

            def g(field, per):
                return (v.get(field) or {}).get(per)

            for per in ("cur", "pop", "yoy"):
                got = [g(f, per) for f in me_parts]
                want = None if all(x is None for x in got) else sum(x or 0 for x in got)
                if g(me_field, per) != want:
                    err.append(f"[Business] lát {k} · `{me_field}.{per}` = "
                               f"{g(me_field, per)!r} ≠ tổng cấu phần của khối "
                               f"`{block}` = {want!r}")
                if block != "cells":
                    continue
                rev = [g(f, per) for f in BUS_REV]
                want_re = None if all(x is None for x in rev) else sum(x or 0 for x in rev)
                if g("re", per) != want_re:
                    err.append(f"[Business] lát {k} · `re.{per}` = {g('re', per)!r} ≠ "
                               f"IAP+Admob+Mobile+Web = {want_re!r}")
                tr = [g(f, per) for f in BUS_TRANSFER]
                want_tr = None if all(x is None for x in tr) else sum(x or 0 for x in tr)
                if g("transfer", per) != want_tr:
                    err.append(f"[Business] lát {k} · `transfer.{per}` = "
                               f"{g('transfer', per)!r} ≠ IAP+Mobile = {want_tr!r}")
                # CÂY BA NHÁNH PHỦ HẾT DOANH THU. Đây KHÔNG phải phép lặp của dòng `re` ở trên: dòng
                # trên canh bốn CẤU PHẦN của nguồn, dòng này canh ba NHÁNH mà trang vẽ. Nguồn thêm
                # cấu phần thứ năm thì dòng trên vẫn xanh (nó đọc `BUS_REV`) còn dòng này đỏ ngay —
                # và nó phải đỏ, vì lúc đó `Transfer` không còn là "phần còn lại có sinh đơn".
                three = [g("transfer", per), g("web", per), g("admob", per)]
                want_3 = None if all(x is None for x in three) else sum(x or 0 for x in three)
                if g("re", per) != want_3:
                    err.append(f"[Business] lát {k} · `re.{per}` = {g('re', per)!r} ≠ "
                               f"Transfer+Web+Admob = {want_3!r} — cây ba nhánh không phủ hết "
                               f"doanh thu, có tiền rơi ngoài cả ba nhánh")
                # `orders_app` — mẫu số và tử số của `%CR_Tổng` phải CÙNG PHẠM VI. Lát Web không có
                # user trong sổ nội bộ nên nó không có khái niệm đơn app: khoá phải VẮNG, không
                # phải bằng 0 (số 0 cộng được, và nó sẽ đi qua mọi bậc gộp như một phép đo thật).
                if parts[1] == BUS_WEB_PLATFORM:
                    if "orders_app" in v:
                        err.append(f"[Business] lát Web {k} mang khoá `orders_app` = "
                                   f"{v['orders_app']!r} — lát Web KHÔNG có khái niệm đơn app")
                elif g("orders_app", per) != g("orders", per):
                    err.append(f"[Business] lát {k} · `orders_app.{per}` = "
                               f"{g('orders_app', per)!r} ≠ `orders.{per}` = {g('orders', per)!r} "
                               f"— lát này không phải Web nên hai số phải bằng nhau từng đơn")
    return err


# ─────────────────────────────────────────────── T3 · trang thật (DOM)
DOM_JS = r"""
() => {
  const q = (s, r) => (r||document).querySelector(s);
  const qa = (s, r) => [...(r||document).querySelectorAll(s)];
  const txt = e => (e ? (e.textContent||'').trim() : '');
  const view = id => q('#'+id);
  const out = {};
  out.header = {};
  ['hReq','hAn','hDate'].forEach(k => out.header[k] = txt(q('#'+k)));
  out.foot = txt(q('#foot'));
  const scan = (root) => {
    const secs = qa(':scope > section', root);
    return {
      sections: secs.map(s => ({
        n: txt(q('.h .n', s)),
        title: txt(q('.h h2', s)),
        blocks: qa(':scope > .blk > h3', s).map(h => txt(h)),
      })),
      periodBlocks: qa('.blk > h3', root)
        .filter(h => /^So liền kỳ|^So cùng kỳ/.test(txt(h)))
        .map(h => {
          const blk = h.parentElement;
          return { title: txt(h).split(' tuần')[0],
                   rows: qa('table tbody tr', blk).length,
                   notes: qa('.anom li', blk).length };
        }),
    };
  };
  /* Bảng thao tác và khối quan sát nằm ở HAI div khác nhau, ngang hàng nhau — đó
     chính là điều cần kiểm: "tách riêng" phải đúng trong cấu trúc, không chỉ bằng mắt. */
  const boxOf = (hostId) => {
    const host = q('#'+hostId);
    if (!host) return null;
    return { tables: qa('table', host).length,
             head: qa('table thead th', host).map(x => txt(x)),
             rows: qa('table tbody tr', host).length,
             note: txt(q('.note', host)),
             nested: qa('.blk', host).length };
  };
  out.ov = scan(view('view-ov'));
  out.aso = scan(view('view-aso'));
  out.paid = scan(view('view-paid'));
  out.box = {};
  ['ovActs','acts','pActs','ovObs','asoObs','paidObs'].forEach(k => out.box[k] = boxOf(k));
  out.hypo = txt(q('#hypo')).length;
  out.pHypo = txt(q('#pHypo')).length;
  /* Đếm chart THEO TỪNG tab: gộp cả ba thành một số thì một tab không vẽ được vẫn
     lọt, vì hai tab kia đã vẽ xong từ lượt trước. */
  out.chart = {};
  [['ov','ovChart'],['aso','chart'],['paid','pChart']].forEach(([k,id]) => {
    out.chart[k] = {svg: qa('#'+id+' svg').length, note: txt(q('#'+id+' .note'))};
  });
  out.slice = txt(q('#sliceTag'));
  return out;
}
"""


def check_dom(html_path: Path, week_dir: Path, sections: dict,
              max_slices: int = 0) -> tuple[list, dict]:
    """Mở trang bằng trình duyệt và soi ĐÚNG THỨ NGƯỜI ĐỌC THẤY, từng lát một.

    `max_slices=0` = đi hết mọi lát có số. Trả (danh sách lỗi, thống kê).
    """
    err: list = []
    stat = {"slices": 0, "checked": 0}
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:                                    # pragma: no cover
        return ([f"[trang] không mở được trình duyệt để soi trang thật: {e}. "
                 "Cổng chỉ chạy được hai tầng đầu — chạy `python setup.py` rồi kiểm lại."],
                stat)

    def _ok(name):
        d = json.loads((week_dir / name).read_text(encoding="utf-8"))
        return [k for k, v in (d.get("slices") or {}).items() if (v or {}).get("state") == "ok"]

    ok_ov, ok_aso, ok_paid = _ok("ov_slices.json"), _ok("aso_slices.json"), _ok("paid_slices.json")
    todo = ([(k, "ov") for k in sorted(ok_ov)]
            + [(k, "aso") for k in sorted(ok_aso)]
            + [(k, "paid") for k in sorted(ok_paid)])
    if max_slices:
        todo = todo[:max_slices]
    stat["slices"] = len(todo)

    # DOM trả chữ đã giải mã thực thể (`&amp;` -> `&`) nên phải so trên bản đã giải mã,
    # không so trên chuỗi HTML thô.
    from html import unescape
    want_titles = {tab: [unescape(s["title"]) for s in secs] for tab, secs in sections.items()}
    want_blocks = {tab: [[unescape(t) for t, _ in s.get("blocks", [])] for s in secs]
                   for tab, secs in sections.items()}

    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page(viewport={"width": 1440, "height": 1000})
        errs_js = []
        page.on("pageerror", lambda e: errs_js.append(str(e)))
        page.goto(html_path.resolve().as_uri())
        page.wait_for_selector("#hReq", timeout=20000)

        first = page.evaluate(DOM_JS)
        # header phải có GIÁ TRỊ, không chỉ có nhãn (cổng cũ chỉ tìm chữ "Yêu cầu bởi")
        for k, label in (("hReq", "Yêu cầu bởi"), ("hAn", "Phân tích bởi"),
                         ("hDate", "Ngày báo cáo")):
            if not (first["header"].get(k) or "").strip():
                err.append(f"[trang] header “{label}” để trống")
        foot = first["foot"]
        if "liền kỳ" not in foot or "cùng kỳ" not in foot:
            err.append("[trang] chân trang không ghi cả hai kỳ so sánh")
        if not re.search(r"\d{2}/\d{2}/\d{4}", foot):
            err.append("[trang] chân trang không ghi kỳ so sánh bằng NGÀY THẬT")

        # MỌI lát có số phải CHỌN ĐƯỢC. Hỏi chính ba hàm dựng ô chọn của trang, không
        # tự dựng lại tập khoá bên Python (làm vậy thì phép kiểm thành vòng tròn).
        # Đây là lỗi từng có thật: ô chọn dựng từ riêng khoá lát ASO nên lát chỉ có số
        # quảng cáo thì không ai mở tới được.
        reachable = set(page.evaluate(
            "()=>{const o=[];prodsOf().forEach(p=>storesOf(p).forEach("
            "s=>ctrysOf(p,s).forEach(c=>o.push(p+'|'+s+'|'+c))));return o;}"))
        for tab, keys in (("Overview", ok_ov), ("ASO", ok_aso), ("Paid", ok_paid)):
            miss = sorted(set(keys) - reachable)
            for k in miss[:6]:
                err.append(f"[ô chọn] lát {tab} {k} có số nhưng ô chọn của trang "
                           "không đưa tới được")
            if len(miss) > 6:
                err.append(f"[ô chọn] và {len(miss) - 6} lát {tab} khác cũng không chọn được")

        for key, tab in todo:
            p, s, c = key.split("|")
            # Khuôn bị phá (thiếu một div đích) làm mã dựng trang ném lỗi. Cổng phải
            # BÁO ĐỎ, không được vỡ — một cổng vỡ giữa đường thì không ai biết đạt hay không.
            try:
                page.evaluate("([p,s,c,t])=>{S.p=p;S.s=s;S.c=c;S.tab=t;go();}", [p, s, c, tab])
                page.wait_for_timeout(30)
                d = page.evaluate(DOM_JS)
            except Exception as e:
                err.append(f"[trang] {key} · tab {tab}: trang không dựng được — "
                           f"{str(e).splitlines()[0][:140]}")
                stat["checked"] += 1
                continue
            v = d[tab]
            where = f"{key} · tab {tab}"
            got_titles = [x["title"] for x in v["sections"]]
            if got_titles != want_titles[tab]:
                err.append(f"[trang] {where}: thứ tự mục là {got_titles}, phải là {want_titles[tab]}")
            for i, sec in enumerate(v["sections"]):
                if i < len(want_blocks[tab]) and sec["blocks"] != want_blocks[tab][i]:
                    err.append(f"[trang] {where}: mục {sec['title']!r} có khối "
                               f"{sec['blocks']}, phải là {want_blocks[tab][i]}")
            titles = [b["title"] for b in v["periodBlocks"]]
            if "So liền kỳ" not in titles:
                err.append(f"[trang] {where}: không có bảng “So liền kỳ”")
            if "So cùng kỳ năm trước" not in titles:
                err.append(f"[trang] {where}: không có bảng “So cùng kỳ năm trước”")
            for b in v["periodBlocks"]:
                if b["rows"] < 1:
                    err.append(f"[trang] {where}: bảng “{b['title']}” không có dòng số nào")
            acts = d["box"][ACT_HOST[tab]]
            if acts is None:
                err.append(f"[trang] {where}: không có khối bảng thao tác")
            else:
                if acts["rows"] and "Nguồn bản ghi" not in acts["head"]:
                    err.append(f"[trang] {where}: bảng thao tác có {acts['rows']} dòng "
                               f"nhưng không có cột “Nguồn bản ghi” (cột: {acts['head']})")
                if not acts["rows"] and not acts["note"]:
                    err.append(f"[trang] {where}: bảng thao tác rỗng mà không nói rõ "
                               "là không có thao tác nào")
                if acts["nested"]:
                    err.append(f"[trang] {where}: bảng thao tác chứa {acts['nested']} khối lồng "
                               "bên trong — khối quan sát phải TÁCH RIÊNG, ngang hàng")
            obs = d["box"][OBS_HOST[tab]]
            if obs is None:
                err.append(f"[trang] {where}: thiếu khối quan sát tách riêng")
            elif not obs["rows"] and not obs["note"]:
                err.append(f"[trang] {where}: khối quan sát rỗng mà không nói rõ "
                           "là không có quan sát nào")
            # Mục 2 phải NÓI ĐƯỢC điều gì: hoặc có hình, hoặc một dòng nói rõ vì sao
            # không có hình (lát không có chuỗi tuần / không kênh nào có lượt cài).
            # Để trống hẳn là lỗi — người đọc không biết là hỏng hay là không có số.
            ch = (d["chart"] or {}).get(tab) or {}
            if not ch.get("svg") and not (ch.get("note") or "").strip():
                err.append(f"[trang] {where}: mục 2 vừa không vẽ được chuỗi tuần vừa "
                           f"không nói vì sao (#{CHART_HOST[tab]} rỗng)")
            if not d["slice"]:
                err.append(f"[trang] {where}: không hiện đang xem lát nào")
            # Nhãn phạm vi organic là chuyện của tab ASO; in ở tab Paid là nói sai về
            # chính bảng đang xem (bảng đó toàn số quảng cáo trả phí).
            if tab == "paid" and ("organic" in d["slice"] or "mọi nguồn" in d["slice"]):
                err.append(f"[trang] {where}: nhãn lát ghi phạm vi organic ở tab Paid "
                           f"— {d['slice'][:80]!r}")
            stat["checked"] += 1

        br.close()
        if errs_js:
            err.append(f"[trang] trang báo lỗi khi dựng: {errs_js[0][:160]}")
    return err, stat


# ────────────────────────────────── T2b · dấu vết nguồn (sổ nguồn của lát)
def check_provenance(week_dir: Path) -> tuple:
    """Đối chiếu ba file lát với KHO THÔ trên đĩa. Trả `(khối khai, dòng in ra)`.

    VÌ SAO NẰM Ở CỔNG. Ba tầng cũ đều chỉ hỏi "trang có khớp với LÁT không" — chưa
    tầng nào hỏi "lát có khớp với KHO THÔ không". Một kỳ dựng lại bằng lát cũ vẫn
    được đóng dấu `gate.json` như bản dựng mới, và bên hạ nguồn (báo cáo danh mục
    đọc đúng ba file lát này) không có cách nào biết. Ghi kết luận vào chính
    `gate.json` để bản đã xuất TỰ MANG THEO bằng chứng nó dựng từ kho thô nào —
    không thì kết luận chỉ trôi qua màn hình rồi mất.

    KHÔNG làm cổng đỏ. Ba tầng kia nói về bản báo cáo có đúng hợp đồng cấu trúc
    không; tầng này nói về ĐỘ TƯƠI của số. Bản dựng lại y nguyên một kỳ cũ (để in
    lại đúng thứ đã trình) là việc hợp lệ — nó phải khai "lệch", không phải bị chặn.
    """
    import manifest
    v = manifest.verify_provenance(week_dir)
    if v["verdict"] == "khớp":
        line = (f"   · dấu vết nguồn: khớp — {v['n_files']} file thô còn nguyên nội dung"
                + (" (bộ dựng đang sửa dở)" if v.get("weekly_dirty") else ""))
    elif v["verdict"] == "lệch":
        bits = []
        if v.get("n_mat_file"):
            bits.append(f"{v['n_mat_file']} file đã không còn trên đĩa")
        if v.get("n_doi_noi_dung"):
            bits.append(f"{v['n_doi_noi_dung']} file đã đổi nội dung")
        if v.get("rev_lech"):
            bits.append("ba file lát dựng bằng ba bản mã khác nhau")
        line = ("   · dấu vết nguồn: LỆCH — " + "; ".join(bits or ["không rõ nguyên nhân"])
                + ". Số trên trang là số của lần dựng trước, không phải của kho thô "
                  "hiện tại — dựng lại kỳ này trước khi trình.")
    else:
        line = "   · dấu vết nguồn: không xác minh được — " + v.get("vi_sao", "")
    return v, line
