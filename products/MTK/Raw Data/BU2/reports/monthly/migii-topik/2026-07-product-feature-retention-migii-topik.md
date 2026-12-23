# Retention D1 · D3 · D7 theo tính năng — Migii TOPIK, T7/2026 so với T6/2026

**Ngày lập**: 06/08/2026
**Người lập**: Product (thangnd)
**Nguồn dữ liệu**: GA4 property `migiitopik` (309406280), account Vanntt 2
**Luồng tracking (GA4 Exploration)**:
- `Retention D1-D3-D7 tinh nang - T6 vs T7 2026` (daily cohort) — [mở exploration](https://analytics.google.com/analytics/web/#/analysis/a224722358p309406280/edit/tSjXHFEyRE6pNsoei0uW3g)
- `Retention tinh nang - T7 vs T6 2026` (weekly cohort) — [mở exploration](https://analytics.google.com/analytics/web/#/analysis/a224722358p309406280/edit/EvG207OHSKWgJrOf1-POAA)

**Dashboard**: https://claude.ai/code/artifact/56342333-c198-4a06-a578-dbe3460834a8
**Liên quan**: [[STRATEGY_4M_2026-2028]] (Trục 0 — Retention Infrastructure), [[product-roadmap-topik]]

---

## 1. Executive Summary

- **Nền app gần như không đổi**: D1 23,54% → 23,36% (−0,18pp), D3 16,07% → 15,73% (−0,35pp), D7 13,10% → 12,66% (−0,44pp). Mức trôi này nhỏ, nên mọi chênh lệch lớn hơn ở tính năng là tín hiệu riêng của tính năng đó, không phải do app.
- **Từ vựng là tính năng duy nhất tăng cả ba mốc**: D1 +0,45pp, D3 +0,63pp, D7 +0,35pp. So với nền app, chỉ số D7 của Từ vựng tăng từ 75% lên 81% — tính năng này đang "giữ người" tốt hơn cả phần còn lại của app.
- **Lộ trình tăng ở cả ba mốc** (D1 +0,13, D3 +0,74, D7 +0,20pp), mạnh nhất ở D3 — người dùng quay lại theo nhịp vài ngày, đúng bản chất của lộ trình học.
- **Đề thi và Luyện đọc là hai điểm hỏng**: Đề thi D7 5,41% → 4,03% (−1,38pp, tức **−25% tương đối**); Luyện đọc D7 4,02% → 2,69% (−1,33pp, **−33% tương đối**). Đây là hai mức giảm lớn nhất và không giải thích được bằng nền app.
- **Đấu trường từ vựng (ra mắt 15–16/07)** phủ được 5.622 lượt user-ngày trong nửa sau T7 nhưng D1 chỉ 7,70% (nền 23,36%), D7 còn 1,96% — thấp hơn mọi tính năng học lõi, chỉ ngang Video học. Tính năng tạo được tò mò nhưng chưa tạo habit.

---

## 2. Bảng chính — D1 / D3 / D7 theo tính năng

Retention = % user dùng tính năng X trong ngày, quay lại dùng **đúng tính năng X** sau 1 / 3 / 7 ngày.
`n` = tổng user-ngày trong cohort tháng (một người dùng tính năng 5 ngày được tính 5 lần).

| Tính năng | Event | n (T6 / T7) | D1 T6 | D1 T7 | Δ | D3 T6 | D3 T7 | Δ | D7 T6 | D7 T7 | Δ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Tổng app (baseline)** | any event | 136.957 / 132.264 | 23,54% | 23,36% | −0,18pp | 16,07% | 15,73% | −0,35pp | 13,10% | 12,66% | −0,44pp |
| Từ vựng | `theory_vocab_scr_view` | 50.663 / 49.649 | 20,18% | 20,63% | **+0,45pp** | 12,51% | 13,14% | **+0,63pp** | 9,86% | 10,21% | **+0,35pp** |
| Ngữ pháp | `theory_gram_scr_view` | 23.706 / 22.806 | 14,39% | 14,22% | −0,17pp | 9,24% | 8,34% | −0,90pp | 6,71% | 6,31% | −0,41pp |
| Đề thi | `exam_scr_view` | 26.083 / 24.464 | 12,18% | 10,81% | **−1,36pp** | 6,86% | 5,79% | **−1,07pp** | 5,41% | 4,03% | **−1,38pp** |
| Lộ trình | `home_tab_roadmap_click` | 23.004 / 22.396 | 9,47% | 9,60% | **+0,13pp** | 4,79% | 5,53% | **+0,74pp** | 3,60% | 3,80% | **+0,20pp** |
| Luyện nghe TOPIK I | `listen_topikI_scr_view` | 18.402 / 17.243 | 9,99% | 9,14% | −0,85pp | 5,53% | 4,67% | −0,85pp | 3,72% | 3,33% | −0,38pp |
| Luyện đọc TOPIK I | `read_topikI_scr_view` | 12.750 / 11.915 | 9,37% | 8,82% | −0,55pp | 5,49% | 4,29% | **−1,20pp** | 4,02% | 2,69% | **−1,33pp** |
| Đấu trường từ vựng | `arena_vocab_overview_scr_view` | — / 5.622 | — | 7,70% | mới T7 | — | 3,40% | mới T7 | — | 1,96% | mới T7 |
| Video học | `video_learn_list_src_view` | 12.573 / 11.755 | 6,01% | 5,67% | −0,35pp | 2,48% | 2,62% | +0,14pp | 1,80% | 1,93% | +0,13pp |

### Chỉ số nền (retention tính năng ÷ retention nền app cùng kỳ)

Tách phần biến động riêng của tính năng ra khỏi biến động chung của app. Tăng = tính năng khoẻ lên tương đối.

| Tính năng | D1 T6 → T7 | D3 T6 → T7 | D7 T6 → T7 |
|---|---|---|---|
| Từ vựng | 86% → **88%** | 78% → **84%** | 75% → **81%** |
| Ngữ pháp | 61% → 61% | 57% → 53% | 51% → 50% |
| Đề thi | 52% → **46%** | 43% → **37%** | 41% → **32%** |
| Lộ trình | 40% → **41%** | 30% → **35%** | 27% → **30%** |
| Luyện nghe TOPIK I | 42% → 39% | 34% → 30% | 28% → 26% |
| Luyện đọc TOPIK I | 40% → 38% | 34% → **27%** | 31% → **21%** |
| Đấu trường từ vựng | — → 33% | — → 22% | — → 15% |
| Video học | 26% → 24% | 15% → 17% | 14% → 15% |

**Đọc bảng này**: Đề thi và Luyện đọc tụt cả về tuyệt đối lẫn tương đối — hỏng thật. Ngữ pháp và Luyện nghe tụt nhẹ theo nền, không phải vấn đề riêng. Từ vựng và Lộ trình khoẻ lên ngược chiều nền.

---

## 3. Phương pháp đo

| Thành phần | Cấu hình |
|---|---|
| Technique | Cohort exploration (GA4) |
| Cohort inclusion | User có event của tính năng X trong ngày đó |
| Return criteria | User quay lại có **đúng event X** ở ngày D+1 / D+3 / D+7 |
| Cohort granularity | Daily |
| Metric | Active users |
| Date range | T6: 01–30/06/2026 · T7: 01–31/07/2026 |

**Cách tính tổng tháng**: cộng tử số và mẫu số qua toàn bộ cohort ngày trong tháng (weighted, không phải bình quân đơn các ngày).

**Giới hạn dữ liệu**:
- **D7 của T7 chỉ tính cohort 01–29/07** — hai ngày cuối tháng chưa đủ 7 ngày quan sát tại thời điểm đo (05/08). T6 dùng đủ 30 cohort.
- **Sampling khác nhau giữa hai tháng**: dải T6 báo "mostly complete data", dải T7 báo ~84,5% dữ liệu khả dụng. Sai số này ảnh hưởng số tuyệt đối nhiều hơn tỷ lệ, nhưng **chênh lệch dưới ~0,3pp nên coi là nhiễu** (Video học, Lộ trình D1, Ngữ pháp D1 nằm trong ngưỡng này).
- Mỗi tính năng đại diện bằng **1 event**, không phải toàn bộ event của module. Lộ trình phải dùng `home_tab_roadmap_click` vì chưa có event "usage" rõ ràng.
- `n` là user-ngày, không phải user duy nhất.
- Retention ở đây là **theo tính năng, trên toàn bộ user active** — khác định nghĩa D1/D30 toàn app theo user mới trong [[STRATEGY_4M_2026-2028]]. **Không so trực tiếp** với target D1 ≥ 22% / D30 Android ≥ 2,5% của Trục 0.

---

## 4. Đấu trường từ vựng — soi riêng

Tính năng ra mắt 15–16/07 (T6 = 0 user, trừ 61 user test tuần 14–20/06).

| Chỉ số | Giá trị T7 | Nền app T7 | Chỉ số nền |
|---|---|---|---|
| D1 | 7,70% | 23,36% | 33% |
| D3 | 3,40% | 15,73% | 22% |
| D7 | 1,96% | 12,66% | 15% |
| n | 5.622 user-ngày | | |

**Retention theo cohort tuần** (quay lại dùng lại Đấu trường sau 1 tuần):

| Cohort tuần | Size | W1 |
|---|---|---|
| 12–18/07 (tuần launch) | 1.124 | **18,9%** |
| 19–25/07 | 2.813 | 8,9% |
| 26/07–01/08 | 2.232 | 6,3% |

Đường rơi rất dốc: cohort tuần launch giữ 18,9% (được đẩy bởi banner + icon mới), hai cohort sau chỉ còn 8,9% và 6,3%. W2 tụt về 5,9% → 3,5%. Gần như lặp lại kết luận về Đấu trường TOPIK trong [[product-roadmap-topik]] ("1.000 người nhưng chưa chuyển đổi").

---

## 5. Đối chiếu bằng cohort tuần (kiểm tra chéo)

Luồng weekly cohort cho cùng một kết luận, chỉ khác đơn vị thời gian. Retention W1 (quay lại tuần kế tiếp), chỉ tính các tuần đã kết thúc:

| Tính năng | W1 T6 | W1 T7 | Δ | W2 T6 | W2 T7 | Δ |
|---|---|---|---|---|---|---|
| Tổng app | 27,3% | 26,4% | −0,86pp | 20,6% | 19,3% | −1,31pp |
| Từ vựng | 22,1% | 22,0% | −0,05pp | 15,4% | 14,7% | −0,70pp |
| Ngữ pháp | 17,6% | 17,0% | −0,61pp | 11,3% | 10,8% | −0,47pp |
| Đề thi | 14,8% | 13,2% | **−1,62pp** | 9,8% | 8,7% | −1,15pp |
| Luyện nghe TOPIK I | 10,8% | 10,0% | −0,81pp | 6,6% | 5,7% | −0,81pp |
| Luyện đọc TOPIK I | 11,2% | 9,6% | **−1,60pp** | 7,4% | 6,7% | −0,68pp |
| Lộ trình | 11,8% | 12,0% | +0,25pp | 7,3% | 7,5% | +0,19pp |
| Video học | 9,6% | 10,3% | +0,64pp | 5,8% | 5,7% | −0,06pp |

Hai luồng đồng thuận ở điểm quan trọng nhất: **Đề thi và Luyện đọc giảm mạnh nhất; Lộ trình là tính năng đi lên ổn định**.

---

## 6. Nhận định

**a) Vấn đề nằm ở tính năng cụ thể, không phải toàn app.** Nền app D1/D3/D7 gần như đứng yên (−0,18 / −0,35 / −0,44pp). Trong bối cảnh đó, Đề thi mất 25% D7 tương đối và Luyện đọc mất 33% là tín hiệu riêng, cần soi flow chứ không phải soi traffic. (Traffic có giảm — `first_open` −10,3% T7 so T6 — nhưng nếu đó là nguyên nhân duy nhất thì nền app sẽ giảm tương ứng, và nó không giảm.)

**b) Từ vựng là trục xoay retention của Migii TOPIK.** Cohort lớn nhất (49.649 user-ngày, gấp đôi tính năng thứ hai), retention cao nhất trong nhóm học (D1 20,63%, chỉ số nền 88%), và là tính năng duy nhất tăng cả D1/D3/D7. Đây là chỗ nên neo Daily Mission / Streak của Trục 0 thay vì rải đều mọi module.

**c) Lộ trình cải thiện đúng ở mốc D3.** +0,74pp ở D3 (chỉ số nền 30% → 35%) là mức tăng tương đối lớn nhất trong toàn bộ bảng. Nhịp quay lại 3 ngày phù hợp với thiết kế lộ trình học — ủng hộ hướng Trục 1 (Học + Luyện theo lộ trình) hơn là các tính năng game hoá rời rạc.

**d) Đề thi là rủi ro doanh thu.** Retention D1 10,81% — thấp nhất trong nhóm học lõi — và giảm mạnh nhất ở cả ba mốc. Đề thi vốn có bản chất "làm xong 1 đề rồi nghỉ", nhưng xu hướng giảm đồng thời ở D1/D3/D7 cộng cohort giảm −1,2% khiến module gắn với chuyển đổi Premium yếu đi.

**e) Luyện đọc rơi ở khúc đuôi.** D1 giảm nhẹ (−0,55pp) nhưng D3 −1,20pp và D7 −1,33pp: người dùng vẫn vào, nhưng không còn quay lại sau vài ngày. Dấu hiệu của nội dung/độ khó hơn là của discovery.

**f) Đấu trường từ vựng chưa đạt kỳ vọng habit-forming.** Reach tốt nhưng D7 1,96% — ngang tính năng thụ động nhất. Cần review cơ chế reward/nhắc lại trước khi thêm entry point.

---

## 7. Đề xuất hành động

| # | Việc | Lý do (data) | Ưu tiên |
|---|---|---|---|
| 1 | Soi flow Đề thi: điểm rơi sau khi hoàn thành 1 đề (gợi ý đề tiếp theo, chấm điểm + lộ trình sửa lỗi) | D7 −25% tương đối, D1 thấp nhất nhóm lõi, gắn doanh thu Premium | P0 |
| 2 | Soi Luyện đọc TOPIK I ở khúc D3–D7: độ khó bài, độ dài, có lý do quay lại hay không | D3 −1,20pp, D7 −1,33pp (−33% tương đối) trong khi D1 gần như giữ | P0 |
| 3 | Review Đấu trường từ vựng sau 1 tháng: đo lại D1/D7 khi hết hiệu ứng mới; nếu D1 vẫn < 10% thì rework reward/nhắc lại thay vì scale thêm entry point | D1 7,70%, D7 1,96%; W1 rơi 18,9% → 6,3% qua 3 cohort | P0 |
| 4 | Neo Daily Mission / Streak vào Từ vựng + Lộ trình | 2 tính năng duy nhất tăng cả D1/D3/D7; Từ vựng có cohort lớn nhất | P1 |
| 5 | Bổ sung event "usage" cho Lộ trình (hiện phải dùng `home_tab_roadmap_click`) | Giới hạn đo lường ở mục 3 | P1 |
| 6 | Chạy lại luồng sau 12/08/2026 để có D7 đủ cho toàn bộ cohort T7 | Cohort 30–31/07 chưa đủ 7 ngày tại thời điểm đo | P1 |
| 7 | Kiểm tra lý do GA4 sampling T7 xuống ~84,5% (cardinality event?) để các tháng sau so được chính xác hơn | Sai số phương pháp giữa hai kỳ | P2 |

---

## 8. Cách dùng hai luồng GA4 này về sau

Cả hai exploration đều có 9 tab, cùng cấu trúc:

| Tab | Nội dung | Cohort inclusion = Return criteria |
|---|---|---|
| 0 | Tổng app (baseline) | Any event |
| 1 | Từ vựng | `theory_vocab_scr_view` |
| 2 | Ngữ pháp | `theory_gram_scr_view` |
| 3 | Đề thi | `exam_scr_view` |
| 4 | Luyện nghe TOPIK I | `listen_topikI_scr_view` |
| 5 | Luyện đọc TOPIK I | `read_topikI_scr_view` |
| 6 | Lộ trình | `home_tab_roadmap_click` |
| 7 | Đấu trường từ vựng | `arena_vocab_overview_scr_view` |
| 8 | Video học | `video_learn_list_src_view` |

- **Luồng daily** (`Retention D1-D3-D7...`) dùng để lấy D1/D3/D7 theo tháng: đổi Date range sang tháng cần đo, đọc cột DAY 1 / DAY 3 / DAY 7 của từng dòng cohort ngày.
- **Luồng weekly** (`Retention tinh nang...`) dùng để xem hình dạng đường rơi theo tuần và so nhiều tháng liền kề trong một bảng.
- **Thêm tính năng mới**: Duplicate một tab bất kỳ, đổi Cohort inclusion + Return criteria sang event của tính năng đó.
- **Lưu ý**: Cohort granularity là thiết lập **của từng tab**, không dùng chung — đổi granularity phải làm trên từng tab. Date range thì dùng chung cho cả exploration.
- **Luôn kiểm tra kỳ cuối trong date range đã kết thúc chưa** — GA4 vẫn hiện số cho ngày/tuần đang chạy và làm retention trông tệ hơn thực tế.


---
## Related Documents
- [[reports/README.md]] — Reports folder index
- [[strategy/STRATEGY_4M_2026-2028.md]] — Chiến lược gốc