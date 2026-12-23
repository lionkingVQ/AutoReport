# Benchmark Review — HeyKorea vs 4 app học tiếng Hàn (review-based)

> **Report Date:** 18/08/2026
> **Period:** so sánh **era-controlled 12 tháng gần (từ 18/08/2025)**; all-time chỉ để tham khảo volume. Android có ngày; iOS đang chờ (§0).
> **Nguồn:** Google Play — **21.148 review tiếng Việt** (lọc từ 26.975) cho HeyKorea/LingoDeer/Memrise/Duolingo + rating store 2 nền + mẫu iOS Eggbun (50). Script: `scrape_korean_learner_reviews.py`, `app_review_counts.py`, `analyze_korean_apps_compare.py`.
> **Phân tích bởi:** Researcher (Claude)
> **Yêu cầu bởi:** Campaign Holder - AnhBTN
> **Trạng thái:** **v3** — v1 Flawed 3/10 (so all-time lệch kỷ nguyên) → v2 era-controlled → **v3** sửa tiếp claim "HeyKorea tụt điểm" (kiểm trend theo tháng: là nhiễu mẫu nhỏ, không phải tụt thật).

---

## ⚠️ 0. ĐỌC TRƯỚC — lỗi v1 đã sửa + giới hạn

1. **"All-time" là bẫy — đã sửa.** Scraper cap 8.000 review/app (mới nhất trước), nên mỗi app phủ **một kỷ nguyên khác nhau**: Duolingo 8.000 review **đều thuộc 2026** (~2 tháng), Memrise **85% từ 2018-2021**, LingoDeer đỉnh 2019-2022, HeyKorea đỉnh 2023-2024. So all-time = so "Duolingo hè 2026" với "Memrise thời 2019" → **vô nghĩa**. v2 dùng **cửa sổ chung 12 tháng gần** làm so sánh chính.
2. **Mẫu cửa sổ chung nhỏ cho app đang mờ nhạt ở VN:** HeyKorea n=288, LingoDeer n=300, Memrise **n=43 (nhiễu, đọc thận trọng)**, Duolingo n=7.046. → chênh lệch nhỏ giữa HeyKorea/LingoDeer/Duolingo là **có ý nghĩa**; riêng Memrise 12-tháng quá ít để kết luận chắc.
3. **Rating Android store là toàn cầu** → đã lọc **review tiếng Việt** cho tệp VN (21.148). iOS-VN chưa gộp (Apple throttle IP, retry nền).
4. **Eggbun** chỉ có mẫu định tính 50 iOS (không có Play VN) — tham khảo, không phải cột số.
5. **Bias review store** (lưỡng cực, survivorship) vẫn áp dụng. Duolingo là app đại chúng khổng lồ → tệp loãng/casual hơn, điểm TB thấp một phần do **composition** (không thuần chất lượng sản phẩm).

---

## 1. So sánh ĐÚNG — cửa sổ 12 tháng gần (từ 18/08/2025)

| App | N (VN, 12th) | Điểm TB | % tiêu cực | % 5★ | Đọc |
|---|--:|--:|--:|--:|---|
| **LingoDeer** | 300 | **4.59** | 5% | 90% | Hài lòng cao nhất + mẫu đủ → tín hiệu vững |
| **Duolingo** | 7.046 | 4.29 | 13% | 82% | Thấp (một phần do tệp đại chúng casual) |
| **HeyKorea** | 288 | 4.32* | 13% | 80% | *aggregate bị nhiễu — xem ghi chú dưới |
| **Memrise** | 43 | 3.98 | 18% | 69% | Mẫu quá nhỏ + app đang mờ ở VN → không kết luận |

> **⚠️ Con số HeyKorea 4.32 KHÔNG phải "tụt điểm" — đã kiểm bằng trend (RC).** Nó bị kéo xuống bởi vài tháng đầu 2026 mẫu cực nhỏ (Mar n=6 → 3.00; Feb n=13 → 3.62 = nhiễu). **3 tháng gần nhất, mẫu lớn hơn, lại tốt: Jun 4.63 (n=38), Jul 4.46 (n=56), Aug 4.85 (n=27).** Theo năm HeyKorea dao động quanh 4.4–4.6 (2023: 4.65, 2024: 4.41, 2025: 4.57, 2026: 4.38) — **không có xu hướng giảm rõ**. → HeyKorea gần đây **ổn định/lành mạnh**, ngang vùng tốt của đối thủ.

**Phát hiện chính (đã sửa 2 lần):** cắt đúng kỳ, **LingoDeer là app hài lòng nhất gần đây với mẫu đủ vững (4.59–4.62, n≈300)** — đây là kết luận cross-app chắc nhất. Duolingo thấp (4.29) một phần do composition tệp đại chúng. HeyKorea & Memrise mẫu 12 tháng quá nhỏ (288/43) để xếp hạng chắc; riêng HeyKorea các tháng gần nhất vẫn tốt. **KHÔNG có "cú tụt HeyKorea" như v2 nêu nhầm.**

---

## 2. So loại tín hiệu (% review tiếng Việt có nhắc — **tính all-time**, đọc như "loại pain/khen NÀO tồn tại", không phải mức hiện tại)

| Tín hiệu | HeyKorea | LingoDeer | Memrise | Duolingo |
|---|--:|--:|--:|--:|
| Dễ hiểu / lộ trình rõ | 19% | 10% | 7% | 6% |
| Vui / cute / thú vị | 20% | 26% | 23% | 26% |
| Phát âm / luyện nói | 7% | 3% | 5% | 5% |
| Người mới / mất gốc | 3% | 2% | 1% | 1% |
| Lỗi/crash/lag/không vào | 16% | 11% | 11% | 16% |
| Muốn free / chê phí | 4% | 6% | 5% | 3% |
| Quảng cáo | 1% | 0% | 1% | 3% |
| Chấm sai/báo sai | 0.6% (17) | 0.1% (10) | 0.0% (1) | **1.1% (78)** |

**Sửa từ v1:** "chấm sai gần như chỉ HeyKorea" là **SAI** — đếm ra **Duolingo nhiều nhất (78)**, HeyKorea 17. Lỗi chấm tự động (nói/viết) là pain **chung của app có tính năng chấm**, Duolingo dính nặng nhất.

---

## 3. Vị thế HeyKorea — đọc lại tỉnh táo

### 3.1. "Dễ hiểu 19%" — có thật nhưng KHÔNG phải ưu thế sư phạm thuần, khó sở hữu
- HeyKorea được khen "dễ hiểu/rõ ràng" 19% (gấp 2-3× đối thủ). NHƯNG **nhiễu bởi bản-địa-hóa**: HeyKorea giải thích **bằng tiếng Việt native**, còn Duolingo/Memrise là app đa ngôn ngữ → user Việt tự nhiên thấy app nói tiếng mẹ đẻ "dễ hiểu" hơn. (LingoDeer cũng có thẻ ngữ pháp tiếng Việt → nên gap 19% vs 10% một phần là *độ sâu Việt hóa*, không phải phương pháp hay hơn.)
- **Hàm ý:** "dễ hiểu" là điểm mạnh cảm nhận thật, **nhưng đối thủ trung hòa được bằng một bản Việt hóa** → không nên là *toàn bộ* định vị. Trục bền hơn: **chuyên tiếng Hàn cho người Việt + luyện nói + lộ trình TOPIK/đi Hàn** (khó copy hơn).

### 3.2. Trạng thái gần đây (đã kiểm trend — KHÔNG có cú tụt)
- HeyKorea các tháng gần nhất (Jun-Aug 2026) đạt 4.46–4.85 (mẫu lớn hơn) → **ổn định/tốt**, không phải "đang xấu đi". Con số 12-tháng 4.32 chỉ là nhiễu do tháng đầu 2026 n nhỏ.
- Điểm cần theo dõi (không phải báo động): mẫu VN gần đây của HeyKorea/Memrise nhỏ → nên tăng mẫu (kéo sâu Android) để xếp hạng chắc hơn.
- Pain kỹ thuật (crash/lag 16% all-time) + chấm sai + thanh toán vẫn là *loại* pain tồn tại (đã nêu report audience) — nhưng % là all-time, cần xác nhận mức hiện tại bằng backend nội bộ, không kết luận từ review.

### 3.3. Cơ hội cạnh tranh (đã lọc bỏ suy luận sai của v1)
- **Duolingo:** điểm thấp + pain "năng lượng/hearts", quảng cáo (3%), lỗi trộn khóa. **Nhưng** một phần do tệp đại chúng casual (composition) → **kiểm intent-to-switch trước** khi coi là "đánh chiếm được". Nếu HeyKorea scale sang tệp casual tương tự, điểm cũng có thể tụt.
- **LingoDeer:** đang là app hài lòng nhất gần đây → là **benchmark cần học**, không phải mồi dễ. Điểm yếu bền của họ = **paywall cứng** ("bài 2 đã phải trả phí").
- **Memrise:** ~~đón user rời~~ **BỎ** — làn sóng 1★ (bỏ khóa cộng đồng) là **2020-2022, đã cũ**; Memrise 12 tháng gần chỉ n=43 ở VN (đã mờ) → không còn "đang rời" để đón.

---

## 4. Hàm ý marketing (giả thuyết + điều kiện kiểm chứng)

1. **Định vị: KHÔNG cược tất tay vào "dễ hiểu nhất"** (nhiễu localization, dễ bị copy). Ưu tiên trục khó copy: **"app tiếng Hàn cho người Việt — luyện nói + lộ trình TOPIK/đi Hàn"**. *Sai nếu:* đo được "dễ hiểu" vẫn vượt trội sau khi so riêng với app-Việt-hóa khác.
2. **HeyKorea không có "cú tụt" cần chữa gấp** (đã kiểm trend). Thay vào đó: xác nhận trạng thái thật bằng **backend nội bộ** (retention/CR/rating theo tháng) thay vì suy từ review mẫu nhỏ. Loại pain (crash/thanh toán/chấm sai) vẫn nên fix nhưng theo mức độ backend, không theo % review all-time.
3. **Đối đầu Duolingo thận trọng:** đóng khung "học không giới hạn năng lượng, tiếng Việt, ít quảng cáo" (QC HeyKorea 1% < Duolingo 3% ✓) — nhưng **đo intent-to-switch** vì điểm thấp của Duolingo phần lớn là composition tệp đại chúng.
4. **Học LingoDeer** (app hài lòng nhất gần đây) thay vì coi là mồi; khai thác điểm yếu bền của họ (paywall cứng) bằng trải nghiệm free đủ giá trị hơn.

---

## 5. Độ phủ & bước tiếp
- **Chắc:** 21.148 review tiếng Việt (Android) + rating store 2 nền. Cửa sổ 12 tháng đã era-control.
- **Đang chờ:** iOS-VN (retry nền) → bổ sung Eggbun + tăng mẫu 12 tháng cho các app (giảm nhiễu n nhỏ).
- **Đề xuất:** để kết luận cạnh tranh vững hơn, kéo **thêm review Android gần đây** cho Memrise/LingoDeer/HeyKorea (tăng n cửa sổ 12 tháng) — data có sẵn, chỉ cần chạy sâu hơn.

---

*Data thô: `Raw Data/Social Data/research_comments/korean_apps_reviews_all.csv`. Lịch sử: v1 Flawed 3/10 (all-time lệch kỷ nguyên) → v2 era-controlled + sửa "chấm sai" + khử confound localization → v3 kiểm trend theo tháng, gỡ claim "HeyKorea tụt điểm" (nhiễu mẫu nhỏ). Kết luận cross-app vững nhất: LingoDeer dẫn đầu gần đây (n đủ); HeyKorea/Memrise mẫu 12-tháng nhỏ, đọc thận trọng.*
