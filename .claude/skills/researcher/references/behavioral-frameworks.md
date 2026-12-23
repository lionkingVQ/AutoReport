# Behavioral Frameworks — Decision Tree & Chi tiết

> Reference cho Researcher khi cần chọn framework phân tích hành vi user — mapping tình huống sang đúng behavioral framework.

---

## Cây quyết định: Tình huống → Framework

> **Quy tắc**: Chọn tối đa 2 frameworks chính cho mỗi research question. Nếu cần >2, tách thành multiple research questions.

| Tình huống (Context) | Framework chính | Câu hỏi framework đặt ra |
|---|---|---|
| User không quay lại / bỏ app | SDT + COM-B | SDT: nhu cầu nội tại nào thất bại (Autonomy/Competence/Relatedness)? COM-B: thiếu Capability, Opportunity, hay Motivation? |
| User dùng nhưng không trả tiền | JTBD + Prospect Theory | JTBD: user thuê app làm gì, free đủ chưa? Prospect Theory: loss/gain framing nào thúc đẩy conversion? |
| User trả tiền nhưng cancel | Hook Model + Loss Aversion | Hook Model: habit loop đứt ở đâu? Loss Aversion: perceived loss khi cancel có đủ lớn? |
| User mới không engage | BJ Fogg B=MAP | Chẩn đoán: thiếu Motivation, Ability, hay Prompt? |
| Cần hiểu segment behavior | JTBD + SDT | JTBD: jobs khác nhau thế nào giữa các segment? SDT: nhu cầu autonomy/competence/relatedness khác gì? |

---

## Chi tiết từng Framework

### 1. Jobs-to-be-Done (JTBD)

**Core**: Người dùng không "mua sản phẩm" — họ "thuê" sản phẩm để hoàn thành 1 công việc.

**3 loại jobs:**
- **Functional job**: "tra/hiểu tiếng Nhật" — nhiệm vụ cụ thể cần hoàn thành
- **Social job**: "chứng minh năng lực cho career/du học" — cách người khác nhìn mình
- **Emotional job**: "cảm thấy tự tin, không bị lạc" — cảm xúc muốn đạt được

**Competing against**: Google Translate, sách giáo trình, lớp học, không làm gì cả

**Khi nào dùng**: Khi cần hiểu user thuê app làm gì, đặc biệt khi so sánh với đối thủ hoặc khi user dùng nhưng không trả tiền
**Khi nào KHÔNG dùng**: Khi vấn đề là habit/retention (Hook Model phù hợp hơn) hoặc khi vấn đề là cảm xúc/motivation sâu (SDT phù hợp hơn)

**Câu hỏi research điển hình:**
- User đang "thuê" Mazii để làm gì? Functional/Social/Emotional job nào?
- Free version đã hoàn thành job đủ tốt chưa? Nếu rồi → không có lý do trả tiền
- User đang "thuê" gì khác thay Mazii? (competing alternatives)

---

### 2. BJ Fogg Behavior Model (B = MAP)

**Core**: Behavior = Motivation + Ability + Prompt — cả 3 phải có cùng lúc tại cùng thời điểm.

**3 yếu tố:**
- **Motivation**: Có muốn làm không? (pleasure/pain, hope/fear, social acceptance/rejection)
- **Ability**: Có làm được dễ dàng không? (time, money, physical effort, brain cycles, social deviance, non-routine)
- **Prompt**: Có trigger đúng lúc không? (notification, visual cue, environmental trigger)

**Khi nào dùng**: Khi 1 hành vi cụ thể không xảy ra (không sign up, không học, không mua) — để chẩn đoán thiếu yếu tố nào
**Khi nào KHÔNG dùng**: Khi vấn đề ở cấp strategy (vì sao user bỏ app hoàn toàn) thay vì cấp hành vi cụ thể

**Chẩn đoán nhanh:**
- User muốn nhưng không làm → check Ability (quá khó?) hoặc Prompt (không có trigger?)
- User có thể nhưng không làm → check Motivation (không thấy giá trị?)
- User muốn, có thể, nhưng vẫn không làm → check Prompt (timing sai?)

---

### 3. Hook Model (Nir Eyal)

**Core**: 4 pha tạo habit: Trigger → Action → Variable Reward → Investment

**4 pha:**
- **Trigger**: External (notification, email) hoặc Internal (bored, curious, anxious)
- **Action**: Hành vi đơn giản nhất (mở app, tap 1 nút)
- **Variable Reward**: Kết quả không dự đoán được (streaks, leaderboards, nội dung mới, "aha" moments)
- **Investment**: User bỏ vào time/data/effort → tăng khả năng quay lại (saved words, study progress, streaks)

**Khi nào dùng**: Khi user đã dùng nhưng không quay lại (habit loop), hoặc khi thiết kế retention mechanics
**Khi nào KHÔNG dùng**: Khi user chưa bao giờ dùng app (onboarding problem, không phải habit problem)

**Chẩn đoán:**
- User không mở app lại → Trigger phase yếu (không có internal trigger, external trigger bị ignore)
- User mở nhưng không làm gì → Action phase yếu (quá nhiều steps, cognitive load cao)
- User làm nhưng không quay lại → Variable Reward yếu (kết quả nhàm chán, predictable)
- User quay lại nhưng dần bỏ → Investment phase yếu (không có sunk cost, progress không visible)

---

### 4. Self-Determination Theory — SDT (Deci & Ryan)

**Core**: 3 nhu cầu bẩm sinh: Autonomy + Competence + Relatedness. Thỏa mãn cả 3 → intrinsic motivation bền vững.

**3 nhu cầu:**
- **Autonomy**: "Tôi chọn" — cảm giác kiểm soát, tự quyết định cách học
- **Competence**: "Tôi giỏi hơn" — cảm giác tiến bộ, thành thạo, đạt được mục tiêu
- **Relatedness**: "Tôi thuộc về" — kết nối với người khác, cộng đồng, không đơn độc

**Academic validation**: Đã validate trực tiếp trong nghiên cứu MALL (Mobile-Assisted Language Learning) — apps thỏa mãn cả 3 nhu cầu có retention cao nhất.

**Khi nào dùng**: Khi cần hiểu motivation sâu — tại sao user học/bỏ học, đặc biệt cho language learning apps (đã có academic validation)
**Khi nào KHÔNG dùng**: Khi vấn đề là pricing/packaging (Prospect Theory phù hợp hơn) hoặc khi cần chẩn đoán hành vi cụ thể (BJ Fogg phù hợp hơn)

**Chẩn đoán:**
- Autonomy thấp → user cảm thấy bị ép (forced path, no choice in content/method)
- Competence thấp → user cảm thấy không tiến bộ (no visible progress, too hard/easy)
- Relatedness thấp → user cảm thấy cô đơn (no community, no shared experience)

**Quan trọng**: Intrinsic motivation (học vì thích) bền hơn extrinsic (học vì thưởng/điểm). Gamification (extrinsic) có thể kickstart nhưng không thay thế intrinsic.

---

### 5. COM-B Model (Michie et al.)

**Core**: Behavior = Capability + Opportunity + Motivation

**3 yếu tố:**
- **Capability**: Physical (kỹ năng sử dụng) + Psychological (kiến thức, hiểu biết)
- **Opportunity**: Physical (thời gian, thiết bị, resources) + Social (norms, peer influence)
- **Motivation**: Reflective (beliefs, plans, goals) + Automatic (habits, emotions, impulses)

**Khi nào dùng**: Khi cần chẩn đoán rào cản hành vi — user không làm X vì không thể, không có cơ hội, hay không muốn?
**Khi nào KHÔNG dùng**: Khi đã biết rào cản rồi và cần thiết kế giải pháp (chuyển sang framework phù hợp với loại rào cản)

**Chẩn đoán cho Mazii:**
- User không học mỗi ngày → Capability (không biết dùng feature?), Opportunity (không có time/reminder?), hay Motivation (không thấy ý nghĩa?)?
- User không upgrade → Capability (không biết có premium?), Opportunity (payment method?), hay Motivation (free đủ rồi?)?

**Khác biệt với BJ Fogg**: COM-B tập trung vào **rào cản** (tại sao không), BJ Fogg tập trung vào **conditions** (cần gì để xảy ra). COM-B rộng hơn (bao gồm social norms), BJ Fogg cụ thể hơn (trigger timing).

---

### 6. Prospect Theory / Loss Aversion (Kahneman & Tversky)

**Core**: Losses cảm thấy đau gấp ~2x so với gains tương đương. Con người quyết định dựa trên framing (cách trình bày), không chỉ logic.

**Key principles:**
- **Loss aversion**: "Bạn sẽ mất streak 30 ngày" mạnh hơn "Giữ streak đi"
- **Endowment effect**: User đánh giá cao hơn cái đang có access → trial tạo ownership
- **Anchoring**: Giá đầu tiên user thấy = anchor → giá sau đó so sánh với anchor
- **Framing**: Cùng 1 sự thật, frame khác → quyết định khác

**Khi nào dùng**: Khi cần thiết kế framing cho conversion, pricing, churn prevention — bất kỳ gì liên quan loss/gain
**Khi nào KHÔNG dùng**: Khi vấn đề là UX/usability (BJ Fogg phù hợp hơn) hoặc long-term motivation (SDT phù hợp hơn)

**Ứng dụng cho Mazii:**
- Trial hết hạn = loss frame ("Bạn sắp mất access 10,000 từ đã lưu") → thúc đẩy conversion
- Streak về 0 = loss frame → thúc đẩy daily engagement
- "Tiết kiệm 60%" (anchored to monthly price) vs "299K/năm" → frame nào convert tốt hơn?
- Subscription renewal: user quen service → sợ mất access → tiếp tục trả (status quo bias)

---

## Insight bổ sung cho Language Learning Apps

**Từ research học thuật:**
- **L2 Grit** (kiên trì nỗ lực) là predictor mạnh nhất cho việc user có bỏ app hay không — không phải age, không phải motivation ban đầu
- **Tuần 2-4 là "vùng chết"** — motivation ban đầu rơi, habit chưa hình thành
- **Performance expectancy** — users tin app sẽ giúp mình thì resilient hơn với dropout
- **Bundled services** (dictionary + flashcards + grammar) perceived value cao hơn standalone

**Subscription psychology:**
- Free trial converts có satisfaction cao hơn và churn thấp hơn direct subscribers
- Mental accounting: user đánh giá thấp cumulative cost subscription vs one-time purchase
- Bundled services perceived value cao hơn → justify subscription price
