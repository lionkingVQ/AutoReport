# Báo cáo ngày — HeyChina

**Chủ nhật, 13/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 13/12**, so với **trung bình 4 chủ nhật trước** (06/12, 29/11, 22/11, 15/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 13/12 vì doanh thu ngày 14/12 chưa load đủ. Số quảng cáo đã có của ngày 14/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −13%, số đơn −29%, ARPU +23%.
- **Chi quảng cáo −68%:** TikTok −68%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −48% (3,0K so với 5,7K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −44% (2,7K so với 4,9K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 13/12 | **HeyChina** |
|---|---:|
| Doanh thu | 1,8M · 🟢 −13% |
| Số đơn | 4 · 🟢 −29% |
| ARPU | 🟢 +23% |
| Doanh thu tháng | 36,5M *(T12, tới 13/12)* |
| Target tháng | 88,9M |
| Đạt target tháng | 🟡 41,1% |
| Me/Re Ads tháng | 16,1% |
| Me/Re target tháng *(ME tổng)* | 38,3% |

Thay đổi so với TB 4 chủ nhật trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 14/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 2 trước):

| Ngày 14/12 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 67,6K · −63% |
| Install từ quảng cáo | 25 · −34% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🟡 | HeyChina | Doanh thu T12, tới 13/12 đạt 41,1% target tháng (36,5M / 88,9M) — chậm nhịp: kỳ vọng 41,9% tới 13/12 | 3 |
| 2 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −48% (3,0K so với 5,7K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |
| 3 | 🔵 | HeyChina | CPI TikTok rẻ bất thường −44% (2,7K so với 4,9K) — kiểm chất lượng user trước khi tăng ngân sách *(tín hiệu sớm 14/12)* | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 13/12 | TB 4 chủ nhật trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 1,8M | 2,1M | −13% | 🟢 |
| · IAP | 831,3K | 583,8K | +42% |  |
| · Chuyển khoản | 957,6K | 3,2M | −70% |  |
| · Admob | 36,2K | 45,1K | −20% |  |
| Số đơn | 4 | 6 | −29% | 🟢 |
| ARPU | 456,3K | 369,6K | +23% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −269,6K**, trong đó do số đơn −616,1K · do ARPU +346,5K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 13/12 | TB 4 chủ nhật trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 990,8K | 1,7M | −661,3K |
| ↓ | South Korea | iOS | 187 | 135,1K | −134,9K |
| ↓ | South Korea | Android | 60 | 133,5K | −133,4K |
| ↑ | Vietnam | Android | 831,3K | 168,7K | +662,6K |
| ↑ | Thailand | iOS | 626 | 153 | +473 |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 59,0K | −68% | 20 | 3,0K | 5,7K | −48% | 🔵 |
| **Tổng** | **59,0K** | −68% | **20** | 3,0K | | | |

**Tín hiệu sớm — ngày 14/12** (so với TB 4 thứ 2 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 67,6K | −63% | 25 | 2,7K | 4,9K | −44% | 🔵 |
| **Tổng** | **67,6K** | −63% | **25** | 2,7K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 1,8M (−13%), số đơn 4 (−29%), ARPU 456,3K (+23%). Phân rã: số đơn −616,1K, ARPU +346,5K. Thị trường đổi nhiều nhất: Vietnam iOS −661,3K; South Korea iOS −134,9K; South Korea Android −133,4K; Vietnam Android +662,6K; Thailand iOS +473.
- **Fact:** Chi quảng cáo 59,0K (−68%); TikTok 59,0K · CPI 3,0K (−48%).
- **Cần kiểm:** CPI TikTok rẻ bất thường −48% (3,0K so với 5,7K) — kiểm chất lượng user trước khi tăng ngân sách; CPI TikTok rẻ bất thường −44% (2,7K so với 4,9K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-15 09:02 (giờ máy).
