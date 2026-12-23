# Báo cáo ngày — HeyChina

**Thứ 7, 05/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 05/12**, so với **trung bình 4 thứ 7 trước** (28/11, 21/11, 14/11, 07/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 05/12 vì doanh thu ngày 06/12 chưa load đủ. Số quảng cáo đã có của ngày 06/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu +22%, số đơn +22%, ARPU +0%.
- **Chi quảng cáo −72%:** TikTok −72%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −41% (3,1K so với 5,3K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −43% (3,6K so với 6,3K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 05/12 | **HeyChina** |
|---|---:|
| Doanh thu | 3,4M · 🟢 +22% |
| Số đơn | 7 · 🟢 +22% |
| ARPU | 🟢 +0% |
| Doanh thu tháng | 16,5M *(T12, tới 05/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🟢 18,6% |
| Me/Re Ads tháng | 13,9% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 thứ 7 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 06/12** (doanh thu ngày này chưa load đủ; so với TB 4 chủ nhật trước):

| Ngày 06/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 71,5K · −71% |
| Install từ quảng cáo | 20 · −48% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −41% (3,1K so với 5,3K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |
| 2 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −43% (3,6K so với 6,3K) — kiểm chất lượng user trước khi tăng ngân sách *(tín hiệu sớm 06/12)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 05/12 | TB 4 thứ 7 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 3,4M | 2,8M | +22% | 🟢 |
| · IAP | 406,7K | 332,7K | +22% |  |
| · Chuyển khoản | 2,9M | 2,5M | +18% |  |
| · Admob | 73,4K | 52,5K | +40% |  |
| Số đơn | 7 | 6 | +22% | 🟢 |
| ARPU | 489,9K | 488,7K | +0% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu +618,9K**, trong đó do số đơn +610,9K · do ARPU +8,0K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 05/12 | TB 4 thứ 7 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | South Korea | Android | 0 | 295,1K | −295,1K |
| ↓ | Vietnam | Android | 493,1K | 582,9K | −89,8K |
| ↓ | Khác | iOS | 1,8K | 4,4K | −2,6K |
| ↑ | Vietnam | iOS | 2,9M | 1,9M | +1,0M |
| ↑ | United States | iOS | 3,3K | 1,4K | +1,8K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 69,0K | −72% | 22 | 3,1K | 5,3K | −41% | 🔵 |
| **Tổng** | **69,0K** | −72% | **22** | 3,1K | | | |

**Tín hiệu sớm — ngày 06/12** (so với TB 4 chủ nhật trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 71,5K | −71% | 20 | 3,6K | 6,3K | −43% | 🔵 |
| **Tổng** | **71,5K** | −71% | **20** | 3,6K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 3,4M (+22%), số đơn 7 (+22%), ARPU 489,9K (+0%). Phân rã: số đơn +610,9K, ARPU +8,0K. Thị trường đổi nhiều nhất: South Korea Android −295,1K; Vietnam Android −89,8K; Khác iOS −2,6K; Vietnam iOS +1,0M; United States iOS +1,8K.
- **Fact:** Chi quảng cáo 69,0K (−72%); TikTok 69,0K · CPI 3,1K (−41%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −41% (3,1K so với 5,3K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −43% (3,6K so với 6,3K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-07 09:32 (giờ máy).
