# Báo cáo ngày — HeyChina

**Thứ 2, 21/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 21/12**, so với **trung bình 4 thứ 2 trước** (14/12, 07/12, 30/11, 23/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 21/12 vì doanh thu ngày 22/12 chưa load đủ. Số quảng cáo đã có của ngày 22/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +16%, số đơn +17%, ARPU −1%.
- **Chi quảng cáo −45%:** TikTok −45%.

| Ngày 21/12 | **HeyChina** |
|---|---:|
| Doanh thu | 3,5M · 🟢 +16% |
| Số đơn | 7 · 🟢 +17% |
| ARPU | 🟢 −1% |
| NU Ads | 194 · 🟢 −14% |
| CPI iOS | 5,7K · 🟡 +27% |
| CPI Android | 1,2K · 🟢 +1% |
| Doanh thu tháng | 59,2M *(T12, tới 21/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🟡 66,6% |
| Me/Re Ads tháng | 16,2% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 thứ 2 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 22/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 3 trước):

| Ngày 22/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 106,9K · +54% |
| Install từ quảng cáo | 32 · +68% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🟡 | HeyChina | CPI iOS +27% (5,7K so với 4,5K) | 3 |
| 2 | 🟡 | HeyChina | Doanh thu T12, tới 21/12 đạt 66,6% target tháng (59,2M / 88,9M) — chậm nhịp: kỳ vọng 67,7% tới 21/12 | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 21/12 | TB 4 thứ 2 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 3,5M | 3,0M | +16% | 🟢 |
| · IAP | — | 768,5K | — |  |
| · Chuyển khoản | 3,4M | 2,2M | +58% |  |
| · Admob | 37,2K | 52,5K | −29% |  |
| Số đơn | 7 | 6 | +17% | 🟢 |
| ARPU | 492,9K | 495,9K | −1% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +475,4K**, trong đó do số đơn +495,9K · do ARPU −20,5K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 21/12 | TB 4 thứ 2 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | Android | 4,4K | 566,5K | −562,1K |
| ↓ | Japan | iOS | 131 | 415,5K | −415,4K |
| ↓ | Khác | Android | 324 | 244,5K | −244,2K |
| ↑ | Vietnam | iOS | 2,9M | 1,5M | +1,4M |
| ↑ | Khác | iOS | 493,3K | 2,0K | +491,4K |

### 3.3 Quảng cáo

**Theo nền tảng** *(Power BI: CPI = ME Ads Install ÷ User Ads của nền tảng)*

| Nền tảng | ME Ads Install | NU Ads | NU Ads TB | CPI | CPI TB | Thay đổi CPI | Cờ |
|---|---:|---:|---:|---:|---:|---:|:--:|
| iOS | 380,2K | 67 | 67 | 5,7K | 4,5K | +27% | 🟡 |
| Android | 152,1K | 127 | 158 | 1,2K | 1,2K | +1% | 🟢 |
| **Tổng** | **532,4K** | **194** | 225 | 2,7K | 2,2K | +27% | |

**Theo kênh** *(số của từng nền tảng quảng cáo)*

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 68,3K | −45% | 23 | 3,0K | 3,8K | −21% | 🟢 |
| **Tổng** | **68,3K** | −45% | **23** | 3,0K | | | |

**Tín hiệu sớm — ngày 22/12** (so với TB 4 thứ 3 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 106,9K | +54% | 32 | 3,3K | 3,6K | −8% | 🟢 |
| **Tổng** | **106,9K** | +54% | **32** | 3,3K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 3,5M (+16%), số đơn 7 (+17%), ARPU 492,9K (−1%). Phân rã: số đơn +495,9K, ARPU −20,5K. Thị trường đổi nhiều nhất: Vietnam Android −562,1K; Japan iOS −415,4K; Khác Android −244,2K; Vietnam iOS +1,4M; Khác iOS +491,4K.
- **Fact:** Chi quảng cáo 68,3K (−45%); TikTok 68,3K · CPI 3,0K (−21%).
- **Fact:** NU Ads 194 (−14%); CPI iOS 5,7K (+27%), CPI Android 1,2K (+1%) — theo Power BI.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- NU Ads = `User Ads` của Power BI. CPI iOS/Android = `ME Ads Install` ÷ `User Ads` của từng nền tảng (Power BI); cờ CPI: +20% 🟡 · +50% 🔴 · −30% 🔵.
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-23 09:02 (giờ máy).
