# Báo cáo tổng hợp hiện trạng website Migii JLPT

> ⚠️ **Đã có bản final thay thế:** [[reports/design-reviews/2026-10-21-migii-website-bao-cao-final-jlpt-topik-hsk.md]]. Một số số liệu và nhận định trong file này đã được đính chính, xem mục 9 của bản final.

> **Ngày:** 2026-10-21
> **Phạm vi:** jlpt.migii.net (vi/en/zh-Hant/ja), blog migii.net, cả mobile (375px) và desktop (1366px)
> **Gộp từ hai báo cáo:**
> - [[reports/marketing/2026-10-21-jlpt-website-audit-chay-ads-web.md]] — góc nhìn kỹ thuật, đo lường, thanh toán, khả năng chạy Ads
> - [[reports/design-reviews/2026-10-21-jlpt-web-ux-ui-luong-mua-hang.md]] — góc nhìn UX/UI và các luồng dẫn đến mua hàng
>
> **So sánh với TOPIK và HSK:** [[reports/design-reviews/2026-10-21-topik-hsk-website-bao-cao-tong-hop-hien-trang.md]]
> **Liên quan:** [[reports/marketing/2026-10-21-jlpt-web-to-app-danh-gia-va-de-xuat-test.md]] · review trước đó [[reports/design-reviews/2026-04-11-jlpt-web-landing-review.md]]
>
> **Nguồn số liệu:**
> - Duyệt trực tiếp website ngày 21/10/2026
> - GA4 JLPT, Q3/2026 (01/07–30/09)
> - Power BI BusMetrics 9T/2026
> - Mã nguồn JS công khai của trang

---

## 0. Tóm tắt cho lãnh đạo

**Kết luận:** website JLPT có **sản phẩm lõi tốt**, nhưng **lớp bán hàng và hạ tầng chuyển đổi chưa đạt chuẩn**. Vì vậy website **chưa sẵn sàng nhận traffic quảng cáo trả tiền**.

- **Sản phẩm lõi tốt:** kho đề lớn, cho thi ngay không cần tài khoản, chấm điểm theo từng kỹ năng.
- **Lớp bán hàng chưa đạt:** popup chen ngang, bắt đăng nhập sai chỗ, paywall chung chung, thanh toán thủ công, không đo được giao dịch.

| Chỉ số | Giá trị |
|---|---|
| Điểm UX (10 heuristic Nielsen) | **26/50 (≈ 4,5/10)** |
| Doanh thu web 9T/2026 | 703M VND · 991 đơn · 5,5% doanh thu JLPT. Có được hoàn toàn từ traffic tự nhiên |
| Traffic web Q3 | ~317K user, trong đó ~39% là traffic rác từ CN/HK. Desktop chiếm 66% |
| Paid traffic vào web | 36 user/quý, tức gần như chưa có |
| Xem paywall → vào màn thanh toán | **4,8%** trên web, so với 28% trên app Android |
| Lượt mua trên web theo GA4 | **92% đến từ desktop**. Mobile web gần như không bán được |
| GA4 ghi nhận được bao nhiêu đơn thật | 80 / 344 đơn (23%) |
| Số lỗi phát hiện | **54 lỗi**: 15 🔴 nghiêm trọng · 24 🟠 cao · 15 🟡 trung bình, cộng 1 điểm chưa kiểm chứng (C6) |

**5 vấn đề lớn nhất cần giải quyết trước:**
1. **Không đo được giao dịch:** không có Meta/TikTok Pixel, và event mua bị ghi thiếu 77%.
2. **Bắt đăng nhập trước khi thanh toán:** chỉ 4,8% người xem paywall vào được màn thanh toán.
3. **Thanh toán thủ công:** chỉ có PayPal hoặc chuyển khoản tự copy số tài khoản, Premium không kích hoạt ngay.
4. **Bỏ phí màn kết quả thi:** đây là khoảnh khắc dễ bán nhất. Màn này hiện có giấy báo điểm giả ghi ngày 2024, lỗi hiển thị số, và một thẻ upsell chung chung che lên.
5. **Mobile web gần như không bán được:** popup chồng lớp, không có CTA ở màn hình đầu, trang tải ~10,6 giây.

**Hai lỗi đã nêu ở review 04/2026 vẫn chưa sửa:** không có CTA ở màn hình đầu, và phần video vẫn hiện "Video loading…".

**Khuyến nghị:** sửa các lỗi 🔴 theo 3 đợt (khoảng 4–5 tuần). Sau đó test quảng cáo theo mô hình **web-first**: thi thử ngắn → kết quả cá nhân hoá → paywall → thanh toán tự kích hoạt → gợi ý tải app.

---

## 1. Hiện trạng theo số liệu

### 1.1 Traffic web (GA4, Q3/2026)

| Chiều | Số liệu | Nhận xét |
|---|---|---|
| Hostname | jlpt.migii.net 205K user · migii.net (blog) 144K user | Blog nằm ở domain riêng và là nguồn vào lớn |
| Kênh | Organic Search 167K (60% engaged) · Direct 154K (26% engaged) · Paid 36 | Sống nhờ SEO. Direct có engagement thấp bất thường |
| Thiết bị | Desktop 220K · Mobile 110K · Tablet 5K | Ads Meta/TikTok gần như 100% là mobile |
| Quốc gia | CN 85,8K (10% engaged) · ID 47K · VN 41K · HK 38,6K (26% engaged) · JP 35K · IN 14K · TW 9,7K | CN/HK có dấu hiệu bot. Nhóm có traffic thật là ID/VN/JP |
| Host lạ trong property | localhost, jlpt-web-dev, jopt-webdev, translate.goog | Dữ liệu dev đang lẫn vào GA4 production |

### 1.2 Doanh thu web (Power BI, 9T/2026)

| Quốc gia | Purchase Web | Đơn | AOV web | AOV app | % web / doanh thu đã trả phí |
|---|---:|---:|---:|---:|---:|
| Indonesia | 145,4M | 349 | 417K | 424K | 8,5% |
| Vietnam | 141,6M | 243 | 583K | 765K | 14,0% |
| United States | 100,6M | 84 | 1.197K | 863K | 11,4% |
| Japan | 100,0M | 110 | 909K | 750K | 3,3% |
| Taiwan | 21,2M | 22 | 962K | 685K | 1,1% |
| **Tổng** | **703M** | **991** | ~710K | — | 5,5% |

**Nhận định:** ở JP, TW và US, khách mua trên web chọn gói dài hơn, nên AOV cao hơn app 21–40%. Theo tháng, doanh thu web tăng vọt vào **T6** (126M, 259 đơn), đúng mùa thi tháng 7.

### 1.3 Phễu mua hàng

| Bước (web, Q3/2026) | Toàn web | Desktop |
|---|---:|---:|
| Lượt truy cập đầu tiên | ~317K | 191.443 |
| Bắt đầu thi full test | 21.376 | 10.870 |
| Xem kết quả thi | 10.288 | 7.301 (67% số người bắt đầu) |
| Xem paywall | 19.560 | 10.895 |
| Bấm chọn gói | 2.171 (11%) | — |
| Hiện popup đăng nhập → bấm đăng nhập | 4.394 → 2.347 | 2.676 → 1.404 |
| **Vào màn thanh toán** | **934 (4,8% số người xem paywall)** | 748 (6,9%) |
| Chọn ngân hàng trong nước / nước ngoài / PayPal / QR | 540 / 440 / 321 / 10 | — |
| Bấm "đã chuyển khoản" | 22 | — |
| `purchase` (GA4) | 80 | 74 |
| **Đơn thực tế (Power BI, T7–T9)** | **344** | — |

**Các nguồn dẫn vào paywall:**

| Điểm chạm | Users |
|---|---:|
| Popup sale | 68.835 lượt xem, 7.757 lượt bấm (11%) |
| Nút Nâng cấp trên header | 6.771 |
| Màn "mở khoá" nội dung bị khoá | 5.337 |
| Gói giá ở cuối trang chủ | 636 |

---

## 2. Danh sách vấn đề (đã gộp và loại trùng)

Mức độ:
- 🔴 chặn chuyển đổi, hoặc chặn việc chạy Ads
- 🟠 làm giảm chuyển đổi rõ rệt
- 🟡 ảnh hưởng đến lòng tin, SEO hoặc chất lượng

Công sức: S = dưới 3 ngày dev · M = 1–2 tuần · L = 2–4 tuần

### A. Đo lường và tracking

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| A1 | Không có pixel quảng cáo | Chỉ có GA4, GTM, AdSense, Firebase. Không có `fbq` (Meta) hay `ttq` (TikTok), kể cả trên blog | Meta Pixel + Conversions API (CAPI), TikTok Pixel + Events API, dùng chung `event_id` | 🔴 | S |
| A2 | Event mua bị ghi thiếu | GA4 `purchase` 80 so với 344 đơn Power BI. Event "đã chuyển khoản" chỉ có 22 | Backend gửi `purchase` (value, currency, gói, utm, fbclid/ttclid) khi kích hoạt Premium, tới GA4 MP, CAPI và BQ | 🔴 | M |
| A3 | Không biết user vào paywall từ đâu | `premium_scr_view` không có tham số nguồn | Thêm `paywall_view {source: popup/lock/result/header/blog}`, `result_view {level, score, gap_to_pass}`, `checkout_start` | 🟠 | S |
| A4 | Dữ liệu bẩn | Bot CN/HK (~124K user), host dev/localhost gửi vào GA4 production | Lọc bot, chặn hostname dev, loại khỏi baseline và audience | 🟠 | S |
| A5 | Blog và web học khác domain, không có UTM | migii.net → jlpt.migii.net, chưa rõ đã bật theo dõi xuyên domain | Bật cross-domain trong GA4, gắn UTM cho link từ blog | 🟡 | S |

### B. Thanh toán và kích hoạt

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| B1 | Chỉ có PayPal và chuyển khoản thủ công | Mã JS: `paypal` và `countryBank` (vi→ACB, ja→ngân hàng Nhật/PayPay Bank, zh→Alipay, ru→T.bank, ko…). User tự copy số tài khoản | Cổng có webhook: VietQR động (VN), QRIS/e-wallet (ID), KOMOJU thẻ/PayPay/Konbini (JP), LINE Pay/JKOPay (TW), thẻ quốc tế, Apple Pay/Google Pay | 🔴 | L |
| B2 | Premium không kích hoạt ngay | Chuyển khoản xong phải bấm "đã chuyển khoản", chờ duyệt hoặc liên hệ hỗ trợ | Webhook tự kích hoạt trong vài giây, kèm trạng thái rõ ràng ("Đang xác nhận… / Đã kích hoạt") | 🔴 | M |
| B3 | Phương thức thanh toán theo ngôn ngữ, không theo quốc gia | Người Việt ở Nhật xem trang `/vi` sẽ chỉ thấy ACB | Chọn phương thức theo IP hoặc quốc gia, cho phép đổi | 🟠 | S |
| B4 | Không có bước sau khi mua | Không thấy trang hoặc email xác nhận, trang "bắt đầu học", hay bước gợi ý tải app *(chưa kiểm chứng trực tiếp)* | Trang "Bắt đầu ngày 1", email xác nhận, trên mobile thì gợi ý tải app có deep link đăng nhập sẵn | 🟠 | S |
| B5 | Thuế và pháp nhân khi bán web ra nước ngoài | Bán trực tiếp thì không có store kê khai thuế thay | Kế toán xác nhận JCT (Nhật) và VAT dịch vụ số (Đài Loan) trước khi scale | 🟠 | — |

### C. Đăng nhập và đăng ký

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| C1 | **Bắt đăng nhập trước khi thanh toán** | Popup "Bạn hãy đăng nhập trước khi nâng cấp tài khoản Premium". Chỉ 4,8% người xem paywall vào được màn thanh toán | Cho checkout bằng email (thanh toán xong tự tạo tài khoản và gửi magic link), hoặc đăng nhập 1 chạm ngay trong paywall | 🔴 | M |
| C2 | Đề bị khoá dẫn tới **đăng nhập** chứ không dẫn tới **paywall** | Popup "Đăng nhập để tham gia luyện thi", user không biết sau đó có phải trả tiền hay không | Đề hoặc nội dung Premium thì dẫn tới paywall và ghi rõ "Đề 3–20 thuộc Premium" | 🟠 | S |
| C3 | Nút Google và Apple khó thấy | Chỉ là icon tròn 40px không có chữ, tải chậm: vài giây đầu icon Google còn trống. Form email nổi bật hơn | Nút lớn có chữ "Tiếp tục với Google/Apple", đặt trên form email, tải trước | 🟠 | S |
| C4 | Form đăng ký dài | 5 trường + checkbox: Tên, Email, Số điện thoại (nhãn còn tiếng Anh), Mật khẩu, Xác nhận mật khẩu, Điều khoản | Chỉ giữ Email + Mật khẩu, các trường khác để tuỳ chọn hoặc hỏi sau | 🟡 | S |
| C5 | Đăng nhập và đăng ký là 2 modal riêng, chuyển bằng link chữ nhỏ "tại đây" | Tap target nhỏ | Gộp thành một màn, phân biệt bằng tab | 🟡 | S |
| C6 | Đăng nhập xong có quay lại đúng chỗ đang dở không? | *Chưa kiểm chứng* | Đảm bảo đưa user về đúng gói hoặc đề đang chọn | — | — |

### D. Paywall và luồng mua

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| D1 | Popup sale **hiện cả trên trang giá**, che bảng giá | Popup "Bứt tốc 40 ngày cuối — 702K" trên `/upgrade` | Không hiện popup trên `/upgrade`, màn kết quả và landing. Đổi thành banner dính dưới màn hình | 🔴 | S |
| D2 | Popup là điểm dẫn vào paywall lớn nhất nhưng ý định mua thấp | 68,8K lượt xem, 11% bấm. Trong khi đó luồng ý định cao (đề khoá, kết quả) lại dẫn sang đăng nhập | Ưu tiên paywall theo ngữ cảnh: kết quả thi, đề khoá | 🟠 | S |
| D3 | Paywall chỉ liệt kê tính năng | Bảng so sánh Miễn phí và Premium. Không có thông điệp kết quả, không có cam kết hoàn tiền, không có logo phương thức thanh toán | Paywall cá nhân hoá theo cấp và điểm, kèm hoàn tiền 7 ngày, logo phương thức thanh toán | 🟠 | M |
| D4 | "Voucher 137k" khó hiểu, gạch giá -50% thường trực | User không rõ đã được trừ hay phải tự nhập mã. Dễ bị xem là "sale giả" | Ghi "Đã giảm 137K", giới hạn thời gian thật | 🟠 | S |
| D5 | Không hiện giá theo tháng | 702K/năm tương đương 58,5K/tháng nhưng không ghi | Ghi giá/tháng cạnh giá năm | 🟡 | S |
| D6 | Lỗi giá "532,222.222 ₫" | Giá gốc gói 3 tháng, ở trang chủ và `/upgrade` | Sửa lỗi làm tròn | 🟠 | S |
| D7 | Tiền tệ và nhãn không bản địa hoá | Trang en và zh-Hant vẫn hiện VND và "Voucher 137k" *(có thể do IP VN của phiên duyệt)* | Hiện giá theo tiền tệ thị trường, kiểm tra lại bằng IP JP/TW | 🟠 | S |
| D8 | Nửa dưới paywall thừa | Lặp lại thẻ chi tiết 1 năm, 16 testimonial (4 người lặp 4 lần) | Rút gọn, dùng review mới theo thị trường | 🟡 | S |

### E. Thi thử và màn kết quả

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| E1 | **Giấy báo kết quả giả** | Mô phỏng tờ 合否結果通知書 có QR và dấu "CERTIFIED", ghi ngày **29/08/2024**, ô tên trống. Có rủi ro thương hiệu JLPT (JF/JEES) | Thay bằng thẻ kết quả mang thương hiệu Migii, ghi ngày thực tế | 🔴 | S |
| E2 | **Thẻ "Nâng cấp premium" che kết quả** | Trên mobile che phần điểm, trên desktop che thẻ kỹ năng. Nút X không đóng được trong lần thử | Đặt thẻ upsell dưới phần kết quả, đóng được | 🔴 | S |
| E3 | **Upsell chung chung** | "người dùng có thể đạt được mục tiêu nhanh hơn gấp 4,6 lần!", không có nguồn, không dùng kết quả của user | "Bạn còn thiếu X điểm để đỗ N3 · yếu nhất: Đọc hiểu · còn N ngày → lộ trình N ngày" | 🔴 | M |
| E4 | Lỗi hiển thị số | Điểm Đọc hiểu "0/60.0000000000001" | Làm tròn số khi hiển thị | 🟠 | S |
| E5 | Không có hành động tiếp theo | Không có nút lưu kết quả, chia sẻ, so sánh với điểm đỗ, hay thi lại | Thêm CTA "Xem giải thích", "Nhận lộ trình", "Thi lại" | 🟠 | S |
| E6 | Giải thích bị khoá hoàn toàn | "Vui lòng đăng nhập để xem giải thích" ở mọi câu | Cho xem miễn phí 2–3 câu, sau đó mới yêu cầu đăng nhập | 🟡 | S |
| E7 | Mặc định là full test 140 phút | Mini test và Skill test bị giấu trong bộ lọc | Người mới mặc định dùng mini test 15–20 phút | 🔴 *(với traffic từ Ads)* | S |
| E8 | Danh sách 20 đề giống hệt nhau | Chỉ có icon ổ khoá nhỏ để phân biệt đề miễn phí và đề khoá. Bấm vào tiêu đề thẻ không có phản hồi | Nhãn "Miễn phí"/"Premium" rõ ràng, cả thẻ bấm được | 🟡 | S |
| E9 | Bấm vào chữ của đáp án không chọn được | Chỉ chọn được khi bấm hàng nút tròn nhỏ 1–4 bên dưới | Bấm vào cả dòng đáp án để chọn | 🟠 | S |
| E10 | Đồng hồ và nút "Nộp bài" bị giấu trong menu ☰ | Không thấy thời gian còn lại khi đang làm bài | Đồng hồ dính trên đầu màn hình, nút Nộp bài luôn hiện | 🟠 | S |

### F. Trang chủ và điều hướng

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| F1 | **Màn hình đầu không có tiêu đề giá trị và CTA** *(chưa sửa từ 04/2026)* | Chỉ có banner sale bị cắt chữ hai bên. CTA đầu tiên ở y = 1.938px (~2,4 màn hình) | Tiêu đề kiểu "Bạn còn cách N3 bao nhiêu điểm?" + dải chọn cấp N5–N1 + CTA "Thi thử 15 phút" | 🔴 | S |
| F2 | **Popup sale toàn màn hình hiện ngay khi vào** | Chồng thêm smart banner "Mở ứng dụng" và nút chat. Google và Meta đều đánh giá thấp landing có interstitial | Bỏ popup, thay bằng banner dính, hoặc chỉ hiện khi user định thoát trang (exit-intent, desktop) | 🔴 | S |
| F3 | 5 thẻ cấp độ dài ~2,5 màn hình, không có nút | User N3 phải cuộn qua N5, N4 | Rút gọn thành dải chọn cấp, mỗi cấp có nút "Thi thử" | 🟠 | S |
| F4 | CTA lặp và mơ hồ | Trang dài 6,9 màn hình, chỉ có 2 CTA, cùng chữ "TRẢI NGHIỆM NGAY!" | CTA nói rõ kết quả nhận được: "Thi thử N3 miễn phí" | 🟠 | S |
| F5 | Menu mobile giấu tính năng chính | "Tính năng ▾ / Nâng cấp / Thông tin ▾". "Thi thử" nằm trong menu con | Đưa "Thi thử" ra cấp đầu của menu | 🟡 | S |
| F6 | Smart banner "Mở ứng dụng" | Dùng Firebase Dynamic Links (Google đã thông báo ngừng hỗ trợ). Trên desktop chuyển sang **Messenger m.me/Migii.JLPTApp** | Thay bằng Universal Links/App Links hoặc Branch/OneLink có deferred deep link mang token đăng nhập | 🟠 | M |

### G. Hiệu năng và kỹ thuật

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| G1 | Trang tải chậm | Load ~10,6s, DOMContentLoaded ~6,1s, 3,3MB, 140 request (SPA Angular) | Mục tiêu LCP < 2,5s trên 4G. Landing cho Ads là trang tĩnh < 500KB | 🔴 *(với Ads)* | M |
| G2 | AdSense chạy trên web | `adsbygoogle.js`, iframe doubleclick | Tắt trên landing, `/upgrade` và màn kết quả | 🟠 | S |
| G3 | Soft-404 | `jlpt.migii.net/en/blog/...` và `/ja/` (chuyển sang `/vi/ja`) đều hiện trang chủ | Trả 404 hoặc chuyển hướng 301 đúng đích | 🟡 | S |
| G4 | Tiêu đề trang không đổi theo route | Nhiều route của SPA giữ nguyên title trang chủ | Đặt title và meta riêng cho từng route | 🟡 | S |

### H. Nội dung, lòng tin và SEO

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| H1 | "Video loading…" *(chưa sửa từ 04/2026)* | Hai video ở trang chủ, "Certificate loading…" ở paywall | Ảnh tĩnh thay thế hoặc lazy-load đúng cách | 🟠 | S |
| H2 | Thông tin cũ | Trang `/mock-test` ghi "kỳ thi tháng 12/2025". Blog ghi "[2025]" | Cập nhật kỳ 12/2026, hoặc lấy ngày thi tự động | 🟡 | S |
| H3 | Testimonial cũ và lặp | 4 nhận xét từ 01/2024 lặp lại 3–4 lần | Review mới có điểm thi, chia theo thị trường | 🟡 | S |
| H4 | SEO on-page | H1 rỗng, 9 ảnh thiếu alt, `og:image` là favicon với đường dẫn tương đối | Thêm H1, alt cho ảnh, OG 1200×630 với URL tuyệt đối | 🟡 | S |
| H5 | **CTA trong blog nằm quá sâu** | Bài So Matome dài 12.936px, CTA sản phẩm đầu tiên ở y ≈ 8.016px | CTA ở đầu bài, giữa bài và dính cuối màn hình: "Thi thử N3 miễn phí" | 🔴 | S |
| H6 | Traffic blog giảm | Session landing `/blog/`: T6 83K → T9 53K | Cập nhật bài, sửa CTA, kiểm tra thứ hạng | 🟠 | M |

### I. Đa ngôn ngữ và thị trường

| ID | Vấn đề | Bằng chứng | Hướng sửa | Mức | Công sức |
|---|---|---|---|:-:|:-:|
| I1 | Không có bản tiếng Nhật | 12 ngôn ngữ nhưng không có `ja`. `/ja/` bị chuyển sang `/vi/ja` và hiện tiếng Việt | Nếu nhắm người Nhật bản địa (định hướng "Push Local" của 4M) thì làm bản `ja`. Sửa lỗi redirect | 🟠 | L |
| I2 | Thị trường không có đơn web | TH 0 đơn. TW chỉ 22 đơn | Bổ sung phương thức thanh toán địa phương (xem B1) | 🟡 | — |

### J. Rủi ro pháp lý và thương hiệu

| ID | Vấn đề | Hướng sửa | Mức |
|---|---|---|:-:|
| J1 | Giấy báo kết quả mô phỏng giấy chứng nhận JLPT chính thức (xem E1) | Bỏ phần mô phỏng | 🔴 |
| J2 | Blog "Nihongo So Matome N3 **PDF Free Download**" (sách của NXB ASK) | Pháp chế xem lại, gỡ link tải nếu vi phạm bản quyền | 🟠 |
| J3 | Con số marketing không có nguồn ("nhanh hơn gấp 4,6 lần", "sát tới 95% đề thi thật", "Đảm bảo đầu ra TRÊN 80 ĐIỂM") | Ghi nguồn, hoặc đổi sang cách nói có thể chứng minh | 🟡 |

---

## 3. Chấm điểm UX theo heuristic

| Heuristic | Điểm /5 | Ghi chú |
|---|:-:|---|
| Hiển thị trạng thái hệ thống | 2 | Đồng hồ thi bị giấu, không rõ khi nào Premium được kích hoạt |
| Khớp với thực tế người dùng | 3 | Nội dung JLPT chuẩn. CTA mơ hồ, "Voucher 137k" khó hiểu |
| Quyền kiểm soát của người dùng | 2 | Popup chồng lớp, thẻ upsell không đóng được |
| Nhất quán và tiêu chuẩn | 3 | Brand nhất quán. Đăng nhập và paywall bị lẫn lộn |
| Phòng tránh lỗi | 2 | Lỗi số, ngày 2024/2025 |
| Nhận biết thay vì ghi nhớ | 3 | Bảng câu hỏi tốt. Menu giấu mất "Thi thử" |
| Linh hoạt và hiệu quả | 2 | Không có thi nhanh, mặc định full test |
| Thẩm mỹ, tối giản | 3 | Sạch nhưng trang dài, testimonial lặp |
| Giúp người dùng xử lý lỗi | 3 | Có Zalo/WhatsApp/hotline |
| Trợ giúp | 3 | Có FAQ |
| **Tổng** | **26/50** | |

---

## 4. Luồng mua hàng: hiện tại và đề xuất

### 4.1 Hiện tại
Từ landing đến khi Premium được kích hoạt cần khoảng **9–11 thao tác**, gặp **3 lần chen ngang** (popup sale, popup bắt đăng nhập, form đăng ký), sau đó user còn phải rời trang để vào app ngân hàng và chờ duyệt thủ công.

```
Landing → [Popup sale] → /upgrade → Chọn gói → [Popup "đăng nhập trước"]
  → Đăng nhập / Đăng ký 5 trường → Chọn PayPal / chuyển khoản (copy STK)
  → Rời trang chuyển tiền → Bấm "đã chuyển" → Chờ duyệt / liên hệ hỗ trợ
```

### 4.2 Đề xuất (mobile-first, 4–5 bước)

```
Landing — "Bạn còn cách N3 bao nhiêu điểm? Thi thử 15 phút, chấm ngay" [N5…N1]
  ▼
Mini test 15–20 câu (không cần tài khoản, đồng hồ luôn hiện, bấm vào cả dòng đáp án)
  ▼
Kết quả cá nhân hoá: điểm dự đoán · còn thiếu X điểm · kỹ năng yếu nhất · còn N ngày
  ├─ [Xem giải thích] → đăng nhập 1 chạm (Google/Apple)
  └─ [Nhận lộ trình N ngày] → Paywall cá nhân hoá (giá/tháng, hoàn tiền 7 ngày, phương thức thanh toán theo quốc gia)
        ▼
     Checkout bằng email → VietQR / QRIS / thẻ / PayPay… → webhook kích hoạt ngay
        ▼
     "Bắt đầu ngày 1" + (mobile) "Tải app để nhận nhắc học" có deep link đăng nhập sẵn
```

**Nguyên tắc:**
- Cho trải nghiệm giá trị trước, xin thông tin sau.
- Paywall nói về kết quả của chính user.
- Nội dung trả phí dẫn tới paywall, không dẫn tới đăng nhập.
- Mỗi màn hình chỉ có một lời mời mua.

---

## 5. Lộ trình sửa

| Đợt | Thời gian | Hạng mục (ID) | Owner |
|---|---|---|---|
| **Đợt 0 — Sửa nhanh** | Tuần 1 | D1, F2 (bỏ popup trên paywall và landing) · E1, E2, E4 (màn kết quả) · D6 (giá 532,222.222) · E9, E10 (màn làm bài) · H2 (ngày cũ) · J1 | Product + FE |
| **Đợt 1 — Đo lường** | Tuần 1–2 | A1–A5 | Tech + MKT |
| **Đợt 2 — Thanh toán** | Tuần 2–4 | B1–B4, D7 · B5 (Kế toán song song) | Tech + Finance |
| **Đợt 3 — Funnel** | Tuần 3–5 | C1–C5 · D2–D5 · E3, E5–E8 · F1, F3–F6 · G1, G2 · H5 | Product + Tech + Design |
| **Đợt 4 — Nội dung và SEO** | Song song | H1, H3, H4, H6 · G3, G4 · J2, J3 · quyết định I1 (bản `ja`) | MKT + Content |
| **Test Ads web-first** | Sau Đợt 1–3 | A/B App install vs Web-first: VN/ID trước (luồng funnel và đo lường), JP/TW sau (lợi ích về phí) | MKT |

---

## 6. KPI theo dõi

| KPI | Baseline Q3/2026 | Mục tiêu sau Đợt 3 |
|---|---:|---:|
| Paywall → màn thanh toán | 4,8% (web) · 6,9% (desktop) | ≥ 20% |
| Màn thanh toán → mua | 9,9% (desktop) | ≥ 35% |
| Paywall → đơn | 1,8% (344 / 19.560) | ≥ 3% |
| Tỷ lệ mua trên mobile web | ~0 (6 purchase) | ≥ 0,15% số lượt truy cập |
| Bắt đầu thi → xem kết quả | 67% (desktop, full test) | ≥ 75% (mini test) |
| Kết quả → paywall | Chưa đo | ≥ 15% |
| Đơn được kích hoạt tự động trong < 5 phút | ~0% | ≥ 90% |
| GA4/CAPI `purchase` khớp với Power BI | 23% | ≥ 95% |
| LCP mobile, landing Ads | ~6–10s | < 2,5s |
| Blog → web học (bấm CTA) | Chưa đo | ≥ 3% người đọc |

---

## 7. Điểm mạnh nên giữ

- **Cho thi ngay không cần tài khoản.** Đây là "khoảnh khắc aha" tốt nhất, và là lợi thế so với đối thủ.
- **Chấm điểm theo từng kỹ năng và dạng bài:** là chất liệu sẵn có cho paywall cá nhân hoá.
- **Kho đề lớn** (20 đề mỗi cấp, có đề "New - Hard"), có bảng câu hỏi để nhảy câu.
- **Web đã tự bán được 703M trong 9 tháng** mà không cần quảng cáo. AOV web ở JP/TW/US cao hơn app.
- **Tài khoản dùng chung với app** (Premium 3 thiết bị kể cả web): có sẵn nền tảng cho web-first và web-to-app.
- **Brand teal và mascot nhất quán.** Có kênh hỗ trợ Zalo/WhatsApp/hotline. Có 12 ngôn ngữ.

---

## 8. Giới hạn của báo cáo

- Không tạo tài khoản và không thanh toán thử, nên các bước sau đăng nhập (C6, B4) được suy ra từ mã JS và event GA4.
- GA4 `deviceCategory = mobile` gồm cả app, nên số riêng của mobile web chỉ là ước lượng. Desktop thì gần như toàn bộ là web.
- Tốc độ tải đo từ một phiên trình duyệt, chưa chạy PageSpeed với IP JP/TW. Hiển thị tiền tệ (D7) có thể phụ thuộc IP.
- Số liệu Power BI kéo ngày 21/10/2026, có thể còn được điều chỉnh sau đó.
