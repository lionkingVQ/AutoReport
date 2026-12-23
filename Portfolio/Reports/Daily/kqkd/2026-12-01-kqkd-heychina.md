# Báo cáo ngày — HeyChina

**Thứ 3, 01/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 01/12**, so với **trung bình 4 thứ 3 trước** (24/11, 17/11, 10/11, 03/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 01/12 vì doanh thu ngày 02/12 chưa load đủ. Số quảng cáo đã có của ngày 02/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −37%, số đơn −36%, ARPU −2%.
- **Chi quảng cáo −69%:** TikTok −69%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −53% (2,3K so với 4,9K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 01/12 | **HeyChina** |
|---|---:|
| Doanh thu | 2,0M · 🟢 −37% |
| Số đơn | 4 · 🟢 −36% |
| ARPU | 🟢 −2% |
| Doanh thu tháng | 2,0M *(T12, tới 01/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🔴 2,2% |
| Me/Re Ads tháng | 23,8% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 thứ 3 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 02/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 4 trước):

| Ngày 02/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 67,7K · −65% |
| Install từ quảng cáo | 29 · −26% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T12, tới 01/12 đạt 2,2% target tháng (2,0M / 88,9M) — chậm nhịp: kỳ vọng 3,2% tới 01/12 | 3 |
| 2 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −53% (2,3K so với 4,9K) — kiểm chất lượng user trước khi tăng ngân sách *(tín hiệu sớm 02/12)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 01/12 | TB 4 thứ 3 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 2,0M | 3,1M | −37% | 🟢 |
| · IAP | 407,4K | 1,2M | −65% |  |
| · Chuyển khoản | 1,5M | 1,9M | −22% |  |
| · Admob | 45,2K | 45,3K | −0% |  |
| Số đơn | 4 | 6 | −36% | 🟢 |
| ARPU | 487,7K | 499,0K | −2% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −1,2M**, trong đó do số đơn −1,1M · do ARPU −45,2K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 01/12 | TB 4 thứ 3 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | Android | 27 | 509,1K | −509,1K |
| ↓ | Khác | Android | 0 | 373,2K | −373,2K |
| ↓ | Vietnam | iOS | 1,5M | 1,7M | −205,3K |
| ↑ | South Korea | Android | 407,4K | 7 | +407,4K |
| ↑ | Japan | iOS | 3,5K | 447 | +3,0K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 72,0K | −69% | 18 | 4,0K | 5,1K | −22% | 🟢 |
| **Tổng** | **72,0K** | −69% | **18** | 4,0K | | | |

**Tín hiệu sớm — ngày 02/12** (so với TB 4 thứ 4 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 67,7K | −65% | 29 | 2,3K | 4,9K | −53% | 🔵 |
| **Tổng** | **67,7K** | −65% | **29** | 2,3K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 2,0M (−37%), số đơn 4 (−36%), ARPU 487,7K (−2%). Phân rã: số đơn −1,1M, ARPU −45,2K. Thị trường đổi nhiều nhất: Vietnam Android −509,1K; Khác Android −373,2K; Vietnam iOS −205,3K; South Korea Android +407,4K; Japan iOS +3,0K.
- **Fact:** Chi quảng cáo 72,0K (−69%); TikTok 72,0K · CPI 4,0K (−22%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −53% (2,3K so với 4,9K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-03 09:02 (giờ máy).
