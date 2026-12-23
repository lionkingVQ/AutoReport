# Đánh giá hiệu quả: Khóa giải thích câu khó — TW
**Ngày phân tích:** 2026-05-06  
**Feature launch:** 16/4/2026 (thực tế live: 21/4)  
**Khoảng so sánh:** 19 ngày — Pre (Mar 29–Apr 16) vs Post (Apr 17–May 5)  
**Spec:** https://baocao.eup.ai/dashboard/docs/spaces/migii-jlpt (page cũ: 99812700)

---

## 1. Tóm tắt nhanh

| Chỉ số | Giá trị | Đánh giá |
|---|---|---|
| Feature live thực tế | Apr 21 (trễ 4 ngày) | 🟡 |
| Paywall impression rate | 1.0% active users TW | 🔴 Quá thấp |
| Paywall views (tổng) | 748 events / 139 unique users | — |
| CTA click rate (unique user) | 8.6% (12/139 users) | 🟡 Có tín hiệu |
| CTA click rate (event) | 1.7% (13/748 events) | — |
| Dữ liệu tracking sau Apr 27 | **Zero events** | 🔴 Cần điều tra |
| Revenue TW (orders) pre vs post | 3 → 4 đơn | 🟡 Không đáng kể |
| Active users TW pre vs post | 15,581 → 13,612 (-12.6%) | 🟡 Cần theo dõi |

---

## 2. User Growth TW (Pre vs Post)

| Metric | Pre (Mar 29–Apr 16) | Post (Apr 17–May 5) | Δ |
|---|---|---|---|
| Active users | 15,581 | 13,612 | **-12.6%** |
| New users | 1,511 | 1,004 | **-33.5%** |

**Nhận xét:** Số lượng active users và new users đều giảm. Cần phân biệt nguyên nhân:
- Seasonal: Golden Week (Apr 29–May 5) có thể giảm engagement của người học tiếng Nhật tại TW
- Friction từ feature: Paywall impression rate chỉ 1% → khó là nguyên nhân chính
- Kết luận: **Không đủ cơ sở quy cho feature**, cần so sánh thêm với các thị trường khác (JP, KR) cùng kỳ để loại trừ yếu tố seasonal

---

## 3. Paywall Funnel

### 3.1 Tổng quan (Apr 21–27 — 7 ngày dữ liệu hợp lệ)

| Event | Tổng events | Unique users |
|---|---|---|
| `explanation_bottom_sheet_view_src` | 748 | 139 |
| `upgrade_bottom_sheet_click` | 13 | 12 |

**Paywall impression rate:** 139 / 13,612 active users = **1.0%**  
**Unique user CTR (view → click):** 12 / 139 = **8.6%**  
**Event CTR:** 13 / 748 = **1.7%** (user nhiều lần gặp paywall trước khi click)

### 3.2 Breakdown theo platform

| Platform | Views (events) | Unique users xem | Clicks | Unique users click | User CTR |
|---|---|---|---|---|---|
| iOS | 635 | 104 (75%) | 11 | 10 | **9.6%** |
| Android | 113 | 35 (25%) | 2 | 2 | **5.7%** |
| **Tổng** | **748** | **139** | **13** | **12** | **8.6%** |

iOS chiếm 75% paywall exposure và có CTR cao hơn Android. Phù hợp với đặc điểm thị trường TW (iOS dominant).

### 3.3 Daily trend (Apr 21–27)

| Ngày | Views | Clicks | Unique users gặp paywall |
|---|---|---|---|
| Apr 21 | 102 | 3 | 28 |
| Apr 22 | 64 | 1 | 19 |
| Apr 23 | 45 | 2 | 16 |
| Apr 24 | 126 | 0 | 18 |
| Apr 25 | 87 | 0 | 20 |
| Apr 26 | 148 | 4 | 30 |
| Apr 27 | 176 | 3 | 30 |
| **Apr 28–May 5** | **0** | **0** | **0** |

🚨 **Phát hiện quan trọng:** Toàn bộ 748 paywall events tập trung trong 7 ngày (Apr 21–27). Sau Apr 27 không có event nào được ghi nhận, dù app vẫn hoạt động bình thường (BQ vẫn có data user chung). Đây là **dấu hiệu tracking bug hoặc feature đã bị rollback**.

---

## 4. Revenue Impact (TW)

### 4.1 Đơn hàng Migii — TW (từ report-eup)

| Khoảng | Tổng đơn | USD | iOS | Android | Web/CK |
|---|---|---|---|---|---|
| Pre (Mar 29–Apr 16) | 3 | $141.34 | 1 | 1 | 1 |
| Post (Apr 17–May 5) | 4 | $112.78 | 0 | 1 | 3 |

**Kết luận revenue:** Số đơn quá nhỏ (3–4 đơn/19 ngày) để đánh giá thống kê. Không có dấu hiệu lift rõ ràng.

### 4.2 Monthly revenue TW (tất cả Migii products)

| Tháng | Revenue (USD) |
|---|---|
| Jan 2026 | $28,683 |
| Feb 2026 | $26,980 |
| Mar 2026 | $36,699 |
| Apr 2026 | $28,736 |
| May 2026 (1–5) | $2,329 |

April ($28,736) thấp hơn March ($36,699) nhưng trong range của Jan–Feb. Feature launch Apr 21 nên chỉ chiếm ~1/3 tháng April. Không thể kết luận có hoặc không có lift từ monthly data.

---

## 5. Hypothesis Validation

Hypothesis gốc: *User TW convert vì muốn xem giải thích chi tiết (explanation-driven) hay vì nội dung đề thi/luyện tập (content-driven)?*

| Scenario | CTA CTR | Revenue lift | Kết luận |
|---|---|---|---|
| A: Explanation-driven | Cao >5% | Có | — |
| B: Content-driven | Thấp <2% | Có | — |
| C: Paywall barrier | Cao | Không | — |
| D: Chưa đủ impact | Thấp | Không | — |

**Kết quả thực tế:** CTR 8.6% (unique user) gợi ý explanation interest tồn tại, nhưng dữ liệu **chưa đủ để kết luận** vì:

1. Tracking dừng sau Apr 27 → chỉ có 7 ngày dữ liệu hợp lệ
2. Paywall impression rate quá thấp (1%) → sample quá nhỏ
3. Revenue sample 3–4 đơn/kỳ → không có ý nghĩa thống kê

**Verdict: ⚠️ Inconclusive — cần điều tra tracking trước khi đánh giá**

---

## 6. So sánh CTR với các loại khóa tính năng khác (TW, Apr 17–May 5)

### 6.1 Benchmark trong app — TW market

> **Taxonomy:** `premium_scr_view` = **Paywall thông thường** (màn Premium chính). `paywall_scr_view` = **Paywall đặc biệt** — trigger khi Free user cố truy cập nội dung **luyện tập bị khóa** (từ vựng, ngữ pháp trong PrepareActivity/PracticeTypeActivity) hoặc **bài học Roadmap bị khóa** (RouteEntranceActivity). Áp dụng toàn thị trường, không riêng TW.

| Loại khóa | Event (view → CTA click) | View users | Click users | **Unique user CTR** | Trigger context |
|---|---|---|---|---|---|
| `unlock_scr` (khóa tính năng) | `unlock_scr_view` → `unlock_upgrade_click` | 507 | 168 | **33.1%** | Full-screen block — user buộc phải quyết định |
| `popup_unlock_alert` (popup khóa) | `popup_unlock_alert_scr_view` → `popup_unlock_alert_click` | 121 | 37 | **30.6%** | Popup interrupt |
| `premium_scr` (**Paywall thường**) | `premium_scr_view` → `premium_package_click` | 1,279 | 223 | **17.4%** | Màn Premium chính — gồm cả user tự vào tab |
| `explanation_bottom_sheet` (**NEW**) | `explanation_bottom_sheet_view_src` → `upgrade_bottom_sheet_click` | 139 | 12 | **8.6%** 🔴 | Xem giải thích câu khó bị blur |
| `paywall_scr` (Paywall đặc biệt) | `paywall_scr_view` → *(CTA chưa xác định)* | 67 | — | — | Luyện tập từ vựng/ngữ pháp bị khóa; Roadmap bị khóa |

### 6.2 Benchmark toàn thị trường

| Loại khóa | View users | Click users | CTR |
|---|---|---|---|
| `unlock_scr` | 8,401 | 4,060 | 48.3% |
| `popup_unlock_alert` | 3,085 | 1,156 | 37.5% |
| `grammar_list_locked` | 171 | 87 | 50.9% |
| `premium_scr` (paywall thường) | — | — | *cần query toàn market* |
| `explanation_bottom_sheet` (TW only) | 139 | 12 | **8.6%** |

### 6.3 Phân tích gap

**Explanation lock CTR (8.6%) thấp hơn 2–4x** so với các loại khóa khác. Có 3 giải thích khả dĩ:

**A — UX: Dễ bỏ qua hơn**  
Explanation bottom sheet có nút X để đóng, và user có thể tiếp tục sử dụng app mà không cần xem giải thích. Ngược lại, `unlock_scr` và `popup_unlock_alert` block trực tiếp vào tính năng → user phải đưa ra quyết định rõ ràng hơn.

**B — Content value: Giải thích là "nice to have"**  
User đã biết đáp án đúng/sai sau khi nộp bài. Giải thích chi tiết là thông tin bổ sung, không phải điều kiện để tiếp tục. So với `unlock_scr` (bị chặn khỏi bài thi, luyện tập) — intent mua khác nhau về bản chất.

**C — Blur UX làm giảm urgency**  
Nội dung giải thích bị blur nhưng vẫn visible → tạo ảo giác user có thể "đoán" nội dung, giảm động lực upgrade so với khi bị ẩn hoàn toàn.

**→ Kết luận từ CTR comparison:** CTR 8.6% trong bối cảnh benchmark app (30–87%) là **tín hiệu yếu**. Explanation lock hiện tại ít có khả năng là conversion driver chính. Dữ liệu này nghiêng về **"content-driven" hypothesis** — user TW upgrade chủ yếu để truy cập nội dung/tính năng, không phải để đọc giải thích câu khó.

---

## 7. Vấn đề cần điều tra ngay

### P0 — Tracking gap sau Apr 27
- **Hiện tượng:** Zero `explanation_bottom_sheet_view_src` và `upgrade_bottom_sheet_click` từ Apr 28 trở đi
- **Giả thuyết:**
  1. Feature bị rollback sau ngày Apr 27 (nếu có incident?)
  2. Bug tracking phía Client: event tracking không được gọi sau một update nhất định
  3. Label "very hard" bị thay đổi logic hoặc dữ liệu tag bị xóa/reset
- **Action:** BA/Dev kiểm tra lại version app release từ Apr 27–28; kiểm tra event tracking log phía client

### P1 — Paywall coverage quá thấp (1%)
- Chỉ 139 users trong 13,612 active users TW gặp paywall
- Nguyên nhân có thể: số câu được tag "very hard" (label=5) còn ít; user free ít làm đề thi có câu tag này
- **Action:** Kiểm tra CMS xem bao nhiêu % câu hỏi trong free exams TW được tag label=5; cân nhắc mở rộng độ phủ

---

## 8. Khuyến nghị

| Priority | Action | Owner | Deadline |
|---|---|---|---|
| P0 | Điều tra tracking gap Apr 28+: kiểm tra app version, event log, release notes | Dev/BA | Ngay |
| P0 | Confirm feature có đang active không (kiểm tra production) | Dev | Ngay |
| P1 | Audit coverage: % câu label=5 trong free exams TW | BA + Content | 1 tuần |
| P2 | Nếu tracking OK, chờ thêm 2 tuần data trước khi re-evaluate hypothesis | PM | 20/5 |
| P2 | So sánh active user drop TW với JP/KR cùng kỳ để loại trừ seasonal effect | Analytics | 1 tuần |

---

## 9. Điều kiện để đánh giá lại hypothesis

Cần đạt **tất cả** các điều kiện sau:
- ✅ Tracking hoạt động liên tục ≥ 30 ngày
- ✅ Paywall impression rate ≥ 5% (tức ≥ 650 unique users TW/tháng)
- ✅ Đủ sample purchases: ≥ 30 đơn TW trong kỳ đánh giá
- ✅ Có control group (thị trường tương đồng không apply feature) để so sánh

---

*Nguồn: GA4 BQ (analytics_217236032), report-eup MCP*  
*Phân tích: Claude Code — 2026-05-06*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[data/README.md]] — Data folder index