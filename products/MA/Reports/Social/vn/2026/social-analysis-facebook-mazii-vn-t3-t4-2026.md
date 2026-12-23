# Báo Cáo Phân Tích Social Media — Facebook MaziiVN
## T3/2026 vs T4/2026

---

**Report Date:** 06/05/2026
**Period:** T3/2026 (01/03–31/03) và T4/2026 (01/04–30/04)
**So sánh với:** T2/2026 (liền kỳ T3), T3/2026 (liền kỳ T4)
**Nguồn dữ liệu:** `Mazii_ FB post performance (2).xlsx` — Sheet `Data_Mazii VN` (559 rows, T7/2025–T4/2026)
**Audit file:** `Raw Data/Social Data/Audited/audit_facebook_mazii_vn_t3_t4_2026.csv`
**Sản phẩm:** Mazii (MA)
**Phân tích bởi:** Social Media Auditer + Specialist
**Yêu cầu bởi:** Social - CuongDQ

---

## 1. CẢNH BÁO DỮ LIỆU — TỈ LỆ NHÃN SAI 43.5%

> **Phát hiện quan trọng nhất trong phiên này không phải performance, mà là chất lượng data.**

Qua audit 92 bài T3+T4/2026, **40/92 bài (43.5%) có nhãn Pillar/Topic/Angle sai hoặc thiếu** so với nội dung thực tế. Đây là hệ quả trực tiếp của workflow "đăng trước, dán nhãn sau".

### Phân tích lỗi theo loại

| Loại lỗi | Số bài | % | Ví dụ |
|----------|--------|---|-------|
| **Null (chưa dán nhãn)** | 10 | 10.9% | 8 post khuyến mại và off-brand không có Pillar |
| **Pillar sai** | 17 | 18.5% | `News jp` cho story cụ bà Nhật → đúng là `Fun/f.inspire` |
| **Topic sai** | 13 | 14.1% | `f.độc lạ NB/troll bản thân` → đúng là `f.troll/troll bản thân` |
| **Angle không chuẩn/sai** | 7 | 7.6% | `2 sắc thái` (ẩn Useful content trong Fun); `reels` (format ≠ angle) |

### 5 lỗi hệ thống lặp lại nhiều nhất

1. **"troll bản thân" đặt dưới `f.độc lạ NB`** thay vì `f.troll` — lặp lại 8+ lần cả T3+T4. Làm sai toàn bộ phân tích sub-pillar Fun.

2. **Camp minigame dùng Topic của Engage** — `Camp/e.minigame` thay vì `Camp/c.minigame`. Kết quả minigame bị gắn nhầm Camp thay vì Engage.

3. **Anime content (Doraemon, Miku, Conan) vào `f.độc lạ NB`** thay vì `f.anime` — mất khả năng phân tích riêng nhóm anime.

4. **Angle "2 sắc thái"** che khuất content dạy từ vựng JP thực sự (bài reach 48K) — 1 bài Useful/48K bị tính vào Fun, làm sai avg reach cả 2 pillar.

5. **Null label cho post khuyến mại** — 4 bài Sale, 2 bài off-brand không có Pillar → phân tích Sale T3+T4 thiếu data.

### Hậu quả nếu dùng data gốc (không audit)

| Metric | Data gốc | Data đã audit | Sai lệch |
|--------|----------|---------------|----------|
| Useful avg reach T4 | 22,006 | 28,603 | +30% (do thiếu 1 bài 48K) |
| Camp posts T4 | 9 | 6 | -33% (3 bài Engage bị tính vào Camp) |
| Fun avg reach T4 | 16,772 | 14,636 | -13% (bài Useful 48K bị tính vào Fun) |
| Sale posts T3 | 3 | 5 | -40% (2 bài Sale null) |

**Khuyến nghị quy trình:** Dán nhãn Pillar/Topic/Angle trước khi đăng — hoặc tối thiểu trong vòng 24h sau khi đăng và xem analytics sơ bộ.

---

## 2. HEALTH SCORECARD — T3 vs T4/2026

| Metric | T3/2026 | T4/2026 | PoP | Nhận xét |
|--------|---------|---------|-----|----------|
| **Số bài** | 47 | 45 | -4.3% | Giữ nguyên tần suất |
| **Tổng Reach** | 410,222 | 529,355 | **+29.0%** | Cải thiện thực chất |
| **Avg Reach/bài** | 8,728 | 11,763 | **+34.8%** | Driven bởi Useful, Sale |
| **Median Reach** | 1,539 | 1,238 | -19.5% | Đa số bài vẫn thấp |
| **Avg ER** | 1.76% | 2.67% | **+51.7%** | Tháng 4 Tuần Lễ Vàng boost |
| **Median ER** | 1.19% | 1.34% | +12.6% | Base ER cải thiện nhẹ |
| **Bài >10K reach** | 9 (19%) | 9 (20%) | Ổn định | Xác suất viral không đổi |
| **Bài >50K reach** | 1 (2%) | 4 (9%) | **+300%** | T4 có nhiều outlier hơn |

### Variance Decomposition T3→T4

Tổng reach tăng **+119,133** chia thành:
- **Volume effect:** -17,456 (−2 bài × avg T3) — đăng ít hơn 2 bài
- **Rate effect:** +142,660 (+3,035 reach/bài × 47 bài T3) — **chất lượng content tăng**
- **Interaction:** -6,071

> **Toàn bộ cải thiện đến từ reach/bài tăng, không phải từ đăng nhiều hơn.** Content mix tháng 4 (Tuần Lễ Vàng + Grammar posts) đạt reach cao hơn cấu trúc T3.

---

## 3. PHÂN TÍCH THEO PILLAR

### 3.1 Content Mix (Audited)

| Pillar | T3 bài | T3% | T4 bài | T4% | Target |
|--------|--------|-----|--------|-----|--------|
| Fun | 23 | 49% | 22 | 49% | 60% BA |
| Useful | 9 | 19% | 4 | 9% | — |
| Camp | 6 | 13% | 6 | 13% | 10% Camp |
| Sale | 3+2* | 11% | 4 | 9% | 5% Sale |
| Product | 4 | 9% | 4 | 9% | — |
| Engage | 1 | 2% | 2 | 4% | 25% Eng |
| Other | 1 | 2% | 2+1* | 7% | — |
| News jp | 0 | — | 1 | 2% | — |

_*bao gồm bài null đã reclassify_

> **Engage đang thiếu trầm trọng:** 2-4% thực tế so với target 25%. T11/2025 khi Engage đạt 20% → ER toàn page đạt 4.23% (đỉnh lịch sử). T3+T4 chỉ 1-2 bài Engage.

### 3.2 Performance Per Pillar

| Pillar | T3 avg Reach | T4 avg Reach | T3 ER | T4 ER |
|--------|-------------|-------------|-------|-------|
| **Useful** | 6,563 | **28,603** | 1.10% | 1.86% |
| Fun | 14,765 | 14,636 | 1.60% | 1.61% |
| Sale | 309 | **13,300** | 0.96% | 1.11% |
| Camp | 1,010 | **4,801** | 4.15% | **9.61%** |
| Product | 546 | 921 | 1.36% | 1.21% |
| Engage | 766 | 411 | 1.70% | 2.06% |

**Điểm nổi bật:**
- **Useful reach tăng 336% T3→T4:** T3 chỉ có u.từ vựng/bộ thủ (avg 6K). T4 thêm u.ngữ pháp/phân biệt (avg 30K) và u.từ vựng/cách dùng (48K). Content dạy ngữ pháp/cách dùng expression rõ ràng hiệu quả hơn bài từ vựng đơn thuần.
- **Camp ER tăng 131%:** T4 có JLPT scholarship campaign (ER cao) thay vì chỉ minigame thông thường.
- **Sale T4 cao vì Tuần Lễ Vàng:** Post launch campaign reach 52K — 1 bài outlier kéo avg cả pillar.

### 3.3 Fun Pillar — Sub-topic Breakdown

| Sub-topic | T3 posts | T3 avg Reach | T4 posts | T4 avg Reach | T4 ER |
|-----------|----------|-------------|----------|-------------|-------|
| **f.anime** | 2* | 32,677* | 2* | 27,682* | 1.65%* |
| **f.độc lạ NB** | 9 | 22,984 | 12 | 19,098 | 1.49% |
| **f.troll** | 12 | 6,098 | 12 | 4,718 | 1.54% |
| **f.inspire** | 0 | — | 1 | 17,625 | **5.42%** |

_*Sample nhỏ (n=2), avg không ổn định_

> **f.inspire lần đầu xuất hiện T4 — ER 5.42%, cao nhất tháng.** Bài cụ bà 90 tuổi người Nhật reach 17,625 + ER 5.4% → chỉ bị nhãn sai (News jp) nên trước đây không track được.

> **f.troll decay rõ:** T3 avg 6,098 → T4 avg 4,718 (-23%). Consistent với pattern decay đã quan sát từ Q3/2025.

---

## 4. TOP POSTS & WIN PATTERNS

### Top 5 T4/2026

| # | Caption | Pillar | Reach | ER |
|---|---------|--------|-------|-----|
| 1 | CÁCH DÙNG ~が上手 VÀ ~が下手 | Useful/u.ngữ pháp | 58,457 | 1.58% |
| 2 | Thế này phải lừa lại chứ | Fun/f.troll | 57,330 | 1.47% |
| 3 | Lễ tốt nghiệp ở Kyodai mà t tưởng đi fes | Fun/f.độc lạ NB | 56,359 | 1.51% |
| 4 | Nếu Doraemon hữu duyên trùng sinh ở TQ | Fun/f.anime | 53,254 | 2.54% |
| 5 | Tuần Lễ Vàng đã đến rồi nè! | Sale/s.bổ trợ | 52,191 | 0.82% |

### Top 5 T3/2026

| # | Caption | Pillar | Reach | ER |
|---|---------|--------|-------|-----|
| 1 | Tên ga tàu Nhật Bản rất ba chấm | Fun/f.độc lạ NB | 96,307 | 0.54% |
| 2 | Lý do tóc Miku không bao giờ bị gãy rụng | Fun/f.anime | 64,444 | 2.39% |
| 3 | Huhu con ko ngờ mẹ cho nhiều z ó (meme tiền) | Fun/f.troll | 45,751 | 2.55% |
| 4 | Khi thần linh Nhật cũng không làm gì được hoàng thượng 4 chân | Fun/f.độc lạ NB | 44,077 | 1.60% |
| 5 | Khi nghệ thuật được thể hiện trên cánh đồng | Fun/f.độc lạ NB | 37,085 | 0.70% |

### Win Pattern Analysis

**Pattern 1: Useful ngữ pháp/cách dùng — Reach cao + ER cao**
- "CÁCH DÙNG ~が上手 VÀ ~が下手" → 58K reach, 1.58% ER
- "Cách nói nếu bạn muốn trông thật lấc ca lấc cấc" → 48K reach, **3.41% ER**
- Cả 2 bài đều có: (1) tiêu đề rõ ràng nêu tình huống thực tế, (2) caption giải thích ngắn gọn kèm ví dụ, (3) liên kết với cảm xúc người học (muốn nói chuyện tự nhiên).
- So với bộ thủ (avg 7K ER ~1%): ngữ pháp/cách dùng có reach gấp 4-7x.

**Pattern 2: f.anime — Ceiling cao nhưng inconsistent**
- Miku (T3): 64K, ER 2.39%
- Doraemon in China (T4): 53K, ER 2.54%
- Conan vẽ lỗi (T4): 2K, ER 0.76%
- Doraemon nặn hình (T3): 910, ER 2.09%
- Kết luận: anime content cần visual hook mạnh (character nổi tiếng + twist bất ngờ). "Miku tóc" và "Doraemon ở Trung Quốc" có twist → viral. "Conan vẽ lỗi" là fan service → thấp.

**Pattern 3: f.inspire — Xuất hiện lần đầu, tín hiệu mạnh**
- 1 bài T4: cụ bà 90 tuổi → 17K reach, **ER 5.42%** (cao nhất T4 không tính Camp)
- Cũng consistent với insight đã có: "angle inspire ổn định qua 3 quý (2.77-2.79%)" trên page Mazii chính

**Fail Pattern: f.troll decay**
- T3 avg 6,098, T4 avg 4,718 (-23%)
- Troll bản thân vẫn có thể viral (T3: bài tiền mẹ cho 45K) nhưng hit rate giảm dần
- 8 bài troll bản thân T3+T4 avg reach: ~2,500 (ngoại trừ 2 outlier)

---

## 5. ROOT CAUSE ANALYSIS

### Tại sao T4 tốt hơn T3?

**Nguyên nhân chính (verified):**
1. **Tuần Lễ Vàng đẩy Sale reach lên 52K** — event kinh doanh, không lặp lại T5 trừ khi có sale event tương đương
2. **Content Useful T4 chất lượng hơn** — từ bộ thủ (lặp lại, avg 6K) sang ngữ pháp/cách dùng (avg 30K)
3. **JLPT scholarship campaign ER cao** — người dùng engaged với cơ hội học bổng

**Nguyên nhân phụ (partial):**
4. Reclassification làm "lộ ra" 1 bài Useful 48K đang bị đếm vào Fun → không giải thích được T4 improvement hoàn toàn, chỉ ảnh hưởng avg

### Tại sao Useful T3 yếu?

5 Whys:
1. Useful T3 reach thấp (avg 6.5K) → vì chủ yếu là bộ thủ/kanji routin
2. Bộ thủ reach thấp → vì content lặp lại ("Hôm nào cũng phải học kanji"), không có hook
3. Không có hook → vì không kết nối với use case thực tế (dùng từ này khi nào? nói câu gì?)
4. Không kết nối use case → vì bài bộ thủ chỉ cung cấp flashcard knowledge, không dạy application
5. Không có application angle → thiếu một template content dạng "Khi bạn muốn nói [tình huống], dùng..."

**Bài học:** Content Useful hiệu quả nhất = Teaching expressibility, not memorization. User share khi có thể "dùng được ngay".

---

## 6. THE EVIL — PHẢN BIỆN

**Challenge 1: "Useful tăng 336% T3→T4 là real trend hay fluke?"**
- Evidence: n=4 T4 Useful, trong đó 1 bài (48K) là reclassified từ Fun. Nếu loại bài đó: avg còn 22K — vẫn tốt hơn T3 (6.5K) nhưng ít dramatic hơn.
- Verdict: Trend có thật (ngữ pháp > bộ thủ) nhưng magnitude bị phóng đại bởi 1 outlier. Cần 2-3 tháng confirm.

**Challenge 2: "Nên tăng f.anime lên 4+ posts/tháng?"**
- Evidence: T3+T4 combined có 4 bài anime: 64K, 53K, 2K, 910. Hit rate chỉ 50%.
- Counter: Anime content performance phụ thuộc vào chất lượng insight/twist, không phải volume. 4 bài thường > 2 bài tốt.
- Verdict: Không nên tăng volume blindly. Thay vào đó cần format chuẩn hóa cho anime content.

**Challenge 3: "43.5% error rate có nghĩa toàn bộ analysis cũ đều sai?"**
- Phần lớn lỗi là Topic/Angle level (không đổi Pillar). Pillar-level errors = 17/92 = 18.5%.
- Impact lớn nhất: Fun avg reach bị inflate bởi Useful content. Sale/Camp bị nhầm lẫn.
- Previous reports (full 2025-Q1/2026) dựa trên data gốc → các con số Useful, Sale, Camp cần recheck.
- Verdict: Reports phân tích Pillar-level trước đây cần đánh giá lại, đặc biệt Useful vs Fun split.

---

## 7. NEXT STEPS — T5/2026

### Priority 1: Fix Useful content (NGAY)

**Action:** Tăng Useful từ 4 → 8 posts/tháng. Ưu tiên format sau:
- `u.ngữ pháp/phân biệt`: "PHÂN BIỆT [A] VÀ [B]" — tiêu đề rõ, 2-3 cấu trúc, ví dụ thực tế
- `u.từ vựng/cách dùng`: "Cách nói [tình huống thực] bằng tiếng Nhật" — kết nối với use case hàng ngày
- **Tránh:** Format bộ thủ đơn thuần không có ứng dụng

**Target:** Avg reach Useful ≥ 25K (maintain ngưỡng T4)

### Priority 2: Tăng Engage lên 6-8 posts/tháng

**Gap hiện tại:** 2-4% thực tế so với mục tiêu 25%.
**Cơ sở:** T11/2025 Engage 20% → ER toàn page 4.23% (đỉnh). T4/2026 ER 2.67% — còn nhiều dư địa.
**Format:** 2 minigame/tháng + 1 câu hỏi/poll + 1-2 UGC repost (inspire real user stories)

### Priority 3: Test f.inspire định kỳ (2 posts/tháng)

**Cơ sở:** 1 bài T4 → 17K reach, ER 5.42%. Historical data: inspire ER ổn định 2.77-2.79% qua 3 quý (page Mazii chính).
**Format:** Câu chuyện người thật + tiếng Nhật + kết quả cụ thể (điểm JLPT, công việc, du học)

### Priority 4: Chuẩn hóa workflow nhãn content

**Vấn đề gốc rễ:** Post first, label after → 43% error rate → không track được pillar performance thực.
**Giải pháp tối thiểu:** Template đăng bài có dropdown Pillar (5 options: Fun/Useful/Engage/Sale/Product) + Topic — điền trước khi schedule.
**Metric check:** Tháng 6 so sánh label accuracy vs T3+T4.

### Priority 5: F.anime — Chuẩn hóa format, không tăng volume

**Điều kiện để bài anime reach cao:**
1. Character nổi tiếng (Doraemon, Naruto, Miku, Conan)
2. Twist/surprise element — không phải fan service thông thường
3. Liên kết với ngữ cảnh thực (Nhật Bản, học tiếng, JLPT)

**Target:** 2 posts/tháng, hit rate >50% bài >30K reach.

---

## 8. SUMMARY — KEY NUMBERS

| | T3/2026 | T4/2026 |
|--|---------|---------|
| Posts | 47 | 45 |
| Total Reach | 410K | **529K** (+29%) |
| Avg Reach/bài | 8,728 | **11,763** (+35%) |
| Avg ER | 1.76% | **2.67%** (+52%) |
| Bài >50K Reach | 1 | **4** |
| Useful avg Reach | 6,563 | **28,603** (+336%) |
| Camp avg ER | 4.15% | **9.61%** |
| **Error rate nhãn** | — | **43.5%** (T3+T4) |

**TL;DR:** T4 tốt hơn T3 thực chất (+29% reach, +52% ER), driven bởi Useful ngữ pháp và Tuần Lễ Vàng. Tuy nhiên, vấn đề nghiêm trọng hơn là 43% bài bị dán nhãn sai — ảnh hưởng toàn bộ phân tích pillar. Ưu tiên T5: tăng Useful + Engage, fix workflow nhãn.
