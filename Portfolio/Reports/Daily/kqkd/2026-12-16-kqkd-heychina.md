# Báo cáo ngày — HeyChina

**Thứ 4, 16/12/2026**

> ⚠️ Power BI chưa về đủ doanh thu ngày 17/12 (HeyChina) tới 15:02 — báo cáo này dùng ngày gần nhất đã đủ số.

> **Cách đọc**
> - Mọi chỉ số là của **ngày 16/12**, so với **trung bình 4 thứ 4 trước** (09/12, 02/12, 25/11, 18/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 16/12 vì doanh thu ngày 17/12 chưa load đủ. Số quảng cáo đã có của ngày 17/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +26%, số đơn +26%, ARPU −0%.
- **Cần xử lý:** CPI TikTok +57% (5,4K so với 3,4K).

| Ngày 16/12 | **HeyChina** |
|---|---:|
| Doanh thu | 3,0M · 🟢 +26% |
| Số đơn | 6 · 🟢 +26% |
| ARPU | 🟢 −0% |
| NU Ads | 195 · 🟢 −6% |
| CPI iOS | 5,2K · 🟢 +7% |
| CPI Android | 1,1K · 🟢 +5% |
| Doanh thu tháng | 47,1M *(T12, tới 16/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🟢 53,0% |
| Me/Re Ads tháng | 15,4% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 thứ 4 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 17/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 5 trước):

| Ngày 17/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 69,9K · −45% |
| Install từ quảng cáo | 13 · −65% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | CPI TikTok +57% (5,4K so với 3,4K) *(tín hiệu sớm 17/12)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 16/12 | TB 4 thứ 4 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 3,0M | 2,4M | +26% | 🟢 |
| · IAP | 1,0M | 350,5K | +188% |  |
| · Chuyển khoản | 2,0M | 2,3M | −13% |  |
| · Admob | 62,7K | 54,8K | +14% |  |
| Số đơn | 6 | 5 | +26% | 🟢 |
| ARPU | 506,0K | 506,6K | −0% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +629,9K**, trong đó do số đơn +633,2K · do ARPU −3,3K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 16/12 | TB 4 thứ 4 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Taiwan | iOS | 583 | 100,2K | −99,6K |
| ↓ | United States | Android | 0 | 87,6K | −87,6K |
| ↓ | South Korea | iOS | 596 | 1,6K | −995 |
| ↑ | Vietnam | Android | 509,4K | 116,2K | +393,2K |
| ↑ | Khác | iOS | 504,9K | 269,2K | +235,8K |

### 3.3 Quảng cáo

**Theo nền tảng** *(Power BI: CPI = ME Ads Install ÷ User Ads của nền tảng)*

| Nền tảng | ME Ads Install | NU Ads | NU Ads TB | CPI | CPI TB | Thay đổi CPI | Cờ |
|---|---:|---:|---:|---:|---:|---:|:--:|
| iOS | 299,7K | 58 | 62 | 5,2K | 4,8K | +7% | 🟢 |
| Android | 157,0K | 137 | 146 | 1,1K | 1,1K | +5% | 🟢 |
| **Tổng** | **456,7K** | **195** | 208 | 2,3K | 2,2K | +6% | |

**Theo kênh** *(số của từng nền tảng quảng cáo)*

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 68,1K | +8% | 22 | 3,1K | 2,9K | +7% | 🟢 |
| **Tổng** | **68,1K** | +8% | **22** | 3,1K | | | |

**Tín hiệu sớm — ngày 17/12** (so với TB 4 thứ 5 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 69,9K | −45% | 13 | 5,4K | 3,4K | +57% | 🔴 |
| **Tổng** | **69,9K** | −45% | **13** | 5,4K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 3,0M (+26%), số đơn 6 (+26%), ARPU 506,0K (−0%). Phân rã: số đơn +633,2K, ARPU −3,3K. Thị trường đổi nhiều nhất: Taiwan iOS −99,6K; United States Android −87,6K; South Korea iOS −995; Vietnam Android +393,2K; Khác iOS +235,8K.
- **Fact:** Chi quảng cáo 68,1K (+8%); TikTok 68,1K · CPI 3,1K (+7%).
- **Fact:** NU Ads 195 (−6%); CPI iOS 5,2K (+7%), CPI Android 1,1K (+5%) — theo Power BI.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- NU Ads = `User Ads` của Power BI. CPI iOS/Android = `ME Ads Install` ÷ `User Ads` của từng nền tảng (Power BI); cờ CPI: +20% 🟡 · +50% 🔴 · −30% 🔵.
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-19 15:02 (giờ máy).
