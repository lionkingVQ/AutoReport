# Communication Playbook — Khung 4 mục

> Reference cho `campaign-holder` Stage 5 — Planner-role (Campaign Holder tự làm) + Copywriter BẮT BUỘC đọc trước khi đề xuất Activation Plan / Key message theo phase.
>
> **Trạng thái:** Khung template — file này chỉ giữ KHUNG, KHÔNG chứa dữ liệu thật của sản phẩm. Campaign đã chạy + bài học rút ra được learning-loop skill + em-thu-ky bồi đắp vào `knowledge-base/` sau mỗi campaign wrap-up (đích ghi cụ thể ở mục 2.1). Đọc `knowledge-base/` lúc chạy, KHÔNG chép số thật vào đây.

---

## 1. Campaign Patterns — Mẫu campaign phổ biến

Pattern = kiến trúc campaign đã được validate ở nhiều industry, dùng làm reference lúc dựng phase + chọn hook.

### 1.1 Engagement Pattern
- **Mục đích:** Tạo tương tác, tăng engagement với brand mà chưa cần chuyển đổi.
- **Cấu trúc:** Trigger → Emotion → Action nhỏ → Reward.
- **Ví dụ:** UGC challenge, minigame, quiz, poll.
- **Phù hợp:** Community building, brand campaign, engagement dip recovery.

### 1.2 Feature Adoption Pattern
- **Mục đích:** Đẩy users dùng tính năng mới.
- **Cấu trúc:** Awareness (feature exists) → Understanding (nó làm gì) → Trial (thử miễn phí / tutorial) → Habit (dùng lặp lại).
- **Ví dụ:** Feature launch campaign, tutorial series.
- **Phù hợp:** Camp truyền thông tính năng.

### 1.3 Brand Awareness Pattern
- **Mục đích:** Tăng nhận biết thương hiệu, thay đổi perception.
- **Cấu trúc:** Reach broad → Story-driven content → Repeated exposure → Brand association.
- **Ví dụ:** Brand story campaign, rebranding, positioning campaign.
- **Phù hợp:** Camp truyền thông thương hiệu, market entry.

### 1.4 Seasonal Pattern (kỳ thi chứng chỉ / Tết / Back-to-school / …)
- **Mục đích:** Bắt sóng nhu cầu tăng đột biến theo mùa.
- **Cấu trúc:** Pre-season (teasing) → Peak (event) → Post-season (retention / recap).
- **Ví dụ:** Minicamp bám kỳ thi chứng chỉ (lịch mùa vụ đọc từ `knowledge-base/insights/global.md` + file insight theo thị trường), Tết campaign.
- **Phù hợp:** Camp có seasonal driver.

### 1.5 Campaign thành công của sản phẩm — đọc từ knowledge-base
Pattern rút từ campaign đã chạy KHÔNG lưu trong file skill này. Trước khi chọn pattern, đọc lịch sử campaign của sản phẩm ở `knowledge-base/` (đường dẫn cụ thể ở mục 2.1) rồi đối chiếu với 4 pattern trên. Chưa có tiền lệ cho archetype đang làm → ghi rõ "chưa có tiền lệ", KHÔNG suy diễn.

---

## 2. Best Practices — Bài học kinh nghiệm

### 2.1 Campaign thành công của sản phẩm — đọc/ghi ở knowledge-base

Sau mỗi retrospective được approve, em-thu-ky ghi vào `knowledge-base/`, KHÔNG ghi vào file skill này:

| Loại nội dung | Đích ghi |
|---|---|
| Pattern + bài học campaign (cross-market) | `knowledge-base/insights/global.md` |
| Pattern theo từng thị trường | file insight của thị trường đó trong `knowledge-base/insights/` |
| Task đã chốt sau campaign (tracking) | `knowledge-base/actions/[country]/[dept].md` |
| Bài học từ vòng lặp tự cải thiện (số thật đã chấm → playbook) | thư mục context trong `knowledge-base/insights/loops/`, theo `knowledge-base/insights/loops/SCHEMA.md` |

Lúc dựng Activation Plan: đọc các đích trên để lấy campaign đã chạy + kết quả thật; không có entry → không giả định có tiền lệ.

### 2.2 Industry Case Studies
Reference case study công khai của app cùng ngành — danh sách đối thủ theo sản phẩm đọc từ `knowledge-base/vertical/competitors.md`.

Kết quả researcher scan competitor campaign ghi vào `knowledge-base/insights/`, KHÔNG ghi vào file này.

### 2.3 Lessons Learned
Bài học rút ra từ campaign trước nằm ở `knowledge-base/insights/` (pattern) + `knowledge-base/actions/[country]/[dept].md` (task đã chốt) — đọc lúc chạy, KHÔNG chép vào file này.

---

## 3. Communication Strategy — Khung chiến lược truyền thông

### 3.1 Communication Objectives
Mỗi campaign nên có objectives ở 3 mức:
- **Awareness** — biết đến brand/product/feature
- **Consideration** — cân nhắc / so sánh
- **Preference** — chọn brand này thay vì competitor
- **Action** — install / subscribe / buy
- **Advocacy** — giới thiệu người khác

Chọn 1-2 mức làm primary tuỳ Campaign Objectives (Stage 1.2).

### 3.2 Audience Journey Mapping
Đối với mỗi persona (Stage 2), map journey:
- **Trigger** — gì kích hoạt user nghĩ đến nhu cầu?
- **Search** — user tìm giải pháp ở đâu?
- **Consider** — cân nhắc dựa trên tiêu chí gì?
- **Purchase / Try** — quyết định thế nào?
- **Post-purchase** — sau khi mua/thử làm gì?

Journey này sẽ định hướng Customer journey theo phase ở Stage 4.

### 3.3 Messaging Strategy
- **Core Message** — 1 câu nói tất cả về campaign (từ Key Message ở Stage 3)
- **Sub-messages** — 3-5 sub-message tailored cho segment / phase
- **RTB (Reason To Believe)** — bằng chứng gì làm message credible (feature spec, testimonial, data, expert endorsement)
- **CTA per channel** — action user cần làm trên mỗi kênh

Framework: `message-architecture` skill (đã có).

### 3.4 Phase Strategy
Quyết định số phase + role mỗi phase:
- **1-phase** — burst campaign, 1 hit lớn (Black Friday sale)
- **2-phase** — teasing → main (brand launch)
- **3-phase** — teasing → booming → sustain (feature launch, seasonal)
- **4-phase** — pre-launch → launch → boost → wrap-up (major campaign)
- **5+ phase** — long-form community campaign (rare)

---

## 4. Activation Patterns — Cơ chế activation cụ thể

Chọn 1-3 activation pattern tuỳ Big Idea + Key Hook (Stage 4-5).

### 4.1 Challenge
User được thử thách làm gì đó, có reward (material / social).
- Ví dụ: "7 ngày học 50 từ mới cùng app, chia sẻ hành trình"
- Phù hợp: engagement, community, feature adoption
- Rủi ro: no participation → key hook fail

### 4.2 Tutorial
Series content dạy user dùng feature / achieve goal.
- Ví dụ: "3 bước ôn thi chứng chỉ hiệu quả với tính năng AI kiểm ngữ pháp"
- Phù hợp: feature adoption, brand-as-expert positioning
- Rủi ro: content khô, không được xem hết

### 4.3 Storytelling
Kể câu chuyện thật của user / brand journey.
- Ví dụ: "Câu chuyện của Anh Long: từ N5 lên N2 trong 8 tháng"
- Phù hợp: brand campaign, aspirational
- Rủi ro: cần authenticity, không thể fake

### 4.4 UGC (User-Generated Content)
User tự tạo content về brand/product.
- Ví dụ: "Khoe điểm thi chứng chỉ của bạn với hashtag riêng của campaign"
- Phù hợp: community, engagement, social proof
- Rủi ro: no participants nếu incentive không đủ hoặc barrier cao

### 4.5 Community Activation
Kích hoạt community có sẵn (in-app community / FB group / …).
- Ví dụ: "Livestream chữa đề thi thử mỗi tối cuối tuần"
- Phù hợp: community-owned campaign, retention play
- Rủi ro: cần community đủ lớn + active

---

## Cách dùng playbook này (Stage 5.1)

1. Đọc Blueprint (Stage 4) — biết Big Idea + Phase Objectives + Customer journey.
2. Với mỗi phase, match Phase Objective vào Communication Objectives (mục 3.1) → xác định phase đang ở awareness / consideration / action.
3. Match Big Idea + Phase context vào Campaign Pattern (mục 1) → chọn 1 pattern chủ đạo cho campaign.
4. Với mỗi phase, chọn 1-3 Activation Pattern (mục 4) phù hợp với Phase Objective + audience journey đang ở stage nào.
5. Định hình Messaging Strategy (mục 3.3) cho từng phase — sub-message + RTB + CTA.
6. Best Practices (mục 2) → mở đúng đích trong `knowledge-base/` (bảng ở mục 2.1) xem có Lesson Learned nào áp dụng được cho campaign này không.

Output: Key Hook + Activation Plan theo phase (Stage 5.1a-d output).
