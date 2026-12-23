# Báo cáo ngày — Hanzii

**Chủ nhật, 13/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 13/12**, so với **trung bình 4 chủ nhật trước** (06/12, 29/11, 22/11, 15/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 13/12 vì doanh thu ngày 14/12 chưa load đủ. Số quảng cáo đã có của ngày 14/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −43%, số đơn −50%, ARPU +15%.

| Ngày 13/12 | **Hanzii** |
|---|---:|
| Doanh thu | 29,1M · 🟢 −43% |
| Số đơn | 49 · 🟢 −50% |
| ARPU | 🟢 +15% |
| Doanh thu tháng | 569,7M *(T12, tới 13/12)* |
| Target tháng | 2.157,9M |
| Đạt target tháng | 🔴 26,4% |
| Me/Re Ads tháng | 23,9% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 chủ nhật trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 14/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 2 trước):

| Ngày 14/12 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 5,1M · −35% |
| Install từ quảng cáo | 696 · −32% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T12, tới 13/12 đạt 26,4% target tháng (569,7M / 2.157,9M) — chậm nhịp: kỳ vọng 41,9% tới 13/12 | 3 |
| 2 | 🟡 | Hanzii | CPI TikTok +40% (4,2K so với 3,0K) | 3 |
| 3 | 🟡 | Hanzii | CPI TikTok +22% (4,8K so với 4,0K) *(tín hiệu sớm 14/12)* | 3 |
| 4 | 🟡 | Hanzii | CPI Meta 7 ngày tăng +25% so với 4 tuần trước (10,4K so với 8,3K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 14/12)* | 3 |
| 5 | 🟡 | Hanzii | CPI TikTok 7 ngày tăng +35% so với 4 tuần trước (4,9K so với 3,6K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 14/12)* | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 13/12 | TB 4 chủ nhật trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 29,1M | 50,9M | −43% | 🟢 |
| · IAP | 12,3M | 20,6M | −40% |  |
| · Chuyển khoản | 8,7M | 23,1M | −62% |  |
| · Admob | 8,2M | 7,2M | +13% |  |
| Số đơn | 49 | 98 | −50% | 🟢 |
| ARPU | 594,2K | 518,3K | +15% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −21,8M**, trong đó do số đơn −25,5M · do ARPU +3,7M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 13/12 | TB 4 chủ nhật trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 15,9M | 30,3M | −14,3M |
| ↓ | Vietnam | Android | 4,4M | 9,7M | −5,2M |
| ↓ | Vietnam | Web | 871,2K | 3,0M | −2,1M |
| ↑ | Indonesia | Android | 1,2M | 45,8K | +1,1M |
| ↑ | South Korea | Android | 643,9K | 246,0K | +397,9K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,0M | −13% | 601 | 8,3K | 8,2K | +1% | 🟢 |
| Meta | 2,1M | +25% | 227 | 9,5K | 8,4K | +12% | 🟢 |
| TikTok | 253,2K | −58% | 61 | 4,2K | 3,0K | +40% | 🟡 |
| **Tổng** | **7,4M** | −8% | **889** | 8,3K | | | |

**Tín hiệu sớm — ngày 14/12** (so với TB 4 thứ 2 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 4,6M | −20% | 626 | 7,3K | 8,1K | −9% | 🟢 |
| TikTok | 232,4K | −64% | 48 | 4,8K | 4,0K | +22% | 🟡 |
| Meta | 225,6K | −84% | 22 | 10,3K | 9,3K | +10% | 🟢 |
| **Tổng** | **5,1M** | −35% | **696** | 7,3K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 29,1M (−43%), số đơn 49 (−50%), ARPU 594,2K (+15%). Phân rã: số đơn −25,5M, ARPU +3,7M. Thị trường đổi nhiều nhất: Vietnam iOS −14,3M; Vietnam Android −5,2M; Vietnam Web −2,1M; Indonesia Android +1,1M; South Korea Android +397,9K.
- **Fact:** Chi quảng cáo 7,4M (−8%); ASA 5,0M · CPI 8,3K (+1%), Meta 2,1M · CPI 9,5K (+12%), TikTok 253,2K · CPI 4,2K (+40%).

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-15 09:30 (giờ máy).
