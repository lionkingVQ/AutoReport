---
title: "Đánh giá sự kiện Thỏ Ngọc — Migii TOPIK (21–27/9/2026)"
date: 2026-09-30
role: product
product: migii-topik
source: BigQuery `migiitopik.analytics_309406280` (events 14/9–28/9 + intraday 29–30/9)
tags: [topik, event, trung-thu, chuseok, popup, analysis]
---

# Đánh giá sự kiện Thỏ Ngọc — Migii TOPIK (21–27/9/2026)

> **Cập nhật 30/9 — chấm theo KPI trong PRD** (PRD DOC-0818 trên eUp Docs, Tracking Page DOC-0847):
>
> | KPI trong PRD | Target | Kết quả | |
> |---|---|---|---|
> | DAU trong 22–27/9 so với TB 15–21/9 | +10% | 23.571 so với 24.479/ngày (**−3,7%**) | 🔴 |
> | Đơn dùng mã TRUNGTHU | ≥ 20 | **0** (số backend) | 🔴 |
>
> **Cả 2 KPI đều không đạt.** 0 lượt redeem là bất thường: khoảng 569 user free được phát mã (màn Từ vựng L1), ít nhất 45 user mở ô nhập mã sau khi gặp thỏ và 8 người bấm mua tiếp, nhưng không có lượt nào thành công. Có 20 user mua Premium sau khi gặp thỏ mà không ai dùng mã. ⚠️ Cần Backend kiểm tra mã đã được cấu hình chưa, log các lượt nhập mã bị từ chối, và mã có áp được cho thanh toán qua store không. Trong nhóm gặp thỏ, phương thức thanh toán chia gần đều store 44 / chuyển khoản 36.
>
> Nội dung sự kiện theo PRD: user gặp thỏ ở 1 trong 10 màn và nhận 1 quà (Premium 5/7 ngày, lượt chấm AI, tiền CK, mã TRUNGTHU, "may mắn lần sau"), mỗi user 1 lần. Vì vậy TL;DR #5 bên dưới ("không có KPI gốc") không còn đúng.

## TL;DR

1. **Phạm vi nhỏ.** Popup Thỏ Ngọc hiển thị cho **1.544 user** (VN 1.226 · KR 316) trong 7 ngày, tức **~5,8% WAU của VN+KR**. Popup chỉ chạy trên bản **2.0.27/2.0.28** và gần như chỉ hiện khi user **vào màn Từ vựng** (80% lượt hiển thị). Vì vậy tệp tiếp cận chủ yếu là user đang dùng module Từ vựng, không phải toàn bộ user mở app.
2. **Tracking chỉ có một event.** Chỉ có `event_tho_ngoc_popup_show`, không có click, đóng popup hay param CTA. **Không đo được CTR và không gán được doanh thu trực tiếp cho sự kiện.** Mọi con số chuyển đổi bên dưới đều là **suy luận theo hành vi sau khi popup hiển thị**.
3. **Ở cấp user, có tín hiệu tốt.** So với user free vào Từ vựng mà không thấy popup, nhóm thấy popup vào paywall trong 60 giây cao hơn **2–5 lần**, và bấm phương thức thanh toán cao hơn **3–12 lần** (VN user cũ: 5,5% so với 0,4%). Có **~20 user free mua Premium sau khi thấy popup** (6 người mua trong vòng 1 giờ).
4. **Ở cấp app, không thấy lift.** Số người mua VN+KR tuần sự kiện là **101**, tuần trước là **108** (**−6,5%**). User vào màn thanh toán giảm −4%, WAU giảm −4,6%. Quy mô ~3 đơn/ngày từ tệp popup quá nhỏ để thay đổi số tổng, và nhiều khả năng chỉ là chuyển đơn từ luồng khác sang.
5. **Không có trong kế hoạch tháng 9.** Sự kiện không có trong [[2026-09-marketing-migii-topik]] (W39 xoay quanh Đấu trường kết thúc 23/9 và KOC air 24–30/9). Vì vậy **không có KPI gốc để so sánh**. ⚠️ Cần làm rõ mục tiêu sự kiện với team Marketing/Product trước khi đánh giá đạt hay không đạt.

---

## 1. Bối cảnh & giới hạn dữ liệu

| Hạng mục | Thông tin |
|---|---|
| Thời gian chạy (theo event) | 21/9 (soft, 6 user Android) → **22–27/9** chạy chính · 28/9 = 0 |
| Dịp | Trung Thu VN (25/9) + Chuseok KR (24–26/9) |
| Thị trường | Chỉ VN + KR (không chạy TW/TH) |
| Version | 2.0.27, 2.0.28 (AND + iOS) |
| Tracking | Chỉ có `event_tho_ngoc_popup_show` (param: `country_code`, `firebase_screen`). **Không có** click/close/CTA |
| Nội dung popup | Theo PRD DOC-0818: popup "săn Thỏ Ngọc" ở 10 màn, mỗi user nhận 1 quà (Premium trial, lượt chấm AI, tiền CK, mã TRUNGTHU, may mắn lần sau). **SRS chưa được soạn** nên tracking chỉ có 1 event |
| Proxy "người mua" | `popup_after_premium` (fire 1 lần/user sau khi mua). **Chỉ bắt luồng mua trong app**, không có web/AFF. `purchase_completed` không dùng được vì bị spam (chủ yếu TW, SKU `migii_pre_lifetime_sale70`) |
| Độ phủ proxy | BQ ghi nhận VN ~50 người mua/tuần, so với plan ~80 đơn/tuần → proxy chỉ bắt được khoảng 60% đơn VN |

## 2. Tiếp cận (Reach)

### 2.1 Theo ngày

| Ngày | 21/9 | 22/9 | 23/9 | 24/9 | 25/9 | 26/9 | 27/9 | **Tổng** |
|---|---|---|---|---|---|---|---|---|
| User thấy popup | 6 | 128 | 316 | 283 | 248 | 269 | 299 | **1.544** (1.561 lượt) |

- Popup **gần như chỉ hiện 1 lần/user** (1.561 lượt / 1.544 user).
- **iOS chiếm 71%** lượt hiển thị (1.108 iOS / 453 AND).

### 2.2 Tỷ lệ phủ

| Thị trường | WAU 21–27/9 | User thấy popup | % WAU | User vào Từ vựng (bản 2.0.27/28) | % trong tệp đủ điều kiện |
|---|---|---|---|---|---|
| 🇻🇳 VN | 17.112 | 1.226 | **7,2%** | 1.955 | 63% |
| 🇰🇷 KR | 9.671 | 316 | **3,3%** | 692 | 46% |

### 2.3 Popup hiện ở đâu

| Màn/event ngay trước popup | Lượt | % |
|---|---|---|
| `theory_vocab_scr_view` (vào màn Từ vựng) | 1.234 | ~80% |
| Bấm bài/level trong Từ vựng | ~129 | ~8% |
| `write_topikII_scr_view` (Luyện viết TOPIK II) | 102 | ~7% |
| Ngữ pháp / Thi full | ~51 | ~3% |

**Khoảng 22% lượt hiển thị rơi vào user đã là Premium** (~340 user-day). Nếu popup mang mục tiêu bán hàng thì đây là impression lãng phí.

## 3. Hành vi sau khi thấy popup (so với nhóm đối chứng)

**Cách so:** chỉ xét user **free**, VN/KR, bản 2.0.27/28, trong 22–27/9.
- **Nhóm thấy popup:** đo từ thời điểm popup hiển thị đến hết ngày.
- **Nhóm đối chứng:** user vào màn Từ vựng nhưng **không thấy popup lần nào** trong cả tuần. Đo từ lúc vào Từ vựng đến hết ngày.

| Thị trường | User | Thấy popup? | User-day | Paywall ≤60s | Vào màn Premium | Vào màn thanh toán | Bấm phương thức/mã TT |
|---|---|---|---|---|---|---|---|
| VN | Cũ | Không | 459 | 2,6% | 16,1% | 9,2% | 0,44% |
| VN | Cũ | **Có** | 614 | **14,3%** | **24,4%** | 12,2% | **5,54%** |
| VN | Mới | Không | 303 | 5,3% | 30,7% | 14,2% | 1,65% |
| VN | Mới | **Có** | 405 | **10,9%** | 34,3% | 13,3% | **4,69%** |
| KR | Cũ | Không | 201 | 7,5% | 25,9% | 16,4% | 4,48% |
| KR | Cũ | **Có** | 117 | **12,8%** | 23,9% | 11,1% | **8,55%** |
| KR | Mới | Không | 103 | 8,7% | 35,0% | 24,3% | 7,77% |
| KR | Mới | **Có** | 63 | **27,0%** | **46,0%** | 28,6% | **11,11%** |

**Đọc bảng:**
- Paywall bật lên trong vòng 60 giây sau popup cao hơn rõ ở mọi nhóm, trung vị chỉ **3 giây** sau popup. Nhiều khả năng popup có CTA dẫn thẳng sang paywall (`paywall_topik_view_scr`).
- Tỷ lệ bấm phương thức thanh toán tăng mạnh nhất ở **VN user cũ (×12)**. Trong 30 phút sau popup, gói được bấm nhiều nhất là **Lifetime (98 user) và 6 tháng (90)**, sau đó là 1 năm (58). Phương thức thanh toán chia gần đều giữa store (44) và chuyển khoản (36).
- ⚠️ **Có selection bias:** nhóm đối chứng là user **không được** hiển thị popup dù đã vào Từ vựng. Cơ chế chọn user chưa rõ (có thể do thời điểm, version hoặc cờ remote config), nên hai nhóm có thể khác nhau về intent.

### 3.1 Mua Premium (user free, theo dõi đến hết 30/9)

| Thị trường | Nhóm | User free | Mua (`popup_after_premium`) | % mua | Mua ≤1h sau popup |
|---|---|---|---|---|---|
| VN | Không thấy popup | 638 | 1 | 0,16% | — |
| VN | **Thấy popup** | 1.033 | **11** | **1,06%** | 4 |
| KR | Không thấy popup | 277 | 0 | 0% | — |
| KR | **Thấy popup** | 181 | **9** | **4,97%** | 2 |

→ Có **~20 người mua từ tệp free đã thấy popup**. Trong đó 6 người mua trong vòng 1 giờ (trung vị 17 phút), số còn lại mua sau 1 giờ đến vài ngày. Thời gian từ popup đến lúc mua trải dài như vậy nên **không thể khẳng định popup là nguyên nhân chính**.

> Có 58 user thấy popup **sau khi đã mua**: 27 người mua trong 24 giờ trước đó (trung vị 12 phút), vì user vừa mua thường vào ngay Từ vựng. Nhóm này không được tính là chuyển đổi do sự kiện.

## 4. Tác động cấp app (VN + KR, tuần sự kiện so với tuần trước)

| Chỉ số | 14–20/9 | 21–27/9 | Δ |
|---|---|---|---|
| WAU | 28.079 | 26.783 | −4,6% |
| New user (`first_open`) | 3.252 | 2.696 | −17,1% |
| User vào màn Premium | 2.417 | 2.467 | +2,1% |
| User vào màn thanh toán | 920 | 881 | −4,2% |
| User bấm phương thức/mã TT | 364 | 386 | +6,0% |
| **Người mua (`popup_after_premium`)** | **108** | **101** | **−6,5%** |
| ↳ VN | 49 | 52 | +6,1% |
| ↳ KR | 59 | 49 | −16,9% |

**Không thấy lift ở cấp tổng.** Phần tăng ở VN (+3 người mua) nằm trong dao động ngày thường. KR giảm, trùng kỳ nghỉ Chuseok 24–26/9 (DAU KR giảm ~5%).

**Các yếu tố chạy song song cùng tuần** (không tách được tác động riêng của Thỏ Ngọc):
- Popup sale MKT (`popup_sale_mkt_scr_view`) chạy 23/9 (682 user) và 25/9 (397 user)
- Đấu trường từ vựng kết thúc 23/9, KOC air 24–30/9
- Rollout bản 2.0.28 từ 23–24/9

## 5. Đối chiếu kế hoạch & chiến lược

- **Chiến lược:** TOPIK là sản phẩm "STAR — scale aggressively" ([[STRATEGY_4M_2026-2028]]). Sự kiện mùa vụ đi đúng hướng tăng CR, nhưng quy mô hiện tại (~5,8% WAU) chưa đủ để tạo tác động.
- **Kế hoạch tháng 9:** [[2026-09-marketing-migii-topik]] **không nhắc đến Thỏ Ngọc**. W39 được thiết kế là tuần đòi hỏi doanh thu cao nhất tháng (115,1M), dựa trên Đấu trường, KOC và pre-order. ⚠️ **Sự kiện ngoài kế hoạch, không có KPI và tracking spec**, nên khó đưa vào vòng học hỏi. Điều này lặp lại vấn đề "không đo được" đã nêu ở mục A của plan (Sale lift, AFF publisher).
- **Liên hệ HSK:** HSK cũng chạy sự kiện Trung Thu từ 22/9 và ghi nhận được ~14 lượt thanh toán / 1.000 user-day ở v2.3.49 ([[2026-09-28-hsk-premium-entry-flow-by-feature-level]]). Nếu hai sự kiện dùng chung cơ chế thì nên so sánh thiết kế, vì bên HSK có tín hiệu mạnh hơn.

## 6. Đề xuất

| # | Việc | Lý do | PIC |
|---|---|---|---|
| 1 | ~~Xác nhận nội dung & mục tiêu~~ → **Đã có**: PRD DOC-0818 (DAU +10%, ≥20 đơn mã TRUNGTHU) | — | ✅ |
| 2 | **Điều tra 0 lượt redeem TRUNGTHU**: cấu hình mã, log nhập mã bị từ chối 22–27/9, mã có áp cho store không | ≥45 user mở ô nhập mã nhưng 0 thành công, có thể do lỗi cấu hình chứ không phải user không quan tâm | Backend + Product |
| 3 | **Chuẩn tracking cho mọi popup sự kiện:** `*_popup_show` + `*_popup_cta_click` + `*_popup_close_click`, thêm param `event_id`, và gắn `source=event_xxx` vào paywall/màn thanh toán | Đo được CTR và doanh thu gán trực tiếp. Hiện chỉ có event show | Product (BA) |
| 4 | **Loại user Premium** khỏi popup bán hàng (hoặc đổi nội dung cho họ) | 22% impression đang rơi vào user đã mua | Product |
| 5 | Nếu mục tiêu là doanh thu: **đưa trigger ra Home / lúc mở app** thay vì chỉ ở màn Từ vựng | Tệp hiện tại chỉ ~7% WAU VN. Riêng VN user cũ có tín hiệu tốt nhất (×12 bấm thanh toán) | Product |
| 6 | Đưa **mọi sự kiện in-app vào kế hoạch tháng**, có KPI và ngưỡng đo trước khi chạy | Tránh chồng lấn với popup sale MKT và KOC trong cùng tuần, không tách được tác động | Marketing |

## Phụ lục — Định nghĩa & query

- **User thấy popup:** `event_name = 'event_tho_ngoc_popup_show'`, `_TABLE_SUFFIX BETWEEN '20260921' AND '20260927'`.
- **Premium:** user property `user_premium = 'true'` (dao động theo ngày, có sai số).
- **Người mua:** `popup_after_premium` (từ 14/9 đến intraday 30/9).
- **Paywall ≤60s:** `paywall_topik_view_scr` trong vòng 60 giây sau anchor.
- **Bấm TT:** `premium_payment_method_click` hoặc `premium_payment_code_click`.
- **Lưu ý khi query:** wildcard `events_*` + `BETWEEN '2026…'` **không lấy** bảng `events_intraday_*`. Cần thêm điều kiện `OR _TABLE_SUFFIX LIKE 'intraday_%'`.

## Related Documents

- eUp Docs: PRD — Sự kiện Thỏ Ngọc — Trung thu 2026 (DOC-0818) · Tracking Page (DOC-0847)

- [[2026-09-marketing-migii-topik]] — Kế hoạch marketing TOPIK tháng 9
- [[2026-09-24-topik-feature-comparison-w38-w39]] — So sánh tính năng W38–W39 (lần đầu ghi nhận popup Thỏ Ngọc)
- [[2026-09-24-topik-module-tu-vung-phase2-evaluation]] — Module Từ vựng (nơi popup hiển thị chính)
- [[2026-09-28-hsk-premium-entry-flow-by-feature-level]] — Sự kiện Trung Thu bên HSK
- [[2026-09-18-topik-event-tracking-inventory]] — Danh mục event TOPIK
- [[STRATEGY_4M_2026-2028]]
