#!/usr/bin/env python3
"""Tab 2 "Định hướng truyền thông H1": từ chỉ số ra đòn bẩy → đối tượng → insight → cạnh tranh → thông điệp → vì sao thắng → test → đòn bẩy → cổng → nguồn."""
import re

from spec_lib import PAL, Tab, vn_dec, vn_int, vn_pct
from src_loader import Data
import decisions

TAB2 = "Định hướng truyền thông H1"
TAB1 = "Plan số H1/2027"
W2 = [86, 206, 282, 282, 282, 214, 268]
NC = 7

ES = [(0, 0), (1, 1), (2, 2), (3, 4), (5, 6)]       # bảng bằng chứng: # · tuyên bố · số · giới hạn · nguồn+tầng


_SENT_END = re.compile(r"[.!?](?=\s+[A-ZÀ-ỸĐ0-9(\"'“‘•\[])")


def shorten(s, n):
    """Rút gọn ở RANH GIỚI CÂU, không cắt giữa câu và không dùng dấu '…'. Câu đầu dài hơn n thì giữ nguyên cả câu đầu."""
    s = (s or "").strip()
    if len(s) <= n:
        return s
    ends = [m.end() for m in _SENT_END.finditer(s)]
    ok = [e for e in ends if e <= n]
    if ok:
        return s[:ok[-1]].strip()
    if ends and ends[0] <= 2 * n:
        return s[:ends[0]].strip()
    return s


# hai dòng của KẾT LUẬN (tab) và mục 0 (báo cáo): đối tượng · insight, cạnh tranh · vì sao có thể thắng; số lấy từ message_final.md (mục 1, 2, 3.4, 5.1, 5.2)
CONCL_AUDIENCE = (
    "Đối tượng: người lớn từ 18 tuổi tô màu trên iPad (có thể kèm Apple Pencil; chưa đo số người dùng Pencil), ở US/UK/CA/AU, tô vào buổi tối; iPad mang 94,6% đơn mới (T1), còn câu tổng hợp về đối tượng là T4. "
    "Insight đề xuất: tô bằng chính nét tay mình trên iPad, không phải chạm cho nó tự đổ màu, nhưng sợ làm hỏng một trang đẹp. Chưa có lời người dùng AA nói câu này: mảnh có thể tạo khác biệt cũng là mảnh yếu nhất (T3 n nhỏ; T4). Mức tin của insight: T4, trung bình–thấp.")
CONCL_COMPETE = (
    "AA đứng đúng chỗ đông nhất của ngành (calm/therapy, cozy; iPad + Pencil và 'No AI' đều đã có chủ); C không đua chữ 'calm' mà chọn tổ hợp nói về hành động của người dùng (nét tay, không có màu nào sai, hoàn tác). "
    "Lý do có thể thắng: khớp tệp iPad, RTB đo được ngay hôm nay (hành vi tô bằng nét, T1), ít claim yếu nhất, và đo được, bác được trong phép thử C/B/A từ 11/01/2027. "
    "Chỗ yếu: khoảng trắng THẤP (Pigment đứng #1 ở từ 'ipad', Colora đã đánh nỗi sợ làm hỏng, mỗi mảnh dễ bị bắt chước). Độ chắc THẤP–TRUNG BÌNH.")

# nhãn tầng có hai vế (đếm / gán) giữ nguyên để người đọc thấy phần gán là T4
FULL_TIERS = {"T1 (đếm) / T4 (gán)"}


def tier_short(t):
    if (t or "").strip() in FULL_TIERS:
        return t.strip()
    m = re.match(r"\s*(T\d)", t or "")
    return m.group(1) if m else (t or "")[:10]


class B2:
    def __init__(self, t):
        self.t = t

    # ---- khối cơ bản -------------------------------------------------------
    def sec(self, title):
        return self.t.add([title], "section", height=26, merge=[(0, 6)])

    def sub(self, title):
        return self.t.add([title], "subsection", height=22, merge=[(0, 6)])

    def para(self, text, style="body"):
        return self.t.add([text], style, merge=[(0, 6)])

    def bullet(self, text):
        r = self.t.add(["•", text], "body", merge=[(1, 6)])
        self.t.fmt_rc(r, 0, 0, halign="CENTER")
        return r

    def label(self, label, body, label_span=(0, 1), body_span=(2, 6), style="tbody"):
        cells = [None] * NC
        cells[label_span[0]] = label
        cells[body_span[0]] = body
        r = self.t.add(cells, style, merge=[label_span, body_span])
        self.t.fmt_rc(r, label_span[0], label_span[0], bold=True)
        return r

    def tbl(self, header, rows, spans, bold_first=True, header_h=None, key_fmt=None):
        cells = [None] * NC
        merges = []
        for k, (c1, c2) in enumerate(spans):
            cells[c1] = header[k]
            if c2 > c1:
                merges.append((c1, c2))
        self.t.add(cells, "header", height=header_h, merge=merges)
        out = []
        for row in rows:
            cells = [None] * NC
            for k, (c1, c2) in enumerate(spans):
                cells[c1] = row[k] if k < len(row) else ""
            r = self.t.add(cells, "tbody", merge=merges)
            if bold_first:
                self.t.fmt_rc(r, spans[0][0], spans[0][0], bold=True)
            out.append(r)
        return out

    def items(self, items, table_specs=None, skip_first_para=False):
        """Hiển thị danh sách (h/p/b/q/t) theo thứ tự. table_specs: danh sách (spans, order) cho từng bảng theo thứ tự xuất hiện."""
        ti = 0
        first = True
        for kind, val in items:
            if kind == "h":
                self.sub(val)
            elif kind == "p":
                if first and skip_first_para:
                    first = False
                    continue
                self.para(val)
            elif kind == "b":
                self.bullet(val)
            elif kind == "q":
                self.t.add([val], "quote", merge=[(0, 6)])
            elif kind == "t":
                spans, order = table_specs[ti]
                ti += 1
                hdr, rows = val
                if order is not None:
                    hdr = [hdr[i] for i in order]
                    rows = [[(r[i] if i < len(r) else "") for i in order] for r in rows]
                self.tbl(hdr, rows, spans)
            first = False


def lever_name(l):
    n = l["name"]
    pre = l["id"] + " — "
    return n[len(pre):] if n.startswith(pre) else n


def owner_text(l):
    """Đúng MỘT handle; vai trò (hoặc vai trò cần có, khi chưa có người) ở dòng dưới."""
    return "%s\n%s" % (Data.owner_handle(l), Data.owner_role_text(l))


def kpi_text(l, n_each=300):
    out = []
    for k in l["kpi"]:
        tg = k["target"]
        tgt = "; ".join("%s: %s" % (a, b) for a, b in tg.items()) if isinstance(tg, dict) else str(tg)
        out.append("• %s: %s\nmốc: %s\nmục tiêu: %s" % (k["id"], k["metric"], str(k["baseline"]), tgt))
    return "\n".join(out)


def evid_short(l, n=4, each=150):
    ev = l["evidence"]
    out = ["[%s · %s] %s" % (e["id"], tier_short(e["tier"]), shorten(e["claim"], each)) for e in ev[:n]]
    if len(ev) > n:
        out.append("… và %d bằng chứng khác (%s): xem Phụ lục ở cuối tab." % (len(ev) - n, ", ".join(e["id"] for e in ev[n:])))
    return "\n".join(out)


def build_tab2(reg, D):
    t = Tab(TAB2, W2, reg, sheet_id=20272, tab_color="#6AA84F")
    b = B2(t)
    kr = D.kpi_rows()
    kc = D.kcol
    SN = "[[sn:Re_moc]]"     # 'Plan số H1/2027'!

    G = [kc(r, "G (Re mục tiêu / Re mốc)") for r in kr]
    user = [kc(r, "User tổng") for r in kr]
    crt = [kc(r, "%CR_Tổng") for r in kr]
    donm = [kc(r, "đơn mới/ngày cần có @30%") for r in kr]
    re_kpi = [kc(r, "Re KPI gốc") for r in kr]
    re_san = [kc(r, prefix="Re SÀN") for r in kr]
    re_da = [kc(r, prefix="Đà ngoại suy CAGR") for r in kr]
    don_moi_ngay_moc = kc(kr[0], "đơn mới/ngày hiện tại (mốc)")
    b10 = D.base_month(10)
    n_vuot = sum(1 for r in D.feas if r["tháng"] == "T6/2027" and r["nguồn giá trị"] == "Kế hoạch chia 70/30" and r["cờ"] == "VƯỢT MAX")

    # =============== TIÊU ĐỀ =====================================================
    t.add(["ARTASY (AA) · ĐỊNH HƯỚNG TRUYỀN THÔNG H1/2027 (T1–T6/2027)"], "title", height=30, merge=[(0, 6)])
    t.add([
        "Định hướng đi từ chỉ số: Re = User × CR × ARPPU → chỉ số nào được tập trung → làm bằng cách nào → nói gì với ai. Số lấy bằng công thức từ tab 'Plan số H1/2027' (ô vàng ở đó sửa thì các ô số ở đây tự đổi; câu chữ viết theo mặc định). "
        "Mỗi nhận định ghi nguồn và mức tin: T1 bản ghi (nền tảng, store, catalog, GA4) · T2 quan sát từ chỉ số · T3 nguồn ngoài hoặc lời Leader/roadmap · T4 suy diễn có nhãn. Tương quan không là nhân quả. "
        "Kế hoạch này không đổi chữ/ảnh trên store, không đổi giá hay offer, không chốt ngân sách H1 (chỉ có dòng 'ngân sách ngầm định' = User Ads × CPI, là đề xuất). Mục nào ghi 'đề xuất' là chưa ai chốt. "
        "Cập nhật 04/11/2026 · Yêu cầu bởi: Leader MKT - LuongTD."
    ], "subtitle", merge=[(0, 6)])
    r = t.add(["Chú giải:", "Thực tế", "Kế hoạch", "Ô giả định (sửa được)", "Cờ", "T1 · T2 · T3 · T4 = mức tin (xem trên)"], "body", merge=[(5, 6)])
    t.fmt_rc(r, 0, 0, bold=True)
    t.fmt_rc(r, 1, 1, bg=PAL["actual"], halign="CENTER")
    t.fmt_rc(r, 2, 2, bg=PAL["plan"], halign="CENTER")
    t.fmt_rc(r, 3, 3, bg=PAL["input"], halign="CENTER")
    t.fmt_rc(r, 4, 4, bg=PAL["flag"], halign="CENTER")
    t.fmt_rc(r, 5, 6, italic=True, fg=PAL["note"], size=9)
    t.blank()

    # =============== KẾT LUẬN ==================================================
    b.sec("KẾT LUẬN — đọc phần này là đủ để quyết")
    dec = decisions.build(D, dict(kpi=sum(re_kpi), da=sum(re_da), san=sum(re_san)))
    concl = [
        ("1 · Chỉ số tập trung",
         "USER (đúng tệp: US + UK + CA + AU, iOS) gánh 70% phần tăng Re, CR gánh 30%, ARPPU giữ phẳng. Đây là phép cược CHƯA có bằng chứng (tab Plan số, Bảng 4): "
         "tăng trưởng 2026 đến từ ARPPU, thêm user chưa kéo thêm đơn. Giữ 70/30 vì đúng giai đoạn mở rộng, kèm 4 điều kiện và cổng kiểm 31/01/2027 (dùng T11–T12)."),
        ("2 · Con số phải đạt",
         "Re mục tiêu %s → %s triệu/tháng (H1 %s triệu) so với mốc T10/2026 %s triệu. SÀN: khuyến nghị SÀN B (số đơn theo đà, ARPPU giữ phẳng; %s triệu cả H1, KPI gấp %s lần) làm sàn chính thức vì khớp điều kiện 'ARPPU giữ phẳng'; "
         "SÀN A (đà CAGR Re/ngày T4→T10; %s triệu cả H1) chỉ là đường tham chiếu nếu ARPPU tiếp tục tăng, không dùng làm sàn vì cao hơn KPI ở T5–T6 và đòi ARPPU tăng tiếp tới 536.836 ở T6, vượt trần 521.666 (QĐ12: Leader chọn sàn; tab Plan số giữ sẵn cả hai dòng, chưa có ô chuyển). "
         "User tổng %s → %s, %%CR_Tổng %s → %s, đơn mới/ngày %s → %s (mốc %s). %d/10 chỉ số ở T6 vượt mức cao nhất của T4–T10."
         % (vn_dec(re_kpi[0] / 1e6, 1), vn_dec(re_kpi[5] / 1e6, 1), vn_dec(sum(re_kpi) / 1e6, 1), vn_dec(float(b10["Re"]) / 1e6, 1),
            vn_dec(sum(re_san) / 1e6, 0), vn_dec(sum(re_kpi) / sum(re_san), 2), vn_dec(sum(re_da) / 1e6, 1),
            vn_int(user[0]), vn_int(user[5]), vn_pct(crt[0]), vn_pct(crt[5]), vn_dec(donm[0], 1), vn_dec(donm[5], 1), vn_dec(don_moi_ngay_moc, 1), n_vuot)),
        ("3 · Thông điệp",
         "Lead: C, 'Every stroke is yours. There are no wrong colors.' (VI: Tô bằng chính nét tay bạn. Không có màu nào sai.). Thắng sát nút: C 28,5 · A 28,0 · B 26,5 (hai giám khảo); hai giám khảo không cùng chọn một người "
         "(giám khảo 1 chọn C, giám khảo 2 chọn A), không giám khảo nào đặt B đứng đầu. Nói thẳng: C là lõi an toàn, không phải phương án khác biệt nhất (iPad + Pencil, No AI/nghệ sĩ, không áp lực đều đã có chủ; lọc tệp iPad chỉ giải thích 1–3% khoảng cách +673 đơn mới/tháng cần ở T6). "
         "B ('A little color for your evening. No plan, no pressure.') là đối chứng đang chạy; A ('One page. Start to finish. Whenever you feel like it.') là nhánh thách thức, chờ brand-auditor soát chữ. Cả ba chạy cùng một phép thử từ 11/01/2027, ngày quyết lead 08/02/2027 (QĐ13). "
         "'Color Your Calm' giữ làm tên chiến dịch tới 08/01/2027. Độ chắc THẤP–TRUNG BÌNH, chưa test."),
        ("4 · Đối tượng · Insight", CONCL_AUDIENCE),
        ("5 · Cạnh tranh · Vì sao có thể thắng", CONCL_COMPETE),
        ("6 · Đòn bẩy",
         "USER: U1 creator/booking · U2 cửa hàng (CPP, từ khoá, featuring, In-App Event nếu Leader mở lại) · U3 kênh sở hữu · U4 paid — và U5 gán nguồn + đo (điều kiện của cả bốn, xong trước 11/01/2027). "
         "CR: C1 nội dung khoá · C2 lý do quay lại · C3 gia hạn gói năm · C4 paywall khớp lời hứa. ARPPU: không giảm giá ngoài các cửa sổ đã định (ARPPU-PHANG); ARPPU-DỰ PHÒNG chỉ kích hoạt khi cổng 31/01 ra nhánh A và Leader duyệt riêng (QĐ18)."),
        ("7 · Giới hạn nói thẳng",
         "Một thông điệp không gánh nổi User ×1,6 và %CR_Tổng ×1,2. Vai của thông điệp là giữ lời hứa tại điểm chạm; phần CR 30% phải đến từ nội dung khoá, paywall và gia hạn (việc của Product/Monet). "
         "Chưa có số Phase 1 tách được tác động của thông điệp; Re T10 +33,8% trùng chiến dịch nhưng cùng lúc chi US tăng 55% và CPI US giảm 53% (tương quan)."),
        ("8 · Cần Leader quyết",
         "Danh sách mã QĐ1–QĐ%d dùng chung cho cả tab này và báo cáo (chi tiết từng quyết định ở phần 11). %s." % (len(dec), decisions.short_list(dec))),
    ]
    for a, c in concl:
        b.label(a, c)
    t.blank()

    # =============== 1. BỐI CẢNH & MỤC TIÊU ====================================
    b.sec("1 · BỐI CẢNH VÀ MỤC TIÊU — vì sao cần định hướng này, và nó phải đẩy chỉ số nào")
    b.label("Câu hỏi của Leader",
            "Định hướng truyền thông cho AA 6 tháng đầu 2027, đi từ chỉ số: chỉ số nào (User / CR / ARPPU) được tập trung để tăng trưởng, và làm cách nào. Hướng Leader đang nghĩ: doanh thu tăng nhờ User (trọng số 70%) và CR (30%, nhờ các cải tiến app trong product roadmap). "
            "KPI 2027 mới là dự kiến, được chỉnh theo đà tăng hiện tại. · Nguồn: đề bài của Leader ở tab Trang tính1, ô C12 (bản lưu 03/11/2026) · T3.")
    b.label("Giai đoạn và ưu tiên",
            "AA đang ở giai đoạn mở rộng: ưu tiên số 1 là số user (Plan Q4); Me/Re khoảng 60–70%. US là thị trường ưu tiên số 1 (US iOS ≈ 58% Re tháng 9; iPad mang 94,6% đơn mới); UK, CA, AU đi kèm (74,2% IAP T6–T8 ở 4 nước). "
            "Nguồn: tab IMC Plan của Artasy - Plan Q4 (T3); message_final.md §1 (AI A1, A5) (T1/T2).")
    b.label("Roadmap Product 2027 (chỗ neo cho truyền thông)",
            "Tầm nhìn 2030: app tô màu số 1 cho người dùng iPad + Apple Pencil ở thị trường nói tiếng Anh. Nhu cầu neo: '20 phút thư giãn mà vẫn tạo ra một bức tranh đẹp để chia sẻ'. "
            "Q1: 0 bản Apple update, tập trung sự kiện và monetization. Q2: 2 bản (iPad Pro mới xuân 2027; Apple Pencil mới) — đều 🟡 chưa xác nhận; WWDC27 07/06/2027 🟡. Artist độc quyền 1/tháng (3 ở T3, 6 ở T6). Trải nghiệm vẽ T2–T9 (rating ≥ 4,7; hiện 4,67★/372). "
            "Monetization: StoreKit Retention Messaging, giá theo vùng, lifetime, Suites; chỉ tiêu ARPU 291k (T3) → 327k (T6), sàn %CR_NU 3,46% → 3,26%. · Nguồn: file 04-Artasy-product-roadmap-2027.xlsx theo lời Leader giao (chưa mở lại bản gốc: không nằm trên đĩa) · T3.")
    t.blank()
    b.sub("Mục tiêu số (công thức nối sang tab Plan số H1/2027; ô vàng ở đó sửa thì bảng này đổi)")
    hdr = ["", "Chỉ số", "Mốc T10/2026 (thực tế)", "T1/2027", "T6/2027", "H1/2027 (cộng hoặc cả kỳ)", "Ghi chú"]
    t.add(hdr, "header", height=30)
    t.fmt("C%d:C%d" % (t.n, t.n), bg=PAL["actual"])
    t.fmt("D%d:F%d" % (t.n, t.n), bg=PAL["plan"])

    def num_row(name, c10, d1, e6, f_h1, pat, note, bold=False):
        r = t.add(["", name, c10, d1, e6, f_h1, note], "tbody")
        t.fmt("C%d:C%d" % (r, r), bg=PAL["actual"])
        t.fmt("D%d:F%d" % (r, r), bg=PAL["plan"])
        t.numfmt("C%d:F%d" % (r, r), pat)
        t.fmt("C%d:F%d" % (r, r), halign="RIGHT")
        if bold:
            t.fmt_rc(r, 1, 1, bold=True)
        return r

    def x(key, col):
        return "=%s%s[[r:%s]]" % (SN, col, key)

    def xa(key, col="C"):
        return "=%s$%s$[[r:%s]]" % (SN, col, key)

    num_row("Re (VND/tháng)", xa("Re_moc"), x("Re_tg", "C"), x("Re_tg", "H"), x("Re_tg", "I"), "#,##0", "Mục tiêu = KPI file 2027 (chỉnh được). H1 = cộng 6 tháng.", True)
    num_row("Re SÀN B — số đơn theo đà, ARPPU phẳng (KHUYẾN NGHỊ làm sàn chính thức)", None, x("Re_san", "C"), x("Re_san", "H"), x("Re_san", "I"), "#,##0", "Mục tiêu cao hơn SÀN B ×1,33 (T1) → ×1,79 (T6), cả H1 ×1,57. Chi tiết và quy ra ngày: tab Plan số, Bảng 2 (QĐ12).")
    num_row("Re SÀN A — đà CAGR Re/ngày T4→T10 (tham chiếu nếu ARPPU tiếp tục tăng; không dùng làm sàn)", None, x("Re_da", "C"), x("Re_da", "H"), x("Re_da", "I"), "#,##0", "Gần bằng KPI (H1 −0,7%) và cao hơn KPI ở T5–T6, nên không làm sàn; đòi ARPPU tăng tiếp tới 536.836 ở T6, vượt trần 521.666 của giá/gói hiện tại.")
    num_row("User tổng", xa("User_moc"), x("u2", "C"), x("u2", "H"), x("u2", "I"), "#,##0", "Đòn bẩy USER (70%). T10 là user mới GA4.", True)
    num_row("  user đúng tệp (US+GB+CA+AU, iOS)", x("tep", "I"), x("tep2", "C"), x("tep2", "H"), x("tep2", "I"), "#,##0", "Chỉ số Leader theo dõi cho U1–U4.")
    num_row("  User Ads", x("ads", "I"), x("ads2", "C"), x("ads2", "H"), x("ads2", "I"), "#,##0", "Meta, TikTok, AppLovin; tỉ trọng theo file KPI.")
    num_row("  User Organic", x("org", "I"), x("org2", "C"), x("org2", "H"), x("org2", "I"), "#,##0", "Phần kênh sở hữu, creator, cửa hàng.")
    num_row("%CR_Tổng", xa("CR_moc"), x("CR2", "C"), x("CR2", "H"), x("CR2", "I"), "0.00%", "Đòn bẩy CR (30%). Số đơn ÷ User tổng.", True)
    num_row("  CR đơn mới (đơn mới ÷ User tổng)", xa("CRm_moc"), x("crm2", "C"), x("crm2", "H"), x("crm2", "I"), "0.00%", "Phần CR phải đến từ đơn mới.")
    num_row("  đơn mới/ngày", xa("dm_moc"), x("dm_ngay2", "C"), x("dm_ngay2", "H"), None, "0.0", "Đơn mới/ngày mốc 12,7.")
    num_row("ARPPU (VND)", xa("ARPPU_moc"), x("ARPPU2", "C"), x("ARPPU2", "H"), None, "#,##0", "Giữ phẳng (ô vàng 'hệ số ARPPU' ở Bảng 0).", True)
    num_row("Số đơn/tháng", "=%s$C$[[r:User_moc]]*%s$C$[[r:CR_moc]]" % (SN, SN), x("don2", "C"), x("don2", "H"), x("don2", "I"), "#,##0", "Gồm cả đơn gia hạn.")
    num_row("Ngân sách ngầm định = User Ads × CPI (ĐỀ XUẤT)", None, x("ns", "C"), x("ns", "H"), x("ns", "I"), "#,##0", "ĐỀ XUẤT, chưa chốt. CPI 22.000 ₫ (file KPI); ở CPI thực T10 41.297 ₫ gấp 1,9 lần.")
    t.blank()

    # =============== 2. CÂY CHỈ SỐ ==============================================
    b.sec("2 · CÂY CHỈ SỐ — Re → User / CR / ARPPU → đòn bẩy → kênh → owner → chỉ số đo → mục tiêu tháng")
    b.para("Re = User tổng × %CR_Tổng × ARPPU. Chia theo trọng số: G = Re mục tiêu ÷ Re mốc; User nhân G^0,7; CR nhân G^0,3; ARPPU giữ phẳng. Cột 'bội số' dưới đây là bội số so với mốc T10 (tháng so với tháng), đọc từ tab Plan số.", "note")
    t.add(["Cấp", "Chỉ số", "Trọng số", "Bội số cần ở T1/2027", "Bội số cần ở T6/2027", "Đòn bẩy gánh", "Owner (1 handle) · phối hợp"], "header", height=44)

    def tree(cap, name, w, m1, m6, lev, own, bold=False, pat='0.00"x"'):
        r = t.add([cap, name, w, m1, m6, lev, own], "tbody")
        t.numfmt("C%d:C%d" % (r, r), "0%")
        t.numfmt("D%d:E%d" % (r, r), pat)
        t.fmt("C%d:E%d" % (r, r), bg=PAL["plan"], halign="RIGHT")
        t.fmt_rc(r, 0, 0, bold=True)
        if bold:
            t.fmt_rc(r, 1, 1, bold=True)

    tree("GỐC", "Re", 1, x("G", "C"), x("G", "H"), "Cả bốn đòn bẩy USER và bốn đòn bẩy CR; ARPPU giữ phẳng", "LuongTD", True)
    tree("USER", "User tổng", "=%s$C$[[r:wU]]" % SN, x("mU", "C"), x("mU", "H"), "U1 creator · U2 cửa hàng · U3 kênh sở hữu · U4 paid (U5 = gán nguồn + đo)", "LuongTD\nPhối hợp: Social (TrangDMT: U1, U3) · UA (HuongLNQ: U2, U4, U5)", True)
    tree("", "  User Ads", None, "=%sC[[r:ads2]]/%sI[[r:ads]]" % (SN, SN), "=%sH[[r:ads2]]/%sI[[r:ads]]" % (SN, SN), "U4 paid (mua user)", "HuongLNQ")
    tree("", "  User Organic", None, "=%sC[[r:org2]]/%sI[[r:org]]" % (SN, SN), "=%sH[[r:org2]]/%sI[[r:org]]" % (SN, SN), "U1 + U2 + U3", "TrangDMT\nPhối hợp: UA-ASO (HuongLNQ: U2)")
    tree("", "  user đúng tệp (US+GB+CA+AU, iOS)", None, "=%sC[[r:tep2]]/%sI[[r:tep]]" % (SN, SN), "=%sH[[r:tep2]]/%sI[[r:tep]]" % (SN, SN), "U1 + U2 + U3 + U4 (tổng hợp); chỉ số Leader theo dõi", "LuongTD\nPhối hợp: Social (TrangDMT: U1, U3) · UA (HuongLNQ: U2, U4)")
    tree("CR", "%CR_Tổng", "=%s$C$[[r:wC]]" % SN, x("mC", "C"), x("mC", "H"), "C1 nội dung khoá · C2 lý do quay lại · C3 gia hạn · C4 paywall", "LuongTD (giữ tạm)\nPhối hợp: Monet, IAM, Product (chưa có người trong roster)", True)
    tree("", "  CR đơn mới", None, "=%sC[[r:crm2]]/%s$C$[[r:CRm_moc]]" % (SN, SN), "=%sH[[r:crm2]]/%s$C$[[r:CRm_moc]]" % (SN, SN), "C1 + C2 + C4 (đơn mới); C3 (gia hạn) đỡ 6–16% phần tăng đơn do CR từng tháng (mức 30%; 3–23% nếu 15–45%)", "LuongTD (giữ tạm)\nPhối hợp: Monet, Product (chưa có người)")
    tree("", "  đơn mới/ngày", None, x("dm_bs", "C"), x("dm_bs", "H"), "Kết quả của User × CR đơn mới", "LuongTD")
    tree("ARPPU", "ARPPU", "phẳng", "=%s$C$[[r:f_arppu]]" % SN, "=%s$C$[[r:f_arppu]]" % SN, "Không giảm giá ngoài cửa sổ đã định (ARPPU-PHANG); tăng ARPPU từ roadmap là đệm", "LuongTD (giữ tạm)\nPhối hợp: Monet (chưa có người)", True)
    tree("", "  ARPPU-DỰ PHÒNG (không tính vào KPI mặc định)", None, None, None, "Hạng mục Monetization của roadmap; chỉ kích hoạt khi cổng 31/01 ra nhánh A và Leader duyệt riêng (QĐ18); không đổi giá/gói/offer trong plan này", "LuongTD (giữ tạm; vai trò Monet/Product cần có)")
    t.blank()

    t.add(["Mã", "Đòn bẩy (gánh chỉ số nào)", "Kênh · việc chính", "Owner", "Chỉ số đo (KPI)", "Cổng · phụ thuộc", "Mốc → mục tiêu"], "header", height=30)
    levers = [(l, "USER (70%)") for l in D.lu["dong_bay"]] + [(l, "CR (30%)") for l in D.lc["dong_bay"] if l["id"] != "CONG-3101"]
    for l, gánh in levers:
        kp = l["kpi"]
        mt = "\n".join("• %s mốc: %s → mục tiêu: %s" % (
            k["id"], str(k["baseline"]),
            "; ".join("%s: %s" % (a, c) for a, c in k["target"].items()) if isinstance(k["target"], dict) else str(k["target"])) for k in kp)
        met = "\n".join("• %s: %s" % (k["id"], k["metric"]) for k in kp)
        mech1 = shorten(l["mechanism"], 600)
        r = t.add([l["id"], lever_name(l) + "\n[" + gánh + "]", l["action_plan_row"] + " — " + mech1, owner_text(l), met, "; ".join(l["phu_thuoc"]), mt], "tbody")
        t.fmt_rc(r, 0, 0, bold=True)
    b.sub("Hạng mục roadmap → đòn bẩy → chỉ số → tháng → tính vào CR 30% hay không (Leader giả định CR tăng nhờ roadmap; bảng này cho thấy hạng mục nào thực sự được tính)")
    b.tbl(decisions.ROADMAP_HDR, decisions.ROADMAP_ROWS,
          [(0, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)])
    b.para("Mục tiêu theo tháng của từng đòn bẩy nằm ở tab Action Plan H1 (khối 'Đòn bẩy') và ở bảng đòn bẩy mục 9 bên dưới. Phần đóng góp của C1/C2/C4 vào CR đơn mới là phép chia số học theo tỉ trọng khoảnh khắc mua của đơn đầu (36,9% · 36,6% · 21,1%; còn ≈ 5,4% chưa gán), không phải dự báo.", "note")
    t.blank()

    # =============== 3. ĐỐI TƯỢNG ===============================================
    b.sec("3 · ĐỐI TƯỢNG — nói với ai")
    it = D.md_items(D.md_section("1"))
    # it: p(chính), t(D1–D6), b×3 (không nhắm) với p (nhãn 'Không nhắm...'), p(chưa biết), p(đường đo)
    paras = [v for k, v in it if k == "p"]
    tabs_ = [v for k, v in it if k == "t"]
    bl = [v for k, v in it if k == "b"]
    b.label("Đối tượng chính", paras[0].replace("Mỗi dòng dưới đây có bằng chứng riêng; câu tổng hợp là T4.", "").strip() + " (Câu tổng hợp là T4; từng dòng bằng chứng dưới đây có nguồn riêng.)")
    hdr, rows = tabs_[0]
    # cột gốc: #, Điều ghi nhận, Số (n, kỳ), Nguồn, Tầng, Giới hạn
    rows2 = [[r[0], r[1], r[2], r[5], "%s · %s" % (r[3], r[4])] for r in rows]
    b.tbl(["#", "Điều ghi nhận", "Số (n, kỳ)", "Giới hạn", "Nguồn · tầng"], rows2, ES)
    t.blank()
    b.sub("Không nhắm, không viết cho họ")
    for s in bl:
        b.bullet(s)
    cb_para = paras[2] if len(paras) > 2 else ""
    cb, _, duong = cb_para.partition("Đường đo:")
    b.label("Chưa biết (Data Gap thật)", re.sub(r"^Chưa biết \([^)]*\):\s*", "", cb.strip()), style="tbody")
    b.label("Đường đo", duong.strip())
    t.blank()

    # =============== 4. INSIGHT ================================================
    b.sec("4 · INSIGHT — căng thẳng có bằng chứng")
    it = D.md_items(D.md_section("2.1"))
    for k, v in it:
        if k == "q":
            t.add([v], "quote", merge=[(0, 6)])
        elif k == "p":
            b.para(v)
        elif k == "b":
            b.bullet(v)
    t.blank()
    b.sub("Từng mảnh insight và độ chắc")
    for k, v in D.md_items(D.md_section("2.2")):
        if k == "t":
            hdr, rows = v
            # Mảnh · Bằng chứng · Nguồn · Tầng · Điều chưa nói được
            rows2 = [["I%d" % (i + 1), r[0], r[1], r[4], "%s · %s" % (r[2], r[3])] for i, r in enumerate(rows)]
            b.tbl(["#", "Mảnh", "Bằng chứng", "Điều chưa nói được", "Nguồn · tầng"], rows2, ES)
        elif k == "p":
            b.para(v)
    t.blank()
    b.sub("Điều kiện bác insight (ghi sẵn)")
    for s in D.md_bullets(D.md_section("2.3")):
        b.bullet(s)
    t.blank()

    # =============== 5. CẠNH TRANH =============================================
    b.sec("5 · BỨC TRANH CẠNH TRANH VÀ BẢNG SƠ BỘ ĐỐI THỦ")
    b.para("Nền: ảnh chụp 04/10–17/10/2026 (17 ngày từ 17/10 đến 03/11 chưa có lượt đọc mới). 'Quy mô' là đánh giá, điểm, hạng công khai, không phải lượt tải hay doanh thu (không kéo mới từ AppTweak/Sensor Tower; chỉ đọc số đã có trên đĩa, ghi rõ nguồn và tầng T3). Số đối thủ chưa qua phản biện độc lập. Tên đối thủ chỉ dùng trong tài liệu nội bộ này, không đưa vào copy công khai.", "note")
    b.sub("Chốt về vị thế")
    for s in D.md_bullets(D.md_section("3.1")):
        b.bullet(s)
    t.blank()
    b.sub("Bảng sơ bộ đối thủ (giá = US iOS, USD)")
    hdr, rows = D.md_tables(D.md_section("3.2"))[0]
    rows2 = [[str(i + 1)] + r for i, r in enumerate(rows)]
    b.tbl(["#"] + hdr, rows2, [(i, i) for i in range(7)])
    t.blank()
    b.sub("Số lệch giữa các nguồn mà thông điệp phải tránh dẫm vào")
    for s in D.md_bullets(D.md_section("3.3")):
        b.bullet(s)
    for s in D.md_paras(D.md_section("3.4")):
        b.para(s)
    t.blank()

    # =============== 6. THÔNG ĐIỆP =============================================
    b.sec("6 · THÔNG ĐIỆP — nói gì")
    it41 = D.md_items(D.md_section("4.1"))
    ntab = 0
    for k, v in it41:
        if k == "t":
            ntab += 1
            hdr, rows = v
            if ntab == 1:
                b.tbl(["Lớp", "Tiếng Việt", "Tiếng Anh (dùng cho US)"], rows, [(0, 1), (2, 3), (4, 6)])
            else:
                b.tbl(hdr, rows, [(0, 1), (2, 2), (3, 4), (5, 6)])
        elif k == "h":
            b.sub(v)
        elif k == "p":
            if v.startswith("Nhịp câu lõi"):
                b.para(v, "note")
            elif v.startswith("Câu định vị"):
                b.sub(v)
            elif v.startswith("POP"):
                b.sub("POP / POD")
            elif v.startswith("Điều B không nói"):
                r = t.add([v], "tbody", merge=[(0, 6)])
                t.fmt_rc(r, 0, 6, bg=PAL["flag"])
            else:
                b.para(v)
        elif k == "b":
            b.bullet(v)
    t.blank()

    b.sub("Ba lý do để tin (RTB) mà H1/2027 thực sự có")
    for k, v in D.md_items(D.md_section("4.2")):
        if k == "t":
            hdr, rows = v
            b.tbl(hdr, rows, [(i, i) for i in range(7)])
        elif k == "b":
            b.bullet(v)
        elif k == "p":
            b.para(v)
    t.blank()

    tcount = 0
    for k, v in D.md_items(D.md_section("4.3")):
        if k == "h":
            b.sub("Thông điệp theo đòn bẩy · " + v)
        elif k == "t":
            hdr, rows = v
            h0 = hdr[0].strip()
            if h0 == "":
                continue    # bảng số kế hoạch: đã có công thức ở phần 1
            if h0.startswith("Đẩy thêm iPad"):
                b.tbl(hdr, rows, [(0, 1), (2, 2), (3, 3), (4, 6)])
            elif h0.startswith("Góc"):   # Góc · Cảnh · Hướng chữ · RTB · Chỉ số
                b.tbl(hdr, rows, [(0, 1), (2, 2), (3, 3), (4, 4), (5, 6)])
            elif h0 == "#":              # E1–E5: #, Giả thuyết, Đòn bẩy, Baseline, Ngưỡng, Nguồn, Owner
                order = [0, 1, 3, 4, 6, 2, 5]
                b.tbl([hdr[i] for i in order], [[r[i] for i in order] for r in rows], [(i, i) for i in range(7)])
            else:                        # CR: khoảnh khắc · tỉ lệ · điều làm · copy · chỉ số
                b.tbl(hdr, rows, [(0, 1), (2, 2), (3, 3), (4, 5), (6, 6)])
        elif k == "p":
            if v.startswith("Phần kế hoạch số mà thông điệp phải đỡ") or v.startswith("Đây là số của kế hoạch"):
                continue
            b.para(v)
        elif k == "b":
            b.bullet(v)
    t.blank()

    b.sub("Ví dụ copy theo giọng (mẫu để copywriter và brand-auditor duyệt; chưa phải copy chốt)")
    for k, v in D.md_items(D.md_section("4.4")):
        if k == "t":
            hdr, rows = v
            b.tbl(hdr, rows, [(0, 1), (2, 2), (3, 3), (4, 6)])
        elif k == "p":
            b.para(v, "note")
        elif k == "b":
            b.bullet(v)
    t.blank()

    b.sub("Chọn thông điệp thế nào: bảng điểm của hai giám khảo (A · B · C)")
    for k, v in D.md_items(D.md_section("7")):
        if k == "h":
            break
        if k == "p":
            b.para(v, "note")
    for num, title in (("7.1", None), ("7.2", "Bảng điểm của hai giám khảo (kết quả chốt lead)"), ("7.3", "Số liệu dễ đọc nhầm (kèm số đúng; F1–F8) và các số kiểm lại từ dữ liệu gốc")):
        if title:
            b.sub(title)
        for k, v in D.md_items(D.md_section(num)):
            if k == "p" and v.startswith("Số liệu dễ đọc nhầm (kèm số đúng)"):
                continue
            if k == "t":
                hdr, rows = v
                n = len(hdr)
                spans = {7: [(i, i) for i in range(7)], 3: [(0, 1), (2, 3), (4, 6)], 4: [(0, 0), (1, 2), (3, 5), (6, 6)]}.get(n)
                if num == "7.2" and n == 3 and hdr[0] == "Ý ghép":
                    spans = [(0, 3), (4, 4), (5, 6)]
                b.tbl(hdr, rows, spans)
            elif k == "p":
                b.para(v)
            elif k == "b":
                b.bullet(v)
            elif k == "h":
                b.sub(v)
    t.blank()

    # =============== 7. VÌ SAO CÓ THỂ THẮNG ====================================
    b.sec("7 · VÌ SAO CÓ THỂ THẮNG — độ chắc và rủi ro")
    b.sub("Lập luận và chỗ yếu")
    for k, v in D.md_items(D.md_section("5.1")):
        if k == "t":
            hdr, rows = v    # #, Lập luận, Bằng chứng, Tầng, Độ chắc, Chỗ yếu
            rows2 = [[r[0], r[1], "%s · tầng %s" % (r[2], r[3]), r[4], r[5]] for r in rows]
            b.tbl(["#", "Lập luận", "Bằng chứng · tầng", "Độ chắc", "Chỗ yếu"], rows2, [(0, 0), (1, 1), (2, 3), (4, 4), (5, 6)])
        elif k == "p":
            b.para(v)
        elif k == "b":
            b.bullet(v)
    b.sub("Độ chắc (nhãn rõ)")
    for k, v in D.md_items(D.md_section("5.2")):
        if k == "t":
            hdr, rows = v
            b.tbl(hdr, rows, [(0, 1), (2, 2), (3, 6)])
        elif k == "p":
            b.para(v)
        elif k == "b":
            b.bullet(re.sub(r"\s*Lưu ý cho agent dựng sheet:.*$", "", v))
    t.blank()
    b.sub("Rủi ro và điều kiện thất bại")
    its = D.md_items(D.md_section("5.3"))
    ti = 0
    for k, v in its:
        if k == "t":
            ti += 1
            hdr, rows = v
            if ti == 1:
                b.tbl(hdr, rows, [(0, 0), (1, 1), (2, 3), (4, 6)])
            else:
                b.tbl(hdr, rows, [(0, 1), (2, 3), (4, 6)])
        elif k == "p":
            b.para(v, "note" if v.startswith("Hai ngưỡng") else "body")
    t.blank()

    # =============== 8. KẾ HOẠCH TEST ==========================================
    b.sec("8 · KẾ HOẠCH TEST THÔNG ĐIỆP T1/2027 — biết trong 4–7 tuần nhánh nào làm lead từ T2")
    b.para("Mục tiêu: xác nhận hay đảo lead C từ T2 bằng chỉ số có cỡ mẫu đủ để tin, không bằng cảm giác. Bám luật chọn: CPI user đúng tệp và đơn mới/1.000 lượt tải, đọc theo giới hạn cỡ mẫu. Không có mã giảm giá làm mồi ở bất kỳ nhánh nào (ARPPU giữ phẳng).", "note")
    b.sub("Ba nhánh")
    hdr, rows = D.md_tables(D.md_section("6.1"))[0]
    b.tbl(hdr, rows, [(0, 1), (2, 2), (3, 3), (4, 4), (5, 6)])
    b.sub("Thiết kế (giữ phép thử sạch)")
    for i, s in enumerate(D.md_bullets(D.md_section("6.2")), start=1):
        r = t.add([str(i), s], "tbody", merge=[(1, 6)])
        t.fmt_rc(r, 0, 0, bold=True, halign="CENTER")
    b.sub("Gán lượt cài → hành vi → đơn theo nhánh (điều kiện tiên quyết, xong trước 11/01/2027)")
    for s in D.md_paras(D.md_section("6.3")):
        b.para(s)
    b.sub("Cỡ mẫu tối thiểu mỗi nhánh (hai phía 95%, lực 80%, so từng nhánh với nhánh đối chứng; T4)")
    for k, v in D.md_items(D.md_section("6.4")):
        if k == "t":
            hdr, rows = v
            b.tbl(hdr, rows, [(0, 1), (2, 3), (4, 4), (5, 6)])
        elif k == "p":
            b.para(v, "note")
    b.sub("Ngày đọc")
    for k, v in D.md_items(D.md_section("6.5")):
        if k == "t":
            hdr, rows = v
            b.tbl(hdr, rows, [(0, 1), (2, 4), (5, 6)])
        elif k == "p":
            b.para(v, "note")
    b.sub("Luật chọn (ghi trước khi chạy)")
    for k, v in D.md_items(D.md_section("6.6")):
        if k == "p":
            r = t.add([v], "tbody", merge=[(0, 6)])
            t.fmt_rc(r, 0, 6, bold=True)
        elif k == "b":
            b.bullet(v)
    t.blank()

    # =============== 9. ĐÒN BẨY ================================================
    b.sec("9 · ĐÒN BẨY U1–U4 (+U5 đo lường), C1–C4, ARPPU PHẲNG VÀ ARPPU-DỰ PHÒNG — cơ chế · bằng chứng · việc làm · owner · KPI · cờ")
    b.para("Mỗi đòn bẩy có KPI chính K1 (+ K2/K3 phụ), mỗi KPI đúng một owner; bằng chứng mang mã E… (ví dụ U1-E2) và đường dẫn nguồn ở Phụ lục cuối tab. Việc làm hiện chỉ T1/2027 (đủ T1–T6 ở tab Action Plan H1, khối 'Chi tiết việc theo đòn bẩy'). "
           "Mỗi việc đúng một handle theo config/team-roster.md: TrangDMT (Social), HuongLNQ (UA); Monet, IAM, Product chưa có người trong roster nên LuongTD giữ tạm làm owner, vai trò cần có ghi ở dòng dưới (Leader quyết người thật, QĐ10). "
           "Phân chia KPI để mỗi chỉ số một owner: user đúng tệp tổng và mua/thấy paywall US iOS do LuongTD; CTR TikTok US và rời trước giây 3 (nội dung creative) do TrangDMT; HuongLNQ giữ CPI và User Ads. Mọi việc chạm chữ/ảnh store, giá, offer là ĐỀ XUẤT cho owner + Leader duyệt riêng.", "note")
    t.add(["Mã", "Tên · owner", "Cơ chế", "Bằng chứng (mã · tầng)", "Việc làm T1/2027", "KPI (mốc → mục tiêu T1…T6)", "Cờ · phụ thuộc"], "header", height=30)
    all_levers = [("USER (70%)", l) for l in D.lu["dong_bay"]] + [("CR (30%) / ARPPU", l) for l in D.lc["dong_bay"] if l["id"] != "CONG-3101"]
    for grp, l in all_levers:
        flags = "Cờ:\n" + "\n".join("• " + f for f in l["flags"])
        dep = "Phụ thuộc: " + "; ".join(l["phu_thuoc"])
        r = t.add([l["id"], lever_name(l) + "\n[" + grp + "]\nOwner: " + owner_text(l), l["mechanism"], evid_short(l, 4, 150),
                   l["actions"]["T1"], kpi_text(l), flags + "\n" + dep], "tbody")
        t.fmt_rc(r, 0, 0, bold=True)
    t.blank()

    # =============== 10. CỔNG KIỂM ==============================================
    b.sec("10 · CỔNG KIỂM 31/01/2027 — user đúng tệp tăng mà đơn mới không tăng thì chuyển trọng số sang CR + ARPPU")
    gate = [l for l in D.lc["dong_bay"] if l["id"] == "CONG-3101"][0]
    b.para(gate["mechanism"].split(" Luật chọn")[0], "body")
    b.sub("Máy tính cổng (ô vàng: nhập số T11–T12 khi có; ô kết quả tự ra nhánh)")
    t.add(["", "Mục", "Giá trị", "", "", "Cách tính", ""], "header", height=22, merge=[(5, 6)])

    def grow(name, val, how, key=None, input_=False, pat="0.0"):
        r = t.add(["", name, val, None, None, how, None], "tbody", merge=[(5, 6)], key=key)
        t.numfmt("C%d:C%d" % (r, r), pat)
        t.fmt("C%d:C%d" % (r, r), halign="RIGHT", bg=(PAL["input"] if input_ else PAL["plan"]))
        return r

    grow("T10 (mốc): user đúng tệp/ngày", "=%sI[[r:tep]]/%sI[[r:days1]]" % (SN, SN), "5.950 ÷ 31 ngày (GA4 first_open, US+GB+CA+AU, iOS).", "g_tep10")
    grow("T10 (mốc): đơn mới/ngày ĐÚNG TỆP (dùng để ra nhánh)", "=227/31", "227 đơn mới không phải gia hạn ÷ 31 ngày: ASC sales T10 theo Country Code × Device, US 179 + GB 21 + CA 18 + AU 9 (iPad 208, iPhone 19).", "g_dt10")
    grow("T10 (mốc): đơn mới/ngày toàn app (chỉ để đối chiếu)", "=%sI[[r:don_moi_ngay]]" % SN, "395 ÷ 31 ngày (ASC + Play, mọi nước). Chỉ hiện, không dùng để ra nhánh.", "g_all10")
    grow("T11–T12: user đúng tệp/ngày bình quân (NHẬP)", None, "Kéo GA4 user mới theo nước × nền tảng cho T11 trước 28/12/2026 (GA4 xoá bảng sau 60 ngày) và T12 sau 04/01/2027.", "g_tep_in", True, "#,##0.0")
    grow("T11–T12: đơn mới/ngày ĐÚNG TỆP bình quân (NHẬP)", None, "Tính từ ASC sales T11–T12 theo Country Code (US, GB, CA, AU) × Device, đơn không phải gia hạn (Subscription khác Renewal), cùng cách T10; Play không tính vì cổng chỉ đọc iOS.", "g_dt_in", True, "#,##0.0")
    grow("T11–T12: đơn mới/ngày toàn app (NHẬP, chỉ để đối chiếu)", None, "ASC + Play, mọi nước, cùng cách T10 trọn tháng. Không bắt buộc.", "g_all_in", True, "#,##0.0")
    grow("Ngưỡng U tối thiểu (đề xuất)", 1.15, "U ≥ 1,15 mới đọc được R (đề xuất T4, Leader chỉnh). Ngưỡng này cũng bảo đảm mẫu số của R (U − 1) ≥ 0,15.", "g_umin", True, "0.00")
    grow("Ngưỡng R thấp (đề xuất)", 0.5, "R < 0,5: đơn tăng chưa tới một nửa mức tăng của user (kể cả đứng yên hoặc giảm).", "g_rlo", True, "0.00")
    grow("Ngưỡng R cao (đề xuất)", 0.8, "R ≥ 0,8: đơn tăng gần bằng mức tăng của user.", "g_rhi", True, "0.00")
    grow("U = user đúng tệp/ngày T11–T12 ÷ T10", '=IF(C[[r:g_tep_in]]="","",C[[r:g_tep_in]]/C[[r:g_tep10]])', "Ô trống cho tới khi nhập số.", "g_u", False, "0.00")
    grow("O = đơn mới/ngày ĐÚNG TỆP T11–T12 ÷ T10", '=IF(C[[r:g_dt_in]]="","",C[[r:g_dt_in]]/C[[r:g_dt10]])', "Ô trống cho tới khi nhập số. Cùng phạm vi với U (US+GB+CA+AU, iOS).", "g_o", False, "0.00")
    grow("O toàn app = đơn mới/ngày toàn app T11–T12 ÷ T10 (chỉ để đối chiếu)", '=IF(OR(C[[r:g_all_in]]="",C[[r:g_all10]]=""),"",C[[r:g_all_in]]/C[[r:g_all10]])', "Không dùng để ra nhánh: Android hoặc nước khác tăng theo Black Friday làm O toàn app tăng dù user đúng tệp đứng yên.", "g_o_all", False, "0.00")
    grow("R = (O − 1) ÷ (U − 1)", '=IF(OR(C[[r:g_u]]="",C[[r:g_o]]=""),"",IF(C[[r:g_u]]<=1,"",ROUND((C[[r:g_o]]-1)/(C[[r:g_u]]-1),4)))',
         "R = phần đơn mới đi theo user so với mốc T10. R = 1: đơn tăng cùng tỉ lệ với user; R = 0: đơn đứng yên; R < 0: đơn giảm. Làm tròn 4 số lẻ để ngưỡng 0,5 và 0,8 không lệch do số lẻ. Mùa vụ: T11–T12 có Black Friday và Holiday nên O tăng theo mùa; R là tín hiệu để đọc, không phải án.", "g_r", False, "0.00")
    res = ('=IF(C[[r:g_u]]="","Chưa nhập số T11–T12",IF(C[[r:g_u]]<C[[r:g_umin]],"D: user đúng tệp chưa tăng đủ, chưa kết luận được về trọng số; sửa đòn bẩy USER (U1–U4)",'
           'IF(C[[r:g_r]]="","Đã nhập user đúng tệp, chưa nhập đơn mới/ngày đúng tệp T11–T12",'
           'IF(C[[r:g_r]]<C[[r:g_rlo]],"A: user lên mà đơn không theo; chuyển trọng số sang CR + ARPPU, không mở rộng booking/UA",'
           'IF(C[[r:g_r]]>=C[[r:g_rhi]],"B: đơn theo user; giữ 70/30 và mở rộng U1 (creator/booking) và U4 (paid) như plan","C: vùng xám; giữ 70/30, không tăng ngân sách, đọc lại cuối 02/2027")))))')
    r = t.add(["", "KẾT QUẢ CỔNG", res, None, None, "Chốt ngày 31/01/2027 (Chủ nhật); đọc số thứ Sáu 29/01.", None], "tbody", merge=[(2, 4), (5, 6)], key="g_res")
    t.fmt_rc(r, 1, 1, bold=True)
    t.fmt_rc(r, 2, 4, bold=True, bg=PAL["header_bg"])
    t.blank()
    b.sub("Bốn nhánh của cổng")
    t.add(["Nhánh", "Điều kiện", "Ý nghĩa và hành động", "", "", "Việc kéo theo", ""], "header", height=22, merge=[(2, 4), (5, 6)])
    branches = [
        ("A", "U ≥ 1,15 và R < 0,5", "User lên mà đơn không theo (đơn tăng chưa tới một nửa mức tăng của user, kể cả đứng yên hoặc giảm). Chuyển trọng số sang CR + ARPPU (khởi điểm đề xuất 40/40/20; nhánh A: Leader duyệt bộ trọng số mới; bước tính lại T2–T6 cần bổ sung trọng số ARPPU vào bước tính KPI và Bảng 0 (xấp xỉ: wU = 50% kèm hệ số ARPPU ≈ 1,10)). Không mở rộng booking/UA.", "Phần ARPPU: xét dòng ARPPU-DỰ PHÒNG (QĐ18), Leader duyệt riêng từng hạng mục; không đổi giá/gói/offer trong plan này."),
        ("B", "U ≥ 1,15 và R ≥ 0,8", "Đơn đúng tệp theo user (đơn tăng gần bằng mức tăng của user). Giữ 70/30 và được mở rộng U1 (creator/booking) và U4 (paid) như plan.", "Mở rộng theo luật user/video ≥ 38 và trần CPI."),
        ("C", "U ≥ 1,15 và 0,5 ≤ R < 0,8", "Vùng xám. Giữ 70/30, không tăng ngân sách, đọc lại cuối 02/2027 cùng số T1.", "Đọc lại cùng cách tính U, O, R."),
        ("D", "U < 1,15", "User đúng tệp chưa tăng, cổng không kết luận được về trọng số. Việc cần sửa là đòn bẩy USER (U1–U4), không phải trọng số.", "Rà U1–U5; kiểm U5 (gán nguồn) có xong không."),
    ]
    for a, c, d, e in branches:
        r = t.add([a, c, d, None, None, e, None], "tbody", merge=[(2, 4), (5, 6)])
        t.fmt_rc(r, 0, 0, bold=True, halign="CENTER")
    b.sub("Lịch chuẩn bị và đọc cổng")
    t.add(["", "Ngày", "Việc", "", "", "Nguồn", ""], "header", height=22, merge=[(2, 4), (5, 6)])
    seen = set()
    rows_cal = []
    for x_ in D.lc["cong_kiem"]:
        rows_cal.append((x_["ngay"], x_["viec"], "Audited/plan_h1_2027/plan/levers_cr.json (mục cong_kiem)"))
        seen.add(x_["ngay"][:5])
    for x_ in D.lu["cong_kiem"]:
        if x_["ngay"][:5] not in seen and not x_["ngay"].startswith("04–08/01"):
            rows_cal.append((x_["ngay"], x_["viec"], "Audited/plan_h1_2027/plan/levers_user.json (mục cong_kiem)"))
    for a, c, d in rows_cal:
        r = t.add(["", a, c, None, None, d, None], "tbody", merge=[(2, 4), (5, 6)])
    b.sub("Bằng chứng và cờ của cổng")
    for e in gate["evidence"]:
        b.bullet("[%s · %s] %s  (nguồn: %s)" % (e["id"], tier_short(e["tier"]), e["claim"], e["source"]))
    for f in gate["flags"]:
        b.bullet("Cờ: " + f)
    t.blank()

    # =============== 11. DATA GAP & QUYẾT ĐỊNH =================================
    b.sec("11 · VIỆC PHỤ THUỘC, DATA GAP VÀ QUYẾT ĐỊNH CỦA LEADER")
    b.sub("Việc phụ thuộc Product/Leader (ngoài phạm vi, ghi để không hứa quá)")
    for k, v in D.md_items(D.md_section("5.4")):
        if k == "t":
            hdr, rows = v
            b.tbl(hdr, rows, [(0, 0), (1, 2), (3, 4), (5, 6)])
    b.sub("Data Gap thật (đã tìm trong Raw Data/**, báo cáo nền và skill liên quan)")
    gaps = [("USER", g) for g in D.lu["data_gap"]] + [("CR", g) for g in D.lc["data_gap"]]
    for i, (a, g) in enumerate(gaps, start=1):
        r = t.add(["G%d" % i, a, g], "tbody", merge=[(2, 6)])
        t.fmt_rc(r, 0, 0, bold=True)
    b.sub("Quyết định của Leader (một bộ mã QĐ1–QĐ%d dùng chung cho tab này và báo cáo)" % len(dec))
    t.add(["Mã", "Nhóm", "Quyết định"], "header", height=22, merge=[(2, 6)])
    for dd in dec:
        r = t.add([dd["code"], dd["grp"], dd["text"]], "tbody", merge=[(2, 6)])
        t.fmt_rc(r, 0, 0, bold=True)
    b.sub("Lưu ý chung")
    for s in D.lu["luu_y_chung"][:1] + D.lu["luu_y_chung"][2:5] + D.lc["luu_y_chung"][:4] + D.lc["luu_y_chung"][5:9]:
        b.bullet(s)
    t.blank()

    # =============== 12. NGUỒN ==================================================
    b.sec("12 · NGUỒN — đường dẫn và mức tin (đường dẫn tính từ products/AA/ nếu không nói khác)")
    t.add(["Mã", "Nguồn", "", "Dùng cho", "", "Mức tin", ""], "header", height=22, merge=[(1, 2), (3, 4), (5, 6)])
    src_rows = [
        ("PA-A/B/C", "Audited/plan_h1_2027/message/candidate_1.md · candidate_2.md · candidate_3.md", "Ba phương án thông điệp (A một trang trọn vẹn · B calm giữ lời · C tô thật bằng tay); một số số liệu trong ba file đã được sửa ở bảng 'Số liệu dễ đọc nhầm' (phần 6): dùng số trong bảng đó", "T4 (tổng hợp của tài liệu)"),
        ("AI", "Audited/plan_h1_2027/research/audience_insight.md", "Đối tượng, insight, VOC, hành vi mua", "T1/T2 (số), T3 (Reddit, review)"),
        ("CP", "Audited/plan_h1_2027/research/competitors.md", "Bức tranh cạnh tranh, bảng sơ bộ đối thủ, khoảng trắng (ảnh chụp 04–17/10/2026)", "T1/T2 (đánh giá, hạng công khai), T4 (điểm 16 yếu tố)"),
        ("RT", "Audited/plan_h1_2027/research/rtb_positioning.md", "RTB từ roadmap, kiểm kho tranh (CAT), điều kiện Product", "T1 (catalog, GA4), T3 (roadmap)"),
        ("NS", "Audited/plan_h1_2027/numbers_summary.json · kpi_h1_2027.csv · feasibility.csv · evidence_weights.csv · baseline_2026.csv", "Mọi số ở tab Plan số H1/2027", "T1 (mốc), T2 (phân rã, co giãn), T4 (kế hoạch)"),
        ("ONB", "Reports/Research/all/2026/10/all_research_inapp_20261002_onboarding-segment-why-buy_2026-05_2026-09.md", "Ba khoảnh khắc mua, phản hồi in-app (M7-F9, M16-F1)", "T2; phản hồi in-app T3"),
        ("MP7", "Reports/Business/all/2026/09/all_business_all_20260926_market-priority-7-markets_2025-09_2026-08.md", "Thị trường ưu tiên, iPhone/iPad quảng cáo, CPI trần", "T2/T3"),
        ("EVD", "product-info/aso-showcase/evidence/01_bang-chung-tinh-nang.md", "Bảng màu, hoàn tác, bộ sưu tập artist (GA4 bản 2.1.7, 14–20/10/2026, mẫu 4.035 người)", "T1"),
        ("ART", "product-info/aso-showcase/evidence/03_checklist-quyen-su-dung-artist.md", "Quyền dùng tranh/artist", "T1"),
        ("AST", "Finalized/aso/_briefs/ios-metadata_en-GB_2026-09-25.md", "Mô tả store tự khai (Apple Pencil support)", "T1 (lời tự khai)"),
        ("UA10", "Reports/UA/all/2026/11/all_ua_all_20261102_monthly-report-paid-ads-user-quality_2026-10.md", "Re/User T10, CPI, CTR, D1, mua/thấy paywall; mục tiêu P1", "T1/T2"),
        ("CR26", "Reports/UA/all/2026/10/all_ua_all_20261026_creative-performance-3-platform_2026-10-17_2026-10-23.md", "Hiệu quả creative 3 network (báo cáo tự ghi chưa có lượt kiểm độc lập: dùng làm hướng, không làm căn cứ chi tiền)", "T2, mẫu nhỏ"),
        ("BV", "knowledge-base/brand/brand-voice.md · knowledge-base/strategy/positioning-global.md", "Giọng thương hiệu, định vị v1, luật cấm", "T1 (luật), T3"),
        ("GA", "Raw Data/GA4/adhoc/ga4_all_markets_newuser_d0_funnel_retention_AA_2026-09-17_2026-10-21.csv (23.160 user mới) · ga4_fo_country_daily_AA_2026-09-03_2026-10-31.csv", "Hành vi ngày 0, user mới theo nước × nền tảng", "T1"),
        ("GAP", "Raw Data/GA4/adhoc/ga4_event_param_values_AA_2026-09-01_2026-09-30.csv", "Lượt dùng công cụ tô", "T1"),
        ("CAT", "Raw Data/AdminDB/AA_picture_catalog_20261002.csv", "Kho tranh: 1.464 dòng, 1.426 chưa xoá, 33 bộ", "T1"),
        ("LU/LC", "Audited/plan_h1_2027/plan/levers_user.json · levers_cr.json", "Đòn bẩy U1–U5, C1–C4, ARPPU-PHANG, cổng 31/01", "T2/T4 (mỗi bằng chứng có tầng riêng)"),
        ("CAL", "Audited/plan_h1_2027/plan/calendar.json · calendar_sources.md", "Lịch sự kiện, mốc roadmap, kế hoạch theo kênh (24 ngày đã kiểm nguồn)", "T1/T3 (xem tab Action Plan H1, bảng ngày đã kiểm)"),
        ("EVC", "Audited/research/gtm_us_coloring_20261017/seasonal/events_calendar.csv", "Sự kiện theo ngày của đối thủ 2026", "T1"),
        ("Q4", "Google Sheet Artasy - Plan Q4 (10O_b3GFU3CrbavyQqKfM05CmYGmGQoC-zTJbw7Z0xIk): tab Plan số, IMC Plan, Action Plan (chỉ đọc)", "Kế hoạch Q4 (T10–T12), Big Idea Holiday Edition", "T3 (lời Leader)"),
        ("KPI27", "File 05-Plan-So-2027.xlsx, tab Artasy (KPI dự kiến 2027)", "Re, Số đơn, User, CPI dự kiến T1–T6/2027", "T3 (lời Leader, dự kiến)"),
        ("RM27", "File 04-Artasy-product-roadmap-2027.xlsx", "Roadmap Product 2027 (artist, Apple update, trải nghiệm vẽ, Monetization)", "T3 (lời Leader; chưa mở lại bản gốc)"),
        ("GT", "Raw Data/Social Data/google_trends/gt_interest_over_time.csv (gốc repo)", "Mùa vụ nhóm coloring ở US, 2022–2025", "T3 (quan tâm tìm kiếm, không phải nhu cầu mua)"),
        ("KB-RN", "knowledge-base/insights/subscription-renewal-cancel.md · knowledge-base/actions/all/pricing.md", "Gia hạn gói năm, gói tuần ẩn 24/07/2026", "T1/T2"),
    ]
    for a, c, d, e in src_rows:
        r = t.add([a, c, None, d, None, e, None], "tbody", merge=[(1, 2), (3, 4), (5, 6)])
        t.fmt_rc(r, 0, 0, bold=True)
    t.blank()

    # =============== PHỤ LỤC: bằng chứng chi tiết (gập được) ====================
    b.sec("PHỤ LỤC · BẰNG CHỨNG ĐẦY ĐỦ THEO ĐÒN BẨY — bấm dấu + bên trái để mở")
    first = t.n + 1
    t.add(["Mã", "Tầng", "Điều ghi nhận", "", "", "Nguồn", ""], "header", height=22, merge=[(2, 4), (5, 6)])
    for l in list(D.lu["dong_bay"]) + list(D.lc["dong_bay"]):
        r = t.add([l["id"], lever_name(l)], "subsection", merge=[(1, 6)])
        for e in l["evidence"]:
            rr = t.add([e["id"], e["tier"], e["claim"], None, None, e["source"], None], "tbody", merge=[(2, 4), (5, 6)])
    last = t.n
    t.group(first, last, True)
    return t
