# -*- coding: utf-8 -*-
"""Compute season x app matrix and lead-time stats from events_all_app_store.csv (my own output)."""
import csv, collections, os, statistics, datetime, re

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
rows = list(csv.DictReader(open(os.path.join(BASE, "events_all_app_store.csv"), encoding="utf-8-sig")))
print("total unique store events:", len(rows))
apps = sorted(set(r["app"] for r in rows))
print("events per app:", {a: sum(1 for r in rows if r["app"] == a) for a in apps})

COLS = ["Halloween 2025", "Thanksgiving 2025", "Black Friday / Cyber Monday 2025", "Christmas / Holiday 2025", "New Year 2026",
        "Valentine 2026", "St. Patrick's Day 2026", "Easter / Spring 2026", "Mother's Day 2026", "Father's Day 2026", "Summer 2026", "Back-to-school 2026",
        "Halloween 2026"]
mat = collections.defaultdict(lambda: collections.Counter())
for r in rows:
    mat[r["app"]][r["season_label"]] += 1
lines = ["| App | " + " | ".join(c.replace(" / ", "/") for c in COLS) + " | non-seasonal | tổng |", "|---|" + "---|" * (len(COLS) + 2)]
for a in apps:
    cells = [str(mat[a].get(c, 0) or "-") for c in COLS]
    ns = mat[a].get("non-seasonal", 0)
    tot = sum(1 for r in rows if r["app"] == a)
    lines.append(f"| {a} | " + " | ".join(cells) + f" | {ns or '-'} | {tot} |")
open(os.path.join(BASE, "raw", "season_matrix.md"), "w", encoding="utf-8").write("\n".join(lines))
print("\n".join(lines))

# lead time: events first seen (Wayback) before start
leads = collections.defaultdict(list)
for r in rows:
    fs, st = r["first_seen_capture"], r["start_utc_date"]
    if fs and st and re.match(r"\d{4}-\d{2}-\d{2}$", fs) and fs < st and not r["evidence_url"].startswith("https://apps.apple.com"):
        leads[r["app"]].append((datetime.date.fromisoformat(st) - datetime.date.fromisoformat(fs)).days)
print("lead-time (days between first Wayback capture showing the event and its start), per app: median/max/n")
for a, l in sorted(leads.items()):
    print(f"  {a}: median {statistics.median(l)} max {max(l)} n {len(l)}")
allv = [x for l in leads.values() for x in l]
if allv:
    print("  ALL: median", statistics.median(allv), "max", max(allv), "n", len(allv), "(Apple allows promotion up to 14 days before start)")

# Apple-recorded promotion lead (promotionStartDate) where the old page format exposed it
pl = collections.defaultdict(list)
for r in rows:
    ps, st = r.get("promotion_start_utc_date", ""), r["start_utc_date"]
    if ps and st and ps <= st:
        pl[r["app"]].append((datetime.date.fromisoformat(st) - datetime.date.fromisoformat(ps)).days)
print("promotion lead recorded by Apple (promotionStartDate -> startDate), per app: median/max/n")
for a, l in sorted(pl.items()):
    print(f"  {a}: median {statistics.median(l)} max {max(l)} n {len(l)}")
allp = [x for l in pl.values() for x in l]
if allp:
    print("  ALL: median", statistics.median(allp), "max", max(allp), "n", len(allp))

# cadence: events per app per 30 days within 2025-10-01..2026-10-16
span = (datetime.date(2026, 10, 16) - datetime.date(2025, 10, 1)).days
print("cadence (events started in window / months):")
for a in apps:
    n = sum(1 for r in rows if r["app"] == a and "2025-10-01" <= r["start_utc_date"] <= "2026-10-16")
    print(f"  {a}: {n} events in {span} days => {n / (span / 30.4):.1f} per month")
