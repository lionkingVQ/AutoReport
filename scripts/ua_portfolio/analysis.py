#!/usr/bin/env python3
"""Tầng NHẬN ĐỊNH của báo cáo danh mục — vì sao tăng giảm, thị phần, bảng từ khoá rút gọn.

Bốn tầng bằng chứng cho câu "vì sao", đúng luật đã chốt của repo:
  tầng 0  phân rã số học        — luôn có, không phải giả thuyết (data.decompose/split_total)
  tầng 1  có BẢN GHI cài đặt    — lấy từ paid_ops.json / aso_ops.json của bộ tuần, có cột nguồn
  tầng 2  quan sát, không bản ghi — mùa vụ đã verify ngày+thứ, dấu hiệu từ chi tiêu
  tầng 3  chưa quy được         — nói thẳng cần trường nào từ nguồn nào

Hai cổng chặn của tầng này:
  * KHÔNG có bản ghi tầng 1 VÀ (không có quan sát tầng 2, HOẶC phần biến động mà các sản phẩm được
    nêu tên giải thích được < 70%) → ô đó phải hiện "chưa quy được nguyên nhân". Luật cũ chỉ xét
    tầng 1 và mức 70%, tức lấy tầng 0 (số học) thay cho câu "vì sao", nên nhãn tầng 3 không bao giờ
    bật (đo 25/08/2026 trên kỳ tháng 7: 0/5 ô ở cả sáu ngăn).
  * Bản ghi mang mã sản phẩm chỉ được làm lý do cho ô CÓ sản phẩm đó — xem `records(allow_products)`.
"""
from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import data as D  # noqa: E402

TIER_LABEL = {
    1: "có bản ghi",
    2: "quan sát",
    3: "chưa quy được",
}


# ------------------------------------------------------------------ tầng 1 & 2: bản ghi

def _neg_date(d: str) -> str:
    """Khoá sắp xếp cho ngày giảm dần khi đã sắp tăng dần theo khoá trước đó."""
    return "".join(chr(0x7E - ord(c) % 0x30) for c in d) if d else "~~~~~~~~~~"


def _specificity(key: str, kind: str) -> int:
    """Độ cụ thể của một khoá bản ghi: đếm số chiều KHÔNG phải dấu *.

    Bản ghi `*|*|*|Google Ads` khớp mọi ô nên nếu nhận nó làm lý do thì thị trường nào cũng hiện
    đúng ba dòng giống nhau — nhìn như đã giải thích mà thật ra chưa nói gì (đã dính khi soi trang).
    """
    parts = key.split("|")
    dims = parts[:3] if kind == "aso" else [parts[0], parts[1], parts[2]] if len(parts) == 4 else parts
    return sum(1 for d in dims if d and d != "*")


def _match(key: str, plat: str, market: str, kind: str) -> bool:
    """Khoá ops có dạng 'SP|TT|NềnTảng|Kênh' (paid) hoặc 'SP|NềnTảng|TT' (aso), có ký tự *."""
    parts = key.split("|")
    if kind == "paid" and len(parts) == 4:
        _sp, mkt, pl, _ch = parts
    elif kind == "aso" and len(parts) == 3:
        _sp, pl, mkt = parts
    else:
        return False
    ok_pl = pl in ("*", plat)
    ok_mkt = mkt in ("*", market)
    return ok_pl and ok_mkt


def records(ops_paid: dict, ops_aso: dict, plat: str, market: str, tier: int,
            min_spec: int = 1, allow_products: set | None = None) -> list:
    """Dòng bản ghi (tier=1) hoặc quan sát (tier=2) khớp một (nền tảng × thị trường).

    `min_spec` = độ cụ thể tối thiểu. Mặc định 1: bản ghi phải gán được ít nhất một chiều
    (sản phẩm / thị trường / nền tảng). Bản ghi cấp danh mục (`*|*|*`) đếm riêng, không làm lý do.

    `allow_products` = tập mã sản phẩm CÓ MẶT trong ô đang xét. Bản ghi mang mã sản phẩm mà mã đó
    không thuộc tập này thì **bỏ hẳn**, không hạ xuống thành "cấp danh mục": khoá `MA|Android|*` đã
    gán cho một sản phẩm rồi, dán nhãn mơ hồ lên nó chính là mượn số của sản phẩm khác ở cột chữ.
    Đo 25/08/2026: sổ bản ghi của kỳ chỉ có MỘT mã sản phẩm, nên bốn ngăn nhóm ngôn ngữ còn lại
    trên Android có 15/15 dòng "vì sao" gán cho mã đó — có ngăn ghi "Sản phẩm kéo = TG −680" ngay
    cạnh "có bản ghi MA". `None` = không lọc (giữ hành vi cũ, dùng cho phép đếm cấp danh mục).
    """
    bucket = "ops" if tier == 1 else "obs"
    out = []
    for kind, book in (("paid", ops_paid), ("aso", ops_aso)):
        for key, items in ((book or {}).get(bucket) or {}).items():
            if not _match(key, plat, market, kind):
                continue
            if _specificity(key, kind) < min_spec:
                continue
            head = key.split("|")[0]
            if allow_products is not None and head != "*" and head not in allow_products:
                continue
            for it in items:
                out.append({
                    "tier": tier,
                    "scope": key,
                    "product": head if head != "*" else "",
                    "date": it.get("date") or "",
                    "short": it.get("short") or "",
                    "detail": it.get("detail") or "",
                    "src": it.get("src") or "",
                    "channel": key.split("|")[3] if kind == "paid" and len(key.split("|")) == 4 else "",
                    "spec": _specificity(key, kind),
                })
    # Cụ thể trước, mới trước: bản ghi gán được đúng thị trường phải đứng trên bản ghi cấp sản phẩm
    # (một lượt mở bản dựng khớp mọi thị trường nên nếu chỉ xếp theo ngày thì nó chiếm hết ba dòng).
    seen, uniq = set(), []
    for r in sorted(out, key=lambda r: (-r["spec"], _neg_date(r["date"]))):
        sig = (r["short"][:60], r["product"])
        if sig in seen:
            continue
        seen.add(sig)
        uniq.append(r)
    return uniq


# ------------------------------------------------------------------ gom lý do

def products_in_cell(roll: dict, plat: str, market: str) -> set:
    """Mã sản phẩm CÓ Ô trong bảng gộp tại đúng (nền tảng × thị trường) đang xét.

    Tập cho phép dựng từ CHÍNH BẢNG GỘP, không đọc sổ khai và không đọc config: bảng gộp đã lọc
    theo nhóm ngôn ngữ đang xem, nên nó là câu trả lời duy nhất đúng cho "ô này gồm sản phẩm nào".
    Đọc sổ khai thì ngăn nào cũng thấy đủ mọi sản phẩm của nhóm, kể cả sản phẩm không có lát ở ô đó.
    """
    out = set()
    for cell in (roll.get("platform_market_product") or {}):
        parts = cell.split("|")
        if len(parts) == 3 and parts[0] == plat and parts[1] == market:
            out.add(parts[2])
    return out


def reasons_for(roll: dict, ops_paid: dict, ops_aso: dict, plat: str, market: str,
                other: str = "pop", max_reasons: int = 3) -> dict:
    """Khối 'vì sao' của một (nền tảng × thị trường): phân rã + tối đa 3 lý do có nhãn tầng."""
    cell = (roll["platform_market"] or {}).get(f"{plat}|{market}", {})
    split = D.split_total(cell, other)
    dec = D.decompose(cell, other)
    drivers = D.product_drivers(roll, plat, market, other)
    allow = products_in_cell(roll, plat, market)
    # Ba tập, ba câu khác nhau dưới bảng: bản ghi ĐƯỢC PHÉP làm lý do · bản ghi bị bỏ vì thuộc sản
    # phẩm khác (khác nhau theo từng ngăn) · bản ghi cấp danh mục (giống nhau ở mọi ngăn vì nó
    # không mang mã sản phẩm nào).
    t1_all = records(ops_paid, ops_aso, plat, market, 1)
    t2_all = records(ops_paid, ops_aso, plat, market, 2)
    t1_ok = records(ops_paid, ops_aso, plat, market, 1, allow_products=allow)
    t2_ok = records(ops_paid, ops_aso, plat, market, 2, allow_products=allow)
    tier1 = t1_ok[:max_reasons]
    tier2 = t2_ok[:max_reasons]
    # Dòng bị bỏ và dòng được giữ không bao giờ trùng khoá khử-trùng-lặp (khoá gồm mã sản phẩm, mà
    # dòng bị bỏ có mã KHÁC mọi mã được giữ), nên phép trừ này đếm đúng số dòng đã bỏ.
    n_dropped = (len(t1_all) - len(t1_ok)) + (len(t2_all) - len(t2_ok))
    n_global = len(records(ops_paid, ops_aso, plat, market, 1, min_spec=0)) - len(t1_all)

    reasons = []
    for r in tier1:
        reasons.append(r)
    if len(reasons) < max_reasons:
        for r in tier2:
            if len(reasons) >= max_reasons:
                break
            reasons.append(r)

    enough = drivers["explained"] >= 0.70
    # Luật cũ `not tier1 and not enough` lấy tầng 0 (số học "ai dịch") thay cho "vì sao": ô nào phân
    # rã sạch cũng bị coi là đã giải thích được, nên nhãn tầng 3 CHƯA BAO GIỜ bật (đo trên kỳ tháng
    # 7: 0/5 ô ở cả sáu ngăn). Đúng luật là: không có bản ghi thì phải có QUAN SÁT, và nếu quan sát
    # cũng không có — hoặc có nhưng phân rã không khép được 70% — thì nói thẳng là chưa quy được.
    if not tier1 and (not tier2 or not enough):
        # Nói rõ THIẾU GÌ và LẤY Ở ĐÂU. Câu cũ ghi "không có bản ghi cài đặt nào trong kỳ" — sai khi
        # kỳ có bản ghi nhưng thuộc sản phẩm khác: phải nói ra số dòng đã bỏ, không thì người đọc
        # tưởng cả kỳ không ai ghi sổ.
        gap = (f"sổ của kỳ có {n_dropped} dòng nhưng đều thuộc sản phẩm không có mặt ở ô này"
               if n_dropped else "không có bản ghi cài đặt nào cho ô này trong kỳ")
        exp_pct = f"{drivers['explained'] * 100:.0f}%"
        # Ở mức phân rã cao, chữ "chỉ giải thích 100%" là câu tự phủ định — mà đó lại đúng là ca hay
        # gặp nhất: phân rã khép kín vẫn KHÔNG phải câu "vì sao". Nói thẳng điều đó.
        head_txt = (f"Các sản phẩm nêu tên chỉ giải thích {exp_pct} mức biến động, và {gap}"
                    if not enough else
                    f"Phân rã số học khép {exp_pct} mức biến động — nhưng phân rã chỉ cho biết AI "
                    f"dịch, không cho biết VÌ SAO, và {gap}")
        reasons = [{
            "tier": 3, "scope": f"{plat}|{market}", "product": "", "date": "",
            "short": "Chưa quy được nguyên nhân",
            "detail": (f"{head_txt}. Cần: lịch sử thay đổi của kênh (Google Ads chỉ giữ ~30 ngày), "
                       "bản ghi đẩy gian hàng, hoặc bản ghi đổi giá thầu của đúng sản phẩm trong ô "
                       f"({', '.join(sorted(allow)) or 'chưa có sản phẩm nào có lát'})."),
            "src": "", "channel": "",
        }] + reasons[:max_reasons - 1]
    return {
        "market": market, "row": cell, "split": split, "dec": dec,
        "drivers": drivers, "reasons": reasons[:max_reasons],
        "explained": drivers["explained"], "has_record": bool(tier1),
        "n_global_records": max(0, n_global),
        "n_dropped": max(0, n_dropped),
        "products": sorted(allow),
    }


def count_global(ops_paid: dict, ops_aso: dict, plat: str) -> int:
    """Số bản ghi cấp danh mục (`*|*|*`) của MỘT nền tảng — đếm đúng một lần.

    Khoá `*|*|*` khớp mọi thị trường, nên cộng con số này qua từng thị trường của bảng là nhân nó
    lên đúng số thị trường: trang ghi "còn 80 bản ghi cấp danh mục" trong khi sổ chỉ có 16 (16 × 5
    thị trường). Đếm theo nền tảng vì chiều nền tảng của khoá vẫn có thể khác `*`.
    """
    kept = records(ops_paid, ops_aso, plat, "*", 1, min_spec=0)
    named = records(ops_paid, ops_aso, plat, "*", 1, min_spec=1)
    return max(0, len(kept) - len(named))


# ------------------------------------------------------------------ thị phần ASA theo nhóm ý định

def _asa_groups(lang: str) -> list:
    """Nhóm ngôn ngữ cần đọc: đang chọn một nhóm thì đúng nhóm đó, đang xem Tất cả thì mọi nhóm."""
    if lang and lang != "ALL":
        return [lang]
    return list(C.lang_groups().keys())


def _asa_read(kind: str, lang: str, label: str) -> tuple:
    """Đọc bảng ASA của TỪNG nhóm rồi ghép, kèm danh sách nhóm chưa có số.

    Trước 25/08/2026 mọi nhóm đọc chung một file không mang tên nhóm, nên bảng thị phần của nhóm
    tiếng Trung / tiếng Hàn / tiếng Đức / đa ngữ đều là số của bốn app tiếng Nhật — vi phạm luật
    KHÔNG MƯỢN, và không ai thấy bằng mắt vì bảng nào cũng có số.
    """
    got, miss = [], []
    for g in _asa_groups(lang):
        p = C.ASA_AUDITED / f"{kind}_{g}_{label}.csv"
        if not p.exists():
            miss.append(g)
            continue
        rows = list(csv.DictReader(p.open(encoding="utf-8-sig")))
        for r in rows:
            r["_nhom"] = g
        got += rows
    return got, miss


def asa_share(label: str, lang: str, apps: list) -> dict:
    """Thị phần hiển thị theo nhóm ý định, đọc bảng do `asa_category_sov.py` sinh cho ĐÚNG kỳ +
    ĐÚNG nhóm ngôn ngữ đang xem. Nhóm nào chưa kéo thì nói ra tên nhóm, không mượn số nhóm khác."""
    rows, miss = _asa_read("sov_by_category", lang, label)
    mrows, _ = _asa_read("sov_by_market", lang, label)
    labels = C.lang_groups()
    miss_lbl = [(labels.get(g) or {}).get("label") or g for g in miss]
    if not rows:
        # Câu lệnh gợi ý KHÔNG mang cờ `--product`: `asa_category_sov.py` khai cờ đó là tuỳ chọn và
        # đọc/ghi trong phạm vi danh mục, nên nó không đổi kết quả — chỉ in ra một mã app cố định ở
        # mọi ngăn, tức là mã sai ở năm ngăn trong sáu. Cũng không thay bằng `focus_project`: mã
        # đoán được thì `strict_product_scope` đã cấm.
        return {"ready": False, "missing": miss, "missing_labels": miss_lbl,
                "how": (f"python scripts/asa_category_sov.py --apps {','.join(apps)} "
                        f"--window {label}")}
    return {"ready": True, "by_category": rows, "by_market": mrows,
            "tag": "_".join(sorted(apps)), "missing": miss, "missing_labels": miss_lbl,
            "n_groups": len({r["_nhom"] for r in rows})}


def asa_keywords(label: str, lang: str, apps: list, brand_re=None, top_spend: int = 15,
                 cap: int = 20, per_group_min: int = 2) -> dict:
    """Bảng từ khoá RÚT GỌN: brand nhà mình + từ khoá chi lớn + từ khoá đang có việc phải làm.

    Hai luật giữ cho ngăn "Tất cả" không biến thành ngăn của một nhóm duy nhất:

    * **Khoá gộp mang mã nhóm** — `(nhóm, thị trường, từ khoá)`. Khoá cũ `(thị trường, từ khoá)`
      trộn hai nhóm cùng mua một từ khoá ở cùng thị trường thành một dòng, và dòng đó mất mã nhóm.
    * **Vòng hạn ngạch chạy TRƯỚC** — mỗi nhóm CÓ SỐ được `per_group_min` dòng chi lớn nhất của
      chính nó, rồi mới lấp phần còn lại theo luật cũ (brand → chi lớn → phần còn lại). Không có
      vòng này thì nhóm nào có nhiều dòng brand nhất chiếm hết `cap`: đo 25/08/2026, nhóm đầu bảng
      có 23 dòng brand > cap 20 nên ngăn "Tất cả" là 20/20 dòng của đúng nhóm đó, `<tbody>` trùng
      khít ngăn riêng của nhóm ấy.
    """
    acts, _miss = _asa_read("bid_actions", lang, label)
    ovl_rows, _ = _asa_read("overlap_by_keyword", lang, label)
    if not acts:
        return {"ready": False}
    by_kw: dict = defaultdict(lambda: {"spend": 0.0, "new": 0.0, "apps": set(),
                                       "intent": "", "market": "", "actions": set(),
                                       "sov": "", "kw": "", "nhom": ""})
    for r in acts:
        g = r.get("_nhom") or ""
        k = (g, r["market"], (r["tu_khoa"] or "").strip().lower())
        rec = by_kw[k]
        rec["nhom"] = g
        rec["kw"] = r["tu_khoa"]
        rec["market"] = r["market"]
        rec["intent"] = r.get("nhan_y_dinh") or r.get("nhom_y_dinh") or ""
        rec["spend"] += C.num(r.get("chi_usd"))
        rec["new"] += C.num(r.get("tai_moi"))
        rec["apps"].add(r.get("app"))
        rec["actions"].add(r.get("hanh_dong"))
        rec["sov"] = r.get("sov_nhom_cua_o") or rec["sov"]
    items = list(by_kw.values())
    total_spend = sum(i["spend"] for i in items) or 1.0
    brand = [i for i in items if "brand" in (i["intent"] or "").lower()]
    bigspend = sorted(items, key=lambda i: -i["spend"])[:top_spend]
    threshold = 0.01 * total_spend
    bigspend = [i for i in bigspend if i["spend"] >= threshold] or bigspend[:5]

    per_group: dict = defaultdict(list)
    for i in items:
        per_group[i["nhom"]].append(i)
    chosen, seen = [], set()

    def take(i) -> None:
        sig = (i["nhom"], i["market"], i["kw"])
        if sig in seen:
            return
        seen.add(sig)
        chosen.append(i)

    for g in _asa_groups(lang):           # theo thứ tự sổ khai để bảng không đổi chỗ giữa hai lượt
        for i in sorted(per_group.get(g) or [], key=lambda i: -i["spend"])[:per_group_min]:
            if len(chosen) >= cap:
                break
            take(i)
    for group in (brand, bigspend, items):
        for i in group:
            if len(chosen) >= cap:
                break
            take(i)
        if len(chosen) >= cap:
            break
    chosen.sort(key=lambda i: -i["spend"])
    # Chi theo nhóm, tách "cả nhóm" với "phần đang hiện": câu phủ chi phải nói được phần không hiện
    # đi đâu, và ở ngăn "Tất cả" thì đi đâu = thuộc nhóm nào.
    spend_by_cat = {}
    for g, rows_g in per_group.items():
        spend_by_cat[g] = {
            "all": sum(i["spend"] for i in rows_g),
            "shown": sum(i["spend"] for i in chosen if i["nhom"] == g),
        }
    for i in chosen:
        i["apps"] = "+".join(sorted(a for a in i["apps"] if a))
        i["actions"] = " · ".join(sorted(a for a in i["actions"] if a))
        i["cpi"] = (i["spend"] / i["new"]) if i["new"] else None
    return {"ready": True, "rows": chosen, "n_all": len(items),
            "spend_all": total_spend, "spend_shown": sum(i["spend"] for i in chosen),
            "spend_by_cat": spend_by_cat,
            "n_by_cat": {g: sum(1 for i in chosen if i["nhom"] == g) for g in per_group}}


# ------------------------------------------------------------------ thị phần ngành

MOCK_TEMPLATE = {
    "_doc": "SỐ GIẢ ĐỊNH cho khối thị phần ngành. Công cụ Market Intelligence (Sensor Tower, "
            "AppTweak) chưa hoạt động nên khối này dựng bằng số tròn để giữ đúng cấu trúc trang. "
            "CÓ SỐ THẬT thì XOÁ FILE NÀY rồi chạy lại — engine tự đọc dữ liệu thật.",
    "_luat": ["Mọi số ở đây hiện trên trang kèm nhãn GIẢ ĐỊNH và nền gạch chéo.",
              "Không tính liền kỳ / cùng kỳ trên số giả định — ô so kỳ ghi 'chờ số thật'.",
              "Dùng giá trị tròn để không ai nhầm là số đo."],
    "nguon": "giả định",
    "ghi_chu": "Chưa có số thực tế — sẽ bổ sung khi công cụ Market Intelligence hoạt động.",
    "nhom_truc_dien": {
        "_doc": "Thị phần lượt tải trong nhóm đối thủ trực diện, theo nền tảng × thị trường.",
        "iOS": {"JP": 25, "VN": 40, "TW": 30, "ID": 20, "US": 10},
        "Android": {"JP": 25, "VN": 40, "TW": 35, "ID": 20, "US": 10},
    },
    "boi_canh_mo_rong": {
        "_doc": "Thị phần khi tính cả app đa ngôn ngữ toàn cầu trong tập theo dõi.",
        "iOS": {"JP": 10, "VN": 5, "TW": 15, "ID": 10, "US": 0},
        "Android": {"JP": 10, "VN": 5, "TW": 30, "ID": 10, "US": 0},
    },
}


def market_intel(label: str) -> dict:
    """Khối thị phần ngành: đọc file giả định nếu có, không thì tạo khuôn rồi dùng luôn."""
    C.MOCK_DIR.mkdir(parents=True, exist_ok=True)
    p = C.MOCK_DIR / f"market-intel_{label}.json"
    if not p.exists():
        p.write_text(json.dumps(MOCK_TEMPLATE, ensure_ascii=False, indent=2) + "\n",
                     encoding="utf-8")
        print(f"  ⚠ SỐ GIẢ ĐỊNH: đã tạo {p.name} — khối thị phần ngành đang là số giả định, "
              f"xoá file này khi có số thật")
    d = json.loads(p.read_text(encoding="utf-8"))
    d["_is_mock"] = str(d.get("nguon", "")).strip().lower().startswith("giả định")
    d["_file"] = str(p.relative_to(C.ROOT)).replace("\\", "/")
    if d["_is_mock"]:
        print("  ⚠ SỐ GIẢ ĐỊNH đang được dùng cho khối thị phần ngành "
              f"({d['_file']}) — mọi ô có nhãn GIẢ ĐỊNH trên trang")
    return d
