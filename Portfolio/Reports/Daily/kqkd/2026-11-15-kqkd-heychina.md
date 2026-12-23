# Báo cáo ngày — HeyChina

**Chủ nhật, 15/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 15/11**, so với **trung bình 4 chủ nhật trước** (08/11, 01/11, 25/10, 18/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 15/11 vì doanh thu ngày 16/11 chưa load đủ. Số quảng cáo đã có của ngày 16/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +8%, số đơn +20%, ARPU −10%.
- **Cần xử lý:** CPI TikTok +53% (7,9K so với 5,2K); CPI TikTok +58% (7,0K so với 4,4K).

| Ngày 15/11 | **HeyChina** |
|---|---:|
| Doanh thu | 4,1M · 🟢 +8% |
| Số đơn | 9 · 🟢 +20% |
| ARPU | 🟢 −10% |
| Doanh thu tháng | 42,8M *(T11, tới 15/11)* |
| Target tháng | 104,5M |
| Đạt target tháng | 🔴 40,9% |
| Me/Re Ads tháng | 43,1% |
| Me/Re target tháng *(ME tổng)* | 37,9% |

Thay đổi so với TB 4 chủ nhật trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 16/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 2 trước):

| Ngày 16/11 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 508,5K · −44% |
| Install từ quảng cáo | 76 · −48% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T11, tới 15/11 đạt 40,9% target tháng (42,8M / 104,5M) — chậm nhịp: kỳ vọng 50,0% tới 15/11 | 3 |
| 2 | 🔴 | HeyChina | CPI TikTok +53% (7,9K so với 5,2K) | 3 |
| 3 | 🔴 | HeyChina | CPI TikTok +58% (7,0K so với 4,4K) *(tín hiệu sớm 16/11)* | 3 |
| 4 | 🟡 | HeyChina | CPI TikTok 7 ngày tăng +40% so với 4 tuần trước (6,3K so với 4,5K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 16/11)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 15/11 | TB 4 chủ nhật trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 4,1M | 3,8M | +8% | 🟢 |
| · IAP | 383,2K | 948,5K | −60% |  |
| · Chuyển khoản | 3,7M | 2,8M | +32% |  |
| · Admob | 43,6K | 57,1K | −24% |  |
| Số đơn | 9 | 8 | +20% | 🟢 |
| ARPU | 455,1K | 506,1K | −10% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +300,2K**, trong đó do số đơn +759,1K · do ARPU −458,9K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 15/11 | TB 4 chủ nhật trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Khác | iOS | 3,3K | 366,9K | −363,6K |
| ↓ | United States | iOS | 0 | 310,7K | −310,7K |
| ↓ | Vietnam | Android | 843,8K | 1,0M | −185,4K |
| ↑ | Vietnam | iOS | 3,2M | 1,8M | +1,5M |
| ↑ | Germany | iOS | 346 | 7 | +338 |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 474,7K | +16% | 54 | 8,8K | 8,7K | +1% | 🟢 |
| TikTok | 299,8K | −11% | 38 | 7,9K | 5,2K | +53% | 🔴 |
| **Tổng** | **774,4K** | +4% | **92** | 8,4K | | | |

**Tín hiệu sớm — ngày 16/11** (so với TB 4 thứ 2 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 300,4K | −11% | 43 | 7,0K | 4,4K | +58% | 🔴 |
| ASA | 208,1K | −64% | 33 | 6,3K | 8,2K | −23% | 🟢 |
| **Tổng** | **508,5K** | −44% | **76** | 6,7K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 4,1M (+8%), số đơn 9 (+20%), ARPU 455,1K (−10%). Phân rã: số đơn +759,1K, ARPU −458,9K. Thị trường đổi nhiều nhất: Khác iOS −363,6K; United States iOS −310,7K; Vietnam Android −185,4K; Vietnam iOS +1,5M; Germany iOS +338.
- **Fact:** Chi quảng cáo 774,4K (+4%); ASA 474,7K · CPI 8,8K (+1%), TikTok 299,8K · CPI 7,9K (+53%).

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-17 17:45 (giờ máy).
