# Báo cáo ngày — HeyChina

**Thứ 2, 30/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 30/11**, so với **trung bình 4 thứ 2 trước** (23/11, 16/11, 09/11, 02/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 30/11 vì doanh thu ngày 01/12 chưa load đủ. Số quảng cáo đã có của ngày 01/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −66%, số đơn −68%, ARPU +5%.

| Ngày 30/11 | **HeyChina** |
|---|---:|
| Doanh thu | 1,0M · 🟡 −66% |
| Số đơn | 2 · 🟡 −68% |
| ARPU | 🟢 +5% |
| Doanh thu tháng | 77,9M *(T11, tới 30/11)* |
| Target tháng | 104,5M |
| Đạt target tháng | 🔴 74,5% |
| Me/Re Ads tháng | 33,6% |
| Me/Re target tháng *(ME tổng)* | 37,9% |

Thay đổi so với TB 4 thứ 2 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 01/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 3 trước):

| Ngày 01/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 72,0K · −69% |
| Install từ quảng cáo | 18 · −60% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T11, tới 30/11 đạt 74,5% target tháng (77,9M / 104,5M) — chậm nhịp: kỳ vọng 100,0% tới 30/11 | 3 |
| 2 | 🟡 | HeyChina | Doanh thu −66% so với TB 4 thứ 2 trước | 3 |
| 3 | 🟡 | HeyChina | Số đơn −68% so với TB 4 thứ 2 trước | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 30/11 | TB 4 thứ 2 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 1,0M | 3,0M | −66% | 🟡 |
| · IAP | — | 639,8K | — |  |
| · Chuyển khoản | 967,1K | 2,5M | −61% |  |
| · Admob | 52,7K | 49,7K | +6% |  |
| Số đơn | 2 | 6 | −68% | 🟡 |
| ARPU | 509,9K | 483,9K | +5% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −2,0M**, trong đó do số đơn −2,1M · do ARPU +52,1K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 30/11 | TB 4 thứ 2 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 1,0M | 2,2M | −1,2M |
| ↓ | Vietnam | Android | 88 | 668,9K | −668,9K |
| ↓ | United States | iOS | 526 | 144,3K | −143,7K |
| ↑ | China | iOS | 1,7K | 99 | +1,6K |
| ↑ | Khác | iOS | 2,6K | 1,7K | +891 |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 300,6K | +18% | 54 | 5,6K | 5,0K | +12% | 🟢 |
| **Tổng** | **300,6K** | +18% | **54** | 5,6K | | | |

**Tín hiệu sớm — ngày 01/12** (so với TB 4 thứ 3 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 72,0K | −69% | 18 | 4,0K | 5,1K | −22% | 🟢 |
| **Tổng** | **72,0K** | −69% | **18** | 4,0K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 1,0M (−66%), số đơn 2 (−68%), ARPU 509,9K (+5%). Phân rã: số đơn −2,1M, ARPU +52,1K. Thị trường đổi nhiều nhất: Vietnam iOS −1,2M; Vietnam Android −668,9K; United States iOS −143,7K; China iOS +1,6K; Khác iOS +891.
- **Fact:** Chi quảng cáo 300,6K (+18%); TikTok 300,6K · CPI 5,6K (+12%).

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-02 10:02 (giờ máy).
