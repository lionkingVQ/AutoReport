# Báo cáo ngày — Hanzii

**Thứ 5, 03/12/2026**

> ⚠️ Power BI chưa về đủ doanh thu ngày 04/12 (Hanzii) tới 15:01 — báo cáo này dùng ngày gần nhất đã đủ số.

> **Cách đọc**
> - Mọi chỉ số là của **ngày 03/12**, so với **trung bình 4 thứ 5 trước** (26/11, 19/11, 12/11, 05/11). Ngày theo giờ UTC (khớp Power BI).
> - Ngưỡng cảnh báo riêng từng sản phẩm theo mức dao động ngày bình thường của chính nó (sản phẩm ít đơn có ngưỡng rộng hơn).
> - Cờ: 🔴 cần xử lý · 🟡 theo dõi · 🔵 tốt bất thường, cần kiểm · 🟢 bình thường · ⚪ chưa đủ dữ liệu.
> - Khung và ngưỡng: `config/chat_bot_kqkd.json`
> - Báo cáo ngày 03/12 vì doanh thu ngày 04/12 chưa load đủ. Số quảng cáo đã có của ngày 04/12 nằm ở các ô **"Tín hiệu sớm"**.

## 1. Tổng quan

- **Tình hình chung:** doanh thu −50%, số đơn −57%, ARPU +19%.
- **Cần xử lý:** CPI Meta +66% (11,4K so với 6,9K).
- **Số liệu cần kiểm:** CPI TikTok rẻ bất thường −30% (2,7K so với 4,0K) — kiểm chất lượng user trước khi tăng ngân sách.

| Ngày 03/12 | **Hanzii** |
|---|---:|
| Doanh thu | 21,7M · 🟡 −50% |
| Số đơn | 34 · 🟢 −57% |
| ARPU | 🟢 +19% |
| Doanh thu tháng | 118,7M *(T12, tới 03/12)* |
| Target tháng | 2.157,9M |
| Đạt target tháng | 🔴 5,5% |
| Me/Re Ads tháng | 27,8% |
| Me/Re target tháng *(ME tổng)* | 22,0% |

Thay đổi so với TB 4 thứ 5 trước. Đạt target tháng = doanh thu tháng tới ngày báo cáo ÷ target cả tháng. Cờ xét theo nhịp: 🔴 khi đạt dưới 90% mức kỳ vọng (target × số ngày đã qua ÷ số ngày của tháng), 🟡 dưới 100%.

**Tín hiệu sớm — ngày 04/12** (doanh thu ngày này chưa load đủ; so với TB 4 thứ 6 trước):

| Ngày 04/12 | **Hanzii** |
|---|---:|
| Chi quảng cáo | 5,8M · −19% |
| Install từ quảng cáo | 731 · −28% |

## 2. Cảnh báo

| # | Cờ | Sản phẩm | Vấn đề | Xem mục |
|---|:--:|---|---|:--:|
| 1 | 🔴 | Hanzii | Doanh thu T12, tới 03/12 đạt 5,5% target tháng (118,7M / 2.157,9M) — chậm nhịp: kỳ vọng 9,7% tới 03/12 | 3 |
| 2 | 🔴 | Hanzii | CPI Meta +66% (11,4K so với 6,9K) | 3 |
| 3 | 🟡 | Hanzii | Doanh thu −50% so với TB 4 thứ 5 trước | 3 |
| 4 | 🟡 | Hanzii | CPI Meta +26% (9,9K so với 7,8K) *(tín hiệu sớm 04/12)* | 3 |
| 5 | 🟡 | Hanzii | CPI Meta 7 ngày tăng +35% so với 4 tuần trước (9,6K so với 7,1K) — tăng dần, từng ngày chưa vượt ngưỡng *(tín hiệu sớm 04/12)* | 3 |
| 6 | 🔵 | Hanzii | CPI TikTok rẻ bất thường −30% (2,7K so với 4,0K) — kiểm chất lượng user trước khi tăng ngân sách | 3 |

## 3. Hanzii

### 3.1 Doanh thu

| Chỉ số | Ngày 03/12 | TB 4 thứ 5 trước | Thay đổi | Cờ |
|--------|------:|------:|------:|:--:|
| **Doanh thu** | 21,7M | 43,1M | −50% | 🟡 |
| · IAP | 2,8M | 14,6M | −81% |  |
| · Chuyển khoản | 14,6M | 19,4M | −25% |  |
| · Admob | 4,2M | 9,1M | −53% |  |
| Số đơn | 34 | 80 | −57% | 🟢 |
| ARPU | 637,8K | 538,2K | +19% | 🟢 |
| User mới | chưa load | — | — | ⚪ |

**Chênh lệch doanh thu −21,4M**, trong đó do số đơn −24,8M · do ARPU +3,4M.

### 3.2 Thị trường × nền tảng

| | Thị trường | Nền tảng | Ngày 03/12 | TB 4 thứ 5 trước | Chênh lệch |
|---|---|---|---:|---:|---:|
| ↓ | Vietnam | iOS | 11,2M | 22,6M | −11,4M |
| ↓ | Vietnam | Web | 1,3M | 4,2M | −2,9M |
| ↓ | Thailand | iOS | 39,6K | 2,4M | −2,4M |
| ↑ | Indonesia | Android | 2,0M | 303,7K | +1,7M |
| ↑ | United States | Web | 812,8K | 218,3K | +594,5K |

### 3.3 Quảng cáo

*Số từ file gộp paid ads (ASA, UAC, Meta, TikTok — chỉ campaign install), kéo trực tiếp qua API từng nền tảng. Kênh chưa có số tới ngày báo cáo không hiện.*

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,7M | +2% | 696 | 8,1K | 7,9K | +3% | 🟢 |
| TikTok | 178,6K | −78% | 65 | 2,7K | 4,0K | −30% | 🔵 |
| Meta | 171,2K | −88% | 15 | 11,4K | 6,9K | +66% | 🔴 |
| **Tổng** | **6,0M** | −23% | **776** | 7,7K | | | |

**Tín hiệu sớm — ngày 04/12** (so với TB 4 thứ 6 trước):

| Kênh | Chi | So với TB | Install | CPI | CPI TB | Thay đổi CPI | Cờ |
|------|----:|----:|----:|----:|----:|----:|:--:|
| ASA | 5,4M | +4% | 653 | 8,2K | 7,9K | +4% | 🟢 |
| TikTok | 226,1K | −70% | 58 | 3,9K | 3,7K | +6% | 🟢 |
| Meta | 198,0K | −84% | 20 | 9,9K | 7,8K | +26% | 🟡 |
| **Tổng** | **5,8M** | −19% | **731** | 7,9K | | | |

### 3.4 Sản phẩm

⚪ Chưa nối GA4 cho sản phẩm này (chưa khai dataset GA4/BigQuery) → chưa có User hoạt động, onboarding, paywall, người mua.

### 3.5 Nhận định

- **Fact:** Doanh thu 21,7M (−50%), số đơn 34 (−57%), ARPU 637,8K (+19%). Phân rã: số đơn −24,8M, ARPU +3,4M. Thị trường đổi nhiều nhất: Vietnam iOS −11,4M; Vietnam Web −2,9M; Thailand iOS −2,4M; Indonesia Android +1,7M; United States Web +594,5K.
- **Fact:** Chi quảng cáo 6,0M (−23%); ASA 5,7M · CPI 8,1K (+3%), Meta 171,2K · CPI 11,4K (+66%), TikTok 178,6K · CPI 2,7K (−30%).
- **Gợi ý (luật máy, chưa kiểm action log):** Meta, TikTok cùng giảm chi ≥30% → giống điều chỉnh ngân sách chủ động hơn là mất delivery.
- **Cần kiểm:** CPI TikTok rẻ bất thường −30% (2,7K so với 4,0K) — kiểm chất lượng user trước khi tăng ngân sách.

## 4. Ghi chú dữ liệu

- Doanh thu, số đơn, ARPU, user mới, ME Ads: Power BI (BusMetrics hạt ngày, mọi thị trường × nền tảng).
- Quảng cáo: file gộp paid ads của từng sản phẩm (ASA quy đổi VND), chỉ campaign install.
- Target tháng: `products/<MÃ>/product-info/kqkd-targets.json`.
- Nhận định do luật máy sinh từ số liệu; chưa đối chiếu action log/lịch khuyến mãi.
- Dựng lúc 2026-12-06 15:01 (giờ máy).
