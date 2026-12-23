# Báo cáo ngày — HeyChina

**Thứ 5, 03/12/2026**

> ⚠️ Power BI chưa về đủ doanh thu ngày 04/12 (HeyChina) tới 15:03 — báo cáo này dùng ngày gần nhất đã đủ số.

> **Cách đọc**
> - Mọi chỉ số là của **ngày 03/12**, so với **trung bình 4 thứ 5 trước** (26/11, 19/11, 12/11, 05/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 03/12 vì doanh thu ngày 04/12 chưa load đủ. Số quảng cáo đã có của ngày 04/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −37%, số đơn −48%, ARPU +21%.
- **Chi quảng cáo −66%:** TikTok −66%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −46% (2,9K so với 5,3K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −50% (2,2K so với 4,4K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 03/12 | **HeyChina** |
|---|---:|
| Doanh thu | 1,6M · 🟡 −37% |
| Số đơn | 3 · 🟡 −48% |
| ARPU | 🟢 +21% |
| Doanh thu tháng | 6,2M *(T12, tới 03/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🔴 7,0% |
| Me/Re Ads tháng | 22,4% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 thứ 5 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 04/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 6 trước):

| Ngày 04/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 61,3K · −67% |
| Install từ quảng cáo | 28 · −33% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T12, tới 03/12 đạt 7,0% target tháng (6,2M / 88,9M) — chậm nhịp: kỳ vọng 9,7% tới 03/12 | 3 |
| 2 | 🟡 | HeyChina | Doanh thu −37% so với TB 4 thứ 5 trước | 3 |
| 3 | 🟡 | HeyChina | Số đơn −48% so với TB 4 thứ 5 trước | 3 |
| 4 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −46% (2,9K so với 5,3K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |
| 5 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −50% (2,2K so với 4,4K) — kiểm chất lượng user trước khi tăng ngân sách *(tín hiệu sớm 04/12)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 03/12 | TB 4 thứ 5 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 1,6M | 2,6M | −37% | 🟡 |
| · IAP | — | 1,1M | — |  |
| · Chuyển khoản | 1,6M | 1,5M | +9% |  |
| · Admob | 45,4K | 51,7K | −12% |  |
| Số đơn | 3 | 6 | −48% | 🟡 |
| ARPU | 549,4K | 454,7K | +21% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −966,4K**, trong đó do số đơn −1,3M · do ARPU +284,0K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 03/12 | TB 4 thứ 5 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | Android | 0 | 501,9K | −501,9K |
| ↓ | United States | iOS | 5,6K | 302,4K | −296,8K |
| ↓ | Khác | iOS | 2,2K | 133,4K | −131,2K |
| ↑ | Vietnam | iOS | 1,6M | 1,5M | +184,1K |
| ↑ | China | iOS | 696 | 274 | +421 |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 66,5K | −66% | 23 | 2,9K | 5,3K | −46% | 🔵 |
| **Tổng** | **66,5K** | −66% | **23** | 2,9K | | | |

**Tín hiệu sớm — ngày 04/12** (so với TB 4 thứ 6 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 61,3K | −67% | 28 | 2,2K | 4,4K | −50% | 🔵 |
| **Tổng** | **61,3K** | −67% | **28** | 2,2K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 1,6M (−37%), số đơn 3 (−48%), ARPU 549,4K (+21%). Phân rã: số đơn −1,3M, ARPU +284,0K. Thị trường đổi nhiều nhất: Vietnam Android −501,9K; United States iOS −296,8K; Khác iOS −131,2K; Vietnam iOS +184,1K; China iOS +421.
- **Fact:** Chi quảng cáo 66,5K (−66%); TikTok 66,5K · CPI 2,9K (−46%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −46% (2,9K so với 5,3K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −50% (2,2K so với 4,4K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-06 15:03 (giờ máy).
