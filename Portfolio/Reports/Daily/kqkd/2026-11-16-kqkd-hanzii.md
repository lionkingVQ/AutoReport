# Báo cáo ngày — Hanzii

**Thứ 2, 16/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 16/11**, so với **trung bình 4 thứ 2 trước** (09/11, 02/11, 26/10, 19/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 16/11 vì doanh thu ngày 17/11 chưa load đủ. Số quảng cáo đã có của ngày 17/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −0%, số đơn +11%, ARPU −10%.
- **Cần xử lý:** CPI TikTok +157% (7,5K so với 2,9K); CPI TikTok +89% (5,6K so với 3,0K).

| Ngày 16/11 | **Hanzii** |
|---|---:|
| Doanh thu | 61,3M · 🟢 −0% |
| Số đơn | 125 · 🟢 +11% |
| ARPU | 🟢 −10% |
| Doanh thu tháng | 952,1M *(T11, tới 16/11)* |
| Target tháng | 2.443,6M |
| Đạt target tháng | 🔴 39,0% |
| Me/Re Ads tháng | 19,4% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 thứ 2 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 17/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 3 trước):

| Ngày 17/11 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 7,7M · −18% |
| Install từ quảng cáo | 1.115 · −36% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T11, tới 16/11 đạt 39,0% target tháng (952,1M / 2.443,6M) — chậm nhịp: kỳ vọng 53,3% tới 16/11 | 3 |
| 2 | 🔴 | Hanzii | CPI TikTok +157% (7,5K so với 2,9K) | 3 |
| 3 | 🔴 | Hanzii | CPI TikTok +89% (5,6K so với 3,0K) *(tín hiệu sớm 17/11)* | 3 |
| 4 | 🟡 | Hanzii | CPI Meta 7 ngày tăng +22% so với 4 tuần trước (6,5K so với 5,3K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 17/11)* | 3 |
| 5 | 🟡 | Hanzii | CPI TikTok 7 ngày tăng +94% so với 4 tuần trước (5,6K so với 2,9K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 17/11)* | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 16/11 | TB 4 thứ 2 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 61,3M | 61,4M | −0% | 🟢 |
| · IAP | 25,6M | 26,4M | −3% |  |
| · Chuyển khoản | 27,2M | 25,3M | +8% |  |
| · Admob | 8,5M | 9,7M | −13% |  |
| Số đơn | 125 | 112 | +11% | 🟢 |
| ARPU | 490,4K | 546,0K | −10% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −133,3K**, trong đó do số đơn +6,8M · do ARPU −7,0M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 16/11 | TB 4 thứ 2 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | Web | 2,6M | 4,3M | −1,7M |
| ↓ | Thailand | iOS | 2,3M | 3,6M | −1,3M |
| ↓ | Vietnam | Android | 8,4M | 9,4M | −975,5K |
| ↑ | Vietnam | iOS | 39,4M | 34,2M | +5,2M |
| ↑ | Thailand | Android | 2,4M | 1,8M | +638,4K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 6,1M | +10% | 794 | 7,7K | 7,3K | +6% | 🟢 |
| Meta | 1,8M | +5% | 259 | 6,8K | 6,3K | +8% | 🟢 |
| TikTok | 1,1M | −48% | 147 | 7,5K | 2,9K | +157% | 🔴 |
| **Tổng** | **9,0M** | −4% | **1.200** | 7,5K | | | |

**Tín hiệu sớm — ngày 17/11** (so với TB 4 thứ 3 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 6,0M | +10% | 846 | 7,1K | 7,4K | −4% | 🟢 |
| Meta | 1,2M | −38% | 171 | 6,8K | 6,0K | +14% | 🟢 |
| TikTok | 552,8K | −74% | 98 | 5,6K | 3,0K | +89% | 🔴 |
| **Tổng** | **7,7M** | −18% | **1.115** | 6,9K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 61,3M (−0%), số đơn 125 (+11%), ARPU 490,4K (−10%). Phân rã: số đơn +6,8M, ARPU −7,0M. Thị trường đổi nhiều nhất: Vietnam Web −1,7M; Thailand iOS −1,3M; Vietnam Android −975,5K; Vietnam iOS +5,2M; Thailand Android +638,4K.
- **Fact:** Chi quảng cáo 9,0M (−4%); ASA 6,1M · CPI 7,7K (+6%), Meta 1,8M · CPI 6,8K (+8%), TikTok 1,1M · CPI 7,5K (+157%).

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-18 09:37 (giờ máy).
