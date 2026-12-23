# Báo cáo ngày — HeyChina

**Thứ 4, 09/12/2026**

> ⚠️ Power BI chưa về đủ doanh thu ngày 11/12 (HeyChina) tới 15:02 — báo cáo này dùng ngày gần nhất đã đủ số.

> **Cách đọc**
> - Mọi chỉ số là của **ngày 09/12**, so với **trung bình 4 thứ 4 trước** (02/12, 25/11, 18/11, 11/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 09/12 vì doanh thu ngày 10/12 chưa load đủ. Số quảng cáo đã có của ngày 10/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −11%, số đơn −16%, ARPU +5%.
- **Chi quảng cáo −47%:** TikTok −47%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −41% (2,8K so với 4,8K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 09/12 | **HeyChina** |
|---|---:|
| Doanh thu | 2,1M · 🟢 −11% |
| Số đơn | 4 · 🟢 −16% |
| ARPU | 🟢 +5% |
| Doanh thu tháng | 29,0M *(T12, tới 09/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🟢 32,6% |
| Me/Re Ads tháng | 14,0% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 thứ 4 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 10/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 5 trước):

| Ngày 10/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 300,1K · +137% |
| Install từ quảng cáo | 77 · +166% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −41% (2,8K so với 4,8K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 09/12 | TB 4 thứ 4 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 2,1M | 2,4M | −11% | 🟢 |
| · IAP | — | 691,7K | — |  |
| · Chuyển khoản | 2,1M | 2,0M | +4% |  |
| · Admob | 56,4K | 55,6K | +1% |  |
| Số đơn | 4 | 5 | −16% | 🟢 |
| ARPU | 530,9K | 504,2K | +5% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −271,4K**, trong đó do số đơn −378,2K · do ARPU +106,7K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 09/12 | TB 4 thứ 4 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Khác | iOS | 3,0K | 391,9K | −388,9K |
| ↓ | Vietnam | Android | 78 | 239,6K | −239,5K |
| ↓ | France | iOS | 0 | 162,0K | −162,0K |
| ↑ | Vietnam | iOS | 2,1M | 1,3M | +804,8K |
| ↑ | South Korea | Android | 211 | 25 | +186 |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 64,8K | −47% | 23 | 2,8K | 4,8K | −41% | 🔵 |
| **Tổng** | **64,8K** | −47% | **23** | 2,8K | | | |

**Tín hiệu sớm — ngày 10/12** (so với TB 4 thứ 5 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 300,1K | +137% | 77 | 3,9K | 4,4K | −11% | 🟢 |
| **Tổng** | **300,1K** | +137% | **77** | 3,9K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 2,1M (−11%), số đơn 4 (−16%), ARPU 530,9K (+5%). Phân rã: số đơn −378,2K, ARPU +106,7K. Thị trường đổi nhiều nhất: Khác iOS −388,9K; Vietnam Android −239,5K; France iOS −162,0K; Vietnam iOS +804,8K; South Korea Android +186.
- **Fact:** Chi quảng cáo 64,8K (−47%); TikTok 64,8K · CPI 2,8K (−41%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −41% (2,8K so với 4,8K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-13 15:02 (giờ máy).
