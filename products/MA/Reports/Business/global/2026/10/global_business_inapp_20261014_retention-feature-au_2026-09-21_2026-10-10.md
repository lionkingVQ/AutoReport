# BÁO CÁO CHỈ SỐ IN-APP — Total (JP/VN/TW/ID/US), Android+iOS — 21/09–10/10/2026

**Sản phẩm:** Mazii (MA)
**Ngày báo cáo:** 2026-10-14
**Yêu cầu bởi:** Leader MKT - AnhBTN
**Phân tích bởi:** Claude (pull trực tiếp GA4 BigQuery theo yêu cầu, không qua skill chuyên biệt)
**Period so sánh:** PoP liền kỳ — Kỳ xét 21/09–10/10/2026 (20 ngày) vs Liền kỳ 01/09–20/09/2026 (20 ngày, bằng độ dài)
**Nguồn dữ liệu:** GA4 BigQuery `handy-platform-656.analytics_151427231` (export GA4 chỉ có từ 2026-07-09)
**Scope:** Chính (mục 1) = Total 5 thị trường (JP/VN/TW/ID/US) gộp, platform Android+iOS (loại Web) — có bóc kiểm tra theo nền tảng (1.1) và theo thị trường cho SpeakHomeScr_Show (1.2) để xác minh aggregate không che lệch hướng

---

## 0. Chốt

- **Tình hình:** Retention D3 (đo trên ngày T, cohort install = T-3) cải thiện 10,78% → 11,37% (+0,59pp), nhất quán cả 2 nền tảng (Android +0,14pp, iOS +0,59pp). AU 3 tính năng đều giảm tuyệt đối: DictScr_Show -3,25%, CameraTransScr_Show -1,63%, SpeakHomeScr_Show -6,07%.
- **Nguyên nhân chính:** Tổng user active toàn kỳ giảm -2,51% — giải thích gần hết mức giảm DictScr_Show/CameraTransScr_Show (tỉ lệ dùng/user active gần như không đổi). SpeakHomeScr_Show (tính năng AI Luyện Nói, event mới có từ ~04/09/2026) đang ở pha giảm dần tự nhiên sau đỉnh ra mắt (DAU tính năng ~3.500 ngày 07/09 → ~1.400 ngày 10/10, giảm liên tục xuyên suốt CẢ liền kỳ lẫn kỳ xét, không phải biến động riêng trong kỳ xét) — decay này tập trung ở JP, trong khi TW/ID đang tăng (chi tiết mục 2).
- **Cần quyết:** Không — đây là báo cáo số liệu theo yêu cầu, không kèm đề xuất hành động.
- **Rủi ro lớn nhất:** Decay curve của SpeakHomeScr_Show mới quan sát được ~5 tuần kể từ ra mắt — chưa đủ để phân biệt "ổn định dần về baseline" hay "tiếp tục giảm"; cần thêm 1 kỳ nữa mới kết luận được.

---

## 1. Bảng số tổng (Headline Metrics)

| Metric | Kỳ xét (21/09–10/10) | Liền kỳ (01/09–20/09) | Δ tuyệt đối | Δ % |
|---|---:|---:|---:|---:|
| Retention D3 (pooled, cohort×D3; cohort install = kỳ -3 ngày) | 11,37% | 10,78% | +0,59pp | +5,5% 🟢 |
| DictScr_Show — AU | 373.453 | 385.986 | -12.533 | -3,25% |
| CameraTransScr_Show — AU | 17.523 | 17.813 | -290 | -1,63% |
| SpeakHomeScr_Show — AU | 30.709 | 32.694 | -1.985 | -6,07% 🟡 (xem mục 1.2 — decay tự nhiên của feature mới ra mắt) |
| *(context)* Tổng active user (`user_engagement`) | 491.049 | 503.670 | -12.621 | -2,51% |

**Lưu ý đọc Retention D3:** "kỳ xét"/"liền kỳ" ở dòng Retention D3 là **ngày đo (T)**, không phải ngày cài đặt — cohort cài đặt tương ứng lùi 3 ngày trước đó (kỳ xét đo cohort cài 18/09–07/10; liền kỳ đo cohort cài 29/08–17/09).

**Tỉ lệ dùng tính năng / tổng active user (adoption rate) — context, loại trừ hiệu ứng base co giãn:**

| Event | Adoption rate kỳ xét | Adoption rate liền kỳ | Δ (pp) |
|---|---:|---:|---:|
| DictScr_Show | 76,05% | 76,63% | -0,58pp |
| CameraTransScr_Show | 3,57% | 3,54% | +0,03pp |
| SpeakHomeScr_Show | 6,25% | 6,49% | -0,24pp |

### 1.1 Bóc theo nền tảng (Android / iOS) — kiểm tra aggregate Total có che lệch hướng không

| Metric | Android kỳ xét | Android liền kỳ | Δ Android | iOS kỳ xét | iOS liền kỳ | Δ iOS |
|---|---:|---:|---:|---:|---:|---:|
| Retention D3 | 8,55% (n=33.774) | 8,41% (n=40.788) | +0,14pp | 16,11% (n=20.142) | 15,52% (n=20.399) | +0,59pp |
| DictScr_Show AU | 101.458 | 105.301 | -3,6% | 271.995 | 280.685 | -3,1% |
| CameraTransScr_Show AU | 672 | 796 | -15,6% 🟡 (n nhỏ, Δ tuyệt đối 124 user) | 16.851 | 17.017 | -1,0% |
| SpeakHomeScr_Show AU | 15.589 | 16.503 | -5,5% | 15.120 | 16.191 | -6,6% |

Retention D3 và SpeakHomeScr_Show nhất quán hướng giữa 2 nền tảng (Total không che lệch hướng). CameraTransScr_Show: Android giảm tỉ lệ % lớn hơn iOS nhiều, nhưng base Android quá nhỏ (672-796 user) nên không đổi kết luận tổng — nêu để tránh đọc nhầm "aggregate -1,63%" là đồng đều 2 nền tảng.

### 1.2 SpeakHomeScr_Show — vì sao giảm, bóc theo thị trường + xu hướng ngày

SpeakHomeScr_Show là event của tính năng AI Luyện Nói, dữ liệu chỉ tồn tại từ ~04/09/2026 (feature mới ra mắt, không phải event cũ). DAU tính năng (tổng theo ngày, chưa khử trùng theo kỳ) tăng từ 0 lên đỉnh **~3.531** ngày 07/09, sau đó **giảm liên tục** xuống **~1.395** ngày 10/10 — xu hướng giảm trải dài xuyên suốt cả liền kỳ lẫn kỳ xét, không phải một biến động riêng phát sinh trong kỳ xét. Đây khớp mẫu hình "decay sau đỉnh ra mắt" của tính năng mới, chưa đủ bằng chứng để gọi là vấn đề giữ chân user.

Bóc theo thị trường (tổng theo ngày, cùng phương pháp — chỉ dùng để thấy HƯỚNG, không dùng làm số AU kỳ chính thức):

| Thị trường | Δ xu hướng (kỳ xét vs liền kỳ) |
|---|---:|
| JP | -16,8% |
| VN | -4,8% |
| US | -8,1% |
| ID | +3,6% |
| TW | +11,3% |

Phần lớn mức giảm toàn Total đến từ JP; TW và ID thực tế đang tăng — aggregate Total "-6,07%" không đại diện đều cho cả 5 thị trường.

---

## 2. Note

### Phương pháp phân tích (đã thực hiện trong đầu)
- Retention D3 tính theo định nghĩa "đo trên ngày T" (khớp Power BI): Dn(T) = user cohort `first_open` ngày T-3 còn `user_engagement` ngày T / tổng cohort T-3 — pooled theo kỳ (tổng retained / tổng cohort trong các ngày T thuộc kỳ), không phải trung bình cộng % theo ngày.
- AU = COUNT(DISTINCT user_pseudo_id) có event trong kỳ, platform lọc `ANDROID`/`IOS` (loại Web vì 3 event đều là màn hình app).
- Đã cross-check AU feature với tổng active user cùng kỳ để tách hiệu ứng "base co giãn" khỏi hiệu ứng "tỉ lệ dùng tính năng đổi" (mục 1).
- Đã bóc theo nền tảng cho cả 4 chỉ số để kiểm Total có che lệch hướng không (mục 1.1) — Retention D3 và SpeakHomeScr_Show nhất quán hướng 2 nền tảng; CameraTransScr_Show lệch % nhưng base Android quá nhỏ để đổi kết luận.
- Đã kéo xu hướng theo ngày + bóc theo thị trường cho SpeakHomeScr_Show (mục 1.2) vì đây là event mới (~5 tuần tuổi) và mức giảm vượt base — phát hiện đây là decay sau đỉnh ra mắt (giảm liên tục xuyên suốt 2 kỳ, không phải biến động riêng trong kỳ xét), tập trung ở JP; TW/ID đang tăng.
- Kỳ xét và liền kỳ đều bằng 20 ngày nên không cần normalize daily avg.

### Caveats
- Scope chính (mục 1) là Total 5 thị trường gộp + Android+iOS gộp — đã bóc kiểm tra nền tảng (1.1) và thị trường cho riêng SpeakHomeScr_Show (1.2), 3 thị trường còn lại (VN/US) + 2 event kia chưa bóc theo thị trường vì không có dấu hiệu lệch hướng cần kiểm (adoption rate ổn định, platform-split nhất quán).
- Số theo thị trường ở mục 1.2 là **tổng theo ngày chưa khử trùng theo kỳ** (một user active nhiều ngày sẽ được đếm nhiều lần) — dùng để thấy hướng tăng/giảm, không phải số AU kỳ chính thức như mục 1.
- GA4 BigQuery export chỉ có dữ liệu từ 2026-07-09 — không ảnh hưởng 2 kỳ này (đều sau mốc đó) nhưng không dùng được cho so sánh YoY.
- Decay curve của SpeakHomeScr_Show mới quan sát được từ đỉnh (07/09) đến cuối kỳ xét (10/10, ~5 tuần) — chưa đủ dữ liệu để biết đường cong có ổn định về một baseline hay tiếp tục giảm; cần thêm ≥1 kỳ nữa.

### Nguồn dữ liệu
- GA4 BigQuery `handy-platform-656.analytics_151427231` (billing `mazii-mkt`), bảng `events_YYYYMMDD` từ 20260829 đến 20261010, qua `scripts/ga4_bq_query.py --product MA` (6 query, ~128 GiB tổng, dưới ngưỡng cost gate $10).

---

## The Evil — Phản biện

> Phản biện bởi The Evil | Cường độ: Brutal — report trình Leader MKT | Năng lực dùng: Cả 2 (Broad Critic + Anti-Rationalization Lens) | Góc phản biện: Logic & Data Integrity, Blind Spots | Bỏ qua: Feasibility, Pre-mortem, Second-order — report thuần số liệu, không có đề xuất/hành động để đánh giá khả thi | Ngày: 14/10/2026

### Tổng quan
- **Số lỗ hổng**: 0 Critical, 2 Major, 2 Minor *(đã sửa trực tiếp trong báo cáo trước khi trình — không còn tồn đọng)*
- **Đánh giá tổng thể**: Solid (8/10) — sau khi bổ sung bóc nền tảng + thị trường + xu hướng ngày cho SpeakHomeScr_Show
- **Tóm tắt 1 dòng**: Bản nháp đầu gọi SpeakHomeScr_Show "giảm vượt base" mà chưa kiểm cơ chế — sau khi bóc thêm, hoá ra là decay sau đỉnh ra mắt tập trung ở JP, không phải vấn đề mới phát sinh trong kỳ.

### Anti-Rationalization Scorecard

| # | Nguyên tắc | Pass/Fail | Note |
|---|-----------|:---------:|------|
| 1 | Sequence Rule | ✓ | Số được kéo trước, "giảm vượt base" là quan sát từ số đã tính — không có kết luận đi trước data |
| 2 | Evidence Chain | ✗ (bản đầu) → ✓ (bản sửa) | Bản đầu dừng ở "giảm -0,24pp adoption rate, vượt mức base" mà không truy mechanism — đã bổ sung mục 1.2 (decay curve theo ngày + theo thị trường) để lấp evidence chain |
| 3 | Falsifiability | ✓ | Rủi ro lớn nhất đã nêu điều kiện cụ thể: "chưa đủ để phân biệt ổn định baseline hay tiếp tục giảm, cần thêm 1 kỳ" |
| 4 | Mechanism | ✓ (sau sửa) | Mechanism = pha decay tự nhiên sau đỉnh ra mắt feature mới (~5 tuần tuổi), không phải suy diễn generic |
| 5 | No Labels | ✓ | Không gán nhãn kiểu "SpeakHome đang chết" — giữ dimension (decay curve, market split) + số |
| 6 | Alternative Paths | — | N/A, report không có recommendation |
| 7 | Non-Obvious | — | N/A, report không có recommendation |

### Chi tiết phản biện

#### [MAJOR → đã sửa] "SpeakHomeScr_Show giảm vượt base" thiếu kiểm mechanism trước khi ghi
- **Nguồn flag**: Anti-Rationalization Nguyên tắc 2 (Evidence Chain) + Domain Checklist 4.3 (root cause cần xét multi-factor trước khi kết luận)
- **Vấn đề**: Bản đầu tính adoption rate giảm -0,24pp rồi gắn cờ 🔴 "đáng chú ý" mà chưa kiểm event này mới ra mắt ~5 tuần và đang ở pha decay tự nhiên — dữ liệu này hoàn toàn kiểm được trong cùng session (đã có BQ access, cổng 3 analysis-integrity.md yêu cầu kiểm trước khi ghi "cần chú ý/giả thuyết").
- **Tại sao nghiêm trọng**: Leader MKT đọc 🔴 + "vượt mức base" dễ hiểu nhầm thành vấn đề mới phát sinh trong 20 ngày gần nhất, có thể dẫn đến hành động sai chỗ (vd. yêu cầu Product kiểm tra bug) trong khi thực chất là đường cong decay đã diễn ra từ trước liền kỳ.
- **Gợi ý**: Đã sửa — thêm mục 1.2 (daily trend + market split), đổi cờ 🔴→🟡, viết lại Chốt theo hướng "decay tự nhiên, chưa đủ bằng chứng gọi là vấn đề".

#### [MAJOR → đã sửa] Aggregate Total có thể che Simpson's paradox theo thị trường
- **Nguồn flag**: Logic & Data Integrity (Simpson's paradox) + Domain Checklist 1.6 (mix scope)
- **Vấn đề**: Report gộp cả 5 thị trường mà không kiểm hướng từng thị trường trước khi kết luận cấp Total — khi kiểm (mục 1.2), JP giảm -16,8% trong khi TW +11,3%, ID +3,6%, tức aggregate "-6,07%" không đại diện đều.
- **Tại sao nghiêm trọng**: Nếu Leader MKT dùng số Total để quyết định phạm vi hành động (toàn bộ 5 thị trường), sẽ sai hướng — JP cần chú ý, TW/ID thì không.
- **Gợi ý**: Đã sửa — bảng market-split trong mục 1.2, ghi rõ đây là tổng-theo-ngày chưa khử trùng kỳ (giới hạn precision, đã caveat).

#### [MINOR → đã sửa] Retention D3 label kỳ dễ đọc nhầm thành ngày cài đặt
- **Nguồn flag**: Domain Checklist 1.2 (calculation method phải khai rõ)
- **Vấn đề**: Bảng headline ghi "Retention D3 kỳ xét 21/09-10/10" nhưng thực ra đo cohort cài đặt 18/09-07/10 (lùi 3 ngày) — method đã note ở Section Note nhưng không nổi bật ở bảng chính, rủi ro đọc nhầm.
- **Gợi ý**: Đã sửa — thêm dòng "Lưu ý đọc Retention D3" ngay dưới bảng headline, nêu rõ 2 cửa sổ ngày cụ thể.

#### [MINOR → giữ nguyên, không sửa] CameraTransScr_Show Android -15,6% trên base rất nhỏ (672→796)
- **Nguồn flag**: Logic & Data Integrity (base rate neglect)
- **Vấn đề**: % lớn nhưng Δ tuyệt đối chỉ 124 user — không đủ trọng số để đổi kết luận tổng, nhưng nếu chỉ nhìn % dễ hiểu lầm Android "sụt mạnh".
- **Gợi ý**: Đã ghi chú ngay trong bảng 1.1 (n nhỏ, Δ tuyệt đối). Không cần xử lý thêm — CameraTransScr_Show không nằm trong 4 chỉ số được yêu cầu chính, Android chỉ là cross-check.

### Kill Question
> **Nếu kỳ báo cáo tiếp theo (11/10–30/10) SpeakHomeScr_Show tiếp tục giảm thêm ở JP trong khi TW/ID vẫn tăng, đâu là ngưỡng % giảm JP để chuyển từ "decay bình thường của feature 2 tháng tuổi" sang "cần Product/Campaign JP xem lại" — và ai là người theo dõi con số này giữa 2 kỳ báo cáo?**
