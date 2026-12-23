# Báo cáo ngày — HeyChina

**Thứ 3, 15/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 15/12**, so với **trung bình 4 thứ 3 trước** (08/12, 01/12, 24/11, 17/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 15/12 vì doanh thu ngày 16/12 chưa load đủ. Số quảng cáo đã có của ngày 16/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −40%, số đơn −26%, ARPU −19%.
- **Chi quảng cáo −34%:** TikTok −34%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −38% (2,7K so với 4,3K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 15/12 | **HeyChina** |
|---|---:|
| Doanh thu | 2,0M · 🟢 −40% |
| Số đơn | 5 · 🟢 −26% |
| ARPU | 🟡 −19% |
| Doanh thu tháng | 43,1M *(T12, tới 15/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🟢 48,5% |
| Me/Re Ads tháng | 15,7% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 thứ 3 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 16/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 4 trước):

| Ngày 16/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 68,1K · +8% |
| Install từ quảng cáo | 22 · +1% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🟡 | HeyChina | ARPU −19% so với TB 4 thứ 3 trước | 3 |
| 2 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −38% (2,7K so với 4,3K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 15/12 | TB 4 thứ 3 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 2,0M | 3,4M | −40% | 🟢 |
| · IAP | — | 1,1M | — |  |
| · Chuyển khoản | 2,0M | 2,3M | −14% |  |
| · Admob | 48,6K | 46,4K | +5% |  |
| Số đơn | 5 | 7 | −26% | 🟢 |
| ARPU | 408,0K | 506,1K | −19% | 🟡 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −1,4M**, trong đó do số đơn −885,7K · do ARPU −490,9K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 15/12 | TB 4 thứ 3 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 612,8K | 1,9M | −1,3M |
| ↓ | Khác | Android | 34 | 376,0K | −376,0K |
| ↓ | South Korea | Android | 0 | 235,7K | −235,7K |
| ↑ | Vietnam | Android | 948,1K | 504,6K | +443,5K |
| ↑ | Taiwan | iOS | 474,1K | 117,1K | +357,1K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 67,5K | −34% | 25 | 2,7K | 4,3K | −38% | 🔵 |
| **Tổng** | **67,5K** | −34% | **25** | 2,7K | | | |

**Tín hiệu sớm — ngày 16/12** (so với TB 4 thứ 4 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 68,1K | +8% | 22 | 3,1K | 2,9K | +7% | 🟢 |
| **Tổng** | **68,1K** | +8% | **22** | 3,1K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 2,0M (−40%), số đơn 5 (−26%), ARPU 408,0K (−19%). Phân rã: số đơn −885,7K, ARPU −490,9K. Thị trường đổi nhiều nhất: Vietnam iOS −1,3M; Khác Android −376,0K; South Korea Android −235,7K; Vietnam Android +443,5K; Taiwan iOS +357,1K.
- **Fact:** Chi quảng cáo 67,5K (−34%); TikTok 67,5K · CPI 2,7K (−38%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −38% (2,7K so với 4,3K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-17 09:32 (giờ máy).
