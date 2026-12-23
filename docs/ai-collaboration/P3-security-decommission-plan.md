# P3 — Security, Decommission & Activation Plan (PLAN-ONLY)

> **Status:** PLAN-ONLY. Nothing here was executed. No secret file contents were read or printed (inventory is filenames + reference points only). All items below are **owner-gated** — they touch credentials, git history, deployment, or are explicit trade-offs against the repo's ƯU TIÊN SỐ 1 (zero-setup / "pull về là chạy").
> **Cập nhật:** 21/06/2026 | **Nguồn:** P3 inventory (config/ listing, .mcp.json refs, .gitignore, tools/).

---

## 0. Context & boundary

The AI-collaboration skill migration (P0–P1) is filesystem-complete. P3 covers the **operational hardening + decommission + activation** work that the migration surfaced but that is OUT of automated scope (credentials, history rewrite, deployment, cross-system decommission). Each item: **what / why / how / risk / owner-action**.

## 1. Credential inventory (no contents read)

`config/` holds these credential-bearing files, **committed to the repo** (GitHub `eup-repo/eUp-Marketing-Agents`, private — was GitLab until 18/08/2026, renamed from `mazii_strategy` on 18/09/2026) by deliberate design — `.gitignore` lines 31–36 state *"Credentials trong config/ được COMMIT vào repo"* to satisfy zero-setup:

| File | Used by | Type |
|------|---------|------|
| `AuthKey_GU2LH86M24.p8` | app-store-connect MCP (`ASC_P8_PATH`) | Apple private key (.p8) |
| `svc-handy-platform.json` | play-console MCP (`GOOGLE_SERVICE_ACCOUNT_KEY`) | GCP service-account key |
| `sa-workspace.json` | google-workspace MCP | GCP service-account key |
| `svc-mazii-community.json` | Sheets/Docs scripts | GCP service-account key |
| `svc-mazii-mkt.json` | Play raw data / BigQuery | GCP service-account key |
| `sa-bigquery.json`, `sa-play-console.json` | (per credentials-registry.md routing) | GCP service-account key |
| `team-calendars.json`, `team-roster.md` | calendar/identity (non-secret config) | config (not secret) |

Plus **inline** in `.mcp.json`: `ASC_KEY_ID`, `ASC_ISSUER_ID` (identifiers, not secrets, but pin the key).

**Security posture (honest):** committing private keys + SA JSON to version control means anyone with repo (or git-history) access holds live credentials. This is an accepted trade-off for an internal marketing repo prioritizing zero-setup. P3 documents the hardening path; **adopting it is a conscious decision to trade some zero-setup convenience for least-privilege secret handling.**

## 2. Env-injection (hardening option — trades against zero-setup)

**What:** stop committing secret files; load them from environment / a secret store at runtime.
**How (incremental, keeps most of zero-setup):**
1. `.mcp.json` already reads paths from `config/…`. Change MCP env to read **file paths from env vars** with a committed fallback OR read the secret **value** from env (`GOOGLE_SERVICE_ACCOUNT_KEY` accepts a path; a wrapper could accept inline JSON via env).
2. Provide a `config/.env.example` (committed, no secrets) + a `setup.py` step that, if env vars / a local untracked `config/*.json` are absent, prints exactly which files the owner must drop in (one-time per machine).
3. Move the real secret files to **untracked** (`.gitignore` them) + distribute out-of-band (1Password / GCP Secret Manager / shared vault).
**Risk:** breaks "pull về là chạy" for anyone without the secrets → contradicts ƯU TIÊN SỐ 1. **Owner must decide** whether the team accepts a one-time per-machine credential drop. **Recommendation:** if the repo is private + access-controlled, the current model may be acceptable; if it will ever be shared wider or mirrored publicly, env-injection becomes mandatory.

## 3. Rotation

**What:** rotate every credential currently committed (they must be assumed exposed to anyone who ever had repo/history access).
**How:** for each GCP SA → create new key in GCP IAM, update the (now-untracked/env) file, delete old key. For ASC `.p8` → revoke key `GU2LH86M24` in App Store Connect, generate new, update `ASC_KEY_ID`/`ASC_P8_PATH`.
**Order:** rotate **after** §2 (env-injection) + §5 (history cleanup), else the new keys re-enter git history.
**Risk:** brief MCP downtime during cutover. **Owner-action** (requires GCP/Apple console access — outside Claude's tools).

## 4. Rollback (of the skill migration)

The migration is fully reversible via git (every batch is an isolated commit):
- **Full rollback:** `git revert` the ai-collab range (a30a973…edef899) in reverse, or `git checkout <pre-migration-sha> -- .agents .claude .codex .gitattributes` then commit. Pre-migration base = `7121fc6` (run base_commit).
- **Per-skill rollback:** each P1 batch commit is independent; revert a single `ai-collab(P1-batchN)` commit to restore that skill's `.codex` copy + remove its canonical/manifest entry.
- **Generator/manifest:** if `.claude` adapters need rebuilding from a rolled-back `.agents`, run `python scripts/sync_skills.py --write` (or `--only <skill>`).
- **No data risk:** migration only touched skill trees + docs + .gitattributes; no `Raw Data/`, no credentials, no business logic.

## 5. Git-history cleanup (only if §2 adopted)

**What:** if secrets are removed from the working tree (§2), they still live in history → scrub.
**How:** `git filter-repo` (preferred) or BFG to purge `config/*.json` + `config/*.p8` from all history; force-push; every collaborator re-clones.
**Risk:** **history rewrite + force-push** — destructive, coordinated, breaks open MRs/clones. **Owner-action only.** Skip entirely if §2 is not adopted.

## 6. gpt-bridge decommission (D5)

**Finding:** `tools/gpt-bridge/` (package.json + package-lock.json) is present. D5: *"gpt-bridge: decommission dài hạn. Foundation: chỉ audit + đánh dấu deprecated, chưa xoá nếu còn consumer."*
**Plan:** (a) grep for live consumers of gpt-bridge (`.mcp.json` does NOT register it — only asc/play/google-workspace are registered; gpt-bridge appears unregistered → likely already inert). (b) If no consumer, mark deprecated (README note) for one cycle, then `git rm -r tools/gpt-bridge` in a dedicated reviewed commit. (c) Confirm no `setup.py`/`build.py` step depends on it.
**Status:** appears safe to deprecate (not in active `.mcp.json`), but **verify no out-of-band caller** before deletion. Owner-confirmed deletion = a small CRITICAL batch.

## 7. Script hygiene

**What:** the migration added `scripts/sync_skills.py`, `check_skill_drift.py`, `test_skill_sync.py`. Plus the existing audit/extract scripts.
**Plan:** (a) confirm `requirements.txt` lists every third-party import the new scripts use (portability rule). (b) ensure new scripts use relative paths + `tempfile`/scratchpad (no hardcoded `d:\…`). (c) the overlay-builder used this run lives in scratchpad (not committed) — if the team wants it reusable, promote `build_overlay.py` to `scripts/` with tests; otherwise it stays a one-off. **No secret handling in any new script** (verified: sync_skills only touches skill trees).

## 8. ACTIVATION CHECKLIST (ordered, owner-facing)

To take the migration from "filesystem-complete" to "fully live for both platforms":

1. **[DECISION] D26 — description cap (16 skills).** Choose (A) shorten ≤1024 with reviewed diffs / (B) generator frontmatter-overlay enhancement / (C) accept Claude-only. Until done, 16 skills are Claude-only at runtime (Codex rejects them). See `D26-description-cap-resolution.md §6`. **This is the highest-value unblock** (60% of skills).
2. **[DECISION] em-thu-ky** — frontmatter divergence (Observer vs Recorder). Choose unify-to-newer (recommended) / generator-enhancement / accept. See `em-thu-ky-deferred-frontmatter-divergence.md`. Then migrate it (the only un-migrated skill; still dupes in `.codex`).
3. **[DECISION] Legacy decommission** — growth-strategist / in-app-marketing-specialist / monetization-specialist (superseded by per-*). See `D6-legacy-compat-matrix.md`. Owner-gated CRITICAL batch (also update CLAUDE.md skill table).
4. **[OPTIONAL] Security hardening** — §2 env-injection → §5 history cleanup → §3 rotation (only if the team accepts the zero-setup trade-off).
5. **[OPTIONAL] gpt-bridge** — §6 deprecate/decommission after consumer check.
6. **[VERIFY] Re-run the discovery gate** after D26 + em-thu-ky resolved → expect 0 desc-over-1024 among migrated skills + 0 `.codex` leftovers.
7. **[OPS] Codex MCP** — restart the long-running Codex mcp-server once (so its cached skill registry picks up the deduped `.codex` + canonical `.agents`). Runtime discovery already validated via fresh ephemeral; this just refreshes the persistent server.

## 9. What is DONE (no action needed)

- 28/28 migratable skills canonical in `.agents`, adapters generated to `.claude`, legacy `.codex` deduped (only em-thu-ky remains).
- Generator (`sync_skills.py`) + drift check + 55 unit tests; `.gitattributes eol=lf`; manifest ownership.
- Ghost-path fixes (P0.2), permission-enforcement design (P2), 0 stray canonical doc-anchors, 0 broken frontmatter.
- Every batch independently reviewed by Codex (read-only) + committed atomically.
