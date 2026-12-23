# Nghiên cứu Chiến lược: Dịch chuyển từ IAP (gói Vĩnh viễn) sang Subscription — Mazii

| | |
|---|---|
| **Report Date** | 30/05/2026 |
| **Period** | Đánh giá hiện trạng tới T5/2026. So sánh: US package test (Baseline 17–23/3 → Test 2 1–12/4); VN Transfer YoY (T2/2026 vs T2/2025) |
| **Nguồn dữ liệu** | KB `product/packages-pricing.md`, `product/global.md`, `insights/us.md`, `insights/vn.md`, `strategy/global.md`; Reports/Business (US pricing-test 13/04, strategic-direction Q2 12–14/04); Industry benchmark (RevenueCat State of Subscription Apps 2026, Adapty, Business of Apps, Recurly, MacRumors/9to5Mac — Notability case) |
| **Phân tích bởi** | Strategic Consultant (AI) — Mode A: Market/Model Assessment |
| **Yêu cầu bởi** | Business/Product Owner |

> **Phạm vi:** Cross-market (JP, VN, TW, ID, US/Global). Trọng tâm: industry benchmark + data nội bộ Mazii.
> **Đọc kèm:** US Pricing Test (`us_business_all_20260413_pricing-test_2026-03.md`), Strategic Direction Q2 Addendum (`global_business_all_20260414_strategic-direction-update_2026-Q2.md`).

---

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
## STRATEGIC DIRECTION — Đọc 30 giây
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

**Mode:** A — Business Model Assessment — Cross-market — 2026

**Làm rõ thuật ngữ trước (quan trọng):** "IAP vs subscription" trong ngữ cảnh Mazii **không** phải đối lập kỹ thuật. Cả gói **Vĩnh viễn** (one-time) lẫn gói **1 năm / 3 tháng / 1 tháng** (recurring) đều chạy qua IAP của store. Câu hỏi thực sự có **2 trục riêng biệt**:
1. **Trục mô hình giá:** One-time (Vĩnh viễn) ⇄ Recurring subscription (annual/monthly). Đây là trọng tâm câu hỏi.
2. **Trục kênh thanh toán:** Store IAP ⇄ Transfer (chuyển khoản) ⇄ Web. Trục này độc lập — VN có ~60% doanh thu qua Transfer, không phải store IAP.

Trộn 2 trục vào một là lỗi phân tích. Report này tách bạch chúng.

**Key finding:** Bằng chứng nội bộ duy nhất đã có (US test) cho thấy bỏ gói Vĩnh viễn **không làm giảm** doanh thu và user US tự prefer gói 1 năm. Industry benchmark cho thấy education apps nghiêng mạnh về annual (59–66% plan share) và subscription tạo LTV cao hơn **nếu** giữ được retention — nhưng retention education app rất thấp (≈95% churn D30). Mazii **chưa có** package-mix time series cho JP/VN/TW/ID để biết Vĩnh viễn đang chiếm bao nhiêu % doanh thu ở các market lớn.

**Direction (có điều kiện):** KHÔNG "big-bang" chuyển toàn bộ sang subscription. Đề xuất **hybrid có kiểm soát**: giữ Vĩnh viễn như một option (bắt giữ nhóm "subscription fatigue" + WTP một lần), nhưng **đẩy gói annual lên làm default/Best Choice** và **test bỏ Vĩnh viễn theo từng market** giống cách US đã làm — đo trước khi commit. Ưu tiên thứ tự: US/Global (đang test, tiếp tục) → ID/TW (Growth, ít ràng buộc lịch sử) → JP/VN (doanh thu lớn, rủi ro cao, test cuối).

**Confidence:** Trung bình cho US/Global (có data test). Thấp cho JP/VN/TW/ID (thiếu package-mix data — phải coi là hypothesis, test trước).

**Risk chính:** (1) Mục tiêu 2026 là *tăng topline* — chuyển từ one-time sang annual thường **giảm doanh thu nhận trước trong ngắn hạn**, đánh đổi lấy recurring dài hạn. (2) Rủi ro policy/PR khi đụng tới user đã mua Vĩnh viễn (case Notability). (3) Retention education thấp khiến LTV subscription có thể không vượt one-time nếu first-term renewal yếu.

---

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
## EVIDENCE & DETAIL
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 1. Signal Pool — Fact + số, chưa diễn giải

| # | Signal | Loại | Số liệu | Nguồn | Period |
|---|--------|------|---------|-------|--------|
| S1 | Gói Vĩnh viễn là "gói áp dụng chính" (default) ở VN, JP, ID, TW, HK, TH, KR | Product | Daily price hiển thị = Vĩnh viễn cho 7 market | KB packages-pricing | 2026 |
| S2 | US + Global (€) đang test thay default sang gói 1 năm | Product | US Test 1–3, Global theo sau | KB packages-pricing, us.md | T3–T4/2026 |
| S3 | US: bỏ Vĩnh viễn không làm giảm doanh thu | Business | Android T3 = 31 đơn (cao nhất Q1) sau khi bỏ Lifetime | us.md, US pricing-test | T3/2026 |
| S4 | US: gói 1 năm là natural choice bất kể Best Choice badge | Business | Test 1 (badge=1M) vẫn có 1Y = 40% đơn, 56% revenue | US pricing-test | 24/3–12/4 |
| S5 | US: Vĩnh viễn chỉ ~4,17% đơn, ~3,21% revenue toàn period | Business | Chart "Order by Sub Duration" | US pricing-test | 24/3–12/4 |
| S6 | VN: Transfer (chuyển khoản) ≈ 60% doanh thu; store IAP là phần nhỏ hơn | Business | Transfer T2/2026 = 241,41M, YoY +35,0% | insights/vn.md | T2/2026 |
| S7 | JP: KPI gap lớn nhất, Admob structural decline; cần ~575 FO/tháng subscription để bù Admob | Business | Adjusted gap -36,1% Q1 | strategic-direction Q2 | Q1/2026 |
| S8 | AI tier mạnh tại US: 1Y_AI = 25% đơn, 39,4% revenue | Business | Chart data | US pricing-test | 24/3–12/4 |
| S9 | Mục tiêu kinh doanh 2026: ưu tiên #1 tăng topline; budget +10–20% | Strategy | — | strategy/global.md | 2026 |
| S10 | Retention onboarding yếu: 85,5% user mới Android bỏ app sau lần đầu | User behavior | S2/S1 = 14,5% quay lại (09/03) | behavioral-onetime-vs-returning | 03/2026 |
| S11 | TW: chưa triển khai Transfer (gần như 100% store IAP); US: store IAP ≈ 100% doanh thu | Product | Bảng kênh thanh toán | product/global.md, insights/us.md | 2026 |

**Industry signals (benchmark ngoài):**

| # | Signal | Số liệu | Nguồn |
|---|--------|---------|-------|
| I1 | Subscription = 45,4% tổng doanh thu app dù chỉ ~4% số app | — | RevenueCat / industry |
| I2 | Hybrid (vừa one-time vừa subscription) có thể tăng tổng doanh thu 20–40% | — | Airbridge / RevenueCat |
| I3 | One-time / lifetime plan share tăng 6,4% → 10,3% (2023→2025) | — | RevenueCat |
| I4 | Education apps nghiêng annual: 59–66% plan share | — | RevenueCat 2026 |
| I5 | Annual giữ chân tốt hơn monthly: D380 retention 19,9% (annual) vs 14,2% (monthly) vs 5,5% (weekly) | — | Adapty / industry |
| I6 | Education trial conversion median 6,5%; trial 17–32 ngày convert 42,5% vs <4 ngày 25,5% | — | RevenueCat 2026 |
| I7 | Renewal: ~50%+ sau kỳ đầu, >70% từ kỳ gia hạn thứ 2 | — | RevenueCat 2026 |
| I8 | Education app retention rất thấp: ~95% user churn trước D30 | — | Business of Apps / Recurly |
| I9 | "Subscription fatigue": một bộ phận user trả 1 lần (vd $30) nhưng không bao giờ chịu $5/tháng | — | Airbridge / RevenueCat |
| I10 | Case Notability: chuyển sang subscription + thu hồi tính năng đã mua → backlash → buộc grandfather lifetime. Apple cấm gỡ "primary functionality" user đã trả tiền | — | MacRumors, 9to5Mac (11/2021) |

---

## 2. Hiện trạng mô hình giá Mazii (Internal State)

**Cấu trúc gói** (KB packages-pricing): Free → Premium → AI. Mỗi tier có nhiều billing cycle: Vĩnh viễn / 1 năm / (6 tháng ở TH, KR) / 3 tháng / 1 tháng. Hệ thống sale nhiều tầng (Daily → Sale NU → Sale tự động → Sale Marketing).

**Default package theo market:**

| Market | Default (Daily hiển thị) | Kênh thanh toán chính | Trạng thái model |
|--------|--------------------------|------------------------|------------------|
| JP | **Vĩnh viễn** (¥5,300 daily) | IAP + Transfer + Web | One-time default |
| VN | **Vĩnh viễn** (₫699,000 daily) | **Transfer ~60%** + IAP + Web | One-time default; doanh thu phần lớn ngoài store |
| TW | **Vĩnh viễn** (TW$1,200) | IAP (Transfer chưa có) | One-time default |
| ID | **Vĩnh viễn** (Rp359,000) | IAP + Transfer + Web (giảm dần) | One-time default |
| US | **1 năm** (test, $23.49) | IAP ≈ 100% | **Đang chuyển sang subscription** |
| Global € | **1 năm** (test, €8.99) | IAP | Đang chuyển |

**Khoảng trống dữ liệu nghiêm trọng:** Hiện **không có** package-mix time series (% đơn / % revenue theo Vĩnh viễn vs 1 năm vs 3 tháng vs 1 tháng) cho JP, VN, TW, ID. Dữ liệu duy nhất có breakdown là **US** (thị trường chiếm ~3% doanh thu). Mọi kết luận về việc "Vĩnh viễn đang đóng góp bao nhiêu" ở các market lớn hiện là **giả định** — đây là data cần export đầu tiên (xem Section 7).

---

## 3. Strategic Questions

1. **(P1) Vĩnh viễn đang đóng góp bao nhiêu % doanh thu ở JP/VN/TW/ID?** — Nếu < 15% (như US) → bỏ/hạ ưu tiên rủi ro thấp. Nếu > 40% → chuyển đổi là quyết định high-stakes, đụng vào nguồn thu chính.
2. **(P1) Chuyển sang annual subscription có làm tăng hay giảm topline 2026?** — One-time pull-forward revenue cao ngay; annual thấp hơn upfront nhưng cộng dồn renewal. Net phụ thuộc renewal rate Mazii (chưa đo).
3. **(P2) Retention/renewal của Mazii có đủ để subscription LTV vượt one-time không?** — Education benchmark D30 ~5% retention; nhưng học tiếng Nhật là hành trình nhiều năm → usage lifecycle dài hơn average education app.
4. **(P2) Nhóm "subscription fatigue" (prefer trả 1 lần) lớn cỡ nào ở từng market?** — Quyết định nên giữ Vĩnh viễn như option hay bỏ hẳn.
5. **(P3) Rủi ro policy/PR khi đụng user đã mua Vĩnh viễn?** — Apple/Google cấm thu hồi tính năng đã trả tiền (case Notability).

---

## 4. Hypotheses + Evidence Assessment

### Q1 — Đóng góp của Vĩnh viễn ở market lớn

| | |
|---|---|
| **H1a** | Vĩnh viễn chiếm tỷ trọng nhỏ (như US ~3–4% revenue) → bỏ rủi ro thấp |
| **H1b** | Vĩnh viễn chiếm tỷ trọng lớn ở JP/VN (default + WTP cao + văn hóa "mua đứt") → chuyển đổi high-stakes |

- **Evidence FOR H1a:** US — Vĩnh viễn 3,21% revenue, bỏ không giảm doanh thu (S3, S5).
- **Evidence FOR H1b:** Vĩnh viễn là *default hiển thị hàng ngày* ở 7 market (S1) — default thường hút phần lớn đơn (default effect). JP/VN có WTP cao và lịch sử bán Vĩnh viễn lâu.
- **Evidence AGAINST H1a (áp cho market khác):** US ≠ JP/VN. US định giá default = 1 năm từ trước test; 7 market kia default = Vĩnh viễn → mix chắc chắn khác.
- **Evidence MISSING:** Package-mix JP/VN/TW/ID. → **Phải export "Order/Revenue by Sub Duration" per market** trước khi kết luận. Confidence hiện tại: **Low**.

### Q2 — Tác động lên topline 2026

| | |
|---|---|
| **H2a** | Chuyển sang annual **giảm** topline ngắn hạn (one-time nhận trọn ngay; annual thu nhỏ hơn/kỳ) |
| **H2b** | Chuyển sang annual **trung tính/tăng** vì volume CR tăng (giá entry thấp hơn) bù phần upfront |

- **Evidence FOR H2a:** Cơ học pricing — Vĩnh viễn VN ₫699K daily vs 1 năm ₫499K gốc; one-time ghi nhận doanh thu toàn bộ tại thời điểm mua. Mục tiêu 2026 = topline (S9) → đây là tension trực tiếp.
- **Evidence FOR H2b:** US Test 1 — bỏ Vĩnh viễn + thêm gói rẻ → FO +36%, đơn flat, nhưng đây là *volume* chưa phải revenue. US Test cho thấy revenue -26% ở Test 1 (do ARPPU giảm), phục hồi ở Test 2. → Net **không** rõ ràng tăng.
- **Evidence AGAINST H2b:** Industry I8 — churn education cao; nếu renewal kém, annual không cộng dồn được, thua one-time.
- **Evidence MISSING:** Mazii renewal/retention rate theo subscription cycle. Confidence: **Low–Medium**.

### Q3 — Retention có đủ để subscription thắng one-time?

- **Evidence FOR (subscription thắng):** I4 (education annual-heavy 59–66%), I5 (annual D380 retention ~20% > monthly), I7 (renewal >70% từ kỳ 2). Học tiếng Nhật = hành trình dài (JLPT N5→N1 nhiều năm) → lifecycle dài hơn average education app.
- **Evidence AGAINST:** I8 (~95% churn D30), S10 (85,5% user Mazii mới bỏ sau lần đầu). Nếu funnel đầu phễu rò rỉ mạnh, subscriber base nhỏ → recurring không bù.
- **Evidence MISSING:** D30/D90 retention của *paying users* Mazii (khác với toàn bộ user). Confidence: **Medium** (benchmark mạnh nhưng chưa khớp dữ liệu Mazii).

---

## 5. Options Assessment

| Option | Evidence FOR | Evidence AGAINST | Risk | Confidence |
|--------|--------------|------------------|------|------------|
| **A. Giữ nguyên** (Vĩnh viễn default ở 7 market) | One-time bắt giữ nhóm subscription-fatigue (I9); pull-forward revenue tốt cho topline 2026 (S9); lifetime plan share toàn ngành đang *tăng* (I3) | Không tận dụng recurring LTV; phụ thuộc liên tục acquisition mới; bỏ lỡ xu hướng annual education (I4) | Thấp ngắn hạn, cao dài hạn (revenue ceiling) | — |
| **B. Big-bang chuyển toàn bộ sang subscription** | Recurring base; đúng xu hướng education annual; LTV cao nếu retention tốt (I5,I7) | Giảm topline ngắn hạn (H2a) ngược mục tiêu 2026; rủi ro PR/policy với user Vĩnh viễn cũ (I10); chưa có data JP/VN | **Cao** | Low |
| **C. Hybrid + push annual default + test bỏ Vĩnh viễn theo market** *(đề xuất)* | Giữ được nhóm fatigue (giữ Vĩnh viễn option) + đẩy annual lên default; US đã chứng minh bỏ Vĩnh viễn không giảm revenue (S3); hybrid +20–40% (I2); test từng market = rủi ro kiểm soát | Phức tạp vận hành (nhiều cấu hình per market); cần đo lường kỷ luật; vẫn cần data trước | Trung bình | Medium (US), Low (khác) |
| **D. Chuyển kênh thanh toán (trục 2), giữ nguyên model** | VN Transfer +35% YoY (S6) cho thấy kênh ngoài store có dư địa; tránh phí store 15–30% | Lạc đề so với câu hỏi model; không giải quyết one-time vs recurring | Thấp | — |

> **Lưu ý chống rationalization:** Option C là đề xuất *nhưng không phải mặc định "hiển nhiên"*. Nếu data Section 7 cho thấy Vĩnh viễn chiếm >40% revenue JP/VN **và** renewal rate Mazii < 40%, thì Option A (giữ nguyên) có thể đúng hơn — vì subscription sẽ không bù được phần one-time mất đi. Quyết định **phụ thuộc data chưa có**, không phải luận điểm này.

---

## 6. Recommendation — Evidence Chain (Option C, có điều kiện)

| Element | Nội dung |
|---------|----------|
| **Signal** | US bỏ Vĩnh viễn không giảm revenue (S3,S5); 1 năm = natural choice (S4); education nghiêng annual (I4); hybrid +20–40% (I2) |
| **Mechanism** | Đẩy annual lên default → kéo user về gói recurring có renewal (default effect + I5 annual retention cao) trong khi vẫn giữ Vĩnh viễn cho nhóm fatigue (I9) → mở rộng tổng pie thay vì thay thế |
| **Evidence FOR** | S3, S4, S5, I2, I4, I5, I7 |
| **Evidence AGAINST** | H2a (giảm topline ngắn hạn); I8/S10 (retention thấp); thiếu data JP/VN |
| **Evidence MISSING** | Package-mix + renewal rate per market (Section 7) |
| **Expected Outcome** | Per market test: % đơn annual tăng; revenue net trong khoảng -10% đến +15% giai đoạn đầu (range, không point); recurring base hình thành sau 12 tháng |
| **Falsification** | Nếu sau test ≥4 tuần ở 1 market: revenue/7 ngày giảm >15% **và** % annual không tăng >10pp → mô hình sai cho market đó → khôi phục Vĩnh viễn default |
| **Channel** | Monetization (paywall config) + Product (billing). KHÔNG phải UA/Social |
| **Confidence** | Medium cho US/Global; Low cho JP/VN/TW/ID (test-gated) |
| **Test Design** | Sequential test giống US: đổi default/Best Choice sang 1 năm, theo dõi 4–6 tuần, đo đơn/7d, ARPPU, CR, % annual, refund. Market nhỏ (TW/ID) test trước market lớn (JP/VN) |

---

## 7. Data Gaps — Phải lấp trước khi commit (P0)

1. **Package-mix per market** (JP, VN, TW, ID): export "Order Number by Sub Duration" + "Revenue by Sub Duration" → biết % Vĩnh viễn thực tế. *Không có cái này, mọi quyết định cho market lớn là đoán.*
2. **Renewal / retention rate theo subscription cycle**: % renew sau kỳ 1, kỳ 2 (so I7 benchmark >70% kỳ 2). Quyết định subscription LTV có vượt one-time hay không.
3. **Retention D30/D90 của paying users** (tách khỏi toàn bộ user) — kiểm chứng Q3.
4. **WTP elasticity nhóm fatigue**: qua test bỏ Vĩnh viễn ở market nhỏ, đo bao nhiêu đơn "biến mất" thay vì migrate lên annual.

---

## 8. Phân market — Hướng đi đề xuất (thứ tự ưu tiên test)

| Thứ tự | Market | Lý do (evidence) | Hành động Q3 | Falsification |
|--------|--------|------------------|--------------|---------------|
| 1 | **US / Global €** | Đã đang test, IAP ≈ 100% (S2,S11); data có sẵn | Tiếp tục Test 3+ (1 tháng + 1 năm), đo annual share & renewal | Annual share không tăng >30% sau 14 ngày |
| 2 | **ID, TW** | Growth market, ràng buộc lịch sử thấp hơn JP/VN; TW gần 100% store IAP dễ đo (S11) | Export package-mix → nếu Vĩnh viễn < 25% revenue, test đẩy annual default | Revenue/7d giảm >15% |
| 3 | **JP** | Doanh thu #1, default Vĩnh viễn lâu năm, WTP cao → high-stakes (S1,S7) | Export package-mix TRƯỚC. Chỉ test khi data + sau Golden Week/JLPT noise | Như Section 6 |
| 4 | **VN** | Trục thanh toán phức tạp (60% Transfer — S6); model change ít chạm store revenue | Tách 2 trục: thử đẩy annual *trong* cả Transfer lẫn IAP; cẩn trọng vì Transfer là kênh sinh viên đặc thù | % annual Transfer không tăng |

---

## 9. Risks

| # | Risk | Probability | Impact | Mitigation |
|---|------|-------------|--------|------------|
| 1 | Chuyển annual làm **giảm topline 2026** (ngược mục tiêu #1) | Trung bình–Cao | Cao | Hybrid (giữ Vĩnh viễn), test từng market, theo dõi revenue/7d, rollback rule |
| 2 | **Backlash/policy** khi đụng user đã mua Vĩnh viễn (case Notability, Apple/Google cấm gỡ tính năng đã trả) | Thấp (nếu grandfather) | Cao | **Grandfather toàn bộ** user Vĩnh viễn hiện hữu — chỉ đổi với user MỚI |
| 3 | **Retention thấp** khiến subscription LTV < one-time | Trung bình | Cao | Đo renewal trước scale; cải thiện onboarding (S10: 85,5% bỏ sau lần đầu) song song |
| 4 | Mẫu nhỏ → kết luận nhiễu (như US ~10–30 đơn/test) | Cao ở market nhỏ | Trung bình | Test ≥4–6 tuần; market lớn mới đủ significance nhanh |
| 5 | Trộn 2 trục (model vs payment channel) dẫn tới quyết định sai cho VN | Trung bình | Trung bình | Phân tích VN riêng theo từng kênh |

---

## 10. Next Steps & Handoff

**Ngay (P0):**
- → **Monetization Specialist + Product/Data:** Export package-mix (Order + Revenue by Sub Duration) cho JP, VN, TW, ID + renewal rate theo cycle. Đây là prerequisite, không phải recommendation.
- → **US:** Tiếp tục Test 3, bổ sung đo annual renewal khi đủ kỳ.

**Sau khi có data (P1):**
- → **Monetization Specialist:** Thiết kế sequential test bỏ/hạ Vĩnh viễn ở ID hoặc TW (market nhỏ trước). Áp falsification rule Section 6.
- → **Strategic Consultant (follow-up):** Khi có package-mix JP/VN, chạy lại assessment Mode A cho 2 market này — high-stakes, cần evidence đầy đủ + The Evil review.

**Decision gate cho Business Owner:**
- Trả lời câu hỏi: *Ưu tiên topline 2026 (favor one-time/Vĩnh viễn) hay xây recurring base dài hạn (favor subscription)?* — Đây là trade-off chiến lược cần leadership quyết, vì data không tự giải quyết được tension mục tiêu ngắn–dài hạn.

---

## Nguồn (Sources)

**Nội bộ (KB & Reports):**
- `knowledge-base/product/packages-pricing.md`, `knowledge-base/product/global.md`
- `knowledge-base/insights/us.md`, `knowledge-base/insights/vn.md`, `knowledge-base/strategy/global.md`
- `Reports/Business/us_business_all_20260413_pricing-test_2026-03.md`
- `Reports/Business/global_business_all_20260414_strategic-direction-update_2026-Q2.md`
- `Reports/Business/global_business_android_20260406_behavioral-onetime-vs-returning_2026-03.md`

**Industry benchmark:**
- [State of Subscription Apps 2026 — RevenueCat](https://www.revenuecat.com/state-of-subscription-apps/) · [Education](https://www.revenuecat.com/state-of-subscription-apps-2026-education/)
- [A guide to lifetime subscriptions — RevenueCat](https://www.revenuecat.com/blog/growth/lifetime-subscriptions/)
- [Subscription vs One-Time Purchase — Airbridge](https://www.airbridge.io/en/blog/subscription-vs-one-time-purchase-app)
- [In-app subscription benchmarks for Education apps — Adapty](https://adapty.io/blog/education-app-subscription-benchmarks/)
- [Education App Report 2025 — Business of Apps](https://www.businessofapps.com/data/education-app-report/)
- [Churn benchmarks education — Recurly](https://recurly.com/resources/report/churn-benchmarks-education/)
- [Notability subscription U-turn — MacRumors](https://www.macrumors.com/2021/11/03/notability-changes-subscription-strategy-outcry/) · [9to5Mac](https://9to5mac.com/2021/11/03/notability-subscription-broke-app-store-rules/)

---

*Quality gate: Signal-first (signal → question → hypothesis → evidence → option). Mỗi recommendation có evidence chain + falsification. Không gán nhãn market. ≥2 options với evidence FOR/AGAINST (4 options). Confidence hiệu chỉnh theo data quality — Low cho market thiếu package-mix. Data gaps ghi rõ là prerequisite. Cần The Evil review + Monetization data trước khi đưa lên leadership cho quyết định market lớn (JP/VN).*
