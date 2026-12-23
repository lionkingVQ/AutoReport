# Data Discipline — Pre-flight Scan & Methodology Reading

> Reference cho ua-aso-specialist khi chuẩn bị data để phân tích. Đọc trước khi đụng bất kỳ data set nào (BM, ASC, Play Console, Market Metrics).

---

## 1. Pre-flight Gate — BẮT BUỘC trước khi phân tích

Gate này **forcing function** — skip = report sai phải viết lại.

### Step 0 — Đọc methodology KB

Project phải có `knowledge-base/data-notes/` với các file methodology. Glob toàn bộ và đọc:

```
knowledge-base/data-notes/**/*.md
```

Các file tối thiểu dự kiến có:
- `metric-definitions.md` — Định nghĩa column data platform (VD BM User Ads/Organic = install events hay DAU?)
- `asc-data-methodology.md` (hoặc equivalent) — Methodology của data source chính (ASC/Play Console/MMP)
- `pre-analysis-checklist.md` — Checklist chung
- `global.md` — Gap/quirks data known, anomaly list

**Nếu project KHÔNG có data-notes** → AskUserQuestion user để xác nhận methodology trước khi assume default.

### Step 1 — Data inventory semantic scan

Khi cần data X, **KHÔNG trỏ thẳng path cụ thể** (sẽ fail khi tên file đổi). Thay vào đó semantic glob:

```
1. Identify semantic keywords liên quan data cần
   VD: keyword ranking → ["kw", "keyword", "rank", "ranking", "serp", "position"]
2. Glob Raw Data/**/*{keyword}* cho từng pattern — case-insensitive
3. Inspect header file match để confirm đúng data cần
4. Chỉ ghi "data gap" SAU KHI tất cả semantic patterns đều miss
```

**Bảng semantic patterns chung — ASO domain:**

| Cần data gì | Semantic keywords glob |
|---|---|
| Keyword ranking (SERP position theo time) | `kw`, `keyword`, `rank`, `ranking`, `serp`, `position` |
| Keyword search volume | `kw`, `keyword`, `search`, `volume`, `vol`, `searchvol` |
| Competitor metrics (DL, revenue) | `competitor`, `market share`, `share`, `sensor` |
| Impression/PPV/Install per source iOS | `impression`, `impr`, `ppv`, `productpageview`, `install`, `download`, `storesearch`, `browse`, `appreferrer`, `webreferrer` |
| Play Console store/keyword/UTM | `store`, `keyword`, `utm`, `traffic`, `play console`, `adr`, `android` |
| Paid Ads | `paid`, `ads`, `asa`, `search ads`, `conversion`, `spend` |
| Business metrics | `busmetrics`, `business`, `metrics`, `user`, `organic`, `ads`, `revenue` |
| Retention / cohort | `retention`, `cohort`, `d1`, `d7`, `d30`, `dau`, `active user` |
| Reviews / ratings | `review`, `rating`, `star`, `sentiment` |

**Project-specific path registry** (`knowledge-base/data-notes/data-registry.md` của sản phẩm đang xét): nếu sản phẩm có registry chính thức, tham chiếu nhưng vẫn semantic scan để catch file mới/file đổi tên.

### Step 1b — Tree inspection BẮT BUỘC trước khi claim "data gap" / "structural limit"

Semantic glob đôi khi vẫn miss nếu keyword không match. Forcing function bổ sung:

**Trước khi viết bất kỳ section decompose/funnel/source breakdown nào:**

1. `ls` root folder của domain data liên quan (VD `Raw Data/UA/ASO/Play Console/`, `Raw Data/UA/ASO/App Store Connect/`) — list ALL subfolder
2. Với mỗi subfolder phát hiện, `ls` tiếp để biết file pattern có mấy loại source/dimension
3. Inspect header 1-2 file đại diện để hiểu: per-market hay aggregate, daily hay total
4. CHỈ SAU khi tree inspect đầy đủ mới được claim "có data X" hoặc "không có data Y"

**Anti-pattern phải tránh:**
- ❌ "Data structural limit — TrafficType aggregate all markets, không decompose được" (khi chưa `ls` Play Console tree)
- ❌ "Aggregate data không decompose per-country" (khi chưa check source có file per-country hay không)
- ❌ Claim decompose constraint dựa trên assumption về structure, không dựa trên file thực tế trong project

Nếu phát hiện subfolder chưa inspect giữa chừng viết report → **DỪNG**, inspect trước khi tiếp tục.

### Step 2 — Period length normalization

**Khi so PoP (period-over-period):**
- Nếu khác độ dài (VD T2 28d vs T3 31d) → PHẢI normalize
- Options: daily avg, hoặc pro-rate: `T_current_adjusted = T_current_sum × (days_prev / days_current)`
- Ghi methodology trong report header

**Khi so YoY:**
- Cùng độ dài → raw sum OK
- Check leap year (Feb có 28 hay 29 ngày?)

### Step 3 — Anomaly scan BẮT BUỘC cho baseline

**Trước khi dùng bất kỳ kỳ nào làm baseline, scan daily:**

```python
# Cho mỗi market × platform × metric:
median = df['metric'].median()
anomaly_days = df[df['metric'] > 5 * median]
```

**Thresholds:**
- `>5× median` = anomaly nặng, almost certainly artifact (institutional purchase, system spike, data bug)
- `3–5× median` = đáng investigate
- `2–3× median` = biến động mạnh, check context seasonal/event

**Xử lý khi có anomaly:**
1. Ghi lại day + value + ratio
2. Investigate nguyên nhân (institutional dump, event, competitor, data bug)
3. Decide trừ hay giữ
4. Nếu trừ: document rõ adjustment trong report với ngày + giá trị + lý do

**Anomaly đã biết của project:** xem `knowledge-base/data-notes/global.md` hoặc equivalent.

### Step 4 — Cross-source reconciliation

Khi phân tích UA/install, thường có 3 nguồn:
- BM / MMP attribution
- Store-level attribution (ASC / Play Console)
- Paid Ads platform conversion

**Check:**
- BM `User Ads` ≈ sum paid ads conversion? (lệch > 5% → data issue)
- BM `User Organic` vs ASC/Play Console store total: gap hợp lý?
- Nếu 2 nguồn conflict về TREND → STOP, investigate trước khi conclude

### Step 5 — Definitional verification

Trước khi dùng metric:
- Đọc `metric-definitions.md` (hoặc equivalent) để confirm nghĩa
- Nếu câu hỏi user dùng từ mơ hồ ("retention", "organic", "new user") → hỏi rõ trước khi analyze
- Column name ≠ definition. Ví dụ: `User Organic` có thể là install events organic (không phải DAU organic)

### Step 6 — Contribution attribution

Khi phân tích "X tăng/giảm thì source nào đóng góp bao nhiêu":
- Tổng Δ = sum(Δ source) — check số khớp
- % contribution = Δ source / Tổng Δ (có thể âm nếu source dương offset)
- Nếu market có 2 decomposition (theo source × theo platform) → chỉ dùng 1 cho 1 câu hỏi

**Tỉ số tổng hợp (CR, PPV rate, ARPPU blended) — PHÂN RÃ theo source/segment TRƯỚC khi tìm nguyên nhân:**
- Khi source-mix méo thì số blended vô nghĩa: một source có impression lớn nhưng 0 install (vd iOS Browse) pha loãng mẫu số, CR blended nhảy theo mix chứ không theo chuyển đổi thật. Đi tìm "vì sao CR giảm" trên số blended = tìm nguyên nhân cho một artifact → **KHÔNG báo CR blended khi mix méo**.
- Thứ tự: (1) phân rã theo source, xác định source nào THỰC SỰ chuyển đổi → (2) tách **Mix vs Rate**: ΔInstall = Δimpr × CR_cũ (volume) + ΔCR × impr_mới (rate), nói rõ mỗi phần bao nhiêu % → (3) chỉ đọc CR trên source có chuyển đổi, loại source 0-install khỏi mẫu số → (4) root đã rõ theo data thì mới xét hỏi user (báo số gộp rồi mở hỏi nguyên nhân ngay = hỏi trên nền chưa phân rã, vi phạm P0.3 trong `CLAUDE.md`).
- Ca thật (JP iOS, tuần 08–14/07/2026 — `products/MA/Reports/ASO/jp/2026/07/jp_aso_ios_20260716_organic-health-review_2026-07-w2.md`, mục 2 "Theo Source Type"): Browse 53% impression / 0 install → CR blended ≈ 1,2% (760 / 62.999) vô nghĩa; chỉ StoreSearch (97% install) đọc được, CR 2,49%. YoY −273 install = +458 (impression +45%) − 731 (CR 4,95% → 2,49%) → thuần vấn đề chuyển đổi; nguyên nhân CR giảm là phần báo cáo đó chưa phân định.
- Caveat Browse 0-install khi trình bày report đã có ở `report-templates.md` (mục "Note (cuối report)" → "Caveat data"); Step này lo phần PHÂN RÃ, không lặp lại.

### Step 7 — Sanity check before writing

- [ ] % change match khi compute lại từ raw numbers
- [ ] Tổng sum match (Branded + Generic + Other = Total)
- [ ] Không có số giảm 50%+ without explanation
- [ ] Không attribute causation cho correlation
- [ ] Anomaly đã xử lý

---

## 2. Anti-patterns cần tránh

**❌ "Data cần 3rd-party tool"** mà chưa semantic scan Raw Data/
- Đúng: glob tất cả semantic pattern trước → chỉ kết luận 3rd-party cần sau khi all miss

**❌ Hardcode path trong checklist** (VD `Raw Data/BM/{market}.xlsx`)
- Đúng: semantic glob — resilient khi tên folder/file đổi

**❌ "Data gap" vì chỉ glob subfolder quen thuộc**
- Đúng: glob `Raw Data/**/*` toàn tree

**❌ Double-process data đã clean**
- VD đúng: BM `User Organic` = Tổng − Ads (đã loại paid sẵn) → KHÔNG trừ ASA thêm khỏi BM Organic
- ⚠️ Chuẩn hiện tại = file API `*_api_*.csv` **đã organic-only** (ASA loại sẵn ở nguồn) → **dùng trực tiếp, KHÔNG trừ ASA** (trừ ASA khỏi file API = đếm thiếu, ra âm ở TW). CHỈ file Pháp cũ `*_2025_Q1-2026.csv` mới GỒM ASA → nếu buộc dùng thì organic real = `ASC − ASA`. Chi tiết: KB `asc-data-methodology.md` §1.1 + §2.
- Đọc methodology file trước khi transform

**❌ Dùng baseline year mà không scan anomaly**
- Institutional spike có thể lệch YoY nhiều chục %

**❌ Cross-source conflict về trend mà vẫn conclude**
- 2 nguồn khác trend = red flag, investigate root cause trước

---

## 3. Action-ready checks

Trước khi đụng data:
- [ ] Đã glob `knowledge-base/data-notes/**/*.md` và đọc?
- [ ] Đã scan Raw Data/ theo semantic pattern, KHÔNG hardcode path?
- [ ] Đã run anomaly scan nếu YoY analysis?
- [ ] Period length đã normalize nếu khác độ dài?
- [ ] Đã verify metric definition?
- [ ] Cross-source reconciliation pass?
