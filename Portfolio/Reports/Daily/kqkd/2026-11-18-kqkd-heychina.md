# Báo cáo ngày — HeyChina

**Thứ 4, 18/11/2026**

> ⚠️ Power BI chưa về đủ doanh thu ngày 20/11 (HeyChina) tới 15:02 — báo cáo này dùng ngày gần nhất đã đủ số.

> **Cách đọc**
> - Mọi chỉ số là của **ngày 18/11**, so với **trung bình 4 thứ 4 trước** (11/11, 04/11, 28/10, 21/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 18/11 vì doanh thu ngày 19/11 chưa load đủ. Số quảng cáo đã có của ngày 19/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +25%, số đơn +4%, ARPU +20%.
- **Chi quảng cáo −83%:** TikTok −83%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −43% (3,1K so với 5,4K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 18/11 | **HeyChina** |
|---|---:|
| Doanh thu | 3,5M · 🟢 +25% |
| Số đơn | 6 · 🟢 +4% |
| ARPU | 🟢 +20% |
| Doanh thu tháng | 52,6M *(T11, tới 18/11)* |
| Target tháng | 104,5M |
| Đạt target tháng | 🔴 50,3% |
| Me/Re Ads tháng | 37,7% |
| Me/Re target tháng *(ME tổng)* | 37,9% |

Thay đổi so với TB 4 thứ 4 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 19/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 5 trước):

| Ngày 19/11 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 67,6K · −80% |
| Install từ quảng cáo | 22 · −65% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T11, tới 18/11 đạt 50,3% target tháng (52,6M / 104,5M) — chậm nhịp: kỳ vọng 60,0% tới 18/11 | 3 |
| 2 | 🟡 | HeyChina | CPI TikTok 7 ngày tăng +21% so với 4 tuần trước (5,8K so với 4,7K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 19/11)* | 3 |
| 3 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −43% (3,1K so với 5,4K) — kiểm chất lượng user trước khi tăng ngân sách *(tín hiệu sớm 19/11)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 18/11 | TB 4 thứ 4 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 3,5M | 2,8M | +25% | 🟢 |
| · IAP | 983,3K | 455,4K | +116% |  |
| · Chuyển khoản | 2,5M | 2,4M | +3% |  |
| · Admob | 42,7K | 60,7K | −30% |  |
| Số đơn | 6 | 6 | +4% | 🟢 |
| ARPU | 581,9K | 485,1K | +20% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +702,1K**, trong đó do số đơn +121,3K · do ARPU +580,9K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 18/11 | TB 4 thứ 4 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | Android | 19 | 365,3K | −365,3K |
| ↓ | Khác | iOS | 2,9K | 224,2K | −221,3K |
| ↓ | Japan | iOS | 1,1K | 193,9K | −192,9K |
| ↑ | Khác | Android | 983,3K | 23 | +983,3K |
| ↑ | Taiwan | iOS | 398,4K | 880 | +397,5K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 58,5K | −83% | 15 | 3,9K | 5,1K | −24% | 🟢 |
| **Tổng** | **58,5K** | −83% | **15** | 3,9K | | | |

**Tín hiệu sớm — ngày 19/11** (so với TB 4 thứ 5 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 67,6K | −80% | 22 | 3,1K | 5,4K | −43% | 🔵 |
| **Tổng** | **67,6K** | −80% | **22** | 3,1K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 3,5M (+25%), số đơn 6 (+4%), ARPU 581,9K (+20%). Phân rã: số đơn +121,3K, ARPU +580,9K. Thị trường đổi nhiều nhất: Vietnam Android −365,3K; Khác iOS −221,3K; Japan iOS −192,9K; Khác Android +983,3K; Taiwan iOS +397,5K.
- **Fact:** Chi quảng cáo 58,5K (−83%); TikTok 58,5K · CPI 3,9K (−24%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −43% (3,1K so với 5,4K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-22 15:02 (giờ máy).
