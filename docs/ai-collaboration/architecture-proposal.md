# AI Collaboration Architecture Proposal — Mazii Strategy

> **Loại:** Architecture Decision (Phase AUDIT READ-ONLY)
> **Report Date:** 20/06/2026 | **Phân tích bởi:** Claude Opus 4.8 (Marketing Decision Engine / AI Architecture Coordinator)
> **Yêu cầu bởi:** Leader MKT - LuongTD
> **Revision:** **Rev 2 — Execution-Ready (D9–D20)** (20/06/2026). Rev 1 = Codex discovery correction. Rev 0 = initial audit.
> **Trạng thái:** ✅ **APPROVED FOR AUTONOMOUS IMPLEMENTATION** (local reversible) — 20/06/2026, authorized by Leader MKT - LuongTD. External / credential / Git-history / push actions vẫn cần approval riêng.
> **Nguồn dữ liệu:** AGENTS.md, CLAUDE.md, `.claude/skills` (27), `.agents/skills` (26+_shared), `.codex/skills` (28), `.claude/workflows` (4), `.mcp.json` (local + parent `d:/eUp/Mazii`), `tools/*/src/index.ts` (4), `build.py`, `.gitignore`, `config/` (chỉ tên file tracked) + fan-out audit 34 agent + verify discovery qua tài liệu chính thức OpenAI Codex.
> **Phạm vi Rev 1:** CHỈ sửa file này. Không migration, không sửa skill/workflow/MCP/AGENTS.md/CLAUDE.md, không commit/push, không gọi Codex, không migrate credential, không in secret.

---

## 0. Trạng thái repo (task #1)

| Mục | Kết quả |
|-----|---------|
| Git root | `D:/eUp/Mazii/mazii-strategy` |
| Branch | `luongtd` |
| Dirty worktree | **1 file:** ` M .claude/settings.local.json` (chỉ append allowlist research) |
| `docs/` | Tạo mới ở phiên audit để chứa file này (deliverable duy nhất được ghi) |

---

## Rev 1 — Codex Skill Discovery Correction

### R1.1 — Claim đã sửa

| # | Claim SAI ở Rev 0 | Sự thật (đã verify) |
|---|-------------------|---------------------|
| C1 | "Codex đọc skill từ `.codex/skills`." | **SAI.** `.codex/skills` **không phải** repository discovery location theo tài liệu Codex. Codex đọc repo skill từ **`.agents/skills`** (quét từ `$CWD` lên tới repo root), rồi `$HOME/.agents/skills`, `/etc/codex/skills`, và bundled system skills. |
| C2 | "`.gitignore` whitelist `.codex/skills/` ⇒ Codex discovery." | **Reasoning vô hiệu.** Việc một thư mục được commit không chứng minh runtime discovery. Bị loại làm bằng chứng. |
| C3 | "`agents/openai.yaml` nằm trong `.codex` ⇒ Codex dùng cây `.codex`." | **Reasoning vô hiệu.** `agents/openai.yaml` là file **tùy chọn nằm BÊN TRONG một skill chuẩn** (UI metadata / invocation policy / tool deps). Nó thuộc `.agents/skills/<skill>/agents/openai.yaml`, không phải bằng chứng cho cây `.codex`. |
| C4 | "Generator cần sinh cả `.claude/skills` lẫn `.codex/skills`." | **SAI.** Generator chỉ sinh **`.claude/skills`** (adapter cho Claude Code). `.agents/skills` được Codex đọc trực tiếp. Không sinh `.codex/skills`; cây này thành **legacy migration source**, không phải target lâu dài. |
| C5 | "Codex CLI cũng đọc thư mục skill của Claude Code (`.claude/skills`)." | **CHƯA xác minh — KHÔNG dùng làm bằng chứng.** Claim này xuất hiện trong **blog cộng đồng** (fsck.com, agentskills) chứ **không** có trong trang chính thức `developers.openai.com/codex/skills`. Xử lý như **runtime diagnostic** (verify P0.3 → D10), KHÔNG đưa vào kiến trúc nền tảng. |

### R1.2 — Nguồn chính thức dùng để xác minh

- **Trang chính thức:** [Agent Skills — Codex | OpenAI Developers](https://developers.openai.com/codex/skills) (fetch trực tiếp). Nội dung trang: repo skills = `.agents/skills` quét `$CWD` → repo root; user = `$HOME/.agents/skills`; admin = `/etc/codex/skills`; system = bundled. `SKILL.md` bắt buộc có `name` + `description`. `agents/openai.yaml` là tùy chọn để cấu hình UI metadata / invocation policy / tool deps. **Trang này KHÔNG nhắc `.claude/skills` hay Claude Code.**
- **Phân biệt "không discover vì mở workspace cha" vs "không hỗ trợ `.agents`":** Codex quét từ `$CWD` **đi lên** tới repo root. Nếu Codex được khởi chạy với cwd = `d:\eUp\Mazii` (workspace cha), thì `d:\eUp\Mazii\mazii-strategy\.agents\skills` (cây con) **sẽ không được discover** — vì discovery đi lên, không đi xuống. Đây trùng đúng yêu cầu AGENTS.md §2 ("nếu session mở ở `D:\eUp\Mazii`, chuyển working dir vào `mazii-strategy` trước"). ⇒ Discovery `.agents/skills` chỉ hoạt động khi Codex chạy với **cwd bên trong `mazii-strategy`**.
- **Diagnostic local:** `codex` CLI không nằm trên PATH của shell hiện tại (chỉ có `codex.exe` Windows tại path trong parent `.mcp.json`). Vì không được "gọi Codex" trong phase này, **không** chạy agent CLI; lấy tài liệu chính thức làm nguồn xác minh chính. Verify runtime trực tiếp được lên lịch ở **P0.3** (read-only, đúng Git root).

### R1.3 — Quyết định của Anh đã ghi nhận (D1–D8)

| ID | Quyết định | Ghi nhận |
|----|-----------|----------|
| **D1** | **Revised Option B:** `.agents` canonical + Codex direct discovery + `.claude` adapter/mirror + **không** duy trì `.codex/skills` lâu dài. Không 3 full tree sau migration. Không MCP Codex→Claude. | ✅ Áp dụng toàn proposal |
| **D2** | Promote nội dung mới hơn từ `.claude` vào `.agents` **sau semantic comparison** (không theo timestamp). | ✅ §7 P0.4 + P1 |
| **D3** | **Secrets — đích dài hạn:** env/secret injection + rotate + gỡ khỏi Git/history. **Foundation chỉ LẬP PLAN**, không xoá/rotate/rewrite/làm gãy MCP. "Giữ key trong private repo" **không còn** là target architecture hợp lệ. | ✅ §7 P3 (plan-only) |
| **D4** | Sửa active runtime ghost path `d:\mazii-strategy`. Liệt kê chính xác file/line/loại/replacement. **Không** đưa AGENTS.md vào nếu file không chứa runtime ghost path. | ✅ §7 P0.2 (AGENTS.md **không** trong list — đã verify) |
| **D5** | **gpt-bridge:** decommission dài hạn (trùng Codex MCP + data-egress/auth risk). Foundation: chỉ audit + đánh dấu deprecated, chưa xoá nếu còn consumer. | ✅ §7 P3 |
| **D6** | **Legacy skills chưa archive** (`growth-strategist`, `in-app-marketing-specialist`, `monetization-specialist`, 4 `.skill` root). Phải làm **compatibility matrix** trước. | ✅ §7 P1 gate + §9 |
| **D7** | Codex discovery = official `.agents/skills`. Verify runtime nếu cần. | ✅ R1.1/R1.2 |
| **D8** | Pilot: `social-media-leader` + `social-media-auditer` + `tiktok-post-analysis`, theo Revised Option B (không sinh `.codex/skills`). | ✅ §7 P0.4 |

### R1.4 — Revised Architecture Diagram

```
                        ┌──────────────────────────────────────────────┐
                        │   .agents/skills/<skill>/     [CANONICAL]      │
                        │     SKILL.md (name+description + nội dung)      │
                        │     references/  scripts/  assets/             │
                        │     agents/openai.yaml   (tùy chọn, Codex-only)│
                        │   line-ending: chuẩn hoá qua .gitattributes    │
                        └───────┬──────────────────────────────┬─────────┘
            scripts/sync_skills.py│  (generate, 1 chiều)        │ đọc trực tiếp
            (.agents → .claude)   ▼                             ▼
        ┌─────────────────────────────────┐         ┌───────────────────────────────┐
        │  .claude/skills/   [GENERATED]   │         │   CODEX CLI  đọc:               │
        │  Claude adapter (Skill tool,     │         │   $CWD/.agents/skills (→ root)  │
        │  AskUserQuestion, Workflow tool) │         │   $HOME/.agents/skills          │
        │  ◄── đọc bởi CLAUDE CODE          │         │   /etc/codex/skills · bundled   │
        └─────────────────────────────────┘         │   (cwd PHẢI trong mazii-strategy)│
                                                     └───────────────────────────────┘
   .claude/workflows/   = Claude-only orchestration (KHÔNG sinh, KHÔNG vào .agents)
   .codex/config.toml   = Codex project config (giữ)
   .codex/skills/        = LEGACY migration source (decommission sau migrate; KHÔNG phải discovery path)

   HANDOFF:  Claude (Decision Engine / coordinator) ──mcp__codex__codex──► Codex (Execution Worker)
             MỘT CHIỀU duy nhất. KHÔNG xây Codex→Claude MCP. KHÔNG recursive agent.
```

### R1.5 — Revised Skill Discovery Table

| Tool | Discovery locations (chính thức) | Precedence | Đọc cây nào trong repo | Ghi chú |
|------|----------------------------------|-----------|------------------------|---------|
| **Codex CLI** | `$CWD/.agents/skills` → quét lên repo root; `$HOME/.agents/skills`; `/etc/codex/skills`; bundled system | REPO > USER > ADMIN > SYSTEM | **`.agents/skills`** | Cwd phải trong `mazii-strategy`. **KHÔNG** đọc `.codex/skills` (không phải discovery path). |
| **Claude Code** | `.claude/skills` (+ user/plugin/system skills) | project > user/plugin | **`.claude/skills`** | **KHÔNG** đọc `.agents/skills` ⇒ cần adapter `.claude/skills` sinh từ canonical. |
| **C5 (runtime diagnostic → D10)** | community claim: Codex cũng đọc Claude Code dirs | — | (`.claude/skills`?) | Không có trong official docs → verify P0.3. Nếu đúng ⇒ duplicate = **blocking (D10)**, dedup trước P1. |

→ **Hệ quả:** `.agents/skills` được Codex đọc native; `.claude/skills` được sinh cho Claude Code; `.codex/skills` decommission. `agents/openai.yaml` + script Codex-specific (vd Playwright/OCR của `tiktok-post-analysis`) sống **bên trong** skill tại `.agents/skills/<skill>/` — đúng format Codex, vẫn discovered.

### R1.6 — Open issues phát sinh từ Rev 1 — ✅ ĐÃ RESOLVE ở Rev 2 (D9–D11/D20)

> KHÔNG còn undecided. Giữ lại chỉ để truy vết; quyết định cuối ở Rev 2 + [`decision-log.md`](./decision-log.md).
- **OI-1 (C5 double-discovery) → D10 (BLOCKING):** Nếu P0.3 xác nhận Codex đọc cả `.agents/skills` + `.claude/skills` → duplicate cùng tên là **blocking condition**, **PHẢI** implement explicit exclusion/dedup **trước P1**; **KHÔNG** coi là vô hại; không để 2 phiên bản cùng tên trong selector. Verify ở P0.3.
- **OI-2 (generator approach) → D9:** chọn **A (full generated mirror)** `.agents`→`.claude` (evidence §5).
- **OI-3 (`skill-creator-enhanced`) → D11:** skill **độc lập** tại `.agents/skills/skill-creator-enhanced` (không merge / không fork-deprecate / không rename).

---

## Rev 2 — Execution-Ready Corrections (D9–D20) · APPROVED FOR AUTONOMOUS IMPLEMENTATION

> **Trạng thái:** ✅ APPROVED FOR AUTONOMOUS IMPLEMENTATION (local reversible) — 20/06/2026. User (Leader MKT - LuongTD) authorize: đọc toàn repo; sửa local trong scope batch đã PASS; tạo script/doc/manifest/test; chạy test + read-only diagnostic; gọi Codex Executor/Reviewer; local commit per-batch. **KHÔNG** push/PR/merge/publish/external-write/credential-action/history-rewrite (cần approval riêng). Decision log đầy đủ: [`decision-log.md`](./decision-log.md).

### D9–D20 (tóm tắt; chi tiết `decision-log.md`)
- **D9** Generator = **full generated mirror** `.agents/skills` → `.claude/skills`. KHÔNG generate `.codex/skills`; KHÔNG xoá toàn bộ `.codex/skills` trong Foundation.
- **D10** Kiến trúc chỉ phụ thuộc official `.agents/skills`. Nếu Codex discover **cả** `.agents` + `.claude` (OI-1) → duplicate cùng tên = **blocking**, phải dedup/exclusion explicit trước P1; không để 2 phiên bản cùng selector.
- **D11** `skill-creator-enhanced` = skill **độc lập** `.agents/skills/skill-creator-enhanced` (không merge/deprecate/rename).
- **D12** Doc freeze mở cho **P0.2c path-only** (CLAUDE.md/README/credentials-registry) — chỉ ghost path.
- **D13** Ordering: P0 → P2 (nếu không mất MCP session) → P1 → P3 (plan-only). P2 cần restart MCP → chuẩn bị config + pending human gate, không activate trong session.
- **D14** Byte-identical = **9** (verified Codex `019ee4b8` raw SHA-256 full-tree + Claude spot-check). `brand-auditor` & `the-dreamer` → semantic-equivalent (codex CRLF). §1 + §4 đã sửa.
- **D15** Ownership = sidecar manifest/hash. Binary copy byte-for-byte. KHÔNG chèn marker bừa vào JSON/YAML/source. Warning chỉ SAU closing YAML frontmatter của SKILL.md nếu test chứng minh parser không hỏng. Unknown/manual target KHÔNG xoá. Manual edit fail loud. Không silent overwrite.
- **D16** Codex dùng từ P0.1. P0.5 = **full end-to-end dogfood test sau pilot** (KHÔNG phải "lần đầu dùng Codex").
- **D17** Autonomous: mỗi batch PASS independent Codex review + Claude acceptance → tự động tiếp; chỉ dừng hard human gate.
- **D18** Model policy: Executor + Reviewer = `gpt-5.5` + `xhigh`, fresh Reviewer thread/batch, không silent fallback. **VERIFIED** (rollout `019ee4b5`: `model=gpt-5.5`, `reasoning_effort=xhigh`).
- **D19** Context persistence: decision-log + state + journal + review-packets + Git evidence (session memory KHÔNG phải source of truth).
- **D20** Status = APPROVED (trên). OI-1/2/3 → resolved.

### Open issues đã resolve (không còn undecided)
- **OI-1** (double discovery) → **D10**: blocking nếu xảy ra; verify P0.3; dedup trước P1.
- **OI-2** (generator A vs B) → **D9**: chọn **A (full mirror)**.
- **OI-3** (`skill-creator-enhanced`) → **D11**: skill độc lập.

---

## Rev 3 — Protected Skill Tree Ops + Discovery Restart Gate (D21/D22) · 20/06/2026

> Phát sinh từ P0.4 thực thi: Codex MCP default workspace-write **read-only đệ quy** trên `.agents/**` + `.codex/**`; và Codex skill discovery cached (CODEX_HOME/`state_5.sqlite` + long-running mcp-server) → không phản ánh skill-tree change tới khi restart. User decision (Option A, không Option B trong P0.4).

- **D21 — Protected Skill Tree Operations:** Codex KHÔNG ghi `.agents/**`/`.codex/**` (sandbox). **Claude** thực hiện exact mechanical move/copy/delete trong bounded batch contract; **Codex review actual diff read-only**. Business/semantic = Claude; engineering design + tests + review = Codex. KHÔNG Option B trong P0.4; KHÔNG danger-full-access; custom permission profile (nếu cần) → P2 security-review.
- **D22 — Discovery Restart Gate (two-layer acceptance):** (A) **Filesystem/static acceptance = per-batch** (canonical path, raw hashes, on-disk dedup, refs, generator/drift, diff scope, tests, Codex reviewer đọc actual paths + diff). (B) **Runtime discovery acceptance = phase-level, MỘT LẦN tại P0.5** (sau khi mọi P0.4 migration xong + 1 user MCP restart + fresh session rescan). Stale registry trong long-running MCP = **expected env state**, không phải defect. KHÔNG dùng cached registry làm P0.4 static evidence; KHÔNG sửa `CODEX_HOME/state_5.sqlite`; gom skill-location changes thành tranche, chỉ restart tại P0.5.
- **Model:** gpt-5.5 + **xhigh** (current; user reverted from high).
- **§7 P0.5 cập nhật:** P0.5 = end-to-end dogfood **+ runtime discovery acceptance gate** (verify mọi P0.4-migrated skill discover từ `.agents` sau restart). Dừng trước P0.5 chờ user restart MCP (pending human gate) — KHÔNG phải failure.

---

## Rev 4 — Final Autonomy Override (D23–D26) · 20/06/2026

> User FINAL OVERRIDE: remove ALL MCP-restart human gates; no human gate between phases; no stop after Reviewer PASS; run to full approved scope; ONLY intentional stop = Codex quota/service unavailable.

- **D23 (supersedes D22 restart gate):** runtime discovery via fresh `codex exec --ephemeral` (read-only, repo root, fresh process → no stale MCP cache). No MCP restart; no `CODEX_HOME/state_5.sqlite` edit. **P0.5 PASSED this way** (fresh ephemeral session 019ee5ee: all 3 pilots from `.agents`, no `.codex`, no `.claude` dup) — **P0 pilot phase COMPLETE**.
- **D24:** adaptive model (gpt-5.5; high standard / xhigh critical / exec-high+review-xhigh review-critical).
- **D25:** phase order P0 → **P2** → P1 → P3 → final; P2 local deliverables implement+review, external/admin-only → `OUT_OF_AUTOMATED_SCOPE`; P1 sequential writes (Workflow fan-out only read-only inventory) + `expected-skill-discovery.json` + 1 fresh-ephemeral discovery after all P1.
- **D26 (P1 item):** Codex rejects SKILL.md `description` > 1024 chars → ~11 `.agents` skills fail to load in Codex (pre-existing). P1 must resolve per-skill (shorten / per-platform desc / Claude-only). Claude has no such cap.
- **P0.5 lesson:** fresh-ephemeral discovery diagnostic = LOW effort + tight directive prompt (high+open-ended hung).

---

## 1. Executive Summary (revised)

- **Nền móng tốt:** `AGENTS.md` đã định nghĩa đúng mô hình Anh muốn (Claude = Decision Engine/coordinator, Codex = Execution Worker, một chiều, không recursive, external side-effect cần approval, không log secret). Permission boundary lift được từ AGENTS.md §4 + §11.
- **Correction cốt lõi (Rev 1):** Codex đọc skill từ **`.agents/skills`** (official), không phải `.codex/skills`. Điều này **làm Revised Option B mạch lạc hơn**: `.agents` vừa là canonical *vừa* là nơi Codex đọc trực tiếp → không cần cây thứ ba; chỉ cần sinh `.claude/skills` cho Claude Code.
- **Nhưng dòng chảy nội dung vẫn ngược:** Hiện `.claude/skills` là tree **tươi & đầy đủ nhất** (165 file tracked); `.agents/skills` là mirror **stale & lean nhất** (157 file) đang lag 3 skill lớn; `.codex/skills` (169 file) chứa bản Codex-native nhưng nằm ở **vị trí không được discover**. ⇒ **Consolidate-then-flip bắt buộc:** gom nội dung tươi (`.claude`) + Codex-native (`.codex`) vào `.agents` canonical, **sau đó** mới flip generation và decommission `.codex/skills`.
- **Drift thực tế nhẹ, tập trung:** trong 27 skill chung → **9 byte-identical** (D14-verified raw SHA-256), **12 semantic-equivalent** (chỉ khác doc-anchor/CRLF/optional-metadata), **0 minor-functional**, **3 major-functional** (`em-thu-ky`, `social-media-leader`, `ua-leader`), **3 platform-specific** (`the-evil`, `ua-aso-specialist`, `skill-creator`); + **1 codex-only** (`tiktok-post-analysis`). Migration khả thi, rủi ro gom vào ~7 skill.
- **2 trục bảo mật (D13: P2 enforcement TRƯỚC broad P1; P3 plan-only):** (a) **Permission enforcement (P2)** — phần lớn boundary hiện chỉ ở mức *instruction-only* (xem §6); (b) **Secrets (P3)** — 7 file credential tracked trong Git, đích dài hạn là env-injection + rotate + gỡ history (D3, plan-only ở Foundation).
- **Việc gấp nhất:** **ghost root `d:\mazii-strategy`** (junction chưa từng tạo) đang làm the-evil/fan-out **silently broken** trên máy này → P0.2 ưu tiên ngay sau scaffolding.

---

## 2. Architecture Options & Recommendation (revised)

**Ràng buộc nền tảng (đã chốt qua Rev 1):** Claude Code đọc `.claude/skills`; Codex đọc `.agents/skills` (cwd→root, cwd trong `mazii-strategy`). `.agents/skills` chứa được cả `agents/openai.yaml` + scripts Codex-native bên trong skill. Handoff một chiều Claude→Codex (`mcp__codex__codex`).

### Option A — `.agents` canonical *ngay* + adapter sinh ra
❌ `.agents` đang stale → adopt ngay = regress `ua-leader`/`social-media-leader`/`em-thu-ky`. Thiếu bước consolidate. (Sau Rev 1, blocker "Codex không đọc `.agents`" của Rev 0 **đã bị bác** — Codex *có* đọc `.agents`.)

### Option B (REVISED) — ⭐ ĐÃ DUYỆT (D1)
`.agents/skills` = canonical, **Codex đọc trực tiếp**. `.claude/skills` = adapter/mirror **sinh ra** từ `.agents` (cho Claude Code). **Không** `.codex/skills` lâu dài. `.claude/workflows` = Claude-only. Codex-native (openai.yaml, scripts, `tiktok-post-analysis`) sống trong `.agents/skills/<skill>/`.
- **Điều kiện tiên quyết:** consolidate-then-flip (gom `.claude` + `.codex` → `.agents`, semantic compare từng file, bảo toàn mode/schema/workflow-dep/references/trigger/output-contract/input-gate/fail-loud).
- **Adapter = A (full generated mirror) — ✅ ĐÃ CHỐT (D9)**; so sánh evidence ở §5.

### Option C — 3 tree tay + drift-CI
Chỉ làm **lưới an toàn tạm** trong lúc xây generator của B; không phải đích.

**Khuyến nghị:** Revised Option B (đã duyệt D1), trình tự **P0 → P2 → P1 → P3 (D13)** ở §7; bật drift-check (Option C) làm lưới tạm cho tới khi generator ổn định.

---

## 3. (gộp vào Rev 1 §R1.5 — Skill Discovery Table)

*(Bảng discovery đặt ở R1.5 để giữ cạnh phần correction. Mục này chỉ trỏ tới đó, tránh trùng lặp.)*

---

## 4. Skill Drift Matrix (revised — 6-level taxonomy)

**Taxonomy:** `byte-identical` (cùng hash mọi tree có mặt) · `semantic-equivalent` (chỉ khác CRLF/LF, doc-anchor `CLAUDE.md`↔`AGENTS.md`, hoặc optional-metadata — **không** gọi là byte-identical) · `minor-functional-drift` · `major-functional-drift` · `platform-specific` · `missing`.
**C**=`.claude` · **A**=`.agents` · **X**=`.codex`. "Content source NOW" = tree giữ bản tốt/mới nhất (≠ canonical *location* đích = `.agents`).

| # | Skill | C/A/X | Phân loại | Content source NOW | Ghi chú |
|---|-------|-------|-----------|--------------------|---------|
| 1 | brand-auditor | ✓✓✓ | semantic-equivalent | C(=A) | Claude==Agents byte-identical; Codex CRLF trên `references/ai-content-audit-checklist.md` (D14). |
| 2 | brand-strategist | ✓✓✓ | semantic-equivalent | C | X bỏ optional `metadata:` block + CRLF; 9 file kia identical. |
| 3 | copywriter | ✓✓✓ | semantic-equivalent | C(=X) | A khác 1 từ doc-anchor (CLAUDE.md→AGENTS.md). |
| 4 | **em-thu-ky** | ✓✓✓ | **major-functional-drift** | **C** | C=full (Calendar §9 + Sheet Fill); A=có Fill thiếu Calendar; X=cũ nhất thiếu cả hai + ref `calendar-system.md` chỉ ở C. |
| 5 | growth-strategist | ✓✓✓ | byte-identical | bất kỳ | cùng SHA. ⚠️ legacy-overlap (D6). |
| 6 | in-app-marketing-specialist | ✓✓✓ | byte-identical | bất kỳ | cùng nội dung. ⚠️ legacy-overlap (D6). |
| 7 | leader-mkt | ✓✓✓ | semantic-equivalent | C | A swap doc-anchor 3 dòng; X chỉ CRLF; 7 refs identical. |
| 8 | monetization-specialist | ✓✓✓ | byte-identical | bất kỳ | byte-identical. ⚠️ legacy-overlap (D6). |
| 9 | per-funnel-specialist | ✓✓✓ | byte-identical | bất kỳ | cùng MD5. |
| 10 | per-iam-specialist | ✓✓✓ | byte-identical | bất kỳ | byte-identical. |
| 11 | per-monet-specialist | ✓✓✓ | semantic-equivalent | C(=X) | A swap doc-anchor 2 dòng; 3 refs identical. |
| 12 | performance-leader | ✓✓✓ | semantic-equivalent | C(=X) | A swap doc-anchor 3 dòng; 2 refs identical. |
| 13 | researcher | ✓✓✓ | byte-identical | bất kỳ | cùng MD5 SKILL+ref. |
| 14 | **skill-creator** / **skill-creator-enhanced**(X) | ✓✓✓* | **platform-specific** | **C (Claude) + X (Codex)** | X = rewrite Codex thật (`openai.yaml`, 9 refs, porting tooling). A = sed-swap "Claude→Codex" cẩu thả (giữ `claude -p`, `.Codex/skills`) → **A regenerate, không tin**. **→ D11:** giữ `skill-creator-enhanced` là skill độc lập. |
| 15 | social-booking-specialist | ✓✓✓ | semantic-equivalent | C(=X) | A swap 1 dòng; 6 refs identical. |
| 16 | social-campaign-holder | ✓✓✓ | semantic-equivalent | C(=X) | A swap 2 dòng. `projects/mazii/`+`_template/` = data-driven hợp lệ (KHÔNG vi phạm hardcode). |
| 17 | **social-media-auditer** 🎯 | ✓✓✓ | byte-identical | bất kỳ | MD5 `05edf651…` cả 3. **Pilot control.** |
| 18 | **social-media-leader** 🎯 | ✓✓✓ | **major-functional-drift** | **C** | C(228d)=fan-out Workflow + Pre-flight Gate + `references/`(2); A/X(187d)=tuần tự CŨ, không workflow/references; A bug casing `.Codex/`. **Pilot hard.** |
| 19 | social-media-specialist | ✓✓✓ | semantic-equivalent | C(=X) | A swap doc-anchor 1 dòng (L346). |
| 20 | strategic-consultant | ✓✓✓ | semantic-equivalent | C(=A) | X 2 refs chỉ CRLF; SKILL cùng MD5 `96e7a7ad…`. |
| 21 | the-dreamer | ✓✓✓ | semantic-equivalent | C(=A) | Claude==Agents byte-identical; Codex CRLF cả 4 file (D14). |
| 22 | **the-evil** | ✓✓✓ | **platform-specific** | **C** | C=superset (section "3-Phase" + Execution-path Workflow tool + hardcode ghost path); A/X=bản 5-góc rút gọn; 7 refs identical. |
| 23 | ua-aso-producer | ✓✓✓ | byte-identical | bất kỳ | MD5 trùng; 5/6 ref khai báo nhưng thiếu đồng đều 3 tree. |
| 24 | **ua-aso-specialist** | ✓✓✓ | **platform-specific** | C | **Inconsistency:** A đã migrate `CLAUDE.md`→`AGENTS.md` (4 chỗ), **X vẫn ref `CLAUDE.md`** (chưa migrate); 15 refs+3 scripts identical. |
| 25 | **ua-leader** 🎯-liên-quan | ✓✓✓ | **major-functional-drift** | **C** | C(~537d)=Hybrid orchestrator (`modes/mode-1..4.md`+`.claude/workflows/ua-*-fanout.js`+`input-contracts.md`+Input Readiness Gate); A/X(~1032d)=monolithic CŨ; A bug casing `.Codex/`. Copy thiếu `modes/` ⇒ broken-ref. |
| 26 | ua-paid-ads-specialist | ✓✓✓ | semantic-equivalent | C(=A) | A 1 dòng doc-anchor; X 2 refs chỉ CRLF. |
| 27 | visualizer | ✓✓✓ | byte-identical | bất kỳ | SKILL 24291B + `evals.json` trùng cả 3. |
| 28 | **tiktok-post-analysis** 🎯 | ✗✗✓ | **platform-specific / missing-in-C&A** | **X** | Chỉ ở `.codex`: `agents/openai.yaml` + `scripts/tiktok_post_probe.py` (Playwright+OCR) + 4 refs; gắn campaign Mazii. **Migrate vào `.agents/skills/tiktok-post-analysis/`** (D8). **Pilot Codex-native.** |

### Summary counts
| Phân loại | Số skill |
|-----------|----------|
| byte-identical (raw SHA-256 full tree, D14-verified) | **9** (#5,6,8,9,10,13,17,23,27) |
| semantic-equivalent (CRLF / doc-anchor / optional-metadata) | **12** (#1,2,3,7,11,12,15,16,19,20,21,26) |
| minor-functional-drift | **0** |
| major-functional-drift | **3** (#4 em-thu-ky, #18 social-media-leader, #25 ua-leader) |
| platform-specific | **3** (#14 skill-creator, #22 the-evil, #24 ua-aso-specialist) |
| missing (codex-only) | **1** (#28 tiktok-post-analysis, vắng C+A) |
| **Tổng skill chung + codex-only** | **28** |
| Skill có **dangling references** (đồng đều 3 tree, cleanup) | ~6 (#1,13,21 ref peer-voice; #23 5/6; #3, #16 dangling) |

**Line-ending policy:** Chênh lệch CRLF/LF (#2,7,20,22,24,26) **không** biến thành overlay business-logic. Quản bằng `.gitattributes` (normalize → LF) + chuẩn hoá trong generator. Sau khi normalize, các skill này về đúng byte/semantic-equivalent.

### Legacy / duplicate (D6 — chưa archive, làm compatibility matrix trước)
| Artifact | Trạng thái | Hành động (sau khi có compat matrix) |
|----------|-----------|--------------------------------------|
| `growth-strategist`, `in-app-marketing-specialist`, `monetization-specialist` (#5/6/8) | Trùng vai trò bộ Performance mới (`per-funnel`/`per-iam`/`per-monet`) | Compat matrix: trigger overlap / unique modes / unique refs / output consumers / replacement / deprecation impact → rồi quyết |
| 4 `.skill` root (`eup-ua-banner-producer`, `ios-inapp-events`, `ua-ads-analysis`, `ua-text-asset-producer`) | Legacy eUp/HeyJapan, 0 tham chiếu | Cùng compat matrix → archive nếu xác nhận chết |
| `brand-health-positioning.skill` (×3 tree, trong references/) | Bản ZIP trùng `.md` giải nén cùng folder | Bỏ bản ZIP, giữ `.md` |
| `KPI 2026.xlsx`, `mau-import-kpi-…xlsx`, Backbone HTML lệch tên, `strategic-consultant-workspace/` | Orphan/đặt sai chỗ/eval output | Dọn ở P3 (ngoài critical path) |

---

## 5. Generator / Adapter Design (revised)

**Canonical = `.agents/skills`. Target sinh duy nhất = `.claude/skills`. KHÔNG sinh `.codex/skills`** (Codex đọc `.agents` trực tiếp).

### Yêu cầu bắt buộc của tooling (`scripts/sync_skills.py` + `scripts/check_skill_drift.py`)
- `--check` (CI: fail nếu generated lệch canonical) và `--dry-run` (in diff, không ghi).
- **manifest + source hash** per skill (ghi hash canonical đã sinh ra bản generated).
- **Ownership = sidecar manifest/hash (D15)** — KHÔNG chèn marker vào từng file JSON/YAML/source. Warning text chỉ đặt SAU closing YAML frontmatter của `SKILL.md` **nếu** test chứng minh parser không hỏng. **Binary copy byte-for-byte** (không transform). **Unknown/manual target KHÔNG xoá.**
- **fail khi generated file bị sửa tay** (so hash vs sidecar manifest) — fail loud, không silent overwrite.
- **KHÔNG xoá** Claude-only skill/workflow (`.claude/workflows/*`) và **KHÔNG xoá** platform-only artifact.
- **preserve** references / scripts / assets; **deterministic output**; **normalize line-ending** (LF).
- Transform khi sinh `.claude`: doc-anchor token `{{PROJECT_DOC}}`→`CLAUDE.md`; chèn khối execution Claude (Workflow tool dispatch, AskUserQuestion); có thể drop `agents/openai.yaml` (Claude bỏ qua, nhưng để sạch).

### So sánh 2 phương án adapter (✅ D9: chọn A)
| Tiêu chí | **A. Full generated mirror** (.agents→.claude, copy đầy đủ) | **B. Thin adapter** (.claude stub trỏ canonical core) |
|----------|------------------------------------------------------------|------------------------------------------------------|
| Claude discovery compat | ✅ Hoàn hảo — file self-contained đúng nơi Claude cần | ⚠️ Một phần — frontmatter ở `.claude`, references/scripts ở `.agents` |
| Relative link behavior | ✅ Link nội bộ `.claude/skills/<skill>/references/…` resolve sạch | ❌ Fragile — link chéo `../../../.agents/...` dễ gãy trong sandbox skill |
| Ease of editing | Sửa canonical `.agents` → regenerate (1 nguồn) | ✅ 1 nguồn, không regen |
| Windows portability | ✅ Không phụ thuộc symlink | ❌ Symlink/junction trên Windows cần admin/dev-mode; junction per-machine → vi phạm zero-setup |
| Git diff noise | ⚠️ Cao hơn (generated commit) — giảm bằng deterministic output + sidecar manifest/hash (D15) | ✅ Thấp |
| Semantic regression risk | ✅ Thấp (bản đầy đủ, fail-loud qua drift-check) | ❌ Cao — Claude không resolve được link chéo ⇒ mất references **âm thầm** (fail-quiet) |

→ **Khuyến nghị: Phương án A (full generated mirror).** Lý do có evidence: (1) Claude Code kỳ vọng skill dir self-contained; link chéo/symlink fragile trên Windows → **đụng ƯU TIÊN SỐ 1 zero-setup**; (2) rủi ro lớn nhất của B là mất references *âm thầm* (fail-quiet), trái nguyên tắc fail-loud; (3) nhược điểm duy nhất của A (diff noise) kiểm soát được bằng deterministic output + sidecar manifest/hash (D15) + diff cơ học dễ review. **✅ ĐÃ CHỐT (D9/OI-2): Phương án A.** Ownership qua sidecar manifest/hash (D15), KHÔNG chèn marker bừa vào JSON/YAML/source.

---

## 6. Permission Enforcement Matrix (revised — thêm enforcement level)

**Enforcement enum:** `instruction-only` · `MCP-server-enforced` · `sandbox/filesystem-enforced` · `human-process` · `not-enforced`.

| Actor | Capability | Intended permission | Current actual | Enforcement level | Gap | Required remediation |
|-------|-----------|---------------------|----------------|-------------------|-----|----------------------|
| Claude & Codex | Đọc **value** secret trong `config/` | Cấm đọc value | **Đọc được** (file plaintext trong workspace) | `instruction-only` | **LỚN** | P3: env/secret injection + gỡ secret khỏi workspace+history (D3) |
| Codex | Ghi ngoài `allowed_write_paths` | Chỉ trong scope task | Ghi toàn FS nếu sandbox không bật | `instruction-only` (+task contract) | **CÓ** | P2: sandbox/task-contract enforce write-scope, không chỉ prompt |
| Claude | google-workspace **write** (`sheets_write/append`, `docs_append`, `calendar_create/update`) | Cần approval (external side-effect) | Tool callable; **read+write+delete chung 1 server** | `MCP-server-enforced` (tool tồn tại) + approval qua `human-process` (permission prompt) | một phần | P2: tách read vs write/delete server hoặc capability-gate |
| Claude | `calendar_delete_event` (destructive) | Confirm trước khi xoá | Confirmation chỉ nằm trong **tool description** | `instruction-only` | **CÓ** | P2: bắt buộc confirm param / hard human-process gate |
| Claude→Codex | Handoff một chiều | Chỉ Claude→Codex | `codex` MCP có; **không** MCP chiều ngược | `MCP-server-enforced` (không tồn tại server ngược) | không (tốt) | Giữ nguyên: KHÔNG xây Codex→Claude MCP, không recursive |
| Mọi actor | `.claude/settings.local.json` allowlist | (không phải RBAC) | Allowlist per-machine, đang commit | `not-enforced` (như RBAC) | **CÓ** (hiểu nhầm là access control) | P2: nêu rõ chỉ là convenience allowlist; boundary thật = sandbox + human-process; cân nhắc gitignore |
| Claude & Codex | `Finalized/`, `proposals/**/Approved\|Rejected/` | Human-only | Rule văn bản | `instruction-only` + `human-process` | một phần | Giữ human-process; tùy chọn FS-protect |
| Claude & Codex | `Raw Data/` | Immutable | FS cho phép ghi | `instruction-only` | **CÓ** | Tùy chọn: read-only trong sandbox |
| Claude | Git commit/push/PR | Chỉ khi user authorize | Lệnh khả dụng (allowlist có `git push *`) | `instruction-only` + `human-process` | một phần | Giữ human-process (user authority) |
| Claude | `gpt-bridge` egress (nếu bật) | Không (dormant) | Chưa wired (không trong `.mcp.json`, không bundle) | `not-enforced` (chưa active) | tiềm ẩn | P3: decommission (D5) |

**Nhận định chính:** Hầu hết boundary "an toàn" hiện nay là **`instruction-only`** (dựa vào việc Claude/Codex *tuân* AGENTS.md), chưa phải enforcement cứng. Hai chỗ duy nhất có enforcement nền tảng: (a) không tồn tại MCP Codex→Claude (chặn chiều ngược); (b) permission prompt của harness (human-process) cho tool write. Khoảng cách lớn nhất = **secret đọc được + Codex write-scope chỉ bằng prompt** → là trọng tâm P2/P3.

---

## 7. Foundation Order + Migration Batches (revised)

**Mỗi batch:** ≤25 file · ≤~1.500 dòng diff · rollback độc lập · **semantic regression gate** (so mode/schema/workflow-dep/references/trigger/output-contract/input-gate/fail-loud trước–sau) · **autonomous (D17): PASS independent Codex review + Claude acceptance → tự động tiếp; chỉ dừng tại hard human gate.** Trình tự theo yêu cầu của Anh:

### P0.1 — Instruction/handoff scaffolding
- **B-P0.1a:** Tạo `scripts/sync_skills.py` (generator `.agents`→`.claude`, **phương án A — D9**), `scripts/check_skill_drift.py` (`--check`/`--dry-run`/**sidecar-manifest+hash**/fail-on-handedit/binary-byte-for-byte/preserve-unknown — D15), `docs/ai-collaboration/skill-canonical-convention.md`. *File mới, không đụng skill.* (~4 file)
- **B-P0.1b:** Thêm `.gitattributes` normalize line-ending (LF) → loại CRLF khỏi diff logic. (~1 file)

### P0.2 — Fix active ghost paths (D4 — danh sách chính xác)
| Batch | File:line | Loại | Replacement strategy |
|-------|-----------|------|----------------------|
| **B-P0.2a (RUNTIME workflows)** | `.claude/workflows/the-evil.js:13` (`SKILL_DIR`); `social-weekly-fanout.js:11`(comment)+`:12`(`ROOT`); `ua-specialist-fanout.js:11`(`SKILLS`); `ua-attribution-fanout.js:11`(`REFS`) | runtime | Resolve tương đối từ vị trí file workflow / repo root (bỏ junction `d:\mazii-strategy`). ~4 file. **Unblock the-evil/fan-out ngay.** |
| **B-P0.2b (dispatch trong skill, path-only)** | `.claude/skills/the-evil/SKILL.md:29`; `social-media-leader/SKILL.md:121,139`; `ua-leader/SKILL.md:252`; `ua-leader/modes/mode-1-health-review.md:187`, `mode-2-cross-channel.md:22`, `mode-3-attribution.md:22` | instruction→dispatch | Đổi sang **named-workflow** `Workflow({name:'…'})` hoặc scriptPath repo-relative. Path-only, no logic. ~6 file. |
| **B-P0.2c (doc — D12 path-only)** | `CLAUDE.md` (scriptPath Quality Control); `README.md:276`; `config/credentials-registry.md:41` | documentation | Repo-relative / placeholder. **Freeze đã mở (D12) — chỉ path-only, KHÔNG refactor nội dung khác.** ~3 file. |
| (out of scope critical path) | `.claude/settings.local.json` (allowlist ghost), `scripts/*` ad-hoc (analyze_paid_ads_t3, extract_all_busmetrics_q1, community_*) | allowlist/script | Gom vào P3 hygiene. |

> **AGENTS.md KHÔNG có trong list** — đã verify file chứa `d:\eUp\Mazii\mazii-strategy` (root đúng, doc context) chứ **không** chứa ghost `d:\mazii-strategy` runtime.

### P0.3 — Skill discovery / runtime verification (read-only)
- Verify Codex thực sự discover `.agents/skills` khi cwd trong `mazii-strategy` (read-only diagnostic, đúng Git root). Verify **OI-1** (Codex có đọc `.claude/skills` không). Ghi report; không sửa file.

### P0.4 — Pilot 3 skill (Revised Option B; KHÔNG sinh `.codex/skills`)
- `social-media-auditer` (byte-identical → control round-trip), `social-media-leader` (major → consolidate vào `.agents`: mang theo fan-out + Pre-flight Gate + `references/`; generate `.claude`), `tiktok-post-analysis` (codex-only → migrate vào `.agents/skills/tiktok-post-analysis/` giữ `agents/openai.yaml`+scripts). Drift-check xanh + semantic gate. (~15–20 file)

### P0.5 — Full end-to-end acceptance / dogfood test sau pilot (D16)
- Chạy 1 handoff thật Claude→Codex (`mcp__codex__codex`, gpt-5.5/xhigh) trên 1 task pilot; xác nhận Codex **discover canonical `.agents/skills`** + thực thi theo task contract AGENTS.md §6/§7.4 + one-way handoff + context packet đủ cho fresh Reviewer. (Đây là acceptance test toàn-luồng — KHÔNG phải lần đầu dùng Codex; Codex đã dùng từ P0.1.)

### P2 — MCP permission enforcement (D13: TRƯỚC broad P1)
- Tách read vs write/delete google-workspace; hard-gate `calendar_delete_event`; enforce Codex write-scope qua sandbox/task-contract; làm rõ settings.local.json không phải RBAC. (theo §6)
- **Restart-MCP caveat (D13):** phần enforcement nào cần restart MCP → CHUẨN BỊ config + validation, **đánh dấu pending human gate, KHÔNG activate trong session** (restart MCP = hard gate). Phần P1 KHÔNG phụ thuộc activation vẫn chạy tiếp nếu Reviewer xác nhận an toàn.

### P1 — Remaining skill batches (consolidate-then-flip + decommission `.codex/skills`)
- **B-P1.1** nhóm byte-identical (**9 skill — D14**) → generate `.claude`, diff ≈ 0. Chia ≤25 file/batch.
- **B-P1.2** semantic-equivalent (**12 skill**) → normalize + doc-anchor token; sửa inconsistency #24 (X chưa migrate).
- **B-P1.3** platform-specific (#14 skill-creator [**D11:** giữ `skill-creator-enhanced` độc lập], #22 the-evil, #24 ua-aso-specialist) → overlay machinery; regenerate bản A sed-swap của skill-creator.
- **B-P1.4** major-functional (#4 em-thu-ky, #25 ua-leader — mang theo `modes/`+`input-contracts.md` tránh broken-ref). 1 skill/batch, review kỹ.
- Mỗi skill sau khi vào `.agents`: xoá bản tương ứng trong `.codex/skills` (decommission dần). Gate: compat matrix legacy (D6) **trước** khi migrate #5/6/8.

### P3 — Credential migration / manual admin (plan-only ở Foundation theo D3)
- Lập plan env/secret injection + rotate 7 key + gỡ history (KHÔNG thực thi tới khi Anh duyệt riêng, không làm gãy MCP). gpt-bridge decommission (D5). Script ad-hoc path+credential hygiene. settings.local.json gitignore.

---

## 8. Risks & Blockers (revised)

| # | Rủi ro / Blocker | Mức | Tác động | Hành động |
|---|------------------|-----|----------|-----------|
| R1 | `.agents` đang stale → flip naive regress 3 skill major | Cao | Mất refactor mới | Consolidate-then-flip (P0.4→P1), semantic compare |
| R2 | **Ghost root `d:\mazii-strategy`** (junction chưa từng tạo) trong 4 workflow + 6 skill/mode + 3 doc | Cao | the-evil/fan-out **đang broken**; pull máy khác càng gãy | P0.2 ngay sau scaffolding |
| R3 | Secrets-in-git (7 file, note chỉ ghi 4); `.p8` Apple không expire | Cao | Lộ 1 lần = mất toàn quyền; history không xoá được | P3 plan (D3), không thực thi ở Foundation |
| R4 | **Permission phần lớn `instruction-only`** (secret đọc được, Codex write-scope theo prompt) | Cao | Boundary không enforce cứng | P2 enforcement |
| R5 | **OI-1 double-discovery** nếu Codex cũng đọc `.claude/skills` | TB | Skill trùng giữa `.agents` + `.claude` | Verify P0.3 trước P1 |
| R6 | Machinery Claude-only (Workflow tool, AskUserQuestion) trong #22/#25/#18/#7 | TB | Không "1 bản verbatim" | Overlay trong generator; pilot #18 chứng minh |
| R7 | CLAUDE.md có ghost scriptPath; freeze đã mở (D12) path-only | TB | — | B-P0.2c (D12, path-only) |
| R8 | Legacy overlap (#5/6/8 vs `per-*`; 4 `.skill` root) | TB | Migrate nhầm = nhân bản skill chết | Compat matrix trước P1 (D6) |
| R9 | #14 `skill-creator`: A là sed-swap cẩu thả; X là rewrite Codex | TB | Nguồn sai = lan lỗi | Regenerate A; D11 giữ `skill-creator-enhanced` độc lập |
| R10 | `.codex` chưa đồng bộ doc-anchor (#24 còn `CLAUDE.md`) | Thấp | Drift convention âm thầm | Generator chuẩn hoá + drift-check |
| R11 | gpt-bridge data-egress nếu vô tình bật | Thấp (dormant) | Prompt nội bộ ra OpenAI | P3 decommission (D5) |

---

## 9. Decisions recorded (D1–D20) — không còn pending

**Đã ghi nhận (R1.3):** D1 Revised Option B · D2 promote-after-semantic-compare · D3 secrets env-injection (plan-only Foundation) · D4 fix runtime ghost path (không gồm AGENTS.md) · D5 gpt-bridge decommission (plan) · D6 legacy chưa archive + compat matrix · D7 Codex `.agents/skills` · D8 pilot 3 skill.

**Open issues đã resolve (Rev 2 / D9–D20) — không còn pending:**
1. **OI-2 → D9:** Generator = **A (full generated mirror)**.
2. **OI-1 → D10:** verify P0.3; nếu Codex đọc cả 2 tree → duplicate = **blocking**, dedup explicit trước P1.
3. **OI-3 → D11:** `skill-creator-enhanced` = skill **độc lập**.
4. **Doc freeze → D12:** mở cho P0.2c path-only (CLAUDE.md/README/credentials-registry). AGENTS.md không cần.
5. **P2 vs P3 → D13:** P2 prep trước broad P1 (nếu không mất MCP session); P3 plan-only.

**Chỉ còn HARD HUMAN GATES** (không phải decision pending — Claude tự dừng khi chạm): external write (Sheets/Docs/Calendar/Ads/Store) · credential rotate/revoke/delete · Git history rewrite · restart MCP · push/PR/merge · publish.

> Proposal **APPROVED FOR AUTONOMOUS IMPLEMENTATION** (Rev 2). Autonomous run tiến hành theo D13/D17; chỉ dừng tại hard human gate.

---

## Phụ lục A — MCP boundary (giữ từ Rev 0, không đổi)

| Server | Trạng thái | Read | Write | Destructive |
|--------|-----------|------|-------|-------------|
| `app-store-connect` | active | `asc_list_apps`, `asc_get_reviews`, `asc_get_sales_report`, `asc_get_analytics` | — | — |
| `play-console` | active | 9 read (incl 2 stub "không khả dụng") | — | — |
| `google-workspace` | active | `sheets_read/list`, `docs_read`, `drive_list/search`, `calendar_list_events` | `sheets_write/append`, `docs_append`, `calendar_create/update_event` | `calendar_delete_event` |
| `codex` (parent `.mcp.json`) | active (session) | `mcp__codex__codex`, `…codex-reply` (handoff) | — | — |
| `gpt-bridge` (`tools/gpt-bridge`) | **dormant** | `call_gpt`, `call_gpt_code` (egress) | — | — |

Bundle runtime: `tools/{asc-mcp,play-mcp,google-workspace-mcp}/server.mjs` (committed; pull-and-run OK). `dist/index.js` = build intermediate gitignored. gpt-bridge: không bundle, không trong `.mcp.json`.

## Phụ lục B — Secrets-in-git (giữ từ Rev 0)

`git ls-files config/` tracked **7 file secret**: `AuthKey_GU2LH86M24.p8` + `sa-bigquery.json`, `sa-play-console.json`, `sa-workspace.json`, `svc-handy-platform.json`, `svc-mazii-mkt.json`, `svc-mazii-community.json`. Note quyết định trong `.gitignore` (29/04/2026) chỉ liệt kê 4 → **3 file (`sa-bigquery`, `sa-play-console`, `sa-workspace`) committed ngoài tài liệu**. Đích dài hạn = D3 (env-injection + rotate + gỡ history).

---

*Hết Rev 2. Proposal APPROVED FOR AUTONOMOUS IMPLEMENTATION (local reversible). Autonomous run theo D13/D17; chỉ dừng tại hard human gate.*
