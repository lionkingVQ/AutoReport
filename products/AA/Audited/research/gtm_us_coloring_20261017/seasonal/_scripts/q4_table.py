# -*- coding: utf-8 -*-
"""Print markdown tables: (a) events active/upcoming at 2026-10-17, (b) Halloween 2025 vs 2026 per app, (c) holiday 2025 timeline per app."""
import csv, os, collections

BASE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
rows = list(csv.DictReader(open(os.path.join(BASE, "events_all_app_store.csv"), encoding="utf-8-sig")))
out = []
out.append("### (a) Sự kiện đang chạy hoặc đã báo trước tại 17/10/2026 (thẻ App Store)\n")
out.append("| App | Sự kiện | Bắt đầu | Kết thúc | Nhãn mùa |\n|---|---|---|---|---|")
for r in sorted(rows, key=lambda r: (r["start_utc_date"], r["app"])):
    if r["end_utc_date"] >= "2026-10-17":
        out.append(f"| {r['app']} | {r['event_title']} | {r['start_utc_date']} | {r['end_utc_date']} | {r['season_label']} |")
out.append("\n### (b) Halloween 2025 so với Halloween 2026 (số thẻ sự kiện mang nhãn Halloween)\n")
out.append("| App | Halloween 2025 | Halloween 2026 |\n|---|---|---|")
apps = sorted(set(r["app"] for r in rows))
for a in apps:
    h25 = [r for r in rows if r["app"] == a and r["season_label"] == "Halloween 2025"]
    h26 = [r for r in rows if r["app"] == a and r["season_label"] == "Halloween 2026"]
    f = lambda l: "; ".join(f"{r['event_title']} ({r['start_utc_date'][5:]}..{r['end_utc_date'][5:]})" for r in l) or "-"
    out.append(f"| {a} | {f(h25)} | {f(h26)} |")
out.append("\n### (c) Mùa lễ 2025 (Thanksgiving/BF/Christmas/New Year) theo app\n")
out.append("| App | Sự kiện | Bắt đầu | Kết thúc |\n|---|---|---|---|")
for r in sorted(rows, key=lambda r: (r["app"], r["start_utc_date"])):
    if r["season_label"] in ("Thanksgiving 2025", "Black Friday / Cyber Monday 2025", "Christmas / Holiday 2025", "New Year 2026"):
        out.append(f"| {r['app']} | {r['event_title']} | {r['start_utc_date']} | {r['end_utc_date']} |")
txt = "\n".join(out)
open(os.path.join(BASE, "raw", "q4_tables.md"), "w", encoding="utf-8").write(txt)
print(txt)
