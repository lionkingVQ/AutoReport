# AI Collaboration — Decision Log (source of truth, không tự thay đổi)

> Bản ghi quyết định cố định cho autonomous AI-collaboration migration. Session memory KHÔNG phải source of truth — file này, `autonomous-run-state.json` và `autonomous-run-journal.md` mới là.
> **Cập nhật:** 20/06/2026 | **Run owner:** Claude (coordinator) | **Authorized by:** Leader MKT - LuongTD

---

## Role boundaries (cố định)
- **Claude** = sole coordinator, architecture owner, Marketing Decision Engine, final acceptance authority.
- **Codex Executor** = engineering implementation worker.
- **Codex Reviewer** = independent engineering reviewer (fresh thread mỗi review).
- **User** = authority cho business decision + irreversible/external action.

## One-way handoff (cố định)
- Chỉ **Claude → Codex**. KHÔNG MCP Codex→Claude, KHÔNG để Codex gọi Claude, KHÔNG recursive delegation, KHÔNG hai agent ghi cùng file cùng lúc, KHÔNG để Codex quyết marketing direction.

## Model policy (cố định — D18)
- Executor: `model = gpt-5.5`, `model_reasoning_effort = xhigh`, cwd `D:\eUp\Mazii\mazii-strategy`, sandbox `workspace-write`, approval `never`.
- Reviewer: `model = gpt-5.5`, `model_reasoning_effort = xhigh`, sandbox `read-only`, approval `never`, **fresh thread mỗi review**.
- Follow-up: `codex-reply` trên executor thread (kế thừa model/reasoning).
- KHÔNG silent fallback. Nếu MCP reject/fallback/không pin được → hard stop, ghi blocker, báo user.
- **VERIFIED 20/06/2026:** probe thread `019ee4b5-711f-7393-99bc-daf2b1aa04fe` → rollout `session_meta` xác nhận `"model":"gpt-5.5"`, `"reasoning_effort":"xhigh"`, cwd đúng, cli 0.140.0-alpha.19, provider openai. Không fallback. Gate #10 PASS.
- KHÔNG sửa global `C:\Users\Admin\.codex\config.toml`.

## Canonical skill architecture (Revised Option B — D1)
- `.agents/skills` = **canonical** repository skill source. Codex đọc trực tiếp (official discovery: `$CWD/.agents/skills` → repo root → `$HOME/.agents/skills` → `/etc/codex/skills` → bundled). Cwd phải trong `mazii-strategy`.
- `.claude/skills` = **generated adapter/mirror** cho Claude Code (Claude Code KHÔNG đọc `.agents/skills`).
- `.claude/workflows` = Claude-only orchestration (KHÔNG sinh, KHÔNG đưa vào `.agents`).
- `.codex/config.toml` = Codex project config (giữ).
- `.codex/skills` = **legacy migration source** trong chuyển đổi; KHÔNG phải discovery path; KHÔNG generate; KHÔNG xoá toàn bộ trong Foundation.
- Không duy trì 3 full skill tree sau migration.

## Decisions D1–D20

| ID | Quyết định |
|----|-----------|
| D1 | Revised Option B (canonical `.agents` + Codex direct discovery + `.claude` generated adapter + no long-term `.codex/skills`). |
| D2 | Promote nội dung mới hơn từ `.claude` vào `.agents` **sau semantic comparison** (bảo toàn mode/schema/workflow-dep/references/trigger/output-contract/input-gate/fail-loud). Không dùng timestamp. |
| D3 | Secrets — đích dài hạn: env/secret injection + rotate + gỡ Git history. **Foundation chỉ LẬP PLAN**; không xoá/rotate/rewrite/làm gãy MCP. "Giữ key trong private repo" KHÔNG còn là target hợp lệ. |
| D4 | Sửa active runtime ghost path `d:\mazii-strategy` (file/line/loại/replacement). AGENTS.md KHÔNG nằm trong list (đã verify không chứa ghost path runtime). |
| D5 | gpt-bridge: decommission dài hạn. Foundation: chỉ audit + đánh dấu deprecated, chưa xoá nếu còn consumer. **[SUPERSEDED 22/06/2026 — LuongTD]** Thay vì xoá, đã refactor gpt-bridge bỏ OpenAI API SDK → spawn `codex exec` (OAuth ChatGPT, không cần `OPENAI_API_KEY`), khử cả 2 lý do gốc của D5 (egress API + auth incompatibility); đăng ký lại trong `.mcp.json`. Vẫn giữ ràng buộc một chiều Claude→Codex. |
| D6 | Legacy chưa archive (`growth-strategist`, `in-app-marketing-specialist`, `monetization-specialist`, 4 root `.skill`). Phải có compatibility matrix trước deprecation/deletion. |
| D7 | Codex discovery = official `.agents/skills`. Verify runtime ở P0.3. |
| D8 | Pilot: `social-media-leader` + `social-media-auditer` + `tiktok-post-analysis`, theo Revised Option B (không sinh `.codex/skills`). |
| D9 | Generator = **full generated mirror** `.agents/skills` → `.claude/skills`. Canonical `.agents`; Codex đọc `.agents` trực tiếp; `.claude/skills` generated target; `.codex/skills` legacy source; KHÔNG generate `.codex/skills`; KHÔNG xoá toàn bộ `.codex/skills` trong Foundation. |
| D10 | Kiến trúc chỉ phụ thuộc official `.agents/skills`. Codex đọc `.claude/skills` chỉ là runtime diagnostic. Nếu Codex discover **cả hai** tree → duplicate cùng tên **KHÔNG vô hại** = blocking; phải implement explicit exclusion/dedup trước P1; không để 2 phiên bản cùng tên trong selector. |
| D11 | `skill-creator-enhanced` = skill **độc lập** tại `.agents/skills/skill-creator-enhanced`. Không merge/deprecate/rename. Chỉ xét hợp nhất sau compatibility matrix riêng. |
| D12 | Doc freeze mở cho **P0.2c path-only** trong CLAUDE.md + README.md + config/credentials-registry.md. Chỉ sửa đúng ghost path; không refactor nội dung khác. |
| D13 | Security ordering: 1) P0 Foundation+pilot; 2) P2 permission enforcement trước broad P1 nếu không làm mất MCP session; 3) P1 remaining; 4) P3 credential plan-only. P2 cần restart MCP → chuẩn bị config + đánh dấu pending human gate, KHÔNG activate trong session; có thể tiếp P1 không phụ thuộc activation nếu Reviewer xác nhận an toàn. |
| D14 | **Byte-identical correction = 9** (không phải 11). Verified bằng Codex thread `019ee4b8-23c3-7e12-bfc0-8369f5cef59c` (raw SHA-256 full tree) + Claude independent spot-check. 9 = growth-strategist, in-app-marketing-specialist, monetization-specialist, per-funnel-specialist, per-iam-specialist, researcher, social-media-auditer, ua-aso-producer, visualizer. brand-auditor + the-dreamer reclassify byte-identical→semantic-equivalent (codex CRLF). |
| D15 | Generated marker safety: sidecar manifest/hash = ownership source. Binary copy byte-for-byte. KHÔNG chèn marker tùy tiện vào JSON/YAML/source. Warning trong SKILL.md chỉ SAU closing YAML frontmatter nếu test chứng minh parser không hỏng. Unknown/manual target KHÔNG xoá. Manual edit fail loud. Không silent overwrite. |
| D16 | Codex dùng từ P0.1 (P0.1 đã là engineering). P0.5 = "Full end-to-end acceptance/dogfood test sau pilot" (KHÔNG gọi là lần đầu dùng Codex). |
| D17 | Autonomous checkpoint: mỗi batch phải PASS independent Codex review + Claude acceptance → tự động tiếp; chỉ dừng tại hard human gate. (Thay "DỪNG sau mỗi batch chờ user duyệt".) |
| D18 | Model policy (xem trên) — explicit, fresh Reviewer thread/batch, không silent fallback. |
| D19 | Context persistence: decision log + state file + journal + review packet/batch + Git evidence. Session memory không phải source of truth. |
| D20 | Proposal status → `APPROVED FOR AUTONOMOUS IMPLEMENTATION` (local reversible); external/credential vẫn cần approval riêng; bỏ "chờ duyệt"; OI-1/2/3 → resolved. |
| D21 | **Protected Skill Tree Operations.** Codex default workspace-write KHÔNG ghi được `.agents/**` hoặc `.codex/**` (read-only đệ quy — verified). **Claude** thực hiện exact mechanical move/copy/delete trong approved bounded batch contract cho 2 tree này; **Codex review actual diff read-only**. Business/semantic = Claude; engineering design + tests + review = Codex. KHÔNG Option B trong P0.4; KHÔNG danger-full-access; custom permission profile (nếu cần) thiết kế + security-review riêng ở P2. |
| D22 | **Discovery Restart Gate (two-layer acceptance).** (A) Filesystem/static acceptance = **per-batch** (canonical path, raw hashes, on-disk dedup, refs, generator/drift, diff scope, tests, Codex reviewer đọc actual paths + Git diff). (B) Runtime discovery acceptance = **phase-level, MỘT LẦN tại P0.5** sau khi mọi P0.4 migration xong + 1 lần user restart Codex MCP + fresh session xác nhận registry rescan. Stale registry trong long-running MCP = **expected env state**, KHÔNG phải defect; KHÔNG dùng cached registry làm P0.4 static evidence; KHÔNG sửa `CODEX_HOME/state_5.sqlite`. Gom skill-location changes thành tranche; chỉ restart MCP tại P0.5 (tránh restart sau từng skill). |
| D18-note | Model reasoning effort: P0.4-resume(prev) dùng `high` theo user; phiên này user **revert về `xhigh`**. D18 = gpt-5.5/xhigh (current). |
| D23 | **Process-Isolated Discovery Validation (SUPERSEDES D22 restart gate).** FINAL AUTONOMY OVERRIDE (user): KHÔNG restart MCP thủ công; KHÔNG human gate giữa phase; KHÔNG dừng sau Reviewer PASS; chạy tới hết approved scope; **intentional stop DUY NHẤT = Codex quota/rate-limit/service unavailable**. Runtime discovery gate dùng **fresh standalone `codex exec --ephemeral`** (read-only, đúng repo root, tự load current repo state → không stale) thay vì user MCP restart. Per-batch Reviewer vẫn qua MCP nhưng review actual paths/Git diff (không dùng stale registry). KHÔNG sửa `CODEX_HOME/state_5.sqlite`; KHÔNG kill/restart MCP/Codex app/Claude Code. Restart MCP KHÔNG còn là hard human gate. |
| D24 | **Adaptive model policy (quota-aware).** Luôn `gpt-5.5`, không silent fallback. STANDARD (mechanical path fix / byte-identical / normalized-equiv / drift check / docs / fresh discovery diagnostic): Executor high + Reviewer high. CRITICAL (P2 security / major-functional drift / platform-specific transform / destructive decommission decision / final acceptance): Executor xhigh + Reviewer xhigh. REVIEW-CRITICAL (generator changes / P0.5 e2e / P3 plan / final review): Executor high + Reviewer xhigh. Mỗi review packet ghi risk_tier + executor_reasoning_effort + reviewer_reasoning_effort. KHÔNG xhigh cho mọi mechanical batch. |
| D26 | **Codex 1024-char description cap (P1 design item).** Codex `codex_core` rejects any SKILL.md frontmatter `description` > 1024 chars ('invalid description: exceeds maximum length of 1024 characters'); such skills FAIL to load in Codex. Pre-existing for ~11 `.agents` skills (surfaced by P0.5 fresh-ephemeral). 3 pilots <=1024 (OK). P1 MUST resolve per-skill for Codex discoverability: (a) shorten canonical description (affects Claude Skill-tool triggering — review), (b) per-platform description (Codex frontmatter <=1024 via overlay; Claude full), or (c) accept Claude-only (not Codex-discoverable). Surface to user. Claude SKILL.md frontmatter has no such cap. |
| D25 | **Phase order (D13 enforced): P0 → P2 → P1 → P3 → final acceptance.** KHÔNG nhảy P0.5→P1 mà hoãn P2. P2 local deliverables (config/policy/docs) implement+review; item external/admin-only → artifact `OUT_OF_AUTOMATED_SCOPE` (KHÔNG phải BLOCKED), tiếp tục. P3 plan-only. P1 writes sequential one-writer (Workflow fan-out chỉ cho read-only inventory/analysis). Maintain `expected-skill-discovery.json`; 1 fresh-ephemeral discovery sau toàn bộ P1 (không sau từng skill). |

## Human approval boundaries (hard gates — KHÔNG tự làm)
Push · open PR · merge · publish · ghi external Google Sheets/Docs/Calendar · đổi Ads/App Store/Play Console · rotate/revoke/delete credential · rewrite Git history · hiển thị secret · restart MCP · đổi production env · đổi business/marketing direction · bypass approval qua agent khác · `danger-full-access`.

## Decisions KHÔNG được tự thay đổi
Role boundaries · one-way handoff · model policy · canonical architecture (D1/D9) · D10 dedup-blocking · D11 skill-creator-enhanced độc lập · D3 secrets plan-only · human gates. Thay đổi các mục này = cần user.

## P0.3 — Discovery verification (VERIFIED 20/06/2026, read-only)
Nguồn: Codex diagnostic thread `019ee519-cc5a-7420-b97b-8009844132ab` + cross-check authoritative session rollout `rollout-...-019ee519.jsonl` (session_meta skill registry).
- **OI-1 → RESOLVED = NO.** Codex KHÔNG discover `.claude/skills`. Skill source roots thực tế: repo `.agents/skills` + repo `.codex/skills` + bundled `$CODEX_HOME/skills/.system` + plugins cache. (`.claude/skills` chỉ xuất hiện trong rollout dưới dạng prose của AGENTS.md, KHÔNG phải discovery locator.) ⇒ generated `.claude/skills` adapter an toàn, Codex không double-discover nó.
- **NEW BLOCKING (OI-1b, D10 áp dụng):** Codex discover ĐỒNG THỜI `.agents/skills` VÀ `.codex/skills` ⇒ **duplicate discovery THỰC TẾ ĐANG XẢY RA** (vd `social-media-auditer`, `social-media-leader`, `visualizer`, `researcher`, `skill-creator` xuất hiện 2 lần — 1 từ mỗi tree). Đây đúng là blocking condition D10.
  - **Dedup mechanism (bắt buộc):** mỗi skill khi consolidate vào canonical `.agents/skills` → **gỡ bản `.codex/skills/<skill>` tương ứng** (theo P1-gate: canonical PASS + generated PASS + ref-check PASS + Reviewer PASS + rollback commit). Đây là điều kiện để hết duplicate, KHÔNG còn là cleanup tùy chọn.
  - **Hệ quả P0.4 pilot:** pilot skill nào tồn tại trong `.codex/skills` (social-media-auditer, social-media-leader; tiktok-post-analysis sau khi migrate vào `.agents`) PHẢI gỡ bản `.codex` trong cùng batch (sau gates) để pilot thật sự khử duplicate.
  - **Hệ quả D9/D10:** `.codex/skills` không chỉ "legacy source decommission sau" — nó là discovery path ĐANG hoạt động gây dupes, nên decommission per-skill là yêu cầu dedup. Full dedup hoàn tất khi mọi skill chung đã rời `.codex/skills`.

## Current assumptions
- Codex discover repo skills từ `.agents/skills` + `.codex/skills` (verified P0.3); KHÔNG đọc `.claude/skills` (verified). Dedup = decommission `.codex/skills/<skill>` per-skill khi migrate.
- Repo private (chưa xác nhận tuyệt đối) — không dựa vào để giảm nhẹ D3.
