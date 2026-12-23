# Báo cáo ngày — HeyChina

**Chủ nhật, 06/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 06/12**, so với **trung bình 4 chủ nhật trước** (29/11, 22/11, 15/11, 08/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 06/12 vì doanh thu ngày 07/12 chưa load đủ. Số quảng cáo đã có của ngày 07/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +86%, số đơn +62%, ARPU +15%.
- **Chi quảng cáo −71%:** TikTok −71%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −43% (3,6K so với 6,3K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −59% (2,1K so với 5,2K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 06/12 | **HeyChina** |
|---|---:|
| Doanh thu | 3,4M · 🟢 +86% |
| Số đơn | 7 · 🟢 +62% |
| ARPU | 🟢 +15% |
| Doanh thu tháng | 19,9M *(T12, tới 06/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🟢 22,3% |
| Me/Re Ads tháng | 13,9% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 chủ nhật trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 07/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 2 trước):

| Ngày 07/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 64,0K · −74% |
| Install từ quảng cáo | 30 · −36% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −43% (3,6K so với 6,3K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |
| 2 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −59% (2,1K so với 5,2K) — kiểm chất lượng user trước khi tăng ngân sách *(tín hiệu sớm 07/12)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 06/12 | TB 4 chủ nhật trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 3,4M | 1,8M | +86% | 🟢 |
| · IAP | 534,0K | 640,9K | −17% |  |
| · Chuyển khoản | 2,8M | 2,6M | +9% |  |
| · Admob | 40,1K | 45,6K | −12% |  |
| Số đơn | 7 | 4 | +62% | 🟢 |
| ARPU | 478,8K | 415,7K | +15% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +1,6M**, trong đó do số đơn +1,1M · do ARPU +441,9K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 06/12 | TB 4 chủ nhật trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | United States | iOS | 21 | 311,2K | −311,2K |
| ↓ | Vietnam | Android | 76 | 311,1K | −311,0K |
| ↓ | South Korea | iOS | 176 | 1,6K | −1,4K |
| ↑ | Vietnam | iOS | 2,8M | 1,2M | +1,6M |
| ↑ | South Korea | Android | 534,0K | 0 | +534,0K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 71,5K | −71% | 20 | 3,6K | 6,3K | −43% | 🔵 |
| **Tổng** | **71,5K** | −71% | **20** | 3,6K | | | |

**Tín hiệu sớm — ngày 07/12** (so với TB 4 thứ 2 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 64,0K | −74% | 30 | 2,1K | 5,2K | −59% | 🔵 |
| **Tổng** | **64,0K** | −74% | **30** | 2,1K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 3,4M (+86%), số đơn 7 (+62%), ARPU 478,8K (+15%). Phân rã: số đơn +1,1M, ARPU +441,9K. Thị trường đổi nhiều nhất: United States iOS −311,2K; Vietnam Android −311,0K; South Korea iOS −1,4K; Vietnam iOS +1,6M; South Korea Android +534,0K.
- **Fact:** Chi quảng cáo 71,5K (−71%); TikTok 71,5K · CPI 3,6K (−43%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −43% (3,6K so với 6,3K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −59% (2,1K so với 5,2K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-08 09:02 (giờ máy).
