# Báo cáo ngày — Hanzii

**Thứ 2, 30/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 30/11**, so với **trung bình 4 thứ 2 trước** (23/11, 16/11, 09/11, 02/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 30/11 vì doanh thu ngày 01/12 chưa load đủ. Số quảng cáo đã có của ngày 01/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −13%, số đơn −9%, ARPU −4%.
- **Cần xử lý:** CPI Meta +79% (13,5K so với 7,5K).
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −35% (2,8K so với 4,3K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 30/11 | **Hanzii** |
|---|---:|
| Doanh thu | 47,5M · 🟢 −13% |
| Số đơn | 97 · 🟢 −9% |
| ARPU | 🟢 −4% |
| Doanh thu tháng | 1.727,6M *(T11, tới 30/11)* |
| Target tháng | 2.443,6M |
| Đạt target tháng | 🔴 70,7% |
| Me/Re Ads tháng | 19,6% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 thứ 2 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 01/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 3 trước):

| Ngày 01/12 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 6,3M · −19% |
| Install từ quảng cáo | 782 · −33% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T11, tới 30/11 đạt 70,7% target tháng (1.727,6M / 2.443,6M) — chậm nhịp: kỳ vọng 100,0% tới 30/11 | 3 |
| 2 | 🔴 | Hanzii | CPI Meta +79% (13,5K so với 7,5K) *(tín hiệu sớm 01/12)* | 3 |
| 3 | 🟡 | Hanzii | CPI Meta +21% (9,5K so với 7,8K) | 3 |
| 4 | 🟡 | Hanzii | CPI TikTok +28% (4,8K so với 3,7K) *(tín hiệu sớm 01/12)* | 3 |
| 5 | 🟡 | Hanzii | CPI Meta 7 ngày tăng +59% so với 4 tuần trước (10,8K so với 6,8K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 01/12)* | 3 |
| 6 | 🔵 | Hanzii | CPI TikTok rẻ bất thường −35% (2,8K so với 4,3K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 30/11 | TB 4 thứ 2 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 47,5M | 54,4M | −13% | 🟢 |
| · IAP | 21,7M | 23,7M | −8% |  |
| · Chuyển khoản | 18,9M | 22,1M | −14% |  |
| · Admob | 6,9M | 8,6M | −20% |  |
| Số đơn | 97 | 106 | −9% | 🟢 |
| ARPU | 489,9K | 512,1K | −4% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −6,9M**, trong đó do số đơn −4,7M · do ARPU −2,2M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 30/11 | TB 4 thứ 2 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 26,3M | 30,2M | −3,9M |
| ↓ | Vietnam | Android | 5,6M | 7,6M | −2,1M |
| ↓ | Khác | iOS | 136,1K | 1,8M | −1,7M |
| ↑ | Thailand | iOS | 5,2M | 3,2M | +2,0M |
| ↑ | Taiwan | iOS | 2,9M | 1,6M | +1,3M |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 6,3M | +15% | 777 | 8,1K | 7,9K | +2% | 🟢 |
| Meta | 1,4M | +10% | 150 | 9,5K | 7,8K | +21% | 🟡 |
| TikTok | 1,1M | −9% | 397 | 2,8K | 4,3K | −35% | 🔵 |
| **Tổng** | **8,8M** | +11% | **1.324** | 6,7K | | | |

**Tín hiệu sớm — ngày 01/12** (so với TB 4 thứ 3 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,8M | +9% | 722 | 8,0K | 7,5K | +6% | 🟢 |
| Meta | 309,7K | −77% | 23 | 13,5K | 7,5K | +79% | 🔴 |
| TikTok | 176,1K | −83% | 37 | 4,8K | 3,7K | +28% | 🟡 |
| **Tổng** | **6,3M** | −19% | **782** | 8,0K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 47,5M (−13%), số đơn 97 (−9%), ARPU 489,9K (−4%). Phân rã: số đơn −4,7M, ARPU −2,2M. Thị trường đổi nhiều nhất: Vietnam iOS −3,9M; Vietnam Android −2,1M; Khác iOS −1,7M; Thailand iOS +2,0M; Taiwan iOS +1,3M.
- **Fact:** Chi quảng cáo 8,8M (+11%); ASA 6,3M · CPI 8,1K (+2%), Meta 1,4M · CPI 9,5K (+21%), TikTok 1,1M · CPI 2,8K (−35%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −35% (2,8K so với 4,3K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-02 10:00 (giờ máy).
