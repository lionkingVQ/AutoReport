# Note — tiktok-post-analysis: content-boundary refinement (follow-up)

> Surfaced by the P5 scope-reduction review (Codex thread 019ee900, criterion 5). Classification: **content-refinement follow-up, NOT blocking**. The skill is correctly RETAINED for Codex (it is Codex's TikTok extraction tool — owner explicitly wants it). This note records that its *content* mixes pure extraction with steps beyond Codex's role, to be tightened later.

---

## Finding

`tiktok-post-analysis` (codex-only) is the right home for **extraction** — resolve short links, embed metadata, Playwright probe, download photo-mode slides, OCR, dedup by `item_id`, temp cleanup (backed by `scripts/tiktok_post_probe.py`). That is squarely Codex's role (AGENTS.md §3, §9).

But the skill as written also directs the runner (Codex) to:
- **Campaign eligibility / brand-UI recognition / payout-tier judgment** — this is *marketing/business judgment* (per the division of labor → Claude).
- **Write status into a UGC Google Sheet** — an *external side effect* that per AGENTS.md §11 requires explicit approval, and is a write Codex should not perform unprompted.

## Why not fixed now

- P5's scope was the structural skill-set narrowing (remove pure-marketing skills from Codex's `.agents` discovery). That is done and verified.
- Removing tiktok-post-analysis would defeat the owner's explicit intent (Codex does TikTok extraction). So it stays.
- Refining its *content* is a separate task and should follow the new division: **Codex authors/refines the skill** (it is Codex's own skill + a technical edit), with Claude reviewing the architecture/boundary.

## Recommended refinement (later, Codex-led)

Re-scope `tiktok-post-analysis` to the **extract → handoff** shape:
1. Codex section: extraction only → produce a media/metadata **manifest** (facts) in a task temp dir / `Raw Data/Social Data/`.
2. Mark campaign-eligibility / brand-recognition / payout-tier as **→ hand to Claude** (analysis/judgment), not decided by Codex.
3. Mark the UGC Google Sheet write as **→ requires approval (AGENTS.md §11)**; Codex returns the rows to write + a precondition, does not auto-write.

Until refined, treat Codex's use of this skill as extraction-only; the judgment + Sheet-write steps should be deferred to Claude/approval in practice.
