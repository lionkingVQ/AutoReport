# D26 — Codex 1024-char Description Cap: Resolution Proposal (USER DECISION NEEDED)

> **Status:** `USER_DECISION_NEEDED` (not blocking P1 migration; blocks only final Codex-discoverability of the affected skills). Surfaced per autonomy-override pattern (decision-needed artifact, run continues). Decision affects **Claude skill-triggering behavior** for 17 marketing skills → Leader MKT call.
> **Cập nhật:** 21/06/2026 | **Nguồn:** P0.5 fresh-ephemeral finding + local parsed-description measurement.

---

## 1. Finding
Codex `codex_core` rejects any `SKILL.md` frontmatter `description` whose parsed value exceeds **1024 characters** ("invalid description: exceeds maximum length of 1024 characters") → the skill **fails to load in Codex**. Claude (Skill tool) has **no such cap**.

**17 of 28 `.agents` skills exceed 1024** (parsed length, measured locally; matches the Codex error set):

| len | skill | | len | skill |
|----|-------|---|----|-------|
| 1650 | ua-aso-producer | | 1205 | ua-paid-ads-specialist |
| 1609 | social-campaign-holder | | 1152 | per-monet-specialist |
| 1580 | strategic-consultant | | 1141 | per-funnel-specialist |
| 1545 | the-evil | | 1138 | copywriter |
| 1366 | per-iam-specialist | | 1098 | performance-leader |
| 1360 | em-thu-ky | | 1095 | ua-leader |
| 1303 | the-dreamer | | 1083 | brand-strategist |
| 1246 | social-booking-specialist | | 1074 | social-media-specialist |
| | | | 1074 | ua-aso-specialist |

**≤1024 (11, Codex-loadable):** brand-auditor, growth-strategist, in-app-marketing-specialist, leader-mkt, monetization-specialist, researcher, skill-creator, social-media-auditer✓, social-media-leader✓, tiktok-post-analysis✓, visualizer (✓ = already migrated P0.4).

## 2. Why this is NOT a migration blocker
- These 17 already fail to load in Codex from **both** `.agents` AND `.codex` (same long description in both copies). So consolidating into `.agents` + deduping `.codex` causes **no Codex regression** (Codex couldn't load either copy before).
- Claude loads them fine via the generated `.claude` adapter (no cap).
- ⇒ **P1 migration proceeds without touching descriptions** (no behavior change). The skills become canonical-placed + Claude-loadable + deduped; their **Codex-loadability is pending this decision**.
- The **final P1 discovery gate** (D25: fresh-ephemeral validates all migrated skills discoverable from `.agents`) **requires** the affected descriptions ≤1024 for those skills to count as Codex-discoverable. So D26 must be resolved **before final P1 acceptance**, not before each migration.

## 3. Options (per-skill or blanket)
- **(A) Shorten canonical descriptions to ≤1024, preserving trigger keywords.** Single source; both platforms load. **Cost:** trims Claude's trigger text → may reduce Claude trigger coverage for some queries. Each trimmed description should be reviewed (keep all distinct trigger phrases; cut redundancy/examples). Reviewable diff per skill.
- **(B) Per-platform description.** Not cleanly supported: Codex reads the same `SKILL.md` frontmatter Claude's generated copy derives from; there is no standard split field. Would require a Codex-specific frontmatter mechanism (heavier; possibly `agents/openai.yaml` `short_description` for Codex while `SKILL.md` keeps full — needs verification that Codex prefers openai.yaml over the SKILL.md description for the cap).
- **(C) Accept Claude-only for the 17.** They live in `.agents` (generated to `.claude` for Claude) but are NOT Codex-discoverable. Acceptable if Codex (engineering worker) never invokes these marketing/orchestration skills. Undermines "canonical `.agents` read by Codex" for 60% of skills, but is zero-risk to Claude behavior.

## 4. Recommendation (pending your confirmation)
**Hybrid (A)+(C):** For skills Codex genuinely may use → **(A)** shorten to ≤1024 with a reviewed diff preserving triggers. For pure Claude-orchestration/marketing skills Codex won't invoke → **(C)** accept Claude-only (no risky trimming). Investigate **(B)** via `openai.yaml short_description` as a possible no-Claude-impact path for the rest. **Default if no response:** proceed migration without description changes (option C de-facto), produce per-skill proposed-≤1024 descriptions for batch review at the final-P1 gate.

## 5. Impact on P1 plan
- P1 migration of all skills proceeds now (no description edits).
- This artifact + per-skill proposed descriptions get reviewed before the **final P1 discovery gate**.
- No autonomous shortening of marketing-skill trigger text without your sign-off (marketing-behavior boundary).

## 6. Final discovery-gate confirmation (21/06/2026)

The fresh-ephemeral discovery gate (`codex exec --ephemeral`, codex-cli 0.140.0; see `review-packets/final-discovery-gate.json`) **confirmed the affected set at runtime**: exactly the 17 skills above measure `description > 1024` (minor fold deltas: the-evil 1548, brand-strategist 1081). All 28 migratable skills are now canonical + deduped (`.codex/skills` = `em-thu-ky` only); `frontmatter_invalid = []` (no YAML breakage). So D26 is **the sole remaining blocker to full Codex runtime usability**:

- **Codex-loadable NOW (12):** researcher, visualizer, brand-auditor, leader-mkt, growth-strategist, in-app-marketing-specialist, monetization-specialist, skill-creator, social-media-auditer, social-media-leader, + codex-only skill-creator-enhanced & tiktok-post-analysis.
- **Codex-BLOCKED until D26 (16 migrated):** brand-strategist, copywriter, per-funnel-specialist, per-iam-specialist, per-monet-specialist, performance-leader, social-booking-specialist, social-campaign-holder, social-media-specialist, strategic-consultant, the-dreamer, the-evil, ua-aso-producer, ua-aso-specialist, ua-leader, ua-paid-ads-specialist.
- **em-thu-ky (17th >1024):** separately DEFERRED (frontmatter divergence — see `em-thu-ky-deferred-frontmatter-divergence.md`); its D26 status is moot until that decision.

**Note on option (B):** the em-thu-ky deferral proved that platform-split *frontmatter* (a Codex-short vs Claude-long `description`) is **not** encodable by the current overlay mechanism (HTML-comment markers break YAML the Codex side reads raw). So (B) specifically requires a generator enhancement (e.g. Codex reading `description` from `agents/openai.yaml` while `SKILL.md` keeps the full text) — verify Codex honors openai.yaml for the cap before committing to (B).

**Action for Leader MKT:** choose (A) shorten-with-reviewed-diff / (B) generator-enhancement / (C) accept-Claude-only, per skill or blanket, for the 16. Migration is otherwise complete and faithful; no further skill work is gated on anything except this decision (+ the em-thu-ky and legacy-decommission decisions).
