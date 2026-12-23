# plan.md — module friction_entitlement (AA iOS cancel-behaviour study, 20/10/2026)

Written BEFORE any case-versus-control comparison was run. Code in `code/`, every inferential test is logged in `tests_ledger.csv`.

## 0. What was looked at before this plan (descriptive only, no case/control split, no test)
* Event names/counts in `ga_clean` since 21/08; param values (paywall source, user type, app_ver, os_ver, screen names).
* Webhook raw file: renewal-info fields, offer ids, the 8 turn-offs that carry `sri_exp_intent=2` (billing), the 36 subscriptions without user (cluster pattern).
* Share of GA4 events with `u_user_type='free'` inside paid periods by time since period start and by period reason (all users pooled). Paywall events inside paid periods by source and by user state (pooled).
* `purchase_log` status codes, `purchases_all` server-record lag, coverage of anchors by look-back window.
These looks motivated H2/H3 (free state inside paid periods is rare but concentrated in renewal periods) and the `subscriptionManager` screen in H1; the direction of association with cancelling was NOT looked at.

## 1. Populations and definitions
* **P1 case-control** = `anchors` (188 cases, 1,311 controls, stratum = `case_id`). Anchor time = `anchor_time` (case turn-off time; controls share it). Member's period = `[period_start, period_end]` of the anchor row.
* **P2 new buyers** = `buyers` (385 with user link), landmark analysis; outcome = turn-off inside the first paid period, censored at `min(period end, 2026-10-05 17:50:40)`.
* **P3 period audit** = paid periods in `periods` with a user link (descriptive prevalence of free state / paywalls inside paid periods).
* Events: `ga_clean` (debug removed), exact duplicate rows removed (`SELECT DISTINCT`), only 21/08/2026–19/10/2026 (continuous coverage). No event inside coverage = zero. `u_user_type` is the user property (`free|premium`).
* **In-period window** = events with `period_start + 10 min <= ts < anchor_time` (10 min buffer removes the purchase flow, where the property flips from free to premium).
  * `period` window (period-to-date): length W_s = case's elapsed hours − 10 min, same W_s for every member of the stratum, window = [anchor − W_s, anchor); a control is kept only if its own elapsed ≥ W_s + 10 min (so every window has equal length and lies inside its own paid period). Coverage rule: stratum kept only if anchor − W_s ≥ 2026-08-21 (i.e. the case's whole paid period so far lies inside GA4 coverage); strata dropped by this rule are counted and a sensitivity run with the window clipped at 21/08 is given.
  * fixed windows 60 min / 24 h / 7 d: member kept only if own elapsed ≥ L + 10 min and anchor − L ≥ 2026-08-21 (counts of dropped cases/controls reported).
* Event groups (names verbatim):
  * `free_state` = event with `u_user_type='free'` (inside the paid period). `paywall_view` = `paywall_scr_view`; `paywall_lock` = source in premium_pic, premium_palette, premium_collection, blank_canvas, color_peek, demo_brush; `paywall_unprompted` = app_launch, app_bar, home_banner, after_fm_session, remove_ads, intro_floating_button, intro_offer_paywall, intro_offer, onboarding.
  * `premium_click` = collection_premium_click + artist_premium_click + ugc_claim_premium_click; `intro_exposure` = paywall_intro_offer_shown + intro_offer_floating_click + paywall type intro_offer; `purchase_event` = in_app_purchase + paywall_payment_complete inside a paid period.
  * `exception` = app_exception (all are `p_fatal=1`); `update` = app_update or os_update; `first_open` = reinstall/new device; `notif_open` = notification_open; `notif_fg` = notification_foreground.
  * `settings` = any event named setting_* or profile_setting_click, or any event whose `p_firebase_screen` is setting, settingDisplay, settingAudio, settingLanguage, settingMusicCredits, settingPrivacyModeration, settingEditName or subscriptionManager. `submgr` = `p_firebase_screen='subscriptionManager'`.
  * activity covariates: `n_events`, `n_sessions` (distinct `p_ga_session_id`), `n_color_sessions` (`color_fm_session_start`).
* Version / device state at anchor = last GA4 event before the anchor within coverage (`app_ver`, `os_ver` major, `dev_cat`); missing if the user has no event since 21/08 before the anchor (excluded from that test).

## 2. Statistics
* Binary exposure in a 1:k matched set: **exact conditional odds ratio** (conditional on stratum margins; Poisson-binomial inversion), 95% CI by test inversion, exact two-sided p; strata with all-exposed or none-exposed are uninformative (counted). Also reported: share of cases exposed vs mean share of controls exposed (stratum-weighted).
* Counts / continuous: conditional logit OR per 1 SD of log1p(count) (Wald CI) and paired mean difference with sign-flip permutation p; used only for exploratory intensity checks.
* Adjustment for activity (the strongest alternative explanation for every "any event" feature is "more active users have more of everything"): conditional logit with exposure + log1p(`n_events`) of the same window; and a restricted run among members with ≥1 session in the window.
* Landmark (P2): Cox model with landmark as time origin, robust SE, stratified by `plan_first`; binary exposures; fixed-horizon proportions with Wilson CI as descriptive companion.
* BH-FDR (`featurekit.bh_fdr`) within each family listed in §4 over ALL tests of the family (primary + exploratory). q reported.
* Power: ~140 informative cases; for an exposure with 5% prevalence in controls the minimal detectable OR is about 3–4; for 20% prevalence about 2. Nulls on rare events are therefore stated with the CI, not as "no effect".

## 3. Primary hypotheses (8) — everything else is exploratory
| id | family | hypothesis | exposure / window | population |
|---|---|---|---|---|
| H1 | MOMENT | Cases open a settings / account-management screen shortly before turning auto-renew off more than matched controls at the same instant | `settings` any, [anchor−60 min, anchor) | P1 members with elapsed ≥ 70 min |
| H2 | ENT_PERIOD | Cases saw the free state inside the paid period (entitlement mismatch) more often than controls | `free_state` any, `period` window | P1 strata inside coverage |
| H3 | ENT_PERIOD | Cases saw a paywall inside the paid period more often than controls | `paywall_view` any, `period` window | P1 |
| H4 | TECH_PERIOD | Cases had an app crash (app_exception) inside the paid period more often | `exception` any, `period` window | P1 |
| H5 | TECH_PERIOD | Cases had an app or OS update event inside the paid period more often | `update` any, `period` window | P1 |
| H6 | TECH_STATE | Odds of being a case differ between app version 2.1.4 and 2.1.5 at the anchor | `app_ver` = 2.1.4 vs 2.1.5 at last event | P1 members with a version |
| H7 | OFFER | New yearly_offer buyers (intro price, offer_type 1) turn auto-renew off within 7 days of purchase at a different rate from buyers of non-offer SKUs | `offer_type=1` vs not, first 7 days | P2 with ≥ 7 d follow-up (and Cox as sensitivity) |
| H8 | BUY | New buyers who show a paid-but-not-recognised signal within 24 h after paying (free state or paywall after 10 min) turn off later more often | signal in (buy+10 min, buy+24 h], outcome after 24 h | P2 landmark 24 h |

## 4. Families (BH within family)
`ENT_PERIOD` (free_state, paywall_view, paywall_lock, paywall_unprompted, premium_click, intro_exposure, purchase_event, first_open, multi-pseudo; period window) · `ENT_7D` (same features, 7-d window) · `TECH_PERIOD` (exception, update, app_update, os_update, notif_open, notif_fg) · `MOMENT` (settings/submgr/delete/logout at 60 min, 24 h, 7 d) · `TECH_STATE` (app_ver, os major, dev_cat) · `OFFER` · `BUY_LANDMARK` (1 h and 24 h) · `RENEWAL_LANDMARK` (period audit: free state in first 72 h of a renewal period → later turn-off) · `MULTIDEV`.

## 5. Replication of every headline finding (≥2 of 5 must hold for tier A)
(a) time split: turn-offs before vs after 15/09; (b) plan split: monthly(+weekly) vs yearly(+offer); (c) first vs later period; (d) leave-out of the heaviest 5% users (by total GA4 events in coverage); (e) alternative matching tolerance (controls with `tol_mult = 1` only). "Holds" = same direction and nominal p < 0.10 in a subset with ≥ 30 informative strata, or, for subsets below 30 strata, estimate on the same side with a CI that overlaps the full-sample estimate (reported as "underpowered"). Plus: no-GA users removed; first-period cases with elapsed < 24 h removed; 22–23/09 removed (partial-loss days).
Tier A = q < 0.05 in family and ≥ 2 replications hold; B = primary q < 0.10 with partial replication; C = nominal p < 0.05 only or purely descriptive; D = tested, no detectable difference (CI stated).

## 6. Descriptive audits (not hypothesis tests, tables only)
D1 prevalence of free state and paywalls inside paid periods (user-cluster bootstrap CI), by period reason and plan; D2 onset of free state versus app/OS update events; D3 purchase → first app event, free state after payment, server-record lag, purchase_log failures for new buyers; D4 users with more than one pseudo-id / device row / otx; D5 turn-offs flagged as billing (expiration intent 2) and unlinked subscriptions; D6 offer context tables (offer type, price level, offer code, sale SKUs); D7 anonymised example sequences (anchor_id) for product-defect candidates.

## 7. Known limits stated in advance
Users inactive since before 21/08 have no GA4 history; 13% of case/control members have no GA4 event at all (treated as zero; sensitivity without them). `u_user_type` flips only when the app is opened. `subscriptionManager` is a screen name in the app whose exact function is not documented (it contains profile-edit and account-delete clicks). DB tables end 05/10 17:50 UTC; GA4 ends 19/10 but no outcome exists after 05/10, so every anchor-based feature stops at the anchor.
