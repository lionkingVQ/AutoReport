# D6 — Legacy Skill Compatibility Matrix

> Required by decision **D6** ("legacy chưa archive — phải có compatibility matrix **trước deprecation/deletion**"). Produced during P1-batch8 (21/06/2026). This document satisfies the matrix prerequisite. It **recommends**; it does NOT execute any deletion. Decommission is an owner decision (see §4), classified **OUT_OF_AUTOMATED_SCOPE** + CRITICAL per D24.

---

## 1. Scope

Three legacy Performance skills not yet archived:
- `growth-strategist`
- `in-app-marketing-specialist`
- `monetization-specialist`

(The 4 root `.skill` files named in D6 are addressed separately — they are packaged skill bundles, not directory skills; see run-state remaining set.)

At migration time each existed in all three trees (`.agents`, `.claude`, `.codex`), byte-identical across trees modulo doc-anchor + line-endings (confirmed D14 + batch-8 pre-check). Each is **SKILL.md-only** (no `references/` assets). **As of batch-8 (this matrix's batch) the `.codex` copies were deduped** — the trio now lives in `.agents` (canonical) + `.claude` (generated) only; no legacy `.codex` copy remains. (This is the §3 non-destructive migration; the trio is NOT deleted from `.agents`/`.claude` — see §4 decommission recommendation.)

## 2. Supersession mapping (evidence-based)

The Performance department was restructured into `per-*` specialists + `performance-leader`. The legacy trio are the pre-restructure names. Mapping by mode coverage:

| Legacy skill | Modes (legacy) | Replacement | Replacement modes | Coverage verdict |
|---|---|---|---|---|
| **growth-strategist** (15336B) | 1 Funnel Analysis · 2 Flow Design · 3 Segmentation Framework · 4 Growth Review | **per-funnel-specialist** (14135B) + **performance-leader** | per-funnel: 1 Funnel Analysis · 2 Flow Design · 3 Segmentation (single-source-of-truth) + Bước 0 prep rigor + hard boundaries. performance-leader: Performance Health Review (periodic review). | **FULL** — modes 1-3 → per-funnel; mode 4 "Growth Review" (periodic health overview) → performance-leader Mode 1. per-funnel H1 is literally "Growth Strategist". |
| **in-app-marketing-specialist** (11549B) | 1 Weekly/Monthly Planning · 2 Sale Camp Execution · 3 Retention Analysis | **per-iam-specialist** (18006B) | 1 Planning · 2 Sale Camp · 3 Retention Analysis · **4 Banner Setup (new)** + Bước 0 prep. | **STRICT SUPERSET** — per-iam = all 3 legacy modes + Banner Setup + prep rigor + hard boundaries. per-iam H1 is "In-App Marketing Specialist". |
| **monetization-specialist** (17919B) | 1 Sale Planning · 2 CR Audit · 3 A/B Test Design · 4 Pricing Review | **per-monet-specialist** (18026B + 3 refs) | 1 Sale Planning · 2 CR Audit · 3 A/B Test Design · 4 Pricing Review + Bước 0 prep + **references: pricing-psychology / sale-promotion-framework / subscription-metrics**. | **STRICT SUPERSET** — same 4 modes + extracted reference frameworks + prep rigor. per-monet H1 is "Monetization Specialist". |

**Routing evidence:** legacy `growth-strategist` routes handoffs to the *old* names ("Monetization Specialist", "In-App-Marketing Specialist"); the `per-*` skills route to the *new* names (`per-monet-specialist`, `per-iam-specialist`). The CLAUDE.md skill table lists `per-funnel-specialist`, `per-iam-specialist`, `per-monet-specialist`, `performance-leader` as the active Performance set.

**Unique-content check:** legacy trio carry no `references/` assets; all SKILL.md capability is mode-level and covered by the replacements above. No unique framework/knowledge would be lost on decommission.

## 3. This run's action (non-destructive)

P1-batch8 performs the **same mechanical migration as every other skill**: consolidate canonical `.agents` (LF), regenerate `.claude` adapter, **dedup the legacy `.codex` copy**. This removes the active-`.codex`-discovery duplication (D10) without deleting any skill. Fully reversible.

It does **NOT** remove the trio from `.agents`/`.claude`. Role-duplication in canonical (two "Growth Strategist" skills, etc.) is **pre-existing** and is the subject of the §4 recommendation — not introduced by this migration.

## 4. Recommendation (DEPRECATE — pending owner decision)

**Recommended end-state: deprecate + remove the legacy trio** (per-* + performance-leader fully cover them). Gated on owner sign-off because:

1. **CLAUDE.md skill table still lists `growth-strategist`** as an active Performance skill ("Growth hypothesis, lifecycle segmentation, retention strategy — phối hợp per-funnel-specialist"). Deletion requires updating that table (remove the row, or document the alias) — a documentation change beyond mechanical migration scope.
2. **D6 gates deletion on this matrix** (now produced) plus the decision itself.
3. **D24 classifies "destructive decommission decision" as CRITICAL** (Executor xhigh + Reviewer xhigh) — not an automatic mechanical step.
4. **Consumer check needed:** confirm no workflow / KB / report references route to the legacy skill names (`growth-strategist`, `in-app-marketing-specialist`, `monetization-specialist`) before deletion. (in-app-marketing-specialist & monetization-specialist are NOT in the CLAUDE.md table → lower risk; growth-strategist IS → higher risk.)

**Proposed decommission procedure (separate CRITICAL batch, owner-approved):**
1. Grep repo for the 3 legacy names; redirect/repoint any live consumer to the per-* replacement.
2. Update CLAUDE.md skill table (remove/realias growth-strategist row).
3. `git rm -r .agents/skills/<legacy> .claude/skills/<legacy>`; drop from `.sync-manifest.json`; update expected-skill-discovery.json.
4. xhigh-reviewed batch; fresh-ephemeral discovery confirms the legacy names no longer resolve and per-* still resolve.

Until then, the trio remain migrated-but-live in canonical (no `.codex` dupe).

## 5. Status

- Compat-matrix prerequisite (D6): **SATISFIED** by this document.
- Mechanical migration (dedup `.codex`): **executed in P1-batch8**.
- Decommission/deletion: **DEFERRED — owner decision** (OUT_OF_AUTOMATED_SCOPE, CRITICAL).
