# `.claude/` — Bộ não của hệ thống

> **Cập nhật:** 03/08/2026 | **Loại:** Reference
> Thư mục này chứa mọi thứ định hình **cách Claude làm việc** trong repo: skill (vai trò), agent (đơn vị chạy song song), workflow (kịch bản nhiều bước), rule (luật theo ngữ cảnh), hook (cổng chặn tự động) và command (lệnh gõ tay).
> Thêm sản phẩm mới vào repo: [`docs/add-new-product.md`](../docs/add-new-product.md) — **phần lớn thư mục này KHÔNG cần sửa**.

---

## 0. Sáu thành phần

| Thư mục / file | Là gì | Số lượng | Sửa khi nhân bản? |
|---|---|---:|:--:|
| `skills/` | **Vai trò** — Claude tự nhận việc theo mô tả | 33 | ❌ (trừ `social-campaign-holder/projects/`) |
| `agents/` | **Đơn vị fan-out** — chạy song song, mỗi con một phần việc | 15 | ❌ |
| `workflows/` | **Kịch bản nhiều bước** — điều phối nhiều agent theo thứ tự | 16 | ❌ |
| `rules/` | **Luật theo ngữ cảnh** — tự nạp khi Claude đụng thư mục khớp | 9 | ❌ |
| `commands/` | **Lệnh gõ tay** dạng `/tên` | 2 | ❌ |
| `settings.json` | **Hook** (cổng chặn) + quyền dùng chung | 1 | ⚠️ xem §5 |

---

## 1. `skills/` — vai trò

Mỗi skill là một "người" trong đội: có vai trò, quy trình, và định dạng output riêng. Claude **tự gọi** skill khi câu của bạn khớp mô tả của nó — không cần gõ tên.

**Mỗi thư mục skill có `README.md` riêng** (sinh tự động) trả lời 4 câu: skill làm gì · khi nào tự bật · trong thư mục có gì · **đổi gì khi nhân bản**.

```
python scripts/gen_skill_readme.py          # sinh lại sau khi sửa skill
python scripts/gen_skill_readme.py --check  # báo README nào đã lệch
```

### Nhóm theo chức năng

| Nhóm | Skill |
|---|---|
| **Điều phối** | `leader-mkt` · `ua-leader` · `performance-leader` · `social-media-leader` |
| **Chiến lược** | `strategic-consultant` · `brand-strategist` · `the-dreamer` · `researcher` |
| **Thu hút người dùng** | `ua-paid-ads-specialist` · `ua-aso-specialist` |
| **Sau cài đặt** | `per-growth` · `per-monet-specialist` · `per-iam-specialist` · `per-funnel-specialist` |
| **Mạng xã hội** | `social-media-specialist` · `social-media-auditer` · `social-campaign-holder` · `social-booking-specialist` |
| **Campaign đa kênh** | `campaign-holder` · `campaign-kpi-tree` · `message-architecture` |
| **Nội dung & hình ảnh** | `copywriter` · `designer` · `designer-aso` · `visualizer` · `art-director` · `brand-auditor` |
| **Chất lượng** | `the-evil` (phản biện) · `learning-loop` |
| **Vận hành** | `em-thu-ky` · `extractor` · `dynamic-link` · `skill-creator` |

> **`_shared/`** chứa thứ mọi skill dùng chung: cấu trúc báo cáo chuẩn, cách đọc tri thức dự án, hợp đồng lấy dữ liệu. Sửa ở đây ảnh hưởng toàn hệ thống.

### Hai cây skill

| Cây | Ai đọc | Ghi chú |
|---|---|---|
| `.claude/skills/` | Claude | Cây chính |
| `.agents/skills/` | Codex (trợ lý kỹ thuật) | Chỉ skill kỹ thuật dùng chung; đồng bộ bằng `scripts/sync_skills.py` |

Skill marketing/phân tích **chỉ sống ở `.claude/`** — Codex không thấy.

---

## 2. `agents/` — đơn vị chạy song song

Agent **không phải** entry point. Skill gọi chúng qua workflow khi cần xử lý nhiều đơn vị cùng lúc (nhiều thị trường, nhiều kênh, nhiều ảnh). Mỗi agent xử lý **đúng một đơn vị**, độc lập, trả dữ liệu có cấu trúc — không tự viết báo cáo, không hỏi người dùng.

| Agent | Fan-out của | Xử lý một |
|---|---|---|
| `ua-paid-ads-analyzer` · `ua-aso-analyzer` · `ua-attribution-analyzer` | UA Leader | thị trường × nền tảng |
| `per-growth-analyzer` · `per-monet-analyzer` · `performance-leader-synthesizer` | Performance | phạm vi phân tích |
| `social-content-auditor` · `social-csv-validator` · `social-content-analyzer` | Social Leader | kênh |
| `research-scout` | researcher | câu hỏi nghiên cứu |
| `source-extractor` | extractor | nguồn dữ liệu |
| `aso-screenshot-builder` · `creative-aesthetic-reviewer` · `creative-analyzer` · `meta-ads-creative-extractor` | Thiết kế / creative | ảnh hoặc video |

Quy ước đặt tên: [`rules/agent-naming.md`](rules/agent-naming.md) (có cổng chặn tự động).

---

## 3. `workflows/` — kịch bản nhiều bước

Workflow là **mã JavaScript** quyết định thứ tự chạy: cái gì song song, cái gì phải chờ, kết quả gộp thế nào. Dùng khi việc cần nhiều agent hoặc nhiều vòng.

| Workflow | Làm gì |
|---|---|
| `ua-specialist-fanout` · `paid-specialist-fanout` · `ua-attribution-fanout` · `aso-specialist-fanout` | Phân tích UA theo nhiều thị trường song song |
| `performance-specialist-fanout` | Phân tích sau cài đặt |
| `social-weekly-fanout` | Báo cáo social hằng tuần: audit → phân tích |
| `researcher-fanout` · `extractor-fanout` | Nghiên cứu / kéo dữ liệu nhiều nguồn |
| `campaign-holder-research-fanout` · `campaign-holder-leader-fanout` | Campaign đa kênh: nghiên cứu song song → 4 leader nhận brief song song |
| `aso-screenshot-fanout` · `aesthetic-review-fanout` · `meta-ads-creative-review` | Dựng và duyệt hình ảnh |
| `competitor-market-analysis` | Phân tích đối thủ theo thị trường |
| `the-evil` | Phản biện một báo cáo bằng nhiều góc độc lập — CHỈ chạy khi user gọi trực tiếp |
| `skill-eval` | Chấm điểm skill theo bộ tiêu chí |

Đây là tầng **sạch nhất** về mặt product-agnostic (6% file dính token) — chúng chỉ điều phối, không chứa tri thức sản phẩm.

> **Kiểm workflow KHÔNG dùng `node --check` trần.** File có `return` ở thân nên nó báo lỗi giả, còn lỗi escape trong chuỗi mẫu thì nó **không** báo — 12/17 workflow từng chết âm thầm nhiều tuần vì vậy. Cách đúng: bọc thân file trong một hàm async rồi `node --input-type=module --check`.

> **Workflow bị ngắt giữa chừng (hết hạn mức phiên, mất phiên): resume không phải lúc nào cũng rẻ.** `resumeFromRunId` chỉ trả kết quả có sẵn cho đoạn ĐẦU không đổi của chuỗi lời gọi `agent()`; một lời gọi bị sửa, chèn hoặc đổi thứ tự thì nó và mọi lời gọi SAU nó chạy lại thật, kể cả agent đã xong (tốn lại hạn mức). Thấy vậy thì dừng ngay (`TaskStop`), viết script tiếp nối chỉ gồm các bước còn lại và đưa kết quả trung gian vào bằng `args` (object hoặc mảng JSON thật, không phải chuỗi đã stringify; script workflow không đọc được đĩa, `Date.now()` và `Math.random()` bị chặn). Bước nào ghi đè file đầu ra thì cất bản sao trước khi chạy lại. (nguồn: ghi chú phiên làm việc 16/10/2026; kiểm lại 28/10/2026 với tài liệu workflow-authoring, mục Resume)

---

## 4. `rules/` — luật theo ngữ cảnh

Rule **tự nạp** khi Claude đụng file khớp glob khai trong chính rule đó. Cách này giữ `CLAUDE.md` gọn mà vẫn có chi tiết khi cần.

| Rule | Tự nạp khi đụng | Nội dung |
|---|---|---|
| `commands-cookbook.md` | `scripts/**`, `Raw Data/**` | Cú pháp từng lệnh + quy trình khi nhận dữ liệu mới |
| `portability-dev.md` | `scripts/`, `tools/`, `.mcp.json`, `setup.py` | Checklist "pull về là chạy" |
| `file-naming.md` | `Reports/` | Quy ước đặt tên |
| `agent-naming.md` | `.claude/agents/` | Quy ước tên agent |
| `aso-raw-data.md` | `Raw Data/UA/ASO/` | Cấu trúc dữ liệu ASO |
| `aso-store-push.md` | script đẩy store | Quy trình đẩy nội dung lên store |
| `ua-weekly-report.md` | `scripts/ua_weekly/**`, `products/*/Reports/UA/weekly/**` | Cấu trúc báo cáo tuần UA đã KHOÁ; nội dung tuần vào sổ ghi chú, không vào code |
| `ua-portfolio-report.md` | `scripts/ua_portfolio/**`, `Portfolio/Reports/Visual/_notes/ua-portfolio_*`, `Portfolio/Audited/ua-portfolio/**` | Luật khi sửa bộ dựng báo cáo DANH MỤC UA (cấp Manager/CMO) — khác báo cáo tuần |
| `email-report.md` | `scripts/email_report/**` | Chuẩn email báo cáo định kỳ (Paid Ads, In-app, Business): dựng → người nhận duyệt → gửi; người nhận theo vai; mỗi dòng chỉ so với lịch sử của chính nó |

> **Giới hạn đã biết:** rule chỉ tự nạp khi Claude **đọc** file khớp glob. Chạy script qua terminal thì không kích hoạt — nên guardrail quan trọng phải nằm ở `CLAUDE.md` hoặc hook, không nằm ở rule.

---

## 5. `settings.json` — hook (cổng chặn)

Hook là **cơ chế duy nhất** chạy tự động không phụ thuộc việc Claude có nhớ luật hay không. 22 script canh ở 6 thời điểm (30 lượt khai, vì một script có thể gác nhiều thời điểm):

| Thời điểm | Cổng | Chặn gì |
|---|---|---|
| Trước khi ghi file | `memory_redirect_guard` | Ghi memory vào máy local (`~/.claude/projects/*/memory/`) — chặn cứng, kèm bảng "điều gì → ghi ở đâu trong repo" (`config/memory_policy.json`) để sửa thẳng repo |
| | `agnostic_guard` | Đưa **thêm** token riêng sản phẩm vào tầng dùng chung |
| | `agent_name_guard` | Tên agent sai quy ước |
| | `policy_guard` | Luật khai báo trong `config/policy_rules.json` |
| | `report_lint` | Cấu trúc báo cáo sai chuẩn |
| Trước khi ghi hiện vật trực quan | `visualizer_gate_guard` | Dashboard/HTML không đi qua skill `visualizer` — canh cả ba tool ghi (Write/Edit/Artifact) **và** lệnh shell ghi thẳng .html; bộ dựng đã commit trong `scripts/`/`tools/` được miễn |
| | `ua_weekly_gate_guard` | Báo cáo tuần UA không dựng bằng bộ dựng khoá cứng `scripts/ua_weekly` |
| Trước lệnh terminal | `commit_hook_stamp` | Cổng đầu chuỗi: thấy lệnh `git commit` thì ghi dấu "hook đã thấy lệnh này" vào `.git/` (không chặn, không in). Tầng git dùng dấu đó để NHẮC khi commit đến từ phiên Claude Code CHƯA đi qua hook — thường vì cửa sổ mở ở thư mục CHA của repo, nơi hook và `CLAUDE.md` của repo không nạp |
| | `memory_redirect_guard` | Lệnh shell ghi vào thư mục memory local; và `git commit` khi memory local còn file chưa chuyển vào repo (bước chuyển chạy trước mỗi commit) — tính cả memory của phiên mở từ thư mục CHA/CON của repo và mọi worktree |
| | `bq_query_guard` | Truy vấn BigQuery ngoài registry (**tiêu tiền**) |
| | `google_ads_write_guard` | Mọi lệnh ghi lên Google Ads, trừ `google_ads_update.py` (chặn cứng) |
| | `aso_copy_lint_guard` | Đẩy nội dung ASO chưa qua lint |
| | `repo_consistency_guard` | Lúc `git commit`: tài liệu lệch thực tế · token tăng · con trỏ gãy mới · script gõ cứng đường dẫn dữ liệu · **đồ thị điều phối** (cạnh gãy giữa skill/workflow/agent) (mức CHẶN với lớp đã dọn, mức NHẮC với nợ tồn đọng). Quét ĐÚNG MỘT LẦN: khi tầng git đã nối (`.githooks/pre-commit` gọi `--scan`) cổng này nhường cho tầng git — quét trên index thật, kể cả `commit -a` — trừ khi lệnh bỏ qua hook git (`--no-verify`) |
| | `commit_message_guard` | Lúc `git commit`/`git push`: message rỗng nghĩa, thiếu thân, sai dạng `type(scope):`, `--no-verify` (chặn cứng) |
| | `shared_index_guard` | `git commit` không chỉ đích danh đường dẫn khi hàng đợi commit đang có nhiều file — nhiều session cùng thư mục thì dùng chung hàng đợi (mức NHẮC) |
| | `policy_guard` | Kéo data mới mà không qua Extractor (rule R4, danh sách puller ở `config/pull_tools.json`) |
| | `pull_redundancy_guard` | Kéo lại kỳ ĐÃ nằm đủ trên đĩa — dừng một lần kèm chỗ để + lệnh đọc bản có sẵn, chạy lại đúng lệnh đó là qua; bằng chứng yếu hơn chỉ nhắc; im trong agent fan-out và với nguồn không lấp lại được (luật ở `config/pull_redundancy.json`) |
| | `personal_branch_guard` | Commit/push khi phiên chưa khai identity; commit đang đứng `main`/nhánh khác (tự chuyển về nhánh cá nhân); push lên `main` hoặc nhánh người khác; nhánh cá nhân trên remote đã lệch (tự nhập nếu sạch, chặn nếu xung đột). Luật: `config/branch_policy.json` |
| | `git_pull_before_push_guard` | Push khi chưa `git pull` — chặn trước khi tạo diverge |
| Sau khi ghi file | `report_lint` | Soát lại cấu trúc báo cáo vừa ghi |
| Sau khi user trả lời câu hỏi | `session_identity` | Ghi câu trả lời của câu hỏi `Identity` (đối chiếu `config/team-roster.md`) vào `.git/session-identity.json` để các cổng nhánh biết nhánh cá nhân là gì |
| Sau lệnh terminal | `visualizer_gate_guard` | Lưới vét: lệnh vừa chạy sinh ra .html hiện vật mà không qua `visualizer` — bắt ca script dùng-một-lần, đường dẫn nằm trong script nên quét chữ lệnh không thấy |
| Đầu phiên | `setup.py --check` | Kiểm môi trường |
| Mỗi lượt chat | `act_first_reminder` | Nhắc luật hành vi |
| Mỗi lượt chat | `correction_capture_hook` | Thấy Leader chỉnh lại cách làm → nhắc Claude ghi bài học vào đúng nhà trong repo (chỉ nhắc, không chặn) |
| Cuối lượt | `artifact_read_audit` | Soát lại hiện vật đã đọc/xuất trong lượt |

**Bản đồ điều phối — bản máy dựng.** Bảng hook ở trên là tài liệu viết tay. `docs/orchestration-map.md` thì sinh tự động từ đĩa (`python scripts/orchestration_graph_lint.py --map`): nút là skill/workflow/agent có thật, cạnh là quan hệ ai-gọi-ai trích từ đường dẫn workflow trong tài liệu và `agentType` trong code. Dùng để đối chiếu — chỗ nào hai bản lệch nhau là chỗ tài liệu hoặc đường route đã cũ.

**Bốn hook ở tầng git (ngoài Claude Code):** `.githooks/commit-msg` và `.githooks/pre-push` gọi cùng validator `scripts/commit_message_lint.py`, nên commit gõ tay trong terminal/IDE cũng phải đạt cùng chuẩn message. `.githooks/pre-commit` chạy theo thứ tự, cổng rẻ trước: nhánh hiện tại (`personal_branch_guard`) · memory local chưa chuyển (`memory_redirect_guard`, chỉ nhắc) · phiên Claude Code chưa đi qua hook (`commit_hook_stamp`, chỉ nhắc) · khoá/token thật trong dòng THÊM, hoặc file khoá riêng (`.p8`/`.pem`/`.key`…) chưa khai ở sổ khoá (`secret_scan` — CHẶN; mật khẩu gán giá trị chỉ NHẮC và không in giá trị; chìa đã khai ở sổ khoá `.gitignore` thì bỏ qua; luật ở `config/secret_scan_policy.json`) · rồi mới tới quét nhất quán (`repo_consistency_guard --scan`, chạy ĐÚNG MỘT LẦN ở đây); `.githooks/pre-push` thêm cổng đích push (`personal_branch_guard`); KHÔNG có trần kích cỡ cho một commit hay một lần push, và KHÔNG có cổng nhắc/ép commit + push — đó là bước người dùng tự làm; `.githooks/pre-merge-commit` chỉ cho người duy trì gộp vào `main` (merge xung đột/`--no-commit` thì pre-commit đo phần người viết thêm so với kết quả tự gộp của git). Với các cổng gọi qua `run_gate` (nhánh, memory, dấu hook, quét bí mật, đích push) chỉ mã thoát 3 là CHẶN — cổng hỏng hạ tầng thì bị bỏ qua kèm cảnh báo, không khoá commit/push; riêng validator message (`commit_message_lint.py`) và phép quét nhất quán cuối `pre-commit` được gọi trực tiếp nên mọi mã khác 0 đều chặn. `setup.py` tự trỏ `core.hooksPath` và cấp quyền chạy cho mọi hook → không ai phải cài gì.

**Nhánh cá nhân + identity.** Identity hỏi đầu phiên (AskUserQuestion, header `Identity`) được hook PostToolUse ghi lại; từ đó commit tự về nhánh mang tên người đó (`LuongTD` → `luongtd`), push `main`/nhánh người khác bị chặn (chỉ người trong `protected_branch_maintainers` ở `config/branch_policy.json` (hiện: LuongTD) được đẩy/gộp vào `main`, không có biến lách — người khác đưa việc vào bằng pull request từ nhánh cá nhân rồi nhờ người duy trì gộp; đây là cổng phía máy, ép thật sự ở GitHub cần luật bảo vệ nhánh `main`). Hook không bắt được câu trả lời → `python scripts/session_identity.py set <Handle>`; máy chạy tự động dùng biến `MKT_IDENTITY`. **Không có memory local:** điều đáng nhớ để cải tiến repo/skill/quy trình thì sửa thẳng vào repo (bảng nhà ở `config/memory_policy.json`); Claude ghi vào `~/.claude/projects/*/memory/` bị chặn, và `git commit` bị chặn tới khi memory local còn sót đã được chuyển vào repo.

**Hai hạng cổng — NHẮC với CHẶN.** Cổng CHẶN (`report_lint`, `commit_message_guard`, `git_pull_before_push_guard`, `google_ads_write_guard`, `agent_name_guard`, `ua_weekly_gate_guard`, `visualizer_gate_guard`, và **phần mức-CHẶN** của `repo_consistency_guard`) từ chối lệnh: sai thì phải sửa, không có đường bấm Yes. Cổng NHẮC (`policy_guard`, `agnostic_guard`, `aso_copy_lint_guard`, `shared_index_guard`, `bq_query_guard`, và phần mức-NHẮC của `repo_consistency_guard`) mặc định **không hiện hộp thoại nữa** — lời nhắc đi thẳng vào context của Claude để Claude tự sửa hướng làm, vì bypass permissions không dập được hộp thoại của hook và mỗi lời nhắc lại thành một lần chặn tay người dùng. Công tắc: `config/hook_gates.json` (`keep_asking` vẫn giữ quyền hỏi cho `bq_query_guard` — BigQuery tính tiền theo byte quét). **`ask_mode` CHỈ áp cho hạng NHẮC** — cổng CHẶN đi qua `hook_gate.deny_payload()`, không đọc công tắc này. Trước 22/09/2026 cả hai hạng dùng chung một hàm, nên ở chế độ `auto_allow` mọi phát hiện mức CHẶN của `repo_consistency_guard` tụt xuống lời nhắc và chưa từng chặn được một commit nào. `pull_redundancy_guard` đứng một mình giữa hai hạng: nó CHẶN (một lần, thoát bằng cách chạy lại đúng lệnh đó) khi sổ độ phủ chứng minh kỳ đã có đủ, và chỉ NHẮC khi bằng chứng yếu hơn — cố tình **không** nối vào `keep_asking`, vì trong agent fan-out một hộp thoại là chặn cứng không ai gỡ được.

**Đổi hook = phải khởi động lại Claude Code.** Nhiều cổng cấu hình bằng JSON (`policy_rules.json`, `repo_consistency_checks.json`, `report_lint.json`) — thêm luật là thêm một object, không phải viết mã. Riêng chế độ hỏi/không-hỏi: `hook_gates.json`.

`settings.local.json` = quyền theo máy, **không commit**. Nhóm quyền dùng chung nằm trong `settings.json`.

---

## 6. `commands/` — lệnh gõ tay

| Lệnh | Làm gì |
|---|---|

---

## 7. Thêm sản phẩm mới vào repo

**Không sửa:** `skills/*/SKILL.md` + `references/` · `agents/` · `workflows/` · `rules/` · `commands/`.

**Có sửa:**

| Việc | Ở đâu |
|---|---|
| Context dự án cho campaign | `skills/social-campaign-holder/projects/<mã dự án>/` — copy từ `_template/` |
| Danh sách token cần canh | `config/agnostic_tokens.json` (ngoài thư mục này) |
| Quyền theo máy | `settings.local.json` — tự sinh, không commit |

Sau khi nhân bản: `python scripts/gen_skill_readme.py` để README từng skill khớp nội dung mới.

**Nếu buộc phải sửa một file trong `skills/`, `agents/`, `workflows/` để chạy cho sản phẩm mới** → đó là thiếu sót của engine, không phải việc của người nhân bản. Ghi lại và sửa engine để đọc từ khai báo.

---

## 8. Thêm skill mới

Dùng `skill-creator` (`/skill-creator` hoặc mô tả việc). Nó ép đúng ba luật:

1. Không hardcode tên sản phẩm / thị trường / đối thủ trong `SKILL.md` và `references/`.
2. Giá trị riêng dự án → `config/*.json` hoặc `knowledge-base/`, đọc lúc chạy.
3. Mô tả skill viết theo **vai trò**, không theo tên sản phẩm — vì mô tả chính là cơ chế tự-bật.

Sau khi tạo: `python scripts/gen_skill_readme.py --skill <tên>`.
