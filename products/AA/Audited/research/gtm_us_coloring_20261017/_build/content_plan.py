# -*- coding: utf-8 -*-
"""Chấm phương pháp, lộ trình, cổng, thẻ phương án, trần chi, lịch mốc, pháp lý."""
import model as M


def vi(n):
    """Số nguyên kiểu Việt: dấu chấm ngăn nghìn."""
    return f"{int(round(n)):,}".replace(",", ".")


def vd(x, d=1):
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ------------------------------------------------------------------ LUẬT CHẤM (khai trước khi chấm)
CRIT = [
    ("E", "Bằng chứng hiệu quả ở Mỹ trong category",
     "2 = ≥2 app duy trì ≥6 tháng một việc tốn chi phí thật (tiền, quà, công creator), hoặc có thử nghiệm đối chứng đo trực tiếp; 1 = một app, chỉ T3, hoặc phổ biến nhưng chi phí biên ≈0 (phổ biến không chứng minh hiệu quả); 0 = không thấy app nào làm, hoặc bằng chứng trái chiều"),
    ("P", "Đường hoàn vốn / đóng góp doanh thu",
     "2 = benchmark hoặc đo trực tiếp cho thấy hoàn vốn ở trung vị; 1 = chỉ hoàn vốn nếu top quartile, hoặc tác động chưa biết (kể cả khi không mua media: không thưởng điểm P cho “không tốn tiền”); 0 = lỗ ở trung vị theo benchmark"),
    ("C", "Chi phí tiền mặt để học (trường hợp cơ sở)",
     "2 = ≤5.000 USD; 1 = 5.000–25.000 hoặc chưa biết (đánh dấu ?); 0 = >25.000. Công sức nội bộ không nằm trong điểm này (xem cột Công sức ở mục 6.4)"),
    ("T", "Tốc độ ra tín hiệu và độ đọc được",
     "2 = ≤4 tuần có gán nguồn trực tiếp (mã/link/App Analytics); 1 = 4–8 tuần, hoặc chỉ proxy, hoặc cần nhóm đối chứng; 0 = >8 tuần hoặc không đo được"),
    ("S", "Phù hợp và an toàn (định vị, brand safety, pháp lý Mỹ)",
     "Lấy đúng cột màu ở mục 5 và mục 8: Xanh = 2, Vàng = 1, Đỏ = 0; “chưa đánh giá” = 1 (đánh dấu ?)"),
    ("D", "Thời điểm (kịp cửa sổ 20/12–11/01)", "2 = kịp trọn; 1 = một phần; 0 = không kịp"),
    ("R", "Đảo ngược và độ phụ thuộc nền tảng",
     "2 = đảo ngược được và chạy được trên ≥2 nền tảng; 1 = phụ thuộc một nền tảng hoặc đảo ngược một phần; 0 = một chiều"),
]
RULE_TEXT = ("Cổng: E ≥ 1 và S ≥ 1 mới được xếp đợt; không qua cổng = Chờ số. **Đợt 1** = không mua media (chi sản xuất ≤ 3.000 USD) và tổng ≥ 9; **Đợt 2** = tổng ≥ 8 (có trần tiền mặt); tổng < 8 = Không ưu tiên. "
             "Phương pháp có P = 0 chỉ được ở “Đợt 2 (chỉ học)”: chạy để đo, không scale. Ẩn số (NOT FOUND) được chấm 1 và đánh dấu “?”. "
             "Cột Tác động (T4) không cộng vào tổng; dùng để xếp thứ tự trong cùng đợt. Cột “Xếp nếu −1/+1” cho biết đợt có đổi khi tổng lệch 1 điểm.")
T1_MIN, T2_MIN = 9, 8
CASH_NONE = "Không media"
CASH_CAP = "Có trần"

LEGAL_COLOR = {   # mã -> (nhãn màu, điểm S)
    "A": ("Xanh", 2), "G": ("Vàng", 1), "H": ("Vàng", 1), "N": ("Xanh", 2), "E": ("Vàng", 1), "B": ("Xanh", 2),
    "C": ("Vàng", 1), "M": ("Vàng", 1), "F1": ("Vàng", 1), "I": ("Vàng", 1), "J": ("Xanh", 2), "F2": ("Vàng", 1),
    "O": ("Xanh", 2), "D": ("Vàng (nhiều điều kiện nhất)", 1), "K": ("Vàng", 1), "L": ("Chưa đánh giá", 1),
}

# [mã, tên, tiền mặt đợt đầu, E, P, C, T, S, D, R, căn cứ, tác động (T4), ẩn số]
METHODS = [
    ["A", "Store-led: trang iPad, thử nghiệm trang (PPO), CPP, đề cử featuring, ASO", CASH_NONE, 1, 1, 2, 1, 2, 2, 1,
     "12/16 app dùng thẻ sự kiện (phổ biến, chi phí biên ≈0, chưa có đối chứng); Lake có huy hiệu Editors’ Choice và Pigment có Editors’ Notes (không điều khiển được); Apple nêu CPP tăng CR trung bình 2,5 điểm % (số Apple tự báo, T1); PPO chỉ có case vendor; đề cử featuring cần ≥2–3 tuần và Apple không công bố xác suất. Infinity (#16) và Colora (#21) vào top 25 doanh thu iPad Lifestyle mà không thấy thẻ (Colora không có bản lưu Wayback): phản ví dụ chưa kiểm.",
     "Lớn", "P"],
    ["G", "Mùa vụ và sự kiện in-app (lịch 20/12–11/01)", CASH_NONE, 1, 1, 2, 1, 1, 2, 1,
     "Đỉnh tìm kiếm “coloring app” 20–31/12 (1,33–1,76× tháng 10 trong 5 năm); tuần Black Friday +0,3% doanh thu thuê bao, đầu tháng 1 +26% cho cả thị trường (app trung vị +5,8%); <4% app giảm giá mỗi tuần; Happy Color Advent 25 quà; thẻ ≤31 ngày, quảng bá trước ≤14 ngày (T1). Nhịp thẻ không đi cùng hạng: Pigment (#1) ≈1,0 thẻ/tháng, Lake 3,5, Colorfy 2,1; Zen Color 2,2 và Paint by Number 2,6 không có hạng doanh thu.",
     "Vừa", "P"],
    ["H", "Cộng đồng và thử thách hằng tháng (gộp vào lịch sự kiện P1)", CASH_NONE, 1, 1, 2, 1, 1, 1, 2,
     "Pigment có thử thách hằng tháng; Colora có thử thách tháng; Zen Color thử thách ≈2 tuần; #happycolor là hashtag riêng lớn nhất; bài quảng bá của dev indie trên Reddit trung vị 3 điểm, Hacker News 2–6 điểm. Thử thách tháng nằm trong lịch sự kiện P1; seeding Reddit/Discord không làm.",
     "Nhỏ", "P"],
    ["N", "Tài khoản chính hãng / creator-founder (đăng lại nội dung creator)", CASH_NONE, 1, 1, 2, 0, 2, 1, 2,
     "Colora: IG 69 nghìn + TikTok 32 nghìn của người sáng lập; Happy Color IG 268 nghìn (≈7,4 bài/tuần); nhưng hai app đầu bảng dùng tài khoản chính hãng nhỏ (Lake IG 21,4 nghìn, TikTok 1,6 nghìn; Pigment IG 42 nghìn, TikTok 740). Không gán được lượt cài cho tài khoản.",
     "Nhỏ", "P"],
    ["E", "Creator/UGC có mã (seed miễn phí → trả phí nano/micro)", CASH_CAP, 2, 1, 2, 2, 1, 2, 2,
     "Lake mã <TÊN>25 (nhiều creator 2025–2026; 2 video creator lớn mang cờ quảng cáo nền tảng); Pigment @happydownloads 10,8 triệu lượt xem + mã HAPPY15 (27/12/2024) và 3 video 1,6–3,3 triệu lượt xem năm 2025; Color Pop 5 creator cờ quảng cáo (26/08–02/10/2026); phí nano $134, micro $150, mid $417 (T3); chi phí/lượt cài NOT FOUND; nguồn đếm lượt cài theo creator chưa nối.",
     "Lớn", "P"],
    ["B", "Apple Search Ads ý định cao", CASH_CAP, 1, 0, 2, 2, 2, 2, 1,
     "CR 65,8–66,2% (hai nguồn), CPT trung bình $2,25, CPA $3,76 (SplitMetrics 2025, 15 category, bị Sports/Finance kéo lên); CPI ≈ CPT ÷ CR = $1,8–4,6 (T4); số theo category Mỹ NOT FOUND; chi tiêu Apple Search Ads của đối thủ không quan sát được.",
     "Vừa", "E (chi tiêu đối thủ không quan sát được)"],
    ["C", "Quảng cáo creative-led (Meta/TikTok) — chỉ để học", CASH_CAP, 2, 0, 2, 2, 1, 2, 2,
     "Oakever ≈1.600 (Zen Color) + ≈3.700 (Paint by Number) kết quả Meta; Color Pop ≈280 (xoay theo tuần); Happy Color 23 quảng cáo dẫn Google Play; Pigment 4 quảng cáo (2 bản sống 192–260 ngày): quảng cáo chạy liên tục ở quy mô lớn cho thấy các app này thấy lời, nhưng kinh tế đơn vị của họ (xu, quảng cáo trong app, giá cao) không quan sát được. CPI tham chiếu $1,50–4,60 so với doanh thu ròng/lượt cài $0,47–1,33 (T3/T4). Pinterest chỉ có một dòng CPI.",
     "Lớn", "—"],
    ["M", "Google App campaigns và ad network (AppLovin, Unity) — điểm tạm", CASH_CAP, 1, 1, 2, 1, 1, 2, 2,
     "Google Ads Transparency (cấp nhà phát hành, không tách được app tô màu): MWM ≈300–400, Easybrain ≈200–300, X-FLOW ≈200–300, Wildlife ≈100–200; 23/23 quảng cáo Meta của Happy Color dẫn Google Play; ad network không có thư viện công khai; CPI NOT FOUND.",
     "Lớn", "P, T"],
    ["F1", "Gói tranh cộng tác hoạ sĩ/creator (chia doanh thu)", CASH_CAP, 1, 1, 2, 1, 1, 1, 1,
     "Lake chia doanh thu hoạ sĩ; Colora bán gói $5,99; “bobbie goods coloring book” Breakout (Trends; nền thương hiệu sách in); 13 thread Reddit cozy + 11 thread nhập trang riêng; điều khoản NOT FOUND.",
     "Vừa", "P, T"],
    ["I", "Đối tác hệ sinh thái iPad và liền kề", CASH_CAP, 1, 1, 1, 1, 1, 1, 2,
     "Không có số công khai; Colora làm bảng màu cho Ohuhu (marker), một app; creator planner/iPad 150–740 nghìn follower là ứng viên.",
     "Nhỏ", "P, C, T"],
    ["J", "PR/earned trả phí, listicle", CASH_CAP, 1, 1, 1, 0, 2, 1, 1,
     "Listicle do site nhỏ và trang tự xếp mình đầu; một site bán vị trí từ ≈$59/tháng (T3); PR retainer $3,5–10 nghìn/tháng (Thấp). Apple story (earned giá trị nhất) đã nằm ở A.",
     "Nhỏ", "P, C"],
    ["F2", "IP bản quyền lớn (Disney, Peanuts…)", CASH_CAP, 1, 1, 1, 0, 1, 0, 0,
     "Happy Color (Disney, Lucasfilm), Pixite (Marvel, Smurfs, Peanuts T3); royalty và mức bảo đảm tối thiểu NOT FOUND (chi phí chấm 1 vì chưa biết, thực tế cần luật sư và vốn lớn).",
     "Lớn", "P, C"],
    ["O", "Tăng trưởng do sản phẩm (chia sẻ, đa người chơi, gói tranh, xu)", CASH_CAP, 1, 1, 1, 0, 2, 0, 1,
     "Color Goods tài khoản + chia sẻ (v2.0, 24/12/2025); Cozy Home “Color Together” (24/10–23/11/2026); Colora tô theo số (v1.0.12, 31/08/2026); Color Pop xu + Marketplace (15/06/2026): đa số chưa đủ 6 tháng, tác động chưa biết; cần công kỹ thuật >8 tuần, không kịp 20/12.",
     "Vừa", "P, C"],
    ["D", "Web-to-app (funnel web + thanh toán web)", CASH_CAP, 0, 1, 1, 1, 1, 1, 1,
     "RevenueCat Dipsea: CR 18,1% so với 27,0%, doanh thu ròng ≈94/77 cent mỗi $1 IAP (phí 30%/15%); Adapty 3 app trái chiều (CR −26% đến +55%); app tô màu gửi thẳng về store; Apple đề xuất thu 15%/10%/5% trên link-out (hồ sơ 13/08/2026, chưa duyệt).",
     "Vừa", "P, C"],
    ["K", "Giới thiệu/quà tặng", CASH_CAP, 0, 1, 1, 1, 1, 1, 2,
     "Không thấy app tô màu nào chạy chương trình giới thiệu/quà tặng công khai; Finch: 9/12 người nêu nguồn là bạn bè (khám phá truyền miệng, không phải chương trình); benchmark referral mỏng; luật giveaway, CAN-SPAM, TCPA.",
     "Nhỏ", "P, C"],
    ["L", "B2B2C (thư viện, người cao tuổi, wellness doanh nghiệp)", CASH_CAP, 0, 1, 1, 0, 1, 0, 1,
     "Không có bằng chứng trong category; COPPA/FERPA chưa kiểm.",
     "Nhỏ", "P, C, S"],
]
for _m in METHODS:   # S phải khớp cột màu pháp lý
    assert _m[7] == LEGAL_COLOR[_m[0]][1], (_m[0], _m[7], LEGAL_COLOR[_m[0]])

UNSCORED = [
    ["Q", "Cross-promo danh mục (Pixite, Oakever, Easybrain)", "Chưa chấm: phụ thuộc danh mục ứng dụng nội bộ của nhà phát hành (ngoài phạm vi)."],
    ["R", "Pinterest (organic + paid)", "Chưa chấm: chỉ có một dòng CPI tham chiếu ($2,20–4,00; RocketShip, Thấp) và tài khoản chính hãng nhỏ (Pigment 4.326, Happy Color 1.397, Lake 68 follower); không thấy app tô màu nào chạy Pinterest paid."],
    ["S", "Whitelisting / Spark Ads / partnership ads với creator", "Chưa chấm riêng: nằm giữa C và E; đo bằng cùng chỉ báo của P2 và P5."],
]


def gate_ok(m):
    return m[3] >= 1 and m[7] >= 1


def tier_for(m, total):
    """Đợt theo tổng điểm (đã biết cổng)."""
    if not gate_ok(m):
        return "Chờ số"
    if m[2] == CASH_NONE and total >= T1_MIN:
        return "Đợt 1"
    if total >= T2_MIN:
        return "Đợt 2 (chỉ học)" if m[4] == 0 else "Đợt 2"
    return "Không ưu tiên"


def tier_of(m):
    total = sum(m[3:10])
    return total, tier_for(m, total)


def sensitivity(m):
    total = sum(m[3:10])
    return tier_for(m, total - 1), tier_for(m, total + 1)


# ------------------------------------------------------------------ LỘ TRÌNH, CỔNG, LỰA CHỌN CẤP TRÊN
ROADMAP_HDR = ["Đợt", "Phương án", "Mốc"]
ROADMAP = [
    ["Đợt 0 (đến 25/10; không chi media)",
     "Export Sensor Tower G1/G2 hoặc xác nhận chạy không có; Leader quyết dùng số đo nội bộ hay không; chốt giữ/bỏ nguồn RocketShip/Admiral; brand-auditor và quy tắc chữ cho 5 lời hứa; luật sư rà soát G9 (creator, giveaway, web)",
     "Điều kiện cho cổng Đợt 2"],
    ["Đợt 1 (26/10–30/11; không mua media, sản xuất ≤ 3.000 USD; đảo ngược được)",
     "P1 Kệ iPad + thử nghiệm trang + lịch thẻ/thử thách (A, G, H); P2 phần seed miễn phí + kênh chính hãng (E, N)",
     "Bắt đầu ngay; đề cử featuring nộp trước 30/11; thẻ sự kiện đặt lịch từ 26/10"],
    ["Đợt 2 (từ 01/12, chỉ khi cổng mở; có trần)",
     "P2 trả phí có cổng; P4 Apple Search Ads (chỉ học); P5 học creative (chỉ học); I thử nhỏ qua P2; M Google App campaigns/ad network (điểm tạm, chỉ khi có số CPI); P3 gói tranh cộng tác (01/2027)",
     "P2/P4/P5 mở từ 01/12 để phủ 20/12–11/01; quyết định scale đọc lại ở Q1/2027"],
    ["Chờ số", "D Web-to-app; K Giới thiệu/quà tặng; L B2B2C; Q Cross-promo và R Pinterest (chưa chấm)", "Xem điều kiện mở ở 6.5"],
    ["Không ưu tiên", "F2 IP bản quyền lớn; J PR trả phí, listicle; O Tăng trưởng do sản phẩm (không kịp 10 tuần)", "—"],
]

GATES_HDR = ["#", "Điều kiện mở Đợt 2 (đọc được tại 01/12)", "Đọc ở đâu", "Nếu không đạt"]
GATES = [
    ["1", "Thông tin: export G1/G2 đã có, hoặc Leader ghi rõ chạy Đợt 2 khi chưa có", "Sensor Tower (export tay)", "Hoãn P4/P5 tới Q1/2027; chỉ chạy P2 trả phí ở mức thấp"],
    ["2", "Lời hứa: ≥2 lời hứa đã qua brand-auditor và quy tắc chữ của sản phẩm", "Kết quả duyệt", "Chỉ dùng creative không chứa lời hứa chưa duyệt"],
    ["3", "Chỉ báo Đợt 1: lượt tải tuần có thẻ ≥ +10% so với trung bình hai tuần không thẻ liền kề (đối chứng nội), hoặc ≥8/25 seed đã đăng bài kèm mã", "App Analytics (sự kiện, nguồn); mã/link", "Giữ Đợt 1, không thêm tiền mặt"],
    ["4", "Kinh tế: có số đo cài→dùng thử D1 hoặc cài→trả D7 từ nguồn nội bộ/export; nếu không, P4/P5 chạy ở mức “học” với trần cơ sở", "Nguồn nội bộ (Leader quyết) hoặc export", "P4/P5 ở trần thấp (420 + 1.500 USD)"],
]

ALTS_HDR = ["Lựa chọn cấp trên (đối trọng)", "Khi nào tốt hơn kế hoạch chính", "Bằng chứng công khai", "Chi phí / độ đảo ngược", "Điều làm đổi lựa chọn"]
ALTS = [
    ["Chờ export Sensor Tower (G1/G2) rồi mới chi Đợt 2",
     "Khi export cho thấy Pigment/Lake chi quảng cáo trả phí lớn, hoặc iPhone ≥ 40% doanh thu",
     "Thư viện công khai chỉ thấy Meta, TikTok, Google; Apple Search Ads, Google App campaigns, SEO không thấy",
     "Chi 0; trễ ≈1–2 tuần; đảo ngược hoàn toàn",
     "Export về trước 30/11"],
    ["Android hoặc ad network trước iPad",
     "Khi số đo cho thấy CPI Android/ad network thấp hơn nhiều iPad",
     "Happy Color (3,43 triệu đánh giá; 23/23 quảng cáo Meta dẫn Google Play) và Easybrain/Wildlife/MWM chạy Google ở cấp nhà phát hành",
     "Cần bản Android và ngân sách thử; chưa có CPI",
     "Số CPI Android/ad network (G13)"],
    ["Mua hoặc cấp phép app suy giảm (ví dụ Recolor)",
     "Khi mục tiêu là tài sản ASO và đánh giá có sẵn hơn là tăng trưởng mới",
     "Recolor: 106.602 đánh giá, iOS không cập nhật từ 22/12/2025, từng bị rao bán không thành (T3); nhà phát hành Kuuhubb mua lại năm 2017",
     "Giá mua NOT FOUND; một chiều",
     "Báo giá bằng văn bản"],
    ["Hướng AI thay cho “không AI”",
     "Khi cầu cho nội dung do AI tạo lớn hơn phản ứng",
     "Color Pop (AI) có nhịp đánh giá lớn nhất nhóm tô tự do (≈10.203/tháng) nhưng 12,5% đánh giá 1–2★ nhắc AI; Happy Color 15 cáo buộc “AI slop” so với 12 lời khen hoạ sĩ; Cozy Home ghi “no AI” vẫn bị 4 cáo buộc",
     "Rủi ro thương hiệu; lời hứa “không AI” cần bản ghi nguồn gốc tranh",
     "CR theo thông điệp AI so với hoạ sĩ trong thử nghiệm trang"],
    ["Chỉ chạy Đợt 1, không mở Đợt 2",
     "Khi cổng Đợt 2 không mở hoặc Leader không duyệt trần",
     "—",
     "Sản xuất ≤ 3.000 USD; đảo ngược hoàn toàn",
     "Cổng 01/12"],
]

# ------------------------------------------------------------------ PHƯƠNG ÁN (thẻ)
PHUONGAN_HDR = ["Phương án", "Đợt", "Việc phải làm", "Bằng chứng", "Chỉ báo dẫn đầu", "Ngưỡng tiếp tục / dừng", "Tiền mặt (USD)", "Công sức nội bộ (giả định)", "Kết quả kỳ vọng và quyết định nó đổi", "Đảo ngược"]
_p2lo, _p2ba, _p2hi = M.creators_cost("thấp"), M.creators_cost("cơ sở"), M.creators_cost("cao")
_p4i, _p4med, _p4na = M.learn_cost(1400, 3.76)
_p4i2, _p4med2, _p4na2 = M.learn_cost(1400, 3.76, M.FEE_ALT)
_p5i, _p5med, _p5na = M.learn_cost(3000, 3.50)
_p5i2, _p5med2, _p5na2 = M.learn_cost(3000, 3.50, M.FEE_ALT)
_post_hi = 150 / M.rpi_na12()
_post_lo = 150 / M.rpi_med()
PHUONGAN = [
    ["P1 Kệ iPad + thử nghiệm trang + lịch sự kiện/thử thách (A + G + H)", "Đợt 1",
     "(1) Ảnh iPad + Apple Pencil đứng đầu trang; thử hai lời hứa (“nét tay thật” và “thư giãn”, thêm “cảm giác marker” nếu còn chỗ) bằng Product Page Optimization (PPO), chia ngẫu nhiên; trang tuỳ biến (CPP) chỉ dùng để tách nguồn lưu lượng (creator, ASA), không dùng để so tỉ lệ chuyển đổi với trang mặc định vì CPP không chia ngẫu nhiên. "
     "(2) Thẻ sự kiện 2/tháng, xen kẽ tuần có thẻ và không thẻ để có đối chứng nội: Halloween đuôi → Thanksgiving không giảm giá → Advent 01–25/12 → “Fresh start” 26/12–25/01 (mỗi thẻ ≤31 ngày, quảng bá ≤14 ngày trước). "
     "(3) Thử thách hằng tháng trong sản phẩm (H) nằm trong cùng lịch; không làm seeding Reddit/Discord. (4) Nộp đề cử featuring qua App Store Connect trước 30/11 (cửa sổ 20/12). (5) Ghi giá rõ trên trang; không hứa điều sản phẩm chưa có.",
     "12/16 app dùng thẻ (phổ biến, chi phí biên ≈0, chưa có đối chứng); Infinity (#16) và Colora (#21) vào top 25 doanh thu iPad mà không thấy thẻ (Colora không có bản lưu Wayback: phản ví dụ chưa kiểm); Lake có Editors’ Choice, Pigment có Editors’ Notes; Apple nêu CPP +2,5 điểm % CR trung bình (số Apple tự báo); Apple cho một thử nghiệm PPO một lúc, tối đa 90 ngày, tối đa 3 treatment (T1).",
     "Cài→trả D7 (hoặc cài→dùng thử D1) theo nhánh PPO; CR trang theo nhánh; lượt tải và lượt xem trang từ thẻ so với tuần liền kề không thẻ; có vào Today/collection không.",
     f"Nhận nhánh PPO thắng khi CR cao hơn ≥10% tương đối và đủ cỡ mẫu n ≈ 16·p(1−p)/δ² mỗi nhánh (bảng ở dưới: p = 3,5% cần ≈{vi(M.ppo_n(0.035, 0.1))} lượt hiển thị mỗi nhánh; ở ≈1.000 lượt/nhánh/ngày mất ≈44 ngày nên khó đọc xong trước 01/12). Nếu chưa đủ cỡ mẫu tại 01/12, cổng dùng chỉ báo thẻ-so-tuần-không-thẻ. Bỏ kiểu thẻ nếu hai thẻ liên tiếp không tạo lượt tải tuần-có-thẻ ≥ +10% so với trung bình hai tuần không thẻ liền kề.",
     "0 media; sản xuất 0–3.000 (thuê ngoài)", "≈4–6 người-tuần (thiết kế ảnh, thẻ, brief)",
     "Không có dự báo định lượng cho lượt cài vì không có số tải theo app. Kết quả cần có: biết thẻ/PPO có đẩy lượt tải tuần ≥ +10% hay không và nhánh lời hứa nào hơn. Quyết định nó đổi: giữ nhịp 2 thẻ/tháng và nhánh thắng cho Đợt 2; nếu không, bỏ thẻ và dồn công sức sang creator.",
     "Có"],
    ["P2 Seed creator iPad/cozy có mã → trả phí có cổng (E + N; thử nhỏ I)", "Đợt 1 (seed) → Đợt 2 (trả phí)",
     f"Danh sách ≈40 creator ngách có tín hiệu Mỹ (tô số iPad, cozy/in, planner iPad); seed miễn phí 25–30 người (premium + mã riêng) từ 26/10; mỗi người một mã dạng <TÊN>25 + link riêng (mã giảm 15–25% gói năm như Lake 25%, Pigment 15%: trừ vào doanh thu ròng khi tính hoà vốn; mã −25% hạ doanh thu ròng/người trả năm đầu từ ${vd(M.net_payer_year(), 2)} xuống ≈${vd(M.net_payer_year() * 0.75, 1)} và đẩy người trả hoà vốn của P2 từ {vi(_p2ba / M.net_payer_year())} lên ≈{vi(_p2ba / (M.net_payer_year() * 0.75))}); kênh chính hãng đăng lại bài creator đã được phép (N); brief theo FTC (nhãn rõ ngay đầu, bật toggle thương mại, cấm “chữa/trị”, không đổi quà lấy review). "
     "Từ 01/12 chỉ trả phí cho creator đã đăng bài seed và tạo ≥20 lượt dùng mã/link, hoặc có lượt xem trung vị 5 bài gần nhất ≥50.000, để đăng 08/12–10/01; thử nhỏ hợp tác với creator planner/iPad (I).",
     "Lake mã creator (VAL25, OSA25, GABY25, BLOG25; 2 video creator lớn có cờ quảng cáo); Pigment 10,8 triệu lượt xem + mã (27/12/2024); Color Pop 5 creator cờ quảng cáo; Finch #FinchPartner từ 473 đến 732 nghìn follower; 14 video TikTok bên thứ ba nhắc Lake trong 90 ngày có lượt xem trung vị ≈360 (đa số 80–3.900; hai video 13.800 và 40.100).",
     "Lượt dùng mã/link mỗi creator; chi phí/lượt dùng mã; xem→cài; số người trả mỗi mã.",
     f"Dừng trả phí nếu chi phí/lượt cài (cận dưới 95%) > $3,40 (hoà vốn ở cài→trả 10%) sau ≥100 lượt cài; hoặc <30% seed tạo ≥20 lượt dùng mã. Trả phí là mua tài sản video, chấp nhận không hoà vốn từng bài: một bài micro $150 hoà vốn khi tạo ≈{vi(_post_hi)}–{vi(_post_lo)} lượt cài, tức ≈{vi(_post_hi / M.VIEW_TO_INSTALL)} lượt xem ở 0,2% xem→cài (giả định).",
     f"Seed ≈0; trả phí {vi(_p2lo)}–{vi(_p2hi)} (cơ sở {vi(_p2ba)}): thấp 6 nano + 4 micro; cơ sở 10 nano + 6 micro + 1 mid; cao 16 nano + 10 micro + 3 mid", "≈6–8 người-tuần (tuyển chọn, brief, theo dõi mã)",
     "Seed: nếu 20–30% creator đăng bài trong 6 tuần thì 5–9 bài, mỗi bài vài trăm đến vài nghìn lượt xem, lượt cài từ seed ở mức chục (0,2% xem→cài, giả định). Quyết định nó đổi: trả phí creator hay chỉ seed; creator nào giữ trong danh sách.",
     "Có"],
    ["P3 Gói tranh cộng tác hoạ sĩ/creator (F1)", "Đợt 2 (01/2027)",
     "1–2 gói 10–15 trang với creator tô màu in (kiểu Bobbie Goods, Coco Wyo, Color With Ivy) hoặc hoạ sĩ số, chia doanh thu như chương trình hoạ sĩ của Lake; bán lẻ $5,99 hoặc mở khoá cho thuê bao; mở “nhập trang của bạn” nếu tính năng có.",
     "Trends: “bobbie goods coloring book” Breakout (nền thương hiệu sách in); 13 thread cozy, 11 thread nhập trang riêng; Colora bán gói $5,99; Lake chia doanh thu hoạ sĩ.",
     "Gói bán/1.000 người dùng; lượt tải từ tệp người theo dõi của creator; doanh thu gói/lượt cài.",
     "Tiếp tục nếu doanh thu gói + thuê bao từ nguồn creator ≥ chi phí advance sau 6 tuần.",
     "1.000–6.000 (giả định; cơ sở 2.500)", "≈6 người-tuần (hợp đồng, sản xuất, tích hợp)",
     "Không có benchmark (royalty và chia doanh thu NOT FOUND). Kết quả cần có: có creator chấp nhận chia doanh thu và gói bán đủ bù advance. Quyết định nó đổi: mở thêm gói hay dừng.",
     "Một phần"],
    ["P4 Micro-test Apple Search Ads ý định cao (B) — chỉ học", "Đợt 2",
     "Nhóm từ khoá thương hiệu riêng + chung (coloring, coloring book, adult coloring, ipad coloring, coloring app); chỉ iPad nếu cấu hình cho phép; trần ngày $50; 28 ngày; mở qua cổng Đợt 2 (mục 6.3) và chỉ phần chưa có số đo nội bộ.",
     "CR 65,8–66,2% (SplitMetrics, MobileAction), CPT $2,25, CPA $3,76; CPI ≈ CPT ÷ CR = $1,8–4,6 (T4); số theo category NOT FOUND; chi tiêu Apple Search Ads của đối thủ không quan sát được.",
     "CPI (đọc được sau ≥100 lượt cài); cài→dùng thử D1 hoặc cài→trả D7 (đọc được trong 7 ngày); hoàn vốn D60 không đọc được trong cửa sổ.",
     f"Dừng nếu cận dưới 95% của CPI > $3,40 sau ≥100 lượt cài (hoà vốn ở cài→trả 10%, ngang P90 Bắc Mỹ 10,4%). Giữ trần, không mở rộng nếu cài→dùng thử D1 < 21% ở ≥300 lượt cài (10% ÷ trial→paid top quartile 47,9%; ở trung vị 34,2% cần 29%). Chỉ xét mở rộng khi CPI ≤ cài→dùng thử D1 × 34,2% × $33,99 tính từ số đo của chính thử nghiệm (ví dụ 25% → $2,91) và đã đọc lại ở Q1/2027, vì CPM/CPT Q4 cao hơn mức nền năm. Thử nghiệm chỉ bác được, không xác nhận được: phân biệt cài→trả 6% với 10% cần ≈{vi(round(M.N_REJECT_10, -1))} lượt cài.",
     "420–2.800 (cơ sở 1.400)", "≈2 người-tuần (cấu hình, theo dõi)",
     f"≈{vi(_p4i)} lượt cài ở CPI $3,76; doanh thu ròng ${vi(_p4med)}–${vi(_p4na)} (D60 trung vị → 12 tháng Bắc Mỹ, phí 15%), lỗ −${vi(1400 - _p4na)} đến −${vi(1400 - _p4med)} ở phí 15% (−${vi(1400 - _p4na2)} đến −${vi(1400 - _p4med2)} ở phí 30%). Mục đích là biết cài→dùng thử của sản phẩm so với ngưỡng 21–29%, không phải lời. Quyết định nó đổi: mở rộng ASA hay đóng.",
     "Có"],
    ["P5 Học creative trả phí (C) — chỉ học", "Đợt 2",
     "3 góc × 3 creative: (a) nét tay thật/blend trên iPad, (b) yên tĩnh, (c) hoạ sĩ thật + giá rõ (chỉ khi sản phẩm đúng); video kiểu creator quay iPad + Pencil, hook ≤2 giây bằng chữ + giọng đọc; lấy bản thắng đưa vào seeding.",
     "Pigment: 2 bản sống 192 và 260 ngày; Colora: giọng đọc + chữ nhấn; Color Pop xoay theo tuần; Oakever tái chế clip.",
     "Hook rate (3 giây), CPI, tỉ lệ xem hết, cài→dùng thử D1.",
     "Dừng nếu hai vòng liên tiếp (mỗi vòng ≥100 lượt cài) không có creative nào có cận dưới 95% của CPI ≤ $3,40; không scale ở bất kỳ mức nào trước khi cài→dùng thử D1 ≥ 21% ở ≥300 lượt cài. Chạy trong giai đoạn CPM Meta cao hơn (+11% từ nửa cuối tháng 11 đến nửa đầu tháng 12): kết quả dùng để chọn creative, quyết định scale đọc lại ở Q1/2027.",
     "1.500–5.000 (cơ sở 3.000)", "≈4 người-tuần (sản xuất creative, theo dõi)",
     f"≈{vi(_p5i)} lượt cài ở CPI $3,50; doanh thu ròng ${vi(_p5med)}–${vi(_p5na)} (phí 15%); lỗ −${vi(3000 - _p5na)} đến −${vi(3000 - _p5med)} ở phí 15% (−${vi(3000 - _p5na2)} đến −${vi(3000 - _p5med2)} ở phí 30%). Mục đích: chọn góc/hook đưa vào seeding và biết paid social có đáng chạy hay không.",
     "Có"],
]
PPO_NOTE = ("Cỡ mẫu cho thử nghiệm trang (PPO): n mỗi nhánh ≈ 16·p(1−p)/δ² (p là CR của trang mặc định, δ = p × chênh tương đối cần phát hiện; mức tin 95%, power 80%). "
            "Số ngày cần = n ÷ (lượt hiển thị mỗi nhánh mỗi ngày). Mọi ngưỡng trong bảng thẻ là ngưỡng đề xuất để chốt trước khi chạy, không phải benchmark công bố. Số công sức nội bộ là giả định kế hoạch, chưa kiểm với nguồn lực thật.")

# ------------------------------------------------------------------ TRẦN THEO QUYẾT ĐỊNH
_b = {r[0].split()[0]: r for r in M.budgets()}
_tot = M.totals()
CAPS_HDR = ["Nhóm chi", "Trần (USD)", "Quyết định nó đổi", "Chỉ chi khi"]
CAPS = [
    ["P1 sản xuất", f"{vi(_b['P1'][3])}", "Giữ hay bỏ nhịp 2 thẻ/tháng; nhánh lời hứa nào vào Đợt 2", "Bắt đầu ngay (Đợt 1)"],
    ["P2 trả phí creator", f"{vi(_b['P2'][2])} (cao {vi(_b['P2'][3])} chỉ khi ≥30% seed tạo ≥20 lượt dùng mã)", "Mở rộng creator có trả phí hay chỉ seed", "Cổng Đợt 2 (mục 6.3)"],
    ["P4 Apple Search Ads", f"{vi(_b['P4'][2])}", "Mở rộng ASA hay đóng", "Cổng Đợt 2 và cài→dùng thử D1 ≥ ngưỡng"],
    ["P5 học creative", f"{vi(_b['P5'][2])}", "Góc/hook nào vào seeding; paid social có đáng chạy", "Cổng Đợt 2"],
    ["P3 gói tranh cộng tác", f"{vi(_b['P3'][2])} (cao {vi(_b['P3'][3])})", "Tiếp tục gói tranh cộng tác hay dừng", "01/2027, sau Đợt 2"],
    ["**Tổng kế hoạch**", f"cơ sở {vi(_tot[1])}; đề xuất trần ≤ 12.000 (cơ sở + đệm ≈8%); kịch bản cao {vi(_tot[2])} chỉ khi mọi cổng mở và Leader duyệt riêng", "Thứ tự cắt nếu vượt: P3 → P5 → P4", "—"],
]

# ------------------------------------------------------------------ CHỜ SỐ / KHÔNG ƯU TIÊN
CHO_SO_HDR = ["Phương pháp", "Xếp", "Lý do", "Điều mở"]
CHO_SO = [
    ["D Web-to-app", "Chờ số", "E = 0: bằng chứng trái chiều; app tô màu gửi thẳng về store; phí link-out Apple đang được đề xuất (15%/10%/5%) chưa duyệt.", "Mở khi (a) tòa duyệt mức phí, (b) A/B trên funnel của chính sản phẩm cho doanh thu ròng/khách web ≥ IAP."],
    ["K Giới thiệu/quà tặng", "Chờ số", "E = 0: không thấy app tô màu nào chạy chương trình; benchmark mỏng; luật giveaway/SMS.", "Cân nhắc sau 01/2027."],
    ["L B2B2C", "Chờ số", "E = 0: không có bằng chứng category.", "—"],
    ["Q Cross-promo danh mục, R Pinterest", "Chưa chấm", "Thiếu đầu vào (danh mục nội bộ; không thấy app tô màu nào chạy Pinterest paid).", "Leader cho biết danh mục; thử nhỏ Pinterest qua creator planner nếu có."],
    ["I Đối tác hệ sinh thái", "Đợt 2 (thử nhỏ, sát ngưỡng)", "Không có số công khai; tổng 8 điểm đúng ngưỡng.", "Thử nhỏ qua creator planner/iPad ở P2 trước."],
    ["M Google App campaigns/ad network", "Đợt 2 (điểm tạm)", "Không có thư viện công khai; CPI NOT FOUND; điểm dựa trên ẩn số.", "Mở khi có số CPI (G13) hoặc số đo nội bộ."],
    ["J PR trả phí, listicle", "Không ưu tiên", "Giá trị thấp, kênh bị chiếm bởi site tự xếp mình; Apple story đã nằm ở P1.", "—"],
    ["F2 IP bản quyền lớn", "Không ưu tiên", "Royalty và mức bảo đảm NOT FOUND; cần luật sư và vốn lớn.", "Mở khi có báo giá bằng văn bản từ bên cấp phép."],
    ["O Tăng trưởng do sản phẩm", "Không ưu tiên (trong 10 tuần)", "Cần công kỹ thuật >8 tuần, không kịp 20/12.", "Đưa vào lộ trình sản phẩm; đo bằng thử nghiệm trang và creator."],
]

# ------------------------------------------------------------------ LỊCH
LICH_HDR = ["Ngày", "Sự kiện", "Hàm ý GTM", "Tầng"]
LICH = [
    ["17/10–13/11/2026", "Halloween đang chạy: Color Pop, Pigment, Colorfy, Cozy Home, Zen Color; Pixel Art 23/10–02/11; Lake báo trước 2 thẻ mới 23/10–13/11", "Mẫu nhịp sự kiện của đối thủ; Halloween đã trễ cho người vào sau", "T1"],
    ["02–06/11", "Năm 2025 banner Black Friday của Headspace xuất hiện 03–06/11 (BF 28/11)", "Mốc canh tín hiệu BF 2026 của đối thủ", "T1/T4"],
    ["06/11", "Hạn “chắc” nộp đề cử featuring cho BF 27/11 (Apple Help: ≥3 tuần; Google: biểu mẫu ≥3 tuần)", "Nộp nếu muốn thử BF; không bắt buộc", "T1/T4"],
    ["13/11", "Hạn 2 tuần (Apple Getting featured); Google sự kiện xin featuring ≥14 ngày", "—", "T1"],
    ["Giữa 11 đến đầu 12", "“color by number” đỉnh giữa tháng 11 (2025: tuần 16/11); “paint by number” đỉnh tuần Black Friday (30/11/2025)", "Nhóm tô theo số có đỉnh sớm hơn nhóm tô tự do", "T2"],
    ["16/11–15/12", "CPM Meta tăng +11% nửa cuối tháng 11 và nửa đầu tháng 12 (agency GeistM, Q4/2025; không nêu mốc so sánh)", "Đợt 2 trả phí chạy giữa giai đoạn đắt; CPI đo được không quy ra cả năm", "T3"],
    ["26–30/11", "Thanksgiving 26/11, Black Friday 27/11, Cyber Monday 30/11", "Tuần BF +0,3% doanh thu thuê bao (Adapty, app Mỹ; 57% app thấp hơn tuần tháng 10); category không giảm giá (Recolor đứng giá cả năm)", "T1/T3"],
    ["30/11", "Hạn nộp đề cử featuring (≥3 tuần) cho sự kiện bắt đầu 20–21/12", "Nộp đề cử cho cửa sổ cuối năm", "T1/T4"],
    ["01–25/12", "Advent: Happy Color 25 “quà” (2025); thẻ sự kiện mùa lễ của Lake, Color Pop, Zen Color", "Thẻ bắt đầu 21/12 được quảng bá từ 07/12", "T1"],
    ["20–31/12", "Đỉnh tìm kiếm ở cả 5 năm: “coloring app” 1,33–1,76× tháng 10; “adult coloring book” 1,33–1,74× (2025: 3,36×)", "Cửa sổ chính; creator đăng 08/12–10/01", "T2"],
    ["25/12", "Giáng sinh (tặng iPad: S5)", "Thông điệp “dễ cho người mới”", "T4"],
    ["26/12–25/01", "Thẻ “Fresh start” (≤31 ngày mỗi thẻ)", "Chia thẻ nếu muốn kéo dài tới cuối tháng 1", "T1"],
    ["01/01", "Đỉnh bắt đầu dùng thử (+49% so ngày tháng 10; cả thị trường)", "Paywall/thông điệp “fresh start”", "T3"],
    ["10/01", "Đỉnh thanh toán đầu (+55%; cả thị trường)", "—", "T3"],
    ["12–18/01", "Tuần nhiều giao dịch nhất (+42% theo số giao dịch)", "Đo kết quả P2/P3", "T3"],
]

# ------------------------------------------------------------------ RÀNG BUỘC PHÁP LÝ
LEGAL_HDR = ["Chủ đề", "Tình trạng 17/10/2026", "Ý nghĩa với GTM", "Màu", "Tầng"]
LEGAL = [
    ["FTC: creator, nhãn tài trợ, đánh giá giả", "Endorsement Guides + Consumer Reviews Rule; phạt tới $53.088/vi phạm; mới có cảnh báo 10 công ty (22/12/2025)", "Creator/affiliate làm được nếu có nhãn rõ, hợp đồng, duyệt trước; cấm mua/seed review, mua follower", "Vàng (vùng cấm: Đỏ)", "T1"],
    ["Gia hạn tự động và huỷ", "Click-to-cancel liên bang bị tòa vòng 8 huỷ (08/07/2025); FTC ở bước ANPRM (03/2026); ROSCA đang được thực thi (Genesis Tech, 06/2026); NYC hiệu lực 01/10/2026; Louisiana 01/01/2027 (T3)", "Thiết kế huỷ một bước cùng kênh; nêu giá, kỳ gia hạn, ngày tính phí trước nút trả tiền", "Vàng", "T1/T3"],
    ["Thanh toán ngoài App Store", "iOS Mỹ cho nút/link ra web không cần entitlement (Guidelines 3.1.1(a), 3.1.3(a)); hoa hồng link-out hiện 0%; Apple đề xuất 15% (chuẩn), 10% (chương trình đối tác), 5% (Small Business Program), hồ sơ nộp 13/08/2026, tòa chưa duyệt, Epic phản đối; Google: thuê bao 10% từ 01/10/2026 (T1/T3)", "Web-to-app hợp lệ nhưng lợi thế phí có thể biến mất; app bán trên web phải có cùng gói IAP (3.1.3(b))", "Vàng", "T1/T3"],
    ["Trẻ em và tuổi", "COPPA sửa đổi bắt buộc đầy đủ từ 22/04/2026; Texas SB 2420 áp cho tài khoản Apple mới từ 04/06/2026; Utah, Louisiana dời sang 2027; California AB 1043 từ 01/01/2027 (T3)", "Giữ định vị người lớn; age screen trung lập; không remarketing trẻ dưới 13", "Vàng (Đỏ nếu bị coi nhắm trẻ em)", "T1/T3"],
    ["Quảng cáo wellness", "TikTok Branded Content mới hiệu lực 31/08/2026; Meta cấm gọi trúng tình trạng người xem; FTC: không hứa kết quả y khoa", "Chỉ nói lợi ích trải nghiệm; không “chữa lành/điều trị”", "Vàng (hứa trị liệu: Đỏ)", "T1"],
    ["Nền tảng quảng cáo", "TikTok Mỹ ổn định sau JV 22/01/2026 (không có nguồn mới 07–10/2026); Apple Ads thêm vị trí trong kết quả tìm kiếm", "Rủi ro nền tảng thấp–trung bình; đa dạng hoá creator trên IG/YouTube", "Vàng / Xanh", "T1/T3"],
    ["Giveaway, email/SMS", "Giveaway tổng giải ≤ $5.000 kèm nhãn và luật chơi (NY/FL); CAN-SPAM cho email; SMS cần opt-in, FCC 26-67 (30/09/2026)", "Ưu tiên email/push; tránh SMS", "Vàng (email: Xanh)", "T1/T3"],
]
