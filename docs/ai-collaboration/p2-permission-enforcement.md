# P2 — MCP Permission Enforcement (deliverable + plan) — Rev 1 (post security review)

> **Phase:** P2 (D25 order: P0✓ → **P2** → P1 → P3 → final). **Risk tier:** CRITICAL (D24 → security review gpt-5.5/xhigh).
> **Scope rule:** local deliverables implemented + reviewed now; items needing MCP **deployment/restart** or **external admin** → `OUT_OF_AUTOMATED_SCOPE` (NOT blocked), with complete plan + validation criteria. No MCP restart; no edit to `.claude/settings.local.json`, `CODEX_HOME/*`, `config/*` secrets; no permission broadening to let Codex write `.agents/.codex` (keep D21 Option A); no `danger-full-access`; no external actions.
> **Rev 1 incorporates security-review findings (thread 019ee5f3): precise local/activation split, G3 residual gap, validation rigor, G4 criteria, settings.local.json untrack process, missing-controls.**

---

## 1. Source of truth
Permission matrix = `architecture-proposal.md §6`. This deliverable converts each `instruction-only` gap into (a) a **technically-enforced** control, (b) a **local-implementable** source/test deliverable whose **deployment** is OUT_OF_AUTOMATED_SCOPE, or (c) `human-process` where no technical control is feasible in scope.

## 2. Already-true enforcement (document; no work)
- **E1.** Codex default `workspace-write` is **read-only recursive on `.agents/**` and `.codex/**`** (verified P0.4b BLOCKED, D21) — sandbox-enforced. **Scope of E1 = ONLY these two trees.**
- **E2.** No Codex→Claude reverse MCP exists → one-way handoff MCP-enforced (by absence). Never build it.
- **E3.** `gpt-bridge` not in any active `.mcp.json`, not bundled → inactive (no egress). Decommission = P3.

## 3. Gaps — corrected classification (local-source vs deployment/restart vs human-process)

| # | Gap | Current enforcement | LOCAL deliverable (do/spec now) | OUT_OF_AUTOMATED_SCOPE (deploy/restart/external) |
|---|---|---|---|---|
| G1 | google-workspace single server = read+write+destructive | instruction-only + harness prompt | **Source-level capability split** in `tools/google-workspace-mcp/src/index.ts`: gate tool registration by an env capability flag (e.g. `GW_CAPS=ro|rw`) so a server instance advertises ONLY its allowed tools (server-enforced allowlist, not just config duplication); rebuild bundle; **isolated MCP protocol tests** (tools/list shows correct subset). | `.mcp.json` deployment of `google-workspace-ro` + `google-workspace-rw` instances + **MCP restart**. |
| G2 | `calendar_delete_event` confirm only in description | instruction-only | **Source hard-gate**: require `confirm===true` AND env `GW_ALLOW_DESTRUCTIVE=1`, else refuse with error (no API call); rebuild; **isolated negative tests** (missing/false confirm → refused, external mocked). | Deployment + restart so the running server enforces it. |
| G3 | Codex write-scope beyond task contract | **PARTIAL**: sandbox enforces `.agents/.codex` (E1) ONLY; other workspace paths (`scripts/`, `Reports/`, …) writable under `workspace-write` → per-task `allowed_write_paths` is **instruction/human-process**, NOT technically enforced | **Spec** a per-task write-scope control: either a custom Codex sandbox profile (writable-roots per batch) or a pre-commit/CI guard that rejects out-of-`allowed_write_paths` changes per batch. | Activating a custom sandbox profile (restart/config) → OUT_OF_AUTOMATED_SCOPE; **residual gap remains until then** (mitigated by per-batch contract + Claude review + Reviewer scope check). |
| G4 | Secret values in `config/` readable | instruction-only | — (no local action; secrets untouched) | **P3** credential migration (external/admin). Criteria in §5. |
| G5 | `.claude/settings.local.json` treated as RBAC | not-enforced-as-RBAC | **Doc** human-process: it is a per-machine convenience allowlist, NOT repo RBAC. **Untrack process** (human): `git rm --cached .claude/settings.local.json` (keeps local file), add to `.gitignore`, move shared non-secret perms to `.claude/settings.json`. (Claude MUST NOT edit/untrack it now — preserved external.) | The untrack commit itself = human action (touches a preserved file). |
| G6 | `Raw Data/`, `Finalized/`, `proposals/Approved` immutability | instruction-only | **Optional** `scripts/check_immutable_paths.py` CI guard (rejects commits touching these). | n/a |

## 4. Validation method (no live restart) — corrected
- Source syntax: `node --check tools/google-workspace-mcp/server.mjs` (necessary, NOT sufficient).
- **Behavioral proof (the real validation):** launch the **staged** rebuilt bundle as an **isolated MCP server process** (separate from the live one — e.g. `node tools/google-workspace-mcp/server.mjs` with test env + a minimal stdio MCP client, or `codex mcp`/an isolated harness), then:
  - `tools/list` shows the correct RO vs RW subset (G1).
  - Negative tests: `calendar_delete_event` with missing/`false` confirm OR without `GW_ALLOW_DESTRUCTIVE` → **refused, no external API call** (external calls **mocked**) (G2).
  - Positive test (mocked) for an allowed tool.
- This validates the rebuilt bundle WITHOUT touching/restarting the live MCP. Live activation (pointing `.mcp.json` at the new servers + restart) stays OUT_OF_AUTOMATED_SCOPE.

## 5. OUT_OF_AUTOMATED_SCOPE register (NOT blocked — human/external/restart) — with validation criteria

| Item | Why out of scope | Pending human action | Validation criteria |
|------|------------------|----------------------|---------------------|
| G1/G2 deployment | `.mcp.json` edit + MCP restart | Deploy `-ro`/`-rw` (or capability-flagged) servers + restart MCP | After restart: tools/list per server = correct subset; `calendar_delete_event` refuses without `confirm:true`+`GW_ALLOW_DESTRUCTIVE`; read-only server has zero write tools |
| G3 custom sandbox profile | profile activation = config + restart | Define + activate per-task writable-roots profile (security-reviewed) | Codex write outside `allowed_write_paths` is sandbox-refused (negative test); protected trees still RO |
| G4 credential migration | external admin + secret handling | P3: env/secret injection; rotate/revoke; history cleanup | secret NOT in workspace nor git history (history scan clean); runtime reads creds via env/secret-manager; old SA keys + `.p8` rotated/revoked on provider; `git ls-files config/` shows no secret blobs |
| G5 untrack settings.local.json | touches a preserved/user file | `git rm --cached` + gitignore + move shared→settings.json | file untracked but present locally; no per-machine paths in tracked config; shared perms in settings.json |

## 6. Missing controls captured (from review) → tracked as specified deliverables
1. **Per-task filesystem enforcement** for `allowed_write_paths` (G3) — spec'd; activation OUT_OF_AUTOMATED_SCOPE.
2. **Server-side tool allowlist + least-privilege RO/RW credentials/scopes** (G1) — source deliverable; ideally RO server uses a read-scoped SA, RW a write-scoped SA (credential split = P3 overlap).
3. **Isolated MCP protocol negative tests** for destructive paths (G2/§4).
4. **Untrack process** for the already-tracked `settings.local.json` (G5).

## 7. Precedence note (resolves review non-blocking item)
D23 removed the **MCP-restart human GATE that pauses Claude**. The "restart MCP" entry under Human-approval-boundaries means **Claude never restarts the MCP itself**; restart is a **user/external ACTIVATION action** → such activation items are `OUT_OF_AUTOMATED_SCOPE`, and Claude continues other local work rather than pausing. Both statements hold: Claude does not restart and does not stop waiting for one.

## 8. P2 acceptance
P2 local-scope DONE when: this deliverable (Rev≥1) reviewed PASS (gpt-5.5/xhigh) with correct classification + criteria; G1/G2/G3 source/test deliverables either implemented+isolated-tested OR specified as ready local sub-batches with deployment marked OUT_OF_AUTOMATED_SCOPE; G4→P3; no `.claude/settings.local.json`/secret/external mutation executed. Then proceed to P1 (D25).
