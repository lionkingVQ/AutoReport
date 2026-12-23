# Báo cáo ngày — Hanzii

**Thứ 3, 17/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 17/11**, so với **trung bình 4 thứ 3 trước** (10/11, 03/11, 27/10, 20/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 17/11 vì doanh thu ngày 18/11 chưa load đủ. Số quảng cáo đã có của ngày 18/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −18%, số đơn −9%, ARPU −10%.
- **Cần xử lý:** CPI TikTok +89% (5,6K so với 3,0K).

| Ngày 17/11 | **Hanzii** |
|---|---:|
| Doanh thu | 75,9M · 🟢 −18% |
| Số đơn | 177 · 🟢 −9% |
| ARPU | 🟢 −10% |
| Doanh thu tháng | 1.028,0M *(T11, tới 17/11)* |
| Target tháng | 2.443,6M |
| Đạt target tháng | 🔴 42,1% |
| Me/Re Ads tháng | 19,1% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 thứ 3 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 18/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 4 trước):

| Ngày 18/11 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 7,8M · −15% |
| Install từ quảng cáo | 972 · −41% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T11, tới 17/11 đạt 42,1% target tháng (1.028,0M / 2.443,6M) — chậm nhịp: kỳ vọng 56,7% tới 17/11 | 3 |
| 2 | 🔴 | Hanzii | CPI TikTok +89% (5,6K so với 3,0K) | 3 |
| 3 | 🟡 | Hanzii | CPI Meta +29% (7,3K so với 5,7K) *(tín hiệu sớm 18/11)* | 3 |
| 4 | 🟡 | Hanzii | CPI TikTok 7 ngày tăng +98% so với 4 tuần trước (5,7K so với 2,9K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 18/11)* | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 17/11 | TB 4 thứ 3 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 75,9M | 92,3M | −18% | 🟢 |
| · IAP | 24,8M | 33,3M | −25% |  |
| · Chuyển khoản | 42,7M | 48,9M | −13% |  |
| · Admob | 8,3M | 10,1M | −18% |  |
| Số đơn | 177 | 194 | −9% | 🟢 |
| ARPU | 428,8K | 476,5K | −10% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −16,4M**, trong đó do số đơn −8,0M · do ARPU −8,4M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 17/11 | TB 4 thứ 3 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 42,2M | 52,7M | −10,6M |
| ↓ | Vietnam | Web | 3,1M | 8,3M | −5,2M |
| ↓ | Khác | Android | 56,8K | 1,2M | −1,1M |
| ↑ | Thailand | iOS | 7,5M | 4,8M | +2,7M |
| ↑ | Thailand | Android | 2,3M | 1,8M | +451,4K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 6,0M | +10% | 845 | 7,1K | 7,4K | −4% | 🟢 |
| Meta | 1,2M | −36% | 173 | 6,9K | 6,0K | +16% | 🟢 |
| TikTok | 552,8K | −74% | 98 | 5,6K | 3,0K | +89% | 🔴 |
| **Tổng** | **7,8M** | −18% | **1.116** | 7,0K | | | |

**Tín hiệu sớm — ngày 18/11** (so với TB 4 thứ 4 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 6,5M | +18% | 772 | 8,4K | 7,4K | +14% | 🟢 |
| Meta | 1,1M | −35% | 149 | 7,3K | 5,7K | +29% | 🟡 |
| TikTok | 191,2K | −90% | 51 | 3,7K | 3,3K | +14% | 🟢 |
| **Tổng** | **7,8M** | −15% | **972** | 8,0K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 75,9M (−18%), số đơn 177 (−9%), ARPU 428,8K (−10%). Phân rã: số đơn −8,0M, ARPU −8,4M. Thị trường đổi nhiều nhất: Vietnam iOS −10,6M; Vietnam Web −5,2M; Khác Android −1,1M; Thailand iOS +2,7M; Thailand Android +451,4K.
- **Fact:** Chi quảng cáo 7,8M (−18%); ASA 6,0M · CPI 7,1K (−4%), Meta 1,2M · CPI 6,9K (+16%), TikTok 552,8K · CPI 5,6K (+89%).
- **Gợi ý (luật máy, chưa kiểm action log):** Meta, TikTok cùng giảm chi ≥30% → giống điều chỉnh ngân sách chủ động hơn là mất delivery.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-19 09:30 (giờ máy).
