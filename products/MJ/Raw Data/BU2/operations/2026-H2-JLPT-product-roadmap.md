---
date: 2026-07-29
owner: Product Lead (Chris)
role: product
period: H2 2026 (Tháng 7 – Tháng 12)
status: Draft v1.0 — chờ BO review
sources:
  - strategy/STRATEGY_4M_2026-2028.md (v2.4 — BO ĐÃ DUYỆT)
  - data/product-wiki/jlpt-overview.md (snapshot 2026-04-09)
  - operations/quarterly/2026-Q2-JLPT-plan.md
  - operations/quarterly/2026-Q3-JLPT-marketing.md (v1.1 — BO xác nhận)
  - data/2026-Product-target-2026.md (PERE 2026 — revenue fix cứng)
  - data/03-product-current-state.md
  - data/07-goals-and-vision.md
---

# Product Roadmap — Migii JLPT · 6 tháng cuối 2026 (H2)

> **Một câu tóm tắt:** JLPT là **Cash Cow** — H2 không phải là quý "đổi mô hình", mà là quý **vá cái lỗ retention đang đánh thuế lên toàn bộ doanh thu (Trục 0)**, **bảo vệ & tối ưu margin theo mùa thi (T12)**, và **chuẩn bị nền** cho quyết định Học+Luyện Q1/2027 — trong khi KHÔNG build Học+Luyện trong H2.

---

## 0. Bối cảnh & nguyên tắc (Strategy-First)

### 0.1 Vị thế chiến lược (từ STRATEGY_4M v2.4)
- **BCG: CASH COW.** Revenue $548K (65% portfolio), niche share 36% (#1 toàn cầu). Quyết định chiến lược: **Protect margin [BO-only] + mở rộng niche (NAT-TEST, J-TEST) + multi-market**.
- **JLPT KHÔNG phải sản phẩm pilot Học+Luyện.** Pilot Depth là **HSK** (Gate 1 đánh giá Q4/2026). **Học+Luyện JLPT nằm ở Parking Lot — chờ HSK Gate 1a (Q1/2027)**. → H2 chỉ **chuẩn bị spec + content mapping**, tuyệt đối không build.
- **Trục 0 — Retention Infrastructure là prerequisite BẮT BUỘC** trước mọi đầu tư khác. D30 JLPT đang **1,84%** (target chiến lược 3%; ngưỡng Trục 0 ≥ 2,5% cuối Q3). Đây là ưu tiên P0 mà Q2 plan **chưa có task JLPT-specific nào** — H2 phải đóng gap này.

### 0.2 Ba mục tiêu H2 (theo đúng thứ tự ưu tiên)
| # | Mục tiêu H2 | Bám Trục chiến lược | Vì sao ưu tiên |
|---|---|---|---|
| **O1** | **Fix cấu trúc Retention** — đưa Trục 0 vào JLPT | Trục 0 | D30 1,84% = "thuế" lên mọi marketing dollar. Fix 1 lần, lợi mọi nơi. |
| **O2** | **Bảo vệ & tối ưu Cash Cow theo mùa thi** — CR/ARPU/margin | Protect margin | T12 là kỳ thi lớn nhất năm; T11 là tháng doanh thu đỉnh (2.332M). Phải "thu hoạch" đúng mùa. |
| **O3** | **Mở rộng niche + Multi-market + Nền dữ liệu** | Breadth + Multi-market | Reassess multi-exam (JLCT 0 traction), phục hồi US/KR, và **fix analytics iOS (CRITICAL)** để mọi quyết định có số. |

### 0.3 Nguyên tắc vận hành
1. **Fix đo lường TRƯỚC khi ship feature mới.** iOS Analytics đang tắt (`IS_ANALYTICS_ENABLED=false`) → **52,3% revenue vô hình**. Không sửa cái này thì mọi feature H2 lặp lại lỗi Q1 (không đo được impact).
2. **iOS-first** khi ROI cho phép (iOS CR 3,5% vs Android 1,02%, = 52% revenue).
3. **Theo mùa thi JLPT**: 5/7 thi → 25/8 báo điểm → T9 mở đăng ký T12 → 6/12 thi. Product ship phải khớp trigger marketing (xem [[2026-Q3-JLPT-marketing]]).
4. **Không thêm feature khi chưa dọn nợ đo lường + retention.** Cash Cow ưu tiên *depth of execution* hơn *breadth of features*.

---

## 1. Mục tiêu số H2 (OKR)

### 1.1 Doanh thu — fix cứng (nguồn PERE 2026, BO)
| | T7 | T8 | T9 | T10 | T11 | T12 | **Tổng H2** |
|---|---|---|---|---|---|---|---|
| Doanh thu (VND) | 1.567M | 1.685M | 1.925M | 1.629M | **2.332M** | 1.451M | **≈ 10.589M** |
| CR_NU target | 2,48% | 1,89% | 1,89% | 1,91% | 1,85% | **2,63%** | — |

> Logic mùa: **T11 đỉnh** (chốt đơn trước kỳ thi 6/12) → **T12 dịu** (post-exam). Product phải dồn lực CR/monetization vào **T10–T11**, và chuyển sang retention/wrap-up ở **T12**.

### 1.2 KR sản phẩm H2 (đề xuất — chờ BO chốt)
| KR | Baseline (Q1) | Target cuối Q3 | Target cuối Q4 | Nguồn ngưỡng |
|---|---|---|---|---|
| **KR-A: D30 (Android)** 🔴 | 1,84% | **≥ 2,5%** | **≥ 3,0%** | Trục 0 (v2.4) |
| **KR-B: D1** 🔴 | 19,85% | ≥ 22% | ≥ 25% | Trục 0 |
| **KR-C: DAU/MAU (JLPT)** | ~6,4%* | tách tracking + ≥ 8% | **≥ 10%** | NSM leading |
| **KR-D: TOS (phút)** 🔴 | 11,6 | ≥ 14 | ≥ 16 | JLPT overview |
| **KR-E: CR tổng** | 1,92% | ≥ 2,1% | ≥ 2,3% (đỉnh T12 2,63%) | PERE 2026 |
| **KR-F: iOS Analytics coverage** ❌ | 0% | **100% (fix xong T7)** | duy trì | Firebase audit |
| **KR-G: Hồ sơ HT served rate** 🔴 | 1,7% | ≥ 15% | ≥ 30% | LP effectiveness |

\* DAU/MAU hiện chỉ có ở mức portfolio — **KR-C tuần 1 phải tách được số riêng cho JLPT** (không có số thì không quản được).

---

## 2. Bốn luồng công việc H2 (Workstreams)

### WS0 — FOUNDATION: Đo lường & Hạ tầng (P0 — làm ngay T7)
> Không có luồng này, 3 workstream còn lại "bay mù". Đây là điều kiện tiên quyết.

| Task | Mô tả | Impact | Owner | Deadline |
|---|---|---|---|---|
| **Fix iOS Analytics** | Thêm `setAnalyticsCollectionEnabled:YES` ở AppDelegate. 1 dòng code, mở khoá 52% revenue base. | Đo được iOS | Tech | **T7 tuần 1** |
| Fix iOS Crashlytics override | Capture đầy đủ crash iOS | Quality | Tech | T7 |
| **Event tracking spec tổng** | 1 spec chuẩn cho mọi feature (naming, funnel events). Chấm dứt tình trạng feature Q1 không đo được. | Nền mọi quyết định | PM + Tech | T7 |
| **GA4 per-feature dashboard** | Adoption theo feature × level (như HSK/TOPIK đã có). Ưu tiên: Exam/Test → Learning → AI. | Biết feature nào chết | PM | T8 |
| Tách DAU/MAU riêng JLPT | Định nghĩa + dashboard NSM leading cho JLPT | KR-C | PM | T7 |

### WS1 — RETENTION INFRASTRUCTURE (Trục 0) — trọng tâm chiến lược H2
> **Đây là thay đổi lớn nhất so với Q2/Q3 plan hiện tại.** Arena + Zone tăng điểm (Q2) là *band-aid*; Trục 0 mới tạo cải thiện *cấu trúc*. D30 1,84% → 3% = mọi bet marketing hiệu quả hơn ~1,6x mà không cần thêm budget.

| Component (Trục 0) | Mô tả cho JLPT | Metric | Owner | Ship |
|---|---|---|---|---|
| **Onboarding Fix** | Goal-setting rõ ràng ngay onboarding (thi N-mấy, khi nào — 5/7 hay 6/12), progress visualization. Tận dụng Hồ sơ HT Phase 2 (đã có Đặt mục tiêu). | D1 +3–5pp | PM + UIUX | **T8** |
| **Daily Mission** | "3 nhiệm vụ mỗi ngày" (1 bài luyện + 1 mini-test + 1 từ vựng) với counter. | D7 +2–3pp | PM | **T9** |
| **Streak System** | Visual streak + milestone reward (7/30/100 ngày). | D30 +0,5–1pp | PM + UIUX | **T10** |
| **Error Notebook (SRS)** | Ghi câu/ngữ pháp sai → lặp lại có lịch (spaced repetition). Đã có `PracticeWrongDB` — build UI trên nền sẵn có. | D30 +0,5–1pp, TOS | PM + Content | **T10–T11** |
| Push Notification theo streak/mission | Nhắc streak, nhắc daily mission | D1 | PM | T9 |

> **⚠️ Câu hỏi cần BO/CTO chốt ngay T7:** Trục 0 là **platform-level** (dùng chung 3 app) hay **product-level** (mỗi app tự build)? Ai own? Đây là blocker #1 của roadmap — nếu chờ quyết định thì D30 tiếp tục kẹt.

### WS2 — PROTECT & OPTIMIZE CASH COW (theo mùa thi)
> Thu hoạch đúng mùa: post-exam T7 → score-release 25/8 → registration T9 → pre-exam peak T10–T11 → exam 6/12.

| Task | Mô tả | Metric | Owner | Ship |
|---|---|---|---|---|
| **Đề dự đoán + Đề thi thử lên App** (chu kỳ T12) | Chuyển carry-over T6. Đề dự đoán kỳ T12 là đòn CR mạnh nhất mùa cuối năm. | CR +15% TT chính | Content + PM | T7 (chuẩn bị) → **T10–T11 (release)** |
| **iOS Payment ver 3** | Android ver 3 cho significant improvement; iOS (52% rev) vẫn kẹt do bản quyền icon Apple. Gỡ ASAP. | CR iOS | PM + Tech | **T8** |
| Zone tăng điểm | Luyện top câu/dạng hay sai (carry T5). | Stickiness | PM | T7 |
| Đấu trường JLPT (Arena) | Retention event (carry T4). Đặt DƯỚI Trục 0 về ưu tiên. | Retention | PM | T7 |
| Pricing test mở rộng | Nhân bản +10% JP/KR thành công (AOV 901K→1.049K) sang TW/TH/MM qua khóa luyện tập. | ARPU | PM | T7–T9 |
| Module học ôn lý thuyết (N3–N1) | Fix "lý thuyết N3+ thin" (user research). Cũng là content nền cho Học+Luyện sau này. | TOS, CSAT | Content | **T9–T10** |
| Đề dự đoán tích hợp Web | Carry T6. Web ARPU cao. | CR Web | Tech | T8 |
| Event mùa: Sinh nhật 15/7, Báo/bói điểm 25/8, Wrap-up cuối năm | Đồng bộ campaign marketing (C2/C4/C5). | CR burst | PM | theo lịch |

### WS3 — EXPAND NICHE + MULTI-MARKET + AI
| Task | Mô tả | Metric | Owner | Ship |
|---|---|---|---|---|
| **Reassess Multi-exam** | JLCT **0 traction** (1 đơn/302 traffic sau 2 tháng). Chạy discovery từng exam (NAT-TEST/JFT/JOPT) TRƯỚC khi đổ thêm content. Quyết định: continue/pivot/kill. | Go/No-go/exam | PM | **T7 (decision)** |
| **US recovery plan** | -35,5% DT, -44,1% user, nhưng CR 5,03% (cao nhất) = mất user chứ không mất conversion. Investigate ASO/competitive/pricing. | Chặn đà giảm | PM + MKT | T7–T8 |
| **KR deepen** | Fine-tune giải thích KR (16.000 câu) + price test. SOV mới 2,4%. Khớp GTM KR (T4/2026). | CSAT KR, CR | Content | T7–T9 |
| **TW consolidate** | TW là breakthrough (CR 3,48%/7,47%, DAU/MAU best). Fine-tune giải thích TW, bỏ Login-để-Purchase. Khớp AFF scale marketing. | CR TW | Content + PM | T7–T8 |
| **AI Companion (chatbot)** | Carry T6 — chatbot hỏi đáp & giao bài. Đặt sau Trục 0 + WS0. Chỉ ship khi đo được. | TOS +10% | PM + AI | **T9–T10** |
| Audio pending (600 câu) | Gen lại — đang chờ nhân sự AI. Rủi ro CSAT KR/TW. | CSAT | Content | khi có NS |
| **Hồ sơ HT — fix funnel** | Served rate mới 1,7% dù 56K viewers. Fix discovery/onboarding popup iOS (chưa implement). | KR-G | PM | T8 |

### WS4 — CHUẨN BỊ (không build) Học+Luyện JLPT cho Gate 1a (Q1/2027)
> Chờ HSK Gate 1 (Q4/2026). H2 chỉ làm **prep** để nếu Gate 1a pass thì rollout nhanh.

| Task | Mô tả | Owner | Khi nào |
|---|---|---|---|
| Content audit Learning Path JLPT | Map nội dung Học (sơ→trung cấp) theo N5→N1 hiện có vs cần | Content | T11–T12 |
| Spec Practice Lab (AI feedback) | Thiết kế trên dữ liệu HSK pilot học được | PM | T12 |
| Theo dõi tín hiệu HSK Gate 1 | Đọc kết quả HSK Học+Luyện để quyết định | PM | T12 |

---

## 3. Timeline theo tháng (khớp mùa thi + marketing)

| Tháng | Trigger mùa thi | WS0 Foundation | WS1 Retention | WS2 Cash Cow | WS3 Niche/Market |
|---|---|---|---|---|---|
| **T7** | Post-exam (thi 5/7) · Sinh nhật 15/7 | **Fix iOS Analytics** · Event spec · tách DAU/MAU | Arena · Zone tăng điểm (band-aid) · **spec Onboarding Fix** | Chuẩn bị đề dự đoán T12 · Pricing test · Event 15/7 | **JLCT decision** · US investigate · KR/TW fine-tune |
| **T8** | 25/8 báo điểm JLPT T7 | **GA4 per-feature dashboard** | **Onboarding Fix live** (goal-setting) | **iOS Payment ver 3** · Web đề dự đoán · Event báo/bói điểm | Hồ sơ HT fix funnel · US plan · "Trượt T7→đỗ T12" |
| **T9** | Mở đăng ký thi T12 | Analytics kiện toàn | **Daily Mission live** · Push theo mission | Module lý thuyết N3–N1 (bắt đầu) | **AI Companion (bắt đầu)** · KR deepen |
| **T10** | Cao điểm ôn (pre-exam) | Đọc số WS1 vòng 1 | **Streak System** · **Error Notebook (bắt đầu)** | **Đề dự đoán T12 release** · Module lý thuyết hoàn thiện | AI Companion hoàn thiện |
| **T11** | 🔺 Đỉnh doanh thu (2.332M) | Monitor CR funnel | **Error Notebook hoàn thiện** | **Mock exam blitz · CR/pricing tối ưu tối đa** | — (freeze feature lớn, chỉ tối ưu) |
| **T12** | Thi 6/12 · post-exam | Retro H2 · số liệu Gate | Đo D30 cohort mới | Event dự đoán điểm · Wrap-up cuối năm | **WS4: prep Học+Luyện** · đọc HSK Gate 1 |

> **Feature-freeze T11:** tháng doanh thu đỉnh — **không ship feature lớn/rủi ro**, chỉ tối ưu conversion & vận hành. Ổn định > mới.

---

## 4. Phân bổ nguồn lực (theo Strategy §8.1)

- **JLPT core + AI**: 20% tổng dev resource 2026 (theo strategy).
- Trong 20% đó, đề xuất phân bổ H2: **WS1 Retention 35% · WS2 Cash Cow 30% · WS0 Foundation 15% · WS3 Niche/Market 15% · WS4 prep 5%**.
- Trục 0 (15% tổng — P0 dùng chung) cần cấp một phần cho JLPT — **phụ thuộc quyết định platform-vs-product ở WS1**.

---

## 5. Gates & điểm quyết định H2

| Gate | Thời điểm | Tiêu chí | Nếu miss |
|---|---|---|---|
| **G-A: Analytics** | Cuối T7 | iOS Analytics 100% · Event spec live | Dừng ship feature mới cho đến khi đo được |
| **G-B: JLCT/Multi-exam** | Cuối T7 | Quyết định continue/pivot/kill từng exam | Pause mọi content multi-exam |
| **G-C: Onboarding+D1** | Cuối T8 | D1 ≥ 22% sau Onboarding Fix | Root-cause onboarding trước khi làm Daily Mission |
| **G-D: Trục 0 (khớp Gate 1 chiến lược)** | Cuối Q3 (T9) | **D30 ≥ 2,5% · D1 ≥ 22% · DAU/MAU ≥ 8%** | Không chạy tiếp feature engagement; fix retention trước |
| **G-E: Mùa T12** | Cuối T11 | CR đạt đỉnh mùa · đề dự đoán T12 live | — (đã là đỉnh, retro) |
| **G-F: Học+Luyện prep** | Cuối T12 | Spec + content audit xong; đọc HSK Gate 1 | Lùi rollout JLPT Học+Luyện |

---

## 6. Rủi ro & phụ thuộc

| Rủi ro | Mức | Giảm thiểu |
|---|---|---|
| **Trục 0 chưa rõ owner (platform vs product)** — blocker #1 | 🔴 | Ép quyết định BO/CTO ngay T7. Không có → D30 kẹt cả H2. |
| iOS Analytics không fix → feature H2 lặp lỗi "không đo được" | 🔴 | 1 dòng code, làm ngay tuần 1 T7. |
| Nhân sự AI nghỉ → audio 600 câu + AI Companion trễ | 🟡 | Ưu tiên tuyển/thuê; AI Companion có thể lùi sang Q4 nếu cần. |
| Feature mùa T12 (đề dự đoán) trễ → mất đỉnh doanh thu 2.332M | 🔴 | Chuẩn bị từ T7, release T10; buffer 1 tháng. |
| Overload team: quá nhiều WS song song | 🟡 | Feature-freeze T11; đặt Trục 0 > mọi thứ; Arena/Zone hạ ưu tiên. |
| US tiếp tục giảm không kịp plan | 🟡 | Chấp nhận maintain nếu discovery cho thấy root-cause ngoài product (ASO/competitive). |

---

## 7. Alignment check vs Strategy v2.4

| Chỉ đạo chiến lược | Roadmap H2 phản hồi | ✅ |
|---|---|---|
| JLPT = Cash Cow → protect margin | O2 + feature-freeze T11 + pricing test | ✅ |
| **Trục 0 Retention là prerequisite** | WS1 đưa Trục 0 vào JLPT (đóng gap Q2) | ✅ |
| Học+Luyện JLPT chờ HSK Gate 1a (Q1/2027) | WS4 chỉ prep, không build | ✅ |
| Mở niche NAT-TEST/J-TEST | WS3 reassess trước khi đầu tư (JLCT 0 traction) | ✅ (thận trọng) |
| Multi-market: JP/TW growth, US/KR declining | WS3 KR/TW deepen + US recovery plan | ✅ |
| NSM DAU/MAU ≥ 10% | KR-C: tách + track JLPT DAU/MAU | ✅ |
| iOS = 52% revenue, ưu tiên | WS0 fix iOS Analytics + WS2 iOS Payment ver 3 | ✅ |

---

## 8. 3 việc phải làm trong tuần đầu T7 (nếu chỉ làm được 3 thứ)
1. **Fix iOS Analytics** (1 dòng code) — mở khoá 52% revenue vô hình.
2. **Ép BO/CTO chốt owner Trục 0** — blocker của toàn bộ mục tiêu D30.
3. **Quyết định JLCT/multi-exam** — dừng đổ content vào cái 0 traction.

---

## Related Documents
- [[STRATEGY_4M_2026-2028]] — Chiến lược 4M (v2.4, BO duyệt)
- [[jlpt-overview]] — Feature map & tech stack Migii JLPT
- [[2026-Q2-JLPT-plan]] — Kế hoạch Q2 (nền carry-over)
- [[2026-Q3-JLPT-marketing]] — Marketing Q3 (mùa thi & trigger)
- [[2026-Product-target-2026]] — Revenue target fix cứng
- [[2026-Q1-JLPT-lions-converted]] — LIONS Q1 (baseline metrics)
- [[2026-04-feature-effectiveness-ho-so-hoc-tap]] — Hiệu quả Hồ sơ HT

*Draft v1.0 — Lập 2026-07-29 · Chờ BO review · eUp Group BU2*
