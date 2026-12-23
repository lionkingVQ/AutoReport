# Đánh giá UX/UI website Migii JLPT và các luồng dẫn đến mua hàng

> ⚠️ **Đã có bản final thay thế:** [[reports/design-reviews/2026-10-21-migii-website-bao-cao-final-jlpt-topik-hsk.md]]. Một số số liệu và nhận định trong file này đã được đính chính, xem mục 9 của bản final.

> **Bản tổng hợp:** toàn bộ vấn đề trong báo cáo này đã được gộp vào [[reports/design-reviews/2026-10-21-jlpt-website-bao-cao-tong-hop-hien-trang.md]].

> **Ngày review:** 2026-10-21
> **URL:** jlpt.migii.net (vi/en/zh-Hant) và migii.net/blog
> **Phương pháp:** đi thử từng luồng như một khách chưa có tài khoản, trên mobile 375px và desktop 1366px. Chấm theo 10 heuristic của Nielsen và các mẫu chuyển đổi (CRO) cho EdTech. Đối chiếu với GA4 JLPT Q3/2026 (01/07–30/09).
> **So với lần trước:** [[reports/design-reviews/2026-04-11-jlpt-web-landing-review.md]] (04/2026)
> **Liên quan:** [[reports/marketing/2026-10-21-jlpt-website-audit-chay-ads-web.md]] · [[reports/marketing/2026-10-21-jlpt-web-to-app-danh-gia-va-de-xuat-test.md]]
> **Giới hạn:** không tạo tài khoản và không thanh toán, nên chưa xem được màn thanh toán sau khi đăng nhập. Số liệu GA4 theo `deviceCategory = mobile` gồm cả app, nên số riêng của mobile web chỉ là ước lượng. Riêng desktop thì gần như toàn bộ là web.

---

## 0. Tóm tắt

**Điểm UX tổng thể: 4,5/10.** Website có **sản phẩm lõi tốt** (đề thi thử chất lượng, cho thi ngay không cần tài khoản, chấm điểm theo từng kỹ năng). Nhưng **lớp bán hàng bao quanh sản phẩm đang làm hỏng trải nghiệm**: popup chen ngang, phải đăng nhập ở những chỗ không cần, paywall không gắn với kết quả thi, và thanh toán thủ công.

**3 phát hiện quan trọng nhất:**

1. **Gần như chỉ có desktop mua hàng.** Theo GA4, 74 trên 80 lượt `purchase` trên web (92%) đến từ desktop. Mobile web gần như không bán được, trong khi traffic từ quảng cáo Meta/TikTok gần như toàn bộ là mobile. Nếu chạy Ads ngay bây giờ thì sẽ dẫn traffic vào đúng chỗ đang không bán được.
2. **Khoảnh khắc có giá trị nhất bị bỏ phí.** Sau khi nộp bài thi thử, user thấy một tờ "giấy báo kết quả" kiểu chính thức (ghi ngày **2024**, điểm Đọc hiểu hiển thị **"0/60.0000000000001"**), bị một thẻ "Nâng cấp premium" che lên. Thẻ này chỉ có câu chung chung, không nói user đang thiếu bao nhiêu điểm để đỗ. Muốn xem giải thích đáp án thì phải đăng nhập.
3. **Hai lỗi của lần review 04/2026 vẫn chưa sửa:** không có CTA trong màn hình đầu tiên, và phần video vẫn hiện "Video loading…". Popup xin bật thông báo đã được thay bằng popup sale, nhưng vẫn hiện ngay khi vừa vào trang.

---

## 1. Bản đồ các luồng đến mua hàng

```
                  ┌── SEO blog (migii.net/blog, 144K user/quý) ──┐
                  │   CTA sản phẩm đầu tiên ở khoảng 60% chiều   │
                  │   dài bài (y ≈ 8.000/12.900px)               │
                  ▼                                              ▼
 Organic/Direct → Trang chủ jlpt.migii.net ──► [Popup sale 702K] ──► /upgrade
                  │                                                    │
                  ├──► /mock-test ──► chọn cấp ──► danh sách 20 đề     │
                  │       Đề 1–2 miễn phí, thi không cần đăng nhập ✅  │
                  │       Đề 3+ có khoá ──► popup ĐĂNG NHẬP (không     │
                  │       phải paywall)                                │
                  │       Nộp bài ──► giấy báo kết quả + thẻ Nâng cấp  │
                  │                   ──► xem giải thích: ĐĂNG NHẬP    │
                  │                                                    ▼
                  └──► /practice ──► dạng bài có khoá ──► ĐĂNG NHẬP ──► Chọn gói
                                                                       │
                                                         Bấm "Nâng cấp ngay"
                                                                       ▼
                                                   Popup "Bạn hãy đăng nhập trước"
                                                                       ▼
                                          Đăng nhập (email/mật khẩu + icon Google/Apple)
                                          hoặc Đăng ký (5 trường + checkbox)
                                                                       ▼
                                          Chọn PayPal / chuyển khoản (copy số TK)
                                                                       ▼
                                          Chờ kích hoạt thủ công / liên hệ hỗ trợ
```

**Đếm số bước:** từ landing đến khi Premium được kích hoạt, user mới cần khoảng **9–11 thao tác** và **3 lần chen ngang** (popup sale, popup bắt đăng nhập, form đăng ký), sau đó còn phải rời trang để vào app ngân hàng. Một luồng web checkout tốt chỉ cần khoảng 4–5 bước.

---

## 2. Phễu theo dữ liệu (GA4, Q3/2026)

### 2.1 Desktop (gần như toàn bộ là web)

| Bước | Users | Tỷ lệ chuyển |
|---|---:|---:|
| Lượt truy cập đầu tiên (`first_visit`) | 191.443 | — |
| Bắt đầu thi full test | 10.870 | 5,7% |
| Xem kết quả thi | 7.301 | 67% số người bắt đầu |
| Xem paywall | 10.895 | 5,7% số lượt truy cập |
| Hiện popup đăng nhập | 2.676 | |
| Bấm đăng nhập | 1.404 | 52% |
| Vào màn thanh toán | 748 | 6,9% số người xem paywall |
| `purchase` (GA4) | 74 | 9,9% số người vào màn thanh toán |

### 2.2 Toàn web theo các nguồn dẫn vào paywall

| Điểm chạm | Users |
|---|---:|
| Popup sale hiện ra (`popup_scr_view`) | 68.835 |
| ↳ bấm vào popup | 7.757 (11%) |
| Nút Nâng cấp trên header | 6.771 |
| Màn "mở khoá" khi chạm nội dung bị khoá (`unlock_scr_view`) | 5.337 |
| Gói giá ở cuối trang chủ | 636 |
| Paywall (`premium_scr_view`, web) | 19.560 |
| ↳ bấm chọn gói | 2.171 (11%) |
| ↳ vào màn thanh toán | 934 (4,8%) |

**Đọc số:**
- **Thi thử là thứ người dùng thật sự đến để dùng:** 21K người bắt đầu một bài, và 67% số người bắt đầu trên desktop làm đến hết bài. Với một bài thi dài 140 phút, tỷ lệ này rất cao. Nhưng thi thử **không phải là điểm dẫn chính vào paywall**.
- **Popup là điểm dẫn vào paywall lớn nhất,** nhưng đó là luồng có ý định mua thấp. Những người đến từ màn "mở khoá" có ý định cao hơn, nhưng lại bị chuyển sang **đăng nhập** chứ không phải sang trang **giá**.
- **Rơi lớn nhất ở bước paywall → thanh toán** (4,8–6,9%), vì phải đăng nhập trước. Bước thanh toán → mua cũng chỉ đạt 9,9%, do chỉ có PayPal và chuyển khoản thủ công.

---

## 3. Đánh giá theo từng màn hình

### 3.1 Trang chủ (mobile)

| # | Vấn đề | Heuristic | Mức |
|---|---|---|---|
| H1 | **Màn hình đầu tiên không có tiêu đề nêu giá trị, không có CTA.** Chỉ có một banner sale bị cắt chữ ở hai bên ("BỨT TỐC", "YẾT TÂM ĐỖ JLPT"). CTA "Trải nghiệm ngay" đầu tiên nằm ở y = 1.938px, tức khoảng **2,4 màn hình** phía dưới. *Chưa sửa từ 04/2026* | Visibility · Match real world | 🔴 |
| H2 | **Popup sale toàn màn hình hiện ngay khi vào**, chồng thêm lên smart banner "Mở ứng dụng" và nút chat. Trên mobile, user phải đóng 1–2 lớp trước khi thấy được nội dung | User control | 🔴 |
| H3 | Section đầu tiên là **5 thẻ cấp độ N5–N1 dài khoảng 2,5 màn hình**, toàn chữ, không có nút bấm trong thẻ. Người học N3 phải cuộn qua N5, N4 mới đến phần của mình, và đọc xong cũng không có nút "Thi thử N3" để bấm | Recognition · Efficiency | 🟠 |
| H4 | Trang dài 5.575px (6,9 màn hình) nhưng chỉ có 2 CTA chính, cả hai cùng chữ "TRẢI NGHIỆM NGAY!". Chữ này không nói rõ bấm vào sẽ được gì | Match real world | 🟠 |
| H5 | "Video loading…" vẫn hiện thay cho video. *Chưa sửa từ 04/2026* | Error prevention | 🟠 |
| H6 | Testimonial chỉ có 4 người, đều từ 01/2024, lặp lại 3–4 lần trong carousel. Lặp lại kiểu này làm giảm lòng tin thay vì tăng | Aesthetic · Trust | 🟡 |
| H7 | Menu mobile chỉ có "Tính năng ▾ / Nâng cấp / Thông tin ▾". **"Thi thử", tính năng được dùng nhiều nhất, bị giấu trong menu con** | Recognition | 🟡 |
| H8 | Thẻ giá ở trang chủ hiện "532,222.222 ₫" (lỗi làm tròn) | Error prevention | 🟡 |
| H9 | Không có H1, có 9 ảnh thiếu alt. Ảnh chia sẻ (`og:image`) là favicon | Accessibility · SEO | 🟡 |

### 3.2 Danh sách đề thi thử (`/mock-test/jlpt-n3`)

| # | Vấn đề | Mức |
|---|---|---|
| M1 | 20 thẻ giống hệt nhau (95 điểm · 140 phút · 0%). Không phân biệt được đề nào miễn phí và đề nào bị khoá cho đến khi để ý một icon ổ khoá rất nhỏ | 🟠 |
| M2 | Mặc định chỉ hiện **Full test 140 phút**. Mini test và Skill test bị giấu trong bộ lọc (icon ☰ bên phải). Với người mới đến hoặc đến từ quảng cáo, bắt đầu bằng một bài 140 phút là quá nặng | 🔴 (với traffic từ Ads) |
| M3 | Bấm vào tiêu đề thẻ không có phản hồi gì, chỉ dòng "Chi tiết" mới bấm được | 🟡 |
| M4 | Bấm vào đề bị khoá thì hiện **"Đăng nhập để tham gia luyện thi"**, không phải paywall. User không biết sau khi đăng nhập có được thi hay vẫn phải trả tiền. Đây là kiểu dẫn dắt mơ hồ (bait-and-switch nhẹ) | 🟠 |
| M5 | Trang `/mock-test` còn ghi "Bí kíp tăng 30 điểm… kỳ thi JLPT tháng **12/2025**" | 🟡 |

### 3.3 Màn làm bài

| # | Đánh giá | Mức |
|---|---|---|
| T1 | ✅ Bắt đầu thi được ngay không cần tài khoản, có popup xác nhận thời gian/điểm đạt. Đây là điểm mạnh nhất của website | Tốt |
| T2 | **Bấm vào chữ của đáp án không chọn được**, chỉ chọn được khi bấm vào hàng nút tròn nhỏ 1–4 tách riêng bên dưới. Đây là lỗi tap target cơ bản trên mobile | 🟠 |
| T3 | **Đồng hồ đếm ngược bị giấu trong menu ☰**, không hiện thường trực trên màn hình. Thi thật là có áp lực thời gian, nên đồng hồ cần luôn nhìn thấy | 🟠 |
| T4 | Nút "Nộp bài" cũng nằm trong menu ☰. Bảng câu hỏi (1…n) thì tốt | 🟡 |

### 3.4 Màn kết quả, khoảnh khắc quan trọng nhất

| # | Vấn đề | Mức |
|---|---|---|
| R1 | **"Giấy báo kết quả" mô phỏng tờ 合否結果通知書 chính thức:** có mã QR, con dấu "CERTIFIED", ghi ngày **29/08/2024**, ô tên để trống. Ngày cũ làm user thấy sai. Mô phỏng giấy chứng nhận chính thức của JLPT còn có rủi ro về thương hiệu (JLPT thuộc JF/JEES) | 🔴 |
| R2 | **Lỗi hiển thị số:** điểm Đọc hiểu "0/60.0000000000001" | 🟠 |
| R3 | **Thẻ "Nâng cấp premium" che lên tờ kết quả** (trên mobile che phần điểm, trên desktop che thẻ kỹ năng). Nút X không đóng được thẻ này trong lần thử | 🔴 |
| R4 | **Thông điệp upsell chung chung:** "người dùng có thể đạt được mục tiêu nhanh hơn gấp 4,6 lần!" là một con số không có nguồn, và không nhắc gì đến kết quả của chính user. Nên đổi thành kiểu: "Bạn đạt 12/60 Từ vựng. Cần thêm 38 điểm để đỗ N3. Lộ trình 45 ngày tập trung Từ vựng + Đọc hiểu" | 🔴 |
| R5 | Giải thích từng câu: "Vui lòng đăng nhập để xem giải thích". Đặt yêu cầu đăng nhập ở đây là **hợp lý** (đổi lấy giá trị rõ ràng), nhưng nên cho xem miễn phí 2–3 câu để user nếm thử chất lượng | 🟡 |
| R6 | Không có hành động tiếp theo rõ ràng: không có nút lưu kết quả, chia sẻ, so sánh với điểm đỗ, hay thi lại | 🟠 |

### 3.5 Paywall (`/upgrade`)

| # | Vấn đề | Mức |
|---|---|---|
| P1 | Popup sale **lại hiện ngay trên chính trang giá**, che mất bảng giá | 🔴 |
| P2 | Bố cục: banner, 3 thẻ gói, sau đó lặp lại thẻ chi tiết gói 1 năm, rồi bảng so sánh, rồi 16 testimonial (4 người lặp lại 4 lần). Phần trên rõ ràng, phần dưới thừa | 🟡 |
| P3 | Chữ "Voucher 137k" cạnh giá: user không hiểu là đã được giảm sẵn hay phải tự nhập mã. Cộng với gạch giá -50% liên tục, dễ tạo cảm giác "sale giả" | 🟠 |
| P4 | Bảng so sánh Miễn phí và Premium chỉ liệt kê tính năng. **Không có thông điệp về kết quả** (đỗ N3, tăng điểm), không có cam kết hoàn tiền, không ghi rõ phương thức thanh toán trước khi bấm | 🟠 |
| P5 | Thứ tự gói: 1 năm (đề xuất), Trọn đời, 3 tháng. Hợp lý theo mẫu "neo giá" (anchoring), nhưng **giá theo tháng không được hiển thị** (702K/12 = 58,5K/tháng) | 🟡 |
| P6 | Bấm "Nâng cấp ngay" thì hiện popup **"Bạn hãy đăng nhập trước khi nâng cấp"**. Đây là chỗ rơi user lớn nhất trong phễu (xem mục 2) | 🔴 |

### 3.6 Đăng nhập và đăng ký

| # | Vấn đề | Mức |
|---|---|---|
| A1 | Google và Apple chỉ là **icon tròn 40px, không có chữ, tải chậm**: trong vài giây đầu ô Google là một vòng tròn trống. Form email và mật khẩu nổi bật hơn hẳn. Lẽ ra phải ngược lại | 🟠 |
| A2 | **Đăng ký có 5 trường + checkbox:** Tên, Email, Số điện thoại (nhãn còn tiếng Anh "Phone number"), Mật khẩu, Xác nhận mật khẩu, Đồng ý điều khoản | 🟠 |
| A3 | Đăng nhập và đăng ký là 2 modal riêng, chuyển qua lại bằng link chữ nhỏ "tại đây" (tap target nhỏ) | 🟡 |
| A4 | Sau khi đăng nhập, user có được đưa về đúng chỗ đang dở (gói đã chọn, đề đang khoá) không? **Chưa kiểm chứng được** | — |

### 3.7 Thanh toán (suy ra từ mã nguồn và GA4)

| # | Vấn đề | Mức |
|---|---|---|
| C1 | Chỉ có PayPal và chuyển khoản thủ công (copy tên/số tài khoản). Ngân hàng hiển thị **theo ngôn ngữ của trang, không theo quốc gia** | 🔴 |
| C2 | Chuyển khoản xong phải bấm "đã chuyển khoản" (chỉ 22 user bấm trong cả Q3), rồi chờ duyệt thủ công. User không biết bao giờ Premium được bật | 🔴 |
| C3 | Không có trang/email xác nhận mua thành công, trang "bắt đầu học", hay bước gợi ý tải app (chưa kiểm chứng trực tiếp) | 🟠 |

### 3.8 Blog SEO (migii.net/blog), nguồn traffic lớn nhất

| # | Vấn đề | Mức |
|---|---|---|
| B1 | Bài "Nihongo So Matome N3" dài 12.936px (khoảng 16 màn hình). **CTA sản phẩm đầu tiên ở y ≈ 8.016px.** Không có CTA ở đầu bài, giữa bài hay dính cuối màn hình | 🔴 |
| B2 | Tiêu đề vẫn ghi "**[2025]**" | 🟡 |
| B3 | Bài giới thiệu là "**PDF Free Download**" sách So Matome (của NXB ASK). ⚠️ Rủi ro bản quyền và rủi ro bị Google phạt. Cần Pháp chế xem lại | 🟠 |
| B4 | Blog nằm ở domain khác (migii.net, trong khi web học là jlpt.migii.net). Không có UTM, chưa rõ đã cấu hình theo dõi xuyên domain (cross-domain) trong GA4 chưa. Không có Meta Pixel trên blog nên không retarget được người đọc | 🟠 |
| B5 | `jlpt.migii.net/en/blog/...` hiện trang chủ thay vì báo 404 hoặc chuyển hướng sang migii.net. Đây là lỗi soft-404 | 🟡 |

---

## 4. Chấm điểm theo heuristic

| Heuristic | Điểm /5 | Ghi chú |
|---|:-:|---|
| Visibility of system status | 2 | Đồng hồ thi bị giấu. Không biết khi nào Premium được kích hoạt |
| Match between system and real world | 3 | Nội dung JLPT chuẩn. Nhưng CTA chung chung, "Voucher 137k" khó hiểu |
| User control & freedom | 2 | Popup chồng nhiều lớp, thẻ upsell không đóng được |
| Consistency & standards | 3 | Brand teal và mascot nhất quán. Login và paywall lẫn lộn |
| Error prevention | 2 | Lỗi số (532,222.222, 0/60.0000000000001), ngày 2024/2025 |
| Recognition rather than recall | 3 | Bảng câu hỏi tốt. Menu giấu mất "Thi thử" |
| Flexibility & efficiency | 2 | Không có lối tắt "Thi thử nhanh 15 phút". Mặc định full test |
| Aesthetic & minimalist | 3 | Sạch, nhưng trang chủ dài và testimonial lặp |
| Help users recover from errors | 3 | Có hỗ trợ qua Zalo/WhatsApp/hotline |
| Help & documentation | 3 | Có FAQ |
| **Tổng** | **26/50** | ≈ 4,5–5/10 |

---

## 5. Đề xuất: luồng mua hàng mới

### 5.1 Nguyên tắc
1. **Cho trải nghiệm giá trị trước, xin thông tin sau.** User được thi trước, sau đó mới đăng nhập để đổi lấy giải thích đáp án hoặc lưu lộ trình, và chỉ trả tiền sau khi đã thấy mình đang thiếu gì.
2. **Paywall phải nói về kết quả của chính user,** không phải liệt kê tính năng.
3. **Khoá nào thì dẫn tới đúng bước đó:** nội dung cần trả phí thì dẫn tới paywall, không dẫn tới đăng nhập.
4. **Mỗi màn hình chỉ có một lời mời mua.** Không chồng popup lên nhau.

### 5.2 Luồng đề xuất (mobile-first)

```
Landing (Ads / SEO / trang chủ)
  Tiêu đề: "Bạn còn cách N3 bao nhiêu điểm? Thi thử 15 phút, chấm ngay"
  [Chọn cấp: N5 N4 N3 N2 N1]  ← CTA ngay trong màn hình đầu
        ▼
Mini test 15–20 câu (không cần tài khoản, đồng hồ luôn hiện, bấm vào cả dòng đáp án)
        ▼
Kết quả cá nhân hoá (không chồng popup)
  • Điểm dự đoán: 72/180 → cần +23 để đỗ
  • Kỹ năng yếu nhất: Đọc hiểu (38%)
  • Kỳ thi: 07/12/2026 — còn 47 ngày
  [Xem giải thích 20 câu]  → đăng nhập 1 chạm (Google/Apple nút lớn)
  [Nhận lộ trình 47 ngày đến N3]  → paywall
        ▼
Paywall cá nhân hoá
  "Lộ trình 47 ngày: tập trung Đọc hiểu + 180 đề" · 1 năm 702K (58K/tháng)
  Phương thức thanh toán hiện sẵn theo quốc gia (VietQR / QRIS / thẻ / PayPay…)
  Cam kết: hoàn tiền 7 ngày · kích hoạt ngay
        ▼
Checkout bằng email (nếu chưa đăng nhập) → thanh toán → webhook kích hoạt
        ▼
Trang "Bắt đầu ngày 1" + (mobile) "Tải app để nhận nhắc học" có deep link đăng nhập sẵn
```

### 5.3 Danh sách việc cần làm theo mức tác động

| Ưu tiên | Việc | Ảnh hưởng đến | Công sức |
|---|---|---|---|
| **P0** | Bỏ popup sale trên `/upgrade`, màn kết quả và landing. Chuyển thành banner dính dưới màn hình | Paywall, kết quả | S |
| **P0** | Màn kết quả: bỏ tờ "giấy báo" giả, thay bằng điểm dự đoán + khoảng cách đến điểm đỗ + kỹ năng yếu. Sửa lỗi hiển thị số. Thẻ upsell đặt dưới phần kết quả và đóng được | Thi thử → paywall | M |
| **P0** | Cho checkout không cần đăng nhập trước, hoặc làm nút Google/Apple lớn có chữ ngay trong paywall. Sau đăng nhập đưa user về đúng gói đã chọn | Paywall → thanh toán | M |
| **P0** | Thanh toán tự kích hoạt (VietQR động / QRIS / thẻ) | Thanh toán → mua | L |
| **P1** | Đưa tiêu đề giá trị và CTA lên màn hình đầu trang chủ. Mỗi thẻ cấp độ có nút "Thi thử N3". Rút gọn 5 thẻ thành một dải chọn cấp | Trang chủ → thi thử | S |
| **P1** | Đặt mini test (15–20 phút) làm mặc định cho người mới, full test để sau | Thi thử | S |
| **P1** | Màn làm bài: bấm cả dòng để chọn đáp án, đồng hồ luôn hiện | Tỷ lệ làm hết bài | S |
| **P1** | Đề bị khoá dẫn tới paywall (ghi rõ "Đề 3–20 thuộc Premium"), không dẫn tới đăng nhập | Ý định mua cao | S |
| **P1** | Blog: thêm CTA "Thi thử N3 miễn phí" ở đầu bài, giữa bài và dính cuối màn hình. Gắn UTM. Cài pixel | SEO → web | S |
| **P2** | Đăng ký: chỉ cần email + mật khẩu (bỏ ô xác nhận mật khẩu và số điện thoại, hoặc để tuỳ chọn) | Đăng ký | S |
| **P2** | Paywall: hiện giá/tháng, ghi rõ "Voucher đã trừ", thêm cam kết hoàn tiền, logo phương thức thanh toán, review mới theo thị trường | Paywall | S |
| **P2** | Sửa video "loading", testimonial 2024 lặp, "[2025]", "12/2025", H1, OG image, soft-404 `/blog` | Lòng tin, SEO | S |
| **P2** | Pháp chế xem lại các bài "PDF free download" sách có bản quyền | Rủi ro | S |

S = dưới 3 ngày dev · M = 1–2 tuần · L = 2–4 tuần

---

## 6. Đo lường sau khi sửa

| KPI | Baseline Q3/2026 | Mục tiêu |
|---|---:|---:|
| Tỷ lệ mua trên mobile web (`purchase` mobile / `first_visit` mobile web) | ~0 (6 purchase) | ≥ 0,15% |
| Bắt đầu thi → xem kết quả | 67% (desktop, full test) | ≥ 75% (mini test) |
| Kết quả → paywall | Chưa có event riêng | Thêm `source=result` cho `premium_scr_view`. Mục tiêu ≥ 15% |
| Paywall → màn thanh toán | 4,8% (web) | ≥ 20% |
| Màn thanh toán → mua | 9,9% (desktop) | ≥ 35% |
| Blog → web học (click CTA) | Chưa đo | ≥ 3% người đọc |

**Event cần bổ sung:** `result_view {level, score, gap_to_pass}`, `paywall_view {source: popup|lock|result|header|blog}`, `checkout_start`, `purchase` gửi từ server. Lọc traffic CN/HK và các host dev/localhost đang gửi dữ liệu vào cùng property GA4.

---

## 7. Điểm mạnh nên giữ

- **Cho thi ngay không cần tài khoản.** Đây là "khoảnh khắc aha" tốt nhất, hiếm đối thủ nào làm được.
- **Chấm theo từng kỹ năng và từng dạng bài** (Cách đọc kanji, Hiragana, Biểu hiện từ…): là chất liệu sẵn có cho paywall cá nhân hoá.
- **Kho đề lớn** (20 đề mỗi cấp, có đề "New - Hard"), có bảng câu hỏi để nhảy câu.
- **Brand teal và mascot nhất quán,** giao diện sạch.
- **Đăng nhập để xem giải thích** là đặt yêu cầu đăng nhập đúng chỗ, chỉ cần làm mượt hơn.
- **Có kênh hỗ trợ** Zalo/WhatsApp/hotline cho user cần người tư vấn.
