# Báo cáo ngày — Hanzii

**Chủ nhật, 06/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 06/12**, so với **trung bình 4 chủ nhật trước** (29/11, 22/11, 15/11, 08/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 06/12 vì doanh thu ngày 07/12 chưa load đủ. Số quảng cáo đã có của ngày 07/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −36%, số đơn −46%, ARPU +19%.
- **Cần xử lý:** CPI Meta +86% (14,4K so với 7,7K).
- **Chi quảng cáo −31%:** ASA −7%, Meta −86%, TikTok −74%.

| Ngày 06/12 | **Hanzii** |
|---|---:|
| Doanh thu | 33,1M · 🟡 −36% |
| Số đơn | 53 · 🟢 −46% |
| ARPU | 🟢 +19% |
| Doanh thu tháng | 234,9M *(T12, tới 06/12)* |
| Target tháng | 2.157,9M |
| Đạt target tháng | 🔴 10,9% |
| Me/Re Ads tháng | 27,7% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 chủ nhật trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 07/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 2 trước):

| Ngày 07/12 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 6,0M · −22% |
| Install từ quảng cáo | 759 · −31% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T12, tới 06/12 đạt 10,9% target tháng (234,9M / 2.157,9M) — chậm nhịp: kỳ vọng 19,4% tới 06/12 | 3 |
| 2 | 🔴 | Hanzii | CPI Meta +86% (14,4K so với 7,7K) *(tín hiệu sớm 07/12)* | 3 |
| 3 | 🟡 | Hanzii | Doanh thu −36% so với TB 4 chủ nhật trước | 3 |
| 4 | 🟡 | Hanzii | CPI Meta +23% (9,1K so với 7,3K) | 3 |
| 5 | 🟡 | Hanzii | CPI TikTok +39% (5,2K so với 3,7K) *(tín hiệu sớm 07/12)* | 3 |
| 6 | 🟡 | Hanzii | CPI Meta 7 ngày tăng +34% so với 4 tuần trước (9,7K so với 7,3K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 07/12)* | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 06/12 | TB 4 chủ nhật trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 33,1M | 51,8M | −36% | 🟡 |
| · IAP | 16,6M | 20,9M | −21% |  |
| · Chuyển khoản | 10,0M | 23,0M | −57% |  |
| · Admob | 6,5M | 7,8M | −17% |  |
| Số đơn | 53 | 98 | −46% | 🟢 |
| ARPU | 623,6K | 525,6K | +19% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −18,7M**, trong đó do số đơn −23,9M · do ARPU +5,2M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 06/12 | TB 4 chủ nhật trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 16,3M | 30,5M | −14,2M |
| ↓ | Vietnam | Android | 6,2M | 9,9M | −3,7M |
| ↓ | Vietnam | Web | 1,7M | 3,0M | −1,3M |
| ↑ | Thailand | Android | 1,6M | 794,8K | +849,9K |
| ↑ | South Korea | Android | 880,9K | 32,2K | +848,8K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,3M | −7% | 610 | 8,6K | 8,1K | +7% | 🟢 |
| Meta | 244,5K | −86% | 27 | 9,1K | 7,3K | +23% | 🟡 |
| TikTok | 242,3K | −74% | 63 | 3,8K | 3,3K | +15% | 🟢 |
| **Tổng** | **5,8M** | −31% | **700** | 8,2K | | | |

**Tín hiệu sớm — ngày 07/12** (so với TB 4 thứ 2 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,5M | −1% | 695 | 8,0K | 7,9K | +1% | 🟢 |
| Meta | 244,5K | −80% | 17 | 14,4K | 7,7K | +86% | 🔴 |
| TikTok | 242,7K | −73% | 47 | 5,2K | 3,7K | +39% | 🟡 |
| **Tổng** | **6,0M** | −22% | **759** | 8,0K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 33,1M (−36%), số đơn 53 (−46%), ARPU 623,6K (+19%). Phân rã: số đơn −23,9M, ARPU +5,2M. Thị trường đổi nhiều nhất: Vietnam iOS −14,2M; Vietnam Android −3,7M; Vietnam Web −1,3M; Thailand Android +849,9K; South Korea Android +848,8K.
- **Fact:** Chi quảng cáo 5,8M (−31%); ASA 5,3M · CPI 8,6K (+7%), Meta 244,5K · CPI 9,1K (+23%), TikTok 242,3K · CPI 3,8K (+15%).
- **Gợi ý (luật máy, chưa kiểm action log):** Meta, TikTok cùng giảm chi ≥30% → giống điều chỉnh ngân sách chủ động hơn là mất delivery.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-08 09:30 (giờ máy).
