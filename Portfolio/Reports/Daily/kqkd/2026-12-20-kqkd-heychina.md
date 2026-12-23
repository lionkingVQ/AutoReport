# Báo cáo ngày — HeyChina

**Chủ nhật, 20/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 20/12**, so với **trung bình 4 chủ nhật trước** (13/12, 06/12, 29/11, 22/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 20/12 vì doanh thu ngày 21/12 chưa load đủ. Số quảng cáo đã có của ngày 21/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +88%, số đơn +41%, ARPU +33%.
- **Chi quảng cáo −40%:** TikTok −40%.
- **Số liệu cần kiểm:** ARPU +33% so với TB 4 chủ nhật trước.

| Ngày 20/12 | **HeyChina** |
|---|---:|
| Doanh thu | 3,8M · 🟢 +88% |
| Số đơn | 8 · 🟢 +41% |
| ARPU | 🔵 +33% |
| NU Ads | 192 · 🟡 −25% |
| CPI iOS | 5,3K · 🟢 +4% |
| CPI Android | 1,1K · 🟢 −3% |
| Doanh thu tháng | 55,8M *(T12, tới 20/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🟡 62,8% |
| Me/Re Ads tháng | 16,2% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 chủ nhật trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 21/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 2 trước):

| Ngày 21/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 68,3K · −45% |
| Install từ quảng cáo | 23 · −31% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🟡 | HeyChina | NU Ads 192, −25% so với TB 4 chủ nhật trước | 3 |
| 2 | 🟡 | HeyChina | Doanh thu T12, tới 20/12 đạt 62,8% target tháng (55,8M / 88,9M) — chậm nhịp: kỳ vọng 64,5% tới 20/12 | 3 |
| 3 | 🔵 | HeyChina | ARPU +33% so với TB 4 chủ nhật trước | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 20/12 | TB 4 chủ nhật trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 3,8M | 2,0M | +88% | 🟢 |
| · IAP | 728,3K | 1,1M | −32% |  |
| · Chuyển khoản | 3,0M | 2,3M | +29% |  |
| · Admob | 46,3K | 47,8K | −3% |  |
| Số đơn | 8 | 6 | +41% | 🟢 |
| ARPU | 474,9K | 356,6K | +33% | 🔵 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +1,8M**, trong đó do số đơn +832,0K · do ARPU +946,4K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 20/12 | TB 4 chủ nhật trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | South Korea | Android | 0 | 133,5K | −133,5K |
| ↓ | South Korea | iOS | 2,9K | 135,1K | −132,2K |
| ↓ | Khác | iOS | 609 | 1,4K | −763 |
| ↑ | Vietnam | iOS | 3,4M | 1,5M | +1,8M |
| ↑ | Vietnam | Android | 417,2K | 207,9K | +209,3K |

### 3.3 Quảng cáo

**Theo nền tảng** *(Power BI: CPI = ME Ads Install ÷ User Ads của nền tảng)*

| Nền tảng | ME Ads Install | NU Ads | NU Ads TB | CPI | CPI TB | Thay đổi CPI | Cờ |
|---|---:|---:|---:|---:|---:|---:|:--:|
| iOS | 300,4K | 57 | 60 | 5,3K | 5,0K | +4% | 🟢 |
| Android | 148,6K | 135 | 196 | 1,1K | 1,1K | −3% | 🟢 |
| **Tổng** | **449,0K** | **192** | 255 | 2,3K | 2,0K | +14% | |

**Theo kênh** *(số của từng nền tảng quảng cáo)*

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 75,0K | −40% | 22 | 3,4K | 4,5K | −24% | 🟢 |
| **Tổng** | **75,0K** | −40% | **22** | 3,4K | | | |

**Tín hiệu sớm — ngày 21/12** (so với TB 4 thứ 2 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 68,3K | −45% | 23 | 3,0K | 3,8K | −21% | 🟢 |
| **Tổng** | **68,3K** | −45% | **23** | 3,0K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 3,8M (+88%), số đơn 8 (+41%), ARPU 474,9K (+33%). Phân rã: số đơn +832,0K, ARPU +946,4K. Thị trường đổi nhiều nhất: South Korea Android −133,5K; South Korea iOS −132,2K; Khác iOS −763; Vietnam iOS +1,8M; Vietnam Android +209,3K.
- **Fact:** Chi quảng cáo 75,0K (−40%); TikTok 75,0K · CPI 3,4K (−24%).
- **Fact:** NU Ads 192 (−25%); CPI iOS 5,3K (+4%), CPI Android 1,1K (−3%) — theo Power BI.
- **Cần kiểm:** ARPU +33% so với TB 4 chủ nhật trước.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- NU Ads = `User Ads` của Power BI. CPI iOS/Android = `ME Ads Install` ÷ `User Ads` của từng nền tảng (Power BI); cờ CPI: +20% 🟡 · +50% 🔴 · −30% 🔵.
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-22 10:02 (giờ máy).
