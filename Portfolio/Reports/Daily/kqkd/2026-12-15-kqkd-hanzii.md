# Báo cáo ngày — Hanzii

**Thứ 3, 15/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 15/12**, so với **trung bình 4 thứ 3 trước** (08/12, 01/12, 24/11, 17/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 15/12 vì doanh thu ngày 16/12 chưa load đủ. Số quảng cáo đã có của ngày 16/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −36%, số đơn −18%, ARPU −22%.
- **Cần xử lý:** CPI Meta +74% (15,6K so với 9,0K); CPI Meta +134% (21,1K so với 9,0K).

| Ngày 15/12 | **Hanzii** |
|---|---:|
| Doanh thu | 47,2M · 🟡 −36% |
| Số đơn | 136 · 🟢 −18% |
| ARPU | 🟡 −22% |
| Doanh thu tháng | 680,8M *(T12, tới 15/12)* |
| Target tháng | 2.157,9M |
| Đạt target tháng | 🔴 31,5% |
| Me/Re Ads tháng | 22,9% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 thứ 3 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 16/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 4 trước):

| Ngày 16/12 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 5,1M · −26% |
| Install từ quảng cáo | 686 · −23% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T12, tới 15/12 đạt 31,5% target tháng (680,8M / 2.157,9M) — chậm nhịp: kỳ vọng 48,4% tới 15/12 | 3 |
| 2 | 🔴 | Hanzii | CPI Meta +74% (15,6K so với 9,0K) | 3 |
| 3 | 🔴 | Hanzii | CPI Meta +134% (21,1K so với 9,0K) *(tín hiệu sớm 16/12)* | 3 |
| 4 | 🟡 | Hanzii | Doanh thu −36% so với TB 4 thứ 3 trước | 3 |
| 5 | 🟡 | Hanzii | ARPU −22% so với TB 4 thứ 3 trước | 3 |
| 6 | 🟡 | Hanzii | CPI TikTok +43% (4,2K so với 2,9K) *(tín hiệu sớm 16/12)* | 3 |
| 7 | 🟡 | Hanzii | CPI Meta 7 ngày tăng +32% so với 4 tuần trước (11,2K so với 8,5K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 16/12)* | 3 |
| 8 | 🟡 | Hanzii | CPI TikTok 7 ngày tăng +41% so với 4 tuần trước (5,0K so với 3,5K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 16/12)* | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 15/12 | TB 4 thứ 3 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 47,2M | 73,7M | −36% | 🟡 |
| · IAP | 9,3M | 26,9M | −65% |  |
| · Chuyển khoản | 30,4M | 39,3M | −23% |  |
| · Admob | 7,5M | 7,5M | +0% |  |
| Số đơn | 136 | 165 | −18% | 🟢 |
| ARPU | 347,2K | 445,8K | −22% | 🟡 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −26,5M**, trong đó do số đơn −13,0M · do ARPU −13,4M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 15/12 | TB 4 thứ 3 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 27,8M | 40,9M | −13,1M |
| ↓ | Thailand | iOS | 84,1K | 5,7M | −5,6M |
| ↓ | Vietnam | Android | 8,8M | 11,5M | −2,8M |
| ↑ | Vietnam | Web | 7,3M | 5,5M | +1,8M |
| ↑ | Japan | Web | 885,4K | 0 | +885,4K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 4,4M | −23% | 586 | 7,5K | 7,8K | −4% | 🟢 |
| Meta | 467,9K | −57% | 30 | 15,6K | 9,0K | +74% | 🔴 |
| TikTok | 302,9K | +9% | 92 | 3,3K | 4,1K | −19% | 🟢 |
| **Tổng** | **5,2M** | −27% | **708** | 7,3K | | | |

**Tín hiệu sớm — ngày 16/12** (so với TB 4 thứ 4 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 4,4M | −22% | 595 | 7,4K | 7,9K | −6% | 🟢 |
| Meta | 358,9K | −66% | 17 | 21,1K | 9,0K | +134% | 🔴 |
| TikTok | 309,1K | +98% | 74 | 4,2K | 2,9K | +43% | 🟡 |
| **Tổng** | **5,1M** | −26% | **686** | 7,4K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 47,2M (−36%), số đơn 136 (−18%), ARPU 347,2K (−22%). Phân rã: số đơn −13,0M, ARPU −13,4M. Thị trường đổi nhiều nhất: Vietnam iOS −13,1M; Thailand iOS −5,6M; Vietnam Android −2,8M; Vietnam Web +1,8M; Japan Web +885,4K.
- **Fact:** Chi quảng cáo 5,2M (−27%); ASA 4,4M · CPI 7,5K (−4%), Meta 467,9K · CPI 15,6K (+74%), TikTok 302,9K · CPI 3,3K (−19%).

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-17 09:30 (giờ máy).
