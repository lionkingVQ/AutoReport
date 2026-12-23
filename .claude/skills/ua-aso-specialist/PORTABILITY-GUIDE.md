# Portability Guide — Scale skill ua-aso-specialist sang project khác

> Hướng dẫn copy skill này sang project mới. SKILL.md đã product-agnostic (0 hardcode), chỉ cần setup project context chuẩn trong `knowledge-base/` + `CLAUDE.md` là skill hoạt động.

---

## Architecture portable — 2 layer

```
LAYER 1: Skill (portable, copy y nguyên)
.claude/skills/ua-aso-specialist/
├── SKILL.md                          # Generic logic, 0 hardcode
├── PORTABILITY-GUIDE.md              # File này
├── references/                       # ASO domain knowledge generic
└── scripts/                          # fetch_itunes, fetch_playstore, compare_competitors

LAYER 2: Project context (project-specific, setup riêng mỗi project)
knowledge-base/
├── data-notes/                       # Methodology + metric definitions + anomalies
├── product/                          # App info, features, pricing
├── strategy/                         # Markets, positioning, brand voice
└── insights/                         # User behavior, competitors, seasonal patterns

CLAUDE.md                             # Project instructions + §Data Registry paths
Raw Data/                             # Project data files
```

---

## Onboarding checklist — 10 bước để skill chạy trên project mới

### Bước 1: Copy skill folder

```bash
# Copy toàn bộ folder skill từ Mazii sang project mới
cp -r .claude/skills/ua-aso-specialist /path/to/new-project/.claude/skills/
```

Không sửa file nào trong `.claude/skills/ua-aso-specialist/`.

### Bước 2: Tạo `knowledge-base/data-notes/` với 3 file tối thiểu

Skill §0.0 Data Discipline Gate bắt buộc đọc các file methodology trước khi phân tích. Tối thiểu cần có:

**`knowledge-base/data-notes/metric-definitions.md`** — Định nghĩa các cột data chính:
- Cột User Ads / User Organic nghĩa gì? (install events hay DAU?)
- Cột Returning User nghĩa gì? (re-install hay active lại?)
- Cross-reference với paid ads conversion / store listing attribution

**`knowledge-base/data-notes/{attribution-platform}-methodology.md`** — Methodology của data source chính:
- ASC methodology (nếu dùng Apple Analytics)
- Play Console methodology (nếu dùng Google Analytics)
- MMP methodology (nếu dùng Appsflyer, Adjust, Singular)
- Quan trọng: **Data nguồn này có include paid traffic không?** Cách tách organic từ total.

**`knowledge-base/data-notes/pre-analysis-checklist.md`** — Checklist 7 bước bắt buộc:
- Step 0: Đọc methodology files
- Step 1: Data inventory (semantic scan Raw Data/)
- Step 2: Period length normalization
- Step 3: Anomaly scan baseline (>5× median)
- Step 4: Cross-source reconciliation
- Step 5: Definitional verification
- Step 6: Contribution attribution
- Step 7: Sanity check

**Tùy chọn thêm:** `analytical-discipline.md`, `anomalies.md`, `global.md` (gap data known).

### Bước 3: Tạo `knowledge-base/product/` với product info

File tối thiểu:
- `product/global.md` — Tên app, category, primary features, pricing model, paywall, USP

### Bước 4: Tạo `knowledge-base/strategy/` với markets + positioning

File tối thiểu:
- `strategy/markets.md` — Danh sách markets target (VN, US, JP...) + stage mỗi market (Dominant/Growth/GTM)
- `strategy/positioning-global.md` — Brand voice, competitive positioning
- (optional) `strategy/positioning-{market}.md` per market nếu có specific

### Bước 5: Tạo `knowledge-base/insights/`

- `insights/global.md` — Seasonal patterns chung, user behavior patterns
- `knowledge-base/vertical/competitors.md` — Competitor landscape của NGÀNH (tầng dùng chung, không nằm trong thư mục sản phẩm; ngành = chiều `language` của sản phẩm)
- `insights/{market}.md` per market (optional, tạo khi có insight market-specific)

### Bước 6: (Recommend) Tạo `knowledge-base/methodology/process-incidents.md`

Lưu bài học quy trình khi làm project. Skill sẽ đọc để hiểu context rules khi encounter edge case.

Skeleton:
```markdown
# Process Incidents — Bài học từ lỗi quy trình

> **Cập nhật:** [date] | **Nguồn:** [ai review]
> Lưu các incidents quy trình đã xảy ra và rule áp dụng để phòng ngừa.

## Incident #1 — [short title]
**Ngày:** [date]
**Skill:** [skill name]
**Sự việc:** [mô tả]
**Root cause:** [nguyên nhân]
**Rule áp dụng:** [rule ghi vào SKILL/reference]
**Nguyên tắc rút ra:** [generic principle]
```

### Bước 7: Cập nhật `CLAUDE.md` với §Data Registry

Ghi các data paths project sử dụng:

```markdown
## Data Registry

| Folder | Chứa gì | Format | Platforms | Period |
|--------|---------|--------|-----------|--------|
| `Raw Data/Business Metrics/...` | ... | ... | ... | ... |
| `Raw Data/UA/ASO/...` | ... | ... | ... | ... |
| ...
```

Skill §0.4a Pre-flight Data Scan sẽ semantic glob `Raw Data/**/*` — không hardcode path, nhưng có Data Registry chính thức giúp scan nhanh hơn.

### Bước 8: Setup `Raw Data/` folder structure

Skill semantic glob các pattern sau (flexible, không enforce path cứng):
- Business metrics: `**/busMetrics*`, `**/business*metrics*`
- ASO iOS: `**/App Store Connect/**`, `**/Impression/**`, `**/ProductPageView/**`, `**/Install/**`
- ASO Android: `**/Play Console/**`, `**/Store/**`, `**/Keyword/**`, `**/UTM/**`, `**/TrafficType/**`
- Keyword ranking: `**/kw*Ranking*`, `**/keyword*rank*`
- Keyword volume: `**/kw*Volume*`, `**/search*vol*`
- Competitor metrics: `**/market*share*`, `**/marketMetrics/**`
- Paid ads (chỉ đọc để tách organic, KHÔNG phân tích paid): `**/paid*ads*`, `**/asa*`, `**/fb*ads*`, `**/gg*ads*`

Project có thể dùng cấu trúc folder riêng, miễn semantic glob catch được.

### Bước 9: Test scripts — fetch_itunes.py + fetch_playstore.py

Scripts trong `scripts/` đã generic (dùng app ID + country code). Test chạy được trên app mới:

```bash
python .claude/skills/ua-aso-specialist/scripts/fetch_itunes.py --app-id [your-app-id] --country jp
python .claude/skills/ua-aso-specialist/scripts/fetch_playstore.py --package [your-package] --country jp
```

### Bước 10: Smoke test invoke skill

Invoke skill với prompt đơn giản:
```
Phân tích ASO [tên app] thị trường [market]
```

Skill sẽ:
1. Trigger §0.0 Data Discipline Gate → check đã đọc KB data-notes chưa
2. Trigger §0.1 → đọc KB strategy/product/insights
3. Hỏi user (AskUserQuestion) thông tin còn thiếu
4. Chạy Mode A workflow

Nếu skill hoạt động end-to-end → portable thành công.

---

## Residual content còn Mazii-flavored (acceptable, không blocker)

Một số **ví dụ minh họa** trong references còn reference Mazii (không phải logic hardcode):

| File | Content | Loại | Action khi scale |
|---|---|---|---|
| `references/scope-boundaries.md` | "JP T3/2026", "Migii/Todaii" trong bảng ví dụ | Illustrative | Có thể swap, không blocker |
| `references/screenshot-storytelling.md` | "Mazii - Japanese Dictionary" trong ví dụ screenshot search result | Illustrative | Có thể swap với tên app của project |
| `references/metadata-rules.md` | "Mazii: Japanese Dictionary & Kanji JLPT Study" trong ví dụ title | Illustrative | Có thể swap |
| `references/customer-journey-touchpoints.md` | "68% users JP search kanji" | Illustrative (data point) | Có thể swap hoặc giữ — reader hiểu đây là ví dụ |
| `references/execution-section-template.md` | "User TW dùng Voice Search" trong ví dụ insight | Illustrative | Có thể swap |

**Nguyên tắc:** Ví dụ minh họa có tên cụ thể giúp reader hiểu pattern nhanh hơn generic placeholder. Miễn không phải hardcode logic (if market == "JP" then...) thì OK giữ. Skill sẽ không gây action sai khi encounter project khác.

Nếu muốn tối đa cleanliness → swap ví dụ khi scale. Không cần thiết cho skill hoạt động đúng.

---

## Cấu trúc KB expected — template tối thiểu

```
knowledge-base/
├── data-notes/
│   ├── metric-definitions.md      # REQUIRED
│   ├── {platform}-methodology.md  # REQUIRED (ASC/Play Console/MMP)
│   ├── pre-analysis-checklist.md  # REQUIRED
│   ├── analytical-discipline.md   # RECOMMENDED
│   ├── anomalies.md               # RECOMMENDED (nếu có anomaly biết)
│   └── global.md                  # OPTIONAL (gap data known)
├── product/
│   └── global.md                  # REQUIRED (app info)
├── strategy/
│   ├── markets.md                 # REQUIRED
│   └── positioning-global.md      # REQUIRED
├── insights/
│   ├── global.md                  # REQUIRED
│   ├── competitors.md             # REQUIRED nếu phân tích competitor
│   └── process-incidents.md       # RECOMMENDED
└── (optional folders: actions/, frameworks/, resources/)
```

---

## Debugging khi skill không hoạt động đúng trên project mới

### Triệu chứng: Skill hỏi lại thông tin đã có trong KB

**Nguyên nhân:** KB file không đúng vị trí hoặc format.

**Fix:** Check format file KB tuân theo template H1 → blockquote → `---`. Check path chính xác `knowledge-base/strategy/markets.md` — sai hoa/thường ở phần mở rộng, hoặc thiếu dấu gạch nối trong tên thư mục, đều làm skill không đọc được.

### Triệu chứng: Skill ghi "data không có" cho data đã export

**Nguyên nhân:** Tên file data không match semantic pattern trong §0.4a.

**Fix 1:** Đổi tên file data theo convention semantic (`keyword_ranking_*.csv` thay vì `data_kwr_*.csv`).

**Fix 2:** Bổ sung pattern vào `knowledge-base/data-notes/data-registry.md` của sản phẩm để skill biết path chính thức.

### Triệu chứng: Skill compute methodology sai (VD double-process ASC)

**Nguyên nhân:** `knowledge-base/data-notes/` thiếu file methodology hoặc methodology không rõ.

**Fix:** Viết methodology file đầy đủ. Ví dụ: "ASC 4-source bao gồm paid ASA hay organic-only?" cần ghi rõ với bằng chứng reconciliation.

### Triệu chứng: Skill tràn scope sang paid

**Nguyên nhân:** User chưa nói rõ scope hoặc scope gate bị bypass.

**Fix:** Đọc `references/scope-boundaries.md` §3.3 — Specialist KHÔNG tự pointer skill khác. User phải request explicit nếu muốn mở scope.

### Triệu chứng: Report xuất ra narrative dài, không scan-able

**Nguyên nhân:** Skill không đọc `references/report-templates.md` trước khi draft.

**Fix:** Invoke lại với prompt nhấn mạnh "theo Template 4 Diagnostic trong report-templates.md".

---

## Verification — kiểm tra portability

Sau khi setup đầy đủ, verify:

- [ ] SKILL.md không chứa tên app / market cụ thể của project cũ (Mazii, JP, TW, ID...)
- [ ] `knowledge-base/data-notes/` có đủ 3 file REQUIRED
- [ ] `knowledge-base/product/global.md` có tên app + features mới
- [ ] `knowledge-base/strategy/markets.md` có markets list mới
- [ ] `knowledge-base/data-notes/data-registry.md` cập nhật paths mới
- [ ] Test fetch_itunes.py chạy OK với app ID mới
- [ ] Smoke test invoke skill → skill không hỏi lại thông tin KB đã có

Pass tất cả checkbox → skill portable thành công.

---

## Version & Support

**Skill version:** Refactored 2026-04-13 (from Mazii project)
**Tested on:** Mazii JP T3/2026 regression (score 9.8/10)
**Maintainer:** Leader MKT team — cập nhật rule khi có incident mới

Khi phát hiện issue → log vào `knowledge-base/methodology/process-incidents.md` + update rule trong SKILL/references tương ứng.
