"""Print key numbers for the write-up (reads review_themes_by_app.csv + reviews_coded_detail.csv + reddit_threads_coded.csv)."""
import csv, sys, pathlib, collections
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(20_000_000)
V = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice")
det = list(csv.DictReader((V / "raw" / "reviews_coded_detail.csv").open(encoding="utf-8-sig", newline="")))
G = {"G1": ["Lake", "Pigment", "Infinity", "ColorPop", "Recolor", "Colorfy", "CozyHome", "ColorGoods", "Colora"], "G2": ["HappyColor", "ZenColor", "PixelArt", "PaintByNumber"], "G3": ["Finch", "Calm", "Headspace"]}
def val(r, k): return int(r[k]) if r[k] not in ("", None) else 0
def pooled(apps, band, themes, win="full"):
    rs = [r for r in det if r["app"] in apps and ((int(r["rating"]) <= 2) if band == "low" else (int(r["rating"]) >= 4) if band == "high" else True) and (win == "full" or r["in_90d"] == "1")]
    n = len(rs)
    return n, {t: (sum(val(r, t) for r in rs), round(100 * sum(val(r, t) for r in rs) / n, 1) if n else None) for t in themes}
T_low = ["paywall_price", "trial_billing_cancel", "paywall_or_billing_any", "ads_complaint", "ai_content", "bugs_crash_sync", "customer_support_issue", "moderation_ban", "value_not_worth"]
T_high = ["relax_calm_sleep_stress", "usage_bedtime_night", "paywall_price", "ads_complaint", "tools_brush_blend_layers", "apple_pencil_ipad", "kids_children", "comparison_other_app", "recommends_to_others", "library_quality", "library_freshness_variety", "cozy_vibe", "community_sharing_social", "ai_content", "seasonal_holiday_content", "value_worth_it"]
for gname, apps in (("G1 pooled", G["G1"]), ("G1 w/o Colora", [a for a in G["G1"] if a != "Colora"]), ("G2 pooled", G["G2"]), ("G3 pooled", G["G3"]), ("ALL coloring G1+G2", G["G1"] + G["G2"])):
    for band, T in (("low", T_low), ("high", T_high)):
        n, d = pooled(apps, band, T)
        print(f"\n[{gname}] band={band} n={n}: " + " | ".join(f"{t}={d[t][0]} ({d[t][1]}%)" for t in T))
# per-app share of ratings and 4-5 star paywall
print("\nPer-app: n, %1-2star, avg star (text), n_4_5, n_1_2")
for app in sum(G.values(), []):
    rs = [r for r in det if r["app"] == app]
    lo = sum(1 for r in rs if int(r["rating"]) <= 2); hi = sum(1 for r in rs if int(r["rating"]) >= 4)
    print(f"  {app:13} n={len(rs):3} low={lo:3} ({100*lo/len(rs):.0f}%) high={hi:3} avg={sum(int(r['rating']) for r in rs)/len(rs):.2f}")
# Reddit
red = list(csv.DictReader((V / "reddit_threads_coded.csv").open(encoding="utf-8-sig", newline="")))
nonprom = [r for r in red if "DEV_PROMO" not in r["theme_codes"]]
print("\nReddit coded:", len(red), "| non-promo:", len(nonprom))
cnt = collections.Counter(c for r in nonprom for c in r["theme_codes"].split("|"))
print("non-promo code counts:", dict(cnt.most_common(20)))
for code in ("SUB_FATIGUE", "AI_BACKLASH", "TOOLS_REALISM", "ANDROID_GAP", "SENIOR_FAMILY", "WELLNESS_USE", "MARKER_BRIDGE", "COZY_STYLE", "IMPORT_OWN_PAGES", "ADS_AVERSION"):
    rs = [r for r in nonprom if code in r["theme_codes"].split("|")]
    yrs = collections.Counter(r["recency_bucket"] for r in rs); subs = sorted({r["subreddit"] for r in rs})
    print(f"  {code}: n={len(rs)} years={dict(yrs)} subs={subs}")
dev = [r for r in red if "DEV_PROMO" in r["theme_codes"]]
print("dev promo threads:", len(dev), "| median score/comments:", sorted(int(r["score"]) for r in dev)[len(dev)//2], sorted(int(r["num_comments"]) for r in dev)[len(dev)//2], "| max score:", max(int(r["score"]) for r in dev))
