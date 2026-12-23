# Báo cáo ngày — Hanzii

**Thứ 4, 18/11/2026**

> ⚠️ Power BI chưa về đủ doanh thu ngày 20/11 (Hanzii) tới 15:00 — báo cáo này dùng ngày gần nhất đã đủ số.

> **Cách đọc**
> - Mọi chỉ số là của **ngày 18/11**, so với **trung bình 4 thứ 4 trước** (11/11, 04/11, 28/10, 21/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 18/11 vì doanh thu ngày 19/11 chưa load đủ. Số quảng cáo đã có của ngày 19/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −14%, số đơn −15%, ARPU +2%.
- **Cần xử lý:** CPI Meta +103% (11,4K so với 5,6K).

| Ngày 18/11 | **Hanzii** |
|---|---:|
| Doanh thu | 80,4M · 🟢 −14% |
| Số đơn | 174 · 🟢 −15% |
| ARPU | 🟢 +2% |
| Doanh thu tháng | 1.108,4M *(T11, tới 18/11)* |
| Target tháng | 2.443,6M |
| Đạt target tháng | 🔴 45,4% |
| Me/Re Ads tháng | 18,9% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 thứ 4 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 19/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 5 trước):

| Ngày 19/11 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 6,3M · −34% |
| Install từ quảng cáo | 834 · −51% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T11, tới 18/11 đạt 45,4% target tháng (1.108,4M / 2.443,6M) — chậm nhịp: kỳ vọng 60,0% tới 18/11 | 3 |
| 2 | 🔴 | Hanzii | CPI Meta +103% (11,4K so với 5,6K) *(tín hiệu sớm 19/11)* | 3 |
| 3 | 🟡 | Hanzii | CPI Meta +29% (7,3K so với 5,7K) | 3 |
| 4 | 🟡 | Hanzii | CPI TikTok 7 ngày tăng +94% so với 4 tuần trước (5,7K so với 2,9K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 19/11)* | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 18/11 | TB 4 thứ 4 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 80,4M | 93,4M | −14% | 🟢 |
| · IAP | 27,7M | 31,6M | −12% |  |
| · Chuyển khoản | 44,2M | 51,1M | −13% |  |
| · Admob | 8,5M | 10,7M | −21% |  |
| Số đơn | 174 | 206 | −15% | 🟢 |
| ARPU | 462,3K | 454,5K | +2% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −13,0M**, trong đó do số đơn −14,3M · do ARPU +1,4M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 18/11 | TB 4 thứ 4 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 45,9M | 55,1M | −9,3M |
| ↓ | Vietnam | Android | 10,2M | 12,9M | −2,7M |
| ↓ | Thailand | iOS | 5,2M | 6,2M | −1,1M |
| ↑ | Thailand | Android | 2,7M | 1,6M | +1,1M |
| ↑ | South Korea | iOS | 1,1M | 229,1K | +900,6K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 6,5M | +18% | 772 | 8,4K | 7,4K | +14% | 🟢 |
| Meta | 1,1M | −35% | 149 | 7,3K | 5,7K | +29% | 🟡 |
| TikTok | 191,2K | −90% | 51 | 3,7K | 3,3K | +14% | 🟢 |
| **Tổng** | **7,8M** | −15% | **972** | 8,0K | | | |

**Tín hiệu sớm — ngày 19/11** (so với TB 4 thứ 5 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,5M | −3% | 710 | 7,8K | 7,4K | +6% | 🟢 |
| Meta | 580,9K | −72% | 51 | 11,4K | 5,6K | +103% | 🔴 |
| TikTok | 209,5K | −89% | 73 | 2,9K | 3,3K | −14% | 🟢 |
| **Tổng** | **6,3M** | −34% | **834** | 7,6K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 80,4M (−14%), số đơn 174 (−15%), ARPU 462,3K (+2%). Phân rã: số đơn −14,3M, ARPU +1,4M. Thị trường đổi nhiều nhất: Vietnam iOS −9,3M; Vietnam Android −2,7M; Thailand iOS −1,1M; Thailand Android +1,1M; South Korea iOS +900,6K.
- **Fact:** Chi quảng cáo 7,8M (−15%); ASA 6,5M · CPI 8,4K (+14%), Meta 1,1M · CPI 7,3K (+29%), TikTok 191,2K · CPI 3,7K (+14%).
- **Gợi ý (luật máy, chưa kiểm action log):** Meta, TikTok cùng giảm chi ≥30% → giống điều chỉnh ngân sách chủ động hơn là mất delivery.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-22 15:00 (giờ máy).
