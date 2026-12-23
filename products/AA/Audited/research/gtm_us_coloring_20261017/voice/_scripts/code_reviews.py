"""Apply lexicon.THEMES to the dated US RSS reviews -> raw/reviews_coded_detail.csv (flags only, no review text)
Usage: python -I code_reviews.py
"""
import csv, sys, pathlib, re, datetime as dt, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lexicon as L
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10_000_000)
BASE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice/raw")
W0 = dt.date(2026, 7, 18); W1 = dt.date(2026, 10, 17)
GROUP3 = {"Finch", "Calm", "Headspace"}

CALM_RELAX = re.compile(L.THEMES["relax_calm_sleep_stress"].pattern.replace(r"\bcalm\w*", r"\bcalm(ing|ed|er|s|ness|ly)\b"), re.I)

rows = []
for f in sorted((BASE / "rss_reviews_us_dated").glob("rss_dated_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        rows.extend(csv.DictReader(fh))

out = []
for r in rows:
    text = L.norm(r["title"] + " . " + r["content"])
    d = dt.date.fromisoformat(r["updated"][:10])
    app = r["app"]
    rec = {"app": app, "app_id": r["app_id"], "review_id": r["review_id"], "date": d.isoformat(), "rating": int(r["rating"]),
           "app_version": r["app_version"], "n_words": len(text.split()), "in_90d": int(W0 <= d <= W1)}
    for th, pat in L.THEMES.items():
        t = text
        p = pat
        if app == "Calm" and th == "relax_calm_sleep_stress":
            p = CALM_RELAX
        if app == "CozyHome" and th == "cozy_vibe":
            t = re.sub(r"cozy home", " ", text, flags=re.I)
        if th in L.COLORING_ONLY and app in GROUP3:
            rec[th] = ""   # not applicable
            continue
        rec[th] = int(bool(p.search(t)))
    named = []
    for name, p in L.COMP_RX.items():
        if name in L.APP_SELF.get(app, set()):
            continue
        if p.search(text):
            named.append(name)
    rec["competitors_named"] = "|".join(named)
    rec["comparison_named_competitor"] = int(bool(named))
    rec["comparison_other_app"] = int(bool(rec["comparison_other_app_phrase"] or named))
    rec["discovery_any"] = int(any(rec[k] for k in ("discovery_tiktok", "discovery_other_social", "discovery_saw_ad", "discovery_friend_family", "discovery_professional")))
    rec["paywall_or_billing_any"] = int(bool(rec["paywall_price"] or rec["trial_billing_cancel"]))
    rec["ads_complaint"] = int(bool(rec["ads"] and not rec["ads_positive_few_or_none"]))
    rec["likely_minor_author"] = int(bool(L.MINOR_SELF.search(text)))
    toks = text.split()
    rec["likely_non_english"] = int(len(toks) >= 4 and not L.ENGLISH_STOP.search(text))
    rec["empty_or_tiny"] = int(len(toks) <= 3)
    out.append(rec)

cols = list(out[0].keys())
with (BASE / "reviews_coded_detail.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(out)
print("coded", len(out), "reviews ->", BASE / "reviews_coded_detail.csv")

meta = ("app", "app_id", "review_id", "date", "rating", "app_version", "n_words", "in_90d", "competitors_named")
themes = [c for c in cols if c not in meta]
apps = list(dict.fromkeys(r["app"] for r in out))
print(f"{'theme':30}" + "".join(f"{a[:7]:>8}" for a in apps) + "   ALL")
for th in themes:
    line = f"{th:30}"
    tot = 0
    for a in apps:
        n = sum((r[th] or 0) for r in out if r["app"] == a); tot += n
        line += f"{n:8}"
    print(line + f"{tot:6}")
