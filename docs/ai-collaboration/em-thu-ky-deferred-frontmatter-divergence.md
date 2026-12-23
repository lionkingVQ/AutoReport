# Decision Needed — em-thu-ky migration deferred (frontmatter divergence + version skew)

> Surfaced during P1-batch15 (21/06/2026). Classification: **OUT_OF_AUTOMATED_SCOPE — owner decision + possible generator enhancement**. em-thu-ky is the ONE skill not migrated in P1. Per FINAL AUTONOMY OVERRIDE ("surface decisions as artifacts + continue"), the run continued to ua-leader without migrating em-thu-ky. Reverted to HEAD clean state (no partial migration committed).

---

## What blocked it

em-thu-ky has **two substantially different committed versions** (not just doc-anchor / token / Workflow-block divergence like other platform-specific skills):

| | `.codex` (Codex) | `.claude` (Claude) |
|---|---|---|
| SKILL.md | 444 lines | 580 lines |
| H1 | "Knowledge Base **Observer**" | "Knowledge Base **Recorder**" |
| Activation | auto-observe whole session | **on-demand only** (KHÔNG tự động kích hoạt) |
| Features | KB recording + proposals + quick report | + **Marketing Report Sheet Fill mode** + **Google Calendar team management** |
| `description` (frontmatter) | ~276 chars (Observer) | ~723 chars (Recorder + Sheet + Calendar) |
| `references/calendar-system.md` | absent | present (Claude-only) |
| diverging lines | — | 145 |

Git history shows the Claude extras were **feature additions** never ported to Codex (`7bb6017 feat(em-thu-ky): Marketing Report Sheet Fill mode`; `a386e52 feat: calendar MCP + lịch team`). So this is **version skew**, not intentional platform-specialization.

## Why the overlay mechanism can't encode it

The `claude:only`/`codex:only` overlay mechanism (skill-canonical-convention.md §2.2) works for **markdown BODY** content: markers are inert HTML comments, the generator strips/unwraps them, Codex label-skips them.

It does **NOT** work for **YAML frontmatter** (the `description:` field, which genuinely differs here):
- Codex reads canonical frontmatter **raw** (no Codex-side transform). HTML-comment markers inside YAML either **break the parse** (verified: review thread 019ee673 — closing `---` fence got glued to a marker, `description: >` continuation lines lost their indentation) or **pollute the parsed scalar** (markers + both descriptions become literal description text).
- A single canonical frontmatter can therefore hold only **one** valid `description`.

Body divergence WAS encodable (the build verified generator==Claude and codex_view==Codex byte-exact for the body; 14 claude:only + 13 codex:only spans). Only the **frontmatter description** is unencodable.

## The forced-choice trade-off (why a mechanical migration is wrong here)

- **Faithful-to-Claude is the hard requirement** (Claude Code is the actively-used platform). So canonical `description` must be the **Claude** one → generated `.claude` stays correct.
- But then **Codex reads the Claude description** → Codex's em-thu-ky would advertise Calendar + Sheet-Fill features its Observer body cannot perform → it could trigger on "lên lịch"/"điền sheet" and then fail the user. em-thu-ky is the always-on secretary skill, so a subtly-broken trigger contract is high-impact.

Forcing this (or the reverse, which would break Claude) violates faithfulness without owner sign-off. Hence: **defer + surface**.

## Options (owner decision)

- **(A) Unify to the newer Claude version for both platforms.** Canonical = full Claude version (Recorder + Calendar + Sheet + calendar-system.md), no overlays needed, valid YAML. Codex's em-thu-ky is **upgraded** Observer→Recorder and gains Calendar/Sheet. Cleanest if the skew is just "Codex wasn't updated." **Behavior change for Codex** — needs confirmation that Codex SHOULD have Calendar/Sheet (those features call Claude/Google MCP tooling — verify Codex can use them).
- **(B) Generator enhancement: YAML-safe frontmatter overlay.** Add a mechanism (e.g., a `description` that the generator can platform-split via a non-YAML-breaking convention, or true byte-hide). Then encode the two descriptions properly. REVIEW-CRITICAL generator change (D24). Preserves both versions exactly. Larger scope.
- **(C) Accept one description + flag.** Canonical = Claude description + body overlay (codex:only Observer / claude:only Recorder). Codex over-advertises Calendar/Sheet (documented limitation). Cheapest but leaves a known Codex trigger-contract mismatch.

**Recommendation: (A)** if the owner confirms Codex should run the same modern em-thu-ky (most likely — it's the newer version and the skew is unintentional). Fall back to **(B)** if Codex must stay Observer-only (e.g., Codex cannot reach the Calendar/Sheet MCP tooling).

## Current state (until decided)

- em-thu-ky **NOT migrated**: `.codex/skills/em-thu-ky/SKILL.md` still present; `.agents` + `.claude` copies exist but are **not manifest-managed** (pre-migration state — `sync_skills --check --only em-thu-ky` errors "canonical not tracked by manifest", which is the expected "not yet migrated" signal).
- This is the only skill left un-migrated after P1. Everything else (27 skills) is canonical + deduped.
- Final discovery gate + any CI `--check` should treat em-thu-ky as a known deferred item, not a regression.
