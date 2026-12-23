# Báo cáo ngày — HeyChina

**Thứ 4, 25/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 25/11**, so với **trung bình 4 thứ 4 trước** (18/11, 11/11, 04/11, 28/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 25/11 vì doanh thu ngày 26/11 chưa load đủ. Số quảng cáo đã có của ngày 26/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −29%, số đơn −27%, ARPU −3%.
- **Chi quảng cáo −77%:** TikTok −77%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −41% (3,1K so với 5,1K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −51% (2,8K so với 5,7K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 25/11 | **HeyChina** |
|---|---:|
| Doanh thu | 2,0M · 🟢 −29% |
| Số đơn | 4 · 🟢 −27% |
| ARPU | 🟢 −3% |
| Doanh thu tháng | 67,1M *(T11, tới 25/11)* |
| Target tháng | 104,5M |
| Đạt target tháng | 🔴 64,2% |
| Me/Re Ads tháng | 34,9% |
| Me/Re target tháng *(ME tổng)* | 37,9% |

Thay đổi so với TB 4 thứ 4 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 26/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 5 trước):

| Ngày 26/11 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 71,9K · −73% |
| Install từ quảng cáo | 26 · −45% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T11, tới 25/11 đạt 64,2% target tháng (67,1M / 104,5M) — chậm nhịp: kỳ vọng 83,3% tới 25/11 | 3 |
| 2 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −41% (3,1K so với 5,1K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |
| 3 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −51% (2,8K so với 5,7K) — kiểm chất lượng user trước khi tăng ngân sách *(tín hiệu sớm 26/11)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 25/11 | TB 4 thứ 4 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 2,0M | 2,8M | −29% | 🟢 |
| · IAP | 415,6K | 587,4K | −29% |  |
| · Chuyển khoản | 1,5M | 2,1M | −30% |  |
| · Admob | 45,9K | 53,7K | −15% |  |
| Số đơn | 4 | 6 | −27% | 🟢 |
| ARPU | 489,9K | 505,3K | −3% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −819,4K**, trong đó do số đơn −757,9K · do ARPU −61,4K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 25/11 | TB 4 thứ 4 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 499,7K | 1,6M | −1,1M |
| ↓ | Khác | Android | 0 | 245,8K | −245,8K |
| ↓ | Japan | iOS | 95 | 194,0K | −193,9K |
| ↑ | Vietnam | Android | 880,3K | 365,3K | +515,0K |
| ↑ | Khác | iOS | 575,7K | 125,0K | +450,7K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 61,1K | −77% | 20 | 3,1K | 5,1K | −41% | 🔵 |
| **Tổng** | **61,1K** | −77% | **20** | 3,1K | | | |

**Tín hiệu sớm — ngày 26/11** (so với TB 4 thứ 5 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 71,9K | −73% | 26 | 2,8K | 5,7K | −51% | 🔵 |
| **Tổng** | **71,9K** | −73% | **26** | 2,8K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 2,0M (−29%), số đơn 4 (−27%), ARPU 489,9K (−3%). Phân rã: số đơn −757,9K, ARPU −61,4K. Thị trường đổi nhiều nhất: Vietnam iOS −1,1M; Khác Android −245,8K; Japan iOS −193,9K; Vietnam Android +515,0K; Khác iOS +450,7K.
- **Fact:** Chi quảng cáo 61,1K (−77%); TikTok 61,1K · CPI 3,1K (−41%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −41% (3,1K so với 5,1K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −51% (2,8K so với 5,7K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-27 09:02 (giờ máy).
