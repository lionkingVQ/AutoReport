# Đánh giá kiến trúc repo mazii-strategy

> **Ngày đánh giá:** 24/07/2026 | **Yêu cầu bởi:** Leader MKT - LuongTD
> **Phạm vi:** kiến trúc kỹ thuật của repo (skills, agents, workflows, rules, hooks, scripts, config, data registry, knowledge-base, Reports/proposals/Finalized) — KHÔNG phải phân tích marketing.
> **Phương pháp:** 8 agent audit độc lập song song 8 khía cạnh → 57 phát hiện thô → tổng hợp + xếp hạng 19 phát hiện quan trọng nhất → mỗi phát hiện được 1 agent thứ hai kiểm chứng ĐỘC LẬP (tự chạy lại git log/diff/grep/md5 trên repo thật, không tin lại mô tả). Kết quả kiểm chứng: 15 CONFIRMED, 4 OVERSTATED (bằng chứng cốt lõi đúng, phần quy mô/cơ chế có chi tiết bị phóng đại — đã ghi rõ trong từng mục).

---

## Trả lời 3 câu hỏi

### 1. Điểm bất hợp lý rõ nhất

Hai kiến trúc skill+agent khác nhau đang sống song song cho **cùng một phạm vi nghiệp vụ** (Performance/In-app: CR, ARPPU, Retention, Churn):

- **Kiến trúc A** (29/06): `growth-strategist` + workflow `growth-fanout.js` + agent `growth-analyzer`
- **Kiến trúc B** (28/06 — dựng TRƯỚC A một ngày): `performance-leader` + `per-funnel-specialist`/`per-growth`/`per-iam-specialist`/`per-monet-specialist` + workflow `performance-specialist-fanout.js` + agent `per-growth-analyzer`/`per-monet-analyzer`/`performance-leader-synthesizer`

Cả hai cùng tự trigger được bằng các cụm từ gần như trùng nhau ("growth review", "funnel drop", "aha moment", "churn"). `leader-mkt` chỉ route vào kiến trúc B; growth-strategist vắng mặt khỏi routing chính thức nhưng vẫn gọi thẳng được. Bằng chứng git còn cho thấy điều mâu thuẫn hơn: có kế hoạch retire growth-strategist ngay ngày 28/06 (commit tự ghi "retire legacy skill... growth-strategist"), nhưng hôm sau (29/06) nó lại được viết lại lớn hơn thay vì bị gỡ. Chính KB nội bộ (`skill-system-architecture.md`) đã tự ghi nhận đây là câu hỏi ưu tiên Cao từ 11/07 và tới nay (24/07, 13 ngày) vẫn chưa chốt. Hệ quả: cùng một câu hỏi retention/churn của user có thể ra 2 luồng phân tích khác nhau chỉ do cơ chế discovery runtime chọn trúng skill nào — không phải do người dùng đổi ý.

### 2. Chỗ đáng lẽ fix cứng (enforce bằng code) nhưng đang lỏng (chỉ là text)

Repo có đủ thành phần kiến trúc chuẩn (data registry, credential registry, rule tách theo path, phân vai Claude/Codex, 6 hook PreToolUse/PostToolUse) nhưng lớp enforcement chỉ phủ 4 domain hẹp: chi phí BigQuery, copy ASO trước khi push store, lệnh ghi Google Ads, tên agent. **Không có hook nào** kiểm tra: đọc CSV qua `filter_data.py` trước khi phân tích data lớn, chạy `extract_bm_period.py` thay vì tự parse xlsx, chạy `anomaly_scan.py` trước YoY, đọc Data Registry trước khi báo "thiếu data", session-identity đầu phiên, gọi The Evil trước khi xuất report — dù nhóm rule này gắn trực tiếp với 2 sự cố đã xảy ra thật trong lịch sử dự án (process-incidents #5-7).

Cơ chế enforce mạnh nhất hiện có — `report_lint.py` — bị treo **shadow-mode** (log-only, không chặn) quá hạn kế hoạch gốc ("1 tuần rồi quyết bật deny") **17+ ngày**, dù điều kiện bật đã đạt (chạy thử 212 file hiện có: 0% FAIL). Và ngay cả khi bật enforce, code chỉ chặn được 2/12 loại lỗi đã định nghĩa (thiếu header, sai tên file); 10 rule còn lại (từ cấm, thiếu PoP/YoY, Me/Re thiếu 3 chiều, tiếng Việt không dấu...) chỉ là gợi ý không chặn, bất kể mode.

Hệ quả cụ thể đã quan sát được (không phải suy đoán): naming convention report/proposal (`file-naming.md`) vẫn bị vi phạm ở batch proposal mới nhất (22-23/07) — 25 ngày SAU khi rule ra đời; Duplicate Report Check không luôn chạy (tìm thấy 1 cặp report trùng nội dung ở 2 year-folder khác nhau); 3 agent fan-out được cấp quyền gọi MCP pull trực tiếp trong khi chính văn bản agent khẳng định "không được pull".

### 3. Kiến trúc folder có hỗn loạn không

Có, nhưng khu trú ở 3 điểm cụ thể, không phải toàn bộ repo:

- **Root:** CLAUDE.md tuyên bố "7 folders ở root" nhưng `docs/` (69 file), `config/` (35 file), `tools/` (62 file) là 3 thư mục hoạt động thật, được chính CLAUDE.md tự trích dẫn nhiều lần, không nằm trong con số 7. Ngoài ra có rác artifact lọt vào root qua ít nhất 3 lần bulk-commit: bản sao `google_ads_pull.py` (vi phạm chính sách "chỉ sống trên máy LuongTD"), `_composite_test/` (~6MB, tự gọi là "scratch" nhưng vẫn commit), `test-results/.last-run.json` (state tự sinh Playwright), `IMG_0656.MP4` (6.8MB, không ai reference). `.gitignore` có rule cho các trường hợp này nhưng anchor theo path cụ thể, không phải theo tên file — nên bản sao ở root lọt qua.
- **proposals/:** casing không nhất quán (US viết hoa, jp/kr/mm/np/th viết thường; aso/social viết thường, Business/Brand/Performance/UA viết hoa) — 3 kiểu song song cho cùng 1 field, và ngay cả `file-naming.md` (tài liệu quy ước) cũng dùng ví dụ khác casing thực tế đang chạy.
- **Reports/:** 1 cặp report trùng nội dung tuyệt đối (chỉ khác line-ending) nằm ở 2 year-folder khác nhau — hoá ra là 2 người viết độc lập (Cuongdq 06/05, Lương Thân 07/05) bị merge chung vào 1 commit conflict (29/06) mà không dedup.

Ngoài 3 điểm này, `knowledge-base/` (format H1→blockquote→content) và `Reports/[dept]/[country]/[year]/[month]/` giữ nhất quán trên phần lớn mẫu kiểm tra.

---

## Nguyên nhân gốc lặp lại (cross-cutting)

1. **"BẮT BUỘC" trong CLAUDE.md phần lớn là văn bản thuần, không có mã enforce** — tuân thủ phụ thuộc hoàn toàn trí nhớ Claude mỗi phiên. Đây là root cause chung của phần lớn finding severity cao trong mọi dimension.
2. **Nhiều lần redesign kiến trúc không dọn phần cũ** — 2 hệ Performance sống song song; `ua-aso-producer` bị xoá ở tầng skill nhưng vẫn sống trong 4 file Control Room; `scripts/` có chính sách archive áp đúng 1 lần rồi bỏ bê (68% script sau đó không được phân loại).
3. **Thói quen bulk-commit "theo yêu cầu commit toàn bộ working tree"** (≥3 commit tự ghi rõ trong message) là cơ chế thực sự đưa rác build/test vào root.
4. **Mọi tài liệu tự nhận "nguồn tra cứu duy nhất" đều trôi khỏi thực tế filesystem** mà không có cơ chế đối chiếu tự động: credentials-registry.md (thiếu 26/38 file config/), bảng Data Registry CLAUDE.md (lệch 1-4 tháng), scripts/README.md (thiếu 68% script), bảng MCP Tools CLAUDE.md (thiếu 5/10 server đăng ký), AGENTS.md (đứng yên 31 ngày/13 commit trong khi CLAUDE.md tiếp tục sửa).
5. **Quyền công cụ (tool permission) của agent bị đóng băng tại thời điểm viết**, không được rà lại khi chính sách đổi (CSV-first/Extractor-sole-puller ra đời sau nhưng 3 agent vẫn giữ quyền pull cũ).

---

## Danh sách đầy đủ 19 phát hiện

### Critical

**[1] Performance/Growth: 2 kiến trúc skill+agent song song, cùng phạm vi, chưa retire** — *Verdict: CONFIRMED*
Xem chi tiết ở mục "Điểm bất hợp lý rõ nhất". Root cause: 2 lần redesign nối tiếp/song song chưa retire lẫn nhau. Đề xuất: chốt 1 trong 2 — hoặc decommission growth-strategist+growth-fanout+growth-analyzer theo đúng quy trình đã đề xuất trong `docs/ai-collaboration/D6-legacy-compat-matrix.md`, hoặc gỡ cụm per-*/performance-leader và cập nhật ngược decision log. Đây là **quyết định kiến trúc cần chốt**, không phải việc kỹ thuật tự sửa.

**[2] 10/11 rule "BẮT BUỘC" về kỷ luật xử lý data + quy trình giao tiếp không có bất kỳ hook nào kiểm tra** — *Verdict: CONFIRMED*
6 guard script hiện có (bq_query_guard, aso_copy_lint_guard, google_ads_write_guard, agent_name_guard, skill_creator_agnostic_guard, root_cause_stop_guard) không guard nào chứa từ khoá filter_data/extract_bm_period/anomaly_scan/Raw Data. `act_first_reminder.py` chỉ print() nhắc nhở, không có nhánh block. `report_lint.py` chỉ lint file `.md` — 1 file `.html/.txt` ghi vào Reports/ không bị lint ở bất kỳ mức nào. Đề xuất: ưu tiên xây 1 PreToolUse guard phát hiện lệnh đọc thẳng file lớn trong `Raw Data/UA/Paid Ads/`, `Raw Data/Market Metrics/`, `Raw Data/Business Metrics/` mà chưa qua `filter_data.py`/`extract_bm_period.py` trong phiên — match trực tiếp sự cố 18/04 đã xảy ra thật.

**[3] report_lint.py quá hạn shadow-mode 17+ ngày; ngay cả enforce cũng chỉ chặn 2/12 loại lỗi** — *Verdict: CONFIRMED*
`config/report_lint.json` vẫn `"mode": "shadow"` từ 06/07. Chạy thử `--all` trên 212 file hiện có: 0% FAIL — điều kiện bật deny đã đạt nhưng không ai quay lại quyết định. Code: PreToolUse chỉ xét 2 check tier FAIL (thiếu header, sai tên file); 10 check tier WARN (từ cấm, thiếu PoP/YoY, Me/Re thiếu 3 chiều, tiếng Việt không dấu...) luôn non-blocking ở PostToolUse, bất kể mode. Đề xuất: review 21 file "sẽ FAIL nếu tạo mới" xem có false-positive, rồi flip config sang `enforce`; làm rõ với người dùng rằng enforce chỉ chặn 2/12 loại lỗi.

**[4] 3 script ETL bắt buộc trong pipeline hardcode path Windows tuyệt đối** — *Verdict: OVERSTATED*
`normalize_business_metrics.py`, `xlsx_to_csv_inplace.py`, `xlsx_cleanup_after_csv.py` đều khai cứng `d:/eUp/Mazii/mazii-strategy/...` thay vì `Path(__file__).resolve()`. Máy khác clone vào path khác sẽ chạy xong nhưng **âm thầm xử lý 0 file** (đã test: `Path("Z:/...").rglob()` trả `[]`, không raise lỗi) — vi phạm trực tiếp ưu tiên #1 (zero-setup) của CLAUDE.md. *Điểm bị phóng đại:* `normalize_business_metrics.py` giờ chỉ còn là nhánh dự phòng cho "format BM cũ" — pipeline chính đã chuyển sang `parse_busmetrics_v2.py` (đã dùng đúng pattern portable); 2 file xlsx còn lại vẫn là bước bắt buộc cho mọi xlsx mới, không suy giảm. Đề xuất: sửa cả 3 dùng `Path(__file__).resolve()`; thêm 1 check trong `setup.py --check` cảnh báo hardcoded `d:/` hoặc `C:\` trong `scripts/*.py` mới.

### High

**[5] monetization-specialist/SKILL.md trỏ đọc 3 file references/ đã không còn tồn tại** — *Verdict: CONFIRMED*
Đợt tách `per-monet-specialist` (28/06) dời `references/{sale-promotion-framework,pricing-psychology,subscription-metrics}.md` sang skill mới nhưng 1 commit sau đó vô tình add lại `monetization-specialist/SKILL.md` mà không kèm `references/`. Skill vẫn sống (chưa retire), trigger phrase trùng với per-monet-specialist. Đề xuất: nếu còn coi là sống, phục hồi `references/` hoặc xoá hẳn skill.

**[6] 3 agent fan-out được cấp quyền MCP pull mà văn bản chính agent khẳng định không được dùng** — *Verdict: CONFIRMED*
`ua-aso-analyzer.md`, `ua-attribution-analyzer.md`, `per-growth-analyzer.md` — cả 3 tự ghi "KHÔNG pull MCP (agent fan-out không có quyền pull)" nhưng frontmatter `tools:` vẫn cấp đủ bộ MCP play-console/app-store-connect. Đây là quyền kỹ thuật thật (không chỉ mô tả) — rủi ro hành vi không nhất quán giữa các lần chạy. Đề xuất: rút các `mcp__play-console__*`/`mcp__app-store-connect__*` khỏi `tools:` của cả 3.

**[7] Duplicate report byte-for-byte ở 2 year-folder khác nhau** — *Verdict: OVERSTATED (cơ chế)*
`Reports/Social/vn/2025/07/...` và `Reports/Social/vn/2026/...` cùng tên, cùng 453 dòng, giống hệt nội dung (chỉ khác line-ending). *Điểm bị phóng đại:* không phải "cùng 1 commit gốc" như evidence gốc nêu — thực ra là 2 tác giả khác nhau (Cuongdq 06/05, Lương Thân 07/05) viết độc lập gần trùng nhau, bị gộp qua 1 merge-conflict (29/06) mà không dedup. Kết luận cốt lõi (Duplicate Report Check không luôn chạy) vẫn đúng. Đề xuất: xoá 1 bản trùng (giữ bản đúng period 2026/), chính thức hoá cấu trúc year/month vào `file-naming.md`.

**[8] Naming convention proposals/ bị vi phạm bởi batch mới nhất — 25 ngày SAU khi rule ra đời** — *Verdict: CONFIRMED*
Chỉ 5/24 file proposal khớp pattern chuẩn của `file-naming.md` (28/06). Batch `kr/mm/np/th` (8 file, 22-23/07) dùng style hoàn toàn khác — vi phạm hiện hành, không phải di sản lịch sử. Đề xuất: cập nhật skill tạo proposal (designer-aso/social-booking) để đọc và áp `file-naming.md` khi ghi file mới.

**[9] AGENTS.md đứng yên 31 ngày/13 commit trong khi CLAUDE.md tiếp tục sửa — chính sách sandbox Codex chưa mirror** — *Verdict: CONFIRMED*
Chính sách "sandbox `danger-full-access` bắt buộc cho build/test/network" (thêm CLAUDE.md 21/06) chưa bao giờ vào AGENTS.md dù CLAUDE.md khẳng định 2 file "song chiếu" đúng ở mục này. Đề xuất: bổ sung chính sách sandbox vào AGENTS.md, phân biệt rõ với câu §11 hiện có (dễ đọc-hiểu-ngược nếu không phân biệt ngữ cảnh).

**[10] credentials-registry.md thiếu 26/38 file config/, ghi sai file credential thật của Play Console MCP** — *Verdict: CONFIRMED*
Registry ghi Play Console dùng `sa-play-console.json` nhưng `.mcp.json` thực tế trỏ `svc-handy-platform.json` (README.md ghi đúng, tự mâu thuẫn với registry). 2 file hiện byte-giống-hệt nên tác động ngay bây giờ = 0, nhưng nếu rotate key theo hướng dẫn registry sẽ ghi đè nhầm file. `asa-api-private-key.pem` (JWT private key thật, đã commit) cũng hoàn toàn vắng mặt khỏi registry dù registry sửa 4 ngày sau khi key đã tồn tại. Đề xuất: sửa dòng Play Console, bổ sung ASA + Google Ads + PowerBI + GA4/BQ vào bảng.

**[11] MCP server 'report-dailies' (external, Bearer token cá nhân) không có tài liệu governance** — *Verdict: CONFIRMED*
Thêm 01/07, không có setup-HANDOFF doc như các credential cá nhân khác trong cùng dự án (Google Ads, ASA, gcal-personal đều có); `credentials-registry.md` có 0 dòng nhắc tới. Đề xuất: thêm mục mô tả report-dailies vào registry (chủ sở hữu, mục đích, ai cần token) trước khi dùng thêm.

**[12] Toàn bộ gia đình script sửa thứ tự screenshot JP hardcode 1 app version đã lỗi thời** — *Verdict: CONFIRMED*
`asc_screenshots_reorder.py` (kể cả bản "nguồn") + 4 script revert/swap-fix đều hardcode `TARGET_VERSION = "6.8.39"`; app hiện đã qua version này (ví dụ mới nhất trong `commands-cookbook.md` dùng `--version 6.8.42`) nên các script sẽ hard-fail ngay bước verify. Đúng convention Hybrid của chính `scripts/README.md`, 5 file này lẽ ra phải nằm ở `scripts/archive/aso/`. Đề xuất: di chuyển vào archive/, cập nhật README.

**[13] scripts/README.md (audit gốc 21/06, "33 công cụ") thiếu 73/108 (68%) script hiện có** — *Verdict: CONFIRMED*
README tự nhận "audit tự động 120 script" nhưng chỉ audit 1 lần, chưa cập nhật hơn 1 tháng dù root phình từ 33 lên 108 file — gồm toàn bộ pipeline GA4/BigQuery, Meta/TikTok pull, PowerBI, User Quality Scorecard. Đề xuất: chạy lại audit định kỳ, hoặc hạ kỳ vọng README xuống "chỉ mục domain chính, không đầy đủ 100%".

**[14] docs/, config/, tools/ — 3 thư mục root hoạt động thật — vắng mặt khỏi tuyên bố "7 folders"** — *Verdict: CONFIRMED*
`docs/` (69 file/57 commit), `config/` (35 file, CLAUDE.md nhắc 8 chỗ), `tools/` (62 file, CLAUDE.md nhắc ở §Cổng BLOCKED + portability-dev.md) đều không nằm trong section "Folder Structure (7 folders ở root)". Đề xuất: cập nhật section này khớp số thư mục thực tế, hoặc bỏ con số cứng "7" khỏi tiêu đề.

**[15] Bảng Data Registry trong CLAUDE.md lệch 1-4 tháng trên nhiều dòng** — *Verdict: CONFIRMED*
Business Metrics ghi Period "T4(01-18)/2026" nhưng thực tế đã có tới Q2/2026; 3 dòng ASC ghi "2025-Q1/2026" nhưng data thực chạy tới cuối T7/2026 (~4 tháng lệch); 3 dòng Market Metrics ghi "2025" nhưng đã có tới T7/2026. Rủi ro: Claude có thể kết luận sai "không có data" khi chỉ tham chiếu nhanh bảng này. Đề xuất: cập nhật cột Period, hoặc đổi format sang dạng động ("tới ngày pull gần nhất — xem file `*_latest`").

### Medium

**[16] google_ads_pull.py bản sao ở root vi phạm trực tiếp policy "LUÔN gitignore"** — *Verdict: CONFIRMED*
Byte-for-byte giống `scripts/google_ads_pull.py` (file được CLAUDE.md khẳng định "chỉ sống trên máy LuongTD"). Lọt qua 1 commit bulk "theo yêu cầu commit tất cả" (08/07). Không chứa secret trực tiếp (đọc credentials từ file riêng vẫn gitignore), nhưng đã gây lỗi thực tế đã ghi nhận (`ROOT = parent.parent` resolve sai 1 cấp khi chạy từ root — có GOTCHA note trong `scripts/ads-dashboard/HANDOFF-2026-07-08.md`). Đề xuất: `git rm` bản root; đổi `.gitignore` sang pattern theo tên file (không anchor theo path) để chặn mọi vị trí tương lai.

**[17] 3 artifact build/test không rõ mục đích commit vào root** — *Verdict: OVERSTATED (cơ chế)*
`_composite_test/` (~6MB, tự gọi "scratch"), `test-results/.last-run.json` (state Playwright), `IMG_0656.MP4` (6.8MB, không ai reference). *Điểm bị phóng đại:* chỉ 2/3 (test-results, IMG_0656.MP4) thực sự đến từ bulk-commit "toàn bộ working tree"; `_composite_test/` đến từ 1 commit chore độc lập, có chủ đích, không phải bị cuốn theo. Root-level finding (3 artifact cần dọn) vẫn đúng, chỉ phần nguyên nhân chung là không chính xác. Đề xuất: `git rm` cả 3 (xác nhận IMG_0656.MP4 với user trước vì không rõ nguồn gốc); thêm rule `.gitignore` tổng quát.

**[18] Control Room hardcode node 'ua-aso-producer' đã bị xoá vào routing graph/icon map** — *Verdict: CONFIRMED*
4 file (`store.ts`, `nodes.ts`, `graph.py`, `demo.ts`) vẫn hardcode skill đã xoá (21/07). Xác nhận đây là bug tái hiện thật: nút "▶ Demo" sẽ thực sự render actor ma này khi bấm; bundle build sẵn (`dist/`, đã commit) cũng đã mang sẵn ghost-node. Đề xuất: cập nhật 4 file gỡ node khỏi label/icon/graph/demo-pool.

**[19] Casing country/dept folder trong proposals/ không nhất quán — 3 kiểu viết hoa khác nhau cho cùng 1 field** — *Verdict: CONFIRMED*
Country: `US` hoa vs `jp/kr/mm/np/th/vn/global` thường. Dept: `aso/social` thường, `Business/Brand/Performance` hoa chữ đầu, `UA` hoa toàn bộ (acronym) — lệch cả với `Reports/` (không dept nào viết thường). Ngay cả `file-naming.md` (tài liệu quy ước) dùng ví dụ khác casing thực tế đang chạy. Đề xuất: chuẩn hoá `proposals/US`→`us`, `proposals/jp/aso`→`ASO`, `proposals/vn/social`→`Social` cho khớp `Reports/`.

---

## Việc tiếp theo

19 phát hiện chia làm 3 nhóm hành động khác nhau:
- **Quyết định kiến trúc** (không tự sửa được, cần anh chốt): #1 (retire growth-strategist hay per-*/performance-leader).
- **Sửa kỹ thuật reversible, có khuyến nghị rõ** (#4-6, #8, #10-19): git rm, sửa path, cập nhật bảng/registry, gỡ ghost-node, chuẩn hoá casing — có thể giao Codex làm theo batch.
- **Quyết định vận hành** (#2, #3): review + bật `report_lint.py` sang enforce, và ưu tiên xây guard nào trước cho nhóm data-discipline.
