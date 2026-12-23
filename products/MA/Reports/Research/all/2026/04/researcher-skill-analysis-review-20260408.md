# Researcher Skill — Phân tích & Thiết kế

> Report Date: 08/04/2026
> Phân tích bởi: Claude (Research Agent + Behavioral Psychology Agent)
> Phản biện bởi: The Evil
> Yêu cầu bởi: Sếp

---

## Phần 1: Bối cảnh & Mục tiêu

### Tại sao cần Researcher Skill?

Mazii Marketing Hub hiện có 17 AI skills, nhưng research **không tồn tại như chức năng độc lập** — nó bị phân tán vào từng specialist. Mỗi skill research trong silo riêng:

- ASO Specialist → keyword research + đối thủ ASO
- Social Specialist → trend content analysis
- Growth Strategist → funnel analysis
- Monetization Specialist → pricing review

**Không ai** nhìn xuyên suốt và hỏi câu hỏi "TẠI SAO user hành xử như vậy?"

### Yêu cầu từ Sếp

- **External-first**: chủ yếu web search, market reports, industry data
**Sản phẩm:** Mazii (MA)
- **Ưu tiên #1**: User behavior, user insight, tâm lý hành vi khách hàng — hiểu thật rõ về khách hàng
- **Bổ sung**: Data Synthesis — kết nối data từ nhiều nguồn thành insight mới
- **Không cần**: Competitive Intelligence

---

## Phần 2: Kỹ năng cần có của 1 Researcher tốt

### A. User & Behavioral Research (Core — ưu tiên cao nhất)

| Kỹ năng | Mô tả | Tại sao cần cho Mazii |
|---------|-------|----------------------|
| **Behavioral frameworks** | JTBD, BJ Fogg (B=MAP), Hook Model, Self-Determination Theory, COM-B, Prospect Theory | Hiểu TẠI SAO user học/bỏ/mua — không chỉ "CR tăng 84%" mà là TẠI SAO tăng |
| **Qualitative research** | **Thiết kế** interview guides, diary studies, usability test plans → output là research plan cho human team thực hiện | Đào sâu insight từ user thật — điều data không nói được |
| **Quantitative research** | **Thiết kế** survey (MaxDiff, conjoint, Likert) → human team chạy, AI phân tích results. Cohort analysis, retention curves từ data đã có → AI trực tiếp | Validate insight ở scale lớn, đo lường chính xác |
| **Mixed methods** | Triangulation — kết hợp quant + qual + behavioral data | 3 nguồn cùng nói 1 điều → insight đáng tin. 3 nguồn mâu thuẫn → chính sự mâu thuẫn là insight |
| **Segmentation by behavior** | Phân nhóm user theo hành vi (không phải demographics) | JLPT taker vs career learner vs anime fan — mỗi nhóm cần message khác nhau |

#### Phân loại năng lực: AI trực tiếp vs AI thiết kế

**AI trực tiếp thực hiện:**
- Secondary research (web search, papers, reports, public data)
- Behavioral framework application (áp dụng 6 frameworks ở trên theo decision tree)
- Data synthesis & hypothesis generation
- Quantitative analysis từ data đã có (cohort, retention curves, segmentation)

**AI thiết kế → Human thực hiện:**
- Interview guides (câu hỏi + flow + probing questions)
- Survey questionnaires (MaxDiff, conjoint, Likert scale design)
- Diary study protocols (timeline, prompts, data collection plan)
- Usability test plans (tasks, metrics, sample size)

> **Output format cho human-executed research**: Research plan đầy đủ bao gồm: methodology, sample size recommendation, question design, analysis framework, và timeline đề xuất. Sau khi human team collect data, Researcher phân tích kết quả.

**Insight quan trọng từ research:**

- Với language learning apps, **Self-Determination Theory** đã được validate bằng nghiên cứu học thuật: apps thỏa mãn 3 nhu cầu (Autonomy + Competence + Relatedness) có retention cao nhất
- **L2 Grit** (kiên trì nỗ lực) là predictor mạnh nhất cho việc user có bỏ app hay không — không phải age, không phải motivation ban đầu
- Tuần 2-4 là "vùng chết" — motivation ban đầu rơi, habit chưa hình thành
- Users có "performance expectancy" cao (tin app sẽ giúp mình) thì resilient hơn với dropout

**Cây quyết định: Tình huống → Framework phù hợp:**

| Tình huống (Context) | Framework chính | Lý do chọn |
|---|---|---|
| User không quay lại / bỏ app | SDT + COM-B | SDT hỏi: nhu cầu nội tại nào thất bại (Autonomy/Competence/Relatedness)? COM-B hỏi: thiếu Capability, Opportunity, hay Motivation? |
| User dùng nhưng không trả tiền | JTBD + Prospect Theory | JTBD hỏi: user thuê app làm gì, free đủ chưa? Prospect Theory hỏi: loss/gain framing nào thúc đẩy conversion? |
| User trả tiền nhưng cancel | Hook Model + Loss Aversion | Hook Model hỏi: habit loop đứt ở đâu? Loss Aversion hỏi: perceived loss khi cancel có đủ lớn? |
| User mới không engage | BJ Fogg B=MAP | Chẩn đoán: thiếu Motivation, Ability, hay Prompt? |
| Cần hiểu segment behavior | JTBD + SDT | JTBD hỏi: jobs khác nhau thế nào giữa các segment? SDT hỏi: nhu cầu autonomy/competence/relatedness khác gì? |

> **Quy tắc**: Chọn tối đa 2 frameworks chính cho mỗi research question. Nếu cần >2, tách thành multiple research questions.

**Chi tiết Behavioral Frameworks:**

#### Jobs-to-be-Done (JTBD)
- Người dùng không "mua sản phẩm" — họ "thuê" sản phẩm để hoàn thành 1 công việc
- Mazii context: functional job = "tra/hiểu tiếng Nhật"; social job = "chứng minh năng lực cho career/du học"; emotional job = "cảm thấy tự tin, không bị lạc"
- Competing against: Google Translate, sách giáo trình, lớp học, không làm gì cả
- **Khi nào dùng**: Khi cần hiểu user thuê app làm gì, đặc biệt khi so sánh với đối thủ hoặc khi user dùng nhưng không trả tiền
- **Khi nào KHÔNG dùng**: Khi vấn đề là habit/retention (Hook Model phù hợp hơn) hoặc khi vấn đề là cảm xúc/motivation sâu (SDT phù hợp hơn)

#### BJ Fogg Behavior Model (B = MAP)
- Behavior = Motivation + Ability + Prompt, cùng lúc tại cùng thời điểm
- Ứng dụng: Nếu user không convert/engage, chẩn đoán thiếu element nào. Low ability? Đơn giản hóa action. Low motivation? Show benefit. No prompt? Thêm trigger đúng lúc.
- **Khi nào dùng**: Khi 1 hành vi cụ thể không xảy ra (không sign up, không học, không mua) — để chẩn đoán thiếu yếu tố nào
- **Khi nào KHÔNG dùng**: Khi vấn đề ở cấp strategy (vì sao user bỏ app hoàn toàn) thay vì cấp hành vi cụ thể

#### Hook Model (Nir Eyal)
- 4 pha: Trigger → Action → Variable Reward → Investment
- Variable rewards (kết quả không dự đoán được như streaks, leaderboards, nội dung mới) tạo habit
- Investment phase (user bỏ vào time/data/effort) tăng khả năng quay lại
- **Khi nào dùng**: Khi user đã dùng nhưng không quay lại (habit loop), hoặc khi thiết kế retention mechanics
- **Khi nào KHÔNG dùng**: Khi user chưa bao giờ dùng app (onboarding problem, không phải habit problem)

#### Self-Determination Theory (Deci & Ryan)
- 3 nhu cầu bẩm sinh: Autonomy, Competence, Relatedness
- **Đã validate trực tiếp** trong nghiên cứu MALL (Mobile-Assisted Language Learning) — apps thỏa mãn cả 3 nhu cầu có retention cao nhất
- Intrinsic motivation (học vì thích) bền hơn extrinsic (học vì thưởng/điểm)
- **Khi nào dùng**: Khi cần hiểu motivation sâu hơn metrics — tại sao user học/bỏ học, đặc biệt cho language learning apps (đã có academic validation)
- **Khi nào KHÔNG dùng**: Khi vấn đề là pricing/packaging (Prospect Theory phù hợp hơn) hoặc khi cần chẩn đoán hành vi cụ thể (BJ Fogg phù hợp hơn)

#### COM-B Model (Michie et al.)
- Behavior = Capability + Opportunity + Motivation
- Ứng dụng: User không học mỗi ngày — do capability (không biết dùng feature?), opportunity (không có time/reminder?), hay motivation (không thấy ý nghĩa?)?
- **Khi nào dùng**: Khi cần chẩn đoán rào cản hành vi — user không làm X vì không thể (Capability), không có cơ hội (Opportunity), hay không muốn (Motivation)?
- **Khi nào KHÔNG dùng**: Khi đã biết rào cản rồi và cần thiết kế giải pháp (chuyển sang framework phù hợp với loại rào cản)

#### Prospect Theory / Loss Aversion
- Losses cảm thấy đau gấp ~2x so với gains tương đương
- "Bạn sẽ mất streak 30 ngày" mạnh hơn "Giữ streak đi". Trial hết hạn = loss frame → thúc đẩy action.
- **Khi nào dùng**: Khi cần thiết kế framing cho conversion, pricing, churn prevention — bất kỳ gì liên quan loss/gain
- **Khi nào KHÔNG dùng**: Khi vấn đề là UX/usability (BJ Fogg phù hợp hơn) hoặc long-term motivation (SDT phù hợp hơn)

### B. Market Research

| Kỹ năng | Mô tả |
|---------|-------|
| **Market sizing** | TAM/SAM/SOM — top-down vs bottom-up |
| **Trend analysis** | Macro trends (cultural, tech, regulatory) → category implications |
| **Industry benchmarking** | CAC/LTV/retention benchmarks cho language learning apps |
| **Secondary research synthesis** | Tổng hợp reports, papers, public data thành market view thống nhất |
| **Scenario planning** | Không chỉ "what is" mà "what could be" dưới các giả định khác nhau |

### C. Data Synthesis & Insight Generation

| Kỹ năng | Mô tả |
|---------|-------|
| **Triangulation** | Validate finding qua 3+ nguồn (behavioral data + survey + interview) |
| **Abductive reasoning** | "Logic of what might be" — tạo hypothesis mới từ data không đầy đủ. Khác deduction (chứng minh) và induction (khái quát) |
| **Reframing** | Đổi góc nhìn vấn đề — thay đổi subject, context, hoặc outcome đang optimize |
| **"So What" test** | Mỗi finding phải trả lời: (1) Thấy gì? (2) Quan trọng vì sao? (3) Nên làm gì? |
| **Cross-source storytelling** | Kể chuyện bằng data từ nhiều nguồn, tổ chức theo theme/decision (không theo method) |

**Cái phân biệt researcher tốt vs researcher tầm thường:**
> Researcher tầm thường: trình bày "interview nói thế này, survey nói thế kia"
> Researcher tốt: tổ chức theo theme, weave nhiều nguồn thành narrative dẫn đến action cụ thể

### D. Subscription App-Specific Research

| Kỹ năng | Mô tả |
|---------|-------|
| **Retention/churn research** | Survival curves, "aha moment" identification, cohort behavior |
| **Pricing research** | **Thiết kế** Van Westendorp, Gabor-Granger, conjoint survey → human team chạy, AI phân tích kết quả |
| **Onboarding research** | First-session behavior, time-to-value, drop-off analysis |
| **Trial-to-paid conversion** | Behavioral patterns predict convert vs churn |

#### Phân loại năng lực pricing: AI trực tiếp vs AI thiết kế

**AI trực tiếp thực hiện:**
- Competitor pricing analysis (web search, public pricing pages)
- Industry benchmarks và pricing psychology principles
- Secondary pricing intelligence (reports, blog posts, public data)

**AI thiết kế → Human thực hiện:**
- Van Westendorp survey design (4 câu hỏi price perception, sample size, screening criteria)
- Gabor-Granger questionnaire (price points, flow design)
- Conjoint analysis setup (attributes, levels, choice sets)

**AI phân tích sau:**
- Khi human team thu được survey results → Researcher phân tích và tổng hợp: optimal price point, price sensitivity, willingness-to-pay distribution

**Insight subscription psychology:**
- Loss aversion: user quen service → sợ mất access → tiếp tục trả
- Endowment effect: user đánh giá cao hơn cái đang có access
- Mental accounting: user đánh giá thấp cumulative cost subscription vs one-time purchase
- Free trial converts có satisfaction cao hơn và churn thấp hơn direct subscribers
- Bundled services (dictionary + flashcards + grammar) perceived value cao hơn standalone

---

## Phần 3: Gaps mà Researcher lấp trong project hiện tại

Xếp theo impact:

### 🔴 Gap lớn — Không ai làm

**1. User behavioral research**
- Hiện tại KHÔNG skill nào đào sâu TẠI SAO user hành xử như vậy
- Social Specialist biết post nào perform tốt, Growth Strategist biết funnel leak ở đâu, nhưng không ai hỏi "tâm lý nào đang drive hành vi này?"
- Ví dụ cụ thể: KB ghi "CR tổng tăng 84% trong 2025" + hypothesis "giảm ads → UX tốt hơn → user trả tiền". Nhưng chưa ai research user psychology: user trả vì sợ mất (loss aversion)? Vì đã quen (endowment)? Vì UX tốt hơn thật (capability)? Mỗi nguyên nhân → strategy khác nhau.

**2. Cross-source data synthesis**
- Mỗi specialist phân tích trong silo: social data, UA data, product data, revenue data
- Không ai kết nối: "social engagement tăng ở segment X" + "UA mang về nhiều user segment X" + "segment X có retention thấp" = insight mới
- Growth Strategist có nhìn cross-funnel nhưng focus vào funnel optimization, không phải research insight generation

**3. Market intelligence cho ID/TW/US**
- 3 growth markets gần như mù:
  - **ID**: chỉ có 2 câu trong KB. Đang Growth stage, plan tăng giá 20% nhưng gần như không có market understanding
  - **TW**: 15 dòng. Chưa có transfer payment, lý do chưa rõ
  - **US**: gần trống. GTM phase nhưng strategy chưa define
- Researcher có thể build market understanding từ external sources cho 3 markets này

**4. Asian market cultural research**
- Biết JP/VN/TW/ID khác nhau nhưng chưa có framework WHY khác biệt
- Research cho thấy differences cụ thể:

| Dimension | Japan / Taiwan | Vietnam / Indonesia | Therefore → Mazii nên... |
|-----------|---------------|-------------------|--------------------------|
| Information density | Comfortable với dense UI (logographic scripts) | Mobile-first, varied digital literacy | JP/TW: giữ UI đầy đủ, show nhiều info cùng lúc. VN/ID: ưu tiên UI đơn giản, progressive disclosure |
| Status signaling | "Discreet luxury" — craftsmanship, heritage | Visible achievements, social proof | JP/TW: marketing nhấn mạnh craftsmanship, heritage, chất lượng nội dung — tránh flashy promotions. VN/ID: show testimonials, badges, leaderboard prominently |
| Payment | Credit cards, convenience store (JP); LINE Pay (TW) | MoMo 70%+ (VN), GoPay/OVO (ID) | VN: ưu tiên tích hợp MoMo payment, test MoMo-specific promotions. ID: tích hợp GoPay/OVO. JP: convenience store payment là must-have |
| Monetization | Quality > quantity, willing to pay for polish | Gamification, microtransaction, daily rewards | JP/TW: pricing cao hơn, nhấn mạnh premium quality. VN/ID: thí điểm microtransaction, daily reward mechanics |
| Social | Community-oriented nhưng reserved | Highly social, group chats central | JP/TW: community features nhưng respectful tone. VN/ID: sharing mechanics, group study features, referral programs |

### 🟡 Gap trung bình

**5. Industry benchmarks**
- Monetization Specialist review pricing nhưng không có benchmark CAC/LTV/retention cho language apps
- Không biết Mazii đang ở đâu so với industry

**6. Pricing psychology**
- Monetization Specialist biết pricing theory nhưng thiếu user willingness-to-pay research
- ID tăng giá 20% nhưng chưa có data về price sensitivity của market đó

---

## Phần 4: Thiết kế Researcher Skill

### Hoạt động: Chủ yếu độc lập

```
                    ┌─────────────────────────┐
                    │      RESEARCHER          │
                    │  (độc lập, external-first)│
                    └──────────┬──────────────┘
                               │
                    Output: Insight reports,
                    behavioral frameworks,
                    market data, user segments
                               │
              ┌────────────────┼────────────────┐
              ▼                ▼                 ▼
     Knowledge Base     Các Specialist      Growth Strategist
     (insights/,       đọc khi cần          đọc khi thiết kế
      strategy/)       context sâu hơn      funnel/flow
```

**Tại sao chủ yếu độc lập:**
- Research cần thời gian, phương pháp riêng — không fit vào pipeline audit → analysis → report
- Researcher hỏi câu hỏi khác: "WHY does this happen?" thay vì "WHAT happened?"
- Output là knowledge (lưu KB) chứ không phải action plan

**Interaction tự nhiên (không cần hard-wire):**
- Researcher tạo insight → lưu KB → Specialist đọc KB trước khi phân tích (đã là quy tắc hiện có)
- The Evil vẫn review output của Researcher (đã là quy tắc hiện có)

### Work Mode

**On-demand, chỉ Sếp gọi trực tiếp.**

- Sếp gọi khi cần research cụ thể ("research user behavior cho ID market", "tìm benchmark retention cho language apps")
- Frequency dự kiến: 2-3 lần/tháng
- Output luôn được ghi vào KB (`insights/` hoặc `strategy/` tùy nội dung)
- Các skill khác đọc output từ KB nhưng KHÔNG trực tiếp gọi Researcher

Lý do on-demand thuần: research tốn thời gian, cần focus. Scan rộng liên tục sẽ tạo noise. Tốt hơn là research sâu theo yêu cầu cụ thể của Sếp.

### 3 Modes đề xuất

| Mode | Tên | Mô tả |
|------|-----|-------|
| **A** | User Insight Deep-dive | Behavioral research cho 1 segment/market cụ thể. Output: behavioral profile + framework giải thích + action recommendations |
| **B** | Market Intelligence | Market sizing, trend analysis, benchmark gathering cho 1 market cụ thể. Output: market brief lưu KB |
| **C** | Data Synthesis | Nhận data từ nhiều nguồn (social + UA + product + revenue), kết nối thành unified insight **MỚI** mà không ai hỏi. Triggered bởi Sếp's research question, KHÔNG phải bởi metric change. Output: cross-domain insight report |

> **Về Assumption Validation**: Assumption validation thuộc về The Evil (challenge logic + internal data consistency). Khi The Evil challenge assumption mà cần external evidence → The Evil có thể suggest gọi Researcher Mode B để gather market data. Ranh giới rõ: The Evil kiểm tra logic, Researcher cung cấp dữ kiện bên ngoài khi được yêu cầu.

> **Phân biệt Mode C vs Leader MKT:**
> - **Leader MKT** = diagnostic (reactive): "metric nào gây vấn đề → route đến ai sửa". Triggered bởi metric change.
> - **Researcher Mode C** = generative (proactive discovery): "tìm insight MỚI mà không ai hỏi, từ việc kết nối data vốn không liên quan". Triggered bởi Sếp's research question.
> - Ví dụ: Revenue giảm → Leader MKT phân rã metric, route dept leaders. Sếp hỏi "có pattern nào ẩn giữa social + UA + product data?" → Researcher Mode C.

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: **Brutal** — Sếp yêu cầu trực tiếp, đây là thiết kế skill mới sẽ ảnh hưởng toàn bộ workflow | Góc phản biện: Logic & Data, Blind Spots, Feasibility, Pre-mortem, Second-order Effects | Bỏ qua: Không bỏ góc nào — Sếp yêu cầu cả 5 | Ngày: 08/04/2026

### Tổng quan
- **Số lỗ hổng**: 3 Critical, 3 Major, 2 Minor
- **Đánh giá tổng thể**: **Reasonable** (6/10)
- **Tóm tắt 1 dòng**: Gap analysis sắc, nhưng thiết kế skill đang mâu thuẫn giữa cái AI làm được và cái cần human — nếu không tách rõ, skill sẽ hứa nhiều hơn khả năng deliver.

### Điểm mạnh ghi nhận
- Gap analysis chính xác — 6 gaps đều real, đều verified được từ KB hiện tại
- Ưu tiên đúng: User Behavioral Research là gap lớn nhất, đúng với nhu cầu Sếp
- Quyết định loại bỏ Competitive Intelligence đúng — tránh overlap với ASO Specialist
- Kiến trúc "độc lập, feed vào KB" hợp lý — không làm phức tạp workflow hiện có

### Chi tiết phản biện

#### [CRITICAL] Framework Overload — Liệt kê framework ≠ Năng lực thực tế
- **Góc phản biện**: Logic & Data
- **Vấn đề**: Phần A liệt kê 6 behavioral frameworks (JTBD, BJ Fogg, Hook Model, SDT, COM-B, Prospect Theory) như thể skill sẽ "biết" tất cả. Nhưng mỗi framework cần context khác nhau để áp dụng đúng. Liệt kê ≠ biết dùng khi nào. Một skill cố gắng master 6 frameworks cùng lúc sẽ áp dụng sai framework vào sai context — ví dụ dùng Hook Model (habit formation) để phân tích churn problem thực ra do pricing (Prospect Theory).
- **Tại sao nghiêm trọng**: Nếu SKILL.md list 6 frameworks mà không có decision tree "khi nào dùng cái nào", skill sẽ default dùng framework đầu tiên nhớ được, hoặc dùng tất cả 1 cách hời hợt — đúng kiểu "researcher tầm thường" mà chính report này cảnh báo.
- **Gợi ý**: Xây **decision tree** trong SKILL.md: Input context → Framework phù hợp. Ví dụ: "User không quay lại" → SDT + COM-B trước. "User dùng nhưng không trả tiền" → Prospect Theory + JTBD trước. "User trả tiền nhưng cancel" → Hook Model + Loss Aversion trước.

#### [CRITICAL] Qualitative Research — AI không phỏng vấn được user thật
- **Góc phản biện**: Feasibility
- **Vấn đề**: Phần A liệt kê "interview design, diary studies, ethnography, contextual inquiry" như kỹ năng cần có. Đây là kỹ năng của **human researcher**, không phải AI skill. AI không thể:
  - Phỏng vấn user thật (không có access đến user base)
  - Chạy diary study (cần user tham gia trong nhiều ngày)
  - Làm ethnography (cần quan sát user trong context thật)
  - Chạy usability testing (cần user tương tác với app)
- **Tại sao nghiêm trọng**: Nếu skill hứa qualitative research mà không deliver được, nó sẽ thay thế bằng "suy đoán từ data thứ cấp" — tức là inference, không phải research. Nguy hiểm vì output sẽ trông như primary research nhưng thực chất là extrapolation.
- **Gợi ý**: Tách rõ 2 vai trò:
  - **AI Researcher THỰC SỰ LÀM**: Secondary research (web search, papers, reports), behavioral framework application, data synthesis, hypothesis generation, research design
  - **AI Researcher THIẾT KẾ ĐỂ HUMAN THỰC HIỆN**: Interview guides, survey questionnaires, diary study protocols, usability test plans → output là "research plan", human team execute, AI analyze results

#### [CRITICAL] Pricing Research Methods — Cần survey thật, AI không chạy được
- **Góc phản biện**: Feasibility
- **Vấn đề**: Phần D liệt kê Van Westendorp, Gabor-Granger, conjoint analysis. Cả 3 phương pháp này **đều yêu cầu survey với user thật**:
  - Van Westendorp: hỏi user 4 câu về price perception
  - Gabor-Granger: hỏi user "bạn có mua ở giá X không?"
  - Conjoint: hỏi user chọn giữa các package
- AI không có access đến user để chạy survey.
- **Tại sao nghiêm trọng**: Nếu ID tăng giá 20% dựa trên "pricing research" mà thực ra chỉ là AI tổng hợp best practices từ web — đó không phải research, đó là guessing with extra steps. Quyết định pricing cần data thật từ user thật.
- **Gợi ý**: Researcher skill output cho pricing là: (1) **Research design** — thiết kế survey Van Westendorp/conjoint cho team chạy, (2) **Secondary pricing intelligence** — competitor pricing, industry benchmarks, pricing psychology principles, (3) **Analysis** — khi team thu được survey results, Researcher phân tích.

#### [MAJOR] Mode D "Assumption Validation" — Overlap với The Evil
- **Góc phản biện**: Blind Spots
- **Vấn đề**: The Evil đã có nhiệm vụ challenge assumptions. KB entries đã tag `⚠️ Assumption` theo design. Mode D của Researcher "nhận 1 assumption → research để validate" nghe giống The Evil nhưng bằng research thay vì logic. Ranh giới không rõ: khi nào gọi The Evil, khi nào gọi Researcher Mode D?
- **Tại sao nghiêm trọng**: Overlap không rõ → Sếp phải tự quyết định gọi ai → cognitive load tăng → cả 2 có thể không được gọi vì "chắc skill kia lo rồi".
- **Gợi ý**: Phân rõ:
  - **The Evil**: Challenge logic + internal data consistency (không cần external data)
  - **Researcher Mode D**: Validate bằng **external evidence** (web search, papers, market data) — chỉ kích hoạt khi assumption cần dữ kiện bên ngoài project

#### [MAJOR] "On-demand" = Có thể không ai gọi
- **Góc phản biện**: Pre-mortem
- **Vấn đề**: Các specialist đã có research built-in. Social Specialist không cần gọi Researcher trước khi phân tích — nó tự research context. Growth Strategist tự tìm data. Nếu Researcher là on-demand thuần, ai sẽ nhớ gọi nó? Sếp phải tự nhận ra "cần research" — nhưng Sếp bận, và hiện tại workflow chạy mà không có Researcher.
- **Tại sao nghiêm trọng**: Skill tồn tại nhưng không được dùng = waste. Đặc biệt với external research — giá trị lớn nhất khi được làm TRƯỚC khi specialist phân tích, không phải sau.
- **Gợi ý**: Thêm **trigger tự nhiên** — không phải proactive scan, mà là: khi specialist bắt đầu phân tích market chưa có data trong KB (ID/TW/US), specialist tự raise "KB thiếu context cho market này" → suggest gọi Researcher trước. Hoặc: khi Sếp nói "phân tích market X" mà KB entries cho X < 5 dòng → auto-suggest "Nên chạy Researcher Mode B trước?"

#### [MAJOR] External Data ≠ Free Data
- **Góc phản biện**: Feasibility
- **Vấn đề**: Report nói "external-first" và liệt kê market sizing, TAM/SAM, CAC/LTV benchmarks, retention benchmarks. Nhưng data này thường nằm sau paywall:
  - Sensor Tower / data.ai: $$$$ subscription
  - Statista market reports: $$$
  - App Annie (now data.ai): paid tiers
  - RevenueCat State of Subscriptions: free nhưng aggregated, không specific cho "Japanese dictionary apps in Indonesia"
- Web search chỉ cho fragments, outdated data, hoặc blog posts citing paid reports.
- **Tại sao nghiêm trọng**: Nếu skill hứa "market sizing cho ID" mà web search chỉ cho data 2023 từ 1 blog post → output trông legitimate nhưng accuracy thấp. Đặc biệt niche "Japanese dictionary" ít public data hơn "language learning" chung.
- **Gợi ý**: Skill phải có **"data confidence" rating** cho mỗi output: (1) Verified — data từ nguồn uy tín, gần đây, (2) Estimated — suy luận từ nhiều nguồn partial, (3) Speculative — dựa trên proxies và assumptions. Và phải ghi rõ nguồn + ngày data.

#### [MINOR] Data Synthesis Mode C — Ranh giới mờ với Leader MKT
- **Góc phản biện**: Blind Spots
- **Vấn đề**: Leader MKT đã có nhiệm vụ "phân rã business metrics" và "route đến đúng Department Leader để drill-down". Mode C của Researcher "nhận data từ nhiều nguồn, kết nối thành unified insight" nghe tương tự. Sự khác biệt là gì?
- **Gợi ý**: Phân rõ: Leader MKT = diagnostic (metric nào gây vấn đề, route đến ai sửa). Researcher Mode C = generative (tìm insight MỚI mà không ai hỏi, từ việc kết nối data vốn không liên quan). Leader MKT hỏi "tại sao revenue giảm?", Researcher Mode C hỏi "có pattern nào ẩn giữa social + UA + product data mà chưa ai nhìn thấy?"

#### [MINOR] Asian Market Cultural Framework — Quá generic để actionable
- **Góc phản biện**: Logic & Data
- **Vấn đề**: Bảng so sánh JP/TW vs VN/ID liệt kê những điều khá hiển nhiên: "JP coi trọng quality", "VN dùng MoMo". Đây là description, không phải insight. Câu hỏi thực sự: những khác biệt này translate thành **hành động cụ thể gì** cho Mazii mà team chưa làm?
- **Gợi ý**: Khi research cultural differences, output phải kèm **"Therefore..." statement** — "VN users prefer social proof → Therefore: testimonial-heavy onboarding, đặt social proof block trước paywall". Nếu không có "Therefore" → chưa phải insight, chỉ là fun fact.

### Cognitive Bias Check
- **Local vs Global Optima**: Đang tối ưu thiết kế skill (local) mà chưa hỏi câu hỏi lớn hơn: liệu Mazii cần 1 AI researcher hay cần 1 **human researcher** part-time + AI hỗ trợ? Với budget 310-576M/tháng và team 9+ người, 1 human junior researcher có thể làm qualitative + quantitative research thật — AI skill chỉ hỗ trợ synthesis + secondary research.
- **Availability Heuristic**: 6 behavioral frameworks được chọn vì phổ biến (dễ search trên web), không phải vì đã verify framework nào phù hợp nhất với language learning app users cụ thể. SDT có academic validation cho MALL — nhưng Hook Model, BJ Fogg cho language apps thì chưa rõ.

### Pre-mortem: 3 kịch bản thất bại

**1. "Framework Buffet" — Skill biết nhiều nhưng không sâu** (Xác suất: **Cao**)
- Nguyên nhân: SKILL.md list 6+ frameworks mà không có decision tree. Khi được hỏi "tại sao user ID churn?", skill áp dụng tất cả frameworks → output dài 3000 từ, mỗi framework 1 đoạn, không framework nào được dig deep đủ để actionable. Sếp đọc xong vẫn không biết làm gì.
- Dấu hiệu cảnh báo sớm: Output đầu tiên của skill có >3 frameworks trong 1 report mà mỗi cái chỉ 1-2 đoạn. Sếp phải hỏi lại "vậy rốt cuộc nên làm gì?"

**2. "Elegant Guessing" — Output trông như research nhưng là suy đoán** (Xác suất: **Cao**)
- Nguyên nhân: External data cho niche "Japanese dictionary app" rất ít. Skill phải extrapolate từ "language learning apps nói chung" hoặc "education apps nói chung" → khoảng cách giữa proxy data và Mazii-specific reality có thể rất lớn. Output dùng ngôn ngữ confident ("user ID có price sensitivity cao") nhưng dựa trên 1 blog post 2023 về "Southeast Asian app market".
- Dấu hiệu cảnh báo sớm: Output không ghi rõ data source hoặc ghi source nhưng source là blog aggregator (không phải primary research). "Data confidence" rating vắng mặt hoặc toàn Verified mà source không tương xứng.

**3. "Ghost Skill" — Tần suất thấp hơn dự kiến** (Xác suất: **Thấp**)
- Nguyên nhân: Sếp dự kiến chỉ dùng 2-3 lần/tháng, đây là by design — không phải failure. Risk chỉ xảy ra nếu Sếp quên gọi trong >2 tháng liên tiếp.
- Dấu hiệu cảnh báo sớm: Sau 2 tháng, check log — nếu Researcher được gọi 0 lần thì cần nhắc nhở. Nhưng 2-3 lần/tháng là đủ nếu mỗi lần output được ghi KB và các skill khác đọc.

### Kill Question

> **Trong 3 modes đề xuất, mode nào skill có thể deliver output với confidence ≥ "Estimated" chỉ bằng web search (không cần human survey/interview/internal data tool)?**

Câu hỏi này buộc phải đối mặt với giới hạn thực tế của AI-only external research. Với việc đã tách rõ "AI trực tiếp làm" vs "AI thiết kế → Human thực hiện", câu hỏi này giờ áp dụng cho phần AI trực tiếp làm của mỗi mode.

---

## Phần 5: Tóm tắt & Recommended Next Steps

### Đánh giá tổng quan

| Khía cạnh | Đánh giá |
|-----------|----------|
| Gap analysis | **Solid** — 6 gaps đều verified từ KB, đúng priority |
| Framework research | **Reasonable → Improved** — đã thêm decision tree context → framework |
| Skill design (modes) | **Reasonable → Improved** — đã tách AI làm vs Human làm, đã loại Mode D overlap, đã phân biệt Mode C vs Leader MKT |
| Feasibility | **Weak → Reasonable** — đã tách rõ giới hạn AI-only research, AI thiết kế cho human execute |

### Recommended Next Steps

1. ~~Quyết định scope~~: **Đã quyết định** — AI skill + human research support (AI thiết kế research plan, human execute, AI phân tích results)
2. **3 modes** (A: User Insight Deep-dive, B: Market Intelligence, C: Data Synthesis). Mode A giới hạn ở secondary behavioral research + framework application. Mode D đã loại bỏ, delegate về The Evil.
3. ~~Xây decision tree cho frameworks~~: **Đã xây** — decision tree map tình huống → framework phù hợp + quy tắc tối đa 2 frameworks/question
4. **Bắt buộc data confidence rating**: Mỗi finding phải tag Verified/Estimated/Speculative + source + date
5. **Review sau 2 tháng**: Kiểm tra log — Sếp có gọi 2-3 lần/tháng không? Output có được ghi KB và các skill khác có đọc không?

---

*Report generated: 08/04/2026*
*Reviewed by: The Evil (Brutal mode, 5 angles)*
