# Artifact — social-campaign-holder canonical platform-attribution

> Surfaced during P1-batch7 migration (21/06/2026). Classification: **OUT_OF_AUTOMATED_SCOPE (content-decision)**. Not a migration defect. Logged per FINAL AUTONOMY OVERRIDE ("surface decisions as artifacts + continue") — does NOT block the batch.

---

## Observation

During the batch-7 dedup-safety pre-check (3-tree compare of `social-campaign-holder`), the only `.agents` ↔ legacy `.codex` differences were:

1. **Doc-anchor** — canonical `.agents` references `AGENTS.md`; legacy `.codex` referenced `CLAUDE.md`. Expected/correct (canonical uses the Codex doc anchor; generator swaps to `CLAUDE.md` for the `.claude` adapter).
2. **Platform-attribution string** — in template/example report-headline samples, canonical `.agents` hardcodes `> Phân tích bởi: Claude Code (Social Campaign Holder)` whereas legacy `.codex` had `> Phân tích bởi: Codex (Social Campaign Holder)`.

Files carrying #2:
- `projects/mazii/context.md`
- `projects/_template/context.md`
- `references/mazii-context.md`

## Why this is not fixed in this batch

- These strings live in **template/example context files** (report-headline format samples), not in operative skill instructions. No skill logic, framework, threshold, or knowledge differs.
- The `Claude Code` value is **pre-existing canonical content**, not introduced by this migration. Rewriting it would violate surgical scope (CLAUDE.md "Surgical Edits" — every changed line must trace to the request; mechanical migration ≠ content edit).
- Migration faithfulness is intact: `.agents` → generated `.claude` produces no content diff; dedup loses no skill knowledge.

## Residual effect (minor, cosmetic)

Post-dedup, when Codex reads the canonical skill, the template report-headline examples attribute to "Claude Code". A Codex-run report that copies the template verbatim would show the wrong authoring agent in the `Phân tích bởi` field unless the runtime fills it correctly (the report-headline rule already requires `[Vị trí] - [Tên]` from session identity, so the agent-name token is normally replaced at use time).

## Recommended resolution (for a later content pass — NOT this run)

Pick one, decide with the skill owner:
- **(A) Platform-neutral placeholder** — replace the sample value with `[Agent runtime]` / `[tác nhân]` in the template examples (single canonical value, correct for both platforms).
- **(B) Per-platform overlay** — use the generator's `claude:only` / `codex:only` HTML-comment overlay so Claude sees "Claude Code" and Codex sees "Codex" in the sample.
- **(C) Accept as-is** — treat "Claude Code" as the default project authoring label; rely on the report-headline rule to override at runtime.

Recommendation: **(A)** — cheapest, removes the platform-coupling entirely, no overlay machinery. Defer to a dedicated content-edit task; out of scope for the mechanical P1 migration.
