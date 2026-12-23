# PRD: SRS Review v2 — Anki/FSRS Model

**Status:** Draft | **Version:** 1.0 | **Date:** 2026-06-18

---

## 1. Problem Statement

The current SM-2 implementation (v0.9) is missing:
- No learning steps → new cards jump to multi-day intervals before initial memory trace forms
- No relearning phase → forgotten card treated same as hard recall
- No daily limits → overwhelming queue causes session abandonment
- SM-2 ease factor underperforms FSRS-4.5 on measured retention
- No next-interval preview on buttons → no feedback loop for self-grading

**Cost of not solving:** If users can't tell the product is helping them remember words, they churn. SRS is the core retention loop of Panji.

---

## 2. User Stories

**Story 1 — Learning phase:** As a learner seeing a card for the first time, I want to see it again within minutes before long-term scheduling, so I form an initial memory before the card disappears for days.

**Story 2 — Relearning on lapse:** As a learner who fails a review card, I want it to reappear shortly in the same session, so I leave having re-consolidated the word.

**Story 3 — Daily limits:** As a learner opening Review tab, I want to see new + review counts capped at a predictable daily limit.

**Story 4 — Interval preview:** As a learner grading a card, I want to see next-review interval beneath each button (e.g. "1m", "10m", "3d", "1w"), so my grading choice feels tangible.

**Story 5 — Session stats:** Cards reviewed + time elapsed on session complete.

**Story 6 — Due badge:** Badge on HomeShell Review tab showing total due today.

---

## 3. Acceptance Criteria

### FSRS-4.5 Algorithm
- [ ] D/S/R model, 17 fixed weights (w0–w16) at Anki defaults, desired_retention = 0.90
- [ ] Stability, difficulty, retrievability computed per card per review per published formulas
- [ ] Next interval = S (simplified for desired_retention=0.9): `I = round(S / FACTOR * (r^(1/DECAY) - 1))`
- [ ] SQLite migration: add `fsrs_stability REAL`, `fsrs_difficulty REAL`, `srs_step INTEGER`
- [ ] SM-2 migration: existing cards map `srs_interval_days → fsrs_stability` via `S = interval / -ln(0.9)`

### Card Lifecycle
- [ ] States: `new` → `learning` → `review` → `relearning`
- [ ] Learning steps: 1m → 10m. Pass 10m step → graduate to `review`
- [ ] Again on `learning` → restart from 1m step
- [ ] Again on `review` → move to `relearning`, step = 10m
- [ ] Easy on `new` → skip learning, graduate directly to `review`
- [ ] After relearning step complete → return to `review`, stability penalized

### Daily Limits
- [ ] Default: 20 new/day, 200 reviews/day (AppDatabase settings)
- [ ] Queue order: relearning first → due reviews → new cards
- [ ] Learning-step cards (intra-session, due in minutes) not counted against daily cap
- [ ] Header: `New: X  Learn: Y  Review: Z` live-updating

### Answer Buttons
- [ ] Interval preview under each button: `<1m`, `Xm`, `Xh`, `Xd`, `Xw`, `Xmo`
- [ ] Preview computed before user answers
- [ ] All 4 buttons shown for all card states

### Session Stats
- [ ] Summary card: total reviewed, total time (mm:ss), breakdown Again/Hard/Good/Easy
- [ ] Time pauses when app backgrounded

### Due Badge
- [ ] Badge = (new available today, capped) + (reviews due now, capped)
- [ ] Hidden when 0, shows "99+" when > 99
- [ ] Updates on app foreground + session complete

### Analytics
- [ ] `log_srs_session_start`: card_count, new_count, review_count
- [ ] `log_srs_card_rated`: card_state, rating, next_interval_days
- [ ] `log_srs_session_complete`: cards_reviewed, elapsed_seconds, again_count, good_count

### i18n
- [ ] All new strings in AppStrings across 18 locales. check_i18n.sh passes.

---

## 4. Out of Scope
Cloze cards, image occlusion, filtered decks, per-deck settings UI, user-adjustable weights, undo, sync.

---

## 5. Open Questions

| # | Question | Rec |
|---|----------|-----|
| 1 | Migrate existing SM-2 cards or reset to new? | Migrate: map interval → estimated S |
| 2 | Hard multiplier for learning-state cards? | Match Anki 23.x behavior |
| 3 | Daily limit resets at midnight device local time? | Yes, local timezone |
| 4 | Include learning-step cards in badge count? | No — only schedulable queue |
