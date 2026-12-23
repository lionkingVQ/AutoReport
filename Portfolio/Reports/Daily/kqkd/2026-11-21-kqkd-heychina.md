# Báo cáo ngày — HeyChina

**Thứ 7, 21/11/2026**

> ⚠️ Power BI chưa về đủ doanh thu ngày 22/11 (HeyChina) tới 15:02 — báo cáo này dùng ngày gần nhất đã đủ số.

> **Cách đọc**
> - Mọi chỉ số là của **ngày 21/11**, so với **trung bình 4 thứ 7 trước** (14/11, 07/11, 31/10, 24/10). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 21/11 vì doanh thu ngày 22/11 chưa load đủ. Số quảng cáo đã có của ngày 22/11 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −34%, số đơn −33%, ARPU −1%.
- **Chi quảng cáo −78%:** TikTok −78%.

| Ngày 21/11 | **HeyChina** |
|---|---:|
| Doanh thu | 2,0M · 🟢 −34% |
| Số đơn | 4 · 🟢 −33% |
| ARPU | 🟢 −1% |
| Doanh thu tháng | 57,1M *(T11, tới 21/11)* |
| Target tháng | 104,5M |
| Đạt target tháng | 🔴 54,7% |
| Me/Re Ads tháng | 37,2% |
| Me/Re target tháng *(ME tổng)* | 37,9% |

Thay đổi so với TB 4 thứ 7 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 22/11** (doanh thu ngày này chưa load đủ; so với TB 4 chủ nhật trước):

| Ngày 22/11 | **HeyChina** |
|---|---:|
| Chi quảng cáo | 71,6K · −78% |
| Install từ quảng cáo | 14 · −74% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | HeyChina | Doanh thu T11, tới 21/11 đạt 54,7% target tháng (57,1M / 104,5M) — chậm nhịp: kỳ vọng 70,0% tới 21/11 | 3 |

## 3. HeyChina

### 3.1 Doanh thu

| Chỉ số | Ngày 21/11 | TB 4 thứ 7 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 2,0M | 3,0M | −34% | 🟢 |
| · IAP | −563,5K | 383,2K | −247% |  |
| · Chuyển khoản | 2,5M | 2,8M | −12% |  |
| · Admob | 52,9K | 57,0K | −7% |  |
| Số đơn | 4 | 6 | −33% | 🟢 |
| ARPU | 493,4K | 497,6K | −1% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −1,0M**, trong đó do số đơn −995,2K · do ARPU −16,7K.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 21/11 | TB 4 thứ 7 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 928,5K | 2,3M | −1,4M |
| ↓ | Taiwan | iOS | 549 | 1,3K | −775 |
| ↓ | Japan | iOS | 293 | 973 | −680 |
| ↑ | Vietnam | Android | 1,0M | 642,7K | +391,0K |
| ↑ | Khác | iOS | 5,4K | 1,4K | +4,0K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 72,8K | −78% | 13 | 5,6K | 4,7K | +20% | 🟢 |
| **Tổng** | **72,8K** | −78% | **13** | 5,6K | | | |

**Tín hiệu sớm — ngày 22/11** (so với TB 4 chủ nhật trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| TikTok | 71,6K | −78% | 14 | 5,1K | 6,1K | −16% | 🟢 |
| **Tổng** | **71,6K** | −78% | **14** | 5,1K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 2,0M (−34%), số đơn 4 (−33%), ARPU 493,4K (−1%). Phân rã: số đơn −995,2K, ARPU −16,7K. Thị trường đổi nhiều nhất: Vietnam iOS −1,4M; Taiwan iOS −775; Japan iOS −680; Vietnam Android +391,0K; Khác iOS +4,0K.
- **Fact:** Chi quảng cáo 72,8K (−78%); TikTok 72,8K · CPI 5,6K (+20%).

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-11-24 15:02 (giờ máy).
