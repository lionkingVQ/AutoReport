# Báo cáo: First Open Users — Thị trường Nhật Bản
**Nguồn:** BigQuery GA4 Export — JLPT (analytics_217236032)
**Kỳ phân tích:** 15/04/2026 – 15/05/2026
**Trích xuất:** 2026-05-15
**Coverage BQ:** 17,616 users / ~25 ngày có data đầy đủ (85% kỳ) — 6 ngày thiếu do GA4→BQ export reset

---

## 1. Tổng quan

| | |
|---|---|
| **Tổng users first_open (BQ)** | **17,616** |
| **Tổng từ GA4 API (31 ngày đầy đủ)** | ~21,981 |
| **iOS / Android** | 11,894 (67.5%) / 5,720 (32.5%) |
| **Peak ngày** | 30/04 — 1,196 users |

---

## 2. Theo ngày tải (Ngày tải)

| Ngày | Users | Ghi chú |
|---|---|---|
| 15/04 | 853 | ✅ |
| 16/04 | 809 | ✅ |
| 17/04 | 710 | ✅ |
| 18/04 | — | ❌ BQ thiếu data |
| 19/04 | — | ❌ BQ thiếu data |
| 20/04 | 7 | ⚠️ ~1% (ramp-up) |
| 21/04 | 708 | ✅ |
| 22/04 | 682 | ✅ |
| 23/04 | 739 | ✅ |
| 24/04 | 631 | ✅ |
| 25/04 | 572 | ✅ |
| 26/04 | 652 | ✅ |
| 27/04 | 661 | ✅ |
| 28/04 | 638 | ✅ |
| 29/04 | 919 | ✅ |
| 30/04 | **1,196** | ✅ ← Peak |
| 01/05 | 963 | ✅ |
| 02/05 | — | ❌ BQ thiếu data |
| 03/05 | 1 | ⚠️ ~0% (ramp-up) |
| 04/05 | 3 | ⚠️ ~0% (ramp-up) |
| 05/05 | 625 | ✅ |
| 06/05 | 665 | ✅ |
| 07/05 | 654 | ✅ |
| 08/05 | 649 | ✅ |
| 09/05 | 644 | ✅ |
| 10/05 | 678 | ✅ |
| 11/05 | 666 | ✅ |
| 12/05 | 678 | ✅ |
| 13/05 | 697 | ✅ |
| 14/05 | 689 | ✅ |
| 15/05 | 227 | ✅ (chưa đủ 24h) |
| **TỔNG** | **17,616** | |

---

## 3. Theo Ngôn ngữ (Language)

| Ngôn ngữ | Mã | Users | Tỷ lệ |
|---|---|---|---|
| English | en | 11,298 | 64.1% |
| Vietnamese | vi | 2,233 | 12.7% |
| Indonesian | id | 1,415 | 8.0% |
| Chinese | zh | 810 | 4.6% |
| Japanese | ja | 692 | 3.9% |
| Indonesian (in) | in | 349 | 2.0% |
| Thai | th | 348 | 2.0% |
| Portuguese | pt | 108 | 0.6% |
| Korean | ko | 98 | 0.6% |
| Spanish | es | 45 | 0.3% |
| Russian | ru | 42 | 0.2% |
| French | fr | 33 | 0.2% |
| Burmese | my | 30 | 0.2% |
| Nepali | ne | 24 | 0.1% |
| Khmer | km | 21 | 0.1% |
| Khác | — | ~110 | ~0.6% |
| **Tổng** | | **17,617** | **100%** |

> **Lưu ý:** `id` và `in` cùng là Indonesian — device locale khác nhau do phiên bản Android/iOS. Tổng Indonesian thực tế: **1,764 (10.0%)**

---

## 4. Theo Hệ điều hành (OS)

| OS | Users | Tỷ lệ |
|---|---|---|
| iOS | 11,894 | 67.5% |
| Android | 5,720 | 32.5% |
| **Tổng** | **17,614** | **100%** |

---

## 5. Theo Level JLPT (chọn tại onboarding)

*Nguồn event: `choose_level_N*_click` + `choose_level_beginner_click` từ màn SlideOBDVC*

| Level | iOS | Android | Tổng | Tỷ lệ |
|---|---|---|---|---|
| N3 | 2,512 | 1,198 | **3,710** | 21.1% |
| N4 | 2,062 | 1,128 | **3,190** | 18.1% |
| N2 | 2,207 | 654 | **2,861** | 16.2% |
| N5 | 1,578 | 978 | **2,556** | 14.5% |
| Beginner | 1,828 | 783 | **2,611** | 14.8% |
| N1 | 561 | 139 | **700** | 4.0% |
| (not set)* | 1,146 | 840 | **1,986** | 11.3% |
| **Tổng** | **11,894** | **5,720** | **17,614** | **100%** |

> *(not set): user bỏ qua màn chọn level hoặc chọn sau khi data export bị cắt*

**Thứ tự phổ biến:** N3 > N4 > Beginner > N2 > N5 > N1

---

## 6. Ghi chú kỹ thuật

| Vấn đề | Chi tiết |
|---|---|
| **BQ data gap** | Apr 18-19 và May 2 mất hoàn toàn; Apr 20, May 3-4 chỉ có 1–7 users |
| **Nguyên nhân** | GA4→BQ export bị reset 2 lần (~Apr 18, ~May 2) — pipeline ramp-up 2-3 ngày |
| **Data đầy đủ** | Apr 15-17, Apr 21-May 1, May 5-15 (85% kỳ) |
| **Level source** | Event `choose_level_N*_click` tại màn onboarding (screen: SlideOBDVC) |
| **Query đầy đủ** | `workspace/bq_jp_first_open_with_level.sql` |


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc
- [[operations/README.md]] — Operations folder index