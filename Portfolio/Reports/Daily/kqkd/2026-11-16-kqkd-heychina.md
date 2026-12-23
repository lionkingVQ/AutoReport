# Báo cáo ngày — HeyChina

**Thứ 2, 16/11/2026**

> **Cách đọc**
> - Mọi chỉ số là của **ngày 16/11**, so với **trung bình 4 thứ 2 trước** (09/11, 02/11, 26/10, 19/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 16/11 vì doanh thu ngày 17/11 chưa load đủ. Số quảng cáo đã có của ngày 17/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −70%, số đơn −84%, ARPU +87%.
- **Cần xử lý:** Số đơn −84% so với TB 4 thứ 2 trước; CPI TikTok +58% (7,0K so với 4,4K).
- **Chi quảng cáo −44%:** ASA −64%, TikTok −11%.
- **Số liệu cần kiểm:** ARPU +87% so với TB 4 thứ 2 trước.

| Ngày 16/11 | **HeyChina** |
|---|---:|
| Doanh thu | 924,6K · 🟡 −70% |
| Số đơn | 1 · 🔴 −84% |
| ARPU | 🔵 +87% |
| Doanh thu tháng | 43,7M *(T11, tới 16/11)* |
| Target tháng | 104,5M |
| Đạt target tháng | 🔴 41,8% |
| Me/Re Ads tháng | 43,4% |
| Me/Re target tháng *(ME tổng)* | 37,9% |

Thay đổi so với TB 4 thứ 2 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 17/11** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 3 trước):

| Ngày 17/11 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 198,0K · −41% |
| Install từ quảng cáo | 43 · −37% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Số đơn −84% so với TB 4 thứ 2 trước | 3 |
| 2 | 🔴 | HeyChina | Doanh thu T11, tới 16/11 đạt 41,8% target tháng (43,7M / 104,5M) — chậm nhịp: kỳ vọng 53,3% tới 16/11 | 3 |
| 3 | 🔴 | HeyChina | CPI TikTok +58% (7,0K so với 4,4K) | 3 |
| 4 | 🟡 | HeyChina | Doanh thu −70% so với TB 4 thứ 2 trước | 3 |
| 5 | 🟡 | HeyChina | CPI TikTok 7 ngày tăng +42% so với 4 tuần trước (6,4K so với 4,5K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 17/11)* | 3 |
| 6 | 🔵 | HeyChina | ARPU +87% so với TB 4 thứ 2 trước | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 16/11 | TB 4 thứ 2 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 924,6K | 3,1M | −70% | 🟡 |
| · IAP | −169,2K | 908,3K | −119% |  |
| · Chuyển khoản | 1,1M | 2,6M | −59% |  |
| · Admob | 31,6K | 57,8K | −45% |  |
| Số đơn | 1 | 6 | −84% | 🔴 |
| ARPU | 924,6K | 494,1K | +87% | 🔵 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −2,2M**, trong đó do số đơn −2,6M · do ARPU +430,5K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 16/11 | TB 4 thứ 2 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 1,1M | 2,5M | −1,4M |
| ↓ | Vietnam | Android | −169,2K | 355,7K | −524,9K |
| ↓ | Germany | Android | 0 | 235,1K | −235,1K |
| ↑ | South Korea | iOS | 438 | 314 | +124 |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 300,4K | −11% | 43 | 7,0K | 4,4K | +58% | 🔴 |
| ASA | 208,1K | −64% | 33 | 6,3K | 8,2K | −23% | 🟢 |
| **Tổng** | **508,5K** | −44% | **76** | 6,7K | | | |

**Tín hiệu sớm — ngày 17/11** (so với TB 4 thứ 3 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 198,0K | −41% | 43 | 4,6K | 4,9K | −6% | 🟢 |
| **Tổng** | **198,0K** | −41% | **43** | 4,6K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 924,6K (−70%), số đơn 1 (−84%), ARPU 924,6K (+87%). Phân rã: số đơn −2,6M, ARPU +430,5K. Thị trường đổi nhiều nhất: Vietnam iOS −1,4M; Vietnam Android −524,9K; Germany Android −235,1K; South Korea iOS +124.
- **Fact:** Chi quảng cáo 508,5K (−44%); ASA 208,1K · CPI 6,3K (−23%), TikTok 300,4K · CPI 7,0K (+58%).
- **Gợi ý (luật máy, chưa kiểm action log):** ít đơn nhưng ARPU cao → doanh thu dựa vào vài đơn gói dài, dễ dao động.
- **Cần kiểm:** ARPU +87% so với TB 4 thứ 2 trước.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-18 09:02 (giờ máy).
