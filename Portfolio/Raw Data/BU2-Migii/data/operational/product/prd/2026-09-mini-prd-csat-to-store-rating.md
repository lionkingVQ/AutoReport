# CSAT 5 sao → Store Rating — Mini PRD

> Mini PRD — Kết nối luồng CSAT Survey với native Store rating prompt cho user hài lòng nhất.
> Sau khi PM sign-off, tài liệu này sẽ được đẩy lên eUp Docs và push lên Git remote.
> **eUp Docs:** DOC-0795 (space MJ — Migii JLPT Quý III.2026)

---

## 1. Change Info

| Trường | Giá trị |
|--------|---------|
| **Tên thay đổi** | CSAT 5 sao → Auto redirect Store rating |
| **Parent feature** | CSAT Survey (In-App Satisfaction Survey) |
| **Product** | JLPT |
| **Product Owner** | TrungTK |
| **BA** | [TBD] |
| **Designer** | Không cần — dùng native Store prompt |
| **Sprint target** | [TBD] |
| **Figma link** | Không có — không thay đổi UI |
| **Status** | Draft |

---

## 2. What & Why

**Vấn đề:** App có ~2,100 user vote 5 sao CSAT mỗi tháng — nhóm hài lòng nhất — nhưng luồng CSAT kết thúc "dead end" sau khi submit, không tận dụng để lấy Store rating. Luồng Store Rating hiện tại (Satisfied/Unsatisfied) trigger theo điểm số, không theo mức độ hài lòng thực tế, và hoạt động tách biệt với CSAT.

**Mục tiêu business:** Kết nối luồng CSAT → Store rating ngay tại thời điểm user vừa bày tỏ hài lòng cao nhất (5 sao) → tăng số lượng Store reviews 5 sao → cải thiện/duy trì Store rating (hiện 4.66).

### Success Metrics (Primary)

| Metric | Baseline | Target | Cách đo |
|--------|----------|--------|---------|
| Số rating 5 sao trên Store / tháng | Đo 1 tháng trước deploy | +15% so với baseline | App Store Connect + Google Play Console |
| Overall Store rating | 4.66 | ≥ 4.66 (giữ hoặc tăng) | Store |

### Monitoring Metrics

| Metric | Baseline | Mục đích |
|--------|----------|----------|
| CSAT completion rate | Đo baseline | Không giảm > 2pp — đảm bảo redirect không làm user bỏ CSAT |

📌 **Measurement:** Native Store prompt (cả iOS lẫn Android) không trả callback kết quả — không track được user có thực sự rate hay dismiss. Đo hiệu quả qua Store Console trước/sau deploy.

---

## 3. Scope & User Types

### In scope

- [ ] Sau khi user submit CSAT 5 sao thành công → tự động hiện native Store rating prompt
- [ ] Mỗi user chỉ được chuyển sang Store tối đa 1 lần (bất kể tính năng nào)
- [ ] Lưu trạng thái "đã chuyển Store" trên device (local), gắn với user không gắn với feature
- [ ] Cả Android + iOS

### Out of scope

- Thay đổi UI CSAT Survey (giữ nguyên 2 bước: chọn sao + nhập text)
- Thay đổi điều kiện hiện CSAT (max surveys, cooldown, ngưỡng sử dụng)
- Thay đổi/tắt luồng Store Rating cũ (Satisfied/Unsatisfied) — giữ nguyên, Phase 2
- Redirect cho rating 4 sao — Phase 2, cần A/B test
- Backend API mới
- Mở rộng TOPIK/HSK — Phase 2

### User Types ảnh hưởng

| User type | Hành vi |
|-----------|---------|
| Guest (chưa đăng nhập) | KHÔNG ảnh hưởng — CSAT không hiện cho guest |
| Free user (đã đăng nhập) | Vote 5 sao lần đầu → thấy Store prompt. Lần sau → không thấy |
| Premium user (sub hoặc lifetime) | Tương tự Free — vote 5 sao lần đầu → Store prompt. Lần sau → không |

---

## 4. Behavior Spec

### Flow chính

```
User hoàn thành tính năng
  → CSAT Survey hiện (như hiện tại)
  → User chọn rating + nhập text + Submit
  → Submit thành công?
    → Không → Hiện lỗi, giữ nguyên dialog
    → Có → Rating = 5 sao?
      → Không → Dismiss CSAT, kết thúc bình thường
      → Có → Đã từng chuyển Store chưa?
        → Đã từng → Dismiss bình thường
        → Chưa từng → Trigger native Store rating prompt
          → Ghi nhớ: đã chuyển Store
          → Store prompt hiện → user rate hoặc dismiss
          → Dismiss CSAT
```

### Edge Cases

| Tình huống | Xử lý |
|------------|-------|
| User vote 5 sao ở practice → đã chuyển Store → vote 5 sao ở exam | KHÔNG chuyển Store lần 2 — trạng thái gắn với user, không gắn feature |
| User xóa app cài lại → vote 5 sao | Chuyển Store lại 1 lần (trạng thái local bị reset) — chấp nhận được |
| OS không hiện Store prompt (hết quota iOS 3 lần/năm, hoặc Google từ chối) | Vẫn ghi nhớ "đã chuyển" + dismiss bình thường. User không thấy gì bất thường |
| User vote 5 sao nhưng API submit fail | KHÔNG chuyển Store — chỉ chuyển khi submit thành công |
| Android default pre-select = 4 sao, user submit mà không đổi | Rating = 4 → KHÔNG chuyển Store. Chỉ user chủ động chọn 5 mới trigger |
| User vừa được chuyển Store qua CSAT → gặp luồng cũ (Satisfied/Unsatisfied) | Hai luồng độc lập — giữ nguyên. Xác suất trùng thấp (điều kiện trigger khác nhau) |

---

## 5. User Stories & Acceptance Criteria

### US-01: User 5 sao lần đầu được chuyển sang Store rating

*As a* logged-in user, *I want to* được mời đánh giá trên Store ngay sau khi tôi vote 5 sao CSAT, *so that* tôi có thể chia sẻ đánh giá tích cực ra Store một cách tự nhiên.

**Acceptance Criteria:**

- [ ] Sau khi submit CSAT 5 sao thành công + chưa từng chuyển Store → native Store rating prompt hiện tự động
- [ ] Store prompt hiện ngay sau submit, không thêm popup/dialog trung gian
- [ ] Sau khi Store prompt dismiss (rate hoặc bỏ qua) → CSAT dialog đóng bình thường, user quay lại flow
- [ ] Trạng thái "đã chuyển Store" được ghi nhớ trên device
- [ ] Áp dụng cả Android + iOS

### US-02: User 5 sao lần 2+ không bị chuyển Store

*As a* logged-in user đã từng được chuyển sang Store, *I want to* không bị mời đánh giá Store thêm lần nào nữa, *so that* tôi không cảm thấy bị ép đánh giá nhiều lần.

**Acceptance Criteria:**

- [ ] User đã từng chuyển Store (bất kể feature nào) → vote 5 sao lần tiếp → KHÔNG hiện Store prompt
- [ ] CSAT submit vẫn hoạt động bình thường (data vẫn gửi API, toast vẫn hiện)
- [ ] Trạng thái gắn với user, không gắn với feature — 1 lần duy nhất cho toàn app

### US-03: User vote 1-4 sao không bị ảnh hưởng

*As a* user vote dưới 5 sao, *I want to* CSAT flow kết thúc bình thường như trước, *so that* trải nghiệm không thay đổi.

**Acceptance Criteria:**

- [ ] Rating 1-4 sao → submit → dismiss bình thường, KHÔNG hiện Store prompt
- [ ] Negative: không có bất kỳ thay đổi nào cho user vote dưới 5 sao

---

## 6. Stitch Block

Không có UI thay đổi — dùng native Store rating prompt (SKStoreReviewController / Google Play In-App Review API). Không cần design.

---

## Phụ lục: Ước tính impact

> Data source: 37,858 CSAT entries T1-T8/2026

| Chỉ số | Giá trị |
|--------|---------|
| CSAT responses trung bình / tháng | ~4,500 |
| Tỷ lệ 5 sao | 44-48% |
| Volume 5 sao eligible / tháng | **~2,100** |
| Industry benchmark tap-through | 10-15% |
| **Store reviews 5 sao mới — tháng đầu (ước tính)** | **~210-310** |

**Nguồn 5 sao chính:** Luyện tập (~1,000/tháng, 48%), Thi thử (~500, 24% — tỷ lệ 5 sao cao nhất 57%).

**Thị trường đóng góp nhiều nhất:** Indonesia (~600, 29%), Việt Nam (~420, 20%), Tiếng Anh (~420, 20%), Đài Loan (~260, 12%).

---

## Phụ lục: Rủi ro

| Rủi ro | Mức độ | Cách xử lý |
|--------|--------|-----------|
| **Apple cấm "review gating"** | Trung bình | CSAT survey hiện cho mọi user bất kể rating. Chỉ thêm bước Store cho 5 sao — happy path, không phải filter. Apple tự giới hạn 3 lần/năm |
| **User khó chịu** | Thấp | Quy tắc "chỉ 1 lần" + native prompt dismiss nhanh |
| **Trùng luồng Store Rating cũ** | Thấp | Hai luồng trigger điều kiện khác nhau. Phase 2 đánh giá tắt luồng cũ |

---

## Phụ lục: Phase 2 (sau đánh giá Phase 1 ~1 tháng)

- A/B test thêm rating = 4 sao (rủi ro: user 4 sao CSAT có thể để 3 sao trên Store)
- Mở rộng sang Migii TOPIK + HSK
- Đánh giá tắt luồng Store Rating cũ (Satisfied/Unsatisfied) cho user đã chuyển qua CSAT

---

## Definition of Ready (DoR) Checklist

- [x] What & Why rõ ràng, metrics có baseline + target
- [x] Acceptance Criteria testable, không mơ hồ
- [x] Edge cases đã confirm, không còn [TBD]
- [x] Không cần Design — dùng native prompt
- [ ] Dev đã đọc Mini PRD, không còn câu hỏi lớn
- [ ] PM đã sign-off

## PM Sign-off

| | |
|---|---|
| **Status** | Chưa sign-off |
| **Sign-off bởi** | TrungTK |
| **Ngày** | [TBD] |
| **Ghi chú** | BA + Sprint target TBD |

## Changelog

| Version | Ngày | Người | Tóm tắt thay đổi |
|---------|------|-------|-------------------|
| v3 | 2026-09-05 | TrungTK | Bỏ GA4 event `csat_store_rating_triggered` — không cần thiết. Đo hiệu quả qua Store Console |
| v2 | 2026-09-05 | TrungTK | Rewrite theo Mini PRD Template v1.0 — thêm Change Info, User Stories & AC, Edge Cases, DoR, Sign-off, Changelog. Thêm quy tắc "chỉ 1 lần" mỗi user |
| v1 | 2026-09-05 | TrungTK | Initial draft — data-driven từ CSAT T1-T8/2026 (37,858 entries) |

---

*Mini PRD Template v1.0 — Migii Product Team*

## Related Documents

- [[migii-jlpt-csat-2026-t08-converted]] — CSAT data T8/2026
- [[2025-FY-jlpt-csat-analysis]] — Phân tích CSAT FY 2025
- [[jlpt-overview]] — Migii JLPT Product Overview
