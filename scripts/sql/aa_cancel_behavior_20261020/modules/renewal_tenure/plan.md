# Plan — module `renewal_tenure` (written BEFORE any inferential test; 20/10/2026)

Question: at the paid-period boundary, how do RENEWERS differ from CANCELLERS (voluntary lapse), and what is the role of tenure, price, offer, billing, usage.
Scope = iOS, AA only, findings/evidence/open questions only (no recommendations). All times UTC.

## 0. What was looked at before this plan (descriptive counts only, no tests)
Table schemas, outcome counts (`periods.outcome`), raw webhook field list (offer id, expiration intent, retry flag), device/user_dim distributions, GA4 daily coverage, price points by cohort, FX files available.
Consequences already built into the definitions below (data issues found while profiling, see section 7).

## 1. Definitions
* Window: W0 = 2026-08-25 05:43:00, CEN = 2026-10-05 17:50:40; GA4 continuous coverage 2026-08-21..2026-10-19; DB behaviour tables end ~2026-10-05 18:00.
* **Boundary population BP** = rows of `periods` with
  - `exp` in [W0 + 12 h, CEN - 10 min]  (12 h guard: Apple sends DID_RENEW about 8 h BEFORE the new period starts (lead 3.9-8.0 h, n=335), so renewals of periods ending in the first 8 h of the window were never captured while their EXPIRED events were; 10 min guard: EXPIRED arrives 14 s-4 min after `exp`),
  - `otx` has 14-16 digits (18-digit `505...` ids are alias duplicates of real subscriptions, section 7),
  - `outcome` in {renewed, lapsed_voluntary}. Billing (lapsed_billing, billing_retry_open, lapsed_then_resub after a failed charge) and refund are excluded from the voluntary comparison and handled in part D.
  - Lapse (y=1) = `lapsed_voluntary` (EXPIRED/VOLUNTARY, expirationIntent=1). Renew (y=0) = `renewed` (DID_RENEW + BILLING_RECOVERY).
  - unit = one period; a subscription can contribute several periods; all SEs are cluster-robust by `uid` (otx when uid missing).
* **period_type** (own definition, `periods.is_first_period` is wrong for 31 renewed monthly first periods, section 7): `first` if pd - opd < 48 h; `resub_start` if reason=PURCHASE and pd - opd >= 48 h (re-purchase after lapse, n=6; excluded from primary, shown in sensitivity as `first`); else `later`.
* **Tenure**: months = (pd - opd)/30.4375 d; lifetime period index `life_idx` = round(months)+1 (monthly) or round(days/7)+1 (weekly). Subscriptions that ever show a RESUBSCRIBE (`resub_chain`=1) have an inflated opd-based tenure, so they are excluded from tenure-hazard tests (sensitivity includes them).
* **Plan** = `periods.plan` (monthly | weekly | yearly | yearly_offer); yearly family: no renewal can be observed (see part B), so inferential work is monthly (n~270) and weekly (n~199). SKU variant (from product_id): base, trial_ (`trial_artasy_sub_monthly`), sale (`weekly_sale30`, `yearly_sale50`), `yearly_offer` (intro).
* **Cancel timing** for any timing use is recomputed from raw notifications with STRICT containment pd <= off_time < exp (the panel `off_time` search window [pd-5 min, exp+1 d] attaches one event to two periods and mis-attaches events that arrive after the 8 h pre-charge).
* **Price level**: `price` is local currency. Within-USD level = USD price (monthly 12.99 current, 9.99 legacy, 14.99 test-like, 4.99/8.99 rare). **Relative price vs US** = local price x FX(currency->USD, rate on the period start date, `Raw Data/FX/*_daily.csv`, fetched 26/09 and 20/10 2026, only AUD, CAD, EUR, GBP, VND are available) / US price of the same plan in the same cohort month (modal USD price among USA-storefront periods with the same plan and opd month). Currencies without an FX file get NaN (reported coverage).
* **Device**: `device.device` text (iPad|iPhone prefix; latest `updated_at` iOS row per uid; users with >1 iOS device flagged). GA4 `os_ver` (iOS version at the last GA4 event before pd) is used for OS; the `device.platforms_version` column is the Flutter runtime, not iOS.
* **Account**: `user_dim.has_email` (1 = signed in with email), country from `user_dim.country` and `storefront` from the subscription.
* **Landmark usage windows (part C)**: window = [pd, pd + K x 24 h), K in {3, 7}. A period is eligible when: in BP; uid present; pd + K d <= exp - 1 h; pd >= max(2026-08-21, W0 - K days) (so that every lapser's cancel time is either observed or provably earlier than the landmark); still ON at the landmark = strict off_time is missing or >= landmark. Lapsers with missing strict off_time and pd >= W0 are excluded (notification missing). K=7 is not defined for weekly periods (the period is 7 d).
  GA4 features (from `ga_clean`, user = `uid`, inside coverage no event = 0): f1 `act_days` (distinct UTC days with >=1 event of session_start/screen_view/user_engagement/color_fm_session_*), f2 `n_sessions` (distinct p_ga_session_id), f3 `engage_min` (sum p_engagement_time_msec / 60000), f4 `fm_sessions` (color_fm_session_end), f5 `fm_completed` (is_completed true), f6 `fm_minutes` (sum duration, each session capped at 2 h), f7 `distinct_pics` (distinct p_image_id in color_fm_session_end), f8 `paywall_views` (paywall_scr_view at least 10 min after pd), f9 `db_started` (DB `actions` status=started within window; independent source).
  Exploratory extras: community events, discovery events, any_use, hours to first session.
  Heavy users (leave-out check) = top 5% of DB pictures started in the 90 days before pd.
* **Within-person change (W)**: monthly later periods in the landmark population; r_cur = DB pictures started in [pd, pd+K d)/K; r_prev_all = pictures started in the previous period (whole, from the user's previous period start; needs a previous period in `periods` or pd - 1 month) / its days; r_prev_K = started in first K days of the previous period / K. dlt1 = r_cur - r_prev_all, dlt2 = r_cur - r_prev_K. (GA4 cannot give the previous monthly period: it would start before 21/08.)
* **Billing cohort (D)**: raw `DID_FAIL_TO_RENEW` events (n=39) with outcome recovered (DID_RENEW/BILLING_RECOVERY of the same otx), lost (EXPIRED/BILLING_RETRY) or open at CEN, plus fail share of renewal attempts (fails / (DID_RENEW + fails) among attempts due in window).
* **Reactivation (E)**: RESUBSCRIBE events (n=22) and lapses that returned; description only (counts of gap length, app opens, picture starts, paywall views between expiry and return).

## 2. Primary hypotheses (8; everything else is exploratory and flagged primary=0)
* P1 (T1) monthly: share lapsing at the FIRST boundary differs from later boundaries (risk difference, risk ratio, OR; strata none/period_type is the contrast).
* P2 (T2) monthly later periods: lapse hazard changes with tenure (OR per doubling of months since opd, cluster-robust logit, adjusted for storefront US/non-US).
* P3 (T3) long-tenure (>= 60 d since opd) weekly vs monthly: lapse risk per 30 days differs (weekly per-boundary hazard converted to 30 days, 1-(1-h)^(30/7); cluster bootstrap CI of the difference).
* P4 (S4) monthly USD later periods: legacy price (< current list) vs current list price differ in lapse, adjusted for log2 tenure.
* P5 (S1) monthly: non-US storefront vs US differ in lapse, stratified by period_type (MH OR; logistic as check).
* P6 (U7-f1) monthly landmark K=7: fewer active days in days 0-7 of the period associated with lapse (OR per SD of stratum-z-scored `act_days`, strata = period_type; permutation p within strata).
* P7 (W1) monthly later landmark: change in DB pictures/day (current first 7 d vs previous period) differs between lapsers and renewers (paired-free: Mann-Whitney + permutation, effect = median difference with bootstrap CI).
* P8 (B1) billing: recovery share of resolved DID_FAIL_TO_RENEW (proportion, Wilson CI; the claim is descriptive, p vs 0.5 reported).

## 3. Test families (BH-FDR within family; every test, null or not, goes to `tests_ledger.csv`)
T (tenure/hazard) | S (static covariates at period start: storefront, device, account, price, SKU variant, lag from account creation to purchase, resub_start) | U3, U7 (usage in the first K days; 9 features each) | W (within-person change) | M (multi-predictor logistic, <= 8 predictors, coefficients logged) | B (billing) | R (reactivation, descriptive).
Effects: binary exposure -> Mantel-Haenszel OR over strata (plan x period_type) with Robins-Breslow-Greenland CI and logistic OR (cluster-robust) as check; continuous -> OR per 1 SD (feature z-scored within stratum) from logit with stratum dummies and cluster-robust SE, permutation p within strata (5000 shuffles); counts/proportions -> Wilson CI. Hazard tables: n at risk, n lapsed, Wilson CI.
Power: monthly BP n~270 with ~100 events -> minimal detectable OR per SD ~1.4; landmark K=7 (~90 periods, ~20 events) -> ~1.9; weekly lapses n=10 -> descriptive only; billing n=39 -> descriptive only.

## 4. Replication rule for headline findings (>= 2 of)
(i) time split by `exp` before / on-after 2026-09-15; (ii) plan split (monthly vs weekly where defined; for monthly-only questions: US vs non-US); (iii) first vs later period; (iv) leave-out of heaviest 5% users; (v) alternative stratification / definition (strata plan x life_idx bucket; exclude renewed-after-billing-recovery; include resub_chain; K=3 vs K=7). Tier A = q<0.05 within family and holds (same direction, CI not crossing 1 in the larger half or point estimate within the first CI) in >= 2 replications; B = q<0.10 with partial replication; C = nominal p<0.05 only or descriptive; D = tested, no detectable difference (state what the CI excludes).

## 5. Sensitivities (always run for the primary tests)
Without the 22-23/09 days (thin notification days), without users with zero GA4 events in coverage (usage tests), excluding renewed-after-billing-recovery, including resub_chain / resub_start, excluding periods with `source`=inferred_prev for price/currency fields (their price comes from the next renewal).

## 6. Association vs mechanism
Every headline finding is labelled "associated with"; reasons for cancelling are inferred from behaviour (T4) because Apple gives no reason (expirationIntent=1 means "customer cancelled" only). For each headline the strongest alternative explanation is named and, when data allow, tested (tenure/period_type, plan, price cohort, country, device, version).

## 7. Data issues found while profiling (reported in findings.json -> data_issues; `data/` is not modified)
1. `periods.is_first_period` is FALSE for 31 monthly periods that are in fact first periods (pd = opd, all `inferred_prev`), biasing first/later strata.
2. 18-digit `505...` otx (38 ids, 39 rows from 24/09) are alias duplicates of real purchases (same purchaseDate/expiresDate/product/price as a 15-digit otx; 3 of them create fake yearly "renewal" periods).
3. DID_RENEW is delivered ~8 h before the nominal new period start; turn-offs inside that 8 h are attached to the OLD (renewed) period, and the new (lapsed) period shows no off_time (example otx <otx>).
4. `periods.off_time`/`fail_time` search windows ([pd-5 min, exp+1 d] and [exp-1 d, exp+62 d]) attach one event to several periods (example otx <otx>: one turn-off on 03/09 appears in two periods; otx <otx>: one DID_FAIL_TO_RENEW on 26/09 appears as `fail_time` of five weekly periods).
5. 57 of 114 lapsed_voluntary periods have no off_time (cancel before 25/08 05:43, left truncation) — outcome known, timing not.
