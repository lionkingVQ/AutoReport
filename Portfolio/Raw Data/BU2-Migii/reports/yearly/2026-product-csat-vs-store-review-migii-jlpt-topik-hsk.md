---
title: "So sánh CSAT in-app và review store — Migii JLPT / TOPIK / HSK (2026)"
date: 2026-10-08
tags: [data-review-2026, csat, store-review, migii-jlpt, migii-topik, migii-hsk]
---

# So sánh CSAT in-app và review store — Migii JLPT / TOPIK / HSK (2026)

- **Nguồn 1 — CSAT in-app**: `05-Khach-hang/CSAT.xlsx`, đã convert tại [[2026-10-07-csat-tong-quan-converted]] (số tổng, theo tháng, feature, Premium) và 3 file chủ đề feedback [[2026-10-07-csat-feedback-jlpt-converted]], [[2026-10-07-csat-feedback-topik-converted]], [[2026-10-07-csat-feedback-hsk-converted]]. Kỳ: 01/01–06/10/2026. **95.594 lượt đánh giá tính năng**, 17.751 feedback có text.
- **Nguồn 2 — Review store**: Sensor Tower export (16 file CSV, file gốc ngoài repo `~/Documents/ST_data/`), Google Play + App Store. Kỳ: 07/10/2025–05/10/2026. **1.135 review** (JLPT 600 · TOPIK 318 · HSK 217). Không có review trùng.
- **Tổng hợp số store bằng script** `scripts/data_review_2026_store_reviews_summary.py` (chạy lại được, xem mục 8). Số CSAT trích nguyên từ các file convert ngày 07/10/2026.
- **Định nghĩa**: "% hài lòng" = tỷ lệ đánh giá 4–5★ ở cả hai nguồn (CSAT% top-2-box). "% không hài lòng" = tỷ lệ 1–2★.
- **Phân loại chủ đề**: CSAT do script regex do AI xây dựng; store dùng **tag AI của Sensor Tower** (gộp về bộ chủ đề CSAT) cộng thêm regex pain point do AI xây sau khi đọc toàn bộ review 1–3★. Cả hai đều có thể sai lệch → dùng để **xếp hạng vấn đề**, không dùng làm số tuyệt đối.

---

## 0. Tóm tắt điều hành

1. **Hai nguồn cho kết luận ngược nhau về xếp hạng.** CSAT in-app: JLPT 86,1% > HSK 82,8% > TOPIK 74,7%. Store: HSK 72,8% > TOPIK 66,7%* > JLPT 64,5%. JLPT dẫn đầu về CSAT nhưng **đứng cuối trên store** (rating 3,66; iOS chỉ 2,56).
   *TOPIK store thô là 79,6%, nhưng 174/318 review dồn vào T12/2025 và T6/2026 (90% là 4–5★, phần lớn là câu dài trên iOS — nhiều khả năng là đợt kêu gọi review). Bỏ 2 tháng này, TOPIK còn 66,7% 4–5★ và 24,3% 1–2★.
2. **CSAT đo "trải nghiệm học ngay sau khi dùng tính năng"; store đo "trải nghiệm trả tiền và dịch vụ".** Các chủ đề Thanh toán/kích hoạt gói, CSKH, Giá/Premium chiếm 23,2% review JLPT trên store (59% trong số đó là 1–2★) nhưng **gần như không xuất hiện trong CSAT** (≤ 2,4% feedback text). Đây là điểm mù lớn nhất của CSAT.
3. **Điểm chung cả 3 sản phẩm và cả 2 nguồn đều khen**: kho đề và bài luyện lớn, sát format đề thật, lộ trình học theo ngày, giải thích chi tiết (với người dùng tiếng Việt), giao diện dễ dùng.
4. **Điểm chung cả 3 sản phẩm và cả 2 nguồn đều chê**: (a) lỗi kỹ thuật làm **mất bài/mất tiến độ** (nhảy về câu 1, thoát app mất bài thi, không nộp được); (b) **chấm sai** (chọn đúng nhưng app chấm sai); (c) **audio nghe kém**. Lỗi kỹ thuật là chủ đề có rating thấp nhất ở cả 3 app trên store (2,2–2,6★).
5. **JLPT** — vấn đề nặng nhất: **chất lượng nội dung cho người trả phí** (giải thích thiếu/sai, dịch máy ZH/EN/ID/KO, audio AI/vang, đề lệch cấp độ), **chuyển khoản thủ công ở Indonesia khiến Premium không được kích hoạt** (30/38 review "đã trả tiền nhưng chưa có Premium" là từ ID), và **phần lý thuyết ngữ pháp biến mất sau update** (được báo từ T3 đến T9/2026, chưa sửa). Thị trường TW/JP/KR/CN trên store: 1,9–2,9★.
6. **TOPIK** — CSAT thấp nhất và **đang giảm** (Q1 76,4% → Q3 74,0% → T10 71,2%), trùng với store Q3/2026 chỉ 48,6% hài lòng. Nguyên nhân thấy ở cả hai nguồn: **bản update quý 3** (lý thuyết/từ vựng giao diện mới chữ nhỏ, ngữ pháp bị rút gọn, **tính năng Tài liệu bị gỡ** — CSAT `document` gần như không còn lượt từ T8), cộng lỗi ghi âm/nhận diện giọng, paywall quá sớm.
7. **HSK** — sản phẩm duy nhất **CSAT tăng đều** (81,9% → 84,2%) và store ổn định nhất. Điểm yếu tập trung ở **nhóm tính năng nói/AI**: `ai_writing` 52,4%, `ai_chatbot` 64,1%, `hskk` 65,7%, `pronunciation` 73,5% (CSAT); store xác nhận: HSKK không thu được giọng, chấm AI không chạy kể cả user VIP trọn đời. **Mâu thuẫn trực tiếp với định vị "AI Coach" trong chiến lược HSK 2026.**
8. **Cảnh báo chiến lược**: JLPT TW store 1,90★ (67,7% 1–2★) trong khi KR4/2026 là "Dominance TW"; ID đang trong giai đoạn diagnosis (D9) nhưng phễu thanh toán ID rò rỉ; Trục 1 "Học + Luyện" bị phản tác dụng khi chính nội dung "Học" (ngữ pháp, tài liệu) bị gỡ ở JLPT/TOPIK. Chi tiết mục 6.

---

## 1. Đọc trước khi so sánh: hai nguồn đo hai thứ khác nhau

| | CSAT in-app | Review store (Sensor Tower) |
|---|---|---|
| Quy mô | 95.594 lượt (JLPT 43.495 · TOPIK 17.195 · HSK 34.904) | 1.135 review (JLPT 600 · TOPIK 318 · HSK 217) |
| Kỳ | 01/01–06/10/2026 | 07/10/2025–05/10/2026 (có thêm Q4/2025) |
| Khi nào hỏi | Popup ngay sau khi dùng 1 tính năng (exam, practice, theory...) | User tự vào store viết — thường khi rất vui hoặc rất bực |
| Ai trả lời | Phần lớn user Free (Premium chỉ 11,8–26,4% lượt) | Tỷ trọng user đã trả tiền cao hơn nhiều (nhiều review mở đầu "đã mua Premium...") |
| Đo cái gì | Cảm nhận về **tính năng/nội dung** vừa dùng | Toàn bộ hành trình: tải → đăng nhập → paywall → **thanh toán → kích hoạt → CSKH** → nội dung |
| Text | 18,6% lượt có text, đa số rất ngắn ("ok", "tốt", "bagus") | Gần như 100% có text, dài hơn, nêu vấn đề cụ thể |
| Thiên lệch | Thiên dương (user đang học, vừa làm bài); popup `exam` hay nhận tự nhận xét điểm của bản thân | Thiên âm (negativity bias); dễ bị đẩy lên bởi chiến dịch kêu gọi review (thấy rõ ở TOPIK, HSK Q4/2025) |
| Thị trường | Có country/language rõ (trừ HSK: cột country thực chất là ngôn ngữ) | Android export theo **ngôn ngữ**: mã `US` = Android tiếng Anh, `CN` = Android zh-CN (nội dung phần lớn viết chữ phồn thể → có thể là user TW/HK); iOS export theo quốc gia (JLPT 6 nước) |

→ **Không có nguồn nào "đúng hơn"**. CSAT cho biết tính năng nào được dùng và chấm thế nào ở quy mô lớn; store cho biết **vì sao user trả tiền rồi vẫn bỏ đi / chê công khai** — đây là tín hiệu ảnh hưởng trực tiếp tới conversion của user mới (ai cũng đọc review trước khi tải).

---

## 2. Bức tranh tổng: mức hài lòng theo hai nguồn

### 2.1 So sánh 3 sản phẩm

| Sản phẩm | CSAT lượt | CSAT rating TB | **CSAT % 4–5★** | CSAT % 1–2★ | Store review | Store rating TB | **Store % 4–5★** | Store % 1–2★ | Chênh 4–5★ (store − CSAT) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| JLPT | 43.495 | 4,20 | **86,1%** | 6,9% | 600 | 3,66 | **64,5%** | 27,3% | **−21,6 điểm** |
| TOPIK | 17.195 | 4,09 | **74,7%** | 13,6% | 318 | 4,28 | **79,6%** | 15,1% | +4,9 điểm |
| TOPIK (store bỏ T12/2025 & T6/2026) | | | | | 144 | 3,85 | **66,7%** | 24,3% | **−8,0 điểm** |
| HSK | 34.904 | 4,35 | **82,8%** | 8,4% | 217 | 4,09 | **72,8%** | 18,0% | **−10,0 điểm** |

Theo platform trên store:

| Sản phẩm | Android: review · rating · % 4–5★ | iOS: review · rating · % 4–5★ |
|---|---|---|
| JLPT | 492 · 3,90 · 71,5% | **108 · 2,56 · 32,4%** (55,6% là 1–2★) |
| TOPIK | 121 · 3,98 · 72,7% | 197 · 4,46 · 83,8% (bị đẩy lên bởi đợt review 5★) |
| HSK | 118 · 4,02 · 70,3% | 99 · 4,17 · 75,8% |

**Nhận định**: JLPT iOS là "điểm đen" rõ nhất — iOS là 52% doanh thu dòng Migii theo chiến lược, và review iOS JLPT chủ yếu đến từ TW/JP/VN/ID với nội dung về chất lượng nội dung trả phí và thanh toán.

### 2.2 Xu hướng theo quý — hai nguồn có cùng chiều không?

| Quý | JLPT CSAT | JLPT store % 4–5★ (n) | TOPIK CSAT | TOPIK store % 4–5★ (n) | HSK CSAT | HSK store % 4–5★ (n) |
|---|---:|---:|---:|---:|---:|---:|
| Q4/2025 | – | 66,1% (192) | – | 88,6% (105) | – | 80,5% (82) |
| Q1/2026 | 87,9% | 68,7% (131) | 76,4% | 76,2% (42) | 81,9% | 45,8% (24) |
| Q2/2026 | **84,6%** | **56,6%** (145) | 74,2% | 82,0% (133) | 82,0% | 72,9% (59) |
| Q3/2026 | 86,5% | 65,9% (123) | **74,0%** | **48,6%** (37) | **84,2%** | 72,5% (51) |

- **JLPT**: hai nguồn **cùng chiều** — cùng đáy ở Q2/2026 (CSAT T6 chỉ 83,9%, store 56,6%), phục hồi một phần ở Q3.
- **TOPIK**: hai nguồn **cùng chiều đi xuống ở Q3/2026** (store Q3 chỉ 48,6% hài lòng, 35,1% 1–2★). Store Q2 cao là do đợt review 5★ T6/2026 (91 review 5★ trong 1 tháng).
- **HSK**: CSAT tăng đều; store Q1/2026 thấp (n=24, mẫu nhỏ, chủ yếu lỗi đăng ký tài khoản và lỗi nộp bài) rồi ổn định ~72–73%.

### 2.3 JLPT theo thị trường — chênh lệch lớn nhất nằm ở nhóm thị trường trả tiền nhiều

| Thị trường | CSAT % 4–5★ (lượt) | % lượt Premium (CSAT) | Store % 4–5★ (n) | Store rating TB |
|---|---:|---:|---:|---:|
| Indonesia | 92,0% (4.930) | 19,9% | 75,8% (194) | 4,07 |
| Việt Nam | 86,2% (2.470) | 27,2% | 72,2% (72) | 3,96 |
| Android tiếng Anh (`US`) | 84,7% (language `en`) | – | 73,1% (186) | 3,92 |
| **Đài Loan** | 84,9% (3.150) | **37,0%** | **19,4% (31)** | **1,90** |
| **Nhật Bản** (iOS JP + Android ja) | 81,8% (11.626) | 25,1% | **39,5% (43)** | 2,91 |
| **Hàn Quốc** | 84,6% (786) | 24,3% | **50,0% (20)** | 2,90 |
| **Android zh-CN** (`CN`) | 80,8% (language `zh-Hans`) | – | **39,6% (48)** | 2,83 |

→ CSAT ở TW/JP/KR trông ổn (81–85%) nhưng store cho thấy **user trả tiền ở các thị trường này đang rất bức xúc**. Lý do chủ yếu: dịch máy sang tiếng Trung/Hàn/Anh, giải thích thiếu, audio AI. Đúng nhóm thị trường mà chiến lược đặt cược (TW Dominance, KR GTM, JP 23% ngân sách).

---

## 3. Điểm hài lòng / chưa hài lòng — Migii JLPT

### 3.1 Điểm hài lòng (cả hai nguồn xác nhận)

| Điểm mạnh | Bằng chứng CSAT | Bằng chứng store |
|---|---|---|
| Kho luyện tập từ vựng/ngữ pháp/đọc lớn, bao phủ N5–N1 + JFT | `practice_word_grammar_read` 87,3% (28.066 lượt, 64,5% tổng lượt); `theory` 88,1%; `pdf` 90,8% | Tag "Service" 134 review, rating 4,71; khen "bao phủ mọi phần của kỳ thi", "kho tài liệu tải được" |
| Lộ trình theo ngày, bài ngắn 5 phút giúp duy trì học | `roadmap` 83,7% | VN/JP: "app chia lộ trình, mở app lên là học", "tăng điểm hán tự chỉ 5 phút mỗi ngày" |
| Giải thích chi tiết (người dùng tiếng Việt) | CSAT `vi` 86,2%, 63,0% là 5★ | Review VN 5★: "giải thích đáp án vô cùng chi tiết, dễ hiểu, tiền nào của nấy" |
| Hiệu quả thi thật | — | Có review JP/VN kể luyện ~700 câu trong 1 tuần, thi N3 đúng 30/35 câu |
| Thị trường Indonesia, Thái hài lòng cao | ID 92,0%, TH 89,2% | ID store 75,8% — "sangat membantu", phù hợp người mới, có cả JFT |

### 3.2 Điểm chưa hài lòng (xếp theo mức độ nghiêm trọng)

| # | Vấn đề | CSAT | Store | Đánh giá |
|---|---|---|---|---|
| 1 | **Chất lượng nội dung trả phí**: đáp án sai, chấm sai, giải thích thiếu/sai, đề lệch cấp độ (N3 ra N2/N1), câu lặp lại, đề dự đoán trùng câu Premium | "Đáp án, chấm điểm & giải thích" là chủ đề phàn nàn #1: 3,8% text; **ở Premium lên 10,4%**. Độ khó/lệch cấp 2,0% | Tag Content 116 review (19,3%), rating 2,83, chiếm 33,5% review 1–2★. Regex: chấm sai/đáp án sai 26 review; giải thích/dịch kém 23; lệch cấp độ 14 | **Cả hai nguồn — nặng nhất ở user trả phí** |
| 2 | **Dịch máy** (EN, zh-Hant, ID, KO; cả VI ở vài chỗ); thiếu bản dịch giải thích cho người dùng tiếng Trung | Dịch thuật 1,5% text; **Premium 4,7%**. CSAT `my` 76,0%, `zh-Hans` 80,8% | Tag Localization 27 review, rating 3,11. TW/CN/KR/JP/EN đều nêu "dịch máy", "đọc không hiểu", "phải học tiếng Anh trước" | Cả hai nguồn |
| 3 | **Audio nghe kém**: giọng AI/máy, vang, nhỏ, âm lượng lệch giữa bài, hai kênh lệch nhau, không có script | Audio 3,0% text; **Premium 11,8%**. `listen_practice` CSAT thấp nhất nhóm chính: 80,8%; **Premium chỉ 75,1%** (Free 93,3%); T9/2026 rơi xuống 74,1% | Regex 16 review (14 là 1–3★), chủ yếu TW/HK/JP/CN; "trả phí mà full test không phải giọng thật" | Cả hai nguồn — **user trả phí bị ảnh hưởng nhiều nhất** |
| 4 | **Đã trả tiền nhưng Premium chưa được kích hoạt** (chuyển khoản ngân hàng thủ công, gửi bằng chứng qua email, chờ duyệt) | Không đo được (chủ đề "Tài khoản & kích hoạt gói" chỉ 0,2%) | **38 review**, trong đó **30 từ Indonesia**; rải đều T10/2025–T9/2026, đỉnh T6/2026. Tag Payment 56 review (rating 2,30), Customer Support 54 (2,28). Review ID còn nói "đọc review thấy nhiều người mất tiền nên ngại mua" | **Điểm mù của CSAT** — rò rỉ conversion trực tiếp |
| 5 | **Lý thuyết ngữ pháp biến mất sau update** (Theory → Grammar trống ở mọi cấp) | `theory` CSAT giảm dần: 94,3% (T1) → 85,0% (T8) → 78,4% (T10) | 16 review nhắc nội dung bị gỡ/đổi sau update, chủ yếu ngữ pháp; báo từ T3/2026, review T9/2026 vẫn nói "gần 2 tháng chưa sửa". User Premium trọn đời nói "app không còn hữu ích" | Cả hai nguồn — **bug tồn đọng lâu** |
| 6 | **Lỗi kỹ thuật làm mất công học**: nhảy về câu 1, mất bài khi tạm dừng/thoát, mất ghi chú/tiến độ, đáp án tự đổi, lỗi 400/500, "something went wrong", Arena trống đề | Lỗi kỹ thuật 2,0% text; Premium 5,6% | Tag Performance & Bugs 75 review (12,5%), **rating 2,19**, 61,3% là 1–2★ | Cả hai nguồn |
| 7 | **Quảng cáo — kể cả với user đã trả phí**; quảng cáo chen giữa bài thi | Quảng cáo 0,9% | 16 review; nhiều review Premium 1 năm vẫn thấy quảng cáo toàn màn hình mỗi lần mở app | Chủ yếu store |
| 8 | **Paywall quá sớm / giá cao**: "5 phút đã thấy mọi thứ là Premium", bắt tạo tài khoản trước khi biết phải trả tiền; giới hạn 15 lượt luyện ngữ pháp | Giá & Premium 2,4% | Nhóm Giá/Premium 76 review (12,7%), rating 2,29; paywall sớm 10, giá cao 22 | Chủ yếu store |
| 9 | **Gia hạn tự động không báo trước, không hoàn tiền được** (KR, CN) | — | 12 review về thanh toán thủ công/gia hạn tự động/hoàn tiền | Chỉ store |
| 10 | **Đăng nhập**: vòng lặp đăng nhập, lỗi Google login, khoá tài khoản, mỗi lần mở app phải trả lời lại onboarding | 0,2% | 13 review 1–3★ | Chủ yếu store |
| 11 | **Nhạy cảm chính trị ở TW**: ngôn ngữ "Phồn thể" hiển thị cờ CHND Trung Hoa; chọn phồn thể ra giản thể và ngược lại | — | 6 review (TW/CN) gọi là "app thân Trung Cộng", "app thống chiến" | Chỉ store — **rủi ro thương hiệu tại TW** |
| 12 | **Marketing tra điểm JLPT gây phản cảm** | — | Cụm 7 review 1★ ngày 26–27/01/2026 (VN/ID): "lừa điểm", "câu view", "1 mã thi ra 3 kết quả" | Chỉ store — sự kiện đơn lẻ |

**Điểm đáng chú ý**: JLPT là app duy nhất có **CSAT của user Premium thấp hơn Free** (83,2% vs 86,8%) — trùng với store: phần lớn review tiêu cực của JLPT đến từ người đã trả tiền.

---

## 4. Điểm hài lòng / chưa hài lòng — Migii TOPIK

### 4.1 Điểm hài lòng

| Điểm mạnh | Bằng chứng CSAT | Bằng chứng store |
|---|---|---|
| Nội dung đầy đủ từ vựng + ngữ pháp sơ cấp → cao cấp, đề TOPIK phong phú | `pdf` 81,9%, `roadmap` 82,6% | Tag Content 152 review (47,8%), rating 4,58; Service 136 (4,96) |
| Luyện nghe ngày càng tốt | `listen_practice` 84,5%, tăng lên **91,8% ở T9** | Review khen ích lợi cho luyện nghe, nhiều đề để luyện |
| Lộ trình rõ ràng, giải thích dễ hiểu, phù hợp tự học/mất gốc | `roadmap` Free 90,5% | "lộ trình rõ ràng, bài tập phong phú, giải thích dễ hiểu" |
| User đang sống tại Hàn hài lòng | KR 76,3% (47,2% lượt là Premium) | Store KR 87,5% (n=24) |
| Premium hài lòng hơn Free | Premium 78,3% vs Free 73,4% | — |

### 4.2 Điểm chưa hài lòng

| # | Vấn đề | CSAT | Store | Đánh giá |
|---|---|---|---|---|
| 1 | **Bản update Q3/2026 làm giảm trải nghiệm học**: ngữ pháp bị rút gọn, giao diện từ vựng mới chữ nhỏ (tăng cỡ chữ không có tác dụng), khó tìm ngữ pháp, **gỡ tính năng Tài liệu mà không báo trước** (kể cả user đang dùng gói 1 năm) | `theory` (35,6% tổng lượt) thấp nhất: 71,0%, **giảm** Q1 4,07 → Q3 3,94 → T10 3,79; Free chỉ 68,5%. `document` từ 89 lượt (T6) → 5 (T8) | 9 review nói nội dung bị gỡ/đổi sau update; store Q3/2026 chỉ 48,6% hài lòng | **Cả hai nguồn — nguyên nhân chính khiến TOPIK đi xuống** |
| 2 | **Lỗi kỹ thuật**: không vào được app, lỗi tải đề/ảnh đề, thoát app khi làm test, lỗi tra từ, không xem được lịch sử, không đồng bộ tiến độ giữa thiết bị | Lỗi kỹ thuật 3,0% text (rating 2,78); Premium 7,1% | Tag Performance & Bugs 36 review, rating 2,28, 58,3% 1–2★ | Cả hai nguồn |
| 3 | **Ghi âm/nhận diện phát âm không hoạt động** ("nói to mà app vẫn báo không rõ, thử 10–20 lần") | Phát âm/ghi âm 0,8%; feature `pronunciation` 50% (n=6) | 3 review 1★ riêng về ghi âm, đều là user Premium | Cả hai — mẫu nhỏ nhưng rất tiêu cực |
| 4 | **Paywall sớm, giá cao**: "chỉ cho học đúng 1 bài", "chưa làm thử đã bắt mua" | Giá & Premium 3,4% (cao nhất trong 3 app) | Nhóm Giá/Premium 32 review; paywall sớm 7, giá cao 6 | Cả hai nguồn |
| 5 | **Lỗi hiển thị giá/tiền tệ ở thị trường nước ngoài**: FR thấy 18€ nhưng thanh toán 533€; RU không biết 17.000 là đơn vị gì | — | 2 review (FR, RU) | Chỉ store — **bug nghiêm trọng dù ít review** |
| 6 | **Trả tiền nhưng không mở khoá / vẫn có quảng cáo** | Tài khoản & kích hoạt gói 1,0% (52,9% 1–2★) | 5 review (US, TW, RU, VN) | Cả hai |
| 7 | **Người dùng giao diện không phải tiếng Việt kém hài lòng hơn nhiều** | `en` 59,5%, `ja` 51,8%, `my` 52,4%, `cn` 65,1% | Thiếu bản dịch tiếng Trung, phụ đề video không đổi được ngôn ngữ, menu EN dịch lạ | Cả hai nguồn |
| 8 | **Chấm sai** khi viết/chọn đúng; sai từ vựng/ngữ pháp trong nội dung | Đáp án & giải thích 1,4% | 6 review | Cả hai |
| 9 | **Đăng nhập/đăng ký** không được trên cả iPad lẫn điện thoại | Tài khoản 1,0% (rating 2,50 — thấp nhất các chủ đề) | 4 review 1–3★ | Cả hai |

---

## 5. Điểm hài lòng / chưa hài lòng — Migii HSK

### 5.1 Điểm hài lòng

| Điểm mạnh | Bằng chứng CSAT | Bằng chứng store |
|---|---|---|
| Đề thi thử đa dạng, sát đề thật, chia theo cấp độ, có căn giờ | `exam` (49% lượt) 82,9%, tăng đều lên **86,1% T9**, 89,3% T10 | "kho đề phong phú, sát thực tế", "bám sát đề HSK" — nhắc lặp lại nhiều nhất trong review 5★ |
| Đấu trường (Arena) và gamification | `hskArena` 85,8% (cao thứ 2), lên 88,9% T8 | Review khen "trò chơi ôn tập", "được thi các kỳ thi lấy tiền thưởng" |
| Giải thích chi tiết, lý thuyết dễ hiểu cho người mới | `theory` 84,9%; `pdf` 90,6% | "giải thích chi tiết", "phù hợp người mới, có mô phỏng cách viết" |
| Lộ trình cá nhân hoá | — | "lộ trình cá nhân hoá", "không phải lo hôm nay học gì" |
| CSKH (fanpage) phản hồi nhanh — ngược với JLPT | — | Tag Customer Support 25 review, rating 3,84; nhiều 5★ khen "admin hỗ trợ nhiệt tình, nhanh" |
| Giá được đánh giá hợp lý | Giá & Premium 0,7% (thấp nhất) | Tag Pricing 15 review, **rating 4,87** (gần như toàn khen giá/mã giảm giá) |

### 5.2 Điểm chưa hài lòng

| # | Vấn đề | CSAT | Store | Đánh giá |
|---|---|---|---|---|
| 1 | **Nhóm tính năng nói & AI chưa đạt kỳ vọng**: HSKK không thu được giọng, ghi âm để chấm từ vựng lỗi sau update, chấm AI không chạy, chatbot trả lời kém | **4 feature có CSAT thấp nhất**: `ai_writing` 52,4%, `ai_chatbot` 64,1%, `hskk` 65,7%, `pronunciation` 73,5%. Premium còn thấp hơn Free (`ai_chatbot` 57,6% vs 75,8%; `hskk` 61,0% vs 68,4%) | User VIP trọn đời: "không được chấm AI", "trả 109k thi thử mà chấm AI không chạy", HSKK "báo lỗi đỏ", phát âm không chuẩn | **Cả hai nguồn — ảnh hưởng trực tiếp định vị "AI Coach"** |
| 2 | **Lỗi kỹ thuật làm mất bài thi**: không nộp được bài, bấm nhầm về trang chủ mất cả bài 56 câu, nhảy về câu 1, thoát liên tục, mất audio sau ~15 phút, hiện "null" khi tra nghĩa | Lỗi kỹ thuật 1,6% text nhưng rating 2,85, 40% là 1–2★ | Nhóm Lỗi kỹ thuật 43 review (19,8% — **cao nhất 3 app**), rating 2,60, chiếm 53,8% review 1–2★ | Cả hai nguồn |
| 3 | **Audio nghe** (chậm, mất tiếng, khó nghe) | Audio 2,2% text — chủ đề phàn nàn lớn nhất của HSK; `listen_practice` 80,5% (thấp nhất trong nhóm tính năng chính) | 4 review | Chủ yếu CSAT |
| 4 | **Chấm sai** (đúng thành sai, sai thành đúng) | Đáp án & chấm điểm: 0,9% nhưng 43,6% là 1–2★; Premium 4,8% | 2 review 1–3★ (đều rất gay gắt) | Cả hai |
| 5 | **Đăng ký/đăng nhập**: không đăng ký được tài khoản, không có "quên mật khẩu", web báo sai mật khẩu, giới hạn thiết bị, update xong mất gói / không khôi phục được giao dịch | Tài khoản & kích hoạt gói 0,2% (46,2% 1–2★) | Nhóm Tài khoản 11 review, **rating 2,00**; regex 11 review 1–3★ | **Chủ yếu store** |
| 6 | **Gói và quyền lợi không rõ ràng**: mua Premium 3 tháng rồi mới biết đề thử HSK 3.0 cần gói 1 năm; đã có VIP trọn đời vẫn phải trả thêm 109k để thi thử | — | 3 review 1–2★, có review gọi là "treo đầu dê bán thịt chó" | Chỉ store |
| 7 | **UX đọc/bài làm**: chữ lý thuyết quá nhỏ (góp ý 2 tháng không sửa), nút ghi chú che chữ khi làm bài, đoạn văn HSK5 bị che, không xoay ngang trên iPad | UX/UI 0,6% | Nhóm UX/UI 26 review | Chủ yếu store |
| 8 | **Bản địa hoá cho user nước ngoài**: giao diện EN/FR vẫn còn tiếng Việt, câu trả lời AI dịch lẫn vào bài học | `en` 75,5%, `th` 71,7%, `fr` 58,3%, `ja` 51,4%, `km` 58,9% | Review FR/US/JP: "không dùng được cho người nói tiếng Pháp" | Cả hai — nhưng HSK hiện 91% user là tiếng Việt |

---

## 6. So sánh chéo 3 sản phẩm

### 6.1 Ma trận chủ đề (CSAT: % feedback text · Store: % review có tag/chủ đề)

| Chủ đề | JLPT CSAT | JLPT store | TOPIK CSAT | TOPIK store | HSK CSAT | HSK store |
|---|---:|---:|---:|---:|---:|---:|
| Khen ngợi / Happy | 53,9% | 46,2% | 57,1% | 69,5% | 65,5% | 59,0% |
| Lỗi kỹ thuật & hiệu năng | 2,0% | **15,0%** | 3,0% | **13,2%** | 1,6% | **19,8%** |
| Nội dung (đáp án/giải thích/độ sát) | 3,8%¹ | **19,3%**² | 1,4%¹ | 47,8%² | 0,9%¹ | 28,1%² |
| Giá, Premium & paywall | 2,4% | **12,7%** | 3,4% | 10,1% | 0,7% | 10,1%³ |
| Thanh toán & kích hoạt gói | 0,2%⁴ | **9,5%** | 1,0%⁴ | 5,0% | 0,2%⁴ | 7,8% |
| CSKH / phản hồi hỗ trợ | – | **9,0%** | – | 6,0% | – | 11,5%³ |
| Dịch thuật & ngôn ngữ | 1,5% | 4,5% | 0,9% | 2,8% | 0,3% | 1,8% |
| Audio & giọng đọc | **3,0%** | 1,5% | 1,4% | 0,9% | **2,2%** | 0,9% |
| Quảng cáo | 0,9% | 2,5% | 1,0% | 2,5% | 0,2% | 1,4% |
| UX/UI | 1,5% | 5,8% | 2,0% | 18,6%³ | 0,6% | 12,0% |
| Đề xuất tính năng | 2,9% | 9,7% | 3,6% | 9,7% | 2,0% | 7,8% |

¹ CSAT chỉ tính chủ đề "Đáp án, chấm điểm & lời giải thích". ² Tag Content của Sensor Tower bao gồm cả khen nội dung — với TOPIK/HSK tag này có rating 4,58/4,67 (phần lớn là khen); với JLPT rating 2,83 (phần lớn là chê). ³ Phần lớn là review tích cực (rating TB ≥ 3,8). ⁴ CSAT chủ đề "Tài khoản, đăng nhập & kích hoạt gói".

**Đọc bảng**: Audio là chủ đề duy nhất CSAT bắt được **nhiều hơn** store (vì popup hiện ngay sau bài nghe). Mọi chủ đề về **tiền và dịch vụ** (thanh toán, kích hoạt, CSKH, giá) thì store bắt được nhiều hơn CSAT từ khoảng 3 đến gần 50 lần.

### 6.2 Xếp hạng tổng hợp

| | JLPT | TOPIK | HSK |
|---|---|---|---|
| Mức hài lòng CSAT | Cao nhất (86,1%), ổn định | **Thấp nhất (74,7%), đang giảm** | Cao (82,8%), **tăng đều** |
| Mức hài lòng store | **Thấp nhất (64,5%; iOS 32,4%)** | Trung bình (66,7% nếu bỏ đợt review) | Cao nhất (72,8%) |
| Độ khớp giữa 2 nguồn | **Lệch nhiều nhất** (−21,6 điểm) | Cùng chiều đi xuống Q3 | Khá khớp |
| Vấn đề #1 | Chất lượng nội dung trả phí + thanh toán ID | Bản update Q3 gỡ/rút gọn nội dung học | Tính năng nói/AI + lỗi mất bài |
| Nhóm bị ảnh hưởng nhất | User Premium ở TW/JP/KR/CN, user ID chuyển khoản | User Free giao diện tiếng Việt (theory), user giao diện không phải tiếng Việt | User Premium mua vì AI/HSKK |
| Lợi thế được khen nhiều nhất | Kho luyện tập + lộ trình ngày | Nội dung đầy đủ + luyện nghe | Kho đề sát đề thật + Arena + CSKH |

---

## 7. Đối chiếu chiến lược — cảnh báo xung đột

Đối chiếu với [[strategy/STRATEGY_4M_2026-2028]] (v2.4) và [[strategy/migii-hsk-strategy-2026]]:

| Mục tiêu chiến lược | Tín hiệu từ CSAT + store | Mức rủi ro |
|---|---|---|
| **KR4/2026 — Dominance TW** (#1 app JLPT/TOPIK tại TW, TW revenue x2; ngân sách TW tăng lên 22%) | JLPT TW store **1,90★, 67,7% 1–2★** (n=31): dịch máy phồn thể, giải thích thiếu, audio AI, quảng cáo, **cờ CHND Trung Hoa ở lựa chọn "Phồn thể"**. CSAT TW 84,9% không phản ánh điều này | ⚠️ **Cao** — user TW đọc review store trước khi tải; tăng ngân sách marketing trong khi rating store thấp sẽ làm giảm CR |
| **D9 — Indonesia: dừng paid 2 tuần để diagnosis** | Phễu thanh toán ID rò rỉ: chuyển khoản thủ công → chờ email → chưa kích hoạt; 30 review từ ID, nhiều 1★ từ user **đã trả tiền** | ⚠️ **Cao** — cần đưa "thanh toán tự động" vào kết quả diagnosis trước khi scale lại |
| **Trục 1 — Học + Luyện** ("đồng hành toàn hành trình học") | Chính nội dung "Học" bị gỡ/rút gọn: JLPT mất lý thuyết ngữ pháp (T3→T9 chưa sửa), TOPIK gỡ Tài liệu + rút gọn ngữ pháp ở Q3. User Premium phản ứng "app không còn hữu ích" | ⚠️ **Cao** — đi ngược định hướng; rủi ro hoàn tiền/churn của user trọn đời |
| **HSK — định vị "AI Coach", Gate 1 Q4/2026** | 4 tính năng AI/nói có CSAT thấp nhất HSK (52–74%); store: chấm AI không chạy kể cả VIP trọn đời. 18% người mua HSK chọn lý do "Mở khoá AI" | ⚠️ **Trung bình–cao** — nên sửa trước khi đẩy marketing "AI Coach" |
| **Trục 0 — Retention** (D30 Android ≥ 2,5%, DAU/MAU ≥ 9%) | Cả 3 app đều có lỗi làm mất bài/mất tiến độ (nhảy về câu 1, thoát mất bài thi 1,5 giờ, mất ghi chú) — đây là lỗi "giết" thói quen học hằng ngày | ⚠️ Trung bình |
| **KR GTM (đánh luôn T4/2026, 22% ngân sách)** | JLPT KR store 2,90★: dịch tiếng Hàn kém, câu lặp, gia hạn tự động không báo trước, đòi hoàn tiền | ⚠️ Trung bình |
| **JP 23% ngân sách (Protect Foreign)** | JLPT JP store 2,91★ (user nước ngoài ở Nhật: VN/EN/ZH) — lỗi, dịch, audio | ⚠️ Trung bình |
| **HSK — "Fix nền tảng 2 tuần đầu Q2: bug, lỗi dịch, bỏ quảng cáo toàn màn hình"** | Quảng cáo gần như hết bị phàn nàn (0,2% CSAT, 1,4% store) → **đã làm được**. Bug vẫn là chủ đề tiêu cực #1 trên store HSK | Theo dõi |

---

## 8. Khuyến nghị ưu tiên

### P0 — làm ngay (ảnh hưởng doanh thu/uy tín trực tiếp)

| # | Hành động | Sản phẩm | Lý do | Chỉ số theo dõi |
|---|---|---|---|---|
| 1 | **Tự động hoá thanh toán ID** (cổng thanh toán nội địa: VA/e-wallet/QRIS, kích hoạt tức thì) hoặc tối thiểu: SLA kích hoạt < 2 giờ, màn hình trạng thái đơn trong app, trả lời mọi review "đã trả tiền" trên store | JLPT (cả TOPIK/HSK nếu dùng chung luồng) | 30/38 review loại này đến từ ID; user mới đọc review và ngại mua | Số review "chưa kích hoạt"/tháng → 0; CR ID |
| 2 | **Khôi phục lý thuyết ngữ pháp JLPT** và thông báo trong app; rà soát mọi tính năng bị gỡ ở TOPIK Q3 (Tài liệu, ngữ pháp chi tiết) — **giữ quyền lợi cho user đã mua** trước khi gỡ, báo trước khi thay đổi | JLPT, TOPIK | Bug tồn đọng ~6 tháng; TOPIK CSAT `theory` giảm liên tục, store Q3 48,6% | CSAT `theory` JLPT ≥ 88%, TOPIK ≥ 75% |
| 3 | **Bỏ quảng cáo hoàn toàn cho user Premium** (kể cả banner upsell toàn màn hình khi mở app) | JLPT, TOPIK | Nhiều review Premium 1 năm vẫn thấy quảng cáo | Review nhắc quảng cáo từ user trả phí → 0 |
| 4 | **Sửa lựa chọn ngôn ngữ phồn thể** (bỏ cờ hoặc dùng biểu tượng trung tính; sửa lỗi chọn phồn thể ra giản thể) | JLPT (kiểm tra cả TOPIK/HSK) | Rủi ro thương hiệu tại thị trường đang đặt cược #1 | Không còn review nhắc cờ |
| 5 | **Sửa lỗi hiển thị giá/tiền tệ quốc tế** (FR 18€ ↔ 533€; RU không rõ đơn vị) | TOPIK | Có thể gây thanh toán sai/khiếu nại chargeback | Kiểm thử giá ở tất cả storefront |

### P1 — trong Q4/2026

| # | Hành động | Sản phẩm | Lý do |
|---|---|---|---|
| 6 | **Chương trình QA nội dung trả phí**: audit đáp án theo answer key (ưu tiên JFT, N1–N3, đề dự đoán), bổ sung lời giải cho câu thiếu, kiểm tra cấp độ câu hỏi (N3 không lẫn N2/N1), loại câu trùng giữa đề dự đoán và kho Premium; có nút "báo lỗi câu hỏi" không làm mất bài đang làm | JLPT trước, sau đó TOPIK/HSK | Chủ đề phàn nàn #1 của user Premium JLPT (10,4% text) và #1 store JLPT |
| 7 | **Hiệu đính bản dịch bởi người bản ngữ** cho zh-Hant, EN, ID, KO (giải thích + nghĩa từ) — ưu tiên theo thị trường chiến lược TW → KR → ID | JLPT | CSAT Premium "dịch thuật" 4,7%; store TW/KR/CN |
| 8 | **Thu âm lại audio luyện nghe bằng giọng người** cho N1–N3 (bắt đầu từ full test), chuẩn hoá âm lượng, bỏ vang, thêm script sau khi làm | JLPT, HSK | `listen_practice` JLPT Premium 75,1%; audio là chủ đề CSAT lớn nhất của HSK |
| 9 | **Tự lưu bài thi & tiến độ** (autosave từng câu, không mất bài khi thoát/tạm dừng/báo lỗi; sửa lỗi nhảy về câu 1) | Cả 3 | Lỗi có rating thấp nhất trên store ở cả 3 app; liên quan trực tiếp Trục 0 |
| 10 | **Sửa nhóm tính năng nói/AI HSK trước khi đẩy marketing "AI Coach"**: ghi âm HSKK, chấm phát âm, chấm viết AI, chatbot; cho phép người dùng VIP trọn đời dùng được đúng quyền lợi đã mua | HSK | 4 feature CSAT thấp nhất; Gate 1 |
| 11 | **Sửa nhận diện ghi âm/phát âm** | TOPIK, HSK | Review 1★ từ user Premium |
| 12 | **Làm rõ quyền lợi từng gói** ngay trên paywall (gói nào mở đề HSK 3.0, đề dự đoán có nằm trong Premium/trọn đời không) | HSK, JLPT | Review "treo đầu dê", trả thêm 109k dù đã VIP |
| 13 | **Đăng nhập/tài khoản**: thêm "quên mật khẩu", sửa vòng lặp đăng nhập/Google login, khôi phục giao dịch sau update, giới hạn thiết bị minh bạch | HSK, JLPT, TOPIK | Nhóm tài khoản có rating thấp nhất HSK store (2,00) |

### P2 — cải thiện đo lường

| # | Hành động | Lý do |
|---|---|---|
| 14 | **Thêm điểm chạm CSAT sau thanh toán và sau khi liên hệ CSKH** (không chỉ sau khi dùng tính năng) | CSAT hiện bỏ sót toàn bộ nhóm vấn đề tiền/dịch vụ |
| 15 | **Theo dõi rating store theo tháng, tách review "tự nhiên" và review từ chiến dịch** | TOPIK có 2 đợt review 5★ (T12/2025, T6/2026) làm rating store sai lệch; đợt kêu gọi review không thay thế được việc sửa lỗi |
| 16 | **Trả lời review 1–2★ trong vòng 48 giờ** (đặc biệt review có từ "đã trả tiền", "hoàn tiền", "lừa đảo") | Review HSK JP cho thấy user sửa lại review sau khi được hỗ trợ nhanh; JLPT nhiều review nói gửi email/FB không ai trả lời |
| 17 | Chuẩn hoá cột `country` ở CSAT HSK (đang là mã ngôn ngữ) và `country_device` cho TOPIK/HSK | Để so sánh theo thị trường giống JLPT |

---

## 9. Hạn chế dữ liệu

- **Mẫu store nhỏ** (1.135 review so với 95.594 lượt CSAT); nhiều ô thị trường n < 30 (TW 31, KR 20, HK 6) → dùng làm tín hiệu định tính, không dùng làm KPI.
- **Kỳ không trùng hoàn toàn**: store có thêm Q4/2025; CSAT có đến 06/10/2026. Bảng theo quý (mục 2.2) đã tách để so cùng kỳ.
- **Phạm vi export store**: JLPT Android chỉ có 6 ngôn ngữ (EN, ID, JA, KO, VI, ZH-CN), iOS 6 nước (VN, JP, TW, ID, KR, HK — thiếu US/TH/MM...). TOPIK/HSK mỗi platform 1 file. File `Migii Topik/and.csv` có vài byte lỗi mã hoá (đã thay thế ký tự, không mất dòng).
- **Mã country store**: Android export theo ngôn ngữ nên `US` = Android tiếng Anh, `CN` = Android zh-CN (phần lớn nội dung là chữ phồn thể).
- **Phân loại chủ đề**: tag Sensor Tower là AI của bên thứ ba (multi-label); regex pain point do AI xây — bỏ sót được kiểm soát bằng cách đọc thủ công toàn bộ review 1–3★ (337 review), nhưng con số regex là **ước lượng** (có lẫn một số review 4–5★ nhắc tới từ khoá).
- **Review khả nghi**: TOPIK T12/2025 + T6/2026 và HSK T10–T11/2025 có mật độ 5★ cao bất thường; có review HSK nói về tiếng Hàn/TOPIK; có review chèn mã giảm giá bên thứ ba (JLPT/HSK, T8/2026). Không loại khỏi số tổng, chỉ tính lại TOPIK ở mục 2.1.
- **CSAT**: `is_premium` là trạng thái lúc xuất data; popup `exam` hay nhận tự nhận xét điểm thi của bản thân; xem thêm mục "Vấn đề chất lượng data" trong [[2026-10-07-csat-tong-quan-converted]].

## 10. Cách tái lập

```bash
python3 scripts/data_review_2026_store_reviews_summary.py --root ~/Documents/ST_data --dump /tmp/store_reviews.txt
```

Script in ra: số review theo file, sản phẩm × platform, × quý, × country, sentiment, tag Sensor Tower và nhóm chủ đề, bảng pain point regex. `--dump` ghi toàn bộ review (không có username) để đọc định tính.

---

## Phụ lục A — Tag Sensor Tower có rating thấp nhất (≥ 10 review)

| Sản phẩm | Tag | Review | % review | Rating TB | % 1–2★ |
|---|---|---:|---:|---:|---:|
| JLPT | Login | 12 | 2,0% | 1,83 | 75,0% |
| JLPT | Monetization | 48 | 8,0% | 1,98 | 70,8% |
| JLPT | Performance And Bugs | 75 | 12,5% | 2,19 | 61,3% |
| JLPT | Advertisements | 15 | 2,5% | 2,27 | 60,0% |
| JLPT | Customer Support | 54 | 9,0% | 2,28 | 61,1% |
| JLPT | Payment | 56 | 9,3% | 2,30 | 60,7% |
| JLPT | Error Handling And Messages | 13 | 2,2% | 2,46 | 53,8% |
| JLPT | Pricing | 43 | 7,2% | 2,65 | 53,5% |
| JLPT | Updates And Maintenance | 28 | 4,7% | 2,75 | 46,4% |
| JLPT | Content | 116 | 19,3% | 2,83 | 47,4% |
| TOPIK | Performance And Bugs | 36 | 11,3% | 2,28 | 58,3% |
| TOPIK | Payment | 15 | 4,7% | 2,53 | 53,3% |
| TOPIK | Monetization | 18 | 5,7% | 3,06 | 44,4% |
| HSK | Login | 10 | 4,6% | 2,00 | 60,0% |
| HSK | Performance And Bugs | 31 | 14,3% | 2,61 | 48,4% |
| HSK | Payment | 17 | 7,8% | 3,06 | 41,2% |

## Phụ lục B — Pain point cụ thể (regex, số review)

| Pain point | JLPT | JLPT 1–3★ | TOPIK | TOPIK 1–3★ | HSK | HSK 1–3★ |
|---|---:|---:|---:|---:|---:|---:|
| Đã trả tiền nhưng Premium chưa kích hoạt / chờ xác nhận chuyển khoản | 38 | 26 | 5 | 4 | 7 | 7 |
| Nội dung/tính năng bị gỡ hoặc đổi sau update | 16 | 11 | 9 | 7 | 1 | 0 |
| Chấm sai / đáp án sai / đề lỗi | 26 | 25 | 6 | 5 | 2 | 2 |
| Thiếu/kém lời giải thích & dịch máy | 23 | 21 | 0 | 0 | 3 | 3 |
| Audio nghe kém | 16 | 14 | 1 | 1 | 4 | 2 |
| Lỗi kỹ thuật: crash, nhảy về câu 1, mất bài/tiến độ, không nộp được | 17 | 16 | 9 | 6 | 9 | 6 |
| Ghi âm / nhận diện phát âm không hoạt động | 0 | 0 | 3 | 3 | 2 | 2 |
| Paywall quá sớm | 10 | 9 | 7 | 6 | 2 | 2 |
| Giá cao / không đáng tiền | 22 | 18 | 6 | 5 | 4 | 4 |
| Quảng cáo (kể cả user đã trả phí) | 16 | 13 | 10 | 7 | 2 | 1 |
| CSKH chậm / không phản hồi | 11 | 10 | 1 | 0 | 3 | 2 |
| Đăng nhập / tạo tài khoản / quên mật khẩu / thiết bị | 13 | 13 | 10 | 4 | 16 | 11 |
| Độ khó / nội dung lệch cấp độ | 14 | 10 | 0 | 0 | 2 | 2 |
| Thanh toán thủ công / gia hạn tự động / hoàn tiền | 12 | 12 | 2 | 0 | 2 | 2 |
| Marketing/notification gây phản cảm | 6 | 6 | 0 | 0 | 1 | 1 |
| Nhạy cảm chính trị: cờ/ngôn ngữ Trung phồn thể | 6 | 5 | 0 | 0 | 0 | 0 |

Mẫu số review 1–3★: JLPT 213 · TOPIK 65 · HSK 59. Regex bắt từ khoá đa ngôn ngữ nên bỏ sót một số cách diễn đạt (ví dụ TOPIK có review về dịch nhưng không khớp regex) — cột 1–3★ đáng tin hơn cột tổng.

---
## Related Documents
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[strategy/migii-hsk-strategy-2026.md]] — Chiến lược HSK 2026
- [[Data_review_2026/05-Khach-hang/2026-10-07-csat-tong-quan-converted.md]] — Dữ liệu CSAT tổng quan
- [[reports/yearly/2026-product.md]] — Review Product 2026
- [[reports/yearly/2026-product-hanh-vi-mua-goi-migii-jlpt-topik-hsk.md]] — Hành vi mua gói T1–T9/2026
- [[reports/README.md]] — Mục lục báo cáo
