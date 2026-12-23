# Báo cáo ngày — Hanzii

**Thứ 7, 05/12/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 05/12**, so với **trung bình 4 thứ 7 trước** (28/11, 21/11, 14/11, 07/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 05/12 vì doanh thu ngày 06/12 chưa load đủ. Số quảng cáo đã có của ngày 06/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −28%, số đơn −36%, ARPU +12%.
- **Cần xử lý:** CPI Meta +123% (14,5K so với 6,5K); CPI TikTok +63% (5,2K so với 3,2K).

| Ngày 05/12 | **Hanzii** |
|---|---:|
| Doanh thu | 30,3M · 🟢 −28% |
| Số đơn | 54 · 🟢 −36% |
| ARPU | 🟢 +12% |
| Doanh thu tháng | 201,8M *(T12, tới 05/12)* |
| Target tháng | 2.157,9M |
| Đạt target tháng | 🔴 9,4% |
| Me/Re Ads tháng | 26,6% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 thứ 7 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 06/12** (doanh thu ngày này chưa load đủ; so với TB 4 chủ nhật trước):

| Ngày 06/12 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 5,8M · −31% |
| Install từ quảng cáo | 700 · −42% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T12, tới 05/12 đạt 9,4% target tháng (201,8M / 2.157,9M) — chậm nhịp: kỳ vọng 16,1% tới 05/12 | 3 |
| 2 | 🔴 | Hanzii | CPI Meta +123% (14,5K so với 6,5K) | 3 |
| 3 | 🔴 | Hanzii | CPI TikTok +63% (5,2K so với 3,2K) | 3 |
| 4 | 🟡 | Hanzii | CPI Meta +23% (9,1K so với 7,3K) *(tín hiệu sớm 06/12)* | 3 |
| 5 | 🟡 | Hanzii | CPI Meta 7 ngày tăng +28% so với 4 tuần trước (9,3K so với 7,3K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 06/12)* | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 05/12 | TB 4 thứ 7 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 30,3M | 42,4M | −28% | 🟢 |
| · IAP | 16,9M | 18,5M | −9% |  |
| · Chuyển khoản | 8,8M | 18,1M | −52% |  |
| · Admob | 4,7M | 5,8M | −19% |  |
| Số đơn | 54 | 85 | −36% | 🟢 |
| ARPU | 561,8K | 500,0K | +12% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −12,0M**, trong đó do số đơn −15,4M · do ARPU +3,3M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 05/12 | TB 4 thứ 7 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 20,1M | 27,3M | −7,2M |
| ↓ | Vietnam | Android | 4,0M | 6,4M | −2,3M |
| ↓ | Thailand | iOS | 1,0M | 2,1M | −1,1M |
| ↑ | Germany | iOS | 720,5K | 17,3K | +703,2K |
| ↑ | United States | iOS | 719,5K | 38,1K | +681,4K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 4,6M | −9% | 529 | 8,7K | 8,0K | +9% | 🟢 |
| TikTok | 195,9K | −79% | 38 | 5,2K | 3,2K | +63% | 🔴 |
| Meta | 188,7K | −82% | 13 | 14,5K | 6,5K | +123% | 🔴 |
| **Tổng** | **5,0M** | −29% | **580** | 8,6K | | | |

**Tín hiệu sớm — ngày 06/12** (so với TB 4 chủ nhật trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,3M | −7% | 610 | 8,6K | 8,1K | +7% | 🟢 |
| Meta | 244,5K | −86% | 27 | 9,1K | 7,3K | +23% | 🟡 |
| TikTok | 242,3K | −74% | 63 | 3,8K | 3,3K | +15% | 🟢 |
| **Tổng** | **5,8M** | −31% | **700** | 8,2K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 30,3M (−28%), số đơn 54 (−36%), ARPU 561,8K (+12%). Phân rã: số đơn −15,4M, ARPU +3,3M. Thị trường đổi nhiều nhất: Vietnam iOS −7,2M; Vietnam Android −2,3M; Thailand iOS −1,1M; Germany iOS +703,2K; United States iOS +681,4K.
- **Fact:** Chi quảng cáo 5,0M (−29%); ASA 4,6M · CPI 8,7K (+9%), Meta 188,7K · CPI 14,5K (+123%), TikTok 195,9K · CPI 5,2K (+63%).
- **Gợi ý (luật máy, chưa kiểm action log):** Meta, TikTok cùng giảm chi ≥30% → giống điều chỉnh ngân sách chủ động hơn là mất delivery.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-07 09:30 (giờ máy).
