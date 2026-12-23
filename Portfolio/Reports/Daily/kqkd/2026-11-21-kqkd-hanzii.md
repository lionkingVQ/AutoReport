# Báo cáo ngày — Hanzii

**Thứ 7, 21/11/2026**

> ⚠️ Power BI chưa về đủ doanh thu ngày 22/11 (Hanzii) tới 15:01 — báo cáo này dùng ngày gần nhất đã đủ số.

> **Cách đọc**
> - Mọi chỉ số là của **ngày 21/11**, so với **trung bình 4 thứ 7 trước** (14/11, 07/11, 31/10, 24/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 21/11 vì doanh thu ngày 22/11 chưa load đủ. Số quảng cáo đã có của ngày 22/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −25%, số đơn −35%, ARPU +16%.
- **Cần xử lý:** CPI Meta +336% (21,6K so với 5,0K); CPI Meta +82% (10,9K so với 6,0K).

| Ngày 21/11 | **Hanzii** |
|---|---:|
| Doanh thu | 32,5M · 🟢 −25% |
| Số đơn | 58 · 🟢 −35% |
| ARPU | 🟢 +16% |
| Doanh thu tháng | 1.207,5M *(T11, tới 21/11)* |
| Target tháng | 2.443,6M |
| Đạt target tháng | 🔴 49,4% |
| Me/Re Ads tháng | 19,9% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 thứ 7 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 22/11** (doanh thu ngày này chưa load đủ; so với TB 4 chủ nhật trước):

| Ngày 22/11 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 5,7M · −40% |
| Install từ quảng cáo | 757 · −53% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T11, tới 21/11 đạt 49,4% target tháng (1.207,5M / 2.443,6M) — chậm nhịp: kỳ vọng 70,0% tới 21/11 | 3 |
| 2 | 🔴 | Hanzii | CPI Meta +336% (21,6K so với 5,0K) | 3 |
| 3 | 🔴 | Hanzii | CPI Meta +82% (10,9K so với 6,0K) *(tín hiệu sớm 22/11)* | 3 |
| 4 | 🟡 | Hanzii | CPI Meta 7 ngày tăng +42% so với 4 tuần trước (8,2K so với 5,8K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 22/11)* | 3 |
| 5 | 🟡 | Hanzii | CPI TikTok 7 ngày tăng +51% so với 4 tuần trước (4,7K so với 3,1K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 22/11)* | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 21/11 | TB 4 thứ 7 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 32,5M | 43,5M | −25% | 🟢 |
| · IAP | 16,6M | 18,9M | −12% |  |
| · Chuyển khoản | 9,7M | 18,6M | −48% |  |
| · Admob | 6,3M | 6,1M | +3% |  |
| Số đơn | 58 | 90 | −35% | 🟢 |
| ARPU | 560,6K | 485,2K | +16% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −11,0M**, trong đó do số đơn −15,4M · do ARPU +4,4M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 21/11 | TB 4 thứ 7 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 19,7M | 26,9M | −7,1M |
| ↓ | Vietnam | Web | 2,0M | 3,0M | −1,0M |
| ↓ | Japan | iOS | 79,6K | 604,8K | −525,2K |
| ↑ | Thailand | Android | 569,0K | 340,9K | +228,1K |
| ↑ | Thailand | iOS | 3,0M | 2,7M | +215,1K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,6M | +13% | 634 | 8,8K | 7,9K | +11% | 🟢 |
| Meta | 216,5K | −81% | 10 | 21,6K | 5,0K | +336% | 🔴 |
| TikTok | 135,6K | −92% | 45 | 3,0K | 3,2K | −6% | 🟢 |
| **Tổng** | **5,9M** | −25% | **689** | 8,6K | | | |

**Tín hiệu sớm — ngày 22/11** (so với TB 4 chủ nhật trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,4M | −10% | 682 | 7,9K | 8,1K | −3% | 🟢 |
| Meta | 185,4K | −90% | 17 | 10,9K | 6,0K | +82% | 🔴 |
| TikTok | 143,2K | −92% | 58 | 2,5K | 3,1K | −21% | 🟢 |
| **Tổng** | **5,7M** | −40% | **757** | 7,5K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 32,5M (−25%), số đơn 58 (−35%), ARPU 560,6K (+16%). Phân rã: số đơn −15,4M, ARPU +4,4M. Thị trường đổi nhiều nhất: Vietnam iOS −7,1M; Vietnam Web −1,0M; Japan iOS −525,2K; Thailand Android +228,1K; Thailand iOS +215,1K.
- **Fact:** Chi quảng cáo 5,9M (−25%); ASA 5,6M · CPI 8,8K (+11%), Meta 216,5K · CPI 21,6K (+336%), TikTok 135,6K · CPI 3,0K (−6%).
- **Gợi ý (luật máy, chưa kiểm action log):** Meta, TikTok cùng giảm chi ≥30% → giống điều chỉnh ngân sách chủ động hơn là mất delivery.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-24 15:01 (giờ máy).
