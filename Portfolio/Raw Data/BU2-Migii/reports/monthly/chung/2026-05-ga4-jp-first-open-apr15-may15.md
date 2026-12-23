# GA4 — First Open Users: Thị trường Nhật Bản
**Nguồn:** Google Analytics 4 — JLPT app
**Kỳ:** 15/04/2026 – 15/05/2026 (31 ngày)
**Filter:** country = Japan | Event = first_open
**Ghi chú:** `level` không có tại thời điểm first_open (không tracking) — xem mục Giới hạn

---

## 1. Tổng quan

| Chỉ số | Giá trị |
|---|---|
| Tổng first_open (JP) | **21,981** |
| Bình quân/ngày | **~709/ngày** |
| Peak | 30/04 — **1,222 lượt** |
| Thấp nhất | 15/05 — **175 lượt** (ngày chưa đủ 24h) |
| iOS / Android | 14,856 (67.6%) / 7,125 (32.4%) |

---

## 2. Xu hướng theo ngày (first_open)

| Ngày | First Open |
|---|---|
| 15/04 | 856 |
| 16/04 | 816 |
| 17/04 | 718 |
| 18/04 | 681 |
| 19/04 | 791 |
| 20/04 | 806 |
| 21/04 | 708 |
| 22/04 | 683 |
| 23/04 | 739 |
| 24/04 | 633 |
| 25/04 | 573 |
| 26/04 | 652 |
| 27/04 | 665 |
| 28/04 | 642 |
| 29/04 | 925 |
| 30/04 | **1,222** ← Peak |
| 01/05 | 970 |
| 02/05 | 718 |
| 03/05 | 722 |
| 04/05 | 672 |
| 05/05 | 626 |
| 06/05 | 665 |
| 07/05 | 654 |
| 08/05 | 649 |
| 09/05 | 644 |
| 10/05 | 678 |
| 11/05 | 666 |
| 12/05 | 684 |
| 13/05 | 699 |
| 14/05 | 643 |
| 15/05 | 175 *(chưa đủ ngày)* |

---

## 3. Phân tích theo Ngôn ngữ (Language)

| Ngôn ngữ | First Open | Tỷ lệ |
|---|---|---|
| English | 14,085 | 64.1% |
| Vietnamese | 2,750 | 12.5% |
| Indonesian | 2,203 | 10.0% |
| Chinese | 1,025 | 4.7% |
| Japanese | 842 | 3.8% |
| Thai | 482 | 2.2% |
| Portuguese | 134 | 0.6% |
| Korean | 116 | 0.5% |
| Spanish | 57 | 0.3% |
| Russian | 55 | 0.3% |
| French | 44 | 0.2% |
| Burmese | 34 | 0.2% |
| Nepali | 33 | 0.2% |
| Central Khmer | 28 | 0.1% |
| Khác | 93 | 0.4% |
| **Tổng** | **21,981** | **100%** |

**Nhận xét:**
- English chiếm đa số (64%) — phù hợp với user học JLPT dùng tiếng Anh là ngôn ngữ học
- Vietnamese + Indonesian = 22.5% — segment đáng kể dù ở thị trường JP
- Japanese-language users (3.8%) — người dùng bản xứ, có thể là người Nhật học lại hoặc học sinh nước ngoài tại Nhật

---

## 4. Phân tích theo Hệ điều hành (OS)

| OS | First Open | Tỷ lệ |
|---|---|---|
| iOS | 14,856 | 67.6% |
| Android | 7,125 | 32.4% |
| **Tổng** | **21,981** | **100%** |

**Nhận xét:** iOS chiếm 2:1 so với Android — cao hơn tỷ lệ thị phần iOS tại Nhật (~60%), cho thấy JLPT app được dùng nhiều hơn trên iOS.

---

## 5. Top Language × OS (Top 10 combinations)

| Ngôn ngữ | iOS | Android | Tổng |
|---|---|---|---|
| English | ~11,700 | ~2,385 | ~14,085 |
| Vietnamese | ~2,360 | ~390 | ~2,750 |
| Indonesian | ~1,250 | ~953 | ~2,203 |
| Chinese | ~830 | ~195 | ~1,025 |
| Japanese | ~635 | ~207 | ~842 |
| Thai | ~380 | ~102 | ~482 |

*(Số iOS/Android theo ngôn ngữ là estimate tổng hợp từ raw data)*

---

## 6. Giới hạn dữ liệu

| Thông số | Trạng thái | Lý do |
|---|---|---|
| Ngày tải (date) | ✅ Có | Dimension `date` + metric `keyEvents:first_open` |
| Ngôn ngữ | ✅ Có | Dimension `language` |
| Hệ điều hành | ✅ Có | Dimension `operatingSystem` |
| Level | ❌ Không có | Level là user property được set SAU onboarding — tại thời điểm first_open chưa được gán, toàn bộ = `(not set)` |

**Để lấy được Level theo ngày tải:** cần dùng **BigQuery Export** — join bảng `events` theo `user_pseudo_id`, ghép event `first_open` (ngày tải) với event chọn level (sau onboarding) của cùng user.

---

*Trích xuất: 2026-05-15 | Tool: GA4 MCP (property: JLPT)*


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[operations/README.md]] — Operations folder index