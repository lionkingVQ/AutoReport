# -*- coding: utf-8 -*-
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import content_core as C
import content_extra as X
import model as M

BASE = Path(__file__).resolve().parent.parent          # thư mục Audited của đợt nghiên cứu
SPEC = Path(__file__).parent / "spec.json"

GENRE = {"ALL": "tổng", "6027": "Graphics & Design", "6016": "Entertainment", "6012": "Lifestyle",
         "6013": "Health & Fitness", "6018": "Books", "6014": "Games", "7012": "Puzzle"}
GRP = {"G1_freeform_subscription": "1", "G2_color_by_number_pixel": "2", "G3_wellness": "3", "GX_discovered_in_charts": "Phát hiện"}

DATE_LIKE = re.compile(r"^\d{1,2}/\d{1,2}(/\d{2,4})?$")


def safe(v):
    """Chuỗi văn bản: bỏ markup, chặn Sheets hiểu nhầm thành ngày/công thức."""
    if not isinstance(v, str):
        return v
    s = v.replace("**", "").replace("`", "")
    if s.startswith("="):
        return s                      # công thức chủ ý
    if s and (s[0] in "+-@" or DATE_LIKE.match(s)):
        return "'" + s
    return s


def row(cells, style="body", height=None):
    d = {"cells": [safe(c) for c in cells], "style": style}
    if height:
        d["height"] = height
    return d


def blank():
    return row([""], "body")


def split_label(line):
    m = re.match(r"\*\*(.+?):\*\*\s*(.*)", line)
    return (m.group(1), m.group(2)) if m else ("", line)


def tab_conclusion():
    rows = [row(["Competitive & GTM strategy — App tô màu, thị trường Mỹ (iOS/iPad)"], "title"),
            row(["Decision summary | 28 app (16 theo dõi + 12 phát hiện từ bảng xếp hạng) | 1 thị trường (Mỹ) | nguồn công khai, ảnh chụp 16–17/10/2026 | KHÔNG dùng Sensor Tower, AppTweak, số liệu của AA | Yêu cầu bởi: Leader MKT - LuongTD | Báo cáo gốc: products/AA/Reports/Research/us/2026/10/us_research_all_20261017_gtm-us-coloring-category-options_2025-10_2026-10.md"], "subtitle"),
            row(["Tầng bằng chứng: T1 bản ghi nền tảng/trang chính thức · T2 đo từ chỉ số công khai · T3 lời kể công khai, báo cáo ngành · T4 suy luận (có nhãn). Độ tin: Cao / Trung bình / Thấp. \"Không thấy\" không có nghĩa \"không chạy\"."], "note"),
            blank(), row(["0. Chốt (đọc 30 giây)"], "section")]
    for c in C.CHOT:
        lab, txt = split_label(c)
        rows.append(row([lab, txt], "body"))
    rows += [blank(), row(["1. Kết luận chiến lược"], "section"), row(C.KETLUAN_HDR, "header")]
    rows += [row(r) for r in C.KETLUAN]
    rows += [blank(), row([C.GIOIHAN_TITLE], "section")]
    for i, g in enumerate(C.GIOIHAN):
        m = re.match(r"^(\d+)\. \*\*(.+?)\*\*\s*(.*)$", g)
        if m:
            rows.append(row([f"{m.group(1)}. {m.group(2).rstrip('.')}", m.group(3)]))
        elif i == 0:
            rows.append(row(["Phạm vi", g]))
        else:
            rows.append(row(["Quyết định", g]))
    rows += [blank(), row(["2. Cơ chế tăng trưởng GTM ở Mỹ"], "section"), row(C.KIEUCHOI_HDR, "header")]
    rows += [row(r) for r in C.KIEUCHOI]
    return {"name": "1 Kết luận", "widths": [260, 520, 380, 300], "freeze": 0, "rows": rows}


def tab_segments():
    rows = [row(["3. Insight và khoảng trống theo phân khúc người dùng Mỹ (giả thuyết T4)"], "section"),
            row([C.PHANKHUC_NOTE], "note"),
            row(C.PHANKHUC_HDR, "header")]
    rows += [row(r) for r in C.PHANKHUC]
    rows += [blank(), row(["4. Kiến trúc lời hứa"], "section"), row(C.LOIHUA_HDR, "header")]
    rows += [row(r) for r in C.LOIHUA]
    rows.append(row([C.LOIHUA_NOTE], "note"))
    rows += [blank(), row(["Nhắc khoá/giá theo app, cùng cửa sổ và so với analog (đánh giá App Store, mẫu tự chọn)"], "section"),
             row(C.REVIEWBY_HDR, "header")]
    rows += [row(r) for r in C.REVIEWBY]
    rows.append(row([C.REVIEWBY_NOTE], "note"))
    rows += [blank(), row(["Lời hứa ở trang store và mức nhắc trong đánh giá (≤500 đánh giá có chữ mỗi app)"], "section"),
             row(C.REVIEWCHK_HDR, "header")]
    rows += [row(r) for r in C.REVIEWCHK]
    rows.append(row([C.REVIEWCHK_NOTE], "note"))
    return {"name": "2 Phân khúc & lời hứa", "widths": [200, 220, 300, 260, 260, 220, 280, 120, 110], "freeze": 0, "rows": rows}


def flip_stats():
    tot_flip = any_flip = 0
    for m in C.METHODS:
        total, t = C.tier_of(m)
        lo, hi = C.sensitivity(m)
        tot_flip += (t != lo or t != hi)
        flipped = False
        for i in range(3, 10):
            for d in (-1, 1):
                v = m[i] + d
                if 0 <= v <= 2:
                    mm = list(m)
                    mm[i] = v
                    flipped = flipped or (C.tier_for(mm, sum(mm[3:10])) != t)
        any_flip += flipped
    return tot_flip, any_flip, len(C.METHODS)


def tab_scoring():
    rows = [row(["Chấm 16 phương pháp GTM — luật khai trước khi chấm"], "section"),
            row(["Mã", "Tiêu chí (0–2 điểm)", "Cách chấm"], "header")]
    rows += [row(list(x)) for x in C.CRIT]
    rows.append(row([C.RULE_TEXT], "note"))
    rows.append(blank())
    rows.append(row(["Ngưỡng"], "section"))
    r1 = len(rows) + 1
    rows.append(row(["", "Ngưỡng tổng điểm cho Đợt 1 (tổng ≥, và không mua media)", C.T1_MIN]))
    r2 = len(rows) + 1
    rows.append(row(["", "Ngưỡng tổng điểm cho Đợt 2 (tổng ≥)", C.T2_MIN]))
    T1, T2 = f"$C${r1}", f"$C${r2}"
    rows.append(blank())
    rows.append(row(["Bảng điểm (ô vàng là điểm bạn có thể đổi; Tổng, Cổng, Xếp, Độ nhạy tự tính)"], "section"))
    hdr = ["Mã", "Phương pháp", "Chi media đợt đầu", "E", "P", "C", "T", "S", "D", "R", "Tổng", "Cổng", "Xếp", "Xếp nếu −1", "Xếp nếu +1", "Độ nhạy", "Tác động (T4)", "Ẩn số", "Căn cứ"]
    rows.append(row(hdr, "header"))
    first = len(rows) + 1

    def xep(r, delta):
        k = f"K{r}" + (f"{delta:+d}" if delta else "")
        return (f'=IF(L{r}="Không qua","Chờ số",IF(AND(C{r}="{C.CASH_NONE}",{k}>={T1}),"Đợt 1",'
                f'IF({k}>={T2},IF(E{r}=0,"Đợt 2 (chỉ học)","Đợt 2"),"Không ưu tiên")))')

    for m in C.METHODS:
        r = len(rows) + 1
        rows.append(row([m[0], m[1], m[2]] + list(m[3:10]) +
                        [f"=SUM(D{r}:J{r})", f'=IF(AND(D{r}>=1,H{r}>=1),"Qua","Không qua")', xep(r, 0), xep(r, -1), xep(r, 1),
                         f'=IF(OR(M{r}<>N{r},M{r}<>O{r}),"Sát ngưỡng","Vững")', m[11], m[12], m[10]]))
    last = len(rows)
    tf, af, n = flip_stats()
    rows.append(row([f"Tổng lệch 1 điểm đổi đợt của {tf}/{n} phương pháp; nếu tính cả cổng (E hoặc S lệch 1 điểm) thì {af}/{n} phương pháp có thể đổi đợt. Điểm chỉ dùng để xếp thứ tự thô; quyết định đợt dựa vào cổng và kinh tế (tab 7)."], "note"))
    rows.append(blank())
    rows.append(row(["Chưa chấm (thiếu đầu vào)"], "section"))
    rows.append(row(["Mã", "Phương pháp", "Lý do"], "header"))
    rows += [row(list(u)) for u in C.UNSCORED]
    return {"name": "3 Chấm phương pháp", "widths": [60, 330, 130, 36, 36, 36, 36, 36, 36, 36, 56, 70, 130, 130, 130, 80, 90, 150, 640], "freeze": 0, "rows": rows,
            "input_ranges": [f"D{first}:J{last}", f"C{r1}:C{r2}"]}


def tab_cards():
    rows = [row(["Lộ trình"], "section"), row(["Đợt", "", "Phương án", "Mốc"], "header")]
    rows += [row([r[0], "", r[1], r[2]]) for r in C.ROADMAP]
    rows += [blank(), row(["Cổng mở Đợt 2 — chỉ báo đọc được tại 01/12"], "section"),
             row(["#", "", "Điều kiện mở Đợt 2 (đọc được tại 01/12)", "Đọc ở đâu", "Nếu không đạt"], "header")]
    rows += [row([r[0], "", r[1], r[2], r[3]]) for r in C.GATES]
    rows += [blank(), row(["Lựa chọn cấp trên (đối trọng với kế hoạch chính)"], "section"),
             row(["Lựa chọn", "", "Khi nào tốt hơn kế hoạch chính", "Bằng chứng công khai", "Chi phí / độ đảo ngược", "Điều làm đổi lựa chọn"], "header")]
    rows += [row([r[0], "", r[1], r[2], r[3], r[4]]) for r in C.ALTS]
    rows += [blank(), row(["Phương án khuyến nghị — thẻ Đợt 1–2"], "section"), row(C.PHUONGAN_HDR, "header")]
    rows += [row(r) for r in C.PHUONGAN]
    rows.append(row([C.PPO_NOTE + " Bảng cỡ mẫu có công thức ở tab 7, mục C9."], "note"))
    rows += [blank(), row(["Trần chi theo quyết định"], "section"), row(["Nhóm chi", "", "Trần (USD)", "Quyết định nó đổi", "Chỉ chi khi"], "header")]
    rows += [row([r[0], "", r[1], r[2], r[3]]) for r in C.CAPS]
    rows += [blank(), row(["Chờ số, chưa chấm và không ưu tiên"], "section"), row(C.CHO_SO_HDR, "header")]
    rows += [row(r) for r in C.CHO_SO]
    return {"name": "4 Thẻ phương án", "widths": [230, 130, 420, 300, 240, 340, 170, 140, 360, 90], "freeze": 0, "rows": rows}


def tab_appa():
    rows = [row(["Phụ lục A — Bằng chứng GTM theo app (Creative · kênh paid · creator/booking · tín hiệu · cách vào · độ tin cậy)"], "section"),
            row(C.APPA_HDR, "header")]
    rows += [row(r) for r in C.APPA]
    return {"name": "5 Phụ lục A", "widths": [170, 60, 250, 210, 280, 330, 240, 240, 220, 80], "freeze": 2, "rows": rows}


def rank_text(r, device):
    gr, fr = [], []
    for k, v in r.items():
        if not v or "__" not in k or not k.startswith(("grossing_" + device, "free_" + device)):
            continue
        kind, g = k.split("__")
        (gr if kind.startswith("grossing") else fr).append(f"{GENRE.get(g, g)} #{v}")
    parts = []
    if gr:
        parts.append("doanh thu: " + ", ".join(gr))
    if fr:
        parts.append("free: " + ", ".join(fr))
    return "; ".join(parts) if parts else "—"


def tab_appb():
    vel = {r["track_id"]: r for r in csv.DictReader(open(BASE / "store/velocity_proxy_us_20261017.csv", encoding="utf-8-sig"))}
    snap = {r["track_id"]: r for r in csv.DictReader(open(BASE / "store/apps_us_snapshot_20261017.csv", encoding="utf-8-sig"))}
    rk = list(csv.DictReader(open(BASE / "store/app_rank_matrix_us_20261017.csv", encoding="utf-8-sig")))
    ed = {}
    for r in csv.DictReader(open(BASE / "store/app_editorial_scan_us_20261017.csv", encoding="utf-8-sig")):
        notes, badge = r["apple_editors_notes_block"] == "True", r["ribbon_editors_choice_badge"] == "True"
        ed[r["track_id"]] = "Notes + huy hiệu" if (notes and badge) else ("Notes, không huy hiệu" if notes else "—")
    rows = [row(["Phụ lục B — Vị thế iPad và tốc độ lên (proxy công khai, T4; chụp bảng xếp hạng 16/10/2026 10:30 PT)"], "section"),
            row(["Tốc độ lên = số đánh giá US ÷ tháng kể từ ngày ra mắt: proxy directional, không phải lượt tải hay doanh thu. Không dự đoán hạng doanh thu (Pigment #1 chỉ ≈1.683 đánh giá/tháng, thấp hơn Color Pop ≈10.203 và Color by Number ≈17.107). Hạng “Lifestyle” là hạng của một bảng con; hạng “tổng” là bảng iPad toàn App Store (0/100 app Lifestyle top doanh thu có mặt). App <12 tháng bị méo bởi đợt ra mắt; app >5 năm bị đánh thấp. Số thật chỉ có khi export Sensor Tower."], "note"),
            row(["App", "Nhóm", "Nhà phát hành", "Ra mắt", "Tuổi (tháng)", "Đánh giá US", "Đánh giá/tháng (proxy)", "Điểm TB", "Ghi chú biên tập Apple (T1, 17/10)", "Hạng iPad (T1)", "Hạng iPhone top-100 (T1)"], "header")]
    for r in rk:
        v = vel.get(r["track_id"], {})
        s = snap.get(r["track_id"], {})
        rows.append(row([r["app"][:40], GRP.get(r["group"], r["group"]), s.get("seller", ""), v.get("release_date", ""),
                         float(v["age_months"]) if v.get("age_months") else "", int(float(v["rating_count_us"])) if v.get("rating_count_us") else "",
                         float(v["ratings_per_month_lifetime"]) if v.get("ratings_per_month_lifetime") else "",
                         round(float(s["avg_rating"]), 2) if s.get("avg_rating") else "", ed.get(r["track_id"], "—"),
                         rank_text(r, "ipad"), rank_text(r, "iphone")]))
    n = len(rows)
    return {"name": "6 Phụ lục B", "widths": [220, 80, 190, 90, 90, 110, 130, 80, 150, 360, 260], "freeze": 3, "rows": rows,
            "numfmt": [{"range": f"F4:G{n}", "pattern": "#,##0"}, {"range": f"E4:E{n}", "pattern": "0.0"}]}


def tab_model():
    rows = []
    R = {}

    def add(name, cells, style="body"):
        rows.append(row(cells, style))
        R[name] = len(rows)
        return len(rows)

    g = lambda k: f"$B${R[k]}"
    add("t", ["Phụ lục C — Mô hình chi phí thử và điểm hoà vốn (Mỹ, iOS) — tham số hoá"], "title")
    add("s", ["Ô vàng là giả định để bạn đổi; còn lại tự tính. Mọi benchmark là T3; CPI Meta/TikTok/Pinterest từ nguồn không nêu dataset (độ tin Thấp); chi phí sản xuất của P1, P3, P5 là giả định kế hoạch (không có benchmark công khai). Mô hình ghép hai quần thể (doanh thu/lượt cài từ app thuê bao nói chung; CPI trung bình nhiều category) nên chỉ cho hướng và bậc độ lớn. Không có số của Artasy trong mô hình."], "subtitle")
    add("b0", [""])
    add("c1", ["C1. Giả định kinh tế đơn vị"], "section")
    add("c1h", ["Tham số", "Giá trị", "Đơn vị", "Nguồn / ghi chú"], "header")
    add("price_y", ["Giá gói năm", M.PRICE_YEAR, "USD", "Trung vị Bắc Mỹ, RevenueCat 2026 (T3)"])
    add("price_m", ["Giá gói tháng", M.PRICE_MONTH, "USD", "Trung vị Bắc Mỹ, RevenueCat 2026 (T3)"])
    add("price_w", ["Giá gói tuần", M.PRICE_WEEK, "USD", "Trung vị Bắc Mỹ, RevenueCat 2026 (T3)"])
    add("fee", ["Phí store (chính)", M.FEE, "%", "15% = Small Business Program"])
    add("fee2", ["Phí store (thay thế, để so cạnh nhau)", M.FEE_ALT, "%", "30% = phí tiêu chuẩn nếu không đủ điều kiện"])
    add("rpi_med", ["Doanh thu/lượt cài D60, trung vị Bắc Mỹ", M.RPI_D60_MED, "USD", "RevenueCat State of Subscription Apps 2026 (T3); mô hình trừ phí (thận trọng)"])
    add("rpi_top", ["Doanh thu/lượt cài D60, top quartile Bắc Mỹ", M.RPI_D60_TOP, "USD", "RevenueCat (T3)"])
    add("rpi_p90", ["Doanh thu/lượt cài D60, P90 Bắc Mỹ", M.RPI_D60_P90, "USD", "RevenueCat (T3)"])
    add("ltv_gd", ["LTV 12 tháng/lượt cài, Graphics & Design toàn cầu", M.LTV12_GD_GLOBAL, "USD", "Adapty SOIS 2026 (T3)"])
    add("na", ["Hệ số Bắc Mỹ so với toàn cầu", M.NA_FACTOR, "×", "Adapty: Bắc Mỹ ≈2× toàn cầu theo mô tả chung nhiều category (T4 khi áp cho Graphics & Design)"])
    add("conv_med", ["Cài→trả D35, trung vị Bắc Mỹ (địa lý người dùng)", M.CONV_MED, "%", "RevenueCat (T3)"])
    add("conv_top", ["Cài→trả D35, top quartile Bắc Mỹ (địa lý người dùng)", M.CONV_TOP, "%", "RevenueCat (T3)"])
    add("conv_p90", ["Cài→trả D35, P90 Bắc Mỹ (trụ sở nhà phát triển)", M.CONV_P90, "%", "RevenueCat (T3)"])
    add("tp_med", ["Trial→paid, trung vị Bắc Mỹ", M.TRIAL_TO_PAID_MED, "%", "RevenueCat (T3)"])
    add("tp_top", ["Trial→paid, top quartile Bắc Mỹ", M.TRIAL_TO_PAID_TOP, "%", "RevenueCat (T3)"])
    add("v2i", ["Tỉ lệ xem→cài của bài creator (cơ sở)", M.VIEW_TO_INSTALL, "%", "GIẢ ĐỊNH: không có benchmark công khai; thay bằng số đo từ mã/link"])
    add("v2i_lo", ["Tỉ lệ xem→cài (thấp)", M.VIEW_TO_INSTALL_LO, "%", "GIẢ ĐỊNH"])
    add("v2i_hi", ["Tỉ lệ xem→cài (cao)", M.VIEW_TO_INSTALL_HI, "%", "GIẢ ĐỊNH"])
    add("adj", ["Hệ số doanh thu/lượt cài của app bạn so với trung vị", 1, "×", "GIẢ ĐỊNH: thay bằng số thật của app"])
    add("b1", [""])
    add("c2", ["C2. Doanh thu ròng mỗi lượt cài và trần CPI hoà vốn"], "section")
    add("c2h", ["Thước đo", "Ròng sau phí chính (USD)", "Gộp (USD)", "Ròng sau phí thay thế (USD)", "Ghi chú"], "header")
    for key, lab, gross in (("n_med", "D60 trung vị Bắc Mỹ", "rpi_med"), ("n_top", "D60 top quartile Bắc Mỹ", "rpi_top"), ("n_p90", "D60 P90 Bắc Mỹ", "rpi_p90"),
                            ("n_gd", "12 tháng Graphics & Design toàn cầu", "ltv_gd")):
        r = len(rows) + 1
        add(key, [lab, f"={g(gross)}*(1-{g('fee')})*{g('adj')}", f"={g(gross)}*{g('adj')}", f"={g(gross)}*(1-{g('fee2')})*{g('adj')}",
                  "Trần CPI hoà vốn thấp nhất" if key == "n_med" else ""])
    r = len(rows) + 1
    add("n_na", ["12 tháng Bắc Mỹ ≈2× toàn cầu (T4)", f"={g('ltv_gd')}*{g('na')}*(1-{g('fee')})*{g('adj')}", f"={g('ltv_gd')}*{g('na')}*{g('adj')}",
                 f"={g('ltv_gd')}*{g('na')}*(1-{g('fee2')})*{g('adj')}", "Trần CPI hoà vốn cao nhất"])
    add("n_pay", ["Doanh thu ròng mỗi người trả năm đầu (gói năm)", f"={g('price_y')}*(1-{g('fee')})", f"={g('price_y')}", f"={g('price_y')}*(1-{g('fee2')})", "Cận trên: gói tuần làm số này thấp hơn"])
    add("b2", [""])
    add("c3", ["C3. CPI theo kênh và tỉ lệ cài→trả cần để hoà vốn (gói năm)"], "section")
    add("c3h", ["Kênh", "CPI thấp (USD)", "CPI cơ sở (USD)", "CPI cao (USD)", "Cài→trả cần: thấp (phí chính)", "Cài→trả cần: cơ sở (phí chính)", "Cài→trả cần: cao (phí chính)", "Cài→trả cần: cơ sở (phí thay thế)", "Nguồn"], "header")
    ch0 = None
    for name, (lo, base, hi, src) in M.CPI.items():
        r = len(rows) + 1
        ch0 = ch0 or r
        add("ch_" + name, [name, lo, base, hi, f"=B{r}/$B${R['n_pay']}", f"=C{r}/$B${R['n_pay']}", f"=D{r}/$B${R['n_pay']}", f"=C{r}/$D${R['n_pay']}", src])
    ch1 = len(rows)
    add("b3", [""])
    add("c4", ["C4. Ngân sách thử theo phương án"], "section")
    add("c4a", ["P2 — creator (Inbeat: phí cash trung vị mỗi deliverable, T3)"], "note")
    add("c4ah", ["Loại creator", "Phí/deliverable (USD)", "SL thấp", "SL cơ sở", "SL cao", "Chi thấp", "Chi cơ sở", "Chi cao", "Nguồn"], "header")
    cr0 = len(rows) + 1
    for k, lab in (("nano", "Nano (<10K)"), ("micro", "Micro (10–50K)"), ("mid", "Mid (50–250K)")):
        r = len(rows) + 1
        q = [M.CREATOR_QTY[l][("nano", "micro", "mid").index(k)] for l in ("thấp", "cơ sở", "cao")]
        add("cr_" + k, [lab, M.CREATOR_FEE[k], q[0], q[1], q[2], f"=B{r}*C{r}", f"=B{r}*D{r}", f"=B{r}*E{r}", "Inbeat Agency (T3, Trung bình)"])
    cr1 = len(rows)
    add("cr_tot", ["Tổng P2", "", "", "", "", f"=SUM(F{cr0}:F{cr1})", f"=SUM(G{cr0}:G{cr1})", f"=SUM(H{cr0}:H{cr1})", ""], "total")
    add("b4", [""])
    add("c4b", ["P4 — Apple Search Ads (trần ngày × số ngày)"], "note")
    add("c4bh", ["Hạng mục", "", "Thấp", "Cơ sở", "Cao", "Chi thấp", "Chi cơ sở", "Chi cao", "Ghi chú"], "header")
    add("asa_cap", ["Trần ngày (USD)", "", M.ASA_DAYS["thấp"][1], M.ASA_DAYS["cơ sở"][1], M.ASA_DAYS["cao"][1], "", "", "", "Giả định kế hoạch"])
    add("asa_d", ["Số ngày chạy", "", M.ASA_DAYS["thấp"][0], M.ASA_DAYS["cơ sở"][0], M.ASA_DAYS["cao"][0], "", "", "", "Giả định kế hoạch"])
    rc, rd = R["asa_cap"], R["asa_d"]
    add("asa_tot", ["Tổng P4", "", "", "", "", f"=C{rc}*C{rd}", f"=D{rc}*D{rd}", f"=E{rc}*E{rd}", ""], "total")
    add("b5", [""])
    add("c4c", ["P1, P3, P5 — giả định kế hoạch (không có benchmark công khai)"], "note")
    add("c4ch", ["Phương án", "Hạng mục", "", "", "", "Chi thấp", "Chi cơ sở", "Chi cao", "Ghi chú"], "header")
    oth0 = len(rows) + 1
    for name, (lo, ba, hi) in M.OTHER.items():
        code = name.split()[0]
        add("o_" + code, [name, "Chi phí ngoài", "", "", "", lo, ba, hi, "GIẢ ĐỊNH — thay bằng báo giá"])
    oth1 = len(rows)
    add("b6", [""])
    add("c5", ["C5. Tổng hợp và số cần đạt để hoà vốn"], "section")
    add("c5h", ["Phương án", "Chi thấp", "Chi cơ sở", "Chi cao", "Lượt cài hoà vốn (cơ sở, 12 tháng Bắc Mỹ)", "Lượt cài hoà vốn (cơ sở, D60 trung vị)", "Người trả hoà vốn (cơ sở)"], "header")
    sum0 = len(rows) + 1
    mapping = [("P1 Kệ iPad + lịch sự kiện", f"F{R['o_P1']}", f"G{R['o_P1']}", f"H{R['o_P1']}"),
               ("P2 Creator trả phí", f"F{R['cr_tot']}", f"G{R['cr_tot']}", f"H{R['cr_tot']}"),
               ("P3 Gói tranh cộng tác", f"F{R['o_P3']}", f"G{R['o_P3']}", f"H{R['o_P3']}"),
               ("P4 Apple Search Ads", f"F{R['asa_tot']}", f"G{R['asa_tot']}", f"H{R['asa_tot']}"),
               ("P5 Học creative trả phí", f"F{R['o_P5']}", f"G{R['o_P5']}", f"H{R['o_P5']}")]
    for nm, a, b, c in mapping:
        r = len(rows) + 1
        add("s_" + nm.split()[0], [nm, f"={a}", f"={b}", f"={c}", f"=C{r}/$B${R['n_na']}", f"=C{r}/$B${R['n_med']}", f"=C{r}/$B${R['n_pay']}"])
    sum1 = len(rows)
    r = len(rows) + 1
    add("s_tot", ["Tổng Đợt 1–2", f"=SUM(B{sum0}:B{sum1})", f"=SUM(C{sum0}:C{sum1})", f"=SUM(D{sum0}:D{sum1})",
                  f"=C{r}/$B${R['n_na']}", f"=C{r}/$B${R['n_med']}", f"=C{r}/$B${R['n_pay']}"], "total")
    add("b7", [""])
    add("c6", ["C6. Học phí kỳ vọng ở CPI mặc định (kênh trả phí), phí chính và phí thay thế"], "section")
    add("c6h", ["Phương án", "Chi cơ sở (USD)", "CPI cơ sở (USD)", "Lượt cài mua được", "Lỗ, phí chính: ước thấp", "Lỗ, phí chính: ước cao", "Lỗ, phí thay thế: ước thấp", "Lỗ, phí thay thế: ước cao"], "header")
    for nm, spend_ref, cpi_name in (("P4 Apple Search Ads", f"C{R['s_P4']}", "ch_Apple Search Ads"), ("P5 Meta/TikTok học creative", f"C{R['s_P5']}", "ch_Meta (Facebook/Instagram)")):
        r = len(rows) + 1
        add("l_" + nm.split()[0], [nm, f"={spend_ref}", f"=C{R[cpi_name]}", f"=B{r}/C{r}",
                                    f"=B{r}-D{r}*$B${R['n_na']}", f"=B{r}-D{r}*$B${R['n_med']}",
                                    f"=B{r}-D{r}*$D${R['n_na']}", f"=B{r}-D{r}*$D${R['n_med']}"])
    add("b8", [""])
    add("c7", ["C7. Creator trả phí: điều kiện hoà vốn mỗi bài"], "section")
    add("c7h", ["Loại creator", "Phí một bài (USD)", "Lượt cài cần (12 tháng Bắc Mỹ)", "Lượt cài cần (D60 trung vị)", "Lượt xem cần nếu xem→cài cao", "Lượt xem cần nếu xem→cài cơ sở", "Lượt xem cần nếu xem→cài thấp"], "header")
    for k, lab in (("nano", "Nano"), ("micro", "Micro"), ("mid", "Mid")):
        r = len(rows) + 1
        add("pb_" + k, [lab, f"=B{R['cr_' + k]}", f"=B{r}/$B${R['n_na']}", f"=B{r}/$B${R['n_med']}",
                        f"=C{r}/$B${R['v2i_hi']}", f"=C{r}/$B${R['v2i']}", f"=C{r}/$B${R['v2i_lo']}"])
    add("b9", [""])
    add("c8", ["C8. Chỉ báo đọc được trong cửa sổ: cài→dùng thử cần để hoà vốn"], "section")
    add("c8h", ["CPI (USD)", "Cài→trả cần (phí chính)", "Cài→dùng thử cần (trial→paid trung vị)", "Cài→dùng thử cần (trial→paid top quartile)"], "header")
    tr0 = len(rows) + 1
    for cpi in (1.50, 2.35, 3.40, 3.76, 4.60):
        r = len(rows) + 1
        add(f"tr_{cpi}", [cpi, f"=A{r}/$B${R['n_pay']}", f"=B{r}/$B${R['tp_med']}", f"=B{r}/$B${R['tp_top']}"])
    tr1 = len(rows)
    add("b10", [""])
    add("c9", ["C9. Cỡ mẫu thử nghiệm trang (PPO): lượt hiển thị mỗi nhánh để phát hiện chênh lệch tương đối (power 80%, mức tin 95%; n ≈ 16·p(1−p)/δ²)"], "section")
    r = len(rows) + 1
    add("c9h", ["CR nền p", 0.10, 0.20, 0.30, "Số ngày cần cho cột 1 nếu có N lượt/nhánh/ngày (N ở ô dưới)"], "header")
    hdr_r = R["c9h"]
    pp0 = len(rows) + 1
    c9n_row = pp0 + 4          # sau 3 dòng p, 1 dòng trống
    for p in (0.02, 0.035, 0.05):
        r = len(rows) + 1
        add(f"pp_{p}", [p, f"=16*$A{r}*(1-$A{r})/($A{r}*B${hdr_r})^2", f"=16*$A{r}*(1-$A{r})/($A{r}*C${hdr_r})^2",
                        f"=16*$A{r}*(1-$A{r})/($A{r}*D${hdr_r})^2", f"=B{r}/$B${c9n_row}"])
    pp1 = len(rows)
    add("b11", [""])
    add("c9n", ["Lượt hiển thị mỗi nhánh mỗi ngày (ví dụ minh hoạ, đổi theo lưu lượng thật)", 1000])
    add("c9r", ["Cỡ mẫu để phân biệt cài→trả 6% với 10% (một nhánh, hai phía, power 80%)",
                "=((1.96*SQRT(0.1*0.9)+0.8416*SQRT(0.06*0.94))/(0.1-0.06))^2"])
    n = len(rows)
    numfmt = [
        {"range": f"B{R['price_y']}:B{R['price_w']}", "pattern": "$#,##0.00"},
        {"range": f"B{R['fee']}:B{R['fee2']}", "pattern": "0%"},
        {"range": f"B{R['rpi_med']}:B{R['ltv_gd']}", "pattern": "$#,##0.00"},
        {"range": f"B{R['conv_med']}:B{R['v2i_hi']}", "pattern": "0.0%"},
        {"range": f"B{R['n_med']}:D{R['n_pay']}", "pattern": "$#,##0.00"},
        {"range": f"B{ch0}:D{ch1}", "pattern": "$#,##0.00"},
        {"range": f"E{ch0}:H{ch1}", "pattern": "0.0%"},
        {"range": f"B{cr0}:B{cr1}", "pattern": "$#,##0"},
        {"range": f"F{cr0}:H{R['cr_tot']}", "pattern": "$#,##0"},
        {"range": f"C{R['asa_cap']}:E{R['asa_cap']}", "pattern": "$#,##0"},
        {"range": f"F{R['asa_tot']}:H{R['asa_tot']}", "pattern": "$#,##0"},
        {"range": f"F{oth0}:H{oth1}", "pattern": "$#,##0"},
        {"range": f"B{sum0}:D{R['s_tot']}", "pattern": "$#,##0"},
        {"range": f"E{sum0}:G{R['s_tot']}", "pattern": "#,##0"},
        {"range": f"B{R['l_P4']}:C{R['l_P5']}", "pattern": "$#,##0.00"},
        {"range": f"D{R['l_P4']}:D{R['l_P5']}", "pattern": "#,##0"},
        {"range": f"E{R['l_P4']}:H{R['l_P5']}", "pattern": "$#,##0"},
        {"range": f"B{R['pb_nano']}:B{R['pb_mid']}", "pattern": "$#,##0"},
        {"range": f"C{R['pb_nano']}:G{R['pb_mid']}", "pattern": "#,##0"},
        {"range": f"A{tr0}:A{tr1}", "pattern": "$#,##0.00"},
        {"range": f"B{tr0}:D{tr1}", "pattern": "0.0%"},
        {"range": f"A{pp0}:A{pp1}", "pattern": "0.0%"},
        {"range": f"B{R['c9h']}:D{R['c9h']}", "pattern": "+0%"},
        {"range": f"B{pp0}:D{pp1}", "pattern": "#,##0"},
        {"range": f"E{pp0}:E{pp1}", "pattern": "0"},
        {"range": f"B{R['c9r']}:B{R['c9r']}", "pattern": "#,##0"},
    ]
    inputs = [f"B{R['price_y']}:B{R['adj']}", f"B{ch0}:D{ch1}", f"B{cr0}:E{cr1}", f"C{R['asa_cap']}:E{R['asa_d']}", f"F{oth0}:H{oth1}",
              f"A{tr0}:A{tr1}", f"A{pp0}:A{pp1}", f"B{R['c9h']}:D{R['c9h']}", f"B{R['c9n']}:B{R['c9n']}"]
    return {"name": "7 Phụ lục C — mô hình", "widths": [330, 150, 150, 150, 190, 190, 170, 190, 330], "freeze": 0, "rows": rows,
            "numfmt": numfmt, "input_ranges": inputs}


def tab_calendar():
    rows = [row(["Lịch mốc GTM Mỹ (Q4/2026–Q1/2027)"], "section"), row(C.LICH_HDR, "header")]
    rows += [row(r) for r in C.LICH]
    rows += [blank(), row(["Ràng buộc nền tảng và pháp lý Mỹ (nghiên cứu thông tin, không phải tư vấn pháp lý)"], "section"), row(C.LEGAL_HDR, "header")]
    rows += [row(r) for r in C.LEGAL]
    return {"name": "8 Lịch & pháp lý", "widths": [160, 520, 420, 160, 90], "freeze": 0, "rows": rows}


def tab_sources():
    rows = [row(["Sổ gap"], "section"), row(C.GAP_HDR, "header")]
    rows += [row(r) for r in C.GAP + X.GAP_EXTRA]
    rows += [blank(), row(["Cần export tay (Sensor Tower; không tự lấy)"], "section"),
             row(["Ưu tiên", "Báo cáo cần export", "Phạm vi", "Danh sách"], "header")]
    rows += [row(r) for r in C.EXPORT]
    rows += [blank(), row(["Benchmark ngoài dùng trong mô hình"], "section"), row(C.BENCH_HDR, "header")]
    rows += [row(r) for r in C.BENCH]
    rows += [blank(), row(["Caveat phương pháp"], "section")]
    rows += [row([c]) for c in C.CAVEAT[:-1] + X.CAVEAT_EXTRA + [C.CAVEAT[-1]]]
    rows += [blank(), row(["Sổ nguồn các số then chốt"], "section"), row(X.LEDGER_HDR, "header")]
    rows += [row(r) for r in X.LEDGER]
    rows += [blank(), row(["Sổ nguồn"], "section"), row(["Nhánh", "Nguồn chính", "Tầng", "File trong repo (products/AA/Audited/research/gtm_us_coloring_20261017/)"], "header")]
    rows += [row(r) for r in [
        ["Store Mỹ", "iTunes Lookup/Search (28 app); RSS Apple 56 bảng xếp hạng chụp 16/10/2026; 28 trang App Store (kèm quét ghi chú biên tập); 13 trang Google Play", "T1", "store/"],
        ["Quảng cáo", "Meta Ad Library (US, đang chạy); TikTok Creative Center Top Ads (25 lượt, 1.146 quảng cáo duy nhất); Google Ads Transparency Center", "T1/T2", "paid/ (3.299 dòng); 195 video giữ trên máy, không đưa vào git"],
        ["Creator và social", "Instagram Graph API business_discovery; TikTok, YouTube, Pinterest công khai; 217 video bên thứ ba; 84 creator ngành", "T2/T3", "social/"],
        ["IP, PR, đối tác", "Trang store (huy hiệu, story Apple); trang featuring Apple/Google; 6 bài listicle 2026; Hacker News API", "T1/T2/T3", "partnerships/"],
        ["Mùa vụ và giá", "290 bản lưu Wayback; trang store; trang Google Play; trang hãng", "T1/T3", "seasonal/ (149 dòng lịch, 55 bậc giá, 17 khuyến mãi)"],
        ["Tiếng nói người dùng", "Apple RSS đánh giá (6.977 đánh giá, 16 app); Reddit (125 thread mã hoá); Google Trends (13 từ khoá)", "T2/T3", "voice/"],
        ["Benchmark ngoài", "RevenueCat, Adapty, SplitMetrics, MobileAction, Collabstr, Inbeat và 27 nguồn khác (113 dòng, 33 URL)", "T3", "benchmarks/"],
        ["Pháp lý và nền tảng", "FTC, FCC, Apple, Google, TikTok, Meta, hồ sơ tòa (31 hàng)", "T1/T3", "legal/"]]]
    return {"name": "9 Nguồn & gap", "widths": [200, 460, 300, 520, 90], "freeze": 0, "rows": rows}


def build():
    tabs = [tab_conclusion(), tab_segments(), tab_scoring(), tab_cards(), tab_appa(), tab_appb(), tab_model(), tab_calendar(), tab_sources()]
    return {"title": "[Artasy] GTM Mỹ — category app tô màu (2026-10-17)", "tabs": tabs}


if __name__ == "__main__":
    spec = build()
    SPEC.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    print("spec", SPEC, [(t["name"], len(t["rows"])) for t in spec["tabs"]])
