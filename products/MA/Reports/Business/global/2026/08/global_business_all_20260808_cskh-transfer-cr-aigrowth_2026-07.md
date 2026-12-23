# BÁO CÁO — Vì sao đơn chuyển khoản bị CSKH từ chối (CR CS)

**Ngày báo cáo:** 2026-08-08
**Yêu cầu bởi:** Product Marketing - TrangTTQ
**Phân tích bởi:** Claude (phối hợp trực tiếp cùng Product Marketing)
**Period:** Tháng 07/2026
**Period so sánh:** PoP (T06/2026) và YoY (T07/2025) cho CR CS — xem mục 1
**Nguồn dữ liệu:** Export CSKH (log lý do rớt đơn chuyển khoản T07/2026, 815 dòng) + dashboard hệ thống (bảng CR/Tổng đơn/Đơn hoàn thành T07/2026)
**Scope:** Đơn thanh toán bằng chuyển khoản ngân hàng (banking), mọi thị trường có phát sinh đơn (không riêng VN — data cho thấy Japan/Indonesia/Myanmar chiếm đa số).

**Báo cáo liên quan:** Chiến lược đẩy gói AI/Premium tách riêng ở `global_business_all_20260808_ai-premium-upgrade-strategy_2026-07.md`.

---

## 0. Chốt

- **Tình hình:** CR CS tháng 07/2026 = 43.09% (518/1202 đơn chuyển khoản CS xử lý). PM (San) giao tìm phương án **tăng** hướng tới 50% — theo cách hiểu của Product Marketing khi trao đổi nội bộ, đây là mục tiêu định hướng chứ không phải mốc cứng phải chạm đúng trong 1 đợt (chưa có xác nhận bằng văn bản trực tiếp từ PM). 81.5% đơn rớt (664/815 log) mang nhãn "quá hạn chuyển khoản, hệ thống tự hủy đơn".
- **Đã loại 1 giả thuyết:** Cửa sổ 3 ngày **đã luôn là 3 ngày**, không bị siết lại trong giai đoạn so sánh (xác nhận trực tiếp từ Product Marketing) — loại hẳn khả năng "đổi policy" là nguyên nhân cú tụt CR CS YoY. Đối chiếu tỷ lệ "quá hạn" trong nhóm đơn rớt theo thị trường (từ chính 815 dòng data, đã verify lại số): Japan 81.5%, Indonesia 75.0%, Myanmar 90.5%, **Việt Nam (nội địa) 78.6%** — VN không thấp hơn rõ rệt so với JP/ID, nên **hạ giả thuyết "ma sát chuyển khoản quốc tế" xuống ⚠️ Assumption** (chưa loại hẳn, nhưng bằng chứng hiện có không ủng hộ mạnh như ban đầu nghĩ). Nhãn "quá hạn chuyển khoản" vẫn là **trạng thái mặc định của hệ thống** khi hết 3 ngày, không phải lý do CS xác minh được với từng khách. Nguyên nhân cú tụt CR CS YoY vẫn **chưa xác định được** — còn 3 nhánh mở: dịch chuyển cơ cấu thị trường (mix), năng lực CS theo kịp khối lượng đơn, và yếu tố ngân hàng ngoài kiểm soát (xem mục 2.2).
- **Cần quyết:** (1) Duyệt để CS chủ động liên hệ và ghi nhận lý do cụ thể **trong vòng 3 ngày**, trước khi hệ thống tự hủy (theo đúng kỳ vọng vận hành đã có — CS không được để đơn trôi cho hệ thống tự xử lý); (2) Duyệt thử nhắc hạn tự động sớm (email/Zalo/push) song song với CS.
- **Xu hướng:** CR CS **giảm cả PoP và YoY** — T06/2026: 45.41% → T07/2026: 43.09% (**-2.3 điểm % PoP**); T07/2025: 53.17% → T07/2026: 43.09% (**-10.1 điểm % YoY**). T06/2025 (53.29%) và T07/2025 (53.17%) là 2 tháng liền kề gần bằng nhau (chỉ 2 điểm dữ liệu, chưa đủ để khẳng định "ổn định suốt cả năm") — nhưng đủ để thấy sụt giảm ~10 điểm % đã tích lũy trong khoảng 1 năm qua, không phải biến động 1 tháng đơn lẻ.
- **Rủi ro lớn nhất:** CS chưa note đầy đủ nhật ký/level cho mọi đơn (tự nhận từ CS — nhiều đơn mới chưa chọn level dù đã liên hệ) — số liệu lý do ở mục 2 nên đọc theo hướng định hướng hành động, chưa phải bức tranh nguyên nhân đầy đủ 100%. Cùng lý do này cũng làm yếu bằng chứng của Giả thuyết 3 (mục 2.2) — thiếu timestamp liên hệ sớm trong log có thể do CS quên ghi, không hẳn do chưa liên hệ. Chưa có data theo tháng giữa T07/2025 và T07/2026 nên chưa xác định được sụt giảm xảy ra dần hay có 1 mốc gãy rõ.

---

# PHẦN 1 — Vì sao đơn chuyển khoản bị CSKH từ chối

## 1. Tổng quan mục tiêu và vấn đề

**Mục tiêu:** PM giao tăng CR CS (đơn CS chốt được / tổng đơn chuyển về CS) từ mức hiện tại lên **50%**.

**Vấn đề:** Tháng 07/2026, CS xử lý 1202 đơn chuyển khoản, chốt thành công 518 đơn — CR CS = **43.09%**, cách mục tiêu 50% là **6.9 điểm phần trăm**.

**So sánh kỳ (CR CS):**

| Kỳ | CR CS | So với T07/2026 |
|---|---:|---:|
| T06/2025 | 53.29% | — |
| T07/2025 (YoY) | 53.17% | -10.08 điểm % |
| T06/2026 (PoP) | 45.41% | -2.32 điểm % |
| **T07/2026 (hiện tại)** | **43.09%** | — |

CR CS ổn định quanh 53% suốt giữa 2025, đến T06-T07/2026 còn 43-45% — giảm liên tục cả PoP và YoY, không phải dao động ngẫu nhiên 1 tháng.

| Chỉ số | Giá trị (T07/2026) |
|---|---:|
| Tổng đơn (toàn hệ thống, mọi phương thức) | 1666 |
| Đơn hoàn thành (toàn hệ thống) | 982 (58.94%) |
| **Tổng đơn CS xử lý (chuyển khoản)** | **1202** |
| **Đơn hoàn thành (CS)** | **518 (43.09%)** |
| Đơn thất bại (quá hạn chuyển khoản) | 664 (55.24%) |
| Đơn khác (đắn đo / hẹn lại, chưa chốt) | 20 (1.66%) |

**Đối chiếu số liệu (kiểm tra chéo):** 518 + 664 + 20 = 1202 — khớp tuyệt đối với số hệ thống báo cáo. Riêng 464 đơn chênh lệch giữa "Tổng đơn" (1666) và "Tổng đơn CS" (1202) đều là đơn hoàn thành tự động (không qua CS) — khớp đúng phần chênh giữa "Đơn hoàn thành" toàn hệ thống (982) và của CS (518). Số liệu 2 nguồn độc lập (log CSKH + dashboard hệ thống) khớp nhau hoàn toàn.

## 2. Cụ thể vấn đề

### 2.1 Định lượng

Log CSKH tháng 07/2026 ghi nhận **815 lượt gắn lý do** cho đơn chuyển khoản không thành công (bao gồm cả các lượt không tính vào "Tổng đơn CS" chính thức — xem cột ghi chú).

| Lý do | Số đơn | Tỷ lệ trên 815 | Có tính vào "Tổng đơn CS" (1202)? |
|---|---:|---:|---|
| KH quá hạn chuyển khoản, hệ thống tự hủy đơn | 664 | 81.5% | Có — đây là "Đơn thất bại" |
| KH đặt trùng đơn | 120 | 14.7% | Không — loại khỏi tổng đơn (không phải đơn mới) |
| KH tạo đơn rác | 11 | 1.3% | Không — loại khỏi tổng đơn |
| KH đắn đo chưa quyết định | 8 | 1.0% | Có — nằm trong nhóm "khác" |
| KH cần suy nghĩ thêm | 7 | 0.9% | Có — nằm trong nhóm "khác" |
| KH chốt đơn, hẹn chuyển khoản | 4 | 0.5% | Có — nằm trong nhóm "khác" |
| KH hẹn ngày khác mới chuyển khoản | 1 | 0.1% | Có — nằm trong nhóm "khác" |
| **Tổng** | **815** | 100% | |

![Tỷ lệ lý do đơn chuyển khoản bị rớt](assets/reason-pie.png)

![Số lượng đơn rớt theo lý do](assets/reason-bar.png)

**Theo thị trường** (815 lượt, mọi lý do gộp):

| Thị trường | Số đơn | Tỷ lệ |
|---|---:|---:|
| Japan | 572 | 70.2% |
| Indonesia | 112 | 13.7% |
| Myanmar | 84 | 10.3% |
| Việt Nam | 42 | 5.2% |
| Singapore | 3 | 0.4% |
| India | 1 | 0.1% |
| Australia | 1 | 0.1% |

![Số đơn rớt theo thị trường](assets/country-bar.png)

**Giới hạn của bảng thị trường:** đây là số tuyệt đối, chưa chia cho tổng số đơn chuyển khoản phát sinh ở từng thị trường. Japan nhiều đơn rớt nhất có thể chỉ vì Japan cũng là thị trường có nhiều đơn chuyển khoản nhất — **chưa thể kết luận Japan có tỷ lệ rớt cao hơn thị trường khác** (cần tổng đơn theo thị trường để tính đúng, xem Note).

### 2.2 Định tính

Lý do hệ thống gắn ("quá hạn chuyển khoản") là **trạng thái mặc định**, không phải nguyên nhân gốc đã xác minh — xác nhận trực tiếp từ CS (chị Thúy LT, 07/08/2026): hệ thống tự hủy đơn sau **đúng 3 ngày** không thanh toán, áp dụng chung mọi thị trường; nhãn này gắn tự động cho mọi đơn hết hạn mà CS chưa xác minh được lý do cụ thể với khách. CS cũng xác nhận việc note nhật ký/chọn level **chưa đầy đủ 100%** cho mọi đơn (nhiều đơn mới chưa được chọn level dù đã liên hệ) — bảng dưới nên đọc theo hướng định hướng hành động, không phải bức tranh nguyên nhân đầy đủ tuyệt đối.

**Tỷ lệ "quá hạn" trong nhóm đơn rớt, theo thị trường** (verify lại từ 815 dòng gốc — khớp đúng số thô):

| Thị trường | Quá hạn / Tổng đơn rớt | Tỷ lệ |
|---|---:|---:|
| Myanmar | 76/84 | 90.5% |
| Japan | 466/572 | 81.5% |
| Việt Nam (nội địa) | 33/42 | 78.6% |
| Indonesia | 84/112 | 75.0% |

VN không thấp hơn rõ rệt so với JP/ID — chưa đủ bằng chứng để nói riêng nhóm quốc tế bị ma sát ngân hàng nặng hơn nội địa.

| # | Giả thuyết | Bằng chứng ủng hộ | Mức tin cậy |
|---|---|---|---|
| 1 | **Ma sát chuyển khoản xuyên biên giới** — khách JP/ID/MM phải chuyển khoản quốc tế về tài khoản VN, quy trình thường lâu hơn 3 ngày. | Cơ chế 3 ngày đã xác nhận; nhưng tỷ lệ "quá hạn" của VN (nội địa, 78.6%) gần với JP/ID (75-81.5%) — không cho thấy khoảng cách rõ | ⚠️ Assumption — hạ từ Likely: bằng chứng cross-market không ủng hộ mạnh như ban đầu; Myanmar (90.5%) là ngoại lệ đáng chú ý, có thể do yếu tố khác (xem giả thuyết 5) |
| 2 | ~~Khách đổi ý / cân nhắc lại trong 3 ngày~~ | CS (Thúy LT) nêu khả năng này, nhưng Product Marketing (Trang) không đồng ý — cho rằng khách không đổi ý | **Loại** — 2 nguồn nội bộ mâu thuẫn nhau, không có số đo để trọng tài; không dùng làm căn cứ hành động |
| 3 | **Thiếu chủ động liên hệ sớm trong 3 ngày.** Nhật ký CS cho thấy hành động (gửi mail/nhắn Zalo) phần lớn diễn ra cùng thời điểm hoặc sau khi đơn đã gần/vừa hết hạn 3 ngày. | Pattern log: timestamp liên hệ thường trùng ngày hệ thống xử lý hủy | ⚠️ Assumption — bằng chứng bị nhiễu bởi chính caveat "CS chưa note đầy đủ": thiếu timestamp sớm có thể do CS quên ghi, không hẳn do chưa liên hệ |
| 4 | **Thiếu hiển thị trạng thái đơn cho khách** — 14.7% khách tạo đơn trùng. | 120/815 lượt là "đặt trùng đơn" | ⚠️ Assumption — tần suất là fact, lý do "vì sao" chưa kiểm chứng |
| 5 | **Yếu tố ngân hàng ngoài kiểm soát riêng cho Myanmar** — tỷ lệ quá hạn Myanmar (90.5%) cao vượt trội so với mọi thị trường khác; Myanmar có hạn chế chuyển khoản quốc tế mang tính cấu trúc (khủng hoảng ngân hàng/chính trị từ 2021), độc lập với cửa sổ 3 ngày hay tốc độ CS. | Tỷ lệ Myanmar cao bất thường so với JP/VN/ID (chênh 9-15 điểm %) | ⚠️ Assumption — chưa xác minh trực tiếp với bộ phận thanh toán, nhưng đáng tách riêng khỏi nhóm "quốc tế nói chung" khi cân nhắc hành động #4 |

**Nguyên nhân cú tụt CR CS YoY (T07/2025→T07/2026, -10.1 đ%) vẫn CHƯA xác định** — đã loại "đổi policy 3 ngày" (xác nhận không đổi) và hạ "ma sát quốc tế" xuống Assumption. Còn 2 nhánh chưa kiểm được vì thiếu data: (a) dịch chuyển cơ cấu thị trường — tỷ trọng đơn JP/ID/MM tăng lên so với 1 năm trước sẽ kéo CR tổng xuống dù CR từng thị trường không đổi (Simpson's Paradox); (b) năng lực CS không theo kịp khối lượng đơn tăng (~40 đơn/ngày cần liên hệ ngày 1, chưa có số headcount để so). Cả 2 cần data mới (mục Note).

**Bối cảnh thêm:** đa số khách đặt đơn chuyển khoản là khách hàng **lần đầu** (theo Product Marketing), không phải khách quen — nghĩa là nhóm này thiếu độ tin cậy/quen thuộc với quy trình thanh toán hơn, và chuyển khoản chỉ được bật cho các thị trường hệ thống hỗ trợ (không phải lựa chọn mở cho mọi thị trường).

**Lưu ý:** một phần trong 664 đơn "quá hạn" không hẳn đã mất hẳn — CS xác nhận vẫn tiếp tục follow-up sau khi hệ thống tự hủy và một số khách chốt lại sau đó (vài ngày đến 1 tháng), qua đơn mới. Số 664 là ảnh chụp cuối tháng, chưa trừ phần được "cứu" lại muộn — nếu muốn đo chính xác tỷ lệ phục hồi cần theo dõi các khách này ở kỳ sau.

## 3. Kết luận

### 3.1 Insight

**Insight trung tâm — mục tiêu 50% gần hơn con số nghe có vẻ:** CR CS hiện tại 43.09% (518/1202). Để đạt 50% (601/1202), chỉ cần thêm **83 đơn hoàn thành**. 83 đơn này nếu lấy từ nhóm "quá hạn chuyển khoản" (664 đơn) thì chỉ cần chuyển đổi thành công **12.5%** trong nhóm đó — không cần cải thiện toàn bộ 664 đơn, không cần tác động tới nhóm nhỏ (đắn đo, hẹn lại, trùng đơn).

Vì 81.5% vấn đề nằm ở đúng 1 lý do, đòn bẩy tập trung vào lý do đó (thay vì dàn trải cho cả 7 lý do) là hướng có tỷ suất tác động/nỗ lực tốt nhất.

### 3.2 Đề xuất hành động

| # | Nhóm | Hành động | Nhắm vào | Kỳ vọng |
|---|---|---|---|---|
| 1 | Vận hành CS | Chuẩn hóa: CS liên hệ chủ động trong **ngày 1** (không đợi gần hết hạn 3 ngày) + bắt buộc note lý do cụ thể/chọn level cho **mọi** đơn — theo đúng kỳ vọng vận hành đã có (CS không được để đơn trôi cho hệ thống tự hủy) | Toàn bộ đơn banking | Vừa tăng cơ hội cứu đơn, vừa làm sạch số liệu lý do cho các kỳ sau |
| 2 | Content/Notification | Nhắc tự động (email + Zalo + push in-app) tại mốc ngày 1 và ngày 2 (còn ~24h) trước khi hệ thống tự hủy ở ngày 3, chạy song song với hành động CS ở #1 | Toàn bộ đơn banking, ưu tiên JP/ID/MM | Giảm % đơn quá hạn vì quên/chưa kịp xử lý |
| 3 | Product (thay đổi nhỏ) | Hiển thị rõ trạng thái "đơn đang chờ chuyển khoản" + đếm ngược 3 ngày ngay trong app/email xác nhận | Toàn bộ khách đặt banking | Giảm nhóm "đặt trùng đơn" (120 đơn, 14.7%) |
| 4 | Product/Policy | Đánh giá kéo dài cửa sổ 3 ngày riêng cho JP/ID/MM nếu sau khi #1 triển khai vẫn còn friction ngân hàng quốc tế rõ (test A/B 1 thị trường trước khi áp toàn bộ) | JP/ID/MM | Đòn bẩy lớn nếu Giả thuyết 1 (mục 2.2) đúng — cần dữ liệu #1 để xác nhận trước khi đổi policy |
| 5 | Banner/Campaign | Với nhóm "đắn đo/cần suy nghĩ thêm" (15 đơn) — thông điệp micro-incentive có giới hạn thời gian khi CS phát hiện dấu hiệu lưỡng lự | Nhóm nhỏ, giá trị bổ sung thấp so với #1-4 | Biên độ nhỏ, làm sau khi #1-4 đã triển khai |

---

# PHẦN 2 — Đẩy gói AI cho Premium & Gia hạn Premium

## 4. Đẩy gói sub AI

### 4.1 Tỷ lệ gói AI 2025-2026 — đang tăng hay giảm

| Giai đoạn | AI share / tổng đơn | AI share / doanh thu |
|---|---:|---:|
| T01/2025 (trước khi có gói AI) | 0% | 0% |
| T02–T07/2025 (giai đoạn ra mắt, tăng dần) | 2.6% → 13.9% | — |
| H2/2025 (T08–T12/2025, trung bình) | 11.65% | — |
| H1/2026 (T01–T06/2026, trung bình) | 12.99% | 9.46% |
| PoP H2/2025 → H1/2026 | +1.3 điểm % | — |

**Đọc số:** sau giai đoạn ra mắt (đầu 2025), tỷ lệ gói AI **đã plateau quanh 11-14%** đơn suốt hơn 1 năm qua (T08/2025 → T06/2026), không có xu hướng tăng tiếp rõ rệt. Tỷ trọng doanh thu (9.46%) thấp hơn tỷ trọng đơn (12.99%) — người mua AI có xu hướng chọn gói ngắn hạn/giá thấp hơn so với mặt bằng chung, giá trị mỗi đơn AI thấp hơn trung bình.

### 4.2 Giả định yếu tố ảnh hưởng user nâng cấp AI

| # | Giả thuyết | Bằng chứng | Mức tin cậy |
|---|---|---|---|
| 1 | Phụ phí AI hiện tại không đủ tạo cảm nhận giá trị cao — dễ mua (tỷ trọng đơn cao) nhưng đóng góp doanh thu thấp hơn tỷ trọng đơn | Order share (13%) > Revenue share (9.5%) | 🟡 Likely |
| 2 | **AI trước đây bị marketing hạn chế có chủ đích** — không phải bị bỏ quên, mà vì bản thân tính năng AI khi đó "chưa hoàn thiện" (theo Product Marketing) nên không đẩy mạnh. Đã có push notification riêng cho AI (2 nhóm audience: chưa dùng thử / đã dùng hết lượt) từ 07-08/2025, nhưng ở mức độ hạn chế. | Log campaign nội bộ (CampAI_Plan Noti, T07-08/2025) xác nhận đã từng chạy, không phải "chưa từng marketing" | 🟡 Likely — xác nhận trực tiếp từ Product Marketing |
| 3 | Tính năng luyện nói AI sắp ra mắt (~20/08) là sản phẩm AI đầu tiên đủ hoàn thiện để đẩy mạnh marketing — đây là điểm chạm để phá plateau, không phải lặp lại push cũ | Marketing trước đây bị giữ ở mức thấp có chủ đích do sản phẩm chưa xong (giả thuyết 2) | 🟡 Likely — theo xác nhận Product Marketing |

### 4.3 Hành động cho ra mắt luyện nói AI (~20/08) — trọng tâm

| Nhóm | Hành động cụ thể | Đối tượng | Thời điểm |
|---|---|---|---|
| Banner | Banner riêng biệt theo use-case ("luyện nói như có gia sư riêng", không chỉ "AI mới"), đặt ở Home/Profile — 2 bản thông điệp khác nhau cho Free (convert lên Premium+AI) và Premium non-AI (upsell thêm AI) | Free + Premium non-AI | Ngày ra mắt |
| Content/Notification | Chuỗi 3 bước: teaser trước ra mắt 3 ngày → thông báo ra mắt kèm CTA vào thẳng tính năng → nhắc lại sau 3 ngày cho user đã có quyền nhưng chưa dùng thử | User đã mua AI trước đó (chưa dùng) + Premium non-AI | T-3 → T+3 quanh 20/08 |
| Product (nhỏ) | Cho phép trải nghiệm thử 1 buổi luyện nói miễn phí, đặt ngay sau một mốc hoàn thành bài học gần nhất (aha moment) thay vì chỉ nằm ở trang giới thiệu tính năng | Free + Premium non-AI | Từ ngày ra mắt |
| Campaign sale | Ưu đãi giới hạn thời gian (7-14 ngày đầu) cho Premium non-AI nâng cấp thêm gói AI | Premium non-AI (đã trả tiền, dễ upsell hơn Free) | 20/08 → đầu tháng 9 |
| Đo lường | Theo dõi tỷ lệ Premium-thường mua thêm AI ở lượt mua kế tiếp — baseline hiện tại **20.76%** (mục 5.1) — nếu sau ra mắt vẫn không nhích, tín hiệu vấn đề nằm ở giá/packaging chứ không phải thiếu use-case | — | Liên tục 30 ngày sau ra mắt, so với baseline 20.76% |

## 5. Gia hạn Premium — trọng tâm: đẩy user Premium mua thêm AI

**Vấn đề cần nêu rõ trước khi đề xuất hành động:** khoảng 80% user nâng cấp Premium mua gói **vĩnh viễn (Lifetime)** — nhóm này không có sự kiện "hết hạn" nên khái niệm "gia hạn" theo nghĩa thông thường (hết hạn → mua lại) **không áp dụng được**. Yêu cầu "làm sao để nhóm Lifetime có nhu cầu gia hạn" tự nó mâu thuẫn với chính cấu trúc gói đang bán.

**Cách trình bày đề xuất với PM** — tách rõ 2 nhóm thay vì trả lời chung:

| Nhóm | Khái niệm "gia hạn" có áp dụng? | Hướng thay thế |
|---|---|---|
| Premium **Lifetime** (đa số) | Không — không có sự kiện hết hạn | **Không phải "gia hạn" mà là "nâng cấp thêm"** — đẩy mua thêm gói AI. Đã đo được quy mô cơ hội này ở mục 5.1. |
| Premium mua theo **kỳ hạn** (1M/3M/6M/1Y/2Y) | Có — đúng nghĩa hết hạn → renew | Playbook renewal riêng (mục 5.2) |

### 5.1 Quy mô cơ hội "Premium mua thêm AI" — đã đo được từ data lượt mua thứ 2 trở đi

Từ data giao dịch mua lần 2 trở đi (7182 lượt, T01–T07/2026, đối chiếu first_product_id = gói mua đầu tiên):

| Gói mua đầu tiên | Số lượt mua lần 2+ | → Lần mua sau là AI/AI-combo | → Lần mua sau vẫn Premium thường |
|---|---:|---:|---:|
| **Premium thường** (không AI) | 6778 | **20.76%** (17.25% AI + 3.51% AI-combo) | 79.24% |
| AI-combo (Premium+AI, tên gói "maii") | 336 | 76.19% (mua lại đúng dòng AI-combo) | 23.81% |
| AI (gói AI riêng) | 68 (mẫu nhỏ) | 48.53% | 51.47% |

**Đọc số:** hiện tại, trong số user Premium thường mua thêm 1 lần nữa, chỉ **20.76%** chọn nâng lên có AI — nghĩa là **~79%** cơ hội upsell đang chưa khai thác được ở đúng thời điểm khách quay lại mua thêm. Đây là baseline cụ thể để đo hiệu quả các hành động ở mục 4.3 (đặc biệt quan trọng quanh ngày ra mắt luyện nói AI 20/08) — mục tiêu: kéo 20.76% lên cao hơn ở các lượt mua từ tháng 08/2026.

### 5.2 Đề xuất cho nhóm Premium mua theo kỳ hạn (~20%, có sự kiện hết hạn thật)

Áp dụng cùng cơ chế đã đề xuất ở Phần 1 cho nhắc hạn chuyển khoản — cùng nguyên lý "nhắc sớm, chủ động" nhưng đổi bối cảnh sang trước khi gói hết hạn:
- Nhắc tự động trước ngày hết hạn (ví dụ 7 ngày và 1 ngày) qua push/email, kèm ưu đãi renew sớm **lên thẳng gói có AI** thay vì renew nguyên gói cũ — gộp renewal + upsell AI vào 1 lần chạm.
- Theo dõi renewal rate riêng cho nhóm này (tách khỏi Lifetime) — cần data ở cấp user theo ngày hết hạn thực tế của từng gói kỳ hạn (data mục 5.1 đo được "có mua lại hay không & mua gì" nhưng chưa gắn được đúng ngày hết hạn để đo tốc độ renew ngay sau hết hạn vs. renew muộn).

---

## Note

### Phương pháp đã thực hiện
- Đối chiếu 815 dòng log CSKH với bảng KPI hệ thống (1202/518/664/20) — khớp tuyệt đối, không có sai lệch.
- Tính lại CR CS trực tiếp từ số thô (518/1202 = 43.09%) — khớp số hệ thống báo cáo.
- Tính AI package share từ `MA_salesPkgMix_byMarketPlatform_2025-01_2026-06.csv`, gộp mọi thị trường/platform, theo tháng.
- Insight "83 đơn" tính từ: Target(601) − Hiện tại(518) = 83; 83/664 = 12.5%.

### Caveats
- **Chưa có CR CS các tháng giữa T07/2025 và T06/2026** — biết điểm đầu (53%) và điểm cuối (43-45%) nhưng chưa biết giảm dần đều hay có 1 mốc gãy rõ trong năm; cần thêm các tháng ở giữa nếu muốn khoanh vùng thời điểm.
- **Chưa có tổng số đơn chuyển khoản theo từng thị trường** — bảng "theo thị trường" ở mục 2.1 là số tuyệt đối, chưa thể kết luận thị trường nào có tỷ lệ rớt cao hơn.
- **CS chưa note nhật ký/level đầy đủ 100% cho mọi đơn** (tự xác nhận từ CS) — bảng lý do ở mục 2.1-2.2 nên đọc theo hướng định hướng hành động, chưa phải bức tranh nguyên nhân đầy đủ tuyệt đối. Nhãn "quá hạn chuyển khoản" là trạng thái mặc định hệ thống gắn khi hết 3 ngày, gộp chung nhiều nguyên nhân thật chưa được CS xác minh riêng với khách.
- **664 đơn "quá hạn" là ảnh chụp cuối tháng** — CS xác nhận vẫn tiếp tục follow-up sau khi hệ thống tự hủy, một số khách chốt lại sau đó (vài ngày đến 1 tháng); số phục hồi muộn này chưa được trừ/tính riêng.
- **Renewal rate cấp user cho nhóm Premium mua theo kỳ hạn** (mục 5.2) — đã có data "mua lại hay không & mua gì" (mục 5.1) nhưng **chưa gắn được đúng ngày hết hạn** của từng gói để đo tốc độ renew ngay sau hết hạn vs. renew muộn. Riêng phần "Premium mua thêm AI" (mục 5.1) đã đo được, không còn là data gap.
- AI package share (mục 4.1) tính đến 2026-06 (data mới nhất có trong Raw Data); chưa gồm tháng 07/2026. Data mua gói lần 2+ (mục 5.1) tính đến T07/2026.

### Nguồn dữ liệu
- Log CSKH đơn chuyển khoản T07/2026 (815 dòng, do Product Marketing cung cấp trực tiếp)
- Dashboard hệ thống CR/Tổng đơn/Đơn hoàn thành T07/2026 (do Product Marketing cung cấp trực tiếp)
- Trao đổi trực tiếp với CS (Thúy LT, phụ trách vận hành CS) — 06-07/08/2026: xác nhận policy tự hủy đơn sau 3 ngày, quy trình follow-up, và mức độ đầy đủ của nhật ký CS
- `Raw Data/Business Metrics/Sales Package Structure/2025/MA_salesPkgMix_byMarketPlatform_2025-01_2026-06.csv`
- Google Sheet " [TrangTTQ] Performance Tháng 7/2026 " — tab "Trang tính179": data lượt mua gói lần 2 trở đi (product_id × first_product_id × Count), T01–T07/2026
