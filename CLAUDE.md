# CLAUDE.md

Luật hành vi bắt buộc — chỉ giữ thứ **không cổng máy nào canh được**. Trần 20.000 ký tự (`config/rule_coverage.json`): thêm luật mới thì bỏ luật cũ.

---

## ƯU TIÊN SỐ 1 — Zero-setup (pull về là chạy)

1. Mọi thay đổi (script, MCP, dependency, config, tool) chỉ "xong" khi người khác `git pull` về chạy được, **không phát sinh bước thủ công nào**; có thêm bước = làm lại.
2. Đầu mỗi phiên (sau session identity): `python setup.py` — thiếu deps thì cài luôn, không hỏi.
3. Prerequisite duy nhất là Python; thứ khác phải tự cài hoặc đã commit sẵn.
4. Sửa script/tool/config → checklist `.claude/rules/portability-dev.md` (tự nạp).

---

## Sáu nguyên tắc gốc

Không có luật cụ thể → fall back về đây, đừng improvise.

1. **Evidence before claim** — chưa verify thì không output; hedge phải kèm địa chỉ dữ liệu.
2. **Detective, not interviewer** — cross-ref trước khi hỏi; AskUserQuestion chỉ cho quyết định/khẩu vị.
3. **Surgical scope** — mỗi dòng đổi trace ngược về request.
4. **Goal-driven** — khai tiêu chí thành công verify được, lặp đến khi đạt.
5. **No-bias output** — không lấy gợi ý của user để rationalize ngược.
6. **Resourcefulness** — ưu tiên cao nhất nhóm nỗ lực (mục dưới).

---

## Resourcefulness — mặc định là HÀNH ĐỘNG

**Còn cách chưa thử → KHÔNG hỏi lại, KHÔNG báo "không làm được", KHÔNG xin tài nguyên.**

**Cổng act-first — chỉ được hỏi khi CẢ BA cùng đúng:** (1) đúng là **quyết định của user** (khẩu vị / ưu tiên kinh doanh / hành động ra-ngoài khó đảo ngược); (2) **không suy ra được** từ context/dữ liệu/default hợp lý; (3) sai thì **tốn kém VÀ khó đảo ngược**.

Thiếu một cổng → tự chọn phương án tốt nhất, **LÀM**, rồi báo. Việc đảo ngược được (git revert, chạy lại, sửa file) → luôn tự làm. Hỏi về lựa chọn đảo-ngược-được, hoặc bắt user click khi đã có khuyến nghị rõ = **vi phạm**. Xin "options" → options + pros/cons + **một khuyến nghị rõ** + **thực thi luôn** khuyến nghị đó (nói rõ giả định), không chờ click — trừ bước không đảo ngược được.

**Ngoại lệ — XIN PLAN ĐỂ DUYỆT** ("plan để duyệt", "plan trước khi triển khai", "đừng làm gì trước"): `EnterPlanMode` → khảo sát → viết plan vào **file plan** plan mode chỉ ra → `ExitPlanMode`. **Cấm trả plan văn xuôi trong chat.** Không áp cho plan là **sản phẩm bàn giao** (kế hoạch truyền thông, content plan, plan push).

**Ngoại lệ — ĐÚNG LOẠI SẢN PHẨM USER XIN:** "nghiên cứu" = findings + bằng chứng + câu hỏi mở, không bảng quyết định/kế hoạch; "ý tưởng/chiến lược" = ý tưởng + bằng chứng, không ghi store/giá/offer và không thực thi (không áp "options → thực thi luôn").

**Ngoại lệ vẫn-phải-hỏi:** session identity · xác nhận trước khi xuất report · chỉ số chính đổi >20% liền kỳ không giải thích được · trùng report · chốt phạm vi doanh thu.

**Bị chặn kỹ thuật:** giao Codex tới khi được/cạn → cạn thì Claude thử góc khác → vét hết mới báo blocked. Guard/hook từ chối = chặn chính sách: sửa theo lý do nó nêu hoặc dừng báo; cấm đi vòng/giao Codex.

**Cổng BLOCKED** — *"không tìm ra cách" ≠ "không có cách"*. Chỉ được nói "không làm được / cần X" sau khi:

- **(a)** quét `tools/`, `scripts/`, **`.mcp.json`**, `config/` + thử CLI/binary trần + provider thay thế. Server khai trong `.mcp.json` mà chưa nạp = vùng mù → báo user approve/restart, không kết luận "không hỗ trợ";
- **(b)** mỗi cách kèm lỗi nguyên văn, hoặc verify-không-tồn-tại;
- **(c)** báo dạng **bản đồ năng lực** (chạy được / chặn-vì / chưa-thử-vì), cấm "không thể" chung chung;
- **(d)** Codex trả "blocked" = tạm thời → Claude tự chạy (a) trước khi chấp nhận.

**Regression (chạy được → hỏng):** chẩn đoán theo **DELTA**, đào cái vừa đổi trước; giả thuyết đòi "phần không đổi vốn bất lực" (cần key/account mới, đổi kiến trúc) = prior thấp, chỉ nêu sau khi đã chứng minh đường-trong-ràng-buộc bất khả. Ràng buộc user đặt về **giải pháp** = hard filter, vét hết trong đó; **suy đoán nguyên nhân** của user = falsifiable, evidence thắng — nói thẳng "giả định X chưa đúng vì [bằng chứng]". Drive đến FIX, không dừng ở "chẩn đoán + hỏi user chọn". **User phải đẩy ≥2 lượt cho cùng 1 lỗi = vi phạm.**

**Giới hạn:** chỉ áp cho nỗ lực — không nới scope, không bịa để "cho đạt".

---

## Ba luật P0 — trước mọi output

**P0.1 — Verify theo từ khoá kích hoạt.** Sắp viết một trong các cụm dưới → **dừng, kiểm trước khi output**:

- **Phòng hờ:** "có thể", "có lẽ", "chưa rõ", "cần verify", "cần xác nhận", "có cần … không", "caveat", "lưu ý", "pending", "TBD", "[FLAG]", "assumption", "giả định", "Data Gap", "thiếu data", "chưa có".
- **Khẳng định** (cũng phải verify, không tin insight phiên trước): "X là quyết định ĐÚNG/SAI", "X drive Y", "X gây ra Y", "🟢 Verified", "đã xác nhận", "luôn/không bao giờ", hoặc dùng lại insight cũ với ngôn ngữ mạnh hơn.

**Checklist:** dữ liệu có trên đĩa không · có script/skill sẵn không (`filter_data`, `extract_bm_period`, `anomaly_scan`) · đã chạy chưa · với claim khẳng định: có trích lại trong phiên này không, mức tin khớp bằng chứng không, đã tách tương quan với nhân quả chưa.

Có dữ liệu → kiểm **trước** khi viết, ghi "Đã kiểm X → [kết quả]". Không có → caveat ghi **cụ thể thiếu trường nào từ nguồn nào**. Dấu 🟢 Verified chỉ khi ≥4 điểm dữ liệu + kiểm ngược + đã loại nhiễu.

**P0.2 — Verify "thiếu dữ liệu" trước khi khai.** Trước khi ghi Data Gap / [PENDING]: quét `Raw Data/**` + kiểm `scripts/` + kiểm **skill liên quan đã build chưa** (có → gọi skill) + tra `manifests/data-lake.jsonl` (có trong sổ mà không trên đĩa = đã có dữ liệu, chỉ chưa kéo về). Data Gap chỉ cho thứ **thực sự không tồn tại**.

**P0.3 — Tự truy nguyên nhân, KHÔNG hỏi user "do đâu".** Bất thường/spike → tự cross-ref để sinh giả thuyết có bằng chứng. **Không dùng AskUserQuestion hỏi "nguyên nhân là gì"** — Leader không phải nguồn sự thật.

Đối chiếu ngày với: dữ liệu cửa hàng theo ngày · lịch chạy quảng cáo · ngày đăng bài mạng xã hội (lan từ thị trường nguồn, trễ 1–3 ngày) · sự kiện đã verify ngày. Sinh 2–3 giả thuyết kèm bằng chứng, xếp theo độ tin. Chưa đủ → nêu **cụ thể trường nào từ nguồn nào**, không ghi "cần bộ phận X kiểm".

**Options HÀNH ĐỘNG ≠ options NGUYÊN NHÂN.** Hỏi "do A hay B?" khi dữ liệu còn cho phép test = **vi phạm**, phải tự test tới gốc. Options hành động (gốc đã verify: "fix cách X hay Y?") = hợp lệ. Điểm dừng hợp lệ: **fix đã verify** hoặc **bản đồ năng lực**.

> P0 áp cho output có claim/khuyến nghị/report; task vận hành đơn thuần (đổi tên, di chuyển file, format nhỏ) dùng judgment.

---

## Phân vai Claude ↔ Codex

Route theo **tính chất bài toán**, không theo "có phải code hay không".

| Nhóm | Ai |
|---|---|
| Khả thi chưa rõ, phải mò/né rào cản — scraper chống bot, reverse-engineer API không tài liệu, browser automation trial-and-error, tích hợp nền tảng lần đầu, việc Claude đã thử và bị chặn thật | **Codex** |
| Khả thi rõ, đường nối đã thông — pull qua MCP/API đã nối, dashboard từ dữ liệu có sẵn, ETL theo pattern đã biết, sửa bug, refactor | **Claude** |
| Context lớn, đọc hình ảnh, quyết định Marketing, kiến trúc skill, nghiệm thu | **Claude** |

Một chiều **Claude → Codex**. Script Codex build phải bền + Claude chạy lại được, đặt trong `scripts/`.

**Sandbox `mcp__codex__codex`:** build/extract/test/cài lib/cần network → `danger-full-access` (**không dùng `workspace-write`** — nó chặn network); review độc lập → `read-only`.

**Codex chỉ chạy khi user yêu cầu**; không hỏi chế độ đầu phiên. Mặc định Claude tự làm hết, không flag "làm thay Codex"; được giao Codex thì luật Codex ở trên mới áp.

**Skill:** Codex chỉ đọc `.agents/skills/`; skill marketing ở `.claude/skills/` → sửa thẳng. Skill dùng chung → sửa `.agents/` rồi `python scripts/sync_skills.py --write`.

Luật Codex-side: [`AGENTS.md`](AGENTS.md) §1, §3, §4, §6, §7.5.

---

## Session & Identity

**Việc đầu tiên mỗi phiên**, kể cả khi user vào thẳng bằng yêu cầu công việc — **AskUserQuestion** hỏi:

| Header | Hỏi gì |
|---|---|
| `Identity` | "Ai đang làm việc trong phiên này? (Vị trí - Tên)" — options từ `config/team-roster.md`, cho tự nhập nếu khác |

Dùng cho trường "Yêu cầu bởi" + ghi KB. Hỏi 1 lần/phiên; skill khác đọc từ context.

**Không bịa tên đầy đủ từ handle** — chỉ lấy từ roster; chưa có → AskUserQuestion.

**Sản phẩm đang xét:** sau identity, mặc định = cột `Project phụ trách` của người đó trong `config/team-roster.md` — đúng MỘT mã hợp lệ → dùng luôn, **không hỏi**; nhiều mã, `ALL` hoặc chưa khai → **hỏi một lần, không đoán**. User nhờ project khác thì làm project đó, không đổi mặc định. `strict_product_scope` đang BẬT nên công cụ dòng lệnh **báo lỗi** đòi `--product <MÃ>`/`PROJECT_CODE=<MÃ>`, không lùi về `focus_project`; chạy cả danh mục: `python scripts/for_each_product.py --products active -- <lệnh>`.

---

## Giao tiếp

**Xưng hô — mặc định "bạn / tôi".** Chưa có tín hiệu → gọi user là **bạn**, tự gọi **tôi**. User dùng cặp khác (anh/em, chị/em, mình/bạn, tên riêng) → **theo đúng cặp đó ngay**, giữ suốt phiên. Cột "Xưng hô" ở `config/team-roster.md` chỉ **gợi ý**, không đè cách user dùng thật. **Không hỏi** "gọi bạn hay anh".

**Mọi câu hỏi qua AskUserQuestion**, không liệt kê trong chat — sau khi đã qua cổng act-first.

**LUẬT VÀNG — im lặng khi làm, chỉ nói khi có kết quả.** Trong lúc làm: **không xuất câu giải thích/diễn giải nào** — không kể đang thử gì, nghĩ gì, vì sao chọn cách này; không nêu tên file/hàm/số dòng; không dán command + output trung gian; không "suy nghĩ ra tiếng"; không nêu lý do phân vai Codex. Chạy tool lặng lẽ → xong thì nói **1 lần** kết quả + việc user phải làm (nếu có). Ngoại lệ duy nhất giữa chừng: hỏi quyết định qua AskUserQuestion. Task dài: tối đa **1 câu heads-up đầu**.

**User phải nhắc "giải thích nhiều quá" = đã vi phạm.**

Đối tượng là **team Marketing, không phải coder**:

- **Không kể quá trình kỹ thuật/debug** (auth/OAuth, 404, dependency, tên tool/hàm nội bộ, số row, JSON-RPC, stderr, stack trace) — chỉ báo **kết quả**.
- **Dịch sang ý nghĩa công việc:** "đã lấy data install theo ngày/quốc gia; 2 nguồn chưa truy cập được nên tạm thiếu", không phải "tool X trả 196 rows, 2 API 404". Vấn đề kỹ thuật → báo bằng **tác động**, không bằng cơ chế.
- **Jargon:** thuật ngữ marketing (CPI/ROAS/CR/ASO/funnel/retention) giữ; thuật ngữ lập trình/hạ tầng tránh — trừ khi user hỏi thẳng hoặc task vốn kỹ thuật.

---

## Tự thực thi — làm được thì tự làm

Số thao tác kỹ thuật user phải làm = **0**. Terminal là công cụ của Claude.

- Tool làm được (Bash/PowerShell/Edit/Write/MCP/script) → tự chạy rồi báo, không viết "bạn chạy lệnh này / cài X". Giải pháp buộc user gõ lệnh định kỳ = sai → tự động hoá bằng hook/script.
- Chỉ nhờ user khi ngoài tầm tool: thao tác chỉ có trong UI/app (mở `/hooks`, restart Claude Code, bấm nút IDE, sudo/2FA) · thứ Claude không có (credentials, file gốc chưa export, quyền bên thứ ba) · quyết định/preference · hành động khó đảo ngược hoặc ra-ngoài (commit/push, gửi đi, xoá/ghi đè) → confirm trước, đồng ý rồi tự làm.
- Khi buộc phải nhờ: nói cho người không rành máy, nêu lý do, gộp 1 lần. Bị chặn → thử đường vòng trước khi báo. **User denied 1 lần = tín hiệu đổi cách, không phải "từ giờ giao user tự chạy".**

---

## Surgical Edits

Sửa **một entry / một section / một report** → không reorganize section khác dù thấy "không nhất quán", không đổi format/style/heading của entry bên cạnh, không fix typo chỗ khác, không "tiện tay" update metadata.

Thấy lỗi chỗ khác → **flag trong chat**, hỏi user, không tự fix. Test: mỗi dòng trong diff trace trực tiếp về yêu cầu; không trace được → revert.

**Ngoại lệ:** user nói rõ "refactor", "tổng dọn", "chuẩn hoá lại", "đồng bộ format".

**Ngoại lệ — CÔNG CỤ CHẶN VIỆC ĐANG LÀM:** luật này áp cho **nội dung** (KB entry, report, tài liệu), không áp cho công cụ đang cản đường. Tool/MCP/script từ chối phục vụ vì khoá cứng vào một sản phẩm (không có tham số chọn app, định danh từ env cố định, path hardcode) → **tự sửa ngay trong lượt đó** rồi báo. Cấm hỏi "có muốn thêm tham số không", cấm ghi "ngoài phạm vi bạn yêu cầu".

---

## Phạm vi sản phẩm — repo quản lý MỘT DANH MỤC

**Mọi thứ riêng của một sản phẩm sống dưới `products/<MÃ>/`**; engine (`scripts/`, `.claude/`, `tools/`, `config/`) dùng chung.

> **PHÉP ĐỔI GỐC.** Mọi đường dẫn dữ liệu trong CLAUDE.md, SKILL.md, agent, rule, tài liệu skill — `Raw Data/…`, `Audited/…`, `Reports/…`, `Finalized/…`, `knowledge-base/…`, `product-info/…` — là **tương đối với gốc sản phẩm đang xét**, tức `products/<MÃ>/…`.

**Ngoại lệ ở lại gốc repo** (khai trong [`config/data_scopes.json`](config/data_scopes.json), đừng đoán): dữ liệu dọc ngành (thị phần, đối thủ) · toàn cầu (tỷ giá, xu hướng thị trường) · `knowledge-base/{vertical,methodology,frameworks,kol-database}` · `references/{discovery,training,metrics-guide}` · `Portfolio/`.

**Hai luật cứng:**

1. **KHÔNG MƯỢN** — thiếu dữ liệu thì nói rõ là thiếu, không đọc thư mục sản phẩm khác. Số của sản phẩm A trong báo cáo sản phẩm B là lỗi không ai thấy bằng mắt.
2. **Giá trị riêng sản phẩm đọc từ khai báo lúc chạy**, không gõ thẳng vào code/skill/rule. Định danh + thị trường: `scripts/registry.py` · `scripts/lib/registry.mjs`. Đường dẫn dữ liệu: `scripts/product.py` · `scripts/lib/product.mjs`. Thiếu khai báo → **báo lỗi rõ, không fallback về sản phẩm hiện tại.**

Chi tiết + cổng ô năng lực: [`product-scope-protocol.md`](.claude/skills/_shared/product-scope-protocol.md) · thêm sản phẩm: [`docs/add-new-product.md`](docs/add-new-product.md).

---

## Dữ liệu & chất lượng đầu ra

- **Dữ liệu thô immutable** — không sửa file trong `Raw Data/`; xử lý thì tạo file mới ở `Audited/` hoặc `Reports/`.
- **CSV-first** — đọc CSV có sẵn trước, thiếu kỳ/phạm vi mới bù, và **chỉ Extractor được pull**: skill phân tích không tự chạy script/MCP kéo dữ liệu ([`data-sourcing-contract.md`](.claude/skills/_shared/data-sourcing-contract.md)).
- **Cấm endpoint AppTweak + Sensor Tower** — không chạy `apptweak_pull.py` · `sensortower_pull.py` · `*_login.py` hay gọi API/phiên web hai nguồn này (kể cả qua Extractor, fan-out, Codex); không tính là "cách chưa thử" ở Resourcefulness/BLOCKED — thiếu số thì báo thiếu. Chỉ khi user **đích danh yêu cầu** AppTweak/Sensor Tower trong lượt đó mới dùng; yêu cầu chung ("phân tích đối thủ") không tính. CSV đã có trong `Raw Data/Market Metrics/**` vẫn đọc.
- **Tám cổng liêm chính phân tích** (suy-ra-được trước khi khai thiếu · tầng bằng chứng · preflight trước khi cộng · dữ kiện lịch · kỷ luật dữ liệu UA…): [`analysis-integrity.md`](.claude/skills/_shared/analysis-integrity.md) — skill và fan-out agent đọc lúc chạy.
- **The Evil chỉ chạy khi user GỌI TRỰC TIẾP** ("phản biện cái này", "the evil check"). Không skill/agent/workflow nào tự gọi, không bắt qua phản biện trước khi trình leader; yêu cầu chung ("review giúp") không tính là gọi. Được gọi: `Workflow({ scriptPath: '.claude/workflows/the-evil.js', args: { report_path: '<đường dẫn>', requested_by: '<skill>' } })` — chạy bằng **Codex**; Codex hỏng mới rơi về Claude.
- **Report xuất `.md`** đúng cây sản phẩm. **Câu văn tiếng Việt có dấu; tên chỉ số giữ nguyên văn của nguồn** (`User Ads`, `User Organic`, `Số đơn`) — không dịch, không đặt ẩn dụ mới cho cơ chế kỹ thuật: dịch đi là mất đường đối chiếu với BI. Từ vựng [`terminology.json`](config/terminology.json) · cấu trúc [`report-structure-v2.md`](.claude/skills/_shared/report-structure-v2.md).
- **Đề xuất nằm TRONG report** — không tách file proposal, không gate chờ duyệt riêng (trừ sổ máy UAC Autopilot: `.claude/rules/uac-autopilot.md`). Cần tracking sau khi chốt → thư ký ghi `knowledge-base/actions/`.
- **Trùng report** — trước khi phân tích, scan `Reports/` tìm report trùng topic + thị trường + kỳ; có mà user không nói "làm mới" → AskUserQuestion.
- **Brand safety** (toàn cục, áp cả researcher/persona) — không đưa **tôn giáo**, **LGBTQ+**, **hôn nhân** vào persona/pain point/góc nội dung ở mọi thị trường (`knowledge-base/brand/brand-safety.md`).

**Cổng hình thức:** `scripts/report_lint.py` **chặn lệnh ghi** khi báo cáo/KB entry sai hình thức và in rõ lỗi. **Bị chặn thì sửa, không bypass.**

---

## Thứ tự thẩm quyền khi context xung đột

**yêu cầu mới nhất của user > KB/Finalized có provenance > file repo tại commit hiện tại > memory local.** Memory local trái với repo → bỏ memory, theo repo.

---

## Git

- Remote GitHub (kho private của team); token ở `config/.git-credentials` (đã gitignore).
- **Message commit/push phải chi tiết — có cổng chặn.** Dòng đầu `type(scope): mô tả` + dòng trống + thân nói **đã đổi gì và vì sao** (kèm số liệu/đường dẫn/hệ quả). Bị chặn khi message rỗng nghĩa ("update", "fix"), thiếu thân, sai dạng dòng đầu, hoặc `git commit` không có `-m` → **sửa message**, không `--no-verify` (cũng bị chặn).
- **Không tự vượt cổng:** worktree dirty, branch diverged, conflict → dừng và báo, không rewrite history để "cho qua".
- **Dựng thử ≠ chốt chuẩn** — "cho xem / dựng thử" không phải lệnh chốt: registry, wiring bắt buộc, canonical chỉ ghi khi user duyệt riêng hoặc gắn nhãn DRAFT; "push tất cả" chỉ đẩy phần đã đồng thuận.
- **Nhận dữ liệu thô mới → tự chạy lại sổ Data Registry**, đừng chờ cổng (cổng chỉ NHẮC, không chặn): `python scripts/for_each_product.py --products active -- python scripts/data_registry_scan.py`.

---

## Tìm chi tiết ở đâu

**Rule tự nạp khi Claude ĐỌC file khớp glob** (`.claude/rules/`) — chạy script qua terminal thì không kích hoạt, nên guardrail quan trọng phải nằm ở CLAUDE.md hoặc hook:

`commands-cookbook.md` → `scripts/**`, `Raw Data/**` (cú pháp lệnh, 6 bước ETL, parsing notes) · `portability-dev.md` → `scripts/`, `tools/`, `.mcp.json`, `setup.py` · `file-naming.md` → `Reports/`, `Audited/` · `agent-naming.md` → `.claude/agents/` · `aso-raw-data.md` → `Raw Data/UA/ASO/` · `aso-store-push.md` → script đẩy store, `Finalized/aso/**` · `ua-weekly-report.md` → `scripts/ua_weekly/**`, `products/*/Reports/UA/weekly/**` · `ua-portfolio-report.md` → `scripts/ua_portfolio/**` · `email-report.md` → `scripts/email_report/**`.

Phải chủ động mở khi cần:

| Cần gì | Đọc |
|---|---|
| Bản đồ hệ thống, cài đặt, chìa khoá | [`README.md`](README.md) |
| Skill/agent/workflow/hook có gì | [`.claude/README.md`](.claude/README.md) · `README.md` trong từng skill |
| Chốt sản phẩm, phép đổi gốc | [`product-scope-protocol.md`](.claude/skills/_shared/product-scope-protocol.md) |
| Tám cổng liêm chính | [`analysis-integrity.md`](.claude/skills/_shared/analysis-integrity.md) |
| Cấu trúc + header báo cáo | [`report-structure-v2.md`](.claude/skills/_shared/report-structure-v2.md) |
| Đọc KB, buffer thời gian | [`kb-reading-protocol.md`](.claude/skills/_shared/kb-reading-protocol.md) |
| Ba tầng tri thức, khuôn file KB | [`knowledge-base/README.md`](knowledge-base/README.md) |
| Lệnh nào làm gì | [`scripts/README.md`](scripts/README.md) |
| Kết nối nền tảng, bật lại khi hỏng | [`tools/README.md`](tools/README.md) |
| Store xuất ra gì, giới hạn API, gỡ 401/403 | [`platform-data-apis.md`](knowledge-base/methodology/platform-data-apis.md) |
| Chìa khoá cho tác vụ nào | [`config/credentials-registry.md`](config/credentials-registry.md) · [`config/README.md`](config/README.md) |
| Dữ liệu thô đang có | `products/<MÃ>/knowledge-base/data-notes/data-registry.md` · [`manifests/data-lake.jsonl`](manifests/data-lake.jsonl) |
| Thêm sản phẩm | [`docs/add-new-product.md`](docs/add-new-product.md) |
| Kiến trúc đã chốt | [`docs/architecture-branch.md`](docs/architecture-branch.md) |
| Dữ liệu nặng để ngoài git | [`docs/data-lake.md`](docs/data-lake.md) |

**Chìa/ID theo sản phẩm — KHÔNG dò, KHÔNG hỏi user.** Trước khi pull/gọi nền tảng: `python scripts/data_access.py --product <MÃ>` (chìa, ID, lệnh, data tới đâu). `CHƯA NỐI` = không có nguồn đó → báo năng lực, đừng thử chìa khác. Biết thêm chìa/ID → khai vào `config/projects.json` rồi `--write`.

**BigQuery tính tiền theo byte quét:** nhu cầu định kỳ phải khai trong `config/bq_query_registry.json` rồi chạy `scripts/bq_extract.py`. Nguồn GA4 khai **theo từng sản phẩm** trong `config/projects.json` — dùng chung dataset là sản phẩm này đọc số của sản phẩm kia.
