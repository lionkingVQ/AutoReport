# KOL Database — Hướng dẫn

> **Cập nhật:** 13/04/2026 | **Nguồn:** social-booking-specialist skill
> File này mô tả cấu trúc `kol-database/` — nơi lưu trữ KOL đã research, book, và performance per market.

---

## Mục đích

Database này là **single source of truth** cho mọi KOL mà dự án đã tiếp cận. Mỗi lần chạy booking mới, skill `social-booking-specialist` sẽ:

1. **Đọc trước** — tránh re-evaluate KOL đã skip, tham khảo rate đã negotiate, check exclusivity history
2. **Ghi sau** — update rate thực tế, performance post-campaign, relationship notes

Database build dần theo thời gian → càng nhiều campaign, database càng giá trị.

---

## Cấu trúc file

```
knowledge-base/kol-database/
├── README.md            # File này
├── global.md            # KOL cross-market (international creators)
├── vn.md                # KOL thị trường Việt Nam
├── jp.md                # KOL thị trường Nhật Bản
├── tw.md                # KOL thị trường Đài Loan
├── id.md                # KOL thị trường Indonesia
└── us.md                # KOL thị trường US
```

Mỗi file tuân theo KB file format: H1 → blockquote metadata → `---` → nội dung.

---

## Template per KOL entry

Mỗi KOL trong file market là 1 entry với format sau:

```markdown
## [Tên KOL] @[handle]

**Status:** [Active / Past / Skipped / Watchlist]
**Platform chính:** [TikTok / IG / YT / Podcast / Blog]
**Tier:** [Nano / Micro / Macro / Mega]
**Last assessed:** [dd/mm/yyyy]
**Score (khi assess gần nhất):** [X/100]

### Profile basic
- **Niche:** [...]
- **Follower:** [X] (tại thời điểm assess)
- **ER avg:** [X%]
- **Language:** [...]
- **Audience demo estimate:** [age range, gender split, geo]

### Rate history
| Campaign | Date | Format | Rate negotiated | Currency |
|----------|------|--------|------------------|----------|
| [...] | dd/mm/yyyy | Reel 60s | 12,000,000 | VNĐ |

### Collab history
| Campaign | Date | Deliverable | Performance | Notes |
|----------|------|-------------|-------------|-------|
| [Campaign X] | dd/mm/yyyy | 1 Reel + 3 Story | 85K reach, 6.5K engagement, 150 install via promo code | Good delivery, on time |

### Red flag status
- [ ] Bot follower: [PASS / FAIL / Pending check]
- [ ] Fake engagement: [...]
- [ ] Audience mismatch: [...]
- [ ] Competitor exclusivity: [...]

### Relationship
- **Contact person:** [name / agency / direct]
- **Contact channel:** [DM IG / email / agency]
- **Response time avg:** [X hours/days]
- **Preference:** [vd: "thích brief ngắn, không ép script cứng"]
- **Revision attitude:** [...]

### Competitor exclusivity
- **Last checked:** [dd/mm/yyyy]
- **Active with competitor:** [Yes — Migii, exclusivity expires dd/mm/yyyy / No]
- **Past collab:** [competitor list]

### Notes
- [Bất kỳ lưu ý nào: cultural preference, personality, trigger words tránh, etc.]
```

---

## Status definitions

| Status | Ý nghĩa |
|--------|--------|
| **Active** | Đang trong campaign hoặc vừa xong <30 ngày |
| **Past** | Đã hợp tác >30 ngày, có thể re-engage |
| **Skipped** | Đã đánh giá nhưng không book — ghi lý do để tránh re-evaluate |
| **Watchlist** | Chưa book, nhưng đang theo dõi để book sau |

---

## Workflow update

### Sau MODE B (Evaluation)
- **Add new KOL** với score + red flag status
- **Status:** Watchlist (nếu score ≥ 55) hoặc Skipped (nếu < 55)

### Sau MODE C (Shortlist + book)
- **Update status** → Active
- **Ghi rate negotiated + deliverable commit**
- **Add contact person info**

### Sau campaign
- **Update Collab history** với performance thực tế
- **Update status** → Past
- **Update relationship notes** (good delivery? revision painful?)
- **Cập nhật rate-card-benchmark.md** nếu rate deviate nhiều so với benchmark

---

## Principles

1. **Mỗi KOL 1 entry duy nhất** — update in-place, không tạo entry mới cho mỗi campaign
2. **Ghi tất cả KOL đã đánh giá** — kể cả Skipped. Tránh waste effort re-evaluate
3. **Rate thực tế, không round** — ghi chính xác 12,350,000 VNĐ thay vì "~12M"
4. **Performance số cụ thể** — reach/engagement/install thực, không "good/bad"
5. **Relationship notes là tài sản** — ghi chi tiết personality, preference, pet peeve để folk lẻ tiếp cận lần sau biết approach

---

## Link với skill khác

- **social-booking-specialist** — đọc/ghi chính thức
- **social-media-specialist** — có thể reference khi phân tích hiệu quả campaign với KOL
- **researcher** — nếu nghiên cứu market, có thể tham khảo list KOL đã research
- **em-thu-ky** — tự động update database sau mỗi campaign (tracking từ actions)
