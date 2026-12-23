---
title: "Tổng kết Q3 & T9/2026 · Kế hoạch Q4 & T10/2026 — Dòng Migii (Marketing × Product)"
date: 2026-10-09
role: bo
tags: [quarterly-report, monthly-report, plan, migii-jlpt, migii-topik, migii-hsk, data-review-2026]
---

# Tổng kết Q3 & T9/2026 · Kế hoạch Q4 & T10/2026 — Dòng Migii (JLPT · TOPIK · HSK)

**Ngày lập:** 09/10/2026 · **Phạm vi:** Marketing × Product, 3 dự án Migii JLPT, Migii TOPIK, Migii HSK
**Chiến lược tham chiếu:** [[strategy/STRATEGY_4M_2026-2028.md]] (v2.4), [[strategy/migii-hsk-strategy-2026.md]]

## Nguồn và quy ước

**Thứ tự ưu tiên khi số liệu lệch nhau:**
1. **Số chuẩn:** folder `Data_review_2026/`.
   - Kết quả kinh doanh lấy từ [[Data_review_2026/02-Marketing/2026-Q3-9M-MIGII-tong-ket-kinh-doanh|Tổng kết kinh doanh 9T/2026]] (Power BI, chốt ngày 06/10/2026).
   - Chỉ số Product lấy từ:
     - [[2026-10-07-jlpt-t1-t9-bao-cao]]
     - [[2026-10-07-migii-topik-feature-data-t1-t9-raw-va-cach-tinh]]
     - [[2026-10-07-migii-hsk-feature-data-t1-t9-converted]]
   - CSAT lấy từ `Data_review_2026/05-Khach-hang/`.
2. **Chỉ tiêu chính thức:** [[2026-yearly-plan-migii-ver-thang7-converted]] (Kế hoạch năm 2026, bản ver Tháng 7). Chỉ tiêu của Product sheet và của báo cáo Marketing T9 đã dùng bản này.
3. **Báo cáo và kế hoạch Product:** Google Sheet *Product LIONS & Action 2026* ([link](https://docs.google.com/spreadsheets/d/1bUrdsRrF4oqZItH3N6L3Yad9gdstNYezzGcgJMZ0PaY/edit)), lấy ngày 09/10/2026 từ các tab `2026_Báo cáo LIONS`, `Q3-2026_* action`, `Q32026_* Metric`, `Q4-2026_* action`.
4. **Báo cáo và kế hoạch Marketing:**
   - Báo cáo T9: [[2026-09-marketing-migii-jlpt]] · [[2026-09-marketing-migii-topik]] · [[2026-09-marketing-migii-hsk]]
   - Kế hoạch T10: [[operations/monthly/marketing/migii-jlpt/2026-10-marketing-migii-jlpt.md|JLPT]] · [[operations/monthly/marketing/migii-topik/2026-10-marketing-migii-topik.md|TOPIK]] · [[operations/monthly/marketing/migii-hsk/2026-10-marketing-migii-hsk.md|HSK]]
   - Kế hoạch Q4: [[2026-Q4-JLPT-marketing]] · [[2026-Q4-TOPIK-marketing]] · [[2026-Q4-HSK-marketing]]

**Quy ước:**
- Đơn vị là triệu VND (M) nếu không ghi khác. Re là tổng doanh thu, gồm cả Web và chuyển khoản.
- Quy đổi USD theo tỷ giá ngầm trong chiến lược ($920K = 23,05 tỷ, tức khoảng 25.054 VND/$).
- ⚠️ đánh dấu chỗ số liệu lệch giữa các nguồn. Chi tiết xem mục 4.

---

## 1. Tóm tắt điều hành

1. **Q3 đạt 6.610M, bằng 92,1% chỉ tiêu (7.179M), tăng 12,2% so với Q3/2025.**
   - JLPT đạt 94,4%, TOPIK 90,8%, HSK 82,3%.
   - HSK là dự án duy nhất giảm so với cùng kỳ (−2,9%).
2. **T9 hụt mạnh nhất quý: 2.212,7M, bằng 84,9% chỉ tiêu, chỉ tăng 3,4% YoY.**
   - JLPT 86,8% (+5,4% YoY), TOPIK 89,8% (+13,6%), HSK 70,4% (−17,0%).
   - Nguyên nhân chung là **thiếu user**: user JLPT giảm 19,4% YoY, organic TOPIK giảm 25% MoM, Android HSK giảm 47% YoY.
   - CR lại tăng ở JLPT và TOPIK.
3. **Tăng trưởng đến từ chuyển đổi, không đến từ thêm người dùng.**
   - CR cả dòng 9 tháng tăng từ 1,46% lên 1,78%, trong khi User giảm 4,4% và New User giảm 5,2%.
   - Product chưa có tính năng retention nào đẩy được Trục 0. D1, D30 và DAU/MAU của cả 3 dự án đều dưới target cuối Q3.
4. **Năm 2026 lệch xa chiến lược.**
   - Nếu Q4 đạt đủ chỉ tiêu (7.421M), cả năm được khoảng 26.106M, tương đương **khoảng $1,04M**. KR1 yêu cầu ≥$1,5M.
   - Nếu theo dự báo nền của Marketing (khoảng 6.736M), cả năm còn khoảng 25.421M, tương đương **khoảng $1,01M**, bằng 89% chỉ tiêu năm 28.559M.
   - Gate 1 (Q4/2026) gần như chắc chắn trượt. Doanh thu cần >$130K/tháng, thực tế khoảng $88K/tháng. HSK D30 cần ≥2,5%, thực tế 1,38%.
5. **Kế hoạch Q4/T10 của Marketing và Product chưa khớp nhau.**
   - Nhiều campaign của Marketing dựa vào tính năng mà Product sheet ghi "Research", "Chưa triển khai" hoặc chưa có ngày:
     - JLPT: Premium Plus / Sensei, đề dự đoán T12.
     - TOPIK: widget, Dashboard.
     - HSK: content HSK 3.0, khôi phục điểm chạm paywall.
   - Cột owner trong Product sheet Q4 phần lớn để trống.
6. **Có ít nhất 3 bộ chỉ tiêu và 2–3 bộ số thực đạt đang được dùng song song.** Cần chốt một nguồn chuẩn trước khi báo cáo T10 (mục 4).

---

## 2. Báo cáo Q3/2026

### 2.1 Kết quả kinh doanh Q3 (số chuẩn so với chỉ tiêu ver Tháng 7)

| Dự án | T7 | T8 | T9 | **Q3/26** | Chỉ tiêu Q3 | **% đạt** | Q3/25 | **YoY** |
|---|---|---|---|---|---|---|---|---|
| Migii JLPT | 1.524,8 | 1.514,6 | 1.527,3 | **4.566,7** | 4.839,7 | **94,4%** | 3.985 | +14,6% |
| Migii TOPIK | 375,5 | 468,3 | 413,2 | **1.257,0** | 1.383,9 | **90,8%** | 1.094 | +14,9% |
| Migii HSK | 241,9 | 272,2 | 272,2 | **786,3** | 955,6 | **82,3%** | 810 | **−2,9%** |
| **Tổng dòng** | 2.142,2 | 2.255,1 | 2.212,7 | **6.610,0** | 7.179,2 | **92,1%** | 5.889 | **+12,2%** |

**% đạt chỉ tiêu theo tháng:**
- JLPT: T7 101,1%, T8 96,4%, T9 86,8%.
- TOPIK: T7 81,4%, T8 101,3%, T9 89,8%.
- HSK: T7 89,4%, T8 91,3%, T9 70,4%.

**Lũy kế 9 tháng:** 18.685M, bằng 88,4% chỉ tiêu 9 tháng (21.138M), tăng 13,7% YoY.

### 2.2 Chỉ số Product Q3 so với Trục 0 (target chiến lược cuối Q3: D1 ≥22% · D30 Android ≥2,5% · DAU/MAU ≥9%)

| Chỉ số (T9) | JLPT | TOPIK | HSK | Đánh giá |
|---|---|---|---|---|
| D1 | 19,15% | 19,91% | 19,08% | 🔴 Cả 3 dự án dưới 22% |
| D7 | 5,72% | 5,30% | 4,21% | 🟡 JLPT và TOPIK tăng MoM |
| D30 | 1,96% | 1,91% | 1,38% | 🔴 Cả 3 dự án dưới 2,5%. HSK chỉ đạt 55% ngưỡng Gate 1 |
| TOS (phút) | 12,2 | 11,87 | 9,04 | 🔴 Target trên sheet là 15–18 phút |
| DAU/MAU | 6,82% | 7,75% | 5,8–5,9% | 🔴 Cả 3 dự án dưới 9% |
| CR (T9) | 2,21% | 2,42% | 1,12% | 🟢 JLPT và TOPIK tốt. 🔴 HSK chỉ đạt 50% target sheet |
| CSAT Q3 (4–5★) | 86,47% | **73,99%** | 84,19% | 🔴 TOPIK thấp nhất và đang giảm (T10 lũy kế 71,24%) |

- D1/D7/D30/TOS lấy từ Product sheet. Riêng TOPIK, từ T9 các chỉ số này đã loại nền tảng web, nên không so trực tiếp được với T7–T8.
- DAU/MAU và CSAT lấy từ Data_review.

**Kết luận Trục 0:** Retention Bundle (Daily Mission, Streak, Error Notebook) **chưa ship trên JLPT và HSK**. TOPIK có widget và FSRS nhưng FSRS mới rollout ngày 01/10 và còn lỗi map rating. Kế hoạch Q4 của cả Marketing lẫn Product **đều không có action Trục 0**. Như vậy kế hoạch đang lệch thẳng với chiến lược v2.3 (D6: Trục 0 là prerequisite bắt buộc).

### 2.3 Đánh giá theo dự án

#### Migii JLPT (đạt 94,4%, +14,6% YoY)

**Làm tốt:**
- **Marketing:**
  - Hai thị trường kéo tăng trưởng là JP (Q3 mùa thi, Combo nâng ARPPU T7 lên 696K) và ID (T9 +76,6% YoY).
  - CR T9 2,21%, vượt target 2,0%. CR TW tăng 90%, HK tăng 94%.
  - Me/Re riêng Ads giảm 1,45pp YoY.
- **Product:**
  - Báo cáo học tập 3 tầng kèm Flexzone: gần 400 chứng chỉ được duyệt, gấp 4 lần kỳ trước. Tỷ lệ view báo cáo sang paywall đạt 10,5%.
  - Mở free N4/N5 tại KR: doanh thu/ngày tăng 70%.
  - Chuẩn hoá được pipeline gen đề và xử lý xong bản quyền đề nghe.
  - AI Tutor (Sensei) ra mắt 05/10.

**Chưa tốt:**
- **Marketing:**
  - User T9 giảm 19,4% YoY. 87% phần hụt user đến từ organic: tool ranking hết hạn từ W38, đối thủ phủ keyword.
  - Booking T9 giải ngân 36,4%, 7/18 KOL huỷ.
  - Đấu trường chặng 1 đạt 35,9% KPI. Talkshow ID không diễn ra.
  - TW: CPI tăng 28% MoM do creative bão hoà.
  - Refund tăng gấp 2,3 lần do lịch sale dày.
- **Product:**
  - Event sinh nhật thất bại (tham gia 0,64%). Bài học: với JLPT chỉ nên làm event gắn với hành trình học, ôn, thi.
  - Zone tăng điểm bị huỷ. Audio chưa xử lý.
  - Completion Full Test giảm từ khoảng 51,8% xuống 34,8% sau bản T8.
  - Event `daily_reminder_*` về 0 từ T8.
  - Tỷ lệ bỏ thanh toán giữa chừng 68–71%.
  - Sensei mới bán được 8 đơn, D1 retention của tính năng 16%.

#### Migii TOPIK (đạt 90,8%, +14,9% YoY)

**Làm tốt:**
- **Marketing:**
  - CR T9 2,424%, cao nhất năm. CR NU 3,518%.
  - Flashsale 12h ngày 9/9 và 15/9 lift +85% đến +107% (khoảng 25M/ngày).
  - Organic KR tăng 36,3%.
  - Cắt lỗ TH đúng kế hoạch.
- **Product:**
  - Module Từ vựng có 3 điểm chạm mới, tạo khoảng 18% tổng lượt bấm nâng cấp.
  - Ship được widget (Phase 2), FSRS (Phase 3), đề dự đoán trên web, và trang admin video cho phép Marketing tự đẩy nội dung.
  - User dùng FSRS có tỷ lệ quay lại hôm sau 52,2%, so với 30,2% ở nhóm không dùng flashcard.

**Chưa tốt:**
- **Marketing:**
  - T9 không đạt cả 3 KPI P0 (doanh thu, lợi nhuận, Me/Re). Me/Re 27,73% so với trần 24,43%.
  - CPI 6.919đ, tăng 39,8% YoY. Ads Install vượt trần 26%.
  - ASA VN bị on hold từ W38, organic VN giảm.
  - UAC iOS KR không giải ngân hết ngân sách, lần thứ 3 liên tiếp.
  - TW giảm dần sau viral: 67,5M (T6) → 27M (T9).
- **Product và sự kiện:**
  - Sự kiện Thỏ Ngọc / mã TRUNGTHU: DAU −3,7% (target +10%), 0 đơn dùng mã, 49,7% người tham gia đã là Premium.
  - Đề dự đoán theo kỳ đang giảm: kỳ 105 có 165 đơn, kỳ 106 khoảng 81, kỳ 107 98. Kỳ 108 mới có 6 đơn trong T9.
  - UX luyện viết và lộ trình theo kỹ năng chưa triển khai. AI dự đoán điểm và đếm ngược thi bị huỷ.
  - CSAT 73,99%, thấp nhất dòng. Tính năng `theory` chỉ được 3,94★.
  - Giá KR: sau đợt giảm giá T6, doanh thu KR giảm khoảng 50% và chưa hồi (KR theo quý: 331 → 251 → 154M).

#### Migii HSK (đạt 82,3%, −2,9% YoY)

**Làm tốt:**
- **Marketing:**
  - ARPPU CORE T9 650K, tăng 8,7% YoY. Web tăng 30,2% MoM, chiếm 24% doanh thu.
  - Renew CORE 7,7%, sát KPI 8%.
  - Chuyển sang UAC luyện thi giúp CPI Android giảm từ 3.312đ xuống 2.424đ.
  - ID T9 không chạy Ads vẫn thu 5,6M.
- **Product:**
  - Module Từ vựng v2.3.47: adoption tăng từ 59,6% lên 64,9%. Flip card và Word Shooter có tỷ lệ hoàn thành khoảng 73%.
  - Onboarding đổi mặc định sang H1: tỷ trọng Beginner giảm từ 55,3% xuống 40,9%.

**Chưa tốt:**
- **Marketing:**
  - Q3 tăng 47% chi phí Ads (157M so với 107M) trong khi doanh thu giảm 2,9%. Re/ME còn 5,0 (cùng kỳ 7,6).
  - Ads T8 vượt kế hoạch 58,5%, T9 vượt 15,4%. Me/Re T9 34,75%.
  - Phân bổ ngân sách đi ngược kế hoạch tháng thứ 4 liên tiếp: Booking dùng 51,9%, Branding 7,1%.
  - T9 −17% YoY, toàn bộ phần giảm nằm ở Android (93,8M so với 176,5M) sau khi bỏ sale 70% gói vĩnh viễn.
  - Đề dự đoán T9 chỉ 16 đơn, so với 92 đơn ở T8.
- **Product:**
  - Redesign v2.3.45 tăng reach Từ vựng và Ngữ pháp, nhưng cắt các entry có lift cao: reach Thi thử giảm từ 31,2% xuống 21,3%, Đề 3.0 từ 13,4% xuống 5,4%, user unlock từ 1.936 xuống 881.
  - Có 4 lỗi tracking P0 đang mở (source thanh toán, is_premium, event mua).
  - HSK 3.0 Prep Hub (kế hoạch Q3) trễ sang Q4.

### 2.4 Đối chiếu Q3 với chiến lược

| Mục tiêu chiến lược | Thực tế | Trạng thái |
|---|---|---|
| KR1: doanh thu 2026 ≥$1,5M | Ước cả năm khoảng $1,01–1,04M | 🔴 Hụt khoảng 30% |
| Trục 0: D1 ≥22%, D30 ≥2,5%, DAU/MAU ≥9% (cuối Q3) | D1 khoảng 19–20%, D30 1,4–2,0%, DAU/MAU 5,8–7,8% | 🔴 Retention Bundle chưa ship (JLPT, HSK) |
| KR2 / Gate 1: HSK Học+Luyện live, D30 ≥2,5% | D30 1,38%. "Học+Luyện live" chưa có định nghĩa thống nhất | 🔴 PM đề xuất dời sang Gate 1b. **Cần BO quyết** |
| KR4: TW doanh thu tăng gấp đôi | TW 9 tháng +71,8%. TOPIK TW giảm từ T7 | 🟡 Chưa đạt ×2 |
| KR5: GTM KR | TOPIK KR +96% (9 tháng) nhưng giảm theo quý. JLPT KR −8,6% | 🟡 / 🔴 |
| HSK 700M/tháng (chiến lược HSK) | T9 272,2M (38,9%) | 🔴 |

---

## 3. Báo cáo T9/2026

### 3.1 KPI T9

| Chỉ số | JLPT | TOPIK | HSK | Tổng |
|---|---|---|---|---|
| Re (chuẩn) | 1.527,3 | 413,2 | 272,2 | **2.212,7** |
| Chỉ tiêu (ver T7) | 1.759,8 | 460,1 | 386,9 | 2.606,8 |
| % đạt | 86,8% | 89,8% | **70,4%** | **84,9%** |
| YoY | +5,4% | +13,6% | **−17,0%** | +3,4% |
| MoM | +0,8% | −11,8% | 0% | −1,9% |
| CR | 2,21% (target ≥2,0% 🟢) | 2,424% (target ≥2,146% 🟢) | 1,123% (target 1,40% 🔴) | — |
| User tổng | 98.665 (−19,4% YoY) | 21.202 (81,5% target) | 37.496 (73,5% target) | — |
| Me/Re | 18,02% 🟢 (do chi thiếu) | 27,73% 🔴 (trần 24,43%) | 34,75% 🔴 (trần 33%) | — |
| CPI Ads | 4.221đ | 6.919đ 🔴 (≤5.800) | 3.545đ 🔴 (vượt 31%) | — |

- User tổng, Me/Re và CPI lấy từ báo cáo Marketing T9 của từng dự án.
- Data_review (tổng kết 9 tháng) dùng chỉ số khác là "chi phí/user Ads", nên không so trực tiếp với CPI ở đây.

### 3.2 Hoạt động chính T9 và kết quả

| Dự án | Hoạt động | Kết quả | Bài học |
|---|---|---|---|
| JLPT | Campaign cửa sổ đăng ký thi T12: Đấu trường chặng 1, KOL, Talkshow ID | 1.436 lượt thi (35,9% KPI). 7/18 KOL huỷ. Talkshow không diễn ra | Campaign phụ thuộc đối tác thì dễ đổ vỡ. Cần phương án dự phòng |
| JLPT | Sensei / AI Tutor (Product) | Adoption 8,5%. 58% user hết lượt có bấm nâng cấp. D1 retention của tính năng 16% | User đang hỏi thử, chưa thành thói quen dùng |
| TOPIK | Flashsale 12h ngày 9/9 và 15/9 | Khoảng 25M/ngày, lift +85% đến +107% | Giữ format 12h, bỏ sale dài |
| TOPIK | Sale 23/9 và sale gói vĩnh viễn 25/9 | Lift −38% và −33% (lỗi popup/banner) | Cần QA điểm chạm trước mỗi đợt sale |
| TOPIK | Thỏ Ngọc / TRUNGTHU | 0 đơn dùng mã (backend). DAU −3,7% | Event không gắn với việc học thì không hiệu quả (giống JLPT) |
| HSK | Vòng quay và sale Trung thu (22–27/9) | 2.410 Join, 57 lượt quay, buyer không tăng. Popup sự kiện làm traffic sale in-house giảm 31% | Event đè lên sale chính |
| HSK | GATE 14/9: lũy kế 137,47M, dưới ngưỡng 167M (nhánh đỏ) | Chỉ làm được việc "không bơm Ads". Không có re-forecast | Cơ chế GATE chưa được thực thi đủ |

---

## 4. Đối soát số liệu giữa các nguồn

Đề xuất áp dụng từ báo cáo T10: **doanh thu, user, CR, ME lấy từ Power BI** (giống Data_review). **Chỉ tiêu lấy từ ver Tháng 7.** **Retention, TOS, adoption lấy từ Product sheet**, kèm ghi chú cách tính.

| # | Nội dung | Nguồn A | Nguồn B | Ghi chú / đề xuất |
|---|---|---|---|---|
| 1 | Re JLPT T9 | MKT T9: **1.537,6** | Data_review và sheet: **1.527,3** | ⚠️ MKT cao hơn 10,3M nên % đạt (87,4% so với 86,8%) và YoY (+6,1% so với +5,4%) lệch theo. Kế hoạch T10 và Q4 JLPT đang dùng nền 1.537,6 |
| 2 | Re JLPT T7 · T8 | Sheet: 1.533,9 · 1.508,9 | Data_review: 1.524,8 · 1.514,6 | ⚠️ Lệch 9,1M và 5,7M |
| 3 | Chỉ tiêu JLPT T7 | Sheet: **1.567,3** | ver T7: **1.508,1** | ⚠️ % đạt T7 là 97,9% hay 101,1%; Q3 là 93,2% hay 94,4% |
| 4 | Chỉ tiêu Q3 của Marketing | KH-Q3 JLPT 5.177,7 (T9 1.924,9). KH-Q3 TOPIK 1.520,7. KH-Q3 HSK 1.421,3 | ver T7: 4.839,7 · 1.383,9 · 955,6 | ⚠️ Báo cáo T7–T8 chấm theo bản cũ, báo cáo T9 chấm theo ver T7. Q3 TOPIK là 82,7% hay 90,8% |
| 5 | Nền Q3/2025 của JLPT | KH-Q3 MKT: 3.431 | Data_review: **3.985** | ⚠️ Lệch 554M, nên mức YoY trong kế hoạch Q3 bị thổi phồng |
| 6 | Re HSK T9 | MKT T9: 273,0 | Data_review: 272,2 | Nhỏ. Kế hoạch T10 và Q4 HSK lấy 273,0 làm nền |
| 7 | Đơn đề dự đoán HSK T8 | MKT 92 · sheet và LIONS 100 hoặc 103 · Data_review SKU 119 · báo cáo đề dự đoán 109 | — | ⚠️ 5 con số. Cần thống nhất định nghĩa (theo SKU hay theo đợt) |
| 8 | Target user HSK T9 | Sheet: 35.430, ra **105,5%** | MKT: khoảng 51.000, ra **73,5%** | ⚠️ Hai bộ target ngược kết luận |
| 9 | Tác động redesign HSK | LIONS: "Nghe, Đọc giảm 50%" (cửa sổ theo version) | Data_review theo tháng: Nghe 34,1% → 29,8%, Đọc 26,9% → 21,2% | Ghi rõ cửa sổ đo |
| 10 | Mã TRUNGTHU (TOPIK) | MKT: 7 người mua qua mã | Backend: 0 đơn dùng mã | ⚠️ Lấy số backend |
| 11 | Số đơn TOPIK T9 | MKT: 514 | Data_review Product (file đơn): 790, riêng Premium 538 | Khác định nghĩa (có hoặc không gồm MIA/AI, đơn tặng). 151 đơn `mia_25uses` cần xác minh |
| 12 | "ARPPU" TOPIK và JLPT | Sheet: 803.846 (gồm Admob) | MKT: ARPPU thật 795.409 | Thống nhất: ARPPU = doanh thu IAP / đơn |
| 13 | Retention TOPIK | T7–T8 gồm web | Từ T9 loại web | KPI Q4 "D1/D7 +10% so với T9" đang dựa trên baseline đã đổi cách tính |
| 14 | D30 HSK T7–T9 | Sheet: 1,25% / 1,29% / 1,38% | Data_review: "không có số, dừng ở T6" | Data_review nên cập nhật từ sheet |
| 15 | Target retention JLPT trên sheet | D1 35%, D7 10%, D30 3%, TOS 18 | Chiến lược: D1 ≥22%, D30 Android ≥2,5% | Đề xuất dùng target chiến lược |
| 16 | CR HSK | MKT: CR CORE app (T9 0,82%) | Sheet: CR tổng (target 2,24%). Chiến lược HSK: CR 2% → 6–8% | ⚠️ 3 định nghĩa, không so sánh được |
| 17 | Baseline widget TOPIK | Sheet Q4: 1% | Data_review: 7,3% premium. Funnel: 16,2% premium vào Từ vựng | Chốt lại baseline trước khi đo KPI 10% |
| 18 | Dòng LIONS T8 "Doanh thu cải thiện nhờ Taiwan, RR D1/D7 +7%, D30 +30%" | Không ghi tên dự án | Số khớp tab TOPIK Metric T8 (D1 +7,1%, D7 +7,6%, D30 +21,2% YoY) | Bổ sung tên dự án. D30 thực tế +21%, không phải +30% |

---

## 5. Kế hoạch Q4/2026

### 5.1 Chỉ tiêu Q4 (ver T7) so với kế hoạch vận hành và dự báo của Marketing

| Dự án | T10 | T11 | T12 | **Q4 chỉ tiêu** | YoY | So với Q3 thực tế | Kế hoạch vận hành MKT | Dự báo nền MKT |
|---|---|---|---|---|---|---|---|---|
| JLPT | 1.518,5 | 2.179,4 | 1.509,5 | **5.207,4** | +21,4% | +14,0% | 5.240,5 | 4.864 (gap 343) |
| TOPIK | 372,1 | 362,4 | 521,3 | **1.255,8** | +26,5% | −0,1% | 1.226,7 | 1.119 |
| HSK | 388,4 | 294,4 | 274,9 | **957,7** | +18,0% | +21,8% | 753,4 (cam kết) | 753,4 |
| **Tổng** | 2.279,0 | 2.836,2 | 2.305,8 | **7.421,0** | khoảng +21,8% | +12,3% | 7.220,6 | **khoảng 6.736** |

**Đánh giá khả thi:**
- **JLPT:**
  - T11 đạt 2.179,4 chỉ khi lặp lại được T6 (2.263). Kế hoạch đang giả định user chỉ giảm 12% YoY, trong khi T9 đã giảm 19,4%.
  - Nếu giữ mức YoY của Q3 (+14,6%), Q4 khoảng 4.915 (94%). Nếu giữ mức YoY của T9 (+5,4%), Q4 khoảng 4.520 (87%).
- **TOPIK:**
  - Năm 2025 Q4/Q3 bằng 0,907, áp vào cho ra khoảng 1.140 (91%).
  - T12 chiếm 41,5% chỉ tiêu quý. ME Q4 (292,4) thấp hơn ME Q3 khoảng 27%.
- **HSK:**
  - Q4 cần 10,41M/ngày, trong khi Q3 đạt 8,54M/ngày và đầu T10 7,16M/ngày.
  - Mức vận hành 753,4M là mức khả thi duy nhất.
- **Kết luận:** dự báo thực tế cho Q4 là **6.700–7.000M (90–94% chỉ tiêu)**. Muốn đạt chỉ tiêu năm 28.559M, Q4 phải làm 9.874M. **Không khả thi.** Cần BO xác nhận chấp nhận mức hụt năm khoảng 11% và đặt lại trọng tâm Q4.

### 5.2 Ưu tiên cross-team Q4

| Ưu tiên | Việc | Dự án | Owner MKT | Owner Product | Bám chiến lược |
|---|---|---|---|---|---|
| **P0** | **Mùa thi JLPT T12:** Combo / đề dự đoán. Pre-order 02/11, launch 09/11, last call 03–04/12. Sale 70% (không sale 90%). AFF TW | JLPT | MKT JLPT | PM JLPT (chốt SKU trước 15/10) | Bảo vệ Cash Cow |
| **P0** | **Khôi phục acquisition:** gia hạn tool ranking và ASO (JLPT). Gỡ on hold ASA, giành lại keyword "topik" (TOPIK VN). Ổn định UAC luyện thi (HSK) | Cả 3 | MKT | — | Tăng trưởng đang chỉ dựa vào CR |
| **P0** | **Sửa các lỗi chặn doanh thu trước khi tăng UA:** completion Full Test JLPT (34,8% → ≥50%). Bỏ thanh toán giữa chừng JLPT (68–71%). Khôi phục điểm chạm paywall sau redesign HSK. 4 lỗi tracking P0 của HSK | JLPT, HSK | — | PM / PO | Trục 0 |
| **P0** | **Renewal engine:** nhắc gia hạn D-14/D-7, offer theo kỳ thi kế tiếp, win-back. TOPIK: gói EPS 6 tháng đầu tiên hết hạn 16/10. Renewal 5,9% → 10–15%. HSK renewal hiện 8,6% | TOPIK, HSK | MKT CRM | PO | Tăng doanh thu không cần thêm user |
| **P0** | **Trục 0 tối thiểu trong Q4:** bật lại `daily_reminder` (JLPT). Sửa lỗi map rating FSRS (TOPIK). Chốt có làm Streak / Daily Mission hay không (BO / Chris quyết) | Cả 3 | — | PM / PO | Chiến lược D6 (bắt buộc) |
| **P1** | **HSK 3.0:** content Từ vựng / Ngữ pháp H1–H3 (đang ghi 20/10), H4–H5 (T11), H6 và Đề thi 3.0 (≤01/12, trước kỳ thi 13/12) | HSK | MKT HSK | Content | Chiến lược HSK (Prep Hub trễ 1 quý) |
| **P1** | **Gói AI (Sensei / AI Plus / Premium Plus) JLPT:** đo lại sau 2 tuần. Nếu dưới 50% target đơn thì chuyển gap sang đề dự đoán và Combo | JLPT | MKT JLPT | PM JLPT | Tăng ARPU |
| **P1** | **Giá và gói KR:** đánh giá lại giá TOPIK KR. Gói mua 1 lần cạnh tranh JLPT Plus kèm ASO tiếng Hàn | TOPIK, JLPT | MKT | PO / PM | KR5 GTM KR |
| **P1** | **Đa dạng doanh thu TW ngoài AFF** (TOPIK TW phụ thuộc viral). Đã xác nhận thanh toán TW không lỗi diện rộng | JLPT, TOPIK | MKT | — | KR4 TW |
| **P2** | Đấu trường (JLPT, HSK): cải thiện cửa vào (JLPT 6,8% → ≥25%) trước khi tăng đầu tư | JLPT, HSK | MKT | PM / PO | — |

### 5.3 Lịch phối hợp Marketing × Product Q4 (các điểm đang lệch)

| Dự án | Hạng mục | Marketing cần | Product sheet ghi | Lệch / rủi ro | Đề xuất |
|---|---|---|---|---|---|
| JLPT | Đề dự đoán T12 | Chốt SKU 15/10, pre-order 02/11, launch 09/11, KPI ≥2.700 đơn (không bán đề lẻ cho Free) | "T11, ≥2.700 đơn", không có ngày, không có SKU | 🔴 Mùa T7 đạt khoảng 2.360 đơn, trong đó 2.030 là đề lẻ. Bỏ đề lẻ mà vẫn giữ 2.700 là rủi ro cao | Chốt SKU và ngày trước 15/10. Đánh giá lại việc giữ một SKU lẻ có điều kiện |
| JLPT | Premium Plus / module tăng điểm | Bán từ T10 (≥150 đơn Premium Plus) | T10 ở giai đoạn "Research". Zone tăng điểm đã huỷ ở Q3 | 🔴 Marketing bán tính năng chưa có | Dời KPI Premium Plus sang T12 hoặc bán theo dạng demo |
| JLPT | Sensei / AI Plus | ≥155 đơn AI Plus, ≥15% user dùng thử. Gánh khoảng 61% gap T10 | 8 đơn, adoption 8,5% | 🔴 | Báo cáo nhanh ngày 20/10 là gate. Nếu trượt thì kích hoạt kịch bản Bear |
| JLPT | Gia sư AI + lộ trình 2027 | Ra mắt 16–24/12 | T12: "chuyển chatbot → gia sư", không có ngày | 🟡 Lộ trình cá nhân hoá đã bị dời nhiều lần | Chốt ngày trước 15/11. Fallback: dùng Sensei làm chủ lực |
| JLPT | Đấu trường chặng 4 (06–12/11) | Cửa vào ≥25% | Cải thiện UX ở T11 | 🟡 Cải thiện trùng hoặc sau chặng 4 | Đẩy bản cải thiện lên trước 05/11 |
| TOPIK | Đề dự đoán 108 / 109 | ≥150 đơn lẻ (T10). Đề 109: pre-order 01–08/11 | 100+ đơn. Đề T11 chưa có ngày | 🟡 KPI lệch nhau. Kỳ 108 mới có 6 đơn | Thống nhất một KPI. Asset 109 xong trước 31/10 |
| TOPIK | Widget học mỗi ngày (C3, 16–26/11) | Ngày live chốt trước 15/10 | T10 "đang triển khai", T11 thêm loại widget. Thiếu event mở app từ widget | 🟡 Không đo được hiệu quả | Thêm tracking `vocab_widget_open_click` trước campaign |
| TOPIK | Dashboard cá nhân hoá (hook GĐ3 của T10) | Release trước 22/10 | Không có trong sheet Q4 | 🔴 Hook không có chỗ dựa | Bỏ khỏi KH T10 hoặc Product xác nhận ngày |
| TOPIK | Writing / AI chấm | Chưa gắn vào campaign | UX Writing T10 "chưa triển khai" (trượt từ T9) | 🟡 Người mua dùng Viết nhiều hơn 3,65 lần | Product ship trong T10. Marketing đưa vào thông điệp TOPIK II |
| TOPIK | T12 | Lộ trình 2027 + gói vĩnh viễn (10/12, 22/12), kỳ 110 | **Trống** | 🔴 | Product bổ sung kế hoạch T12 trước 15/11 |
| HSK | Content HSK 3.0 H1–H3 | Release ≤15/10. GATE 20/10 yêu cầu 3.0 đã live | 20/10, "chưa triển khai" | 🔴 Nguồn A (+16,6M) chỉ còn khoảng 12 ngày bán | Cập nhật KH T10: giảm nguồn A, dời GATE |
| HSK | Đề dự đoán kỳ 17/10 | Bán từ 01/10 (Android trước 03–05/10) | Hoàn thiện 7/10 (50 đơn) | 🟡 Mất khoảng 6/16 ngày bán | Rút kinh nghiệm cho kỳ 07/11: đề phải có trước 01/11 |
| HSK | Đấu trường × Học Bá (12–18/10) | ≥4.000 tổng, ≥2.400–3.000 phía Migii | 5.000 user (không rõ phạm vi) | 🟡 | Thống nhất KPI là số phía Migii |
| HSK | Onboarding mặc định H1 | Không có trong KH MKT. Campaign nhắm H2–H6 | Đã live: Beginner 40,9%, H1 35,7% | 🟡 CR nhóm Beginner 0,10%, H1 0,13% | Marketing thêm thông điệp cho nhóm mới bắt đầu. Product research nhóm tiền-H1 (T11) |
| HSK | Khôi phục paywall sau redesign | Ưu tiên #3 trong T10 | **Không có trong sheet** | 🔴 | Product thêm task T10 |
| HSK | Tính năng retention cho Gate 1 | — | Không có (chỉ có research nhóm tiền-H1) | 🔴 Lệch chiến lược | BO quyết định Gate 1 / 1b |

### 5.4 Kế hoạch Product Q4 (tóm tắt từ sheet)

| Tháng | JLPT | TOPIK | HSK |
|---|---|---|---|
| **T10** | UX luyện tập Từ vựng / Ngữ pháp (+40% so với baseline 12,7%). Premium Plus: module tăng điểm + demo gói bao đỗ (Research). Dịch giải thích KR (CSAT 79,4% → +10%) | UX Writing (completion 20% → 50%). Đổi luồng bán đề dự đoán (80 → 100+ đơn). Adoption widget (10% user vào Từ vựng) | Đấu trường × Học Bá (5.000 user). Clone & test giải pháp (adoption ≥30%). Onboarding H1 (đã xong). Content 3.0 H1–H3. Đề dự đoán (80+ đơn) |
| **T11** | Cải thiện Đấu trường. Audio AI (CSAT Luyện nghe 81,7% → ≥86%). Đề dự đoán T12 (≥2.700 đơn) | Đề dự đoán (100+). Thêm loại widget (D1/D7 +10%) | Tính năng nhóm tiền-H1 (churn <5%). Đề dự đoán. Content 3.0 H4–H5. Module Từ vựng (CR +10%) |
| **T12** | Premium Plus: UX chatbot → gia sư theo kỹ năng, demo Kaiwa, đề xuất lộ trình | (trống) | Content 3.0 H6. Đề thi 3.0 (6 level). Nhóm tiền-H1 |

---

## 6. Kế hoạch T10/2026

> Ngày lập báo cáo (09/10) đã qua các mốc 05/10, 07/10 và 09/10 của kế hoạch T10. Các owner cần cập nhật trạng thái GATE 09/10 của JLPT và TOPIK.

### 6.1 Chỉ tiêu T10

| Chỉ số | JLPT | TOPIK | HSK | Tổng |
|---|---|---|---|---|
| Re chỉ tiêu (fix cứng, ver T7) | 1.518,5 | 372,07 | 388,43 | **2.279,0** |
| So với T9 thực tế | −0,6% | −10,0% | +42,7% | +3,0% |
| Mức cam kết / dự báo nền của MKT | khoảng 1.364 (89,8%) | khoảng 335 (90%) | 274,1 (Khả thi) | **khoảng 1.973 (86,6%)** |
| ME / Me/Re | 334,5 / 22,03% | 88,15 / 23,69% | 67,64 (nền) / 24,68% | — |
| Ads Install | 175 | 32,0 (−48,4%) | 31,0 (−46,3%) | — |
| CR | ≥2,41% | khoảng 2,75% | CR CORE 0,99% | — |
| User | khoảng 91.000 (Organic ≥50.000) | khoảng 16.000 (Organic ≥10.800) | — | — |
| CPI Ads | ≤4.300đ | ≤6.150đ | — | — |

### 6.2 Action và mốc chính T10

**JLPT** (gap khoảng 155M, bù bằng AI Plus khoảng 70M, Premium Plus 25M, Đấu trường 20M, vận hành HK/TW/ASO 40M):

| Ngày | Việc | Owner |
|---|---|---|
| 02–08/10 | Đấu trường chặng 2 (≥2.000 lượt) | MKT Campaign |
| 05/10 | Ra mắt Sensei. Khôi phục Ads HK. Gia hạn tool ranking | MKT Performance / ASO, PM |
| 07/10 · 09/10 | Creative TW · GATE | MKT |
| 10/10 | Audit ASO. Sale 10/10 (chỉ TW). Chốt sale với PM | MKT, PM |
| 12–22/10 | Đợt chuyển đổi Sensei (dùng thử ≥15% user) | MKT, PM |
| 15/10 | Talkshow ID cùng Jclass. **Chốt lịch và SKU Q4 (đề dự đoán T12) với PM** | MKT, PM |
| 20/10 | Báo cáo nhanh Sensei. **Gate quyết định kịch bản** | PM, MKT |
| 23–29/10 | Đấu trường chặng 3 (≥2.500 lượt). Teasing đề dự đoán T12 (23–31/10) | MKT |
| 25/10 · 28–29/10 | Kế hoạch T11 · Sale 70% | MKT |
| Product T10 | UX luyện tập Từ vựng / Ngữ pháp. Research Premium Plus. Dịch giải thích KR | PM |

**TOPIK** (kỳ thi 108 ngày 18/10 tại VN, công bố điểm 10/12. Kỳ 109 ngày 15/11):

| Giai đoạn | Việc | Mục tiêu |
|---|---|---|
| GĐ1 01–04/10 | Đặt trước đề dự đoán (59K) | 46,0M |
| GĐ2 05–17/10 | Phát hành đề (79K). Flashsale 12h ngày 10/10 và 15/10. GATE 09/10 (lũy kế ≥96,0M) | 190,0M |
| GĐ3 18–31/10 | Chữa đề 108. Dashboard (chưa có trong roadmap Product ⚠️). GATE 22/10 quyết định sale 28/10 | 136,07M |
| Thị trường | VN 272 (gỡ on hold ASA, tách keyword "topik"/"topik exam", dồn UAC Android). KR 52 (iOS, fallback ASA 08/10, dừng Ads 17/10). TW 23 (Meta video AI + ASA MAX, có gate). TH 3 (0đ Ads) | — |
| Product T10 | UX Writing. Đổi luồng bán đề dự đoán. Adoption widget. Sửa lỗi FSRS (đề xuất thêm) | — |

**HSK** (Mục tiêu 388,43M, xác suất tự đánh giá 10%. Mức cam kết 274,1M. Kỳ thi 17/10 bản 2.0):

| Ngày | Việc | Ghi chú |
|---|---|---|
| 05/10 · 12/10 · 20/10 | GATE mở 3 tranche ngân sách (tổng 29,06M, trần tuyệt đối 96,7M) | Trần Ads theo tuần. Tắt Meta iOS / LAL |
| 07/10 | Đề dự đoán kỳ 17/10 (≥80 đơn). Chưa có gói thì mua gói tặng đề, đã có gói thì mua lẻ khoảng 100K | Trễ so với kế hoạch 01/10 |
| 10/10 · 31/10 | Flashsale 12h (31/10 có điều kiện) | — |
| 12–18/10 · 21–22/10 | Đấu trường × Học Bá. Livestream kèm tối đa 60 mã vĩnh viễn | ≥1.000 NU, đơn tăng thêm đo bằng nhóm đối chứng (cần fix tracking P0) |
| ≤15/10 → **20/10** | Content Từ vựng / Ngữ pháp HSK 3.0 H1–H3 gắn paywall | ⚠️ Product chưa triển khai |
| Product T10 | Clone & test giải pháp (25/10). Khôi phục điểm chạm paywall (đề xuất thêm) | — |

### 6.3 Đánh giá khả thi T10

- **JLPT:** 1.518,5 cần khoảng 49M/ngày, trong khi W39 đạt khoảng 38–40M/ngày. Năm 2025 T10 giảm 13,7% so với T9. Kịch bản thực tế 1.320–1.400 (87–92%), phụ thuộc chủ yếu vào Sensei.
- **TOPIK:** 372,07 cần 12,0M/ngày, W40 đạt 10,87M/ngày. CR 2,75% khi cắt Ads 48% là mức chưa từng đạt (đỉnh hiện tại 2,42%). Kỳ 108 mới có 6 đơn đề dự đoán. Khả thi thấp đến trung bình, khoảng 335–350M.
- **HSK:** 01–05/10 đạt 7,16M/ngày, kéo dài cả tháng khoảng 222M. Mức cam kết 274,1M đã cần CR CORE tăng từ 0,82% lên 0,99%. Content 3.0 trễ làm giảm thêm nguồn A.
- **Tổng T10:** dự báo **khoảng 1.930–2.020M (85–89% chỉ tiêu)**.

---

## 7. Xung đột với chiến lược và các điểm BO cần chốt

| # | Vấn đề | Bên đề xuất / hiện trạng | Mâu thuẫn với chiến lược | Cần BO chốt |
|---|---|---|---|---|
| 1 | Mục tiêu doanh thu 2026 | Ước cả năm khoảng $1,01–1,04M | KR1 ≥$1,5M, Gate 1 >$130K/tháng | Chấp nhận mức hụt và điều chỉnh Revenue Path 2027 ($2,8–3,2M) cho phù hợp |
| 2 | Trục 0 không có trong kế hoạch Q4 | Kế hoạch Q4 của cả MKT và Product không có action retention. Kế hoạch MKT JLPT Q4 tự chấm Trục 0 ✅ là không đúng | D6 (v2.3): Trục 0 là prerequisite, P0 không ngoại lệ | Bắt buộc ít nhất: daily reminder (JLPT), sửa FSRS (TOPIK), Streak / Daily Mission (quyết làm hay không) |
| 3 | Gate 1 HSK | PM đề xuất Gate 1b ở Q2/2027 (D30 ≥2,0%, DAU/MAU ≥7%), dời D30 2,5% sang Q4/2027, CR ≥1,5% | Gate 1 Q4/2026: D30 ≥2,5%. Nếu miss thì không rollout Học+Luyện sang TOPIK / JLPT | Duyệt hay không Gate 1b. Định nghĩa "Học+Luyện live" (tool-first hay Learning Path) |
| 4 | HSK Depth Pilot | 700M/tháng (chiến lược HSK) so với thực tế 272M. Exam Guarantee, Premium Analytics, HSK 7–9 không có trong Q4 | Chiến lược HSK Q4 là "Monetization Scale" (CR 3% → 6–8%) | Scale, giữ nguyên hay thu hẹp. Ưu tiên HSK 3.0 + renewal thay cho Q4 Monetization Scale? |
| 5 | Hướng TOPIK Q4 | KH-Q4 MKT yêu cầu chốt "lợi nhuận" hay "mở rộng tệp" trước 15/10 | TOPIK là Star, chiến lược "Scale aggressively" | Chốt trước 15/10 |
| 6 | Bộ chỉ tiêu và nguồn số | 3 bộ target, 2–3 bộ số thực đạt (mục 4) | — | Ban hành một nguồn chuẩn duy nhất (đề xuất ở mục 4) |
| 7 | Trục 2 (TOEIC / IELTS / EPS) | Không có dữ liệu trong Data_review và sheet | KR3: TOEIC Full + IELTS MVP live Q3–Q4/2026 | Cần báo cáo riêng. Báo cáo này không đánh giá được |

---

## Related Documents

- Số chuẩn: [[Data_review_2026/02-Marketing/2026-Q3-9M-MIGII-tong-ket-kinh-doanh|Tổng kết kinh doanh 9T/2026]] · [[2026-10-07-jlpt-t1-t9-bao-cao]] · [[2026-10-07-migii-topik-feature-data-t1-t9-raw-va-cach-tinh]] · [[2026-10-07-migii-hsk-feature-data-t1-t9-converted]]
- Chỉ tiêu: [[2026-yearly-plan-migii-ver-thang7-converted]]
- Marketing T9: [[2026-09-marketing-migii-jlpt]] · [[2026-09-marketing-migii-topik]] · [[2026-09-marketing-migii-hsk]] · [[2026-09-marketing-3projects-direction]]
- Marketing Q3 / Q4: [[2026-Q3-JLPT-marketing]] · [[2026-Q3-TOPIK-marketing]] · [[2026-Q3-HSK-marketing]] · [[2026-Q4-JLPT-marketing]] · [[2026-Q4-TOPIK-marketing]] · [[2026-Q4-HSK-marketing]]
- Phân tích liên quan: [[2026-09-30-topik-su-kien-tho-ngoc-evaluation]] · [[2026-10-07-topik-fsrs-phase3-evaluation]] · [[2026-09-28-topik-widget-flow-funnel]] · [[2026-10-08-topik-taiwan-payment-check]] · [[2026-09-15-hsk-version-comparison-v2344-v2345]] · [[2026-09-30-hsk-vong-quay-trung-thu-evaluation]] · [[2026-10-06-hsk-upsell-renewal]] · [[reports/yearly/2026-product.md|Review Product 2026]]
- Chiến lược: [[strategy/STRATEGY_4M_2026-2028.md]] · [[strategy/migii-hsk-strategy-2026.md]]
