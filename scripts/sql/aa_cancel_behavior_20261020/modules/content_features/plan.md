# Plan — module `content_features` (written 20/10/2026 BEFORE any case-vs-control test was run)

Scope: WHAT iOS subscribers used before the turn-off of auto-renew: content, features, community, gifts, perks, exhaustion.
Design: anchors = 188 cases vs matched risk-set controls (strata = `case_id`), exactly as README §1. Features are measured only BEFORE `anchor_time` (control anchor = its case's anchor time). No post-anchor information (user_dim snapshot fields total_gem / total_xp / streak / followers are NOT used as pre-anchor features, they are 05/10 snapshots).

## 0. Coverage facts found while profiling (descriptive, not role-based) — they set the windows
* GA4 continuous 21/08–19/10 -> 14-day look-back needs anchor >= 04/09/2026 (154 of 188 cases; stratum-level drop, so no case/control asymmetry). Sensitivity with 7-day look-back (anchor >= 28/08) will be run for the primaries that use GA4.
* DB `actions` (user_picture_action) is NOT continuous: rows exist 28/01–23/04/2026 (sparse, 23–166 users/week) and again from 15/07/2026 23:46 UTC (dense, 150–590 users/week); **nothing between 24/04 and 15/07**. 30-day windows of every anchor (>= 26/08 -> window starts >= 27/07) are inside the dense segment. "History/lifetime" features (exhaustion, repeat, ever-used) therefore use the dense segment only: `[2026-07-16 00:00, anchor)` and are left-censored for people who started before 16/07 (stated as caveat; run on users created >= 16/07 as a replication).
* Other DB tables: community tables continuous from 12/03/2026; `gifts` from 11/08/2026 (feature launch) -> 14-day windows only; `missions` ends 25/04/2026 and AI-gem SPEND has 20 rows / 6 users in all history -> reported as untestable, not tested for differences.
* `favourite_category` is a list of numeric ids; mapping id -> onboarding theme name verified against GA4 `obd_theme_click.themes` on 487 users with both (486 set-equal): 18 cute, 21 food, 22 people, 2 creatures, 4 magic, 6 landscapes, 19 culture, 20 lettering. Other ids (1,3,5,16,17,23,24,25; <3% of picks) are old-onboarding ids and are ignored.
* Subscriber-gated features (empirical, subscribed vs non-subscribed user-days in GA4 21/08–19/10): blank canvas (`blank_canvas_first_stroke` 131 vs 1 days), custom palette editing (`color_fm_palette_edit` 91 vs 1), premium library (premium pictures = 92% of sessions of subscribed user-days vs 41% otherwise). Colour Peek, music, colour-by-number, community, gifts are used by non-subscribers at similar or higher rates -> not perks.

## 1. Populations and windows
* P_DB: all 188 case strata (1,499 anchor rows). DB windows: 30 d `(t-30d, t]`; history `[16/07, t)`; gifts 14 d.
* P_GA: strata with `t - 14d >= 21/08` (154 case strata, 1,247 rows). GA windows 14 d. Events from `ga_clean` (debug removed), user via `uid`. Inside coverage no event = 0 (valid). Sensitivity: drop anchors whose user has no GA4 event at all in 14/05–19/10 ("never seen in GA4").
* Sensitivity everywhere it matters: drop strata whose case has `anchor_elapsed_h < 24`.
* Composition features (shares, entropy, novelty ...) are only defined when >= 3 pictures were touched in the window; strata lacking a defined case value or any defined control drop out (n reported). Composition is therefore "among the active" -> selection caveat; every composition result is also adjusted for volume.

## 2. Statistics (identical for every feature)
* Numeric feature: conditional logistic regression (strata = case_id), OR per 1 SD of the (transformed) feature over analysed rows; transform log1p for counts/durations, raw for shares/indices. Reported: OR, 95% CI, Wald p; raw case mean vs mean of control means; paired sign-flip permutation p (5,000) and Wilcoxon in `note` for primaries.
* Binary feature: Mantel–Haenszel OR (strata = case_id), CI (RBG), CMH p. Informative strata (discordant) counted in `note`.
* Ledger `effect` = OR (per SD or MH). BH-FDR (`featurekit.bh_fdr`) within `family`; additionally BH over the primary set (in `note`).
* Volume adjustment: every primary also re-fitted with covariate `vol` (DB: log1p(distinct pictures touched in 30 d); GA: log1p(all events in 14 d)); adjusted OR logged as `<feature>__adjvol` (primary=0 except P2).
* Confounder checks for headline findings: clogit adding tablet flag, US flag, log tenure (days since original purchase).
* Replications for any headline: (R1) time split turn-offs before vs after 15/09; (R2) plan split monthly vs yearly-family (yearly + yearly_offer); (R3) first vs later period; (R4) leave out users in the top 5% of volume; (R5) alternative matching tolerance (controls with tol_mult = 1 only). Tier A needs q<0.05 within family and the same direction in >= 2 replications (same-sign point estimate and replication p<0.10 or CI overlapping the main CI while excluding no effect on the same side); B = primary q<0.10 with partial replication; C = nominal p<0.05 or descriptive; D = tested, no detectable difference (the CI says what is excluded).
* Power: ~190 cases -> minimal detectable OR per SD ≈ 1.3–1.4 (GA strata 154 -> ≈1.4–1.5); binary features with prevalence <10% are underpowered.

## 3. Primary hypotheses (≤ 8; everything else is exploratory and labelled `primary=0`)
| id | Hypothesis | Exact feature | Direction | Population |
|---|---|---|---|---|
| P1 | H1 content exhaustion | `exh_top_share` = (distinct premium pictures of the user's top category touched in `[16/07,t)`) / (premium non-deleted pictures of that category with `pictures.created_at <= t`). Top category = category with most distinct pictures touched (>= 3 touched). | higher -> more cancel (OR>1) | P_DB |
| P2 | H2 narrow feature use | `ga_breadth14` = number (0–9) of active-use feature families with >= 1 qualifying event in 14 d: free_mode (`color_fm_session_end`), color_by_number (`color_number_click/complete`), blank_canvas (`blank_canvas_first_stroke`), color_peek (`color_peek_icon_click/version_selected/floating_palette_click`), myzone (any `myzone_*_click`/`mypost_*`), community_active (post_like/color/comment/pin/share/publish_click), discovery (home_collection_click, home_banner_click, search_click, collection_scr_view, artist_*_click, gallery_banner_click), gifts_active (`picture_gift_click`, `popup_interaction`), audio (`music_mood_play`, `ambient_sound_enabled`). Logged both raw (P2) and volume-adjusted (P2-adj, also primary). | lower -> more cancel (OR<1) | P_GA |
| P3 | H2 narrow category use | `cat_top_share30` = share of distinct pictures touched in 30 d that belong to the single most-touched category (>= 3 touched) | higher -> more cancel | P_DB |
| P4 | H3 never adopted a perk | binary `perk_none_since_sub` = no premium picture touched and no AI-gem spend in `[max(original purchase, 16/07), t)` | none -> more cancel (OR>1) | P_DB |
| P5 | H4 community participants cancel less | binary `comm_active30` = >= 1 of {post created (not deleted/taken down), like given, comment, follow made, pin} in 30 d (DB) | participation -> less cancel (OR<1) | P_DB |
| P6 | H5 favourite != what they colour | binary `fav_mismatch_top` = top touched category (among the 8 declarable categories, >= 3 pictures touched in `[16/07,t)`) is NOT in the user's declared onboarding favourites; users with 1–5 mapped declared categories only (mismatch impossible/meaningless at 0 or 6–8) | mismatch -> more cancel (OR>1) | P_DB |

## 4. Exploratory families (all logged, BH within family, `primary=0`)
* `H1_exhaustion`: exhaustion variants (top-2, library coverage of all premium, unseen remaining supply log1p, new-premium released since last action, uptake of releases in the last 30 d).
* `H2_breadth_narrow`: n families (incl. passive), single-family binary (exactly 1 family among actives), distinct categories, category entropy, HHI, `ga_breadth14` replications on alternative family sets, 7-day look-back.
* `content_mix`: premium share (DB, GA), distinct collections, novelty (median picture age at start; share started <=30 d / <=7 d after release; share of starts on pictures older than 30 d), repeat colouring share, completion ratio, difficulty mix, feeling mix.
* `feature_use` (GA 14 d): per family count/any: free mode (sessions, completed sessions, minutes, has_action share, published, music used share, peek-active share), colour-by-number, blank canvas, colour peek, myzone, discovery (home_banner/collection/search/gallery), gifts/popups, audio, `u_mood_adopter`, `u_ambient_sound_enabled`, micro-tool depth (tool_use, colour_pick, zoom, undo from `ga_micro`).
* `perks`: separate perk flags (premium picture touched since sub; blank canvas; palette edit; AI-gem spend; any GA perk) and `n_perk_types`.
* `community_social`: posts, likes given, comments, follows, pins, followers gained, likes received on own posts, notifications received/read (30 d DB), GA community passive vs active.
* `gifts_streak`: gifts granted/acked/bookmarked by kind (14 d), streak-record days (from `streak` list restricted to dates < t; flagged unreliable), picture-gift GA clicks.
* `context_intensity` (not "what" but needed for interpretation): distinct pictures touched 30 d, active days, hours since last DB action, GA sessions/events/engaged minutes.
* Untestable (reported as such, no inferential test): missions (table ends 25/04), AI-gem spend (6 users), `ai_gen` (ends 12/2025), `survey` (ends 04/2026).

## 5. Logging
Every test -> `tests_ledger.csv` (spec columns exactly; secondary p-values in `note`). Scripts in `code/`, run as `python -X utf8 -I code/<script>.py`. Tables -> `out/content_features/*.csv`. Final -> `findings.json`.

## 6. Amendments made after profiling pooled distributions (all decided BEFORE any case-vs-control test; no role-split numbers had been looked at)
* A1: pictures with `cats = 'tutorial'` (11 onboarding pictures) are excluded from every category-composition feature and from the exhaustion numerator/denominator (they made new accounts look "100% exhausted" in a 10-picture category). Volume features (pictures touched) still count them.
* A2: `p_has_action` is documented in README §2 but is not a column of `ga_raw` (checked with DESCRIBE) -> no "has_action" share. `p_stroke_count` exists only on `blank_canvas_session_ended`.
* A3: `u_ambient_sound_enabled` takes 'on'/'off' (51 users 'on'), `u_mood_adopter` takes 'true'; flags built accordingly (latest value before the anchor).
* A4: community/gift counts count the ACT (created_at before the anchor) regardless of later deletion, because a deletion time after the anchor is future information. This replaces "not deleted/taken down" in the P5 wording.
* A5: `user_dim.streak` is stale (445 users have a list, only 8 have any date after 01/08/2026) and missions end 25/04 -> both untestable, not built as features. AI-gem spend before any anchor: 3 anchors in total, none inside the perk windows -> perk definition P4 reduces to "no premium picture touched since subscription start (>= 16/07)".
* A6: extra replication R6 (history-based features P1, P4, P6 only): users whose account was created on/after 16/07/2026 (history fully observed). Replication R4 (heaviest 5%) uses the top 5% of anchor rows by `db_pics_touched30` for DB features and by `ga_events14` for GA features.
* A7: replication rule made operational: a replication "agrees" when the point estimate has the same sign as the main estimate and its 95% CI excludes the opposite extreme (i.e. does not cross to the other side by more than the main CI half-width) — practically: same direction and p < 0.10 in that stratum, OR same direction with the main OR inside the replication CI when n is too small (flagged as "uninformative, consistent"). Tier A needs >= 2 agreeing informative replications.
