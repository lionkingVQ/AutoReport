# -*- coding: utf-8 -*-
"""Tính lại MỌI số phái sinh của kênh App Store (iOS) từ dữ liệu thô trên đĩa.

Chạy: python -I -X utf8 ios_recompute.py   (PYTHONIOENCODING=utf-8, PROJECT_CODE=AA)
Đầu ra: ios_recompute_output.json cùng thư mục. Không gọi mạng, không sửa dữ liệu thô.
"""
import csv
import collections
import datetime as dt
import hashlib
import json
import os
import re
import statistics
import sys

os.environ.setdefault("PROJECT_CODE", "AA")

ROOT = "C:/QH"
RES = ROOT + "/products/AA/Audited/research/colora_comms_20261013_20261031"
IOS = RES + "/ios"
VER = IOS + "/verify"
SYN = RES + "/synthesis"
SCR = ROOT + "/products/AA/scratchpad/colora-comms-20261103/media"
OUT = SYN + "/_scripts/ios_recompute_output.json"

UTC = dt.timezone.utc


def P(s):
    """'2026-10-09T15:21:12Z' hoặc '2026-10-09' -> datetime UTC."""
    s = s.strip()
    if len(s) == 10:
        return dt.datetime.fromisoformat(s).replace(tzinfo=UTC)
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(UTC)


def days(a, b):
    return (b - a).total_seconds() / 86400.0


def rd(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


W0 = P("2026-10-13T00:00:00Z")
W1 = P("2026-10-31T23:59:59Z")
READ = P("2026-11-03T07:34:00Z")  # lần đọc đầu của agent thu thập
out = {"window": [W0.isoformat(), W1.isoformat()], "window_days": round(days(W0, W1 + dt.timedelta(seconds=1)), 3)}

# ---------------------------------------------------------------- A. PHIÊN BẢN
vh = rd(ROOT + "/Raw Data/Market Metrics/art/2026/VersionHistory/ios_versionHistory_6755427681_us_2026-11-03.csv")
vers = sorted([(P(r["release_date"]), r["version"]) for r in vh])
assert len(vers) == 24, len(vers)
by_month = collections.Counter(d.strftime("%Y-%m") for d, _ in vers)
in_win = [(d.isoformat(), v) for d, v in vers if W0 <= d <= W1]
last = vers[-1]
gaps = [(vers[i][1], vers[i + 1][1], round(days(vers[i][0], vers[i + 1][0]), 2)) for i in range(len(vers) - 1)]
blocks = {
    "05-23/09": sum(1 for d, _ in vers if P("2026-09-05T00:00:00Z") <= d < P("2026-09-24T00:00:00Z")),
    "24/09-12/10": sum(1 for d, _ in vers if P("2026-09-24T00:00:00Z") <= d < P("2026-10-13T00:00:00Z")),
    "13-31/10": len(in_win),
}
longest = max(gaps, key=lambda g: g[2])
out["versions"] = {
    "n_versions": len(vers),
    "by_month": dict(by_month),
    "in_window": in_win,
    "latest": [last[0].isoformat(), last[1]],
    "latest_to_window_start_days": round(days(last[0], W0), 2),
    "latest_to_window_end_days": round(days(last[0], W1), 2),
    "latest_to_read_days": round(days(last[0], READ), 2),
    "blocks_19d": blocks,
    "longest_gap": {"from": longest[0], "to": longest[1], "days": longest[2]},
    "median_gap_aug31_to_oct9_days": round(statistics.median([g[2] for g in gaps if g[1] in ("1.0.14", "1.0.15", "1.0.16", "1.0.18", "1.0.19", "1.0.20", "1.0.21", "1.0.22", "1.0.23", "1.0.24", "1.0.25", "1.0.26", "1.0.27")]), 2),
    "missing_numbers": ["1.0.10", "1.0.11", "1.0.13", "1.0.17"],
}
assert blocks == {"05-23/09": 8, "24/09-12/10": 3, "13-31/10": 0}, blocks
assert last[1] == "1.0.27" and not in_win

# ---------------------------------------------------------------- B. ĐÁNH GIÁ CÓ CHỮ + PHẢN HỒI
rv = rd(VER + "/v13_legacy_reviews_all.csv")
assert len(rv) == 30
col = rd(IOS + "/ios_reviews_text_20261103.csv")
col_ids = set()
for r in col:
    for k in r:
        if "review_id" in k.lower() or k.lower() == "id":
            col_ids.add(r[k])
ver_ids = {r["review_id"] for r in rv}
by_store = collections.Counter(r["storefront"] for r in rv)
inw_rev = [(r["storefront"], r["date_utc"], r["rating"], r["title"], r["is_edited"]) for r in rv if W0 <= P(r["date_utc"]) <= W1]
us = sorted([r for r in rv if r["storefront"] == "us"], key=lambda r: r["date_utc"])
us_dates = [r["date_utc"] for r in us]
before = max(d for d in us_dates if P(d) < W0)
after = min(d for d in us_dates if P(d) > W1)
resp = sorted([(r["dev_response_modified_utc"], r["storefront"], r["review_id"], r["rating"]) for r in rv if r["dev_response_modified_utc"]])
resp_dt = [P(x[0]) for x in resp]
bursts = collections.OrderedDict()
for t in resp_dt:
    bursts.setdefault(t.strftime("%Y-%m-%d"), []).append(t)
burst_days = list(bursts)
burst_gaps = [round(days(P(burst_days[i]), P(burst_days[i + 1])), 1) for i in range(len(burst_days) - 1)]
out["reviews"] = {
    "n_text_reviews": len(rv),
    "by_storefront": dict(by_store),
    "ids_match_collector": (col_ids == ver_ids) if col_ids else "không đọc được cột id của file thu thập",
    "in_window": inw_rev,
    "n_in_window": len(inw_rev),
    "us_n": len(us),
    "us_in_window": sum(1 for d in us_dates if W0 <= P(d) <= W1),
    "us_last_before_window": before,
    "us_first_after_window": after,
    "us_gap_days": round(days(P(before), P(after)), 1),
    "us_gap_days_window_covered": "08/10 18:35:20Z -> 01/11 14:28:04Z",
    "dev_responses_n": len(resp),
    "dev_responses": resp,
    "dev_response_latest": resp[-1][0],
    "dev_responses_in_window": sum(1 for t in resp_dt if W0 <= t <= W1),
    "dev_bursts": {k: len(v) for k, v in bursts.items()},
    "dev_burst_gap_days": burst_gaps,
    "days_since_last_reply_at_read": round(days(resp_dt[-1], READ), 1),
    "dev_reply_share_all": round(len(resp) / len(rv) * 100, 1),
    "ratings_of_text_reviews_in_window": [x[2] for x in inw_rev],
}
assert by_store == collections.Counter({"us": 18, "gb": 3, "ca": 2, "au": 1, "nz": 1, "de": 1, "fr": 1, "be": 1, "es": 1, "nl": 1}), by_store
assert out["reviews"]["n_in_window"] == 2 and out["reviews"]["us_in_window"] == 0 and out["reviews"]["dev_responses_in_window"] == 0
assert len(resp) == 8 and resp[-1][0] == "2026-10-10T22:47:39Z"

# những đánh giá <=3 sao có chữ từ 22/09 và chủ đề tiền/paywall (đọc nội dung thủ công, ghi nhãn ở đây để truy vết)
low = [(r["date_utc"], r["storefront"], r["rating"], r["title"]) for r in rv if int(r["rating"]) <= 3 and P(r["date_utc"]) >= P("2026-09-22T00:00:00Z")]
low.sort()
theme_money = {  # nhãn đọc tay từ v13_legacy_reviews_all.csv (title+content)
    "2026-09-22T19:51:52Z": True,   # GB 2*: bị tính tiền ngay (dùng thử)
    "2026-09-26T12:04:04Z": True,   # US 3*: 'Too many extra fees'
    "2026-10-08T18:35:20Z": True,   # US 2*: 'Super greedy'
    "2026-10-15T05:43:14Z": False,  # CA 1*: 'its trash / i hate it' không nêu lý do
    "2026-10-16T20:17:01Z": True,   # ES 1*: 'app de pago'
    "2026-11-01T14:28:04Z": False,  # US 3*: nói về ít ảnh/đa dạng; 'The price wasn't bad'
}
assert [x[0] for x in low] == sorted(theme_money), [x[0] for x in low]
out["reviews"]["low_star_since_0922"] = {"n": len(low), "n_money_theme": sum(theme_money.values()), "items": low}

# ---------------------------------------------------------------- C. LƯỢT CHẤM SAO
base_row = [r for r in rd(RES + "/../gtm_us_coloring_20261017/store/app_page_signals_us_20261017.csv") if r["track_id"] == "6755427681"][0]
base_hist = [int(x) for x in base_row["rating_hist_5to1"].split("/")]  # 5->1
meta_us = [r for r in rd(VER + "/v13_legacy_meta_by_store.csv") if r["cc"] == "us"][0]
now_hist = [int(x) for x in meta_us["hist_1to5"].split("/")][::-1]  # -> 5..1
pg = [r for r in rd(VER + "/v04_store_ratings.csv") if r["cc"] == "us"][0]
assert [int(x) for x in pg["hist_5to1"].split("/")] == now_hist
lk = json.load(open(SCR + "/ios/lookup/lookup_us.json", encoding="utf-8"))
lk_item = (lk["results"] if "results" in lk else lk)[0]
n_base, n_now = sum(base_hist), sum(now_hist)
avg = lambda h: sum(v * (5 - i) for i, v in enumerate(h)) / sum(h)
inc = [b - a for a, b in zip(base_hist, now_hist)]
d_days = 17.0  # 17/10 -> 03/11 (giờ đọc 17/10 không rõ: ±1 ngày)
out["ratings_us"] = {
    "baseline_1710": {"n": n_base, "hist_5to1": base_hist, "avg": round(avg(base_hist), 3)},
    "now_0311_page": {"n": n_now, "hist_5to1": now_hist, "avg": round(avg(now_hist), 3)},
    "lookup_0311": {"userRatingCount": lk_item.get("userRatingCount"), "averageUserRating": lk_item.get("averageUserRating")},
    "increment_page": n_now - n_base,
    "increment_lookup": lk_item.get("userRatingCount") - n_base,
    "increment_hist_5to1": inc,
    "pct_growth_page": round((n_now / n_base - 1) * 100, 1),
    "pct_growth_lookup": round((lk_item.get("userRatingCount") / n_base - 1) * 100, 1),
    "per_day_page": round((n_now - n_base) / d_days, 2),
    "per_day_lookup": round((lk_item.get("userRatingCount") - n_base) / d_days, 2),
    "share_5star_of_increment_pct": round(inc[0] / sum(inc) * 100, 1),
    "le2star_share_baseline_pct": round((base_hist[3] + base_hist[4]) / n_base * 100, 1),
    "le2star_share_now_pct": round((now_hist[3] + now_hist[4]) / n_now * 100, 1),
    "text_reviews_share_baseline_pct": round(17 / n_base * 100, 1),
    "text_reviews_share_now_pct": round(18 / n_now * 100, 1),
    "new_text_per_new_rating_pct": round(1 / (n_now - n_base) * 100, 2),
    "lifetime_avg_per_day_to_1710": round(n_base / days(P("2026-03-18"), P("2026-10-17")), 2),
    "baseline_days_since_launch": round(days(P("2026-03-18"), P("2026-10-17")), 0),
}
assert (n_base, n_now) == (158, 259) and inc == [89, 5, 4, 1, 2]
# kiểm tra khả năng dùng số 259 trong tài liệu mang dấu 27/10 làm mốc ngày
pg_txt = open(SCR + "/ios/web/id6755427681_us.page.txt", encoding="utf-8", errors="replace").read()
legacy = json.load(open(VER + "/v12_legacy_endpoint_cache_test.json", encoding="utf-8"))
out["ratings_us"]["legacy_doc_check"] = {
    "legacy_doc_timestamp": legacy["tests"][0]["timestamp"],
    "legacy_doc_ratingCount": legacy["tests"][0]["ratingCount"],
    "page_0311_contains_review_1101_id_count": pg_txt.count("14737928052"),
    "reading": "Tài liệu mang dấu 27/10 ghi 259 = số trang 03/11, trong khi trang 03/11 đã chứa đánh giá 01/11 (đến sau mốc 27/10) -> số 259 trong tài liệu không đóng băng ở 27/10; không dùng làm mốc ngày.",
}
assert legacy["tests"][0]["ratingCount"] == 259 and out["ratings_us"]["legacy_doc_check"]["page_0311_contains_review_1101_id_count"] >= 1

# AppGoblin tuần (T3)
wk = rd(VER + "/v09_appgoblin_weekly_metrics.csv")
wk_sel = {r["week_start"][:10]: r for r in wk if r["week_start"][:10] >= "2026-09-21"}
out["appgoblin_weekly_t3"] = {
    k: {"installs_est": int(v["weekly_installs_est"]), "ratings": int(v["weekly_ratings"]), "ratings_per_day": round(int(v["weekly_ratings"]) / 7, 2), "cum_ratings": int(v["cumulative_ratings"])}
    for k, v in wk_sel.items()
}
out["appgoblin_weekly_t3"]["installs_ratio_1019_vs_0921"] = round(int(wk_sel["2026-10-19"]["weekly_installs_est"]) / int(wk_sel["2026-09-21"]["weekly_installs_est"]), 1)

# ---------------------------------------------------------------- D. CỬA HÀNG
lkall = rd(VER + "/v03_allstores_lookup.csv")
have = [r for r in lkall if r["resultCount"] == "1"]
tot = sum(int(r["userRatingCount"] or 0) for r in have)
us_lk = int([r for r in have if r["cc"] == "us"][0]["userRatingCount"])
sub25 = [r for r in have if r["in_collector_27"] == "True"]
top = sorted(((int(r["userRatingCount"] or 0), r["cc"]) for r in have), reverse=True)[:8]
out["storefronts"] = {
    "n_lookup": len(lkall),
    "n_with_app": len(have),
    "n_without_app": len(lkall) - len(have),
    "all_version_1.0.27_0910": all(r["version"] == "1.0.27" and r["currentVersionReleaseDate"] == "2026-10-09T15:21:12Z" for r in have),
    "sum_userRatingCount": tot,
    "n_with_ratings": sum(1 for r in have if int(r["userRatingCount"] or 0) > 0),
    "us_share_pct_lookup": round(us_lk / tot * 100, 1),
    "top8": top,
    "collector_subset_n": len(sub25),
    "collector_subset_sum": sum(int(r["userRatingCount"] or 0) for r in sub25),
    "extra_ratings_from_unchecked": tot - sum(int(r["userRatingCount"] or 0) for r in sub25),
}
assert (len(lkall), len(have), tot) == (173, 115, 509) and out["storefronts"]["all_version_1.0.27_0910"]

# ---------------------------------------------------------------- E. HẠNG (AppGoblin T3 + Apple RSS T2)
ag = rd(VER + "/v09_appgoblin_ranks_by_country.csv")
agw = [r for r in ag if "2026-10-13" <= r["date"] <= "2026-10-31"]
G, F = "TOP_GROSSING_IPAD: LIFESTYLE", "TOP_FREE_IPAD: LIFESTYLE"
best = {}
for r in agw:
    k = (r["country"], r["chart"])
    v = int(r["rank"])
    if k not in best or v < best[k][0]:
        best[k] = (v, r["date"])
t10 = lambda ch: sorted([(v[0], k[0], v[1]) for k, v in best.items() if k[1] == ch and v[0] <= 10])
us_series = {ch: sorted((r["date"], int(r["rank"])) for r in agw if r["country"] == "US" and r["chart"] == ch) for ch in (F, G)}
usv = {ch: [x[1] for x in s] for ch, s in us_series.items()}
all_us = lambda ch: sorted((r["date"], int(r["rank"])) for r in ag if r["country"] == "US" and r["chart"] == ch)
ser = lambda cc, ch: sorted((r["date"], int(r["rank"])) for r in ag if r["country"] == cc and r["chart"] == ch)
fi_g = ser("FI", G)
pt_g = ser("PT", G)
ios_chart_rows = {ch: len({k[0] for k in best if k[1] == ch}) for ch in ("TOP_FREE_IOS: LIFESTYLE", "TOP_GROSSING_IOS: LIFESTYLE")}
iphone_best = sorted([(v[0], k[0], k[1], v[1]) for k, v in best.items() if "IOS" in k[1]])[:3]
out["ranks_appgoblin_t3"] = {
    "n_points_total": len(ag),
    "n_points_in_window": len(agw),
    "n_countries_total": len({r["country"] for r in ag}),
    "n_countries_in_window": len({r["country"] for r in agw}),
    "dates_in_window": sorted({r["date"] for r in agw}),
    "us_free_ipad": {"n": len(usv[F]), "min": min(usv[F]), "max": max(usv[F]), "median": statistics.median(usv[F]), "series": us_series[F]},
    "us_grossing_ipad": {"n": len(usv[G]), "min": min(usv[G]), "max": max(usv[G]), "median": statistics.median(usv[G]), "series": us_series[G]},
    "us_pre_post": {"free_ipad": [x for x in all_us(F) if x[0] < "2026-10-13" or x[0] > "2026-10-31"], "grossing_ipad": [x for x in all_us(G) if x[0] < "2026-10-13" or x[0] > "2026-10-31"]},
    "grossing_ipad_top10_countries": t10(G),
    "free_ipad_top10_countries": t10(F),
    "n_grossing_top10": len(t10(G)),
    "n_free_top10": len(t10(F)),
    "n_countries_any_top10": len({x[1] for x in t10(G)} | {x[1] for x in t10(F)}),
    "iphone_chart_countries_in_window": ios_chart_rows,
    "iphone_best_in_window": iphone_best,
    "fi_grossing_ipad": fi_g,
    "fi_grossing_days_le4_in_window_or_0211": [x for x in fi_g if x[1] <= 4],
    "pt_grossing_ipad": pt_g,
}
assert (len(ag), len(agw)) == (662, 500) and out["ranks_appgoblin_t3"]["n_countries_in_window"] == 45
assert (min(usv[F]), max(usv[F]), min(usv[G]), max(usv[G])) == (36, 50, 15, 25)

rss = rd(VER + "/v14_charts_intl_20261103.csv")
pres = collections.defaultdict(list)
for r in rss:
    if r["apple_rss_rank"].strip():
        pres[r["chart"]].append((int(r["apple_rss_rank"]), r["country"].upper()))
cc = rd(VER + "/v09b_appgoblin_vs_apple_rss_crosscheck.csv")
pairs = [(r["cc"], r["chart"], int(r["apple_rss_rank_20261103"]), int(r["appgoblin_rank_20261102"])) for r in cc if r["apple_rss_rank_20261103"].strip() and r["appgoblin_rank_20261102"].strip()]
ad = [abs(p[2] - p[3]) for p in pairs]
out["ranks_apple_rss_0311_t2"] = {
    "n_queries": len(rss),
    "n_countries": len({r["country"] for r in rss}),
    "free_ipad_lifestyle_in_top100": len(pres[F]),
    "grossing_ipad_lifestyle_in_top100": len(pres[G]),
    "iphone_in_top100": {k: sorted(v) for k, v in pres.items() if "IOS" in k},
    "fi_se_grossing_ipad": [x for x in sorted(pres[G]) if x[1] in ("FI", "SE")],
    "us_ipad": {"free": [x for x in pres[F] if x[1] == "US"], "grossing": [x for x in pres[G] if x[1] == "US"]},
    "crosscheck_pairs": len(pairs),
    "crosscheck_median_abs_diff": statistics.median(ad),
    "crosscheck_max_abs_diff": max(ad),
    "crosscheck_mean_abs_diff": round(statistics.mean(ad), 2),
    "crosscheck_apple_worse_n": sum(1 for p in pairs if p[2] > p[3]),
}
assert len(pres[F]) == 24 and len(pres[G]) == 15 and len(pairs) == 17

# ---------------------------------------------------------------- F. IAP
iu = rd(VER + "/v06b_iap_union.csv")
out["iap"] = {
    "n_names_union_115": len(iu),
    "n_premium": sum(1 for r in iu if r["iap_name"].startswith("Premium")),
    "n_books": sum(1 for r in iu if not r["iap_name"].startswith("Premium")),
    "weekly_in_n_stores": int([r for r in iu if r["iap_name"] == "Premium Weekly"][0]["n_storefronts"]),
    "annual_in_n_stores": int([r for r in iu if r["iap_name"] == "Premium Annual"][0]["n_storefronts"]),
    "monthly_in_n_stores": int([r for r in iu if r["iap_name"] == "Premium Monthly"][0]["n_storefronts"]),
    "legacy_1027_addons": legacy["tests"][0]["addOns"],
    "legacy_1027_n_addons": legacy["tests"][0]["n_addOns"],
    "weekly_us_0311_pages": "4.99",
}
assert len(iu) == 19 and out["iap"]["n_premium"] == 3 and out["iap"]["n_books"] == 16
pl = [r for r in rd(RES + "/../gtm_us_coloring_20261017/seasonal/pricing_ladders_us.csv") if r["app"] == "Colora" and r["plan"].startswith("weekly")][0]
out["iap"]["baseline_csv_weekly"] = {"price_usd": pl["price_usd"], "read_date": pl["read_date"], "tier": pl["tier"]}
imc = open(ROOT + "/products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261017_imc-blue-ocean-lake-pigment-colora-colorpop_2026-04_2026-10.md", encoding="utf-8").read()
m = re.search(r"2,99 USD/tuần, 9,99 USD/tháng, 39,99 USD/năm \(danh sách mua trong app trên App Store, kéo 15/10\)", imc)
out["iap"]["baseline_report_weekly_299_text_found"] = bool(m)
lake_map = open(ROOT + "/products/AA/Reports/Competitors/all/2026/10/all_competitors_all_20261016_competitor-messaging-map_2026-10.md", encoding="utf-8").read()
out["iap"]["lake_weekly_299_in_messaging_map"] = "| Lake | 4,62 / 82.068 | tuần 2,99; tháng 9,99;" in lake_map
er = [r for r in rd(RES + "/earned/items.csv") if r["id"] == "earned-13"][0]
out["iap"]["reddit_0510"] = {"date_utc": er["date_utc"], "has_text": "I just pay the 2.99 weekly" in er["text_seen"], "tier_in_source": er["tier"]}
assert pl["price_usd"] == "4.99" and m and out["iap"]["reddit_0510"]["has_text"]

# ---------------------------------------------------------------- G. ẢNH STORE: CPP vs MẶC ĐỊNH (pixel)
cpp_summary = {}
try:
    from PIL import Image
    import numpy as np

    def load(p, size=None):
        im = Image.open(p).convert("RGB")
        if size and im.size != size:
            im = im.resize(size, Image.LANCZOS)
        return np.asarray(im).astype("float32")

    dflt = {
        "iphone": ["iphone_01_creative-break", "iphone_02_real-artist", "iphone_03_daily-page", "iphone_04_share-pages", "iphone_05_find-creators", "iphone_06_buddy-coloring", "iphone_07_monthly-challenges", "iphone_08_quick-palettes", "iphone_09_manual-control", "iphone_10_popular-palettes"],
        "ipad": ["ipad_01_creative-break", "ipad_02_real-artist", "ipad_03_daily-page", "ipad_04_share-pages", "ipad_05_find-creators", "ipad_06_buddy-coloring", "ipad_07_monthly-challenges", "ipad_08_quick-palettes", "ipad_09_manual-control", "ipad_10_popular-palettes"],
    }
    cpp = {
        "iphone": ["cpp_iphone_01_01-before-after", "cpp_iphone_02_02-tap-to-fill", "cpp_iphone_03_03-daily-page", "cpp_iphone_04_04-real-artists", "cpp_iphone_05_05-real-markers", "cpp_iphone_06_06-your-books", "cpp_iphone_07_07-ipad-pencil", "cpp_iphone_08_08-share-feed"],
        "ipad": ["cpp_ipad_01_01-before-after", "cpp_ipad_02_02-tap-to-fill", "cpp_ipad_03_03-daily-page", "cpp_ipad_04_04-real-artists", "cpp_ipad_05_05-real-markers", "cpp_ipad_06_06-your-books", "cpp_ipad_07_07-ipad-pencil", "cpp_ipad_08_08-share-feed"],
    }
    for dev in ("iphone", "ipad"):
        rows = []
        for ci, cn in enumerate(cpp[dev], 1):
            c = Image.open(f"{SCR}/ios_verify/cpp/{cn}.png").convert("RGB")
            a = np.asarray(c).astype("float32")
            diffs = [float(np.mean(np.abs(a - load(f"{SCR}/ios/screenshots/{dn}.png", c.size)))) for dn in dflt[dev]]
            j = int(np.argmin(diffs))
            rows.append({"cpp_index": ci, "nearest_default_index": j + 1, "mean_abs_diff": round(diffs[j], 2), "second_best": round(sorted(diffs)[1], 2), "same_as_default": diffs[j] < 3.0})
        cpp_summary[dev] = {"n": len(rows), "n_same_as_default": sum(r["same_as_default"] for r in rows), "rows": rows}
except Exception as e:  # noqa
    cpp_summary = {"error": repr(e)}
out["cpp_pixel"] = cpp_summary
if "error" not in cpp_summary:
    assert cpp_summary["iphone"]["n_same_as_default"] == 3 and cpp_summary["ipad"]["n_same_as_default"] == 3

sc = rd(VER + "/v06_screens_by_store.csv")
L115 = rd(VER + "/v06b_listing_all.csv")
us_l = [r for r in L115 if r["cc"] == "us"][0]
same_uuid = sorted(r["cc"] for r in sc if r["phone_same_as_us"] == "True")
names_same = sum(1 for r in L115 if r["phone_names"] == us_l["phone_names"] and r["pad_names"] == us_l["pad_names"])
out["screens_115"] = {
    "n_stores": len(sc),
    "n_same_asset_uuid_as_us": len(same_uuid),
    "stores_same_asset_uuid_as_us": same_uuid,
    "n_different_asset_uuid": len(sc) - len(same_uuid),
    "n_same_file_names_as_us": names_same,
    "reading": "Tên tệp ảnh giống nhau ở 115/115 trang nhưng mã tài sản (UUID) trùng US chỉ ở 7 cửa hàng; 108 cửa hàng (gồm CA, GB, AU, DE, FR, MX) có tài sản khác -> chưa chứng minh 'không có ảnh bản địa hoá'; nội dung ảnh chưa được so (không thu thập lại).",
}
assert (len(same_uuid), names_same) == (7, 115), (len(same_uuid), names_same)
aud = {
    "editors_choice_true": sum(1 for r in L115 if r["editors_choice"] == "True"),
    "appEvents_shelf_true": sum(1 for r in L115 if r["has_appEvents_shelf"] == "True"),
    "featuredIn_shelf_true": sum(1 for r in L115 if r["has_featuredIn_shelf"] == "True"),
    "editorsChoice_shelf_true": sum(1 for r in L115 if r["has_editorsChoice_shelf"] == "True"),
    "version_date_all_0910": all("Oct 09 2026 15:21:12" in r["version_date"] for r in L115),
    "n_pages": len(L115),
}
legm = {r["cc"] for r in rd(VER + "/v13_legacy_meta_by_store.csv")}
posr = {r["cc"] for r in have if int(r["userRatingCount"] or 0) > 0}
aud["stores_with_ratings"] = len(posr)
aud["stores_with_ratings_not_covered_by_legacy_reviews_read"] = sorted(posr - legm)
aud["legacy_reviews_read_n_stores"] = len(legm)
out["listing_audit_115"] = aud
assert aud["editors_choice_true"] == aud["appEvents_shelf_true"] == aud["featuredIn_shelf_true"] == aud["editorsChoice_shelf_true"] == 0 and aud["version_date_all_0910"] and not aud["stores_with_ratings_not_covered_by_legacy_reviews_read"]
n17 = json.load(open(VER + "/v17_newsletter_ppid_check.json", encoding="utf-8"))
out["cpp_link"] = {"newsletter_1001_ppid": n17["checks"]["post_oct"]["ppid"], "newsletter_1001_dates": n17["checks"]["post_oct"]["dates"], "newsletter_0910_ppid": n17["checks"]["post_sep"]["ppid"]}
cppp = json.load(open(VER + "/v11_cpp_page.json", encoding="utf-8"))
out["cpp_page"] = {"promo_cpp": cppp["promo_cpp"], "promo_default": cppp["promo_default"], "http": cppp["http"], "utc": cppp["utc"]}
assert out["cpp_link"]["newsletter_1001_ppid"] == ["3459465c-c00e-4233-88e8-c56a79ecfc96"]

# ---------------------------------------------------------------- H. CHỈ MỤC SỔ RSS ('0 đánh giá') vs THỰC TẾ
idx = rd(ROOT + "/Raw Data/Market Metrics/art/2026/StoreReviews/rss_reviews_index.csv")
cix = [r for r in idx if r["app_id"] == "6755427681"]
out["repo_index_rss"] = {
    "colora_rows": len(cix),
    "rows_zero_reviews": sum(1 for r in cix if r["n_reviews"] == "0" and r["status"] == "khong co danh gia"),
    "real_text_reviews_legacy_endpoint": len(rv),
    "real_us": by_store["us"],
}
assert out["repo_index_rss"]["colora_rows"] == 23 and out["repo_index_rss"]["rows_zero_reviews"] == 23

# ---------------------------------------------------------------- I. SỐ MỤC
cj = json.load(open(SYN + "/_inputs/collect_ios.json", encoding="utf-8"))
vj = json.load(open(SYN + "/_inputs/verify_ios.json", encoding="utf-8"))
items = rd(IOS + "/items.csv")
verd = collections.Counter(v["verdict"] for v in vj["verdicts"])
out["input_counts"] = {
    "collect_items_in_result_json": len(cj["items"]),
    "collect_items_in_window_result_json": sum(1 for i in cj["items"] if i["in_window"]),
    "items_csv_rows": len(items),
    "items_csv_in_window": sum(1 for i in items if i["in_window"] == "true"),
    "verdicts": dict(verd),
    "missed_items": len(vj["missed_items"]),
    "missed_in_window": sum(1 for m_ in vj["missed_items"] if m_["in_window"]),
    "absences_checked": len(vj["absences_checked"]),
    "absences_hold": sum(1 for a in vj["absences_checked"] if a["holds"]),
    "absences_fail": [a["claim"] for a in vj["absences_checked"] if not a["holds"]],
    "blocked_collector": len(cj["blocked"]),
    "blocked_retried_verifier": len(vj["blocked_retried"]),
}
assert verd == {"confirmed": 16, "corrected": 3}, verd
assert out["input_counts"]["absences_hold"] == 11 and len(out["input_counts"]["absences_fail"]) == 1

# ---------------------------------------------------------------- J. BIÊN CỬA SỔ (<=12 giờ)
def dist_h(ts):
    t = P(ts)
    return round(min(abs((t - W0).total_seconds()), abs((W1 - t).total_seconds())) / 3600.0, 1)

out["boundary_hours"] = {
    "ca_review_1510": dist_h("2026-10-15T05:43:14Z"),
    "es_review_1610": dist_h("2026-10-16T20:17:01Z"),
    "cache_snapshot_2710": dist_h("2026-10-27T17:54:51Z"),
    "release_1.0.27_0910": round((W0 - P("2026-10-09T15:21:12Z")).total_seconds() / 3600.0, 1),
    "note": "mốc AppGoblin theo ngày (31/10) có giờ/múi giờ không rõ: coi là sát biên cuối",
}

# ---------------------------------------------------------------- K. ĐỐI CHIẾU LỊCH QUẢNG CÁO META (kênh ads_meta, chỉ để sinh giả thuyết T4)
am = json.load(open(SYN + "/digest_ads_meta.json", encoding="utf-8"))
am_txt = " ".join(t["event"] for t in am["timeline"])
need = ["DE+AT+CH", "IE+NZ", "FR-A", "ES, NL, SE, FI", "GB ×4", "CA+AU", "Dừng 2 mã IE+NZ", "Library ghi ngày dừng 15/10", "Dừng 2 mã ES", "bắt đầu 19/10", "Dừng 2 mã SE"]
out["ads_meta_crossref_t4"] = {
    "source": "synthesis/digest_ads_meta.json (đọc 04/11; kênh khác chốt, có thể đổi)",
    "substrings_found": {s: (s in am_txt) for s in need},
    "ad_countries_listed": ["DE", "AT", "CH", "IE", "NZ", "FR", "ES", "NL", "SE", "FI", "GB", "CA", "AU", "US"],
    "top10_grossing_countries": [x[1] for x in t10(G)],
}
ads = set(out["ads_meta_crossref_t4"]["ad_countries_listed"])
tg = out["ads_meta_crossref_t4"]["top10_grossing_countries"]
out["ads_meta_crossref_t4"]["top10_with_ads"] = sorted(c for c in tg if c in ads)
out["ads_meta_crossref_t4"]["top10_without_ads_seen"] = sorted(c for c in tg if c not in ads)
import datetime as _dt
_stop = {"NZ": "2026-10-15", "ES": "2026-10-27", "SE": "2026-10-28"}
_peak = {c: d for _, c, d in t10(G) if c in _stop}
out["ads_meta_crossref_t4"]["peak_after_stop_days"] = {c: (P(_peak[c]) - P(_stop[c])).days for c in _stop}
assert out["ads_meta_crossref_t4"]["peak_after_stop_days"] == {"NZ": 6, "ES": 2, "SE": 2}, out["ads_meta_crossref_t4"]["peak_after_stop_days"]
out["ads_meta_crossref_t4"]["us_flat"] = "US iPad grossing #15-#25 dù có quảng cáo từ 08/10 và 9 mã mới 30/10"
assert all(out["ads_meta_crossref_t4"]["substrings_found"].values()), out["ads_meta_crossref_t4"]["substrings_found"]
assert len(out["ads_meta_crossref_t4"]["top10_with_ads"]) == 10 and out["ads_meta_crossref_t4"]["top10_without_ads_seen"] == ["BE", "NO", "PT"], out["ads_meta_crossref_t4"]

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1, default=str)
print("OK ->", OUT)
print(json.dumps({k: out[k] for k in ("versions", "ratings_us", "storefronts", "input_counts")}, ensure_ascii=False, indent=1, default=str)[:6000])
