"""Build coded detail + aggregated deliverable review_themes_by_app.csv (+ review_sample_coverage.csv).
Inputs : raw/rss_reviews_us_dated/*.csv  (public Apple RSS, US, pulled 2026-10-17)
Outputs: raw/reviews_coded_detail.csv (flags only) ; ../review_themes_by_app.csv ; ../review_sample_coverage.csv ; raw/pivot_summary.txt
"""
import csv, sys, pathlib, re, math, datetime as dt, collections, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lexicon as L
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10_000_000)
VOICE = pathlib.Path(r"C:/Users/Admin/AppData/Local/Temp/claude/D--eUp-Workspace-arch/a871b513-300c-45f4-80a3-cf4b05b2f6c8/scratchpad/gtm-us/voice")
RAW = VOICE / "raw"
W0 = dt.date(2026, 7, 18); W1 = dt.date(2026, 10, 17)
GROUP3 = {"Finch", "Calm", "Headspace"}
META = {  # app -> (group, display name, seller)
    "Lake": ("G1_free_draw_subscription", "Lake: Coloring Book for Adults", "Lake d.o.o."),
    "Pigment": ("G1_free_draw_subscription", "Adult Coloring Book - Pigment", "Pixite Inc."),
    "Infinity": ("G1_free_draw_subscription", "Infinity Coloring Book", "Infinitefy OU"),
    "ColorPop": ("G1_free_draw_subscription", "Color Pop: AI Coloring Book", "MWM"),
    "Recolor": ("G1_free_draw_subscription", "Recolor: Adult Coloring Book", "Sumoing Ltd"),
    "Colorfy": ("G1_free_draw_subscription", "Colorfy: Coloring Book Games", "Wildlife Studios, Inc"),
    "CozyHome": ("G1_free_draw_subscription", "Cozy Home: Comfy Coloring Book", "Abovegames LTD"),
    "ColorGoods": ("G1_free_draw_subscription", "Color Goods - Coloring Games", "Dewela Lda"),
    "Colora": ("G1_free_draw_subscription", "Colora: Adult Coloring Book", "AF10 S.r.l."),
    "HappyColor": ("G2_color_by_number_pixel", "Happy Color - Coloring Games", "X-FLOW LTD"),
    "ZenColor": ("G2_color_by_number_pixel", "Zen Color - Color By Number", "OAKEVER GAMES PTE. LTD."),
    "PixelArt": ("G2_color_by_number_pixel", "Pixel Art - Color by Number", "Easybrain Ltd"),
    "PaintByNumber": ("G2_color_by_number_pixel", "Paint by Number Coloring Game", "OAKEVER GAMES PTE. LTD."),
    "Finch": ("G3_wellness_cozy", "Finch: Self-Care Pet", "Finch Care Public Benefit Corporation"),
    "Calm": ("G3_wellness_cozy", "Calm", "Calm.com, Inc."),
    "Headspace": ("G3_wellness_cozy", "Headspace: Sleep & Meditation", "Headspace Inc."),
}
# --- manual labels for 'how I found the app' (read all 109 candidates by hand 2026-10-17; key = last 8 chars of review_id) ---
DISC = {
    "88956020": "store_browse_search", "49956260": "store_browse_search", "75206649": "store_browse_search", "23775218": "store_browse_search",
    "64556188": "store_browse_search", "48624134": "store_browse_search", "89909545": "store_browse_search",
    "89860531": "other_social", "58930335": "other_social", "99077466": "other_social",
    "40485831": "friend_family", "44412224": "friend_family", "62850247": "friend_family", "59267827": "friend_family", "45771091": "friend_family",
    "40055492": "friend_family", "39725078": "friend_family", "39659036": "friend_family", "36330908": "friend_family", "04564266": "friend_family",
    "73251961": "friend_family", "06090536": "friend_family",
    "98599082": "tiktok", "75767888": "ad_unspecified", "25067135": "ad_unspecified",
    "23659115": "professional", "34209131": "professional",
    "27538618": "rewards_platform",
}
DISC_SUBTHEMES = {"discovery_tiktok": {"tiktok"}, "discovery_other_social": {"other_social"}, "discovery_ad_unspecified": {"ad_unspecified"},
                  "discovery_friend_family": {"friend_family"}, "discovery_professional": {"professional"}, "discovery_rewards_platform": {"rewards_platform"},
                  "discovery_store_browse_search": {"store_browse_search"}}

CALM_RELAX = re.compile(L.THEMES["relax_calm_sleep_stress"].pattern.replace(r"\bcalm\w*", r"\bcalm(ing|ed|er|s|ness|ly)\b"), re.I)
NOT_RELAXING = re.compile(r"(not|isn'?t|wasn'?t|anything but|far from|no longer|never) (at all |very |really |even )?(relax\w*|calm\w*|peaceful|soothing|zen|cozy)|stress(ful|ing)|makes? me (more )?(stress|anxious|angry|mad)|raises? my (blood pressure|anxiety)|anxiety[- ](inducing|provoking)|ruin\w* (the |my )?(relax|experience|calm|vibe|flow)|ironic", re.I)

# --- read reviews -------------------------------------------------------------------------------------------------------------
rows = []
for f in sorted((RAW / "rss_reviews_us_dated").glob("rss_dated_*_us.csv")):
    with f.open(encoding="utf-8-sig", newline="") as fh:
        rows.extend(csv.DictReader(fh))
suffix_count = collections.Counter(r["review_id"][-8:] for r in rows)
for k in DISC:
    assert suffix_count[k] == 1, ("ambiguous discovery key", k, suffix_count[k])

coded = []
for r in rows:
    text = L.norm(r["title"] + " . " + r["content"])
    d = dt.date.fromisoformat(r["updated"][:10]); app = r["app"]
    rec = {"app": app, "app_id": r["app_id"], "review_id": r["review_id"], "date": d.isoformat(), "rating": int(r["rating"]), "app_version": r["app_version"],
           "n_words": len(text.split()), "in_90d": int(W0 <= d <= W1)}
    for th, pat in L.THEMES.items():
        t = text; p = pat
        if app == "Calm" and th == "relax_calm_sleep_stress": p = CALM_RELAX
        if app == "CozyHome" and th == "cozy_vibe": t = re.sub(r"cozy home", " ", text, flags=re.I)
        if th in L.COLORING_ONLY and app in GROUP3:
            rec[th] = ""; continue
        rec[th] = int(bool(p.search(t)))
    rec["value_worth_it"] = int(bool(rec["value_worth_it"] and not rec["value_not_worth"]))
    named = [n for n, p in L.COMP_RX.items() if n not in L.APP_SELF.get(app, set()) and p.search(text)]
    rec["competitors_named"] = "|".join(named)
    rec["comparison_named_competitor"] = int(bool(named))
    rec["comparison_other_app"] = int(bool(rec["comparison_other_app_phrase"] or named))
    lab = DISC.get(r["review_id"][-8:], "")
    rec["discovery_label_manual"] = lab
    for th, labs in DISC_SUBTHEMES.items(): rec[th] = int(lab in labs)
    rec["discovery_any_stated"] = int(bool(lab))
    rec["paywall_or_billing_any"] = int(bool(rec["paywall_price"] or rec["trial_billing_cancel"]))
    rec["ads_complaint"] = int(bool(rec["ads"] and not rec["ads_positive_few_or_none"]))
    rec["not_relaxing_complaint"] = int(bool(NOT_RELAXING.search(text)))
    rec["likely_minor_author"] = int(bool(L.MINOR_SELF.search(text)))
    toks = text.split()
    rec["likely_non_english"] = int(len(toks) >= 4 and not L.ENGLISH_STOP.search(text))
    rec["empty_or_tiny"] = int(len(toks) <= 3)
    coded.append(rec)

cols = list(coded[0].keys())
with (RAW / "reviews_coded_detail.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(coded)

# --- aggregate -----------------------------------------------------------------------------------------------------------------
THEME_OUT = [  # (theme_id, label_vi, precision_tier, polarity_note)
    ("paywall_price", "Paywall / giá / khoá nội dung (nhắc tới)", "H", ""),
    ("trial_billing_cancel", "Dùng thử / tính phí / huỷ / hoàn tiền", "H", ""),
    ("paywall_or_billing_any", "Gộp: paywall/giá HOẶC dùng thử/huỷ/tính phí", "H", ""),
    ("value_not_worth", "Phàn nàn giá không đáng / quá đắt", "M", ""),
    ("value_worth_it", "Khen giá đáng tiền (chỉ band 4-5 sao)", "L", "positive_only_4_5"),
    ("deception_scam_claims", "Cáo buộc lừa / 'ghi miễn phí nhưng không'", "M", ""),
    ("library_quality", "Chất lượng tranh / hình / hoạ sĩ", "M", "coloring_only"),
    ("library_freshness_variety", "Độ mới / đa dạng / hết tranh", "M", "coloring_only"),
    ("tools_brush_blend_layers", "Công cụ: cọ, blend, layer, palette, hoạ tiết", "M", "coloring_only"),
    ("apple_pencil_ipad", "Nhắc Apple Pencil / iPad", "H", "coloring_only"),
    ("ads_complaint", "Quảng cáo trong app (nhắc tới, trừ câu khen 'ít/không có ads')", "H", ""),
    ("bugs_crash_sync", "Lỗi / crash / đồng bộ / mất tiến độ", "M", ""),
    ("customer_support_issue", "Hỗ trợ khách hàng không phản hồi", "M", ""),
    ("moderation_ban", "Bị ban / kiểm duyệt cộng đồng", "H", ""),
    ("ai_content", "AI (tranh do AI vẽ / tính năng AI)", "M", ""),
    ("sound_asmr_music", "Âm thanh / ASMR / nhạc", "M", ""),
    ("community_sharing_social", "Cộng đồng / chia sẻ / bạn bè", "L", ""),
    ("relax_calm_sleep_stress", "Thư giãn / calm / ngủ / giảm stress / lo âu", "M", ""),
    ("not_relaxing_complaint", "Chê 'không thư giãn / gây stress' (nghịch lý lời hứa)", "M", ""),
    ("cozy_vibe", "Từ khoá cozy / comfy / hygge", "M", "coloring_only"),
    ("usage_bedtime_night", "Dùng trước khi ngủ / ban đêm", "M", ""),
    ("habit_streak_routine", "Thói quen / streak / hằng ngày", "L", ""),
    ("kids_children", "Nhắc trẻ em / thiếu niên", "M", ""),
    ("gifts", "Từ khoá quà tặng (gift/birthday/Christmas...)", "L", ""),
    ("seasonal_holiday_content", "Nội dung theo mùa / lễ", "M", ""),
    ("comparison_other_app", "So sánh app khác (cụm từ HOẶC nêu tên đối thủ)", "M", ""),
    ("comparison_named_competitor", "Nêu tên app đối thủ cụ thể", "M", ""),
    ("search_intent_for_app", "Đang tìm app (ý định)", "M", ""),
    ("discovery_any_stated", "Nêu nguồn biết đến app (gán tay, cận dưới)", "M", "manual_lower_bound"),
    ("discovery_tiktok", "Biết qua TikTok (gán tay)", "M", "manual_lower_bound"),
    ("discovery_other_social", "Biết qua YouTube/Instagram/Facebook (gán tay)", "M", "manual_lower_bound"),
    ("discovery_ad_unspecified", "Biết qua quảng cáo, không rõ nền tảng (gán tay)", "M", "manual_lower_bound"),
    ("discovery_friend_family", "Biết qua bạn bè / người thân (gán tay)", "M", "manual_lower_bound"),
    ("discovery_professional", "Biết qua bác sĩ / nhà trị liệu (gán tay)", "M", "manual_lower_bound"),
    ("discovery_rewards_platform", "Biết qua nền tảng thưởng (Freecash...) (gán tay)", "M", "manual_lower_bound"),
    ("discovery_store_browse_search", "Tự tìm / lướt App Store (gán tay)", "M", "manual_lower_bound"),
    ("recommends_to_others", "Giới thiệu app cho người khác", "M", ""),
    ("star_inflation_note", "Tự nhận cho sao để 'được thấy' (nhiễu sao)", "L", ""),
    ("likely_minor_author", "Tự nhận là trẻ / thiếu niên (heuristic, bỏ sót nhiều)", "L", ""),
    ("likely_non_english", "Không phải tiếng Anh (heuristic)", "M", ""),
    ("empty_or_tiny", "Chỉ có sao / <=3 từ", "H", ""),
]
BANDS = {"1-2": lambda s: s <= 2, "3": lambda s: s == 3, "4-5": lambda s: s >= 4, "all": lambda s: True}
SOURCE = "Apple RSS customerreviews US (public); lexicon v2"
CAVEAT = "Mẫu tự chọn, <=500 bản gần nhất; không đọc xu hướng theo tháng; n<30 chỉ ghi số tuyệt đối"

def wilson(k, n, z=1.96):
    if n == 0: return ("", "")
    p = k / n; den = 1 + z * z / n
    c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - h) / den * 100, 1), round((c + h) / den * 100, 1))

def conf(prec, n_band, note):
    if n_band < 30: return "Thấp"
    if prec == "L": return "Thấp"
    if "manual_lower_bound" in note: return "Trung bình"
    if prec == "H" and n_band >= 100: return "Cao"
    return "Trung bình"

out_rows = []
cov_rows = []
apps = list(META.keys())
for app in apps:
    grp, disp, seller = META[app]
    sub_all = [r for r in coded if r["app"] == app]
    for win in ("full_sample", "last_90d"):
        sub = [r for r in sub_all if (win == "full_sample" or r["in_90d"])]
        dates = sorted(r["date"] for r in sub)
        wdates = f"{dates[0]}..{dates[-1]}" if dates else ""
        cov_rows.append({"app": app, "app_id": sub_all[0]["app_id"], "app_name": disp, "seller": seller, "group": grp, "window": win, "n_text_reviews": len(sub),
                         "date_min": dates[0] if dates else "", "date_max": dates[-1] if dates else "",
                         "n_1_2": sum(1 for r in sub if r["rating"] <= 2), "n_3": sum(1 for r in sub if r["rating"] == 3), "n_4_5": sum(1 for r in sub if r["rating"] >= 4),
                         "avg_star_text_sample": round(sum(r["rating"] for r in sub) / len(sub), 2) if sub else "",
                         "pct_non_english": round(100 * sum(r["likely_non_english"] for r in sub) / len(sub), 1) if sub else "",
                         "pct_tiny_le3_words": round(100 * sum(r["empty_or_tiny"] for r in sub) / len(sub), 1) if sub else "",
                         "source": SOURCE, "tier": "T2", "confidence": "Trung bình" if len(sub) >= 100 else "Thấp"})
        for band, fn in BANDS.items():
            bsub = [r for r in sub if fn(r["rating"])]
            nb = len(bsub)
            for th, lab, prec, note in THEME_OUT:
                if "positive_only_4_5" in note and band not in ("4-5",): continue
                if "coloring_only" in note and app in GROUP3:
                    continue
                vals = [r[th] for r in bsub]
                k = sum(int(v) for v in vals if v != "")
                small = int(nb < 30)
                lo, hi = ("", "") if small else wilson(k, nb)
                out_rows.append({"app": app, "app_id": sub_all[0]["app_id"], "seller": seller, "group": grp, "window": win, "window_dates_covered": wdates,
                                 "rating_band": band, "theme": th, "theme_label_vi": lab, "n_band": nb, "n_theme": k,
                                 "share_pct": "" if small else round(100 * k / nb, 1), "ci95_low_pct": lo, "ci95_high_pct": hi,
                                 "small_n_flag": small, "polarity_note": note, "regex_precision_est": prec,
                                 "source": SOURCE, "tier": "T2", "confidence": conf(prec, nb, note),
                                 "caveat": CAVEAT})
with (VOICE / "review_themes_by_app.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out_rows[0].keys())); w.writeheader(); w.writerows(out_rows)
with (VOICE / "review_sample_coverage.csv").open("w", encoding="utf-8-sig", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(cov_rows[0].keys())); w.writeheader(); w.writerows(cov_rows)
print("wrote", len(out_rows), "theme rows;", len(cov_rows), "coverage rows")

# --- pivot for my own reading ----------------------------------------------------------------------------------------------------
idx = {(r["app"], r["window"], r["rating_band"], r["theme"]): r for r in out_rows}
def cell(app, win, band, th):
    r = idx.get((app, win, band, th))
    if not r: return "  n/a "
    if r["small_n_flag"]: return f"{r['n_theme']:>3}/{r['n_band']:<3}*"
    return f"{r['share_pct']:5.1f}% "
lines = []
for win in ("full_sample", "last_90d"):
    for band in ("1-2", "4-5"):
        keys = ["paywall_price", "trial_billing_cancel", "ads_complaint", "bugs_crash_sync", "ai_content", "library_freshness_variety", "tools_brush_blend_layers",
                "relax_calm_sleep_stress", "kids_children", "comparison_other_app", "customer_support_issue", "moderation_ban"]
        lines.append(f"\n##### window={win} band={band}  (share of band; '*' = n<30 shown as count/n)")
        lines.append(f"{'app':13} {'n':>4} " + " ".join(f"{k[:9]:>9}" for k in keys))
        for app in apps:
            n = idx[(app, win, band, "paywall_price")]["n_band"]
            lines.append(f"{app:13} {n:4} " + " ".join(f"{cell(app, win, band, k):>9}" for k in keys))
(RAW / "pivot_summary.txt").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines))
