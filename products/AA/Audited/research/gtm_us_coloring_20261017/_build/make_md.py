# -*- coding: utf-8 -*-
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import content_core as C
import content_extra as X
import model as M

BASE = Path(__file__).resolve().parent.parent          # thư mục Audited của đợt nghiên cứu
OUT = Path(r"D:/eUp Workspace/arch/products/AA/Reports/Research/us/2026/10/us_research_all_20261017_gtm-us-coloring-category-options_2025-10_2026-10.md")

GENRE = {"ALL": "tổng", "6027": "Graphics & Design", "6016": "Entertainment", "6012": "Lifestyle",
         "6013": "Health & Fitness", "6018": "Books", "6014": "Games", "7012": "Puzzle"}
GRP = {"G1_freeform_subscription": "1", "G2_color_by_number_pixel": "2", "G3_wellness": "3", "GX_discovered_in_charts": "Phát hiện"}


def vn_int(x):
    try:
        return f"{int(round(float(x))):,}".replace(",", ".")
    except Exception:
        return str(x)


def vn_dec(x, d=1):
    try:
        return f"{float(x):,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    except Exception:
        return str(x)


def pct(x, d=1):
    return vn_dec(100 * x, d) + "%"


def esc(s):
    return str(s).replace("|", "¦").replace("\n", " ").strip()


def table(hdr, rows):
    out = ["| " + " | ".join(esc(h) for h in hdr) + " |", "|" + "|".join(["---"] * len(hdr)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(esc(c) for c in r) + " |")
    return "\n".join(out)


def rank_text(row, device):
    gr, fr = [], []
    for k, v in row.items():
        if not v or not k.startswith(("grossing_" + device, "free_" + device)):
            continue
        if "__" not in k:
            continue
        kind, g = k.split("__")
        lab = GENRE.get(g, g)
        (gr if kind.startswith("grossing") else fr).append(f"{lab} #{v}")
    parts = []
    if gr:
        parts.append("doanh thu: " + ", ".join(gr))
    if fr:
        parts.append("free: " + ", ".join(fr))
    return "; ".join(parts) if parts else "—"


def editorial_map():
    out = {}
    p = BASE / "store/app_editorial_scan_us_20261017.csv"
    for r in csv.DictReader(open(p, encoding="utf-8-sig")):
        notes = r["apple_editors_notes_block"] == "True"
        badge = r["ribbon_editors_choice_badge"] == "True"
        out[r["track_id"]] = "Notes + huy hiệu" if (notes and badge) else ("Notes, không huy hiệu" if notes else "—")
    return out


def appendix_b_rows():
    vel = {r["track_id"]: r for r in csv.DictReader(open(BASE / "store/velocity_proxy_us_20261017.csv", encoding="utf-8-sig"))}
    rk = list(csv.DictReader(open(BASE / "store/app_rank_matrix_us_20261017.csv", encoding="utf-8-sig")))
    ed = editorial_map()
    rows = []
    for r in rk:
        v = vel.get(r["track_id"], {})
        grp = GRP.get(r["group"], r["group"])
        rows.append([r["app"][:34], grp, v.get("release_date", ""), vn_dec(v.get("age_months", ""), 1),
                     vn_int(v.get("rating_count_us", "")), vn_int(v.get("ratings_per_month_lifetime", "")),
                     rank_text(r, "ipad"), rank_text(r, "iphone"), ed.get(r["track_id"], "—")])
    return rows


APPB_HDR = ["App", "Nhóm", "Ra mắt", "Tuổi (tháng)", "Đánh giá US", "Đánh giá/tháng (proxy T4)", "Hạng iPad (T1, 16/10/2026)", "Hạng iPhone top-100 (T1)", "Ghi chú biên tập Apple (T1, 17/10)"]


def cost_blocks():
    b = M.budgets()
    tot = M.totals()
    na15, na30 = M.rpi_na12(M.FEE), M.rpi_na12(M.FEE_ALT)
    med15, med30 = M.rpi_med(M.FEE), M.rpi_med(M.FEE_ALT)
    npay = M.net_payer_year()
    # 7.1
    gross = {"D60 trung vị Bắc Mỹ (RevenueCat)": M.RPI_D60_MED, "D60 top quartile Bắc Mỹ (RevenueCat)": M.RPI_D60_TOP,
             "D60 P90 Bắc Mỹ (RevenueCat)": M.RPI_D60_P90, "12 tháng Graphics & Design toàn cầu (Adapty)": M.LTV12_GD_GLOBAL,
             "12 tháng Bắc Mỹ ≈2× toàn cầu (Adapty, T4)": M.LTV12_GD_GLOBAL * M.NA_FACTOR}
    r15, r30 = M.net_rpi(M.FEE), M.net_rpi(M.FEE_ALT)
    t1 = [[k, f"${vn_dec(gross[k], 2)}", f"${vn_dec(r15[k], 2)}", f"${vn_dec(r30[k], 2)}"] for k in gross]
    # 7.2
    t2 = []
    for ch, (lo, base, hi, src) in M.CPI.items():
        t2.append([ch, f"${vn_dec(lo, 2)} / ${vn_dec(base, 2)} / ${vn_dec(hi, 2)}",
                   f"{pct(M.breakeven_conv(lo))} / {pct(M.breakeven_conv(base))} / {pct(M.breakeven_conv(hi))}",
                   f"{pct(M.breakeven_conv(base, M.FEE_ALT))}", src])
    # 7.3
    t3 = []
    for name, lo, ba, hi in b:
        t3.append([name, vn_int(lo), vn_int(ba), vn_int(hi), vn_int(ba / na15), vn_int(ba / med15), vn_int(ba / npay)])
    t3.append(["**Tổng kế hoạch**", vn_int(tot[0]), vn_int(tot[1]), vn_int(tot[2]), vn_int(tot[1] / na15), vn_int(tot[1] / med15), vn_int(tot[1] / npay)])
    # học phí kỳ vọng
    learn = []
    for nm, spend, cpi in (("P4 Apple Search Ads (cơ sở 1.400, CPI $3,76)", 1400, 3.76), ("P5 Meta/TikTok học creative (cơ sở 3.000, CPI Meta $3,50)", 3000, 3.50)):
        i, m15, n15 = M.learn_cost(spend, cpi, M.FEE)
        _, m30, n30 = M.learn_cost(spend, cpi, M.FEE_ALT)
        learn.append([nm, vn_int(i), f"${vn_int(m15)} – ${vn_int(n15)}", f"−${vn_int(spend - n15)} đến −${vn_int(spend - m15)}",
                      f"${vn_int(m30)} – ${vn_int(n30)}", f"−${vn_int(spend - n30)} đến −${vn_int(spend - m30)}"])
    # 7.4 creator
    cre = []
    for lab, k in (("Nano", "nano"), ("Micro", "micro"), ("Mid", "mid")):
        fee = M.CREATOR_FEE[k]
        hi_i, lo_i = fee / na15, fee / med15
        cre.append([f"{lab} (${vn_int(fee)})", f"{vn_int(hi_i)} – {vn_int(lo_i)}",
                    f"{vn_int(hi_i / M.VIEW_TO_INSTALL_HI / 1000)} – {vn_int(lo_i / M.VIEW_TO_INSTALL_HI / 1000)} nghìn",
                    f"{vn_int(hi_i / M.VIEW_TO_INSTALL / 1000)} – {vn_int(lo_i / M.VIEW_TO_INSTALL / 1000)} nghìn",
                    f"{vn_int(hi_i / M.VIEW_TO_INSTALL_LO / 1000)} – {vn_int(lo_i / M.VIEW_TO_INSTALL_LO / 1000)} nghìn"])
    # 7.5 cài→dùng thử
    trial = []
    for cpi in (1.50, 2.35, 3.40, 3.76, 4.60):
        trial.append([f"${vn_dec(cpi, 2)}", pct(M.breakeven_conv(cpi)), pct(M.breakeven_trial(cpi, M.TRIAL_TO_PAID_MED)), pct(M.breakeven_trial(cpi, M.TRIAL_TO_PAID_TOP))])
    # 7.6 PPO
    ppo = []
    for p in (0.02, 0.035, 0.05):
        ns = [M.ppo_n(p, r) for r in (0.1, 0.2, 0.3)]
        ppo.append([pct(p), vn_int(ns[0]), vn_int(ns[1]), vn_int(ns[2]), f"{vn_int(ns[0] / 1000)} ngày"])
    return t1, t2, t3, learn, cre, trial, ppo


def flip_stats():
    tot_flip = 0
    any_flip = 0
    for m in C.METHODS:
        total, t = C.tier_of(m)
        lo, hi = C.sensitivity(m)
        if t != lo or t != hi:
            tot_flip += 1
        flipped = False
        for i in range(3, 10):
            for d in (-1, 1):
                v = m[i] + d
                if v < 0 or v > 2:
                    continue
                mm = list(m)
                mm[i] = v
                if C.tier_for(mm, sum(mm[3:10])) != t:
                    flipped = True
        any_flip += flipped
    return tot_flip, any_flip, len(C.METHODS)


def build():
    L = []
    A = L.append
    A("# Phương án GTM thị trường Mỹ cho category app tô màu: bằng chứng công khai, khoảng trống và lộ trình thử (10/2026)")
    A("")
    A("**Sản phẩm:** Artasy (AA) — nghiên cứu dọc ngành category app tô màu; không dùng số liệu của AA")
    A(f"**Ngày báo cáo:** {C.TODAY}")
    A("**Yêu cầu bởi:** Leader MKT - LuongTD")
    A("**Phân tích bởi:** researcher + strategic-consultant (Mode E) + ua-paid-ads-specialist; 8 nhánh thu thập song song từ nguồn công khai; trạng thái kiểm của từng số then chốt ở Phụ lục E")
    A("**Period so sánh:** không so kỳ — ảnh chụp 16–17/10/2026 (bảng xếp hạng, trang store, thư viện quảng cáo); cửa sổ 18/07–17/10/2026 (quảng cáo, social, đánh giá 90 ngày); mùa lễ 11/2025–01/2026; Google Trends 5 năm đến 11/10/2026")
    A("**Nguồn dữ liệu:** Apple iTunes Lookup/Search và RSS bảng xếp hạng (US, 56 bảng, 16/10/2026); trang App Store Mỹ của 28 app; Google Play công khai; Wayback Machine (290 bản lưu); Meta Ad Library, TikTok Creative Center Top Ads, Google Ads Transparency Center (US); Instagram Graph API business_discovery, TikTok/YouTube/Pinterest công khai; Apple RSS đánh giá (6.977 đánh giá có chữ, 16 app); Reddit (kho Arctic Shift, 125 thread mã hoá); Google Trends (13 từ khoá); báo cáo ngành (RevenueCat, Adapty, SplitMetrics, MobileAction, Collabstr, Inbeat); trang chính thức Apple, Google, FTC, FCC, TikTok, Meta, hồ sơ tòa. Dữ liệu dựng: `products/AA/Audited/research/gtm_us_coloring_20261017/`. Không dùng Sensor Tower, AppTweak.")
    A("**Scope:** US × iOS App Store (iPad là chính), Google Play phụ; 28 app: 9 tô tự do thuê bao, 4 tô theo số/pixel, 3 analog wellness, 12 phát hiện từ bảng xếp hạng; 16 phương pháp GTM được chấm điểm và 3 chưa chấm. KHÔNG PHẢI: phân tích hiệu quả của Artasy, audit ASO, định giá, tư vấn pháp lý. Tầng bằng chứng: T1 bản ghi nền tảng/trang chính thức · T2 đo từ chỉ số công khai · T3 lời kể công khai, báo cáo ngành · T4 suy luận (có nhãn).")
    A("")
    A("---")
    A("")
    A("## 0. Chốt (đọc 30 giây)")
    A("")
    for c in C.CHOT:
        A(f"- {c}")
    A("")
    A("## 1. Kết luận chiến lược")
    A("")
    A(table(C.KETLUAN_HDR, C.KETLUAN))
    A("")
    A(f"### {C.GIOIHAN_TITLE}")
    A("")
    for g in C.GIOIHAN:
        A(g)
        A("")
    A("## 2. Cơ chế tăng trưởng GTM ở Mỹ")
    A("")
    A("Tám cơ chế rút ra từ bằng chứng công khai của 28 app (chi tiết từng app ở Phụ lục A). Cột “yếu tố gây nhiễu” liệt kê điều khiến một cơ chế chưa thể coi là nguyên nhân của hạng: hạng hiện tại là kết quả của nhiều yếu tố chồng nhau, và một số yếu tố (tuổi, biên tập, danh mục) không sao chép được trong 10 tuần.")
    A("")
    A(table(C.KIEUCHOI_HDR, C.KIEUCHOI))
    A("")
    A("## 3. Phân khúc người dùng Mỹ")
    A("")
    A(C.PHANKHUC_NOTE)
    A("")
    A(table(C.PHANKHUC_HDR, C.PHANKHUC))
    A("")
    A("## 4. Lời hứa và thông điệp nên test")
    A("")
    A("### 4.1 Kiến trúc lời hứa")
    A("")
    A(table(C.LOIHUA_HDR, C.LOIHUA))
    A("")
    A(C.LOIHUA_NOTE)
    A("")
    A("### 4.2 Kiểm chứng lời hứa qua đánh giá (mẫu tự chọn, ≤500 đánh giá có chữ mỗi app)")
    A("")
    A("**Nhắc khoá/giá theo app, cùng cửa sổ và so với analog**")
    A("")
    A(table(C.REVIEWBY_HDR, C.REVIEWBY))
    A("")
    A(C.REVIEWBY_NOTE)
    A("")
    A("**Lời hứa ở trang store và mức nhắc trong đánh giá**")
    A("")
    A(table(C.REVIEWCHK_HDR, C.REVIEWCHK))
    A("")
    A(C.REVIEWCHK_NOTE)
    A("")
    A("## 5. Bằng chứng GTM theo phương pháp")
    A("")
    rows = [[m[0] + " " + m[1], m[10], C.LEGAL_COLOR[m[0]][0]] for m in C.METHODS]
    rows += [[u[0] + " " + u[1], u[2], "—"] for u in C.UNSCORED]
    A(table(["Phương pháp", "Căn cứ (bằng chứng ở Mỹ + benchmark ngoài)", "Màu pháp lý/nền tảng"], rows))
    A("")
    A("## 6. Phương án khuyến nghị")
    A("")
    A("### 6.1 Luật chấm (khai trước khi chấm)")
    A("")
    A(table(["Mã", "Tiêu chí (0–2 điểm)", "Cách chấm"], [[c, n, d] for c, n, d in C.CRIT]))
    A("")
    A(C.RULE_TEXT)
    A("")
    A("### 6.2 Bảng điểm 16 phương pháp")
    A("")
    rows = []
    for m in C.METHODS:
        total, t = C.tier_of(m)
        lo, hi = C.sensitivity(m)
        rows.append([m[0] + " " + m[1], m[2]] + [str(x) for x in m[3:10]] + [str(total), t, lo, hi, m[11], m[12]])
    A(table(["Phương pháp", "Chi media đợt đầu", "E", "P", "C", "T", "S", "D", "R", "Tổng", "Xếp", "Xếp nếu −1", "Xếp nếu +1", "Tác động (T4)", "Ẩn số"], rows))
    A("")
    tf, af, n = flip_stats()
    A(f"Điểm là phán đoán của người phân tích (T4) dựa trên cột căn cứ ở mục 5; đổi điểm ở Google Sheet (tab 3) thì cột Xếp tự đổi. Tổng lệch 1 điểm đổi đợt của {tf}/{n} phương pháp; nếu tính cả cổng (E hoặc S lệch 1 điểm) thì {af}/{n} phương pháp có thể đổi đợt. Vì vậy điểm chỉ dùng để xếp thứ tự thô; quyết định đợt dựa vào cổng và kinh tế ở mục 7. Ba phương pháp chưa chấm vì thiếu đầu vào: Q Cross-promo danh mục, R Pinterest, S Whitelisting/Spark Ads (nằm giữa C và E).")
    A("")
    A("### 6.3 Lộ trình, cổng mở Đợt 2 và lựa chọn cấp trên")
    A("")
    A(table(C.ROADMAP_HDR, C.ROADMAP))
    A("")
    A("**Cổng mở Đợt 2 — chỉ báo đọc được tại 01/12**")
    A("")
    A(table(C.GATES_HDR, C.GATES))
    A("")
    A("**Lựa chọn cấp trên (đối trọng với kế hoạch chính)**")
    A("")
    A(table(C.ALTS_HDR, C.ALTS))
    A("")
    A("### 6.4 Thẻ phương án (Đợt 1–2)")
    A("")
    keys = ["Đợt", "Việc phải làm", "Bằng chứng", "Chỉ báo dẫn đầu", "Ngưỡng tiếp tục / dừng", "Tiền mặt (USD)", "Công sức nội bộ (giả định)", "Kết quả kỳ vọng và quyết định nó đổi", "Đảo ngược"]
    for card in C.PHUONGAN:
        A(f"**{card[0]}**")
        A("")
        for k, v in zip(keys, card[1:]):
            A(f"- {k}: {v}")
        A("")
    A(C.PPO_NOTE)
    A("")
    ppo = cost_blocks()[6]
    A("Số lượt hiển thị trang cần mỗi nhánh để phát hiện chênh lệch tương đối (power 80%, mức tin 95%):")
    A("")
    A(table(["CR nền p", "Chênh +10%", "Chênh +20%", "Chênh +30%", "Số ngày cần cho +10% nếu có 1.000 lượt/nhánh/ngày (ví dụ minh hoạ)"], ppo))
    A("")
    A("### 6.5 Chờ số, chưa chấm và không ưu tiên")
    A("")
    A(table(C.CHO_SO_HDR, C.CHO_SO))
    A("")
    A("### 6.6 Lịch mốc")
    A("")
    A(table(C.LICH_HDR, C.LICH))
    A("")
    A("## 7. Chi phí thử và điểm hoà vốn")
    A("")
    t1, t2, t3, learn, cre, trial, _ppo = cost_blocks()
    A(f"Mô hình tham số hoá nằm ở Google Sheet (tab \"Phụ lục C — mô hình\", ô vàng là giả định để đổi). Mặc định: phí store {int(M.FEE * 100)}% (Small Business Program) và {int(M.FEE_ALT * 100)}% (phí tiêu chuẩn) hiển thị cạnh nhau; gói năm ${vn_dec(M.PRICE_YEAR, 2)}. Toàn bộ benchmark là T3; CPI Meta/TikTok/Pinterest từ nguồn không nêu dataset (độ tin Thấp, xem D.3); chi phí sản xuất của P1, P3, P5 là giả định kế hoạch, không có benchmark công khai. Mô hình chỉ cho biết hướng và bậc độ lớn: hai quần thể được ghép (doanh thu/lượt cài lấy từ app thuê bao nói chung và Graphics & Design toàn cầu ×2; CPI lấy từ trung bình nhiều category) nên số lẻ không có nghĩa chính xác.")
    A("")
    A("**7.1 Doanh thu ròng mỗi lượt cài (sau phí store) — trần CPI hoà vốn**")
    A("")
    A(table(["Thước đo", "Gộp", "Ròng, phí 15%", "Ròng, phí 30%"], t1))
    A("")
    A(f"Doanh thu ròng mỗi người trả năm đầu (gói năm): ${vn_dec(M.net_payer_year(), 2)} (phí 15%), ${vn_dec(M.net_payer_year(M.FEE_ALT), 2)} (phí 30%). Doanh thu/lượt cài trung vị gồm cả lượt cài organic và ý định thấp nên là cận cảnh báo cho quảng cáo, không phải số riêng của quảng cáo.")
    A("")
    A("**7.2 CPI tham chiếu theo kênh và tỉ lệ cài→trả cần để hoà vốn**")
    A("")
    A(table(["Kênh", "CPI thấp / cơ sở / cao", "Cài→trả cần (gói năm, phí 15%): thấp / cơ sở / cao", "Cơ sở (phí 30%)", "Nguồn"], t2))
    A("")
    A(f"Khoảng CPI tham chiếu là ${vn_dec(M.CPI_MIN, 2)}–${vn_dec(M.CPI_MAX, 2)}, tương ứng cài→trả cần {pct(M.breakeven_conv(M.CPI_MIN))}–{pct(M.breakeven_conv(M.CPI_MAX))} (phí 15%). So với RevenueCat (cài→trả D35, người dùng Bắc Mỹ): trung vị 2,8%, top quartile 6,0%; theo trụ sở nhà phát triển Bắc Mỹ P90 là 10,4%. Ở CPI cơ sở mọi kênh cần cài→trả cao hơn ngưỡng top quartile (6,0%); chỉ ở đầu dưới của khoảng, Apple Search Ads (${vn_dec(M.CPI['Apple Search Ads'][0], 2)}) và TikTok (${vn_dec(M.CPI['TikTok'][0], 2)}) cần {pct(M.breakeven_conv(M.CPI['Apple Search Ads'][0]))} và {pct(M.breakeven_conv(M.CPI['TikTok'][0]))}, thấp hơn ngưỡng đó. Gói tuần (52% doanh thu Graphics & Design theo Adapty) làm doanh thu năm đầu mỗi người trả thấp hơn mức này, nên đây là cận dưới của yêu cầu. Hướng đúng; độ lớn là T3/T4. Các app tô màu lớn (Color Pop, Oakever, Wildlife, Easybrain, MWM) vẫn mua quảng cáo liên tục, nên kinh tế đơn vị của họ (xu/Marketplace, quảng cáo trong app, giá cao, retention) khác mô hình trung vị này và không quan sát được từ nguồn công khai (G1, G2).")
    A("")
    A("**7.3 Ngân sách thử (USD) và số cần đạt để hoà vốn**")
    A("")
    A(table(["Phương án", "Thấp", "Cơ sở", "Cao", f"Lượt cài để hoà vốn (cơ sở, ${vn_dec(M.rpi_na12(), 2)} = 12 tháng Bắc Mỹ)", f"Lượt cài để hoà vốn (cơ sở, ${vn_dec(M.rpi_med(), 2)} = D60 trung vị)", "Người trả để hoà vốn (cơ sở)"], t3))
    A("")
    A("Đây là học phí để mua thông tin, không phải ngân sách tăng trưởng: mỗi nhóm chi có trần riêng gắn với một quyết định (bảng “Trần chi theo quyết định” bên dưới). Ở CPI mặc định, hai phương án trả phí có lượt cài mua được và lỗ kỳ vọng như sau.")
    A("")
    A(table(["Phương án", "Lượt cài mua được", "Doanh thu ròng D60 trung vị → 12 tháng, phí 15%", "Lỗ kỳ vọng, phí 15%", "Doanh thu ròng, phí 30%", "Lỗ kỳ vọng, phí 30%"], learn))
    A("")
    A("**Trần chi theo quyết định**")
    A("")
    A(table(C.CAPS_HDR, C.CAPS))
    A("")
    A("**7.4 Creator trả phí: điều kiện hoà vốn mỗi bài**")
    A("")
    A(table(["Loại creator (phí mỗi deliverable)", "Lượt cài cần mỗi bài (12 tháng Bắc Mỹ – D60 trung vị)", "Lượt xem cần nếu xem→cài 0,5%", "Lượt xem cần nếu xem→cài 0,2% (giả định cơ sở)", "Lượt xem cần nếu xem→cài 0,1%"], cre))
    A("")
    A("Tỉ lệ xem→cài không có benchmark công khai (ô nhập ở Sheet); 14 video TikTok bên thứ ba nhắc Lake trong 90 ngày có lượt xem trung vị ≈360 và 5 video creator của Color Pop chỉ có 644–12.300 lượt xem. Vì vậy trả phí creator là mua tài sản video và tín hiệu, không kỳ vọng hoà vốn từng bài; P2 đi theo từng bậc: seed miễn phí trước, chỉ trả phí cho creator đã tạo ≥20 lượt dùng mã/link hoặc có lượt xem trung vị ≥50.000.")
    A("")
    A("**7.5 Chỉ báo đọc được trong cửa sổ: cài→dùng thử cần để hoà vốn**")
    A("")
    A(table(["CPI", "Cài→trả cần (phí 15%)", "Cài→dùng thử cần nếu trial→paid 34,2% (trung vị Bắc Mỹ)", "Cài→dùng thử cần nếu trial→paid 47,9% (top quartile)"], trial))
    A("")
    A(f"Hoàn vốn D60 và cài→trả D35 không đọc được trong cửa sổ 20/12–11/01 của Đợt 2 (đợt mở từ 01/12 chín D35 vào đầu tháng 1 và D60 cuối tháng 1), nên cổng dùng cài→dùng thử D1 hoặc cài→trả D7. Thử nghiệm với ≈370 lượt cài chỉ bác được giả thuyết hoà vốn khi tỉ lệ thật thấp (phân biệt 6% với 10% cần ≈{vn_int(round(M.N_REJECT_10, -1))} lượt cài), không xác nhận được hoà vốn.")
    A("")
    A("## 8. Ràng buộc nền tảng và pháp lý Mỹ")
    A("")
    A("Nghiên cứu thông tin từ nguồn công khai, không phải tư vấn pháp lý; các hạng mục cần luật sư rà soát nằm ở Phụ lục D (G9).")
    A("")
    A(table(C.LEGAL_HDR, C.LEGAL))
    A("")
    A("## Phụ lục A — Bằng chứng GTM theo app")
    A("")
    A(table(C.APPA_HDR, C.APPA))
    A("")
    A("## Phụ lục B — Vị thế iPad và tốc độ lên (proxy công khai)")
    A("")
    A("Tốc độ lên chỉ là proxy directional (T4): số đánh giá US ÷ tháng kể từ ngày ra mắt. Proxy không dự đoán hạng doanh thu: Pigment (#1 doanh thu iPad Lifestyle) chỉ ≈1.683 đánh giá/tháng, thấp hơn Color Pop (≈10.203/tháng) và Color by Number (≈17.107/tháng). App dưới 12 tháng bị méo bởi đợt ra mắt; app trên 5 năm bị đánh thấp so với nhịp hiện tại. Hạng “Lifestyle” là hạng của một bảng con; hạng “tổng” là bảng iPad toàn App Store (0/100 app Lifestyle top doanh thu có mặt). Số tải và doanh thu thật chỉ có khi bạn export Sensor Tower (Phụ lục D).")
    A("")
    A(table(APPB_HDR, appendix_b_rows()))
    A("")
    A("## Phụ lục C — Benchmark ngoài dùng trong mô hình")
    A("")
    A(table(C.BENCH_HDR, C.BENCH))
    A("")
    A("## Phụ lục D — Sổ gap, export tay, caveat và sổ nguồn")
    A("")
    A("### D.1 Sổ gap")
    A("")
    A(table(C.GAP_HDR, C.GAP + X.GAP_EXTRA))
    A("")
    A("### D.2 Cần export tay (Sensor Tower; không tự lấy)")
    A("")
    A("Hai mục đầu nâng chất lượng nhiều nhất và là điều kiện trước Đợt 2: số tải/doanh thu thật theo thiết bị và chi tiêu quảng cáo. Không có export thì các phần liên quan giữ nguyên proxy công khai và nhãn directional.")
    A("")
    A(table(["Ưu tiên", "Báo cáo cần export", "Phạm vi", "Danh sách"], C.EXPORT))
    A("")
    A("### D.3 Caveat phương pháp")
    A("")
    for c in C.CAVEAT[:-1] + X.CAVEAT_EXTRA + [C.CAVEAT[-1]]:
        A(f"- {c}")
    A("")
    A("### D.4 Sổ nguồn")
    A("")
    A(table(["Nhánh", "Nguồn chính", "Tầng", "File (trong `products/AA/Audited/research/gtm_us_coloring_20261017/`)"],
            [["Store Mỹ", "iTunes Lookup/Search (28 app); RSS Apple 56 bảng xếp hạng chụp 16/10/2026; 28 trang App Store (kèm quét ghi chú biên tập); 13 trang Google Play", "T1", "`store/`"],
             ["Quảng cáo", "Meta Ad Library (US, đang chạy); TikTok Creative Center Top Ads (25 lượt, 1.146 quảng cáo duy nhất); Google Ads Transparency Center", "T1/T2", "`paid/` (3.299 dòng); 195 video giữ trên máy, không đưa vào git"],
             ["Creator và social", "Instagram Graph API business_discovery; TikTok, YouTube, Pinterest công khai; 217 video bên thứ ba; 84 creator ngành", "T2/T3", "`social/`"],
             ["IP, PR, đối tác", "Trang store (huy hiệu, story Apple); trang featuring Apple/Google; 6 bài listicle 2026; Hacker News API", "T1/T2/T3", "`partnerships/`"],
             ["Mùa vụ và giá", "290 bản lưu Wayback; trang store; trang Google Play; trang hãng", "T1/T3", "`seasonal/` (149 dòng lịch, 55 bậc giá, 17 khuyến mãi)"],
             ["Tiếng nói người dùng", "Apple RSS đánh giá (6.977 đánh giá, 16 app); Reddit (125 thread mã hoá); Google Trends (13 từ khoá)", "T2/T3", "`voice/`"],
             ["Benchmark ngoài", "RevenueCat, Adapty, SplitMetrics, MobileAction, Collabstr, Inbeat và 27 nguồn khác (113 dòng, 33 URL)", "T3", "`benchmarks/`"],
             ["Pháp lý và nền tảng", "FTC, FCC, Apple, Google, TikTok, Meta, hồ sơ tòa (31 hàng)", "T1/T3", "`legal/`"]]))
    A("")
    A("## Phụ lục E — Sổ nguồn các số then chốt")
    A("")
    A("Cột cuối cho biết số đó đã được mở lại tại nguồn gốc hoặc tính lại từ dữ liệu thô, hay lấy nguyên từ nhánh thu thập.")
    A("")
    A(table(X.LEDGER_HDR, X.LEDGER))
    A("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    md = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(md, encoding="utf-8")
    print("wrote", OUT, len(md.splitlines()), "lines", len(md), "chars")
