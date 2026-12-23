# -*- coding: utf-8 -*-
"""Tính lại mọi số phái sinh của kênh Google Play (Colora, cửa sổ 13-31/10/2026 UTC) từ dữ liệu thô trên đĩa.

Chạy: PYTHONIOENCODING=utf-8 python -I -X utf8 recompute_play.py
Ghi:  recompute_play_output.json (cùng thư mục)
Chỉ ĐỌC các file có sẵn; không gọi mạng; không ghi vào thư mục của kênh thu thập/kiểm chứng.
"""
import csv
import collections
import datetime as dt
import json
import os
import re
import statistics

ROOT = r"C:\QH\products\AA\Audited\research\colora_comms_20261013_20261031"
PLAY = os.path.join(ROOT, "play")
VER = os.path.join(PLAY, "verify")
OUT = os.path.join(ROOT, "synthesis", "_scripts", "recompute_play_output.json")
BASE_STORE = r"C:\QH\products\AA\Audited\research\gtm_us_coloring_20261017\store\play_us_snapshot_20261017.csv"
IOS_VER = r"C:\QH\Raw Data\Market Metrics\art\2026\VersionHistory\ios_versionHistory_6755427681_us_2026-11-03.csv"
LISTING_EN = os.path.join(PLAY, "play_listing_text_en_us.txt")

UTC = dt.timezone.utc


def ts(s):
    s = s.strip()
    if len(s) == 10:
        return dt.datetime.strptime(s, "%Y-%m-%d").replace(tzinfo=UTC)
    return dt.datetime.strptime(s.replace("Z", "+0000"), "%Y-%m-%dT%H:%M:%S%z")


def days(a, b):
    """số ngày (thực) từ a đến b"""
    return (b - a).total_seconds() / 86400.0


def hours(a, b):
    return (b - a).total_seconds() / 3600.0


def rd(x, n=2):
    return round(x, n)


def rows_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


out = {}

# ---------------------------------------------------------------- 1. mốc thời gian và khoảng cách
W0 = ts("2026-10-13T00:00:00Z")
W1 = ts("2026-10-31T23:59:59Z")
READ_FIRST = ts("2026-11-03T07:30:44Z")   # lần tải trang Play đầu tiên (fetch_log.csv)
READ_LAST = ts("2026-11-03T09:21:13Z")    # lần đọc cuối của kiểm chứng (verify_result.json: verified_at_utc)
RELEASED = dt.datetime.fromtimestamp(1787692227, UTC)   # epoch trong JSON nhúng
UPDATED = dt.datetime.fromtimestamp(1788364336, UTC)
REVIEW = dt.datetime.fromtimestamp(1792216410, UTC)     # epoch trong ds:10 (nano 125000000)
NEWSLETTER = ts("2026-09-02T14:55:02Z")                 # datePublished 14:55:02.106Z (v9_play_linked_pages.json)

out["window"] = {
    "start": W0.isoformat(), "end": W1.isoformat(),
    "length_days_inclusive": (W1.date() - W0.date()).days + 1,
}
out["epochs_to_utc"] = {
    "released_1787692227": RELEASED.isoformat(),
    "updated_1788364336": UPDATED.isoformat(),
    "review_1792216410": REVIEW.isoformat(),
}
out["intervals_days"] = {
    "updated_to_window_start": rd(days(UPDATED, W0)),
    "updated_to_window_start_calendar_days": (W0.date() - UPDATED.date()).days,
    "updated_to_window_end": rd(days(UPDATED, W1)),
    "updated_to_read_first": rd(days(UPDATED, READ_FIRST)),
    "updated_to_read_last": rd(days(UPDATED, READ_LAST)),
    "released_to_window_start": rd(days(RELEASED, W0)),
    "released_to_window_start_calendar_days": (W0.date() - RELEASED.date()).days,
    "released_to_read_first": rd(days(RELEASED, READ_FIRST)),
    "released_to_updated": rd(days(RELEASED, UPDATED)),
    "released_to_updated_calendar_days": (UPDATED.date() - RELEASED.date()).days,
    "released_to_newsletter": rd(days(RELEASED, NEWSLETTER)),
    "released_to_newsletter_calendar_days": (NEWSLETTER.date() - RELEASED.date()).days,
    "review_to_window_start": rd(days(W0, REVIEW)),
    "review_to_window_end": rd(days(REVIEW, W1)),
    "review_to_read_first": rd(days(REVIEW, READ_FIRST)),
}
out["intervals_minutes"] = {
    "newsletter_to_updated_minutes": rd(hours(NEWSLETTER, UPDATED) * 60.0, 2),
}
out["review_boundary"] = {
    "hours_from_window_start": rd(hours(W0, REVIEW), 1),
    "hours_to_window_end": rd(hours(REVIEW, W1), 1),
    "boundary_flag_le_12h": min(hours(W0, REVIEW), hours(REVIEW, W1)) <= 12,
}

# ---------------------------------------------------------------- 2. 12 trang Play (collector)
snap = rows_csv(os.path.join(PLAY, "play_page_snapshot_20261103.csv"))
pairs = [(r["hl"], r["gl"]) for r in snap]
all_ids = set()
for r in snap:
    all_ids.update(r["screenshot_ids"].split())
sha_groups = collections.defaultdict(list)
for r in snap:
    sha_groups[r["description_sha1"]].append(f'{r["hl"]}-{r["gl"]}')
out["pages_12"] = {
    "n_pages": len(snap),
    "pairs": ["-".join(p) for p in pairs],
    "distinct_updated_iso": sorted(set(r["updated_iso"] for r in snap)),
    "distinct_released_iso": sorted(set(r["released_iso"] for r in snap)),
    "distinct_version": sorted(set(r["version"] for r in snap)),
    "distinct_min_android_sdk": sorted(set(r["min_android_sdk"] for r in snap)),
    "distinct_real_installs": sorted(set(r["real_installs_embedded"] for r in snap)),
    "distinct_installs_min": sorted(set(r["installs_min"] for r in snap)),
    "rating_block_51_present_any": any(r["rating_block_51_present"] == "True" for r in snap),
    "promo_video_any": any(r["promo_video"] == "True" for r in snap),
    "iap_label_present_any": any(r["iap_label_present"] == "True" for r in snap),
    "price_micros_distinct": sorted(set(r["price_micros_or_free"] for r in snap)),
    "embedded_reviews_by_page": {"-".join((r["hl"], r["gl"])): int(r["embedded_reviews"]) for r in snap},
    "pages_with_embedded_review": sum(1 for r in snap if int(r["embedded_reviews"]) > 0),
    "n_screenshots_distinct": sorted(set(r["n_screenshots"] for r in snap)),
    "n_distinct_screenshot_ids_across_pages": len(all_ids),
    "n_distinct_icon_ids": len(set(r["icon_id"] for r in snap)),
    "n_distinct_feature_graphic_ids": len(set(r["feature_graphic_id"] for r in snap)),
    "developer_distinct": sorted(set(r["developer"] for r in snap)),
    "legal_name_distinct": sorted(set(r["developer_legal_name"] for r in snap)),
    "address_distinct": sorted(set(r["developer_address"] for r in snap)),
    "category_distinct": sorted(set(r["category"] for r in snap)),
    "contains_ads_distinct": sorted(set(r["contains_ads_label"] for r in snap)),
    "description_sha1_groups": {k: v for k, v in sha_groups.items()},
    "description_len_by_page": {"-".join((r["hl"], r["gl"])): int(r["description_len"]) for r in snap},
    "titles_by_page": {"-".join((r["hl"], r["gl"])): r["title"] for r in snap},
    "content_rating_by_page": {"-".join((r["hl"], r["gl"])): r["content_rating"] for r in snap},
}

# ---------------------------------------------------------------- 3. đánh giá: collector (27 cặp) và kiểm chứng (RPC 111 lệnh)
cov = rows_csv(os.path.join(PLAY, "play_reviews_coverage_20261103.csv"))
cov_pairs = collections.OrderedDict()
for r in cov:
    k = (r["lang"], r["country"])
    cov_pairs.setdefault(k, []).append((r["sort"], int(r["reviews_returned"])))
pairs_ge1 = [k for k, v in cov_pairs.items() if any(n >= 1 for _, n in v)]
pairs_0 = [k for k, v in cov_pairs.items() if all(n == 0 for _, n in v)]
rows_ge1 = [r for r in cov if int(r["reviews_returned"]) >= 1]
rows_0 = [r for r in cov if int(r["reviews_returned"]) == 0]
out["reviews_collector"] = {
    "n_rows_calls": len(cov),
    "n_unique_pairs": len(cov_pairs),
    "pairs_returning_ge1": ["-".join(p) for p in pairs_ge1],
    "n_pairs_returning_ge1": len(pairs_ge1),
    "pairs_returning_0": ["-".join(p) for p in pairs_0],
    "n_pairs_returning_0": len(pairs_0),
    "n_calls_returning_ge1": len(rows_ge1),
    "n_calls_returning_0": len(rows_0),
    "sorts_for_en_us": [r["sort"] for r in cov if r["lang"] == "en" and r["country"] == "us"],
    "errors": [r for r in cov if r["error"]],
    "verifier_claim_10_pairs_17_pairs_is": "KHÔNG khớp: đếm cặp duy nhất ra 8 và 19; đếm lượt gọi ra 10 và 19",
}
rv = rows_csv(os.path.join(PLAY, "play_reviews_20261103.csv"))
out["review_text"] = {
    "n_rows": len(rv),
    "stars": [int(r["stars"]) for r in rv],
    "date_utc": [r["date_utc"] for r in rv],
    "app_version": [r["app_version"] for r in rv],
    "thumbs_up": [int(r["thumbs_up"]) for r in rv],
    "text_len_chars": [len(r["text"]) for r in rv],
    "developer_reply_text_nonempty": any(r["developer_reply_text"] for r in rv),
    "date_matches_epoch": [r["date_utc"] == REVIEW.strftime("%Y-%m-%dT%H:%M:%SZ") for r in rv],
}
sw = rows_csv(os.path.join(VER, "v2_reviews_rpc_sweep.csv"))
hl_set = set(r["hl"] for r in sw)
by_tag = collections.OrderedDict()
for r in sw:
    by_tag.setdefault(r["tag"], []).append(int(r["returned"]))
ret1 = [r for r in sw if int(r["returned"]) >= 1]
ret0 = [r for r in sw if int(r["returned"]) == 0]
en_codes_ret1 = sorted(set(r["hl"] for r in ret1))
out["reviews_verifier_rpc"] = {
    "n_commands": len(sw),
    "n_distinct_hl_codes": len(hl_set),
    "n_commands_returning_1": len(ret1),
    "n_commands_returning_0": len(ret0),
    "n_commands_returning_other": len(sw) - len(ret1) - len(ret0),
    "by_tag": {k: {"n": len(v), "returned_ge1": sum(1 for x in v if x >= 1)} for k, v in by_tag.items()},
    "hl_codes_returning_1": en_codes_ret1,
    "newest_dates_when_returned": sorted(set(r["newest_date"] for r in ret1)),
    "star_filter_returns": {r["tag"]: int(r["returned"]) for r in sw if r["tag"].startswith("en_us_star")},
    "device_filter_returns": {r["tag"]: int(r["returned"]) for r in sw if r["tag"].startswith("en_us_device")},
    "cross_hl_gl_en_returns": {f'{r["hl"]}-{r["gl"]}': int(r["returned"]) for r in sw if r["tag"] == "cross_hl_gl" and r["hl"] == "en"},
    "errors": [r for r in sw if r["error"]],
}
uq = rows_csv(os.path.join(VER, "v2_reviews_rpc_unique.csv"))
out["reviews_verifier_rpc"]["unique_reviews"] = len(uq)

# ---------------------------------------------------------------- 4. 60 storefront
ca = rows_csv(os.path.join(VER, "v7_country_availability.csv"))
out["storefronts_60"] = {
    "n_rows": len(ca),
    "n_http_200": sum(1 for r in ca if r["http"] == "200"),
    "distinct_updated_iso": sorted(set(r["updated_iso"] for r in ca)),
    "distinct_version": sorted(set(r["version"] for r in ca)),
    "distinct_installs": sorted(set(r["installs"] for r in ca)),
    "distinct_title": sorted(set(r["title"] for r in ca)),
    "read_span_utc": [min(r["read_at_utc"] for r in ca), max(r["read_at_utc"] for r in ca)],
}

# ---------------------------------------------------------------- 5. chữ listing en-US: độ dài và quét từ khoá
txt = open(LISTING_EN, encoding="utf-8").read()
m_title = re.search(r"^TITLE:\s*(.*)$", txt, re.M)
m_short = re.search(r"^SHORT:\s*(.*)$", txt, re.M)
desc = txt.split("DESCRIPTION:\n", 1)[1].rstrip("\n")
title = m_title.group(1).strip()
short = m_short.group(1).strip()
low = (title + "\n" + short + "\n" + desc)
kw_patterns = collections.OrderedDict([
    ("digital", r"digital"),
    ("brush", r"brush\w*"),
    ("canvas", r"canvas"),
    ("premium", r"premium"),
    ("real (từ nguyên)", r"\breal\b"),
    ("AI (từ viết hoa)", r"\bAI\b"),
    ("never", r"\bnever\b"),
    ("daily", r"\bdaily\b"),
    ("every day", r"every ?day"),
    ("PDF", r"\bPDF\b"),
    ("import", r"import\w*"),
    ("paper", r"paper"),
    ("screen", r"screen\w*"),
    ("studio", r"studio"),
    ("iPad/iPhone/iOS/Apple", r"\b(iPad|iPhone|iOS|Apple)\b"),
    ("artist", r"artist\w*"),
    ("subscri", r"subscri\w*"),
    ("purchase", r"purchase\w*"),
    ("marker", r"marker\w*"),
    ("Ohuhu", r"Ohuhu"),
    ("native ads", r"native ads"),
    ("Premium/free pages", r"free pages?"),
    ("draw", r"\bdraw\w*"),
    ("color-in-app (color a page / tô)", r"color (a |your )?page"),
])
kw_counts = {k: len(re.findall(p, low, re.I if k != "AI (từ viết hoa)" and k != "PDF" else 0)) for k, p in kw_patterns.items()}
out["listing_en_us"] = {
    "title": title,
    "title_len": len(title),
    "short": short,
    "short_len": len(short),
    "description_len_chars": len(desc),
    "description_len_collector_csv": int([r for r in snap if (r["hl"], r["gl"]) == ("en", "us")][0]["description_len"]),
    "total_title_short_desc_len": len(title) + len(short) + len(desc),
    "opening_sentence": desc.split("\n", 1)[0],
    "keyword_counts_title_short_description": kw_counts,
    "sections": [ln for ln in desc.split("\n") if ln and len(ln) < 40 and not ln.startswith("•") and not ln.endswith(".")],
    "n_bullets": len([ln for ln in desc.split("\n") if ln.startswith("•")]),
}

# ---------------------------------------------------------------- 6. Data safety
ds = json.load(open(os.path.join(PLAY, "play_data_safety_en_us_20261103.json"), encoding="utf-8"))
shared_types = [t["type"] for c in ds["shared"] for t in c["types"]]
coll_types = [t["type"] for c in ds["collected"] for t in c["types"]]
comp = json.load(open(os.path.join(VER, "v3d_datasafety_compare.json"), encoding="utf-8"))
exp_text = open(os.path.join(VER, "v3d_datasafety_expanded_text.txt"), encoding="utf-8").read().split("\n")
optional_types = [re.sub(r"\s*·\s*Optional\s*$", "", ln) for ln in exp_text if ln.rstrip().endswith("· Optional")]
out["data_safety"] = {
    "shared_categories": len(ds["shared"]),
    "shared_types": shared_types,
    "collected_categories": len(ds["collected"]),
    "collected_categories_names": [c["category"] for c in ds["collected"]],
    "collected_types_n": len(coll_types),
    "collected_types": coll_types,
    "optional_flag_types_n": len(optional_types),
    "optional_flag_types": optional_types,
    "expanders_found_clicked": [comp["expanders_found"], comp["expanders_clicked"]],
    "shared_purposes_include_advertising": all("Advertising or marketing" in t["purposes"] for c in ds["shared"] for t in c["types"]),
    "security": [s["statement"] for s in ds["security"]],
}

# ---------------------------------------------------------------- 7. ảnh listing
im = rows_csv(os.path.join(VER, "v4_images_compare.csv"))
mf = rows_csv(os.path.join(PLAY, "play_images_manifest.csv"))
out["images"] = {
    "n_files_verifier": len(im),
    "n_same_sha1_as_collector": sum(1 for r in im if r["same_sha1_as_collector"] == "True"),
    "sizes": {r["name"]: f'{r["width"]}x{r["height"]}' for r in im},
    "n_with_last_modified_header": sum(1 for r in im if r["last_modified"]),
    "etag_values": sorted(set(r["etag"] for r in im)),
    "manifest_n": len(mf),
}

# ---------------------------------------------------------------- 8. tìm kiếm Play + nhà phát triển
sr = json.load(open(os.path.join(VER, "v7_play_search.json"), encoding="utf-8"))
dv = json.load(open(os.path.join(VER, "v7_developer_pages.json"), encoding="utf-8"))
out["search_and_developer"] = {
    "queries_n": len(sr["results"]),
    "rank1_queries": [q for q, v in sr["results"].items() if v["colora_rank"] == 1],
    "n_rank1": sum(1 for v in sr["results"].values() if v["colora_rank"] == 1),
    "not_in_top_queries": [q for q, v in sr["results"].items() if v["colora_rank"] is None],
    "result_counts": {q: v["n"] for q, v in sr["results"].items()},
    "developer_pages_http200_with_package": {k: v["packages"] for k, v in dv["pages"].items() if v["http"] == 200},
    "developer_pages_404": [k for k, v in dv["pages"].items() if v["http"] == 404],
}

# ---------------------------------------------------------------- 9. bản lưu
ap = json.load(open(os.path.join(VER, "v5_archive_probe.json"), encoding="utf-8"))
cdx = [c for c in ap["checks"] if c["name"].startswith("cdx_prefix")]
cc = [c for c in ap["checks"] if c["name"].startswith("cc:")]
out["archives_verifier"] = {
    "cdx_prefix_checks": len(cdx),
    "cdx_prefix_http200_empty": sum(1 for c in cdx if c["http"] == 200 and c["head"].strip() == "[]"),
    "cdx_prefix_http503": sum(1 for c in cdx if c["http"] == 503),
    "cdx_domain_getcolora_rows": [c["cdx_rows"] for c in ap["checks"] if c["name"].startswith("cdx_domain")],
    "common_crawl_indices": len(cc),
    "common_crawl_404": sum(1 for c in cc if c["http"] == 404),
    "common_crawl_504": sum(1 for c in cc if c["http"] == 504),
    "common_crawl_504_ids": [c["name"] for c in cc if c["http"] == 504],
    "wayback_availability_429": sum(1 for c in ap["checks"] if c["name"] == "wayback_misc" and c["http"] == 429),
    "wayback_timemap_empty": sum(1 for c in ap["checks"] if c["name"] == "wayback_misc" and c["http"] == 200 and c["head"].strip() == "[]"),
}

# ---------------------------------------------------------------- 10. iOS: lịch phát hành (đối chiếu chéo nền tảng; nguồn: trang App Store, đọc 03/11)
ios = rows_csv(IOS_VER)
ios_dt = [(r["version"], ts(r["release_date"])) for r in ios]
ios_dt.sort(key=lambda x: x[1])
last_ios = ios_dt[-1]
after_android = [(v, d) for v, d in ios_dt if d > UPDATED]
in_window = [(v, d) for v, d in ios_dt if W0 <= d <= W1]
after_window = [(v, d) for v, d in ios_dt if d > W1]
gaps = [days(a[1], b[1]) for a, b in zip(after_android, after_android[1:])]
out["ios_release_cadence"] = {
    "n_versions_total": len(ios),
    "sources_distinct": sorted(set(r["source"].split(" ")[0] for r in ios)),
    "last_release": [last_ios[0], last_ios[1].isoformat()],
    "releases_after_android_update_to_last_ios": len(after_android),
    "versions_after_android_update": [v for v, _ in after_android],
    "first_after_android": [after_android[0][0], after_android[0][1].isoformat()],
    "span_days_android_update_to_last_ios": rd(days(UPDATED, last_ios[1])),
    "mean_gap_days_between_those_releases": rd(sum(gaps) / len(gaps)) if gaps else None,
    "median_gap_days_between_those_releases": rd(statistics.median(gaps)) if gaps else None,
    "max_gap_days_between_those_releases": rd(max(gaps)) if gaps else None,
    "max_gap_between_versions": ([after_android[gaps.index(max(gaps))][0], after_android[gaps.index(max(gaps)) + 1][0]] if gaps else None),
    "max_gap_dates": ([after_android[gaps.index(max(gaps))][1].isoformat(), after_android[gaps.index(max(gaps)) + 1][1].isoformat()] if gaps else None),
    "releases_in_window": [v for v, _ in in_window],
    "n_releases_in_window": len(in_window),
    "n_releases_after_window_to_read": len(after_window),
    "last_ios_to_window_start_days": rd(days(last_ios[1], W0)),
    "last_ios_to_window_end_days": rd(days(last_ios[1], W1)),
    "last_ios_to_read_first_days": rd(days(last_ios[1], READ_FIRST)),
    "ios_versions_since_2026_08_31": len([1 for v, d in ios_dt if d >= ts("2026-08-31T00:00:00Z")]),
    "android_releases_after_update": 0,
}

# ---------------------------------------------------------------- 11. mốc 17/10 và bạn cùng danh sách (tuổi 'Updated on' tại 17/10)
base = rows_csv(BASE_STORE)
brow = [r for r in base if r["track_id"] == "6755427681"][0]
months = {"Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4, "May": 5, "Jun": 6, "Jul": 7, "Aug": 8, "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12}


def parse_play_date(s):
    m = re.match(r"([A-Za-z]{3}) (\d{1,2}), (\d{4})", s)
    return dt.datetime(int(m.group(3)), months[m.group(1)], int(m.group(2)), tzinfo=UTC)


BASE_DAY = ts("2026-10-17")
peers = []
for r in base:
    if r["status"] == "ok" and r["updated_on"]:
        d = parse_play_date(r["updated_on"])
        peers.append((r["group"], r["app"], r["installs_bracket"], r["updated_on"], (BASE_DAY - d).days))
peer_ages = sorted(p[4] for p in peers)
g1_ages = sorted(p[4] for p in peers if p[0].startswith("G1"))
colora_age_17 = (BASE_DAY - parse_play_date(brow["updated_on"])).days
out["baseline_17_10"] = {
    "colora_row": {k: brow[k] for k in ("app", "play_package", "status", "title_on_play", "developer_on_play", "installs_bracket",
                                           "rating", "rating_count_global", "updated_on", "contains_ads", "offers_iap",
                                           "play_category", "content_rating", "tier")},
    "colora_days_since_update_at_17_10": colora_age_17,
    "peers_n": len(peers),
    "peers_days_since_update_at_17_10_sorted": peer_ages,
    "peers_median_days": statistics.median(peer_ages),
    "peers_n_with_age_lt_colora": sum(1 for a in peer_ages if a < colora_age_17),
    "peers_n_with_age_gt_colora": sum(1 for a in peer_ages if a > colora_age_17),
    "g1_peers_n": len(g1_ages),
    "g1_peers_days_sorted": g1_ages,
    "g1_peers_median_days": statistics.median(g1_ages),
    "installs_brackets_seen_in_baseline": sorted(set(r["installs_bracket"] for r in base if r["installs_bracket"])),
    "peers_detail": [{"group": p[0][:2], "app": p[1], "installs": p[2], "updated_on": p[3], "age_days": p[4]} for p in peers],
}

# ---------------------------------------------------------------- 12. so 17/10 ↔ 03/11 (10 trường)
now = [r for r in snap if (r["hl"], r["gl"]) == ("en", "us")][0]
cmp_rows = [
    ("Tên trên Play", brow["title_on_play"], now["title"]),
    ("Nhà phát hành", brow["developer_on_play"], now["developer"]),
    ("Nhóm lượt tải", brow["installs_bracket"], now["installs_short"]),
    ("Điểm đánh giá", brow["rating"], "" if now["rating_block_51_present"] == "False" else "có"),
    ("Số đánh giá", brow["rating_count_global"], "" if now["rating_block_51_present"] == "False" else "có"),
    ("Updated on", brow["updated_on"], now["updated_text"]),
    ("Chứa quảng cáo", brow["contains_ads"], "Y" if now["contains_ads_label"] else "N"),
    ("IAP", brow["offers_iap"], "Y" if now["iap_label_present"] == "True" else "N"),
    ("Danh mục", brow["play_category"], now["category"]),
    ("Độ tuổi (US)", brow["content_rating"], now["content_rating"]),
]
out["compare_17_10_vs_03_11"] = {
    "rows": [{"field": a, "baseline_17_10": b, "now_03_11": c, "same": b == c} for a, b, c in cmp_rows],
    "n_fields": len(cmp_rows),
    "n_same": sum(1 for a, b, c in cmp_rows if b == c),
}

# ---------------------------------------------------------------- 13. tổng số mục của collector / verifier
col = json.load(open(os.path.join(ROOT, "synthesis", "_inputs", "collect_play.json"), encoding="utf-8"))
vf = json.load(open(os.path.join(ROOT, "synthesis", "_inputs", "verify_play.json"), encoding="utf-8"))
out["input_counts"] = {
    "collector_items": len(col["items"]),
    "collector_items_in_window": sum(1 for i in col["items"] if i["in_window"]),
    "collector_absences": len(col["absences"]),
    "collector_blocked": len(col["blocked"]),
    "verifier_verdicts": collections.Counter(v["verdict"] for v in vf["verdicts"]),
    "verifier_missed_items": len(vf["missed_items"]),
    "verifier_missed_items_in_window": sum(1 for i in vf["missed_items"] if i["in_window"]),
    "verifier_absences_checked": len(vf["absences_checked"]),
    "verifier_absences_holds_true": sum(1 for a in vf["absences_checked"] if a["holds"]),
    "verifier_blocked_retried": len(vf["blocked_retried"]),
}
out["input_counts"]["verifier_verdicts"] = dict(out["input_counts"]["verifier_verdicts"])

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1, default=str)
print("OK ->", OUT)
