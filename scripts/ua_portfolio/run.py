#!/usr/bin/env python3
"""Chạy TOÀN BỘ báo cáo danh mục UA bằng một lệnh.

    python scripts/ua_portfolio/run.py --period 2026-07            # kỳ tháng
    python scripts/ua_portfolio/run.py --period 2026-07-01:2026-07-31
    python scripts/ua_portfolio/run.py --period 2026-07 --new      # chỉ mở sổ ghi chú của kỳ
    python scripts/ua_portfolio/run.py --period 2026-07 --artifact # thêm bản phát hành artifact

Thứ tự: sổ ghi chú → lát của bộ báo cáo tuần (tự dựng nếu chưa có) → gộp → nhận định → trang HTML
→ bảng kiểm CSV. Kỳ tháng tự đổi thành khoảng ngày; liền kỳ là ĐÚNG SỐ NGÀY liền trước (không
phải tháng dương lịch trước) để hai kỳ cùng độ dài, cùng kỳ năm trước là cùng ngày dương lịch.
"""
from __future__ import annotations

import argparse
import calendar
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import data as D  # noqa: E402
import analysis as A  # noqa: E402
import blocks as B  # noqa: E402

from period import Period  # noqa: E402

MONTH_RE = re.compile(r"^(\d{4})-(\d{2})$")

NOTES_TEMPLATE = {
    "_doc": "Chữ của riêng kỳ này. Cấu trúc trang nằm trong scripts/ua_portfolio/, đừng sửa code "
            "để đổi nội dung.",
    "tieu_de": "UA Portfolio Report",
    "ky_chinh": "",
    "so_den_ngay": "",
    "yeu_cau_boi": "Leader MKT - <Tên>",
    "phan_tich_boi": "Claude Code",
    "hero_statement": "<một câu 8–14 từ nói điều quan trọng nhất của kỳ>",
    "hero_lead": "<1–2 câu bối cảnh, TRẦN 240 ký tự — số chốt xuống hero_keys, đừng viết thành đoạn>",
    "hero_keys": [{"so": "<con số>", "nhan": "<một mệnh đề nói số đó là gì>"}],
    "hero_bang": {"tieu_de": "<phép so nhiều chiều, để trống nếu kỳ này không cần>",
                  "cot": ["Phép đo", "<kỳ A>", "<kỳ B>"], "dong": [], "ghi_chu": "<nguồn + mẫu số>"},
    # `cate` là BẮT BUỘC ở cả ba danh sách: list mã nhóm ngôn ngữ (JA/ZH/KO/DE/MULTI) hoặc ["ALL"]
    # cho mục cấp danh mục. Ngăn một category chỉ hiện mục của mình + mục cấp danh mục; thiếu trường
    # này thì mục bị coi là cấp danh mục và hiện ở MỌI ngăn — đúng cái lỗi đã phát hành 25/08/2026
    # (khối "Việc cần quyết" trùng khít MD5 ở cả sáu ngăn).
    "quyet_dinh": [{"viec": "<điều đã đo, một câu>",
                    "so": ["<số làm bằng chứng>"],
                    "quyet": "<phải quyết cái gì>",
                    "biet_dung": "<cách biết là đúng: chỉ số + mốc thời gian>",
                    "cate": ["ALL"]}],
    "canh_bao": [{"nhan": "<nhãn ngắn để quét mắt>", "noi_dung": "<phần còn lại>",
                  "cate": ["ALL"]}],
    "data_gaps": [{"noi_dung": "<thiếu trường nào từ nguồn nào>", "cate": ["ALL"]}],
    # CHỮ CỦA TAB BUSINESS. Tách khỏi `hero_lead` vì hai tab đọc hai nguồn khác nhau: một câu nói
    # về lượt cài đặt cạnh một câu nói về doanh thu sẽ đọc như một câu nói về cùng một thứ.
    "biz_lead": "<1–2 câu về doanh thu và chi phí của kỳ, TRẦN 240 ký tự>",
    # `biz_gaps` là chỗ khai những con số mà TRANG KHÔNG ĐỌC ĐƯỢC nhưng người đọc vẫn cần biết —
    # tiêu biểu là `User tổng` của sổ nội bộ: nó KHÔNG có trong `bus_slices.json` (tab Business cố
    # ý không mang chỉ số user nào), nên trang không được tự bịa ra nó. Mục nào khai ở đây sẽ hiện
    # nguyên văn trong khối "Giới hạn" ở tab Appendix.
    # `cate` là BẮT BUỘC, cùng luật với ba danh sách trên: list mã nhóm ngôn ngữ hoặc ["ALL"].
    "biz_gaps": [{"noi_dung": "<số cần biết mà bộ lát Business không mang — nêu rõ nguồn>",
                  "cate": ["ALL"]}],
}


def resolve_spec(spec: str) -> str:
    m = MONTH_RE.match(spec.strip())
    if not m:
        return spec
    y, mo = int(m.group(1)), int(m.group(2))
    last = calendar.monthrange(y, mo)[1]
    return f"{y}-{mo:02d}-01:{y}-{mo:02d}-{last:02d}"


def vn_range(pair) -> str:
    a, b = pair
    return f"{a.strftime('%d/%m/%Y')}–{b.strftime('%d/%m/%Y')}"


def load_notes(label: str, make_only: bool = False) -> dict:
    C.NOTES_DIR.mkdir(parents=True, exist_ok=True)
    p = C.NOTES_DIR / f"ua-portfolio_{label}.json"
    if not p.exists():
        tpl = dict(NOTES_TEMPLATE)
        tpl["ky_chinh"] = label
        p.write_text(json.dumps(tpl, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"  → tạo sổ ghi chú {p.name} — điền chữ của kỳ rồi chạy lại")
    if make_only:
        return {}
    d = json.loads(p.read_text(encoding="utf-8"))
    return {k: v for k, v in d.items() if not k.startswith("_")}


def leverage_rows(roll: dict, plat: str) -> list:
    out = []
    for cell, row in (roll["platform_product"] or {}).items():
        p, code = cell.split("|")
        if p != plat:
            continue
        lev = C.organic_leverage(row)
        if lev is None:
            continue
        d_sp = C.d_paired(row, "spend", "pop")
        d_org = C.d_paired(row, "organic", "pop")
        flag = ""
        if d_sp is not None and d_org is not None:
            if d_sp > 10 and d_org < -5:
                flag = ("chi tăng mà tự đến giảm — cần phép thử tắt/giảm 2 tuần để đo phần bù")
            elif d_sp > 10 and d_org > 5:
                flag = "chi tăng và tự đến tăng theo — theo dõi, chưa kết luận nhân quả"
        out.append({"code": code, "row": row, "lev": lev,
                    "lev_pop": C.organic_leverage(row, "pop"), "flag": flag})
    out.sort(key=lambda i: -(i["row"].get("total_cur") or 0))
    return out


def waterfall(roll: dict, other: str, level: str = "product") -> list:
    """Thác nước ở một tầng phân rã: nước / nhóm / sản phẩm cộng vào hay trừ đi bao nhiêu user."""
    out = []
    for code, row in (roll[level] or {}).items():
        sp = D.split_total(row, other)
        if not sp:
            continue
        out.append({"label": code, "d": sp["d_total"]})
    return out


def cpi_moves(roll: dict, other: str, level: str = "market") -> list:
    """Giá mỗi lượt mua ở kỳ đối chiếu → kỳ này, theo từng thị trường (cho hình dumbbell).

    Chỉ nhận ô có ĐỦ cả hai đầu trên cùng tập lát ghép — thiếu một đầu thì không có chuyển động
    để vẽ, và vẽ nửa vời sẽ đọc thành "giá về 0".
    """
    out = []
    for key, row in (roll[level] or {}).items():
        a, b = C.cpi(row, other), C.cpi(row)
        n = C.ratio_pairs_n(row, "spend", "ads", other)
        if not a or not b or not n:
            continue
        out.append({"label": key, "a": a, "b": b, "n": n})
    return out


def dim_rows(roll: dict, level: str, other: str, labeller=None) -> list:
    """Bảng một tầng phân rã cho MỘT kỳ so sánh.

    Mỗi dòng: tên · số kỳ này · % chênh (kèm mẫu số) · đóng góp vào mức thay đổi của tổng.
    Cột "đóng góp" là phép phân rã đã chốt của repo (`Contribution% = X / Tổng`) — người đọc
    thấy ngay chỗ nào giải thích bao nhiêu phần mức thay đổi, không phải tự trừ.
    """
    # Mẫu số là mức thay đổi RÒNG của cả danh mục (không phải tổng trị tuyệt đối): "Myanmar
    # bằng 27% mức giảm" là câu người đọc hiểu ngay. Dòng đi ngược chiều nhận đóng góp ÂM —
    # đó là thông tin thật ("Indonesia kéo lại 10,8%"), không phải lỗi.
    net = (D.split_total(D.head_row(roll), other) or {}).get("d_total")
    rows = []
    for key, row in (roll[level] or {}).items():
        sp = D.split_total(row, other)
        d = (sp or {}).get("d_total")
        rows.append({"key": key, "label": (labeller(key) if labeller else key), "row": row,
                     "d": d, "cur": row.get("total_cur"),
                     "share": (d / net * 100) if (d and net) else None})
    rows.sort(key=lambda r: -(abs(r["d"]) if r["d"] else 0))
    return rows


def cat_rows(lang: str, roll: dict, roll_all: dict, other: str, lab: dict) -> list:
    """Tầng 2 — category nào kéo danh mục.

    Ngăn "Tất cả": bảng gộp `lang` (một dòng mỗi nhóm ngôn ngữ). Ngăn đã chọn một category: ĐÚNG
    HAI DÒNG — nhóm đó và một dòng "— cả danh mục —" lấy từ bảng gộp của ALL. Dòng thứ hai MANG
    NHÃN RÕ RÀNG nên không phải mượn số: không có nó thì cột "đóng góp vào Δ tổng" mất mẫu số và
    người đọc không biết nhóm mình đang xem nặng nhẹ thế nào trong danh mục.
    """
    net = (D.split_total(D.head_row(roll_all), other) or {}).get("d_total")
    if lang == "ALL":
        return dim_rows(roll, "lang", other, labeller=lambda k: lab.get(k, k))
    rows = []
    for key, row in (roll["lang"] or {}).items():
        d = (D.split_total(row, other) or {}).get("d_total")
        rows.append({"key": key, "label": lab.get(key, key), "row": row, "d": d,
                     "cur": row.get("total_cur"),
                     "share": (d / net * 100) if (d and net) else None})
    head_all = D.head_row(roll_all)
    rows.append({"key": "ALL", "label": "— cả danh mục —", "row": head_all,
                 "d": (D.split_total(head_all, other) or {}).get("d_total"),
                 "cur": head_all.get("total_cur"), "share": None})
    return rows


def plat_cat_rows(lang: str, roll: dict, roll_all: dict, plat: str, other: str, lab: dict) -> list:
    """Tầng 2 của tab nền tảng — category nào kéo MỘT nền tảng. Mẫu số là chính nền tảng đó."""
    base = (roll_all["platform"] or {}).get(plat) or {}
    net = (D.split_total(base, other) or {}).get("d_total")
    rows = []
    for key, row in (roll["platform_lang"] or {}).items():
        p, _, g = key.partition("|")
        if p != plat:
            continue
        d = (D.split_total(row, other) or {}).get("d_total")
        rows.append({"key": g, "label": lab.get(g, g), "row": row, "d": d,
                     "cur": row.get("total_cur"),
                     "share": (d / net * 100) if (d and net) else None})
    rows.sort(key=lambda r: -(abs(r["d"]) if r["d"] else 0))
    if lang != "ALL" and base:
        rows.append({"key": "ALL", "label": f"— cả {plat}, mọi category —", "row": base,
                     "d": (D.split_total(base, other) or {}).get("d_total"),
                     "cur": base.get("total_cur"), "share": None})
    return rows


def mix_rows(lang: str, roll: dict, level: str, lab: dict, plat: str | None = None) -> list:
    """Tầng 6 — cơ cấu tiền mua / phần tự đến: dòng đầu là cả phạm vi đang xem, rồi tới từng dòng.

    Ngăn "Tất cả" bổ theo category, ngăn đã chọn một category bổ theo sản phẩm — cùng một tầng của
    phép phân rã, chỉ khác chỗ đứng, nên không cần hai chương.
    """
    head = ((roll["platform"] or {}).get(plat) or {}) if plat else D.head_row(roll)
    top = ("Cả danh mục" if lang == "ALL" else f"Cả nhóm {C.lang_label(lang)}")
    out = [{"label": (f"{top} · {plat}" if plat else top), "row": head}]
    for key, row in sorted((roll[level] or {}).items(),
                           key=lambda kv: -(kv[1].get("total_cur") or 0)):
        code = key
        if plat:
            p, _, code = key.partition("|")
            if p != plat:
                continue
        out.append({"label": lab.get(code, code), "row": row})
    return out


def movers_yoy(roll: dict, plat: str) -> list:
    """Thị trường dịch chuyển mạnh nhất theo CÙNG KỲ NĂM TRƯỚC — cùng cấu trúc dòng với bảng liền
    kỳ, nhưng KHÔNG kèm lý do: sổ bản ghi cài đặt của bộ tuần chỉ có bản ghi CỦA KỲ NÀY, không tồn
    tại bản ghi của cùng kỳ năm trước. Dựng cột "vì sao" ở đó là bịa bằng chứng.
    """
    out = []
    for m in D.market_movers(roll, plat, "yoy"):
        m = dict(m)
        m["drivers"] = D.product_drivers(roll, plat, m["market"], "yoy")
        m["reasons"] = []
        out.append(m)
    return out


def overlap_block(label: str, lang: str, spend_asa_usd: float | None) -> dict:
    """Từ khoá hai app nhà mình cùng mua — đọc theo ĐÚNG nhóm ngôn ngữ đang xem, không dùng chung."""
    rows, _miss = A._asa_read("overlap_by_keyword", lang, label)
    if not rows:
        return {"ready": False}
    ok = [r for r in rows if r.get("nhanh_re_du_mau") == "có" and C.num(r.get("tien_treo_usd")) > 0]
    ok.sort(key=lambda r: -C.num(r.get("tien_treo_usd")))
    spend_overlap = sum(C.num(r.get("chi_tong_usd")) for r in rows)
    return {
        "ready": True,
        "n_kw": len(rows), "n_ok": len(ok),
        "spend_overlap": spend_overlap,
        "share_overlap": (spend_overlap / spend_asa_usd * 100) if spend_asa_usd else None,
        "hold_total": sum(C.num(r.get("tien_treo_usd")) for r in ok),
        "rows": [{"market": r["market"], "kw": r["tu_khoa"],
                  "intent": r.get("nhan_y_dinh") or r.get("nhom_y_dinh"),
                  "spend": C.num(r.get("chi_tong_usd")),
                  "cheap": r.get("app_re_nhat"), "cheap_cpi": C.num(r.get("cpi_re_nhat")),
                  "exp": r.get("app_dat_nhat"), "exp_cpi": C.num(r.get("cpi_dat_nhat")),
                  "hold": C.num(r.get("tien_treo_usd"))} for r in ok],
    }


def build_ctx(spec: str, label: str, P) -> dict:
    S = D.load_slices(label)
    groups = C.lang_groups()
    lang_map = C.lang_of_product()
    notes = load_notes(label)
    intel = A.market_intel(label)

    ov_slices = (S["ov"].get("slices") or {})
    active_codes = {k.split("|")[0] for k, v in ov_slices.items() if (v or {}).get("state") == "ok"}

    langs = [{"code": "ALL", "label": "Tất cả", "n_products": len(active_codes), "active": True}]
    for code, spec_g in groups.items():
        apps = [a for a in (spec_g.get("apps") or []) if a in active_codes]
        langs.append({"code": code, "label": spec_g.get("label") or code,
                      "n_products": len(apps), "active": bool(apps), "apps": apps})

    lab = {L["code"]: L["label"] for L in langs}
    # Bảng gộp của CẢ DANH MỤC dựng một lần: ngăn một category cần nó để in dòng "— cả danh mục —"
    # làm mẫu số cho cột đóng góp, và mọi ngăn đều đọc chung đúng một bản nên không thể lệch nhau.
    roll_all = D.rollups(S["ov"], "ALL")

    by_lang = {}
    for L in langs:
        if not L["active"]:
            continue
        code = L["code"]
        roll = roll_all if code == "ALL" else D.rollups(S["ov"], code)
        head = D.head_row(roll)
        apps = L.get("apps") or sorted(active_codes)
        # Chi Apple Search Ads THẬT của nhóm, đọc từ spine paid (nguồn độc lập với bảng thị phần).
        # Cần để phân biệt hai chuyện người đọc hay nhầm: nhóm KHÔNG CHI ĐỒNG NÀO trên ASA, với
        # nhóm có chi mà mình CHƯA KÉO được số thị phần.
        asa_paid_usd = D.channel_spend(S, "asa", apps if code != "ALL" else None)
        asa = A.asa_share(label, code, apps)
        asa["spend_usd"] = asa_paid_usd
        # Chi ASA của TỪNG nhóm còn thiếu số, để ngăn "Tất cả" nói được nhóm nào thiếu bao nhiêu
        # tiền — "chưa có số" mà kèm số tiền thì người đọc biết ngay nó nặng hay nhẹ.
        asa["spend_by_group"] = {
            g: D.channel_spend(S, "asa", [a for a in (groups[g].get("apps") or [])
                                          if a in active_codes])
            for g in asa.get("missing") or []}
        kws = A.asa_keywords(label, code, apps) if asa.get("ready") else {"ready": False}
        asa_spend = None
        if asa.get("ready"):
            asa_spend = sum(C.num(r.get("chi_usd")) for r in asa["by_category"])
        by_lang[code] = {
            "head": head, "roll": roll,
            "waterfall_pop": waterfall(roll, "pop"),
            "waterfall_yoy": waterfall(roll, "yoy"),
            # Ba tầng phân rã của tab Tổng quan: nước → nhóm/sản phẩm → nền tảng.
            "wf_market": {o: waterfall(roll, o, "market") for o in ("pop", "yoy")},
            "dim_market": {o: dim_rows(roll, "market", o) for o in ("pop", "yoy")},
            "cpi_market": {o: cpi_moves(roll, o) for o in ("pop", "yoy")},
            "dim_product": {o: dim_rows(roll, "product", o) for o in ("pop", "yoy")},
            "movers": {p: [A.reasons_for(roll, S["paid_ops"], S["aso_ops"], p, m["market"])
                           for m in D.market_movers(roll, p)] for p in D.PLATFORMS},
            "movers_yoy": {p: movers_yoy(roll, p) for p in D.PLATFORMS},
            # Bản ghi cấp danh mục đếm MỘT LẦN cho mỗi nền tảng: khoá `*|*|*` khớp mọi thị trường
            # nên cộng qua từng dòng thị trường là nhân nó lên đúng số thị trường (trang từng ghi
            # 80 trong khi sổ chỉ có 16 = 16 × 5 thị trường).
            "n_global": {p: A.count_global(S["paid_ops"], S["aso_ops"], p) for p in D.PLATFORMS},
            "leverage": {p: leverage_rows(roll, p) for p in D.PLATFORMS},
            # Tầng 2 (category) và tầng 4 (sản phẩm trong từng nước) của phép phân rã sáu tầng.
            "dim_cat": {o: cat_rows(code, roll, roll_all, o, lab) for o in ("pop", "yoy")},
            "dim_mp": {o: dim_rows(roll, "market_product", o,
                                   labeller=lambda k: k.replace("|", " · "))
                       for o in ("pop", "yoy")},
            "plat_cat": {p: {o: plat_cat_rows(code, roll, roll_all, p, o, lab)
                             for o in ("pop", "yoy")} for p in D.PLATFORMS},
            # Tầng 6: ngăn "Tất cả" bổ theo category, ngăn một category bổ theo sản phẩm.
            "mix_dim": "Category" if code == "ALL" else "Sản phẩm",
            "mix_rows": mix_rows(code, roll, "lang" if code == "ALL" else "product", lab),
            "plat_mix": {p: mix_rows(code, roll,
                                     "platform_lang" if code == "ALL" else "platform_product",
                                     lab, plat=p) for p in D.PLATFORMS},
            "asa": asa, "keywords": kws,
            "overlap": overlap_block(label, code, asa_spend) if asa.get("ready") else {"ready": False},
            "unpaired": D.unpaired_spend(S, C.num((S["ov"].get("_fx") or {}).get("cur"), 1.0),
                                         code, lang_map),
        }
        D.write_audited(label, code, roll)

    # Tầng category KHÔNG còn gộp tạm ở đây nữa: `data.rollups` đã có bảng `lang` chính thức, dựng
    # bằng đúng `paired_sum` như mọi bảng khác. Rổ tạm cũ gán nhóm mặc định "MULTI" cho sản phẩm
    # chưa khai nhóm — tức mượn số của một nhóm có thật, ngay ở tầng gộp, không ai thấy bằng mắt.

    gaps = ((S["paid_ops"] or {}).get("gaps") or []) or (S["notes"].get("data_gaps") or [])
    weekly_rel = f"Portfolio/Reports/UA/weekly/{label}/weekly-ua-report.html"
    asa_rel = "Portfolio/Reports/Visual/"
    for cand in sorted(C.VISUAL.glob("all_visual_asa_*deepdive*.html")):
        asa_rel = str(cand.relative_to(C.ROOT)).replace("\\", "/")
    return {
        "spec": spec, "label": label, "days": P.days,
        "cur_label": vn_range(P.cur), "pop_label": vn_range(P.pop), "yoy_label": vn_range(P.yoy),
        "fx": (S["ov"].get("_fx") or {}),
        # Danh sách thị trường của kỳ do bộ báo cáo tuần giải và ghi vào lát — báo cáo này
        # ĐỌC LẠI, không tự giải, để hai báo cáo không thể dùng hai trục thị trường khác nhau.
        "markets": D.spine_markets(S),
        "n_products": len(active_codes),
        "notes": notes, "intel": intel, "langs": langs, "by_lang": by_lang,
        # Bảng gộp của cả danh mục + ngưỡng của kỳ do bộ tuần ghi vào lát: bộ dựng đọc từ đây thay
        # vì gõ cứng, để hai báo cáo UA không gọi cùng một ô là "đủ"/"quá nhỏ" theo hai luật.
        "roll_all": roll_all,
        "th": dict((S["ov"].get("_th") or {})),
        "gaps": gaps,
        "weekly_link": weekly_rel, "asa_link": asa_rel,
    }


def to_artifact(doc: str) -> str:
    """Bản phát hành artifact: :root trần = nền tối, mở nhánh sáng cho hệ điều hành và dấu light."""
    light_open = ':root[data-theme="light"]{'
    i = doc.index(light_open)
    j = doc.index("}", i)
    tokens = doc[i + len(light_open):j]
    doc = doc[:j + 1] + """
@media (prefers-color-scheme: light){
  :root:not([data-theme="dark"]){""" + tokens + """}
}""" + doc[j + 1:]
    doc = doc.replace("""@media (prefers-color-scheme: light){
  :root:not([data-theme="dark"]){
  color-scheme:light;""", """@media (prefers-color-scheme: light){
  :root:not([data-theme="dark"]){
  color-scheme:light;""", 1)
    # Nút đổi nền là control của bản nội bộ, artifact không có → cắt cả nút và cả khối JS của nó.
    # Cắt bằng MỐC, và thiếu mốc thì báo lỗi: bản cũ khớp nguyên văn cả khối JS nên khi thêm một
    # dòng vào trong khối, phép khớp trượt IM LẶNG — nút bị bỏ mà mã gọi nút vẫn còn, `btn` là null,
    # `label()` ném lỗi và MỌI đoạn JS phía sau chết theo (bấm tab không ăn, chương dưới trong suốt).
    btn_html = ('<button class="themebtn" type="button" id="tt" '
                'aria-label="Đổi nền sáng hoặc tối">nền sáng</button>')
    if btn_html not in doc:
        raise SystemExit("[artifact] không tìm thấy nút đổi nền để cắt — đổi markup thì sửa cả đây")
    doc = doc.replace(btn_html, "", 1)
    a, b = "/* @themebtn:start", "/* @themebtn:end */"
    ia, ib = doc.find(a), doc.find(b)
    if ia < 0 or ib < 0:
        raise SystemExit("[artifact] thiếu mốc @themebtn trong page.JS — không cắt được khối JS "
                         "của nút đổi nền; nếu để nguyên thì bản artifact sẽ chết JS")
    doc = doc[:ia] + doc[ib + len(b):]
    return doc


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--period", required=True, help="2026-07 hoặc 2026-07-01:2026-07-31")
    ap.add_argument("--product", help="mã sản phẩm để giải đường dẫn (mặc định: focus_project)")
    ap.add_argument("--new", action="store_true", help="chỉ tạo sổ ghi chú của kỳ rồi thoát")
    ap.add_argument("--artifact", action="store_true", help="xuất thêm bản phát hành artifact")
    ap.add_argument("--stages",
                    help="bộ sân của trang bổ, ví dụ `biz` hoặc `ua,biz` (mặc định: đủ sổ đăng ký "
                         "`scripts/ua_portfolio/explore_stages.py`). Bộ con thì tên file mang hậu "
                         "tố `-<bộ>`; đủ bộ thì tên không đổi.")
    ap.add_argument("--interactive", action="store_true",
                    help="dựng TRANG BỔ TƯƠNG TÁC (file riêng, không đụng trang tĩnh)")
    ap.add_argument("--out", help="ghi đè đường dẫn HTML")
    ap.add_argument("--no-gate", action="store_true", help="bỏ cổng kiểm (chỉ dùng khi gỡ lỗi)")
    ap.add_argument("--fast", action="store_true", help="cổng kiểm bỏ tầng mở trình duyệt")
    args = ap.parse_args(argv)

    spec = resolve_spec(args.period)
    P = Period.from_iso_week(spec)
    label = P.label
    print(f"[1] Kỳ {label} · {vn_range(P.cur)} · liền kỳ {vn_range(P.pop)} · cùng kỳ {vn_range(P.yoy)}")

    if args.new:
        load_notes(label, make_only=True)
        return 0

    if not D.slices_ready(label):
        print("[2] Chưa có lát cho kỳ này")
        D.build_weekly(spec, args.product)
    else:
        print("[2] Đã có lát của bộ báo cáo tuần cho kỳ này")

    # TRANG BỔ TƯƠNG TÁC — rẽ nhánh ở đây, TRƯỚC `build_ctx`: trang đó dựng tầng số ngay trong
    # trình duyệt từ gói lát nhúng nên chỉ cần lát + sổ chữ, không cần bảng gộp của trang tĩnh.
    # Bộ dựng của nó sống trong `explore.py`; chỗ này KHÔNG viết trang bổ lần thứ hai — hai bộ dựng
    # cho một trang là hai bản sẽ trôi khỏi nhau.
    if args.interactive:
        try:
            import explore as EX
        except Exception as e:  # noqa: BLE001
            print(f"[3] Chưa nạp được bộ dựng trang bổ tương tác "
                  f"(scripts/ua_portfolio/explore.py): {e}")
            return 2
        fn = getattr(EX, "build_and_write", None)
        if fn is None:
            print("[3] scripts/ua_portfolio/explore.py chưa có hàm build_and_write — trang bổ "
                  "tương tác chưa dựng được, chạy lại lệnh này khi bộ dựng đó xong")
            return 2
        print("[3] Dựng trang bổ tương tác")
        try:
            import explore_stages as XS
            keys = XS.parse(args.stages)
        except SystemExit as e:
            print(f"[3] {e}")
            return 2
        return int(fn(spec, label, P, artifact=args.artifact, fast=args.fast, stages=keys) or 0)

    print("[3] Gộp + nhận định")
    ctx = build_ctx(spec, label, P)
    print(f"    {ctx['n_products']} sản phẩm có số · "
          f"{sum(1 for L in ctx['langs'] if L['active'])} nhóm ngôn ngữ dựng được")

    print("[4] Dựng trang")
    doc = B.document(ctx)
    ym = f"{P.cur[1].year}{P.cur[1].month:02d}"
    out = Path(args.out) if args.out else C.VISUAL / f"all_visual_ua_{ym}_portfolio_{label}.html"
    full = ("<!doctype html>\n<html lang=\"vi\" data-theme=\"dark\">\n<head>\n"
            "<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<meta name=\"theme-color\" content=\"#0C0C0D\">\n"
            + doc.split("<div class=\"page\">")[0]
            + "</head>\n<body>\n<div class=\"page\">"
            + doc.split("<div class=\"page\">", 1)[1] + "\n</body>\n</html>\n")
    out.write_text(full, encoding="utf-8", newline="\n")
    print(f"    → {out}  ({len(full):,} ký tự)")

    if args.artifact:
        art = C.VISUAL / f"artifact_ua_portfolio_{ym}_{label}.html"
        art.write_text(to_artifact(doc), encoding="utf-8", newline="\n")
        print(f"    → {art}  (bản phát hành artifact)")

    if args.no_gate:
        print("[5] Bỏ cổng kiểm theo yêu cầu — KHÔNG giao bản này đi")
        return 0
    print("[5] Cổng kiểm ba tầng")
    import gate as GATE
    art_doc = to_artifact(doc) if args.artifact else None
    if GATE.run(out, label, ctx["langs"], dom=not args.fast, artifact=art_doc):
        print("    Trang đã ghi ra đĩa nhưng CHƯA đạt cổng — sửa rồi chạy lại, đừng giao đi.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
