# Mazii Notification System — Taxonomy, Tone & Format Rules

> **Cập nhật:** — | **Nguồn:** Internal MKT team
> Reference cho In-App-Marketing Specialist khi lên kế hoạch, phân loại noti, và brief Copywriter.

---

## Tổng quan: 2 nhóm × 6 loại noti

```
Nhóm 1 — MKT Manual (do team lên lịch & gửi thủ công)
├── Trend / Thời điểm / Chơi chữ
├── Tính năng
├── Từ vựng / Quote
└── Sale MKT

Nhóm 2 — Product Auto (trigger tự động theo hành vi user)
├── Vocabulary Reminder (SRS)
└── Sale Logic (NU / Comeback / Premium screen)
```

---

## Nhóm 1: MKT Manual — Chi tiết 4 loại

### 1.1 Trend / Thời điểm / Chơi chữ

| Thuộc tính | Giá trị |
|-----------|---------|
| **Mục đích** | Tạo relevance, gắn learning với thời điểm thực tế |
| **Timing** | Bắt đúng trend (JLPT mùa thi, Tết, sự kiện JP/VN đang hot) |
| **Tần suất** | 3-4x/tuần |
| **Tone** | Vui vẻ, tự nhiên, gần gũi — như bạn nhắn tin |
| **Angle ví dụ** | "Trước kỳ thi JLPT 3 tuần, học thêm 5 từ/ngày là pass", "Tết đến rồi, biết chúc Tết bằng tiếng Nhật chưa?" |
| **Không dùng** | Tone cứng nhắc, học thuật, quảng cáo |

### 1.2 Tính năng

| Thuộc tính | Giá trị |
|-----------|---------|
| **Mục đích** | Tăng feature adoption, giảm user dùng app theo kiểu thu hẹp |
| **Timing** | Không nhất thiết theo sự kiện — push khi feature bị underused |
| **Tần suất** | 2-3x/tuần |
| **Tone** | Educational nhưng không khô khan — show benefit cụ thể |
| **Angle ví dụ** | "95% người dùng bỏ qua tính năng này — học nhanh gấp 2x", "Flashcard của bạn đang chờ — 5 phút là xong bộ hôm nay" |
| **Không dùng** | "New feature!" mà không giải thích lợi ích cụ thể |

### 1.3 Từ vựng / Quote

| Thuộc tính | Giá trị |
|-----------|---------|
| **Mục đích** | Daily value — user cảm thấy học được gì mỗi ngày dù không mở app |
| **Timing** | Sáng (7-9h) hoặc tối (20-22h) — thời điểm user sẵn sàng học nhẹ |
| **Tần suất** | 3-5x/tuần |
| **Tone** | Warm, motivational, đôi khi hài hước |
| **Angle ví dụ** | "Từ Kanji hôm nay: 木 (ki/moku) — cây. Bao nhiêu từ chứa 木 bạn biết?", "Câu nói của người Nhật: 七転び八起き — ngã 7 lần, đứng dậy 8 lần" |
| **Không dùng** | Từ quá dễ (user cảm thấy bị underestimate) hoặc quá khó không liên quan |

### 1.4 Sale MKT

| Thuộc tính | Giá trị |
|-----------|---------|
| **Mục đích** | Drive conversion trong ngày sale marketing |
| **Timing** | 3 lần/ngày sale: 8h sáng (open), 12h trưa (mid reminder), 20h tối (urgency close) |
| **Tần suất** | Chỉ trong ngày sale — không dùng ngoài ngày sale |
| **Tone** | 8h: benefit-focused; 12h: social proof / FOMO nhẹ; 20h: urgency, countdown |
| **Angle ví dụ (8h)** | "Hôm nay Premium giảm 40% — unlock toàn bộ tính năng học JLPT" |
| **Angle ví dụ (12h)** | "Hơn 1.200 người đã nâng cấp sáng nay — còn đến 24h" |
| **Angle ví dụ (20h)** | "Còn 4 tiếng — sau đó về giá thường. Không muốn hối hận sau này thì act now" |
| **Không dùng** | Fake countdown (timer reset), vague "sale lớn" không có con số cụ thể |
| **Segment** | Free users only — không push cho paid users |

---

## Nhóm 2: Product Auto — Chi tiết 2 loại

### 2.1 Vocabulary Reminder (SRS)

| Thuộc tính | Giá trị |
|-----------|---------|
| **Mục đích** | Nhắc user ôn từ vựng đến hạn theo chu kỳ SRS |
| **Trigger** | Hệ thống SRS xác định từ đến hạn ôn |
| **Timing** | Buổi tối (thường 19-21h) — theo setting của user |
| **Tone** | Gentle reminder, không áp lực |
| **Angle chuẩn** | "Có [X] từ cần ôn hôm nay — 5 phút thôi nhé" |
| **Priority** | P4 trong queue — bị suppress khi có Sale MKT (ngày sale) |

### 2.2 Sale Logic (3 sub-types)

#### Sale NU (New User)

| Thuộc tính | Giá trị |
|-----------|---------|
| **Trigger** | `first_open` event — ngay khi user mở app lần đầu |
| **Mục đích** | Convert new user khi còn "warm" từ install |
| **Offer** | Sale NU = Daily price - 10% |
| **Tone** | Welcoming + value proposition rõ ràng |
| **Priority** | P3 (Sale Product) |

#### Sale Comeback

| Thuộc tính | Giá trị |
|-----------|---------|
| **Trigger** | User vắng mặt X ngày liên tiếp (threshold cụ thể do Product config) |
| **Mục đích** | Win-back lapsed user bằng offer |
| **Offer** | Theo Sale tự động config |
| **Tone** | "Chúng tôi nhớ bạn" — không accusatory |
| **Priority** | P3 (Sale Product) |

#### Sale Premium Screen

| Thuộc tính | Giá trị |
|-----------|---------|
| **Trigger** | User đã vào màn Premium nhưng không mua → trigger sau 1 ngày |
| **Mục đích** | Re-engage "hand raiser" — user đã thể hiện intent |
| **Offer** | Theo Sale tự động config = Daily - 20% |
| **Tone** | Soft nudge — "bạn đang cân nhắc rồi, đây là nudge nhẹ" |
| **Priority** | P3 (Sale Product) |

---

## Format Constraints (áp dụng cho tất cả noti)

| Element | Giới hạn | Lưu ý |
|---------|---------|-------|
| **Title** | ≤ 30 ký tự (kể cả emoji) | Emoji đếm 2 ký tự |
| **Description** | ≤ 50 ký tự | Truncate trên iOS nếu vượt |
| **Emoji** | 0-1 emoji trong title, 0-1 trong desc | Nhiều hơn trông spam |
| **CTA** | Không cần viết trong noti | Action mặc định = mở app |
| **Ngôn ngữ** | Match market: VN → Tiếng Việt; JP → Tiếng Nhật (hoặc Anh đơn giản); Global → Tiếng Anh | Không mix ngôn ngữ trong 1 noti |

---

## Tone Matrix theo loại noti

| Loại | Warm | Hài hước | Urgency | Educational |
|------|------|----------|---------|-------------|
| Trend/Chơi chữ | ✅ | ✅✅ | ❌ | ⚠️ nhẹ |
| Tính năng | ✅ | ⚠️ | ❌ | ✅✅ |
| Từ vựng/Quote | ✅✅ | ✅ | ❌ | ✅ |
| Sale MKT (8h) | ✅ | ❌ | ⚠️ | ✅ |
| Sale MKT (12h) | ✅ | ❌ | ✅ | ❌ |
| Sale MKT (20h) | ❌ | ❌ | ✅✅ | ❌ |
| SRS Reminder | ✅✅ | ⚠️ | ❌ | ⚠️ |
| Sale Auto | ✅ | ❌ | ⚠️ nhẹ | ❌ |

---

## Timing Best Practices

| Khung giờ | Phù hợp với |
|-----------|------------|
| 7-9h sáng | Từ vựng/Quote (morning motivation), Sale MKT mở sale |
| 11-13h trưa | Sale MKT mid-reminder, Tính năng (giờ nghỉ) |
| 19-21h tối | SRS Reminder, Từ vựng/Quote (ôn tối), Sale MKT urgency close |
| 20-22h tối | Trend/Chơi chữ (người dùng relax, dễ engage) |

**Tránh:** 22h-7h sáng hôm sau (disturb), 14-16h (ít mở nhất).

---

## In-App Banner / Popup — Khi nào dùng

| Format | Dùng khi | Placement |
|--------|---------|-----------|
| **Banner** (non-intrusive) | Sale đang chạy — muốn remind mỗi lần mở app | Màn hình chính, top hoặc bottom |
| **Popup** (full-screen / modal) | Khoảnh khắc quan trọng: sale lớn, feature launch, onboarding | Màn hình chính sau X lần mở, hoặc khi vào tính năng cụ thể |

**Quy tắc popup:** Không show quá 1 popup/session. Không show popup nếu user vừa dismiss popup hôm qua.
