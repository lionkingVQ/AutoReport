# Báo cáo tổng hợp hiện trạng website Migii TOPIK và Migii HSK

> ⚠️ **Đã có bản final thay thế:** [[reports/design-reviews/2026-10-21-migii-website-bao-cao-final-jlpt-topik-hsk.md]]. Một số số liệu và nhận định trong file này đã được đính chính, xem mục 9 của bản final.

> **Ngày:** 2026-10-21
> **Phạm vi:**
> - topik.migii.net
> - hsk.migii.net (và site phụ hsk-vocab.migii.net)
> - Mobile (375px) và desktop
>
> **Đi kèm (JLPT):** [[reports/design-reviews/2026-10-21-jlpt-website-bao-cao-tong-hop-hien-trang.md]]. Báo cáo này dùng **cùng khung đánh giá** để so sánh được ba sản phẩm.
>
> **Nguồn số liệu:**
> - Duyệt trực tiếp ngày 21/10/2026
> - GA4 TOPIK và HSK, Q3/2026 (01/07–30/09)
> - Power BI BusMetrics 9T/2026 và Q3/2026
> - Mã nguồn JS công khai của trang
>
> **Giới hạn:** không tạo tài khoản và không thanh toán thử. TOPIK bắt đăng nhập trước mọi bài thi, nên **chưa xem được màn làm bài và màn kết quả của TOPIK**. Với HSK đã vào được màn bắt đầu bài thi nhưng chưa làm hết bài.

---

## 0. Tóm tắt cho lãnh đạo

**Ba website dùng chung một nền tảng** (Angular, cùng component đăng nhập, paywall, popup và smart banner), nên **phần lớn lỗi của JLPT cũng có ở TOPIK và HSK**. Ưu điểm của việc này là sửa một lần thì áp dụng được cho cả ba.

Điểm khác nhau nằm ở chỗ đặt cổng đăng nhập và mức hoàn thiện của từng site:

| | **JLPT** | **TOPIK** | **HSK** |
|---|---|---|---|
| Điểm UX (/50) | 26 | **24** | **29** |
| Web users Q3 (thật) | ~190K | ~22K | ~29K (17,7K site chính + 11,5K hsk-vocab) |
| Doanh thu web 9T/2026 | 703M · 991 đơn | **461M · 587 đơn** | 167M · 246 đơn |
| % web / tổng doanh thu | 5,5% | **11,8%** | 8,1% |
| Doanh thu web Q3 / user web | ~1,3K VND | **~6,0K VND** | ~2,2K VND |
| Khách thi thử không cần đăng nhập? | ✅ Có | ❌ **Không**, kể cả mini test miễn phí | ✅ Có (có nút "Tiếp tục không cần đăng nhập") |
| Paywall → màn thanh toán (web) | 4,8% | **16,3%** | 10,7% |
| Paywall → đơn (web, Q3) | 1,8% | **3,8%** | 3,3% |
| Đăng nhập | Icon nhỏ, 2 modal riêng | Giống JLPT | ✅ **Gộp đăng nhập và đăng ký, nút Google có chữ, nhập email trước** |
| Ngôn ngữ | 12 (không có `ja`) | 12 (có `ja`, `th`, `zh-TW`, `ko`) | **Chỉ `vi`** (có `en` nhưng không khai báo hreflang; các ngôn ngữ khác hiện tiếng Việt) |
| Meta/TikTok Pixel | ❌ | ❌ | ❌ |
| AdSense trên web | Có | Có | Không |
| Tốc độ tải (load) | ~10,6s | ~7,2s | ~2,2s |

**Nhận định chính:**

1. **TOPIK chuyển đổi tốt nhất nhưng bị hụt ở đầu phễu.** Người dùng web TOPIK có ý định mua rất cao: doanh thu trên mỗi user cao gấp ~4,6 lần JLPT, và paywall → thanh toán là 16,3%. Nhưng **mọi bài thi đều bắt đăng nhập**, nên website gần như không thu hút được người mới. Trong quý chỉ có khoảng 1.050 user bắt đầu bài full test, trên tổng 22K user.
2. **TW là thị trường "Dominance" của TOPIK nhưng web bán được 0 đơn** (100% doanh thu TW qua IAP). Luồng chuyển khoản "bank" thiết kế cho VN/KR không phù hợp với user TW. Chuyện này đã được nêu ở [[reports/analysis/2026-10-08-topik-taiwan-payment-check.md]].
3. **HSK có UX tốt nhất trong ba site,** nhưng **chỉ có tiếng Việt.** 9T/2026 web HSK có 239 trên 246 đơn đến từ VN. Điều này mâu thuẫn trực tiếp với hướng "HSK push quốc tế 2027" trong STRATEGY_4M (§5.2).
4. **Popup quá dày ở HSK:** popup sale hiện với **58% user web** (16,9K / 29K), lại có thêm 2 banner khuyến mãi xếp chồng ở trang đề thi. Popup này còn **khuyến khích chuyển khoản thủ công** ("-5% chuyển khoản").
5. **Event mua trên GA4 sai ở cả hai site, theo hai hướng ngược nhau:**
   - TOPIK ghi được 116 event so với 159 đơn thật, tức **thiếu 27%**.
   - HSK ghi được 429 event so với 104 đơn thật, tức **thừa gấp 4,1 lần** (nhiều khả năng event bị bắn trùng).
   - Cả hai đều có `activeUsers = 0`, tức event không gắn với phiên của user. Hệ quả là không dùng được để tối ưu quảng cáo.

**Khuyến nghị:**
- **Làm một lần cho cả ba site:** sửa nền tảng chung (pixel, event mua phía server, checkout không bắt đăng nhập trước, cổng thanh toán tự kích hoạt, popup).
- **TOPIK:** gỡ bắt đăng nhập ở mini test và đề miễn phí. Đây là thay đổi có tác động lớn nhất mà công sức nhỏ nhất trong cả ba site.
- **HSK:** làm bản tiếng Anh/Indonesia và thanh toán quốc tế trước khi đầu tư Ads ngoài VN.

---

## 1. Hiện trạng theo số liệu

### 1.1 Traffic web (GA4, Q3/2026)

| Chiều | TOPIK | HSK |
|---|---|---|
| Users | ~22K (desktop 14,2K · mobile 7,3K) | site chính 17,7K (desktop 14K · mobile 3,6K) + **hsk-vocab 11,5K (90% mobile, 75% engaged)** |
| Kênh | Direct 11,5K · Organic Search 8,2K · Referral 1,2K · Paid ~0 | Direct 15,9K · Organic Search 11,2K · Referral 1,6K · Paid 0 |
| Quốc gia | VN 13,3K · **KR 3,3K** · TW 1,2K · ID 540 · JP 484 | **VN 26,5K (~90%)** · ID 707 · US 379 · JP 335 |
| Bot | Không thấy dấu hiệu bất thường | Không thấy dấu hiệu bất thường |
| Host dev lẫn vào GA4 | topik-web-dev, localhost, 192.168.x, migii-topik.local | localhost, hsk-vocab-dev |

### 1.2 Doanh thu web (Power BI, 9T/2026)

**TOPIK:** Total 3.919M · IAP 933M (23,8%) · Purchase Mobile 2.443M (62,3%) · **Purchase Web 461M (11,8%)** · Admob 83M. Web có 587 đơn, riêng Q3 là 159 đơn (132M).

| Quốc gia | Purchase Web | Đơn | AOV web | AOV app | % IAP | % Purchase Mobile | % Web |
|---|---:|---:|---:|---:|---:|---:|---:|
| 🇻🇳 VN | 357,5M | 449 | 796K | 790K | 6,3% | 79,5% | 14,2% |
| 🇰🇷 KR | 72,9M | 96 | 759K | 685K | 34,3% | 55,2% | 10,6% |
| 🇺🇸 US | 12,2M | 14 | 874K | 862K | 67,0% | 15,9% | 17,1% |
| 🇮🇩 ID | 4,2M | 12 | 351K | 346K | 26,8% | 60,9% | 12,3% |
| 🇹🇼 **TW** | **0** | **0** | — | 793K | **100%** | 0% | 0% |
| 🇹🇭 TH | 0 | 0 | — | 596K | 100% | 0% | 0% |
| 🇯🇵 JP | 0,4M | 1 | — | 505K | 81,0% | 17,9% | 1,1% |

**HSK:** Total 2.064M · IAP 377M (18,3%) · Purchase Mobile 1.466M (71,0%) · **Purchase Web 167M (8,1%)** · Admob 55M. Web có 246 đơn, riêng Q3 là 104 đơn (63,5M).

| Quốc gia | Purchase Web | Đơn | AOV web | AOV app |
|---|---:|---:|---:|---:|
| 🇻🇳 VN | 162,6M | 239 | 680K | 642K |
| Các nước còn lại | ~4,2M | 7 | — | — |

Ở các thị trường ngoài VN (JP, KR, US, UK, DE, TH), HSK gần như 100% bán qua IAP.

### 1.3 Phễu mua hàng trên web (GA4 + Power BI, Q3/2026)

| Bước | TOPIK | HSK (site chính) | JLPT (tham chiếu) |
|---|---:|---:|---:|
| Users web | ~22K | ~17,7K (+11,5K hsk-vocab) | ~317K (~190K thật) |
| Popup sale hiện ra | 4.401 (20%) | **16.861 (58% tổng user web)** | 68.835 (22%) |
| Xem paywall | 4.144 | 3.185 | 19.560 |
| Bấm chọn gói | 774 (18,7%) | 476 (14,9%) | 2.171 (11,1%) |
| Popup đăng nhập | 3.611 | 4.188 (lời mời đăng nhập, **có nút bỏ qua**: 2.329 bỏ qua, 1.654 đăng nhập) | 4.394 |
| **Vào màn thanh toán** | **676 (16,3%)** | **340 (10,7%)** | 934 (4,8%) |
| Chọn phương thức | 261 | chuyển khoản 340 · PayPal 46 | 1.301 |
| **Đơn thực tế (Power BI)** | **159 (3,8% số người xem paywall)** | **104 (3,3%)** | 344 (1,8%) |
| `purchase` GA4 | 116 event, 0 user | 429 event, 0 user | 80 user |

**Mức sử dụng sản phẩm trên web:**
- **TOPIK:** dùng nhiều nhất là Lý thuyết từ vựng (6,2K user) và ngữ pháp (2,5K). Luyện nghe/đọc theo dạng bài có 1–3,6K user. Full test thì ít: TOPIK II 522, TOPIK I 528 người bắt đầu. Lộ trình có 2K user bấm bắt đầu.
- **HSK:** thi thử full test có 9K user xem, 3,6K bắt đầu, 1,8K xem kết quả. Riêng **hsk-vocab (Hangen)** có onboarding sâu: 7,7K user vào, 3,9K làm bài test từ gốc.

---

## 2. Vấn đề chung của nền tảng (cả JLPT, TOPIK và HSK)

Các mã trong ngoặc tham chiếu tới báo cáo JLPT. Mục **"Có ở"** cho biết site nào gặp lỗi này.

| ID | Vấn đề | Có ở | Mức | Công sức |
|---|---|---|:-:|:-:|
| P1 | Không có Meta Pixel / TikTok Pixel (A1) | JLPT · TOPIK · HSK | 🔴 | S |
| P2 | Event `purchase` sai: thiếu (JLPT −77%, TOPIK −27%) hoặc thừa (HSK ×4,1), không gắn với user (A2) | JLPT · TOPIK · HSK | 🔴 | M |
| P3 | Bắt đăng nhập trước khi xem bước thanh toán (C1) | JLPT · TOPIK · HSK | 🔴 | M |
| P4 | Thanh toán chủ yếu là PayPal và chuyển khoản thủ công, Premium không kích hoạt ngay (B1, B2). HSK còn khuyến khích chuyển khoản bằng ưu đãi "-5%" | JLPT · TOPIK · HSK | 🔴 | L |
| P5 | Popup sale hiện ngay khi vào trang, **kể cả trên trang `/upgrade`** (D1, F2) | JLPT · HSK (TOPIK không thấy popup trong phiên duyệt) | 🔴 | S |
| P6 | Đề hoặc nội dung bị khoá dẫn tới **đăng nhập**, không dẫn tới **paywall** (C2) | JLPT · TOPIK | 🟠 | S |
| P7 | `<h1>` rỗng hoặc không có, `og:image` là favicon | JLPT · TOPIK · HSK | 🟡 | S |
| P8 | Smart banner và CTA dùng **Firebase Dynamic Links** (`*.page.link`), dịch vụ Google đã thông báo ngừng (F6) | JLPT · TOPIK · HSK | 🟠 | M |
| P9 | Testimonial cũ và lặp lại: JLPT 2024 · TOPIK 01/2024 (3 người lặp 3 lần) · HSK **2022** | JLPT · TOPIK · HSK | 🟡 | S |
| P10 | Gạch giá −50% thường trực, nhãn "Voucher xxk" khó hiểu (D4) | JLPT · TOPIK · HSK | 🟠 | S |
| P11 | Host dev/localhost gửi dữ liệu vào GA4 production (A4) | JLPT · TOPIK · HSK | 🟡 | S |
| P12 | Tiêu đề trang không đổi theo route (TOPIK `/upgrade` và `/mock-test` đều chỉ là "Migii TOPIK") (G4) | JLPT · TOPIK | 🟡 | S |
| P13 | Không có trang hay email xác nhận sau khi mua, không gợi ý tải app *(chưa kiểm chứng)* (B4) | JLPT · TOPIK · HSK | 🟠 | S |

---

## 3. Vấn đề riêng của Migii TOPIK

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| T1 | **Mọi bài thi đều bắt đăng nhập**, kể cả mini test 30 phút và các đề không có khoá | Bấm "Bắt đầu" ở "Topik I – 1" (mini) và "Topik II – 1" (full) đều hiện "Đăng nhập để sử dụng tính năng này". Chỉ ~1.050 user bắt đầu full test trên 22K user | Cho khách thi mini test và các đề miễn phí không cần tài khoản (như JLPT/HSK). Chỉ yêu cầu đăng nhập khi lưu kết quả hoặc xem giải thích | 🔴 | S |
| T2 | **TW không có đơn web nào,** 100% doanh thu TW đi qua IAP, trong khi TW là thị trường "Dominance" | Power BI 9T: TW 0 đơn web. Luồng bank cho TW đã được ghi nhận là không phù hợp | Thêm thẻ, LINE Pay, JKOPay cho TW. Ẩn thông tin chuyển khoản VN/KR với user TW | 🔴 | M |
| T3 | **CTA duy nhất ở trang chủ dẫn sang app**, không dẫn vào web | "Trải nghiệm ngay!" ở y = 2.339px (~2,9 màn hình) trỏ tới `migiitopik.page.link/website` | CTA ở màn hình đầu, dẫn vào mini test trên web. Link app để ở vị trí phụ | 🔴 | S |
| T4 | Smart banner "Mở" luôn trỏ tới **App Store bản US** (`apps.apple.com/us/...`), kể cả với user Android và user VN | Thuộc tính href của smart banner | Phân luồng theo hệ điều hành và quốc gia, hoặc dùng deep link thông minh | 🟠 | S |
| T5 | Màn hình đầu: banner "Cày đề chuẩn – bứt điểm cao – 854K" bị cắt chữ. Tiêu đề lẫn ngôn ngữ: "Lộ trình nhanh 3 tháng để học ngôn ngữ **mastery**!" | Ảnh chụp mobile và desktop | Viết lại tiêu đề giá trị bằng tiếng Việt, có CTA | 🟠 | S |
| T6 | **Paywall mở đầu bằng carousel "Tính năng sắp ra mắt"** (Chatlive, Động từ bất quy tắc, Quét phiếu…) | Phần đầu trang `/upgrade` | Mở đầu bằng giá trị đang có (kho đề, giải thích, lộ trình) và kết quả học. Đưa tính năng sắp ra mắt xuống dưới | 🟠 | S |
| T7 | **Lỗi layout mobile ở trang đề thi:** tab "Full/Mini/Hard test" bị xuống dòng, chip "Bài thi ngắn 30…" tràn khỏi màn hình. Trang rộng 438px trên màn 375px. Popup đăng nhập bị lệch khung, chữ bị cắt | `scrollWidth = 438` | Sửa responsive, không để tràn ngang | 🟠 | S |
| T8 | **3 đề "Tham khảo" chính thức (102A, 96A, 91A) bị khoá nhưng nằm đầu danh sách** và vẫn có nút "Bắt đầu" giống đề miễn phí | Danh sách TOPIK I và II | Ghi nhãn "Premium", đưa đề miễn phí lên đầu, hoặc mở miễn phí một phần đề tham khảo làm mồi | 🟡 | S |
| T9 | Không có Apple Sign-in hiển thị rõ: icon Google và Apple nhỏ, tải chậm (giống JLPT) | Modal đăng nhập | Dùng component đăng nhập của HSK (xem H-tốt) | 🟠 | S |
| T10 | AdSense chạy trên web, trang tải ~7,2s / 2,6MB / 115 request | Đo trong phiên duyệt | Tắt AdSense ở landing, paywall và màn kết quả. Tối ưu tốc độ tải | 🟠 | M |
| T11 | Không có bản tiếng Hàn đầy đủ cho người Việt ở Hàn: `ko` có tồn tại nhưng title chỉ là "Migii TOPIK" | curl `/ko/` | Kiểm tra lại nội dung `ko`. Với user ở KR thì dùng `vi` kèm thanh toán KR | 🟡 | S |

---

## 4. Vấn đề riêng của Migii HSK

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| H1 | **Web chỉ có tiếng Việt.** `hreflang` chỉ khai báo `vi`. Có `/en/` nhưng không khai báo. Các bản `/id/`, `/zh-Hant/`, `/th/`, `/ko/`, `/ja/` vẫn hiện tiếng Việt (`lang="vi"`) | curl theo từng ngôn ngữ. Power BI: 239/246 đơn web là VN | Ưu tiên `en` và `id` (ID 707 user web, thị trường IAP HSK lớn thứ hai), khai báo hreflang, thanh toán quốc tế. **Điều kiện trước** cho "HSK push quốc tế 2027" (STRATEGY_4M §5.2) | 🔴 | L |
| H2 | **Popup và banner sale quá dày:** popup hiện với 58% user web. Trang đề thi xếp chồng 2 banner ("Ưu đãi giảm sốc −50% −5% chuyển khoản" và "Sale combo ôn thi – Tăng 86% khả năng đỗ HSK"). Popup hiện cả trên `/upgrade` và không đóng được bằng phím Esc | GA4 `popup_scr_view` 16.861 user. Ảnh chụp | Mỗi phiên tối đa 1 popup, không hiện ở `/upgrade`. Gộp thành 1 banner | 🔴 | S |
| H3 | **Nút "Trải nghiệm ngay!" bị ẩn trên mobile:** ở bản mobile của trang chủ không có CTA nào trong nội dung trước footer (y ≈ 5.069px) | DOM: phần tử "Trải nghiệm ngay!" có `offsetParent = null` | Hiện CTA trên mobile, đưa lên màn hình đầu | 🔴 | S |
| H4 | **Paywall có 6 thẻ giá** (Premium ×3 và miA ×3), hai tab "Premium/miA" khó nhận ra. **Gói Trọn đời 629K chỉ hơn gói 1 năm 559K có 70K**, nên gói 1 năm gần như vô nghĩa. Header cột miA trong bảng so sánh bị trống | Trang `/upgrade` | Chọn một gói làm "neo" rõ ràng, giải thích miA (AI chấm viết) bằng một câu, sửa bảng so sánh | 🟠 | M |
| H5 | Gói miễn phí liệt kê cả "Loại bỏ quảng cáo" và "Truy cập toàn bộ kho bài tập và xem giải thích", nhưng không rõ đó là quyền lợi đang có hay không có (biểu tượng ✓/✗ không rõ) | Nội dung trang `/upgrade` | Dùng ✓/✗ rõ ràng, hoặc chỉ liệt kê những gì gói miễn phí có | 🟡 | S |
| H6 | **Số liệu không nhất quán** trên trang đề thi: "Đề mô phỏng 0/100", "Hơn 1,000 đề…", "12 / 80". Layout của dòng "Hơn 1,000" bị vỡ cột | Trang `/hsk-3/mock-test` | Thống nhất số liệu, sửa layout | 🟡 | S |
| H7 | **Tràn ngang trên mobile** ở trang đề và màn bắt đầu thi: chữ "Thí sinh có thể xem đáp án và giải thích trong quá t…" bị cắt, link "Tiếp tục không cần đăng nhập" cũng bị cắt chữ | `scrollWidth = 395` trên 375 | Sửa responsive | 🟠 | S |
| H8 | Tuyên bố không có nguồn: "Tăng 86% khả năng đỗ HSK" | Banner | Ghi nguồn hoặc bỏ | 🟡 | S |
| H9 | Footer: link YouTube trỏ tới kênh **@migii-luyenthijlpt** (kênh của JLPT) | Danh sách link | Sửa thành kênh của HSK | 🟡 | S |
| H10 | `hsk-vocab.migii.net` (Hangen) có 11,5K user mobile, engagement 75%, nhưng là một site tách rời | GA4 hostName | Đặt CTA từ Hangen sang thi thử/paywall HSK, dùng chung tài khoản, đo phễu chéo giữa hai site | 🟠 | M |
| H11 | Event `purchase` bị đếm thừa gấp 4,1 lần (429 event so với 104 đơn) | GA4 so với Power BI | Bắn event một lần duy nhất từ server, chống trùng bằng `transaction_id` | 🔴 | S |

### Những điểm HSK làm tốt (nên đưa sang JLPT và TOPIK)

- **Màn đăng nhập/đăng ký gộp một:** nút "Đăng nhập bằng Google" có chữ, nhập email trước rồi bấm "Tiếp tục" (identifier-first), dòng ghi chú điều khoản ngắn gọn.
- **Lời mời đăng nhập mềm khi vào đề:** "Đăng nhập để lưu tiến trình học" kèm **"Tiếp tục không cần đăng nhập"**. Có 2.329 user chọn bỏ qua và vẫn được làm bài.
- **Nhãn "Premium – Chưa mở khoá" rõ ràng** trên từng đề.
- **Chế độ luyện tập và "Thi thử như thi thật"** có công tắc chuyển đổi, kèm lưu ý trước khi làm bài.
- **Tốc độ tải nhanh nhất** trong ba site (~2,2s), không có AdSense.
- **Footer đầy đủ chính sách** (thanh toán, hoàn tiền, bảo mật, vận chuyển), có đăng ký với Bộ Công Thương và DMCA.

---

## 5. Chấm điểm UX theo heuristic

| Heuristic | JLPT | TOPIK | HSK |
|---|:-:|:-:|:-:|
| Hiển thị trạng thái hệ thống | 2 | 2 | 3 |
| Khớp với thực tế người dùng | 3 | 2 | 3 |
| Quyền kiểm soát của người dùng | 2 | 2 | 2 |
| Nhất quán và tiêu chuẩn | 3 | 3 | 3 |
| Phòng tránh lỗi | 2 | 2 | 3 |
| Nhận biết thay vì ghi nhớ | 3 | 3 | 3 |
| Linh hoạt và hiệu quả | 2 | 2 | 3 |
| Thẩm mỹ, tối giản | 3 | 2 | 2 |
| Giúp người dùng xử lý lỗi | 3 | 3 | 3 |
| Trợ giúp | 3 | 3 | 4 |
| **Tổng /50** | **26** | **24** | **29** |

**Lý do TOPIK thấp nhất:** bắt đăng nhập trước mọi bài thi, CTA dẫn sang app, paywall quảng bá tính năng chưa có, layout mobile bị tràn.

**Lý do HSK cao nhất:** luồng đăng nhập và vào đề tốt, site nhanh. Nhưng HSK bị trừ nặng ở mục tối giản vì popup và banner quá dày.

---

## 6. Lộ trình sửa đề xuất

| Đợt | Thời gian | Nền tảng chung (cả 3 site) | TOPIK | HSK |
|---|---|---|---|---|
| **Đợt 0 — Sửa nhanh** | Tuần 1 | Bỏ popup trên `/upgrade` (P5) | **T1 gỡ bắt đăng nhập ở mini test và đề miễn phí** · T3 CTA vào web · T7 sửa layout | H2 giảm popup và banner · H3 hiện CTA trên mobile · H7, H9 |
| **Đợt 1 — Đo lường** | Tuần 1–2 | P1 pixel · P2 event `purchase` server-side chống trùng · P11 lọc host dev | — | H11 |
| **Đợt 2 — Thanh toán** | Tuần 2–4 | P4 cổng tự kích hoạt (VietQR, thẻ…) · P13 trang sau khi mua | **T2 thanh toán TW** (thẻ, LINE Pay, JKOPay) | Bỏ ưu đãi "-5% chuyển khoản" khi đã có QR tự động |
| **Đợt 3 — Funnel** | Tuần 3–5 | P3 checkout không bắt đăng nhập trước · P6 đề khoá dẫn tới paywall · **chuyển component đăng nhập của HSK sang JLPT và TOPIK** · P8 deep link mới | T6 paywall · T8 · T9 · T10 | H4 paywall 6 gói · H5 · H6 · H10 nối Hangen với HSK |
| **Đợt 4 — Quốc tế hoá** | Q4/2026–Q1/2027 | P7, P9, P10, P12 | T11 | **H1 bản `en`/`id` + thanh toán quốc tế** (điều kiện cho HSK push quốc tế 2027) |

---

## 7. KPI theo dõi

| KPI | TOPIK (baseline Q3) | HSK (baseline Q3) | Mục tiêu sau Đợt 3 |
|---|---:|---:|---:|
| Bắt đầu thi / user web | ~4,8% (1.050 / 22K) | ~20% (3,6K / 17,7K) | TOPIK ≥ 15% |
| Paywall → màn thanh toán | 16,3% | 10,7% | ≥ 25% |
| Paywall → đơn | 3,8% | 3,3% | ≥ 5% |
| Đơn web TW (TOPIK) | 0 | — | ≥ 20 đơn/quý |
| Đơn web ngoài VN (HSK) | 7 / 9 tháng | — | ≥ 30 đơn/quý sau khi có `en`/`id` |
| Tỷ lệ user thấy popup | 20% | 58% | ≤ 15% |
| GA4/CAPI `purchase` khớp với Power BI | 73% | 412% | 95–105% |

---

## 8. Kết luận theo từng sản phẩm

- **TOPIK:** đã có tệp user web chất lượng nhất và chuyển đổi tốt nhất. Vấn đề chính là **cổng đăng nhập chặn ngay đầu phễu** và **TW không có cách thanh toán phù hợp**. Sửa T1 và T2 là có thể tăng doanh thu web mà chưa cần chạy quảng cáo.
- **HSK:** nền UX tốt nhất, nên dùng làm **mẫu chung cho cả ba site** (luồng đăng nhập, lời mời đăng nhập mềm, nhãn Premium). Vấn đề chính là **chỉ phục vụ được người Việt** và **làm phiền bằng popup**. Trước khi đầu tư HSK ra quốc tế (2027) cần có bản tiếng Anh/Indonesia và thanh toán quốc tế.
- **Chung:** khoảng 13 lỗi nền tảng có ở cả ba site. Nên giao cho **một đội web chung** sửa một lần, thay vì mỗi sản phẩm tự sửa riêng.
