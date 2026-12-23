---
date: 2026-04-09
owner: Product Lead (Chris)
purpose: Tóm lược feature map Migii JLPT — snapshot 2026-04-09
sources:
  - strategy/STRATEGY_4M_2026-2028.md (v2.4)
  - data/operational/product/2026-Q1-JLPT-lions-converted.md
  - operations/quarterly/2026-Q2-JLPT-plan.md
  - data/operational/research/japanese/competitors/2026-jlpt-competitors-analysis-converted.md
  - data/converted/appstore-reviews-jlpt-apps.md
  - data/converted/user-research-migii-jlpt-phong-van-nguoi-dung.md
  - data/operational/research/japanese/user-research/2026-jlpt-taiwan-user-research-converted.md
  - data/operational/research/japanese/market-research/2025-jlpt-exam-history-converted.md
  - eUp Docs Space MJ (baocao.eup.ai) — Feature, Q4/2025, Q1/2026, Q2/2026
  - eUp Docs Hồ sơ học tập Phase 1 (99811817) & Phase 2 (99812154)
  - Google Drive "Tính năng JLPT" (~50 subfolders)
audience: Team Migii JLPT (Product, BA, DevLead, Content, UIUX, MKT)
---

# Migii JLPT — Product Overview (snapshot 2026-04-09)

## 1. Executive Summary

- **Vị thế BCG**: **CASH COW** — Protect margin + expand niche. Revenue $548K (65% tổng portfolio), niche share 36% (#1 toàn cầu), margin [BO-only].
- **Lifecycle**: Late Growth → Early Maturity. Cần tìm kiếm mở rộng để tránh flatten.
- **Định vị 2026**: *"Protect margin [BO-only] + mở rộng niche (NAT-TEST, J-TEST) + multi-market 8 nước"*.
- **3 trụ cột chiến lược**: (1) Protect margin & optimize CR/ARPU; (2) Multi-exam — 5 format thi (JLPT, NAT-TEST, JFT, JOPT, JLCT); (3) Multi-market — VN, JP, KR, TW, ID, TH, MM, US.
- **Platforms**: iOS (Objective-C + Swift), Android (Java primary + Kotlin partial), Web (Angular). iOS = 52,3% revenue.
- **Ngôn ngữ UI**: 12 ngôn ngữ hỗ trợ.
- **Q1/2026 highlight**: Rev 3,3 tỷ VND (+10% YoY), CR improving 1,42% → 1,92%, nhưng **D30 stuck 1,33–1,84% 🔴**, TOS 10–11,6 phút 🔴. Rating 4,66 🟢.
- **Đánh giá cạnh tranh**: Migii #1 JLPT niche share (36%). Đối thủ chính: **MOJiTest** (CN/JP, 3,74★ — ecosystem lock-in), **JLPT Plus/Ildan** (KR, 4,6–4,7★), **Bunpro** (global push), **JLPT Test - Luyện thi** (JP/VN/ID). Migii SOV 68–94% tại VN/JP, chỉ 2,4% tại KR.

---

## 2. Feature Map — 8 nhóm

*Nguồn: eUp Docs MJ + Drive "Tính năng JLPT" (~50 folders) + LIONS Q1 + Q2 Plan.*

### 2.1 Core Learning & Content (8 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| Từ vựng N5–N1 (Kanji + nghĩa + cách đọc + bối cảnh) | Active | Content | TOS | Drive / eUp Docs |
| Ngữ pháp N5–N1 | Active | Content | Adoption | Drive / eUp Docs |
| Kanji (bộ thủ + luyện viết) | Active | Content | Usage | Drive |
| Listening Practice (audio đã gen lại ~4.000 câu Q1) | Active | Content | CSAT KR/TW | LIONS Q1 T1 |
| Lý thuyết từng dạng bài (N5/N4 rich, N3+ thin) | Active | Content | TOS | Drive / User Research |
| Lộ trình ôn thi (7 ngày cấp tốc + dài hạn) | Active | PM | Completion | eUp Docs Q4 |
| Giao diện hiện giải thích (fine-tune KR 16.000 câu, TW) | In Progress | Content | CSAT | LIONS Q1 T3 / Q2 T4 |
| Tab Ngữ pháp cho phần lý thuyết | Planned T5 | PM | TOS | Q2 Plan |

### 2.2 Assessment & Testing (9 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| Phòng thi thử (Mock exam — 5 format: JLPT, NAT-TEST, JFT, JOPT, JLCT) | Active | PM | CR, Completion | eUp Docs Feature |
| Đề dự đoán kỳ thi (T12/2025 done, T7/2026 planned) | Active | Content | CR burst tháng thi | eUp Docs Q4 / Drive |
| Đề thi thử lên App (module mới) | Planned T6 | PM | CR +15% | Q2 Plan |
| Bài test đầu vào thích ứng (adaptive, IRT model) | Done Q1 | PM | Completion 46% 🔴 | eUp Docs Feature / Hồ sơ HT |
| Phân tích lỗi sai (so sánh với người dùng khác) | Active | PM | Engagement | User Research |
| Phân tích khoảng điểm | Active | PM | Usage | eUp Docs Feature |
| Đồng bộ luyện tập (cross-device sync) | Active | Tech | Usage | eUp Docs Feature |
| Gói đề fulltest (bundle) | Done Q4 | PM | CR | eUp Docs Q4 |
| Công nghệ gen đề thi | In Progress T5 | Content | — | Q2 Plan |

### 2.3 AI & Personalization (6 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| **Hồ sơ học tập Phase 1** — AI dự đoán điểm xxx/180 + Kiểm tra đầu vào + Đề xuất học tập (Cấp bách + Lộ trình) | Done Q1 | PM | Retention, NSM | eUp Docs 99811616/99811817 |
| **Hồ sơ học tập Phase 2** — Chọn mục tiêu điểm (3 mốc) + Xác suất đạt mục tiêu + Radar 4 kỹ năng + "Cần cải thiện" auto-detect | Done Q1 | PM | Retention, NSM | eUp Docs 99812154 |
| AI dự đoán điểm (IRT model, độ tin cậy theo số bài: 1–3 Đang cải thiện, 4–8 Trung bình, 9+ Cao) | Done Q1 | Tech/AI | Accuracy | eUp Docs Feature |
| Gen giải thích AI (giải thích câu hỏi tự động) | Active | AI | Content quality | Drive 20241001 |
| Scan & Solve | Active | PM | Usage | User Research |
| **AI Companion** — Chatbot hỏi đáp & giao bài tập | Planned T6 | PM | TOS +10% | Q2 Plan |

**Chi tiết Hồ sơ học tập:** → Xem tài liệu đầy đủ: [[learning-profile-knowledge]]
- **Phase 1** (launched 16/3): Thay bottom nav Cài đặt → Hồ sơ. Profile tab = LP screen (không có funnel trung gian). Blocks: Countdown kỳ thi, User status (VIP/Free), Điểm dự đoán (Ensemble model: Statistical + Ridge, IRT 3PL adaptive test 15-25 câu), Kiểm tra trình độ, Đề xuất (Cấp bách + Lộ trình). 17 events tracking.
- **Phase 2** (launched 26/3): Bổ sung màn Đặt mục tiêu (3 mốc điểm theo level). Xác suất đạt mục tiêu — formula logistic: `pass% = f(predicted, target, confidence)` (≥70% xanh, <70% đỏ). Biểu đồ radar 4 kỹ năng vs mục tiêu. Auto-detect kỹ năng yếu nhất → "Cần cải thiện". 14 events mới + 7 Business Rules.
- **Prediction cập nhật khi hoàn thành**: Placement Test + Full Test + Mini Test. **⚠️ Skill Test KHÔNG tính vào prediction.**
- **Confidence Level**: 1-3 tests = Đang cải thiện, 4-8 = Trung bình, 9-10 = Cao (chỉ đếm Placement + Full + Mini).
- **Kết quả Apr 2-25** (BQ verified): LP viewers 56,269 (+24.9%), served users chỉ 939 (1.7%) 🔴. Placement completion 44.8% (lên từ 17.6%) 🟢. CTA CTR 53.8% 🟢. Platform parity: 2/5 bugs đã fix, iOS onboarding popup vẫn chưa implement ❌.
- **Metrics chi tiết**: xem [[2026-04-feature-effectiveness-ho-so-hoc-tap]]

### 2.4 UI/UX & Localization (7 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| Fine-tune giải thích tiếng Hàn (16.000 câu) | In Progress T4 | Content | CSAT KR | LIONS Q1 T3 / Q2 T4 |
| Fine-tune giải thích tiếng TW | Planned T4 | Content | CSAT TW | Q2 Plan |
| Cải thiện ngôn ngữ App KR/TW (giảm lỗi giao diện) | Done Q1 | PM | CSAT TW 4,27→4,33; KR 4,2→4,23 | LIONS Q1 T1 |
| UX Payment A/B Test (Android ver 3 significant improvement) | Done Q1 | PM | CR | LIONS Q1 T1 |
| UI Home theo yếu tố văn hóa | Done Q4 | UIUX | D1 | eUp Docs Q4 / Drive |
| Paywall redesign | Done Q4 | UIUX | CR | eUp Docs Q4 |
| Web responsive update | In Progress T4 | PM | — | Q2 Plan |

### 2.5 Monetization & Pricing (7 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| Logic Premium (Store Google/Apple + Admin + Event activation) | Active | Tech | — | eUp Docs Feature |
| A/B Test tăng giá +10% (JP & KR thành công, AOV 901K → 1.049K) | Done Q1 | PM | ARPU | LIONS Q1 T1 |
| FlexZone (thêm luồng chuyển đổi) | Done Q1 | PM | CR — inconclusive | LIONS Q1 T1 / eUp Docs Q1 |
| Test Khóa luyện tập KR/TH/MM | In Progress T4 | PM | CR +5% | Q2 Plan |
| Khóa giải thích câu khó TW | In Progress T4 | PM | CR +5% | Q2 Plan / eUp Docs Q2 |
| Bỏ Login để Purchase (TW, US) | Planned T4 | PM | CR | Q2 Plan |
| Logic bỏ giảm giá chuyển khoản tại Nhật | Done Q2 | PM | ARPU | eUp Docs Q2 |

### 2.6 Engagement & Events (8 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| **Đấu trường JLPT (Arena)** | Planned T4 | PM | Retention +10% | Q2 Plan |
| **Zone tăng điểm** (luyện top câu/dạng hay sai) | Planned T5 | PM | Stickiness | Q2 Plan |
| Event báo điểm JLPT (troll) | Done Q1 | PM | CR — **Không đạt** (NU tăng nhưng CR giảm) | LIONS Q1 T1 |
| Event bói điểm sau thi | Done Q4 | PM | Engagement | eUp Docs Q4 / Drive |
| Event Ramadan (Indo) | Done Q1 | PM | CR +40–50% Indo — unattributable | LIONS Q1 T2 |
| Event sinh nhật + Wrap-up | Done Q4 | PM | Engagement | Drive |
| Push Notification tối ưu | Done Q4 | PM | D1 | eUp Docs Q4 |
| In-app survey / CSAT | Active | PM | CSAT | Drive 20241122 / 20250828 |

### 2.7 Multi-Exam & Sub-Products (5 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| JLCT (đề thi cho Indonesia) | Done Q1 — **0 traction** (1 đơn / 302 traffic) 🔴 | PM | CR Indo | LIONS Q1 T2 |
| JOPT (Japan Occupational Proficiency Test) | Active | PM | Usage | eUp Docs Migii_JOPT / Drive |
| JFT (Japan Foundation Test) | Active | Content | — | Drive 20250609 |
| NAT-TEST expansion | Planned | Content | — | Strategy |
| Web JOPT (event tracking) | Done Q2 | Tech | — | eUp Docs Q2 |

### 2.8 Technical & Web (8 features)

| Feature | Status | Owner | Metric | Source |
|---|---|---|---|---|
| Web JLPT responsive | In Progress T4 | PM | — | Q2 Plan |
| Cải thiện giao diện Web | Planned T5 | PM | — | Q2 Plan |
| Tích hợp đề dự đoán cho Web | Planned T6 | PM | — | Q2 Plan |
| Hệ thống báo cáo hành vi user (admin) | Planned T5 | PM | — | Q2 Plan |
| Refactor API QR chuyển khoản | Done Q1 | Tech | — | eUp Docs Q1 |
| Refactor API virtualBill | Done Q1 | Tech | — | eUp Docs Q1 |
| Lưu vết mã AFF (affiliate tracking) | Done Q1 | PM | — | eUp Docs Q1 |
| Bunpro copyright resolution | In Progress | PM | Legal risk | LIONS Q1 T1 |

---

## 3. Roadmap Timeline (Now / Next / Later)

### Now — T4/2026
1. Đấu trường JLPT (Arena) — Retention +10%
2. Cải thiện Hồ sơ học tập (dự đoán điểm + xác suất + feedback) — NSM
3. Test khóa luyện tập KR/TH/MM — CR +5%
4. Fine-tune giải thích KR (16.000 câu) — CSAT KR
5. Fine-tune giải thích TW — CSAT TW
6. Bỏ Login để Purchase (TW, US) — CR
7. Khóa giải thích câu khó TW — CR +5%
8. Web responsive — Tech

### Next — T5/2026
1. Zone tăng điểm (luyện câu/dạng hay sai) — Stickiness
2. Công nghệ gen đề thi — Content pipeline
3. Hệ thống báo cáo hành vi user (admin) — Ops
4. Cải thiện giao diện Web — UX
5. Bổ sung tab Ngữ pháp lý thuyết — Content

### Later — T6–T12/2026
- **T6**: Đề dự đoán + đề thi thử lên App (CR +15%), Module học ôn lý thuyết, Web tích hợp đề, AI Companion chatbot (TOS +10%)
- **T7+**: Học+Luyện JLPT — **chờ HSK Gate 1a** (Q1/2027)

### Parking Lot
- **Học+Luyện JLPT** (Learning Path + Practice Lab) — chờ HSK Depth Pilot pass Gate 1 (Q4/2026) ⏸️
- **Gamification suite** (Daily Mission, Streak, Leaderboard) — chờ Trục 0 Retention Infrastructure ⏸️
- **AI nói** (speaking practice) — chờ AI speech tech mature ⏸️
- **Community Hub** — chờ TOPIK triển khai trước ⏸️

---

## 4. Monetization & Premium Model

| Tầng | Nội dung | Ghi chú 2026 |
|---|---|---|
| Free | Core learning cơ bản, giới hạn đề và luyện tập | Funnel — đang test khóa thêm luyện tập (T4) |
| **Premium** (Lifetime / 1y / 6m / 3m) | Full tests + unlock tất cả nội dung + giải thích chi tiết | Logic: gói vĩnh viễn ưu tiên > gói hết hạn xa nhất |
| **Multi-exam add-on** | JLCT, JOPT, JFT, NAT-TEST | JLCT pilot thất bại (0 traction) — cần reassess |
| **Price testing** | +10% JP/KR thành công (AOV 901K → 1.049K) | Tiếp tục test KR/TH/MM qua khóa luyện tập (T4) |

**Key insights:**
- ARPU ~750K VND ổn định qua Q1, không sụt dù tăng giá 10% tại JP & KR
- FlexZone (conversion zone) chưa cho kết quả đo lường được
- Đang test 2 hướng mới: khóa luyện tập (KR/TH/MM) và khóa giải thích câu khó (TW) để tìm willingness-to-pay signal

---

## 5. Metrics Snapshot Q1/2026

### 5.1 Tổng hợp theo tháng

| Chỉ số | Target | T1 | T2 | T3 | Trend | 🚦 |
|---|---|---|---|---|---|---|
| Doanh thu (VND) | ~1,33 tỷ | 974M | 1.009B | 1.317B | ↑ Improving | 🟡 |
| CR | 1,64% | 1,42% | 1,57% | 1,92% | ↑ Improving | 🟡 |
| ARPU | ~760K | 749K | 750K | 756K | → Stable | 🟢 |
| D1 | 35% | 18,07% | 19,15% | 19,85% | ↑ Slow | 🔴 |
| D7 | 10% | 4,38% | 4,66% | 5,37% | ↑ Slow | 🔴 |
| D30 | 3% | 1,33% | 1,54% | 1,84% | ↑ Below target | 🔴 |
| TOS (phút) | 18 | 10,13 | 11,49 | 11,60 | ↑ Below target | 🔴 |
| Rating | 4,7 | 4,67 | 4,66 | 4,66 | → Stable | 🟢 |
| LTV/CAC | — | 5,07 | 4,64 | 4,40 | ↓ Declining | 🟡 |

### 5.2 Breakdown theo thị trường (T3/2026 — từ LIONS + Marketing review)

| Thị trường | Signal | CR T3 | Trend YoY | 🚦 |
|---|---|---|---|---|
| JP | Growth driver #1 | 2,00% | +38,7% DT | 🟢 |
| TW | Breakthrough — DAU/MAU 6,85% (best) | 3,48% (best) | +66,6% DT | 🟢 |
| ID | Scale potential (Android heavy) | 0,87% | +19,8% DT | 🟡 |
| VN | Stable base | 1,93% | +7,5% DT | 🟢 |
| US | Declining — no action plan | 5,03% | -35,5% DT | 🔴 |
| KR | Declining — localization in progress | 1,38% | -28,8% DT | 🔴 |

---

## 6. Vấn đề cần giải quyết

| Vấn đề | Mức | Giải pháp đang triển khai |
|---|---|---|
| **D30 1,33–1,84% vs target 3%** | 🔴 | Đấu trường + Zone tăng điểm + Hồ sơ HT (Q2). Nhưng Trục 0 Retention Infrastructure (Daily Mission, Streak, SRS) chưa có task cụ thể cho JLPT |
| **Event tracking thiếu** — nhiều feature Q1 không đo lường được (AI dự đoán, Hồ sơ HT) | 🔴 | Q2 bổ sung event nhưng chưa có tracking spec tổng |
| **JLCT zero traction** (1 đơn / 302 traffic sau 2 tháng) | 🔴 | Tiếp tục pilot Q2 — cần reassess |
| **US -35,5% DT, -44,1% user** — không có action plan | 🔴 | Không có task Q2 nào address |
| **KR -28,8% DT, -40,9% user** | 🔴 | Fine-tune giải thích KR + price test. SOV chỉ 2,4% |
| **Hồ sơ HT completion 46%** (< target 50%) | 🟡 | Cải thiện T4 (thêm dự đoán xác suất, feedback) |
| **LTV/CAC giảm** (5,07 → 4,40) | 🟡 | Price increase giúp nhưng ME/RE tăng (15,9% → 21,7%) |
| **Audio pending** — 600 câu cần gen lại (AI dev nghỉ) | 🟡 | Chờ nhân sự AI |
| **Bunpro copyright risk** | 🟡 | Đang trao đổi luật sư, risk đánh giá thấp |
| **Lý thuyết N3–N1 thin** (user research: N5/N4 nhiều, N3+ ít) | 🟡 | Module học ôn lý thuyết planned T6 |

---

## 7. Alignment vs Strategy v2.4

| Strategy Direction | Roadmap Status | Alignment |
|---|---|---|
| JLPT = Cash Cow → Protect margin [BO-only] | Q2 focus pricing tests + CR optimization | ✅ Aligned |
| Expand niche (NAT-TEST, J-TEST) | JLCT launched Q1 nhưng 0 traction | ⚠️ Cần reassess multi-exam strategy |
| Trục 0 Retention Infrastructure (Daily Mission, Streak, SRS, Onboarding Fix) | Không có task JLPT-specific cho Trục 0 trong Q2 | 🔴 Gap — dependency chưa rõ |
| Trục 1 Depth: Học+Luyện rollout JLPT 2027 | Parking lot — chờ HSK Gate 1a | ✅ Đúng sequence |
| Multi-market: JP/TW growing, US/KR declining | JP +38,7%, TW +66,6% 🟢; US -35,5%, KR -28,8% 🔴 | ⚠️ Không có action plan cho declining markets |
| TW budget tăng 22% (v2.4 D14) | TW performance tốt nhất (CR 3,48%, DAU/MAU 6,85%) | ✅ Justified |
| NSM: DAU/MAU ≥ 10% | Hiện 6,4% toàn portfolio — chưa có per-product tracking | ⚠️ Cần tách DAU/MAU cho JLPT |

---

## 8. Gaps & Open Questions

1. **Trục 0 Retention Infrastructure chưa rõ cho JLPT**: Strategy yêu cầu Daily Mission, Streak System, Onboarding Fix, Error Notebook (Q2/2026) nhưng Q2 JLPT plan không có task nào cho các component này. Đây là platform-level hay product-level? Ai own?

2. **Feature engagement data thiếu**: TOPIK có adoption % (30% luyện thi), HSK có GA4 per-feature per-level. JLPT không có equivalent — không thể đánh giá feature nào đang underperform.

3. **US market decline không có plan**: -35,5% DT YoY, -44,1% user. Không có task Q2 nào address. Cần hiểu root cause (competitive? pricing? discovery?).

4. **Multi-exam strategy unclear**: JLCT 0 traction sau 2 tháng. NAT-TEST, JFT, JOPT đã có content nhưng không có growth/monetization task. Cần quyết định: continue pilot hay pivot?

5. **Event tracking fragmented**: Phase 1 Hồ sơ HT có 17 events, Phase 2 thêm 12 events. Nhưng nhiều feature Q1 (AI dự đoán, FlexZone) không đo lường được do event thiếu. Cần tracking spec tổng.

6. **Drive "Tính năng JLPT" có ~50 folders nhưng eUp Docs chỉ có ~30 pages**: Nhiều features từ 2024–2025 (CDP, Monet, Order dashboard, Logic đăng nhập) không có trên eUp Docs. Documentation gap.

7. **Competitive feature scoring chưa có**: TOPIK có feature mapping score (FunPik 3,375 vs Migii 2,9375). JLPT chỉ có market-by-market competitor tracking, không có feature-level scoring matrix.

8. **iOS Payment ver 3 pending**: Android đã chuyển sang ver 2 (ver 3 significant improvement), nhưng iOS giữ nguyên do vấn đề bản quyền icon Apple. iOS = 52% revenue — cần fix.

---

## 9. Khuyến nghị

1. **Fix event tracking TRƯỚC khi launch feature mới**: Không thể đo Hồ sơ HT hay AI dự đoán impact. Q2 features (Arena, Zone tăng điểm) sẽ gặp cùng vấn đề nếu không fix.

2. **Làm rõ Trục 0 Retention Infrastructure cho JLPT**: D30 1,84% là critical metric cho Cash Cow. Các feature Q2 (Arena, Zone) là band-aid — cần Daily Mission + Streak + SRS (Trục 0) mới tạo structural improvement.

3. **Reassess multi-exam strategy**: JLCT 0 traction sau 2 tháng. Trước khi đầu tư thêm NAT-TEST/JFT content, cần validate demand signal. Đề xuất: pause JLCT expansion, chạy discovery research cho từng exam type.

4. **Tạo action plan cho US market**: -35,5% revenue decline ở thị trường có CR 5,03% (cao nhất) là tín hiệu mất user, không mất conversion. Cần investigate: ASO? competitive displacement? pricing?

5. **Build feature engagement tracking (GA4 per-feature)**: Không có data này thì mọi product decision đều dựa trên gut feeling. Ưu tiên: Exam/Test features → Learning features → AI features.

6. **Expedite iOS Payment ver 3**: iOS = 52% revenue. Android ver 3 cho thấy significant improvement. Fix copyright issue với Apple ASAP.

7. **Đồng bộ eUp Docs ↔ Drive**: ~20 feature folders trên Drive không có trên eUp Docs. Team cần quy trình: mỗi feature phải có page trên eUp Docs (single source of truth cho specs).

---

## 10. Tech Stack & Architecture (từ source code review 2026-04-10)

### 10.1 Tổng quan platforms

| | Android | iOS |
|---|---|---|
| **Ngôn ngữ chính** | Java (~90%), Kotlin (một phần) | Objective-C + Swift (mixed) |
| **Architecture** | MVVM + Dagger Hilt DI | MVVM/MVC hybrid |
| **UI** | Fragment-based + ViewBinding + DataBinding | UIKit + Storyboard + SnapKit |
| **Network** | Retrofit2 + OkHttp3 + RxJava2 | Alamofire + RxSwift |
| **Database local** | SQLite DAOs (raw, không dùng Room) | CoreData (MyTestData) |
| **Reactive** | RxJava2 + LiveData | RxSwift + didSet observers |
| **DI** | Dagger Hilt | Không DI framework |
| **Ads** | AdMob + AppLovin + Chartboost + FB AN + Fyber | GoogleMobileAds + AppLovin + Chartboost + FB AN |
| **IAP** | Google Play Billing Library | StoreKit |
| **Analytics** | Firebase (Analytics, Crashlytics, Performance, RemoteConfig, FCM) | Firebase (tương tự) |
| **ML / OCR** | Google ML Kit (Text Recognition Japanese) | MLKit Text Recognition Japanese |
| **WebView** | — | WKWebView (grammar lessons, JS bridge) |
| **Animation** | — | Lottie (Splash), UIView.animate |
| **Theme** | — | YYTheme (day/night mode) |
| **Version** | 5.4.1 / build 333 (compileSdk 36, targetSdk 35, minSdk 23) — branch `main` | — |
| **Flutter module** | jlpt_flutter/ (embedded — hybrid) | Không có |
| **Localization** | 14 ngôn ngữ (VI, EN, JA, ZH, ES, FR, DE, KO, ID, RU, PT, MY...) | Tương tự |

### 10.2 Backend & API

| Endpoint | Mục đích |
|---|---|
| `v2.migii.net` | Production API chính |
| `v2-test.migii.net` | Staging / test |
| Mazii API | Dictionary / vocabulary service |
| Firebase | Auth, Analytics, Crashlytics, RemoteConfig, FCM |

### 10.3 Database local (SQLite / CoreData)

| Database | Chức năng |
|---|---|
| QuestionDB | Đề thi, câu hỏi, đáp án |
| WordJSONDB | Từ điển từ vựng (full-text search) |
| TheoryDB | Nội dung lý thuyết / bài học |
| GrammarAnalyzerDB | Phân tích ngữ pháp |
| PracticeWrongDB | Lịch sử câu trả lời sai |
| TypePracticeDB | Bài luyện tập theo loại |
| CacheTheoryDB | Cache bài lý thuyết offline |
| WordReviewDB | Từ vựng đã bookmark |
| TakNoteDB | Ghi chú người dùng |

### 10.4 Technical debt đáng chú ý

- **Mix Java/Kotlin** (Android): ~90% Java, migration sang Kotlin chưa hoàn tất
- **Mix Objective-C/Swift** (iOS): codebase legacy, chuyển dần sang Swift
- **Flutter module embed** trong Android (`jlpt_flutter/`): hybrid approach bất thường
- **SQLite raw** (Android): không dùng Room ORM — một số Activity cũ access DB trực tiếp (bypass ViewModel)
- **EventBus** (Android): inter-component communication qua event bus thay vì reactive streams

### 10.5 Observability & Analytics (từ Firebase Audit 2026-04-11 — branch `main`)

| Issue | Platform | Severity | Chi tiết |
|---|---|---|---|
| **iOS Analytics disabled** | iOS | 🔴 **CRITICAL** | `IS_ANALYTICS_ENABLED = false` trong `GoogleService-Info.plist`, **không có** `setAnalyticsCollectionEnabled:YES` override ở app level. iOS = **52,3% revenue** → hơn nửa user base invisible. Fix: thêm 1 dòng trong AppDelegate |
| **iOS Crashlytics** | iOS | 🟡 High | Không tìm thấy app-level Crashlytics override — iOS crashes có thể không được capture đầy đủ |
| **Android Analytics** | Android | ✅ Working | `AnalyticsHelper.logEvent()` active, Android mặc định enabled |
| **Android Crashlytics** | Android | ✅ Working | `crashlyticsCollectionEnabled: true` trong `app/build.gradle` release build type |
| **Facebook Tracking** | Android | ✅ Active | `logEventFaceBook()` trong BaseActivity — JLPT Android duy nhất trong 3 apps có Facebook tracking active |
| **Branch strategy** | Tất cả | ⚠ Lưu ý | `production` là default branch cũ (v4.0.7). Branch phát hành thực tế: `main` (Android v5.4.1). `develop` là dev branch. Code review 2026-04-10 đã review `production` — findings có thể không reflect version mới nhất |

> Xem chi tiết: [[2026-04-11-firebase-audit-cross-app]] — Section 6.4

---

## 11. App Feature Flows (từ source code review 2026-04-10)

### 11.1 Onboarding Flow

**Android:**
```
App Launch → SplashActivity (check first-time)
  ├─ First-time → OnboardingActivity
  │   └─ Chọn ngôn ngữ → Intro screens → SigninActivity (Google Sign-In)
  │      → Chọn level (N5–N1) → MainActivity
  └─ Returning → MainActivity (direct)
```

**iOS (8-screen state machine — POS_OBD enum):**
```
SplashVC (Lottie animation) → check isFirstOpenApp()
  ├─ First-time → OnboardingVC:
  │   1. VIEW_LANGUAGE — chọn ngôn ngữ giao diện
  │   2. VIEW_START — giới thiệu app
  │   3. VIEW_REMIND_1 — nhắc nhở tính năng 1
  │   4. VIEW_REMIND_2 — nhắc nhở tính năng 2
  │   5. VIEW_LOGIN_REVIEW — gợi ý đăng nhập
  │   6. VIEW_REGISTER — đăng ký tài khoản
  │   7. VIEW_LOGIN — đăng nhập (Google Sign-In)
  │   8. VIEW_LEVEL — chọn trình độ JLPT (N5–N1)
  │   → TabBarVC
  └─ Returning → TabBarVC (direct)
```

### 11.2 Main Tab Structure

| Tab | Android (Fragment) | iOS (ViewController) | Chức năng |
|---|---|---|---|
| 1 | PracticeFragment | TrainVC | Luyện tập theo kỹ năng |
| 2 | — | RoadmapVC | Lộ trình học theo ngày |
| 3 | ExamHomeFragment | JLPTVC | Phòng thi thử JLPT/NAT |
| 4 | — | PremiumNewVC | Gói Premium + IAP |
| 5 | SettingFragment | SettingNewsVC | Cài đặt + tài khoản |

> Android và iOS có cấu trúc tab hơi khác nhau. iOS tách riêng tab Roadmap + Premium.

### 11.3 Practice Tab (Luyện tập)

```
TrainVC / PracticeFragment
├── Hiển thị progress 4 kỹ năng:
│   ├── Vocabulary (N5→N1)
│   ├── Grammar
│   ├── Reading
│   └── Listening
├── Practice History — danh sách bài đã làm
├── Exam History — lịch sử thi thử
├── Recommendation Engine — đề xuất bài tập
├── Note Community — ghi chú cộng đồng
├── FlexZone Certificate — chứng nhận event
└── → PracticeTypeActivity/VC (chọn kỹ năng)
    → PracticeQuestionActivity/VC (làm bài)
    → ResultPracticeActivity/VC (kết quả + sai/đúng)
```

### 11.4 Roadmap Tab (Lộ trình — iOS)

```
RoadmapVC — 8 states (TypeScreen enum):
├── INTRODUCE_SCREEN — giới thiệu lộ trình
├── ENTRANCE_SCREEN — kiểm tra đầu vào
├── DAILY_SCREEN — bài hàng ngày
├── DETAIL_SCREEN — chi tiết bài học
├── LOAD_DATA_SCREEN — tải dữ liệu
├── CHANGE_DAY — chuyển ngày
└── REWARD_OBJECT_ROUTE — phần thưởng hoàn thành
```
Animated transitions 0.3s giữa các state. Persistence qua CoreData.

### 11.5 Exam Tab (Phòng thi thử)

```
JLPTVC / ExamHomeFragment
├── JLPT: N5, N4, N3, N2, N1
├── NAT: Q1, Q2, Q3, Q4, Q5
└── Flow thi thử:
    ListTestActivity → danh sách đề thi
    → PrepareTestActivity → xác nhận bắt đầu
    → JLPTTestActivity (có timer, chia theo part)
      └── JLPTTestOneFragment (từng câu hỏi)
          ├── PartNew[] (Part 1–4)
          │   └── Question[] → QuestionContent + Answers + Explanation
    → AllAnswerSkillTestActivity (review toàn bộ đáp án)
    → ResultTestActivity (điểm + phân tích)
    → OverViewResultTestEvaluateActivity (thống kê chi tiết)
```

**Data model đề thi:**
```
Questions (root)
└── PartNew[] (Part 1–4)
    ├── PartContent (nội dung phần thi)
    └── Question[]
        ├── QuestionContent (câu hỏi)
        ├── Answer options (đáp án A/B/C/D)
        └── Explanation (giải thích)
```

**Online Exam (có giám sát):**
```
PrepareOnlineTestActivity → SeatingRoomActivity (phân phòng)
→ JLPTOnlineExamActivity (làm bài) → ResultOnlineTestActivity
```

**Competency Assessment (đánh giá năng lực):**
```
PrepareTestEvaluateActivity → TestEvaluateActivity
→ ResultTestEvaluateActivity → gợi ý học tập cá nhân hóa
```

### 11.6 Theory (Lý thuyết)

```
TheoryVC / TheoryFragment
├── 4 trang: Kanji | Vocab | Grammar | Enhancement
├── TheoryStatus: .all (xem tất cả) | .save (đã lưu)
├── Search + Premium locking
└── Sub-flows:
    ├── GameTheoryVC — 5 game types:
    │   ├── idGame 0: Define Game (4 câu/batch, chọn nghĩa đúng)
    │   ├── idGame 1: Choose Word (4 options ngẫu nhiên)
    │   ├── idGame 2: Speaking Game (phát âm)
    │   ├── idGame 3: Writing Game (SVG hướng dẫn nét viết Kanji)
    │   └── idGame 4: Combined Test (Define + ChooseWord → kết quả %)
    ├── GrammarTheoryVC — bài ngữ pháp qua WKWebView
    │   ├── Sections: Structure, About, Caution, Synonyms, Examples, Fun Fact
    │   ├── Theme-aware CSS (day/night mode)
    │   └── Audio playback cho ví dụ câu
    ├── KanjiTheoryVC — chi tiết Kanji (bộ thủ, nét, nghĩa)
    ├── TheoryFlashcardVC — flashcard ôn tập
    └── DetailWordSearchVC — tra từ chi tiết
```

### 11.7 Dictionary (Từ điển)

```
SectionDictVC / DictActivity
├── 3 tabs: Vocabulary | Kanji | Sentence
├── Full-text search (WordJSONDB)
├── History dialog (lịch sử tra cứu)
├── Camera Translation:
│   └── CustomCameraVC (Google ML Kit OCR tiếng Nhật)
│       → Scan text → Kết quả tra từ tự động
└── Chi tiết từ: DetailWordActivity/VC
    ├── Nghĩa, cách đọc, bối cảnh
    ├── Ví dụ câu + audio
    ├── Bookmark / Save
    └── Từ liên quan
```

### 11.8 Premium

```
PremiumNewVC (iOS tab riêng) / trong Settings (Android)
├── 4 gói SKU:
│   ├── PREMIUM_LIFE_TIME (trọn đời)
│   ├── PREMIUM_1YEAR (1 năm)
│   ├── PREMIUM_MONTH_6_V2 (6 tháng)
│   └── PREMIUM_3MONTH (3 tháng)
├── Strikethrough giá gốc + voucher labels
├── StoreKit (iOS) / Play Billing (Android)
└── isPremium state → refresh UI toàn app (unlock nội dung)
```

### 11.9 Settings

```
SettingNewsVC / SettingFragment — 4 sections, 23+ options:
├── Account — đăng nhập, profile, đồng bộ cross-device
├── Setting App — ngôn ngữ, theme day/night, font size, notification
├── Premium — upgrade, restore purchases
├── Support — feedback, rate app, share, FAQ
└── Other — about, terms of service, privacy policy
```

### 11.10 Beginner Mode (Hiragana/Katakana)

```
IntroduceBeginnerActivity → giới thiệu bảng chữ
→ AlphabetUnitActivity → học từng ký tự (phát âm + nét viết)
→ QuestionsAlphabetActivity → quiz kiểm tra
→ CompleteAlphabetActivity → xem lại toàn bộ bảng
→ SummaryAlphabetActivity → kết quả tổng kết
```

---

## 12. Design Resources

| Resource | Link | Ghi chú |
|---|---|---|
| **Figma Master File** | [Migii JLPT Design](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/) | File thiết kế chính — 42 pages, 22 có content |
| Onboarding | [Page 0:1](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=0-1) | Đăng nhập, Đăng ký, Hỗ trợ, Quên mật khẩu |
| Home | [Page 3723:35961](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=3723-35961) | Home screen, Tabbar, Level Icon, Background |
| Payment | [Page 3860:25630](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=3860-25630) | Thanh toán multi-country (VN, JP, KR, ID, TH) |
| Premium | [Page 6530:32564](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=6530-32564) | Premium landing page |
| Page to Payment | [Page 10227:115857](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=10227-115857) | Paywall entry từ xem giải thích |
| FlexZone | [Page 7070:2](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=7070-2) | Key Screen, Premium User, Free User |
| Hồ sơ học tập | [Page 7909:94](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=7909-94) | Wireframe, Light/Dark mode, AI prediction |
| Lộ trình cấp tốc | [Page 5062:19584](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=5062-19584) | 7-day intensive learning path |
| Khóa luyện tập | [Page 9944:200028](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=9944-200028) | Practice lock + upsell |
| Từ Vựng | [Page 128:9526](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=128-9526) | 6 sections: Kanji, Hiragana, Đồng nghĩa... |
| Ngữ pháp | [Page 2573:92657](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=2573-92657) | 4 sections: Dạng, Thành lập câu, Theo đoạn... |
| Đọc hiểu | [Page 2573:97331](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=2573-97331) | 4 sections: Ngắn, Trung bình, Tìm thông tin... |
| Nghe hiểu | [Page 2573:97330](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=2573-97330) | 5 sections: Chủ đề, Diễn đạt, Điểm chính... |
| Ghi chú | [Page 2291:24180](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=2291-24180) | Note-taking flow |
| Bảng câu hỏi | [Page 2573:97332](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=2573-97332) | Answer sheet / question board |
| Dự đoán đề thi | [Page 3747:49032](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=3747-49032) | Flow VN + Flow Other Country |
| Free Trial | [Page 1355:1873](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=1355-1873) | Premium trial flow |
| Xem điểm JLPT (Troll) | [Page 7481:14264](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=7481-14264) | Event xem điểm |
| Bói điểm | [Page 764:20904](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=764-20904) | Event bói điểm sau thi |
| Feedback điểm thi | [Page 2048:27601](https://www.figma.com/design/jZzemvckKgePVdsTBE2U9A/?node-id=2048-27601) | Feedback + Master Screen |

> **Figma file key**: `jZzemvckKgePVdsTBE2U9A`
> Dùng key này với Figma MCP tools (`get_metadata`, `get_design_context`, `get_screenshot`) để review thiết kế tự động.

---

## Sources

**Repo:**
- [[STRATEGY_4M_2026-2028]] — Chiến lược 4M 2026-2028 (v2.4)
- [[2026-Q1-JLPT-lions-converted]] — LIONS Report Q1/2026
- [[2026-Q2-JLPT-plan]] — Kế hoạch Q2/2026
- [[2026-jlpt-competitors-analysis-converted]] — Phân tích đối thủ 2026
- [[competitor-jlpt-baocao]] — Báo cáo đối thủ chi tiết
- [[appstore-reviews-jlpt-apps]] — App Store reviews 10 apps (1.809 reviews)
- [[user-research-migii-jlpt-phong-van-nguoi-dung]] — Phỏng vấn người dùng
- [[2026-jlpt-taiwan-user-research-converted]] — Nghiên cứu user Taiwan
- [[2025-jlpt-exam-history-converted]] — Lịch sử thí sinh JLPT 2013–2022
- [[jlpt-report-converted]] — Sensor Tower industry data
- [[241021_bom_migii-jlpt_competitors-research-converted]] — Competitor research tổng hợp

**eUp Docs (baocao.eup.ai — Space MJ):**
- Feature: Dự đoán điểm thi, Logic Premium, Phòng thi thử, Phân tích khoảng điểm, Bài test đầu vào, Đồng bộ luyện tập
- Q1/2026: FlexZone PRD, Hồ sơ học tập (Phase 1 — [99811817](https://baocao.eup.ai/dashboard/docs/spaces/migii-jlpt) (page cũ: 99811817), Phase 2 — [99812154](https://baocao.eup.ai/dashboard/docs/spaces/migii-jlpt) (page cũ: 99812154)), Event báo điểm, Khóa luyện tập
- Q2/2026: Khóa giải thích TW, Logic bỏ giảm giá JP
- Q4/2025: UI Home văn hóa, Paywall redesign, Lộ trình 7 ngày, A/B test giá, Đề dự đoán T12

**Google Drive:** Folder "Tính năng JLPT" (~50 subfolders, Sep 2024 — Mar 2025)

---

## Related Documents

- [[topik-overview]] — Migii TOPIK feature map 2026
- [[hsk-overview]] — Migii HSK feature map 2026
- [[migii-overview]] — Portfolio overview
- [[STRATEGY_4M_2026-2028]] — Chiến lược 4M 2026-2028
- [[2026-Q2-JLPT-plan]] — Kế hoạch Q2/2026 JLPT
- [[2026-Q1-JLPT-lions-converted]] — LIONS Report Q1/2026
- [[2026-jlpt-competitors-analysis-converted]] — Phân tích đối thủ
- [[user-research-migii-jlpt-phong-van-nguoi-dung]] — User research
- [[2026-jlpt-taiwan-user-research-converted]] — Taiwan user research
- [[learning-profile-knowledge]] — Kiến thức LP: kiến trúc, scoring model, IRT, confidence, corrections
- [[2026-04-feature-effectiveness-ho-so-hoc-tap]] — Báo cáo hiệu quả LP (BQ + GA4, cập nhật 26/4)
- [[00-REVIEWS-INDEX]] — Tổng hợp đánh giá App Store đối thủ (44 file, JLPT/HSK/TOPIK)
