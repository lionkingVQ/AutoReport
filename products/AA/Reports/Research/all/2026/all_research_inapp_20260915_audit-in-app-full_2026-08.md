# Audit in-app — Artasy toàn thị trường 2026-08 (v5: NGHIÊN CỨU SÂU, sau The Evil vòng 4)

> **v5 (2026-09-16):** tiết chế các over-claim của v4 sau The Evil vòng 4 (Flawed 3/10, 8 Critical). Đổi chính:
> 1. **RQ1 hạ ✅ → 🟡:** đối soát tracking mới chỉ chạm TỬ SỐ (payment_complete), chưa kiểm mẫu số (upgrade/paywall_view); chưa loại confound nguồn traffic; đáy "MENA 3,2%" nhiễm nước giàu (JP/KR/RU) trên 6 giao dịch; W-Europe vỡ ở cổng QUAN TÂM (r1 5,4%) chứ không phải cổng thanh toán.
> 2. **Retention KHÔNG kết "không phải vấn đề":** query mới cho iOS **US 4,0% ≈ nonUS 4,1%** (bác giả thuyết paid-heavy, nhưng chưa tách undercount vs thật → cần đo store); Android nonUS 12,1% chỉ CHẠM sàn casual 12–20%, blended 11,4% DƯỚI sàn; Android US paid 5,9% (n=564). Retention = câu hỏi mở P1-candidate, chưa hạ.
> 3. **RQ4 hạ xuống 🔴:** "free ~6%" lấy từ 1 review (13/213) + bỏ qua exposure/position bias + "premium starts" phần lớn là chạm-nội-dung-khoá ≠ cầu. Rút khỏi P1, chờ đếm catalog thật.
> 4. **Xếp lại P1 theo SỐ ĐƠN TUYỆT ĐỐI** (US 116 đơn = 46% tổng; VN 7, TH 4) thay vì % gap; **tách đòn thanh toán theo nền tảng** (iOS = giá/SKU qua ASC; ví/carrier chỉ Android/web); thêm điều kiện falsify + guardrail cannibalization/margin.
> 5. **Gỡ ✅ khỏi LTV/CAC US Android** (n=6 ngày, payback-proxy, CI rộng).

**Sản phẩm:** Artasy (AA)
**Ngày báo cáo:** 2026-09-16
**Yêu cầu bởi:** Performance Marketing - tamktm
**Phân tích bởi:** growth-strategist
**Period so sánh:** chưa (kỳ nền đầu — GA4 từ 2026-05; 1 điểm dữ liệu, KHÔNG có PoP/YoY → chưa loại được mùa vụ cấp tháng). Chuẩn hoá: dùng tỉ lệ trong kỳ 2026-08, không cộng thô.
**Nguồn dữ liệu:** GA4→BigQuery `artasy-68fd4` (5 query mới cấp user/thị trường); Business Metrics + salesPkgMix (tiền/đơn/LTV-CAC, đối soát); App Store Connect + Play (review/giá/app-health, bản đọc live chưa reconcile); benchmark ngoài qua research-scout (có trích dẫn + tier)
**Scope:** Hành vi in-app sau cài, toàn thị trường + cắt thị trường×nền tảng, 2026-08. Bản CHẨN ĐOÁN — KHÔNG kê đơn phân bổ ngân sách.

---

## 0. Chốt (chỉ dữ kiện đã verify)

- **Cổng thanh toán là ứng viên nơi vỡ (🟡, chưa ✅):** ở tier đủ mẫu, r2 iOS (pay/upgrade) EN-high 24,2% (view 5.987) > LATAM 9,7% (1.058) > SEA 8,0% (3.272); cổng quan tâm r1 KHÔNG thấp ở nước nghèo. **Chưa chốt ✅** vì đối soát mới chạm tử số + confound nguồn traffic chưa loại.
- **US Android r2 8,0% = 1/3 US iOS 24,2% (🟡):** trong CÙNG nước Mỹ → có thể là lỗi checkout Android, không chỉ PPP — cần chẩn đoán riêng.
- **Đơn tuyệt đối (✅, BM):** đơn mới T8 = 250; **US 116 (46%)**, Other 101, ID 14, VN 7, DE 5, TH 4, FR 2. Đòn bẩy lớn nhất theo Δđơn nằm ở US + đuôi "Other", không phải VN/TH.
- **Retention (mở, cần store):** iOS D7 **US 4,0% ≈ nonUS 4,1%** → KHÔNG phải churn paid-heavy; nhưng chưa tách undercount consent vs thấp-thật (GA4 không đo được churn iOS). Android nonUS D7 12,1% (chạm sàn casual 12–20%), Android US 5,9% (n=564). **Chưa kết "retention ổn".**
- **Nhân quả tô↔mua (✅):** 70,7% mua khi chưa tô; 63,1% mua ngay ngày cài. "Hoàn thành tranh → mua" là nhân quả ngược.
- **Cơ cấu catalog lệch (🟡, DB thật):** free chỉ **30/1.383 tranh (2,2%)** nhưng hút 48% lượt tô; `hard` (109 tranh) chỉ 0,21× cầu; `creatures` (231 tranh) 9,7 starts/tranh — thừa cung. cute/landscapes/fairy/food hiệu quả cao. (Còn exposure bias — chưa ✅.)
- **US paid có lãi nhưng mỏng (🟡):** LTV/CAC US iOS 1,259 (n=31, recompute) — >1 nhưng dưới ngưỡng khoẻ 3:1; US Android 1,881 chỉ n=6 ngày (payback-proxy, CI rộng — không dùng làm neo lãi/lỗ).

---

## 1. Phương pháp & barem

- **5 bước/câu hỏi:** giả thuyết → khám phá (query mới) → **phản đề** (test nguồn 2) → kết luận → hành động.
- **Thang tin:** ✅ Verified (≥4 điểm + kiểm ngược + loại nhiễu) · 🟡 Directional · 🔴 Hypothesis.
- **Tầng bằng chứng:** BM (tiền/đơn) > GA4 (hình dạng, undercount iOS) > store live (chưa reconcile) > benchmark ngoài (proxy).
- **Kỷ luật riêng bản này:** xếp ưu tiên theo **Δ số đơn tuyệt đối** (pool × Δrate khả thi), không theo % gap; mỗi hành động P1 có **điều kiện falsify** + **guardrail** (cannibalization/margin).

---

## 2. RQ1 — Cổng thanh toán vỡ ở đâu?

**Giả thuyết:** khoảng cách CR nằm ở cổng thanh toán, do giá/sức mua.

**Khám phá (`art_payment_funnel_market_platform.sql`, GA4 T8, thị trường×nền tảng):**

| Tier (iOS) | Xem | r1 upgrade/xem | r2 pay/upgrade | CR |
|---|--:|--:|--:|--:|
| EN-high (US/UK/CA/AU) | 5.987 | 10,7% | 24,2% | 2,59% |
| W-Europe | 2.075 | **5,4%** | 14,3% | 0,77% |
| LATAM | 1.058 | 14,6% | 9,7% | 1,42% |
| SEA | 3.272 | 13,4% | 8,0% | 1,07% |
| MENA/khác | 1.350 | 14,1% | 3,2% (chỉ 6 pay) | 0,44% |

**Phản đề 1 — tracking:** GA4 payment_complete ÷ BM đơn mới đồng đều (US 1,13 · VN 1,14 · ID 1,07 · TH/DE/FR 1,00). **Chỉ đối soát TỬ SỐ** — chưa kiểm mẫu số upgrade_click/paywall_view (BM không có 2 bước này). → loại được "GA4 đếm sai số mua", **chưa** loại "mẫu số upgrade lệch theo consent/thị trường".

**Phản đề 2 — ladder có phần artifact (The Evil đúng):** (a) **W-Europe phá đơn điệu** — CR 0,77% gần bét, r1 5,4% THẤP NHẤT → W-Europe vỡ ở **cổng quan tâm** (localization/copy), KHÁC cơ chế thanh toán; (b) đáy "MENA/khác 3,2%" gộp cả **Japan/Korea/Russia (thu nhập cao)** và chỉ dựng trên **6 pay/190** → không đọc như tín hiệu PPP. Ladder chỉ vững ở tier đủ mẫu (EN-high 24,2% vs SEA 8,0% vs LATAM 9,7%).

**Phản đề 3 — confound nguồn traffic + nền tảng:** chưa cắt r2 theo paid/organic (EN-high nặng paid high-intent; non-US thiên organic) → PPP lẫn chất lượng acquisition. Cơ chế "giá vượt sức mua" dựa proxy McKinsey NGOÀI, không phải tỉ lệ thẻ của user app. Trong CÙNG US: iOS r2 24,2% vs **Android 8,0% (~3×)** — ngang chênh US↔SEA → nghi **lỗi checkout Android**, không phải PPP.

**Kết luận (🟡):** cổng thanh toán là **ứng viên mạnh** nơi vỡ ở SEA/LATAM (tier đủ mẫu); **chưa ✅** vì chưa đối soát mẫu số + chưa loại confound nguồn traffic. W-Europe là bài toán **cổng quan tâm** riêng. US Android là nghi vấn **checkout**, không phải PPP.

**Ý tưởng hành động (tách theo nền tảng + có falsify):**
- **iOS:** chỉ đòn **giá/SKU/localized pricing qua ASC** (Apple khoá phương thức thanh toán — KHÔNG thêm được ví/carrier trên iOS). Falsify: nếu hạ 1 tier giá ở SEA mà tổng đơn không tăng ≥10% sau 4 tuần → sai.
- **Android/web:** test **ví nội địa/carrier billing** (nơi thật sự thêm được) + **chẩn đoán checkout Android trong nước giàu (US/DE)** trước khi quy PPP. Vá dunning/retry (Google Play involuntary churn 31%).
- **Guardrail:** mọi combo hạ giá + discount đặt ngưỡng margin — dừng nếu LTV/CAC US iOS về <1 hoặc ARPPU giảm ≥15%.

---

## 3. RQ2 — Aha × giữ chân/mua: nhân quả thật hay selection/reverse?

**Giả thuyết:** hành vi ngày đầu dự báo D7; "hoàn thành tranh → mua" là nhân quả ngược.

**Khám phá (`art_firstday_behavior_x_retention.sql`, cohort cấp user):**

| Hành vi D0 | Users | D7 | Buyer |
|---|--:|--:|--:|
| 0 bức | 3.905 | 2,4% | 0,28% |
| 1 bức | 3.963 | 3,8% | 0,35% |
| ≥2 bức | 8.144 | 9,4% | 2,70% |
| lưu palette | 2.787 | 9,7% | 2,69% |

**Phản đề — selection + reverse:** dose-response đơn điệu KHÔNG chứng minh nhân quả (user ý định cao làm mọi thứ nhiều hơn) → giữ 🟡. Reverse causality **✅ xác nhận**: 70,7% mua khi chưa tô; buyer-lift 9,6× phần lớn là hệ quả mở khoá premium.

**Kết luận:** "hoàn thành tranh → mua" **✅ bị bác**; "mở ≥2 bức D0" là aha ứng viên mạnh nhất theo tương quan (🟡) — chỉ thành nhân quả qua A/B.

**Ý tưởng hành động:** A/B nudge onboarding → bức thứ 2 (holdout, đo D7). Falsify: nếu nhóm nudge không tăng D7 ≥2đ so holdout → bỏ. KHÔNG "ép tô xong".

---

## 4. RQ3 — Retention: có phải vấn đề?

**Giả thuyết (v4):** "D7 6,3% là artifact, không phải vấn đề." → The Evil bác kiểu suy luận này (absence of evidence ≠ evidence of absence).

**Khám phá (`art_retention_by_install_week.sql` + `art_retention_by_market_platform.sql`):**

| Lát | Cohort | D1 | D7 |
|---|--:|--:|--:|
| iOS US (paid-heavy) | 3.417 | 22,5% | 4,0% |
| iOS nonUS (organic) | 7.676 | 24,7% | 4,1% |
| Android US (paid) | 564 | 17,2% | 5,9% |
| Android nonUS (organic) | 4.355 | 32,0% | 12,1% |

**Phản đề (test nguồn):** iOS **US ≈ nonUS** (4,0 vs 4,1) → **bác giả thuyết "iOS churn paid-heavy"** (không phải chất lượng UA). Nhưng iOS ~4% đồng đều **chưa tách được** undercount consent (GA4 đo hụt user quay lại iOS) vs iOS thấp-thật — GA4 không đo được churn iOS. Android: US paid 5,9% < nonUS organic 12,1% → có tín hiệu paid-quality Android (n=564, nhỏ).

**Phản đề (reference-class, The Evil đúng):** app tô màu LÀ casual; sàn casual/puzzle 12–20%. Android nonUS 12,1% chỉ **CHẠM mép sàn**; blended Android 11,4% **DƯỚI sàn** → không nên gọi "bình thường".

**Phản đề (mùa vụ):** cắt tuần-install chỉ chứng minh ổn định TRONG T8; **không loại được mùa vụ cấp THÁNG** (thiếu PoP/YoY).

**Kết luận:** "D7 6,3% chung" bị iOS (69% install) kéo xuống. iOS ~4% đồng đều US/nonUS — chưa biết undercount hay thật. Android dưới/chạm sàn casual. **Retention là câu hỏi mở P1-candidate**, chưa hạ — phải đo iOS thật qua ASC/StoreKit + benchmark đối thủ trước khi kết.

**Ý tưởng hành động:** (1) đo retention iOS thật qua ASC/StoreKit (không GA4); (2) so Android D7 với đối thủ coloring cùng thể loại; (3) nếu iOS thấp-thật → first-session (RQ2) là đòn; nếu undercount → sửa consent-mode GA4.

---

## 5. RQ4 — Gu tranh: cầu thật hay do cung? (🟡 — đã có catalog thật, còn exposure bias)

> **Cập nhật 2026-09-16 (DB thông lại):** đã đếm catalog thật → gỡ cờ chờ, nâng 🔴 → 🟡.

**Giả thuyết đối nghịch:** "easy/cute áp đảo" có thể do catalog phần lớn easy/cute.

**Khám phá — CATALOG THẬT (cung, `picture` n=1.383, deleted_flg=0):**
| Chiều | Cung (số tranh) | Cầu (lượt bắt đầu) | Over/under-index |
|---|--:|--:|--:|
| **free** | 30 (2,2%) | 36.826 (48,2%) | **~22×** |
| premium | 1.353 (97,8%) | 39.501 (51,8%) | 0,53× |
| easy | 997 (72,1%) | 64.561 (84,6%) | 1,17× |
| medium | 277 (20,0%) | 10.471 (13,7%) | 0,69× |
| **hard** | 109 (7,9%) | 1.295 (1,7%) | **0,21×** |

Starts/tranh theo category (hiệu quả cầu): tutorial 344,6 (onboarding, ép) · **cute 77,6 · landscapes 70,2 · fairy 60,3 · food 47,1** (hiệu quả cao) · people 37,3 · magic 24,5 · **creatures 9,7 (231 tranh — thừa cung) · holiday 2,4**.

**Phản đề (The Evil):**
- "free ~6%" (từ 1 review 13/213) đã **thay bằng đếm thật: free = 30/1.383 = 2,2%** (mỏng hơn cả review). Con số review bị loại.
- **Exposure/position bias VẪN chưa loại:** free thường hiển thị đầu grid → 22× một phần là do surfacing, không thuần cầu. Chưa có impression/exposure cấp tranh → giữ 🟡, không lên ✅.
- "premium starts" dùng **lượt bắt đầu** (không phải user), và chỉ số per-availability (starts/tranh) bền hơn share thô — nhưng vẫn dính exposure.

**Kết luận (🟡):** free-tier **mỏng khách quan** (30 tranh) và hút ~½ lượt tô — nhất quán với cầu tiềm ẩn HOẶC surfacing (chưa tách được). Rõ hơn: **lệch cơ cấu cung-cầu** — `hard` (109 tranh, 0,21×) và `creatures` (231 tranh, 9,7 starts/tranh) **thừa cung**; `cute/landscapes/fairy/food` hiệu quả cao (thiếu cung tương đối).

**Ý tưởng hành động:** (1) sản xuất thêm **cute/landscapes/fairy/food easy**, giảm **creatures/hard** (dời nguồn lực từ tranh ít dùng); (2) test tăng free-tier có **guardrail** (theo dõi CR & ARPPU phương Tây, dừng nếu CR giảm ≥ngưỡng — rủi ro cannibalize cute/easy = 85% cầu, margin mỏng); (3) đo impression/exposure cấp tranh để tách demand khỏi surfacing; điền `main_color` (vẫn trống) để mở gu màu.

---

## 6. Điều số liệu này KHÔNG đo

- **CR theo paywall_source ≠ hiệu quả paywall** (selection). A/B TỔNG ĐƠN.
- **Hoàn thành tranh ≠ nguyên nhân mua** (nhân quả ngược, ✅).
- **iOS D7 (GA4) ≠ churn iOS thật** — GA4 không đo được; cần store. US≈nonUS loại paid-effect nhưng không tách undercount vs thật.
- **r2 non-US thấp ≠ chắc chắn PPP** — mới loại tử-số-tracking; mẫu số + nguồn traffic chưa loại; đáy MENA nhiễm nước giàu n=6.
- **US in-month −5,5tr ≠ lỗ** (lệch pha); nhưng LTV/CAC 1,26 là **lãi mỏng**, US Android 1,88 chỉ n=6 (không neo lãi/lỗ).
- **"13 free/213" ≠ mẫu số catalog** (từ 1 review).

---

## 7. Xếp hạng hành động (theo Δ SỐ ĐƠN TUYỆT ĐỐI, có falsify + guardrail)

| Tier | Việc | Vì sao (đơn tuyệt đối) | Điều kiện SAI (falsify) | Độ tin | Chủ sở hữu |
|---|---|---|---|---|---|
| **P1** | Bảo vệ lõi P&L US (116 đơn/46%) — margin mỏng + đo retention iOS thật | US là pool lớn nhất, LTV/CAC 1,26 mỏng, iOS 69% install retention chưa rõ | ASC retention iOS ≥ Android benchmark → không phải rò | 🟡 | Analytics · Monet |
| **P1** | Chẩn đoán checkout Android (US/DE) + ví/carrier + dunning | US iOS r2 24% vs Android 8% cùng nước; involuntary churn 31% | sửa checkout Android mà r2 không nhích → không phải checkout | 🟡 | Eng · Monet |
| **P2** | Test giá/SKU bản địa iOS ở SEA/LATAM (đủ mẫu) — đo TỔNG ĐƠN | SEA r2 8%, LATAM 9,7% vs EN 24%, pool vừa | hạ 1 tier mà tổng đơn không +≥10%/4 tuần → sai | 🟡 | Monet · UA |
| **P2** | A/B nudge onboarding → bức thứ 2 (holdout) | D7 2,4%→9,4% (tương quan) | nudge không tăng D7 ≥2đ vs holdout → bỏ | 🟡 | Product |
| **P2** | W-Europe: sửa cổng QUAN TÂM (r1 5,4%) — localization/copy | r1 thấp nhất, khác cơ chế thanh toán | cải copy mà r1 không nhích → không phải copy | 🟡 | Monet · Product |
| **P3** | Q5 halo · Q7 join cấp-user · RQ4 catalog+exposure (chờ DB) · tách US organic↔paid · intro-offer chỉ sau incremental-holdout | cần thí nghiệm/DB | — | 🔴 | Analytics |

> **Đã rút khỏi P1 sau The Evil:** "dồn intro-offer ≤3 ngày" (bẫy survivorship — 63% same-day là high-intent, mua dù có/không offer → cần incremental-holdout trước); "mở rộng free-tier" (dựa 13/213 chưa verify + rủi ro cannibalize).

---

## 8. Câu hỏi mở & thiết kế thí nghiệm
- **Q5 halo (🔴):** geo-holdout (tắt paid 1 cụm bang US tương đương, đo lệch organic).
- **Q6 sub retention (🟡):** cần ASC/StoreKit (store MCP không có cohort tool; crash/ANR Android rỗng — app nhỏ; voided ngoài cửa sổ 30 ngày).
- **Q7 join cấp user (🔴):** GA4 không có event cancel; cần webhook chín.
- **RQ4 exposure (🟡→ để lên ✅):** đã có catalog thật (free 2,2%, hard 0,21×, creatures thừa cung); còn thiếu **impression/exposure cấp tranh** để tách demand khỏi surfacing.
- **Intro-offer (🔴):** incremental-holdout tách "offer tạo đơn mới" vs "giảm giá cho người vốn trả full".

## 9. Note — phương pháp & caveat
- **5 query GA4 mới:** payment_funnel_market_platform · firstday_behavior_x_retention · retention_by_install_week · retention_by_market_platform · buyer_paywall_context (dry-run trước, ~14 GiB).
- **Cổng-7 recompute:** US iOS LTV/CAC 1,259 (n=31). US Android 1,881 chỉ n=6 (payback-proxy, KHÔNG ✅).
- **Thiếu góc:** chưa có benchmark đối thủ coloring (free-tier %, CR, retention) + quét sự kiện đối thủ T8 — cần bổ sung trước khi quy yếu-kém cho nội bộ.
- **CSV nguồn:** `products/AA/Raw Data/GA4/aug/` (5 file mới) · `Business Metrics/` · `Stores/` · `AdminDB/`.

## 10. Nhật ký The Evil
- v1 3/10 → v2 4/10 → v3.1 4/10 → v3.2 → v4 (over-claim lại: RQ1 ✅, retention "không phải vấn đề") → **v5** sau The Evil vòng 4 (Flawed 3/10, 8C): hạ RQ1→🟡, retention→câu hỏi mở, RQ4→🔴, xếp P1 theo đơn tuyệt đối, tách đòn theo nền tảng, thêm falsify+guardrail, gỡ ✅ LTV/CAC Android n=6. Bài học lặp lại: descriptive vững, mọi mệnh đề ƯU TIÊN/NHÂN QUẢ vẫn cần hạ về giả thuyết tới khi loại hết confound.
- **v5.1 (2026-09-16, DB thông lại):** đóng RQ4 supply-side bằng catalog thật (free 2,2%, hard 0,21×, creatures thừa cung) — nâng 🔴→🟡 (còn exposure bias). KHÔNG nâng lên ✅ theo đúng bài học trên.
