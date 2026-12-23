# Pre-Analysis Checklist — BẮT BUỘC trước khi chạy bất kỳ phân tích YoY/PoP/decompose

> **Cập nhật:** 13/04/2026 | **Nguồn:** Các lỗi đã xảy ra phiên 13/04/2026 (Leader MKT – LuongTD)
> **BẮT BUỘC đọc + chạy checklist này TRƯỚC khi bắt đầu phân tích** User Organic / install / UA funnel / organic search decline / cross-market comparison. Bỏ qua = report sai phải viết lại.

---

## Step 0 — Đọc KB data-notes BẮT BUỘC

Trước khi đụng data, đọc 3 file:

1. **`knowledge-base/data-notes/metric-definitions.md`** — Định nghĩa BM columns (User Ads/Organic/NU/RU)
2. **`knowledge-base/methodology/asc-data-methodology.md`** — ASC 4 source, ASA separate, Institutional Purchase handling
3. **`knowledge-base/data-notes/global.md`** — Gap/quirks data known

Nếu phát hiện methodology chưa biết → hỏi user trước khi đoán.

## Step 1 — Data inventory

- [ ] Glob `Raw Data/**/*` để biết chính xác file nào có
- [ ] Identify nguồn nào answer cho câu hỏi (xem matrix trong `asc-data-methodology.md` §6)
- [ ] Nếu data không có trong project → hỏi user hoặc flag gap, KHÔNG fabricate

## Step 2 — Period length normalization

**Khi so PoP (ví dụ T2 28d vs T3 31d):**
- [ ] Raw sum so sánh sẽ méo do số ngày khác nhau → PHẢI normalize daily avg
- [ ] Hoặc pro-rate: `T3_adjusted = T3_sum × (28/31)` khi so với T2
- [ ] Ghi rõ methodology trong report header

**Khi so YoY (T3/2026 31d vs T3/2025 31d):**
- [ ] Cùng độ dài → raw sum so sánh OK
- [ ] Nhưng vẫn check: có leap year không? (2024 29d Feb, 2025/26 28d Feb)

## Step 3 — Anomaly scan (BẮT BUỘC cho YoY analysis)

**Trước khi dùng bất kỳ kỳ nào làm baseline, scan daily data để phát hiện anomaly:**

### Script pattern:
```python
# Cho mỗi market × platform × metric:
median = df['metric'].median()
anomaly_days = df[df['metric'] > 5 * median]
# Nếu có → investigate
```

### Thresholds:
- **>5× median** = anomaly nặng, almost certainly artifact (institutional purchase, system spike, data bug)
- **3–5× median** = đáng investigate, có thể là event thật hoặc artifact
- **2–3× median** = biến động mạnh, check seasonal/event context

### Anomaly đã phát hiện trong project (tính đến 13/04/2026):

| Market × Platform | Date | Metric | Ratio | Action |
|---|---|---|---:|---|
| **JP iOS BM** | 2025-03-04 | User Organic = 10.389 | **48,8× median** | Subtract ~10.176 khi so YoY T3 |
| US iOS BM | 2025-03-31 | User Organic = 174 | 8,7× | Subtract ~156 khi so YoY T3 |
| US iOS BM | 2025-12-31, 2025-04-01, 2025-04-28 | User Organic spike | 5–20× | Ngoài T3 nhưng cần check nếu analyze period khác |

### Checklist anomaly scan:
- [ ] Load daily data cho baseline period (2025 YoY, hoặc kỳ trước PoP)
- [ ] Compute median + check percentile 95/99
- [ ] List days > 5× median
- [ ] Với mỗi anomaly: (a) ghi lại, (b) investigate nguyên nhân, (c) decide trừ hay giữ
- [ ] Nếu trừ: document rõ adjustment trong report với ngày + giá trị + lý do

## Step 4 — Cross-source reconciliation (BẮT BUỘC khi dùng nhiều nguồn)

Khi phân tích UA organic, thường có 3 nguồn khác nhau:
- BM (MMP attribution)
- ASC 4-source / Play Console (store-level attribution)
- Paid Ads (ad platform conversion)

### Check:
- [ ] BM `User Ads` ≈ sum paid ads conversion? (nếu lệch >5% → data issue)
- [ ] BM `User Organic` vs ASC/Play Console store total: gap hợp lý? (có thể do Institutional, MMP stricter, re-install definition)
- [ ] Nếu 2 nguồn conflict về TREND (BM giảm mà ASC tăng hoặc ngược lại) → STOP, investigate trước khi conclude

## Step 5 — Definitional verification (metric nghĩa gì?)

- [ ] "User Organic" = install events organic (KHÔNG phải DAU)
- [ ] "Returning User" = re-install (KHÔNG phải user cũ active lại)
- [ ] "Install" trong ASC = total downloads including re-download
- [ ] "Install" trong Play Console Store = first-install via store page only
- [ ] Nếu câu hỏi user dùng từ mơ hồ ("retention", "organic", "new user") → hỏi rõ trước khi analyze

## Step 6 — Contribution attribution (decompose correctly)

Khi phân tích "X tăng/giảm thì source nào đóng góp bao nhiêu":

- [ ] Tổng Δ = sum(Δ source) — check số khớp, nếu không khớp → có source ẩn hoặc tính sai
- [ ] % contribution = Δ source / Tổng Δ (có thể âm nếu source dương offset một phần)
- [ ] Với market có 2 decomposition (theo source × theo platform) → chỉ dùng 1 decomposition cho 1 câu hỏi, không mix

## Step 7 — Sanity check before writing report

Trước khi viết, kiểm tra:

- [ ] % change match khi compute lại từ raw numbers
- [ ] Tổng sum match (Branded + Generic + Other = Total)
- [ ] Không có số giảm 50%+ without explanation
- [ ] Không attribute causation cho correlation
- [ ] "Anomaly detected" ở Step 3 đã được xử lý chưa?

## Lessons learned từ errors 13/04/2026 (phiên Leader MKT – LuongTD)

### Lỗi 1: Nhầm "User Organic" với "DAU Organic"
- **Triệu chứng:** Diagnosis "83% sụt User Organic là retention" — sai.
- **Đúng:** User Organic = install events, "retention" là metric khác.
- **Phòng ngừa:** Step 5 — đọc definition file trước khi analyze.

### Lỗi 2: Trừ ASA khỏi ASC
- **Triệu chứng:** Báo cáo "StoreSearch Organic JP iOS −22,8% YoY" trong khi thực tế +5,6%.
- **Đúng:** ASC 4-source đã organic, ASA hoàn toàn tách riêng.
- **Phòng ngừa:** Step 0 — đọc `asc-data-methodology.md` trước.

### Lỗi 3: Dùng T3/2025 BM làm baseline YoY mà không scan anomaly
- **Triệu chứng:** JP iOS YoY báo −67,8% — thực tế chỉ −18,3% sau khi loại institutional spike 2025-03-04.
- **Đúng:** Scan daily anomaly trước, adjust baseline.
- **Phòng ngừa:** Step 3 — anomaly scan bắt buộc.

### Lỗi 4: Không normalize period length PoP
- **Triệu chứng:** So T3 (31d) với T2 (28d) bằng raw sum → drop T3 bị underestimate.
- **Đúng:** Daily avg hoặc pro-rate.
- **Phòng ngừa:** Step 2 — normalize period.

### Lỗi 5: Không đọc data registry trong CLAUDE.md trước khi phân tích
- **Triệu chứng:** Hỏi "data institutional có trong project không?" trong khi đã có trong BM daily (dạng spike).
- **Đúng:** Scan daily trước khi nói "data không có".
- **Phòng ngừa:** Step 1 + Step 3 — data inventory + anomaly scan.
