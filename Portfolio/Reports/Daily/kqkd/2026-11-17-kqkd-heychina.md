# Báo cáo ngày — HeyChina

**Thứ 3, 17/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 17/11**, so với **trung bình 4 thứ 3 trước** (10/11, 03/11, 27/10, 20/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 17/11 vì doanh thu ngày 18/11 chưa load đủ. Số quảng cáo đã có của ngày 18/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +19%, số đơn +9%, ARPU +9%.
- **Chi quảng cáo −41%:** TikTok −41%.

| Ngày 17/11 | **HeyChina** |
|---|---:|
| Doanh thu | 3,1M · 🟢 +19% |
| Số đơn | 6 · 🟢 +9% |
| ARPU | 🟢 +9% |
| Doanh thu tháng | 49,1M *(T11, tới 17/11)* |
| Target tháng | 104,5M |
| Đạt target tháng | 🔴 47,0% |
| Me/Re Ads tháng | 39,5% |
| Me/Re target tháng *(ME tổng)* | 37,9% |

Thay đổi so với TB 4 thứ 3 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 18/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 4 trước):

| Ngày 18/11 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 58,5K · −83% |
| Install từ quảng cáo | 15 · −77% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T11, tới 17/11 đạt 47,0% target tháng (49,1M / 104,5M) — chậm nhịp: kỳ vọng 56,7% tới 17/11 | 3 |
| 2 | 🟡 | HeyChina | CPI TikTok 7 ngày tăng +32% so với 4 tuần trước (6,1K so với 4,6K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 18/11)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 17/11 | TB 4 thứ 3 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 3,1M | 2,6M | +19% | 🟢 |
| · IAP | 1,0M | 856,7K | +20% |  |
| · Chuyển khoản | 2,1M | 1,9M | +7% |  |
| · Admob | 33,3K | 55,3K | −40% |  |
| Số đơn | 6 | 6 | +9% | 🟢 |
| ARPU | 521,7K | 479,0K | +9% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +495,6K**, trong đó do số đơn +239,5K · do ARPU +256,1K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 17/11 | TB 4 thứ 3 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 1,1M | 1,9M | −844,1K |
| ↓ | Taiwan | Android | 0 | 126,3K | −126,3K |
| ↓ | France | Android | 0 | 116,1K | −116,1K |
| ↑ | South Korea | iOS | 985,7K | 416 | +985,3K |
| ↑ | Vietnam | Android | 1,1M | 479,1K | +599,2K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 198,0K | −41% | 43 | 4,6K | 4,9K | −6% | 🟢 |
| **Tổng** | **198,0K** | −41% | **43** | 4,6K | | | |

**Tín hiệu sớm — ngày 18/11** (so với TB 4 thứ 4 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 58,5K | −83% | 15 | 3,9K | 5,1K | −24% | 🟢 |
| **Tổng** | **58,5K** | −83% | **15** | 3,9K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 3,1M (+19%), số đơn 6 (+9%), ARPU 521,7K (+9%). Phân rã: số đơn +239,5K, ARPU +256,1K. Thị trường đổi nhiều nhất: Vietnam iOS −844,1K; Taiwan Android −126,3K; France Android −116,1K; South Korea iOS +985,3K; Vietnam Android +599,2K.
- **Fact:** Chi quảng cáo 198,0K (−41%); TikTok 198,0K · CPI 4,6K (−6%).

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-19 09:32 (giờ máy).
