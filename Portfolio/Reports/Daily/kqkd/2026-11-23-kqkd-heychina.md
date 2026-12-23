# Báo cáo ngày — HeyChina

**Thứ 2, 23/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 23/11**, so với **trung bình 4 thứ 2 trước** (16/11, 09/11, 02/11, 26/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 23/11 vì doanh thu ngày 24/11 chưa load đủ. Số quảng cáo đã có của ngày 24/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +51%, số đơn +64%, ARPU −8%.
- **Chi quảng cáo −79%:** TikTok −79%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −44% (2,8K so với 5,0K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 23/11 | **HeyChina** |
|---|---:|
| Doanh thu | 4,2M · 🟢 +51% |
| Số đơn | 9 · 🟢 +64% |
| ARPU | 🟢 −8% |
| Doanh thu tháng | 61,4M *(T11, tới 23/11)* |
| Target tháng | 104,5M |
| Đạt target tháng | 🔴 58,7% |
| Me/Re Ads tháng | 36,4% |
| Me/Re target tháng *(ME tổng)* | 37,9% |

Thay đổi so với TB 4 thứ 2 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 24/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 3 trước):

| Ngày 24/11 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 72,5K · −76% |
| Install từ quảng cáo | 13 · −77% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T11, tới 23/11 đạt 58,7% target tháng (61,4M / 104,5M) — chậm nhịp: kỳ vọng 76,7% tới 23/11 | 3 |
| 2 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −44% (2,8K so với 5,0K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 23/11 | TB 4 thứ 2 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 4,2M | 2,8M | +51% | 🟢 |
| · IAP | 766,4K | 833,3K | −8% |  |
| · Chuyển khoản | 3,4M | 2,1M | +60% |  |
| · Admob | 58,0K | 52,5K | +10% |  |
| Số đơn | 9 | 6 | +64% | 🟢 |
| ARPU | 467,6K | 508,3K | −8% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +1,4M**, trong đó do số đơn +1,8M · do ARPU −366,0K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 23/11 | TB 4 thứ 2 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 1,3M | 2,4M | −1,1M |
| ↓ | Germany | Android | 0 | 235,1K | −235,1K |
| ↓ | Khác | iOS | 1,0K | 2,3K | −1,3K |
| ↑ | Vietnam | Android | 1,9M | 197,3K | +1,7M |
| ↑ | United States | iOS | 571,1K | 1,5K | +569,5K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 67,5K | −79% | 24 | 2,8K | 5,0K | −44% | 🔵 |
| **Tổng** | **67,5K** | −79% | **24** | 2,8K | | | |

**Tín hiệu sớm — ngày 24/11** (so với TB 4 thứ 3 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 72,5K | −76% | 13 | 5,6K | 5,2K | +7% | 🟢 |
| **Tổng** | **72,5K** | −76% | **13** | 5,6K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 4,2M (+51%), số đơn 9 (+64%), ARPU 467,6K (−8%). Phân rã: số đơn +1,8M, ARPU −366,0K. Thị trường đổi nhiều nhất: Vietnam iOS −1,1M; Germany Android −235,1K; Khác iOS −1,3K; Vietnam Android +1,7M; United States iOS +569,5K.
- **Fact:** Chi quảng cáo 67,5K (−79%); TikTok 67,5K · CPI 2,8K (−44%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −44% (2,8K so với 5,0K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-25 09:32 (giờ máy).
