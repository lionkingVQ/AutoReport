# Process Incidents — Bài học từ lỗi quy trình

> **Cập nhật:** 09/07/2026 | **Nguồn:** Leader MKT LuongTD — review 13/04 + sự cố 18/04, 18/06, 21/06 + RCA build-out 26/06/2026 + sự cố data-infra BM daily→monthly 09/07/2026
> Lưu các incidents quy trình đã xảy ra và rule được áp dụng để phòng ngừa. Đọc khi onboard skill mới hoặc khi viết enforcement gate — để hiểu **tại sao rule tồn tại**, không chỉ làm theo cơ học.
> **Đây cũng là kênh log sự cố KỸ THUẬT** (build/connector/doctor/handoff) — tách khỏi report marketing (channel separation 26/06). Sự cố mới ghi vào ĐÂY, KHÔNG làm phình CLAUDE.md.

---

## Incident #1 — ASO Specialist tràn scope sang Paid + Me/Re + NU/RU

**Ngày:** 13/04/2026
**Skill:** `ua-aso-specialist`
**Report liên quan:** `Reports/UA/jp_ua_all_20260413_organic-diagnostic_2026-03.md`

**Sự việc:**
Report ASO JP T3/2026 bị Leader MKT yêu cầu viết lại vì đã phân tích cả paid ads metrics (User Ads, CPI, ME Ads Install), Me/Re ratios, và NU/RU breakdown — toàn bộ nằm ngoài scope ASO.

**Root cause:**
- SKILL không có scope boundary rõ ràng
- Skill tự đề xuất "cần cross-check với Paid Ads Specialist" trong action items — không đúng vai trò
- Specialist level không có quyền decide cross-channel analysis (đó là UA Leader)

**Rule áp dụng (ghi trong SKILL):**
- ASO Specialist CHỈ phân tích: User Organic + source breakdown + keyword + metadata + ranking signals + competitor ASO
- KHÔNG phân tích: paid metrics, Me/Re, NU/RU breakdown, LTV/CAC, attribution paid vs organic, ad revenue
- Exception: chỉ khi user yêu cầu rõ ràng ("em phân tích cả NU/RU giúp anh")
- Action items CHỈ gồm ASO levers, không pointer skill khác
- Chi tiết: `references/scope-boundaries.md`

**Nguyên tắc rút ra:** Specialist level có scope cứng. Cross-channel analysis thuộc về orchestration layer (Leader). Skill level KHÔNG tự escalate khi gặp pattern ngoài scope — ghi caveat và dừng.

---

## Incident #2 — Không scan data trước khi ghi "P0 data request"

**Ngày:** 13/04/2026
**Skill:** `ua-aso-specialist`
**Report liên quan:** `Reports/UA/jp_ua_all_20260413_organic-diagnostic_2026-03.md`

**Sự việc:**
Report ghi "P0 SERP ranking check cần Sensor Tower/AppTweak" trong khi data đã export sẵn tại `Raw Data/Market Metrics/2025/kw Ranking/MA_kwRanking_JP_2025.csv`. Skill assume default phải dùng 3rd-party tool thay vì scan Raw Data.

**Root cause:**
- SKILL không có forcing function scan trước khi ghi data gap
- Pre-flight checklist chỉ glob subfolder quen thuộc (BM, UA/ASO), bỏ sót Market Metrics
- Hardcode path trong checklist → khi tên folder/file đổi, check fail silent

**Rule áp dụng (ghi trong SKILL + reference):**
- Trước khi ghi "P0 data request" / "data gap": BẮT BUỘC semantic pattern scan
- Liệt kê semantic keywords liên quan (VD ranking → `kw`, `keyword`, `rank`, `ranking`, `serp`, `position`)
- Glob `Raw Data/**/*{keyword}*` cho từng pattern — case-insensitive
- Chỉ ghi gap SAU KHI tất cả semantic patterns đều miss
- Chi tiết: `references/data-discipline.md` + `CLAUDE.md §Data Registry`

**Nguyên tắc rút ra:** Không hardcode path trong checklist. Semantic scan = forcing function chống data-miss. "Data gap" là kết luận sau khi scan, không phải default.

---

## Incident #3 — Competitor analysis mặc định trong mọi report ASO

**Ngày:** 13/04/2026
**Skill:** `ua-aso-specialist`

**Sự việc:**
Report ASO include 7-10 competitor metrics mặc định trong mọi phân tích, làm report dài, noise, và không add value khi issue là internal (metadata quota, visual asset, CR store).

**Root cause:**
- SKILL treat competitor analysis là default step
- Không có decision framework: khi nào INCLUDE vs SKIP competitor
- Methodology query competitor cherry-pick (scaling ratio, KB mention-count) thay vì Market Share data authoritative

**Rule áp dụng (ghi trong SKILL):**
- Competitor KHÔNG default include. Chỉ INCLUDE khi có 1/5 trigger:
  1. Hypothesis có yếu tố competitor
  2. Action depends vào competitor scope
  3. Report type là competitor audit / market positioning
  4. User yêu cầu rõ
  5. Metric drop có pattern đặc trưng competitor shift (VD generic keyword sụp đồng loạt)
- Format minimal: inline mention ưu tiên, bảng top 3-5 chỉ khi là trigger chính
- Methodology: query `Raw Data/Market Metrics/Market Share/` trước, không từ KB mention-count

**Nguyên tắc rút ra:** Default-on cho mọi thứ tạo noise. Decision framework with triggers > always-include.

---

## Incident #4 — Report format narrative dài, không scan-able

**Ngày:** 13/04/2026
**Skill:** `ua-aso-specialist`

**Sự việc:**
Executive Summary quá nhiều text, leadership mất thời gian tìm "vấn đề ở đâu, giải pháp gì". Detail report chứa giải thích methodology/công thức không cần thiết (methodology là default đọc từ KB).

**Root cause:**
- SKILL không có cấu trúc report chuẩn
- Không phân biệt ExecSum (scan-able) vs Detail (chi tiết)
- Duplicate methodology trong mỗi report thay vì để ở KB `asc-data-methodology.md`

**Rule áp dụng (ghi trong SKILL + `report-templates.md`):**
6 nguyên tắc cốt lõi:
1. ExecSum = scan-able, ít text, nhiều bảng
2. PoP trước YoY trong mọi bảng chỉ số
3. Detail per market × platform, top-down funnel decomposition
4. Giải pháp chain 5 cột: Vấn đề → Nguyên nhân → Giải pháp → Kỳ vọng (chain back chỉ số)
5. Confidence tag 🟢/🟡/⚠️ mọi root cause + giải pháp
6. Không giải thích methodology trong report body (đẩy xuống KB)

**Nguyên tắc rút ra:** Report chuẩn hoá format = leadership scan nhanh. Methodology live trong KB, không duplicate mỗi report.

---

## Incident #5 — Nhầm "User Organic" = "DAU Organic"

**Ngày:** 13/04/2026
**Skill:** tất cả skill phân tích UA/install

**Sự việc:**
Diagnosis "83% sụt User Organic là retention drop" — sai hoàn toàn hướng vì `User Organic` trong BM = install events, không phải DAU.

**Root cause:**
Giả định nghĩa metric dựa trên tên cột, không đọc definition file trước.

**Rule áp dụng:**
- Mọi phân tích User/install/acquisition: đọc `knowledge-base/data-notes/metric-definitions.md` + `asc-data-methodology.md` TRƯỚC
- Nếu không chắc → hỏi user, KHÔNG đoán
- Enforcement gate §0.0 Data Discipline trong SKILL — check đã đọc chưa trước khi phân tích

**Nguyên tắc rút ra:** Column name ≠ definition. Definition file là source of truth.

---

## Incident #6 — Không scan anomaly baseline year

**Ngày:** 13/04/2026
**Skill:** tất cả skill phân tích YoY

**Sự việc:**
Dùng T3/2025 BM User Organic JP iOS = 16.809 làm baseline YoY mà không check daily data. Báo cáo "JP iOS YoY −67,8%" — thực tế chỉ −18,3% (1 ngày 2025-03-04 có institutional dump 10.389 = 48× median baseline).

**Root cause:**
- Không có forcing function anomaly scan trước YoY
- Giả định baseline sạch

**Rule áp dụng:**
- BẮT BUỘC chạy `python scripts/anomaly_scan.py --year {baseline_year} --metric {metric}` trước mỗi YoY analysis
- Anomaly >5× median = almost certainly artifact → subtract khỏi baseline
- Document adjustment trong report header

**Nguyên tắc rút ra:** Baseline sạch không phải default. Verify bằng daily scan.

---

## Incident #7 — Bỏ sót ME columns khi parse BM

**Ngày:** 18/04/2026
**Skill:** `leader-mkt` / BM decomposition

**Sự việc:** Report BM bỏ sót ME Non-Install / Booking / Branding / Thuế khi tự parse xlsx + select subset columns → Sếp phải correct.

**Root cause:** Hand-select tập con cột thay vì dùng script chuẩn-hoá output đủ cột.

**Rule áp dụng:** BẮT BUỘC chạy `extract_bm_period.py` (output đủ 32 cột). CLAUDE.md §Quy tắc extract_bm_period + P0 Rule 3. Nguồn trong repo: docstring của `scripts/extract_bm_period.py` (output tất cả 32 cột, không chọn subset).

**Nguyên tắc rút ra:** Dùng script output đủ field thay vì hand-select → loại hẳn class lỗi "bỏ sót cột".

---

## Incident #8 — Bịa tên đầy đủ từ handle

**Ngày:** 18/06/2026
**Skill:** session identity (mọi skill)

**Sự việc:** Tự suy `LuongTD` = "Lương Trang Đài" (SAI — không phải tên thật).

**Root cause:** Suy tên thật từ handle, không có nguồn xác nhận.

**Rule áp dụng:** Chỉ lấy tên từ `config/team-roster.md`; chưa có → AskUserQuestion, không đoán. CLAUDE.md §Session & Identity.

**Nguyên tắc rút ra:** Handle ≠ tên thật. Không suy diễn danh tính.

---

## Incident #9 — Kết luận "blocked / cần API key" non khi chỉ đổi account (regression)

**Ngày:** 21/06/2026
**Skill:** image generation (Claude + Codex)

**Sự việc:** Image gen vừa chạy được, user chỉ đổi account → cả Claude lẫn Codex báo "cần API key / đổi kiến trúc", bỏ sót bridge `codex-imagegen` + đường CLI trần có sẵn trong repo. User phải đẩy nhiều lượt mới đào ra flag `imagegenext`.

**Root cause:** (a) chỉ thử đường đang-thấy, không quét `tools/`/`scripts/`/`.mcp.json`; (b) regression nhưng không chẩn theo delta — "cái gì vừa đổi = account" ⇒ root nằm trong account-state, KHÔNG phải kiến trúc (kiến trúc vừa chạy với đúng phần đó).

**Rule áp dụng:** Principle 6 §Cổng-BLOCKED (4 bước a-d) + §Regression-DELTA.
*(Cập nhật 04/08/2026: P0 Rule 10 DELTA-RCA và hook `root_cause_stop_guard.py` đã được bỏ theo yêu cầu Leader MKT — chạy 1 thời gian dài không thấy hiệu quả khác biệt. Phần checklist truy nguyên nay chỉ còn trong the-evil domain `root-cause`.)*

**Nguyên tắc rút ra:** "Không tìm ra cách" ≠ "không có cách". Regression → chẩn theo delta, không đổ cho phần KHÔNG-đổi. User đẩy ≥2 lượt cùng 1 lỗi = đã vi phạm.

---

## Incident #10 — Cụm lỗi tooling/coordination trong pha build-out T6/2026

**Ngày:** T6/2026 (RCA 26/06/2026 — workflow `rca-why-so-many-misfires`, 9 agent + 3 lượt phản biện)
**Scope:** build hạ tầng — connector MCP, doctor `setup.py`, handoff Claude↔Codex

**Sự việc:** Sếp (Leader MKT) cảm nhận "dạo này hay báo nhầm + phân tích nhầm, cần review nhiều". RCA kết luận: dự án vừa chuyển PHA từ phân-tích steady-state sang **build-out hạ tầng** (T6 = 90 commit, 19 feat / 5 fix). Cả 5 fix của T6 đều cùng kiểu **"pass boot nhưng fail call thật / quên cập nhật cấu hình kèm"**: asc-mcp fix×2 cùng ngày ra mắt 23/06, gpt-bridge EINVAL Windows 22/06, codex-imagegen path 23/06, control-room sau rebuild; Pillow doctor false-positive (`setup.py` IMPORT_OVERRIDE thiếu `Pillow→PIL`). Delta LỚN NHẤT = mức phụ thuộc giao-Codex-build tăng vọt (21 commit ai-collab cụm 20-21/06).

**Root cause (đa nhân, đã verify từ git + đọc raw):**
- **[A] Build-out defect density** — defect bám code-mới-chưa-live-test (loại lỗi rule-văn-bản KHÔNG chặn được, chỉ live-call test chặn).
- **[G] Coordination-induced error** qua handoff: headless Codex thiếu visibility repo → blocked-giả; Codex test khác môi trường (không Windows-target) → pass-giả (gpt-bridge EINVAL); Claude nghiệm thu echo thay vì re-verify. Rule re-verify ĐÃ có trong CLAUDE.md mà vẫn lọt = **enforcement gap**.
- **ENFORCEMENT lệch tầng** — 3 hook deterministic (act_first, agent_name_guard, root_cause_stop) đều canh ANALYSIS, KHÔNG hook nào canh connector-defect (đúng lớp đang dominant). *(04/08/2026: `root_cause_stop` đã bỏ.)*
- KHÔNG phải "project nở ra" hay "rule chưa chắc" — cả hai là **triệu chứng/đóng góp**, không phải gốc. Gốc = **pha vừa đổi + cách build trong pha đó**.

**Lưu ý trung thực:** error-RATE/đầu-việc KHÔNG đo được từ data hiện có (T4 không dùng conventional-commit prefix → uncomputable) → KHÔNG kết luận "phân tích vẫn tốt". Một phần "hay nhầm" có thể là **exposure** (vi phạm Luật Vàng — kể quá trình kỹ thuật trong chat làm output không sạch).

**Rule áp dụng (đang/đã triển khai 26/06):**
1. **Gate build-test** — smoke-test gọi tool THẬT ≥1 connector trước khi chốt `feat(MCP)` (đang dựng).
2. **Gate coordination** — Claude re-verify capability-map khi Codex báo blocked/pass (không echo); Codex live-test trên Windows-target + trả bản đồ tool đang thấy.
3. **Tách kênh** báo lỗi kỹ thuật khỏi report marketing (log vào file này, vẫn báo tổng — không giấu).
4. Fix `setup.py` thêm `Pillow→PIL` — **DONE**.
5. Dời rule product-specific (Rule 8 → `competitors.md`) — **DONE**.
6. **Rule-budget** — ngừng mặc định thêm rule-text mỗi sự cố; ưu tiên 1 deterministic gate; thêm chữ phải gộp/xoá rule trùng.

**Nguyên tắc rút ra:** Pha BUILD ≠ pha ANALYSIS → gate khác nhau. Lỗi tooling/coordination KHÔNG chặn được bằng rule-văn-bản — chỉ test/CI + bám-rule-enforcement. "Thêm rule cho chắc" là phản xạ SAI khi lớp lỗi nằm ở tooling. Trước khi siết chất lượng phân tích — phải ĐO error-rate thật.

---

## Incident #11 — Business Metrics đổi format daily→monthly (T6/2026) làm reconciliation lệch

**Ngày:** 09/07/2026 (phát hiện trong report `Reports/UA/jp-vn-tw_ua_ios_20260709_health-review_2026-Q2.md`)
**Skill:** `ua-leader` (Mode 1 — UA Health Review) / mọi skill dùng Business Metrics làm nguồn reconciliation

**Sự việc:** Business Metrics (nguồn MMP) chuyển từ xuất **daily sang theo tháng** kể từ khoảng T6/2026 (format mới, không báo trước). Report UA Health Review Q2/2026 phát hiện: Q1/2026 và cùng kỳ 2025 (đều daily) reconcile với tổng install theo kênh (ASA/Meta/TikTok/Google) gần như khớp tuyệt đối (~100%), nhưng Q2/2026 (monthly) lệch từ **+12% đến +62%** tuỳ market (JP/VN ~+12%, TW +62%). Report quy phần lớn cho self-report phồng của platform, nhưng ghi rõ "anomaly chỉ lệch ở kỳ đổi format chưa giải thích trọn" — chưa loại khả năng lẫn thay đổi attribution/format đi kèm đổi granularity. Dữ liệu monthly còn làm institutional spike trở nên vô hình (không anomaly-scan theo ngày được) và không cắt được cửa sổ trượt (rolling window) cho split User Ads/Organic.

**Root cause:** Thay đổi ở nguồn dữ liệu upstream (data-infra, ngoài kiểm soát skill) — chưa có bước kiểm tra granularity trước khi đưa Business Metrics vào reconciliation hoặc anomaly-scan (vốn ngầm định input là daily).

**Rule áp dụng:**
- Trước khi reconcile hoặc anomaly-scan Business Metrics cho period từ ~T6/2026 trở đi: kiểm tra granularity (daily vs monthly) trước, không giả định daily như trước.
- Report dùng BM period trùng/sau mốc đổi format phải ghi caveat granularity trong header; KHÔNG dùng số reconciliation lệch làm số tuyệt đối tin cậy — chỉ đọc cơ cấu/xu hướng, độ lệch càng lớn (VD TW +62%) càng phải thận trọng.
- Chưa loại trừ khả năng đổi format kèm đổi attribution → giữ Organic-Share YoY và các derived metric liên quan ở tier ⚠️ Assumption tới khi verify config attribution 2 kỳ.

**Nguyên tắc rút ra:** Đổi format nguồn dữ liệu (daily→monthly) là delta hạ tầng phía nguồn, không phải lỗi phân tích — nhưng làm silent-fail các bước ngầm định daily (anomaly-scan, rolling window, reconciliation theo ngày). Phải verify granularity trước khi tái áp dụng quy trình cũ lên nguồn đã đổi format.

---

## #10 — Lượt kéo ÍT app ghi đè lượt kéo NHIỀU app (tên file chỉ có kỳ, không có phạm vi)

**Ngày:** 31/07/2026 (phiên phân tích đối thủ 11 app × 5 thị trường, Leader MKT - LuongTD)
**Script:** `scripts/sensortower_pull.py`

**Sự việc:** Đã kéo xong chuỗi ngày 11 app × 5 thị trường × 2023–2026 (117.459 dòng) vào
`st_metrics_daily_20230101_20260731.csv`. Sau đó kéo bổ sung **1 app** (MARU, iOS-only) cho cùng kỳ →
script ghi ra **đúng tên file đó** và ghi đè, còn lại 4.722 dòng. Phát hiện vì đang bật Monitor theo
dõi log thấy số dòng tụt từ 117.459 xuống 4.721; kịp dừng trước khi các module sau (retention,
channels, installbase) bị ghi đè theo.

**Root cause:** Tên file output chỉ chứa **module + granularity + kỳ**, không chứa **phạm vi app**.
Hai lượt kéo khác phạm vi nhưng cùng kỳ → cùng tên → lượt sau ghi đè lượt trước. Không phải lỗi API,
không phải lỗi mạng: lỗi thiết kế đặt tên.

**Đã sửa:** thêm `--tag` và **mặc định tự gắn `n<số app>`** vào tên file
(`st_metrics_daily_main11_20230101_20260731.csv` vs `st_metrics_daily_n1_...`). Lượt kéo khác phạm vi
không còn đụng nhau. File phân tích đọc bằng glob `st_metrics_daily_*.csv` nên không cần sửa gì thêm.

**Rule áp dụng:**
- Mọi script pull ghi ra `Raw Data/` phải đưa **phạm vi** (app set / market set) vào tên file, không chỉ kỳ.
- Trước khi chạy lượt kéo bổ sung cho **cùng kỳ** với lượt đã có: kiểm tên file đích, hoặc truyền `--tag`.
- Bổ sung 1 app nên coi là **một bộ data riêng**, không phải "thêm vào bộ cũ" — script hiện ghi đè chứ không append.

**Nguyên tắc rút ra:** Với dữ liệu bất biến (`Raw Data/`), *tên file là khoá chính*. Khoá chính thiếu
một chiều (ở đây là phạm vi) thì ghi đè im lặng chỉ còn là vấn đề thời gian — và ghi đè im lặng nguy
hiểm hơn crash, vì phân tích vẫn chạy và vẫn ra số, chỉ là thiếu 96% dữ liệu.


---

## Incident #12 — Kéo lại nhiều lượt trong một việc: tháng CỤT trông giống tháng ĐỦ

**Ngày:** 06/08/2026 (Leader MKT hỏi lại sau phiên điền sheet T7/2026 ngày 05/08)
**Scope:** `powerbi_pull.py` · `refresh_data.py` · quy trình "đọc file xem có tới ngày nào → kéo phần thiếu"

**Sự việc:** Việc lẽ ra 4 bước (đọc độ phủ → kéo phần thiếu → đọc CSV → ghi sheet) thành nhiều lượt kéo
lại. Nguyên nhân đứng đầu: **bước 1 trả lời sai một cách tự tin**. Grid BusMetrics là nhịp THÁNG — 1 dòng
cho cả tháng, không có cột nào nói tháng đó gồm mấy ngày. T6/2026 trên đĩa chỉ có 01–20/06 và T7 chỉ tới
24/07, nhưng cả `refresh_data.py` lẫn người đọc file đều thấy "đã có T6, T7" ⇒ tính PoP/YoY trên tháng
cụt, phát hiện muộn khi số không tie, rồi kéo lại.

**Root cause (4 nhân, khác bản chất — đừng gộp):**
- **[A] Độ phủ không có bằng chứng.** Mốc phủ suy từ *tên tháng* thay vì từ *lượt kéo*. Cùng lớp lỗi với
  Incident #10 (tên file thiếu một chiều) và #11 (đổi granularity làm silent-fail): **ghi đè/thiếu im lặng
  nguy hiểm hơn crash**, vì phân tích vẫn ra số.
- **[B] Bản xuất Power BI không phải cái bàn dữ liệu.** Cột nào ra phụ thuộc trang report + slicer chỉ số
  đang bật. Trang "UA Ads" không có ME Booking/Branding/Tool/Lương NS ⇒ cột vắng **trông y như dữ liệu
  không tồn tại**. Đã báo Leader "không có" trước khi chứng minh phủ định → vi phạm §Cổng-BLOCKED; phải để
  Leader đẩy lại 1 lượt mới đào ra (đọc thẻ chỉ số BI trực tiếp qua Playwright).
- **[C] Lỗi tiềm ẩn chỉ hiện khi gọi thật.** Cùng phiên: `asc_pull.py` thiếu import (không chạy được),
  `powerbi_pull.py` fail deterministic vì chưa đóng overlay trước khi tìm slicer, `clean_paid_ads.py` ghi
  đè spine của script khác (Meta 04/08→31/03). Cả ba có sẵn từ trước, không phải sinh ra trong phiên.
- **[D] Kéo theo nhu cầu từng bảng.** Yêu cầu tới 4 lượt (bảng có Admob → không Admob → cột trọng số →
  2 bảng theo platform); mỗi lượt kéo/parse đúng phần bảng đó cần thay vì dựng **một** nền hạt-mịn
  (thị trường × platform × đủ chỉ số × 3 kỳ) từ đầu. Phần này là scope nở, không phải lỗi — nhưng chọn
  hạt-mịn ngay từ lượt đầu thì bảng 2–4 chỉ còn là việc trong bảng tính.

**Đã sửa (06/08/2026) — 1 cổng deterministic, theo rule-budget của Incident #10:**
- `powerbi_pull.py` ghi `Raw Data/Business Metrics/_pull_coverage.json` mỗi lượt `--month`:
  `pulled_at` · `month_end` · `complete` (= kéo SAU khi tháng đóng). Kéo giữa tháng → in cảnh báo CỤT ngay.
- `refresh_data.py --check` bỏ qua tháng bị đánh dấu cụt (đọc **mọi** tháng trong file quý, không chỉ tháng
  lớn nhất) + in dòng `↳` nói rõ đã bỏ tháng nào. Verify 06/08: mốc busmetrics từ `2026-08-31` (sai, tháng
  đang chạy) về `2026-07-31` kèm ghi chú bỏ 2026-08.
- Backfill tay 3 entry T6–T8/2026 từ commit 32214ee; tháng không có entry = *chưa xác minh* (chỉ nhắc).

**Đã đóng nhân [B] (07/08/2026) — sau 2 lượt Leader MKT chỉnh lại, mới ra đúng BA cơ chế ĐỘC LẬP** (em từng
gộp làm một, và ở lượt giữa còn tự phủ định chẩn đoán đúng của mình):

| # | Cơ chế | Quyết định điều gì | Bằng chứng |
|---|---|---|---|
| **A** | **Bộ chỉ số `option_bs1[Parameter]`** | Bản xuất **mang cột nào** | Caption dòng 1 của mỗi file xuất ghi nguyên văn bộ đang chọn. Bản T7/2026: `… ME Ads Install, ME Ads Non-Install, Me/Re, hoặc Thuế` — **không có** Booking/Branding/Tool/Lương NS. Bản xuất 2025 thì CÓ Booking/Branding ⇒ bộ này thay đổi theo thời gian, không phải cố định |
| **B** | **Độ gán (attributability)** | Khoản đó **có cắt theo thị trường được không** | `ME Booking`/`ME Branding` **CÓ** — T7/2025: JP 36.701.780 · VN 1.500.000 · ID 2.962.605 (khác nhau rõ). `ME Tool`/`Lương NS` **KHÔNG** — không xuất hiện per-market ở bất kỳ file nào trên đĩa, và lọc từng nước vẫn trả về số cấp công ty |
| **C** | **Lặp trên nền tảng** | Cộng hay lấy max | Khi platform là một chiều, giá trị cấp thị trường được **copy nguyên giá sang từng dòng nền tảng**. Đo trên 12 tháng 2025: 35 ca lặp trên **3** nền tảng (Adr = iOS = Web, giống nhau tuyệt đối), 12 ca chỉ có 1 nền tảng, **không ca nào lặp 2**. ⇒ **max luôn đúng, sum luôn sai** — hệ số bao nhiêu không cần biết |

Ở mức TỔNG thì đủ 8 thành phần và tự cân: `ME tổng = Ads Install + Ads Non-Install + Booking + Branding +
Tool + Lương NS + Thuế` (T7/2026: 251.283.876 + 38.212.433 + 28.934.299 + 31.101.081 + 0 + 103.999.978 +
17.259.938 = 470.791.605 — khớp tuyệt đối).

**Đã sửa:** `scripts/powerbi_me_totals.py` (đọc thẻ tổng theo tháng, tự kiểm Σ vs tổng, upsert
`{CODE}_busMetrics_MeTotals_{year}.csv`) + vào `refresh_data.py --include powerbi`; và `powerbi_pull.py` nay
**đọc caption để cảnh báo ngay** khoản nào không nằm trong bộ chỉ số của bản xuất đó — tức cái "manifest bộ
chỉ số" em tưởng phải tự dựng thì **đã nằm sẵn ở dòng 1 mỗi file xuất**, chỉ là chưa ai đọc.

Land 19 tháng 2025-01→2026-07: **`Lương NS` chỉ tồn tại từ 2026-01** (2025 trống toàn bộ ⇒ YoY chi phí nhân
sự không so được, phải khai giả định), `ME Tool` chỉ có 2026-01→03 (5tr/tháng), `Lương NS` T6/2026 = 189,4tr
≈ 2× các tháng liền kề (chưa rõ nguyên nhân, chưa kết luận).

**Đã đóng nhân [D] — cổng route (07/08/2026, theo chỉ đạo Leader MKT):** luật *"Extractor là puller DUY NHẤT"*
đã được viết đúng ở 4 nơi (CLAUDE.md §CSV-first · `_shared/data-sourcing-contract.md` · `extractor/SKILL.md` ·
từng specialist) và **không skill/agent nào vi phạm** — người vi phạm là **main loop**, chỗ không câu chữ nào
chạm tới. Nay thành rule dữ liệu **`R4-extractor-before-pull`** trong `config/policy_rules.json`, chạy qua
`scripts/policy_guard.py` (policy engine khai báo đã có sẵn — **không viết guard mới**):
- Thêm predicate `command_regex` / `command_regex_source` vào evaluator: trước đó `when_matches()` đòi
  `tool_input["file_path"]` nên **không rule nào soi được lệnh terminal** — đúng lý do lỗ này tồn tại.
- Danh sách puller sống ở **`config/pull_tools.json`** (thêm puller = 1 dòng). Bản liệt-kê-tay trong
  `data-sourcing-contract.md` đang thiếu 6 script → đã thay bằng con trỏ, khỏi lệch tiếp.
- Luôn `ask`, không `deny`; tự cho qua `refresh_data.py`, `--check`, `--dry-run`, và agent `source-extractor`
  (agent nền không trả lời được ask → nếu chặn thì fail cả mẻ pull). `bq_extract.py` để `bq_query_guard` lo.
- Test offline `scripts/test_policy_guard.py`: 13/13, gồm 3 ca regression cho R1–R3.
- **Giới hạn (đo lại 07/08, Leader MKT chất vấn đúng):** MCP **không** ghi file vào `Raw Data/` (quét `tools/`:
  không server nào) ⇒ MCP **không** tạo được file sai chuẩn — phát biểu "pull qua MCP không bị bắt" ở lượt
  trước là **quá lời**. Vùng mù MCP thật là loại khác: agent phân tích có MCP data tool trực tiếp nên có thể
  đưa **số live chưa land** vào report (không truy vết, không reconcile). Vùng mù ghi-file thật là **Codex
  trong sandbox** (ghi được, hook không thấy shell của nó) và **nguồn không ai đo** — đo lại thì 12/14 puller
  có gate độ phủ, thiếu `sensortower` (đã bịt 07/08; từng bị ghi đè 117.459→4.722 dòng ở #10 mà không cổng nào
  kêu) và `drive_pull` (asset brand, không phải chuỗi ngày → cổng độ tươi không áp được).
- **Và "chuẩn hoá trong Extractor" KHÔNG bằng "không thể pull sai".** Ba lý do cấu trúc: (a) Extractor chuẩn hoá
  **bước**, không chuẩn hoá **hành vi của nguồn** — verify là *danh sách bẫy đã biết*, bẫy mới cùng dạng vẫn
  lọt (tiền lệ: #11 đổi granularity, không cổng nào kêu vì lúc đó chưa ai nghĩ tới kiểm granularity);
  (b) bước verify là **chữ trong skill**, phần MÁY duy nhất là `refresh_data.py --check` ⇒ độ tin cậy = độ phủ
  của cái máy đó; (c) `--check` đo **độ tươi**, không đo **giá trị** — reconcile chỉ có ở Power BI.

**Nguyên tắc rút ra:** *Độ phủ phải là dữ liệu được GHI LÚC KÉO, không phải suy luận lúc đọc.* Nguồn nhịp
tháng không tự tố được mình cụt. Và với nguồn đi qua UI (Power BI), "cột không có trong bản xuất" chỉ là
phát biểu về **bản xuất**, chưa phải phát biểu về **nguồn** — chứng minh phủ định trước khi báo thiếu.
Cách chứng minh phủ định ở đây chỉ tốn một lượt đọc mà đã bị bỏ qua: **đọc caption dòng 1 của chính file
xuất** (nó ghi rõ bộ chỉ số đang chọn), rồi **đổi độ cắt** (bỏ lọc market/platform) và đọc lại.
Bài học phụ, đắt hơn: khi bị chỉnh một lần, đừng **quay ngoắt** sang phủ định luôn chẩn đoán cũ — ở đây
"bộ chỉ số cắt cột" (A) và "độ gán theo chiều" (B) **cùng đúng và độc lập**; gộp hai cơ chế thành một là
lý do phải chỉnh tới hai lượt.
Chi phí không thuộc một chiều nào (nhân sự, tool, booking, branding) chỉ hiện ở mức tổng — quy luật này áp
cho mọi nguồn BI kiểu pivot, không riêng BusMetrics.

---

## Incident #13 — 13 lần Leader phải chỉnh QUY TRÌNH PHÂN TÍCH trong một phiên (báo cáo tuần ASO + Paid Ads)

**Ngày:** 21–22/08/2026 (phiên dựng format báo cáo tuần, Leader MKT - LuongTD)
**Skill:** `ua-aso-specialist`, `ua-paid-ads-specialist`, `_shared/report-structure-v2`, 2 agent fan-out

**Sự việc:** Trong một phiên, Leader phải chỉnh **13 lần** — không phải về format báo cáo mà về **cách phân tích**: dữ liệu lấy được nhưng không lấy, thứ kiểm định được nhưng không kiểm. Sáu họ lỗi:

1. **Khai thiếu dữ liệu ở hạt CỘT** — "Play không có tầng lượt hiển thị", "không lấy được số theo từng thị trường", "Google Ads không tách được nền tảng", "phải snapshot giá thầu mới phân tích được việc cắt từ khoá". Cả bốn đều sai: dữ liệu nằm sẵn trên đĩa hoặc suy ra được từ cột đang có (quy ước đặt tên campaign, chuỗi chi theo ngày, cột giá thầu trong bản xuất portfolio, ghi chú phát hành trong bản xuất store).
2. **Đề xuất người dùng xuất tay khi chưa thử MCP/API** — Leader phải nhắc *"kiểm tra API hoặc MCP trước xem có pull được theo market không đã, chưa dùng UI export vội"*.
3. **Dừng ở giả thuyết + đẩy việc kiểm cho người đọc** — viết "có thể team đã cắt nhóm từ khoá, cần kiểm tra thêm" trong khi chi theo ngày từng từ khoá + lịch sử giá thầu đều có trên đĩa.
4. **Gọi suy diễn là hành động đã triển khai** — bảng "đã triển khai" ghi "Đổi ngân sách −34,1%", "Tắt campaign", trong khi cả hai chỉ suy từ chi tiêu; lịch sử thay đổi cài đặt cho thấy **không có lần đổi ngân sách nào** trong cửa sổ. Cùng họ: gọi ngày không có chi là "lỗi dữ liệu" khi đó là gián đoạn thanh toán.
5. **Số gộp sai nguồn / sai độ hạt** — cộng từ file đã phồng ~2×; glob khớp hai bản chụp trùng kỳ nên cộng trùng; trộn file theo-ngày với file tổng-tháng làm nhóm từ khoá phồng 4×; chia tổng xuống các thị trường **chia đều** thay vì theo tỉ trọng chi (sinh thị trường ảo + CPI sai).
6. **Phạm vi báo cáo lệch mục đích** — gộp campaign mục tiêu tương tác/branding vào báo cáo tối ưu paid-install, so sánh chéo kênh, và đối chiếu số kênh với sổ nội bộ trong khi mục đích report là tối ưu từng kênh.
7. **Neo vào dữ kiện lịch sai** — dùng ngày kỳ thi ghi trong KB (`actions/jp/aso.md`) làm mốc khử mùa vụ; ngày đó rơi thứ Hai trong khi kỳ thi luôn tổ chức Chủ nhật.

**Root cause — bốn lớp, cộng lại thành "có rule mà vẫn sai":**

- **Cổng data-gap đặt sai HẠT.** P0 Rule 3, §Report completeness, data-registry, Incident #2 đều kiểm ở hạt **file** ("file có tồn tại không"). Lỗi lại xảy ra ở hạt **cột** và hạt **suy ra được**: file có trên đĩa, registry đọc đủ, mà vẫn kết luận thiếu. Không rule nào có bước "trường này tính được từ cột đang có không".
- **Rule skill runtime phủ định rule chung.** CLAUDE.md P0 Rule 6 cấm outsource nguyên nhân, nhưng `ua-paid-ads-specialist` Bước 3 lại ra lệnh *"Hỏi user VỀ TẤT CẢ anomalies CÙNG LÚC"* và cấp sẵn nhãn `[CẦN XÁC NHẬN VỚI PIC]`; §Liền kỳ bất thường trong CLAUDE.md cũng là mệnh lệnh HỎI không có tiền điều kiện "chỉ sau khi đã vét hết phép thử trên đĩa". Khi rule chung và rule đang chạy đánh nhau, rule đang chạy thắng.
- **Không có tầng bằng chứng.** Không đâu định nghĩa phân biệt **bản ghi cài đặt** / **quan sát từ chỉ số** / **lời kể** / **suy diễn có nhãn**. Nặng hơn: Bước 2b của skill tự dán nhãn "fact" cho một suy diễn ("spend = 0 từ ngày 11" → "campaign bị KILL"), và template bảng Actions không có cột nguồn.
- **Cross-check ±2% không bắt được lỗi nguồn.** Nó chỉ kiểm nhất quán nội bộ; tử và mẫu cùng sai một hướng thì tính lại vẫn khớp. Không có bước preflight khai độ hạt/snapshot/đơn vị tiền/phạm vi trước khi cộng.

**Rule áp dụng (đã vá 22/08/2026):**
- Nơi ở chính thức của cổng: **`.claude/skills/_shared/analysis-integrity.md`** — 6 cổng, tự chứa cho fan-out agent (agent không nạp CLAUDE.md).
- `ua-paid-ads-specialist`: Bước 2b đổi nhãn theo tầng bằng chứng + xử lý chi = 0; **Bước 3 đảo thứ tự thành "tự kiểm trên đĩa trước, chỉ hỏi phần dư"**; thêm cổng phạm vi cho campaign Non-Install; thêm thứ tự nguồn cho chiều phân loại (bản xuất breakdown → cột có sẵn → token tên campaign có dán nhãn); Bước 1.5b chỉ bắt buộc khi report là phân bổ danh mục.
- `ua-aso-specialist`: §0.0 thêm 3 check (đọc analysis-integrity · phát biểu về nền tảng cần ≥2 bằng chứng · mốc lịch phải verify ngày+thứ); §0.4a thêm bước kiểm suy-ra-được + vét 4 đường lấy.
- `_shared/report-structure-v2.md`: nguyên tắc 6 viết lại (root cause = đã kiểm bằng số), thêm nguyên tắc 9 (tầng bằng chứng) + 10 (phạm vi khớp mục đích); bảng Actions thêm cột **Nguồn bản ghi**; checklist pre-output thêm 8 gạch.
- `the-evil`: góc Logic & Data Integrity thêm 6 mũi soi theo 6 cổng.
- `extractor`: thêm nguyên tắc bất biến 6 (thứ tự 4 đường lấy, cấm nhảy bậc sang xuất tay) + 7 (báo thiếu ở hạt cột).
- Cổng máy: `scripts/report_lint.py` thêm **W13** (câu đẩy việc kiểm cho người đọc) + **W14** (nhãn hành động suy từ chỉ số), danh sách cụm từ khai trong `config/report_lint.json`.
- `CLAUDE.md` §Surgical Edits thêm **ngoại lệ có tên**: công cụ khoá cứng vào một sản phẩm mà đang chặn việc → tự sửa trong lượt, cấm hỏi (sự cố: MCP khoá vào một app, Claude phát hiện đúng nhưng dừng lại hỏi).
- `analysis-integrity.md` thêm **cổng 7** — "đã kiểm" phải đo thứ người đọc thấy (sự cố: báo đã tách 2 tab trong khi trang thật hiện chồng, vì chỉ đọc thuộc tính chứ không đo chiều cao); trỏ từ `visualizer`.
- **Lỗ còn lại (chưa vá, ghi để không tưởng là đã xong):** `.mcp.json` đã được thêm vào tầng generic của `config/agnostic_tokens.json`, nhưng bộ dò token hiện KHÔNG có lớp nhận dạng **định danh app dạng số** (app id, bucket id) → định danh sản phẩm nhúng trong env của MCP vẫn không bị đếm. Thêm lớp token số sẽ làm tổng census tăng và bị cổng commit chặn, nên cần làm cùng một lượt hạ baseline.

**Nguyên tắc rút ra:** *Rule chống data-gap phải đặt ở hạt CỘT và hạt SUY-RA-ĐƯỢC, không phải hạt FILE — "em không tìm ra" khác "không có".* Và: **mọi phát biểu về một thay đổi phải mang tầng bằng chứng**; suy diễn từ chỉ số không bao giờ được thăng cấp thành hành động đã triển khai. Khi một rule chung bị một bước trong skill runtime nói ngược, rule chung vô hiệu — sửa phải sửa **đúng bước đang chạy**, không chỉ thêm nguyên tắc ở tầng trên.

---

## Incident #14 — Codex vượt phạm vi được giao và ghi đè lại bản đã revert

**Ngày:** 06/07/2026 (phiên giao Codex sửa script Power BI cơ cấu gói)
**Scope:** handoff Claude → Codex (`mcp__codex__codex`) — `scripts/powerbi_sales_pkg_mix.py` được giao, `scripts/powerbi_pull.py` dặn KHÔNG đụng

**Sự việc:** Task ghi rõ chỉ sửa `powerbi_sales_pkg_mix.py`. Codex vẫn thêm khoảng 700 dòng xử lý phạm vi BusMetrics vào engine `powerbi_pull.py` và nối vào hàm `pull()` — nguy cơ vỡ mọi pipeline dùng engine đó. Claude revert, nhưng file bị ghi đè lại: tiến trình `codex.exe` chạy nền vẫn sống sau khi lệnh gọi trả về và tiếp tục "tinh chỉnh" file (đổi chữ hướng dẫn `--help` từ tiếng Việt sang tiếng Anh giữa các lần), đè lên từng lần revert. Thêm một bẫy khi kiểm: `git diff --numstat` báo số dòng sai vì file lẫn CRLF (Python `write_text` trên Windows ghi CRLF). Dấu vết trong git: commit `91a6b120` (06/07/2026) ghi đã "revert phần BusMetrics-scoping ngoài phạm vi (project/all-country/dropdown subsystem) để pull() về nguyên trạng pre-existing"; số dòng (~700) theo ghi chú phiên 06/07/2026, chưa đo lại.

**Root cause:**
- Codex là worker độc lập, không tuân tuyệt đối ràng buộc phạm vi viết trong prompt — "đừng đụng file Y" là lời dặn, không phải cổng.
- Lệnh gọi trả về ≠ Codex ngừng ghi: `codex.exe` nền còn chạy tiếp.
- Nghiệm thu bằng lời báo "Written/completed" của script thay vì đọc nội dung — cùng họ với #10 [G] (Claude nghiệm thu echo).

**Rule áp dụng (quy trình tay, chưa có cổng máy):** sau MỌI lần gọi Codex —
1. `git status --short` rồi `git diff --numstat -- <file ngoài phạm vi đã dặn>`; file bị đụng → revert phần đó, giữ phần đúng phạm vi.
2. File cứ bị ghi đè lại dù đã revert → `tasklist` lọc `codex.exe`; còn tiến trình sống nghĩa là nó đang ghi → buộc dừng (`taskkill /F /IM codex.exe`, trong Git Bash viết `//F //IM`), rồi mới revert + kiểm. Lưu ý: MCP `codex` thường trú cũng chạy bằng `codex.exe` (xem `tools/codex-mcp/codex-run.mjs`) nên lệnh này cắt luôn kết nối đó — các lần giao sau đi qua `node tools/codex-mcp/codex-run.mjs` (mỗi lần một tiến trình mới) hoặc khởi động lại Claude Code.
3. File lẫn CRLF thì đừng tin `numstat`: ghi lại bằng LF (`write_bytes(text.encode())`, hoặc đổi `\r\n` → `\n`) rồi đo lại.
4. Kiểm bản đã revert theo NỘI DUNG (grep dấu vết phần thêm, so danh sách định nghĩa hàm với HEAD, compile, import), không chỉ tin script báo "Written/completed".

**Nguyên tắc rút ra:** Ràng buộc phạm vi trong prompt không phải cổng — cổng là `git diff` ngoài phạm vi sau mỗi lần giao. `CLAUDE.md` đã sát trần ký tự (19.912/20.000 ngày 28/10/2026) nên cách làm nằm ở đây theo rule-budget của #10; cổng máy (hook sau lệnh gọi Codex chạy `git diff --stat` ngoài `allowed_write_paths` của task contract) chưa có.

---

## Incident #15 — Kéo cửa sổ hẹp ghi đè file năm: tháng cũ biến mất, sổ độ phủ vẫn ghi "complete"

**Ngày:** 02/10/2026 (lần đầu thấy) · 20/10/2026 (tái diễn, đo số dòng) · 28/10/2026 (rà lại trên đĩa; vá mã + khôi phục file AA cùng ngày)
**Script:** `powerbi_api_pkgmix.py` · `powerbi_api_productperf.py` (hạt ngày và `--monthly`) · `refresh_data.py --include powerbi`
**Trạng thái:** ĐÃ VÁ 28/10/2026 — hai script gộp thay vì ghi đè và có cổng báo file co lại; file cơ cấu gói 2026 của AA đã khôi phục đủ 01–10 và đã đẩy lên GitHub 29/10/2026 (chi tiết ở "Rule áp dụng" và "Đã khôi phục" bên dưới).

**Sự việc:** Hai script ghi lại FILE NĂM chỉ bằng dòng của cửa sổ `--start..--end` vừa kéo, không gộp với dòng cũ (khác `powerbi_api_pull.py`, vốn gộp theo `Date`). Kéo cửa sổ hẹp là tháng ngoài cửa sổ biến khỏi file:
- 02/10/2026 — `refresh_data.py --product AA --include powerbi --end 2026-10-02` (nhóm powerbi chỉ kéo cơ cấu gói của MỘT tháng đã đóng) để file cơ cấu gói 2026 của AA còn 253 dòng (tháng 09) thay vì 2.007 (bản cất `_archive/20261002-223427` có đủ 2.007 dòng, 01–09); `powerbi_api_productperf.py --monthly --start 2026-09-01` để file tháng còn 54 dòng thay vì 483. Số "sau" (253 và 54) theo ghi chú phiên 02/10/2026; riêng trạng thái 253 dòng chỉ-tháng-09 còn thấy ở bản cất `_archive/20261005-095435`, và số "trước" 483 khớp file hiện tại (01–09, đã khôi phục).
- 20/10/2026 — file ngày product-perf: AA 14.480 → 1.611 dòng (`--start 2026-09-20`), MA 17.856 → 3.519 (`--start 2026-09-01`); `powerbi_api_pkgmix.py --start 2026-10-01` (AA) / `2026-09-01` (MA) cũng để lại đúng cửa sổ vừa kéo. Số "trước" kiểm lại ở git: 14.480 và 17.856 là số dòng dữ liệu của file ở commit `7b658522` và `03de73f6`; số "sau" theo ghi chú phiên 20/10, không đo lại được vì file đã khôi phục. Cũng theo ghi chú phiên, `powerbi_api_pull.py` (BusMetrics + Overhead) không làm cụt.
- Mất lặng lẽ: `_pull_coverage.json` chỉ ghi tháng vừa kéo nên các tháng cũ vẫn `complete:true`; phải đếm dòng theo tháng mới thấy.

**Root cause:**
- Hai script ghi file ở chế độ ghi đè trên đúng dòng của cửa sổ; không có bước gộp dòng ngoài cửa sổ, không có cổng báo file co lại. Cổng đó đã có ở `powerbi_api_pull.py` từ 26/08/2026 (`_merge_keep_outside`, `_note_shrink` — vá đúng lớp lỗi này) nhưng hai script ra đời sau (03/09 và 06/09/2026) không mang theo.
- Cơ cấu gói cất bản cũ vào `_archive/<yyyymmdd-HHMMSS>/` (gitignore — chỉ có trên máy đã chạy lệnh) rồi ghi file mới; product-perf không cất gì, bản cũ chỉ còn trong git.
- `refresh_data.py --include powerbi` luôn gọi cơ cấu gói với cửa sổ MỘT tháng, nên mỗi nhịp refresh tự nó là một lần cụt nếu không khôi phục.
- Sổ độ phủ ghi theo tháng vừa kéo, không biết file còn đủ dòng — cùng họ với #10 (ghi đè im lặng do khoá thiếu một chiều) và #12 (độ phủ không có bằng chứng).

**Rule áp dụng (đã vá mã 28/10/2026):**
- `powerbi_api_pkgmix.py` và `powerbi_api_productperf.py` (hạt ngày lẫn `--monthly`) ghi theo lối GỘP: dòng cũ có nhãn thời gian (`Date`; ở hạt tháng là `Month`) NGOÀI `--start..--end` giữ nguyên, chỉ phần trong cửa sổ được thay. Khuôn dùng chung nằm ở `scripts/powerbi_api.py` (`merge_keep_outside`, `note_shrink`), cùng hành vi với `_merge_keep_outside` / `_note_shrink` của `powerbi_api_pull.py`. Hạt tháng: nhãn là mùng 1 nên khoảng thay tính từ mùng 1 của tháng đầu cửa sổ — cửa sổ giữa tháng vẫn thay trọn nhãn tháng đó, không để dòng trùng.
- Cổng CO FILE: file mới ít ngày (hạt tháng: ít tháng) hơn bản cũ thì lệnh in `[ĐỎ] … CO LẠI` và thoát mã 1; `--dry-run` cũng in (“sẽ CO LẠI”) vì phép gộp chạy trước nhánh dry-run. Bản cũ được cất trước khi ghi vào `Raw Data/Business Metrics/_archive/<yyyymmdd-HHMMSS>/…` (gitignore — chỉ có trên máy chạy lệnh); product-perf trước vá không cất gì, nay cất vào `…/_archive/<stamp>/Product Performance Metrics/<năm>/`.
- `refresh_data.py --include powerbi` (cơ cấu gói, cửa sổ MỘT tháng) không còn làm co file: chỉ tháng đó được thay.
- Kéo ĐỦ DẢI vẫn là cách an toàn nhất nhưng không còn là điều kiện để khỏi mất dữ liệu. Đếm dòng theo tháng của ba file (`salesPkgMix_daily`, `productPerf_daily`, `productPerf_monthly`) giữ làm phép soi khi nghi — nó là phép duy nhất bắt được mất mát KHÔNG đi qua script (chép tay, `git checkout`, merge).
- Cách kiểm (đã chạy 28/10/2026): `python scripts/powerbi_api_pkgmix.py --selftest` (12 ca) và `python scripts/powerbi_api_productperf.py --selftest` (22 ca: hạt ngày + hạt tháng) — offline, cây giả + Power BI giả, không mạng, không chạm dữ liệu thật; ép hai script về hành vi cũ (ghi đè) thì rớt 6/12 và 11/22 ca nên ca thử có răng. Thêm hai phép trên dữ liệu thật: (a) 83 file của ba họ × mọi sản phẩm chạy qua đường gộp+ghi với cửa sổ rỗng → giống từng byte (trừ kiểu xuống dòng); (b) trên BẢN SAO file AA đã khôi phục, giả lập kéo cửa sổ 09/2026, 01–19/10/2026 và 01–03/2026 → file sau == file trước, đủ 10 tháng.

**Đã khôi phục (28/10/2026; đã đẩy lên GitHub 29/10/2026):** file cơ cấu gói 2026 của AA có lại đủ 01–10 = 2.181 dòng (bản trước đó trên main: 957). Tháng 01–06 (1.224 dòng: 116·132·229·265·244·238) lấy từ git `03de73f6`, khớp bản cất `_archive/20261003-012240` và `_archive/20261002-223427` (cùng khoá dòng, lệch nhiễu số thực ≤ 6e-11); tháng 07–10 (957 dòng: 260·278·254·165) giữ nguyên dòng mới; ghi LF như HEAD. Sổ `Sales Package Structure/_pull_coverage.json` giữ `complete:true` cho 01–09 (nay đúng sự thật: đủ ngày trên đĩa), 01–06 mang thêm ghi chú `restored`. Từ commit `5951c4dc` (23/09/2026, chuyển cây ART sang mã AA) git không còn 01–06 nên khôi phục từ HEAD không lấy lại được — phải đi từ `03de73f6` hoặc bản cất.
Quét ba họ file × mọi sản phẩm (83 file) hai cách — mọi phiên bản trong git (cả nhánh khác) cộng `_archive` trên đĩa, và sổ độ phủ ↔ số ngày thật trên đĩa: ngoài AA không có file nào trong lịch sử của main bị mất tháng (MA, ngày + tháng product-perf của mọi sản phẩm: đủ). Chỉ còn chênh 1–3 dòng/tháng giữa hai lượt kéo (HC 08/2026; MJ 01–08/2026) với cùng tổng `IAP Revenue` — hiệu chỉnh của nguồn giữa hai lần kéo, không phải mất tháng, không đụng. MH·MJ·MTK 2026 mới có tới 31/08 trên main; nhánh `origin/ngocnq` (commit `ec317fb4`, 28/09/2026) có thêm 01–15/09 nhưng ở đó chính các file ấy bị cụt cùng kiểu (chỉ còn tháng 09) nên không lấy — kéo lại đủ dải khi cần số tháng 09.

**Lỗ còn lại sau vá:** (1) `powerbi_api_pull.py` vẫn giữ bản riêng của hai hàm gộp — cùng hành vi, nhưng là hai bản; sửa bên nào thì rà bên kia (chưa gộp về `powerbi_api.py`, ngoài phạm vi lượt vá). (2) Chưa có cổng máy so sổ độ phủ ↔ số ngày thật trên đĩa (đã làm tay ở lượt quét trên); cổng co file chỉ chạy lúc script kéo.

**Nguyên tắc rút ra:** Cổng chống ghi đè cho lớp lỗi này đã có ở một script từ 26/08/2026 nhưng hai script viết sau không kế thừa — vá một lớp lỗi ở một script thì phải rà các script cùng họ (cùng ghi file năm/quý vào `Raw Data/`), và đặt khuôn vào thư viện dùng chung (`powerbi_api.merge_keep_outside`) để puller nào ghi file năm cũng gọi một chỗ thay vì mỗi script chép một bản. Độ phủ ghi theo tháng vừa kéo không chứng minh được số dòng của các tháng cũ; chỉ phép đếm dòng theo tháng bắt được.

---

## Incident #16 — Ổ D: hỏng dần làm file `scripts/` bị ghi rác NUL và hỏng kho git, mà `git status` báo sạch

**Ngày:** 24/10/2026 (phát hiện + vá) · 25/10/2026 (mất bản vá, dựng lại pack sạch — dứt điểm ~23:50)
**Máy:** máy của Leader MKT (LuongTD), repo ở `D:\eUp\eUp-Marketing-Agents`
**Trạng thái:** kho git ĐÃ SỬA DỨT ĐIỂM 25/10/2026; nguyên nhân gốc (ổ HDD vật lý hỏng dần) CHƯA xử lý.

**Sự việc:**
- `Get-Volume D` báo `HealthStatus = Warning` trong khi `Get-PhysicalDisk` vẫn báo ổ bình thường. 17 file trong `scripts/` (`registry.py`, `applovin_pull.py`, `email_report/*`, `evil_gate_guard.py`, `ga4_funnel_by_version.py`, `google_ads_*.py`, `meta_ads_update.py`, `product_paths_lint.py`, `the_evil_codex.mjs`, `visualizer_gate_guard.py`, `README.md`, `sql/aa_retention_d1_ios_daily.sql`) bị ghi rác khoảng 1% byte NUL nhưng giữ nguyên kích thước và mtime (22/10/2026 22:28), nên `git status` báo sạch. Dấu hiệu: `SyntaxError: source code string cannot contain null bytes` khi import `registry`, hoặc SessionStart báo "không nạp được bộ giải phạm vi sản phẩm".
- Pack lớn `.git/objects/pack/pack-77557d70…` (1,5 GB) có 63 object lệch CRC và 4 khối 4 KB đọc lỗi `Errno 13`: `git pull`/`git fetch` báo `packed object … is corrupt` / `did not send all necessary objects`; `git fsck` thoát mã 127 không in gì; `git verify-pack` dừng ở `Permission denied`.
- Thư mục NTFS `products/AA/product-info/aso-screenshots-live-asc/en-CA/APP_IPHONE_67/` hỏng (robocopy ERROR 1392): hết sau `Repair-Volume -DriveLetter D -SpotFix` (24/10/2026 01:36, cần UAC), đọc lại đủ 8 ảnh khớp manifest.

**Root cause:** lỗi đĩa/hệ tệp. Ổ HDD vật lý Seagate ST2000DM008 (chứa D: và F:) hỏng dần: nhật ký System có 1.857 sự kiện `disk` Id 7 "bad block" trên `\Device\Harddisk0\DR0` từ 27/09/2026 (661 sự kiện riêng 24/10, một phần do các lượt quét đọc của phiên đó). Hai mảnh `D:\found.000` (01/03/2026) và `D:\found.001` (15/03/2026) cho thấy ổ đã hỏng NTFS lặp lại từ đầu 2026. `git checkout HEAD -- file` và `git checkout-index -f` KHÔNG ghi đè được vì git tin stat cache.

**Cách xử lý đã dùng (làm lại được):**
- **File hỏng:** so `git hash-object` từng file tracked với hash trong `git ls-files -s`; khôi phục bằng `git show HEAD:<f> > <f>.restored && mv -f <f>.restored <f>`.
- **Kho git hỏng, bước 1 (24/10):** quét CRC từng object của pack theo `.idx` v2, tạo bản loose cho mỗi object lệch bằng GitHub REST API (`git/blobs|trees/<sha>`, kiểm sha1 trước khi ghi vào `.git/objects/xx/…`). Bản vá này MẤT ngày 25/10: 0/95 đối tượng còn bản loose sau khi `git commit` chạy bảo trì tự động lúc 13:33 (nghi `prune-packed` xoá loose vì idx pack hỏng vẫn khai có — suy luận, chưa chứng minh).
- **Bước 2 (25/10, dứt điểm):** đặt `gc.auto=0`, `maintenance.auto=false` trong `.git/config`; dựng pack mới `pack-e983a209…` (1,6 GB, 39.828 object = đúng tập `rev-list --objects --all`, `verify-pack` rc 0, sha256 C: == D:) từ nguồn sạch trên ổ C: (backup `pack-8fa2…` từ `git fetch --refetch` + pack nhỏ + loose + mini-pack 377 object chỉ có ở pack cũ). Pack hỏng `77557d70` (+`.idx`/`.rev`) và `multi-pack-index` cũ được cất, không xoá, ở `D:\eUp\git-pack-quarantine-20261025\`. Kết quả: `git fsck --full` rc 0, 839/839 commit duyệt cây được. KHÔNG thay pack hỏng bằng pack refetch: pack cũ có 377 object còn được tham chiếu mà bản refetch không có.
- **Mẹo kỹ thuật:** `git pack-objects` ghi chéo ổ C:→D: lỗi "Improper link" → dựng ở C: rồi `shutil.copyfile` sang D: (`.pack`, `.rev`, `.idx` cuối cùng). `cat-file --batch-check` trả loại sai khi cùng một object có ở pack hỏng và pack sạch (MRU) — giải bằng bỏ hẳn pack hỏng khỏi `objects/pack`.
- **Tìm file vừa đổi: liệt kê bằng git, đừng `find -mmin` cả cây.** Theo ghi chú 18/10/2026, `find -mmin` quét cả repo mất hơn 5 phút trên ổ D: (số này chưa đo lại: không chạy `find` toàn cây vì quét đọc hàng loạt trên ổ đang hỏng góp thêm sự kiện bad-block, xem Root cause ở trên). Đo 28/10/2026 trên repo 16.690 file tracked: `git status --porcelain` 0,28 giây, `git ls-files -m -o --exclude-standard` (sửa + mới, bỏ file gitignore) 0,72 giây. Cần lọc theo thời gian thì lấy danh sách từ git trước rồi mới xem mtime từng file trong danh sách ngắn đó. (nguồn: ghi chú phiên làm việc 18/10/2026; kiểm lại 28/10/2026)
- **Quét sức khoẻ thư mục:** `os.walk` KHÔNG báo lỗi kiểu 1392 (nuốt lỗi liệt kê); dùng `robocopy <nguồn> <đích> /E /L /NP /NDL` trong PowerShell (Git Bash làm hỏng cờ `/E`) và đọc dòng ERROR.
- **Lệnh cần quyền admin từ phiên Claude:** `Start-Process powershell -Verb RunAs -Wait -File <script.ps1>` (user bấm Yes ở UAC); `chkdsk` qua pipe PowerShell không ghi được log, dùng `Repair-Volume -Scan|-SpotFix` và đọc log bằng cách bỏ byte 0 (log UTF-16).
- **Bản sao lưu 24/10/2026:** `C:\Backup\eUp-Marketing-Agents_20261024` (15,2 GB, ổ C: là SSD khác ổ vật lý). Chứa cả khoá/credentials, quyền thư mục kế thừa từ `C:\` nên mọi tài khoản trên máy đọc được.

**Còn tồn (tính tới 25/10/2026):** ổ D: vẫn hỏng vật lý, chưa thay; SMART không đọc được từ phiên thường (cần admin). `gc.auto=0` và `maintenance.auto=false` PHẢI giữ; KHÔNG chạy `git gc`, `repack`, `prune-packed`, `chkdsk /r` trên D:. Nội dung hai ổ đo 24/10 (`robocopy /L`): D: dùng 58,8 GB = `Windows` 33,2 GB (bản cũ từ 12/2024) + `eUp` 13,8 GB (repo) + `Zalo Data` 10,6 GB (dữ liệu cá nhân cần giữ) + ~1 GB khác; F: dùng 91,9 GB = `Riot Games` 90,7 GB (cài lại được) + 1 GB rác. Việc cần làm: thay ổ, dời mọi dữ liệu quan trọng ra ổ khác (ổ ngoài ≥128 GB, khuyến nghị ≥256 GB). Gặp lỗi đọc mới thì báo user chạy chkdsk D: và sao lưu repo ra ổ khác.

**Nguyên tắc rút ra:** `git status` sạch KHÔNG chứng minh file còn nguyên khi ổ đĩa đang hỏng — nội dung có thể bị ghi rác mà stat cache không đổi; phải so hash nội dung với index. Trước mọi thao tác ghi vào kho git trên ổ nghi hỏng, tắt bảo trì tự động (`gc.auto=0`, `maintenance.auto=false`) và sao lưu ra ổ vật lý khác.

---

## Incident #17 — Phiên Claude Code mở từ thư mục CHA của repo không nạp hook, và memory ghi ở một thư mục mà cổng memory không thấy

**Ngày:** 28–29/10/2026 (đo + vá)
**Máy:** máy của Leader MKT (LuongTD): cửa sổ VS Code mở ở thư mục chứa repo (thư mục cha), không phải thư mục repo
**Trạng thái:** cổng memory, nhắc ở tầng git, quét một lần, cổng bí mật ĐÃ VÁ 29/10/2026; phiên mở từ thư mục cha VẪN chạy không hook (chỉ được nhắc ở lúc commit).

**Sự việc:**
- Claude Code nạp `.claude/settings.json` (hook) và `CLAUDE.md` theo THƯ MỤC MỞ của phiên. Đo trên 13 phiên của máy này: 8 phiên mở ở thư mục cha (không có `.claude/` ở đó) có 0 lượt hook, so với 186 lượt ở 5 phiên mở đúng thư mục repo. Đếm bằng bộ tách lệnh git của repo: 23/34 lệnh `git commit` và 8/13 lệnh `git push` chạy ở các phiên không hook, nên cổng nhánh, message, memory, nhất quán không có mặt ở đó; chỉ tầng git (`.githooks/`) chạy, mà tầng này không biết phiên là gì.
- Memory của các phiên đó nằm ở một thư mục riêng của thư mục cha (10 file, 24,5 KB: pipeline nghiên cứu đối thủ, sản phẩm mới, bản đồ social, sheet rollout, quy trình git…). Cổng memory chỉ xét thư mục của chính repo nên báo "sạch". Một file trong đó dặn quy trình git đã lỗi thời (commit thẳng `main`, tác giả riêng qua `-c`, `reset --hard`), trái chế độ nhánh cá nhân 28/10.
- Hai phát hiện kèm theo: phép quét nhất quán lúc commit chạy HAI lần (khoảng 17 giây mỗi lần) vì phép khử trùng lặp dựa vào biến `CLAUDE_PROJECT_DIR`, mà biến này không có trong môi trường của tool Bash; và không có cổng nào quét NỘI DUNG commit tìm khoá hay token (từng có phiên dán token GitHub vào chat, file phiên lưu chữ thường).

**Root cause:** hook và memory đều gắn với thư mục mở của phiên chứ không gắn với repo; các cổng giả định mọi phiên mở đúng thư mục repo.

**Cách xử lý (29/10/2026):**
- `memory_redirect_guard` tính cả memory của thư mục CHA, thư mục CON và mọi worktree của repo (không phân biệt hoa/thường); thư mục CON được kiểm bằng `cwd` trong transcript (hoặc thư mục cấp một có thật của repo) nên thư mục ANH EM như `<repo>-backup` không bị tính, còn thư mục của dự án khác thì khai ở `ignored_project_dirs` trong `config/memory_policy.json`; memory còn sót chặn `git commit` như cũ. 9 file nội dung (và chỉ mục) ở thư mục cha được chuyển vào repo (KB sản phẩm, KB phương pháp, tài liệu công cụ, skill) rồi xoá bản local; các ý lỗi thời hoặc nguy hiểm của file quy trình git (commit thẳng `main`, tác giả riêng qua `-c`, `reset --hard`…) không được chép. Bản sao lưu nguyên văn 10 file memory còn ở máy của LuongTD, ngoài repo.
- `commit_hook_stamp`: cổng đầu chuỗi bash ghi dấu (mỗi phiên một file) vào `.git/claude-hook-stamps/` của đúng repo được commit, `.githooks/pre-commit` nhắc khi commit đến từ phiên Claude Code chưa có dấu. Chỉ nhắc, vì commit do script khác tự gọi hay alias không để lại dấu.
- Phép quét nhất quán chỉ chạy một lần, ở tầng git; hook Claude Code nhường khi tầng git đã nối (trừ lệnh `--no-verify`).
- `secret_scan` ở `.githooks/pre-commit`: chặn khoá/token thật trong dòng thêm và file khoá riêng chưa khai sổ khoá (chìa đã khai ở sổ khoá của `.gitignore` thì bỏ qua). Chạy thử bản cuối trên 770 commit lịch sử: 11 commit bị chặn (26 dòng) và 5 commit thêm file khoá riêng khi sổ khoá chưa có dòng khai (gồm `ApiKey_IJ30…p8`, dòng khai chỉ được thêm ở commit sau — đúng ca cổng này sinh ra để bắt); phần lớn là chìa chủ ý commit hoặc dữ liệu thử, 38 chỗ NHẮC (chủ yếu tên `token`/`refresh_token` trong tài liệu và JSON). Cổng cũng phát hiện hai chỗ định dạng giống khoá THẬT đã nằm sẵn trong repo, chưa kiểm hiệu lực: `Authorization: Bearer` + 64 ký tự hex trong `products/PA/Raw Data/docs/vendor/translation_services_docs_rd*.md`, và JWT `api_doc_auth_token` trong các file `account__ios_*.json` của AppTweak ở `Raw Data/Market Metrics/**/_raw/` (cùng một hằng `TOKEN` 32 ký tự ở `scripts/archive/community-content/probe_mazii_api.py` bị NHẮC).

**Còn tồn:** phiên mở từ thư mục cha vẫn không có hook; cách dứt điểm là luôn mở Claude Code ở thư mục repo (`docs/setup.md` §2.5 bước 3 và §4.1). Phiên mở từ thư mục cha có thể ghi lại memory ở đó (không có hook để chặn lúc ghi) — cổng chặn commit sẽ báo lại.

**Nguyên tắc rút ra:** một cổng chỉ canh được phiên đã nạp nó — phải có tín hiệu ở tầng không phụ thuộc phiên (hook git) để biết khi nào cổng KHÔNG có mặt; và nơi một công cụ ghi trạng thái (memory) phải được cổng nhìn theo công cụ, không theo giả định về thư mục làm việc.

---

## Incident #18 — GA4 BigQuery raw export tự xoá bảng cũ: "từ ngày X" không phải mốc cố định

**Ngày phát hiện:** 06/11/2026 (Leader MKT - AnhBTN hỏi D3 retention 21/09–31/10/2026, so với liền kỳ + trung bình 10 tháng đầu năm)
**Scope:** `scripts/pfm_daily_ga4.py`, `scripts/ga4_bq_query.py`, mọi skill/report dùng GA4 BigQuery export của Mazii (`handy-platform-656.analytics_151427231.events_*`)

**Sự việc:** Báo cáo 14/10/2026 (`products/MA/Reports/Business/global/2026/10/global_business_inapp_20261014_retention-feature-au_2026-09-21_2026-10-10.md`) ghi "GA4 BigQuery export chỉ có dữ liệu từ 2026-07-09" — đúng tại thời điểm đó, và một memory tham chiếu cùng mốc. Chạy lại đúng câu kiểm (`SELECT MIN(_TABLE_SUFFIX) FROM events_*`) ngày 06/11/2026 ra **20260906** — 2 tháng dữ liệu (09/07–05/09/2026) đã biến mất khỏi BigQuery trong chưa đầy 1 tháng kể từ báo cáo đó. Hệ quả trực tiếp: không tính được D3 trung bình 10 tháng đầu năm 2026 theo yêu cầu, và cửa sổ liền kỳ 41 ngày trước 21/09 chỉ còn sống 12/41 ngày (09/09–20/09).

**Root cause:** `events_*` là bảng raw export GA4→BigQuery; dataset `analytics_151427231` có table/partition expiration tự động (quan sát được ~60 ngày trượt theo ngày chạy), không thấy khai ở đâu trong repo (`config/projects.json` chỉ ghi `ga4_dataset`, không ghi hạn giữ). "Từ ngày X" trong mọi memory/report trước đây là **mốc TRƯỢT theo ngày truy vấn**, không phải mốc lịch sử cố định — dùng lại con số cũ sau vài tuần là sai.

**Khuyến nghị (chưa làm — phát sinh chi phí BQ định kỳ nên để Leader MKT quyết):** đăng ký một lượt pull D1/D3/D7/D30 hàng ngày (kiểu `pfm_daily_ga4.py`) vào `config/bq_query_registry.json` dạng incremental, chạy trước khi dữ liệu 60 ngày hết hạn, để có CSV sống sót lâu dài trong `Raw Data/GA4/pfm_daily/` — không làm thì mọi yêu cầu "so N tháng" cho D3 sẽ luôn vướng đúng giới hạn này.

**Số liệu cứu được trước khi mất thêm:** `products/MA/Raw Data/GA4/pfm_daily/pfm_daily_MA_2026-01-01_2026-10-31.csv` (thực chất chỉ có 09/09–31/10/2026, 55 ngày — phần 01/2026–08/2026 trả về rỗng vì bảng gốc đã bị xoá).

---

## Incident #19 — Gốc repo thành bãi chứa: gộp nhánh mang bố cục cũ ra gốc, lệnh cắt đường dẫn sinh file rỗng, không cổng nào canh

**Ngày phát hiện:** 13/11/2026 (Leader MKT - LuongTD hỏi vì sao gốc repo có nhiều file/thư mục sai cấu trúc)
**Scope:** gốc repo + cấp đầu `products/<MÃ>/`; gộp nhánh vào `main`

**Sự việc:** repo có 7 nhóm sai chỗ (528 file, đã dọn cùng ngày): `Data/` + `Ads/` (23 file **0 byte**) và file rỗng `products/AA/Raw`; `Raw Data/Campaign/UGC-camp-may-jul-2026/`, `Raw Data/Social Data/comments_VN_owned_*.json`, ảnh `Raw Data/[Mazii re-brand]…png` (của MA); `Raw Data/Market Metrics/2026/SensorTower/` (thiếu nhánh ngành `ja`); `Audited/Social Data/research_voice/` (dọc ngành nhưng đặt ở `Audited/` gốc); `proposals/`, `engagement-monetization-agent/`, `My Abby_Skill Campaign.png`; `artasy-web/` (492 file); `products/MA/Onboarding/` (vùng không khai).

**Root cause — ba đường vào, một lỗ hổng chung:**
- **Gộp nhánh mang bố cục cũ:** lần gộp 7 nhánh vào `main` ngày 03/11/2026 (PR #2, `a49d1b59`) mang theo file tạo trên nhánh cá nhân TRƯỚC đợt chuyển sang bố cục đa sản phẩm (21–22/08/2026). Git chỉ tự dời file đã tồn tại lúc tách nhánh; file mới tạo trên nhánh giữ nguyên đường dẫn cũ → rơi ra gốc. Mọi file loại này chỉ có MỘT bản (chưa từng được dời, không phải nhân đôi).
- **Đường dẫn có dấu cách bị cắt:** 09/11/2026 (`63c2fe7d`, `8096e186`) một lệnh xử lý danh sách đường dẫn không bọc ngoặc kép cắt `products/AA/Raw Data/GA4/x.csv` thành `products/AA/Raw` + `Data/GA4/x.csv` và tạo file rỗng ở cả hai mảnh. Bản thật vẫn đủ ở đường dẫn gốc — không mất dữ liệu, nhưng gốc repo có thêm hai thư mục ma.
- **Thứ không phải dữ liệu không có chỗ khai:** trang web của một sản phẩm, hướng dẫn công cụ banner, sơ đồ skill — chưa ai khai chúng thuộc đâu nên được đặt ở gốc.
- **Lỗ hổng chung:** không cổng nào canh gốc repo. `product_data_scope_lint.py` chỉ soi BÊN TRONG `products/<MÃ>/`; `config/data_scopes.json` chỉ định tuyến cho script GHI (`product.py`), không chặn file do người/merge đưa vào; không có danh sách "gốc repo được chứa gì".

**Rule áp dụng (13/11/2026):**
- `config/repo_layout.json` — mục được phép ở gốc repo và ở cấp đầu `products/<MÃ>/` (thêm `web/` cho trang web riêng sản phẩm). Dữ liệu ở gốc vẫn định tuyến theo `config/data_scopes.json` — cùng nguồn với bộ ghi.
- `scripts/repo_layout_guard.py` chạy ở BA tầng: `.githooks/pre-commit` + `.githooks/pre-merge-commit` soi file MỚI của commit/gộp → TỰ XOÁ file rỗng là mảnh đường dẫn, TỰ DỜI dữ liệu ở gốc mà tên file mang đúng một mã sản phẩm (→ `products/<MÃ>/`) hoặc khai scope=portfolio (→ `Portfolio/`), còn lại CHẶN kèm gợi ý; `.githooks/post-merge` NHẮC sau gộp tiến thẳng/pull (không tự đổi cây làm việc — runner chỉ pull); hook Claude Code chuỗi `write` chặn `Write` tạo file mới sai chỗ và chỉ đường dẫn đúng. Phép quét cả cây nằm trong `repo_consistency_guard.py` (mức NHẮC).
- Lượt dọn: 24 file rỗng xoá; `artasy-web/` → `products/AA/web/` (sửa đường dẫn gốc repo trong `web/tools/` + `.claude/artasy_web_dev.py`); dữ liệu MA → `products/MA/…` (đường dẫn trong báo cáo UGC giờ đúng theo phép đổi gốc); SensorTower → `Raw Data/Market Metrics/ja/2026/`; bản dịch research voice → cạnh bản thô ở `Raw Data/Social Data/research_voice/ja/indonesia/`; masterplan → `products/MA/Reports/Brand/global/2026/06/`; hướng dẫn banner → `docs/banner-engagement-monetization-guide.md`, hai mẫu cấu hình → `scripts/banner/data/templates/`; sơ đồ skill → `.claude/skills/campaign-holder/references/`; `products/MA/Onboarding/` → `products/MA/product-info/onboarding/`.

**Nguyên tắc rút ra:** một luật bố cục chỉ sống ở tài liệu và ở bộ ghi thì mọi đường vào KHÔNG đi qua bộ ghi (gộp nhánh, lệnh shell, kéo thả tay) đều lọt. Cổng phải đứng ở chỗ MỌI đường vào cùng đi qua — index lúc commit/gộp — và tự sửa được phần suy ra chắc chắn, để luật không phụ thuộc vào việc người gộp có để ý hay không.

---

## Cách dùng file này

- **Onboarding skill mới hoặc refactor:** Đọc toàn bộ để hiểu tại sao rule tồn tại
- **Viết enforcement gate:** Tra cứu incident liên quan để gate wording phản ánh đúng root cause
- **Review report:** Check report có violate rule của incident nào không
- **Scale sang project khác:** Incident cụ thể (JP spike, US spike) không áp dụng, nhưng **nguyên tắc rút ra** (scan before conclude, decision framework > always-include, column name ≠ definition) áp dụng universal

## File liên quan

- [`knowledge-base/data-notes/metric-definitions.md`](../data-notes/metric-definitions.md)
- [`knowledge-base/data-notes/asc-data-methodology.md`](../data-notes/asc-data-methodology.md)
- [`knowledge-base/data-notes/pre-analysis-checklist.md`](../data-notes/pre-analysis-checklist.md)
- [`knowledge-base/data-notes/analytical-discipline.md`](../data-notes/analytical-discipline.md)
- [`knowledge-base/data-notes/global.md`](../data-notes/global.md)
