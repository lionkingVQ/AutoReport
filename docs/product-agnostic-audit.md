# Audit Product-Agnostic — Toàn repo (tầng generic)

> **Cập nhật:** 02/08/2026 | **Phân tích bởi:** Claude | **Yêu cầu bởi:** Leader MKT - LuongTD
> Trả lời câu hỏi: phần nào của repo CHƯA đáp ứng tuyên bố product-agnostic trong CLAUDE.md ("mọi skill/pipeline/framework chạy cho bất kỳ sản phẩm cùng mô hình; thông tin product-specific nằm trong knowledge-base/, KHÔNG trong skill/script").
> **Kế hoạch hành động tách riêng:** [plan-product-agnostic-migration.md](plan-product-agnostic-migration.md) — **đã thi hành 02/08/2026**, xem §0 của file đó.
> ⚠️ **File này mô tả hiện trạng TRƯỚC khi sửa (02/08 sáng).** Số hiện tại: `python scripts/agnostic_census.py`. Phần lớn finding nghiêm trọng ở §1 và toàn bộ con trỏ gãy ở §2.4 đã được xử lý — giữ nguyên văn ở đây làm dấu vết đối chiếu.

**Ba lượt quét đã hợp nhất trong file này:**

| Lượt | Ngày | Phạm vi | Độ sâu | Kết quả |
|---|---|---|---|---|
| **A — quét rộng** | 30/07/2026 | Toàn repo, 9 tầng generic (~460 file) | Bề mặt — 9 agent chia tầng, 1 lượt | ~90 file có finding: 23 nghiêm trọng / ~45 trung bình |
| **B — quét sâu** | 02/08/2026 | 2 vùng: `ua-paid-ads-specialist` + `designer-aso` (60 file) | Sâu — 9 agent đọc trọn từng file + 9 phản biện + The Evil | 105 finding: 5 nghiêm trọng / 44 trung bình / 56 nhẹ |
| **C — census token** | 02/08/2026 | Toàn tầng generic (662 file) | Đếm máy, tái lập được | 280/662 file dính (42%), 2.094 lượt |

**Điều lượt B chứng minh:** lượt A **không sót vùng, nhưng sót chiều sâu**. Cùng một `meta_ads_pull.py` (1.750 dòng, đã nằm trong scope lượt A từ 08/07), lượt A không mở nên bỏ qua một lỗi bỏ-dữ-liệu-âm-thầm; lượt B đọc từng dòng nên bắt được. Suy ra: **số finding trong file này là sàn dưới của toàn repo, không phải toàn bộ** — ước lượng phần chưa thấy ở [§0.5](#05-census--mẫu-số-thật).

---

## 0. Phạm vi & tiêu chí

**Vi phạm** = token product-specific (tên app/công ty, app id/package, danh sách thị trường cứng, đối thủ, domain anchor JLPT/tiếng Nhật, positioning/persona/pricing, URL/handle, account/sheet id) nằm trong **tầng generic** (SKILL.md, references dạng framework, agents, workflows, rules, script active, tools/MCP, setup/build, CLAUDE.md).

**KHÔNG tính vi phạm:** knowledge-base/, Raw Data/, Reports/, proposals/, Finalized/, references/ (product-info...), config/ registry, `.claude/skills/social-campaign-holder/projects/<product>/`, `extractor/references/source-registry.md`, eval fixtures, docs handoff/audit lịch sử, scripts/archive/.

**Severity:** `high` = logic/quyết định neo vào token sản phẩm → sản phẩm khác chạy SAI ÂM THẦM hoặc không chạy được (hoặc có rủi ro ghi-ra-ngoài); `medium` = default/tham số lẽ ra đọc từ KB/config lúc runtime (drift, 2 nguồn sự thật), pointer gãy, path tuyệt đối; `low` = ví dụ chưa đánh dấu, cosmetic.

**Điều kiện làm audit này vô nghĩa (falsifiability):** nếu repo chắc chắn **không bao giờ** chạy cho sản phẩm thứ hai thì ~85% finding mất giá trị — chỉ còn nhóm pointer gãy và lỗi lọc dữ liệu là lỗi thật hôm nay. Hiện trạng: `config/powerbi_projects.json` khai 3 mã (MA/MJ/HA) nhưng `Raw Data/` có **58 file `_MA_`, 0 file `_MJ_`/`_HA_`**.

---

## 0.5. Census — mẫu số thật

Đếm máy trên toàn tầng generic (loại `worktrees`, `__pycache__`, `scripts/archive`, eval fixture, data/output nằm lẫn trong thư mục code, và các vùng miễn trừ ở §0). Lệnh tái lập: `python scripts/agnostic_census.py` *(sẽ tạo ở [P0-2 của plan](plan-product-agnostic-migration.md))*.

| Tầng | File | Dính | % | Lượt |
|---|---:|---:|---:|---:|
| skill — references/templates | 182 | 96 | 53% | 848 |
| scripts — script gốc | 128 | 77 | 60% | 545 |
| scripts — app con | 148 | 44 | 30% | 206 |
| skill — SKILL.md | 36 | 23 | 64% | 157 |
| tools/MCP | 72 | 14 | 19% | 162 |
| config | 21 | 13 | 62% | 101 |
| root (CLAUDE.md, AGENTS.md, setup.py, build.py) | 4 | 4 | 100% | 26 |
| skill — script kèm | 34 | 3 | 9% | 15 |
| agents | 16 | 3 | 19% | 6 |
| rules | 6 | 2 | 33% | 9 |
| workflows | 15 | 1 | 7% | 19 |
| **TỔNG** | **662** | **280 (42%)** | | **2.094** |

**Theo loại token:** domain-anchor (JLPT/kanji/tiếng Nhật) 2.193 · tên sản phẩm/công ty 1.832 · path tuyệt đối 273 · đối thủ 148 · hex brand 118 · market enum 91 · project code `MA` 86 · domain URL 72 · app id/package 64. *(số tính trên toàn bộ file quét gồm cả vùng data/output; phần tầng generic thuần = 2.094 lượt)*

**Đọc census đúng cách:** đếm token ≠ đếm vi phạm. Một ví dụ minh hoạ có chữ "Mazii" là `low`; một dòng `if currency != "VND"` không chứa token nào lại là `high`. Census dùng để biết **quy mô và phân bố**, không dùng để chấm điểm — chấm điểm vẫn phải đọc ngữ cảnh (đó là lý do §1–§3 dưới đây tồn tại).

**Hai kết luận từ census:**
1. **Tầng sạch nhất là tầng điều phối** — workflows 7%, agents 19%, script kèm skill 9%. Tầng bẩn nhất là **nơi chứa tri thức** (references 53%, script gốc 60%, SKILL.md 64%).
2. **280 file dính so với ~90 file có finding ở lượt A** → chênh ~190 file. Phần lớn chênh này là ví dụ minh hoạ (`low`), nhưng lượt B cho thấy tỉ lệ `high` ẩn trong vùng chưa đọc kỹ là **khác 0**.

---

## 1. HIGH — điểm sai-âm-thầm khi tái dùng cho sản phẩm khác

### 1.1. Benchmark & market profile nằm trong framework references

| File | Bằng chứng | Vấn đề | Lượt |
|---|---|---|:--:|
| `.claude/skills/leader-mkt/references/business-metrics-analytic-v2.md:468,616-721` | Bảng Mature(JP,VN)/Growth(TW,ID)/GTM(US) quyết định benchmark Me/Re + nguyên Section 7 market profile | Logic chọn benchmark neo cứng vào market list + trạng thái thị trường hiện tại | A |
| `.claude/skills/ua-leader/modes/mode-1-health-review.md:21-113` | `DL Share = Mazii BusMetrics Install / (Competitor DL + ...)`, category "Japanese dictionary/learning apps", file `MA_busMetrics_*_2025.xlsx` | Công thức Market Position + định nghĩa category cạnh tranh + prefix file hardcode | A |
| `.claude/skills/ua-paid-ads-specialist/references/apple-search-ads.md:98,124-146` | `## Benchmark Mazii (đo từ data thật)` + bảng TTR/CPA theo `loai_campaign` + "JP ~70% spend ASA" | `SKILL.md:77` ra lệnh dùng chính bảng này làm chuẩn chấm | A → **B xác nhận, thêm mốc lịch sử** |
| `.claude/skills/ua-paid-ads-specialist/references/meta-ads.md:94-130` | Bảng IPM/CPI market×platform (VND), nguyên văn "bảng này là **căn cứ cho quyết định placement**" | Như trên; account tệ khác đọc sai bậc số | A → **B** |
| `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md:85-103` + `:51,220-249` | Bảng benchmark + **kết luận chiến lược kênh** ("TikTok gần như không chạy install cho Mazii") + ngưỡng "hook 2s dưới ~35% là yếu (in-feed Mazii 39,7%)" đi thẳng vào **checklist bắt buộc** | 2 finding riêng: bảng số, và ngưỡng pass/fail đã mất dấu vết nguồn khi tới checklist | A → **B tách thành 2** |
| `.claude/skills/art-director/references/color-frameworks.md:69-86` (§8) + `composition-frameworks.md` (§9) | "NGƯỠNG CALIBRATE (đo 26/06/2026 từ 6 creative thật)": garish 45–87%, harmony chuẩn = split-complementary | Rubric chấm thẩm mỹ pass/flag theo khẩu vị màu của sản phẩm hiện tại | A |

**Mốc lịch sử 3 playbook paid ads (lượt B kiểm bằng git — sửa lại cách hiểu ban đầu):**
`≤20/07` ASA đã có bảng benchmark (`1e4f114`) → `29/07` Meta + TikTok chuyển từ **benchmark ngành** sang **số đo thật** (`0a09d8b`, commit ghi rõ "chuẩn hoá IPM-first", "dọn drift khung cũ CTR-first") → `30/07` audit ghi nhận cả 3 → `02/08` chưa file nào được sửa.
Đợt 29/07 **cải thiện** một trục ưu tiên cao hơn (P0 Rule 1 — bỏ số ngành mượn, dùng số đo được). Cái sai chỉ là **chỗ cất số**, không phải phương pháp.

**Bằng chứng ngược cần ghi nhận:** cả 3 file đều có câu tự-vô-hiệu-hoá cạnh bảng — `apple-search-ads.md:131` "**Tính lại mỗi kỳ** trên file mới nhất"; `meta-ads.md:96` "tính lại mỗi kỳ từ spine mới nhất"; `meta-ads.md:123` "**Bảng trên là tổng all-market — PHẢI tính lại theo từng market trước khi ra quyết định placement.**" Ba câu này hạ mức nguy hiểm thật; giữ ở `high` vì số vẫn nằm sai tầng và người đọc mới không chắc đọc tới dòng 123.

**Hướng fix chung:** benchmark đo thật + market profile + calibration → `knowledge-base/insights/paid-ads-benchmarks.md` hoặc `references/product-info/`; references chỉ giữ **phương pháp** + chỉ dẫn đọc số của project lúc runtime. **Ràng buộc thứ tự:** tạo KB + đổ đủ số → sửa con trỏ → mới gỡ bảng (xem [plan §T2](plan-product-agnostic-migration.md)).

### 1.2. GA4 event schema hardcode trong agents/workflows (2 high + 3 medium) — *lượt A*

| File | Bằng chứng |
|---|---|
| `.claude/agents/per-growth-analyzer.md:38` | aha = **Submit ≥ 3** (tra ≥3 từ) — North Star gắn event của app từ điển |
| `.claude/workflows/performance-specialist-fanout.js:251-264` | Bơm thẳng aha Submit≥3 + `feat_ocr/feat_ai_chatbot/feat_jlpt_test` + chuỗi `PaywallScr_Show→Buy_Click→...` vào prompt |
| (medium) `growth-analyzer.md`, `growth-fanout.js`, `per-monet-analyzer.md` | Lặp `Buy_Click` + nguyên chuỗi event paywall dù đã tuyên bố "lấy tên event từ config" |

**Hướng fix:** registry đã tồn tại và đúng (`config/ga4_funnels.json`, `config/growth_config.json` — có `_doc` tự khai "config app-specific, engine agnostic"). Agents/workflows chỉ cần **trỏ registry, bỏ enumerate tên event**.

### 1.3. Script pull/ETL định kỳ hardcode app id / project / market

| File | Bằng chứng | Lượt |
|---|---|:--:|
| **`scripts/meta_ads_pull.py:1364, 1597`** | `if live_account.currency.upper() != "VND": … continue` — **bỏ qua toàn bộ tài khoản không phải VND**. Nhánh extras thoát mã 1 (có báo); nhánh **spine vẫn thoát mã 0 và vẫn ghi file** → người gọi tự động không có tín hiệu dừng. Không có cờ `--currency`. | **B (mới)** |
| `scripts/asc_pull.py:40-41` | `APP_ID = "933081417"`, `MARKETS = [JP,VN,TW,ID,US]` — các script asc_* khác import từ đây | A |
| `scripts/play_console_export.py:36-38` + collector/spike + 6 file `play_*.mjs` | `DEV_ID`, `APP_ID`, `PACKAGE_NAME`, text-match tên app khi điều hướng UI | A |
| `scripts/asa_pull.py:57-61,666-675,1119,2439` | `PROJECT_NAME_SUBSTRINGS = {"MA": {"mazii"}}`, adamId/orgId, taxonomy JLPT, assertion "Mazii-only" | A |
| `scripts/keyword_demand_classify.py:24-52` | `THEME_RULES`: Brand=/mazii/, noise loại Migii + tiếng Hàn, theme JLPT/Kanji/Kana — sản phẩm khác phân loại sai 100% không báo lỗi | A |
| `scripts/review_tiktok_sheet.py:36-135` | Sheet ID + hashtag bắt buộc + 12 handle whitelist + negative apps trong code | A |
| `scripts/audit_all_social.py:10-11,36-90` | Path tuyệt đối + toàn bộ Pillar classifier neo JLPT/kanji/anime; cùng nhóm: `audit_en_fb.py`, `audit_ig_*.py`, `reclassify_vn_fb_mazii.py` | A |
| `scripts/normalize_business_metrics.py:18` | `BASE = Path("d:/eUp/Mazii/mazii-strategy/Raw Data/...")` — vi phạm luôn zero-setup | A |

> **Cảnh báo cách sửa `meta_ads_pull.py`** (The Evil bắt được, bản đầu của lượt B kê sai): **KHÔNG** được bỏ hàng rào tệ trước. `FIELDS` (dòng 46-65) **không có cột `currency`** — chuỗi `"currency"` chỉ đọc vào object ở dòng 516, chưa bao giờ ghi xuống dòng dữ liệu, và mọi account gom chung một dict `buckets` (1353). Bỏ lọc trước = cộng spend VND + USD vào cùng ô, sai ~26.000 lần và **trông hợp lệ**. Thứ tự bắt buộc: **(1)** thêm cột `currency` vào `FIELDS` → **(2)** mới nới lọc + `SystemExit` khi một lần chạy gom >1 tệ.
> Đã xảy ra chưa: **chưa** — tài khoản hiện tại là VND, thiệt hại hôm nay = 0.

### 1.4. MCP tool + app con default sang sản phẩm hiện tại — *lượt A*

| File | Bằng chứng | Rủi ro |
|---|---|---|
| `tools/asc-mcp/src/index.ts:11,838` | `DEFAULT_APP_ID = "933081417"`, không có env override | App khác cùng org gọi tool không truyền appId → nhận data sản phẩm hiện tại âm thầm; **có tool WRITE (giá IAP/subscription)** |
| `scripts/ig-scheduler/connectors/instagram.py:34-37` | IG account id VN/TW hardcode trong connector đăng bài | **Hành động ghi-ra-ngoài: có thể đăng nhầm lên IG của sản phẩm hiện tại** |
| `scripts/ads-dashboard/lib/facts_aso_ios.py:25-45` | `MARKETS` cứng + filename pin cả date range | Sai cả cho sản phẩm hiện tại: pull kỳ mới → loader bỏ qua âm thầm |

(`tools/play-mcp` mức medium: có env `PLAY_PACKAGE_NAME` nhưng fallback `com.mazii.dictionary` — nên bắt buộc env, thiếu thì fail rõ.)

### 1.5. Skill tự nhận identity sản phẩm + context lạc chỗ — *lượt A*

| File | Bằng chứng |
|---|---|
| `.claude/skills/researcher/SKILL.md:4,69,153+` | Frontmatter "Chuyen gia Research cho Mazii"; proxy-research neo niche "Japanese dictionary app"; segment options neo JLPT |
| `.claude/skills/copywriter/SKILL.md:226-229,726` | Routing vô điều kiện "EN/US market → voice JP-learner Reddit"; 2 path skill-relative **không tồn tại** |
| `.claude/skills/social-campaign-holder/references/mazii-context.md` (517 dòng) | Nguyên file project-context sống trong `references/` generic — trong khi pattern đúng `projects/mazii/` ĐÃ tồn tại chứa cùng loại nội dung → 2 nguồn sự thật |
| `.agents/skills/tiktok-post-analysis/references/tiktok_campaign_rules.md` | Nguyên spec campaign (eligibility, hashtag, bảng thưởng, exclusion) trong skill dùng chung với Codex |

### 1.6. CLAUDE.md tự vi phạm tuyên bố của chính nó — *lượt A*

| Vị trí | Bằng chứng | Mức |
|---|---|---|
| P0 Rule 4 | Cấu trúc revenue stream (Transfer/Admob/Web), target Mature <30%, event history "Product giảm ad placement T8-9/25" nằm trong rule generic | high |
| §MCP (~dòng 389) | Vừa ghi "KHÔNG hardcode key ở đây — tránh drift" vừa hardcode 2 Key ID ngay câu sau | medium |
| §MCP | "Market filter: JP \| VN \| TW \| ID \| US" — list cứng | medium |
| §Data Registry | Bảng mô tả data-layer (campaign, UTM, cột tiếng Pháp) — thuộc `knowledge-base/data-notes/`, CLAUDE.md chỉ nên giữ pointer | medium |

---

## 2. MEDIUM — nhóm chính (drift / 2 nguồn sự thật / default sai / pointer gãy)

### 2.1. Skills & references — *lượt A*

- `monetization-specialist/SKILL.md` + `per-monet-specialist/references/pricing-psychology.md`, `sale-promotion-framework.md`, `subscription-metrics.md` — cơ cấu gói, price points 4 thị trường, lịch seasonal sale. Pointer `references/mazii-packages.md` **trỏ file không tồn tại** (nguồn đúng: `knowledge-base/product/packages-pricing.md`).
- `in-app-marketing-specialist/SKILL.md` — pointer stale `mazii-noti-system.md`; `per-iam-specialist/SKILL.md` — URL `mazii.net/vi-VN/upgrade` + banner id cross-promo trong block schema.
- `performance-leader/references/performance-scorecard.md:92` — reallocate weight vì "có gói Vĩnh viễn" → nên viết thành rule điều kiện đọc packages-pricing.
- `strategic-consultant/SKILL.md` — rule message-per-source-market dùng tên sản phẩm làm chủ ngữ + anchor "Japanese language".
- `leader-mkt/references/cannibalization-detection-framework.md` + `customer-journey-framework.md` — cặp spillover VN→JP, cơ cấu expat, JLPT cycle làm protocol.
- `brand-strategist/SKILL.md` — khoá vào EdTech/app học ngôn ngữ; intake options = danh mục portfolio công ty. `brand-auditor/SKILL.md` + `visual-identity-checklist.md` — market list cứng + trỏ 2 file peer-voice **không tồn tại**.
- `visualizer/SKILL.md` (cả `.claude/` lẫn `.agents/`) — guardrail "Nếu brand Mazii → Montserrat + Geist Mono", hex hardcode dù đã có bước đọc brand-guideline runtime. `designer-aso/references/frame-grammar.md` — hex làm MẶC ĐỊNH lớp nền.
- `the-evil/references/domain-checklist-ua.md` — JLPT cycle + quy tắc cơ cấu revenue trong checklist phản biện. `social-booking-specialist/SKILL.md` — market list enum cứng 3 chỗ. `campaign-archetypes.md` — bộ archetype JLPT trùng vai `projects/mazii/archetypes.md`.

### 2.2. Paid ads — chi tiết bổ sung *lượt B*

- **Mã project `MA` — 26 lần / 9 file** (lệnh: `grep -rn "_MA_" .claude/skills .claude/agents .claude/rules .claude/workflows scripts/*.py config`): `meta-ads.md` 8 · `apple-search-ads.md` 5 · `asa_funnel_decomp.py` 3 · `tiktok-ads.md` 3 · `commands-cookbook.md` 3 · `meta_ads_funnel_decomp.py` 1 · `ua-paid-ads-specialist/SKILL.md` 1 · `extractor/source-registry.md` 1 · `ua-paid-ads-analyzer.md` 1.
  **Cộng 4 vị trí là LOGIC đang chạy**, không phải chuỗi tài liệu: `scripts/ads-dashboard/lib/facts_asa.py:36,64` và `facts_google_ads.py:48,76` (`parts[-2] == "MA"` quyết định `_is_multi_market` — sai thì **không crash**, chỉ gán sai phạm vi thị trường); `scripts/tiktok_ads_pull.py:403` (`re.match(r"^([A-Z]{2})MA…")` trong khi **dòng 391 của chính file đó dùng `re.escape(project)` đúng cách**).
- **`asa_funnel_decomp.py` thụt lùi so với engine cũ:** `google_ads_funnel_decomp.py:29,954` có `DEFAULT_PROJECT` + `--project`; `asa_funnel_decomp.py` đếm `--project` = **0**, `MA` nằm thẳng trong glob cả 3 file.
- **Đơn vị tiền + ngưỡng chi phí:** ngưỡng "spend < 1.000.000₫" ở `SKILL.md:594,101,732` dưới nhãn "áp cho MỌI network"; `CURRENCY` hằng số ở `meta_ads_funnel_decomp.py:39` (VND), `tiktok_ads_funnel_decomp.py:45` (VND), `asa_funnel_decomp.py:43` (USD). Ngưỡng đặt **2 nơi ở cả hai engine** (`tiktok:476,783` và `meta:763,1138`) — sửa 1 chỗ quên chỗ kia. *(Đã kiểm: engine ASA thực tế xử lý đúng tệ — `--min-spend-abs default=40.0`, help "min spend USD (default $40 ~ 1M VND)" — nên **không** có chuyện dòng ASA bị loại âm thầm.)*
- **Mùa vụ JLPT viết thành luật ở 5 file:** `apple-search-ads.md:183`, `meta-ads.md:66`, `tiktok-ads.md:58`, `google-ads.md:57`, `bidding-strategies.md:102` — đều ở **bước bắt buộc** hoặc **bảng quyết định bid**, không phải phần ví dụ.
- **Hằng số lịch sử data nhúng trong engine:** `meta_ads_pull.py:39` (`HISTORICAL_CUTOFF`) + `meta_ads_funnel_decomp.py:41-45` (`API_CUTOFF`) — mốc spine chuyển từ export tay sang API, **điều khiển logic merge** (mọi dòng API ≤ cutoff bị bỏ). `meta_ads_funnel_decomp.py:1089` in "TW Q2/2026 +62%" trong cổng kiểm tra toàn vẹn data mỗi lần chạy.
- **Hạ tầng attribution:** `tiktok-ads.md:152-183` (bản gốc, `meta-ads.md:174-189` trỏ về) — domain `hub.mazii.net`, 3 slug, token Apple `pt=111487846`, bảng số Play UTM thật. *(Phản biện hạ từ high xuống medium: mục này mô tả phương pháp đúng và người đọc khó nhầm domain người khác thành của mình.)*

### 2.3. designer-aso — *lượt B*

Đặc điểm chung: file **đã có** cơ chế đọc runtime đúng, nhưng **kèm** giá trị mặc định của sản phẩm hiện tại → hai nguồn sự thật. **0 finding nghiêm trọng.**

| File | Vấn đề | Tầng |
|---|---|---|
| `designer-aso/references/frame-grammar.md:10` | Hex `#1371E2` là **mặc định** lớp nền | tài liệu |
| `designer-aso/references/creative-direction.md:16` | Vừa bảo đọc brand pack, vừa liệt kê mascot "あ đỏ", sunburst, tông xanh/pastel | tài liệu |
| `designer-aso/SKILL.md:215` | `audience` neo persona "25–40 đi làm/định cư JP", ngay trong câu kết bằng "KHÔNG hardcode danh sách bộ" | tài liệu |
| `designer-aso/references/caption-localization.md`, `device-frame-selection.md:11` | Diễn đạt neo domain; "brand có primary cool blue như Mazii" | tài liệu |
| `scripts/aso-screenshot/make_backgrounds.py:19-23, 25-53, 408-437` | Watermark chữ Nhật nung vào PNG nền của cả 3 bộ chính thức; bảng màu chép từ brand guideline; persona trong hằng số và **ghi đè `meta.json`** mỗi lần `--install` | **code dùng chung** |
| `scripts/aso-screenshot/resolve_brand_pack.py:495-518, 25-26, 15-24` | Tên typeface brand là hằng số trong resolver; `MARKETS`/`LOCALES` cứng; alias "mazii blue" | **code dùng chung** |
| `scripts/aso-screenshot/build_review_gallery.py:9-10 vs 242-346` | Docstring tự khai "No brand/product hardcode" nhưng giao diện neo `#1371E2` ở cả 2 theme | **code dùng chung** |
| `scripts/aso-screenshot/build_bg_picker.py:311,343` | `--picker-accent:#1371e2` ở cả light lẫn dark | **code dùng chung** |

### 2.4. Pointer gãy — nhóm đang gây hại cho sản phẩm ĐANG chạy

| Vị trí | Trỏ tới | Thực tế | Lượt |
|---|---|---|:--:|
| `ua-paid-ads-specialist/SKILL.md:537` | `Raw Data/Paid Ads Data/` | Không tồn tại — đường thật `Raw Data/UA/Paid Ads/Cleaned/` | B |
| `ua-paid-ads-specialist/SKILL.md:729` | `Project Information/kpi-targets-*.md` | Không tồn tại — file thật `references/product-info/kpi-targets-2026.md` | B |
| `designer-aso/HANDOFF.md:4, 203` | `C:\Users\Admin\.claude\plans\bright-jumping-abelson.md` | Không tồn tại + đường dẫn tuyệt đối ngoài repo | B |
| `designer-aso/HANDOFF.md:158` | `scripts/control-room/server.py` | Đã xoá khỏi repo 25/07 | B |
| `asa_funnel_decomp.py:918-921` | `references/apple-search-ads.md` | Sai gốc — file thật ở `.claude/skills/ua-paid-ads-specialist/references/` | B |
| `monetization-specialist` | `references/mazii-packages.md` | Không tồn tại → `knowledge-base/product/packages-pricing.md` | A |
| `in-app-marketing-specialist` | `mazii-noti-system.md` | Không tồn tại → `knowledge-base/product/noti-system.md` | A |
| `copywriter`, `the-dreamer`, `social-campaign-holder`, `brand-auditor` | 4 path peer-voice | Không tồn tại | A |

Hai cái đầu gây hại **mỗi phiên chạy hôm nay**: skill kết luận "không có data" rồi gọi extractor kéo lại thứ đã có; bước so KPI trỏ vào chỗ trống.

### 2.5. Agents / rules / hooks — *lượt A + B*

- `ua-paid-ads-analyzer.md` — glob `_MA_` + taxonomy JLPT; `research-scout.md` — mapping segment→corpus JP-learner.
- `.claude/rules/commands-cookbook.md` — prefix `MA_` (3 chỗ, trong đó 2 dòng thêm 29/07), bucket market cứng, taxonomy JLPT nhân bản thành "chuẩn"; `file-naming.md` — `MA_` nằm trong PATTERN convention; `aso-store-push.md` — tên file SA + ASC key id (trái chỉ dẫn "đọc registry").
- `scripts/bq_query_guard.py:39-40` — nhận diện BQ bằng regex dataset cứng → dataset khác lọt guard; `scripts/aso_copy_lint.py` — strip footer theo `mazii.net`, synonym map neo tiếng Nhật.
- `scripts/skill_creator_agnostic_guard.py` — hook CHỈ để nhắc product-agnostic, nhưng **chỉ bắn khi `tool_name == "Skill"`**, không phủ Write/Edit thẳng vào SKILL.md (đúng cách phần lớn sửa đổi diễn ra).

### 2.6. Scripts — *lượt A*

- **GA4/BQ:** `ga4_bq_query.py` + 2 script khác default project/dataset lặp 3 chỗ; `ga4_monet_funnel.py` hardcode FUNNEL_STEPS.
- **Google Ads/Meta/TikTok:** `build_google_ads_dashboard.py` (account + branding trong HTML), `google_ads_funnel_decomp.py` (default account + `MA`), `meta_creative_pull.py`/`tiktok_ads_pull.py` (default `--project MA`, assertion "Mazii-only"). *(B bổ sung: `tiktok_ads_pull.py:37` `DEFAULT_END` đóng băng ngày 05/07/2026; `:38` ghim tên file baseline cụ thể.)*
- **Sheet:** `sheet_config.py` (sheet ID + 17 topic Community), `campaign_sheet_fill.py` (sheet ID + MARKETS riêng).
- **ASO push:** `asc_push_aso_metadata*.mjs` embed nguyên metadata name/subtitle per locale trong code (pattern đúng `--from-brief` đã có ở `asc_push_appinfo_name_subtitle.mjs`); `aso_copy_content.json` (payload description store) sống trong `scripts/` thay vì `Finalized/aso/`; `asc_inapp_event.py` embed copy event.
- **ETL lõi:** `extract_bm_period.py`, `filter_data.py`, `anomaly_scan.py`, `read_asc_ios.py`, `parse_busmetrics_v2.py` — MARKETS list lặp cứng ≥5 chỗ kèm map tên Pháp; `xlsx_to_csv_inplace.py`/`xlsx_cleanup_after_csv.py` — path tuyệt đối + SKIP_LIST theo tên file.
- **App con:** `ad-composer` (13 project codes trong `projects.ts`, default CTA + identity trong ad plan mới), `aso-workspace/web/app.js` (MARKETS cứng), `aso-screenshot/resolve_brand_pack.py`, `make_backgrounds.py`, `banner/generate.py`+`editor.html` (base URL), `tools/apps-script/weekly-calendar-digest.gs` (email + 5 calendar id + subject — trùng vai `config/team-calendars.json`).

### 2.7. Root / hygiene — *lượt A*

- `.claude/settings.local.json` **đang được git-track** (41 dòng chứa positioning, pricing sale, domain đối thủ, path máy cũ) — theo convention là file local, không commit.
- `setup.py:101-107` — CREDS list cứng tên file key per-product, và **lệch thực tế** (đòi `AuthKey_GU2LH86M24.p8` trong khi key active là `R0PE1MN5CTT6`).
- `AGENTS.md:17-18` — path tuyệt đối đã stale.
- Root lạc chỗ: `_composite_test/`, `App Raw Image Demo/`, `.claude/projects/-Users-trinh-nguyen-.../`, `_tier.txt`, `google_ads_pull.py` bản root khác nội dung bản `scripts/`.
- `.gitignore` — comment trỏ tên file SA cũ đã rename.

---

## 3. LOW — example-drift (chấp nhận được, chỉ cần đánh dấu)

Phần lớn là ví dụ minh hoạ trong framework — logic vẫn generic. Nhóm đáng ghi:

- **Lượt A:** `ua-aso-specialist/references/copywriting-frameworks.md` (22 dòng ví dụ, **thiếu trong bảng residual của PORTABILITY-GUIDE.md** — self-declaration "0 hardcode" lệch thực tế), `metadata-rules.md`, `screenshot-storytelling.md`, `creative-psychology.md`, `idea-generation-framework.md`, `positioning-decision-patterns.md`; `_shared/report-structure-v2.md:190` (ví dụ "Đúng" dùng campaign thật, file dùng chung MỌI skill); cosmetic: package.json `"mazii-ad-composer"`, description "cho Mazii" ở meta-ads/tiktok-ads MCP, User-Agent `mazii-research-script`, tên style "kanji" trong template designer-aso.
- **Lượt B — paid ads (32):** ví dụ copy neo domain ("Tra từ tiếng Nhật 1 giây", "Luyện JLPT N5-N1"), tên đối thủ trong bảng keyword type, tên campaign thật + số đo thật trong phần luật, handle người dùng trong blockquote reference.
- **Lượt B — designer-aso (24):** preset `style-kanji` lan qua 3 lớp (CSS class + literal engine + key profile) nên đổi tên phải sửa đồng bộ; enum locale cứng ở `frame_compose.py:33` và `callout_detect.py:36-43` (map locale → ngôn ngữ OCR); fixture liệt kê tên file thay vì quét thư mục; Figma file key trong docstring.

Danh sách đầy đủ có địa chỉ: [Phụ lục A](#phụ-lục-a--toàn-bộ-finding-lượt-b-có-địa-chỉ-sau-vòng-phản-biện).

---

## 4. Tầng SẠCH + pattern chuẩn nên nhân rộng

**Nghĩa của "sạch": không chứa token sản phẩm.** Không phải đánh giá chất lượng code.

**Sạch (đã verify):** toàn bộ `skill-creator` (2 bản), `_shared/kb-reading-protocol.md` + `data-sourcing-contract.md`, 11/14 workflows, 10/11 guard hooks, `tools/` meta-ads + tiktok-ads + google-workspace + gcal + gpt-bridge + codex (account/creds đọc config), `scripts/loops` core, nhóm Power BI (theo registry), extractor source-registry, `per-growth`, `growth-strategist`, `social-media-leader`, `the-evil` SKILL, agents nhóm social/creative.

**Bổ sung lượt B:** `paid-specialist-fanout.js` + `ua-specialist-fanout.js` (và `normalizeMarkets` chỉ trim chuỗi — chấp nhận mọi mã thị trường, **pattern đúng nhất repo**); `aso-screenshot-fanout.js`, `aso-screenshot-builder.md`, `store-spec.json`; `metrics-glossary.md`, `attribution-measurement.md`, `bias-framework.md`, `store-spec.md`, `screenshot-storytelling.md`; 10/18 script nhóm aso-screenshot (`build_bg_registry`, `build_bg_sets`, `build_frame_color_registry`, `select_device_frame`, `add_device_frame_manual`, `fetch_device_frames`, `import_figma_bezels`, `validate_store_image`, `flatten_play`, `aso_utils`) + 3/7 script nhóm callout (`callout_compose`, `probe_frame_geometry`, `render_batch`).

**Pattern đúng đã tồn tại — fix chủ yếu là nhân rộng, không xây mới:**
1. `config/powerbi_projects.json` — project code registry.
2. `config/ga4_funnels.json` + `config/growth_config.json` với `_doc` tự khai — event schema.
3. `social-campaign-holder/projects/<product>/` — campaign/project context.
4. `--from-brief` / `--content-file` (asc_push_appinfo, aso_copy_lint) — content tách khỏi code.
5. `.mcp.json` env per-project (`PLAY_PACKAGE_NAME`) — chuẩn cho `ASC_APP_ID`.
6. Brand pack runtime (`references/product-info/` + resolve_brand_pack) — chuẩn cho visualizer/designer-aso/art-director.
7. **`normalizeMarkets` trong 2 workflow fan-out** — chấp nhận mọi mã thị trường thay vì enum.
8. **3 hook declarative** (`config/policy_rules.json`, `config/repo_consistency_checks.json`, `config/report_lint.json`) — thêm luật = thêm 1 object JSON, không viết code.

---

## 5. Độ phủ — cái audit này KHÔNG trả lời

- **Chưa quét sâu:** ~12 script paid ads khác (`asa_pull.py` 2.677 dòng đã xếp high nhưng chưa đọc từng dòng, `google_ads_funnel_decomp.py`, `meta_creative_pull.py`…), toàn bộ `.agents/skills/`, và mọi tầng ngoài 2 vùng của lượt B — tất cả mới ở độ sâu lượt A.
- **"Không có tên trong audit" ≠ "sạch".** Ba trạng thái: *có-finding* (§1-§3 + Phụ lục A) · *verify-sạch* (§4) · *chưa-quét* (phần còn lại của census §0.5).
- **Không đo** chi phí agnostic-hoá so với lợi ích — phần đó ở [plan](plan-product-agnostic-migration.md).
- **Không có** dữ liệu về việc lỗi nào đã thực sự gây hậu quả; toàn bộ là phân tích tĩnh, trừ nhóm pointer gãy (§2.4) chứng minh được gây hại mỗi phiên.

---

## 6. Lộ trình

Tách sang file riêng: **[plan-product-agnostic-migration.md](plan-product-agnostic-migration.md)** — có phương án, thứ tự, tiêu chí nghiệm thu, rollback và cổng chống tái phát.

---

*Ghi chú phương pháp — lượt A (30/07): workflow 9 agent song song (1 agent/tầng) + 1 completeness critic; mỗi finding yêu cầu trích nguyên văn + số dòng; 14 finding high kiểm lại trực tiếp trên source. Transcript `wf_d14f8272-232`.*
*Lượt B (02/08): 9 agent đọc trọn từng file (dài nhất `callout_detect.py` 2.540 dòng, `meta_ads_pull.py` 1.750 dòng) + 9 agent phản biện với nhiệm vụ cố bác bỏ (5 REFUTED, 8 hạ bậc) + The Evil 5 unit độc lập cường độ Brutal (chấm bản đầu Weak 5/10, 4 CRITICAL + 3 MAJOR — đã sửa cả 7, xem [Phụ lục B](#phụ-lục-b--the-evil-phản-biện-lượt-b)). Mọi claim lịch sử kiểm lại bằng `git log`/`git show`/`grep`/`test -e`. Transcript `wf_e5a05202-da5` (audit), `wf_5daf89ce-416` (The Evil).*
*Lượt C (02/08): census đếm máy, tái lập được.*

---

## Phụ lục A — Toàn bộ finding lượt B (có địa chỉ, sau vòng phản biện)

> Cột **Bậc** = bậc CUỐI sau phản biện. Cột **Đổi** ghi lại phản biện đã can thiệp thế nào: `=` giữ nguyên, `↓` hạ bậc, `✗` bác bỏ (không liệt kê ở đây). Cột **Cũ** = đã có trong bản 30/07.

### paid — SKILL + scoring + report — 18 finding

| Bậc | File : dòng | Vấn đề | Đổi | Cũ |
|---|---|---|---|---|
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 75 | **benchmark-do-tu-data-that-viet-thanh-luat** — - **Hook rate**: TikTok có hook 2s thật (`watched_2s`; in-feed Mazii ~40%, dưới ~35% = yếu); Meta không trả 2s → dùng 3s… | ↓ |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 594, 101, 732 | **nguong-tien-te-cung-trong-cong-quyet-dinh** — l.594: "**Cổng trọng số chi phí (áp cho MỌI network)** … nhóm có spend share <5% VÀ spend <1.000.000₫ bị đánh dấu `[imma… | ↓ |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 572 | **project-code-cung-trong-duong-dan** — **ASA** (`asa_campaign_daily_usd_MA_*.csv` / `asa_adgroup_daily_usd_MA_*.csv` / `asa_api_keywords_MA_*.csv`) đang ở **US… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 537 | **pointer-gay + market-list-cung** — Kiểm tra `Raw Data/Paid Ads Data/` cho data historical (hiện có data 2025 cho JP, VN, TW, ID, Total). **CSV-first:** nếu… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 729 | **pointer-gay** — - **KPI Install campaigns:** ME Ads Install, Install Ads (user từ ads), CPI Ads. Khi so sánh vs target từ `Project Infor… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/weekly-report-structure.md` : 40, 109 | **cap-tien-te-cung-trong-template** — l.40: "**Quy đổi:** 1 USD = [rate] VND ([rate] lấy từ `scripts/fx_rate.py` …)" / l.109: "CPI ghi **tệ gốc của kênh** (Go… | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 74 | **ten-san-pham-lam-can-cu-cho-rule** — - **IPM** (Install per mille …): **chỉ số DẪN để xếp hạng creative install** … KHÔNG xếp hạng creative install bằng CTR … | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 592 | **so-do-that-cua-san-pham-trong-quy-trinh-bat-buoc** — **Với campaign INSTALL: IPM (install/1000 impr) là chỉ số yield chuẩn, KHÔNG dùng CTR để xếp hạng** (đo thật: Feed CTR l… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 590 | **so-do-that-cua-san-pham-trong-quy-trinh-bat-buoc** — **Pangle bơm mọi chỉ số xem** (hook 71,8% vs in-feed 39,7%) → không xếp hạng creative bằng số Pangle … (đo 25/06–22/07/2… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 148 | **mua-vu-domain-cung-trong-cay-chan-doan** — │   ├── Cạnh tranh + mùa vụ (Q4, Tết, JLPT T7/T12) — kiểm YoY cùng tháng trước khi kết luận | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 131 | **vi-du-chua-danh-dau (ten brand + doi thu + domain anchor)** — - **Keyword types**: Brand (Mazii), Competitor (Migii, Takoboto), Generic (Japanese dictionary), Discovery (learn Japane… | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 186-188 | **vi-du-chua-danh-dau** — ├── Nghi MISDELIVERY / placement shift TRƯỚC, mừng sau — phân rã placement rồi mới kết luận. │   Tiền lệ 15/06/2026: CTR… | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 279 | **vi-du-chua-danh-dau (domain anchor)** — - **Curiosity Gap**: "3 lý do khiến bạn học tiếng Nhật sai cách" — mở loop, buộc click | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/SKILL.md` : 606, 611-613, 624-626 | **vi-du-chua-danh-dau (market code + so cua san pham)** — l.606: "FB ID spend 3.2M/tháng trông như 'đang chạy' nhưng thực tế dừng từ ngày 11" / l.611-612: "Anomaly 1: ASA TW CPI … | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/campaign-scoring.md` : 51, 41, 45-48 | **rubric-tro-vao-benchmark-san-pham-hien-tai** — l.51: "Benchmark: dùng **số đo thật của chính account** per market × platform × placement — bảng trong `references/meta-… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/campaign-scoring.md` : 34-37 | **he-so-normalize-neo-vao-market-cua-san-pham** — So sánh CPI cần normalize theo: - Market (JP CPI 5-10x VN là bình thường) - Season (Q4 CPI tăng 30-80% là bình thường) -… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/campaign-scoring.md` : 65 | **taxonomy-campaign-neo-domain-san-pham** — - ASA: dùng benchmark đo thật theo `loai_campaign` trong `apple-search-ads.md` §Benchmark (Install/Impr — KHÔNG dùng tap… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/weekly-report-structure.md` : 4 | **handle-nguoi-dung-trong-tang-generic** — > Template tháng đầy đủ vẫn dùng `../../_shared/report-structure-v2.md` … File này CHỈ ghi phần khác biệt cho nhịp tuần … | = |  |

### paid — 4 playbook network — 25 finding

| Bậc | File : dòng | Vấn đề | Đổi | Cũ |
|---|---|---|---|---|
| 🔴 Nghiêm trọng | `.claude/skills/ua-paid-ads-specialist/references/apple-search-ads.md` : 98, 124-125, 129-146 | **benchmark-do-tu-data-that-viet-thanh-luat** — L98: "Dùng **Benchmark Mazii (đo từ data thật)** ở dưới." · L129: "## Benchmark Mazii (đo từ data thật — KHÔNG mượn số n… | = | ✔ |
| 🔴 Nghiêm trọng | `.claude/skills/ua-paid-ads-specialist/references/meta-ads.md` : 94-130 | **benchmark-do-tu-data-that-viet-thanh-luat** — L94: "## Benchmark Mazii (đo từ data thật — KHÔNG mượn số ngành)" · L100: "/ TW × iOS / 47,4% / 64.553 / 5,74 / 11.247 /… | = | ✔ |
| 🔴 Nghiêm trọng | `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md` : 85-103 | **benchmark-va-ket-luan-kenh-neo-san-pham** — L85: "## Benchmark Mazii (đo từ data thật — 01/04–22/07/2026, VND)" · L91: "/ non-install / TIKTOK (in-feed) / 17,68 / 2… | = | ✔ |
| 🔴 Nghiêm trọng | `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md` : 51, 220-221, 249 | **nguong-pass-fail-do-tu-data-san-pham** — L220: "1. **Hook 2s** — dưới ~35% in-feed là hook yếu (in-feed Mazii hiện 39,7%)." · L221: "2. **Hold p50** — in-feed Ma… | = | ✔ |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/apple-search-ads.md` : 19-21, 38, 131 | **project-code-hardcode** — L19: "`Raw Data/UA/Paid Ads/Cleaned/asa_campaign_daily_usd_MA_*.csv`" · L38: "đọc 3 file `asa_*_usd_MA_*.csv`" · L131: "… | = | ✔ |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/apple-search-ads.md` : 19, 138, 152-155 | **domain-anchor-jlpt-trong-taxonomy** — L19: "`loai_campaign` (đã phân loại sẵn: **Brand/Category/Competitor/Discovery/JLPT/Other/Search**" · L138: "/ JLPT / 10… | = | ✔ |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/apple-search-ads.md` : 112, 183 | **mua-vu-domain-viet-thanh-luat** — L183: "3. **Seasonal**: JLPT season (T4-T6, T9-T11) → bid tăng cho education keywords" · L112: "đấu giá đắt hơn (bid war… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/google-ads.md` : 83-85, 113 | **market-list-cung-va-category-anchor** — L83: "/ Metric / Ý nghĩa / Benchmark (Education app) /" · L85: "/ CPI / Cost per install / JP: $3-8, VN: $0.3-1, TW: $1-… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/google-ads.md` : 57 | **mua-vu-domain-viet-thanh-luat** — L57: "- Đo **de-seasonalized** (so YoY cùng tháng / giữ nhóm control) vì mùa vụ (JLPT tháng 7 & 12) dễ đọc nhầm thành ca… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/meta-ads.md` : 174-189 | **ha-tang-attribution-cua-san-pham** — L176: "ad traffic Meta của Mazii dùng dynamic link tự dựng `hub.mazii.net/dynamic-link/<slug>`" · L180: "/ `meta-ads-jp`… | ↓ | ✔ |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/meta-ads.md` : 151, 240, 243 | **prior-placement-neo-trang-thai-san-pham** — L151: "4. **Audience Network + Stories**: mặc định giám sát chặt, đây là nơi CPI Mazii đắt nhất." · L240: "- **Reels (FB… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/meta-ads.md` : 26, 29 | **default-le-ra-doc-runtime** — L29: "**Tiền tệ:** account Mazii = **VND**. Cột `spend` trong `paid_ads_fb_cleaned.csv` đã ở VND, không chia thêm." · L2… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/meta-ads.md` : 77-80 | **project-code-hardcode** — L77: "/ `Raw Data/UA/Paid Ads/Meta/meta_placement_daily_MA_*.csv` /" · L78: "`meta_engagement_daily_MA_*.csv`" · L79: "`… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/meta-ads.md` : 66 | **mua-vu-domain-viet-thanh-luat** — L66: "Đo **de-seasonalized** (YoY cùng tháng) — mùa vụ JLPT (T7, T12) dễ đọc nhầm thành thắng/thua do can thiệp." | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md` : 152-183 | **ha-tang-attribution-cua-san-pham** — L154: "Mazii **đang dùng dynamic link tự dựng trên `hub.mazii.net`**" · L158: "/ `/dynamic-link/tiktok-ads-vn` / … / `?l… | ↓ | ✔ |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md` : 29 | **default-le-ra-doc-runtime** — L29: "- Tiền tệ: 3 advertiser account của eUp đều **VND**." | = | ✔ |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md` : 68-72, 78, 80 | **project-code-hardcode** — L68: "/ `Raw Data/UA/Paid Ads/TikTok/tiktok_geo_daily_MA_*.csv` /" · L78: "đo 25/06–22/07/2026 (project MA): spine ghi *… | = |  |
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md` : 58 | **mua-vu-domain-viet-thanh-luat** — L58: "- Action kèm kỳ vọng + mốc đo + điều kiện dừng. Đo de-seasonalized (JLPT T7, T12)." | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/apple-search-ads.md` : 11, 73-76, 84-85 | **vi-du-chua-danh-dau** — L11: "đối thủ sẽ chiếm vị trí #1 cho \"Mazii\"" · L73: "/ **Brand** / \"mazii\", \"mazii dictionary\" / 40-60% / Bid cao… | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/google-ads.md` : 23 | **default-le-ra-doc-runtime** — L23: "- **Tiền tệ:** ghi rõ đơn vị account (Mazii = **VND**). Cột `metrics.costMicros` … **ĐÃ ở đơn vị tiền (VND), KHÔNG… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/google-ads.md` : 93-94 | **vi-du-chua-danh-dau** — L93: "- **Headlines** (30 ký tự): Nêu giá trị cốt lõi. \"Tra từ tiếng Nhật 1 giây\", \"Luyện JLPT N5-N1\"" · L94: "- **D… | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/meta-ads.md` : 56-58, 87, 89-91 | **so-do-that-va-ten-campaign-that-trong-phan-luat** — L58: "2 campaign tạo 15/06/2026 (`JP_MA_Install_iOS_LuongTD 15062026`, `VN_MA_Install_iOS_LuongTD 15062026`) đẩy CTR ble… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/meta-ads.md` : 223, 268 | **vi-du-va-tham-chieu-chua-tach** — L223: "Combine interests: \"Japanese language\" AND \"Education apps\"" · L268: "**Tham chiếu Mazii (01/04–22/07/2026):*… | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md` : 115, 121-122 | **so-do-that-lam-can-cu-trong-phan-luat** — L115: "đo thật 01–22/07/2026 Pangle **chiếm 47,18% chi tiêu TikTok (9,59M₫)** → vượt cổng rất xa, buộc phải xử lý" · L12… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/tiktok-ads.md` : 209 | **vi-du-chua-danh-dau** — L209: "- **POV format**: \"POV: tra từ tiếng Nhật lúc đang họp\" → relatable." | = |  |

### paid — 5 reference còn lại — 3 finding

| Bậc | File : dòng | Vấn đề | Đổi | Cũ |
|---|---|---|---|---|
| 🟡 Trung bình | `.claude/skills/ua-paid-ads-specialist/references/bidding-strategies.md` : 102 (bảng Seasonal Bidding 98-105) | **tham số mùa vụ product-specific viết thành luật trong framework** — L102: / JLPT season (T4-T6, T9-T11) / +10-20% cho education / Cạnh tranh giữa education apps / Tăng bid cho JLPT keyword… | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/audience-strategy.md` : 17, 132 | **domain-anchor trong playbook, ví dụ chưa đánh dấu** — L17: / **Interest/Behavior** / Target theo interest (language learning, Japan travel, education) / Khi chưa có Custom Au… | = |  |
| ⚪ Nhẹ | `.claude/skills/ua-paid-ads-specialist/references/creative-psychology.md` : 24, 28, 29, 34, 53, 54, 111, 116, 121, 126 | **domain-anchor / example-drift chưa đánh dấu** — L29: "Tính năng này của Mazii mà 80% user không biết" (FOMO + curiosity) / L53: **Peer proof**: "Sinh viên ĐH Hà Nội dùn… | = | ✔ |

### paid — 5 engine script — 20 finding

| Bậc | File : dòng | Vấn đề | Đổi | Cũ |
|---|---|---|---|---|
| 🔴 Nghiêm trọng | `scripts/meta_ads_pull.py` : 1364-1366, 1597-1606 | **hard-filter-neo-cau-hinh-tai-khoan-hien-tai** — if live_account.currency.upper() != "VND":             log(f"Account skipped (non VND): account_id={live_account.id} cur… | = |  |
| 🟡 Trung bình | `scripts/asa_funnel_decomp.py` : 834, 838, 883 | **project-token-cung-trong-logic-tim-file** — Path(args.campaign_file) if args.campaign_file else newest_file("asa_campaign_daily_usd_MA_*.csv") ... "no asa_campaign_… | ↓ |  |
| 🟡 Trung bình | `scripts/asa_funnel_decomp.py` : 918-921 | **pointer-gay** — "note: script prints NUMBERS only -- interpretation, owner routing and action framing follow"         " references/apple… | = |  |
| 🟡 Trung bình | `scripts/asa_funnel_decomp.py` : 43, 436-438, 457, 534, 821 | **currency-va-nguong-tien-cung-theo-tai-khoan-hien-tai** — CURRENCY = "USD" ... stray = campaign_load.currencies - {CURRENCY} ... parser.add_argument("--min-spend-abs", type=float… | = |  |
| 🟡 Trung bình | `scripts/meta_ads_funnel_decomp.py` : 41-45, 1071-1081 | **hang-so-lich-su-data-cua-du-an-hien-tai-lam-luat-canh-bao** — # Meta spine switched from the frozen manual-export baseline to the API pull on this # date: after it, `conversion` = ap… | = |  |
| 🟡 Trung bình | `scripts/meta_ads_funnel_decomp.py` : 1089-1092 | **so-do-tu-data-that-viet-nhu-luat-trong-engine** — "  install volume basis: Meta self-reported/SKAN attribution (inflated vs MMP — TW Q2/2026 +62%). "         "Use BM/MMP … | = |  |
| 🟡 Trung bình | `scripts/meta_ads_funnel_decomp.py` : 39, 1129-1140, 659, 840, 845 | **currency-va-nguong-tien-cung-theo-tai-khoan-hien-tai** — CURRENCY = "VND" ...         "--min-spend-abs",         type=float,         default=1_000_000.0,         help=f"Material… | = |  |
| 🟡 Trung bình | `scripts/meta_ads_pull.py` : 1494, 405-409 | **default-project-cung-thay-vi-doc-registry** — parser.add_argument("--project", default="MA", help="Project token to keep. Default MA.") ... raise SystemExit("--projec… | = |  |
| 🟡 Trung bình | `scripts/meta_ads_pull.py` : 39-40, 1054-1082, 1665-1670 | **hang-so-lich-su-data-cua-du-an-hien-tai-lam-luat-merge** — HISTORICAL_CUTOFF = "2026-03-31" DEFAULT_START = (dt.date.fromisoformat(HISTORICAL_CUTOFF) + dt.timedelta(days=1)).isofo… | = |  |
| 🟡 Trung bình | `scripts/tiktok_ads_funnel_decomp.py` : 45, 476, 566, 572, 781-784 | **currency-va-nguong-tien-cung-theo-tai-khoan-hien-tai** — CURRENCY = "VND" ...     min_spend_abs: float = 1_000_000.0, ... parser.add_argument("--min-spend-abs", type=float, defa… | = |  |
| 🟡 Trung bình | `scripts/tiktok_ads_pull.py` : 403-405 | **literal-project-token-trong-logic-suy-market** — match = re.match(r"^([A-Z]{2})MA(?:$/[_\-\s])", text.upper())     if match and match.group(1) in COUNTRY_NAMES:         … | = |  |
| 🟡 Trung bình | `scripts/tiktok_ads_pull.py` : 1016, 379-383 | **default-project-cung-thay-vi-doc-registry** — parser.add_argument("--project", default="MA", help="Project token to keep. Default MA.") ... raise SystemExit("--projec… | = | ✔ |
| ⚪ Nhẹ | `scripts/asa_funnel_decomp.py` : 872, 15 | **taxonomy-neo-domain-san-pham-nhan-ban-2-nguon** — breakdowns.append(("loai_campaign", "type", "BREAKDOWN by loai_campaign (Brand/Category/Competitor/Discovery/JLPT/Other/… | ↓ |  |
| ⚪ Nhẹ | `scripts/asa_funnel_decomp.py` : 811 | **market-list-cung-trong-help** — parser.add_argument("--market", default="all", help="JP / VN / TW / ID / US / HK / TH / all (default all)") | = |  |
| ⚪ Nhẹ | `scripts/meta_ads_funnel_decomp.py` : 369-373 | **vi-du-do-tu-data-that-chua-danh-dau** — Campaign NAME prefixes are unreliable for market (observed: `JP_MA_...` delivering     82% VN), so market attribution al… | = |  |
| ⚪ Nhẹ | `scripts/meta_ads_pull.py` : 84-113, 437-438 | **enum-quoc-gia-dong-trong-logic-so-khop** — COUNTRY_NAMES = {     "AE": "United Arab Emirates", ... "VN": "Vietnam", } PROJECT_COUNTRY_PREFIXES = sorted(COUNTRY_NAM… | = |  |
| ⚪ Nhẹ | `scripts/tiktok_ads_funnel_decomp.py` : 17-20 | **vi-du-do-tu-data-that-chua-danh-dau** — * market and platform come from the API breakdown files, never from the campaign     name. The spine guesses both from t… | = |  |
| ⚪ Nhẹ | `scripts/tiktok_ads_pull.py` : 37, 1015 | **default-dong-bang-theo-ky-data-cu** — DEFAULT_END = "2026-07-05" ... parser.add_argument("--end", default=DEFAULT_END, help=f"End date, YYYY-MM-DD. Default {D… | ↓ |  |
| ⚪ Nhẹ | `scripts/tiktok_ads_pull.py` : 38, 665-681 | **ghim-ten-file-data-cu-the-cua-du-an-trong-code** — PREFERRED_BASELINE_ARCHIVE = "paid_ads_tiktok_cleaned_2026-07-07.csv" ... preferred = archive_dir / PREFERRED_BASELINE_A… | ↓ |  |
| ⚪ Nhẹ | `scripts/tiktok_ads_pull.py` : 798-803 | **vi-du-do-tu-data-that-chua-danh-dau** — # Why this exists: the spine derives market AND platform from the campaign NAME # (platform silently defaults to Android… | = |  |

### paid — agent + workflow + rule — 5 finding (+2 bị bác bỏ)

| Bậc | File : dòng | Vấn đề | Đổi | Cũ |
|---|---|---|---|---|
| 🟡 Trung bình | `.claude/rules/commands-cookbook.md` : 36, 40 | **project-code-filename** — # → Raw Data/UA/Paid Ads/Meta/meta_{placement,engagement}_daily_MA_<start>_<end>.csv (spine KHÔNG bị đụng) /// # → Raw D… | = | ✔ |
| 🟡 Trung bình | `.claude/rules/commands-cookbook.md` : 129 | **project-code-glob + domain-anchor-taxonomy** — ASA (pull trực tiếp qua API, `scripts/asa_pull.py`): dùng `asa_campaign_daily_usd_MA_*.csv` / `asa_adgroup_daily_usd_MA_… | = | ✔ |
| ⚪ Nhẹ | `.claude/agents/ua-paid-ads-analyzer.md` : 39 | **project-code-glob** — → `asa_campaign_daily_usd_MA_*.csv` (theo campaign, cột `market` + `loai_campaign` đã phân loại sẵn | ↓ | ✔ |
| ⚪ Nhẹ | `.claude/agents/ua-paid-ads-analyzer.md` : 39 | **domain-anchor-taxonomy** — Brand/Category/Competitor/Discovery/JLPT/Other/Search — KHÔNG cần tự parse campaign_name | = | ✔ |
| ⚪ Nhẹ | `.claude/agents/ua-paid-ads-analyzer.md` : 20 | **pointer-gay** — - `references/<platform>.md` theo scope (BẮT BUỘC): vd **`google-ads.md`** cho Google Ads/UAC; `meta-ads.md` / `tiktok-a… | ↓ |  |

*Bị phản biện bác bỏ:* `.claude/rules/commands-cookbook.md`:25, 32 (account-param-as-rule); `.claude/rules/commands-cookbook.md`:41 (account-naming-convention-as-rule)

### aso — SKILL + handoff + references — 15 finding (+1 bị bác bỏ)

| Bậc | File : dòng | Vấn đề | Đổi | Cũ |
|---|---|---|---|---|
| 🟡 Trung bình | `.claude/skills/designer-aso/HANDOFF.md` : 4, 203 | **absolute-path-broken-pointer** — Plan gốc: `C:\Users\Admin\.claude\plans\bright-jumping-abelson.md`. | = |  |
| 🟡 Trung bình | `.claude/skills/designer-aso/HANDOFF.md` : 158 | **broken-pointer** — ### 8.1 Kiến trúc đề xuất (theo mẫu `scripts/banner/server.py` + `scripts/control-room/server.py`) | = |  |
| 🟡 Trung bình | `.claude/skills/designer-aso/SKILL.md` : 215 | **persona-market-hardcode** — Cách dùng khi build 1 listing: chọn 1 bộ theo **nhóm audience** (đọc `audience`: `mature` = nhóm 25–40 đi làm/định cư JP… | = |  |
| 🟡 Trung bình | `.claude/skills/designer-aso/references/creative-direction.md` : 16 | **brand-asset-hardcode** — 1. **Art-direction brand pack** — Brand DNA (mascot あ đỏ, radial sunburst, typography hero, CTA pill, palette) + archety… | = |  |
| 🟡 Trung bình | `.claude/skills/designer-aso/references/frame-grammar.md` : 10 | **brand-hex-hardcode** — z0  NỀN          background của .frame: màu/gradient brand evergreen (xanh #1371E2 + pastel — store ASO là EVERGREEN, KH… | = | ✔ |
| ⚪ Nhẹ | `.claude/skills/designer-aso/HANDOFF-callout.md` : 59 | **asset-id-hardcode** — File design: `[Mazii re-brand] 02A.App Design_Handover (New)` key `Nk5L22h5xSC09Or0GeNXDw`; screens đã lấy mẫu trong `_m… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/HANDOFF-callout.md` : 16, 18, 118, 205, 235, 238 | **calibration-locale-history** — 1. `git pull` nhánh `luongtd` → `python setup.py` (tự cài deps Python + Tesseract portable + tessdata vie/eng/jpn/chi_tr… | = |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/HANDOFF.md` : 180 | **credential-hardcode-drift** — - [ ] Creds upload store: ASC key đã có (`config/AuthKey_GU2LH86M24.p8`); Play cần service account có quyền `androidpubl… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/SKILL.md` : 70, 102, 218 | **style-registry-drift** — / **Mode (basic/creative)** / — / **suy từ phong cách** / request / Phong cách quyết: Kanji→creative, Basic→basic. Hoặc … | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/SKILL.md` : 133 | **locale-enum-hardcode** — / AC-1 / **Chữ có dấu** ở lớp HTML, KHÔNG để AI gen render / 0 ký tự sai/méo. Đúng dấu locale (vi/ja/zh-TW/id/en). Chữ l… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/SKILL.md` : 115 | **example-drift** — chọn phần tử **củng cố đúng message đó** (frame "tra Kanji bằng tay" → ô viết tay; tránh chrome chung chung như tab bar/… | = |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/references/caption-localization.md` : 21, 22, 41 | **domain-anchor-wording** — / TW / `zh-TW` / **font phủ glyph Nhật/Hán** / đặc, ít glyph / ngắt theo cụm nghĩa /  … [ ] Font đúng locale (CJK → font… | = |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/references/device-frame-selection.md` : 11 | **product-name-in-rule** — Với brand có primary cool blue như Mazii, nhóm on-brand color là Deep Blue / Mist Blue / Sky Blue; nhóm warm như Cosmic … | = |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/references/frame-grammar.md` : 97 | **absolute-path** — - **Tiêu đề chính = font chủ đạo brand** (kể cả tiếng Việt có dấu). Nhúng `@font-face` đường dẫn local tuyệt đối `file:/… | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/references/intake-ui-assets.md` : 20 | **example-drift** — │   ├── jlpt-test.png | = |  |

*Bị phản biện bác bỏ:* `.claude/skills/designer-aso/HANDOFF.md`:12, 118-121, 185-186, 190 (history-log-product-tokens)

### aso — templates + agent + workflow — 5 finding (+2 bị bác bỏ)

| Bậc | File : dòng | Vấn đề | Đổi | Cũ |
|---|---|---|---|---|
| ⚪ Nhẹ | `.claude/skills/designer-aso/templates/frame.css` : 37, 75-98 | **domain-anchor-ten-style** — /* Style Kanji: nền pastel phẳng, radial rất mềm */ ... /* ── Style Kanji (tùy chọn): headline 2 tầng + chữ nhấn trong k… | = | ✔ |
| ⚪ Nhẹ | `.claude/skills/designer-aso/templates/frame.html.tmpl` : 18-19 | **domain-anchor-ten-style** — {{HEADLINE_PRE_HTML}}— dòng trên headline (style Kanji 2 tầng; "" nếu không dùng) / {{HEADLINE_HTML}} ... style Kanji → … | = | ✔ |
| ⚪ Nhẹ | `.claude/skills/designer-aso/templates/manifest.schema.json` : 52 | **market-locale-list-cung** — "locale": { "type": "string", "description": "vi / ja / zh-TW / id / en — khớp brand.json.locales" }, | ↓ |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/templates/manifest.schema.json` : 104-105 | **mau-mac-dinh-theo-brand-hien-tai** — "bg": ... "Style Kanji dùng làm nền pastel (bỏ trống = pastel xanh nhạt mặc định)." / "text_theme": ... "dark = xanh bra… | = |  |
| ⚪ Nhẹ | `.claude/skills/designer-aso/templates/manifest.schema.json` : 100, 102, 103 | **domain-anchor-ten-style** — "Style Kanji (creative): đây là cụm chữ NHẤN, render trong khối màu bút dạ." / "(Style Kanji — CREATIVE only, tùy chọn) … | = | ✔ |

*Bị phản biện bác bỏ:* `.claude/skills/designer-aso/templates/manifest.schema.json`:15 (vi-du-chua-danh-dau); `.claude/skills/designer-aso/templates/frame.html.tmpl`:8 (vi-du-font-brand-hien-tai)

### aso — script callout + frame — 4 finding (+1 bị bác bỏ)

| Bậc | File : dòng | Vấn đề | Đổi | Cũ |
|---|---|---|---|---|
| ⚪ Nhẹ | `scripts/aso-screenshot/callout_detect.py` : 36-43 | **locale-enum-cung-trong-engine** — LANG_BY_LOCALE = {     "vi": "vie+eng",     "ja": "jpn+eng",     "en": "eng",     "zh-TW": "chi_tra",     "zh_Hant": "ch… | ↓ |  |
| ⚪ Nhẹ | `scripts/aso-screenshot/figma_ui_metrics.py` : 13-17 | **vi-du-chua-danh-dau (id thiet ke san pham)** — CLI:   python scripts/aso-screenshot/figma_ui_metrics.py \     --file-key Nk5L22h5xSC09Or0GeNXDw \     --nodes "20714:24… | = |  |
| ⚪ Nhẹ | `scripts/aso-screenshot/frame_compose.py` : 33, 1035 | **locale-enum-cung-trong-engine** — L33: `CJK_LOCALES = {"ja", "zh-TW"}`  /  L1035: `headline_font = brand["fonts"]["headline_cjk"] if locale in CJK_LOCALES… | ↓ |  |
| ⚪ Nhẹ | `scripts/aso-screenshot/frame_compose.py` : 333-334, 904, 1046 | **domain-anchor-gate-logic** — L333-334: `def apply_kanji_profile_defaults(frame, profile, flags):` / `    if profile.get("style") != "kanji":` `      … | ↓ |  |

*Bị phản biện bác bỏ:* `scripts/aso-screenshot/callout_detect_harness.py`:25-47 (fixture-san-pham-noi-tuyen-trong-script)

### aso — script brandpack/bg/device/validate — 10 finding (+2 bị bác bỏ)

| Bậc | File : dòng | Vấn đề | Đổi | Cũ |
|---|---|---|---|---|
| 🟡 Trung bình | `scripts/aso-screenshot/build_review_gallery.py` : 9-10, 242, 308, 316, 346 | **brand-color-default** — (L9-10) "PRODUCT-AGNOSTIC: app name + accent colour come from brand.json … No brand/product hardcode."  … (L242) accent … | = |  |
| 🟡 Trung bình | `scripts/aso-screenshot/make_backgrounds.py` : 19-23, 1205, 510-523 | **domain-anchor-hardcode** — JAPANESE_WATERMARKS = ["日", "本", "語", "学", "字", "読", "書", "あ"]  … (L1205) recipe["watermark_glyph"] = JAPANESE_WATERMARK… | = | ✔ |
| 🟡 Trung bình | `scripts/aso-screenshot/make_backgrounds.py` : 25-53 | **brand-palette-duplicate** — PALETTE = {"blue": "#1371E2", "blue_dark": "#0b54c0", "navy": "#0c458a", "blue_pale": "#e7f1fc", "blue_soft": "#9ec5f3",… | = |  |
| 🟡 Trung bình | `scripts/aso-screenshot/make_backgrounds.py` : 408-437, 1093-1107 | **persona-market-anchor** — OFFICIAL_SETS = {"mono_blue": {… "note": "1 màu xanh brand chủ đạo + watermark chữ Nhật — nhóm 25–40 đi làm/định cư JP."… | = |  |
| 🟡 Trung bình | `scripts/aso-screenshot/resolve_brand_pack.py` : 495-497, 501-505, 516-518, 596-599 | **brand-font-hardcode** — neulis = find_font(fonts_dir, r"neulis.*(extra.?bold/black/bold)?", (".otf", ".ttf"))     cjk = find_font(fonts_dir, r"m… | = |  |
| ⚪ Nhẹ | `scripts/aso-screenshot/README.md` : 53-54, 71, 101-102 | **example-drift** — "headline": "Học Nhật ngữ\nnhanh hơn",       "subcaption": "Từ điển, JLPT, flashcard trong một app"   … (L54/L71) --app-… | = |  |
| ⚪ Nhẹ | `scripts/aso-screenshot/build_bg_picker.py` : 311, 343 | **brand-color-in-tool-chrome** — --picker-accent:#1371e2;     --picker-accent-2:#ffbf3d;   (lặp lại ở L343 trong :root[data-theme="light"]) | = |  |
| ⚪ Nhẹ | `scripts/aso-screenshot/composite_frame_test.py` : 18-39, 53, 182 | **fixture-hardcode** — DEFAULT_REAL_APP_DIR = Path("references/product-info/app-ui/vi") REAL_APP_SEQUENCE = ["trang-chu.jpg", "tra-tu-vung.jpg"… | = |  |
| ⚪ Nhẹ | `scripts/aso-screenshot/resolve_brand_pack.py` : 25-26, 508-509 | **market-list-hardcode** — MARKETS = ["VN", "JP", "TW", "ID", "US"] LOCALES = {"VN": "vi", "JP": "ja", "TW": "zh-TW", "ID": "id", "US": "en"}   … (… | ↓ | ✔ |
| ⚪ Nhẹ | `scripts/aso-screenshot/resolve_brand_pack.py` : 15-24 | **product-token-leftover** — COLOR_KEYS = {     "primary": ["primary", "blue", "mazii blue"],     "secondary": ["yellow"], | = | ✔ |

*Bị phản biện bác bỏ:* `scripts/aso-screenshot/device_frame_select.py`:467-478 (calibration-asymmetry); `scripts/aso-screenshot/mode_enforcement_test.py`:37, 46 (example-drift)

**Tổng: 105 finding có địa chỉ.**

### Danh sách file đã verify SẠCH

- **paid — SKILL + scoring + report**: `.claude/skills/ua-paid-ads-specialist/references/metrics-glossary.md`
- **paid — 4 playbook network**: _không file nào sạch hoàn toàn_
- **paid — 5 reference còn lại**: `.claude/skills/ua-paid-ads-specialist/references/attribution-measurement.md`, `.claude/skills/ua-paid-ads-specialist/references/bias-framework.md`
- **paid — 5 engine script**: _không file nào sạch hoàn toàn_
- **paid — agent + workflow + rule**: `.claude/workflows/paid-specialist-fanout.js`, `.claude/workflows/ua-specialist-fanout.js`
- **aso — SKILL + handoff + references**: `.claude/skills/designer-aso/references/store-spec.md`, `.claude/skills/designer-aso/references/screenshot-storytelling.md`
- **aso — templates + agent + workflow**: `.claude/skills/designer-aso/templates/store-spec.json`, `.claude/agents/aso-screenshot-builder.md`, `.claude/workflows/aso-screenshot-fanout.js`
- **aso — script callout + frame**: `scripts/aso-screenshot/callout_compose.py`, `scripts/aso-screenshot/probe_frame_geometry.py`, `scripts/aso-screenshot/render_batch.py`
- **aso — script brandpack/bg/device/validate**: `scripts/aso-screenshot/build_bg_registry.py`, `scripts/aso-screenshot/build_bg_sets.py`, `scripts/aso-screenshot/build_frame_color_registry.py`, `scripts/aso-screenshot/select_device_frame.py`, `scripts/aso-screenshot/add_device_frame_manual.py`, `scripts/aso-screenshot/fetch_device_frames.py`, `scripts/aso-screenshot/import_figma_bezels.py`, `scripts/aso-screenshot/validate_store_image.py`, `scripts/aso-screenshot/flatten_play.py`, `scripts/aso-screenshot/aso_utils.py`

---

## Phụ lục B — The Evil phản biện (lượt B)

> Phản biện chạy trên **bản đầu** của lượt B. Toàn bộ 7 điểm đã được sửa và hợp nhất vào §0–§5 ở trên; giữ nguyên văn ở đây làm dấu vết kiểm chứng.


## The Evil — Phản biện

> **Cường độ:** BRUTAL | **Năng lực:** Broad Critic + Anti-Rationalization Lens | **Góc:** 5 unit độc lập (Logic&Data · Blind Spots · Feasibility · Anti-Rationalization · Bias Scan) → tổng hợp Phase 3 | **Ngày:** 02/08/2026
> **Đối tượng:** `docs/product-agnostic-reaudit-paidads-designeraso.md`

---

### Tổng quan

**7 lỗ hổng giữ lại** (từ 54 finding thô, sau dedup + escalation + loại finding không có bằng chứng cứng).
**Verdict: WEAK — 5/10.**

Một dòng: **tầng bằng chứng của báo cáo rất tốt (trích dẫn đúng tới từng dòng, mọi đường dẫn gãy đều kiểm được, danh sách SẠCH không bịa), nhưng tầng KHUNG đặt lên trên nó — §0 tiền đề, con số headline, phạm vi công bố, và hạng mục sửa số 1 — đều sai theo hướng có lợi cho chính báo cáo, và mỗi cái đều sẽ đổi việc mà đội thực sự làm.**

Ràng buộc chấm điểm: unit Anti-Rationalization báo **FAIL nguyên tắc 1 (Sequence) và 5 (No Labels)** → theo quy tắc, không được xếp Solid/Reasonable. Tôi cho 5 (mức trần của Weak) vì phần bằng chứng thô thật sự chắc, không phải báo cáo cẩu thả.

---

### Anti-Rationalization Scorecard

| # | Nguyên tắc | Kết quả | Ghi chú |
|---|---|---|---|
| 1 | **Sequence** (quan sát → kết luận) | **FAIL** | §0 chốt "1 nửa tiền đề chính xác" trước, rồi chọn 5 mốc commit hợp câu chuyện. Hai lệnh git đơn giản (`--diff-filter=A`) và một lệnh grep trên chính bản audit cũ đều bác bỏ kết luận đó. |
| 2 | **Evidence Chain** | **PARTIAL** | Source citation xuất sắc (tôi kiểm 15+ trích dẫn, sai lệch duy nhất là 1 dòng). Nhưng 0/105 finding có mắt xích Measurement: không finding nào trả lời "đã xảy ra chưa" và "đo thế nào sau khi sửa". |
| 3 | **Falsifiability** | **FAIL** | Toàn văn 178 dòng: 0 điều kiện dạng "nếu thấy X thì kết luận này sai". Tiền đề gốc (sẽ có sản phẩm thứ 2) chưa từng được phát biểu, nên không thể bác. |
| 4 | **Mechanism** | **PARTIAL** | P1 có cơ chế rõ. P2-5 (hạng mục nặng nhất) bỏ trống đúng khớp nối: KB chưa tách theo project thì chuyển số sang đó chỉ đổi chỗ chứa. P2-12 tái bản y nguyên khuyến nghị 30/07 đã có bằng chứng không chạy. |
| 5 | **No Labels** | **FAIL** | "Kiến trúc đúng → chỉ cần dọn dẹp" (từ 0 finding high suy ra nhãn, từ nhãn suy ra ngân sách P3 nửa ngày); "Sạch tuyệt đối"; "5 nghiêm trọng" gồm 1 mục chính báo cáo đã tự hạ bậc. |
| 6 | **Alternative Paths** | **FAIL** | §6 có đúng 1 lộ trình, 12 mục, 0 lần xuất hiện "phương án"/"đánh đổi"/"rollback". Không cân nhắc hook-chặn (rẻ hơn, chống tái phát, hạ tầng đã có sẵn trong repo). |
| 7 | **Non-Obvious** | **PASS** | Và pass thật: §2.1 là lỗi chức năng không ai đọc đề bài 30 giây nghĩ ra; §3.1 quan sát "engine mới thụt lùi so với engine cũ" là insight về CHIỀU DI CHUYỂN, không phải danh sách token. |

---

### Điểm mạnh (ghi trước khi chê — nguyên tắc công bằng)

Tôi tự kiểm, không chép lời báo cáo:

- **Trích dẫn chính xác gần như tuyệt đối.** 5 unit spot-check độc lập 30+ vị trí, chỉ tìm ra 1 chỗ lệch 1 dòng và 3 chỗ paraphrase-trong-ngoặc-kép. Với báo cáo do 18 agent sinh ra, đây là kỷ luật hiếm.
- **Toàn bộ claim "đường dẫn không tồn tại" đúng 100%** — tôi test từng cái: `Raw Data/Paid Ads Data/`, `Project Information/`, `bright-jumping-abelson.md`, `scripts/control-room/server.py` đều MISSING; đường thật đề xuất đều EXISTS. Đây cũng là nhóm duy nhất đang gây hại cho sản phẩm ĐANG chạy.
- **Danh sách SẠCH không bịa** — chỗ dễ bịa nhất. Tôi grep 5 engine với `mazii|933081417|com.mazii|duolingo|#1371E2|D:\eUp` → đúng 0 hit như báo cáo khai.
- **Vòng phản biện có dấu vết thật.** §3.2 tự bác cảnh báo của chính auditor: `asa_funnel_decomp.py:821 --min-spend-abs default=40.0 help="min spend USD (default $40 ~ 1M VND)"` — đúng cả con số lẫn phần quy đổi. Có cơ hội cherry-pick để làm paid ads xấu hơn mà không làm.
- **§3.1 là bằng chứng mạnh nhất toàn báo cáo và đứng vững:** `google_ads_funnel_decomp.py:29,954` có `DEFAULT_PROJECT` + `--project`; `asa_funnel_decomp.py` đếm `--project` = 0.

---

### Chi tiết phản biện

#### 1. [CRITICAL — confirmed by 4 angles] §0 dựng tiền đề sai, và sai theo hướng bảo vệ phương pháp đang được tái dùng

**Nguồn flag:** A (#9), B (#8), D (#1), E (#1) — 4 unit độc lập, mỗi unit đi bằng lệnh khác nhau.

**Vấn đề:** §0 chốt hai mệnh đề, cả hai đều bị git và chính bản audit cũ bác:

- *"designer-aso — Sau ngày audit, chưa từng được chấm"*: **SAI.** Bản 30/07 chấm designer-aso ở 3 vị trí — dòng 97 (`designer-aso/references/frame-grammar.md` — hex Mazii làm MẶC ĐỊNH lớp nền), dòng 111 (`resolve_brand_pack.py` MARKETS/LOCALES/alias "mazii blue", `make_backgrounds.py` watermark glyph tiếng Nhật), dòng 128 (tên style "kanji"). Đúng 3 trong 6 dòng của bảng §3.6. Và chính §3.6 tự khai *"(đã biết từ 30/07, chưa sửa)"* — báo cáo mâu thuẫn với chính nó cách nhau 100 dòng.
- *"bỏ sót toàn bộ 5 engine script mới"*: **SAI.** `git log --diff-filter=A`: `meta_ads_pull.py` và `tiktok_ads_pull.py` đều tạo **08/07/2026** (a475d46), tồn tại 3 tuần TRƯỚC bản audit. Chỉ 3 file sinh 29/07. Và `tiktok_ads_pull.py` đã bị audit 30/07 nêu đích danh (dòng 107). "~5.000 dòng" đo thật = 6.058.

Hệ quả nặng nhất: finding CRITICAL duy nhất của báo cáo (§2.1) nằm trong file **đã trong tầm audit 30/07**. Đó là lỗ thủng của PHƯƠNG PHÁP, không phải vùng-code-mới-chưa-kịp-chấm.

**Tại sao nghiêm trọng:** §0 tồn tại để chứng minh báo cáo khắt khe với dữ kiện hơn lời đặt vấn đề. Chính chỗ đó lại phóng đại và sai phân loại. Câu chuyện được chọn — "audit cũ vẫn ổn, chỉ nông ở phần code mới" — là câu chuyện bảo vệ uy tín của phương pháp cũ, mà phương pháp cũ chính là phương pháp (9 agent song song) đang tạo ra báo cáo này. Câu hỏi đúng chưa từng được đặt: nếu 9 agent bỏ sót một lỗi sai-âm-thầm trong file 1.750 dòng đang trong scope, thì lần này đang bỏ sót gì? Báo cáo không có một dòng nào ước lượng độ tin cậy của chính nó.

**Gợi ý:** Viết lại §0 theo đúng thứ tự Observe→Conclude: (a) 3 mục designer-aso đã bị chấm 30/07; (b) 2/5 engine tạo 08/07, 1 trong đó đã bị nêu tên; (c) vùng mù thật là cụm callout 31/07 — và nói thẳng kết quả của nó: 0 nghiêm trọng, 0 trung bình. Kết luận đúng: **tiền đề của user sai về phạm vi nhưng đúng về kết quả — nguyên nhân là ĐỘ SÂU của phương pháp, không phải mốc thời gian.** Thêm 1 dòng: "coi 105 finding là sàn dưới".

---

#### 2. [CRITICAL — confirmed by 4 angles] §2.1 sai cả chẩn đoán lẫn đơn thuốc; P1-1 như viết sẽ tạo ra lỗi âm thầm nặng hơn lỗi nó đi sửa

**Nguồn flag:** C (#1, đơn thuốc), A (#1) + D (#3) + E (#4, chẩn đoán).

**Vấn đề — hai tầng:**

*(a) Chẩn đoán.* §2.1 xếp CRITICAL bằng 3 mệnh đề: "không exception / không exit code khác 0 / chỉ in 1 dòng log". Kiểm thật thì 2/3 sai một phần:
- Nhánh extras (dòng 1364) nằm trong `pull_extras()`, hàm kết thúc `return 0 if out_rows else 1`, main gom `status |= pull_extras(...)` → **thoát mã 1**, không phải mã 0.
- Nhánh spine (dòng 1597) **không "chỉ in 1 dòng log"**: có `skipped_non_vnd` counter (1580/1598), cờ per-account (1599), dòng tổng `skipped_non_vnd_accounts=` (1699), dòng per-account (1733).

Lỗi thật vẫn còn (spine exit 0 + ghi file), nhưng hẹp hơn mô tả. Dev đọc bản này sẽ đi "thêm log" vào chỗ đã có telemetry.

*(b) Đơn thuốc — nặng hơn.* §2.1 kê: *"Đọc danh sách tệ hợp lệ từ config theo project, mặc định = **không lọc**"*. Nhưng `FIELDS` (dòng 46-65) **không có cột `currency`**: `date, channel, campaign_name, adgroup_name, ad_name, country_code, country_name, platform, type, spend, impression, click, conversion, cpm, cpc, cpi, ctr, cr, market`. Chuỗi `"currency"` chỉ được đọc vào object (dòng 516), chưa bao giờ ghi xuống dòng dữ liệu. Nhiều account gom vào cùng dict `buckets` (1353) trong một vòng lặp (1358).

Bỏ hàng rào với mặc định không-lọc = **spend VND + USD + JPY cộng thẳng vào cùng ô `spend`, không cột nào cho biết đã trộn**. So với lỗi hiện tại (bỏ account → ra 0, và spine có counter báo), lỗi mới ra một con số **trông hợp lệ** và sai ~26.000 lần — đúng định nghĩa "sai âm thầm" mà chính §2.1 dùng để leo lên nghiêm trọng.

**Tại sao nghiêm trọng:** Đây là hạng mục ĐẦU TIÊN của P1, đóng dấu "nên làm ngay", và là finding mới duy nhất. Số này chảy thẳng vào CPI/ME Ads Install của báo cáo Leader MKT. Ai làm đúng chữ sẽ chuyển repo từ "thiếu data, biết là thiếu" sang "có data, tin là đúng, thực tế sai".

**Gợi ý:** Tách §2.1 làm 2 nhánh đúng thực tế (spine im lặng thật / extras đã có exit 1). Viết lại P1-1 thành 2 bước có thứ tự bắt buộc: **(1)** thêm cột `currency` vào `FIELDS` — điều kiện tiên quyết, ~5 dòng; **(2)** chỉ sau đó mới nới lọc, và fail-loud (`SystemExit`) khi một lần chạy gom >1 tệ vào cùng file. Ghi rõ: **không được làm (2) trước (1)**. Thêm dòng "đã xảy ra chưa": tài khoản hiện tại là VND → thiệt hại hôm nay = 0, rủi ro là tương lai.

---

#### 3. [CRITICAL — confirmed by 4 angles] Độ phủ hụt so với phạm vi công bố, và chính lỗ hổng đó vô hiệu hoá 2 nhãn trấn an lớn nhất của báo cáo

**Nguồn flag:** B (#1, #2, #3, #4), C (#4), D (#2), E (#2, #7).

**Vấn đề:** §1 công bố phạm vi và §5 gắn nhãn SẠCH, nhưng đối chiếu thực tế:

- **8 file trong phạm vi công bố không xuất hiện một lần nào** trong báo cáo — không finding, không clean list: paid ads `creative-psychology.md`, `audience-strategy.md`, `weekly-report-structure.md`, `campaign-scoring.md`; designer-aso `HANDOFF-callout.md`, `caption-localization.md`, `device-frame-selection.md`, `intake-ui-assets.md`. Ít nhất 3 file có vi phạm thật theo đúng tiêu chí §0 (`creative-psychology.md` 3 token Mazii; `device-frame-selection.md:11` "brand có primary cool blue như Mazii"; `HANDOFF-callout.md:59` tên file Figma + key + đường tái tạo khoá máy).
- **Skill paid ads ra lệnh chạy 17 script, báo cáo chấm 5**, không một câu biện minh. Bị loại có `asa_pull.py` (2.677 dòng, audit 30/07 xếp HIGH) và `google_ads_funnel_decomp.py` (chỉ được dùng làm mốc KHEN ở §3.1 chứ không quét).
- **3 defect thật bị bỏ sót, tôi kiểm trực tiếp:**
  - `tiktok_ads_pull.py:403` — `re.match(r"^([A-Z]{2})MA(?:$|[_\-\s])", ...)`: mã `MA` nằm cứng trong regex suy ra thị trường, **trong khi dòng 391 của chính file đó dùng `re.escape(project)` đúng cách**. Bất nhất nội bộ, không đi qua `--project`.
  - `meta_ads_funnel_decomp.py:763,1138` — ngưỡng `1_000_000.0` đặt ở 2 nơi, **cấu trúc giống hệt** file TikTok mà §3.2 gán riêng cho TikTok. P1-4 sửa 1 file, để nguyên file song sinh.
  - `build_bg_picker.py:311,343` — `--picker-accent:#1371e2` ở cả light lẫn dark theme, đúng lỗi §3.6 đã bắt ở `build_review_gallery.py`. Nguyên nhân khả dĩ: grep hex chạy phân biệt hoa-thường.

**Tại sao nghiêm trọng:** Lỗ hổng này không đứng một mình — nó phá đúng 2 nhãn mà Leader sẽ nhớ. **"designer-aso: KHÔNG có lỗi nghiêm trọng nào. Kiến trúc đúng — chỉ cần dọn dẹp"** được rút ra khi 4/10 file skill và 7/25 script chưa ai mở. **"Nhóm engine mới: 0 hit"** đúng với bộ token báo cáo tự chọn, nhưng bộ đó hẹp hơn tiêu chí §0 mà §0 tuyên bố giữ nguyên (bỏ hạng mục "domain anchor JLPT" — `asa_funnel_decomp.py:15,872` có JLPT). Nhãn "sạch" ở đây chỉ có nghĩa "không chứa token sản phẩm", nhưng câu "pattern đúng nên nhân rộng" là tuyên bố CHẤT LƯỢNG rút từ một phép đo chỉ về TOKEN.

**Gợi ý:** (1) Thêm **coverage matrix** liệt kê đủ 13+10 file và 25 script với đúng 3 trạng thái: có-finding / verify-sạch / **chưa-quét** — "không có tên" phải thôi đồng nghĩa "sạch". (2) Bổ sung 3 defect trên vào đúng mục và mở rộng P1-4 thành "2 engine × 2 nơi". (3) Đổi "Sạch tuyệt đối" → "sạch token sản phẩm (chưa kiểm chất lượng code)"; xoá "Kiến trúc đúng — chỉ cần dọn dẹp", thay bằng số: "0 high / 10 medium, trong đó 3 nằm ở tầng dùng chung (resolver + generator asset) → không thuộc nhóm cosmetic". (4) Chạy lại grep hex ở chế độ không phân biệt hoa-thường.

---

#### 4. [CRITICAL — confirmed by 4 angles] Mọi con số headline đều không khớp thân bài — và chúng là work order, không phải trang trí

**Nguồn flag:** A (#4, #6, #10, #11), C (#3, #10c), D (#4, #7), E (#3, #8).

**Vấn đề:** Bốn con số, bốn kiểu lệch:

| Con số | Báo cáo ghi | Thực tế |
|---|---|---|
| `MA` viết cứng | "**8 chỗ**" (§3.1) → P2-8 "thay ở **8 vị trí**" | Chính danh sách của §3.1 đã ra 11 mục. Grep thật: `_MA_` 24 lần / 7 file (apple-search-ads 5 không phải 3; meta-ads 8; commands-cookbook 8 dòng chứ không phải 3). Chưa kể ≥4 file không có trong danh sách: `extractor/source-registry.md`, `file-naming.md` (**2 nơi định nghĩa quy ước**), `ads-dashboard/lib/facts_asa.py:36,64` (**LOGIC parse đang chạy**, không phải chuỗi). |
| Nghiêm trọng | "**5 điểm**", ghi rõ "con số ở bảng trên là **sau lọc**" | §2.5 tự viết "Phản biện đã **hạ từ nghiêm trọng xuống trung bình**", và §6 xếp nó vào P2. Thực = 4. |
| designer-aso medium | "**10 điểm trung bình**" (§3.6 + bảng §1) | Bảng bên dưới có **6 dòng**. 4 finding không có địa chỉ và không vào lộ trình sửa. |
| Tổng | "**105 finding**", "5 REFUTED, 8 hạ bậc" | Đếm được trong văn bản: ~34. Nguồn duy nhất cho phần còn lại là `wf_e5a05202-da5` — `find . -name "*e5a05202*"` → rỗng. |

Thêm một lỗi so sánh: bảng §1 đặt cạnh nhau 71 và 34 rồi đọc thẳng thành phán quyết chất lượng, nhưng mẫu số lệch gần gấp đôi (≈21 file vs 39 file). Mật độ thật 3,38 vs 0,87 — chênh ~4×, và nó đánh giá **nhẹ** cho paid ads.

**Tại sao nghiêm trọng:** Đây không phải lỗi làm tròn. "8 vị trí" là dòng lệnh thi công: dev sửa đủ 8, đóng ticket, ≥16 chỗ còn ghim `MA` — trong đó `facts_asa.py` là app localhost đang chạy, sửa quy ước đặt tên mà quên nó thì dashboard vỡ ngầm (`_is_multi_market` gán sai scope), không crash. "5 nghiêm trọng" là câu chốt Exec Summary. 4 finding designer-aso biến mất khỏi lộ trình nhưng vẫn được tính vào mẫu số để so 2 vùng — vừa thổi số, vừa để lọt việc. Và báo cáo tự tuyên bố vòng phản biện "đã lọc thật" rồi không áp kết quả lọc vào bảng tổng — làm hỏng đúng cái nó dùng để chứng minh mình đáng tin.

**Gợi ý:** Thay mọi con số ước lượng bằng **lệnh grep tái lập được + bảng đếm per-file**, và viết P2-8 thành **tiêu chí nghiệm thu** chứ không phải số vị trí: *"xong = `grep -rn '_MA_' .claude/ scripts/ config/` trả 0 hit"*. Tách nhóm (a) chuỗi trong tài liệu — rẻ, sửa hàng loạt; (b) **LOGIC trong code đang chạy** (`facts_asa.py:36,64`, `asa_funnel_decomp.py:834,883`) — bắt buộc chạy lại đối chiếu output trước/sau. Sửa bảng §1 thành 4 nghiêm trọng, bổ sung 4 dòng designer-aso còn thiếu, thêm 2 cột (số file quét, finding/file), và **đính phụ lục 105 finding vào `docs/`** — hoặc hạ con số headline xuống đúng số có tên.

---

#### 5. [MAJOR — confirmed by 2 angles] §6 không có cách nào để biết đã sửa xong / sửa đúng / lùi thế nào — trong khi repo đã có sẵn 3 tầng gác config-driven

**Nguồn flag:** C (#2, #4, #5, #7), D (#8).

**Vấn đề:** Đọc hết §6 (dòng 154-174): 12 hạng mục, 0 tiêu chí nghiệm thu, 0 test, 0 định nghĩa "xong", 0 lần xuất hiện "rollback"/"commit"/"nhánh". Trong khi `.claude/settings.json` đã wire 9 hook, 3 trong số đó **declarative** — thêm luật = thêm 1 object JSON, không viết code: `config/policy_rules.json` (`path_glob` + `input_regex`), `config/repo_consistency_checks.json` (docstring tự khai "thêm check = sửa JSON"), `config/report_lint.json`. Thậm chí đã có `scripts/skill_creator_agnostic_guard.py` — hook CHỈ để nhắc product-agnostic — nhưng nó chỉ bắn khi `tool_name == "Skill"`, không phủ Write/Edit thẳng vào SKILL.md, tức đúng cách 12 hạng mục này sẽ được sửa. Báo cáo không nhắc một chữ.

Ba rủi ro cụ thể của lộ trình, chưa được nhận diện:
- **P2-5 gãy 4 con trỏ.** Rút bảng benchmark khỏi 3 playbook sẽ để lại 4 chỉ dẫn BẮT BUỘC trỏ vào chỗ trống: `SKILL.md:77`, `SKILL.md:177`, `campaign-scoring.md:51`, `campaign-scoring.md:65` (dòng 65 là luật chấm điểm ASA, không phải văn xuôi). Tức P2 tự sinh ra 4 ca mới của đúng cái bệnh P1-3 vừa chữa. `campaign-scoring.md` không xuất hiện lần nào trong báo cáo.
- **P2-5 không có owner/cadence/phương án khi rỗng**, trong khi `apple-search-ads.md:131` đang bắt "Tính lại mỗi kỳ". Bản 30/07 đề xuất đúng file này, 33 ngày sau nó vẫn chưa tồn tại — bằng chứng tại chỗ rằng "đề xuất tạo file" không đủ.
- **P2-8 có thể tái tạo lỗi P1-3.** File trên đĩa tên thật `asa_campaign_daily_usd_MA_2026-*.csv`. Đổi tài liệu thành `{PROJECT}` mà không kèm cách phân giải → agent glob nguyên chuỗi có ngoặc → 0 file → "chưa có data" → gọi extractor kéo lại thứ đã có. Đúng hậu quả §3.4 mô tả.

**Tại sao nghiêm trọng:** Bản 30/07 đã đề xuất cùng loại fix và báo cáo tự thừa nhận nó chưa được làm. Lặp lại đúng hình thức đó lần thứ hai, 12 mục thay vì 9, vẫn không gắn cổng, thì kết cục dự đoán được là bản re-audit thứ ba lại ghi "đã đề xuất 2 lần, chưa làm". Đây là lỗi kiến trúc của lộ trình.

**Gợi ý:** Thêm **P1-0 (~30 phút, rẻ nhất toàn danh sách)**: 1 entry vào `config/policy_rules.json` bắn khi Write/Edit vào `.claude/skills/**` + `scripts/**` khớp regex token sản phẩm; 1 entry `path_exists_in_doc` vào `config/repo_consistency_checks.json` để 4 đường dẫn gãy không tái sinh. Mỗi P-item kèm 1 dòng "xong = lệnh nào trả 0 hit". P2-5: sửa 4 con trỏ TRONG CÙNG commit, và ràng cập nhật vào cơ chế — để `asa/meta_ads_funnel_decomp.py` **xuất** bảng benchmark ra KB mỗi lần chạy (chúng đã tính đúng các tỉ lệ đó), biến việc cập nhật thành sản phẩm phụ thay vì task riêng. Mỗi nhóm P một commit riêng trên nhánh phụ.

---

#### 6. [MAJOR — confirmed by 4 angles] Không trả lời "khi nào đây là vấn đề thật" — và thứ tự ưu tiên hiện tại trái với ƯU TIÊN SỐ 1 của chính repo

**Nguồn flag:** B (#6), C (#6, #8), D (#5), E (#5).

**Vấn đề:** Ba khoảng trống chồng nhau:

- **Không có điều kiện kích hoạt.** `config/powerbi_projects.json` khai 3 mã (MA/MJ/HA), nhưng `find "Raw Data" -iname "*_MJ_*" -o -iname "*_HA_*"` → **0 file** (vs 58 file `MA`). Phần tốn kém nhất (P2-5, P2-8, P3-11) chỉ sinh lợi ở một tương lai chưa có ngày. Báo cáo không đặt câu này lên bàn, nên Leader không định lượng được ~2,5-3 ngày công.
- **Sai thứ bậc so với CLAUDE.md.** CLAUDE.md mở đầu bằng *"ƯU TIÊN SỐ 1 — Zero-setup... ưu tiên trên mọi tối ưu kỹ thuật khác"*; product-agnostic chỉ là một câu ở §Project Overview. Trong báo cáo, "zero-setup" xuất hiện đúng 1 lần và chỉ như tính từ mô tả lỗi; "đánh đổi"/"tradeoff" = 0 lần. Trớ trêu: 2 hạng mục có giá trị **ngay hôm nay cho sản phẩm hiện tại** — 4 đường dẫn gãy (skill kết luận sai "không có data" mỗi phiên) và `tiktok_ads_pull.py` bịa cột platform (comment của chính file: *"Any platform cut taken from the spine is fabricated"*) — lại chìm giữa các hạng mục chỉ có giá trị giả định.
- **Ước lượng P3 thiếu.** "Bỏ persona mặc định ở `make_backgrounds.py`" không phải sửa comment: `OFFICIAL_SETS` (408-436) mang `audience`, `install_official_sets()` (1082) **ghi đè `meta.json`** vào `references/product-info/aso-backgrounds/sets/`, trường `audience` được 3 script hạ nguồn đọc tiếp, thư mục đích có **48 PNG / 61 file git-track**. Đổi hằng số = ảnh hiện tại không tái tạo được từ code → phải render lại + qua cổng brand-auditor/art-director + user duyệt. Đó là chu trình sản xuất, không phải "nửa ngày".

**Tại sao nghiêm trọng:** Đây là báo cáo trình Leader MKT của đội marketing. Một danh sách 12 việc kỹ thuật không kèm "đổi lại được gì, khi nào cần" thì hoặc bị duyệt mù, hoặc bị bỏ hẳn — cả hai đều lãng phí công của 18 agent. Nếu làm dở dang P3-11, hậu quả tệ hơn không làm: code đã bỏ mặc định nhưng ảnh cũ vẫn nằm trong repo và vẫn được đọc → đúng trạng thái "2 nguồn sự thật" §3.6 muốn diệt, chỉ khác là giờ không nguồn nào tái tạo được.

**Gợi ý:** Chia lại §6 theo **TRỤC LỢI ÍCH**, không theo độ khó, và trình **3 phương án** kèm một khuyến nghị rõ:
- **(A)** Sửa tay đủ 12 mục — ~2,5-3 ngày, chống tái phát: không.
- **(B) [khuyến nghị]** Nhóm "đau ngay hôm nay, sản phẩm hiện tại" — 4 đường dẫn gãy + P1-1 (theo thứ tự 2 bước ở finding #2) + P1-4 (2 engine) + platform bịa — ~1 buổi; **cộng P1-0 hook chặn** (~30 phút, phủ cả các chỗ đếm thiếu, chống tái phát).
- **(C)** Đóng băng nhóm agnostic thuần (P2-5/8/9/10, P3-11), kích hoạt khi file dữ liệu `MJ_`/`HA_` đầu tiên rơi vào `Raw Data/`.
Tách P3-11 làm 2: file văn bản + `build_review_gallery.py` giữ ở P3; `make_backgrounds.py` + `resolve_brand_pack.py` thành hạng mục riêng có 3 bước bắt buộc (render lại → đối chiếu → cổng thẩm mỹ).

---

#### 7. [MAJOR — confirmed by 3 angles] Claim lịch sử về ASA sai, trục thời gian bị đảo, và framing "làm nặng hơn" chấm một cải tiến bằng thước nó không nhắm tới

**Nguồn flag:** A (#2, #3), E (#6).

**Vấn đề:** §2.2-2.4 viết: *"bản viết lại 29/07 **không gỡ** các neo mà audit 30/07 đã chỉ ra — nó **thêm** bảng đo thật (... theo `loai_campaign` + theo market cho ASA)"*, và §1 chốt *"bản viết lại 29/07 làm nó nặng hơn chứ không nhẹ đi"*. Ba lỗi chồng nhau:

- **Sai với ASA.** `git show --stat 2e776f3 -- apple-search-ads.md` → **10 insertions, 2 deletions**, chỉ thêm khối lệnh `asa_funnel_decomp.py` + sửa 1 câu. Bảng `## Benchmark Mazii` và dòng "JP = market chính, ~70% spend ASA" đã tồn tại nguyên văn ở `1e4f114` ngày **20/07**. Commit 29/07 thuần tuý nối engine, không thêm neo nào. (Đúng với Meta/TikTok: trước `0a09d8b` hai file chỉ có "Benchmark (Education app)" = số ngành.)
- **Đảo trục thời gian.** §0 tự dựng bảng chứng minh 29/07 < 30/07, rồi §2.2-2.4 viết như thể bản viết lại đến SAU bản audit. Một commit ngày 29 không thể "không gỡ" thứ một bản audit ngày 30 mới chỉ ra.
- **Framing một chiều.** Thông điệp commit ghi rõ ý đồ: `0a09d8b` "chuẩn hoá quy trình phân tích Meta + TikTok (IPM-first, cổng chi phí)"; `82280ba` "dọn drift khung cũ CTR-first". Đổi từ benchmark ngành sang self-benchmark là **đúng P0 Rule 1** (evidence before claim) — nó cải thiện một trục ưu tiên cao hơn, đồng thời làm xấu trục product-agnostic. Cái sai chỉ là **chỗ CẤT số**, không phải phương pháp. Báo cáo có 1 câu ghi nhận ý định nhưng câu chốt vẫn là bước lùi.

Cùng nhóm, §2.2-2.4 bỏ qua bằng chứng ngược nằm cách bằng chứng thuận 16 dòng trong cùng file: `apple-search-ads.md:131` "**Tính lại mỗi kỳ** trên file mới nhất"; `meta-ads.md:96` "tính lại mỗi kỳ từ spine mới nhất"; và `meta-ads.md:123` — nguyên blockquote *"**Bảng trên là tổng all-market — PHẢI tính lại theo từng market trước khi ra quyết định placement.**"* nằm ngay dưới đúng bảng được trích là "căn cứ cho quyết định placement". Báo cáo trích dòng 107 rồi dừng.

**Tại sao nghiêm trọng:** Claim lịch sử sai + quy trách nhiệm sai sẽ được Leader đọc như đánh giá chất lượng đợt chuẩn hoá 29/07, và tạo áp lực đảo ngược một thay đổi vừa chốt 4 ngày trước. Hai câu chuyện đòi hai hành động khác nhau: "đã được cảnh báo mà vẫn không sửa" (vấn đề tuân thủ) vs "neo được tạo ra rồi audit mới phát hiện, 3 ngày sau chưa ai sửa" (tồn đọng). Việc giấu 3 câu tự-vô-hiệu-hoá còn nâng khống severity từ "neo số cần dời chỗ" (đúng định nghĩa `medium` của audit gốc) lên "sai âm thầm" (`high`) — và vì 3/5 finding nghiêm trọng nằm ở nhóm này, nó định đoạt cả con số headline.

**Gợi ý:** Viết lại thành mốc tuyến tính, bỏ hẳn cụm "không gỡ ... mà audit đã chỉ ra": *≤20/07 ASA đã neo → 29/07 Meta/TikTok chuyển từ benchmark ngành sang số đo thật (tạo neo mới, đồng thời nâng độ nghiêm ngặt đo lường theo P0 Rule 1) → 30/07 audit ghi nhận cả 3 → 02/08 chưa file nào được sửa.* Bổ sung dòng "Bằng chứng ngược" (ASA:131, Meta:96, Meta:123) vào cả 3 mục và cân nhắc hạ về `medium`. Điều kiện tiên quyết cho P2-5: **tạo và đổ đủ số vào KB TRƯỚC**, chỉ khi đó mới gỡ bảng khỏi playbook — nếu không sẽ đẩy playbook về đúng trạng thái không-số mà 29/07 vừa dọn.

---

### Kill Question

> **`FIELDS` của `meta_ads_pull.py` (dòng 46-65) không có cột `currency`, và mọi account được gom vào cùng một dict `buckets` (dòng 1353) trong một vòng lặp — vậy khi thi hành P1-1 đúng như báo cáo viết ("mặc định = không lọc"), một dòng spend 40 USD và một dòng spend 1.000.000 VND nằm chung cột `spend` thì engine hạ nguồn phân biệt chúng bằng cách nào trước khi cộng?**

Nếu câu trả lời là "không phân biệt được" — thì P1-1 phải đổi thành 2 bước có thứ tự bắt buộc (thêm cột `currency` trước, nới lọc sau, fail-loud khi trộn tệ), và hạng mục "nên làm ngay" số 1 của báo cáo đang ở dạng không được phép thi hành.