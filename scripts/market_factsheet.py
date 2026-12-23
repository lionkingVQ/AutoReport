#!/usr/bin/env python3
"""Gộp mọi lớp dữ liệu đã đo về MỘT thị trường thành một bản dữ kiện đọc được.

Đây là nguyên liệu cho chân dung thị trường: thay vì mở năm file rồi tự ghép, script
ghép sẵn năm lớp cho từng nước và in ra cùng một khuôn.

Năm lớp:
  1. Người học là ai      — corpus đánh giá App Store: mẫu, phân bố sao, và NGÔN NGỮ
                            người viết so với nước của tài khoản (hai thứ này khác nhau).
  2. App đang nói gì      — bản chụp Store Listing theo locale của chính thị trường đó.
  3. Họ đang quan tâm gì  — keyword rút từ khối nội dung thịnh hành.
  4. Sức ép xã hội        — tỷ trọng chủ đề trên LÁT BÁO CHÍ, cửa sổ dài.
  5. Người dùng hụt ở đâu — bảng chụp hành vi theo nhóm ngôn ngữ.

LUẬT ĐỌC đã đóng vào chính bản in:
  * Tỷ trọng chủ đề chỉ tính trên lát BÁO CHÍ. Trộn bảng nhạc của YouTube vào thì nhóm
    giải trí phồng lên 18–32% ở mọi nước — đó là tính chất của cái bảng, không phải điều
    thị trường quan tâm.
  * `territory` của đánh giá là nước của TÀI KHOẢN App Store, không phải nơi người đó
    sống, và cũng không phải tiếng mẹ đẻ của họ. Vì vậy bản in luôn để hai cột cạnh nhau.
  * Đánh giá là mẫu TỰ CHỌN: nó đo "ai chịu viết", không đo "ai đang dùng".

Dùng:
    python scripts/market_factsheet.py --market JP
    python scripts/market_factsheet.py --all --out Portfolio/Audited/market-factsheet
"""
from __future__ import annotations

import argparse
import collections
import csv
import glob
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import registry  # noqa: E402

#: Nhãn nhóm ngôn ngữ đọc từ sổ khai `config/taxonomy.json`, KHÔNG gõ vào code — thêm một
#: nhóm mới là thêm một dòng trong sổ, không sửa script.
_TAXONOMY = json.loads((ROOT / "config" / "taxonomy.json").read_text(encoding="utf-8"))
_LANG_VALUES = _TAXONOMY["dimensions"]["language"]["values"]
CATE_VI = {k: v.get("label_vi", k) for k, v in _LANG_VALUES.items()}
#: Nhóm nào thực sự có sản phẩm đang hoạt động thì mới in ra.
CATES = sorted({(v.get("taxonomy") or {}).get("language")
                for v in json.loads((ROOT / "config" / "projects.json")
                                    .read_text(encoding="utf-8"))["projects"].values()
                if (v.get("taxonomy") or {}).get("language") in CATE_VI} - {None})
LOC = {"JP": "ja-JP", "VN": "vi", "TW": "zh-TW", "ID": "id", "CN": "zh-CN",
       "DE": "de-DE", "US": "en-US", "KR": "ko-KR", "TH": "th"}
TOPIC_VI = {
    "DISASTER_WEATHER": "Thiên tai · thời tiết", "WAR_CONFLICT": "Xung đột quốc tế",
    "SPORT": "Thể thao", "POLITICS_GOV": "Chính trị · chính quyền",
    "CRIME_LEGAL": "Tội phạm · pháp lý", "FINTECH_PAYMENT": "Thanh toán · tài chính số",
    "ECONOMY_FINANCE": "Kinh tế · giá cả · việc làm", "HEALTH": "Sức khoẻ · y tế",
    "AUTO_MOBILITY": "Xe cộ · đi lại", "TECH_AI": "Công nghệ · AI",
    "ENTERTAINMENT": "Giải trí", "RELIGION_FESTIVAL": "Lễ hội · ngày lễ",
    "EDUCATION": "Giáo dục · thi cử", "REAL_ESTATE_HOUSING": "Nhà đất",
    "SOCIETY_COMMUNITY": "Xã hội · dân sinh", "LIFESTYLE_CONSUMER": "Tiêu dùng · du lịch",
    "BUSINESS_BRAND": "Doanh nghiệp · thương hiệu", "SCIENCE_ENV": "Khoa học · môi trường",
}
#: Bốn nhóm hợp thành "sức ép đời sống" — thứ quyết định người ta có tâm trí học thêm hay không.
PRESSURE = ["ECONOMY_FINANCE", "EDUCATION", "REAL_ESTATE_HOUSING", "SOCIETY_COMMUNITY"]

VIET_MARKS = set("ăâđêôơưàảãạáằẳẵặắầẩẫậấèẻẽẹéềểễệếìỉĩịíòỏõọóồổỗộốờởỡợớ"
                 "ùủũụúừửữựứỳỷỹỵý")


def writing_system(text: str) -> str:
    """Hệ chữ người viết dùng — đây là proxy cho tiếng mẹ đẻ, KHÔNG phải quốc tịch."""
    t = (text or "").lower()
    if not t.strip():
        return "?"
    def has(lo, hi):
        return any(lo <= ord(c) <= hi for c in t)
    if has(0x3040, 0x30FF):
        return "Nhật"
    if has(0xAC00, 0xD7AF):
        return "Hàn"
    if has(0x0E00, 0x0E7F):
        return "Thái"
    if has(0x0400, 0x04FF):
        return "Nga"
    if has(0x0600, 0x06FF):
        return "Ả Rập"
    if any(c in VIET_MARKS for c in t):
        return "Việt"
    if has(0x4E00, 0x9FFF):
        return "Trung"
    return "Latin"


def newest(pattern: str) -> Path | None:
    hits = sorted(glob.glob(str(ROOT / pattern)))
    return Path(hits[-1]) if hits else None


def widest_window(pattern: str) -> Path | None:
    """File có KHOẢNG NGÀY rộng nhất trong tên (dạng `..._YYYYMMDD_YYYYMMDD__...`)."""
    best, best_span = None, -1
    for f in glob.glob(str(ROOT / pattern)):
        m = re.search(r"_(\d{8})_(\d{8})__", Path(f).name)
        if not m:
            continue
        span = int(m.group(2)) - int(m.group(1))
        if span > best_span:
            best, best_span = Path(f), span
    return best


def load_csv(p: Path | None) -> list[dict]:
    if not p or not p.exists():
        return []
    return list(csv.DictReader(io.open(p, encoding="utf-8-sig")))


def render(mk: str) -> str:
    L: list[str] = []
    add = L.append
    add(f"# Bản dữ kiện thị trường {mk}")
    add("")

    # ---------- 1. người học là ai
    rev_p = newest("Portfolio/Audited/reviews/reviews_category_market_*.csv")
    rev = [r for r in load_csv(rev_p) if r["thi_truong"] == mk]
    add("## 1. Người học ở đây là ai — đọc từ đánh giá App Store")
    add("")
    if not rev:
        add("Không có đánh giá nào từ thị trường này trong kỳ. Đây là dữ kiện, không phải lỗi.")
    else:
        add(f"Nguồn: `{rev_p.name}` · tổng **{len(rev)}** đánh giá có chữ.")
        add("")
        add("| nhóm | n | 5★ | 1–2★ | hệ chữ người viết (3 nhóm lớn nhất) |")
        add("|---|---:|---:|---:|---|")
        for cate in CATES:
            sub = [r for r in rev if r["category"] == cate]
            if not sub:
                continue
            n = len(sub)
            five = sum(1 for r in sub if r["rating"] == "5")
            low = sum(1 for r in sub if r["rating"] in ("1", "2"))
            ws = collections.Counter(writing_system(r["tieu_de"] + " " + r["noi_dung"])
                                     for r in sub)
            top = " · ".join(f"{k} {v}" for k, v in ws.most_common(3))
            add(f"| {CATE_VI[cate]} | {n} | {five/n*100:.0f}% | {low/n*100:.0f}% | {top} |")
        add("")
        add("> `territory` là nước của **tài khoản App Store**, không phải nơi người đó sống. "
            "Cột hệ chữ đứng cạnh để thấy ngay khi hai thứ đó lệch nhau.")
        add("> Đánh giá là mẫu **tự chọn** — nó đo *ai chịu viết*, không đo *ai đang dùng*.")
    add("")

    # ---------- 2. app đang nói gì
    sl = load_csv(newest("Portfolio/Audited/store-listing/store_listing_*.csv"))
    sl = [r for r in sl if r["thi_truong"] == mk]
    add(f"## 2. App đang nói gì với họ — Store Listing bản `{LOC.get(mk,'?')}`")
    add("")
    if sl:
        add("| nhóm | app | có bản địa hoá | tiêu đề trên store |")
        add("|---|---|:---:|---|")
        for r in sl:
            mark = "có" if r["co_ban_dia_hoa"] == "có" else "**không**"
            add(f"| {CATE_VI[r['category']]} | {r['ten_san_pham']} | {mark} | "
                f"{r['tieu_de_store'] or '—'} |")
        miss = [r for r in sl if r["co_ban_dia_hoa"] != "có"]
        add("")
        add(f"> {len(miss)}/{len(sl)} app **không** có bản địa hoá cho thị trường này — "
            f"người dùng ở đây đọc bản tiếng Anh mặc định.")
    else:
        add("Chưa có bản chụp Store Listing cho thị trường này.")
    add("")

    # ---------- 3. họ đang quan tâm gì
    add("## 3. Họ đang quan tâm điều gì — keyword rút từ nội dung thịnh hành")
    add("")
    kw_p = newest(f"Audited/market-trends/keywords_{mk}_all_*.csv")
    kw = load_csv(kw_p)[:12]
    if kw:
        add(f"Nguồn: `{kw_p.name}` · quét {kw[0]['n_items_scanned']} mục.")
        add("")
        add("| # | keyword | số mục chứa | độ riêng | chủ đề của mục | ví dụ thật |")
        add("|---:|---|---:|---:|---|---|")
        for i, r in enumerate(kw, 1):
            ex = (r.get("example_item") or "")[:70]
            add(f"| {i} | {r['keyword']} | {r['df']} | {float(r['conc']):.2f} | "
                f"{TOPIC_VI.get(r['topic'], r['topic'])} | {ex} |")
        add("")
        add("> **Độ riêng** gần 1,0 = từ mang nội dung thật; dưới 0,4 thường là từ chức năng lọt lưới.")
    else:
        add("Chưa có bảng keyword cho thị trường này.")
    add("")

    # ---------- 4. sức ép xã hội
    add("## 4. Sức ép xã hội — tỷ trọng chủ đề trên lát BÁO CHÍ")
    add("")
    # Sức ép xã hội cần CỬA SỔ DÀI, không cần cửa sổ mới: một đợt kéo 2 ngày chỉ đo được
    # chu kỳ tin tức, không đo được thứ đang đè lên đời sống. Nên chọn file có khoảng ngày
    # RỘNG NHẤT, không phải file mới nhất.
    sig_p = widest_window("Audited/market-trends/signals_classified_*__*.csv")
    sig = [r for r in load_csv(sig_p)
           if r["market"] == mk and r["source"] in ("google_news", "news_outlet")]
    if sig:
        n = len(sig)
        c = collections.Counter(r["topic_primary"] for r in sig)
        oth = c.pop("OTHER", 0)
        add(f"Nguồn: `{sig_p.name}` · mẫu số **{n}** bài báo · chưa gọi tên được {oth/n*100:.0f}%.")
        add("")
        add("| chủ đề | số bài | tỷ trọng |")
        add("|---|---:|---:|")
        for k, v in c.most_common(8):
            add(f"| {TOPIC_VI.get(k,k)} | {v} | {v/n*100:.1f}% |")
        press = sum(c.get(k, 0) for k in PRESSURE)
        add("")
        add(f"**Nhóm sức ép đời sống** (kinh tế + giáo dục + nhà đất + dân sinh): "
            f"**{press/n*100:.1f}%** của lát báo.")
        add("")
        add("> Chỉ đọc lát báo chí. Trộn bảng nhạc của YouTube vào thì nhóm giải trí phồng lên "
            "18–32% ở mọi nước — đó là tính chất của cái bảng, không phải điều thị trường quan tâm.")
    else:
        add("Chưa có lát báo chí đủ dài cho thị trường này.")
    add("")

    # ---------- 5. người dùng hụt ở đâu
    add("## 5. Người dùng đang hụt ở đâu — bảng chụp hành vi")
    add("")
    bs = load_csv(newest("Portfolio/Audited/behavior-snapshot/behavior_snapshot_*.csv"))
    bs = [r for r in bs if r["thi_truong"] == mk]
    if bs:
        add("| nhóm | bậc | dẫn bằng | MAU | người mới/kỳ | R1 | R7 | Session/AU | nền |")
        add("|---|---|---|---:|---:|---:|---:|---:|---|")
        for r in bs:
            def pc(k):
                v = r.get(k, "")
                return f"{float(v)*100:.1f}%" if v else "—"
            add(f"| {CATE_VI[r['category']]} | {r['bac']} | {r['dan_bang']} | "
                f"{r['MAU (tổng nhóm)']} | {r['New User (tổng kỳ)']} | "
                f"{pc('R1 Rate1_bqts')} | {pc('R7 Rate1_bqts')} | "
                f"{r.get('Session/AU1_bqts','')} | {r['nen_mong'] or 'đủ dày'} |")
        add("")
        add("> Mọi tỉ lệ ở đây là **bình quân trọng số** giữa các app trong nhóm — tỉ lệ không "
            "cộng được. Ô gắn cờ *mỏng* có dưới 30 người mới mỗi ngày: tỉ lệ dao động rất mạnh, "
            "đọc dè chừng và không dùng để so.")
    else:
        add("Chưa có bảng chụp hành vi cho thị trường này.")
    add("")

    # ---------- 6. một năm của họ
    add("## 6. Một năm của họ — 15 tháng, mốc nào chồng lên mốc nào")
    add("")
    grid = [r for r in load_csv(newest("Portfolio/Audited/seasonal-grid/seasonal_month_grid_*.csv"))
            if r["thi_truong"] == mk]
    if grid:
        thang = sorted({r["thang"] for r in grid})
        dem = collections.Counter(r["thang"] for r in grid)
        n_diem = sum(1 for r in grid if not r.get("la_nen"))
        add(f"Nguồn: `config/seasonal_calendar.json` qua `scripts/seasonal_month_grid.py` · "
            f"{len(grid)} ô mốc-tháng, trong đó {n_diem} là mốc ĐIỂM (có ngày xếp được "
            f"campaign vào) và {len(grid) - n_diem} là nền.")
        add("")
        add("| tháng | mốc ĐIỂM | trong đó là CỬA ĐĂNG KÝ | mốc đáng chú ý |")
        add("|---|---:|---:|---|")
        for mo in thang:
            sub = [r for r in grid if r["thang"] == mo and not r.get("la_nen")]
            dk = [r for r in sub if r["la_cua_dang_ky"]]
            # ưu tiên in mốc thi cử và lễ dài — hai thứ đổi nhịp sinh hoạt mạnh nhất
            uu_tien = [r for r in sub if r["loai_moc"] in ("tuyen_sinh", "ngay_le")]
            ten = " · ".join(r["ten_moc"][:46] for r in (uu_tien or sub)[:3]) or "—"
            add(f"| {mo} | {len(sub) or '—'} | {len(dk) or '—'} | {ten} |")
        add("")
        nen = sorted({r["ten_moc"] for r in grid if r.get("la_nen")})
        if nen:
            add(f"**{len(nen)} mốc NỀN** — phủ trên 45 ngày nên không xếp campaign vào được, "
                f"chúng mô tả bối cảnh: " + " · ".join(n[:70] for n in nen[:8])
                + (" …" if len(nen) > 8 else ""))
        add("")
        add("> **Tháng campaign của mùa thi là tháng mở CỬA ĐĂNG KÝ, không phải tháng thi.** "
            "Cột giữa đọc theo nghĩa đó. Giới hạn đã biết: cột này chỉ đúng khi lịch có dòng "
            "riêng cho cửa đăng ký — mốc nào mới mô tả cửa đăng ký bằng chữ thì nó rơi nhầm "
            "vào tháng thi.")
    else:
        add("Chưa có lưới tháng cho thị trường này.")
    add("")

    # ---------- 7. brand lớn đang nói gì
    add("## 7. Brand phủ mass đang nói gì với họ")
    add("")
    bc = [r for r in load_csv(newest("Portfolio/Audited/brand-campaigns/campaigns_mass_brand_*.csv"))
          if r["nuoc"] == mk]
    if bc:
        add(f"{len(bc)} campaign đọc được từ nguồn bản địa. Hai cột đáng giá nhất là **dịp neo** "
            f"(nối thẳng sang trục tháng) và **tension** (brand mass chạm vào cái gì trong đời sống).")
        add("")
        add("| brand | campaign | dịp neo | tension |")
        add("|---|---|---|---|")
        for r in bc:
            add(f"| {r['brand']} | {r['ten_campaign'][:56]} | {r['dip_neo'][:46]} | "
                f"{r['tension_van_hoa'][:110]} |")
        add("")
        add("> Phép rút insight là **hội tụ**: từ 3 brand KHÔNG liên quan nhau trở lên cùng neo "
            "một dịp hoặc cùng chạm một tension thì đó là sự thật về thị trường, không phải "
            "chuyện riêng của một ngành.")
    else:
        add("**Chưa nghiên cứu campaign brand mass cho thị trường này.** Đây là khoảng trống "
            "thật, không phải kết luận rằng thị trường không có gì.")
    add("")
    return "\n".join(L)


def main() -> int:
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--market")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--out", default="Portfolio/Audited/market-factsheet")
    args = ap.parse_args()

    codes = registry.market_codes("imc_scope") if args.all else [args.market]
    if not codes or codes == [None]:
        ap.error("cần --market <MÃ> hoặc --all")
    out_dir = ROOT / args.out
    out_dir.mkdir(parents=True, exist_ok=True)
    for mk in codes:
        text = render(mk)
        p = out_dir / f"factsheet_{mk}.md"
        p.write_text(text, encoding="utf-8")
        print(f"→ {p.relative_to(ROOT)}  ({len(text.splitlines())} dòng)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
