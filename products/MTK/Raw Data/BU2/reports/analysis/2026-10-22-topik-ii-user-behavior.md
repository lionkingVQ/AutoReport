# Migii TOPIK — Đánh giá hành vi tệp user TOPIK II

**Kỳ phân tích**: 21/09 – 20/10/2026 (30 ngày, đã chốt, không gồm intraday)
**Nguồn**: BigQuery GA4 `migiitopik.analytics_309406280.events_*`
**Ngày tạo**: 22/10/2026
**Liên quan**: [[reports/analysis/2026-09-16-topik-feature-by-level.md]] · [[reports/analysis/2026-10-06-topik-feature-effectiveness-t1-t9.md]] · [[reports/analysis/2026-10-14-topik-de-du-doan-evaluation.md]] · [[strategy/STRATEGY_4M_2026-2028.md]]

---

## Tóm tắt

1. **TOPIK II chiếm 1/4 user nhưng mang về 1/2 số người mua.** Tệp này có 13.377 user hoạt động (25,5% MAU), bằng 37% tệp TOPIK I. Số người mua tương đương TOPIK I (262 so với 266). CR cao gấp 2,6 lần (1,96% so với 0,74%), và 22,9% user trong tệp đang là Premium (TOPIK I: 6,7%).
2. **Tệp TOPIK II đã đạt các ngưỡng Trục 0 trong chiến lược.** D1 user mới đạt 28,5% (target ≥ 22%), DAU/MAU ước tính 9,3% (target ≥ 9%), D7 10,4%. TOPIK I vẫn dưới ngưỡng: D1 19,0%, DAU/MAU 7,4%.
3. **Đây là tệp người Việt ở Hàn.** 56% user TOPIK II ở Hàn Quốc, trong đó 78% dùng máy tiếng Việt. Hàn Quốc đóng góp 61% người mua TOPIK II. Ở Hàn, TOPIK II chiếm 48% user, trong khi ở VN chỉ chiếm 15%.
4. **TOPIK II là một tệp riêng, không phải user TOPIK I lên cấp.** Trong user hoạt động cả hai giai đoạn (06/08–20/09 và kỳ này), chỉ 2,8% user TOPIK I chuyển sang TOPIK II. User mới vào app phần lớn chọn TOPIK I (chỉ 21,6% user TOPIK II là user mới; TOPIK I là 39,3%).
5. **Đọc là tính năng chính, còn Viết và Nói rơi nhiều trong phễu.** Đọc là tính năng luyện tập dùng nhiều nhất (20,3% bắt đầu làm bài) và cũng là paywall chặn nhiều user TOPIK II nhất. Viết: 2.396 user vào tab nhưng chỉ 300 user nộp bài (12,5%). Nói: 1.235 user vào tab, 104 user nộp bài (8,4%).
6. **Đề dự đoán, Lộ trình và Lý thuyết nâng cao gắn với tỷ lệ mua cao hơn, nhưng mức chênh nhỏ hơn số thô.** CR thô của các nhóm này khoảng 7%, gấp ~3 lần nhóm không dùng. Sau khi kiểm soát việc gặp paywall và số tính năng đã dùng, cả ba chỉ còn cao hơn khoảng **1,8–2,0 lần**, ngang nhau, nên không có tính năng nào "cao nhất". Đọc, Nghe và Viết lại thấp hơn kỳ vọng (~0,65 lần). Xem mục 6.2.

---

## 1. Định nghĩa và quy mô

- **Tệp TOPIK II** = user có level chủ đạo là 2 trong kỳ. Param `level` gắn vào mọi event và chính là track user đã chọn (1 TOPIK I / 2 TOPIK II / 3 EPS). Chỉ tính user hoạt động, tức có ít nhất 1 event ngoài các event thụ động (`first_open`, `EPS`, `notification_*`, `session_start`, `user_engagement`, `screen_view`…).
- Mức độ gắn với track rất cao: với user TOPIK II, trung bình 94% event mang level 2. Chỉ 2.978 user (22%) có phát sinh event ở cả hai level.

| Tệp | User hoạt động | % MAU | User mới (first_open trong kỳ) | % user mới | iOS |
|---|---|---|---|---|---|
| TOPIK I | 35.982 | 68,5% | 14.135 | 39,3% | 65,7% |
| **TOPIK II** | **13.377** | **25,5%** | **2.885** | **21,6%** | **77,1%** |
| EPS | 1.863 | 3,5% | 540 | 29,0% | 51,1% |
| Không rõ level | 1.289 | 2,5% | 310 | — | — |

**Xu hướng WAU** (đếm theo `home_scr_view`): WAU TOPIK II tăng từ 4.164 (W35) lên 4.784 (W42), tức +15%. Tỷ trọng trong WAU (I+II) tăng từ 31% lên 35%. Trong cùng giai đoạn, WAU TOPIK I đi ngang (~9.000).

---

## 2. Thị trường

| Quốc gia | User TOPIK I | User TOPIK II | % TOPIK II trong (I+II) | Người mua TOPIK II | CR TOPIK II | CR TOPIK I |
|---|---|---|---|---|---|---|
| **Hàn Quốc** | 8.044 | **7.482** | **48%** | **159** | 2,13% | 1,21% |
| Việt Nam | 20.185 | 3.697 | 15% | 64 | 1,73% | 0,56% |
| Đài Loan | 1.944 | 634 | 25% | 21 | 3,31% | 0,72% |
| Nhật | 536 | 153 | 22% | 1 | — | — |
| Indonesia | 534 | 143 | 21% | 5 | — | — |
| Khác | — | ~1.270 | — | ~12 | — | — |

- **5.824/7.482 user TOPIK II ở Hàn dùng máy tiếng Việt (78%).** Chân dung chính: người Việt đang sống, học hoặc làm việc ở Hàn và thi TOPIK II để lên visa, vào đại học hay đi làm. Kết quả này khớp với phát hiện ở báo cáo Đề dự đoán (~56% lượt bấm mua ở Hàn).
- Ở Việt Nam, tệp TOPIK II nhỏ (15%), nhưng CR vẫn gấp 3 lần TOPIK I.
- Đài Loan có CR TOPIK II cao nhất (3,3%), nhưng mẫu nhỏ (21 người mua).

---

## 3. Mức độ gắn bó

| Chỉ số | TOPIK I | TOPIK II | Hệ số |
|---|---|---|---|
| Số ngày hoạt động TB / 30 ngày | 2,22 | **2,80** | 1,3x |
| % user hoạt động ≥ 7 ngày | ~5% | **~9%** | ~1,8x |
| DAU/MAU ước tính (tổng ngày hoạt động / 30 / MAU) | 7,4% | **9,3%** | — |
| Thời gian engagement TB / user / 30 ngày | 15,1 phút | **40,0 phút** | 2,6x |
| Trung vị thời gian / user / 30 ngày | 0,9 phút | **2,2 phút** | 2,4x |

**Retention user mới** (first_open 21/09–13/10; tệp được xác định theo level trong ngày D0–D1):

| Tệp | User mới | D1 | D7 | Quay lại bất kỳ ngày nào D1–D7 |
|---|---|---|---|---|
| TOPIK I | 10.938 | 19,0% | 5,7% | 35,5% |
| **TOPIK II** | **2.007** | **28,5%** | **10,4%** | **47,1%** |
| EPS | 400 | 23,3% | 5,5% | 37,3% |

**Retention user cũ**: trong số user TOPIK II hoạt động ở giai đoạn 06/08–20/09, 46% vẫn hoạt động ở kỳ này. Với TOPIK I tỷ lệ này là 35%.

> Đối chiếu chiến lược (Trục 0): target là D1 ≥ 22% và DAU/MAU ≥ 9%. **Tệp TOPIK II đã đạt cả hai.** Phần kéo chỉ số chung của app xuống là TOPIK I, tệp có nhiều user mới và rời bỏ nhanh. Vì vậy cần theo dõi chỉ số Trục 0 riêng theo từng tệp, nếu không lượng user TOPIK I sẽ che mất tín hiệu tốt của TOPIK II.

---

## 4. Tính năng sử dụng

Mẫu số là toàn bộ user hoạt động trong tệp, gồm cả user chỉ mở app. Vì vậy số liệu này **không so trực tiếp được** với báo cáo 16/09 (báo cáo đó dùng mẫu số khác).

| Tính năng (event bắt đầu) | TOPIK I | TOPIK II | TII Free | TII Premium |
|---|---|---|---|---|
| Từ vựng (`theory_vocab_lesson_click`) | **28,0%** | **24,8%** | 20,4% | 39,6% |
| **Đọc – bắt đầu** | 11,5% | **20,3%** | 17,6% | 29,2% |
| Đọc – nộp bài | 6,3% | **14,2%** | 12,2% | 21,2% |
| **Viết – vào tab** | 0,4% | **16,7%** | 14,9% | 22,6% |
| Viết – bắt đầu làm bài | 0,1% | 8,3% | 6,8% | 13,2% |
| Viết AI – vào màn | 0,1% | 5,2% | 3,8% | 10,0% |
| Nghe – bắt đầu | 15,2% | 15,2% | 14,2% | 18,7% |
| Ngữ pháp | 12,2% | 14,4% | 11,5% | 24,1% |
| Thi thử online | 10,0% | 12,7% | 10,8% | 19,0% |
| Đấu trường từ vựng | 13,4% | 12,3% | 10,0% | 19,9% |
| Video | 12,1% | 11,4% | 8,8% | 20,0% |
| Đề Full – bắt đầu | 8,4% | 11,3% | 9,6% | 17,3% |
| Lý thuyết nâng cao | 6,9% | 10,7% | 7,5% | 21,3% |
| **Nói – vào tab** | 0,3% | **8,4%** | 7,7% | 10,8% |
| Lộ trình | 9,2% | 7,2% | 6,6% | 9,3% |
| PDF đề thi | 3,1% | 4,7% | 3,3% | 9,7% |
| Đề mini | 2,2% | 3,5% | 2,8% | 5,6% |
| Ôn tập FSRS | 2,6% | 2,5% | 1,2% | 6,6% |
| Đề khó / dự đoán | 1,2% | 2,2% | 1,3% | 5,4% |
| Widget từ vựng | 1,8% | 2,1% | 0,9% | 6,2% |

**Nhận định**
- **TOPIK II nghiêng về luyện đề, ít học lý thuyết nền hơn.** Đọc, Viết, đề Full và Lý thuyết nâng cao cao hơn rõ so với TOPIK I. Lộ trình, Từ vựng và Làm lại câu sai thì thấp hơn.
- **Đọc có tỷ lệ hoàn thành tốt.** 70% user bắt đầu bài Đọc có nộp bài (1.906/2.710), trong khi TOPIK I là 55%.
- **Từ vựng chọn level 1 nhiều hơn level 3–6.** Theo `theory_vocab_level_{n}_lesson_click`, số user TOPIK II bấm vào bài từ vựng là: level 1 = 1.598, level 2 = 881, level 3 = 1.279, level 4 = 739, level 5 = 365, level 6 = 341. Nhiều user TOPIK II vẫn còn hổng từ vựng nền, hoặc đang xem bài mặc định. Cần xem kỹ hơn trước khi kết luận.
- **Khoảng cách Free/Premium lớn nhất ở Lý thuyết nâng cao (×2,8), Ngữ pháp (×2,1), Video (×2,3) và FSRS (×5,5).** Đây là các nội dung Free bị khoá.

---

## 5. Phễu Viết và Nói, hai kỹ năng riêng của TOPIK II

Bảng dưới tính cho toàn app, nhưng gần như 100% user ở đây thuộc tệp TOPIK II.

| Bước | Viết – user | % so với vào tab | Nói – user | % so với vào tab |
|---|---|---|---|---|
| Vào tab (`home_pra_*_click`) | 2.396 | 100% | 1.235 | 100% |
| Xem hướng dẫn | 1.778 | 74% | 957 | 77% |
| Bắt đầu làm (`*_part_start_click`) | 1.148 | 48% | 381 | 31% |
| Màn làm bài (`*_start_doing_scr_view`) | 857 | 36% | 365 | 30% |
| **Nộp bài** (`*_part_submit_click`) | **300** | **12,5%** | **104** | **8,4%** |

Nhánh **Chấm Viết AI**: 727 user vào màn, 394 user bấm chấm (54%). 349 user gặp popup `dialog_pre_AI_scr_view` (paywall AI).

**Nhận định**
- **Hai điểm rơi lớn là từ hướng dẫn sang bắt đầu, và từ màn làm bài sang nộp bài.** Với Viết, 65% user đã vào màn làm bài nhưng không nộp. Bài viết TOPIK II (câu 51–54) dài, nên rất có thể user bỏ giữa chừng hoặc chỉ xem đề. Với Nói, 69% user dừng trước khi bắt đầu. Có thể do ngại ghi âm, do cần cấp quyền micro, hoặc do paywall `practice_speaking` (67 user gặp `unlock_scr_view`).
- Chấm Viết AI có tỷ lệ hoàn thành tốt (54%) so với Viết thường (nộp 26% trên số user bắt đầu). **AI chấm là động lực để user viết xong bài.**

---

## 6. Chuyển đổi Premium

### 6.1 Paywall user gặp (user TOPIK II)

| Paywall (event · source) | User TOPIK II | User TOPIK I |
|---|---|---|
| `premium_screen_view` (mọi nguồn) | 3.732 | 8.889 |
| `paywall_topik_view_scr` (paywall Luyện tập mới) | 2.143 | 4.866 |
| `dialog_pre_logic_scr_view` · theory_vocab | 1.042 | 3.816 |
| **`unlock_scr_view` · practice_reading** | **637** | 780 |
| `unlock_scr_view` · practice_listening | 399 | 1.058 |
| `dialog_pre_logic_scr_view` · theory_grammar | 309 | 676 |
| `unlock_scr_view` · full_test | 262 | 662 |
| `practice_unclock_click` | 272 | 369 |
| `unlock_scr_view` · practice_writing | 90 | 3 |
| `unlock_scr_view` · practice_speaking | 67 | 7 |

→ Đọc là paywall luyện tập lớn nhất của TOPIK II. Từ vựng vẫn là nguồn popup lớn nhất.

### 6.2 Tính năng nào gắn với việc mua (đã điều chỉnh bias)

**Cách tính**
- **Mẫu**: user TOPIK II chưa phải Premium trong kỳ. Loại những user có `user_premium='true'` mà không có `popup_after_premium` (đã Premium từ trước, hoặc mua qua luồng không ghi nhận được).
- **Người mua**: user có `popup_after_premium` trong kỳ (proxy, chỉ bắt được luồng mua in-app).
- **"Đã dùng tính năng"**: với người mua, chỉ tính event xảy ra **trước** lần `popup_after_premium` đầu tiên. Với người không mua, tính trong cả 30 ngày. Ví dụ, Lộ trình được đo bằng `roadmap_doing_scr_view`.
- **Vì sao không dùng CR thô**: CR thô (số người mua đã dùng tính năng / số user đã dùng tính năng) bị phóng đại, vì user dùng nhiều tính năng và đã gặp paywall thì mua nhiều hơn, bất kể tính năng nào. Ví dụ với Lộ trình: 74–96% user dùng Lộ trình đã gặp paywall, nhóm không dùng chỉ 30–53%; nhóm dùng cũng dùng nhiều tính năng khác hơn hẳn.
- **Cách điều chỉnh**:
  1. Chỉ xét user **đã gặp paywall** trước khi mua (`unlock_scr_view`, `dialog_pre_logic_scr_view`, `paywall_topik_view_scr`, `premium_screen_view`).
  2. Chia 4 tầng theo số tính năng đã dùng (0–1 / 2–3 / 4–5 / 6+).
  3. Trong từng tầng, tính số người mua kỳ vọng nếu nhóm dùng tính năng có CR bằng nhóm không dùng cùng tầng.
  4. **Hệ số** = người mua thực tế / người mua kỳ vọng. 1,0x nghĩa là không khác biệt so với user có cùng mức hoạt động. Khoảng tin cậy 95% xấp xỉ theo phân phối Poisson.

| Tính năng đã dùng (user đã gặp paywall) | User | Người mua | CR | Người mua kỳ vọng | **Hệ số** | KTC 95% | Đọc kết quả |
|---|---|---|---|---|---|---|---|
| Lộ trình | 594 | 51 | 8,6% | 25,9 | **1,97x** | 1,43–2,51 | Cao hơn rõ |
| Đề dự đoán / đề khó | 782 | 68 | 8,7% | 35,0 | **1,94x** | 1,48–2,41 | Cao hơn rõ |
| Lý thuyết nâng cao | 674 | 56 | 8,3% | 30,8 | **1,82x** | 1,34–2,29 | Cao hơn rõ |
| Video | 716 | 50 | 7,0% | 34,9 | 1,43x | 1,03–1,83 | Cao hơn nhẹ |
| Thi thử online | 891 | 51 | 5,7% | 38,0 | 1,34x | 0,97–1,71 | Chưa rõ |
| Ngữ pháp | 956 | 55 | 5,8% | 49,7 | 1,11x | 0,81–1,40 | Không khác biệt |
| Đấu trường | 792 | 45 | 5,7% | 40,7 | 1,10x | 0,78–1,43 | Không khác biệt |
| Từ vựng | 1.643 | 80 | 4,9% | 75,1 | 1,07x | 0,83–1,30 | Không khác biệt |
| Đề Full | 516 | 26 | 5,0% | 26,3 | 0,99x | 0,61–1,37 | Không khác biệt |
| Viết AI | 291 | 13 | 4,5% | 18,0 | 0,72x | 0,33–1,11 | Chưa rõ (mẫu nhỏ) |
| Viết | 510 | 21 | 4,1% | 31,5 | **0,67x** | 0,38–0,95 | Thấp hơn |
| Đọc | 1.330 | 51 | 3,8% | 77,7 | **0,66x** | 0,48–0,84 | Thấp hơn |
| Nghe | 1.064 | 41 | 3,9% | 64,8 | **0,63x** | 0,44–0,83 | Thấp hơn |
| Nói | 172 | 3 | 1,7% | 10,4 | 0,29x | 0–0,62 | Thấp hơn (mẫu rất nhỏ) |

**Nhận định**
- **Không có tính năng nào "cao nhất".** Lộ trình, Đề dự đoán và Lý thuyết nâng cao nằm cùng một nhóm (~1,8–2,0x), và khoảng tin cậy của ba tính năng chồng lên nhau. Điểm chung: cả ba đều phục vụ nhu cầu "đỗ kỳ tới, lên cấp", không phải luyện một kỹ năng riêng.
- **Bộ luyện kỹ năng (Đọc, Nghe, Viết) gắn với tỷ lệ mua thấp hơn kỳ vọng (~0,65x).** Có thể do phần miễn phí đã đủ dùng, hoặc paywall ở các tính năng này chưa thuyết phục. Đọc là paywall chặn nhiều user TOPIK II nhất (637 user/tháng), nên đây là điểm cần tối ưu.
- **Từ vựng, Ngữ pháp, Đấu trường, Đề Full**: không khác user có cùng mức hoạt động.
- **Bias còn lại**:
  - Đây là tương quan, không phải nhân quả: user sắp thi có thể tự tìm đến Lộ trình hay Đề dự đoán, nghĩa là ý định mua có từ trước.
  - Proxy `popup_after_premium` bỏ sót đơn mua ngoài luồng in-app.
  - Muốn kết luận tính năng **gây ra** chuyển đổi thì cần A/B test, ví dụ đưa Lộ trình theo mục tiêu vào onboarding của một nửa số user mới.

<details><summary>Tham khảo: CR thô (chưa điều chỉnh, không dùng để xếp hạng)</summary>

Mẫu: toàn bộ 10.213 user TOPIK II chưa Premium, gồm cả user chưa gặp paywall.

| Tính năng đã dùng | User | Người mua | CR thô TOPIK II | CR thô TOPIK I |
|---|---|---|---|---|
| Lộ trình | 714 | 52 | 7,28% | 2,37% |
| Lý thuyết nâng cao | 804 | 58 | 7,21% | 3,70% |
| Đề dự đoán / đề khó | 1.011 | 71 | 7,02% | 2,77% |
| Từng gặp paywall | 2.939 | 184 | 6,26% | 2,69% |
| Video | 939 | 55 | 5,86% | 2,13% |
| Ngữ pháp | 1.208 | 57 | 4,72% | 2,23% |
| Thi thử online | 1.126 | 52 | 4,62% | 2,55% |
| Đấu trường | 1.043 | 48 | 4,60% | 1,82% |
| Từ vựng | 2.135 | 85 | 3,98% | 1,49% |
| Viết AI | 387 | 14 | 3,62% | — |
| Đề Full | 1.000 | 32 | 3,20% | 1,70% |
| Viết | 703 | 22 | 3,13% | — |
| Nghe | 1.485 | 43 | 2,90% | 1,04% |
| Đọc | 1.837 | 53 | 2,89% | 1,36% |
| Nói | 227 | 3 | 1,32% | — |
| Toàn tệp (chưa Premium) | 10.213 | 262 | 2,57% | 0,91% |
| Không dùng tính năng nào ở trên | 4.451 | 52 | 1,17% | 0,34% |

</details>

---

## 7. Đối chiếu chiến lược

| Điểm chiến lược | Tệp TOPIK II thể hiện | Đánh giá |
|---|---|---|
| TOPIK = STAR, "Scale aggressively" | Tệp nhỏ (25% MAU) nhưng chiếm ~50% người mua, WAU +15% trong 7 tuần | ✅ Phù hợp. Scale nên ưu tiên tệp này |
| Trục 0: D1 ≥ 22%, DAU/MAU ≥ 9% | D1 28,5%, DAU/MAU ~9,3% | ✅ Đạt (TOPIK I chưa đạt) |
| Gate 1a (Q1/2027): rollout Học+Luyện sang TOPIK | User TOPIK II thiên về luyện đề và có nhu cầu Lộ trình, Lý thuyết nâng cao (mua nhiều hơn ~1,8–2,0x so với user cùng mức hoạt động) | ✅ Đề xuất pilot Học+Luyện TOPIK trên tệp TOPIK II trước |
| Korea Track · KR được 22% budget marketing | 56% tệp TOPIK II ở Hàn (chủ yếu người Việt), chiếm 61% người mua | ⚠️ Cần làm rõ: "đánh KR" là người Hàn bản địa hay người Việt ở Hàn. Data cho thấy giá trị đang nằm ở **người Việt tại Hàn** |
| Acquisition | Chỉ 21,6% user TOPIK II là user mới; rất ít user TOPIK I chuyển lên II | ⚠️ Tệp có giá trị cao lại khó thu hút qua kênh acquisition hiện tại |

---

## 8. Khuyến nghị

1. **Theo dõi Trục 0 và CR riêng cho TOPIK I và TOPIK II** trên dashboard tuần, để tệp TOPIK I không che mất tín hiệu của TOPIK II. *(Product/Data · P0)*
2. **Tối ưu paywall Đọc TOPIK II.** Đây là điểm chạm lớn nhất (637 user/tháng) nhưng CR thấp. Có thể thử cho làm free 1 bài Đọc đầy đủ kèm giải thích, rồi mới hiện paywall với thông điệp "Lộ trình + Đề dự đoán". *(Product · P1)*
3. **Sửa phễu Viết, Nói.** (a) Với Viết: đưa Chấm AI lên làm bước chính, và thêm chức năng lưu nháp hoặc nộp bài dang dở, vì 65% user đã vào màn làm bài mà không nộp. (b) Với Nói: kiểm tra các bước từ hướng dẫn đến lúc bắt đầu (quyền micro, paywall) vì 69% user dừng trước khi bắt đầu. *(Product/Tech · P1)*
4. **Lấy Đề dự đoán, Lộ trình và Lý thuyết nâng cao làm thông điệp nâng cấp chính cho TOPIK II**, cả trong app (home card, popup) và trong marketing nhắm người Việt ở Hàn. *(Product/Marketing · P1)*
5. **Đặt pilot Học+Luyện TOPIK (Gate 1a) trên tệp TOPIK II.** Retention và CR của tệp này đủ tốt để đọc kết quả nhanh. *(BO/Product · đưa vào planning Q1/2027)*
6. **Kiểm chứng giả thuyết "hổng từ vựng nền".** Nhiều user TOPIK II chọn từ vựng level 1. Nếu đúng là hổng nền, có thể làm luồng "ôn nhanh TOPIK I cho người thi II". *(Product/Data · P2)*

---

## Lưu ý dữ liệu

- `level` là track user chọn, không phải trình độ thật. User được gán vào tệp theo level xuất hiện nhiều nhất trong kỳ.
- Người mua được đếm bằng proxy `popup_after_premium` (1 lần/user, chỉ ghi nhận luồng mua trong app, ~60% số đơn VN). **Số người mua thực tế cao hơn**, nhưng tỷ lệ giữa các tệp vẫn so sánh được.
- Premium được xác định bằng user property `user_premium='true'`, có thể dao động theo ngày.
- Thời gian engagement lấy từ tổng `engagement_time_msec` của event `user_engagement`.
- DAU/MAU trong báo cáo là ước tính theo số ngày hoạt động TB/30, không phải trung bình DAU/MAU của GA4.
- Retention được đo theo ngày lịch (`event_date`); cửa sổ D7 của user first_open đến 13/10 đều kết thúc trước 20/10.
