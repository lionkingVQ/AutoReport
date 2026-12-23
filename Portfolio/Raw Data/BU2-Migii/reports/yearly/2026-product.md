---
title: "Review Product 2026 — Migii & Thị trường: update nào thắng, tác động vào chỉ số nào"
date: 2026-10-08
role: product
period: "Migii: 01/01–30/09/2026 so với cùng kỳ 2025 · Thị trường: 01/2025–09/2026 (YoY 9T/2026 vs 9T/2025)"
products: [migii-jlpt, migii-topik, migii-hsk]
status: draft
tags: [review-2026, product, feature-timeline, update-win, sensor-tower, competitors]
---

# Review Product 2026 — Migii & Thị trường

**Câu hỏi của báo cáo:** trong 2026, update/tính năng nào **thắng** và nó tác động vào **chỉ số nào** — ở Migii (JLPT, TOPIK, HSK) và ở top 10 đối thủ của 3 category Learn Japanese / Learn Korean / Learn Chinese.

**Phương pháp (áp dụng cho cả 2 phần):**
1. Lập chuỗi chỉ số theo tháng: chỉ số kinh doanh (doanh thu, user, CR, ARPPU / download, revenue) và chỉ số sản phẩm (DAU/MAU, D1, reach, completion, retention).
2. Đặt timeline update/tính năng lên cùng trục thời gian.
3. Một update được chấm **Thắng** khi chỉ số đích của nó thay đổi rõ sau ngày ra mắt, bền ít nhất 2–3 tháng, và không giải thích được bằng mùa vụ (Migii: so cùng kỳ 2025; thị trường: dùng **share trong category** để khử mùa vụ chung).
4. Đây là **tương quan theo thời gian**, không phải A/B. Mỗi kết luận ghi rõ yếu tố gây nhiễu (sale, UA, mùa thi) nếu có.

**Ký hiệu:** 🟢 Thắng · 🟡 Thắng một phần / chưa bền · 🔴 Không thắng / làm xấu chỉ số · ⚪ Không đo được.

**Nguồn dữ liệu** (Data_review_2026):
- Kinh doanh Migii: [[Data_review_2026/02-Marketing/2026-Q3-9M-MIGII-tong-ket-kinh-doanh|02-Marketing — Tổng kết kinh doanh 9T/2026]] (Power BI, chốt 06/10).
- Sản phẩm Migii: [[2026-10-07-jlpt-t1-t9-bao-cao]], [[2026-10-07-jlpt-t1-t9-csv-tong-hop-converted]], [[2026-10-07-migii-hsk-feature-data-t1-t9-converted]], [[2026-10-07-migii-topik-feature-data-t1-t9-raw-va-cach-tinh]] (folder 01-Product); báo cáo đánh giá tính năng của PM/PO (bản HTML 06–07/10: "JLPT 9 tháng 2026", "Migii HSK Feature Scorecard T1–T9", "TOPIK Feature Effectiveness T1–T9", gồm phần đánh giá Senior PM và 11 truy vấn GA4/BQ tự chạy cho TOPIK) — dùng cho số liệu sản phẩm, **không dùng cho doanh thu**.
- Thị trường: download/revenue Sensor Tower bản mới (file đính kèm, 2025-01 → 2026-09, có đủ Migii JLPT/TOPIK/HSK) → bảng tổng hợp [[2026-10-08-sensortower-top10-update-timeline-converted]]; timeline update + retention từ `update_history (2).csv`, `retention.csv` (folder Sensor Tower). **Không dùng** `download_rev.csv` cũ theo yêu cầu.
- Bổ sung timeline: `update_history` của Sensor Tower **không có** toàn bộ top 10 Learn Chinese (category "Learn Chinese" trong file đó thực chất là app học tiếng Anh/tin tức) và thiếu Bunpo, Readle, MOJiTest, LingoDeer, Topik Test. **Bunpo và MOJiTest** đã có export Sensor Tower riêng cùng định dạng (iOS + Android, 2025-01 → 2026-07, gồm version, đổi tên, bảng giá IAP, In-App Event): `Sensor Tower/e7da0b22-c93e-42bc-93bb-2c76b65e974b.csv`. Các app còn lại lấy thêm Version History công khai trên App Store: [[2026-10-08-appstore-version-history-top10-bo-sung-converted]] (chỉ iOS, tối đa 25 bản gần nhất/app).
- Chiến lược đối chiếu: [[STRATEGY_4M_2026-2028]], [[migii-hsk-strategy-2026]].

---

## Executive Summary

### Migii — 7 điểm chính

1. **Doanh thu dòng Migii 9T đạt 18.685M (+13,7% YoY, 88,4% target)** — tăng nhờ **chuyển đổi**, không nhờ người học: CR 1,46% → 1,78%, trong khi User −4,4%, New User −5,2%. Theo đà này cả năm ~25–26 tỷ (≈ $1,0–1,1M), thấp hơn xa KR1 chiến lược 2026 ($1,5M). ⚠️
2. **Update thắng của Migii đều nằm ở tầng monetization theo mùa thi:** Đề dự đoán + combo (JLPT T6: doanh thu +42,9% YoY, CR 2,57%; TOPIK kỳ 105 T3: doanh thu đỉnh năm), tăng giá + màn thanh toán mới (JLPT AOV 901,9K → 1.049,2K), gộp AI vào Premium (TOPIK đơn MIA/AI ~10 → 38–79/tháng).
3. **Không update nào trong năm làm thay đổi được độ quay lại.** DAU/MAU: JLPT 6,61% (2025: 6,70%), HSK 5,8–6,1%, TOPIK 6,86% (GA4) — TOPIK còn **đi lùi** so với T9/2025 (7,18%). 57% MAU TOPIK T9 chỉ mở app 1 ngày/tháng. Retention Bundle (Daily Mission, Streak, Error Notebook) — P0 Trục 0 của chiến lược Q2/2026 — **chưa ship trên JLPT và HSK**. ⚠️ Lệch chiến lược.
4. **Tính năng "học" có tín hiệu giữ chân nhưng chưa ra doanh thu:** Hồ sơ học tập/AI dự đoán điểm (JLPT, D1 ×2,19 so với baseline), Làm lại câu sai (TOPIK, W1 57,4% — cao nhất app). Tín hiệu "ra tiền" **bền sau khi tách theo level** chỉ còn Lộ trình (~2,6x ở cả TOPIK I và II) và Từ vựng nâng cao (2,1–3,7x); lift toàn app của Viết/Nói TOPIK (3,6x/3,2x) và Đề HSK 3.0 (3,1x) phần lớn là do tệp level cao vốn mua nhiều hơn.
5. **Ba bản phát hành lớn đổi luồng/entry mà không có A/B hay holdout:** JLPT bản T8 là regression rõ (completion Full Test 50,6% → 34,8% ở cả 5 market, nhắc học về 0). TOPIK UI v2 (T5) và HSK Home v2.3.45 (T9) dịch chuyển traffic thật (paywall từ Full Test −85%; reach Đề HSK 3.0 13,4% → 5,4%) nhưng **chưa chứng minh được mất doanh thu** (CR TOPIK T8–T9 hồi lên 2,42%; CR HSK T9 đi ngang so với T8). Vì không có A/B nên không ai kết luận được — đó mới là vấn đề.
6. **Action thua có cùng mẫu số chung:** khóa thêm nội dung, event không gắn việc học (Sinh nhật, Trung thu, Thỏ Ngọc), Đấu trường dùng KPI doanh thu, bán gói riêng cho nội dung phụ (gói Video TOPIK: 18 đơn/9 tháng).
7. **Hai đòn bẩy rẻ nhất chưa được khai thác** (xem [A5](#a5)):
   - **Ngày đầu:** user mới hoàn thành ≥1 bài ngay ngày cài có D1 ~30% so với 18–19% (TOPIK, HSK), nhưng chỉ 10–25% user mới làm được, trong khi 35–43% đã thấy popup Premium ngay ngày 0.
   - **Vòng đời người mua:** renewal sạch TOPIK 5,9% trên 2.822 kỳ premium sẽ hết hạn 2026–2027; HSK 80,6% doanh thu từ gói vĩnh viễn, upsell 2,4%. Không có luồng nhắc gia hạn/win-back nào trong 2026.

### Thị trường — 6 điểm chính

1. **Quy mô 9T/2026:** Learn Chinese tăng (RV +21,3%, DL +9,1%), Learn Japanese giảm nhẹ (RV −6,5%, DL −2,9%), Learn Korean giảm mạnh (RV −10,7%, DL −23,8%). Tiền tập trung vào top 2–3: Chinese — HelloChinese + SuperChinese = 73,8% RV; Korean — LingoDeer + Teuida = 82,0%; Japanese — Bunpo + Teuida + Readle = 49,2%.
2. **Mẫu update thắng rõ nhất:** (a) **luyện nói AI dạng bài học** (Bunpo: đồng bộ đa nền tảng + tăng giá 11/2025, rồi bản địa hoá 4 ngôn ngữ + bài học video call/roleplay 12/2025 → DL share 4,9% → 17,1% trong 2 tháng, lên 24,3% T6/2026; Lingory AI speaking 2–4/2025 → RV share +59…+111%); (b) **mô phỏng đúng format kỳ thi + bỏ quảng cáo** (EPS-TOPIK Thái thêm UBT test 5/2026, v5.0 bỏ ads → doanh thu ×14 trong 3 tháng); (c) **ASO + localization** (Shinobi đổi tên → RV share +135%; Bunpo 4 ngôn ngữ giao diện).
3. **Vòng lặp thói quen (streak/quest/challenge) có mặt trong gần như mọi app đang thắng** (Teuida, Bunpo, Shinobi, TTMIK, HelloChinese, SuperChinese) — tác động chính vào **giữ chân & doanh thu lặp lại**, ít khi tự kéo download. Bằng chứng rõ nhất là Bunpo: có streak (1/2025), League & XP (5/2025), Monthly Challenge (7/2025), Streak Guard (9/2025) mà share đi ngang cả năm 2025 (RV ~10–12%), chỉ bứt lên khi có AI speaking + bản địa hoá. Teuida là app duy nhất có retention đi lên rõ: D7 7,3% → 9,1%, D30 2,0% → 2,4%.
4. **Mẫu update không thắng:** chatbot AI đứng riêng (Todaii Tomo/Tomo Plus → RV −24%), chỉ cập nhật bộ từ HSK 3.0 (Pleco, Chinesimple → share giảm), mở khóa học biến thể (ChineseSkill tiếng Hoa Đài Loan/Quảng Đông → RV share −53%), thêm quảng cáo (EPS-TOPIK 2025 → RV −72…−92%), gỡ IAP (Eggbun → RV −82%).
5. **App ngừng ra tính năng thì giảm 10–80%:** SuperTest (−23%), Readle (−17%), Satori (−11%), Chineasy (−41%), YuSpeak (−39%), Learn Korean & Study Hangul (−53%).
6. **Vị trí Migii (store-only, Sensor Tower):** JLPT 4,3% RV / 6,6% DL Learn Japanese (DL +9% trong khi category −3%); TOPIK 0,9% RV / 2,1% DL; HSK 0,2% RV / 2,4% DL. Doanh thu store Migii đều giảm YoY (JLPT −10%, TOPIK −16%, HSK −32%) dù Power BI tăng → doanh thu đang dịch ra ngoài store (chuyển khoản, mã AFF, web) nên Sensor Tower đánh giá thấp Migii.

### Kết luận cho 2027 (chi tiết ở [Phần C](#phan-c))

| # | Kết luận | Chỉ số đích | Ưu tiên |
|---|---|---|---|
| 1 | Ship **vòng lặp thói quen tối thiểu** (streak + nhiệm vụ ngày + ôn lỗi sai SRS) cho cả 3 app — đây là pattern có mặt ở mọi đối thủ thắng và là P0 chiến lược chưa làm | D1, D7, DAU/MAU | P0 |
| 2 | **Guardrail phát hành:** mọi thay đổi Home/luồng thi/paywall phải có A/B hoặc holdout 10% + KPI guardrail (completion, reach tính năng ra tiền) | Completion, CR | P0 |
| 3 | Đưa AI vào **trong luồng làm bài/chấm điểm** (như AI chấm Viết TOPIK, Bunpo AI call) thay vì chatbot đứng riêng — áp cho Migii Sensei | Tỷ lệ dùng AI, đơn AI, ARPPU | P0 |
| 4 | Giữ và chuẩn hoá công thức **mùa thi** (Đề dự đoán + combo + sale ngắn gắn lịch thi) cho cả 3 app | CR, doanh thu tháng thi | P0 |
| 5 | **EPS:** làm mô phỏng UBT đúng format + luồng mua mới trước khi chạy UA ở TH | Đơn EPS, doanh thu TH | P1 |
| 6 | **HSK:** HSK 3.0 không đủ để thắng; cần lộ trình khóa học + vòng lặp hằng ngày như HelloChinese/SuperChinese (SuperChinese doanh thu VN ×1,9) | D7, CR, doanh thu VN | P1 |
| 7 | **First-win ngày 0:** dẫn user mới vào 1 bài ngắn đúng level, dời popup Premium tới sau bài đầu | % user mới hoàn thành bài D0, D1 | P0 |
| 8 | **Renewal engine:** nhắc trước hạn, offer gia hạn theo kỳ thi kế tiếp, win-back user hết hạn/"ngủ" — sẵn trước 01/2027 khi làn sóng gói 12 tháng của TOPIK bắt đầu hết hạn | Renewal, doanh thu không tốn UA | P0 |

---

## Phần A — Migii

### A1. Chỉ số kinh doanh 2026

| Dự án | Re 9T/25 (M) | Re 9T/26 (M) | YoY | % target 9T | User | CR | ARPPU |
|---|---|---|---|---|---|---|---|
| Migii JLPT | 10.807 | **12.701** | **+17,5%** | 90,4% | 950K → 943K (−0,7%) | 1,64% → **1,95%** | 694K → 690K |
| Migii TOPIK | 3.548 | **3.919** | **+10,5%** | 92,5% | 280K → 250K (−10,8%) | 1,55% → **2,04%** | 818K → 772K |
| Migii HSK | 2.073 | **2.064** | **−0,4%** | 72,5% | 337K → 305K (−9,5%) | 0,90% → 1,05% | 687K → 647K |
| **Dòng** | 16.429 | **18.685** | **+13,7%** | 88,4% | −4,4% | 1,46% → 1,78% | 717K → 700K |

**Tách nguồn tăng doanh thu:** JLPT tăng hoàn toàn nhờ CR (+0,31pp); TOPIK nhờ CR (+0,49pp) bù user −10,8% và ARPPU −5,6%; HSK có CR +0,15pp nhưng không bù được user −9,5% và ARPPU −5,8%.

**Chỉ số sản phẩm nền so với Trục 0 (target cuối Q3/2026: D1 ≥ 22%, D30 Android ≥ 2,5%, DAU/MAU ≥ 9%):**

| Chỉ số | JLPT | TOPIK | HSK | 🚦 |
|---|---|---|---|---|
| DAU/MAU | 6,61% TB 9T (2025: 6,70%) | 6,86% GA4 T9 (T9/2025: 7,18% → đi lùi) | 5,8–6,1% cả năm | 🔴 cả 3 |
| D1 | 18,1% → 22,6% (đỉnh T6) → 19,5% (T8) | 21,0% (cohort user mới T8, BQ) | 15,8% → 18,4% (T1→T6) | 🔴 |
| D30 | 1,33% → 2,74% (T6) → 1,77% (T8) | 1,72% (Q2); cohort T8 2,15% (Android 1,82%; TOPIK II iOS 3,84%) | 1,19–1,54% (−39% YoY T6) | 🔴 |
| User mới hoàn thành ≥1 bài ngày 0 | 49,1% bắt đầu làm bài phiên đầu (định nghĩa rộng hơn) | 25,5% → D1 30,5% vs 17,7% không hoàn thành | ~10–14% → D1 30,8% vs 19,1% | 🟡 đòn bẩy |
| Renewal / upsell (số sạch) | — | 5,9% / 6,1% | 8,6% / 2,4% | 🔴 |

→ Doanh thu tăng trên một tệp người học không lớn lên và không quay lại nhiều hơn. Đây là bối cảnh để đọc các bảng update bên dưới.

**Lưu ý khi đọc các ô 🔴:** một phần 🔴 là do mục tiêu đặt trên baseline sai, không hoàn toàn do sản phẩm. Ví dụ HSK strategy đặt D7 "20% → 35%", DAU/MAU "15% → 25%", CR "3% → 6–8%" trong khi thực tế là D7 ~4%, DAU/MAU 5,9%, CR ~1,1%; kế hoạch TOPIK đặt D30 3,0% cuối 2026 khi Q1 mới 1,96% và chưa có sản phẩm retention nào ship. Báo cáo này chấm theo mục tiêu Trục 0 của [[STRATEGY_4M_2026-2028]]; các mục tiêu sai baseline được đề xuất thay ở [C3](#phan-c).

### A2. Migii JLPT — timeline update × chỉ số

| Tháng | Update / action chính | Re (M) · YoY | CR | ARPPU | D1 | DAU/MAU | Tín hiệu sản phẩm |
|---|---|---|---|---|---|---|---|
| T1 | Tăng giá 10% (A/B) · màn thanh toán v3 · kiểm duyệt ~4.000 audio · sự kiện biết điểm | 968 · +5,5% | 1,42% | 750K | 18,07% | 5,86% | AOV 901,9K → 1.049,2K |
| T2 | Hồ sơ học tập v1 · AI dự đoán điểm · bộ đề JLCT (web) | 1.009 · +3,8% | 1,57% | 750K | 19,15% | 6,73% | JLCT: 1 đơn/302 traffic |
| T3 | Cải thiện Hồ sơ (AI xác suất đạt mục tiêu) | 1.318 · +21,4% | 1,92% | 756K | 19,85% | 6,52% | Placement hoàn thành 46% (<50%) |
| T4 | Khóa luyện tập MM/KR/TH · khóa giải thích TW · Đấu trường (publish 06/05) | 1.311 · +20,2% | 1,93% | 725K | 21,95% | 6,93% | CR KR/TH/TW không đổi |
| T5 | **Hồ sơ học tập thành màn mặc định** · đặt mục tiêu + nhắc học · tab Ngữ pháp · fine-tune giải thích TW | 1.265 · +7,9% | 1,84% | 732K | 20,43% | 6,80% | % user có điểm dự đoán 4,5% → 9,6%; CSAT TW 4,33 → 4,48 |
| T6 | **Đề dự đoán + combo 12 tháng (W25)** · sale 70% 9–10/6 | **2.263 · +42,9%** | **2,57%** | 565K | **22,58%** | **7,33%** | 1.927 giao dịch Đề dự đoán T6–T7 |
| T7 | Event sinh nhật (wrapped + vòng quay) | 1.525 · +22,8% | 1,78% | 696K | 19,87% | 6,22% | Tham gia 0,64% (KPI ≥ 30%) |
| T8 | Báo cáo học tập 3 tầng + Flexzone · mở free N4/N5 KR · **bản phát hành T8** | 1.515 · +17,0% | 1,97% | 692K | 19,51% | 6,10% | Completion Full Test 50,6% → 35,1%; `daily_reminder_*` = 0 |
| T9 | Đấu trường chặng 1 · Migii Sensei test nội bộ | 1.527 · +5,4% | 2,21% | 681K | chờ số | 6,82% | Đấu trường 35,9% KPI lượt thi |

**Chấm điểm update JLPT:**

| Update | Kết quả | Tác động vào chỉ số | Bằng chứng | Nhiễu / lưu ý |
|---|---|---|---|---|
| Đề dự đoán + combo (T6) | 🟢 | **CR, doanh thu, ARPPU mùa thi** | CR T6 2,57% vs 1,76% cùng kỳ (+46%); mùa T6–T7 doanh thu +34%; ARPPU T7 696K vs 501K (combo thay đề lẻ) | Trùng sale 70%, AFF ~256M/tháng, viral Threads TW. Tổng đơn mùa T7 (~2.360) vẫn < T12/2025 (~2.700) |
| Tăng giá 10% + màn thanh toán v3 (T1) | 🟢 | **AOV / ARPPU** | AOV 901,9K → 1.049,2K; JP, KR giữ được giá; Android v3 tốt hơn có ý nghĩa | CR T1 thấp nhất năm (1,42%) — cần theo dõi ngưỡng giá |
| Kiểm duyệt audio (T1), fine-tune giải thích TW (T5) | 🟢 | **CSAT / chất lượng** | % đánh giá < 4★ Luyện nghe TW 20,4% → 15,1%, KR 27,2% → 18,4%; CSAT TW 4,33 → 4,48 | Chưa quy được ra doanh thu |
| Hồ sơ học tập = màn mặc định (T5) | 🟢 engagement / ⚪ doanh thu | **Reach, D1 (tương quan)** | Reach 2,4% (T3) → 18,6% (T6); 56–65% user có điểm bấm luyện tiếp; D1 ×2,19 so baseline; người mua dùng trước khi mua ×3,32 | Nghẽn ở bài xếp trình độ: chỉ 36% làm xong; KPI dự đoán điểm đỉnh 2,54% (target 5%) |
| Đặt mục tiêu + nhắc học hằng ngày (T5–T7) | 🟡 | **CTR nhắc học** | CTR 21–52% khi còn chạy | **Về 0 từ T8** (tắt hay mất tracking chưa rõ) → không đánh giá được tác động D1 |
| Free N4/N5 KR (T8) | 🟡 | **Doanh thu KR, D1 KR** | Doanh thu KR/ngày +70%; D1 user mới 13,2% → 25,0% | Mẫu nhỏ (p ≈ 0,06) |
| Đấu trường (T4–T9) | 🔴 | DAU/MAU (mục tiêu) | DAU/MAU T5–T9 không khác cùng kỳ; vào thi 14% → 6,8%, nộp bài 63% → 45% | Điểm sáng: hết lượt → 34–48% bấm nâng cấp |
| Khóa luyện tập MM/KR/TH, khóa giải thích TW (T4) | 🔴 | CR | Không có ý nghĩa thống kê | Khóa thêm nội dung không tăng CR |
| Sự kiện biết điểm (T1), sinh nhật (T7) | 🔴 | CR, engagement | CR 1,11% → 0,81%; tham gia 0,64% | Event không gắn việc học |
| **Bản phát hành T8** | 🔴 (regression) | **Completion thi thử, D1** | Full Test 50,6% (T7) → 35,1% (T8) → 34,8% (T9), cùng giảm ở cả 5 market; D0 Full Test 21,5% vs 43,1% năm trước; bỏ thanh toán giữa chừng 68–71% (2025: 52–63%) | Cần tách theo version/free-premium để xác nhận |

**Đọc nhanh JLPT:** 2/3 phần thắng là "bán tốt hơn" (giá, combo, mùa thi). Tính năng học mới (Hồ sơ học tập) kéo được reach và có tương quan D1 tốt, nhưng DAU/MAU cả năm vẫn trùng đường 2025 → chưa có cơ chế khiến user quay lại hằng ngày.

### A3. Migii TOPIK — timeline update × chỉ số

| Tháng | Update / action chính | Re (M) · YoY | MAU | Đơn | Đơn/MAU | Tín hiệu sản phẩm |
|---|---|---|---|---|---|---|
| T1 | Lý thuyết từng dạng bài · giảm câu free 30 → 10 · AI chấm Viết câu 53 · AFF kỷ lục 113M | 405,1 · +23,5% | 56,3K | 531 | 0,94% | Bấm nâng cấp Luyện tập ~34–36% → 25–29% |
| T2 | Video v2 + gói Video · event "Lời nhắn từ năm trước" | 363,0 · −21,8% | 46,5K | 458 | 0,99% | — |
| T3 | **Đề dự đoán kỳ 105** · Đấu trường TOPIK · chuẩn hoá format đề | **644,0 · +23,4%** | 63,4K | **982** | **1,55%** | 165 đơn đề dự đoán; Đọc TOPIK II completion 30% → 62% |
| T4 | Đề dự đoán 106 · **tách gói EPS** · UI mới P1 | 503,9 · +27,2% | 61,7K | 830 | 1,34% | EPS 18 → ~30 đơn/tháng |
| T5 | UI mới P2 (25/5) · **Premium+ (gộp AI vào Premium)** · cắt Ads | 336,3 · −5,5% | 52,5K | 541 | 1,03% | Paywall từ Full Test 2,1K → 0,3K user/tháng (−85%) |
| T6 | Đề dự đoán 107 · Đấu trường Từ vựng · **Làm lại câu sai** · giảm giá KR · viral TW | 410,2 · +5,7% | 68,1K | 657 | 0,96% | Doanh thu KR giảm ~50% sau giảm giá |
| T7 | Đấu trường TV chạy đủ tháng | 375,5 · +3,0% | 66,9K | 551 | 0,82% | Reach Làm lại câu sai 3,8% → 7,3% |
| T8 | **Module Từ vựng P1** (gift box, slider, gating, 24/8) | 468,3 · +28,2% | 61,0K | 627 | 1,03% | Lượt luyện tập/user +11,7% |
| T9 | Module Từ vựng P2 · sự kiện Thỏ Ngọc · Đề dự đoán kỳ 108 | 413,2 · +13,6% | 53,5K | 790* | 1,48%* | Sổ tay 71,5%; Đề 108 chỉ 6 đơn |

\* T9 có 151 đơn `mia_25uses` cần xác minh có phải đơn tặng không; bỏ ra thì đơn/MAU T9 ~1,19%.

**Chấm điểm update TOPIK:**

| Update | Kết quả | Tác động vào chỉ số | Bằng chứng | Nhiễu / lưu ý |
|---|---|---|---|---|
| Đề dự đoán theo kỳ thi (105 T3, 107 T6) | 🟢 | **Đơn, doanh thu tháng thi, upsell** | T3 là tháng doanh thu cao nhất năm; 304/430 user upsell đến từ đề dự đoán | Kỳ 106 (T4) chỉ +19% vì kỳ nhỏ. Kỳ 108 (thi T10) mở pre-order muộn 29–30/9 nên T9 mới 6 đơn → hậu kiểm cuối T10. Xu hướng theo kỳ đang giảm: 165 → ~81 → 98 đơn 🟡 |
| AI chấm Viết câu 53 (T1–T2) + **Premium+ gộp AI (T5)** | 🟢 | **Đơn MIA/AI, ARPPU** | Đơn MIA/AI ~10/tháng (Q1) → 19 (T5) → 38 → 44 → 79 (T8); Sensor Tower: IAP `mia 100 turns $22.99` (18/5) → RV share +43% | T9 210 đơn có 151 `mia_25uses` cần xác minh. Thắng ở **bán gói**, chưa thắng ở **dùng**: chỉ 1,9% user TOPIK II nộp 1 bài Viết, 2,4% dùng AI chấm; lift Viết trong cùng tệp TOPIK II chỉ 1,61x |
| Tách gói EPS (T4) | 🟡 | **Đơn EPS** | 178 đơn T4–T9 (~30/tháng) | Reach EPS 6,5% → 3,1% sau mùa thi; cần renewal trước kỳ 04/2027 |
| Làm lại câu sai / Wrong drill (T6–T7) | 🟢 engagement | **W1, reach** | Reach 2,7% → 7,3%; W1 57,4% — cao nhất app (+24,1pp so toàn app) | Tự chọn lọc: user làm lại câu sai vốn là user tích cực → đúng hướng làm "nhiệm vụ ngày", nhưng cần A/B (push Wrong drill so với không) để chứng minh |
| Module Từ vựng P1 (T8) | 🟡 | **Độ sâu luyện tập** | Lượt luyện tập/user +11,7%; 438 user bấm nâng cấp từ gift box (T9) | Doanh thu T8 +28% YoY trùng VN hồi phục nhờ creative/ASA (marketing) |
| Chuẩn hoá format đề (T3) | 🟡 | **Completion** | Đọc TOPIK II 30% → 62% 🟢 | Đề Full TOPIK II 23% → 14% 🔴 |
| Đấu trường TV (T6–T7) | 🟡 | **Engagement**, không ra tiền | Reach 13–14,5% MAU, W1 48,5% | Chỉ 74 user bấm nâng cấp ở paywall đấu trường |
| Giảm câu free 30 → 10 (T1) | ⚪ | CR từ Luyện tập | Tỷ lệ bấm nâng cấp giảm 34–36% → 25–29% | Paywall mới không có `source` → không đo được CR |
| **UI mới P1/P2 (T4–T5)** | 🟡 nợ UX, chưa chứng minh mất doanh thu | **Traffic paywall, discoverability, completion Đề Full** | Paywall từ Full Test −85%; Lý thuyết dạng bài −67% so đỉnh; Tài liệu mất tracking từ T8. **Đề Full TOPIK I:** số user nộp gần như giữ nguyên (770 → 778), completion giảm vì nhiều user bắt đầu hơn — T9 có 550 user free nộp đề → điểm gating đã dời. **Đề Full TOPIK II giảm thật** (360 → 246 user nộp; Premium cũng chỉ 18,2% hoàn thành) | CR PBI T8–T9 hồi lên 1,95% → 2,42%; Premium V2 không gắn `source` nên không gán được. Cần PO xác nhận gating đề sau UI v2 là chủ đích hay lỗi |
| Video v2 + gói Video (T2) | 🔴 | Doanh thu gói | 18 đơn cả 9 tháng (KPI 10 triệu tháng đầu) | Giữ video như nội dung (W1 49,6%) |
| Đấu trường TOPIK (T3–T4) | 🔴 | CR từ mã đấu trường | 0 đơn dùng mã sau 2 phase | Người mua có dùng Đấu trường trước khi mua (lift 2,28, tương quan) → giữ kết luận dừng phát triển, đổi KPI campaign sang "người mua trong 7 ngày sau tham gia so với nhóm đối chứng" |
| Lộ trình, Từ vựng nâng cao (tính năng sẵn có) | 🟢 tín hiệu ra tiền bền | **Lift người mua trong cùng level** | Lộ trình 2,61x (TOPIK II) / 2,55x (TOPIK I); TV nâng cao 2,06x / 3,66x | Lộ trình: 20,2% MAU xem nhưng chỉ 3,4% submit → nghẽn ở bước làm bài |
| Event Thỏ Ngọc (T9) | 🔴 | DAU, đơn | DAU −3,7%; 0 đơn | — |

**Yếu tố thị trường ngoài sản phẩm (từ báo cáo marketing):** KR tăng gấp đôi T1–T5 (CR KR 1,61% → 3,59%) rồi giảm ~50% sau đợt giảm giá T6; VN New User −25% (creative mòn, mất ranking "topik", ASA bị khóa) và hồi phục từ T8. Hai yếu tố này giải thích phần lớn biến động doanh thu T5–T9, nên chỉ nên đọc update TOPIK qua chỉ số sản phẩm đích.

**Tệp trả tiền của TOPIK là TOPIK II:** 22% MAU nhưng ~50% người mua (tỷ lệ mua 2,42% so với 0,88% TOPIK I). Đúng tệp này lại có trải nghiệm thi thử kém nhất (Đề Full TOPIK II completion 14,4%) và Viết gần như không được dùng → kỹ năng đầu ra TOPIK II là chỗ cần đầu tư, không phải thêm campaign.

### A4. Migii HSK — timeline update × chỉ số

| Tháng | Update / action chính | Re (M) · YoY | MAU | DAU/MAU | Đơn | Đơn/MAU | Tín hiệu sản phẩm |
|---|---|---|---|---|---|---|---|
| T1 | Đấu trường HSK 3.0 (mã ARENA60) · AI chấm nói HSKK · màn kết quả mới + AI nhận xét | 165,2 · +1,6% | 60,5K | 5,79% | 327 | 0,54% | — |
| T2 | **Đề thi HSK 3.0** | 218,7 · −16,4% | 46,0K | 6,03% | 370 | 0,80% | Tết |
| T3 | Lý thuyết Từ vựng + Ngữ pháp HSK 3.0 | 245,5 · +22,9% | 62,6K | 5,88% | 397 | 0,63% | Reach Từ vựng 16,5% → 19,5% |
| T4 | Đổi giá Android (W14) · Đấu trường "Minh Kinh Bác Học" | 224,2 · +2,1% | 61,4K | 6,07% | 368 | 0,60% | Android T4 +5% vs T3, iOS −15% |
| T5 | (Đấu trường đạt đỉnh reach 19,8%) | 194,4 · −7,4% | 61,1K | 5,93% | 312 | 0,51% | — |
| T6 | Beginner hub + onboarding mới · luồng Thi thử mới · gói MiA | 230,0 · +9,5% | 68,9K | 6,10% | 395 | 0,57% | Beginner hub reach 26–36% |
| T7 | Màn Premium MIA + paywall mới | 241,9 · +5,5% | 68,0K | 5,84% | 401 | 0,59% | Lượt xem Premium ×2, user tới thanh toán giữ 4,3–5,9K |
| T8 | **Đề dự đoán (06/08 → 14/09)** · FOMO HSK 3.0 | 272,2 · +7,7% | 70,8K | 5,77% | **599** | **0,85%** | ARPPU T8 551K |
| T9 | **Home mới v2.3.45 (10/9)** · Từ vựng v2.3.47 · Trung thu · bỏ sale 70% gói vĩnh viễn | 272,2 · **−17,0%** | 66,9K | 5,92% | 498 | 0,74% | Android −47% YoY, iOS +18% |

**Chấm điểm update HSK:**

| Update | Kết quả | Tác động vào chỉ số | Bằng chứng | Nhiễu / lưu ý |
|---|---|---|---|---|
| Đề thi HSK 3.0 (T2, mở rộng dần) | 🟢 | **Điểm chạm monetization** | Reach 7,7% → 13,4% (T8); view → bấm premium 2,5% → 11,8% | Lift người mua 3,12 chưa tách theo level (Đề 3.0 dùng nhiều ở HSK3+, tệp có CR gấp ~2,6–3 lần HSK1) → bằng chứng chính là tỷ lệ bấm premium, không phải lift; sau Home v2.3.45 reach còn 5,4% |
| Đề dự đoán (T8) | 🟡 | **Số đơn ↑, ARPPU ↓** | Đơn T8 599 (cao nhất năm); reach 29,5% | Doanh thu Prediction T9 1,55M (12,9% KPI); ARPPU T8 −17,6%; 70–81% user chỉ làm 1 đề; đơn chủ yếu từ user cũ |
| Luồng Thi thử mới — đề kỹ năng (T6) | 🟡 | **Completion** | Doing → submit giữ 55–58%; đề kỹ năng 1,7K → 2,4K user/tháng, completion 59–62% | Đề nâng cao chỉ 26–28% |
| Đấu trường HSK 3.0 ARENA60 (T1–T5) | 🟡 | Reach, W1 | Reach đỉnh 19,8% (T5); W1 56,3% (top 2) | CR từ mã 2,01% < KPI 3%; về ~6% từ T7 |
| AI chấm nói HSKK (T1–T3) | 🔴 | Doanh thu MIA | ~500–590 user/tháng dùng; đơn có MIA giảm 152 (T2) → 106–124/tháng; gói `hskk_ai` 6 đơn/9 tháng | CSAT HSKK 57,9% (Q1) |
| Beginner hub + onboarding mới (T6) | 🔴 / ⚪ | Giữ chân user mới | W1 42,6% (thấp nhất); lift người mua 0,93; D1 18,9% vs 21,3% | PM phản biện: so sai tệp (Beginner vs HSK2–4); cần so trong nội bộ Beginner |
| Màn Premium MIA + paywall (T7) | 🔴 | CR | Lượt xem Premium 13K → 24,7K nhưng user tới thanh toán giữ 4,3–5,9K | Tăng traffic paywall không thành tăng thanh toán |
| Đổi giá Android (W14) | ⚪ | ARPPU | Không khác biệt rõ | ARPPU thấp hơn cùng kỳ từ T1 |
| **Home mới v2.3.45 (T9)** | 🟡 cần audit | **D0→D1 ↑ / reach tính năng ra tiền ↓** | D0→D1 +5,3pp; nhưng reach Thi thử 31,2% → 21,3%, Lộ trình 9,9% → 5,5%, Đề HSK 3.0 13,4% → 5,4%, Tài liệu 12,3% → 4,6% | CR PBI T9 đi ngang MoM; doanh thu T9 −17% YoY chủ yếu do bỏ sale 70% gói vĩnh viễn (Android −47%) |
| Vòng quay Trung thu (T9) | 🔴 | Đơn | 7.599 thấy popup, 57 lượt quay; doanh thu T9 +0,3% MoM | Ăn traffic popup sale in-house |

**Đọc nhanh HSK:** đòn bẩy duy nhất có tín hiệu tốt là nội dung **đúng nhu cầu thi** (Đề HSK 3.0, đề kỹ năng). Các tính năng AI bán riêng (HSKK, MIA) và tầng paywall mới không tạo thêm thanh toán. Doanh thu bám vào lịch sale/event: CR T9 1,123% so với 1,456% cùng kỳ, popup auto-sale CTR 24% → 10% vì popup/sự kiện chồng nhau; sale 1 ngày (25/9) có CR iOS 1,42% so với 0,57% của sale 2 ngày. **Lệch tệp:** Beginner + HSK1 chiếm ~70% user free nhưng chỉ ~34% Premium (CR 0,10–0,13%), HSK3–6 chiếm 57,8% Premium; Beginner có D1 chỉ 7,1%. DAU/MAU 9 tháng đứng yên ở 5,8–6,1% — Retention System (Daily Quest, Study Squad, Streak) của [[migii-hsk-strategy-2026]] Q2 chưa ship. Gate 1 (Q4/2026: D30 ≥ 2,5%, Học+Luyện live) gần như chắc chắn không đạt.

<a id="a5"></a>
### A5. Hai đòn bẩy chưa khai thác: ngày đầu và vòng đời người mua

Hai đòn bẩy này không phải "update" của 2026 (chưa ai làm), nhưng là chỗ dữ liệu 2026 chỉ ra rõ nhất là còn tiền và retention chưa lấy.

**1. Thắng ở ngày đầu (first-win D0)**

| | TOPIK (BQ, user mới 06/08–22/09) | HSK (BQ, user mới 07/08–22/09) | JLPT |
|---|---|---|---|
| Hoàn thành ≥1 bài/đề ngày 0 | 25,5% (Android 21,5%, iOS 27,9%) | ~10–14% (nộp bài Nghe 13,5%, nộp đề full 10,1%) | Bắt đầu làm bài phiên đầu 49,1% (+5,4pp YoY), nhưng completion Full Test D0 chỉ 21,5% (T9) |
| D1 nhóm hoàn thành vs không | **30,5% vs 17,7%** (D7 8,7% vs 4,7%) | **30,8% vs 19,1%** | D1 không tăng dù D0 tăng |
| Thấy paywall/popup sale ngày 0 | 35,6% | 42,8% | — |
| Rơi khác | 15,3% user mới không chọn level → D1 4,3% | Gỡ app ngay D0 12,9%; Beginner D1 7,1% | — |

→ Popup Premium đang xuất hiện trước "khoảnh khắc thành công đầu tiên". Onboarding nên dẫn thẳng vào 1 bài ngắn đúng level (bắt buộc chọn level hoặc test 3 câu, hỏi ngày thi), và dời popup sale tới sau bài đầu. Thị trường cũng đi hướng này: TTMIK Starter Mission (6/2026) → DL share +211%; Shinobi onboarding mới (4/2026) → RV share +60%, DL +102% ([B3](#b3), [B2](#b2)).

**2. Vòng đời người mua (renewal, upsell, win-back)**

| | TOPIK | HSK |
|---|---|---|
| Renewal sạch | **5,9%** (28/473 kỳ); 43% lượt renewal xảy ra sau >90 ngày | 8,6% (30/350); Renew CORE 7,7% |
| Upsell sạch | 6,1%, chủ yếu nhờ Đề dự đoán (304/430 user upsell) | **2,4%** |
| Người mua còn dùng app | Trung vị 6 ngày active/30 ngày sau mua; W4 51,5% | Trung vị 4 ngày; W4 37,4%; 44% Premium "ngủ" |
| Cơ cấu gói | 6M/12M là chủ đạo; **2.822 kỳ premium còn hạn sẽ hết hạn trong 2026–2027**; gói 12M mua từ 01/2026 hết hạn từ 01/2027; EPS 6M đầu tiên hết hạn 16/10/2026 | Gói vĩnh viễn 80,6% doanh thu → gần như không có doanh thu lặp lại |
| Luồng nhắc gia hạn / win-back | Không có trong action log Q1–Q3 | Không có |

→ Người mua vẫn dùng app nhưng không được "bán lại". PM TOPIK ước nếu renewal của ~2.800 kỳ lên 15% thì thêm ~200M/năm gần như không tốn chi phí UA. Với HSK, vấn đề là mô hình giá: dùng nhiều hơn không trả thêm → cần thử gói 12M/Starter (pricing test H-05 trễ từ Q2/2026).

**3. Rò rỉ ở bước thanh toán theo thị trường:** TOPIK TW có 44/46 user khởi tạo thanh toán bị lỗi (95,7%, báo cáo 05/09), trong khi tỷ lệ người mua TW (1,60%) gấp đôi VN (0,78%) và user TW −51,7% MoM. JLPT bỏ thanh toán giữa chừng 68–71% (2025: 52–63%). Tăng ngân sách UA trước khi sửa các điểm này là đổ tiền vào phễu thủng — liên quan trực tiếp KR4 (Dominance TW).

### A6. Tổng hợp Migii: update thắng → chỉ số tác động

| Nhóm update | Update thắng | Chỉ số bị tác động | Mức tác động |
|---|---|---|---|
| **Nội dung mùa thi** | Đề dự đoán + combo (JLPT T6, TOPIK 105/107, HSK T8) | CR, số đơn, doanh thu tháng thi | Lớn nhất năm: JLPT T6 +42,9% YoY; TOPIK T3 đỉnh năm; HSK T8 đơn cao nhất |
| **Giá & thanh toán** | Tăng giá 10% + màn thanh toán v3 (JLPT T1); combo thay đề lẻ | AOV, ARPPU | AOV JLPT +16%; ARPPU JLPT T7 +39% YoY |
| **AI trong gói Premium** | AI chấm Viết + Premium+ (TOPIK) | Đơn AI, ARPPU | Đơn MIA/AI ×4–8 |
| **Chất lượng nội dung** | Audio QC, giải thích TW (JLPT) | CSAT | −5…−9pp đánh giá < 4★; CSAT TW +0,15 |
| **Tính năng học có giữ chân** | Hồ sơ học tập (JLPT), Làm lại câu sai (TOPIK), Lộ trình + TV nâng cao (TOPIK, lift bền theo level), Đề HSK 3.0 (bấm premium 11,8%) | Reach, D1/W1 (tương quan), lift người mua | Chưa thành doanh thu / DAU-MAU |
| **Không thắng** | Khóa nội dung, event không gắn học, Đấu trường (KPI tiền), gói Video, AI bán riêng (HSKK) | — | Không đổi hoặc giảm |
| **Release đổi luồng không A/B** | JLPT bản T8 (regression rõ); TOPIK UI v2, HSK Home v2.3.45 (dịch chuyển traffic thật, thiệt hại doanh thu chưa chứng minh) | Completion, traffic paywall, reach tính năng ra tiền | −15…−85% ở chỉ số bị ảnh hưởng |

**4 bài học Migii:**
1. Migii đang **thắng ở "bán đúng lúc" chứ chưa thắng ở "giữ người học"** — đúng với chẩn đoán Trục 0 của chiến lược, nhưng 2026 chưa có update nào nhắm thẳng vào thói quen quay lại. Capacity bị kéo sang campaign (Đấu trường, Đề dự đoán, Trung thu, Thỏ Ngọc): HSK 9/9 task Depth Pilot Q2 "chưa triển khai"; các bet retention H2 của TOPIK (Community Hub, Practice UX, Dashboard) chưa ship.
2. **Tiền nằm ở người đã/sắp trả tiền, chưa được khai thác:** tệp trả tiền là tệp level cao (TOPIK II, HSK3–6) và người mua cũ (renewal), nhưng 2026 không có việc nào cho renewal/win-back, và trải nghiệm thi thử của chính tệp này (Đề Full TOPIK II) kém nhất.
3. **Đo lường là nút thắt:**
   - JLPT chỉ 40% action có kết quả đo được; TOPIK/HSK thiếu `source` paywall 7/9 tháng → không gán được doanh thu cho tính năng.
   - Cùng một chỉ số có nhiều con số: DAU/MAU TOPIK T9 là 8,76% (BQ, có event tự động `EPS`), 7,75% (BQ, bỏ `EPS`) hay 6,86% (GA4); D30 TOPIK có 3 nguồn (Firebase 1,72%, data brief 2,06%, BQ 2,15%); D1 HSK có 3 con số (7,1% / 18,4% / 20,3%).
   - Chưa từng đo: exam-readiness (NSM lagging của chiến lược), pass rate, ngày thi mục tiêu của user, NPS/CSAT định kỳ.
4. **Phát hành không guardrail:** cả 3 app có 1 bản lớn đổi luồng mà không A/B/holdout; 1 bản gây regression rõ (JLPT T8), 2 bản còn lại không kết luận được thiệt hại vì thiếu nhóm đối chứng. Mỗi release lớn đều làm hỏng event (HSK v2.3.45, v2.3.47; TOPIK Tài liệu, widget, Đấu trường TV).

---

## Phần B — Thị trường (top 10 đối thủ theo category)

**Cách chọn top 10:** xếp theo doanh thu store T1–T9/2026 (Sensor Tower, iOS + Google Play, mọi quốc gia), loại app không phải học ngôn ngữ (Simeji, ランチャ, Langmate, Studycat, MochiVocab) và app eUp (Migii, HeyJapan, HeyKorea, HeyChina, Mazii). Teuida và YuSpeak là app đa ngôn ngữ nên xuất hiện ở cả JP và KR với cùng số liệu (Sensor Tower gộp theo unified app).

### B1. Quy mô category và vị trí Migii

| Category | DL 9T/25 → 9T/26 | YoY DL | RV 9T/25 → 9T/26 | YoY RV | Migii: share RV | Migii: share DL | Migii store RV YoY |
|---|---|---|---|---|---|---|---|
| Learn Japanese | 9,87M → 9,58M | −2,9% | $7,03M → $6,57M | −6,5% | JLPT 4,5% → **4,3%** (#6 app học) | 5,9% → **6,6%** | −10,2% |
| Learn Korean | 7,82M → 5,96M | −23,8% | $3,85M → $3,44M | −10,7% | TOPIK 1,0% → **0,9%** | 1,8% → **2,1%** | −16,3% |
| Learn Chinese | 7,92M → 8,64M | +9,1% | $6,10M → $7,40M | +21,3% | HSK 0,3% → **0,2%** | 2,4% → **2,4%** | −31,5% |

**Nhận xét:**
- Migii giữ hoặc tăng share **download** ở cả 3 category (JLPT DL +9% khi category −3%; TOPIK DL −12% khi category −24%), nhưng share **doanh thu store** giảm.
- Doanh thu store Sensor Tower của Migii giảm trong khi Power BI tăng (+17,5% / +10,5% / −0,4%) → tăng trưởng Migii nằm ở kênh ngoài store (chuyển khoản JLPT 23% → 31%, mã code ~20%, web). So share với đối thủ trên Sensor Tower luôn **đánh giá thấp Migii**.
- Category là nhóm app tự chọn trên Sensor Tower, phần lớn là app học tổng quát, không phải "thị trường luyện thi". Share của Migii trong ngách luyện thi cao hơn nhiều (vd. JLPT share doanh thu JP 39,8% theo [[2026-10-07-migii-jlpt-thi-phan-9T-2026]]).

<a id="b2"></a>
### B2. Learn Japanese — top 10

| # | App | RV 9T/26 | YoY RV | Share RV | DL 9T/26 | YoY DL | RPD | Thị trường chính |
|---|---|---|---|---|---|---|---|---|
| 1 | Bunpo | $1.182K | **+53,6%** | 18,0% | 1.868K | **+320,1%** | 0,63 | US 32%, DE 6%, JP 5% |
| 2 | Teuida (đa ngôn ngữ) | $1.162K | +11,4% | 17,7% | 1.083K | −4,5% | 1,07 | US 56% |
| 3 | Readle (đa ngôn ngữ) | $888K | −16,6% | 13,5% | 389K | −21,0% | 2,28 | TW 28%, DE 13% |
| 4 | renshuu | $352K | +5,7% | 5,3% | 378K | +24,5% | 0,93 | US 54% |
| 5 | Todaii Japanese | $290K | −23,7% | 4,4% | 347K | −9,3% | 0,83 | TW 20%, JP 16%, KR 9% |
| 6 | Satori Reader | $238K | −11,4% | 3,6% | 1K | −69,1% | — | US 50% |
| 7 | MOJi辞書 | $215K | **−60,0%** | 3,3% | 157K | −42,2% | 1,37 | CN 47%, JP 26%, TW 19% |
| 8 | MOJiTest | $188K | −24,8% | 2,9% | 90K | −42,1% | 2,07 | CN 80% |
| 9 | Wagotabi | $148K | +12,5% | 2,3% | 58K | +0,4% | 2,55 | FR 21%, US 15% |
| 10 | Shinobi | $141K | **+256,2%** | 2,1% | 207K | **+165,4%** | 0,68 | JP 16%, FR 9% |
| — | **Migii JLPT** | $285K | −10,2% | 4,3% | 629K | +9,0% | 0,45 | JP 23%, TW 19%, HK 6% |

**Update thắng — Learn Japanese:**

| App | Update (ngày) | Tác động vào chỉ số | Bằng chứng (share trong category) |
|---|---|---|---|
| **Bunpo** 🟢 | Theo 3 giai đoạn (timeline Sensor Tower đầy đủ):<br>**(1) 2025 — vòng lặp thói quen:** streak (13/1), bài voice call JLPT N5 (2/2), Home mới + League & XP (5/2025), Monthly Challenge (7/2025), Checkpoint, Streak Guard, smart notification (8–9/2025).<br>**(2) 10/2025–1/2026 — bước nhảy:** khóa tiếng Hàn trung cao cấp + sửa SRS (1/10); đồng bộ tiến độ đa nền tảng + **tăng giá Plus Yearly $29,99 → $33,99, Lifetime $39,99 → $44,99** (7–20/11); **giao diện ES/FR/ID/DE** (22/12); **bài học video call, roleplay AI audio-first** + In-App Event "Video call" (31/12).<br>**(3) 3–4/2026 — giữ đà:** tăng giá Yearly lên **$39,99** (6/3); voice call AI thời gian thực, nhận XP từ video call, widget (4/2026). Đổi tên "Learn Japanese" → "Language Learning" (17/6) | **Download** (chính), doanh thu | (1) Share đi ngang: RV 9,5–12%, DL 3,3–5,5%; lift sau từng update chỉ −14…+12%.<br>(2) Sau 10/2025: RV +13%, DL +44%; sau 11/2025: RV +37%, DL +209%; sau 12/2025: RV +49%, DL +253% (đều bền). DL share 4,9% (T11/25) → 17,1% (T1/26).<br>(3) Sau 4/2026: RV +37%, DL +47% (bền) → RV share 21,8% (T7/26). Đổi tên 6/2026: không lift (+8%/+3%, không bền).<br>Tăng giá 2 lần (Yearly +33%) mà share doanh thu vẫn tăng. DE doanh thu ×2,1, JP ×1,8; RPD 1,73 → 0,63. Nhiễu: Bunpo đồng thời chạy Google/Meta quảng bá video call, KOC Indonesia |
| **Shinobi** 🟢 | Đổi tên "Read & Learn Japanese" + subtitle "Japanese Story Reader" (8/2025); bài tập mới + gói Lifetime $149,99 (9/2025); Daily & Weekly Quest + IAP khôi phục streak (2/2026); onboarding mới (4/2026); tăng giá Lifetime lên $249,99 | **Download (ASO), doanh thu (gói Lifetime)** | Sau đổi tên: RV share +135%, DL +78% (bền); sau Lifetime: RV +136%; sau onboarding mới: RV +60%, DL +102%. Cả năm RV +256%, DL +165% |
| **Wagotabi** 🟢 | Màn chơi mới (Hinase, lâu đài Okayama), Vocabulary Focus Test, bản địa hoá tiếng Hàn, subtitle "Immersive Japanese Learning" (6–7/2025) | **Doanh thu** (game trả phí) | RV share +78% (T6) → +133% (T7), DL +31…+67%, bền đến T8; doanh thu FR ×2 |
| **Teuida** 🟢 | Quick Review (4–5/2025); **widget + Streak plant widget + nhận diện giọng nói mới** (7/2025); A/B giá gói 12 tháng $59,99 → $89,99 (4/2026) | **Retention + doanh thu** | Sau widget/streak: RV share +45%, DL +38% (bền); sau tăng giá 12 tháng: RV +9…+11%, DL +34…+49%. Retention đi lên duy nhất trong nhóm: D7 7,3% → 9,1%, D30 2,0% → 2,4% |
| **Todaii** 🟡 | Tính năng đọc theo JLPT + đổi tên "Learn Japanese N5-N1" (3–4/2025) | Doanh thu, DL | RV +20…+25%, DL +14…+38% — nhưng không bền (R− sau 3 tháng) |
| **MOJiTest** 🟡 | Gói 高考 $9,99 (14/3/2025); chế độ phòng thi có đánh dấu highlight (26/8/2025); sách từ 绿宝书 hợp tác chính thức + tăng giá $4,99 → $7,99 (19/9/2025); **đổi tên app 2 lần (A/B ASO): 27/3 và 11/4/2026** | Doanh thu | Gói 高考: RV +19%, DL +17%; phòng thi highlight: RV +15%; 绿宝书: RV +16%, DL +15%. **Sau đổi tên 27/3/2026: RV share +114%** (T3/26 4,4% so với 1,3–1,9% của T1–T2), nhưng DL share sau đó −42%. Cả năm vẫn RV −25%, DL −42% (tệp CN giảm). 37 cặp đổi giá IAP đảo chiều (A/B giá liên tục) |

**Update không thắng — Learn Japanese:**

| App | Update | Kết quả |
|---|---|---|
| **Todaii** 🔴 | **Chatbot AI "Tomo"** (6/2025), gói AI Pro (8/2025), gói **Tomo Plus** (3/2026), Tomo v2 (5/2026) | RV share −13…−17% sau mỗi đợt; RV 9T −23,7%; D30 2,1% → 1,9% |
| **MOJi辞書** 🔴 | Tính năng cộng đồng: shadowing, check-in, MOJi Circle, game ghép từ, word shadowing (Q2–Q4/2025) | RV share −52…−63% (T10–T12/2025); doanh thu CN $354K → $100K. Engagement tăng (D1 28% → 35%, D7 11% → 14%) nhưng D30 giảm 6,6% → 4,2% và không ra tiền |
| **MOJiTest** 🔴 / ⚪ | JLPT mock exam + nút học lại sách từ (14/11/2025); đề mô phỏng mới (15/6/2026); Trung tâm trang trí — khung avatar, huy hiệu (2/7/2026) | Sau mock exam: RV share −57%, DL −25…−48% (T12/25–T1/26) — trùng giai đoạn sau kỳ JLPT tháng 12 nên không tách được mùa vụ; đề mô phỏng 6/2026: RV −24%; trang trí: DL −71% |
| Readle, Satori Reader 🔴 | Gần như không có tính năng mới trong 21 tháng | RV −17%, −11% |

<a id="b3"></a>
### B3. Learn Korean — top 10

| # | App | RV 9T/26 | YoY RV | Share RV | DL 9T/26 | YoY DL | RPD | Thị trường chính |
|---|---|---|---|---|---|---|---|---|
| 1 | LingoDeer (đa ngôn ngữ) | $1.656K | −7,6% | **48,2%** | 1.311K | −6,9% | 1,26 | US 42% |
| 2 | Teuida (đa ngôn ngữ) | $1.162K | +11,4% | 33,8% | 1.083K | −4,5% | 1,07 | US 56% |
| 3 | Learn Korean & Study Hangul (Drops) | $149K | **−53,4%** | 4,3% | 378K | −44,6% | 0,40 | DE, GB, FR |
| 4 | Korean Reading: TTMIK Stories | $144K | −3,5% | 4,2% | 5K | −27,5% | — | US, GB, DE |
| 5 | YuSpeak | $72K | −38,7% | 2,1% | 68K | −18,5% | 1,07 | KR 42%, JP 13% |
| 6 | Lingory | $32K | −8,5% | 0,9% | 4K | −56,4% | 8,38 | US 15% |
| 7 | EPS-TOPIK (Thái) | $18K | **+84,4%** | 0,5% | 14K | +64,8% | 1,26 | TH 96% |
| 8 | Eggbun | $16K | **−82,1%** | 0,5% | 25K | −77,3% | 0,64 | DE, JP |
| 9 | Topik Test | $13K | −23,6% | 0,4% | 8K | −45,1% | 1,59 | VN 74% |
| 10 | Learn Korean – 11,000 Words | $13K | −29,9% | 0,4% | 124K | −68,2% | 0,10 | DE 14% |
| — | **Migii TOPIK** | $31K | −16,3% | 0,9% | 125K | −12,0% | 0,25 | TW 24%, VN 23%, KR 23% |

**Update thắng — Learn Korean:**

| App | Update (ngày) | Tác động vào chỉ số | Bằng chứng |
|---|---|---|---|
| **EPS-TOPIK (Thái)** 🟢 | Đổi game, nút "Học tiếng Hàn" (1–4/2026); **thêm UBT test** (20/5/2026); **v5.0: thiết kế lại, luồng mua mới, gỡ quảng cáo toàn bộ**, khóa học của giáo viên, tặng video đặc biệt khi mua Pro Exam (6/2026); "Check điểm cần cải thiện" — radar 5 kỹ năng, E-book, khóa cơ bản miễn phí (7/2026) | **Doanh thu, download** | Doanh thu tháng: T4 $245 → T5 $495 → T6 $2.158 → T7 $6.354 → T8 $6.945 (×14 so với T5, tháng ra UBT); DL ×5–10. RV 9T +84%. **Chiều ngược lại năm 2025:** thêm quảng cáo interstitial (1–8/2025) + giao diện 3.0 (9/2025) → RV share −72…−92% (Q4/2025) |
| **TTMIK Stories** 🟡 | Đổi mới Vocab Quiz + gói subscription tháng/năm (3–4/2025); **Monthly Challenge** — mission, badge, full streak (11/2025); Starter Mission cho người mới (6/2026) | Doanh thu (habit), download | Sau Monthly Challenge: RV share +12…+17%, đỉnh T12/25–T2/26 ($24,6K → $27,7K/tháng); Starter Mission: DL share +211% nhưng RV −21%. Cả năm RV −3,5% |
| **Lingory** 🟡 | **AI speaking + AI pronunciation feedback** (2–4/2025), dịch vụ luyện phát âm nhanh (7/2025) | Doanh thu | RV share +111% (T3/25), +59% (T4), +39% (T7). Không giữ được sang 2026 (RV 9T −8,5%) |
| **Teuida** 🟢 | (như phần JP) widget + streak + voice recognition (7/2025) | Doanh thu, retention | RV share Learn Korean 20,4% (T5/25) → 37,2% (T9/26) |
| LingoDeer ⚪ | Không có timeline (Sensor Tower và App Store đều không lấy được) | — | Share RV tăng 34,6% (T1/26) → 55,4% (T9/26), chưa giải thích được |

**Update không thắng — Learn Korean:**

| App | Update | Kết quả |
|---|---|---|
| **Eggbun** 🔴 | Gỡ toàn bộ IAP để ra mắt "Lanny World" (3/2026) | RV share −63%, RV 9T −82% |
| **Learn Korean & Study Hangul (Drops)** 🔴 | Không có tính năng mới, chỉ A/B giá liên tục (52 cặp đổi giá đảo chiều) | RV share 8% → 1,1% (T9/26), RV −53% |
| **YuSpeak** 🔴 | Ngừng ra tính năng sau 12/2025 | RV share −30…−41% từ T4/2026 |
| **Topik Test** 🔴 | Không cập nhật (đúng như theo dõi của marketing) | RV −24%, DL −45%; vẫn giữ VN 74% doanh thu của app |
| Learn Korean – 11,000 Words 🔴 | Streak flow mới (5/2026) | Không cải thiện (RV share −12%) |

### B4. Learn Chinese — top 10

| # | App | RV 9T/26 | YoY RV | Share RV | DL 9T/26 | YoY DL | RPD | Thị trường chính |
|---|---|---|---|---|---|---|---|---|
| 1 | HelloChinese | $2.924K | **+35,0%** | **39,5%** | 1.918K | +18,3% | 1,52 | US 30%, VN 8%, JP 8% |
| 2 | SuperChinese | $2.541K | **+48,3%** | 34,3% | 2.247K | **+54,1%** | 1,13 | **VN 21%**, JP 16%, US 14% |
| 3 | Du Chinese | $508K | −21,5% | 6,9% | 101K | +7,5% | 5,03 | US 30% |
| 4 | Pleco | $269K | −12,0% | 3,6% | 1.163K | +8,2% | 0,23 | US 34% |
| 5 | HSK SuperTest | $237K | −22,8% | 3,2% | 160K | −21,7% | 1,48 | JP 11%, TH 9%, VN 9% |
| 6 | Hanzii ⚠️ | $196K | −4,0% | 2,6% | 1.154K | +7,2% | 0,17 | VN 60%, TH 18% |
| 7 | ChineseSkill | $158K | −37,5% | 2,1% | 191K | −42,6% | 0,82 | GB, VN, JP |
| 8 | Chinesimple HSK5 | $149K | +12,9% | 2,0% | 399K | −33,9% | 0,37 | DE, MX, ES |
| 9 | Laoshi | $127K | **+234,3%** | 1,7% | 122K | **+215,2%** | 1,04 | KZ, VN, MX |
| 10 | Chineasy | $108K | −41,0% | 1,5% | 14K | −40,6% | 7,66 | GB, DE |
| (11) | Speak Chinese | $72K | +532% | 1,0% | 135K | +182% | 0,53 | — |
| — | **Migii HSK** | $14K | −31,5% | 0,2% | 205K | +9,0% | 0,07 | VN 51%, JP 9% |

⚠️ Hanzii (publisher "Mobile Learning", cùng publisher với Todaii) giới thiệu HeyChina là "sister app" trong release note 5.1.8 (10/7/2026) → **cần xác nhận Hanzii có cùng hệ eUp không**; nếu có thì loại khỏi danh sách đối thủ.

**Lưu ý dữ liệu:** Sensor Tower không có timeline update cho bất kỳ app nào trong top 10 Learn Chinese; timeline dưới đây lấy từ App Store (iOS, tối đa 25 bản gần nhất) nên với app ra bản dày (HelloChinese, SuperChinese) chỉ phủ từ 3/2026 hoặc 1/2026.

**Update thắng — Learn Chinese:**

| App | Update (ngày) | Tác động vào chỉ số | Bằng chứng |
|---|---|---|---|
| **SuperChinese** 🟢 | **6.0.0 (8/1/2026): bộ sưu tập Culture Card + hệ thống nhiệm vụ mới "3 nhiệm vụ cá nhân hoá mỗi ngày"**; offline + AI lesson tiếng phồn thể (4/2026); đổi thẻ trùng lấy Stardust (6/2026); bài học ngắn 3–8 phút (7/2026); Review Center — ôn 3 phút/ngày, ôn lỗi sai (9/2026) | **Doanh thu, download, giữ share** | RV share 19,9% (T10/25) → 40,3% (T1/26), giữ 33–35% suốt 2026; DL share 16% → 32% (T1/26). **Doanh thu VN $280K → $534K (×1,9), ID ×2**. Bước nhảy bắt đầu từ T11/2025 (trước bản 6.0) → một phần do UA/marketing |
| **HelloChinese** 🟢 | **Streak system + Achievements** (22/4/2026); **Main Course 2.0 mở rộng lên trung cao cấp — 430+ ngữ pháp, 2.500+ từ** (19–28/8/2026) | Doanh thu, download | RV share 41,5% ổn định sau streak; sau Main Course 2.0: RV share 43,3% → 45,1% (T9/26 — cao nhất 21 tháng), DL share 21,8% → 24,9%. Bước nhảy lớn T2/2026 (RV share 22% → 40%) chưa xác định được nguyên nhân (thiếu timeline trước 3/2026) |
| **Hanzii** 🟢 | HSK 3.0 + **bài test thích ứng theo trình độ** (14/8/2026), game Flying Daggers luyện chữ (23/8), thảo luận dưới từng câu thi thử (28/8), hỗ trợ phồn thể + giọng Đài Loan (7/9), streak widget (9/2026) | Download | DL share 14,3% (T7) → 17,6% (T8) → 17,0% (T9); RV share 2,2% (T5) → 3,3% (T9). TH: DL ×2,4, RV ×4 |
| **Chinesimple HSK5** 🟡 | FAQ, tra 214 bộ thủ, flashcard HSK1 v2.0, video bài học, phân tích phát âm trong Speaking Game (9–10/2025) | Doanh thu | RV share +55…+66% (T8–T10/2025). Không bền: 2026 giảm |
| **Laoshi** 🟡 | Release note chủ yếu sửa lỗi; nội dung ngữ pháp + bản địa hoá (1–3/2026); chấm phát âm từng chữ theo âm và thanh điệu (6/9/2026) | Doanh thu, download | Tăng đều: RV share 0,3% → 2,3%, DL +215%; nhảy mạnh T12/25–T3/26 (KZ, RU, VN, MX). Không gán được cho update cụ thể |

**Update không thắng — Learn Chinese:**

| App | Update | Kết quả |
|---|---|---|
| **Chinesimple HSK5** 🔴 | HSK1 Guided Course (3/2026), **bộ từ HSK 3.0 (2026)** cho HSK1–6 (5/2026, 9/2026) | RV share −30…−47% (T2–T5/2026), −40% (T8) |
| **Pleco** 🔴 | Bộ từ HSK 3.0 (2026) (11/5/2026) | Không lift; RV share 3,7% → 2,7% |
| **ChineseSkill** 🔴 | Khóa tiếng Hoa Đài Loan (4/2026), khóa tiếng Quảng Đông (6/2026) | RV share −53% (T4), RV 9T −37,5% |
| **SuperTest** 🔴 | Tính năng cuối là "AI teacher lập kế hoạch thi" (2/2025); sau đó 15 bản chỉ sửa lỗi | RV share 5,5% → 2,4%; RV −22,8%, DL −21,7% |
| Du Chinese 🔴 | Mục tiêu đọc hằng tuần, nhắc đọc, hub từ khóa (12/2025–6/2026) | RV share 12% → 6%; RV −21,5% |
| Chineasy 🔴 | Không có tính năng mới | RV −41% |

### B5. Retention đối thủ (Sensor Tower, TB các nước, theo cohort)

| App | D1 H1/25 → 2026 | D7 H1/25 → 2026 | D30 H1/25 → 2026 | Đọc |
|---|---|---|---|---|
| Teuida | 25,2% → 27,0% | 7,3% → **9,1%** | 2,0% → **2,4%** | Duy nhất tăng đều cả 3 mốc — trùng streak widget, Quick Review |
| renshuu | 27,8% → 26,8% | 7,2% → 8,1% | 2,3% → 2,7% | D7/D30 tăng nhờ cộng đồng, study group |
| MOJisho | 28,1% → 35,0% | 11,2% → 14,0% | 6,6% → 4,2% | Engagement ngắn hạn tăng, giữ dài hạn giảm |
| Todaii | 21,9% → 21,9% | 6,7% → 6,4% | 2,1% → 1,9% | AI chat không cải thiện retention |
| Lingory | 32,2% → 34,7% | 5,9% → 7,6% | 2,1% → 1,7% | — |
| Drops (Learn Japanese) | 24,6% → 24,4% | 7,2% → 6,9% | 2,2% → 2,0% | Đi xuống |
| Eggbun | 26,1% → 25,8% | 4,6% → 4,6% | 1,6% → 1,5% | — |
| **Migii JLPT (nội bộ, khác nguồn)** | D1 18,1–22,6% | D7 4,4–6,8% | D30 1,3–2,7% | Thấp hơn nhóm đối thủ ở D1 và D7 |

Sensor Tower không có retention của Migii và của top 10 Learn Chinese; số Migii là số nội bộ (định nghĩa khác) nên chỉ so được về độ lớn. Kể cả vậy, D1 của Migii JLPT (~19,5% ngoài mùa thi) thấp hơn hầu hết app học tổng quát (24–35%).

<a id="b6"></a>
### B6. Pattern update thắng của thị trường → chỉ số tác động

| Pattern | Ví dụ thắng | Chỉ số chính | Ví dụ không thắng (cùng loại) | Điều kiện để thắng |
|---|---|---|---|---|
| **1. Luyện nói AI dạng bài học** | Bunpo video call/roleplay + voice call AI (DL share 4,9% → 17–24%, RV share 12% → 22%), Lingory AI speaking (RV share +111%) | Download, doanh thu | Todaii chatbot Tomo / Tomo Plus (RV −24%) | AI là **một dạng bài trong lộ trình**, có chấm/feedback; không phải chatbot tách riêng |
| **2. Mô phỏng đúng format kỳ thi, đúng mùa** | EPS-TOPIK thêm UBT test (doanh thu ×14 trong 3 tháng), Hanzii HSK 3.0 test thích ứng, MOJiTest phòng thi có highlight (RV +15%) | Doanh thu mùa thi, download | Pleco/Chinesimple chỉ cập nhật bộ từ HSK 3.0; MOJiTest JLPT mock 11/2025 và đề mô phỏng 6/2026 không lift (đề lẻ trong app đã nhiều đề) | Phải là **trải nghiệm làm bài thi** (format, chấm điểm, độ khó thích ứng), không chỉ là danh sách từ |
| **3. Vòng lặp thói quen** | Teuida streak widget (RV share +45%, D7 +1,8pp), TTMIK Monthly Challenge (RV +12…+17%), HelloChinese streak, SuperChinese 3 nhiệm vụ/ngày, Shinobi daily/weekly quest | Retention, doanh thu lặp lại | Learn Korean 11,000 Words streak flow (không lift); Bunpo streak/League/Monthly Challenge 2025 (share đi ngang cả năm) | Gắn với nội dung học thật + phần thưởng; là **nền giữ chân**, không phải động cơ tăng trưởng — cần đi kèm một giá trị mới (AI speaking, nội dung) |
| **4. ASO + bản địa hoá** | Shinobi đổi tên (RV share +135%), Bunpo 4 ngôn ngữ giao diện, Wagotabi tiếng Hàn, Todaii "N5-N1", EPS-TOPIK tên tiếng Thái, MOJiTest A/B tên app 3–4/2026 (RV share +114%) | Download, doanh thu | MOJiTest sau đổi tên: DL share −42%; Bunpo đổi tên "Language Learning" (6/2026) không lift | Tên/subtitle theo intent tìm kiếm (luyện thi, cấp độ); đo cả DL lẫn RV vì có thể đổi chất lượng tệp |
| **5. Cấu trúc gói & luồng mua** | Shinobi Lifetime $149 → $249, Teuida 12 tháng $59,99 → $89,99 (RV +9…+11%), Bunpo tăng Yearly $29,99 → $39,99 (+33%) và Lifetime $39,99 → $44,99 trong khi share doanh thu vẫn tăng, EPS-TOPIK luồng mua mới + bỏ quảng cáo | Doanh thu, RPD | Eggbun gỡ IAP (−82%), EPS-TOPIK thêm interstitial ads 2025 (−72…−92%) | Thêm gói giá cao/trọn đời; không đẩy quảng cáo vào luồng làm bài |
| **6. Khóa học chiều sâu** | HelloChinese Main Course 2.0 lên trung cao cấp (RV share đỉnh 45,1%) | Doanh thu | ChineseSkill thêm khóa tiếng Hoa Đài Loan/Quảng Đông (−53%), Teuida thêm tiếng Pháp | Đào sâu **cùng hành trình** của user hiện tại thắng; mở rộng ngang sang biến thể ngôn ngữ thì không |
| **Không ra tính năng** | — | — | SuperTest, Readle, Satori, Chineasy, YuSpeak, Drops, Topik Test: −10…−80% | Ngừng ra giá trị mới = mất share kể cả khi đang dẫn đầu ngách |

---

<a id="phan-c"></a>
## Phần C — Đối chiếu Migii với thị trường và khuyến nghị 2027

### C1. Migii đang ở đâu so với các pattern thắng

| Pattern thắng của thị trường | Migii 2026 | Khoảng cách | Đề xuất 2027 | Chỉ số đích |
|---|---|---|---|---|
| 2. Mô phỏng thi, đúng mùa | 🟢 Đề dự đoán + combo là update thắng lớn nhất cả 3 app | Đơn Đề dự đoán TOPIK giảm theo kỳ (165 → ~81 → 98; kỳ 108 mở bán muộn); HSK Prediction kéo ARPPU xuống; đề Full TOPIK II chỉ 14,4% làm xong | Chuẩn hoá lịch mở bán + checklist trước mỗi kỳ; Đề dự đoán bán kèm gia hạn/gói (HSK: dừng bán lẻ); Đề Full TOPIK II có lưu tiến độ, làm theo phần | CR & doanh thu tháng thi; ARPPU; completion đề |
| 5. Cấu trúc gói & luồng mua | 🟢 JLPT tăng giá, màn thanh toán v3, combo; TOPIK Premium+ | Bỏ thanh toán giữa chừng JLPT 68–71%; TOPIK TW lỗi thanh toán 95,7%; HSK 80,6% doanh thu từ gói vĩnh viễn; renewal TOPIK 5,9%; KR bị JLPT Plus (mua 1 lần) chiếm 33,8% | Sửa lỗi thanh toán theo market trước khi tăng UA; renewal engine theo lịch thi; thử 12M vs vĩnh viễn vs Starter; gói theo kỳ/mua 1 lần ở KR | CR, ARPPU, renewal, % bỏ thanh toán |
| First-win ngày 0 (TTMIK Starter Mission, Shinobi onboarding mới) | 🟡 JLPT D0 action +5,4pp nhưng D1 không tăng; TOPIK 25,5% / HSK 10–14% user mới hoàn thành bài D0 | Popup Premium đến trước bài đầu (35–43% user mới); 15,3% user mới TOPIK không chọn level | Onboarding v2: chọn level/test 3 câu + ngày thi → 1 bài ngắn đúng level → rồi mới popup | % hoàn thành bài D0, D1 |
| 3. Vòng lặp thói quen | 🔴 Chưa có streak/daily mission/SRS trên JLPT, HSK; TOPIK có Wrong drill nhưng chưa có streak | Lớn nhất — mọi đối thủ đang thắng đều có. Nhưng Bunpo cho thấy habit loop đơn thuần không tạo tăng trưởng → phải đi cùng giá trị học mới (ôn lỗi sai, AI chấm) | **P0 H1/2027:** streak + "hôm nay ôn gì" (3 nhiệm vụ) + ôn lỗi sai SRS, gắn nhắc học (bật lại `daily_reminder_*` của JLPT) | D1, D7, DAU/MAU (Trục 0) |
| 1. AI luyện nói/viết dạng bài | 🟡 TOPIK AI chấm Viết (thắng ở bán gói, yếu ở dùng: 1,9% user TOPIK II nộp bài Viết), HSK AI chấm nói HSKK (thua, CSAT 57,9%; AI chấm viết 190 → 78 user/tháng), JLPT Migii Sensei (launch 05/10) | Rủi ro Migii Sensei đi theo đường Todaii Tomo nếu là chatbot riêng. HSK 3.0 bắt buộc Nói từ cấp 3, Viết từ cấp 2 (thi chính thức từ 13/12/2026) → Nói/Viết thành phần lõi của đề | Đặt AI trong luồng làm bài: giải thích lỗi sai ngay câu sai, Viết dẫn từng câu (TOPIK 51–54), chấm Nói/Viết theo rubric đề thi (HSK 3.0); đo % user dùng AI trong phiên làm bài | Tỷ lệ dùng AI, đơn AI, ARPPU |
| 4. ASO + bản địa hoá | 🟡 TOPIK mất ranking "topik" VN; JLPT KR store −21%, user mới KR −55%; TOPIK KR 131 review vs 1.400 của đối thủ | KR, TW, VN | ASO tiếng Hàn/tiếng Trung phồn thể theo intent luyện thi; chương trình xin review | DL, share DL ở KR/TW |
| 6. Chiều sâu cùng hành trình | 🟡 Lộ trình, TV nâng cao (lift bền theo level), Đề HSK 3.0 bị Home mới đẩy xuống (HSK); Lộ trình TOPIK 20,2% MAU xem nhưng 3,4% submit | Entry point bị giấu sau redesign; bước làm bài quá dài | Giữ entry các tính năng ôn thi trên Home cho user level cao (A/B theo level); rút ngắn milestone Lộ trình, gắn vào nhiệm vụ ngày | Reach, submit Lộ trình, CR |
| Guardrail phát hành & đo lường | 🔴 3 release lớn không A/B (1 regression rõ, 2 không kết luận được); nhiều định nghĩa cho cùng chỉ số | — | Holdout 10% + KPI guardrail cho mọi release đổi luồng; một định nghĩa DAU/MAU/D1/D30 toàn dòng (bỏ event `EPS`); đơn hàng server-side join userId vào BQ | Completion, reach, CR không giảm; số liệu thống nhất |

### C2. Riêng từng sản phẩm

**Migii JLPT** — đối thủ trực tiếp ở ngách luyện thi (MOJiTest, Todaii) đều giảm doanh thu 2026; app thắng là app học tổng quát có AI speaking + habit (Bunpo, Teuida) và app nội dung có ASO tốt (Shinobi). Ưu tiên: (1) sửa completion Thi thử sau bản T8 và xác nhận `daily_reminder_*` tắt hay mất tracking; (2) habit loop tối thiểu; (3) Migii Sensei trong luồng làm bài; (4) giảm bỏ thanh toán giữa chừng (68–71%); (5) KR: gói mua 1 lần/theo kỳ để đối trọng JLPT Plus.

**Migii TOPIK** — category Learn Korean thu hẹp (DL −24%) nhưng TOPIK vẫn tăng share DL. Bài học rõ nhất từ thị trường là **EPS-TOPIK (Thái)**: thêm UBT test + bỏ quảng cáo + luồng mua mới → doanh thu ×14 trong 3 tháng (T5 → T8), đúng phân khúc EPS mà Migii đã tách gói (T4, ~30 đơn/tháng) và đúng thị trường TH mà Migii TOPIK đã rút (T7 Me/Re 103%, dừng từ W33). → Làm mô phỏng UBT đúng format trước, vào TH sau (TH thực chất là thị trường EPS: 55,9% user mới chọn EPS). Topik Test (đối thủ chính VN) không cập nhật và đang giảm → cơ hội lấy lại VN bằng ASO + creative.
Ba việc bên trong sản phẩm, xếp theo tác động doanh thu: (1) **renewal engine** trước 01/2027 cho làn sóng 2.822 kỳ premium hết hạn, kèm luồng gia hạn EPS (kỳ 6M đầu tiên hết hạn 16/10/2026); (2) **kỹ năng đầu ra TOPIK II** — tệp ~50% người mua: Viết dẫn từng câu 51–54 + AI chấm theo câu, Đề Full TOPIK II lưu tiến độ/làm theo phần; (3) **habit loop dựng trên Wrong drill + Sổ tay + SRS Từ vựng** (PRD Phase 3 đã có). Thị trường: sửa lỗi thanh toán TW trước khi tăng ngân sách TW.

**Migii HSK** — category Learn Chinese là category duy nhất tăng (RV +21%), nhưng tăng trưởng tập trung vào 2 app khóa học đầy đủ + vòng lặp hằng ngày (HelloChinese, SuperChinese). **SuperChinese doanh thu VN tăng ×1,9** — đúng thị trường chiếm 87,6% doanh thu Migii HSK. App chỉ đẩy HSK 3.0 (Chinesimple, Pleco) hoặc đứng yên (SuperTest) đều giảm share. → HSK 3.0 là điều kiện cần, không đủ; bước tiếp theo phải là lộ trình học + vòng lặp hằng ngày (đúng hướng Trục 1 "Học + Luyện" của chiến lược), kèm bài test thích ứng/mô phỏng 3.0 như Hanzii.
Cần đọc cùng **cơ cấu tệp HSK:** Beginner + HSK1 chiếm ~70% user free nhưng CR chỉ 0,10–0,13%; HSK3–6 chiếm 57,8% Premium và mua để ôn thi (Đề + Luyện tập = 53% lý do mua). Vì vậy 2027 phải chạy song song hai hướng: (a) **dòng tiền** — bảo vệ entry ôn thi cho HSK2+, AI chấm Nói/Viết theo rubric HSK 3.0 (Nói bắt buộc từ cấp 3, Viết từ cấp 2); (b) **LTV dài hạn** — lộ trình/tool + first-win cho Beginner–HSK1. Nếu chỉ làm (b), DAU/MAU có thể lên nhưng doanh thu 2027 không theo kịp; nếu chỉ làm (a), không qua được Gate retention. Tỷ lệ nguồn lực giữa hai hướng cần BO chốt.

### C3. ⚠️ Đối chiếu chiến lược — các điểm lệch cần BO quyết

| Mục tiêu chiến lược | Thực tế 9T/2026 | Cảnh báo |
|---|---|---|
| Trục 0 — Retention Bundle ship Q2/2026 (P0, "không có exception") | Chưa ship trên JLPT, HSK; TOPIK có Wrong drill, chưa có streak | 🔴 Lệch chiến lược. Dữ liệu thị trường ủng hộ mạnh việc làm ngay |
| Trục 0 target cuối Q3: D1 ≥ 22%, D30 Android ≥ 2,5%, DAU/MAU ≥ 9% | D1 ~19,5%, DAU/MAU 5,8–6,9% ở cả 3 app | 🔴 Không đạt; DAU/MAU NSM ≥ 10% còn xa |
| KR1: Revenue ≥ $1,5M (2026) | 9T: 18.685M VND; ước cả năm ~$1,0–1,1M | 🔴 Off-track ~30% |
| Gate 1 (Q4/2026): HSK Học+Luyện live, D30 ≥ 2,5% | HSK D30 1,19–1,54%; Học+Luyện chưa live | 🔴 Không đạt → theo chiến lược: không rollout Học+Luyện sang TOPIK/JLPT, fix HSK trước |
| KR4: Dominance TW (doanh thu x2) | JLPT TW +60,9%, TOPIK TW ×7 nhưng giảm dần sau viral; user mới JLPT TW −26% (T3 → T9) | 🟡 Chưa đạt x2 |
| KR5: GTM KR | JLPT KR store −21%, user mới −55%; TOPIK KR giảm ~50% sau giảm giá T6 | 🔴 |

Khuyến nghị trong báo cáo này **không xung đột** với chiến lược — chủ yếu là đẩy nhanh phần chiến lược đã duyệt nhưng chưa làm (Trục 0). Điểm cần BO chốt:
1. **Gate 1 HSK:** có chấp nhận dời mốc D30 sang Gate 1b (Q2/2027: D30 ≥ 2,0%, DAU/MAU ≥ 7%, Me/Re ≤ 30%) như PM HSK đề xuất, thay vì kill hay giữ nguyên? Gate 1 đo bằng D30 nào (internal/GA4/BQ, Android hay toàn bộ)?
2. **Định nghĩa "Học+Luyện live" cho HSK:** lộ trình bài bản (STRATEGY; thị trường ủng hộ — HelloChinese, SuperChinese) hay tool-first (SRS, phát âm, AI Nói/Viết) như kế hoạch Q4 của PM (persona: user dùng app bổ trợ trung tâm). Hai bên có bằng chứng khác nhau; HelloChinese/SuperChinese phục vụ người học tổng quát, khác tệp ôn thi của Migii.
3. **Habit loop cho TOPIK không chờ HSK:** đây là Trục 0 (P0 cho mọi app từ Q2/2026), không phải Học+Luyện, nên không vi phạm Gate 1a. PM TOPIK đề xuất thêm Gate T (Q3/2027) để TOPIK có thể pilot "Học" độc lập nếu HSK fail ⚠️.
4. **Thay các mục tiêu đặt trên baseline sai** (HSK: D7 35%, DAU/MAU 25%, CR 6–8%; TOPIK: D30 3,0% cuối 2026, TOS 18 phút chưa có định nghĩa) bằng hệ chỉ số có baseline thật, và **chốt NSM lagging "exam-readiness"** — North Star chính thức nhưng chưa từng được định nghĩa hay đo.
5. **Baseline trong STRATEGY bảng 2.2 không khớp:** HSK ghi "$36K (12,5%)" nhưng 12,5% của $920K ≈ $115K; TOPIK ghi "$56K (19,7%)" nhưng 19,7% ≈ $181K. Cần chốt lại để đặt mục tiêu 2027.

### C4. Đề xuất ưu tiên 2027

| # | Việc | Sản phẩm | Pattern / bằng chứng | Chỉ số & mục tiêu đề xuất | Ưu tiên |
|---|---|---|---|---|---|
| 1 | Habit MVP: streak + 3 nhiệm vụ/ngày + ôn lỗi sai SRS + nhắc học theo mục tiêu | JLPT, HSK, TOPIK | Teuida, SuperChinese, HelloChinese, TTMIK; Trục 0 | D7 +1–2pp; DAU/MAU +1pp/quý | P0 Q1 |
| 2 | Guardrail phát hành (holdout 10%, KPI guardrail completion/reach/CR) + gắn `source` cho mọi paywall | Cả 3 | 3 release lớn không A/B (1 regression rõ, 2 không kết luận được); 60% action JLPT không đo được; nhiều định nghĩa cho cùng chỉ số | 100% release lớn có A/B; ≥ 80% action đo được | P0 Q1 |
| 3 | Sửa completion Thi thử JLPT (bản T8); A/B lại entry ôn thi trên Home HSK theo level; PO xác nhận gating Đề thi sau UI v2 TOPIK | Cả 3 | Release đổi luồng 2026 | Full Test ≥ 50%; reach Đề HSK 3.0 ≥ 13% | P0 Q4/2026 |
| 4 | AI trong luồng làm bài (giải thích lỗi, chấm nói/viết theo rubric) — áp cho Migii Sensei | JLPT, HSK, TOPIK | Bunpo/Lingory thắng, Todaii thua; TOPIK AI chấm Viết thắng | % phiên làm bài có dùng AI; đơn AI; ARPPU | P0 |
| 5 | Công thức mùa thi chuẩn (mở bán trước kỳ, combo, sale ngắn) + kiểm tra luồng mở bán | Cả 3 | Update thắng lớn nhất 2026 | CR tháng thi ≥ mức 2026 | P0 |
| 6 | Mô phỏng UBT EPS + luồng mua EPS, rồi mới mở UA TH | TOPIK | EPS-TOPIK Thái ×14 | Đơn EPS ≥ 60/tháng mùa thi 04/2027 | P1 |
| 7 | HSK: lộ trình học theo cấp + bài test thích ứng HSK 3.0, phòng thủ VN trước SuperChinese | HSK | HelloChinese, SuperChinese, Hanzii | D7, CR VN | P1 |
| 8 | ASO KR/TW (tên, subtitle theo intent luyện thi; review) + gói mua 1 lần ở KR | JLPT, TOPIK | Shinobi, Todaii, JLPT Plus | Share DL KR/TW; doanh thu KR | P1 |
| 9 | **Onboarding v2 / first-win ngày 0:** chọn level (hoặc test 3 câu) + ngày thi → 1 bài ngắn đúng level → dời popup sale tới sau bài đầu | Cả 3 | D1 nhóm hoàn thành D0 ~30% vs 18–19%; TTMIK, Shinobi | % user mới hoàn thành bài D0: TOPIK 25,5% → 30–35%, HSK ~10–14% → 25%; user không có level 15,3% → 8% | P0 Q1 |
| 10 | **Renewal engine:** nhắc D-14/D-7, offer gia hạn theo kỳ thi kế tiếp, Đề dự đoán bán kèm gia hạn, win-back user hết hạn >90 ngày và Premium "ngủ" | TOPIK (trước 01/2027), HSK, JLPT | Renewal TOPIK 5,9%, HSK 8,6%; 2.822 kỳ TOPIK hết hạn 2026–2027 | Renewal sạch TOPIK 5,9% → 10–15%; renewal 30 ngày 5,6% → 9–10% | P0 Q4/2026–Q1 |
| 11 | **Sửa thanh toán theo market trước khi tăng UA:** TOPIK TW (lỗi 95,7%), JLPT bỏ thanh toán 68–71% | TOPIK, JLPT | Rò rỉ phễu A5 | % lỗi/bỏ thanh toán; CR TW | P0 |
| 12 | **Kỹ năng đầu ra cho tệp trả tiền:** TOPIK II (Viết dẫn từng câu + AI chấm theo câu; Đề Full lưu tiến độ), HSK 3.0 (AI chấm Nói/Viết theo rubric) | TOPIK, HSK | TOPIK II ~50% người mua; HSK3–6 57,8% Premium; HSK 3.0 bắt buộc Nói/Viết | % TOPIK II nộp bài Viết 1,9% → 4%; completion Đề Full TOPIK II 14,4% → 22%; CSAT HSKK 57,9% → 70% | P0 Q2/2027 |

**Dừng / giảm (stop doing) — tổng hợp từ 3 báo cáo PM, khớp với dữ liệu thị trường ở [B6](#b6):**
- Dừng campaign-feature không có KPI phễu đo được từ ngày đầu (vòng quay, Thỏ Ngọc, Trung thu, Đấu trường TOPIK dạng sự kiện); Đấu trường chỉ chạy theo mùa thi.
- Dừng bán gói riêng cho nội dung phụ (gói Video TOPIK) và bán lẻ Đề dự đoán HSK; dừng phát quà/trial rộng (HSK `mia_custom` 517 user → 3,7% mua; TOPIK trial Trung thu 0/17).
- Tối đa 2–3 mốc sale/tháng, ưu tiên sale ngắn (TOPIK flashsale 12h +85–107%; HSK sale 1 ngày CR iOS 1,42% so với 0,57% sale 2 ngày); không chồng popup/mã trong cùng tuần.
- Hoãn các bet lớn chưa gắn chỉ số dẫn dắt 2027 (Community Hub dạng lớn, AI chatbot đứng riêng, Study Squad, HSK Coin, HSK 7–9, Exam Guarantee) cho tới khi habit loop và kỹ năng đầu ra đạt KPI.
- Dừng release lớn không có A/B, holdout và checklist tracking.

---

## Phụ lục

### P1. Lưu ý dữ liệu

- **Kỳ:** Migii T1–T9/2026 (Power BI, GA4, BigQuery chỉ từ 06–07/08/2026). Thị trường: download/revenue 2025-01 → 2026-09; update history Sensor Tower đến 31/07/2026; retention cohort đến 2026-07; App Store version history đến 07/10/2026.
- **Doanh thu Sensor Tower** chỉ gồm giao dịch store (ước tính), không gồm web, chuyển khoản, mã code → luôn thấp hơn doanh thu thật của Migii và không so được trực tiếp với Power BI.
- **Teuida, YuSpeak** là app đa ngôn ngữ: Sensor Tower gộp theo unified app nên số liệu giống nhau ở Learn Japanese và Learn Korean.
- **Doanh thu:** mọi số doanh thu trong báo cáo lấy từ Power BI chốt 06/10/2026 qua [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] (folder 02-Marketing). Báo cáo tính năng TOPIK của PM tự cộng từ các báo cáo marketing tháng nên ra số khác (T1–T9/2026 3.894,8M; YoY +3,0%; T3 618,3M) — **không dùng**.
- **Số sản phẩm lấy từ báo cáo PM** (D0, renewal, upsell, D30 cohort, lift trong cùng level, lỗi thanh toán TW) phần lớn từ BigQuery chỉ có từ 06–07/08/2026, một cohort T8–T9 trùng mùa ôn thi → dùng để xếp hạng tương đối, chưa kiểm định mùa vụ. Người mua trên BQ là proxy chỉ bắt luồng in-app (thiếu web, chuyển khoản, AFF).
- **DAU/MAU TOPIK:** dùng GA4 (6,86% T9). BQ có event tự động `EPS` làm DAU/MAU phồng lên 8,76%; bỏ event này còn 7,75%.
- **Lift quanh update** là tương quan theo thời gian, không phải A/B. Với app ra bản dày (EPS-TOPIK, MOJi, Todaii) nhiều update rơi cùng cửa sổ → kết luận ở mức "cụm update", không phải từng bản.
- **A/B giá IAP:** nhiều app đổi giá qua lại liên tục (Todaii 99 cặp, Drops 52 cặp, Teuida 20 cặp trong ≤ 21 ngày); các cặp đảo chiều đã được lược khỏi timeline.
- **Thiếu timeline:** LingoDeer, Topik Test, Readle (release note không mô tả tính năng), Satori, HelloChinese (trước 3/2026), SuperChinese (trước 1/2026). Bunpo và MOJiTest đã đủ timeline 2025-01 → 2026-07 nhờ file export bổ sung.
- **Retention:** `retention.csv` không có Migii và không có top 10 Learn Chinese.

### P2. File và script

- Bảng tổng hợp top 10 × tháng × timeline update: [[2026-10-08-sensortower-top10-update-timeline-converted]] — script `scripts/data_review_2026_market_top10_update_win.py`.
- Timeline Sensor Tower bổ sung cho Bunpo + MOJiTest: `Data_review_2026/03-Thi-truong/Sensor Tower/e7da0b22-c93e-42bc-93bb-2c76b65e974b.csv` (381 dòng; truyền làm tham số thứ 3 của script trên).
- Version history bổ sung từ App Store: [[2026-10-08-appstore-version-history-top10-bo-sung-converted]] — script `scripts/data_review_2026_appstore_version_history.py`.
- File gốc download/revenue (ngoài repo): `Migii/2027/Thị trường/Sensor Tower/` — `Leanr japanese.csv`, `Learn korean.csv`, `Learn chinese.csv` (bản `_by_country` trùng md5).

## Related
- [[STRATEGY_4M_2026-2028]] · [[migii-hsk-strategy-2026]]
- [[2026-Q3-9M-MIGII-tong-ket-kinh-doanh]] · [[2026-10-07-jlpt-t1-t9-bao-cao]] · [[2026-10-07-migii-hsk-feature-data-t1-t9-converted]] · [[2026-10-07-migii-topik-feature-data-t1-t9-raw-va-cach-tinh]]
- Báo cáo đánh giá tính năng của PM: [[2026-10-06-hsk-feature-effectiveness-t1-t9]] · [[2026-10-06-topik-feature-effectiveness-t1-t9]]
- [[2026-10-07-sensortower-update-history-converted]] · [[2026-10-07-sensortower-retention-converted]] · [[2026-10-07-migii-jlpt-thi-phan-9T-2026]]
