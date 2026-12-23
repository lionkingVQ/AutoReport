# plan.md — module `buyer_landmark` (written BEFORE any outcome-vs-feature test; 20/10/2026)

Scope: NEW iOS buyers of Artasy (AA) with a user link (`buyers`, 385 rows). Question: who turns auto-renew off early, and when; what in-app behaviour measured up to a landmark separates them from buyers who stay ON. Findings only; "associated with", never "caused by".
Design facts looked at before this plan (counts only, no feature-vs-outcome test run): index-period matching, follow-up lengths, number of events per window, GA4 coverage of buyers, shape of post-purchase event cascade.

## 1. Population and clocks
* **Index period** = paid period created by the purchase at `buy_time` (periods.pd within [-1 min, +10 min] before `buy_time`, same `otx`). **T0 = its `pd`** (purchaseDate; GA4 purchase events fire ~4-12 s after T0, checked).
* Buyers table `off_time/turned_off_first/first_period_outcome/off_after_h` refer to the FIRST period seen for the otx; for `buy_kind=resub` (20 rows) that is the OLD period (3 negative `off_after_h`; 7 of 20 outcomes wrong). I therefore recompute every outcome from `periods` for the index period (`01_base.py`). Data issue is reported.
* 4 buyers have no index period within 10 min (purchase date days/minutes before the notification; GA4 shows a restore-at-first-open). They are **excluded** from every model (n = 385 − 4 = **381**, 89 turn-offs in the index period). They stay in descriptive timing counts only.
* Follow-up per buyer `fu_h` = min(DB end 2026-10-05 17:50:40, period expiry, refund time) − T0; event = turn-off of auto-renew in the index period at `off_h` (hours from T0); censored otherwise. 4 refunds are censored at refund time. 0 re-enables among buyers.
* GA4: continuous coverage 2026-08-21 → 10-19; all buyers have T0 ≥ 2026-08-25 so a look-back of ≤ 72 h is always inside coverage; the 7-day look-back requires T0 ≥ 2026-08-28 (20 buyers dropped for those features, reported); "since install" features only for accounts created ≥ 2026-08-21 (340 of 381). Inside coverage, no event = zero. Debug traffic removed (`ga_clean`). Buyers with 0 GA4 events (2) are kept, flagged, and removed in a sensitivity run.
* DB cut-off 2026-10-05 17:50 UTC: a landmark/outcome window is used only if the whole window lies before it (fixed-window outcomes) or the person is censored there (time-to-event).

## 2. Outcomes (clock = hours from T0; "at risk" = still ON at window start AND followed to window end)
| id | window | at risk (n) | events | use |
|---|---|---|---|---|
| Y1 | (0, 1 h] | 380 | 25 | features at L0 (pre-purchase only) |
| Y2 | (1 h, 24 h] | 344 | 11 | descriptive only (too few events for feature tests) |
| Y3 | (24 h, 7 d] | 280 | 18 | features up to 24 h (landmark L24) |
| Y4 | (24 h, 30 d] | 76 | 16 | early cohort only; descriptive + KM |
| Y5 | (0, 7 d] | 309 | 47 | features at L0 |
| Y5b | (1 h, 7 d] | 288 | 26 | features up to 1 h (landmark L1) |
| Y7 | (72 h, 14 d] | 219 | 18 | features up to 72 h (landmark L72) |
| Cox24 | time-to-off after 24 h to end of first period, censored at follow-up | 344 | 52 | landmark-24 h Cox, stratified by plan family |
| Cox72 | same after 72 h | 310 | 43 | landmark-72 h Cox |
"Any turn-off in the first period" is shown as KM cumulative incidence at 1 h, 24 h, 72 h, 7 d, 14 d, 30 d with n at risk (monthly: first period = 30 d; yearly: first period = 1 year, so the observed horizon is only ≤ 41 d and is labelled as such).

## 3. Features (strictly measured before the landmark; window = [T0−L_back, T0) pre, (T0+60 s, T0+L] post)
Post window starts 60 s after T0 to skip the purchase cascade (payment events, paywall_exit_click, noti_permission fire in the first 10–30 s).
* **P-block (pre-purchase)**: hours account-created→T0 (bucket <1 h / 1–24 h / 1–7 d / ≥7 d); purchase in GA4 session #1; onboarding path (installs in coverage only): obd_complete, n obd skips, n themes, noti_permission state; paywall exposure (views in 24 h and 7 d, since-install if covered, distinct sources, first and last source, intro_offer_shown n, paywall_exit_click n, package clicks, hours from first paywall view in the 7 d window to T0); purchase gate = `p_paywall_source` of the matched `paywall_payment_complete` (+ `p_type`); pre-purchase usage (distinct pictures started, colouring sessions, colouring minutes, completed sessions, in 24 h and 7 d); device category and model family; US vs other storefront; has_email (DB snapshot, may postdate purchase — flagged); plan/offer/price tier proxy; purchase weekday and hour (UTC, plus a country-offset local-hour proxy); app version; first-touch source/medium; reinstall indicators.
* **L-block (post-purchase, up to L = 1 h, 24 h, 72 h)**: any event, any user-driven event, colouring started, n sessions, pictures, premium vs free pictures, colouring minutes inside the window (clipped with `p_start_time/p_end_time`), paywall exposures after paying, `u_user_type` premium seen, same-day second paywall.
* "Activity" tiers: `any` = any GA4 event after T0+60 s; `active` = user-driven events (families free_mode, color_by_number, blank_canvas, color_peek, coloring_other, discovery clicks, myzone, community actions, audio, settings; excluding impressions, popups, onboarding, monetization, lifecycle); `color` = ≥1 `color_fm_session_start` or `color_number_click` or `blank_canvas_first_stroke` (or a session ending after T0+60 s).

## 4. Primary hypotheses (≤ 8; everything else is exploratory and labelled so)
| id | landmark / outcome | contrast | pre-registered direction |
|---|---|---|---|
| H1 | L0 / Y1 | purchase gate = onboarding paywall vs other gates | higher instant cancel |
| H2 | L0 / Y5 | account→purchase ≥ 7 d vs < 1 h | higher cancel (earlier DB pass: 33% vs 13%) |
| H3 | L0 / Y5 | ≥ 3 paywall views in the 24 h before T0 vs < 3 | two-sided |
| H4 | L24 / Y3 and Cox24 | no `color` activity in (60 s, 24 h] after paying vs some | higher cancel |
| H5 | L24 / Cox24 | any paywall exposure after paying (60 s–24 h) | higher cancel |
| H6 | L24 / Cox24 | colouring minutes in the 7 d before T0 (per SD) | lower cancel |
| H7 | L0 / Y1 and Y5 | yearly_offer vs monthly | two-sided |
| H8 | L0 / Y5 | US storefront vs other | two-sided |

## 5. Methods
* Univariate: Firth-penalised logistic (OR with Wald CI from the Firth information matrix; **p = penalised likelihood-ratio test**), binary features as OR, numeric as OR per 1 SD (log1p for counts/minutes before standardising). Cox (lifelines, stratified by plan family) for the time-to-event versions, HR per SD / per binary. Categorical features (gate group, install-to-purchase bucket, storefront group, app version, hour block): global permutation chi-square (5,000 permutations) + level rates with Wilson CIs; level-vs-rest contrasts only when pre-registered (H1, H2).
* **Every test goes into `tests_ledger.csv`** (family, population, feature, window, n, values, effect, CI, p, q_bh (BH inside family), direction, primary flag, note). Families: `L0_Y1`, `L0_Y5`, `L1_Y5b`, `L24_Y3`, `L24_COX`, `L72_Y7`, `L72_COX`, `REPL_*`, `SENS_*`.
* Multivariable: Firth logistic with ≤ 8 predictors and Cox with ≤ 5 (events-per-variable stated; when < 10 it is labelled penalised/exploratory). Predictors chosen by theme/prior, NOT by univariate p-value: plan family/offer, US, tablet, log hours account→purchase, gate = onboarding, log1p paywall views 24 h, colour-after-paying, paywall-after-paying.
* Kaplan–Meier (cumulative off) by gate group, used-after-paying (landmark 24 h), plan; log-rank within strata.
* Plans separately: monthly(+weekly) vs yearly vs yearly_offer (turn-off in `yearly_offer` = declining year-2 price).
* "Paid and never used": share with no `any` / `active` / `color` events in 24 h and 7 d after paying; their off rate and lapse; and a check whether early cancellers (≤ 1 h) keep using the app afterwards (descriptive, post-cancel behaviour is never used as a feature).
* 35 buyers without a user link: timing/plan only.
* **Replication** of each headline: time split (T0 < 2026-09-15 vs ≥), plan split (monthly_weekly vs yearly_family), leave-out of the heaviest 5% (by colouring minutes up to the landmark), restricted samples (no resubscribers; in-app purchases only = GA4 purchase event within [-5, +30] min of T0; with GA4 events only). "Holds" = same direction with p < 0.10 in the subset, or the subset effect CI contains the main estimate AND the subset has ≥ 8 events (else "not testable"). Tier A needs q < 0.05 in its family and ≥ 2 replications that hold; B = q < 0.10 with partial replication; C = nominal p < 0.05 or descriptive; D = tested and null (state what the CI excludes). Alternative matching tolerance does not apply (no matching in this design).
* Notification-delivery caveat: 2026-09-22 looks thin (0 turn-offs recorded); the time-split replication covers it because a 7-day outcome of any buyer with T0 before 09-15 ends before 09-22.
* No leakage: pre features use `ts < T0`; landmark features use `ts <= T0+L`; outcomes only after L among buyers still ON and still followed.
