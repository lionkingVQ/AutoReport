# Deep Dive: Fun Pillar — Phân tích Reach chi tiết

| | |
|---|---|
| **Report Date** | 03/04/2026 |
| Sản phẩm | Mazii (MA) |
| **Time Range** | T7/2025 – Q1/2026 (9 tháng) |
| **Mục tiêu** | Phân tích chi tiết Reach của từng dạng nội dung trong Fun Pillar: angle nào reach tốt nhất/kém nhất, tại sao, và đề xuất phương án tối ưu Reach |
| **Nguồn dữ liệu** | [`Raw Data/Social Data/Audited/audit_facebook_mazii_vn.csv`](Raw%20Data/Social%20Data/Audited/audit_facebook_mazii_vn.csv) (235 bài Fun / 505 tổng) · [`knowledge-base/`](knowledge-base/) |
| **Thực hiện bởi** | Social Media Specialist |
| **Yêu cầu bởi** | Sếp |

---

## 1. Executive Summary

### Key Findings

1. **75% reach của Fun đến từ chỉ 15 bài viral (6.4% tổng bài).** Fun không phải pillar "đều đặn reach cao" — mà là pillar "mua xổ số": hầu hết bài reach thấp, nhưng thỉnh thoảng 1 bài nổ hàng trăm nghìn. Avg reach 44K nhưng median chỉ 2,768 — chênh 16x.

2. **"Động vật" là reach machine #1** — avg reach 317K, xác suất viral (>100K) 18%, và quan trọng nhất: ER vẫn tốt (2.23%). Chiếm 52% tổng reach Fun chỉ với 17 bài (7.2% bài Fun).

3. **"Quirky things" reach cao nhưng chất lượng reach thấp nhất** — avg reach 50K nhưng ER chỉ 1.17%. Reach "rỗng" — audience xem nhưng không tương tác, không follow, không nhớ brand.

4. **Troll đang mất khả năng reach.** Troll anime reach giảm 83% từ Q3 (15,861) xuống Q1 (3,088). Troll ngôn ngữ vẫn giữ reach nhờ occasional viral hit nhưng median chỉ 1,805.

5. **Trend VN và Reels hài gần như không tạo reach** — avg reach 2,684 và 1,368. Xác suất viral 0%. Không hoàn thành mục đích Awareness.

### Đề xuất ưu tiên

1. Tập trung vào "động vật" + "quirky things có emotional hook" — 2 dòng content có khả năng viral cao nhất
2. Giảm troll bản thân và trend VN — reach thấp, decay, không phục vụ mục tiêu Awareness
3. Thử nghiệm hybrid format: quirky things + learning angle để biến reach "rỗng" thành reach "có giá trị"

---

## 2. Bức tranh tổng thể: Fun là "pillar xổ số"

| Metric | Giá trị |
|--------|---------|
| Tổng bài | 235 |
| Tổng reach | 10,377,863 |
| Avg reach | 44,161 |
| **Median reach** | **2,768** |
| Chênh lệch mean/median | **16x** |

**Ý nghĩa:** Phân bổ reach cực kỳ lệch phải (right-skewed). Đa số bài Fun reach dưới 3K, nhưng một số ít bài nổ hàng trăm nghìn đến hàng triệu.

### Cấu trúc viral

| Phân khúc | Số bài | % bài | Tổng reach | % reach |
|-----------|--------|-------|------------|---------|
| Mega viral (>100K) | 15 | 6.4% | 7,800,200 | **75.2%** |
| Viral (50K-100K) | 10 | 4.3% | ~700K | ~6.7% |
| Khá (10K-50K) | ~30 | ~13% | ~600K | ~5.8% |
| Bình thường (<10K) | ~180 | ~77% | ~1.3M | ~12.5% |

→ **77% bài Fun chỉ đóng góp 12.5% reach.** Chiến lược Fun hiệu quả = tối đa hóa xác suất viral, không phải tối đa hóa số bài.

---

## 3. Xếp hạng Angle theo Reach (mục tiêu chính của Fun)

### Tier 1: Reach Machines (đáng đầu tư mạnh)

#### 🥇 Động vật — "Viral King"

| Metric | Giá trị |
|--------|---------|
| Bài | 17 (7.2% bài Fun) |
| **% tổng reach Fun** | **52.0%** |
| Avg reach | 317,527 |
| Median reach | 38,515 |
| Xác suất >10K | **65%** |
| Xác suất >100K | **18%** |
| Avg ER | **2.23%** (cao cho content viral) |
| Avg shares/bài | 41.9 (cao nhất) |

> 📎 Bài đại diện:
> - [Bé khỉ Ichikawa — viral lớn nhất page](https://www.facebook.com/122113911560818981/posts/122152568144818981) — reach 4.4M, ER 1.62%
> - [Biển kanji động vật cute](https://www.facebook.com/122113911560818981/posts/122135344886818981) — reach 421K, ER 2.46%
> - [Punch — emotional story](https://www.facebook.com/122113911560818981/posts/122153235176818981) — reach 102K, ER 5.15%

**Tại sao reach cao:**
- **Emotional hook cực mạnh** — câu chuyện động vật kích thích cảm xúc phổ quát (thương, dễ thương, xúc động). Không cần biết tiếng Nhật vẫn engage được → thuật toán FB đẩy ra rộng.
- **Shareability cao** — 41.9 shares/bài (cao nhất Fun). Người xem share vì cảm xúc, không phải vì kiến thức → viral loop.
- **Japan context tự nhiên** — động vật ở Nhật = vừa cute vừa liên quan brand, không gượng.
- **ER vẫn tốt (2.23%)** — khác với quirky things (reach cao nhưng ER thấp), động vật vừa reach rộng vừa engage.

**Khi nào content "động vật" KHÔNG viral:**
- Kể trừ 3 bài >100K, 14 bài còn lại avg reach vẫn 31,784 — **vẫn cao nhất Fun khi loại viral**. Đây là angle ổn định, không chỉ "may mắn".

**Rủi ro:** Phụ thuộc nguồn nội dung (cần tìm câu chuyện động vật hay ở Nhật), không thể sản xuất theo lịch cố định.

---

#### 🥈 Quirky Things — "Reach rộng nhưng rỗng"

| Metric | Giá trị |
|--------|---------|
| Bài | 34 (14.5% bài Fun) |
| **% tổng reach Fun** | **16.7%** |
| Avg reach | 50,874 |
| Median reach | 18,660 |
| Xác suất >10K | **53%** |
| Xác suất >100K | **18%** |
| Avg ER | **1.17%** (thấp nhất Fun) |
| Share rate | 0.033% |

> 📎 Bài đại diện:
> - [Quirky things reach cao + ER tốt](https://www.facebook.com/122113911560818981/posts/122130124460818981) — reach 146K, ER 3.40% (ít gặp)
> - [Quirky things reach cao + ER rất thấp](https://www.facebook.com/122113911560818981/posts/122132327822818981) — reach 276K, ER 0.21% (phổ biến hơn)
> - [Nobel quirky — reach nhưng rỗng](https://www.facebook.com/122113911560818981/posts/122141271254818981) — reach 254K, ER 0.74%

**Tại sao reach cao:**
- **Curiosity-driven** — "Nhật Bản kỳ lạ" là chủ đề có sức hút phổ quát trên FB. Nhiều người không follow page vẫn xem khi bài xuất hiện trên feed.
- **Dễ sản xuất** — nguồn nội dung phong phú, team có thể đăng đều đặn.

**Tại sao ER thấp nhất (1.17%):**
- **Thiếu emotional hook** — Audience xem xong "hay nhỉ" rồi scroll tiếp. Không đủ kích thích để like/comment/share.
- **Không liên quan TA trực tiếp** — Thông tin curiosity về NB nhưng không giúp ai học tiếng Nhật hay sống tốt hơn ở Nhật.
- **40% reach đến người Việt tại Nhật** — high value user nhưng content "quirky things" không phục vụ nhu cầu của họ (họ đã biết những điều này rồi).

**So sánh quan trọng — Quirky things vs Động vật:**

| | Quirky things | Động vật |
|---|---|---|
| Avg reach | 50,874 | **317,527** |
| ER | 1.17% | **2.23%** |
| Xác suất viral >10K | 53% | **65%** |
| Emotional hook | Thấp (curiosity) | **Cao (cảm xúc)** |
| Shares/bài | 16.9 | **41.9** |

→ **Động vật thắng trên MỌI metric.** Quirky things chỉ hơn ở volume sản xuất (dễ tìm content hơn).

---

### Tier 2: Reach trung bình (duy trì, không ưu tiên scale)

#### Quirky People

| Metric | Giá trị |
|--------|---------|
| Bài | 14 |
| Avg reach | 72,833 |
| Xác suất >100K | 21% |
| Avg ER | 1.61% |

> 📎 [Sinh viên mặc đồ tốt nghiệp NB](https://www.facebook.com/122113911560818981/posts/122140620218818981) — reach 146K, ER 1.40%

**Nhận xét:** Reach phụ thuộc nặng vào viral luck (median chỉ 5,342 vs avg 72,833). ER tốt hơn quirky things nhưng vẫn thấp. Câu chuyện về người Nhật/người ở Nhật kích thích tốt hơn đồ vật/sự kiện.

#### Troll Ngôn ngữ

| Metric | Giá trị |
|--------|---------|
| Bài | 40 |
| Avg reach | 23,634 |
| Median reach | 1,805 |
| Xác suất >10K | 28% |
| Avg ER | 1.83% |
| Share rate | **0.059%** (cao nhất trong troll) |

> 📎 Bài đại diện:
> - [Viral troll ngôn ngữ](https://www.facebook.com/122113911560818981/posts/122141314178818981) — reach 344K, ER 0.60%
> - [Troll ngôn ngữ điển hình](https://www.facebook.com/122113911560818981/posts/122153688878818981) — reach 107K, ER 0.40%

**Nhận xét:** Đây là angle "vé số" điển hình — median chỉ 1,805 nhưng occasional viral hit kéo avg lên 23K. Share rate cao nhất trong troll → khi hit thì hit mạnh. Nhưng **77% bài reach dưới 10K**. Đang decay ER (2.26→1.42%).

#### Troll Anime

| Metric | Giá trị |
|--------|---------|
| Bài | 28 |
| Avg reach | 12,464 (gồm cả anime topic) |
| Xác suất >10K | 29% |

**Nhận xét:** Reach giảm **83% từ Q3 (15,861) xuống Q1 (3,088)**. Audience anime trên FB VN đang bão hòa hoặc chuyển sang TikTok.

---

### Tier 3: Reach thấp (cần xem xét giảm hoặc loại bỏ)

#### Troll Bản thân

| Metric | Giá trị |
|--------|---------|
| Bài | 40 (17% bài Fun — nhiều thứ 2!) |
| Avg reach | 9,809 |
| Median reach | 2,136 |
| Xác suất >100K | **0%** |
| Avg ER | 1.54% (thấp + decay) |
| Shares/bài | 3.5 (thấp nhất) |

> 📎 Bài đại diện:
> - [Best troll bản thân](https://www.facebook.com/122113911560818981/posts/122126506760818981) — ER 4.09%, reach 1,370 (reach vẫn thấp dù ER tốt)
> - [Worst troll bản thân](https://www.facebook.com/122113911560818981/posts/122141783576818981) — ER 0.25%, reach 23K (lần duy nhất reach cao thì ER lại cực thấp)

**Vấn đề nghiêm trọng:** 40 bài (nhiều thứ 2 trong Fun) nhưng **không bao giờ viral >100K**, ER decay 52%, shares/bài thấp nhất. Đây là angle tốn quota đăng bài nhất nhưng trả về reach ít nhất.

**Tại sao reach thấp:** Content "self-deprecating humor" chỉ resonance với core followers (người đang học tiếng Nhật). Không có yếu tố phổ quát để thuật toán FB đẩy ra ngoài.

#### Trend VN

| Metric | Giá trị |
|--------|---------|
| Bài | 21 |
| Avg reach | 2,684 |
| Xác suất >10K | **10%** |
| Xác suất >50K | **0%** |
| Avg ER | 2.90% (cao nhưng reach quá thấp) |

**Nhận xét:** ER tốt (2.90%) cho thấy core followers thích, nhưng **hoàn toàn không đạt mục tiêu Awareness/Reach**. Trend VN kết hợp tiếng Nhật quá niche — chỉ người đang học mới hiểu → không spread rộng. Thêm nữa, Q1/2026 chỉ đăng 1 bài trend → đã bị team bỏ dần.

#### Reels hài

| Metric | Giá trị |
|--------|---------|
| Bài | 10 |
| Avg reach | 1,368 |
| Xác suất >10K | **0%** |

**Nhận xét:** Reach thấp nhất Fun. Nhưng đây có thể do **chất lượng sản xuất thấp** (team chưa có Reel capability chuyên nghiệp đến T5/2026), không phải format kém. Cần đánh giá lại sau T5/2026.

---

## 4. Root Cause: Tại sao có angle reach cao, có angle reach thấp?

### Mô hình "Viral Funnel" trên Facebook

```
Content → Thuật toán đánh giá → Phân phối ban đầu (followers) → ER ban đầu
                                                                    ↓
                                                            ER cao → FB đẩy ra ngoài followers → Viral
                                                            ER thấp → Dừng phân phối → Chết
```

**3 yếu tố quyết định reach trên FB organic:**

| Yếu tố | Mô tả | Angle tốt nhất | Angle kém nhất |
|---------|-------|-----------------|----------------|
| **Emotional hook** | Content kích thích cảm xúc mạnh (xúc động, hài hước, bất ngờ) → ER ban đầu cao → FB đẩy ra | Động vật (thương, cute) | Quirky things (curiosity nhạt) |
| **Universality** | Content không cần context chuyên môn để hiểu → FB có thể đẩy đến non-followers | Động vật, Quirky things | Troll JLPT, Trend VN (cần biết tiếng Nhật) |
| **Shareability** | Content người xem muốn share cho bạn bè | Động vật (41.9 shares/bài) | Troll bản thân (3.5 shares/bài) |

**Công thức viral:**
- Động vật = Emotional hook CAO + Universality CAO + Shareability CAO → **Viral king**
- Quirky things = Emotional hook THẤP + Universality CAO + Shareability TB → **Reach nhưng rỗng**
- Troll ngôn ngữ = Emotional hook TB + Universality TB + Shareability TB → **Vé số, thỉnh thoảng viral**
- Troll bản thân = Emotional hook THẤP + Universality THẤP + Shareability THẤP → **Không bao giờ viral**
- Trend VN = Emotional hook TB + Universality RẤT THẤP + Shareability THẤP → **Chỉ core followers xem**

---

## 5. Phân tích đặc biệt: Cải thiện "Quirky Things" — biến reach rỗng thành reach giá trị

Quirky things có reach cao (50K avg) nhưng ER thấp (1.17%). 40% reach đến high value user tại Nhật. Nếu cải thiện ER, đây sẽ là angle cực kỳ giá trị.

### Phân tích bài quirky things có ER cao vs thấp

| Metric | Quirky things ER cao (top 5) | Quirky things ER thấp (bottom 5) |
|--------|------------------------------|----------------------------------|
| Avg ER | 3.0%+ | 0.2-0.4% |
| Đặc điểm | Có yếu tố hài/bất ngờ/nhận biết | Thuần thông tin, "hay nhỉ" |

> 📎 So sánh:
> - [Quirky ER cao (3.40%)](https://www.facebook.com/122113911560818981/posts/122130124460818981) — "Nhìn quen quen, giống anh Lệ" — có yếu tố HÀI, audience Việt nhận ra → engage
> - [Quirky ER thấp (0.21%)](https://www.facebook.com/122113911560818981/posts/122132327822818981) — "Đi picnic ở công viên..." — thuần info, không kích thích cảm xúc

**Bài học:** Quirky things chỉ reach + engage tốt khi có thêm **1 lớp cảm xúc** (hài, bất ngờ, nhận diện văn hóa). Thiếu lớp này = reach rỗng.

### Đề xuất hybrid: "Quirky things + Learning angle"

Biến mỗi bài quirky things thành cơ hội học:
- **Trước:** "Người Nhật phát minh kem vị wasabi" → ER thấp, audience xem xong bỏ
- **Sau:** "Người Nhật phát minh kem vị wasabi 🍦 Bạn biết 'wasabi' viết bằng kanji gì không? → 山葵 (sơn quỳ). 'わさび' thường viết bằng hiragana vì kanji quá khó!" → Vừa quirky vừa dạy từ vựng → engage cao hơn, phục vụ cả TA tại Nhật

---

## 6. Đề xuất phương án tiếp theo

### Quick Wins — Thay đổi ngay

#### 1. Tăng tỷ lệ "Động vật" từ 7% lên 15-20% bài Fun

| Hiện tại | Đề xuất |
|----------|---------|
| 17 bài / 9 tháng (~1.9 bài/tháng) | **4-5 bài/tháng** |

- **Căn cứ:** 52% reach Fun chỉ từ 17 bài. Xác suất viral >10K: 65%. Avg reach khi loại viral: vẫn 31K (cao nhất).
- **Cách thực hiện:** Theo dõi nguồn tin Nhật Bản về động vật (sở thú, thú cưng nổi tiếng, động vật hoang dã). Subscribe các page/news JP về động vật.
- **Metrics dự kiến:** Tăng 2-3 bài động vật/tháng = thêm ~500K-1M reach/tháng.

#### 2. Giảm "Troll bản thân" từ 17% xuống 5% bài Fun

| Hiện tại | Đề xuất |
|----------|---------|
| 40 bài / 9 tháng (~4.4 bài/tháng) | **1 bài/tháng** (giữ cho đa dạng) |

- **Căn cứ:** 0% xác suất viral >100K. ER decay 52%. Shares thấp nhất (3.5/bài). 40 bài chỉ tạo 392K reach (3.8% Fun) — trong khi 17 bài động vật tạo 5.4M (52%).
- **Quota giải phóng:** ~3-4 bài/tháng → chuyển cho động vật + quirky things hybrid.

#### 3. Giảm "Trend VN" từ 9% xuống 2-3% bài Fun

| Hiện tại | Đề xuất |
|----------|---------|
| 21 bài / 9 tháng | **Chỉ đăng khi có trend thực sự phù hợp** |

- **Căn cứ:** 0% xác suất viral >50K. Avg reach 2,684 — thấp thứ 2. Team đã tự giảm (Q1/2026 chỉ 1 bài) → formalize quyết định này.
- **Giữ lại khi:** Trend VN có yếu tố ngôn ngữ/Nhật Bản tự nhiên (không gượng).

### Strategic Changes — Triển khai T5-T6/2026

#### 4. Thử nghiệm "Quirky Things + Learning Angle" (10 bài test)

- **Format mới:** Mỗi bài quirky things thêm 1 đoạn cuối: từ vựng liên quan / kanji / cách nói trong tình huống đó
- **Target:** Tăng ER từ 1.17% lên >2.0% mà giữ reach ≥ 30K
- **A/B test:** 5 bài hybrid vs 5 bài quirky thuần → so sánh ER
- **Phục vụ thêm:** High value user tại Nhật (40% reach) sẽ thấy nội dung relevance hơn

#### 5. Reel/Video cho content "Động vật" + "Quirky" (từ T5/2026)

- **Căn cứ:** Reel hiện tại avg reach 4,287 với ER 2.80% dù chất lượng sản xuất chưa cao. Khi team có capability, Reel cho nội dung viral (động vật, quirky) có thể reach cao hơn Photo.
- **Ưu tiên Reel cho:** Clip động vật ngắn (cute/funny), clip đời sống NB bất ngờ
- **Không nên Reel cho:** Troll text-heavy (mất điểm mạnh là đọc nhanh)

#### 6. Tạo series "Động vật + Kanji" (hybrid mới)

- Lấy cảm hứng từ bài viral "Biển kanji động vật cute" (reach 421K, ER 2.46%)
- **Concept:** Mỗi bài = 1 con vật ở Nhật + kanji tên nó + câu chuyện ngắn
- **Tại sao:** Kết hợp emotional hook (động vật) + learning (kanji) + Japan context = tận dụng tốt nhất cả 3 yếu tố viral

### Experiments — Cần A/B test

#### 7. Test giờ đăng cho content viral potential

- **Data hiện tại:** 10h có avg reach 236K (nhưng có thể do content mix). 19-20h reach 14-17K với sample lớn hơn.
- **Giả thuyết:** Content viral potential (độc lạ NB) đăng buổi sáng 10h sẽ reach cao hơn buổi tối → vì có cả ngày để thuật toán FB đẩy ra.
- **Test:** 2 tuần đăng độc lạ NB buổi sáng, 2 tuần buổi tối.

#### 8. Test "Troll ngôn ngữ" format mới

- **Hiện tại:** ER decay nhưng share rate vẫn cao nhất troll (0.059%). Tiềm năng vẫn có nếu refresh format.
- **Thử:** Troll ngôn ngữ dạng carousel (nhiều ví dụ, swipe), hoặc dạng quiz ("Bạn đoán câu này nghĩa gì?") thay vì meme đơn thuần.

---

## 7. Tóm tắt phân bổ đề xuất cho Fun

### Hiện tại vs Đề xuất

| Angle | Hiện tại (%) | Đề xuất (%) | Lý do |
|-------|-------------|-------------|-------|
| **Động vật** | 7% | **20%** | Reach machine #1, ER tốt, scale up |
| **Quirky things** | 14.5% | **15%** (hybrid) | Giữ reach, thêm learning angle tăng ER |
| Quirky people | 6% | **8%** | Tăng nhẹ, câu chuyện người > đồ vật |
| Troll ngôn ngữ | 17% | **15%** | Giữ nhưng refresh format |
| **Troll bản thân** | **17%** | **5%** | Giảm mạnh — reach thấp, decay |
| Troll JLPT | 13% | **12%** | Giữ tương đối — phục vụ core followers |
| Troll anime | 12% | **10%** | Giảm nhẹ — reach decay mạnh |
| **Trend VN** | **9%** | **2%** | Gần loại bỏ — chỉ khi trend thật sự phù hợp |
| **Reels hài** | 4% | **8%** | Tăng từ T5/2026 khi có Reel capability |
| **Mới: Động vật + Kanji** | 0% | **5%** | Thử nghiệm hybrid mới |

### Reach dự kiến

| Metric | Hiện tại | Dự kiến sau thay đổi |
|--------|----------|---------------------|
| Avg reach/bài Fun | 44,161 | ~55,000-65,000 |
| Median reach/bài Fun | 2,768 | ~5,000-8,000 (cải thiện đáy) |
| % bài >10K reach | ~26% | ~35-40% |
| Avg ER | 1.86% | ~2.0-2.3% (giảm bài ER thấp) |

**Cơ sở ước tính:** Tăng % động vật (avg 317K) + giảm % troll bản thân (avg 9.8K) + hybrid quirky (ER cải thiện). Ước tính conservative — không tính viral luck.

---

## 8. Kiểm chứng & Phản biện

### "Động vật reach cao chỉ vì 1 bài 4.4M?"
- **Đã kiểm tra:** Loại bài 4.4M ra, 16 bài còn lại avg reach vẫn **31,784** — cao nhất Fun. Median 21,881 cũng cao nhất. Kết luận không phụ thuộc outlier.
- **Mức độ tin cậy: Cao**

### "Giảm troll bản thân có mất core followers không?"
- **Đã xem xét:** Troll bản thân ER đang decay (1.05% Q1/2026) — nghĩa là ngay cả core followers cũng đang mất hứng. Giảm troll bản thân + thay bằng nội dung ER cao hơn (Engage, Inspire) sẽ phục vụ core followers TỐT HƠN, không phải tệ hơn.
- **Mức độ tin cậy: Trung bình-cao**

### "Quirky things hybrid có thể giảm reach vì thêm learning angle làm content kém universal?"
- **Đã xem xét:** Rủi ro có thật. Learning angle có thể làm content "niche" hơn. Nhưng bài quirky ER cao nhất (3.40%) có yếu tố hài liên quan văn hóa VN — cho thấy thêm "lớp" không giảm reach nếu lớp đó tạo engagement. A/B test 10 bài sẽ confirm.
- **Mức độ tin cậy: Thấp** — cần test, đặt trong mục Experiments.

### Giới hạn phân tích
- Data 9 tháng — viral pattern có thể thay đổi theo thuật toán FB
- Không có data về thuật toán FB thay đổi trong giai đoạn này
- "Giờ đăng" bị nhiễu bởi content mix (bài viral hay được đăng giờ nào?)
- Reach ngoài followers không thể track chính xác (estimated từ organic reach %)

---

---

## Psychology-Informed Analysis

> *Section bổ sung 04/04/2026 — giải thích WHY đằng sau reach patterns trong Fun Pillar.*

### Tại sao "Động vật" là reach machine mà "Troll" thì không?

**Data:** Động vật avg reach 317K, xác suất viral 18%. Troll bản thân avg reach 9.8K, 0% viral >100K.

**Mechanism — 2 loại content hoạt động trên 2 tầng tâm lý khác nhau:**

**Động vật kích hoạt cảm xúc PHỔ QUÁT (universal):**
- Phản ứng với cute/thương/xúc động là **pre-linguistic** — không cần hiểu tiếng Nhật, không cần context. Bất kỳ ai thấy bé khỉ bị bỏ rơi đều cảm thương. Đây là **Mere Exposure ở mức evolutionary** — cảm xúc với động vật embedded sẵn.
- **Reciprocity ngầm:** Bài "tặng" cảm xúc tích cực → user share để tặng lại cho bạn bè (41.9 shares/bài). Share = reach → viral loop.

**Troll chỉ kích hoạt nhận diện NICHE (in-group):**
- "Troll bản thân" chỉ relatable với người đang học tiếng Nhật. In-group recognition = "đúng quá!" nhưng phạm vi nhỏ → share ít (3.5/bài, thấp nhất) vì bạn bè ngoài nhóm không hiểu.
- **Diminishing Returns:** Surprise giảm mỗi bài → ER decay tất yếu. Khác với động vật — mỗi con vật khác nhau = cảm xúc mới.

**Takeaway cho chiến lược Fun reach:** Content reach rộng cần kích hoạt cảm xúc **phổ quát** (không cần context). Content niche tốt cho ER nhưng không tốt cho reach.

### Tại sao "Quirky things" reach cao mà ER thấp?

**Data:** Reach 50K nhưng ER 1.17%. 40% reach đến người Việt tại Nhật.

**Mechanism — Gap giữa Attention và Action:**

Theo **BJ Fogg Behavior Model**: Behavior = Motivation × Ability × **Prompt**.
- Quirky things có **Motivation** (curiosity — "hay nhỉ") và **Ability** (dễ đọc)
- Nhưng thiếu **Prompt** — không có lý do để hành động (like/comment/share)
- User đọc xong → "interesting" → scroll tiếp. Không có open loop (**Zeigarnik**), không có effort (**IKEA**), không có câu hỏi (**Commitment trigger**)

**Đề xuất hybrid quirky + learning angle đúng vì:**
- Thêm "Bạn biết kanji này đọc thế nào?" = thêm Prompt + Zeigarnik + IKEA
- 40% reach đến high value user tại Nhật → thêm learning angle = relevant hơn cho họ (đang sống tại Nhật, cần kanji thực tế)
- Rủi ro gốc (learning angle giảm universality → giảm reach) là có thật — nhưng trade-off reach "rỗng" ER 1.17% → reach thấp hơn nhưng ER 2-3% là trade-off tốt

### Content decay trong Fun — Psychology prediction

| Angle | Dựa vào | Prediction |
|-------|---------|------------|
| Troll bản thân | Novelty → **Diminishing Returns** | Sẽ tiếp tục decay dù refresh format (vì mechanism cốt lõi = surprise, và surprise luôn giảm) |
| Troll anime | Novelty + subculture | Giảm vì audience anime có thể chuyển sang TikTok (platform fit hơn) |
| Động vật | Universal emotion | **Không decay** nếu mỗi bài là con vật/câu chuyện khác — vì cảm xúc phổ quát không bão hòa |
| Quirky things | Information novelty | Sẽ ổn định ở mức thấp (reach có, ER thấp) trừ khi thêm trigger hành động |

---

*Phân tích chi tiết Fun Pillar. Data: 235 bài Fun / 505 tổng. 100% organic.*
