---
date: 2026-07-31
source: data/raw/sensortower/sensortower-jlpt-crawl-2026-07-31.json
source_platform: Sensor Tower (Store + Usage + Ad Intelligence), account ngocnq1@eupgroup.net
window: 2023-01 → 2026-07 (usage/retention data đến 2026-06-30)
purpose: Crawl toàn bộ update history + performance metrics 23 app JLPT để phân tích tương quan "update → hiệu quả"
---

# JLPT Competitors — Update History × Performance (Sensor Tower)

Crawl 23 app JLPT (gộp theo Unified App ID) từ Sensor Tower. Danh sách app gốc: [[data/operational/research/japanese/competitors/2026-07-jlpt-danh-sach-app-doi-thu-unified-converted.md]]

**Khối lượng dữ liệu**: 922 điểm dữ liệu tháng • 8.314 update event (35 app×platform) • 1.854 event đủ điều kiện phân tích pre/post • 1.198 ad unit

---

## 1. Bảng tổng hợp per-app (2023-01 → 2026-07)

Revenue là USD (đã chia 100 từ cents). DAU/D1/D7/Time Spent/Session là trung bình các tháng có dữ liệu. ORG%/PAID% là tỷ lệ download organic/paid.

| # | App | Publisher | eUp | Revenue (USD) | Downloads | Avg DAU | D1 % | D7 % | Time Spent (min/day) | Session Duration (min/session) | Avg Sessions/Day | Organic % | Paid % | Update events | Ad units | Networks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 17 | Todaii: Learn Japanese N5-N1 | Ghi Nguyen | ✅ | 1.391.074 | 1.714.070 | 10.466 | 22,48 | 7,06 | 3,85 | 1,89 | 2,03 | 69,2 | 9,8 | 1.563 | 148 | Facebook, Instagram, Meta Audience Network, Youtube |
| 13 | Migii JLPT: JLPT test N5-N1 | Linh Nguyen | ✅ | 1.301.098 | 2.025.781 | 13.181 | 20,95 | 5,64 | 6,84 | 2,50 | 2,72 | 72,1 | 8,6 | 1.218 | 625 | Admob, Facebook, Instagram, Meta Audience Network, Youtube |
| 15 | MOJiTest | MOJiTekku | — | 960.384 | 605.528 | 7.009 | 26,50 | 10,69 | 2,47 | 1,15 | 2,15 | — | — | 698 | 0 | — |
| 12 | Mazii - Japanese Dictionary | Ghi Nguyen | ✅ | 702.131 | 3.317.733 | 81.679 | 23,61 | 10,98 | 7,96 | 1,63 | 4,76 | 70,9 | 12,5 | 1.608 | 424 | Admob, Facebook, Instagram, Meta Audience Network, Youtube |
| 19 | 烧饼日语 | Jiang Dai | — | 353.506 | 105.159 | — | — | — | — | — | — | — | — | 530 | 0 | — |
| 22 | 회독JLPT | Yongcal | — | 335.076 | 68.966 | — | — | — | — | — | — | — | — | 370 | 0 | — |
| 2 | JA Sensei: Learn Japanese JLPT | RaphaelW | — | 144.931 | 184.894 | 2.058 | 27,56 | 8,36 | 13,12 | 3,10 | 4,24 | 84,3 | 4,1 | 194 | 0 | — |
| 10 | JLPT 일본어 단어 공부, 일단공부 | JeongHean Kim | — | 98.658 | 308.260 | 3.731 | — | — | 6,03 | 2,06 | 2,92 | 79,7 | 11,5 | 742 | 0 | — |
| 18 | 學學日文 - 學習五十音和JLPT單字 | TinyLin | — | 24.730 | 96.035 | 2.960 | — | — | 6,94 | 2,67 | 2,60 | 85,1 | 5,6 | 146 | 0 | — |
| 21 | 한본냥의 일본어 세카이 | super_dane | — | 19.092 | 187.398 | 1.056 | — | — | 5,48 | 2,31 | 2,37 | 66,0 | 7,5 | 258 | 0 | — |
| 8 | JLPT Test N5 N4 N3 N2 N1 | Le Cao Hung | — | 18.858 | 119.307 | — | — | — | — | — | — | — | — | 93 | 0 | — |
| 4 | Japanese Study Kanji JLPT | Le Cao Hung | — | 17.467 | 51.398 | — | — | — | — | — | — | — | — | 105 | 1 | Admob |
| 3 | Japanese : Learn Kanji JLPT | Cao Hung Le | — | 13.426 | 33.149 | — | — | — | — | — | — | — | — | 98 | 0 | — |
| 5 | JLPT : Japanese Test Practice | Cao Hung Le | — | 11.912 | 20.060 | — | — | — | — | — | — | — | — | 96 | 0 | — |
| 14 | MOJi N1-N5 (JLPT) | MOJiTekku | — | 7.038 | 62.201 | — | — | — | — | — | — | — | — | 70 | 0 | — |
| 1 | Học Tiếng Nhật・Luyện Thi JLPT | SAKUMI | — | 2.850 | 29.783 | — | — | — | — | — | — | — | — | 30 | 0 | — |
| 7 | JLPT Test (N5-N1) | Quang An Truong | — | 1.973 | 9.618 | — | — | — | — | — | — | — | — | 157 | 0 | — |
| 6 | JLPT Test | Quang An Truong | — | 1.773 | 42.525 | — | — | — | — | — | — | — | — | 58 | 0 | — |
| 11 | JLPT: Practice N1-N4 | Minna Studio | — | 1.292 | 23.086 | — | — | — | — | — | — | — | — | 38 | 0 | — |
| 9 | JLPT Test with AI Sensei | Luu Dong | — | 294 | 182.498 | — | — | — | — | — | — | — | — | 65 | 0 | — |
| 16 | SinhalaSensei: JLPT & TOPIK | FONIX Software Solutions | — | 0 | 222.665 | — | — | — | — | — | — | — | — | 24 | 0 | — |
| 20 | 켜자마자 일본어 | Word Apps | — | 0 | 16.054 | 69 | 25,53 | 17,06 | 12,79 | 0,53 | 24,15 | 71,1 | 13,7 | 51 | 0 | — |
| 23 | 회독JLPT(AD) | Yongcal | — | 0 | 183.952 | 1.929 | — | — | 14,58 | 3,67 | 3,97 | 79,5 | 8,1 | 102 | 0 | — |

### Độ phủ dữ liệu
| Chỉ số | Số app có dữ liệu |
|---|---|
| Revenue / Downloads | 20 / 23 |
| DAU + Time Spent + Session | 10 / 23 |
| Retention D1/D7 | **6 / 23** |
| Download channel (organic/paid) | 9 / 23 |
| Ad creatives | 4 / 23 |

Sensor Tower chỉ estimate Usage Intelligence cho app đủ quy mô — 13 app nhỏ không có DAU/retention. Đây là giới hạn của nguồn, không phải lỗi crawl.

---

## 2. Update có dịch chuyển chỉ số nào? (1.854 event)

Tỷ lệ event làm chỉ số đổi ≥8% (so sánh trung bình 2 tháng trước vs 3 tháng sau).

| Chỉ số | n | % event dịch chuyển ≥8% | % event tăng ≥8% |
|---|---|---|---|
| Downloads (units) | 1.845 | **75,9%** | 40,4% |
| Revenue | 1.762 | **72,2%** | 46,3% |
| DAU | 1.442 | **60,2%** | 42,2% |
| Time Spent | 1.442 | 56,2% | 20,6% |
| Session Duration | 1.442 | 46,9% | 17,5% |
| Avg Sessions/Day | 1.442 | 38,3% | 18,0% |
| **Retention D1** | 1.172 | **11,7%** | 7,8% |
| **Retention D7** | 1.172 | **11,9%** | 6,1% |

> **Kết luận chính**: update dịch chuyển acquisition (DL) và monetization (Rev) trong ~3/4 trường hợp, nhưng **retention gần như bất động** — chỉ ~12% event làm D1/D7 đổi ≥8%. Retention là vấn đề cấu trúc sản phẩm, không sửa được bằng việc ship update.

---

## 3. Từng loại update → dịch chuyển chỉ số nào (median %Δ)

Win-rate = % event của loại đó làm ≥1 chỉ số tăng ≥8% mà không có chỉ số nào giảm ≥8%.

| Loại update | n | Win-rate | Δ Units | Δ Rev | Δ DAU | Δ D1 | Δ D7 | Δ TimeSpent | Δ SessDur | Δ Sess/Day |
|---|---|---|---|---|---|---|---|---|---|---|
| support_url | 19 | **63,2%** | +40,1 | +11,7 | +3,6 | — | — | +3,9 | +2,2 | −0,0 |
| name (đổi tên app) | 45 | **46,7%** | +8,3 | +11,6 | +8,6 | +0,8 | +0,0 | −1,6 | +1,1 | +0,1 |
| supported_device | 140 | 41,4% | −3,3 | +2,4 | +0,5 | +1,9 | +0,8 | −1,8 | −0,7 | +0,0 |
| description | 96 | 39,6% | +5,9 | +9,2 | +6,5 | +0,0 | −1,1 | −2,2 | −0,9 | +0,0 |
| country (mở/đóng thị trường) | 87 | 35,6% | −7,1 | +3,5 | +2,7 | +1,9 | +1,8 | −1,4 | +0,1 | −0,4 |
| minimum_os_version | 65 | 35,4% | +17,6 | +7,2 | +3,6 | +0,8 | +0,2 | −1,0 | −0,6 | −0,1 |
| feature_graphic | 15 | 33,3% | −1,7 | −7,7 | +6,5 | +0,9 | +0,0 | −5,6 | −5,5 | +6,4 |
| version (ship bản mới) | 975 | 32,1% | +1,6 | +6,4 | +3,7 | +0,8 | −0,6 | −3,3 | −1,9 | −0,1 |
| subtitle | 25 | 32,0% | +2,0 | +11,4 | +2,7 | +1,2 | −2,3 | −8,0 | +1,1 | −3,0 |
| file_size | 551 | 31,6% | +1,6 | +6,7 | +3,6 | +0,3 | −1,0 | −4,3 | −2,3 | −0,1 |
| screenshot | 156 | 30,8% | +1,6 | +1,9 | +3,0 | +1,2 | +0,0 | −5,0 | −5,1 | +0,1 |
| sdk_id | 189 | 30,7% | +1,6 | +6,3 | +2,7 | +0,4 | +0,0 | −3,9 | −2,0 | −0,1 |
| top_in_app_purchase | 537 | 26,6% | +0,4 | +5,2 | +3,0 | +0,8 | −0,0 | −5,6 | −2,6 | −0,2 |
| promo_text | 20 | 25,0% | +2,3 | +8,4 | +14,6 | +1,6 | −2,7 | −9,2 | −0,9 | −0,3 |
| short_description | 37 | 24,3% | −1,9 | +7,8 | +6,2 | +0,9 | −1,8 | −10,4 | −7,3 | −0,3 |
| icon | 76 | 22,4% | +3,8 | +6,4 | +8,4 | +1,3 | −0,6 | −13,8 | −11,3 | −0,2 |
| custom_product_pages | 679 | 19,4% | +3,1 | +6,9 | +5,3 | +0,2 | −1,2 | −8,0 | −4,5 | −0,3 |
| events | 98 | 10,2% | +1,0 | +6,5 | +7,7 | +0,8 | −1,1 | −7,8 | −8,2 | −0,4 |

**Quan sát**: cột Δ D1 và Δ D7 nằm trong khoảng ±2,7% ở **mọi** loại update — không có loại update nào dịch chuyển được retention. Trong khi đó đổi tên app (`name`) và sửa `description` là 2 đòn ASO có win-rate cao nhất trong nhóm đủ mẫu.

---

## 4. Ba phát hiện cạnh tranh đáng chú ý

### 4.1 Migii JLPT có retention thấp nhất trong nhóm so sánh được
| App | D1 | D7 |
|---|---|---|
| JA Sensei | 27,56% | 8,36% |
| MOJiTest | 26,50% | 10,69% |
| 켜자마자 일본어 | 25,53% | 17,06% |
| Mazii | 23,61% | 10,98% |
| Todaii | 22,48% | 7,06% |
| **Migii JLPT** | **20,95%** | **5,64%** |

Migii JLPT đứng #2 về revenue nhưng **cuối bảng cả D1 và D7**. D7 5,64% thấp hơn MOJiTest (10,69%) gần 2 lần.

### 4.2 MOJiTest monetize hiệu quả gấp 2,5 lần Migii — với 0 đồng paid UA
| App | Revenue | Downloads | Revenue/Download | Ad units |
|---|---|---|---|---|
| MOJiTest | 960.384 | 605.528 | **1,59** | **0** |
| Todaii | 1.391.074 | 1.714.070 | 0,81 | 148 |
| Migii JLPT | 1.301.098 | 2.025.781 | 0,64 | 625 |
| Mazii | 702.131 | 3.317.733 | 0,21 | 424 |

MOJiTest đạt $960K doanh thu với chỉ 605K download và **không chạy quảng cáo nào** — thuần organic + ASO.

### 4.3 Thị trường JLPT gần như không ai chạy paid UA, trừ eUp
Chỉ 4/23 app có ad creative. 3 trong số đó là app eUp (Migii 625, Mazii 424, Todaii 148). Đối thủ ngoài duy nhất có quảng cáo là #4 Japanese Study Kanji JLPT với **1** ad unit.

Toàn bộ network eUp dùng: Admob, Facebook, Instagram, Meta Audience Network, Youtube. **Không app nào trong thị trường này chạy TikTok Ads.**

---

## 5. Cảnh báo khi đọc số

- **Tương quan, không phải nhân quả**: pre/post window (2 tháng trước vs 3 tháng sau) bị nhiễu bởi seasonality (JLPT thi tháng 7 và tháng 12 — mùa cao điểm), và bởi paid UA chạy song song. Với 3 app eUp có paid UA, phần tăng DL/Rev quanh update rất có thể do campaign chứ không do update.
- **`custom_product_pages` (679 event) và `top_in_app_purchase` (537 event)** thường xuất hiện cùng lúc với đợt đẩy paid — liên đới, không phải nguyên nhân sạch.
- **Time Spent / Session Duration có median âm ở hầu hết loại update** — cần xem lại: có thể do app tăng trưởng nhanh kéo user mới (engagement thấp) vào làm loãng trung bình, không phải update làm giảm chất lượng.
- Retention chỉ có cho 6 app và tính blended trên 20 quốc gia; không tách theo từng nước.
- `revenue` gốc là **cents**, `time_spent`/`session_duration` gốc là **giây** — bảng trên đã convert.

---

## 6. Nguồn kỹ thuật

Toàn bộ endpoint, schema payload và gotcha đã ghi tại [[docs/sensortower-api-reference]]. File JSON gốc: [[data/raw/sensortower/sensortower-jlpt-crawl-2026-07-31.json]]
