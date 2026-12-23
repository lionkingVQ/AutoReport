# Channel Playbook — Khung 4 mục

> Reference cho `campaign-holder` Stage 5 — Planner-role BẮT BUỘC đọc trước khi đề xuất Key channels + Supporting channels.
>
> **Trạng thái:** Khung template — file này chỉ giữ KHUNG. Hiệu suất kênh thật của sản phẩm KHÔNG lưu ở đây; nó được bồi đắp vào `knowledge-base/` + đọc từ `Reports/` sau mỗi campaign wrap-up (đích cụ thể ở mục 4.1).
>
> **Framework chọn kênh 6 bước** ở file riêng: `channel-selection-framework.md`.

---

## 1. Channel Roles — Vai trò của mỗi loại kênh

Mỗi kênh có 1-2 role chủ đạo. Chọn kênh cần match role với Phase Objective.

### Reach — Tiếp cận rộng
Kênh giúp campaign chạm nhiều mắt nhất trong thời gian ngắn.
- Paid ads (Meta / TikTok / Google UAC / ASA)
- Booking KOL macro tier
- Owned kênh có follower lớn (FB Page, IG, TikTok)
- Seeding group lớn / forum trending

### Education — Dạy user hiểu / dùng
Kênh truyền tải content dài, có giá trị thông tin.
- Owned blog / YouTube / podcast
- Booking KOL micro (creator-educator)
- Email newsletter / in-app tutorial
- Seeding cộng đồng chuyên môn (subreddit / discord học tập)

### Engagement — Tương tác 2 chiều
Kênh có comment / react / share dễ.
- Owned social (FB post, IG story, TikTok comment)
- Community (FB group, in-app community, Discord)
- Livestream / AMA

### Community — Xây dựng cộng đồng
Kênh giữ user quay lại, tạo bond với brand.
- In-app community
- FB group brand-owned
- Discord / Telegram group
- Newsletter dạng "câu lạc bộ"

### Conversion — Chuyển đổi thành hành động
Kênh có purchase intent cao, funnel ngắn.
- Paywall in-app
- Landing page + retargeting ads
- Email offer / push offer
- Banner in-app promo

### Retention — Giữ user quay lại
Kênh nhắc user quay lại app / brand.
- Push notification
- In-app banner / popup
- Email digest / re-engagement
- Retargeting ads dormant segment

---

## 2. Selection Rules — Quy tắc chọn kênh

**KHÔNG chọn kênh vì "có sẵn" hoặc "quen dùng".** Chọn theo 4 tiêu chí:

### 2.1 Campaign Objectives
Objective primary (Stage 1.2) → Channel Role → Kênh candidate.
- Business (Revenue) → Conversion channels
- Marketing (Install / Active) → Reach + Conversion channels
- Communication (Awareness / Engagement) → Reach + Engagement channels

### 2.2 Audience Behavior
Persona (Stage 2) đang ở đâu, dùng gì?
- Segment 18-24 VN → TikTok primary, FB secondary
- Segment 30-45 JP → FB / X (Twitter) / LINE
- Segment ôn thi chứng chỉ → YouTube (kênh dạy ngôn ngữ đích), FB group
- Segment cha mẹ mua cho con → FB, Zalo

### 2.3 Content Format
Message + Key Hook cần format nào?
- Long-form (>2 phút) → YouTube, blog, podcast
- Short-form video → TikTok, Reels, Shorts
- Static + caption → FB, IG feed, Threads
- Interactive (poll / quiz) → IG story, FB post, in-app minigame
- Live → FB Live, TikTok Live, YouTube Live

### 2.4 Budget & Resources
Kênh nào feasible với budget campaign + team capacity?
- Paid ads: cần ngân sách chạy đủ lâu để build data + optimization
- Booking KOL: cần budget + lead time — ngưỡng tối thiểu **≥3 tuần** kể từ lúc chốt danh sách tới ngày bài lên (đủ cho chốt rate + brief + sản xuất + duyệt; ngưỡng và lý do ở `knowledge-base/insights/channel-benchmarks.md` mục 3). Lead time thực tế của từng kênh lấy từ `Reports/Booking/` + `knowledge-base/kol-database/`; không book gấp sát ngày vào phase
- Owned social: cần design + content team capacity
- Seeding: cần seeding team + KOC pool

---

## 3. Channel Mix — Phối hợp nhiều kênh

### 3.1 Key Channels vs Supporting Channels
- **Key channels** (1-3 kênh): chiếm ≥70% budget + attention, chịu trách nhiệm chính đạt Phase Objective.
- **Supporting channels** (2-5 kênh): amplify + reach broader, chiếm ≤30% budget.
- Rule: đừng dàn budget đều 5-7 kênh — dilute effect, không kênh nào đủ mạnh để breakthrough.

### 3.2 Channel Sequencing (thứ tự bật kênh trong phase)
Không phải mọi kênh bật cùng lúc:
- **Teasing:** Owned social (build anticipation) + KOL micro (leaked hint) → chưa bật paid ads/booking macro.
- **Booming (peak):** All kênh bật cùng lúc — paid ads + booking macro + seeding + owned amplify.
- **Sustain / Wrap-up:** Retargeting + email + in-app msg (giữ momentum), tắt dần paid + booking.

### 3.3 Cross-channel Integration
Message + creative phải nhất quán cross-channel:
- Cùng Big Idea + Key Message
- Cùng visual key element (color, mascot, hashtag)
- Cross-CTA (kênh A trỏ về kênh B: KOL FB → landing page, banner in-app → paywall)
- Tracking parameter (UTM, deep link) để measure cross-channel journey

---

## 4. Best Practices — Bài học kênh

### 4.1 Hiệu suất kênh của sản phẩm — đọc từ knowledge-base + Reports

Số thật per thị trường × kênh × loại campaign (reach, ER, ROAS, lead time) KHÔNG lưu trong file skill này. Đọc lúc chạy:
- `knowledge-base/strategy/channel-evolution-lessons.md` — hành trình kênh + bài học theo từng thị trường.
- `knowledge-base/insights/social-media-multi-market.md` — pattern hiệu suất kênh social theo thị trường.
- `Reports/Social/`, `Reports/UA/`, `Reports/Campaigns/` — benchmark historical theo kỳ (lấy từ report gần nhất, KHÔNG chép cứng vào đây).
- Bài học từ vòng lặp tự cải thiện: thư mục context trong `knowledge-base/insights/loops/` (schema ở `knowledge-base/insights/loops/SCHEMA.md`).
- `knowledge-base/insights/channel-benchmarks.md` — benchmark ngành (mục 1) + ngưỡng vận hành (mục 3); mục 2 là đích ghi dải hiệu suất thật của kênh sau mỗi campaign wrap-up.

Khung ghi chép khi phân tích (điền trong file phân tích của campaign, không lưu lại trong file skill này):

| Thị trường | Kênh | Objective work well | Hiệu suất historical + nguồn | Ghi chú |
|---|---|---|---|---|
| … | … | … | … | … |

Chưa có entry cho cặp thị trường × kênh đang xét → ghi "chưa có tiền lệ" + flag test nhỏ trước khi commit budget lớn.

### 4.2 Industry Benchmarks
Benchmark ngành theo cặp kênh × thị trường sống ở `knowledge-base/insights/channel-benchmarks.md` mục 1 — đọc lúc chạy, KHÔNG chép số vào file này. Researcher scan competitor + industry data thì cập nhật vào đúng file đó.

Bốn trục phải tra trước khi chốt kênh (bảng ở KB có cột tương ứng):
1. **Engagement Rate** của kênh trong ngành — mốc so để biết ER campaign đang trên hay dưới ngành.
2. **Dải reach organic + xu hướng theo năm** — reach organic của nền tảng có thể dip theo năm; lấy mốc của đúng năm gần nhất, đừng dùng mốc cũ.
3. **Giờ peak, quy chiếu theo múi giờ của THỊ TRƯỜNG ĐÍCH** (không đổi sang giờ VN khi lên lịch đăng) — quyết định slot đăng bài của phase.
4. **Mức saturation của vertical** trên kênh đó — saturation cao = phải khác biệt hoá format/angle, KHÔNG phải tín hiệu loại kênh.

Cách dùng: lấy benchmark của kênh + thị trường đang xét làm mốc so, nếu KB chưa có mốc thì flag "chưa có benchmark" thay vì lấy con số của thị trường khác.

### 4.3 Lessons Learned
Bài học kênh rút ra từ retrospective ghi vào `knowledge-base/insights/` (pattern) + `knowledge-base/actions/[country]/[dept].md` (task đã chốt) — file skill này không giữ nội dung đó.

---

## Cách dùng playbook này (Stage 5.1)

**Đọc CÙNG với `channel-selection-framework.md`** — playbook cung cấp **kiến thức** (roles + rules + mix + benchmark), framework cung cấp **quy trình 6 bước** để áp kiến thức vào campaign cụ thể.

1. Đọc Blueprint (Stage 4).
2. Đọc `channel-selection-framework.md` — chạy 6 bước phân tích.
3. Với mỗi phase, dùng bảng Channel Roles (mục 1) match Phase Objective → shortlist kênh candidate.
4. Áp Selection Rules (mục 2) lọc kênh candidate → xác định Key + Supporting.
5. Dùng Channel Mix (mục 3) quyết định sequencing + cross-integration.
6. Check Best Practices (mục 4) — mở các nguồn `knowledge-base/` + `Reports/` liệt kê ở mục 4.1 xem có lesson learned nào áp dụng?

Output: Key channels + Supporting channels + Explain why cho từng kênh (Stage 5.1b-c).
