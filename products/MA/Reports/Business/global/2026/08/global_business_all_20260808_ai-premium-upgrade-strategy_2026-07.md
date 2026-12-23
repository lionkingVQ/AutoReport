# BÁO CÁO — Chiến lược đẩy gói AI cho Premium & Gia hạn Premium

**Ngày báo cáo:** 2026-08-08
**Yêu cầu bởi:** Product Marketing - TrangTTQ
**Phân tích bởi:** Claude (phối hợp trực tiếp cùng Product Marketing)
**Period:** 2025-01 → 2026-07 (xu hướng gói AI + lượt mua lần 2 trở đi)
**Nguồn dữ liệu:** `Raw Data/Business Metrics/Sales Package Structure/2025/MA_salesPkgMix_byMarketPlatform_2025-01_2026-06.csv` + Google Sheet "[TrangTTQ] Performance Tháng 7/2026" (tab "Trang tính179")
**Scope:** Gói AI add-on & Premium, mọi thị trường. Bối cảnh: tính năng luyện nói AI sắp ra mắt (~20/08/2026).

---

## 0. Chốt

- **Tình hình:** Tỷ lệ gói AI đã **plateau quanh 11-14%** đơn hơn 1 năm qua (từ sau giai đoạn ra mắt đầu 2025), không tăng tiếp. Trong số user Premium thường mua thêm 1 lần nữa, chỉ **20.76%** chọn nâng lên có AI — ~79% cơ hội upsell tại đúng thời điểm khách quay lại mua chưa được khai thác.
- **Sự kiện sắp tới:** luyện nói AI ra mắt ~20/08/2026 — là tính năng AI đầu tiên đủ hoàn thiện để đẩy mạnh marketing (trước đây AI bị giữ mức marketing thấp có chủ đích vì sản phẩm chưa xong, không phải bị bỏ quên).
- **Cần quyết:** duyệt chuỗi hành động quanh ngày ra mắt (mục 2) + xác nhận cách trình bày "gia hạn Premium" với PM theo hướng tách Lifetime (không renew được, chỉ upsell AI) khỏi nhóm mua theo kỳ hạn (mục 3).
- **Rủi ro lớn nhất:** baseline 20.76% tính trên "lượt" chưa chắc là user riêng biệt, và loại hoàn toàn nhóm Lifetime (đa số user) khỏi mẫu — quy mô cơ hội thực tế có thể khác con số này (xem Note).

---

## 1. Đẩy gói sub AI

### 1.1 Tỷ lệ gói AI 2025-2026 — đang tăng hay giảm

| Giai đoạn | AI share / tổng đơn | AI share / doanh thu |
|---|---:|---:|
| T01/2025 (trước khi có gói AI) | 0% | 0% |
| T02–T07/2025 (giai đoạn ra mắt, tăng dần) | 2.6% → 13.9% | — |
| H2/2025 (T08–T12/2025, trung bình) | 11.65% | — |
| H1/2026 (T01–T06/2026, trung bình) | 12.99% | 9.46% |
| PoP H2/2025 → H1/2026 | +1.3 điểm % | — |

**Đọc số:** sau giai đoạn ra mắt (đầu 2025), tỷ lệ gói AI **đã plateau quanh 11-14%** đơn suốt hơn 1 năm qua (T08/2025 → T06/2026), không có xu hướng tăng tiếp rõ rệt. Tỷ trọng doanh thu (9.46%) thấp hơn tỷ trọng đơn (12.99%) — người mua AI có xu hướng chọn gói ngắn hạn/giá thấp hơn so với mặt bằng chung, giá trị mỗi đơn AI thấp hơn trung bình.

**Nguồn số liệu bảng trên (để chị đối chiếu):** tính trực tiếp từ file nội bộ có sẵn trong Raw Data (`Sales Package Structure/2025/MA_salesPkgMix_byMarketPlatform_2025-01_2026-06.csv`) — không phải data chị cung cấp session này. Cách tính: cộng `Orders` mọi thị trường/platform theo tháng, tách gói AI (`*.ai.*`, `*.maii.*`) khỏi gói thường, rồi lấy tỷ lệ. Đây là export Business Metrics đã có sẵn trong dự án, nhưng em chưa đối chiếu chéo với dashboard/PowerBI chị hay xem — **nếu chị có nguồn khác (PowerBI/admin) cho cùng giai đoạn, gửi để em đối chiếu lại cho chắc trước khi dùng số này thuyết trình.**

*(Xem Note — kết luận "plateau" đang dựa trên trung bình nửa năm, chưa vẽ theo tháng chi tiết, có thể che khuất xu hướng con.)*

## 2. Đẩy user Premium mua thêm AI (nhóm Lifetime — không có khái niệm gia hạn)

**Vấn đề cần nêu rõ trước khi đề xuất hành động:** khoảng 80% user nâng cấp Premium mua gói **vĩnh viễn (Lifetime)** — nhóm này không có sự kiện "hết hạn" nên khái niệm "gia hạn" theo nghĩa thông thường (hết hạn → mua lại) **không áp dụng được**. Yêu cầu "làm sao để nhóm Lifetime có nhu cầu gia hạn" tự nó mâu thuẫn với chính cấu trúc gói đang bán — hướng đúng cho nhóm này là **"nâng cấp thêm"** (mua thêm AI), không phải renew.

### 2.1 Quy mô cơ hội "Premium mua thêm AI" — đã đo được từ data lượt mua thứ 2 trở đi

Từ data giao dịch mua lần 2 trở đi (7182 lượt, T01–T07/2026, đối chiếu first_product_id = gói mua đầu tiên):

| Gói mua đầu tiên | Số lượt mua lần 2+ | → Lần mua sau là AI/AI-combo | → Lần mua sau vẫn Premium thường |
|---|---:|---:|---:|
| **Premium thường** (không AI) | 6778 | **20.76%** (17.25% AI + 3.51% AI-combo) | 79.24% |
| AI-combo (Premium+AI, tên gói "maii") | 336 | 76.19% (mua lại đúng dòng AI-combo) | 23.81% |
| AI (gói AI riêng) | 68 (mẫu nhỏ) | 48.53% | 51.47% |

**Đọc số:** hiện tại, trong số user Premium thường mua thêm 1 lần nữa, chỉ **20.76%** chọn nâng lên có AI — nghĩa là **~79%** cơ hội upsell đang chưa khai thác được ở đúng thời điểm khách quay lại mua thêm. Đây là baseline cụ thể để đo hiệu quả chiến dịch 5 ngày ở mục 2.3 (đặc biệt quanh ngày ra mắt luyện nói AI 20/08) — mục tiêu: kéo 20.76% lên cao hơn ở các lượt mua từ tháng 08/2026.

**Giới hạn của baseline này (xem thêm Note):** "7182 lượt" là lượt giao dịch, chưa xác nhận là user riêng biệt hay có user mua lặp lại nhiều lần làm lệch số; baseline này cũng chỉ tính trên khách **đã** quay lại mua thêm — loại hoàn toàn nhóm Lifetime (đa số user) vốn không tạo ra "lượt mua lần 2" — nên quy mô cơ hội thực tế trên toàn bộ user Premium có thể nhỏ hơn con số 20.76% gợi ý.

### 2.2 Kênh khả thi cho Premium Lifetime — không giả định có điểm chạm mới trong app

Với Premium vĩnh viễn, kênh tác động trực tiếp thực tế không nhiều. Nếu chưa chắc Product hỗ trợ deeplink/banner riêng, **không nên xây chiến lược dựa vào các điểm chạm trong app chưa xác nhận**. Kênh khả thi nhất:
- Push notification
- Email
- Gọi điện/CSKH
- Zalo/SMS (nếu có data và quyền gửi)
- Messenger automation khi user đã chủ động tương tác

**Không dùng social (content/retargeting)** cho nhóm Premium — không phải kênh phù hợp để tiếp cận trực tiếp user đã trả tiền cho 1 chiến dịch monetization có mục tiêu cụ thể.

### 2.3 Kịch bản 5 ngày — Premium Lifetime mua thêm AI 1 năm

**Concept:** *"Premium đã trọn đời, AI ưu đãi riêng 5 ngày"*

Mục tiêu chuỗi: Ngày 1 tạo nhận biết → Ngày 2 giải thích AI → Ngày 3 tạo tương tác → Ngày 4 CS chốt → Ngày 5 đóng ưu đãi.

| Ngày | Kênh chính | Vai trò | Nội dung |
|---|---|---|---|
| 1 | Push + Email | Thông báo ưu đãi riêng | Premium user không cần mua lại Premium, chỉ mở thêm AI 1 năm với giá ưu đãi |
| 2 | Email | Giải thích AI khác Premium thế nào | Premium giúp tra cứu/học; AI giúp luyện nói, hội thoại và sử dụng tiếng Nhật |
| 3 | Push + Messenger | Tạo tương tác, nhận diện nhu cầu | Hỏi user muốn dùng AI cho luyện nói, giao tiếp đi làm hay tra cứu chuyên sâu |
| 4 | Gọi điện + CS chat | Chốt nhóm có tín hiệu | Gọi user đã click/mở email/từng dùng tính năng liên quan AI |
| 5 | Push + Email + CS follow-up | Tạo urgency, kết thúc sale | Nhắc ưu đãi 60% sắp kết thúc, gửi lại link mua |

**Định hướng nội dung từng ngày** (chưa viết copy cụ thể — copywriter triển khai sau khi duyệt định hướng):

- **Ngày 1 — trấn an + thông báo:** nói ngay "không cần mua lại Premium" để tránh hiểu nhầm; nhấn mạnh đây là ưu đãi MỞ THÊM AI, quyền lợi Premium giữ nguyên. Không cần CS ở ngày này.
- **Ngày 2 — bán bằng nhu cầu, không lặp lại giá:** đánh vào khoảng cách "biết tiếng Nhật" vs "dùng được tiếng Nhật" — AI giải quyết phần phản xạ/hội thoại mà Premium (tra cứu) không làm được. Nhắc ưu đãi nhẹ ở cuối, không làm trọng tâm.
- **Ngày 3 — tạo tương tác, không chỉ gửi thêm sale:** đặt câu hỏi mở về mục đích dùng AI (luyện nói / giao tiếp đi làm / tra cứu sâu) qua push, mời trả lời hoặc nhắn Messenger để xác định nhu cầu cụ thể — dữ liệu này dùng để lọc nhóm cho Ngày 4.
- **Ngày 4 — CS gọi nhóm có tín hiệu** (không gọi toàn bộ Lifetime — chỉ gọi user đã mở email, click link, nhắn Messenger, hoặc có hành vi liên quan AI): mở đầu phải trấn an ngay "không gọi để bán lại Premium", hỏi nhu cầu luyện giao tiếp trước khi chốt; cần 3 nhánh xử lý theo phản ứng (có nhu cầu / chưa rõ AI là gì / nghĩ không cần vì đã có Premium).
- **Ngày 5 — chốt ưu đãi:** tạo urgency rõ (deadline trong ngày) qua cả push/email/CS follow-up, nhắc lại 1 lần cuối đây là gói bổ sung, không phải mua lại Premium.

**Tệp loại trừ khỏi chuỗi:** user đã mua AI; đã click mua và đang chờ thanh toán; đã từ chối rõ ràng; đã được CS gọi trong ngày gần nhất; đã mua trong chiến dịch.

**Kết luận thực tế:** với Premium Lifetime, không có nhiều "kênh bí mật" khác ngoài push, email và CS. Vì chưa chắc Product hỗ trợ entry point mới, timeline lấy marketing ngoài app làm trục chính: CS dùng để chốt nhóm có tín hiệu; Messenger dùng để tạo tương tác; sale trong app chỉ là nơi user hoàn tất mua. Flow chốt lại: **D1 hiểu offer → D2 hiểu giá trị AI → D3 tương tác → D4 CS chốt → D5 deadline sale.**

## 3. Gia hạn Premium kỳ hạn (nhóm ~20% — tách biệt hoàn toàn khỏi upsell AI)

**Nguyên tắc tách biệt (bắt buộc):** User Premium kỳ hạn đã hết hạn → mục tiêu **duy nhất** là gia hạn Premium. **Không nhắc AI, không upsell AI trong flow này** — khác hẳn mục 2 (nhắm Premium Lifetime/đang active). Trộn 2 mục tiêu vào 1 lần chạm sẽ làm loãng thông điệp đúng lúc user dễ rời bỏ nhất.

### 3.1 Hiện trạng

**Cơ cấu gói đã có số thật (Product Marketing cung cấp):**

| Tên gói | Số đơn | Tỷ trọng / tổng |
|---|---:|---:|
| Premium vĩnh viễn | 10.292 | 65.56% |
| AI 1 năm | 1.541 | 9.82% |
| Premium 3 tháng | 1.502 | 9.57% |
| Premium 1 tháng | 872 | 5.55% |
| AI 1 tháng | 720 | 4.59% |
| Premium 1 năm | 667 | 4.25% |
| AI 3 tháng | 72 | 0.46% |

**Tính lại trong riêng nhóm Premium** (loại 3 dòng AI, tổng 13.333 đơn): Lifetime chiếm **77.2%**, kỳ hạn chiếm **22.8%** — khớp với mức "80/20" đã nêu ở trên (chênh nhỏ, cùng bậc độ lớn). Trong 22.8% kỳ hạn, đúng như flow ở mục 3.2-3.3 đã giả định: **gói 3 tháng là nhóm lớn nhất (49.4% trong nhóm kỳ hạn)**, tiếp theo 1 tháng (28.7%), 1 năm (21.9%) — giả định trọng tâm vào gói 3 tháng **đã được xác nhận bằng số**, không còn là giả định.

*(Đối chiếu nhanh: tổng AI (1.541+720+72=2.333)/tổng toàn bộ (15.666) ≈ 14.9% — cùng bậc với con số 12.99% tính từ file CSV ở mục 1.1, chênh lệch có thể do khác kỳ đo hoặc cách gộp gói combo "maii"; chưa cần điều chỉnh mục 1.1 vì 2 nguồn cho cùng kết luận định tính.)*

**Data còn thiếu để vận hành flow ở mục 3.3:**
- **Renewal rate hiện tại** của nhóm kỳ hạn (bao nhiêu % tự renew mà không cần can thiệp) — làm baseline để đo hiệu quả flow mới, tương tự cách mục 2.1 đã làm cho AI upsell.
- **Số lượng đơn hết hạn/tháng** — để tính tải công việc cho CS (mục 3.3 yêu cầu CS chủ động ở Ngày 1 và Ngày 2-4).
- **Khả năng kỹ thuật trigger tự động theo đúng ngày hết hạn từng user** (push/email/in-app banner) — flow mục 3.2-3.3 phụ thuộc hoàn toàn vào việc này khả thi.

### 3.2 Vì sao phải chăm sóc gói 3 tháng từ khi CÒN HẠN, không đợi hết hạn mới bắt đầu

User mua 3 tháng thường chưa hình thành thói quen gia hạn tự nhiên — cần biến gói 3 tháng thành một hành trình có tiến độ, không phải đợi đến lúc hết hạn mới nhắc.

| Giai đoạn | Thời điểm | Mục tiêu | Nội dung mẫu |
|---|---|---|---|
| 1 — Bắt đầu dùng | Ngày 1-7 sau khi mua | User nhanh chóng nhận ra Premium có ích | "Bạn đã mở khóa Premium rồi — bắt đầu với 3 tính năng dùng nhiều nhất: tra từ không quảng cáo, dịch câu/tra cứu thuận tiện, học và lưu từ vựng." + in-app card "Bạn đã dùng hết quyền lợi Premium chưa?" |
| 2 — Tạo thói quen | Tháng thứ 2 | Không nói gia hạn quá sớm — tập trung hành vi sử dụng (nhắc quay lại học, gợi ý nội dung theo nhu cầu, weekly email mở thẳng vào tính năng) | "Tuần này bạn thử học 10 từ tiếng Nhật dùng khi đi làm nhé. Mở Mazii để xem ngay danh sách từ vựng chuyên ngành." — mục tiêu tạo cảm giác "mình đang dùng Mazii thường xuyên" |
| 3 — Nhắc giá trị đã nhận | Trước hết hạn 7-14 ngày | Nhắc hành trình đã qua, không chỉ nói "gói sắp hết hạn" | Có data cá nhân hóa (số ngày hoạt động, số lần tra cứu, số từ đã lưu): "Trong thời gian dùng Premium, bạn đã tra cứu hơn [X] lần trên Mazii. Đừng để những lần học tiếp theo bị gián đoạn nhé." — Chưa có data cá nhân hóa: "Bạn đã có một thời gian học và tra cứu cùng Mazii. Gia hạn để tiếp tục sử dụng các quyền lợi Premium quen thuộc nhé." |

**Concept:** "Đừng để hành trình 3 tháng dừng lại" — không bán kiểu "mua tiếp đi, gói hết hạn rồi", mà xây thành hành trình Tháng 1 (làm quen) → Tháng 2 (duy trì thói quen) → Tháng 3 (nhìn lại giá trị, tiếp tục). Thông điệp chính: *"3 tháng đủ để bắt đầu một thói quen. Gia hạn để biến nó thành kết quả."*

### 3.3 Flow gia hạn sau khi hết hạn

| Thời điểm | Kênh | Mục đích | Nội dung |
|---|---|---|---|
| Trước hạn 7 ngày | In-app banner/push | Nhắc nhẹ thời điểm hết hạn | "Gói Premium của bạn sắp hết hạn" + nhắc quyền lợi đang dùng |
| Trước hạn 3 ngày | Email/push | Tạo ý thức cần gia hạn | Nhấn vào việc duy trì trải nghiệm học, không bị gián đoạn |
| Ngày hết hạn | Push/email | Thông báo trạng thái | "Gói Premium của bạn đã hết hạn" + CTA xem phương án gia hạn |
| Ngày 1 sau hết hạn | CS chủ động + email | Tìm hiểu lý do, mở lại nhu cầu | Hỏi user còn nhu cầu học không, có gặp vấn đề gì khi dùng không |
| Ngày 2-4 | Push/email + CS chat | Nhắc gia hạn | Nhắc lợi ích Premium + gửi link gia hạn |
| Ngày 5 | Push/email/banner | Ưu đãi quay lại | Sale 60% dành riêng cho user gia hạn, deadline rõ ràng |
| Ngày 15 | Email marketing + weekly email | Nhắc lại lần cuối trong chu kỳ | Kết hợp nội dung weekly hữu ích với lời nhắc gia hạn |
| Sau ngày 15 | Weekly email định kỳ | Duy trì nhu cầu | Tiếp tục nội dung học tập; CTA gia hạn nhẹ, không nhắc sale liên tục |

Các mốc sau Ngày 5 không cần gọi điện/follow-up dồn dập — chỉ giữ email marketing/weekly để tránh cảm giác bị làm phiền.

### 3.4 Kịch bản mẫu (CS & content)

**CS Ngày 1:**
> Chào bạn, Mazii thấy gói Premium của bạn vừa hết hạn nên mình nhắn hỏi thăm một chút ạ. Trong thời gian dùng Premium, bạn có thường sử dụng Mazii để tra từ, dịch câu hay học từ vựng không ạ?

- Nếu user nói **có dùng**: "Dạ, vậy có thể Premium vẫn đang phù hợp với nhu cầu của bạn. Hiện gói đã hết hạn nên một số quyền lợi sẽ không còn được duy trì. Mazii có thể hỗ trợ bạn kiểm tra lại phương án gia hạn phù hợp nhé."
- Nếu user nói **ít dùng**: "Mình hiểu ạ. Bạn ít dùng vì chưa có thời gian, chưa biết hết tính năng hay cảm thấy Premium chưa thật sự cần thiết ạ?"
- Mục đích Ngày 1 là tìm nhu cầu/lý do, **chưa cần chốt sale ngay**.

**Nhắc Ngày 2-4:**
> Mazii nhắc bạn một chút: gói Premium của bạn đã hết hạn nhưng hiện vẫn có thể gia hạn lại để tiếp tục sử dụng các quyền lợi Premium. Nếu bạn muốn, mình gửi lại thông tin gói và hướng dẫn gia hạn nhanh cho bạn nhé?

**Sale Ngày 5:**
> 🎁 Ưu đãi quay lại dành riêng cho bạn. Gói Premium của bạn đã hết hạn, nhưng Mazii muốn gửi bạn ưu đãi giảm 60% khi gia hạn trong thời gian [thời hạn]. Gia hạn hôm nay để tiếp tục tra cứu và học tiếng Nhật không bị gián đoạn nhé. 👉 [GIA HẠN PREMIUM]

**Ngày 15 (kết hợp weekly email)** — nội dung hữu ích đặt trước, CTA gia hạn đặt tự nhiên ở cuối, không viết như email sale riêng:
> Tuần này: 10 từ tiếng Nhật dùng khi đi làm [nội dung học tập/infographic]. Nếu bạn muốn tiếp tục mở đầy đủ trải nghiệm học tập trên Mazii, gói Premium của bạn hiện đã hết hạn. Bạn có thể gia hạn bất cứ lúc nào tại đây: 👉 [GIA HẠN PREMIUM]

### 3.5 Chia tệp user để chăm sóc đúng cách — không gửi cùng 1 nội dung cho toàn bộ

| Nhóm | Cách chăm sóc |
|---|---|
| Dùng thường xuyên | Nhấn vào việc không gián đoạn thói quen |
| Dùng ít | Hỏi nguyên nhân, gửi hướng dẫn tính năng |
| Từng click gia hạn (chưa hoàn tất) | CS gọi/chat để chốt |
| Không hoạt động gần đây | Email nội dung hữu ích trước, sale sau |
| Đã từng mua lại trước đây | Ưu tiên nhắc gia hạn sớm |
| Chưa từng quay lại sau khi mua | Onboarding + reactivation trước khi nói đến renew |

---

## Note

### Phương pháp đã thực hiện
- Tính AI package share từ `MA_salesPkgMix_byMarketPlatform_2025-01_2026-06.csv`, gộp mọi thị trường/platform, theo tháng.
- Phân loại SKU: `*.ai.*`/`ai.*` = AI riêng; `*.maii.*` = combo Premium+AI (xác nhận từ Product Marketing); còn lại = Premium thường.
- Ma trận chuyển đổi first_product_id → product_id (lần mua 2+) từ Google Sheet, gộp theo nhóm SKU ở trên.

### Caveats
- **Kết luận "plateau 11-14%" dựa trên trung bình nửa năm** (H2/2025 vs H1/2026) — chưa vẽ chuỗi theo tháng chi tiết cho toàn giai đoạn T02/2025-T06/2026, có thể che khuất xu hướng tăng/giảm con bên trong.
- **Baseline 20.76% có 2 giới hạn phương pháp:** (1) đơn vị là lượt giao dịch, chưa xác nhận unique user; (2) loại trừ hoàn toàn nhóm Lifetime (không có "lần mua 2") — quy mô cơ hội thực tế trên toàn bộ user Premium cần tính lại nếu muốn số chính xác hơn.
- Order share AI (13%) > revenue share AI (9.5%, mục 1.1) tương thích với giả thuyết "phụ phí AI chưa đủ giá trị cảm nhận", nhưng không loại trừ giải thích thay thế (AI thường bán kèm gói ngắn hạn/giá thấp theo cấu trúc sản phẩm). Chưa có test giá/packaging riêng để kiểm chứng trực tiếp — nếu muốn kết luận chắc hơn về giá, cần 1 nhánh A/B giá tách biệt (chưa đưa vào chiến dịch mục 2.3, vốn tập trung Lifetime).
- **Renewal rate cấp user cho nhóm Premium mua theo kỳ hạn** (mục 2.2) — đã có data "mua lại hay không & mua gì" (mục 2.1) nhưng **chưa gắn được đúng ngày hết hạn** của từng gói để đo tốc độ renew ngay sau hết hạn vs. renew muộn.
- AI package share (mục 1.1) tính đến 2026-06 (data mới nhất có trong Raw Data); chưa gồm tháng 07/2026. Data mua gói lần 2+ (mục 2.1) tính đến T07/2026.
- Chưa theo dõi ARPPU tổng cùng lúc với attach rate AI trong lịch sử — nếu tăng attach AI đi kèm giảm ARPPU (khách vốn định mua Premium giá cao bị hướng sang AI giá thấp hơn), hiện chưa có cách phát hiện sớm; nên thêm theo dõi ARPPU song song khi đo hiệu quả chiến dịch 5 ngày ở mục 2.3.

### Nguồn dữ liệu
- `Raw Data/Business Metrics/Sales Package Structure/2025/MA_salesPkgMix_byMarketPlatform_2025-01_2026-06.csv`
- Google Sheet "[TrangTTQ] Performance Tháng 7/2026" — tab "Trang tính179": data lượt mua gói lần 2 trở đi (product_id × first_product_id × Count), T01–T07/2026
- Google Sheet cùng file — tab "CampAI_Plan Noti": lịch sử push notification AI T07-08/2025
- Xác nhận trực tiếp từ Product Marketing (Trang TTQ), 11/08/2026: lý do AI ít được marketing trước đây, phân loại nhóm SKU "maii"
