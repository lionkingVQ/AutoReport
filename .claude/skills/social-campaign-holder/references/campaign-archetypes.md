# Campaign Archetypes — Workflow & KPI Framework (Generic)

> File này chứa **principles generic** cho 7 archetypes — áp dụng cho bất kỳ subscription app nào.
> Benchmark numbers cụ thể (từ campaign đã chạy) → đọc `projects/<mã dự án>/benchmarks.md`.
> Lessons learned được cập nhật sau mỗi retrospective.

---

## Tổng quan 7 Archetypes

| # | Archetype | Focus chính | Duration typical | Primary KPI tầng |
|---|-----------|-------------|-----------------|------------------|
| 1 | JLPT Countdown | Engagement trước kỳ thi | 8-12 tuần | Truyền thông (ER) |
| 2 | JLPT Results | Conversion sau kỳ thi | 10-14 ngày | Kinh doanh (Doanh thu) |
| 3 | Seasonal/Cultural | Brand awareness + engagement | 2-4 tuần | Truyền thông (Reach) |
| 4 | Product Launch | Feature awareness | 1-3 tuần | Truyền thông (Reach) |
| 5 | Growth/Viral | User acquisition mới | 2-6 tuần | Marketing (NU + Followers) |
| 6 | Retention/Win-back | Re-engage churned users | Ongoing | Marketing (Re-engagement Rate) |
| 7 | Engagement Boost | Tăng ER/tương tác | 1-4 tuần | Truyền thông (ER) |

Archetype #1 (JLPT Countdown) và #2 (JLPT Results) là Mazii-specific cho app học tiếng Nhật. Với app khác, có thể thay bằng archetype tương đương: **"Pre-Event Learning Push"** và **"Post-Event Results Moment"**.

---

## 1. JLPT Countdown (hoặc Pre-Event Learning Push)

### Khi nào dùng
- 2-3 tháng TRƯỚC kỳ thi / sự kiện học tập lớn
- User đang trong giai đoạn chuẩn bị, motivation cao, sẵn sàng engage với content học tập
- Focus: Engagement, Brand Awareness (không phải conversion mạnh)

### Workflow đặc thù
1. **Xác định level target** (VD: JLPT N5/N4/N3/N2/N1 — mỗi level content khác nhau)
2. **Thiết kế content arc escalation**: Dễ → khó theo countdown
   - Đầu: vocabulary & grammar cơ bản
   - Giữa: practice questions, mock test snippets
   - Cuối: final sprint — tips, thư giãn, motivation
3. **Weekly milestone**: Mỗi tuần có theme rõ ràng
4. **Community element**: Challenge hàng tuần để tạo cảm giác học cùng nhau

### KPI Framework (3 tầng)

**Primary KPI tầng**: Truyền thông (ER là chính)

**Tầng 1 — Kinh doanh**: Secondary
- Orders, RE: baseline + 10-15%
- CR_NU: > baseline trung bình

**Tầng 2 — Marketing**: Secondary
- NU: > 1.5x NU trung bình tháng trước

**Tầng 3 — Truyền thông (PRIMARY)**:
- **ER** (Primary) — > ER trung bình page trong 4 tuần trước
- Save Rate — > trung bình (learning content được save nhiều)
- Reach — baseline + 20-30%
- Series completion — > 30% user theo từ đầu đến cuối

**Failure threshold**: ER giảm dưới 50% baseline sau 3 tuần → điều chỉnh content hoặc format

### Timeline mẫu (12 tuần)
```
Pre-launch (1 tuần): Teaser — "Còn [X] tuần — bạn đã sẵn sàng?"
Launch (1 tuần):     Introduce series format, mời join
Sustain (8 tuần):    Weekly content arc (vocab → practice → sprint)
Wrap-up (1 tuần):    Final tips, good luck messages
Retrospective (1 tuần): Thu thập kết quả, update KB
```

### Lưu ý cross-market
Adapt theo độ quan tâm của user trong từng market với event này. Đọc `{project}-context.md` để biết market-specific notes.

---

## 2. JLPT Results (hoặc Post-Event Results Moment)

### Khi nào dùng
- NGAY SAU khi công bố kết quả kỳ thi / sự kiện
- User vừa biết kết quả → cảm xúc cao (vui đỗ / buồn trượt / quyết tâm tiếp)
- **Focus: Conversion & Revenue** (khác Countdown focus Engagement)
- Timing quan trọng: bắt đầu trong 1-3 ngày sau công bố

### Workflow đặc thù
1. **Xác định lịch công bố kết quả**: Tính theo timezone local
2. **Content arc theo emotion**:
   - Day 1-3: Celebration + Flex (cho người thành công) + Động viên (cho người chưa đạt)
   - Day 4-7: Sale push + KOL testimonials + UGC khuyến khích share
   - Day 8-cuối: Urgency + Đăng ký thi lại / level tiếp theo
3. **Cơ chế conversion**:
   - Flash sale mạnh (user có emotion peak)
   - Minigame flex kết quả / share kết quả
   - KOL booking — vinh danh / congratulate user đạt kết quả
   - Referral/UGC: share kết quả để nhận quà
4. **Cross-campaign comparison**: Bắt buộc so với camp cùng archetype trước đó

### KPI Framework (3 tầng)

**Primary KPI tầng**: Kinh doanh (Doanh thu là chính)

**Tầng 1 — Kinh doanh (PRIMARY)**:
- **RE (Doanh thu)** (Primary) — cross-reference với camp trước cùng archetype
- **Orders** (Primary)
- ARPPU
- CR_Tổng — > 2.0% (benchmark typical cho conversion-heavy camp)
- CR_NU — > 3.5%
- Chi phí: Me/Re < 25%

**Tầng 2 — Marketing**: Secondary
- NU: Secondary (event-driven thường ít NU)

**Tầng 3 — Truyền thông**:
- Reach: Baseline + measurable delta
- Mentions, Engagement: Secondary
- Booking: 5-15 posts tuỳ scale

**Failure threshold**: Doanh thu phase 1 (3 ngày đầu) dưới 30% kế hoạch → điều chỉnh concept hoặc tăng frequency

### Timeline mẫu (10-14 ngày)
```
Pre-launch (1-2 ngày trước ngày biết kết quả):
  Teaser — "Sẵn sàng xem kết quả chưa?" + Countdown
Day 1-3 (Blooming):
  Big reveal concept, social posts, KOL launch, minigame
Day 4-7 (Sustain):
  Sale push + UGC amplification + Testimonials
  Seeding trong communities
Day 8-cuối (Peak/Wrap-up):
  Urgency — đếm ngược + CTA đăng ký tiếp theo
  Close minigame, công bố winners
```

### Concept patterns đã dùng (reference)
- **"Flex kết quả"** — khuyến khích user thành công share điểm/thành tích
- **"Nhả vía đỗ đạt"** — văn hoá cầu may mắn (phù hợp thị trường Á)
- **"Vinh danh học viên"** — tri ân người đạt kết quả cao (cần execute chắc — nếu không cập nhật được sẽ phản tác dụng)

### Key learnings chung (cập nhật liên tục)
- Reach có thể vượt target nhưng revenue không tự động theo — conversion là bottleneck riêng
- Minigame cần thiết kế cơ chế dễ tham gia để không bị participation thấp
- Competitor cũng chạy camp tương tự cùng thời điểm — cần differentiation rõ

---

## 3. Seasonal/Cultural

### Khi nào dùng
- 2-4 tuần trước và trong sự kiện văn hoá/mùa (Tết, Golden Week, Ramadan, back-to-school, New Year)
- Timing: bắt đầu quá sớm user chưa có mood, quá muộn mất cơ hội

### Workflow đặc thù
1. **Verify event per market**: KHÔNG assume cross-market
   - Event này có ở market này không? (Ramadan → ID có, VN không; Tết âm → VN/TW có, ID không)
   - Thời gian chính xác? (Tết âm lịch thay đổi hàng năm)
   - Văn hoá local: cấm kỵ, tone phù hợp, visual style
   - Nguồn: KB trước, web search nếu cần
2. **Map content vào event timeline**:
   - Trước event: build anticipation
   - Trong event: celebration, interactive content, in-app game
   - Sau event: wrap-up, back-to-normal transition
3. **Localization**: Cùng concept, khác cultural execution

### KPI Framework (3 tầng)

**Primary KPI tầng**: Truyền thông (Reach là chính cho Brand Awareness)

**Tầng 1 — Kinh doanh**: Secondary
- RE, Orders: baseline hoặc baseline + small delta
- Holiday thường giảm conversion — focus awareness không push sale mạnh

**Tầng 2 — Marketing**: Secondary
- NU: baseline + measurable delta

**Tầng 3 — Truyền thông (PRIMARY)**:
- **Reach** (Primary) — > 120% reach trung bình cùng period năm trước (YoY)
- Mentions: Baseline + 50%
- Engagement: Baseline + 20%
- Booking: tuỳ scale (10-25 posts)

**Failure threshold**: Reach dưới 80% YoY sau tuần 1 → điều chỉnh concept hoặc tăng frequency

### Timeline mẫu (2-4 tuần)
```
Pre-event (1-2 tuần):  Teaser content, build anticipation
During event (1-2 tuần): Hero content, interactive posts, in-app game
Post-event (3-5 ngày):   Wrap-up, transition về content thường
```

### Lưu ý đặc biệt
- **Q4 đa event chồng chéo** (Halloween, 11/11, Black Friday, Christmas, year-end exam). Cần chọn event focus, không chạy tất cả
- **Ramadan** (Muslim-majority markets): 4 tuần, weekly themes
- **Tết / Lunar New Year** (Đông Á): cần game theo từng ngày Tết, lì xì in-app
- **Holiday = giảm conversion**: Không push sale mạnh trong chính holiday
- **Partnership model** ("Friends of brand"): tri ân top user + affiliate — có thể lặp lại cho nhiều dịp

---

## 4. Product Launch

### Khi nào dùng
- App có tính năng mới, update lớn, thay đổi pricing
- Cần coordination chặt với Product team

### Workflow đặc thù
1. **Hiểu rõ feature**: Đọc KB product/ hoặc hỏi user
   - Feature làm gì? Ai được lợi?
   - Timing launch? Rollout từng bước?
   - Messaging chính từ Product team?
2. **Social angle**: Feature → Benefit → Emotional hook
   - KHÔNG: "chúng tôi có tính năng mới X"
   - DÙNG: "bây giờ bạn có thể [lợi ích cụ thể] với [tính năng]"
3. **Cross-dept coordination**: Push noti (In-App Marketing), Sale/trial (Monetization), Paid boost (ua-paid-ads)
4. **Content arc**: Teaser → Reveal → Tutorial/Demo → Social proof

### KPI Framework (3 tầng)

**Primary KPI tầng**: Truyền thông (Reach launch posts)

**Tầng 1 — Kinh doanh**: Secondary
- RE: baseline + 10-20% trong tuần launch (nếu có trial/sale)
- CR_NU: > baseline

**Tầng 2 — Marketing**: Secondary-to-Primary
- Feature Adoption: > 20% increase trong 1 tuần launch (cần product data)
- App Updates: baseline + measurable delta

**Tầng 3 — Truyền thông (PRIMARY)**:
- **Reach launch posts**: > 150% avg reach thông thường
- Mentions: baseline + 50%
- Engagement: > avg ER page

**Failure threshold**: Launch post reach dưới avg page → boost hoặc re-post với angle khác

### Timeline mẫu (2-3 tuần)
```
Pre-launch (3-5 ngày): Teaser — hint về feature
Launch day:            Hero post — reveal, benefit-first
Post-launch (1-2 tuần): Tutorial, user reactions, tips & tricks
```

---

## 5. Growth/Viral

### Khi nào dùng
- Cần tăng follower mới, mở rộng audience
- Cần push install qua organic social
- Có cơ hội viral (trend hot, format mới)

### Workflow đặc thù
1. **Xác định growth mechanism**:
   - Viral content: shareability cao
   - UGC campaign: hashtag challenge, contest
   - Collab/Cross-promo: hợp tác page/influencer
   - Trend-riding: bắt trend
2. **Chọn validated content formula**: Đọc content playbook của project
3. **Design shareability**: "Tại sao người ta sẽ share?"
   - Emotional hook (cute, funny, surprising)
   - Identity signal (share để flex)
   - Utility (share để giúp)
4. **Track attribution**: UTM, CTA rõ (install, visit web)

### KPI Framework (3 tầng)

**Primary KPI tầng**: Marketing (NU) + Truyền thông (Follower growth)

**Tầng 1 — Kinh doanh**: Secondary
- RE: measurable delta từ organic traffic
- Installs attributed: baseline + measurable

**Tầng 2 — Marketing (PRIMARY)**:
- **NU** (Primary) — > 3x growth trung bình tháng trước
- Install attribution via UTM

**Tầng 3 — Truyền thông**:
- **Follower growth** (Primary) — > 3x growth trung bình
- Share Rate: > 1% (benchmark viral)
- Reach ngoài follower: > 60% total reach

**Failure threshold**: Follower growth < 1.5x sau 2 tuần → pivot angle/format

### Timeline mẫu (4 tuần)
```
Week 1: Test 2-3 content angles
Week 2: Double down angle thắng
Week 3: Peak — frequency cao nhất
Week 4: Sustain momentum, introduce variation
```

### Cảnh báo quan trọng
- **Viral ≠ Brand building**: Viral posts có thể không tạo follower growth. Đảm bảo content viral có brand connection, không chỉ entertainment
- **Quantity trap**: Team nhỏ nên focus 2-3 angles validated rồi iterate, không sản xuất nhiều để "thử"

---

## 6. Retention/Win-back

### Khi nào dùng
- Engagement giảm (ER giảm, session giảm, churn tăng)
- Re-engage users đã ngừng tương tác
- Sau period im lặng

### Workflow đặc thù
1. **Chẩn đoán trước khi chữa**: Tại sao user rời?
   - Content không còn relevant?
   - Post frequency sai?
   - Algorithm thay đổi?
   - Đối thủ tốt hơn?
2. **Segment churned audience**:
   - Recently churned (1-2 tuần) → dễ win-back nhất
   - Long-term inactive (1+ tháng) → cần hook mạnh
3. **Content strategy**: Gợi lại GIÁ TRỊ, không gợi lại bản thân
   - SAI: "Lâu không gặp! Quay lại nhé!"
   - ĐÚNG: Content giá trị cao khiến user muốn quay lại vì content
4. **Sync với In-App**: Push noti + social cùng hướng

### KPI Framework (3 tầng)

**Primary KPI tầng**: Marketing (Re-engagement Rate)

**Tầng 1 — Kinh doanh**: Secondary
- Return Paying Users: > 5% inactive re-paid
- RE recovery: measurable delta

**Tầng 2 — Marketing (PRIMARY)**:
- **Re-engagement Rate** (Primary) — > 5% inactive re-engage
- Return Visits: app opens từ social — baseline + measurable

**Tầng 3 — Truyền thông**:
- ER recovery: > 50% gap giữa ER hiện tại và ER trước khi giảm

**Failure threshold**: Không có re-engagement signal sau 2 tuần → pivot approach

### Timeline mẫu (ongoing, review mỗi 2 tuần)
```
Week 1-2: Diagnostic — segment analysis
Week 3-4: Test win-back content (2-3 angles)
Week 5-6: Scale angle hiệu quả, drop angle không hiệu quả
Ongoing:  Monitor + adjust 2 tuần/lần
```

---

## 7. Engagement Boost

### Khi nào dùng
- ER trung bình giảm > 15% so baseline
- Organic reach sụt do algorithm
- Xen kẽ giữa camp "nặng" để giữ audience warm
- Cần tăng conversation, comment, save — không chỉ reach

### Workflow đặc thù
1. **Chọn cơ chế tương tác**:
   - **Minigame/Quiz**: câu đố, đoán từ, quiz
   - **Poll/Vote**: "Bạn thích [A] hay [B]?"
   - **Challenge**: "Viết 1 câu trong comment"
   - **Series interactive**: Mỗi ngày 1 challenge, tuần kết tổng kết
   - **UGC prompt**: "Share tip của bạn"
2. **Frequency cao hơn bình thường**: 1 bài/ngày hoặc hơn
3. **Respond strategy**: Cần team respond comments — đảm bảo bandwidth
4. **Gamification**: Điểm, ranking, streak

### KPI Framework (3 tầng)

**Primary KPI tầng**: Truyền thông (ER + Comment Rate)

**Tầng 1 — Kinh doanh**: Secondary
- Không phải focus chính

**Tầng 2 — Marketing**: Secondary
- NU: có thể tăng nhẹ

**Tầng 3 — Truyền thông (PRIMARY)**:
- **ER** (Primary) — recovery > baseline trước khi giảm
- **Comment Rate** (Primary) — > 2x avg
- Save Rate — > 1.5x avg
- Participation Rate — > 3%

**Failure threshold**: ER không tăng sau 1 tuần → đổi format hoặc cơ chế

### Timeline mẫu (2 tuần sprint)
```
Day 1-2:   Launch — introduce challenge, set expectations
Day 3-10:  Daily interactive content
Day 11-12: Tổng kết, highlight best responses, announce winners
Day 13-14: Transition về content thường, đo ER có sustain
```

### Cảnh báo
- **Engagement fatigue**: Quiz mỗi ngày > 2 tuần → user chán. Giữ 1-2 tuần sprint rồi nghỉ
- **Vanity engagement**: Comment "A" hoặc emoji ít giá trị bằng comment suy nghĩ. Design prompt bắt suy nghĩ

---

## Tham khảo past campaigns

Benchmark numbers, market-specific notes, competitor patterns → đọc `{project}-context.md`.

Benchmark từ các campaign đã chạy nằm ở `projects/<mã dự án>/benchmarks.md`.
