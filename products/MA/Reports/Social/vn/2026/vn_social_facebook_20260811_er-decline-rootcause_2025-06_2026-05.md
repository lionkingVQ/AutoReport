# BÁO CÁO SOCIAL — Tương tác page Facebook Mazii (VN) co 24% trên reach gần như đứng yên | T6/2025 – T5/2026

**Ngày báo cáo:** 2026-08-11
**Sản phẩm:** Mazii (MA)
**Yêu cầu bởi:** Leader MKT - LuongTD
**Phân tích bởi:** social-media-specialist (bản 2 — dựng lại sau gate The Evil, xem §5)
**Period so sánh:** PoP nửa kỳ H1 (T6–T11/2025) vs H2 (T12/2025–T5/2026) + cắt kiểm 3v3 tháng | YoY: **không khả dụng** — cửa sổ data đủ post type chỉ 12 tháng
**Nguồn dữ liệu:** `Raw Data/Social Data/Audited/audit_facebook_mazii.csv` + `audit_facebook_mazii_t4_2026.csv` + `audit_facebook_mazii_t5_2026.csv` (781 bài) · `Raw Data/Social Data/Raw Data/MA_VN_FBPage_Mazii_follower_daily_20260811.csv` (Meta Graph API v21, 373 ngày)
**Scope:** Page "Mazii" (Graph ID 450268778436163). KHÔNG gộp page "Mazii Việt Nam". ER = (Reaction + Comment + Share) / Total Reach.
**Thay đổi so với bản 1 (cùng ngày):** bản 1 kết luận "tương tác không giảm, chỉ mẫu số reach nở ra" và đề xuất coi ER là báo động giả. Kiểm lại bằng **số tuyệt đối** thì kết luận đó sai — xem §5.

---

## 0. Chốt

- **Tình hình:** Tổng tương tác 187.847 → 142.663 (**−24,1%**) trong khi reach tổng chỉ −2,6% và số bài **+9,4%**. Đây là sụt thật, không phải hiệu ứng mẫu số.
- **Cắt kiểm chặt nhất:** T9–T11/25 so T3–T5/26 — reach −7,1% (mẫu số gần đứng yên) nhưng reaction **−44,7%**.
- **Nguyên nhân:** **CHƯA XÁC LẬP.** Đã loại được 5 giả thuyết bằng data (§3.3). Bằng chứng còn lại chỉ về tầng nền tảng (không phải mix content, không phải 1 pillar, không phải 1 format) nhưng chưa đủ để chỉ đích danh.
- **Cần quyết:** Duyệt em chạy 3 phép kiểm ở §4 để chốt nguyên nhân (rẻ, làm trong 1 phiên). **KHÔNG đổi mix content / KPI lúc này** — bản 1 đề xuất vậy là dựa trên cơ chế đã bị bác.
- **Rủi ro lớn nhất:** Thiếu T6–T8/2026 (3 tháng gần nhất) nên chưa biết đà đã dừng chưa; và không tách được reach follower vs người ngoài (Meta đã bỏ chỉ số).

---

## 1. Executive Summary

### VN — Facebook (page Mazii)

| Priority | Vấn đề | Trạng thái nguyên nhân | Việc kế tiếp | Cải thiện metric |
|:---:|---|---|---|---|
| P1 | Tổng tương tác −24,1% (reaction −26,8%, share −24,4%) trên reach −2,6%, số bài +9,4% | **Mở** — đã loại mix content, loại dilution theo reach, loại lỗi thu số, loại đổi đội content | Chạy 3 phép kiểm §4 trước khi đề xuất bất kỳ thay đổi content | Chốt được nguyên nhân, không đoán |
| P1 | Follower tăng ròng −41,5% (1.275 → 746/tháng); tỉ lệ theo/bỏ theo 4,00 → 2,94 | **Mở** — cùng chiều với tương tác, có thể cùng gốc | Kiểm cùng lúc với P1 (§4) | Tỉ lệ theo/bỏ theo ≥3,5 sau khi biết gốc |
| P2 | Comment TUYỆT ĐỐI **+61,5%** (5.737 → 9.268) — ngược chiều mọi chỉ số khác | **Mở** — chưa giải thích được | Soi tập bài sinh comment tăng: do content, do minigame, hay do 1–2 bài? | Xác định được nguồn comment |
| P2 | Photo = 79% số bài, 73% reach, ER_med thấp nhất (1,26%) | Quan sát, chưa kiểm soát theo topic | Chạy decomposition chiều FORMAT (bản 1 chỉ chạy chiều pillar) | Biết format có phải đòn thật |
| P3 | 2 lỗi data đang làm sai số về sau | Đã xác định | Vá: file `Data_Mazii.csv` lệch dấu nghìn kiểu VN (327/743 dòng → ER đọc ra ~1000%); 2 bài copy Sale gán nhãn `Engage/e. minigame` | Số tái lập được |
| P3 | Nhãn Pillar/Topic/Angle không so được thẳng giữa 2 nửa kỳ | Đã xác định | 3 lượt gán nhãn dùng từ vựng khác nhau (T4/26 không có `u. jlpt`, T5/26 thêm pillar `Branding`) → hợp nhất taxonomy trước khi so | So sánh nhãn hợp lệ |

---

## 2. Bảng số tổng

### 2.1 PoP nửa kỳ — số TUYỆT ĐỐI trước, tỉ lệ sau

| Chỉ số | H1 (T6–T11/25) | H2 (T12/25–T5/26) | Δ |
|---|---:|---:|---:|
| Số bài | 373 | 408 | **+9,4%** |
| Reach tổng | 11.461.796 | 11.162.199 | −2,6% |
| **Tổng tương tác** | **187.847** | **142.663** | **−24,1%** |
| — Reaction | 175.690 | 128.544 | **−26,8%** |
| — Comment | 5.737 | 9.268 | **+61,5%** |
| — Share | 6.420 | 4.851 | −24,4% |
| Reach **mean**/bài | 30.729 | 27.358 | −11,0% |
| Reach **median**/bài | 4.551 | 5.979 | +31,4% |
| Reaction/reach (trên tổng) | 1,533% | 1,152% | −24,9% |
| ER median/bài | 1,507% | 1,169% | −22,4% |
| Follower cuối kỳ | 59.381 | 63.837 | +7,5% |
| **Net follower adds** | 7.649 | 4.477 | **−41,5%** |
| adds / unfollow | 4,00 | 2,94 | −26,5% |

Mean reach **giảm** 11% trong khi median **tăng** 31% → phân bố reach bớt lệch, KHÔNG phải "reach nở ra". Bản 1 chỉ dùng median nên đọc sai chiều.

### 2.2 Cắt kiểm 3v3 tháng — mẫu số gần đứng yên

| | T9–T11/2025 | T3–T5/2026 | Δ |
|---|---:|---:|---:|
| Số bài | 169 | 166 | −1,8% |
| Reach | 3.357.528 | 3.117.865 | **−7,1%** |
| Reaction | 61.572 | 34.033 | **−44,7%** |
| Tổng tương tác | 66.841 | 37.193 | −44,4% |
| Reaction/reach | 1,834% | 1,092% | −40,5% |

Đây là phép kiểm mạnh nhất trong report: reach gần như không đổi, tương tác mất gần một nửa.

### 2.3 Trend theo tháng — 2 thước cho 2 câu trả lời khác nhau

| Tháng | Bài | ER **median** | ER **tổng** | Reach mean | Follower | Net adds |
|---|---:|---:|---:|---:|---:|---:|
| T6/25 | 39 | 1,35% | 1,28% | 24.727 | 53.508 | 1.766 |
| T7/25 | 60 | 1,32% | 1,63% | 23.007 | 54.952 | 1.446 |
| T8/25 | 105 | 1,43% | 1,50% | 54.852 | 57.115 | 2.167 |
| T9/25 | 52 | 1,68% | 1,69% | 13.043 | 57.623 | 509 |
| T10/25 | 54 | **1,76%** | 1,96% | 33.258 | 58.784 | 1.162 |
| T11/25 | 63 | 1,73% | **2,28%** | 14.021 | 59.381 | 599 |
| T12/25 | 80 | 1,21% | 0,97% | 49.422 | 60.466 | 1.085 |
| T1/26 | 110 | **1,42% ↑** | **1,85% ↑** | 28.116 | 62.588 | 2.125 |
| T2/26 | 52 | 1,20% | 1,00% | 19.189 | 62.835 | 248 |
| T3/26 | 58 | 1,10% | 1,16% | 20.373 | 63.353 | 519 |
| T4/26 | 55 | 0,99% | 1,11% | 15.181 | 63.452 | **115** |
| T5/26 | 53 | 0,90% | **1,29%** | 20.779 | 63.837 | 385 |

**Không phải "giảm 7 tháng liền"** (bản 1 ghi sai): T1/26 tăng +17,5% so T12/25; chuỗi giảm liên tiếp dài nhất là **4 tháng** (T2–T5/26). Trên thước ER tổng, T5/26 (1,29%) còn cao hơn T12/25, T2, T3, T4 — tức là tháng tốt thứ 2 của H2. Biên độ headline phụ thuộc mốc chọn: đỉnh→đáy −49% · cùng-điều-kiện nửa kỳ −22,4% · từ đầu kỳ T6/25 −33%.

---

## 3. Detail Report

### 3.1 Pillar × nửa kỳ + Variance Decomposition

| Pillar | %bài H1 | %bài H2 | Δ share | ER_med H1 | ER_med H2 | Δ ER |
|---|---:|---:|---:|---:|---:|---:|
| Fun | 35,9% | 38,2% | +2,3 | 1,61% | 1,19% | −0,42 |
| Useful | 29,0% | 27,0% | −2,0 | 1,66% | 1,26% | −0,40 |
| Camp | 4,3% | 7,8% | +3,6 | 1,77% | 0,99% | −0,78 |
| Other | 7,2% | 9,3% | +2,1 | 1,48% | 1,25% | −0,23 |
| Sale | 7,8% | 8,1% | +0,3 | 1,28% | 0,99% | −0,29 |
| Engage | 9,9% | 6,1% | −3,8 | 1,10% | 1,19% | +0,08 |
| Product | 4,0% | 2,9% | −1,1 | 1,19% | 1,48% | +0,29 |

Decomposition (cấp pillar): **rate −0,308 ppt · mix +0,031 ppt · tương tác −0,053 ppt**. Mix ≈ 0 → không phải do đổi cơ cấu content.
*Caveat phương pháp:* median không cộng tuyến nên decomposition này là xấp xỉ, và chỉ chạy ở chiều pillar — **chưa chạy chiều format**, là chiều còn có sức giải thích chưa test (P2 §1).

Kiểm soát theo cỡ reach: ER giảm ở **cả 6/6 bucket** (<2K −0,23 · 2–5K −0,53 · 5–10K −0,40 · 10–30K −0,61 · 30–100K −0,37 · >100K −0,34 ppt). Tương quan ER~reach ở cấp bài: **Spearman 0,020 (H1) · −0,062 (H2)** → **không có** quan hệ reach-càng-lớn-ER-càng-thấp. Hai kết quả này cùng loại bỏ giả thuyết dilution.

### 3.2 Chưa có tín hiệu "content thắng" nào đứng được

Bản 1 kết luận `u. jlpt` và angle `thong tin` là content evergreen đi lên (+0,75 / +0,80 ppt). Kiểm lại: **đây là mùa vụ JLPT, không phải evergreen** — và hai dòng đó là **cùng một tập bài** (91/91 overlap), bản 1 kê như hai tín hiệu độc lập.

| | H1 (n) | ER_med H1 | H2 T12+T1 (n) | ER_med | H2 T2–T5 (n) | ER_med |
|---|---:|---:|---:|---:|---:|---:|
| `u. jlpt` | 48 | 1,77% | 39 (74% của H2) | 2,69% | 14 | **1,58%** |
| `thong tin` | 46 | 1,77% | 37 (82% của H2) | 2,78% | 8 | **1,10%** |

Bỏ 2 tháng mùa thi ra thì cả hai **thấp hơn** H1. Không có cơ sở nâng quota JLPT.

Tương tự, đề xuất "cắt troll bản thân" của bản 1 dựa trên phát biểu sai: share bài của angle này **đã giảm** 6,6% → 4,1%, tức đã dưới ngưỡng ≤5% mà bản 1 đề nghị cắt về.

### 3.3 Giả thuyết ĐÃ loại bằng data

| Giả thuyết | Loại bằng gì |
|---|---|
| Đổi mix content sang pillar ER thấp | Mix effect +0,03 ppt; 8/9 pillar cùng giảm |
| Reach nở ra pha loãng ER | Spearman ER~reach ≈ 0; ER giảm ở cả 6/6 bucket; mean reach **giảm** 11% |
| Lỗi/hụt dữ liệu | react_na 0–7% rải rác không xu hướng; cmt_na = share_na = 0; tỉ lệ Like/Reaction ổn định 0,47–0,70 suốt kỳ |
| Đổi đội content | Leader MKT xác nhận không đổi (11/08/2026) |
| Đo bằng thước sai | Sụt hiện diện trên cả 3 thước: tổng tuyệt đối, median/bài, và tỉ lệ trên tổng |

### 3.4 Giả thuyết CÒN MỞ (chưa test)

| Giả thuyết | Vì sao đáng nghi | Cách test |
|---|---|---|
| Nguyên nhân tầng nền tảng (phân phối Facebook / hành vi tệp VN) | Page "Mazii Việt Nam" — content khác, đội khác — cùng giảm (ER_med 2,25% → 1,44%, −36%); sụt đều mọi pillar, mọi format, mọi bucket | So 4 page cùng hệ (Mazii · MaziiVN · TW · EN) trên cùng cửa sổ: cùng giảm = nền tảng; chỉ VN giảm = nội tại |
| Chất lượng thực thi từng bài xuống dù nhãn không đổi | Nhãn Pillar/Topic giữ nguyên nhưng ER trong cùng nhãn giảm đều | Chấm Content Quality Score 25đ trên 15 bài H1 vs 15 bài H2 cùng topic |
| Tệp follower loãng dần | Follower +19,3% cả kỳ nhưng net adds −41,5%, unfollow không giảm | Kiểm cohort: ER bài theo tuổi tệp follower |
| Boost ads (CHƯA loại được) | Cột `%Organic Reach` của page này là hằng số 1,0 ở cả 781 bài (phương sai 0) — trong khi cùng cột ở file page MaziiVN **có** giá trị thật 0,88%–8,2%. Nên cột này không tự chứng minh được điều gì; "100% organic" hiện chỉ dựa trên KB 04/2026 | Đối soát chi tiêu Meta Ads theo tháng cho page này |

### 3.5 Win/Fail — chưa đạt ngưỡng dùng được

n=15 WIN / 6 FAIL với score = 50% rank ER + 50% rank reach. **Score này vòng tròn** cho kết luận về format (Reel reach cao nên thắng theo định nghĩa), và "FAIL 100% Photo" chỉ đạt p=0,24 — không phân biệt được với ngẫu nhiên khi Photo vốn là 79% số bài. Không dùng làm căn cứ đề xuất. Ghi lại làm quan sát:

> 📎 [Reel trend — reach 196.025, ER 4,68%](https://www.facebook.com/reel/2337084026808571/) · [Minigame — reach 7.807, ER 16,20%](https://www.facebook.com/1115234413954614/posts/1330663849078335)
> 📎 [Sale 48H — reach 616, ER 0,49%](https://www.facebook.com/1115234413954614/posts/1408059481338771) · [Công bố trúng thưởng — reach 1.470, ER 0,41%](https://www.facebook.com/1115234413954614/posts/1340675871410466)
> Cùng cơ chế minigame xuất hiện ở CẢ WIN và FAIL → chưa có điều kiện phân biệt.

---

## 4. Việc kế tiếp — 3 phép kiểm để chốt nguyên nhân

| # | Phép kiểm | Trả lời được gì | Điều kiện bác bỏ | Chi phí |
|:---:|---|---|---|---|
| 1 | So ER + tương tác tuyệt đối của 4 page cùng hệ (Mazii · MaziiVN · TW · EN) trên cùng cửa sổ T6/25–T5/26 | Nền tảng vs nội tại | Nếu TW/EN **không** giảm → loại giả thuyết nền tảng, quay về nội tại VN | Data đã có trong repo, 1 phiên |
| 2 | Content Quality Score 25đ: 15 bài H1 vs 15 bài H2, ghép cặp cùng topic | Chất lượng thực thi có xuống thật | Nếu score H1 ≈ H2 → loại giả thuyết chất lượng | 1 phiên |
| 3 | Đối soát chi tiêu Meta Ads theo tháng cho page Mazii | Đóng lỗ hổng "chưa loại được boost" | Nếu có chi tiêu ở H1 → phần reach H1 là paid, toàn bộ so sánh phải tính lại | Em tự kéo qua meta-ads MCP |

Ngoài ra: kéo bù T6–T8/2026 (đủ post type) để biết đà đã dừng chưa — nguồn là sheet team đang duy trì, em kéo được qua `extractor`.

**Chưa làm bất kỳ thay đổi content/KPI nào cho tới khi ≥1 trong 3 phép kiểm trên có kết quả.**

---

## 5. Note

**Methodology:** Số tuyệt đối trước tỉ lệ · PoP nửa kỳ + cắt kiểm 3v3 tháng (kiểm robustness theo điểm cắt) · Variance Decomposition cấp pillar (xấp xỉ, median) · bucket-control theo cỡ reach + Spearman ER~reach · ER Decomposition reaction/comment/share trên cả tổng và median · kiểm mùa vụ cho mọi tín hiệu "đi lên".

**Confidence:**
- Tương tác co ~24% trên reach gần đứng yên: **Cao** — hiện diện trên 3 thước độc lập + cắt kiểm 3v3 tháng loại được yếu tố mẫu số.
- Không phải mix content: **Cao** — decomposition + 8/9 pillar + 6/6 bucket.
- Không phải dilution theo reach: **Cao** — Spearman ≈ 0 + bucket-control + mean reach giảm.
- Nguyên nhân cụ thể: **Chưa có** — 4 giả thuyết còn mở (§3.4), không giả thuyết nào được stamp.
- Net follower adds −41,5%: **Cao** cho con số (Meta Graph API trực tiếp), **Chưa có** cho quan hệ nhân quả với ER.

**Caveats:** YoY không làm được (cửa sổ 12 tháng, cần ≥13). Thiếu T6–T8/2026 đủ post type — em đã kiểm file `Data_Mazii.csv`: format ngày là `dd/mm/yyyy`, dữ liệu dừng ở 30/04/2026, **không** có bài sau đó, nên đây là gap thật chứ không phải gap giả. T4 và T5/2026 đến từ 2 file export riêng, taxonomy nhãn khác từ vựng với file chính → so nhãn cross-half chỉ hợp lệ sau khi hợp nhất taxonomy. Loại 12–21 bài khỏi tập tính (reach ≤ 0, reaction trống, eng = 0), tỉ lệ loại lệch nhẹ giữa 2 nửa (H1 1,84% · H2 3,08%). Không có kiểm định ý nghĩa cho các so sánh n nhỏ (Win/Fail, pillar n<20). Chưa có mắt nối nào từ ER xuống kết quả kinh doanh nên mức P1 ở đây là ưu tiên nội bộ kênh, không phải ưu tiên doanh thu.

**Về `page_post_engagements`:** bản 1 dùng tỉ lệ này (15,97% → 15,94%) làm bằng chứng "tương tác không giảm". **Đã bỏ khỏi chuỗi bằng chứng** — tử số là hoạt động page theo lịch (gồm click, xem ảnh, bài ngoài kỳ), mẫu số là reach vòng đời của bài trong kỳ, hai tập khác nhau; theo tháng tỉ lệ này dao động 9,4%–26,2%, hai tổng 6 tháng bằng nhau là trùng hợp của phép gộp.

---

## 6. The Evil — Phản biện

**Verdict bản 1: Flawed (2/10)** — 18 CRITICAL, 3 MAJOR, 3 MINOR (5 escalated do ≥2 unit độc lập cùng phát hiện). Cường độ Brutal. Góc: Sufficient-vs-Root + MECE, Logic & Data, Blind Spots, Cognitive Bias, Anti-Rationalization. Anti-Rationalization Scorecard: **0/7 pass**.

Em đã tự kiểm lại từng cáo buộc quyết định bằng data, kết quả:

| Cáo buộc | Kiểm chứng |
|---|---|
| "Tương tác không giảm, chỉ mẫu số nở" là sai | **Đúng** — tổng tương tác −24,1%, reaction −26,8% trên reach −2,6%; mean reach **giảm** 11%. Cắt 3v3: reach −7,1% / reaction −44,7% |
| "Giảm 7 tháng liền" sai | **Đúng** — T1/26 tăng +17,5%; chuỗi dài nhất 4 tháng |
| JLPT/thông tin "evergreen" là mùa vụ | **Đúng** — 74%/82% bài H2 nằm ở T12+T1; bỏ ra thì ER thấp hơn H1 |
| `u. jlpt` và `thong tin` là cùng 1 tập bài, kê thành 2 tín hiệu | **Đúng** — overlap 91/91 |
| Cơ chế dilution không có tương quan hậu thuẫn | **Đúng** — Spearman 0,020 / −0,062 |
| `page_post_engagements` không phải phép so được | **Đúng** — và bản 1 tự khai vậy ở §4 rồi vẫn dùng ở §1 |
| "100% organic 781/781" là cột hằng số phương sai 0 | **Đúng** — cùng cột ở file MaziiVN có giá trị thật 0,88%–8,2% |
| 6 đề xuất đi đổi mix sau khi kết luận mix ≈ 0 | **Đúng** — đã bỏ toàn bộ 6 đề xuất |
| Đề xuất cắt troll dựa trên "share bài vẫn tăng" | **Đúng** — thực tế 6,6% → 4,1%, đã dưới ngưỡng |
| WIN-score vòng tròn (50% là rank reach) | **Đúng** — đã hạ Win/Fail xuống mức quan sát |
| "Data Gap T6–T8/2026 là gap giả, repo có bài T7/2026" | **SAI** — file đó format `dd/mm/yyyy`, dừng ở 30/04/2026, 0 bài sau đó. Cáo buộc này đến từ parser đoán sai mm/dd. Gap là thật |

**Xử lý:** dựng lại toàn bộ báo cáo từ số tuyệt đối; hạ kết luận nguyên nhân về "chưa xác lập"; bỏ 6 đề xuất; thay bằng 3 phép kiểm có điều kiện bác bỏ rõ (§4).
