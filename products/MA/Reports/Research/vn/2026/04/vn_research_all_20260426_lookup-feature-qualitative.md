# Nghiên cứu định tính & định lượng tính năng Tra cứu — Mazii VN (Dự án Tăng CR)

| Field | Value |
|-------|-------|
| Report Date | 26/04/2026 |
| Period | T6/2025 – T11/2025 (dự án Tăng CR — 6 phase) |
| Market | Vietnam (VN) |
| Nguồn dữ liệu | `Raw Data/Research/Mazii_Phỏng vấn định tính_Tính năng tra cứu.xlsx` (36 sheets): khảo sát định lượng 173 mẫu (form Tally đa thị trường), phỏng vấn sâu + Usability Test 7 user VN (T9–T10/2025), khám định lượng GA4/Firebase màn Home + Tra cứu, meeting notes hàng tuần T6–T11/2025, A/B test Paywall + Handwrite (T10–T11), kịch bản Video Ads, hypothesis Splash/Onboarding, review khách hàng, hệ thống mục tiêu Q3–Q4/2025 |
| Phân tích bởi | Researcher (qualitative + quantitative + project synthesis) |
| Yêu cầu bởi | Leader MKT - LuongTD |
| Phạm vi | Phase 4 Tra cứu (chính) + cross-reference Phase 2 Splash/OBD, Phase 3 Home, Phase 5 Thanh toán |
| Frameworks áp dụng | Double Diamond (Discover→Define→Develop→Deliver), JTBD reframe theo level, ICE prioritization (Impact × Confidence × Effort) |

---

## [LAYER 1 — Quyết định cho anh] (đọc 60 giây)

### 7 insight chính

**1. Aha moment đã được xác nhận: Tra cứu viết tay — và A/B test giới hạn lượt đã cho kết quả tốt.**
Định lượng 1 năm GA4: tra cứu viết tay nằm Top AU + Top số người CR cao (xếp ngang Tra cứu Hán tự, sau Tra cứu từ vựng). Định tính 5/7 user phỏng vấn sâu (đặc biệt N2-N1 dùng Mazii lâu) gọi viết tay là "lý do chỉ vào Mazii để dùng tính năng này". Survey 173 mẫu xác nhận viết tay = hình thức #2 (72.4%) chỉ sau bàn phím (95.9%). A/B test giới hạn lượt viết tay (T10–T11) cho Key Metric `purchased` IOS +48%, Android +22% sau 3 sprint, retention không bị ảnh hưởng (-0.7% IOS, +1.2% Android), đã apply 100% và đang test tiếp ở P90. **Therefore:** Aha moment "viết khi không nhớ cách đọc" là kéo retention vượt trội + lever CR đã verified — cần giữ + mở rộng (đề xuất nghĩa khi viết từng nét, để icon sát thanh tra cứu).

**2. 85% user phỏng vấn dùng Mazii song song với AI/Google — đây là threat & opportunity ngang nhau.**
**Sản phẩm:** Mazii (MA)
6/7 user phỏng vấn nói thẳng họ dùng ChatGPT/Google bên cạnh Mazii. Pattern lặp: tra Mazii → nếu kết quả không khớp ngữ cảnh hoặc không ra → switch sang AI. Đặc biệt Ngữ pháp (7/7 không/ít dùng tab Ngữ pháp Mazii — toàn dùng AI/Google), Nhật-Nhật/Nhật-Anh, từ chuyên ngành dài, từ tượng thanh, đoạn văn dài. User càng level cao càng giảm tần suất Mazii (1/7 user N1 đi làm — chuyển hẳn sang AI để dịch văn bản công việc). **Therefore:** Mazii không cạnh tranh trực tiếp với AI bằng "thay thế" mà bằng "kết hợp — Mazii = nhanh + cộng đồng + level-aware, AI = sâu + ngữ cảnh". Cần tích hợp AI vào trong Mazii (Hội thoại AI, "XX là gì?" — đã có nhưng UI chưa rõ, user không biết) để giữ user ở lại.

**3. Pain point UI lớn nhất không phải "thiếu data" mà là "user không biết tính năng đang tồn tại".**
Hầu hết user (5/7) đoán SAI ý nghĩa các icon Ghim/Hình ảnh/Kết hợp từ/Tin tức trên màn kết quả từ vựng. 4/7 không biết nút "Phân tích" Kanji. Quy tắc nhập (Katakana viết hoa, dấu * tìm âm khuyết) — **toàn bộ 7/7 user không biết**, kể cả N1 dùng lâu năm. Tab Ngữ pháp 5/7 user không biết tồn tại hoặc không biết cách dùng. "Kết hợp từ", "Tin tức" 0/7 user dùng — thậm chí hiểu nhầm là tag chứ không phải nút. **Therefore:** vấn đề # là feature discovery, không phải feature absence. Solution: phân lại visual hierarchy + tooltip lần đầu + "random tip" trong thanh tra cứu + customize block (cho user tự sắp xếp/khóa block). Đề xuất do user chủ động đưa ra trong phỏng vấn.

**4. Hành vi tra cứu phân theo level rõ ràng — nhưng UI hiện tại "one-size-fits-all".**
N5–N4 (mới học): chủ yếu dùng bàn phím + camera vì chưa biết viết tay tồn tại, ưu tiên Nghĩa + Ví dụ + Tag JLPT. N3: bắt đầu dùng viết tay khi gặp Kanji không biết đọc. N2–N1: kết hợp viết tay + bàn phím + góp ý cộng đồng + AI; ưu tiên ngữ cảnh + cách dùng + sắc thái > nghĩa cơ bản; xem góp ý nhiều hơn (5/7 dùng góp ý, 2 user N5 không dùng). **Therefore:** sản phẩm cần lộ trình UX theo level, ít nhất là (a) hint discovery layer cho N5–N4 (giới thiệu viết tay, sổ tay, flashcard sớm), (b) advanced layer cho N2–N1 (so sánh ngữ pháp gần nghĩa, tag văn nói/văn viết, sắc thái). Tag JLPT + tag "common word" được 100% user N3+ confirm là cần.

**5. Quảng cáo là pain point # về cảm xúc — nhưng KHÔNG thể bỏ ngay (rủi ro IAA).**
Survey 173 mẫu: 56.6% user phàn nàn "chậm/bug" và **50.2% nói quảng cáo gián đoạn quá trình tra từ** — cao hơn các vấn đề khác 20–30 điểm. Phỏng vấn sâu: tất cả 7/7 user (kể cả đã Premium) đều nhắc QC là điều không hài lòng nhất, đặc biệt QC full màn hình khi đang cần tra ngay. Lý do nâng cấp Premium #1 (1/7 user khảo sát chuyên sâu) là "vì quảng cáo". **Tuy nhiên** dự án xác định không thể bỏ QC trong luồng tra cứu — vì IAA và rủi ro doanh thu. **Therefore:** giải pháp 2 nhánh — (a) Video Ads tự build (10s, kịch bản giới thiệu Aha viết tay + paywall ở giây 12) thay 1 phần QC ngoài, (b) tối ưu vị trí + tần suất + cooldown (đã set 6 phút), (c) thử Banner thay full màn cho user có behavior tra liên tục.

**6. Luồng thanh toán có 3 drop point chính — Phase 5 chưa hoàn thành nghiên cứu.**
Sheet "Trang tính42" (luồng thanh toán) ghi 3 vấn đề: (i) **Drop mạnh nhất từ màn VIP → màn PreOrder** (với dự án có CK + có màn PreOrderScr), (ii) **Từ Home → các điểm chạm nâng cấp ("Tiện ích", "Paywall") < 2%**, (iii) **Luồng chuyển khoản phân tách bắt đầu từ PreOrder — nếu break tiếp số sau rất nhỏ**. A/B test Paywall mới (T10–T11) IOS Key Metric `purchased` +17% sau 3 sprint, Android lại -9.6% (paywall cũ vẫn tốt hơn ở Android). **Therefore:** Paywall áp dụng tiếng Việt + bổ sung ảnh các ngôn ngữ khác (id/tw/us) — đang trong kế hoạch. Phase 5 (Thanh toán) chưa khám sâu — meeting 14/11 ghi "Chưa thống nhất tgian sửa lỗi dev & UI/UX, A Lâm chốt lại". Đề xuất nút one-click payment đang treo.

**7. Tiến độ dự án: Phase 1–2 hoàn thành đúng tiến độ, Phase 3 (Home) + Phase 4 (Tra cứu) chậm tiến độ ở giai đoạn Redesign/Dev.**
Phase 2 Splash+OBD đã đo kết quả: CR FO→Home IOS từ 71.49% → 90.09% (+18.6 ppt), Android từ 74.54% → 84.62% (+10 ppt), thời gian khởi động + TTFI đều dưới benchmark 2s. Phase 3 Home tiến độ chậm 10 ngày (BA + UI/UX + Dev), bộ màu mới (Premium = vàng cam, AI = xanh tím) chốt T11/2025, A/B test bắt đầu T11/24. Phase 4 Tra cứu chậm — Sprint 1 (Hình thức, gợi ý kết quả) BA viết tài liệu chậm 12 ngày, UI/UX start sprint 1 ngày 20/11, demo 21/11. **Therefore:** apply Paywall + Handwrite đã có kết quả vào T11; Sprint 1 Tra cứu (UI/UX redesign) đang vào giai đoạn dev — cần theo dõi A/B test sau ngày 25/11. Nếu chậm, mục tiêu CR 3.8% cuối T12 sẽ trượt.

### Data confidence tổng thể

| Claim | Confidence |
|-------|-----------|
| Aha moment Viết tay (CR + retention) | 🟢 Verified — định tính 5/7 + định lượng GA4 1 năm + A/B test 4 tuần đa thị trường |
| 85% user dùng AI song song | 🟢 Verified — 6/7 phỏng vấn confirm + match với behavior survey |
| Quảng cáo pain point # | 🟢 Verified — survey 173 mẫu (50.2%) + 7/7 phỏng vấn |
| Hành vi phân theo level | 🟡 Likely — 7 user phỏng vấn không phải tệp lớn, nhưng pattern rõ và match với survey |
| Drop màn VIP → PreOrder | 🟡 Likely — file Trang tính42 ghi nhưng chưa có % cụ thể, cần kéo lại từ GA4 |
| 173 mẫu là VN — | ⚠️ Cần verify — survey link Tally có 4 thị trường (VN/TW/Indo/Eng), file tổng hợp không tách rõ. Số liệu đang treat as "VN-dominant" |

---

## [LAYER 2 — Chi tiết]

## 1. Bối cảnh & Mục tiêu dự án Tăng CR

### 1.1 Bối cảnh

| Vấn đề | Diễn giải |
|--------|-----------|
| Bão hòa UA | Giá quảng cáo tăng → khó thu hút user, khó tối ưu Me/Re |
| Chưa chuẩn hóa design language | Brand + mascot chưa được phát huy → potential CR + retention chưa khai thác |
| Tỷ lệ organic cao + DAU lớn ở 1 số TT | Chưa có hoạt động kiếm tiền từ tệp này |

### 1.2 Mục tiêu (đến cuối T12/2025)

| KPI | Mục tiêu | Note |
|-----|----------|------|
| CR (AU + NU) | +20% so với T6/2025 (3.18%) → **3.8%** | Mục tiêu chính dự án |
| Retention D30 | 15% (bản 1) hoặc 10% (bản 2 — KB sau update) | Đo trên ứng dụng |
| CR Indo T9/2025 | 1.2% | TT cần dominate |
| Branding | Đưa tín hiệu vào thiết kế + UX (màu sắc, mascot, cá nhân hóa, thân thiện) | Định tính |

### 1.3 Nguồn lực

| Vai trò | Nhân sự |
|---------|---------|
| Mentor | Nguyễn Thị Ngọc Huyền |
| PM | Dương Khắc San |
| Member | Duy Đức (data + research), Nguyễn Huy Anh (UI/UX, Lead Design Thinking), Lê Ngọc Tiến (BA, QC Idea), Hoàng Văn Lâm (Dev Lead), Phương (Researcher) |
| DMM, QC Idea | Tô Minh Nguyệt |

### 1.4 Phương pháp tiếp cận

Double Diamond — Discover → Define → Develop → Deliver, áp dụng **cuốn chiếu từng tính năng** (mobile-first), không redesign toàn bộ một lúc.

Quy trình từng phase: Xác định tính năng → Khám & Đặt giả thuyết → Nghiên cứu (optional) → Thiết kế giải pháp → Dev → A/B test → Triển khai.

Công cụ: GA4, Firebase, BI (phân tích) — Google Form, In-depth interview (research) — Figma (design) — Firebase Remote Config (A/B test) — Jira/Trello (quản lý).

---

## 2. Roadmap & Status từng Phase

### 2.1 Bảng tổng quan 7 phase

| Phase | Hạng mục | Timeline plan | Status (đến 21/11/2025) | Outcome chính |
|-------|----------|---------------|-------------------------|---------------|
| **Phase 1** | Chuẩn bị + xác định ưu tiên | 14/7 – 28/7/2025 | ✅ Hoàn thành | Danh sách tính năng theo ưu tiên CR + KPI baseline 3.18% |
| **Phase 2** | Splash + Onboarding | 28/7 – 8/8/2025 | ✅ Hoàn thành (T8) | CR FO→Home IOS 71.5% → 90.1%, Android 74.5% → 84.6% |
| **Phase 3** | Home | 11/8 – 29/8/2025 (plan) → kéo dài tới T11 | 🏃 Đang triển khai (chậm 10 ngày) | Wireframe Home mới + survey ~150 phản hồi tích cực + bộ màu mới chốt T11. A/B test bắt đầu 24/11 |
| **Phase 4** | Tra cứu | 20/10 – 21/11/2025 (plan) → kéo dài | 🏃 Đang triển khai | Apply Paywall + giới hạn Handwrite (CR tốt). Sprint 1 redesign (Hình thức, gợi ý kết quả) đang dev |
| **Phase 5** | Luồng thanh toán | T11/2025 onward | 🟡 Mới khám pha 1 | Identify 3 drop point chính. Lỗi VIP/PreOrder Nhật chưa fix xong |
| **Phase 6** | Học tập & Sổ tay | 1/9 – 26/9 (plan, lùi) | ⏸ Chưa start | — |
| **Phase 7** | Dịch & Dịch ảnh | 29/9 – 17/10 (plan, lùi) | ⏸ Chưa start | (Phase 7 còn 1 mục Cộng đồng 24/11–12/12) |

### 2.2 Phase 4 Tra cứu — chi tiết hạng mục

| Hạng mục | Task chính | Status | PIC |
|----------|------------|--------|-----|
| 4.1 Nghiên cứu định tính | Khảo sát 4 TT (Tally — VN/TW/Indo/Eng) + Tách theme | ✅ Hoàn thành | Phương + Đức |
| 4.2 Khám định lượng | GA4: Hình thức tra (5) → Nội dung tra (4 màn) → CR | ✅ Hoàn thành (Đức/Tiến) | Đức |
| 4.2 Phỏng vấn sâu + UT | 7 user (N5→N1, IOS+Android) — 25–26/9 | ✅ Hoàn thành | Đức + Phương |
| 4.3 A/B Paywall + Giới hạn viết tay (Sprint 1) | T10/14 setup → T11/7 chốt apply | ✅ Apply (Handwrite tốt 2 platform, Paywall IOS tốt) | Khắc San |
| 4.3 A/B Sprint 2 (P90, bổ sung ảnh đa ngôn ngữ) | T11/14 start | 🏃 Chậm tiến độ (lỗi Firebase) | Khắc San |
| 4.3 Video Ads luồng tra cứu | Frame Figma + kịch bản 10s | ✅ Hoàn thành (frame) — Test sau Home | Đức + Huy Anh |
| 4.4 Redesign — BA tài liệu Sprint 1 | 5/11 (delay → 17/11) | 🟡 Chậm | Tiến |
| 4.4 Màu Branding | Premium vàng cam, AI xanh tím | 🏃 Đang triển khai | San + Huy Anh |
| 4.4 Wireframe → UI Sprint 1 | Start 20/11, demo 21/11 | 🏃 Chậm | Huy Anh |

---

## 3. Hành vi tra cứu — Khảo sát định lượng 173 mẫu

### 3.1 Mục đích sử dụng Mazii (chọn nhiều)

| Mục đích | Tỷ lệ |
|----------|-------|
| Tra cứu | 85.0% |
| Học tập (luyện đọc, ôn JLPT, học từ vựng/kanji/ngữ pháp) | 74.6% |
| Dịch | 63.6% |
| Thi thử JLPT | 17.3% |
| Mục đích khác | 8.7% |
| Đọc báo | 6.4% |
| Luyện nói | 6.4% |

**Diễn giải:** Tra cứu là "core job" rõ ràng. Học tập + Dịch là 2 sub-job phụ trợ. Phần Cộng đồng / Đọc báo / Luyện nói thấp <10% — nhỏ nhưng vẫn là retention driver theo nhóm.

### 3.2 Yếu tố giữ chân (vì sao quay lại Mazii)

| Yếu tố | Tỷ lệ | Chi tiết |
|--------|-------|----------|
| Tiện lợi & dễ sử dụng | 35% | Giao diện thân thiện, web+app, tra nhanh, "quen rồi không bỏ được" |
| Học tập & thi cử | 25% | JLPT, từ vựng/kanji/ngữ pháp/quiz, ngành ngôn ngữ |
| Tính năng phong phú | 20% | Viết tay, romaji, bộ thủ, hướng dẫn viết, phát âm, hán việt, dịch đoạn, từ vựng đầy đủ |
| Cộng đồng & góp ý | 10% | Comment hiểu ngữ cảnh, cộng đồng đông, tin tưởng |
| Độ tin cậy | 7% | "Không có app nào tốt hơn", chuyển từ Hanzii sang |
| Khác (công việc, được giới thiệu, không có thay thế) | 3% | — |

### 3.3 Hình thức tra cứu (chọn nhiều)

| Hình thức | Tỷ lệ dùng | Lý do nếu ít dùng |
|-----------|-----------|--------------------|
| Bàn phím | 95.9% | (Default) |
| Viết tay | 72.4% | — |
| Quét hình ảnh (Camera) | 42.3% | — |
| Giọng nói | 8.1% | "Phát âm không chuẩn, mic hỏng, lười nói, khó nhận diện, không tiện ở nơi công cộng/công ty" |
| Bộ thủ | 8.1% | "Không nhớ/không thuộc bộ thủ, phức tạp, mất thời gian, chưa quen" |

**Diễn giải:**
- Bàn phím + Viết tay + Camera là Top 3 — match với hành vi định lượng GA4 1 năm.
- Voice + Bộ thủ <10% → niche, không phải lever CR.
- Camera 42.3% thấp hơn Viết tay 30 ppt — phù hợp với nhận xét "FO clicked cao nhưng tần suất không nhiều, hơi khó dùng" (sẽ khám sâu ở Phase 7 Dịch ảnh).

### 3.4 Khó khăn nội dung tra cứu (top issues)

| Khó khăn | Tỷ lệ |
|----------|-------|
| Đề xuất từ không như mong đợi | 39.0% |
| Thiếu thông tin từ vựng (nghĩa, ví dụ, furigana, audio) | 33.7% |
| Giải thích phức tạp / khó hiểu (từ vựng, ngữ pháp, hán tự) | 32.0% |
| Sắp xếp hiển thị nội dung tra cứu chưa hợp lý | 27.9% |
| Không phân loại từ loại / cách đọc (từ vựng, kanji) | 20.9% |
| Sai thông tin từ vựng | 19.2% |
| Không gặp khó khăn | 4.7% |

### 3.5 Khó khăn giao diện tra cứu (top issues)

| Khó khăn | Tỷ lệ |
|----------|-------|
| **Quảng cáo gây gián đoạn** | **56.6%** |
| Chậm / bug | 35.8% |
| Sắp xếp nút chưa tối ưu | 31.2% |
| Thanh tìm kiếm khó nhận diện | 14.5% |
| Không gặp khó khăn | 6.9% |

### 3.6 Kỳ vọng cải thiện (định lượng)

| Kỳ vọng (nội dung) | Tỷ lệ |
|---------------------|-------|
| Đề xuất từ liên quan đúng trình độ | 74.0% |
| Cải thiện chất lượng dịch | 69.4% |
| Thêm nội dung liên quan (chuyên ngành, trình độ, số lượt tra) | 65.9% |
| Phân loại từ vựng theo cách đọc | 42.8% |
| Khác (ví dụ/video/hình minh họa, ít QC, JLPT tag, AI ngữ cảnh, sổ tay) | 6.9% |

| Kỳ vọng (giao diện) | Tỷ lệ |
|----------------------|-------|
| Hiển thị đơn giản & trực quan | 74.0% |
| Tốc độ tra cứu nhanh hơn | 62.4% |
| Thêm chức năng nâng cao (nhắc từ, AI, chạm dịch) | 60.7% |
| Khác (cải thiện dịch câu, ẩn cột Hỏi Đáp, tag JLPT, AI ngữ cảnh, sổ tay…) | <1% |

---

## 4. Aha moment & yếu tố giữ chân — Phỏng vấn sâu 7 user

### 4.1 Tệp đáp viên

| # | Tên | Level | Nền tảng | Profile |
|---|-----|-------|----------|---------|
| 1 | Đàm Đình Hảo | N5 | iOS | Sinh viên năm 3, mới học, chưa dùng app nhiều |
| 2 | Trần Anh Quân | N4 | iOS | Sinh viên năm 2, mục tiêu đi Nhật |
| 3 | Lê Gia Linh | N3 (N4 rộng) | iOS | Sinh viên năm 2 HANU, mới dùng Mazii từ T9/2024 |
| 4 | Vũ Bình An | N2 | Android | Sinh viên năm 2 HANU, gắn bó với Mazii |
| 5 | Lê Thị Thu Thuỷ | N2 | iOS | Học 2-3 năm, dùng iPad học |
| 6 | Trọng Anh | N1 | (iOS) | Đã đi làm, gắn bó từ N5/N4, gần đây giảm tần suất do dùng AI cho công việc |
| 7 | Thúy | N3 | (iOS) | 19 tuổi, học từ T7/2024, đỗ N3, chuẩn bị XKLĐ. Đã nâng cấp Premium |

**Phân loại:** 4 bạn N5–N3 (mới học) + 3 bạn N2–N1 (lâu năm). 5/7 sinh viên ngành ngôn ngữ Nhật, 1 sensei tại Nhật, 1 lao động tự do chuẩn bị XKLĐ.

### 4.2 Top Aha moment (theo phỏng vấn)

| Tính năng | Tỷ lệ user gọi là Aha | Trích dẫn user |
|-----------|----------------------|-----------------|
| **Hán tự + Tra cứu Viết tay** | 4/7 (≈60%) | "Vào Mazii chỉ để dùng viết tay" / "Chỉ cần viết vài nét mà nhận diện được chữ" / "Khả năng nhận diện 99% là ra kết quả" |
| **Góp ý của cộng đồng** | 4/7 (≈60%) | "Phản xạ — xem góp ý trước, nhiều like uy tín" / "Giúp confirm phần nghĩa/cách đọc bị sai" / "Đọc mẹo nhớ Kanji ở góp ý" |
| Camera (quét văn bản) | 2/7 (≈30%) | "Quét được dùng làm tài liệu dạy học" |
| Flashcard / Sổ tay | 1/7 (≈15%) | "Tra cái bấm dấu cộng luôn — tiện hơn Quizlet vì kết hợp với tra từ" |

### 4.3 Không hài lòng (theo phỏng vấn)

| Vấn đề | Tỷ lệ user phàn nàn |
|--------|---------------------|
| Quảng cáo (full màn, chờ lâu, gián đoạn) | 4/7 |
| Dialog Copy của iOS (hỏi mỗi lần) | 1/7 |
| Crash app (lúc quan trọng) | 1/7 |
| Giới hạn chức năng free | 1/7 |

### 4.4 Tại sao user lên Premium / chưa lên

| Lý do nâng cấp Premium | Câu chuyện user |
|------------------------|-----------------|
| **Vì Quảng cáo** | "Trước kia 7/10 — quảng cáo nhiều, giới hạn chức năng. Bây giờ 9/10" (Thúy N3) |
| Sổ tay không giới hạn | "Muốn tạo nhiều sổ tay hơn" (Vũ Bình An N2) |
| Thi thử | (Thúy N3) |
| Sử dụng lâu dài → nâng | (Thúy) |
| "Vì là nhà tài trợ" | (Trần Anh Quân — chưa thực sự cần Premium) |

| Lý do chưa nâng cấp | Câu chuyện user |
|---------------------|-----------------|
| Sử dụng miễn phí được | "Free đang đáp ứng" (Hảo N5) |
| Không thấy giá trị Premium rõ | "Không nhớ Pre có những tính năng nào" (An N2) |
| Chỉ lăn tăn quảng cáo | "Ưa thích banner hơn full màn" |
| **Không biết Premium khác bản thường ở đâu** | (Hảo N5 — quan trọng cho NU/N5) |

### 4.5 Sẵn sàng trả phí — yếu tố quan trọng nhất (Trọng Anh N1 — đã có insight bán hàng)

> "Sẵn sàng trả phí nếu: nhanh + chính xác / chi phí hợp lý / **có tích hợp AI** (hầu hết ứng dụng học tập đều đã có)."

→ AI integration đang là default expectation, không phải differentiator.

---

## 5. Pain points nội dung — Phỏng vấn sâu chi tiết

### 5.1 Tra cứu Từ vựng

#### 5.1.1 Top 3 thông tin user quan tâm khi tra từ

| Thông tin | Tỷ lệ user (7 mẫu) |
|-----------|---------------------|
| Ví dụ | 6/7 (85%) |
| Nghĩa | 5/7 (60%) — đặc biệt N5–N4 |
| Hán tự & Từ liên quan | 2/7 (30%) |
| Cách đọc & Từ loại | 1/7 (15%) |

#### 5.1.2 Pain — Icon + Tag không hiểu / không dùng

| Icon/Tag | Tỷ lệ dùng (7) | Vấn đề |
|----------|---------------|--------|
| Loa (cách đọc) | 5/7 | Có ích — dùng nhiều |
| Sổ tay (dấu +) | 3/7 | Hữu ích, nhưng N5–N4 chưa biết |
| Đánh giá phát âm (mic) | 1/7 | Niche |
| **Ghim** | 0/7 | 5/5 đoán SAI ý nghĩa, hiểu là "ghim widget" |
| **Hình ảnh** | 0/7 | Chưa dùng — UI chưa rõ |
| **Kết hợp từ** | 0/7 | Hiểu nhầm là tag, không hiểu công dụng |
| **Tin tức** | 0/7 | Hiểu nhầm là tag |

→ **Action UI/UX:** phân lại visual hierarchy + tooltip lần đầu + làm nổi icon hữu ích / bớt/sửa icon không dùng.

#### 5.1.3 Pain — Đề xuất từ chưa sắp xếp theo độ phổ biến

> "Search Romanji → sai ~40% — ra từ có cùng cách đọc → phải vuốt xuống tít dưới"
> "Đôi khi gợi ý các từ không phù hợp — phương án thay thế là ChatGPT"

→ **Action Data:** sắp xếp đề xuất theo **độ phổ biến (Common Word) + level JLPT**. Đã có nguồn đánh tag "common word" (T9/2025), Tiến đang viết docs (T9/26).

#### 5.1.4 Pain — Tag JLPT chưa đủ

5/7 user N3+ nói cần tag JLPT (rõ trình độ từ) + tag "common word" (rõ độ phổ biến) + tag văn nói/văn viết (cho user N3+ phân biệt sắc thái).

> "Có thể bỏ chữ 'JLPT' — ghi N1, N2 là hiểu" (Trần Anh Quân N4)

#### 5.1.5 Pain — Góp ý cộng đồng vị trí gây tranh cãi

| Quan điểm | Tỷ lệ |
|-----------|-------|
| Để xuống dưới (góp ý sau Nghĩa + Ví dụ + Từ liên quan) | 3/7 |
| Vẫn ưa vị trí cao (xem góp ý trước Nghĩa) | 2/7 (Trọng Anh N1, một bạn lâu năm) |
| Trung lập | 2/7 |

→ **Action UI/UX:** thử **customize block** (cho user khóa/đổi vị trí block) — đề xuất user.

#### 5.1.6 Pain — Tab "Mẫu câu" tách biệt + UI Item khó hiểu

> "Đáp viên không hiểu/không biết về tab 'mẫu câu'"
> "Hành vi là xem ví dụ kèm với nghĩa, có đáp viên thấy ít ví dụ → đề xuất chuyển ví dụ từ tab 'mẫu câu' vào dưới phần nghĩa"

→ **Action UI/UX:** **Bỏ tab Mẫu câu**, gộp ví dụ vào dưới từng nghĩa (rút gọn, highlight từ vựng, từ liên quan ngay dưới).

#### 5.1.7 Pain — Việt-Nhật

| Vấn đề | Định tính |
|--------|-----------|
| Phải chọn Ja-Vi thủ công, không tự nhận diện | 5/7 không tra Việt-Nhật hoặc nhập tiếng Việt luôn |
| Tra Vi → ấn đúng nhưng gợi ý sai | 1 case (An N2): tra "chó" → đề xuất nghĩa đầu là "cẩu" |
| Khi output (nói/viết) — có xu hướng tra Việt-Nhật, input (đọc/nghe) — Nhật-Việt | (Tùy hành vi học) |

→ **Action Data + UI:** đồng bộ android giống IOS (hiện nhiều nghĩa, highlight nghĩa user search) + tự động phát hiện không cần chọn Ja-Vi. **Mức ưu tiên thấp** (ICE: Impact 1, Confidence 2, Effort 1) — nice-to-have.

### 5.2 Tra cứu Kanji

#### 5.2.1 Top 3 thông tin user quan tâm khi tra Kanji

| Thông tin | Tỷ lệ user (7) |
|-----------|----------------|
| **Cách viết** | 6/7 (≈85%) |
| **Cách đọc On Kun** | 5/7 (≈70%) |
| Hán Việt | 2/7 |
| Bộ thủ | 2/7 |
| Bình luận / Mẹo nhớ | 1/7 |

#### 5.2.2 Pain — Cách viết Kanji ở vị trí không tối ưu

> "5/5 đáp viên đều cảm thấy nên để cách viết lên trên giống web vì giống phương pháp học của họ. Nhìn cách viết và cách đọc để nhớ"
> "Trên web phần cách viết bên cạnh phần giải thích âm on kun — tuy nhiên ở dưới và cách xa trên app"

→ **Action UI/UX:** **chuyển phần cách viết Kanji lên 1st view**, gần khối âm on kun + nghĩa. Đổi font hệ thống giống cách viết.

#### 5.2.3 Pain — Nghĩa Kanji quá dài

4/7 user nói nghĩa Kanji bị dài/chưa thực tế/lười đọc/auto skip. Hầu hết chỉ đọc Hán Việt là hiểu. Khi cần — sang phần góp ý xem mẹo.

→ **Action UI/UX:** trình bày lại — gạch đầu dòng, ngắn gọn, lùi đầu dòng cho text dài.

#### 5.2.4 Pain — Phân tích bộ thủ + Mẹo nhớ bị ẩn

4/7 không biết nút "Phân tích" tồn tại. Cảm thấy hữu ích cho user học bộ thủ → đề xuất hiện luôn bộ thủ chứ không cần ấn.

→ **Action UI/UX:** show analysis result luôn (không cần click mở), kích thước nhỏ vẫn được.

#### 5.2.5 Pain — Từ vựng liên quan dài, không thiết thực

3/7 user nói từ vựng liên quan Kanji quá nhiều, không sắp xếp theo phổ biến/level → user N5–N4 chưa thấy nghĩa Tiếng Việt cũng không hiểu.

→ **Action Data:** sắp xếp từ liên quan **theo độ phổ biến + level JLPT**.

#### 5.2.6 Pain — Font khác cách viết tay

2/7 user (đặc biệt sensei N1) note: font hệ thống khác với cách viết thực tế → bị nhầm khi nhớ nét.

#### 5.2.7 Đề xuất bổ sung user đưa ra

> "Cho thêm phần mini quiz Kanji — vì nhiều kanji cách đọc gần giống nhau / chữ Hán trong từ nào, ví dụ nào" (An N2)

### 5.3 Tra cứu Ngữ pháp — gần như KHÔNG dùng

| Insight | Số user |
|---------|---------|
| **Không dùng / ít dùng tab Ngữ pháp Mazii** | 7/7 |
| Tra cả câu vào "Tra cứu từ vựng" → app đề xuất ngữ pháp + từ vựng | 2/7 |
| Học theo giáo trình / Google / web trung tâm / AI | Default behavior |

#### 5.3.1 Vấn đề core

| Vấn đề | Diễn giải |
|--------|-----------|
| **Map kết quả với cách search** | User nhập hiragana, ngữ pháp viết bằng kanji → search không ra |
| Không tìm thấy/không hiểu tab Ngữ pháp riêng | Tab khác với tab Tra cứu từ vựng (từ, kanji, mẫu câu, JaJa, JaEn, video) — user không biết |
| UI kết quả căn giữa, xuống dòng tùm lum, khó quan sát | (An N2) |
| Ví dụ + ngữ pháp liên quan dài & chưa thực tế | (5/7) |
| Không có phân biệt 2 ngữ pháp gần tương đương | Đề xuất N2 — nhu cầu so sánh |
| Không có nút Báo lỗi như Từ vựng | Hot fix |

#### 5.3.2 Trích dẫn key

> "Ưu tiên tra GG, vì tra trên Mazii phải đúng từ vựng — còn GG vẫn ra + có nhiều nguồn đối chiếu" (Trọng Anh N1)
> "Tần suất tra ngữ pháp: thường dùng AI 'Hãy dạy tôi mẫu ngữ pháp này và ví dụ cụ thể' — vì chất lượng đúng và tóm tắt" (Thuỷ N2)

→ **Action priority cao:** match nhập liệu hiragana ↔ ngữ pháp kanji + redesign UI kết quả.

### 5.4 Mẫu câu / Nhật-Nhật / Nhật-Anh / Video

| Tab | Tỷ lệ user (7) |
|-----|----------------|
| Mẫu câu | 0/7 chủ động dùng — nhìn ví dụ kèm nghĩa luôn (đề xuất gộp) |
| Nhật-Nhật | 0/7 ấn vào — đọc cũng không hiểu (vấn đề trình bày) |
| Nhật-Anh | 0/7 |
| Video | 0/7 — gợi ý là video dạy ngữ pháp/từ vựng |

→ **Action UI/UX (priority thấp):** xem xét bỏ tab Mẫu câu (gộp vào Từ vựng), redesign Nhật-Nhật / Nhật-Anh nếu giữ. Video — bổ sung video dạy ngữ pháp/từ vựng.

---

## 6. Pain points giao diện

### 6.1 Quảng cáo (P1 — pain point #)

| Insight | Số/% |
|---------|------|
| Survey: QC gián đoạn quá trình tra | **50.2%** (cao hơn vấn đề khác 20-30 ppt) |
| Survey: Chậm/bug | 56.6% (gộp tổng) |
| Phỏng vấn: 4/7 phàn nàn QC | 57% |
| Action hiện tại | Cooldown 6 phút, IOS 5–6p, mỗi phiên trung bình hơn 1 QC |

**Tranh luận nội bộ:**
- Không thể bỏ QC — vì IAA và doanh thu.
- Anh San đã thử bỏ 1 tuần → check
- Anh phàn nàn chính: thời gian chờ QC quá lâu, full màn

**Solution đa nhánh:**
1. **Video Ads tự build (10s)** — kịch bản giới thiệu Aha moment Viết tay → góp ý cộng đồng → flashcard → paywall ở giây 12 (skip sau 4s). Đã có frame Figma + final tuần T11.
2. **Paywall trước khi xem QC**: "Xem QC hoặc nâng cấp để..." — chuyển QC thành trigger CR.
3. **Tối ưu vị trí + tần suất + content QC**: kéo từ "QC random" → "QC liên quan đến app".
4. **Banner thay full màn** cho user có behavior tra liên tục.

### 6.2 Dialog Copy IOS (P2 — Hot fix)

> "Cần sửa, hoặc nếu họ cần paste sẽ paste như bình thường" (5/5 đáp viên)

→ **Action:** flow accept 1 lần, lần sau không hỏi lại.

### 6.3 Crash app (P2 — Hot fix)

> "Thỉnh thoảng crash app — vào các thời điểm quan trọng. Trước khi vào app/vào được rồi → bị out" (An N2)

### 6.4 Sắp xếp nút chưa tối ưu (P2)

| Survey | 31.2% | Sắp xếp nút chưa tối ưu |
|--------|-------|-------------------------|
| Survey | 14.5% | Thanh tìm kiếm khó nhận diện |

### 6.5 Sai/Thiếu khi tra từ (Hot fix)

| Vấn đề | Diễn giải |
|--------|-----------|
| Mix hira + kata | Có TH ra kết quả/có TH không — Jisho thì ra |
| Phần âm dài "-" | Khi nhập romanji chưa có cách nhập (A San đã nhận thông tin) |
| Phân chia cấp độ JLPT IOS bị mất | Không biết từ ở trình độ nào — hot fix A Lâm |
| Ngữ pháp không có nút Báo lỗi | Thêm nút |

### 6.6 Quy tắc tra ngầm — 7/7 user không biết

| Quy tắc | Vấn đề |
|---------|--------|
| Katakana phải viết hoa | 7/7 user cả Android và IOS không biết |
| Dấu `*` để tra âm giữa/cuối | 7/7 không biết — thay vào đó dùng Google rồi copy vào Mazii |
| Android: gợi ý + hướng dẫn tra cứu KHÔNG hiển thị như IOS | Android chỉ hiện lần đầu, IOS hiển thị thường xuyên hơn |

→ **Action:** đồng bộ Android giống IOS + thanh tra cứu hiển thị **random tip** + phần `*` nổi hơn.

---

## 7. User behavior với AI/Google song song Mazii (Competition Pattern)

### 7.1 Định lượng

| Insight | Tỷ lệ |
|---------|-------|
| 6/7 user phỏng vấn nói dùng AI/Google bên cạnh Mazii | **85%** |
| 7/7 không/ít dùng tab Ngữ pháp Mazii — tra Google/AI | 100% |

### 7.2 Pattern khi nào switch sang AI

| Trigger | Tỷ lệ user |
|---------|-----------|
| Tra Mazii không ra kết quả | 5/7 |
| Cần ngữ cảnh / cách dùng / sắc thái | 4/7 |
| Cần dịch đoạn dài / câu phức tạp / chuyên ngành | 3/7 |
| Tra ngữ pháp | 7/7 |
| Cần so sánh / double-check | 4/7 |

### 7.3 Trích dẫn user

> "Mazii dịch từng chữ Hán 1 hoặc 2 chữ Hán 1. Tra theo chuyên ngành nhiều chữ Hán 1 cụm → đôi khi ChatGPT dịch không ra → gõ lên Mazii không ra nghĩa tiếng Việt là gì" (An N2)
>
> "Càng học lên cao càng bớt sử dụng Mazii vì khi dịch nâng cao không đúng và sát" (Thuỷ N2)
>
> "Hiện đi làm → cần dịch văn bản công việc nhiều → dùng AI thay thế. Trước đi học → tra từ/kanji nhiều thì dùng Mazii" (Trọng Anh N1)
>
> "Phương pháp 'Viết nguyên cụm không có nghĩa → tách 2 từ 1 rồi tự ghép → xem góp ý cộng đồng'" (An N2 với từ chuyên ngành "hội nghị thượng đỉnh")

### 7.4 Insight chiến lược

**(a) Mazii không thua AI trong "tra từ đơn" (96% ra kết quả Kanji, gợi ý từ ổn) — thua trong "ngữ cảnh + sắc thái + đoạn dài + ngữ pháp".**

**(b) User KHÔNG bỏ Mazii — họ dùng kết hợp.** Pattern: "tra Mazii trước → góp ý cộng đồng → AI để confirm". Đây là điểm tựa bảo vệ Mazii khỏi cannibalization từ AI thuần.

**(c) AI integration đã là expectation — không phải differentiator nữa** (Trọng Anh N1: "hầu hết app đã có AI"). Mazii có Hội thoại AI nhưng chỉ 0.41% user dùng → UI/discovery vấn đề.

→ **Đề xuất chiến lược:**
1. **Tích hợp AI sâu vào trong Mazii** — Hội thoại AI theo chủ đề đã có (yếu nhất phần discovery), Chat tự do AI mới ra (T7-T8/2025, AI_ChatbotScr_Show 33K AU/1 tháng).
2. **Định vị "Mazii = nhanh + cộng đồng + level-aware. AI = sâu + ngữ cảnh"** — đừng cố thay AI.
3. **Cải thiện ngữ pháp + cách dùng + sắc thái** — đây là 3 kẽ hở lớn nhất user phải sang AI.

---

## 8. Đề xuất cải thiện theo Feature (từ phỏng vấn)

### 8.1 Bảng tổng hợp ICE

(Impact 1-3 = thấp-cao | Confidence 1-3 | Effort 1-3 = thấp-nhanh ngược lại)

| Vấn đề/Cơ hội | Loại | Đề xuất | I | C | E | Status |
|---------------|------|---------|---|---|---|--------|
| **Tra cứu Viết tay = Aha moment** | CR | Đề xuất kanji/từ vựng khi viết từng nét + Giới hạn lượt viết tay free + Nút chuyển nhanh sang viết tay ở bàn phím | 3 | 3 | 1 | A/B đang test (sprint 2 P90) |
| **Quảng cáo gián đoạn** | CR | Paywall trước khi xem QC + Tối ưu vị trí/tần suất + QC Video về app | 2 | 2 | 2 | Video Ads frame done |
| **Phân tích Kanji ẩn** | CR | Hiện luôn bộ thủ, không cần ấn | 2 | 3 | 1 | Backlog redesign |
| **Quy tắc nhập (Katakana, *) — không ai biết** | UI/UX | Đồng bộ Android = IOS + Random tip thanh tra cứu + nổi `*` | 2 | 2 | 1 | Backlog |
| **Việt-Nhật chưa tự nhận diện** | UI/UX | Tự phát hiện không cần chọn Ja-Vi + Đồng bộ android = IOS gợi ý nghĩa | 1 | 2 | 1 | Low priority |
| **Đề xuất từ chưa theo độ phổ biến** | Data | Sắp xếp theo độ phổ biến + Tag JLPT/Common word | 3 | 3 | 2 | Tiến viết docs T9/26 |
| **Tag JLPT + Common word** | Data + UI | Bỏ chữ "JLPT" → ghi N1, N2 / Thêm tag "common word" / Cân nhắc tag văn nói/văn viết | 3 | 3 | 1 | Apply T11/14 |
| **UI Item icon khó hiểu** | UI/UX | Phân lại vị trí, bớt/sửa icon Ghim, Hình ảnh, 6 loa, Kết hợp từ, Tin tức | 3 | 3 | 2 | Backlog Sprint 1 |
| **Cách viết Kanji vị trí không tối ưu** | UI/UX | Chuyển lên 1st view + đổi font hệ thống = font viết tay | 3 | 3 | 1 | Backlog Sprint 1 |
| **Ngữ pháp không match input hiragana** | Data + UI | Map ngữ pháp viết kanji ↔ user nhập hiragana | 3 | 3 | 2 | Backlog (chưa start) |
| **UI kết quả Ngữ pháp căn giữa, lộn xộn** | UI/UX | Redesign — căn trái, gạch phân tách, ví dụ thực tế | 2 | 3 | 1 | Backlog |
| **Tab Mẫu câu tách biệt** | UI/UX | Bỏ tab — gộp ví dụ vào dưới từng nghĩa, highlight từ tra | 2 | 3 | 1 | Backlog Sprint 1 |
| **Góp ý cộng đồng vị trí tranh cãi** | UI/UX | Customize block (cho user khóa/đổi vị trí) — đề xuất user | 2 | 2 | 2 | Backlog Sprint 2+ |
| **Dialog Copy IOS** | Hot fix | Accept 1 lần, lần sau không hỏi | 2 | 3 | 1 | Hot fix |
| **Mix hira + kata không ra** | Hot fix | Product sửa lỗi | 1 | 1 | 2 | Hot fix |
| **Phân chia cấp độ JLPT IOS mất** | Hot fix | A Lâm check | 2 | 2 | 1 | Hot fix |
| **Ngữ pháp không có nút Báo lỗi** | UI/UX | Thêm nút | 1 | 2 | 1 | Hot fix |

### 8.2 Đề xuất bổ sung từ user (chưa có trong roadmap)

| Đề xuất | User đề xuất | Priority |
|---------|--------------|----------|
| Mini quiz Kanji (cách đọc gần giống / chữ Hán trong từ nào) | An N2 | Sprint 2+ |
| Đổi ký hiệu trọng âm như từ điển OJAD (ký hiệu Mazii khó nhìn) | Trọng Anh N1 | Low |
| Cách đọc viết bằng hira được rồi, romaji thừa | Trọng Anh N1 | Low |
| Mục Hán tự bị thừa (vì tab Hán tự nhanh hơn) | 2/7 | Mid |
| Kéo ảnh vào Dịch (thêm tính năng) | Phỏng vấn | Phase 7 Dịch |
| Chỉnh sửa văn phong (trang trọng/suồng sã) trong Mazii | Trọng Anh N1 (sensei tại Nhật) | Future |
| Phân tích câu (full sentence breakdown) | Trọng Anh N1 | Future |

---

## 9. Luồng thanh toán — Drop point + Hypothesis (Phase 5 chưa hoàn thành)

### 9.1 3 vấn đề chính (sheet Trang tính42)

| # | Vấn đề | Diễn giải |
|---|--------|-----------|
| 1 | **Drop mạnh nhất từ màn VIP → màn PreOrder** | Áp dụng cho dự án có CK + có màn PreOrderScr |
| 2 | **Từ Home → các điểm chạm dẫn đến nâng cấp ("Tiện ích", "Paywall") < 2%** | User không tự click vào premium |
| 3 | **Luồng Chuyển khoản phân tách bắt đầu từ PreOrder** | Nếu break tiếp số sau rất nhỏ |

### 9.2 A/B test Paywall mới (T10/14 – T11/8)

| Sprint | Period | IOS Key Metric (purchased) | Android Key Metric | Note |
|--------|--------|----------------------------|---------------------|------|
| Sprint 1 (50%) | 19/10 – 25/10 | +93% | +25% | Đầu kỳ tốt |
| Sprint 2 (100%) | 26/10 – 1/11 | +36% | -21% | IOS giữ tốt, Android chưa khả quan |
| Sprint 3 (100%) | 2/11 – 8/11 | +17% | -9.6% | IOS final tốt, Android paywall cũ vẫn tốt hơn |

**Kết luận T11/7:**
- IOS: Apply tiếng Việt → bổ sung ảnh các ngôn ngữ khác (id/tw/us) — dl bổ sung T11/12, lên app T11/14.
- Android: paywall cũ tốt hơn → giữ + thử test khác.
- Revenue: số đơn cao hơn nhưng ở Sprint 2 — revenue lại thấp hơn 61%, đến Sprint 3 chênh giảm còn ~XX% (file ghi không rõ).

### 9.3 A/B test Giới hạn viết tay (kết hợp với Paywall)

| Sprint | Period | IOS Key Metric (purchased) | Android Key Metric | Retention |
|--------|--------|----------------------------|---------------------|-----------|
| 50% | 19/10 – 25/10 | +93% | +57% | — |
| 80% | 26/10 – 1/11 | +69% | +30% | ~ |
| 100% | 2/11 – 8/11 | +48% | +22% | -0.7% IOS, +1.2% Android |

**Kết luận T11/7:** Apply 100% kết quả tốt, retention không bị ảnh hưởng. **Đề xuất next step apply và test P90** (start T11/14, RR 4-7 ngang nhau = 29% IOS, PaywallScr_Show +73%, Purchased +48% IOS / +50% Android).

### 9.4 Luồng thanh toán Nhật — Phase 5

Meeting 14/11 ghi:
- Lỗi lặp nút ở màn VIP — UI UX tư vấn nút **one-click payment** (chưa apply)
- Sửa lỗi cỡ chữ
- Tester rà soát lại 21/11 — Luồng TT
- Anh Nguyễn Huy A — Idea + đề xuất cải thiện điền form thanh toán tại NB, Indo (T11/7)

→ **Status:** Chưa thống nhất tgian sửa lỗi dev & UI/UX, A Lâm chốt.

### 9.5 Hypothesis chính (chưa được test full)

| Hypothesis | Confidence | Cần verify bằng |
|------------|-----------|------------------|
| **H1: Drop từ Home → Paywall do user chưa hiểu giá trị Premium** | 🟡 Likely | Phỏng vấn N5: "Không biết Premium và AI khác nhau" — Hảo, Quân — confirm |
| **H2: Drop từ VIP → PreOrder do form điền dài + nhiều bước** | 🟡 Likely | Cần khám funnel chi tiết - Phase 5 |
| **H3: Drop từ PreOrder → Hoàn thành CK do thiếu confirmation rõ ràng + thiếu one-click** | 🟡 Likely | Đã có hypothesis từ team UI/UX (A San, A Huy) |

---

## 10. Outcome dự án (đến 21/11/2025)

### 10.1 Phase 2 Splash + Onboarding (✅ Hoàn thành — bản chính apply T8)

| Metric | Bản cũ (8/8 – 14/8) | Bản mới (15/8 – 22/8) | Bản mới (22/8 – 28/8) |
|--------|---------------------|------------------------|------------------------|
| **CR FO → Home (IOS)** | **71.42%** | 90.09% | **91.46%** |
| Splash CR (IOS) | 82.02% | 97.74% | — |
| OB CR (IOS) | — | 90.09% | 94.25% |
| **CR FO → Home (Android)** | **74.54%** | 84.62% | **87.72%** |
| Splash CR (Android) | 83.92% (OB) | 96.86% | 98.9% |
| Thời gian khởi động IOS | — | 1.65s | 1.37s |
| TTFI IOS | — | 1.38s | 1.31s |
| Thời gian khởi động Android | — | 1.5s | 1.27s |
| TTFI Android | — | 2.66s | 2.95s |

**Kết luận:** CR FO→Home IOS **+18.6 ppt**, Android **+13.2 ppt**. Khởi động dưới benchmark 2s ở cả 2 platform. TTFI Android chưa đạt — đã apply 6.5.8 onward.

### 10.2 Phase 3 Home (🏃 Đang test — bắt đầu 24/11)

A/B Home mới (sau 15 ngày test, theo note 17/12):
- IOS: RR D1 +1.7% nhưng D8-D14 -1.7%. Purchased gần ~ chênh 3 đơn.
- Android: Các RR D1-D14 đều tốt hơn. Purchased thấp hơn 8% (95 vs 103 đơn).

**Kết luận tạm:** RR khả quan ở Android + D1 ở IOS. Purchased thấp hơn không đáng kể. Đề xuất: làm phần hướng dẫn cho Home mới + thử nút nâng cấp khác (vương miện/vương miện AI) + test vị trí banner.

### 10.3 Phase 4 Tra cứu (🏃 Apply T11/7 — Sprint 2 đang test)

| Test | Apply | Outcome |
|------|-------|---------|
| Paywall mới IOS | ✅ T11/14 | +17% purchased Sprint 3 (giảm dần từ +93% → +36% → +17%) |
| Paywall mới Android | ❌ Chưa apply | Cũ tốt hơn (-9.6% Sprint 3) |
| Giới hạn Handwrite IOS | ✅ T11/14 + test P90 từ T11/14 | +48% purchased, retention -0.7% |
| Giới hạn Handwrite Android | ✅ T11/14 + test P90 | +22% purchased, retention +1.2% |
| P90 Handwrite (test 14/11–21/11) | 🏃 | RR 4-7 = 29% IOS ngang baseline, PaywallScr_Show +73%, Purchased +48% IOS. Android: RR 23% +1%, Purchased -50% (1 đơn — sample nhỏ) |

### 10.4 Tóm tắt tổng outcome định lượng (impact CR)

| Thay đổi | Tác động ước tính |
|----------|-------------------|
| Splash + OBD optimize (Phase 2) | +18.6 ppt CR FO→Home IOS, +13.2 ppt Android |
| Apply Paywall mới IOS | +17% số đơn IOS Sprint 3 |
| Giới hạn Handwrite cả platform | +48% purchased IOS, +22% Android, retention không ảnh hưởng |

→ Mục tiêu cuối T12 = CR 3.8% (từ 3.18%). Hai cú đẩy trên đã contribute trực tiếp vào số đơn → cần đợi data tổng kết T12 để verify.

---

## 11. Hệ thống Mục tiêu (theo file Hệ thống mục tiêu)

| Market | T9/2025 (DT VND) | T10 | T11 | T12 |
|--------|------------------|-----|-----|-----|
| All (HeyJapan) | 1,045M | 1,041M | 1,175M | 1,255M |
| KR | 282M (CR 2.0%) | 281M (2.0%) | 317M (2.5%) | 339M (2.5%) |
| US | 188M (CR 2.0%) | 187M (2.0%) | 235M (2.5%) | 276M (2.5%) |
| TW | 157M (CR 2.5%) | 156M (2.5%) | 176M (2.5%) | 188M (2.5%) |
| Khác | 418M (CR 0.66%) | 416M | 446M | 452M |

**Note:** File chỉ có HeyJapan KPI, không có Mazii VN cụ thể. Mục tiêu dự án Tăng CR (3.8% cuối T12) là cho **toàn dự án Mazii** không tách thị trường.

---

## 12. Quotes nổi bật từ user

### Aha moment & Loyalty

> "Vào Mazii chỉ để dùng viết tay" — Thuỷ N2

> "Khả năng nhận diện 99% là ra kết quả" — Trọng Anh N1

> "Chỉ cần viết vài nét mà nhận diện được chữ" — Thúy N3

> "Phản xạ — xem góp ý trước, nhiều like uy tín. Không tìm được thông tin sẽ lên xem phần nghĩa. Sau này giỏi lên tra Nhật-Nhật" — Trọng Anh N1

### Ranh giới Mazii vs AI

> "Càng học lên cao càng bớt sử dụng Mazii vì khi dịch nâng cao không đúng và sát" — Thuỷ N2

> "Hiện đi làm — cần dịch văn bản công việc nhiều — dùng AI thay thế. Trước đi học — tra từ/kanji nhiều thì dùng Mazii" — Trọng Anh N1

> "Tra theo chuyên ngành nhiều chữ Hán 1 cụm — đôi khi ChatGPT dịch không ra — gõ lên Mazii không ra nghĩa tiếng Việt là gì. Phương án: viết nguyên cụm không có nghĩa → tách 2 từ 1 rồi tự ghép → xem góp ý cộng đồng" — Vũ Bình An N2

> "Ưu tiên tra GG, vì tra trên Mazii phải đúng từ vựng — còn GG vẫn ra + có nhiều nguồn đối chiếu" — Trọng Anh N1 (về Ngữ pháp)

### Pain UI

> "5/5 đáp viên đều cảm thấy nên để cách viết Kanji lên trên giống web vì giống phương pháp học của họ. Nhìn cách viết và cách đọc để nhớ" — Tổng kết phỏng vấn

> "Gợi ý cộng đồng — đa số là chưa bằng AI vì AI không phải tự chọn lọc" — Đáp viên (về góp ý cộng đồng)

> "Đáp viên không hiểu/không biết về tab 'mẫu câu' — sau khi biết thì góp ý" — Tổng kết Phase4

### Premium

> "Trước kia 7/10 — quảng cáo nhiều, giới hạn chức năng. Bây giờ 9/10" — Thúy N3 (đã nâng cấp)

> "Sẵn sàng trả phí nếu: nhanh + chính xác / chi phí hợp lý / có tích hợp AI (hầu hết ứng dụng đều đã có)" — Trọng Anh N1

> "Không biết Premium và AI khác nhau" — Đàm Đình Hảo N5

### Quảng cáo (review khách hàng)

> "Thề luôn app dạo này cái chức năng tra chữ bằng ảnh tệ vô cùng… mình đã mua gói Pro vĩnh viễn để ủng hộ nhưng phiên bản gần đây là phiên bản thất vọng nhất. Tra hầu như toàn lỗi" — Review từ khách hàng (Dịch ảnh)

---

## 13. Insight Chiến lược cho Leader MKT

### 13.1 Cái gì đã work

| Item | Evidence | Khuyến nghị |
|------|----------|--------------|
| **Aha moment Viết tay = retention + CR lever** | A/B test 4 tuần: +48% IOS, +22% Android purchased; retention không ảnh hưởng | **Mở rộng:** đề xuất kanji/từ vựng khi viết từng nét + nút chuyển nhanh sang viết tay từ bàn phím + content marketing nhấn mạnh feature này |
| **Phase 2 Splash + OBD** | CR FO→Home IOS 71.5% → 90.1%, Android 74.5% → 84.6% | **Apply chính thức từ 6.5.8 onward + monitor tiếp** |
| **Paywall mới IOS** | +17% purchased Sprint 3 | **Apply T11/14 cho VN + bổ sung ảnh đa ngôn ngữ id/tw/us** |
| **Cộng đồng & góp ý** | 5/7 user (N3+) dùng nhiều, 60% gọi là Aha | **Tăng UI nổi cho góp ý + thử cơ chế Reddit (vote up đẩy lên) + AI moderate** |
| **Tag JLPT + Common word** | 100% user N3+ confirm cần | **Apply T11/14 — gắn tag thông dụng + tag từ liên quan** |

### 13.2 Cái gì chưa work / pending

| Item | Lý do | Khuyến nghị |
|------|-------|-------------|
| **Paywall mới Android** | Sprint 3 -9.6% — paywall cũ tốt hơn | **Giữ paywall cũ Android. Test biến thể khác** (CTA, vị trí button, content) trước khi apply paywall mới |
| **A/B Home (Phase 3)** | RR D8-D14 IOS -1.7%, Purchased thấp hơn không đáng kể | **Bổ sung hướng dẫn dùng Home mới + thử nút nâng cấp vương miện/vương miện AI** |
| **Tab Ngữ pháp Mazii** | 7/7 không/ít dùng — thua Google/AI | **Priority CAO: Match input hiragana ↔ ngữ pháp kanji + redesign UI kết quả** trước Sprint 2 Tra cứu |
| **Phase 5 Thanh toán** | Chưa khám sâu, lỗi VIP/PreOrder Nhật chưa fix | **Đẩy nhanh Phase 5 sau Sprint 1 Tra cứu xong** — đặc biệt one-click payment |
| **AI integration discovery** | Hội thoại AI chỉ 0.41% user dùng, AI Chatbot mới ra 4% AU | **Marketing nội bộ + UI nổi cho AI** — nhưng đừng over-promise (AI = expectation, không phải differentiator) |

### 13.3 Gap còn lại (chưa được giải quyết)

| Gap | Tác động | Đề xuất |
|-----|----------|---------|
| **Quy tắc nhập (Katakana, *) — 0/7 user biết** | Friction âm thầm cho mọi user | Hot fix: random tip + đồng bộ Android = IOS — Sprint 1 hoặc 2 |
| **Việt-Nhật tự nhận diện** | Low priority nhưng ngứa | Backlog — không phải Sprint 1 |
| **Camera (dịch ảnh) chất lượng** | Review khách hàng kêu nặng | Khám sâu ở Phase 7 Dịch (chưa start) |
| **Hành vi user N1 đi làm chuyển sang AI** | Loss tail end của user lifecycle | Long-term: feature hỗ trợ công việc (chỉnh sửa văn phong, phân tích câu) — chưa trong roadmap 2025 |
| **Cộng đồng góp ý chưa có moderation** | Có thể bị spam, sai lệch | Đề xuất user: thuật toán Reddit (vote cao đẩy lên) + AI check |
| **Discovery tool: random tip / tooltip lần đầu / customize block** | Feature discovery là pain point # | Sprint 1 Tra cứu redesign |

### 13.4 Recommend mở rộng / dừng

| Hành động | Khuyến nghị |
|-----------|-------------|
| **Mở rộng Aha Viết tay** | Marketing + content + onboarding nhấn mạnh feature — đặc biệt cho NU/N5–N4 (chưa biết tồn tại) |
| **Mở rộng Tag JLPT + Common Word** | Apply rộng cho tất cả màn tra cứu (từ vựng, kanji, ngữ pháp, mẫu câu, từ liên quan) |
| **Giữ Tab Ngữ pháp** (không bỏ) — nhưng redesign mạnh | Vì đây là gateway potential. Bỏ = mất 1 tính năng cốt lõi |
| **Cân nhắc bỏ Tab Mẫu câu** (gộp vào Từ vựng) | 0/7 user dùng chủ động → effort thấp, impact UX cao |
| **Cân nhắc redesign Nhật-Nhật / Nhật-Anh / Video** | 0/7 user dùng — hoặc redesign hoặc bỏ. Video = bổ sung video dạy ngữ pháp/từ vựng (hứa hẹn) |
| **Dừng QC full màn trong luồng tra cứu** (hoặc giảm) | RISKY cho IAA — chỉ giảm tần suất, không bỏ. Thay bằng video Ads tự build (10s) + Banner |

---

## 14. Note kỹ thuật & Data Gap

### 14.1 Data Gap

| Gap | Nguồn |
|-----|-------|
| Survey 173 mẫu — không tách rõ % thị trường VN cụ thể | File "Tổng hợp phỏng vấn" treat as VN-dominant. Cần cross-check với link Tally gốc |
| % drop màn VIP → PreOrder cụ thể | File "Trang tính42" qualitative — chưa pull GA4 funnel |
| Phỏng vấn 7 user là tệp nhỏ — không tổng quát hóa được | Match với survey 173 mẫu xác nhận pattern key |
| File "Hệ thống mục tiêu" chỉ có HeyJapan KPI, không có Mazii VN | Mục tiêu dự án Tăng CR (3.8% cuối T12) là cho toàn Mazii |
| KPI Phase 3 Home A/B test note 17/12 chỉ có ngắn — chưa final | Cần monitor thêm |

### 14.2 Note phân tích

- Sheet "Trang tính34" + một số sheets nội bộ có form template chưa hoàn chỉnh — phục vụ KH tháng 7 (đã skip).
- Sheet "Bản sao của Tổng quan" trùng nội dung với "1. Tổng quan" — version control issue, không ảnh hưởng phân tích.
- File chứa nhiều sheet HeyJapan KPI (Sheets "Hệ thống mục tiêu", "Chỉ số hiện tại") — không liên quan trực tiếp Mazii nhưng cùng mục tiêu chung của công ty.
- Phỏng vấn 7 user diễn ra T9/25 + 26 (theo Phase4_Timeline). Apply A/B test bắt đầu T10/14. Sprint 1 Tra cứu redesign dev T11/20 onward.

### 14.3 Cross-reference với file khác

- Định nghĩa metric BM, Re scope, ASA cannibalization — xem `knowledge-base/data-notes/metric-definitions.md` và `knowledge-base/insights/asa-cannibalization.md`.
- Positioning Mazii VN — `knowledge-base/strategy/positioning-vn.md` — VN dominate, "Bạn đồng hành tiếng Nhật", brand love + community. Aha moment Viết tay + góp ý cộng đồng là 2 amplifier hoàn hảo cho positioning này.
- Hành vi học tiếng Nhật của người Việt — `Reports/Research/vn_research_all_20260413_japanese-learner-behavior.md`. Pain point "không biết bắt đầu từ đâu & mất động lực sau 3 tháng" = match với insight phỏng vấn ngữ pháp + N5 chưa biết Premium.

---

*Hết báo cáo.*
