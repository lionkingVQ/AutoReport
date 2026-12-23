# Product Plan H2/2026 — Migii TOPIK (T5-T12)

**Last updated**: 08/04/2026
**Owner**: Product Owner (PO)
**Review cycle**: Monthly
**Phiên bản**: v1.0

---

## 1. Overview & Executive Summary

### 1.1 Bối cảnh chiến lược

Migii TOPIK là **STAR** trong ma trận BCG — scale aggressively. Sản phẩm đang ở giai đoạn Early-Mid Growth với niche share 39% (#1 thị trường luyện thi TOPIK). Kế hoạch T5-T12 tập trung giải quyết 3 vấn đề cốt lõi: **Retention thấp**, **Practice adoption thấp**, và **Organic suy giảm**, đồng thời đẩy mạnh monetization qua AI features và mở rộng thị trường.

**Revenue context:**
- Q1/2026 actual: **1.386B VND** (+6.8% YoY) ✅
- Target cả năm 2026: **5.4B VND** (+30% vs 2025)
- Còn lại T4-T12: ~4.01B (trung bình ~446M/tháng)

### 1.2 Ba trụ cột chiến lược 2026

| # | Trụ cột | Trọng tâm H2 | Target |
|---|---------|---------------|--------|
| 1 | **Tăng Retention** | Community Hub, Gamification (Leaderboard, Widget), Practice UX redesign, Dashboard cá nhân hóa | D30: 1.96% → 3.0% |
| 2 | **Tăng CR & ARPU** | Đề dự đoán kỳ 107/108, AI biên phiên dịch, AI Chatbot, Gen đề theo lỗi sai, Premium+ | CR >2%, ARPPU +10% |
| 3 | **Mở rộng thị trường** | Phục hồi organic VN/KR, QC nội dung tiếng Anh, Community Hub đa ngôn ngữ | Organic VN +5%, KR ổn định |

### 1.3 Lịch thi TOPIK 2026

| Kỳ thi | Thời gian | Đề dự đoán prep | Đề dự đoán release | Revenue burst |
|--------|-----------|-----------------|---------------------|---------------|
| TOPIK 105 | T3/2026 | Done | Done | T3: 644M ✅ |
| TOPIK 106 | T4/2026 | T4 (đang triển khai) | T4 | T4 |
| **TOPIK 107** | **T7/2026** | **T6** | **T7** | **T7** |
| **TOPIK 108** | **T10/2026** | **T9** | **T10** | **T10** |

> Đề dự đoán là lever proven mạnh nhất cho CR + revenue (T3 burst +25% vs target). Mỗi kỳ cần lock BA + Content 3 tuần trước ngày thi.

### 1.4 Metrics Snapshot — Q1/2026 vs Targets

| Chỉ số | Q1 Actual | Target 2026 | Gap | 🚦 |
|--------|-----------|-------------|-----|---|
| Doanh thu Q1 | 1.386B | 5.4B/năm | On track | 🟢 |
| CR trung bình | 2.47% | >2.0% | Vượt | 🟢 |
| ARPPU | 798K | 850K | +6.5% cần | 🟡 |
| **D30 Retention** | **1.96%** | **3.0%** | **-35%** | 🔴 |
| **TOS (phút)** | **12.26** | **18** | **-32%** | 🔴 |
| **Practice adoption** | **30%** | **60%** | **-50%** | 🔴 |
| Organic VN | -11.5% YoY | Phục hồi | Gap lớn | 🔴 |
| Organic KR | -53.5% YoY | Ổn định | Gap rất lớn | 🔴 |
| Web VN | -46.8% | Phục hồi | Chưa rõ root cause | 🔴 |

---

## 2. Market Research — Thị trường TOPIK

### 2.1 Tổng quan thị trường app học tiếng Hàn tại Hàn Quốc

**Quy mô**: 83 app học ngôn ngữ Hàn trên thị trường Hàn Quốc, phân thành 3 dòng sản phẩm:

| Dòng sản phẩm | Số app | % tổng | Doanh thu R2023 | Tăng trưởng R2023/R2022 |
|---------------|--------|--------|-----------------|------------------------|
| Học cơ bản | 41 (50%) | 50% | ~60K USD | +142% |
| Từ điển | 17 (20.7%) | 20.7% | ~17K USD | -14% (giảm) |
| **Luyện thi** | **25 (29.3%)** | **29.3%** | **~12K USD** | **+181% (cao nhất)** |

**Key insight:**
- **Luyện thi** là dòng tăng trưởng mạnh nhất (+181%) dù doanh thu tuyệt đối thấp nhất → thị trường đang mở rộng
- **Từ điển** đang giảm dần → mature/decline
- **Học cơ bản** vẫn chiếm tỷ trọng lớn nhất nhưng Migii không cạnh tranh trực tiếp

### 2.2 Vị thế Migii TOPIK trong thị trường Luyện thi KR

| Năm | Migii TOPIK Revenue (USD) | Ranking | YoY |
|-----|--------------------------|---------|-----|
| 2022 | 1,306 | — | — |
| 2023 | **8,154** | **#1** | **+624%** |
| 2024 | 4,934 | **#1** (vẫn) | **-61%** |

**Phân tích**: Migii vẫn giữ #1 nhưng đà tăng trưởng đang chậm lại. Sự sụt giảm 61% năm 2024 cần được đảo ngược trong 2026 bằng các feature mới và chiến lược giữ chân user giữa các kỳ thi.

### 2.3 Bảng đối thủ cạnh tranh

| Đối thủ | Thị trường | Điểm mạnh | Động thái 2026 | Mức đe dọa |
|---------|-----------|-----------|----------------|------------|
| **FunPik** | KR/Global | Support Features + Learning Path + Pricing + In-app Network (3.375 vs Migii 2.9375) | Dẫn đầu feature scoring | 🔴 Cao |
| **masterTOPIK** | KR | Tăng trưởng nhanh (159% R2023/R2022), revenue R2024: 126 USD | Scale lên | 🟡 Trung bình |
| **TOPIK 한국어능력시험** | KR | ASO #1 KR, rating 4.7, ~140 downloads/ngày | Cập nhật description liên tục | 🟡 Trung bình |
| **TOPIK Writing Easy6** | KR | Thêm luyện đọc thông minh + chế độ IBT | Mở rộng scope | 🟡 Trung bình |
| **My TOPIK** | VN | Đánh ASA keyword "migii topik" trực tiếp | Đối đầu trực tiếp | 🟡 Trung bình |
| **hanjahero.com** | VN | Web + App mới, mở free, core features tương tự Migii | Mới gia nhập | 🟡 Trung bình |
| **topik.go.kr** | Global | Web ôn thi chính thống miễn phí từ BTC | Cạnh tranh phần làm đề | 🟡 Trung bình |

### 2.4 Feature Scoring Gap — Migii vs FunPik

| Tiêu chí | FunPik | Migii TOPIK | Gap |
|----------|--------|-------------|-----|
| Support Features | Cao | Trung bình | 🔴 Migii thua |
| Learning Path / Lộ trình | Cao | Trung bình | 🔴 Migii thua |
| Pricing structure | Cao | Trung bình | 🔴 Migii thua |
| In-app Network / Community | Cao | Chưa có | 🔴 Migii thua |
| AI Features (Writing, Grammar) | Không có | Cao | 🟢 Migii thắng |
| Gamification (Arena, Leaderboard) | Cơ bản | Đang phát triển | 🟢 Migii thắng |
| Test Library (Đề thi) | Trung bình | Cao | 🟢 Migii thắng |
| **Điểm trung bình** | **3.375** | **2.9375** | **-0.4375** |

### 2.5 Cơ hội chiến lược

1. **Không đối thủ nào có combo Community + AI Writing + Gamification** → Đây là moat tiềm năng nếu Migii launch đồng bộ trong H2/2026
2. **Dòng luyện thi tăng trưởng +181%** → Thị trường đang mở rộng, timing tốt để scale
3. **Seasonality rõ ràng** (T3/T7/T10 burst) → Đề dự đoán + event gắn kỳ thi sẽ tối ưu revenue
4. **FunPik dẫn đầu nhưng không có AI** → AI features là differentiator mạnh nhất của Migii
5. **EPS-TOPIK là segment riêng** → Tách app/gói EPS mở ra thị trường lao động xuất khẩu (VN, ID, TH, MM)

### 2.6 Rủi ro thị trường

1. **Organic decline**: VN -11.5%, KR -53.5% → Nếu không đảo ngược, growth phụ thuộc hoàn toàn vào paid acquisition
2. **topik.go.kr miễn phí**: Cạnh tranh trực tiếp phần làm đề → Migii cần differentiate bằng AI + Community + UX
3. **KR seasonal dependency**: Revenue tập trung T3/T7/T10, giảm mạnh giữa kỳ → Community + Gamification giải bài toán này

---

## 3. Feature Evaluation — Đánh giá tính năng T5-T12

### 3.1 RICE Scoring Matrix

*Scoring: Reach (1-5), Impact (1-5), Confidence (1-5), Effort (S=1, M=2, L=3, XL=4). Score = R × I × C / E*

#### T5-T6 Features

| Feature | Trụ cột | Reach | Impact | Confidence | Effort | Score | Priority |
|---------|---------|-------|--------|------------|--------|-------|----------|
| Sổ tay từ vựng (app) | Retention | 4 | 3 | 5 | M (2) | 30.0 | P0 |
| Tự tạo Flashcard | Retention | 4 | 4 | 4 | M (2) | 32.0 | P0 |
| Leaderboard redesign | Retention | 3 | 3 | 4 | M (2) | 18.0 | P1 |
| Home Widget | Retention | 3 | 4 | 3 | M (2) | 18.0 | P1 |
| Quick Action | Retention | 3 | 3 | 4 | S (1) | 36.0 | P1 |
| Community Hub (research) | Retention | 5 | 5 | 3 | L (3) | 25.0 | P0 |
| Biên phiên dịch (research) | CR/ARPU | 2 | 4 | 3 | L (3) | 8.0 | P1 |
| Đề dự đoán kỳ 107 (prep) | CR | 5 | 5 | 5 | M (2) | **62.5** | **P0** |

#### T7-T8 Features

| Feature | Trụ cột | Reach | Impact | Confidence | Effort | Score | Priority |
|---------|---------|-------|--------|------------|--------|-------|----------|
| **Community Hub LAUNCH** | Retention | 5 | 5 | 4 | XL (4) | 25.0 | **P0** |
| **Đề dự đoán kỳ 107** | CR | 5 | 5 | 5 | M (2) | **62.5** | **P0** |
| AI biên phiên dịch LAUNCH | CR/ARPU | 2 | 4 | 4 | L (3) | 10.7 | P1 |
| **Practice module UX redesign** | Retention | 4 | 5 | 4 | L (3) | 26.7 | **P0** ⭐ |

#### T9-T12 Features

| Feature | Trụ cột | Reach | Impact | Confidence | Effort | Score | Priority |
|---------|---------|-------|--------|------------|--------|-------|----------|
| **Dashboard cá nhân hóa** | Retention | 4 | 4 | 3 | XL (4) | 12.0 | P0 |
| **Đề dự đoán kỳ 108** | CR | 5 | 5 | 5 | M (2) | **62.5** | **P0** |
| Gen đề theo lỗi sai + trình độ | CR | 3 | 4 | 3 | XL (4) | 9.0 | P1 |
| AI Chatbot | CR/ARPU | 3 | 3 | 3 | XL (4) | 6.75 | P1 |
| QC nội dung tiếng Anh | Market Exp | 3 | 3 | 4 | M (2) | 18.0 | P1 |
| Event tổng kết năm | Retention | 4 | 2 | 5 | S (1) | 40.0 | P2 |

### 3.2 Đánh giá chi tiết các tính năng trọng điểm

#### ⭐ Practice Module UX Redesign (BỔ SUNG MỚI — T7-T8)

**Lý do bổ sung**: Adoption rate luyện thi chỉ 30% (vs JLPT >60%, HSK >40%). Đây là root cause khiến mọi feature mới trên module luyện thi (đề dự đoán, gen đề theo lỗi sai, tự tạo đề) bị hạn chế impact. Nếu không redesign UX trước, các feature T9-T12 sẽ chỉ reach 30% user thay vì 60%.

**Scope**: Audit UX funnel luyện thi → Redesign flow → Dev → Launch T9
**Owner**: PO (spec) + Design (UX audit + wireframe) + FE (dev) + QA (test)
**Metric**: Practice adoption 30% → 45% (T9) → 55% (T12)

#### Community Hub (T5 research → T7 launch)

**Lý do P0**: Là bet lớn nhất cho D30 Retention. Vòng lặp: thi → chia sẻ kết quả → kéo user mới → tăng organic. Không đối thủ nào có Community + AI + Gamification combo.

**Scope**: Research UX (T5) → Design + Backend schema (T6) → Content + Event prep (T6) → Launch (T7) → Iteration (T8+)
**Metric**: D30 +0.5%, viral coefficient, user-generated content

#### Đề dự đoán (Kỳ 107: T7, Kỳ 108: T10)

**Lý do P0**: Proven revenue lever — T3/2026 burst 644M (+25% vs target) nhờ đề dự đoán kỳ 105. Flow không đổi, chỉ thay đề mới. Non-negotiable deadline (phải release trước ngày thi 2 tuần).

#### AI biên phiên dịch (T5 research → T8 launch)

**Lý do P1**: Nhắm nhóm advanced users (TOPIK 5-6) — willingness-to-pay cao. Module mới: Hàn↔Việt + theo ngành nghề. Tăng ARPU nhóm cao cấp.

#### Dashboard cá nhân hóa (T7 research → T10 launch)

**Lý do P0**: Mô hình "The Coach" — đánh giá trình độ + đề xuất lộ trình cá nhân hóa. Kết hợp AI scoring engine để tạo trải nghiệm personalized, tăng engagement dài hạn.

#### Gen đề theo lỗi sai (T9 research → T11 launch)

**Lý do P1**: Gán nhãn câu hỏi + AI gen đề dựa trên lỗi sai user. Tạo differentiation mạnh so với đối thủ (chưa ai có). Phụ thuộc vào hệ thống gán nhãn content → cần research trước 2 tháng.

#### AI Chatbot (T10 research → T12 launch)

**Lý do P1**: Tương tự HSK chatbot đã có. Hỏi đáp tiếng Hàn, giải thích ngữ pháp, luyện hội thoại. Tăng ARPPU thông qua gói AI premium.

---

## 4. Monthly Feature Map (T5-T12) — Phân bổ theo bộ phận

### Tháng 5/2026

| Feature | Trụ cột | PO | BA | FE | BE | AI | Content | QA | Design | Metric | Priority |
|---------|---------|----|----|----|----|----|---------|----|--------|--------|----------|
| **Sổ tay từ vựng** (app feature) | Retention | Spec review | User stories | Dev UI | API endpoints | — | Data QC final | Test | UI review | TOS +1 phút | P0 |
| **Tự tạo Flashcard** | Retention | Spec | Requirements | Dev UI | API + sync | — | Template content | Test | UX flow | D7 +1% | P0 |
| Biên phiên dịch (research + AI demo) | CR | — | — | — | — | Research + POC | Research nội dung ngành nghề | — | — | Feasibility report | P1 |
| Biên phiên dịch (soạn nội dung) | CR | — | — | — | — | — | Soạn bài dịch | — | — | Content ready | P1 |
| Community Hub (research UX) | Retention | Strategy brief | — | — | — | — | Content plan | — | UX research + wireframe | Research report | P0 |
| Leaderboard redesign | Retention | Review | Spec | — | — | — | — | — | Design system XP | Design ready | P1 |
| Home Widget (design) | Retention | Brief | — | — | — | — | — | — | Widget design | Design ready | P2 |
| **Điều tra Web VN -46.8%** | All | Owner + phân tích | — | — | Check SEO + bug | — | — | — | — | Root cause report | P0 |

**Focus T5**: Ship 2 feature (Sổ tay + Flashcard), research 2 big bet (Community + Biên phiên dịch), design 2 (Leaderboard + Widget), điều tra Web VN.

---

### Tháng 6/2026

| Feature | Trụ cột | PO | BA | FE | BE | AI | Content | QA | Design | Metric | Priority |
|---------|---------|----|----|----|----|----|---------|----|--------|--------|----------|
| **AI biên phiên dịch** (tích hợp app) | CR | Review | Spec | Dev UI module dịch | API translation | AI model integration | Content review | Test | UI translation | CR nhóm advanced | P0 |
| **Community Hub** (content + event prep) | Retention | Strategy | Requirements | — | Backend schema + API | — | Tạo content + moderation rules | — | Final design | Content ready cho T7 | P0 |
| **Leaderboard lên app** | Retention | Review | — | Dev UI leaderboard | API leaderboard | — | — | Test | — | DAU/MAU +5% | P1 |
| **Home Widget** (dev) | Retention | Review | — | Dev widget | — | — | — | Test | — | D1 +3% | P1 |
| **Quick Action** | Retention | Review | — | Dev UI | — | — | — | Test | — | Session frequency | P1 |
| **Đề dự đoán kỳ 107** (prep) | CR | Planning | Soạn đề + bài tập | — | — | — | Soạn đề | — | — | Revenue burst T7 | P0 |

**Focus T6**: Tích hợp AI biên phiên dịch, prep Community Hub cho T7 launch, ship Leaderboard + Widget + Quick Action. Lock BA + Content cho đề dự đoán kỳ 107.

> ⚠️ **Bottleneck T6**: FE có 3 features song song (Leaderboard + Widget + Quick Action). Ưu tiên: Leaderboard > Widget > Quick Action. Widget có thể trượt sang đầu T7 nếu cần.

---

### Tháng 7/2026

| Feature | Trụ cột | PO | BA | FE | BE | AI | Content | QA | Design | Metric | Priority |
|---------|---------|----|----|----|----|----|---------|----|--------|--------|----------|
| **Community Hub LAUNCH** 🚀 | Retention | GTM + monitoring | Monitoring metrics | Bug fix + polish | Server scaling | — | Moderation + seeding content | Full regression | — | D30 +0.5%, viral | P0 |
| **Đề dự đoán kỳ 107 RELEASE** 🚀 | CR | GTM | Release đề | Release flow | — | — | Release đề | Test flow | — | DT burst T7 | P0 |
| Practice module UX (research) | Retention | Spec brief | User research adoption | — | — | — | — | — | UX audit + wireframe | Adoption 30%→45% | P0 |
| Dashboard cá nhân hóa (research) | Retention | Research mô hình "The Coach" | Requirement discovery | — | — | AI scoring research | — | — | Concept design | Research report | P1 |

**Focus T7**: 2 launch lớn (Community Hub + Đề dự đoán kỳ 107). Bắt đầu research Practice UX redesign và Dashboard cá nhân hóa. Revenue burst nhờ kỳ TOPIK 107.

---

### Tháng 8/2026

| Feature | Trụ cột | PO | BA | FE | BE | AI | Content | QA | Design | Metric | Priority |
|---------|---------|----|----|----|----|----|---------|----|--------|--------|----------|
| **AI biên phiên dịch LAUNCH** 🚀 | CR | GTM | Monitoring | Polish UI | — | Model tuning | Content final review | Test AI accuracy | — | CR advanced users | P0 |
| **Practice module UX redesign** (dev) | Retention | Review | Spec finalize | Dev new UX | API adjust nếu cần | — | Content restructure nếu cần | Test | New design implement | Adoption target 45% | P0 |
| Community Hub iteration | Retention | Data review + feature backlog | — | Improvements based on T7 data | — | — | Ongoing moderation + content | — | — | D30 tracking | P1 |
| Dashboard cá nhân hóa (spec) | Retention | Spec finalize | Requirements detail | — | Architecture design | AI model spec | — | — | UI design | Spec ready | P1 |

**Focus T8**: Launch AI biên phiên dịch, dev Practice UX redesign, iterate Community Hub dựa trên data T7. Finalize spec Dashboard cho dev T9.

---

### Tháng 9/2026

| Feature | Trụ cột | PO | BA | FE | BE | AI | Content | QA | Design | Metric | Priority |
|---------|---------|----|----|----|----|----|---------|----|--------|--------|----------|
| **Dashboard cá nhân hóa** (dev) | Retention | Review | — | Dev UI dashboard | API dashboard + data pipeline | AI scoring engine dev | — | Test | — | Retention impact | P0 |
| **Đề dự đoán kỳ 108** (prep) | CR | Planning | Soạn đề + bài tập | — | — | — | Soạn đề | — | — | Revenue burst T10 | P0 |
| **Practice module UX LAUNCH** 🚀 | Retention | GTM | Monitoring | Polish + bug fix | — | — | — | Regression test | — | Adoption 45% | P0 |
| Gen đề theo lỗi sai (research) | CR | Research | Requirement discovery | — | — | AI labeling research | Content labeling plan | — | Concept design | Research report | P1 |

**Focus T9**: Launch Practice UX redesign, dev Dashboard, prep đề dự đoán kỳ 108. Bắt đầu research Gen đề.

---

### Tháng 10/2026

| Feature | Trụ cột | PO | BA | FE | BE | AI | Content | QA | Design | Metric | Priority |
|---------|---------|----|----|----|----|----|---------|----|--------|--------|----------|
| **Dashboard cá nhân hóa LAUNCH** 🚀 | Retention | GTM | Monitoring | Polish | Server optimization | — | — | Full test | — | D30, TOS impact | P0 |
| **Đề dự đoán kỳ 108 RELEASE** 🚀 | CR | GTM | Release đề | Release flow | — | — | Release đề | Test flow | — | DT burst T10 | P0 |
| **Gen đề theo lỗi sai** (dev) | CR | Review | Spec | Dev UI gen đề | API gen + labeling | AI question generation | Content labeling execution | Test | UX flow | — | P1 |
| AI Chatbot (research) | CR/ARPU | Research mô hình HSK | Requirement | — | — | Architecture design | — | — | Concept | Feasibility report | P1 |

**Focus T10**: 2 launch (Dashboard + Đề dự đoán kỳ 108). Dev Gen đề, research AI Chatbot. Revenue burst nhờ kỳ TOPIK 108.

---

### Tháng 11/2026

| Feature | Trụ cột | PO | BA | FE | BE | AI | Content | QA | Design | Metric | Priority |
|---------|---------|----|----|----|----|----|---------|----|--------|--------|----------|
| **Gen đề theo lỗi sai LAUNCH** 🚀 | CR | GTM | Monitoring | Polish | — | Model tuning | — | Full test | — | CR personalized | P0 |
| **AI Chatbot** (dev) | CR/ARPU | Review | Spec | Dev chat UI | API chatbot | AI model integration | Training data prep | Test | Chat UX | — | P0 |
| Community Hub iteration 2 | Retention | Feature review | — | New features | — | — | Event cuối năm prep | — | — | D30 | P1 |
| **QC nội dung tiếng Anh** | Market Exp | Review | — | — | — | — | QC + edit English content | — | — | Ready cho PH/TH/ID | P1 |

**Focus T11**: Launch Gen đề, dev AI Chatbot, QC nội dung cho thị trường mới. Prep event cuối năm.

> ⚠️ **Bottleneck T11**: FE có 2 features phức tạp song song (Gen đề polish + Chatbot dev). Cân nhắc hỗ trợ FE từ team khác.

---

### Tháng 12/2026

| Feature | Trụ cột | PO | BA | FE | BE | AI | Content | QA | Design | Metric | Priority |
|---------|---------|----|----|----|----|----|---------|----|--------|--------|----------|
| **AI Chatbot LAUNCH** 🚀 | CR/ARPU | GTM | Monitoring | Polish | Server | Model final | — | Full test | — | ARPPU +10% | P0 |
| **Event tổng kết năm** | Retention | Event planning | — | Dev event UI | Event API | — | Event content | Test | Event design | Engagement | P1 |
| Year review + 2027 planning | All | H2 review report | Data analysis | — | — | — | — | — | — | Planning doc | P0 |
| Prepare Học+Luyện TOPIK (nếu HSK Gate 1a pass) | Strategy | Research | — | — | — | — | — | — | Concept | Gate check | P2 |

**Focus T12**: Launch AI Chatbot, event cuối năm, review H2 và lập kế hoạch 2027. Check Gate 1a cho Học+Luyện TOPIK.

---

## 5. Department Workload Summary

### 5.1 Bảng cường độ công việc theo bộ phận

| Bộ phận | T5 | T6 | T7 | T8 | T9 | T10 | T11 | T12 |
|---------|-----|-----|-----|-----|-----|------|------|------|
| **PO** | High | High | 🔴 Peak | High | High | 🔴 Peak | High | Medium |
| **BA** | Medium | High | High | High | Medium | High | Medium | Low |
| **FE** | High | 🔴 Peak | High | 🔴 Peak | High | High | 🔴 Peak | Medium |
| **BE** | Medium | High | High | Medium | High | High | High | Medium |
| **AI** | Low | Medium | Low | Medium | High | Medium | 🔴 Peak | High |
| **Content** | High | 🔴 Peak | High | High | Medium | Medium | Medium | High |
| **QA** | Medium | High | 🔴 Peak | High | High | 🔴 Peak | High | High |
| **Design** | High | High | Low | Medium | Low | Low | Medium | Medium |

### 5.2 Bottleneck Flags & Giải pháp

| Bottleneck | Tháng | Chi tiết | Giải pháp đề xuất |
|-----------|-------|---------|-------------------|
| **FE Peak T6** | T6 | 3 features song song (Leaderboard + Widget + Quick Action) | Ưu tiên Leaderboard > Widget > Quick Action. Widget có thể trượt đầu T7 |
| **FE Peak T8** | T8 | AI biên phiên dịch polish + Practice UX redesign dev | Front-end thuần UI cho Practice UX, có thể chia phase |
| **FE Peak T11** | T11 | Gen đề polish + AI Chatbot dev | Cân nhắc hỗ trợ FE từ team JLPT/HSK nếu khả thi |
| **Content Peak T6** | T6 | Community Hub content + Biên phiên dịch nội dung + Đề dự đoán soạn đề | **Thuê CTV (cộng tác viên) content T5-T7** |
| **AI idle T5-T7** | T5-T7 | AI Engineer chỉ có research nhẹ, rồi peak T9-T12 | Front-load: POC Dashboard scoring + Gen đề labeling + Chatbot architecture trong T5-T6 |
| **QA Peak T7, T10** | T7, T10 | 2 launch lớn mỗi tháng | Ưu tiên regression test Community Hub (T7) và Dashboard (T10). Automation test nếu có |

### 5.3 Resource Gap

| Vai trò | Hiện tại | Cần thêm | Thời gian | Ghi chú |
|---------|---------|---------|-----------|---------|
| CTV Content | 0 | 1 (part-time) | T5-T7 | Community Hub content + Biên phiên dịch soạn bài |
| FE hỗ trợ | 0 | Xin từ team khác | T11 | Chatbot + Gen đề peak cùng lúc |

---

## 6. KPI Targets by Quarter

### Q2/2026 còn lại (T5-T6)

| KPI | Hiện tại (Q1) | Target cuối Q2 | Driver | 🚦 |
|-----|--------------|----------------|--------|---|
| Revenue monthly | 462M avg | 500M+ | Đề dự đoán kỳ 106 tail + EPS package + Premium+ | 🟡 |
| CR | 2.47% | >2.0% | Premium+ bundle launch | 🟢 |
| D30 Retention | 1.96% | 2.2% | Flashcard + Widget + Leaderboard | 🟡 |
| TOS (phút) | 12.26 | 14 | Sổ tay từ vựng + Flashcard | 🟡 |
| Practice adoption | 30% | 35% | UI remake toàn app hoàn thành (từ T4) | 🟡 |
| ARPPU | 798K | 810K | Premium+ bundle | 🟡 |

### Q3/2026 (T7-T9)

| KPI | Target cuối Q3 | Driver | Ghi chú |
|-----|----------------|--------|---------|
| Revenue monthly | 520M+ (T7 burst) | Đề dự đoán kỳ 107 + AI biên phiên dịch | T7 là burst month |
| CR | >2.0% | AI features + Community virality | |
| D30 Retention | **2.5%** | Community Hub live + Practice UX redesign | Milestone quan trọng |
| TOS (phút) | 15 | Community engagement + Better practice UX | |
| Practice adoption | **45%** | Practice UX redesign launch T9 | Key milestone |
| ARPPU | 830K | AI biên phiên dịch package | |

### Q4/2026 (T10-T12)

| KPI | Target cuối Q4 | Driver | Ghi chú |
|-----|----------------|--------|---------|
| Revenue monthly | 540M+ (T10 burst) | Đề dự đoán kỳ 108 + Dashboard + AI Chatbot | T10 là burst month |
| CR | >2.2% | Personalized gen đề + Dashboard | |
| D30 Retention | **3.0%** 🎯 | Full ecosystem: Community + Dashboard + Gamification | **Target chính năm 2026** |
| TOS (phút) | **18** 🎯 | Dashboard engagement + AI Chatbot | **Target chính năm 2026** |
| Practice adoption | **55%** | Gen đề theo lỗi sai + personalized experience | |
| ARPPU | **850K** 🎯 | AI Chatbot + Premium+ mature | **Target chính năm 2026** |

### Revenue Forecast by Month

| Tháng | Revenue Target | Key Driver | Risk |
|-------|---------------|------------|------|
| T5 | ~480M | Sổ tay + Flashcard + EPS package đã launch | Medium |
| T6 | ~490M | Leaderboard + Widget + Premium+ mature | Medium |
| **T7** | **~550M** | **Đề dự đoán kỳ 107 + Community Hub launch** | Low (proven lever) |
| T8 | ~500M | AI biên phiên dịch + Community iteration | Medium |
| T9 | ~500M | Dashboard dev + Practice UX launch | Medium |
| **T10** | **~560M** | **Đề dự đoán kỳ 108 + Dashboard launch** | Low (proven lever) |
| T11 | ~540M | Gen đề + AI Chatbot dev | Medium |
| T12 | ~440M | AI Chatbot launch + Event cuối năm | High (seasonal low) |
| **Total T5-T12** | **~4.06B** | | |
| **Total 2026** | **~5.45B** | Q1 actual 1.386B + target T4-T12 | |

---

## 7. Risk & Dependencies

### 7.1 Risk Matrix

| Risk | Mức độ | Impact | Xác suất | Mitigation |
|------|--------|--------|----------|------------|
| **Community Hub delay** | 🔴 Critical | D30 target miss, organic không phục hồi | Medium | Hard deadline T7. Start content prep T5, design T5, backend T6. Không chấp nhận delay |
| **Đề dự đoán miss timing** | 🔴 Critical | Revenue miss ~100M+/kỳ | Low | Lock BA + Content 3 tuần trước thi. Non-negotiable |
| **FE bottleneck T6** | 🟡 High | Delay Widget hoặc Quick Action 2-4 tuần | High | Ưu tiên Leaderboard > Widget > Quick Action. Widget chấp nhận trượt T7 |
| **Practice adoption vẫn 30%** | 🟡 High | Feature mới trên module luyện thi bị hạn chế impact | Medium | Bổ sung Practice UX redesign T7-T8 (đã thêm vào plan) |
| **KR organic tiếp tục giảm** | 🟡 High | KR revenue target miss | High | Community Hub cần localization KR. Phối hợp MKT đầu tư ASO KR |
| **Content Editor overloaded T6** | 🟡 High | Community Hub content chậm → delay T7 launch | High | **Thuê CTV content T5-T7** |
| **Web VN -46.8% chưa rõ cause** | 🟡 High | Web revenue erosion tiếp tục | Medium | Điều tra T5 (PO + BE). Nếu SEO → fix T6. Nếu bug → hotfix |
| **AI Engineer overloaded T9-T12** | 🟡 Medium | Quality risk trên AI features | Medium | Front-load research T5-T6. Contract AI nếu cần Q4 |
| **API refactoring chưa xong** | 🟡 Medium | Feature mới build trên nền không ổn định | Medium | BE hoàn thành critical API refactor trước cuối T6 |
| **HSK Gate 1a fail (Q1/2027)** | Low | Học+Luyện TOPIK bị delay | Low | Không ảnh hưởng H2/2026. Chỉ prepare research T12 |

### 7.2 Dependency Chain

```
T4: UI remake ──────────────────┐
                                ▼
T5: Community research ──> T6: Community content + backend ──> T7: Community LAUNCH
T5: Biên phiên dịch research ──> T6: AI integration ──> T8: AI biên phiên dịch LAUNCH
T5: Leaderboard design ──> T6: Leaderboard dev ──> T6: Leaderboard LAUNCH
T5: Widget design ──> T6: Widget dev ──> T6-T7: Widget LAUNCH

T6: Đề dự đoán 107 prep ──────────────────> T7: Đề dự đoán 107 RELEASE
T7: Practice UX research ──> T8: Practice UX dev ──> T9: Practice UX LAUNCH
T7: Dashboard research ──> T8: Dashboard spec ──> T9: Dashboard dev ──> T10: Dashboard LAUNCH

T9: Đề dự đoán 108 prep ──────────────────> T10: Đề dự đoán 108 RELEASE
T9: Gen đề research ──> T10: Gen đề dev ──> T11: Gen đề LAUNCH
T10: AI Chatbot research ──> T11: AI Chatbot dev ──> T12: AI Chatbot LAUNCH
```

### 7.3 Critical Path

**Community Hub** (non-negotiable T7 launch):
- T5W1: PO brief + Design start UX research
- T5W3: Design wireframe ready → PO review
- T6W1: BE start backend schema + API
- T6W2: Content start tạo nội dung + moderation rules
- T6W4: FE integration (nếu Leaderboard xong trước)
- T7W1: QA regression test
- T7W2: **LAUNCH** 🚀

---

## 8. Tổng kết & Next Steps

### 8.1 Tổng quan tính năng T5-T12

| Tháng | Số feature | Launch | Research | Focus chính |
|-------|-----------|--------|----------|-------------|
| T5 | 8 | 2 (Sổ tay, Flashcard) | 2 (Community, Biên phiên dịch) | Ship + Research |
| T6 | 6 | 3 (Leaderboard, Widget, Quick Action) | 1 (Đề dự đoán 107) | Ship + Prep launch |
| T7 | 4 | **2 (Community Hub, Đề dự đoán 107)** | 2 (Practice UX, Dashboard) | **Launch month** |
| T8 | 4 | **1 (AI biên phiên dịch)** | 1 (Dashboard spec) | Launch + Dev |
| T9 | 4 | **1 (Practice UX)** | 1 (Gen đề) | Launch + Dev |
| T10 | 4 | **2 (Dashboard, Đề dự đoán 108)** | 1 (AI Chatbot) | **Launch month** |
| T11 | 4 | **1 (Gen đề)** | 0 | Launch + Dev |
| T12 | 4 | **1 (AI Chatbot)** | 0 | Launch + Review |
| **Total** | | **13 launches** | | |

### 8.2 Next Steps

1. **Ngay lập tức (T4 tuần cuối)**:
   - PO brief Community Hub cho Design
   - AI Engineer bắt đầu POC biên phiên dịch
   - PO + BE điều tra Web VN -46.8%
   - Tuyển CTV Content cho T5-T7

2. **Đầu T5**:
   - FE bắt đầu dev Sổ tay từ vựng + Flashcard
   - Design bắt đầu UX research Community Hub + Leaderboard
   - Content soạn nội dung biên phiên dịch

3. **Review monthly**: Mỗi đầu tháng review KPI vs target, adjust priority nếu cần

---

## Related Documents

- [[STRATEGY_4M_2026-2028]] — Chiến lược tổng thể Migii 2026-2028
- [[topik-product-bible]] — Product Bible Migii TOPIK
- [[product-roadmap-topik]] — Product Roadmap evergreen
- [[2026-Q2-TOPIK-plan]] — Kế hoạch Q2/2026 TOPIK
- [[2026-Q1-TOPIK-lions-converted]] — LIONS Report Q1/2026
- [[2026-04-08-topik-feature-summary]] — Feature Summary snapshot
- [[2026-topik-competitors-analysis-converted]] — Phân tích đối thủ TOPIK
- [[migii-topik-báo-cáo-đối-thủ-cạnh-tranh-converted]] — Báo cáo đối thủ chi tiết
- [[240426-market-research-pmo-korea-t-k-converted]] — Market Research PMO Korea
- [[user-research-migii-topik-phong-van-khach-hang]] — User research phỏng vấn
- [[migii-topik-event-tracking]] — Event tracking (~460 events)
