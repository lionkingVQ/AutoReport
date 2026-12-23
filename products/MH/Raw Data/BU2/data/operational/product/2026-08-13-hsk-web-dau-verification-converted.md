# HSK Web DAU Growth Verification — Raw GA4 Data
**Extracted:** 2026-08-13 | **Property:** HSK (283900292) | **Analysis Type:** Platform-level active users trending

---

## Query 1: Period 1 — Previous 30 Days (60daysAgo to 31daysAgo)

**GA4 Report [HSK]** — 60daysAgo to 31daysAgo — 3 total rows

| platform | activeUsers | newUsers | sessions | engagementRate | averageSessionDuration |
|----------|------------|----------|----------|-----------------|----------------------|
| iOS | 39,199 | 17,565 | 92,900 | 0.81 | 1,722.99 |
| Android | 31,266 | 17,103 | 76,988 | 0.81 | 1,316.98 |
| web | 6,799 | 5,904 | 15,929 | 0.67 | 516.43 |

**Totals:** activeUsers: 77,264 | newUsers: 40,572 | sessions: 185,817

---

## Query 2: Period 2 — Recent 30 Days (30daysAgo to today)

**GA4 Report [HSK]** — 30daysAgo to today — 3 total rows

| platform | activeUsers | newUsers | sessions | engagementRate | averageSessionDuration |
|----------|------------|----------|----------|-----------------|----------------------|
| iOS | 36,686 | 15,780 | 87,352 | 0.79 | 1,574.98 |
| Android | 29,488 | 16,007 | 69,821 | 0.80 | 1,208.55 |
| web | 10,318 | 9,026 | 21,154 | 0.68 | 502.69 |

**Totals:** activeUsers: 76,492 | newUsers: 40,813 | sessions: 178,327

---

## Query 3: Weekly Trend (90daysAgo to today)

**GA4 Report [HSK]** — 90daysAgo to today — 42 total rows

| isoYearIsoWeek | platform | activeUsers | newUsers | sessions |
|---|---|---|---|---|
| 202625 | iOS | 12,831 | 4,502 | 22,814 |
| 202627 | iOS | 12,542 | 4,118 | 21,000 |
| 202626 | iOS | 12,183 | 3,872 | 21,095 |
| 202624 | iOS | 12,063 | 4,292 | 21,127 |
| 202628 | iOS | 12,040 | 3,928 | 21,365 |
| 202631 | iOS | 11,833 | 3,827 | 20,397 |
| 202632 | iOS | 11,689 | 3,756 | 19,978 |
| 202629 | iOS | 11,371 | 3,483 | 19,187 |
| 202623 | iOS | 11,231 | 3,370 | 18,933 |
| 202630 | iOS | 10,852 | 3,316 | 18,072 |
| 202621 | iOS | 10,568 | 2,697 | 18,132 |
| 202622 | iOS | 10,358 | 2,880 | 17,215 |
| 202625 | Android | 9,940 | 4,149 | 18,143 |
| 202627 | Android | 9,699 | 4,092 | 17,641 |
| 202626 | Android | 9,611 | 3,914 | 18,320 |
| 202624 | Android | 9,580 | 4,065 | 18,244 |
| 202623 | Android | 9,333 | 3,838 | 18,001 |
| 202628 | Android | 9,213 | 3,833 | 17,624 |
| 202629 | Android | 9,066 | 3,655 | 16,577 |
| 202631 | Android | 8,995 | 3,745 | 16,895 |
| 202632 | Android | 8,814 | 3,600 | 15,867 |
| 202630 | Android | 8,761 | 3,616 | 16,107 |
| 202621 | Android | 8,163 | 2,975 | 16,208 |
| 202622 | Android | 8,135 | 3,013 | 16,159 |
| 202633 | iOS | 6,228 | 1,951 | 9,588 |
| 202620 | iOS | 4,860 | 1,089 | 7,477 |
| 202633 | Android | 4,745 | 1,895 | 7,706 |
| 202620 | Android | 3,910 | 1,277 | 6,534 |
| 202631 | web | 3,323 | 2,597 | 5,852 |
| 202632 | web | 3,111 | 2,393 | 5,364 |
| 202630 | web | 2,347 | 1,786 | 4,399 |
| 202624 | web | 2,247 | 1,845 | 4,113 |
| 202625 | web | 1,901 | 1,459 | 3,851 |
| 202626 | web | 1,900 | 1,418 | 3,889 |
| 202629 | web | 1,826 | 1,358 | 3,692 |
| 202627 | web | 1,812 | 1,360 | 3,689 |
| 202628 | web | 1,761 | 1,299 | 3,706 |
| 202623 | web | 1,559 | 1,182 | 3,097 |
| 202633 | web | 1,546 | 1,068 | 2,494 |
| 202621 | web | 1,450 | 1,056 | 2,955 |
| 202622 | web | 1,310 | 921 | 2,815 |
| 202620 | web | 666 | 428 | 1,174 |

---

## Data Definitions

### GA4 Metrics
- **activeUsers:** Number of unique users who had at least one engagement event (user_engagement, purchase, custom event tracked via session_engaged)
- **newUsers:** Count of users with user_type = "new"
- **sessions:** Total number of sessions (defined by session_start event)
- **engagementRate:** Proportion of engaged sessions (sessions with user_engagement event) / total sessions
- **averageSessionDuration:** Total duration (seconds) of all sessions divided by number of sessions

### Dimensions
- **platform:** Device platform (iOS, Android, web) — derived from device.operating_system
- **isoYearIsoWeek:** ISO 8601 week number (format: YYYYWWW, e.g., 202625 = 2026, week 25)

---

## Data Quality Notes

- **Sample period:** 90 days (weeks 20–33 of ISO calendar 2026)
- **Completeness:** No missing values reported; GA4 returned all requested dimensions
- **Grain:** Platform-level aggregates; no session-level detail included
- **Freshness:** Query extracted on 2026-08-13 using relative date ranges
- **Retention:** Data retained for 13 weeks of weekly breakdown; supports trend analysis

---

## Usage Notes

- Use **Query 1 vs Query 2** for period-over-period analysis (30-day rolling windows)
- Use **Query 3** for weekly trend detection, seasonal patterns, campaign impact timing
- **iOS/Android users are NOT mutually exclusive** — users may app-switch during sessions
- **Web platform** includes both desktop and tablet traffic (browser-based)
- **New user definition** is GA4's first-party user_type classification (may differ from organic acquisition)

---

## Related Documents
- Analysis summary: [[2026-08-13-hsk-web-dau-growth-verification.md]] (reports/analysis/)
- HSK product overview: [[hsk-product-overview]] (data/product-wiki/)
- GA4 property configuration: [[ga4-hsk-setup]] (docs/analytics/)

