# Báo cáo ngày — HeyChina

**Thứ 2, 07/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 07/12**, so với **trung bình 4 thứ 2 trước** (30/11, 23/11, 16/11, 09/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 07/12 vì doanh thu ngày 08/12 chưa load đủ. Số quảng cáo đã có của ngày 08/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −37%, số đơn −36%, ARPU −1%.
- **Chi quảng cáo −74%:** TikTok −74%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −59% (2,1K so với 5,2K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 07/12 | **HeyChina** |
|---|---:|
| Doanh thu | 2,0M · 🟢 −37% |
| Số đơn | 4 · 🟢 −36% |
| ARPU | 🟢 −1% |
| Doanh thu tháng | 22,4M *(T12, tới 07/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🟢 25,2% |
| Me/Re Ads tháng | 14,4% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 thứ 2 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 08/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 3 trước):

| Ngày 08/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 65,2K · −59% |
| Install từ quảng cáo | 20 · −43% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −59% (2,1K so với 5,2K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 07/12 | TB 4 thứ 2 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 2,0M | 3,1M | −37% | 🟢 |
| · IAP | — | 1,2M | — |  |
| · Chuyển khoản | 1,9M | 2,2M | −12% |  |
| · Admob | 40,3K | 50,6K | −20% |  |
| Số đơn | 4 | 6 | −36% | 🟢 |
| ARPU | 491,2K | 498,4K | −1% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −1,2M**, trong đó do số đơn −1,1M · do ARPU −28,7K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 07/12 | TB 4 thứ 2 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | Android | 60 | 715,2K | −715,2K |
| ↓ | Vietnam | iOS | 1,4M | 1,9M | −513,5K |
| ↓ | Khác | Android | 57 | 244,5K | −244,4K |
| ↑ | Japan | iOS | 569,1K | 479 | +568,7K |
| ↑ | Khác | iOS | 2,9K | 2,0K | +943 |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 64,0K | −74% | 30 | 2,1K | 5,2K | −59% | 🔵 |
| **Tổng** | **64,0K** | −74% | **30** | 2,1K | | | |

**Tín hiệu sớm — ngày 08/12** (so với TB 4 thứ 3 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 65,2K | −59% | 20 | 3,3K | 4,6K | −29% | 🟢 |
| **Tổng** | **65,2K** | −59% | **20** | 3,3K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 2,0M (−37%), số đơn 4 (−36%), ARPU 491,2K (−1%). Phân rã: số đơn −1,1M, ARPU −28,7K. Thị trường đổi nhiều nhất: Vietnam Android −715,2K; Vietnam iOS −513,5K; Khác Android −244,4K; Japan iOS +568,7K; Khác iOS +943.
- **Fact:** Chi quảng cáo 64,0K (−74%); TikTok 64,0K · CPI 2,1K (−59%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −59% (2,1K so với 5,2K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-09 09:02 (giờ máy).
