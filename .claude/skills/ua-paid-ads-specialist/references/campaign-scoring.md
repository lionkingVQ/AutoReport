# Campaign Scoring System — 100 điểm, 8 dimensions

> Reference cho UA Paid Ads Specialist khi chấm điểm và đánh giá hiệu suất campaign theo 8 dimensions.

---

## Tổng quan

| # | Dimension | Trọng số | Điểm tối đa |
|---|-----------|---------|-------------|
| 1 | CPI Efficiency | 20% | 20 |
| 2 | Yield Performance (IPM / theo objective) | 10% | 10 |
| 3 | CR Performance | 10% | 10 |
| 4 | Creative Health | 15% | 15 |
| 5 | Budget Efficiency | 15% | 15 |
| 6 | Post-install Quality | 15% | 15 |
| 7 | A/B Testing Activity | 10% | 10 |
| 8 | Scaling Readiness | 5% | 5 |

---

## Rubric chi tiết

### 1. CPI Efficiency — 20 điểm

| Điểm | Tiêu chí |
|------|---------|
| 17-20 | CPI dưới target ≥10%, trend ổn định hoặc giảm, tất cả markets đạt |
| 13-16 | CPI đạt target (±10%), trend ổn định |
| 9-12 | CPI vượt target 10-30%, hoặc 1-2 markets vượt target |
| 5-8 | CPI vượt target 30-50%, trend tăng dần |
| 0-4 | CPI vượt target >50%, hoặc không có target rõ ràng |

So sánh CPI cần normalize theo:
- Market (JP CPI 5-10x VN là bình thường)
- Season (Q4 CPI tăng 30-80% là bình thường)
- Platform (ASA CPI thường cao hơn UAC nhưng quality cao hơn)

### 2. Yield Performance — 10 điểm (IPM cho install; chỉ số dẫn theo objective cho non-install)

Chấm bằng **chỉ số dẫn đúng objective** (xem `meta-ads.md` §Ma trận chỉ số theo objective): campaign install = **IPM**; traffic = cost per link click; engagement = CPE; video view = hook/hold; ASA = TTR + Install/Impr. **KHÔNG chấm campaign install bằng CTR** (đo thật: xếp hạng theo CTR cho thứ tự gần như ngược IPM/CPI — `meta-ads.md` Bước 5).

| Điểm | Tiêu chí |
|------|---------|
| 9-10 | Chỉ số dẫn trên self-benchmark ≥20%, trend ổn định |
| 7-8 | Đạt self-benchmark, không giảm |
| 5-6 | Dưới self-benchmark nhưng trong biên chấp nhận (±20%) |
| 3-4 | Dưới self-benchmark >20% **within-placement** (đã loại trừ mix shift), có dấu hiệu creative fatigue |
| 0-2 | Yield thấp trên phần lớn creative material (vượt cổng chi phí) |

Benchmark: dùng **số đo thật của chính account** per market × platform × placement — số hiện hành ở `knowledge-base/insights/paid-ads-benchmarks.md` (tự sinh bởi `scripts/paid_benchmarks_build.py`, tính lại mỗi kỳ). KHÔNG dùng benchmark ngành generic. Blended giảm mà within-placement phẳng = mix shift → chấm theo within, flag placement ở dimension 5.

### 3. CR Performance — 10 điểm

| Điểm | Tiêu chí |
|------|---------|
| 9-10 | CR trên benchmark ≥20%, store listing tối ưu |
| 7-8 | CR đạt benchmark |
| 5-6 | CR dưới benchmark nhưng trend cải thiện |
| 3-4 | CR dưới benchmark, không cải thiện, mismatch ad→store |
| 0-2 | CR rất thấp, store listing có vấn đề rõ ràng |

Benchmark:
- **Meta/TikTok: CR click→install phải tính bằng LINK CLICK** (`ctr_link` / file placement), KHÔNG bằng `clicks` all (Meta lệch 2,4-91×) — CR tính từ clicks-all là số vô nghĩa, không chấm
- ASA: dùng benchmark đo thật theo `loai_campaign` trong `apple-search-ads.md` §Benchmark (Install/Impr — KHÔNG dùng tap→install cho Brand/JLPT vì attribution >100%)
- Số ngành chỉ để tham khảo khi chưa có lịch sử: Meta → Store 15-30%, TikTok → Store 10-25%

### 4. Creative Health — 15 điểm

| Điểm | Tiêu chí |
|------|---------|
| 13-15 | ≥3 winning creatives đang active, refresh <14 ngày, đa dạng format (video+image+carousel), không creative nào >30% tổng spend |
| 10-12 | 2 winning creatives, refresh <21 ngày, ít nhất 2 formats |
| 7-9 | 1 winning creative, phụ thuộc quá nhiều vào 1 creative (>50% spend) |
| 4-6 | Không có winning rõ ràng, creative cũ >30 ngày, 1 format duy nhất |
| 0-3 | Tất cả creative performance kém, không refresh, no winners |

### 5. Budget Efficiency — 15 điểm

| Điểm | Tiêu chí |
|------|---------|
| 13-15 | Spend rate 90-100% daily budget, phân bổ cross-platform theo marginal CPI, không platform nào under/over-spend >20% |
| 10-12 | Spend rate 80-90%, phân bổ hợp lý nhưng 1 platform hơi lệch |
| 7-9 | Under-spend 20-40% (bid quá thấp) hoặc over-concentrate 1 platform >70% |
| 4-6 | Under-spend >40%, hoặc đổ hết budget vào 1 platform mà CPI cao |
| 0-3 | Budget allocation không có logic, không theo data |

### 6. Post-install Quality — 15 điểm

| Điểm | Tiêu chí |
|------|---------|
| 13-15 | D1 retention từ paid ≥25%, LTV:CAC >3:1, payback <60 ngày |
| 10-12 | D1 retention 20-25%, LTV:CAC 2-3:1 |
| 7-9 | D1 retention 15-20%, LTV:CAC 1-2:1, payback 60-90 ngày |
| 4-6 | D1 retention <15%, LTV:CAC <1 (đang lỗ), nhiều install nhưng churn nhanh |
| 0-3 | Không track post-install metrics, hoặc data cho thấy install quality rất kém |

Nếu không có post-install data: hỏi user. Nếu user không có → chấm dimension này 5/15 (trung bình) và ghi [HYPOTHESIS — thiếu post-install data].

### 7. A/B Testing Activity — 10 điểm

| Điểm | Tiêu chí |
|------|---------|
| 9-10 | ≥2 tests/tháng, hypothesis rõ ràng, statistical significance đạt, learnings applied |
| 7-8 | 1 test/tháng, kết quả đo được |
| 5-6 | Có test nhưng không regular, hoặc kết luận thiếu statistical rigor |
| 3-4 | Test hiếm khi, hoặc test random không hypothesis |
| 0-2 | Không A/B test, chạy 1 version duy nhất |

### 8. Scaling Readiness — 5 điểm

| Điểm | Tiêu chí |
|------|---------|
| 5 | Có ≥3 winning creatives sẵn sàng scale, audience headroom (lookalike chưa cạn), budget flexible |
| 3-4 | Có creative win nhưng audience hơi hẹp, hoặc budget cần approval |
| 1-2 | Chỉ 1 creative win, audience gần cạn, budget locked |
| 0 | Không sẵn sàng scale — cần fix trước |

---

## Xếp hạng

| Score | Hạng | Ý nghĩa |
|-------|------|---------|
| 85-100 | **S** | Elite — maximize, maintain + innovate |
| 70-84 | **A** | Strong — fine-tune, focus efficiency |
| 55-69 | **B** | Average — cơ hội cải thiện rõ, prioritize dimensions yếu nhất |
| 40-54 | **C** | Below Average — overhaul cần thiết |
| <40 | **D** | Critical — review toàn diện urgently |

## Cách dùng

1. Chấm mỗi dimension theo rubric → Raw score X/max
2. Tổng = Σ raw scores = Campaign Health Score /100
3. Ghi vào Executive Summary của report
4. So sánh liền kỳ: Score tháng này vs tháng trước → cải thiện hay giảm?
5. Dimensions yếu nhất = ưu tiên action plan

## Khi thiếu data cho 1+ dimensions

- Chấm dimension đó ở mức trung bình (50% max score)
- Ghi rõ [HYPOTHESIS — thiếu data: tên data cần]
- Tính biên dao động: giả định dimension thiếu đạt min vs max → range ±X điểm
- Executive Summary ghi: "Score ước tính: XX/100 ± Y điểm (thiếu data dimension Z)"

---

## Maturity Weighting — Điều chỉnh theo tuổi campaign

Campaign mới (<30 ngày) chưa đủ data cho một số dimensions. Điều chỉnh weight:

| Dimension | Campaign <30 ngày | Campaign 30-90 ngày | Campaign >90 ngày |
|-----------|-------------------|--------------------|--------------------|
| CPI Efficiency | 20% (giữ nguyên) | 20% | 20% |
| Yield Performance | 10% (giữ nguyên) | 10% | 10% |
| CR Performance | 10% (giữ nguyên) | 10% | 10% |
| Creative Health | 10% (↓ từ 15%) | 15% | 15% |
| Budget Efficiency | 10% (↓ từ 15%) | 15% | 15% |
| Post-install Quality | 5% (↓ từ 15%) | 10% (↓ từ 15%) | 15% |
| A/B Testing Activity | 10% (giữ nguyên) | 10% | 10% |
| Scaling Readiness | **15%** (↑ từ 5%) | 10% (↑ từ 5%) | 5% |

**Lý do**: Campaign mới cần đánh giá scaling readiness cao hơn (có tiềm năng không?), trong khi post-install quality cần thời gian tích lũy data.

Khi dùng maturity weighting: ghi rõ trong report "Score dùng maturity-adjusted weights (campaign <30 ngày)" để tránh so sánh sai với campaign mature.

---

## Regression Detection — Phát hiện campaign tụt hạng

Khi score giảm >15 điểm MoM (ví dụ: 75 → 58):

1. **Auto-flag**: Ghi trong report "⚠️ Campaign Health Score giảm [X] điểm MoM"
2. **Root cause check**: Xem dimension nào giảm nhiều nhất → focus diagnostic ở đó
3. **Priority order**: CPI Efficiency → Creative Health → Post-install Quality (đây là 3 dimensions thường gây regression lớn nhất)

| Pattern regression | Likely cause | Action đầu tiên |
|-------------------|-------------|-----------------|
| CPI tăng + IPM giảm **within từng placement** | Creative fatigue | Refresh creative (xem SKILL.md section 2) |
| CPI tăng + IPM within phẳng, mix dịch placement | Mix shift (Advantage+/UAC tự dịch impression) | Đọc shift-share; cân nhắc campaign khoá placement |
| CPI tăng + IPM ổn (CPM tăng) | Audience saturation hoặc competition tăng | Check saturation signals (section 14) |
| Post-install quality giảm | Audience mismatch (scaling quá nhanh) | Review targeting, check traffic quality signals (section 16) |
| A/B Testing giảm | Team không test, hoặc test inconclusive | Schedule tests, review hypothesis quality |

---

## Triage Guide cho D-tier Campaigns (<40 điểm)

Campaign D-tier cần quyết định: kill, freeze, hay rehaul? Decision tree:

```
Campaign score <40
│
├── CPI > 2x target + Post-install quality <5/15?
│   └── YES → KILL. Campaign không salvageable ở mức chi phí hiện tại.
│       Reallocate budget sang campaign khác.
│
├── CPI > 2x target nhưng Post-install quality OK (≥7/15)?
│   └── → FREEZE. Pause campaign, giữ data. Có thể restart với creative + targeting mới.
│       Viết brief cho creative refresh trước khi restart.
│
├── CPI đạt/gần target nhưng Creative Health + Budget Efficiency thấp?
│   └── → REHAUL. Campaign có tiềm năng nhưng execution kém.
│       Action: refresh creative, fix budget allocation, restart A/B testing.
│       Timeline: 2 tuần rehaul → re-score.
│
└── Score <40 vì thiếu data (nhiều dimensions = HYPOTHESIS)?
    └── → Thu thập data trước khi quyết định. Chạy thêm 1-2 tuần ở budget thấp,
        thu đủ data cho scoring chính xác hơn, rồi re-score.
```

**Rule**: Không kill campaign dựa trên score thiếu data. Kill chỉ khi có đủ evidence (≥5 dimensions chấm bằng actual data).
