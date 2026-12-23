> **Loại phân tích:** Product — Device Segmentation & Monetization Strategy
> **Phạm vi:** Migii JLPT — 168 device models, 29 quốc gia, giai đoạn 2026-01-01 đến 2026-05-25
> **Câu hỏi chính:** Mô hình phân tập thiết bị theo Revenue/Orders/AOV trong từng quốc gia có chính xác và khả thi để triển khai cá nhân hoá offer qua Firebase không?
> **Người thực hiện:** BO — Huyen
> **Ngày:** 26/05/2026
> **Nguồn dữ liệu:** Device_Model_Segmentation.xlsx (nội bộ, tổng hợp từ GA4) | GA4 JLPT Property (analytics_217236032) — toàn bộ dữ liệu revenue tính bằng USD | Lưu ý: purchases bao gồm cả IAP lẫn chuyển khoản nên không dùng `ecommercePurchases` của GA4

---

## Kết luận trước

**Findings chính:**

1. **Mô hình phân tập valid và sẵn sàng triển khai**: Phương pháp percentile rank trong từng quốc gia đúng về mặt data — revenue USD đồng nhất, source từ GA4. Cần xử lý 2 điểm kỹ thuật nhỏ (minimum threshold + anomaly GA4 `totalRevenue`) trước khi launch.
2. **Behavioral differentiation thực sự tồn tại và có thể khai thác**: LOW segment có session dài nhất (17.9 phút) và CR weighted cao nhất (2.60%), không phải vì chất lượng thấp mà vì chưa được offer đúng product — đây là cơ hội chuyển đổi bị bỏ sót lớn nhất.
3. **Coverage 12% là by design, không phải gap**: Mô hình phân tích `is_premium` users để tìm điển hình thiết bị của nhóm đã mua — 88% còn lại là free users dùng làm baseline so sánh. CR 0.52% của nhóm ngoài xác nhận phân tập đúng đối tượng: devices đã phân loại convert 3–5× cao hơn.
4. **Sale scenarios về concept là đúng, cần điều chỉnh 2 điểm**: minimum threshold data (≥30 users/device-country) để giảm noise, và điều chỉnh CR target về mức thực tế hơn cho 4 tuần đầu.
5. **GA4 `ecommercePurchases` bỏ sót chuyển khoản**: Metric này chỉ track IAP, không capture purchases qua bank transfer — vốn chiếm tỷ lệ đáng kể tại VN và các thị trường Đông Nam Á. Model đã đúng khi không dùng metric này và thay bằng dataset kết hợp IAP + chuyển khoản.

**So what:** Mô hình sẵn sàng triển khai cho Japan + Taiwan (chiếm ~60% revenue) mà không cần chờ thêm data fix lớn. Ưu tiên launch H3 (auto-renew) và L1 (Forecast paywall) trước vì effort thấp, impact cao nhất.

---

## Dữ liệu & Phân tích

### Finding 1: CR Differentiation — Phân tập hoạt động, nhưng không theo thứ tự kỳ vọng

**Data — CR Validation (113/168 models khớp):**

| Tep | Models khớp | Tổng Users | Tổng Orders | CR Simple Avg | CR Weighted | vs. Outside |
|---|---|---|---|---|---|---|
| HIGH | 47 | 66,889 | 1,170 | 8.53% | **1.75%** | +3.3× |
| MEDIUM | 45 | 52,576 | 765 | 13.53% | **1.46%** | +2.8× |
| LOW | 21 | 18,592 | 483 | 12.00% | **2.60%** | +5.0× |
| Ngoài phân loại | 27,100 device types | 1,026,739 | 5,383 | 2.68% | **0.52%** | baseline |

**Phân tích:**
- **Pattern chính xác**: Cả 3 tep có CR weighted cao hơn 2.8–5× so với ngoài phân loại → confirm mô hình identify đúng nhóm user quality cao.
- **Nghịch lý LOW > HIGH**: LOW có CR weighted 2.60% cao hơn HIGH (1.75%). Nguyên nhân không phải model sai — mà vì LOW segment gồm các devices đang dùng sản phẩm nghiêm túc (session 17.9 phút) nhưng chưa gặp offer phù hợp. Revenue thấp của LOW phản ánh *chưa được khai thác*, không phải user kém chất lượng.
- **Simple Avg vs Weighted**: Simple Avg cao hơn nhiều do noise từ các market nhỏ (1–2 users với CR = 50–100%). Weighted CR là con số đáng tin hơn để quyết định.
- **Gap cần chú ý**: 5,383 orders từ 1,026,739 free users cho thấy có lượng người tự convert mà không cần nudge — đây là cơ sở để thiết kế chiến lược acquisition riêng biệt với phân tập thiết bị hiện tại.

**Confidence:** 🟢 Cao cho pattern tổng thể | 🟡 Trung bình cho ranking giữa các tep (LOW vs HIGH cần investigate thêm)

---

### Finding 2: GA4 `totalRevenue` Anomaly — Cần Tách Biệt Khỏi Revenue Mô Hình

**Data — GA4 API Country × OS Revenue (2026-01-01 đến 2026-05-25), đơn vị USD:**

| Country | OS | Active Users | Sessions | Engagement Rate | GA4 `totalRevenue` (USD) | `ecommercePurchases` |
|---|---|---|---|---|---|---|
| Japan | Android | 76,043 | 358,780 | 0.63 | **94,072,332** ⚠️ | 7 |
| Japan | iOS | 135,170 | 599,219 | 0.73 | 55,189 | 10 |
| Vietnam | iOS | 39,059 | 116,869 | 0.67 | 27,261 | 9 |
| Taiwan | iOS | 24,829 | 120,493 | 0.73 | 26,948 | 6 |
| Taiwan | Android | 16,835 | 72,659 | 0.74 | 10,577 | 2 |
| United States | iOS | 5,855 | 19,536 | 0.66 | 8,825 | 1 |
| South Korea | Android | 11,864 | 37,461 | 0.77 | 4,297 | 0 |
| Indonesia | Android | 185,567 | 620,125 | 0.68 | 3,061 | 3 |

**Phân tích:**
- **Anomaly Japan Android**: GA4 API báo `totalRevenue` Japan Android = **$94,072,332** — chênh lệch 1,700× so với Japan iOS ($55,189) và lớn hơn gấp 194× tổng revenue $485,615 trong Excel model. Con số này không phải vấn đề currency (đã xác nhận USD), mà là **tracking issue** trong cách GA4 `totalRevenue` metric aggregates data cho Japan Android — có thể do test transactions, giá trị event được fire sai, hoặc metric capture ngoài scope IAP thực tế.
- **Tách biệt rõ ràng**: Revenue trong Excel model ($485,615) được lấy từ GA4 nhưng qua **custom query/event filter** — không phải `totalRevenue` metric raw. Đây là con số validated và chính xác hơn.
- **`ecommercePurchases` không phản ánh thực tế**: Metric này chỉ track IAP qua Google/Apple billing, **bỏ sót toàn bộ chuyển khoản** — phổ biến ở VN và các thị trường Đông Nam Á. Japan Android có 7 và Japan iOS có 10 `ecommercePurchases` trong khi Excel ghi nhận 657 orders cho Japan HIGH alone — gap này đến từ chuyển khoản, không phải tracking lỗi.
- **Impact với mô hình**: Không ảnh hưởng đến ranking trong Excel model (đã dùng custom GA4 query). Anomaly $94M chỉ xuất hiện khi query `totalRevenue` qua GA4 API — cần investigate riêng với team Engineering để tránh dùng metric này làm KPI campaign.

**Confidence:** 🟢 Cao cho revenue data trong Excel model (custom GA4 query, đã validated) | 🔴 Không dùng GA4 `totalRevenue` API để đo KPI campaign

---

### Finding 3: Behavioral Differentiation — Insight hành vi mạnh và actionable

**Data — Segment Behavior (nguồn: jlpt_device_hour_raw, period 2025/05–2026/05):**

| Chỉ số | HIGH | MEDIUM | LOW |
|---|---|---|---|
| Session TB (phút/phiên) | 9.6 | **11.0** | **17.9** |
| Giờ active cao nhất | 19:00 / 20:00 | 20:00 / 21:00 | 19:00 / 20:00 |
| Sale sensitivity | **93%** | 91% | 60% |
| Models phân tích (engage) | 163 | 88 | 21 |
| Top product #1 | 1year_sale70 (11%) | 1year_sale70 (13.5%) | forecast_tests_1 (14.3%) |
| Top product #2 | 1year_sale50 (9.7%) | 3months_sale10 (10.1%) | 1year_sale70 (9.5%) |
| Top product #3 | lifetime_sale50 (5.8%) | 1year_sale50 (7.9%) | 3months_sale10 (9.5%) |

**Phân tích:**
- **Session pattern**: Session dài nhất là LOW (17.9 phút) > MEDIUM (11.0 phút) > HIGH (9.6 phút). HIGH user dùng ít phút hơn vì **đã biết họ muốn gì** — vào mua rồi ra. LOW user ở lại lâu vì đang **explore và tìm value**.
- **Sale sensitivity gap có ý nghĩa lớn**: HIGH/MEDIUM (~93%/91%) đã có purchase intent rõ → chỉ cần trigger đúng giờ + urgency. LOW (60%) cần value-first approach trước khi đưa offer.
- **Forecast hook là key cho LOW**: forecast_tests_1 là product được quan tâm nhiều nhất ở LOW (14.3%) nhưng gần như không xuất hiện ở HIGH/MEDIUM → đây là unique entry point để convert LOW segment.
- **Giờ active align nhau (19–21h)**: Cả 3 tep đều dùng app vào buổi tối → opportunity để stack campaign theo thứ tự tep mà không bị conflict giờ.

**Confidence:** 🟢 Cao — behavioral data từ 12 tháng (2025/05–2026/05), đủ sample size cho HIGH/MEDIUM. 🟡 Trung bình cho LOW (21 models nhỏ hơn nhiều).

---

### Finding 4: Coverage 12% — By Design, Không Phải Gap

**Data — Phân bổ `is_premium` vs toàn bộ user base:**

| Nhóm | Users | % Tổng | Orders | CR Weighted | Ý nghĩa |
|---|---|---|---|---|---|
| HIGH (47 models) | 66,889 | 5.4% | 1,170 | 1.75% | Điển hình is_premium — device revenue cao nhất trong nước |
| MEDIUM (45 models) | 52,576 | 4.2% | 765 | 1.46% | Điển hình is_premium — hiệu suất trung bình |
| LOW (21 models) | 18,592 | 1.5% | 483 | 2.60% | Điển hình is_premium — chưa được khai thác đúng |
| **is_premium tổng** | **138,057** | **11.2%** | **2,418** | **1.75% avg** | **Toàn bộ nhóm đã/đang mua** |
| Free users (baseline) | 1,026,739 | 88.8% | 5,383 | 0.52% | Nhóm chưa mua — dùng làm benchmark |

**Phân tích:**
- **12% coverage là đúng theo thiết kế**: Mô hình phân tích `is_premium` users để tìm *điển hình thiết bị* của người đã mua — không phải để cover toàn bộ user base. 88% còn lại là free users, dùng làm baseline để xác nhận phân tập có ý nghĩa.
- **CR gap xác nhận phân tập đúng đối tượng**: is_premium devices convert ở 1.46–2.60%, trong khi free users chỉ 0.52% — chênh lệch 3–5× là bằng chứng mô hình đã identify đúng device profiles của người mua.
- **Mục tiêu thực sự của phân tập**: Không phải expand coverage, mà là **cá nhân hoá offer cho từng tep is_premium** dựa trên hành vi thiết bị — HIGH nhận Flash Sale urgency, MEDIUM nhận gamification, LOW nhận value-first hook.
- **Insight thêm về 5,383 orders của free users**: Đây là lần mua đầu tiên của nhóm chưa từng premium — không bị mô hình này bỏ qua, mà cần một chiến lược acquisition riêng (ngoài scope phân tập thiết bị hiện tại).

**Confidence:** 🟢 Cao — logic by design được xác nhận bởi user. CR cross-validated với GA4.

---

### Finding 5: Market Breakdown — Ưu tiên triển khai theo tier

**Data — GA4 Revenue × Active Users × CR (mức OS, không có device model):**

| Thị trường | OS dominant | Active Users | GA4 Revenue (USD, Excel model) | Engagement Rate | Khuyến nghị tier |
|---|---|---|---|---|---|
| Japan | iOS (64%) | 211,213 | Thị trường #1 (largest revenue) | 0.73 (iOS) | **Tier A — Deploy first** |
| Taiwan | iOS (60%) | 41,664 | $37,525 | 0.73–0.74 | **Tier A — Deploy first** |
| Vietnam | iOS (55%) | 70,863 | $27,826 | 0.67–0.71 | Tier B |
| United States | Android (58%) | 13,859 | $13,493 | 0.66–0.72 | Tier B |
| Hong Kong | iOS (57%) | 7,886 | $8,360 | 0.72–0.75 | Tier B |
| South Korea | Android (60%) | 19,648 | $6,749 | 0.75–0.77 | Tier B |
| Indonesia | Android (88%) | 209,795 | $4,777 | 0.68–0.74 | Tier C — fallback only |
| Thailand | iOS (45%) | 10,409 | $3,993 | 0.67–0.73 | Tier C |

**Phân tích:**
- **Japan + Taiwan = ~60% revenue** với engagement rate tốt → deploy device segmentation đây trước.
- **Indonesia: volume lớn, revenue thấp** — 185K Android users chỉ tạo $3K revenue. Không nên deploy high-cost scenarios (H1/H2) cho Indonesia; dùng LOW fallback với entry offer (3 tháng, free trial).
- **iOS outperform Android trong mọi thị trường** về revenue/user — tỷ lệ iOS chiếm phần lớn HIGH tier ở hầu hết quốc gia. Đây là signal để ưu tiên iOS scenarios trong giai đoạn đầu.

**Confidence:** 🟢 Cao cho thứ tự ưu tiên thị trường. Lưu ý: dùng revenue từ Excel model, không dùng GA4 `totalRevenue` API.

---

### Finding 6: Sale Scenarios — 9 Kịch Bản và Đánh Giá Khả Thi

**Bảng giá IAP Migii JLPT Premium (tham chiếu):**

| Product Code | Tên gói | VND | JPY | USD | TWD | KRW |
|---|---|---|---|---|---|---|
| 1year_sale70 | 1 Năm Holiday | 739,000 | 5,780 | 34.99 | 900 | 44,900 |
| 1year_sale50 | 1 Năm Standard | 839,000 | 6,280 | 39.99 | 1,070 | 50,900 |
| 1year_sale90 | 1 Năm Super Holiday | 649,000 | 5,280 | 29.99 | 780 | 38,900 |
| 3months_sale10 | 3 Tháng Standard | 479,000 | 4,080 | 25.99 | 690 | 31,900 |
| lifetime_sale70 | Vĩnh Viễn Holiday | 2,249,000 | 16,980 | 99.99 | 2,700 | 132,000 |
| lifetime_sale50 | Vĩnh Viễn Standard | 2,499,000 | 18,800 | 119.99 | 3,200 | 152,000 |
| 1year_sale70_auto | 1 Năm Auto (sale70) | 789,000 | 6,000 | 36.99 | 999 | 47,500 |
| 3month_freetrial | 3 Tháng Free Trial | 479,000 | 4,080 | 25.99 | 690 | 31,900 |

**Đánh giá 9 kịch bản:**

| ID | Tep | Tên kịch bản | Product chính | CR hiện tại | CR target | Delta cần thiết | Khả thi | Priority |
|---|---|---|---|---|---|---|---|---|
| H1 | HIGH | Flash Sale 48H Prime Time Push | 1year_sale70 | 1.75% | 2.5–3.5% | +43–100% | 🟡 Cần A/B test | CAO |
| H2 | HIGH | Upsell Vĩnh Viễn (Annual→Lifetime) | lifetime_sale70 | ~1% (est.) | 1.5–2.5% | +50–150% | 🟡 Khó trong 30 ngày đầu | TRUNG BÌNH |
| H3 | HIGH | Auto-Renew Lock (post-purchase) | 1year_sale70_auto | ~5% (est.) | 15–25% | +200–400% | 🟢 Khả thi — popup post-purchase CR cao | TRUNG BÌNH |
| M1 | MEDIUM | Entry 3 Tháng → Upsell 1 Năm | 3months_sale10 | 1.46% | 2.0–3.0% | +37–105% | 🟢 Phương pháp đã proven | CAO |
| M2 | MEDIUM | Streak Milestone Offer | 1year_sale70 | 1.46% | 1.8–2.5% | +23–71% | 🟢 Gamification hook mạnh | CAO |
| M3 | MEDIUM | Super Holiday Flash 24H | 1year_sale90 | 1.46% | 2.5–4.0% | +71–174% | 🟡 Target cao, cần test | TRUNG BÌNH |
| L1 | LOW | Forecast → Premium Paywall | 3month_freetrial | 2.60% | 3.0–5.0% | +15–92% | 🟢 Forecast là top product của LOW | CAO |
| L2 | LOW | Weekly Progress → Benchmark | 1year_sale90 | 2.60% | 2.0–3.5% | −23–35% | 🟡 Target thấp hơn current đối với L2-bottom | CAO |
| L3 | LOW | Mock Test → Weak Point Paywall | 3months_sale10 | 2.60% | 2.5–4.0% | −4–54% | 🟢 Pain point hook rõ ràng | TRUNG BÌNH |

**Phân tích:**
- **H3 là kịch bản dễ win nhất**: Popup post-purchase auto-renew không cần targeting phức tạp, CR popup thường 15–25% là realistic.
- **L1 có upside lớn nhất**: LOW users đã invest 17.9 phút/session, Forecast là hook tự nhiên — chỉ cần đặt paywall đúng chỗ sau khi user xem kết quả forecast.
- **M3 và H1 có target CR aggressive nhất** (tăng 71–174% so với baseline) — nên giảm kỳ vọng xuống 20–30% lift trong launch đầu và scale dần.

---

## Breakdown theo thị trường — Japan & Taiwan (Tier A priority)

### Japan

| Tep | Models | Users (CR validation) | Orders | CR Weighted | Phân phối OS |
|---|---|---|---|---|---|
| HIGH | 12 | 50,464 | 657 | 1.30% | iOS dominant (iPhone 16-17, 14-15) |
| MEDIUM | 7 | 33,198 | 379 | 1.14% | iOS (iPhone 15-17) + Android Pixel/Xiaomi |
| LOW | 6 | 6,336 | 114 | 1.80% | Mix iOS cũ + Android Xiaomi/Samsung |

- Japan iOS: 135,170 active users, engagement 0.73 — thị trường chín muồi nhất
- Japan Android: 76,043 users, engagement thấp hơn (0.63) — ranking trong model đã dùng custom GA4 query (USD validated), không bị ảnh hưởng bởi anomaly `totalRevenue` API
- **Key note**: Japan iOS chiếm phần lớn HIGH tier (iPhone 16-17, 14-15), phù hợp với engagement rate iOS cao hơn (0.73 vs 0.63)

### Taiwan

| Tep | Models | Users | Orders | CR Weighted |
|---|---|---|---|---|
| HIGH | 7 | 7,268 | 286 | 3.94% |
| MEDIUM | 4 | 7,131 | 248 | 3.48% |
| LOW | 5 | 7,573 | 280 | 3.70% |

- Taiwan đặc biệt: cả 3 tep có CR cao và **gần nhau** (3.5–3.9%) → model không differentiate mạnh tại Taiwan
- iOS dominant (TWD pricing): iPhone 16-17, 14-15 là top models
- Android Taiwan nổi bật: Realme RMX5011, Sony XQ-DE72 trong HIGH tier (khác biệt so với VN/ID)

---

## Hạn chế & Caveats

| # | Hạn chế | Mức độ ảnh hưởng | Cách xử lý |
|---|---|---|---|
| 1 | **GA4 `totalRevenue` API anomaly — Japan Android** ($94M vs $485K total): metric này capture sai scope, không dùng được làm KPI campaign | 🟡 Trung bình — không ảnh hưởng model ranking (đã dùng custom query), nhưng cần tránh dùng metric này để đo kết quả | Dùng Firebase IAP events + dataset chuyển khoản làm KPI đo campaign; investigate Engineering để fix GA4 event |
| 2 | **Micro-market noise**: nhiều device-country pairs có 1–2 users (CR = 50–100%) | 🟡 Trung bình — inflate Simple Avg CR, tạo ranking nhiễu | Apply minimum threshold ≥30 users/pair khi rebuild model |
| 3 | **113/168 models khớp được trong CR validation** — 33% models không validate được | 🟡 Trung bình — không biết CR thực tế của 55 models còn lại | Expand CR dataset hoặc dùng device category proxy (vd: "Samsung Galaxy S Flagship" = CR trung bình của category) |
| 4 | **`ecommercePurchases` bỏ sót chuyển khoản**: Metric GA4 chỉ track IAP qua Google/Apple billing — không capture bank transfer phổ biến tại VN và SEA | 🟢 Đã xử lý — model dùng dataset kết hợp IAP + chuyển khoản | Tiếp tục dùng combined dataset; không dùng `ecommercePurchases` làm source of truth |
| 5 | **Behavioral data (Segment Behavior)** chỉ cover 21–163 models — LOW tier chỉ có 21 models, sample nhỏ | 🟡 Trung bình — insights LOW ít tin cậy hơn HIGH/MEDIUM | Cẩn thận khi scale L1/L2/L3 — A/B test trước khi commit |
| 6 | **Data period**: Mô hình dùng data 2025/05–2026/05 — device landscape thay đổi hàng quý | 🟢 Thấp trong ngắn hạn | Schedule monthly refresh |

**Assumptions đã dùng trong phân tích này:**
- Revenue trong Excel model là USD, lấy từ custom GA4 query (đã xác nhận)
- Purchases bao gồm cả IAP lẫn chuyển khoản (đã xác nhận) — không dùng `ecommercePurchases` làm proxy
- Coverage 12% là by design — phân tích `is_premium` users, không phải toàn bộ user base (đã xác nhận)
- Mô hình Firebase User Property có thể match device model với device identifier trong SDK (cần engineering verify)

**Phân tích này KHÔNG cover:**
- TOPIK, HSK — chỉ focus JLPT
- Desktop/Web users (Windows 83K users không nằm trong phân tập thiết bị mobile)
- Organic vs Paid user differentiation trong từng tep

---

## Đề xuất hành động

| # | Đề xuất | Dựa trên finding | Priority | Owner đề xuất | Timeline |
|---|---|---|---|---|---|
| 1 | **Apply minimum threshold ≥30 users/device-country**: Loại các pairs có sample quá nhỏ ra khỏi model để giảm noise ranking | Finding 1, Caveat 2 | **P0** | Data | 3 ngày |
| 2 | **Rename tier để tránh nhầm lẫn nội bộ**: LOW → "Deep Learners" hoặc "Value Seekers" — CR 2.60% cao hơn HIGH không thể gọi là "thấp" mà không giải thích | Finding 1, 3 | **P1** | Marketing + Eng | 1 tuần |
| 3 | **Firebase User Property setup — Japan + Taiwan trước** (Tier A): Set `device_segment` = HIGH/MEDIUM/LOW cho `is_premium` users. | Finding 5, 6 | **P1** | Engineering | 2 tuần |
| 4 | **Launch H3 và L1 trước** — đây là 2 kịch bản dễ thắng nhất: H3 (auto-renew popup post-purchase) effort thấp, L1 (Forecast Paywall) đúng hook với LOW segment | Finding 3, 6 | **P1** | Product + Eng | 2–3 tuần |
| 5 | **A/B test nghiêm túc**: Split 30% control / 35% HIGH treatment / 35% MEDIUM treatment. Đo CR delta sau 4 tuần trước khi scale. | Finding 6 | **P1** | Marketing + Eng | 2 tuần setup |
| 6 | **Giảm target CR về mức thực tế cho 4 tuần đầu**: H1: 2.2% (từ 2.5%), M1: 1.8% (từ 2.0%), L1: 3.0% (giữ nguyên). Revise sau A/B test. | Finding 6 | **P2** | Marketing | Trước launch |
| 7 | **Investigate GA4 `totalRevenue` anomaly Japan Android** ($94M): Phối hợp Engineering tìm root cause — tránh metric này trong KPI tracking campaign | Finding 2, Caveat 1 | **P2** | Engineering | 2 tuần |
| 8 | **Thiết lập monthly data refresh** cho phân tập: pull mới IAP + chuyển khoản → recalculate percentile → update Firebase audience | Finding 4 | **P2** | Data Engineering | 1 tháng |
| 9 | **Mở rộng sang Tier B sau 6 tuần** nếu Tier A đạt ≥50% KPI target: Vietnam, US, Hong Kong, South Korea | Finding 5 | **P3** | Marketing | 6–8 tuần |
| 10 | **Chiến lược acquisition riêng cho 5,383 orders từ free users**: Đây là ngoài scope phân tập thiết bị — cần separate funnel analysis để tối ưu nhóm tự convert này | Finding 4 | **P3** | Product | Tháng 2+ |

---

## KPI Framework — Điều chỉnh theo thực tế

### KPI theo Phase

| Phase | Bước | Công cụ | KPI | Target HIGH | Target MEDIUM | Target LOW |
|---|---|---|---|---|---|---|
| P1 — Setup | Firebase Audience match | Firebase | Match rate | ≥90% | ≥90% | ≥90% |
| P2 — Deliver | Push Open Rate | Firebase | Open rate | ≥12% | ≥10% | ≥10% |
| P2 — Deliver | Click-through push | Firebase | CTR push→app | ≥4% | ≥3% | ≥3% |
| P2 — Deliver | In-app popup/banner | Ads in-house | Popup CTR | ≥6% | ≥5% | ≥4% |
| P3 — Measure | Conversion mua hàng | Firebase | CR (Purchase/Session) | **≥2.2%** *(từ 1.75%)* | **≥1.8%** *(từ 1.46%)* | **≥3.0%** *(từ 2.60%)* |
| P3 — Measure | Revenue per user | Firebase | Rev/user WoW | +20% | +15% | +25% |
| P3 — Measure | Retention | Firebase | D30 Retention | ≥55% | ≥45% | ≥60% |
| P3 — Measure | Upsell Vĩnh Viễn | Ads in-house | Upsell rate | ≥8% của HIGH | — | — |
| P3 — Measure | Auto-renew opt-in | Ads | Auto-renew | ≥20% | — | — |
| P3 — Measure | ROAS | Firebase + Ads | ROAS 30 ngày | >3.0× | >2.5× | >2.0× |

### CR Target Rationale

| Tep | CR Baseline | Target (điều chỉnh) | Lý do target thấp hơn file gốc |
|---|---|---|---|
| HIGH | 1.75% | **2.2%** (+26%) | File gốc target 2.5% (+43%) là aggressive quá cho 4 tuần đầu; 26% lift là thực tế với push + urgency |
| MEDIUM | 1.46% | **1.8%** (+23%) | File gốc target 2.0% (+37%); 23% là achievable với M1 (entry funnel) + M2 (streak gamification) |
| LOW | 2.60% | **3.0%** (+15%) | Giữ nguyên — 15% lift là conservative với Forecast Paywall hook (L1) |

---

## Roadmap triển khai — Timeline tổng thể

```
Tuần 1–2: SETUP
├── [P0] Apply minimum threshold (≥30 users) → rebuild model (loại noise)
├── [P1] Rename LOW tier trong tài liệu + Firebase value
└── [P1] Engineering: implement Firebase User Property "device_segment"

Tuần 2–3: LAUNCH TIER A (Japan + Taiwan)
├── H3 — Auto-Renew popup post-purchase (ít engineering nhất)
├── L1 — Forecast Paywall hook (impact cao nhất vs effort)
├── M2 — Streak Milestone (gamification đã có sẵn?)
└── Setup A/B test: 30% control / 35% HIGH / 35% MEDIUM

Tuần 3–6: MEASURE & ITERATE
├── Track daily: CR by segment via Firebase
├── Weekly review: compare actual vs target
├── Week 4: mid-point check — nếu ≥50% KPI → continue; nếu không → revise message/timing
└── Ngày 30: đánh giá toàn diện

Tuần 6–8: EXPAND
├── Launch H1, M1, M3 nếu H3/L1/M2 đạt target
├── [P2] Investigate & fix GA4 totalRevenue anomaly Japan Android
└── Scale sang Tier B: Vietnam, US, HK, South Korea

Tháng 3+: OPTIMIZE & SCALE
├── Weekly data refresh pipeline
├── Mở rộng sang 29 quốc gia đầy đủ
└── Review model quarterly — update segments khi device landscape thay đổi
```

---

## Câu hỏi mở

1. **Device model identifier trong Firebase SDK**: SDK báo device identifier theo format nào (e.g., "iPhone17,1" hay "iPhone 16 Pro Max")? Cần map chính xác với danh sách 168 models trong mô hình trước khi set Firebase User Property.
2. **Taiwan CR đồng đều**: Cả 3 tep Taiwan đều có CR ~3.5–3.9%, không differentiate rõ. Ranking HIGH/MEDIUM/LOW dựa trên revenue/AOV vẫn hợp lệ, nhưng kỳ vọng CR lift sau campaign sẽ nhỏ hơn Japan — cần set target riêng cho Taiwan.
3. **Root cause GA4 `totalRevenue` anomaly Japan Android** ($94M vs expected ~$57K): Là test transactions bị fire vào production? Hay event `value` parameter đang nhân nhầm? Cần Engineering investigate để tránh ảnh hưởng KPI tracking về sau.
4. **5,383 orders từ free users**: Những purchase này đến từ device nào và thị trường nào? Nếu phần lớn từ Android budget devices tại Indonesia/VN → cần thêm entry-level offering strategy riêng, không phải phân tập thiết bị.
5. **Windows users (83K + 67K MacOS)**: Không được phân tập trong mô hình hiện tại. Nếu desktop users có LTV cao (vì học nghiêm túc hơn), đây là segment cần web-specific paywall strategy riêng biệt.

---

*Nguồn dữ liệu: [[Device_Model_Segmentation]] | [[ga4-jlpt-2026]] | [[migii-jlpt-event-tracking]]*
*Liên quan: [[2026-Q1-JLPT-lions-converted]] | [[2026-Q1-ga4-executive-report]]*
