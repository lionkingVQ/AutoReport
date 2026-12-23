# -*- coding: utf-8 -*-
"""Nội dung dùng chung cho report .md và Google Sheet (một nguồn sự thật) — phần kết luận, kiểu chơi, phân khúc, lời hứa.
Phần chấm điểm/phương án nằm ở content_plan.py; phần tham chiếu (app, benchmark, gap, caveat) ở content_ref.py.
Mọi số đều lấy từ 8 nhánh thu thập (thư mục dữ liệu cùng cấp) đã được mở lại/tính lại; tầng T1–T4 ghi cạnh số."""

TODAY = "2026-10-17"
TODAY_VN = "17/10/2026"

# ------------------------------------------------------------------ 0. CHỐT
CHOT = [
    "**Hiện trạng (T1):** trên bảng iPad Lifestyle chụp 16/10/2026, Pigment đứng #1 và Lake #7 về doanh thu; Infinity #16 và Colora #21 (ra mắt 14/01 và 18/03/2026). Đó là hạng của một bảng con: ở bảng doanh thu iPad tổng, 0/100 app của bảng con có mặt, chỉ Color by Number (#99) và Color Pop (#100) vào top-100. Quy mô đánh giá/tháng: Pigment ≈1.683, Lake ≈713, so với Color Pop ≈10.203 và Color by Number ≈17.107.",
    "**Điều chưa biết lớn nhất:** Pigment và Lake lên hạng bằng kênh nào. Quan sát được: Pigment 4 quảng cáo Meta; Lake không thấy quảng cáo Meta (lượt kiểm lại bị thư viện trả rỗng cả với nhà quảng cáo đối chứng); thẻ sự kiện 1–3,5/tháng; creator có mã (2 video creator lớn của Lake mang cờ quảng cáo nền tảng). Không quan sát được: Apple Search Ads, Google App campaigns, SEO, Pinterest. Hai app này cũng là hai app duy nhất của nhóm tô màu có ghi chú biên tập của Apple, tuổi 9–11 năm và danh mục nhiều app: tài sản tích luỹ, không sao chép được trong 10 tuần (T1/T2).",
    "**Điều nghiên cứu này không chứng minh:** “kệ store + thẻ + creator” tạo ra hạng hay chỉ đi theo hạng. Không phép thử nào xong trước 01/12 trả lời được câu đó; P1 đo thứ đọc được (tuần có thẻ so với tuần không thẻ, thử nghiệm trang có chia ngẫu nhiên) và phép thử công khai còn lại (chuỗi số đánh giá theo thời gian so với ngày đăng thẻ) chưa làm (G14).",
    "**Mùa vụ (T2/T3):** đỉnh tìm kiếm “coloring app” rơi vào 20–31/12 ở cả 5 năm, bằng 1,33–1,76 lần tháng 10; 90 ngày gần nhất thấp hơn cùng kỳ năm trước 19,8%. Doanh thu thuê bao của app trung vị chỉ tăng 5,8% ở tuần đầu tháng 1 (cả thị trường +26%); Black Friday không phải đỉnh.",
    "**Kinh tế (T3/T4, độ tin Thấp–Trung bình):** doanh thu ròng/lượt cài $0,47–1,33 so với CPI tham chiếu $1,50–4,60 → hoà vốn cần cài→trả ≈4,4–13,5% (trung vị 2,8%, top quartile 6,0%, P90 10,4%). Quảng cáo trả phí chỉ để học. Đòn kéo cài→trả và ARPU chưa nằm trong danh mục phương pháp (paywall cứng chuyển đổi 10,7% so với freemium 2,1% ở D35).",
    "**Nỗi đau và lời hứa (T2/T3):** nhắc khoá/giá ở đánh giá 1–2★ cùng cửa sổ 90 ngày: 46,9% (nhóm tô tự do) so với 51,6% (analog wellness), tức không riêng category; app thuê bao cứng 70,1% so với app lai/mới 27,8%, và nhóm đầu bảng doanh thu là nhóm nhắc khoá nhiều nhất. Quảng cáo xen ngang là nỗi đau riêng của nhóm tô theo số (63,3%). Nhu cầu “tô bằng nét tay, không tap-to-fill” có ở 23/125 thread Reddit; chưa thread nào nhắc marker.",
    "**Cần quyết:** (a) Đợt 0 trước 26/10: export Sensor Tower G1/G2, chốt dùng số đo nội bộ hay không, chốt nguồn RocketShip/Admiral, brand-auditor duyệt lời hứa; (b) Đợt 1 (26/10–30/11, không mua media, sản xuất ≤ 3.000 USD): P1 trang iPad + thử nghiệm trang + lịch thẻ/thử thách, P2 seed creator miễn phí; (c) Đợt 2 chỉ mở qua cổng 01/12, trần tổng kế hoạch ≤ 12.000 USD; (d) web-to-app chờ số; IP bản quyền lớn và PR trả phí không ưu tiên.",
    "**Giới hạn:** nghiên cứu category, không dùng số liệu nội bộ của sản phẩm. Artasy đứng #42 doanh thu và #45 tải miễn phí ở bảng iPad Lifestyle (T1, công khai) và có thể đã có số đo trả phí riêng: xem mục 1.1.",
]

# ------------------------------------------------------------------ 1. KẾT LUẬN
KETLUAN_HDR = ["Câu hỏi", "Kết luận (bằng chứng)", "Hàm ý quyết định", "Sai nếu thấy"]
KETLUAN = [
    ["Kệ nào quyết định ở Mỹ?",
     "Hướng iPad, độ lớn chưa biết (T2). 7/9 app tô tự do thuê bao có hạng iPad top-100 và 0/9 có hạng iPhone top-100; nhưng chỉ 36/100 app trong top doanh thu iPad Lifestyle có mặt ở top iPhone Lifestyle (41/100 ở bảng miễn phí), nên hai bảng có độ sâu khác nhau. App tô màu có mặt song song ở bảng iPhone cùng thể loại 1/19, so với 290/581 app khác (Fisher p < 0,001). Nhóm tô theo số có hạng iPhone (Color by Number #59 miễn phí và #62 doanh thu; Colorever #40 Games; Jewel Coloring #53 Puzzle). Chưa có tỉ trọng doanh thu theo thiết bị.",
     "Ảnh, thông điệp và creator đặt iPad + Apple Pencil làm trung tâm; không bỏ trang iPhone; chưa kết luận “không tối ưu iPhone” cho tới khi có export G1.",
     "Export Sensor Tower cho iPhone ≥ 40% doanh thu của các app đầu bảng; hoặc app tô tự do vào top-100 iPhone 2–3 tuần liền."],
    ["Người dẫn đầu bảng con có gì, thiếu gì?",
     "Pigment (#1) và Lake (#7) dẫn đầu bảng doanh thu iPad Lifestyle; ở bảng iPad tổng không app nào của bảng con có mặt (0/100) và nhịp đánh giá của họ thấp hơn nhiều app ngoài bảng con (Pigment ≈1.683/tháng, Lake ≈713, Color Pop ≈10.203, Color by Number ≈17.107). Quan sát được (T1/T2): Pigment 4 quảng cáo Meta (2 bản sống 260 và 192 ngày), thẻ sự kiện ≈1/tháng, IP (Neopets, Smurfs), creator có mã (video 10,8 triệu lượt xem kèm HAPPY15); Lake thẻ ≈3,5/tháng, mã <TÊN>25, 2 video creator lớn mang cờ quảng cáo, không thấy Meta. Không quan sát được: Apple Search Ads, Google App campaigns, SEO, Pinterest. Không sao chép được: cả hai là app duy nhất của nhóm có khối “App Store Editors’ Notes” của Apple (Lake có huy hiệu Editors’ Choice và nêu Apple Design Award), tuổi 9–11 năm, danh mục Pixite.",
     "Không kết luận “đi bằng kệ store, ít trả phí”. Thứ tự ưu tiên giữ ở kệ store + sự kiện + creator có mã vì chi phí thấp và đảo ngược được, không vì đã chứng minh chúng tạo ra hạng; P1 có đối chứng để đo.",
     "Export Sensor Tower Ad Intelligence cho thấy Pigment/Lake chi quảng cáo trả phí lớn; hoặc chuỗi số đánh giá theo thời gian cho thấy hạng lên trước ngày đăng thẻ hay ghi chú biên tập."],
    ["Người vào sau vào bằng gì?",
     "Hai đường khác nhau, đều mẫu nhỏ. (a) Lifestyle thuê bao: Colora (ra 18/03/2026; 158 đánh giá; #21 doanh thu) do creator sáng lập (IG 69 nghìn, TikTok 32 nghìn), hoàn thiện sản phẩm 31/08, chạy Meta từ 21/09, bán gói tranh $5,99; hạng chụp 16/10 (≈25 ngày sau khi bắt đầu quảng cáo) nên không tách được hạng lên trước hay sau quảng cáo. Infinity (ra 14/01/2026; 1.429 đánh giá; #16) không thấy kênh nào: phần dư chưa giải thích. (b) Game/pixel: Jewel Coloring (ra 18/02/2026; 50.063 đánh giá), Colorever (ra 20/04/2026; 5.417 đánh giá; quảng cáo Meta tuổi trung vị 4–5 ngày), Santa Color By Number (ra 25/09/2026; 13 đánh giá; #59 miễn phí iPad tổng) (T1/T2).",
     "Chưa đủ cơ sở để nói “sản phẩm → creator → quảng cáo nhỏ” là trình tự đúng: coi là giả thuyết từ một app. Thay đổi quan sát được ở nhiều app mới là về kiếm tiền và sản phẩm (Color Goods tăng giá +67% đến +151%, Infinity thêm SKU $7,99, Colora gói $5,99 + tô theo số, Color Pop xu/Marketplace, Cozy Home đa người chơi).",
     "Chuỗi hạng theo ngày của Colora cho thấy hạng lên trước 21/09; hoặc export cho thấy tải/doanh thu của Infinity đến từ một nguồn khác."],
    ["Mâu thuẫn của người dùng?",
     "Khoá/giá là chủ đề nổi nhưng không riêng category: đánh giá 1–2★ trong cùng cửa sổ 90 ngày nhắc khoá/giá 46,9% ở nhóm tô tự do (121/258) so với 51,6% ở analog wellness (116/225). Khác biệt nằm giữa app thuê bao cứng (Infinity 94,1%, Recolor 82,1%, Lake 73,3%, Pigment 65,9%) và app lai/mới (Color Pop 34,0%, Cozy Home 16,7%, Color Goods 12,2%); các app đầu bảng doanh thu nhắc khoá nhiều nhất. Quảng cáo xen ngang là nỗi đau riêng của nhóm tô theo số: 63,3% đánh giá 1–2★ trong 90 ngày (193/305; chủ yếu Pixel Art 70,9% và Happy Color 61,6%) so với 2,2–8,3% ở analog. Nhu cầu “tô bằng nét tay, không tap-to-fill” có ở 23/125 thread Reddit (0/23 nhắc marker). AI bị phản ứng nhưng nhỏ: Color Pop 12,5% đánh giá 1–2★ nhắc AI; Happy Color 15 cáo buộc “AI slop” so với 12 lời khen hoạ sĩ (T2/T3).",
     "Thử song song thông điệp “thư giãn” (chủ đề khen nhiều nhất ở 4–5★: 21,7%) và “nét tay”; “giá rõ, ít khoá” là giả thuyết có đánh đổi (hàng dưới), không phải lời hứa mặc định.",
     "Thử nghiệm trang cho thấy nhánh “nét tay” hoặc “giá rõ” không hơn nhánh “thư giãn” ở CR trang và cài→trả D7."],
    ["Mùa vụ?",
     "Đỉnh tìm kiếm “coloring app” rơi vào 20–31/12 ở cả 5 năm, bằng 1,33–1,76 lần tháng 10 (2025: 1,68). “adult coloring book”: 1,33–1,74 lần ở 4 năm đầu và 3,36 lần ở 2025, năm ngoại lệ và là cầu sách giấy. “color by number” đỉnh giữa tháng 11 (20–31/12 chỉ 0,47–0,68 lần tháng 10); “paint by number” đỉnh quanh tuần Black Friday. 90 ngày gần nhất (14/07–11/10) thấp hơn cùng kỳ năm trước: coloring app −19,8%, adult coloring book −8,6%, paint by number −7,7%, color by number −9,6%. Doanh thu thuê bao (Adapty, app Mỹ): tuần Black Friday +0,3% (57% app thấp hơn tuần tháng 10); tuần đầu tháng 1 cả thị trường +26% nhưng app trung vị +5,8% (top 10% +163%, bottom 10% −66%); số riêng category tô màu: NOT FOUND (T2/T3).",
     "Cửa sổ 20/12–11/01 hợp lý về thời điểm; độ lớn nên lấy +5,8% (trung vị) cho kế hoạch một app mới; nhóm tô theo số có đỉnh sớm hơn (giữa tháng 11); 27/11 chỉ là mốc nộp hồ sơ featuring.",
     "Chuỗi Trends 2026 cho thấy đỉnh dịch về tuần Black Friday; hoặc dữ liệu thuê bao riêng category cho thấy đỉnh khác."],
    ["Quảng cáo trả phí có hoàn vốn?",
     "Ở mức trung vị thì không: CPI/CPA tham chiếu $1,50–4,60 (T3/T4, Thấp–Trung bình) so với doanh thu ròng/lượt cài $0,47 (D60 trung vị Bắc Mỹ) đến $1,33 (12 tháng, ước theo Adapty); hoà vốn cần cài→trả ≈4,4–13,5% (gói năm, phí 15%) so với trung vị 2,8%, top quartile 6,0%, P90 10,4% (RevenueCat). Hướng đúng, độ lớn là T3/T4: đầu dưới của khoảng (TikTok $1,50) có thể hoà vốn nếu app thuộc top quartile. Các app tô màu lớn (Color Pop ≈280 kết quả Meta, Oakever ≈5.300, Wildlife/Easybrain/MWM trên Google) vẫn mua quảng cáo liên tục, nên kinh tế của họ khác mô hình trung vị mà báo cáo không quan sát được.",
     "Quảng cáo trả phí chỉ để học creative và đo cài→dùng thử; không scale; trần P4 + P5 ≈ 4.400 USD (cơ sở), gắn với quyết định ở mục 6.4.",
     "Thử nghiệm thật cho CPI ≤ $1,5 hoặc doanh thu/lượt cài ≥ $3 (P90 D60 Bắc Mỹ: $3,19)."],
    ["Web-to-app?",
     "RevenueCat (Dipsea, ≈3.100 người mỗi nhánh, iOS Mỹ): CR 18,1% web-only so với 27,0% IAP; doanh thu ròng mỗi khách ≈94 cent trên mỗi $1 IAP khi Apple thu 30% và ≈77 cent khi thu 15%. Nhóm tô màu gửi thẳng về store; chỉ analog (Calm, Finch) dùng phễu web. Apple đề xuất thu 15% (chuẩn), 10% (chương trình đối tác) và 5% (Small Business Program) trên link-out; hồ sơ nộp 13/08/2026, tòa chưa duyệt, Epic phản đối (T3).",
     "Chờ số: không đưa vào Q4.",
     "Thử nghiệm A/B trên funnel của chính sản phẩm cho doanh thu ròng/khách web ≥ IAP ở mức phí 15%."],
    ["Đòn nào kéo cài→trả và ARPU?",
     "Mọi kênh ở mục 7 phụ thuộc cài→trả và doanh thu/người trả, nhưng 16 phương pháp ở mục 5 phần lớn là cách thu hút người dùng. Bằng chứng ngoài về đòn chuyển đổi: paywall cứng so với freemium cho cài→trả D35 là 10,7% so với 2,1% (RevenueCat; giữ chân năm đầu gần như nhau); dùng thử làm LTV 12 tháng giảm 21,2% ở Lifestyle và ≈89% lượt dùng thử ở Graphics & Design bắt đầu ngày 0; gói tuần chiếm 52% doanh thu Graphics & Design; người trả gói năm đáng giá gấp ≈3 lần người trả gói tuần (Adapty). Các app đầu bảng doanh thu đều là app paywall cứng, khoá nhiều (T3).",
     "Đo cài→trả D7 (hoặc cài→dùng thử D1) theo từng nhánh thử nghiệm trang và creator ngay từ P1. Thử nghiệm paywall/giá/dùng thử nằm ngoài phạm vi nghiên cứu này nhưng quyết định kinh tế phụ thuộc vào nó.",
     "Thử nghiệm trang/creator cho thấy cài→trả D7 không khác giữa các nhánh thông điệp."],
]

# ------------------------------------------------------------------ 1.1 GIỚI HẠN
GIOIHAN_TITLE = "1.1 Giới hạn: cái giá của việc loại số liệu sản phẩm"
GIOIHAN = [
    "Theo yêu cầu, nghiên cứu này xét category và không đọc số liệu nội bộ của sản phẩm (Artasy, AA). Hệ quả cần biết trước khi chi tiền:",
    "1. **Xuất phát điểm.** Trên bảng iPad Lifestyle chụp 16/10/2026 (T1, công khai), Artasy đứng #42 về doanh thu và #45 về tải miễn phí. Câu hỏi thực tế là “từ vị trí đó lên thế nào”, không chỉ “vào thế nào”; các phép thử ở mục 6 chưa tính xuất phát điểm này.",
    "2. **Số đo nội bộ.** Sản phẩm có thể đã có CPI, cài→trả theo kênh trả phí và CR trang store. Nếu có, ngưỡng ở P1/P4/P5 nên đổi sang số đo đó và một phần chi phí học ở Đợt 2 có thể không cần chi.",
    "3. **Lời hứa.** Mục 4 là thông điệp ngành, chưa đối chiếu với sản phẩm thật và với quy tắc chữ nội bộ. Các cụm “miễn phí”, “không quảng cáo”, “không AI”, “vẽ tay” chỉ được dùng khi đúng 100% và có chứng cứ.",
    "Quyết định của Leader (Đợt 0): có cho phép một lượt đối chiếu chỉ-đọc số đo nội bộ trước khi chốt trần Đợt 2 hay không.",
]

# ------------------------------------------------------------------ 2. KIỂU CHƠI
KIEUCHOI_HDR = ["Cơ chế tăng trưởng (app tiêu biểu)", "Bằng chứng ở Mỹ", "Yếu tố gây nhiễu / không sao chép được", "Chưa đo"]
KIEUCHOI = [
    ["K1 Tài sản biên tập và tuổi (Lake, Pigment)",
     "Hai app duy nhất trong 25 trang app tô màu đã quét có khối “App Store Editors’ Notes” của Apple (Lake có huy hiệu Editors’ Choice và nêu Apple Design Award; Pigment không huy hiệu); Apple story “The Best Coloring Apps”: Lake #1, Pigment #3, Colorfy #8; Lake ra mắt 2017, Pigment 2015; Pixite có hai app trong top 3 doanh thu iPad Lifestyle (T1).",
     "Tuổi 9–11 năm, đánh giá tích luỹ (82.068 và 218.810), danh mục nhiều app, IP; nhân quả có thể ngược (hạng cao → được biên tập).",
     "Hạng lên trước hay sau ghi chú biên tập (G5, G14)."],
    ["K2 Lịch sự kiện và thẻ (Lake ≈3,5/tháng; Color Pop ≈2,6; Paint by Number ≈2,6; Zen Color ≈2,2; Colorfy ≈2,1; Pigment ≈1,0; Happy Color Advent 25 “quà”)",
     "12/16 app dùng thẻ sự kiện; 276 thẻ từ 09/2025 đến 10/2026; Apple cho quảng bá ≤14 ngày trước và mỗi thẻ ≤31 ngày (T1).",
     "Chi phí biên ≈0 nên phổ biến; không thấy tương quan nhịp–hạng (Pigment #1 có nhịp thấp nhất; Zen Color và Paint by Number không có hạng doanh thu); Infinity #16 và Colora #21 không thấy thẻ; số bản lưu Wayback khác nhau giữa app nên nhịp chỉ mang tính định hướng.",
     "Thẻ có tăng lượt tải không (G5)."],
    ["K3 Creator có mã, affiliate, creator-founder (Lake, Pigment, Color Pop, Colora, Finch)",
     "Lake: mã <TÊN>25 (VAL25, OSA25, GABY25, BLOG25), 2 video creator lớn mang cờ quảng cáo nền tảng (2,1 triệu và 470,6 nghìn follower), giveaway cùng creator 740 nghìn (13/08/2026); Pigment: @happydownloads 3 video 1,6–3,3 triệu lượt xem năm 2025 và 10,8 triệu (27/12/2024, mã HAPPY15); Color Pop: 5 creator mang cờ quảng cáo; Colora: người sáng lập là creator (IG 69 nghìn, TikTok 32 nghìn); Finch: #FinchPartner từ tài khoản 473–732 nghìn follower (T1/T2/T3).",
     "Lượt xem lớn tập trung ở vài video cũ (Pigment: 3 dòng trong 90 ngày); quan hệ thương mại của đa số bài chưa xác minh (không thấy ≠ không trả).",
     "Chi phí/lượt cài của creator (NOT FOUND); nguồn đếm lượt cài theo creator chưa nối (G4)."],
    ["K4 Nhà máy quảng cáo trả phí (Oakever, Color Pop, Happy Color, Easybrain, Wildlife, MWM)",
     "Oakever ≈1.600 (Zen Color) + ≈3.700 (Paint by Number) kết quả Meta, 1 bản copy, ~100% video; Color Pop ≈280 kết quả, tuổi trung vị 4 ngày, 74% giọng creator; Happy Color 23 quảng cáo dẫn Google Play; Google Ads Transparency (cấp nhà phát hành): MWM ≈300–400, Easybrain ≈200–300, X-FLOW ≈200–300, Wildlife ≈100–200 (T1/T2).",
     "Kinh tế đơn vị khác mô hình trung vị (xu/Marketplace, quảng cáo trong app, giá cao: Color by Number tháng $12,49–24,99, năm $99,99); Color Pop dùng AI + creator trả phí + thẻ cùng lúc; nỗi đau quảng cáo (63,3% đánh giá 1–2★ nhóm tô theo số).",
     "Chi tiêu và CPI thật (G2)."],
    ["K5 Sản phẩm và kiếm tiền dẫn dắt (Color Goods, Cozy Home, Colora, Infinity, Color Pop)",
     "Color Goods: tài khoản + chia sẻ (v2.0, 24/12/2025), giá tăng +67% (năm) đến +151% (tuần) giữa 03 và 10/2026; Cozy Home: “Color Together” đa người chơi (24/10–23/11), định vị không AI; Colora: gói $5,99 + tô theo số (v1.0.12, 31/08/2026); Infinity: SKU $7,99 thêm sau 21/03/2026; Color Pop: xu + Marketplace (15/06/2026) (T1/T3).",
     "Mẫu nhỏ (Cozy Home 17.048 đánh giá, không top-100; Color Goods #51 Books); không có chuỗi hạng để tách tác động từng thay đổi.",
     "Tác động của từng thay đổi lên cài→trả."],
    ["K6 IP bản quyền và tentpole (Happy Color, Pigment, Colorfy)",
     "Happy Color: Disney, Disney/Pixar, Lucasfilm trên trang store; Star Wars (23/01/2026), Godzilla (09/2026); Advent 25 “quà”; Pigment: Neopets (11/2025), Smurfs (04/09/2025), Peanuts (28/10/2025, T3); Colorfy: lịch 28 ngày liền mạch, lặp tên mỗi năm (T1).",
     "Happy Color không cập nhật từ 01/08/2026; Recolor (di sản) không cập nhật iOS từ 22/12/2025 và không có hạng top-100 nào.",
     "Royalty và mức bảo đảm tối thiểu (NOT FOUND, G8)."],
    ["K7 Phễu web và ưu đãi theo kênh (analog, không phải đối thủ: Calm, Finch, Headspace)",
     "Calm ≈570 quảng cáo Meta, 293/350 dẫn quiz.calm.com, coupon theo kênh, −40/−50% gói năm; Finch: #FinchPartner, 63% video, web + store; Headspace: −50% Black Friday 2025 (banner từ 03–06/11/2025) (T1/T2).",
     "Ngành khác: nhóm tô màu gửi thẳng về store, không chuyển trực tiếp.",
     "—"],
    ["K8 Lên nhanh bằng đường game/pixel (Jewel Coloring, Colorever, Santa Color By Number)",
     "Jewel Coloring: ra 18/02/2026, 50.063 đánh giá, iPad Games free #51; Colorever (Oakever): ra 20/04/2026, 5.417 đánh giá, iPad free #76 tổng, quảng cáo Meta tuổi trung vị 4–5 ngày; Santa Color By Number: ra 25/09/2026, 13 đánh giá, iPad free #59 tổng (T1/T2).",
     "Thể loại Games/Puzzle, không phải Lifestyle; Colorever cùng nhà phát hành Oakever; mẫu ba app, dưới 12 tháng.",
     "Tải/doanh thu thật (G1)."],
]

# ------------------------------------------------------------------ 3. PHÂN KHÚC
PHANKHUC_HDR = ["Phân khúc (giả thuyết, T4)", "Mục tiêu", "Nỗi đau (bằng chứng)", "Hành vi", "Đối thủ chạm họ thế nào", "Khoảng trống", "Lời hứa nên test", "Ưu tiên", "Độ tin"]
PHANKHUC_NOTE = ("Năm nhóm là giả thuyết (T4) suy từ 6.977 đánh giá App Store, 125 thread Reddit và Google Trends; chưa có quy mô vì không dùng dữ liệu nhân khẩu học của Sensor Tower. "
                 "Các nhóm cắt theo trục khác nhau (nhu cầu dụng cụ, trạng thái, thái độ giá, loại app, vai trò mua) nên chồng lấn; dùng như bộ giả thuyết thông điệp, không phải phân khúc loại trừ nhau. "
                 "Giọng đánh giá thiên trẻ và ngắn (0,7% tự nhận tuổi trẻ rõ ràng) nên không ước lượng được tuổi. Reddit chỉ có bài đăng; bộ truy vấn chứa “ipad”, “Apple Pencil”, “procreate” nên r/ipad có mặt nhiều (21/125).")
PHANKHUC = [
    ["S1 Người muốn tô bằng nét tay trên iPad (không tap-to-fill)",
     "Tô bằng nét với Apple Pencil, có blend/layer; đưa trang cozy hoặc trang riêng vào iPad; thử số trước khi mua marker",
     "Tap-to-fill, khó nhập trang riêng, cọ/màu bị khoá: 23/125 thread Reddit (0/23 nhắc marker, 2/23 nhắc pencil; 13 ở r/Coloring, 7 ở r/ipad); ở 4–5★ nhóm tô tự do: Pencil/iPad 2,3% (49/2.170), công cụ/cọ/blend 9,0% (195/2.170)",
     "So Lake, Pigment, Procreate trên r/Coloring, r/AdultColoring, r/ipad; mua trang số trên Etsy; thấy trang kiểu marker trên TikTok; 6 thread cầu nối marker nói dùng digital tạm vì marker đắt",
     "Colora (alcohol markers, Pencil), Pigment (POV bàn iPad), Color Pop (video quay iPad), Lake; Oakever cũng dùng khung iPad + Pencil",
     "Nhập trang riêng + nét tay/blend thật + cozy của creator in (từng thuộc tính đã có người giữ riêng lẻ)",
     "A: “Tô bằng nét tay thật, không phải bấm là đổ màu”; B: “Cảm giác marker trên iPad” — thử song song với S2",
     "Test (giả thuyết có điều kiện)", "Thấp–Trung bình"],
    ["S2 Người cần dịu đầu óc (stress, khó ngủ)",
     "10–30 phút yên tĩnh, thường buổi tối",
     "Thư giãn là chủ đề khen nhiều nhất ở 4–5★ nhóm tô tự do (21,7%, 471/2.170) và được xác nhận (Zen Color 218 so 6; Pigment 62 so 0); quảng cáo xen ngang ở nhóm tô theo số (63,3% đánh giá 1–2★ trong 90 ngày); “trước khi ngủ” chỉ 0,9% (T2)",
     "Tô buổi tối trên iPad/điện thoại; một số nhắc ADHD/lo âu (1,8%)",
     "Zen Color 100% góc calm_relax trong quảng cáo; Color Pop 79% self-care; Calm/Headspace/Finch",
     "“Yên tĩnh thật” ở nhóm tô theo số (không bị quảng cáo phá)",
     "“Tô để yên tĩnh, không áp lực” (lợi ích trải nghiệm, không hứa trị liệu); “không quảng cáo xen ngang” chỉ khi sản phẩm đúng 100%",
     "Test ngay", "Trung bình"],
    ["S3 Người nhạy thuê bao: sẵn trả nếu công bằng",
     "Tô digital mà không bị chặn mọi thứ; một lần hoặc gói rõ",
     "Nhắc khoá/giá ở 1–2★: 46,9% trong 90 ngày (121/258), ngang analog (51,6%); app thuê bao cứng 70,1% so với app lai/mới 27,8%; 4–5★ vẫn nhắc paywall (Lake 35,0%, Recolor 35,5%) nên có người dung nạp; 27 thread Reddit về thuê bao (11/2016–06/2026)",
     "So Lake với Pigment theo giá; bỏ sau dùng thử; chuyển sang Procreate (mua một lần), Sketchbook, ibisPaint",
     "Không ai nhắm trực tiếp; Color Pop bán gói tranh bằng xu, Colora gói $5,99 (một lần)",
     "Gói rõ ràng, huỷ một bước. Đánh đổi: app doanh thu cao nhất là app paywall cứng, khoá nhiều (Pigment #1, Lake #7, Infinity #16) và paywall cứng chuyển đổi 10,7% so với freemium 2,1% ở D35, nên “ít khoá” có thể kéo cài→trả xuống",
     "“Giá rõ ngay từ đầu, huỷ trong một bước” — đo cài→trả D7 và ARPU theo nhánh, không chỉ lượt cài",
     "Test song song (đánh đổi chưa biết)", "Thấp"],
    ["S4 Fan tô theo số / satisfying",
     "Hoàn thành tranh, cảm giác thành tựu, tay bận",
     "Quảng cáo dày (Pixel Art 70,9%, Happy Color 61,6%, Paint by Number 57,9% với n = 38 đánh giá 1–2★); “AI slop”; 10 thread Reddit tìm app không AI",
     "Dùng hằng ngày, chịu quảng cáo thưởng; một số mua gỡ ads $7,99–15",
     "Oakever (video cận cảnh tay + Pencil, “Find Your Inner Peace”), Happy Color (IP), Easybrain",
     "Lối thoát sang tô tự do",
     "“Tranh do hoạ sĩ vẽ, không AI” (chỉ khi quy trình sản xuất đúng và có bản ghi nguồn gốc)",
     "Theo sau", "Trung bình"],
    ["S5 Người mua giúp (cháu chọn app cho cụ, trẻ, quà iPad)",
     "App dễ, an toàn, không ads, không thuê bao rối",
     "Ads “scammy”, thuê bao, riêng tư (9 thread Reddit); nhắc quà tặng thật hiếm (33/6.977 đánh giá, đa số là quà trong app)",
     "Hỏi trên r/ipad, r/Coloring; “happy to buy it, but no ads”; mùa tặng iPad cuối năm",
     "Không ai nhắm trực tiếp trong mẫu",
     "Giai đoạn 25/12–11/01 (iPad mới)",
     "“Dễ cho người mới, không bất ngờ về phí” (thêm “không quảng cáo” chỉ khi đúng 100%)",
     "Explore (mùa lễ, nhỏ)", "Thấp–Trung bình"],
]

# ------------------------------------------------------------------ 4. LỜI HỨA
LOIHUA_HDR = ["Phân khúc", "Lời hứa nên test", "Bằng chứng cần hiển thị", "Điều kiện được phát ngôn (sản phẩm phải đúng)", "Ràng buộc"]
LOIHUA = [
    ["S1", "“Tô bằng nét tay thật, không phải bấm là đổ màu” / “Cảm giác marker trên iPad”",
     "Video quay màn hình 15–20 giây: nét Pencil có lực, blend, layer; so cạnh trang giấy",
     "Sản phẩm có chế độ tô tự do bằng nét và công cụ tương ứng; “nhập trang riêng” chỉ nêu khi tính năng có thật",
     "Không so sánh tên đối thủ trong quảng cáo; creator gắn nhãn tài trợ"],
    ["S2", "“Tô để yên tĩnh, không áp lực”",
     "Trải nghiệm thật: không interstitial, nhịp chậm; lợi ích thư giãn lấy từ đánh giá người dùng",
     "Nói “không quảng cáo xen ngang” chỉ khi app không có interstitial/banner nào; quảng cáo có thưởng cần kiểm với quy tắc chữ nội bộ",
     "Chỉ nói lợi ích trải nghiệm (thư giãn, sáng tạo); không “chữa/trị”, không số liệu y khoa (FTC, TikTok, Meta)"],
    ["S3", "“Giá rõ ngay từ đầu, huỷ trong một bước”",
     "Giá, kỳ gia hạn và ngày tính phí đầu tiên hiển thị trước nút trả tiền; luồng huỷ cùng kênh với lúc đăng ký",
     "“Trang miễn phí mỗi ngày” chỉ nêu khi kho có đủ trang miễn phí cho ít nhất một quý (≥90 trang) và được duy trì; “miễn phí” chỉ dùng dạng “free to start” khi có phần trả tiền",
     "ROSCA và luật gia hạn tự động cấp bang (NY, CA, NYC từ 01/10/2026); lưu bằng chứng đồng ý; chỉ báo chính là cài→trả D7/ARPU"],
    ["S4", "“Tranh do hoạ sĩ thật vẽ, không AI”",
     "Tên hoạ sĩ, video quy trình; kiểm toàn bộ thư viện trước khi nói",
     "Có bản ghi nguồn gốc cho toàn bộ tranh; một ảnh AI trong thư viện làm lời hứa sai (Cozy Home ghi “no AI” vẫn bị 4 cáo buộc); “vẽ tay” chỉ khi đúng từng tranh",
     "Giữ định vị tô màu; không tôn giáo/LGBTQ+/hôn nhân trong nội dung"],
    ["S5", "“Dễ cho người mới và cho ông bà”",
     "Onboarding ≤ 3 bước; trang miễn phí; giá hiển thị rõ",
     "“Không quảng cáo” chỉ khi đúng 100%",
     "Giữ định vị người lớn; COPPA (hiệu lực đầy đủ từ 22/04/2026); không remarketing trẻ dưới 13"],
]
LOIHUA_NOTE = ("Cả năm lời hứa phải qua brand-auditor và quy tắc chữ của sản phẩm trước khi vào quảng cáo hoặc listing; "
               "bằng chứng cho S1 hiện chỉ là 23 thread Reddit (T3) và một số chỉ báo đánh giá, nên S1 là giả thuyết có điều kiện, không phải lời hứa dẫn đầu mặc định.")

# ------------------------------------------------------------------ 4.2 KIỂM CHỨNG QUA ĐÁNH GIÁ
REVIEWBY_HDR = ["App", "Mô hình giá", "Hạng doanh thu iPad (bảng con, T1)", "1–2★ (n)", "Nhắc khoá/giá", "Tỉ lệ", "Cửa sổ đọc", "4–5★ nhắc khoá/giá"]
REVIEWBY = [
    ["Infinity", "Thuê bao cứng", "Lifestyle #16", "51", "48", "94,1%", "24/01–12/10/2026", "15/39 = 38,5%"],
    ["Recolor", "Thuê bao cứng", "Không có hạng top-100", "280", "230", "82,1%", "06/08/2023–11/10/2026", "54/152 = 35,5%"],
    ["Lake", "Thuê bao cứng", "Lifestyle #7", "146", "107", "73,3%", "31/12/2024–13/10/2026", "99/283 = 35,0%"],
    ["Pigment", "Thuê bao cứng", "Lifestyle #1", "132", "87", "65,9%", "07/01–13/10/2026", "84/299 = 28,1%"],
    ["Colorfy", "Thuê bao cứng", "Entertainment #87", "233", "118", "50,6%", "24/07/2023–13/10/2026", "35/200 = 17,5%"],
    ["Color Pop", "Lai (xu + thuê bao)", "Entertainment #11", "144", "49", "34,0%", "31/07–14/10/2026", "31/303 = 10,2%"],
    ["Cozy Home", "Lai/mới", "Không có hạng top-100", "30", "5", "16,7%", "28/11/2025–12/10/2026", "26/440 = 5,9%"],
    ["Color Goods", "Lai/mới", "Books #51", "41", "5", "12,2%", "24/11/2025–11/10/2026", "39/440 = 8,9%"],
    ["Colora", "Mới", "Lifestyle #21", "1", "1", "n = 1, không đọc được", "31/03–08/10/2026", "1/14, không đọc được"],
    ["**Nhóm tô tự do, toàn mẫu**", "", "", "1.058", "650", "61,4%", "11 ngày đến 3 năm tuỳ app", "384/2.170 = 17,7%"],
    ["**Nhóm tô tự do, 90 ngày (18/07–17/10)**", "", "", "258", "121", "46,9% (KTC 95% ≈40,8–53,0)", "cùng cửa sổ", "—"],
    ["**Analog Calm, Finch, Headspace, 90 ngày**", "", "", "225", "116", "51,6%", "cùng cửa sổ", "57/715 = 8,0%"],
    ["**Analog, toàn mẫu**", "", "", "533", "244", "45,8%", "—", "—"],
    ["**Thuê bao cứng (5 app) so với lai/mới (4 app), toàn mẫu**", "", "", "842 và 216", "590 và 60", "70,1% so với 27,8%", "—", "—"],
]
REVIEWBY_NOTE = ("Đánh giá App Store là mẫu tự chọn (≤500 đánh giá có chữ gần nhất mỗi app) với cửa sổ ngày rất khác nhau, nên tỉ lệ gộp 61,4% không so được với analog; so cùng cửa sổ 90 ngày thì nhóm tô tự do (46,9%) ngang analog (51,6%). "
                 "Chủ đề được đếm bằng bộ từ khoá (độ chính xác ước ≈90% khi đọc mắt, độ phủ chưa đo) và đếm cả lời khen có nhắc giá (4–5★: 17,7% ở nhóm tô tự do, 8,0% ở analog). "
                 "Tỉ lệ nhắc khoá cao đi cùng hạng doanh thu cao ở Pigment, Lake, Infinity và thấp ở app lai/mới chưa có hạng, nhưng không đơn điệu (Recolor 82,1% không có hạng top-100; Color Pop 34,0% có Entertainment #11): đó là tương quan trên 8 app, chưa kiểm soát tuổi và giá (T4).")

REVIEWCHK_HDR = ["App", "Lời hứa ở trang store Mỹ", "Mức nhắc trong đánh giá (n ≤ 500 mỗi app)", "Đọc thế nào"]
REVIEWCHK = [
    ["Lake", "Mở đầu bằng dùng thử/miễn phí", "142/500 đánh giá nhắc khoá (28%); 1–2★ 73,3%, 4–5★ 35,0%", "Nhắc nhiều ở cả khen và chê"],
    ["Pigment", "1 trang miễn phí mỗi ngày; 800+ trang cho người dùng free", "124/500 (25%); 1–2★ 65,9%, 4–5★ 28,1%", "Nhắc nhiều ở cả khen và chê"],
    ["Recolor", "3 trang mới miễn phí mỗi ngày", "164/500 (33%; mẫu 3 năm); 1–2★ 82,1%", "Nhắc nhiều (mẫu dài)"],
    ["Infinity", "Tải miễn phí (IAP mở khoá)", "40/110 (36%); 1–2★ 94,1% (48/51)", "Nhắc nhiều (mẫu nhỏ)"],
    ["Lake", "Tranh vẽ tay của hoạ sĩ độc lập", "18 xác nhận so với 2 phản bác", "Xác nhận nhẹ"],
    ["Pigment / Zen Color", "Thư giãn, giảm stress", "Pigment 62 so 0; Zen Color 218 so 6", "Xác nhận rõ"],
    ["Happy Color", "Miễn phí nhờ quảng cáo; gỡ quảng cáo $7,99 (hint ads còn)", "137/500 phản bác (27%)", "Có nhắc (quảng cáo vẫn nhiều)"],
    ["Happy Color", "Tranh do người thật vẽ", "12 khen so với 15 cáo buộc AI", "Lẫn lộn"],
    ["Color Pop", "Tạo tranh bằng AI", "22/500 chê AI (4,4%); 303/500 là 4–5★; 1–2★: 12,5% nhắc AI", "Phản ứng với AI nhỏ trong mẫu này"],
    ["Cozy Home", "Mọi tranh do hoạ sĩ vẽ, không AI", "3 xác nhận so với 4 cáo buộc AI (mẫu nhỏ)", "Lẫn lộn"],
    ["Pixel Art", "Hàng giờ thư giãn, không áp lực", "69 xác nhận so với 41 phản bác (quảng cáo)", "Xác nhận một phần"],
]
REVIEWCHK_NOTE = ("Hai bảng cho thấy lời hứa “miễn phí” của nhóm tô tự do được nhắc nhiều ở cả đánh giá khen và chê, lời hứa “thư giãn” được xác nhận ở hầu hết app nhưng bị quảng cáo phá ở nhóm tô theo số. "
                  "Lời hứa gắn với hành vi (không quảng cáo, không AI, giá rõ) dễ bị kiểm chứng nhất, nên phải khớp sản phẩm trước khi đưa vào quảng cáo.")

# phần còn lại
from content_plan import *   # noqa: E402,F401,F403
from content_ref import *    # noqa: E402,F401,F403
