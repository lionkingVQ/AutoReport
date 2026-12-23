# plan.md — module `engagement_cc` (written 20/10/2026 BEFORE any case-vs-control test was run)

Question: HOW MUCH and HOW RECENTLY did iOS subscribers who turned auto-renew OFF (cases) use the app, compared with matched risk-set controls (same plan, same first/later period, same elapsed time since period start, auto-renew still ON at the instant t)? Association only; reasons are never inferred from this module alone.

What was looked at before this plan (design checks only, no outcome comparison): table schemas; GA4 daily coverage; which anchors are admissible per window (counts by role); parameter formats; DB `actions` daily volume.
Facts found in those checks that shape the plan:
* DB `actions` has NO rows 2026-04-24 .. 2026-07-14 (07-15 has 2 rows; normal logging from 07-16, ~4x daily volume of Feb-Apr). DB features are therefore valid only for windows lying inside 2026-07-16 .. 2026-10-05; DB "since period start" requires period_start >= 2026-07-16 (30 d windows are always inside for all anchors, earliest anchor 26/08).
* `ga_raw` has no `p_has_action` column (README lists it) → "has_action" colouring-session feature cannot be built; logged as data issue.
* `p_engagement_time_msec` is populated only on `user_engagement` events (as the README says). `p_duration_seconds` has one value >7,200 s (max 269,833 s) → winsorised at 7,200 s per session.
* 93% of panel pseudo-ids are tablets; ~85 panel users active per day in GA4.

## 1. Populations
* ALL = 188 cases + 1,311 controls (table `anchors`, stratum = `case_id`). A stratum enters a test only if, after dropping anchors with a missing feature value, it still has >=1 case and >=1 control.
* Coverage rule (README §3): GA4 feature with look-back L requires anchor_time − L >= 2026-08-21 00:00 (per anchor; dropped counts by role reported). 24 h / 72 h / 7 d / 14 d windows → anchor >= 08-22 / 08-24 / 08-28 / 09-04. Trend 7v7 needs 14 d; `decay3` needs 17 d (anchor >= 09-07). GA4 "since period start" (ps) requires period_start >= 2026-08-21 AND anchor_elapsed_h >= 24. Recency (hours since last event) is capped at (t − 2026-08-21) hours (right-censored) → valid for every anchor. DB windows: need anchor − L >= 2026-07-16 (all anchors for L <= 30 d); DB ps needs period_start >= 2026-07-16 and elapsed >= 24 h; DB recency capped at (t − 2026-07-16) h.
* COMMON = anchors with every GA4 window <= 14 d admissible (anchor >= 2026-09-04); used for the multivariable model, AUC comparison and dimension tests so that models are comparable.
* Subgroups (strata analyses): plan monthly vs yearly-family (yearly + yearly_offer; weekly n=10 cases only enters pooled analyses); first vs later period; anchor_elapsed_h < 24 vs >= 24; anchor before vs on/after 2026-09-15.
* Anchors of controls = the case's anchor_time (same absolute instant) → calendar time, app version and campaigns are matched by construction.

## 2. Feature definitions (every window ends at anchor_time, uses events with ts <= anchor_time only)
Windows W: 24 h, 72 h, 7 d (168 h), 14 d (336 h), 30 d (DB only), ps (since period start). Lagged variants (sensitivity) shift the window end to anchor − g, g ∈ {1 h, 24 h}.
GA4 = `ga_clean` (debug removed), user key `uid`; all dates UTC; windows are half-open (t−L, t].
* g_sess_W distinct `p_ga_session_id`; g_days_W distinct UTC days with >=1 event; g_engmin_W = Σ `p_engagement_time_msec` on `user_engagement` / 60000; g_scr_W = count `screen_view`.
* g_col_n_W = count `color_fm_session_end`; g_col_done_W = those with `p_is_completed` in (true, TRUE, 1); g_col_min_W = Σ min(duration_seconds, 7200)/60; g_col_dur_mean_W = mean duration (NaN if no colouring session); g_col_rate_W = done/n (NaN if n = 0).
* From `ga_micro` (last_ts in (t−L, t] so no record straddling the anchor is used): g_tool_W = Σ n of `color_fm_tool_use`; g_tool_per_col_W = g_tool_W / g_col_n_W (NaN if no colouring session); g_undo_ratio_W = Σ n `color_fm_action_undo_click` / g_tool_W (NaN if g_tool_W = 0).
* Recency: g_hsl = hours since last GA4 event (any event), capped at t − 2026-08-21; g_hsl_col = hours since last `color_fm_session_end`; g_hsl_start = hours since last `session_start`.
* Trend: g_trend_sess = ln((sess in (t−7d,t] + 1) / (sess in (t−14d,t−7d] + 1)); g_trend_eng same with engaged minutes. Decay: g_decay3 = sess(t−3d,t]/3 − sess(t−17d,t−3d]/14 (daily-rate change); g_decay3_med = 1 if sess(t−3d,t]/3 < median daily sessions in (t−17d,t−3d] (only where that median > 0; else NaN).
* Consistency: g_cons_ps = active days since period start / ceil(elapsed days) (ps-admissible anchors only).
DB = `actions`: d_start_W (rows `started`), d_done_W (`completed`), d_pics_W (distinct picture_id), d_days_W (distinct UTC days), d_hsl = hours since last action (capped t − 2026-07-16).
Transformations (pre-specified): counts, minutes, hours → ln(1+x); trend/decay/share/ratio features untransformed. Binary features: any_W = 1 if feature "sessions" (GA) or "started" (DB) > 0 in W.
Effect scale: conditional-logit OR per +1 SD of the transformed feature (SD over all anchors in that test's population). Reading: OR > 1 means higher odds of being the case when the feature is higher.

## 3. Primary hypotheses (family F1, BH over these 7; two-sided tests, direction pre-stated)
P1 recency: ln(1+g_hsl): OR > 1 (cases were last seen longer ago than controls).
P2 volume: ln(1+g_sess_336): OR < 1.
P3 time in app: ln(1+g_engmin_336): OR < 1.
P4 depth: ln(1+g_col_done_336): OR < 1.
P5 trend: g_trend_sess (last 7 d vs previous 7 d): OR < 1 (declining before cancelling).
P6 consistency: g_days_336 (active days in 14 d): OR < 1.
P7 DB volume: ln(1+d_start_720) (pictures started in 30 d): OR < 1.
P8 (model, separate family F8): in the joint conditional-logit on COMMON the likelihood-ratio test of the model against the null is significant, and the drop-one-dimension LR tests identify which dimension (recency / volume / depth / trend) retains information. No dimension is pre-declared the winner.
Everything else is exploratory and labelled `primary=0` in the ledger.

## 4. Analyses and families (BH-FDR within family; q reported)
F1 primary (P1–P7). F2 GA4 features × windows (all others, continuous: OR/SD + paired medians). F3 DB features × windows. F4 binary "any activity in W" (Mantel–Haenszel OR). F5 dose-response (categorical conditional logit; p-trend with ordinal scores). F6 strata heterogeneity (interaction Wald test, for P1–P7 + selected features × 3 splits). F7 sensitivity/replication runs of the primary features (each run logged; q within F7). F8 joint model terms and dimension tests. F9 AUC (CV, no p-value; logged with CI).
(i) Paired/MH: for each feature the ledger gets: n strata, mean of case values, mean of stratum-mean control values (raw scale), conditional-logit OR/SD with Wald 95% CI and p; sign-flip/permutation p and paired median difference in `note`. MH ORs for binaries.
(ii) Dose-response: features g_hsl, g_sess_336, g_engmin_336, g_col_done_336, g_days_336, d_start_720. Categories = quartiles of the CONTROL distribution (distinct controls); if >=25% of controls tie at the minimum, lowest category = that value and the rest split into tertiles (or fewer when ties). Reference = the most engaged category (most recent / most usage). Conditional logit with category dummies; p-trend with ordinal score 0 (most engaged) .. K−1.
(iii) Joint model (<= 8 predictors, z-scored on COMMON): ln(1+g_hsl) [recency], ln(1+g_sess_336), ln(1+g_engmin_336), g_days_336 [volume], ln(1+g_col_done_336) [depth], g_trend_sess [trend], ln(1+d_start_720) [volume, DB] (7 predictors). VIF computed; rule: if VIF > 5, drop within-dimension the predictor with smaller |z| in its univariable test, refit; report both full and reduced fits. Dimension tests: LR test dropping each dimension block (recency / volume (sess, eng, days, DB) / depth / trend) from the final model, and each dimension alone vs null.
(iv) Strata: ORs per subgroup + interaction p; elapsed < 24 h vs >= 24 h reported with and without the < 24 h anchors (first-period anchors within hours of purchase: window mostly pre-purchase, labelled).
(v) Sensitivity: (a) GA4 vs DB twin features; (b) excluding users with no GA4 event observed before the anchor (past-only; the README's "no event at all 14/05–19/10" uses future information and is run only as a labelled comparison); (c) window lengths 24 h … 14 d; (d) lag g = 1 h and 24 h (removes the "opened the app on the way to cancel" proximity); (e) controls with tol_mult = 1 only; (f) excluding yearly `purchase_row` controls (their auto-renew history before 25/08 is unknown: some may already have cancelled); (g) leave-out of the heaviest 5% anchors on the same usage measure; (h) time split 15/09; (i) plan split; (j) first vs later; (k) elapsed >= 24 h only.
AUC: 5-fold CV by case_id, conditional-logit fitted on training strata, score = x·β on test strata; metric = within-stratum AUC (share of controls scored below the case, ties 0.5, averaged over strata) with 95% bootstrap CI over strata; best single feature + joint model + each dimension model. Common-support = COMMON.
Power: reported as MDE_OR = exp(2.8 × SE_logOR) from the observed SE of each primary test.

## 5. Replication and tiers (pre-specified)
Replication axes: time split (before vs on/after 15/09), plan split (monthly vs yearly-family), first vs later period, leave-out heaviest 5%, tol_mult = 1 only, lag 1 h, elapsed >= 24 h. An axis REPLICATES when the estimate keeps the pooled direction and (single sample axes) its 95% CI excludes 1; (two-half axes) both halves keep the pooled direction, the heterogeneity (interaction) p >= 0.10 and at least one half has CI excluding 1. Tier A = primary q < 0.05 in its family AND >= 2 axes replicate. B = primary q < 0.10 with partial replication. C = nominal p < 0.05 only or descriptive. D = tested, no detectable difference (CI stated).
Association vs mechanism: each headline gets the strongest alternative explanation (confounders: plan, tenure/elapsed, country/price tier, device, source, intro offer, app version, proximity-to-cancel session, GA4 collection gaps) and whether it was tested here.

## 6. Reproducibility
code/build_features.py → feat.parquet (+ coverage_report.csv); code/run_analysis.py → tests_ledger.csv + tables; code/make_findings.py → findings.json. Run with `python -X utf8 -I`; seeds fixed (5000 permutations, 1000 bootstraps, 2026).
