# Báo cáo ngày — HeyChina

**Thứ 3, 24/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 24/11**, so với **trung bình 4 thứ 3 trước** (17/11, 10/11, 03/11, 27/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 24/11 vì doanh thu ngày 25/11 chưa load đủ. Số quảng cáo đã có của ngày 25/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +57%, số đơn +45%, ARPU +8%.
- **Chi quảng cáo −76%:** TikTok −76%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −41% (3,1K so với 5,1K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 24/11 | **HeyChina** |
|---|---:|
| Doanh thu | 4,2M · 🟢 +57% |
| Số đơn | 8 · 🟢 +45% |
| ARPU | 🟢 +8% |
| Doanh thu tháng | 65,6M *(T11, tới 24/11)* |
| Target tháng | 104,5M |
| Đạt target tháng | 🔴 62,8% |
| Me/Re Ads tháng | 34,9% |
| Me/Re target tháng *(ME tổng)* | 37,9% |

Thay đổi so với TB 4 thứ 3 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 25/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 4 trước):

| Ngày 25/11 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 61,1K · −77% |
| Install từ quảng cáo | 20 · −61% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T11, tới 24/11 đạt 62,8% target tháng (65,6M / 104,5M) — chậm nhịp: kỳ vọng 80,0% tới 24/11 | 3 |
| 2 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −41% (3,1K so với 5,1K) — kiểm chất lượng user trước khi tăng ngân sách *(tín hiệu sớm 25/11)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 24/11 | TB 4 thứ 3 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 4,2M | 2,7M | +57% | 🟢 |
| · IAP | 1,5M | 1,0M | +43% |  |
| · Chuyển khoản | 2,7M | 1,8M | +45% |  |
| · Admob | 31,8K | 51,4K | −38% |  |
| Số đơn | 8 | 6 | +45% | 🟢 |
| ARPU | 525,9K | 486,9K | +8% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +1,5M**, trong đó do số đơn +1,2M · do ARPU +312,1K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 24/11 | TB 4 thứ 3 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | Android | 16 | 632,4K | −632,4K |
| ↓ | South Korea | iOS | 1,1K | 130,6K | −129,5K |
| ↓ | Taiwan | Android | 0 | 126,3K | −126,3K |
| ↑ | Khác | Android | 1,5M | 16 | +1,5M |
| ↑ | Vietnam | iOS | 2,2M | 1,7M | +577,4K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 72,5K | −76% | 13 | 5,6K | 5,2K | +7% | 🟢 |
| **Tổng** | **72,5K** | −76% | **13** | 5,6K | | | |

**Tín hiệu sớm — ngày 25/11** (so với TB 4 thứ 4 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 61,1K | −77% | 20 | 3,1K | 5,1K | −41% | 🔵 |
| **Tổng** | **61,1K** | −77% | **20** | 3,1K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 4,2M (+57%), số đơn 8 (+45%), ARPU 525,9K (+8%). Phân rã: số đơn +1,2M, ARPU +312,1K. Thị trường đổi nhiều nhất: Vietnam Android −632,4K; South Korea iOS −129,5K; Taiwan Android −126,3K; Khác Android +1,5M; Vietnam iOS +577,4K.
- **Fact:** Chi quảng cáo 72,5K (−76%); TikTok 72,5K · CPI 5,6K (+7%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −41% (3,1K so với 5,1K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-26 09:02 (giờ máy).
