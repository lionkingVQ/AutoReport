# Báo cáo ngày — HeyChina

**Thứ 4, 02/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 02/12**, so với **trung bình 4 thứ 4 trước** (25/11, 18/11, 11/11, 04/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 02/12 vì doanh thu ngày 03/12 chưa load đủ. Số quảng cáo đã có của ngày 03/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −41%, số đơn −45%, ARPU +8%.
- **Chi quảng cáo −65%:** TikTok −65%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −53% (2,3K so với 4,9K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −46% (2,9K so với 5,3K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 02/12 | **HeyChina** |
|---|---:|
| Doanh thu | 1,7M · 🟡 −41% |
| Số đơn | 3 · 🟢 −45% |
| ARPU | 🟢 +8% |
| Doanh thu tháng | 4,6M *(T12, tới 02/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🔴 5,1% |
| Me/Re Ads tháng | 20,4% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 thứ 4 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 03/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 5 trước):

| Ngày 03/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 66,5K · −66% |
| Install từ quảng cáo | 23 · −38% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T12, tới 02/12 đạt 5,1% target tháng (4,6M / 88,9M) — chậm nhịp: kỳ vọng 6,5% tới 02/12 | 3 |
| 2 | 🟡 | HeyChina | Doanh thu −41% so với TB 4 thứ 4 trước | 3 |
| 3 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −53% (2,3K so với 4,9K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |
| 4 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −46% (2,9K so với 5,3K) — kiểm chất lượng user trước khi tăng ngân sách *(tín hiệu sớm 03/12)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 02/12 | TB 4 thứ 4 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 1,7M | 2,8M | −41% | 🟡 |
| · IAP | — | 592,9K | — |  |
| · Chuyển khoản | 1,6M | 2,2M | −26% |  |
| · Admob | 55,6K | 53,9K | +3% |  |
| Số đơn | 3 | 6 | −45% | 🟢 |
| ARPU | 552,7K | 510,6K | +8% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −1,2M**, trong đó do số đơn −1,3M · do ARPU +126,3K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 02/12 | TB 4 thứ 4 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Khác | iOS | 1,7K | 391,8K | −390,1K |
| ↓ | Vietnam | Android | 63 | 339,1K | −339,1K |
| ↓ | Khác | Android | 0 | 245,8K | −245,8K |
| ↑ | Vietnam | iOS | 1,7M | 1,3M | +369,0K |
| ↑ | Indonesia | iOS | 217 | 156 | +61 |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 67,7K | −65% | 29 | 2,3K | 4,9K | −53% | 🔵 |
| **Tổng** | **67,7K** | −65% | **29** | 2,3K | | | |

**Tín hiệu sớm — ngày 03/12** (so với TB 4 thứ 5 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 66,5K | −66% | 23 | 2,9K | 5,3K | −46% | 🔵 |
| **Tổng** | **66,5K** | −66% | **23** | 2,9K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 1,7M (−41%), số đơn 3 (−45%), ARPU 552,7K (+8%). Phân rã: số đơn −1,3M, ARPU +126,3K. Thị trường đổi nhiều nhất: Khác iOS −390,1K; Vietnam Android −339,1K; Khác Android −245,8K; Vietnam iOS +369,0K; Indonesia iOS +61.
- **Fact:** Chi quảng cáo 67,7K (−65%); TikTok 67,7K · CPI 2,3K (−53%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −53% (2,3K so với 4,9K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −46% (2,9K so với 5,3K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-04 09:32 (giờ máy).
