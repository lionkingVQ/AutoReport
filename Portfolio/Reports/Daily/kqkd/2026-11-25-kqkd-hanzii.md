# Báo cáo ngày — Hanzii

**Thứ 4, 25/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 25/11**, so với **trung bình 4 thứ 4 trước** (18/11, 11/11, 04/11, 28/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 25/11 vì doanh thu ngày 26/11 chưa load đủ. Số quảng cáo đã có của ngày 26/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −46%, số đơn −42%, ARPU −7%.
- **Cần xử lý:** CPI Meta +398% (31,8K so với 6,4K); CPI Meta +70% (10,6K so với 6,2K).
- **Chi quảng cáo −32%:** ASA −4%, Meta −77%, TikTok −91%.
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −43% (2,1K so với 3,6K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 25/11 | **Hanzii** |
|---|---:|
| Doanh thu | 49,2M · 🟡 −46% |
| Số đơn | 116 · 🟢 −42% |
| ARPU | 🟢 −7% |
| Doanh thu tháng | 1.428,2M *(T11, tới 25/11)* |
| Target tháng | 2.443,6M |
| Đạt target tháng | 🔴 58,4% |
| Me/Re Ads tháng | 19,7% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 thứ 4 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 26/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 5 trước):

| Ngày 26/11 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 6,8M · −21% |
| Install từ quảng cáo | 807 · −40% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T11, tới 25/11 đạt 58,4% target tháng (1.428,2M / 2.443,6M) — chậm nhịp: kỳ vọng 83,3% tới 25/11 | 3 |
| 2 | 🔴 | Hanzii | CPI Meta +398% (31,8K so với 6,4K) | 3 |
| 3 | 🔴 | Hanzii | CPI Meta +70% (10,6K so với 6,2K) *(tín hiệu sớm 26/11)* | 3 |
| 4 | 🟡 | Hanzii | Doanh thu −46% so với TB 4 thứ 4 trước | 3 |
| 5 | 🟡 | Hanzii | CPI Meta 7 ngày tăng +127% so với 4 tuần trước (13,9K so với 6,1K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 26/11)* | 3 |
| 6 | 🔵 | Hanzii | CPI TikTok rẻ bất thường −43% (2,1K so với 3,6K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 25/11 | TB 4 thứ 4 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 49,2M | 90,9M | −46% | 🟡 |
| · IAP | 6,4M | 31,8M | −80% |  |
| · Chuyển khoản | 38,7M | 48,8M | −21% |  |
| · Admob | 4,2M | 10,4M | −60% |  |
| Số đơn | 116 | 199 | −42% | 🟢 |
| ARPU | 424,1K | 457,4K | −7% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −41,7M**, trong đó do số đơn −37,8M · do ARPU −3,9M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 25/11 | TB 4 thứ 4 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 27,1M | 53,2M | −26,1M |
| ↓ | Thailand | iOS | 45,5K | 6,1M | −6,0M |
| ↓ | Vietnam | Android | 8,9M | 12,8M | −3,9M |
| ↑ | Taiwan | Web | 515,4K | 0 | +515,4K |
| ↑ | Germany | Android | 404,6K | 2,0K | +402,5K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,3M | −4% | 704 | 7,6K | 7,8K | −3% | 🟢 |
| Meta | 350,3K | −77% | 11 | 31,8K | 6,4K | +398% | 🔴 |
| TikTok | 133,8K | −91% | 64 | 2,1K | 3,6K | −43% | 🔵 |
| **Tổng** | **5,8M** | −32% | **779** | 7,5K | | | |

**Tín hiệu sớm — ngày 26/11** (so với TB 4 thứ 5 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,6M | +0% | 663 | 8,4K | 7,5K | +11% | 🟢 |
| Meta | 1,1M | −36% | 102 | 10,6K | 6,2K | +70% | 🔴 |
| TikTok | 152,9K | −88% | 42 | 3,6K | 3,8K | −4% | 🟢 |
| **Tổng** | **6,8M** | −21% | **807** | 8,4K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 49,2M (−46%), số đơn 116 (−42%), ARPU 424,1K (−7%). Phân rã: số đơn −37,8M, ARPU −3,9M. Thị trường đổi nhiều nhất: Vietnam iOS −26,1M; Thailand iOS −6,0M; Vietnam Android −3,9M; Taiwan Web +515,4K; Germany Android +402,5K.
- **Fact:** Chi quảng cáo 5,8M (−32%); ASA 5,3M · CPI 7,6K (−3%), Meta 350,3K · CPI 31,8K (+398%), TikTok 133,8K · CPI 2,1K (−43%).
- **Gợi ý (luật máy, chưa kiểm action log):** Meta, TikTok cùng giảm chi ≥30% → giống điều chỉnh ngân sách chủ động hơn là mất delivery.
- **Cần kiểm:** CPI TikTok rẻ bất thường −43% (2,1K so với 3,6K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-27 09:00 (giờ máy).
