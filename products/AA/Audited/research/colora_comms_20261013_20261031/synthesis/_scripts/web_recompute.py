# -*- coding: utf-8 -*-
"""Kênh web + bản tin sở hữu: tính lại MỌI số phái sinh từ dữ liệu thô trên đĩa (không gọi mạng).

Chạy:  python -I -X utf8 web_recompute.py   (PYTHONIOENCODING=utf-8, PROJECT_CODE=AA)
Đầu vào (chỉ đọc): web/ (kết quả thu thập), web/verify/ (kiểm chứng 03-04/11), scratchpad media/web (văn bản trang).
Đầu ra: web_recompute_output.json cạnh script. Không in/ghi token, không đọc thư mục sản phẩm khác.
"""
import csv
import json
import os
import re
import statistics
from datetime import datetime, timedelta, timezone
from pathlib import Path

os.environ.setdefault("PROJECT_CODE", "AA")

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]            # .../colora_comms_20261013_20261031
AA = BASE.parents[2]              # products/AA
REPO = AA.parents[1]              # gốc repo
WEB = BASE / "web"
VER = WEB / "verify"
SCR = AA / "scratchpad" / "colora-comms-20261103" / "media" / "web"
VERSION_CSV = REPO / "Raw Data" / "Market Metrics" / "art" / "2026" / "VersionHistory" / "ios_versionHistory_6755427681_us_2026-11-03.csv"
UTC = timezone.utc


def jload(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def iso(s):
    s = s.replace("Z", "+00:00")
    d = datetime.fromisoformat(s)
    return d if d.tzinfo else d.replace(tzinfo=UTC)


def days(a, b):
    return (b - a).total_seconds() / 86400.0


def hms(td):
    s = int(td.total_seconds())
    return "%d giờ %d phút %d giây" % (s // 3600, (s % 3600) // 60, s % 60)


W0 = datetime(2026, 10, 13, 0, 0, 0, tzinfo=UTC)
W1 = datetime(2026, 10, 31, 23, 59, 59, tzinfo=UTC)
out = {"window": {"start": W0.isoformat(), "end": W1.isoformat(), "length_days": round(days(W0, W1 + timedelta(seconds=1)), 3)}}

# ---------------------------------------------------------------- 1. mục thu thập + kiểm chứng
col = jload(WEB / "result.json")
ver = jload(VER / "verifier_result_20261104.json")
items = col["items"]
out["collector_items"] = {
    "total": len(items),
    "in_window": sum(1 for i in items if i["in_window"]),
    "in_window_ids": [i["id"] for i in items if i["in_window"]],
    "tier_counts": {t: sum(1 for i in items if i["tier"] == t) for t in sorted({i["tier"] for i in items})},
    "boundary_flag_ids": [i["id"] for i in items if i.get("boundary_flag")],
}
vc = {}
for v in ver["verdicts"]:
    vc[v["verdict"]] = vc.get(v["verdict"], 0) + 1
out["verifier"] = {
    "verdict_counts": vc,
    "corrected_ids": [v["id"] for v in ver["verdicts"] if v["verdict"] == "corrected"],
    "missed_items": len(ver["missed_items"]),
    "missed_in_window": sum(1 for m in ver["missed_items"] if m["in_window"]),
    "absences_checked": len(ver["absences_checked"]),
    "absences_hold_true": sum(1 for a in ver["absences_checked"] if a["holds"]),
    "blocked_retried": len(ver["blocked_retried"]),
    "collector_absences": len(col["absences"]),
    "collector_blocked": len(col["blocked"]),
}

# ---------------------------------------------------------------- 2. bốn reel trong cửa sổ: tuổi, khoảng cách biên, lượt xem hai cách đếm
meta03 = jload(WEB / "fb_reel_meta.json")
read03 = iso(meta03["read_utc"])
v41 = jload(VER / "v41_fb_recheck_20261104.json")
read04 = iso(v41["reels"]["didi_20261014"]["read_utc"])
colora_info = jload(SCR / "fb" / "fb_reel_20261021.info.json")
reels = {
    "web-01": ("didi_20261014", meta03["reels"]["didi_20261014"]),
    "web-03": ("didi_20261021", meta03["reels"]["didi_20261021"]),
    "web-04": ("didi_20261031", meta03["reels"]["didi_20261031"]),
}
ts02 = datetime.fromtimestamp(colora_info["timestamp"], UTC)
rows = {}
for rid, (k, m) in reels.items():
    ts = iso(m["ts_utc"])
    rows[rid] = {"ts_utc": ts.strftime("%Y-%m-%dT%H:%M:%SZ"), "duration_s": round(m["duration"], 1), "views_ytdlp_0311": m["view_count"],
                 "views_ytdlp_0411": v41["reels"][k]["view_count"], "age_days_0311": round(days(ts, read03), 2),
                 "age_days_0411": round(days(ts, read04), 2), "in_window": W0 <= ts <= W1}
rows["web-02"] = {"ts_utc": ts02.strftime("%Y-%m-%dT%H:%M:%SZ"), "duration_s": round(colora_info["duration"], 1),
                  "views_ytdlp_0311": colora_info["view_count"], "views_ytdlp_0411": v41["reels"]["colora_20261021"]["view_count"],
                  "age_days_0311": round(days(ts02, read03), 2), "age_days_0411": round(days(ts02, read04), 2), "in_window": W0 <= ts02 <= W1}
ts04 = iso(meta03["reels"]["didi_20261031"]["ts_utc"])
out["reels_in_window"] = dict(sorted(rows.items()))
out["reel_read_times"] = {"collector_ytdlp": read03.strftime("%Y-%m-%dT%H:%M:%SZ"), "verifier_ytdlp": read04.strftime("%Y-%m-%dT%H:%M:%SZ")}
out["web04_distance_to_window_end"] = hms(W1 - ts04)
out["web04_distance_to_window_end_hours"] = round((W1 - ts04).total_seconds() / 3600, 2)

# thẻ Videos của Page (đọc 04/11 02:2xZ) và 03/11 10:23Z (Didi)
def parse_videos(path):
    lines = [l.strip() for l in open(path, encoding="utf-8").read().splitlines()]
    res = []
    for i, l in enumerate(lines):
        m = re.fullmatch(r"([\d.,]+K?) views", l)
        if m:
            cap = ""
            for j in range(i - 1, max(i - 8, 0), -1):
                if len(lines[j]) > 25:
                    cap = lines[j]
                    break
            n = m.group(1)
            if n.endswith("K"):
                n = int(round(float(n[:-1].replace(",", "")) * 1000))
            else:
                n = int(n.replace(",", "").replace(".", ""))
            res.append((cap, n))
    return res


vc04 = parse_videos(SCR / "verify" / "pw_d04" / "colora_videos.txt")
vd04 = parse_videos(SCR / "verify" / "pw_d04" / "didi_videos.txt")
vd03 = parse_videos(SCR / "verify" / "pw" / "fb_didi_videos.txt")


def pick(lst, prefix):
    for cap, n in lst:
        if cap.startswith(prefix):
            return n
    return None


card = {
    "web-01": {"0311": pick(vd03, "Christmas came"), "0411": pick(vd04, "Christmas came")},
    "web-02": {"0411": pick(vc04, "POV: you finally found")},
    "web-03": {"0311": pick(vd03, "Spooky season is almost over"), "0411": pick(vd04, "Spooky season is almost over")},
    "web-04": {"0311": pick(vd03, "One last spooky night"), "0411": pick(vd04, "One last spooky night")},
    "web-08": {"0411": pick(vc04, "My little escape")},
    "web-09": {"0411": pick(vc04, "My new evening routine")},
}
out["videos_card_views"] = card
ratios = {}
for rid in ("web-01", "web-02", "web-03", "web-04"):
    ratios[rid] = round(card[rid]["0411"] / rows[rid]["views_ytdlp_0411"], 2)
out["card_over_ytdlp_ratio_0411"] = ratios
out["card_over_ytdlp_ratio_range"] = [min(ratios.values()), max(ratios.values())]

# phản ứng trên Page Plugin của Colora (04/11 02:28Z): [thời lượng, reaction, bình luận, chia sẻ] theo reel
pl = (SCR / "verify" / "pw_d04" / "plugin_colora_id.txt").read_text(encoding="utf-8").splitlines()
pl = [l.strip() for l in pl]
plug = {}
for i, l in enumerate(pl):
    if l in ("Oct 21", "Sep 29", "Sep 24", "Sep 14"):
        # sau ngày: chú thích, thời lượng (m:ss), r, c, s  — hoặc ba số 0 khi là đổi ảnh đại diện
        nums = []
        for j in range(i + 1, min(i + 8, len(pl))):
            if re.fullmatch(r"\d+", pl[j]):
                nums.append(int(pl[j]))
            elif re.fullmatch(r"\d:\d\d", pl[j]):
                continue
            if len(nums) == 3:
                break
        plug.setdefault(l, []).append(nums)
out["colora_page_plugin_0411"] = plug
tot_r = sum(v[0][0] for k, v in plug.items() if k in ("Oct 21", "Sep 29", "Sep 24"))
tot_c = sum(v[0][1] for k, v in plug.items() if k in ("Oct 21", "Sep 29", "Sep 24"))
out["colora_page_visible_engagement_3reels"] = {"reactions": tot_r, "comments": tot_c, "total": tot_r + tot_c}

# ---------------------------------------------------------------- 3. Page Facebook Colora / Didi: số người theo dõi và 'talking about this'
fp = jload(WEB / "facebook_probe.json")
v32 = jload(VER / "v32_fb_meta_pw.json")
v41pw = v41["pw"]
t_0311_0900 = iso(fp["collected_utc"])
t_0311_1105 = iso(v32["read_utc"])
t_0411_0222 = iso(v41pw["colora_main"]["read_utc"])
tt_a = int(re.search(r"(\d+) talking", v32["pages"]["colora"]["talking_about"][0]).group(1))
tt_b = int(re.search(r"(\d+) talking", v41pw["colora_main"]["talking_about"][0]).group(1))
tt_a_probe = int(re.search(r"(\d+) talking about this", fp["http"]["colora_id|fbx"]["og"]["description"]).group(1))
fol_c = int(re.search(r"(\d+) followers", v41pw["colora_main"]["followers_text"][0]).group(1))
d_tt_a = int(re.search(r"(\d+) talking", v32["pages"]["didi"]["talking_about"][0]).group(1))
d_tt_b = int(re.search(r"(\d+) talking", v41pw["didi_main"]["talking_about"][0]).group(1))
d_fol_a = int(v32["pages"]["didi"]["followers_text"][0].split()[0].replace(",", ""))
d_fol_b = int(v41pw["didi_main"]["followers_text"][0].split()[0].replace(",", ""))
hours_gap = (t_0411_0222 - t_0311_1105).total_seconds() / 3600
out["fb_colora_page"] = {
    "followers": fol_c,
    "talking_about_0311_0900Z_probe": tt_a_probe, "talking_about_0311_1105Z": tt_a, "talking_about_0411_0222Z": tt_b,
    "delta": tt_b - tt_a, "delta_pct": round((tt_b - tt_a) / tt_a * 100, 1), "hours_between_reads": round(hours_gap, 2),
    "per_follower_0311": round(tt_a / fol_c, 1), "per_follower_0411": round(tt_b / fol_c, 1),
    "gap_vs_visible_engagement_x": round(tt_a / out["colora_page_visible_engagement_3reels"]["total"], 0),
    "times": {"probe": t_0311_0900.strftime("%Y-%m-%dT%H:%M:%SZ"), "pw": t_0311_1105.strftime("%Y-%m-%dT%H:%M:%SZ"), "pw04": t_0411_0222.strftime("%Y-%m-%dT%H:%M:%SZ")},
}
out["fb_didi_page"] = {"followers_0311": d_fol_a, "followers_0411": d_fol_b, "delta_followers": d_fol_b - d_fol_a,
                       "delta_followers_pct": round((d_fol_b - d_fol_a) / d_fol_a * 100, 3),
                       "talking_about_0311": d_tt_a, "talking_about_0411": d_tt_b,
                       "followers_ratio_didi_over_colora": round(d_fol_b / fol_c, 0)}

# khoảng cách giữa các reel của Page Colora (dấu thời gian yt-dlp) và tới biên
c24 = iso(meta03["reels"]["colora_20260924"]["ts_utc"])
c29 = iso(meta03["reels"]["colora_20260929"]["ts_utc"])
out["fb_colora_reel_gaps_days"] = {"24/09->29/09": round(days(c24, c29), 2), "29/09->21/10": round(days(c29, ts02), 2),
                                   "21/10->04/11 read": round(days(ts02, read04), 2), "21/10->03/11 read": round(days(ts02, read03), 2)}
out["fb_colora_reel_span_days"] = round(days(c24, ts02), 2)   # 24/09 -> 21/10 (3 reel của Page Colora)
d0908 = iso("2026-09-08T17:53:00Z")
out["didi_last_colora_mention_fb"] = {"ts": "2026-09-08T17:53Z", "days_before_window_start": round(days(d0908, W0), 2),
                                      "days_before_0311": round(days(d0908, read03), 2)}

# ---------------------------------------------------------------- 4. Bản tin beehiiv: nhịp phát hành
v09 = jload(VER / "v09_beehiiv_archive_json.json")
pub = []
n_override = 0
for r in v09["rows"]:
    o = (r.get("extra_publish_dates") or {}).get("override_scheduled_at")
    if o:
        n_override += 1
    pub.append((iso(o) if o else iso(r["created_at"]), r["slug"], r["status"], r["audience"]))
pub.sort()
dates = [p[0] for p in pub]
gaps = [days(dates[i], dates[i + 1]) for i in range(len(dates) - 1)]
last = dates[-1]
v40 = jload(VER / "v40_recheck_20261104.json")
read_nl04 = iso(v40["read_utc"])
g2026 = [days(dates[i], dates[i + 1]) for i in range(len(dates) - 1) if dates[i + 1].year == 2026]


def empty_share(start, end, length=19.0):
    n = 0
    z = 0
    t = start
    while t + timedelta(days=length) <= end + timedelta(days=0):
        k = sum(1 for d in dates if t <= d < t + timedelta(days=length))
        n += 1
        z += (k == 0)
        t += timedelta(days=1)
    return z, n


z_all, n_all = empty_share(datetime(2025, 1, 1, tzinfo=UTC), W0)           # cửa sổ 19 ngày trượt kết thúc trước 13/10/2026
z_26, n_26 = empty_share(datetime(2026, 1, 1, tzinfo=UTC), W0)
silent_to_0411 = days(last, read_nl04)
out["newsletter"] = {
    "n_issues": len(pub), "n_with_override_publish_date": n_override, "first_issue": dates[0].strftime("%Y-%m-%dT%H:%M:%SZ"),
    "last_issue_publish": last.strftime("%Y-%m-%dT%H:%M:%SZ"),
    "in_window_issues": sum(1 for d in dates if W0 <= d <= W1), "after_last_issue_to_window_start_days": round(days(last, W0), 2),
    "after_last_issue_to_window_end_days": round(days(last, W1), 2),
    "silent_days_to_0411_0220Z": round(silent_to_0411, 1),
    "median_gap_days_all": round(statistics.median(gaps), 1), "median_gap_days_2026": round(statistics.median(g2026), 1),
    "max_gap_days_all": round(max(gaps), 1), "n_gaps": len(gaps), "n_gaps_ge_silent_run": sum(1 for g in gaps if g >= silent_to_0411),
    "n_gaps_ge_19d": sum(1 for g in gaps if g >= 19.0),
    "gaps_2026_ge_30d": [(dates[i].strftime("%d/%m"), dates[i + 1].strftime("%d/%m"), round(days(dates[i], dates[i + 1]), 1))
                         for i in range(len(dates) - 1) if dates[i + 1].year == 2026 and days(dates[i], dates[i + 1]) >= 30],
    "empty_19d_windows_since_2025": [z_all, n_all, round(z_all / n_all * 100, 1)],
    "empty_19d_windows_2026": [z_26, n_26, round(z_26 / n_26 * 100, 1)],
    "issues_per_month_2026": {("%02d" % m): sum(1 for d in dates if d.year == 2026 and d.month == m) for m in range(1, 11)},
    "all_published_free": all(p[2] == "published" and p[3] == "free" for p in pub),
}
men = list(csv.DictReader(open(WEB / "beehiiv_mentions.csv", encoding="utf-8-sig", newline="")))
mm = [(r["created_utc"][:10], int(r["colora_mentions"])) for r in men]
out["newsletter_colora_mentions"] = {
    "issues_counted": len(men), "issues_with_colora": sum(1 for _, c in mm if c > 0), "share_pct": round(sum(1 for _, c in mm if c > 0) / len(men) * 100, 1),
    "since_0109_issues": sum(1 for d, _ in mm if d >= "2026-09-01"), "since_0109_with_colora": sum(1 for d, c in mm if d >= "2026-09-01" and c > 0),
    "total_mentions": sum(c for _, c in mm), "dates_with_colora": [d for d, c in mm if c > 0],
    "baseline_6_of_54_pct": round(6 / 54 * 100, 1),
}
rec04 = v40["beehiiv_archive"]
out["newsletter_reread_0411"] = {"n": rec04["n"], "after_2026_10_01": len(rec04["after_2026_10_01"]), "in_window": len(rec04["in_window"]),
                                 "sitemap_posts": v40["beehiiv_sitemap"]["n_posts"], "read_utc": v40["read_utc"]}

# ---------------------------------------------------------------- 5. getcolora.com: hash 03/11 so với 04/11, đường dẫn, web app
gc = v40["getcolora"]
same = [k for k, v in gc.items() if v.get("same_as_0311") is True]
out["getcolora_hash"] = {"comparisons": len(gc), "distinct_urls": len([k for k in gc if "(iphone)" not in k]),
                         "iphone_variant_included": any("(iphone)" in k for k in gc), "same_as_0311": len(same),
                         "diff": [k for k, v in gc.items() if v.get("same_as_0311") is not True], "read_utc": v40["read_utc"]}
site = jload(WEB / "site_summary.json")
p2 = jload(WEB / "probe_paths2.json")
st1 = [v["status"] for v in site["paths"].values()]
st2 = [v["status"] for v in p2.values()]
norm = lambda s: s.strip("/")
union = {norm(k) for k in site["paths"]} | {norm(k) for k in p2}
out["getcolora_paths"] = {"attempts": len(st1) + len(st2), "distinct_paths": len(union), "status_200": st1.count(200) + st2.count(200),
                          "status_404": st1.count(404) + st2.count(404), "other": len(st1) + len(st2) - st1.count(200) - st2.count(200) - st1.count(404) - st2.count(404)}
b30 = jload(VER / "v30_webapp_bundle_dates.json")
out["webapp_bundle"] = {"chunks": len(b30["chunks"]), "js": sum(1 for k in b30["chunks"] if k.endswith(".js")),
                        "release_id_files": {k: len(v) for k, v in b30["date_strings"].items()},
                        "release_id_date": list(b30["date_strings"])[0], "read_utc": b30["read_utc"]}
rel = iso(list(b30["date_strings"])[0])
out["webapp_bundle"]["days_before_window_start"] = round(days(rel, W0), 1)
prof = v40["profiles"]
out["share_pages_0411"] = {k: {"posts_followers": v["posts_followers"]} for k, v in prof.items()}
p13 = jload(VER / "v13_profiles.json")["profiles"]
out["share_pages_0311"] = {k: {"posts_followers": v["posts_followers"]} for k, v in p13.items()}
fol_d03 = int([x for x in p13["didiplums"]["posts_followers"] if x[1] == "followers"][0][0])
fol_d04 = int([x for x in prof["didiplums"]["posts_followers"] if x[1] == "followers"][0][0])
out["share_pages_didi_followers_delta"] = {"0311": fol_d03, "0411": fol_d04, "pct": round((fol_d04 - fol_d03) / fol_d03 * 100, 2)}
# tham số v của og:image (giây Unix) -> thời điểm
def v_to_ts(url):
    m = re.search(r"v=(\d+)", url)
    return datetime.fromtimestamp(int(m.group(1)), UTC).strftime("%Y-%m-%dT%H:%M:%SZ") if m else None
out["share_pages_og_v"] = {"colora": v_to_ts(p13["colora"]["og:image"]), "didiplums_0311": v_to_ts(p13["didiplums"]["og:image"]),
                           "didiplums_0411": v_to_ts(prof["didiplums"]["og:image"])}

# ---------------------------------------------------------------- 6. Nhật ký chứng chỉ (kỹ thuật, KHÔNG phải nội dung): lượt cấp trong cửa sổ
v42 = jload(VER / "v42_http_independent_20261104.json")
cs = v42["certs"]["certspotter"]["rows"]
cs_in = [r for r in cs if W0 <= iso(r["not_before"]) <= W1]
out["cert_log"] = {"certspotter_rows": len(cs), "crtsh_rows": v42["certs"]["crtsh"]["n"],
                   "in_window": [(r["names"], r["not_before"]) for r in cs_in],
                   "n_in_window": len(cs_in),
                   "same_names_prev_issue": [r["not_before"] for r in cs if r["names"] == cs_in[0]["names"] and iso(r["not_before"]) < W0] if cs_in else [],
                   "beta_first_seen_crtsh": min(r["not_before"] for r in v42["certs"]["crtsh"]["rows"] if "beta.getcolora.com" in r["names"]),
                   "admin_first_seen_crtsh": min(r["not_before"] for r in v42["certs"]["crtsh"]["rows"] if r["names"] == "admin.getcolora.com")}
if cs_in:
    prev = max(iso(x) for x in out["cert_log"]["same_names_prev_issue"])
    out["cert_log"]["days_since_prev_same_names"] = round(days(prev, iso(cs_in[0]["not_before"])), 1)
wb = v42["wayback"]
out["wayback_0411"] = {"cdx_prefix_rows": 3, "avail_20261020": wb["avail_20261020"]["head"][:90], "cdx_domain_status": wb["cdx_domain"]["status"]}
v46 = jload(VER / "v46_wayback_retry_20261104.json")
out["wayback_0411"]["cdx_prefix_all_rows"] = len(v46["cdx_prefix_all"]["rows"])
out["wayback_0411"]["cdx_prefix_all_dates"] = sorted({r[0][:8] for r in v46["cdx_prefix_all"]["rows"]})
out["wayback_0411"]["cdx_host_beta_rows"] = v46["cdx_host_beta"]["n"]

# ---------------------------------------------------------------- 7. Linktree
lt = v40["linktree"]
upd = datetime.fromtimestamp(lt["updatedAt"] / 1000, UTC)
col_links = [l for l in lt["links"] if "id6755427681" in l["url"]]
out["linktree"] = {"updatedAt": upd.strftime("%Y-%m-%dT%H:%M:%SZ"), "n_links": lt["n_links"], "days_before_window_start": round(days(upd, W0), 2),
                   "days_before_0411": round(days(upd, read_nl04), 1), "colora_link_position": [l["pos"] for l in col_links],
                   "colora_link_id": [l["id"] for l in col_links], "colora_link_has_utm": any("utm_" in l["url"] for l in col_links),
                   "missing_positions": sorted(set(range(0, max(l["pos"] for l in lt["links"]) + 1)) - {l["pos"] for l in lt["links"]})}

# ---------------------------------------------------------------- 8. didiplums.com
dd = list(csv.DictReader(open(WEB / "didiplums_page_dates.csv", encoding="utf-8-sig", newline="")))
withd = [r for r in dd if r["datePublished"] or r["dateModified"]]
crawl = jload(WEB / "didiplums_crawl.json")
st = [v.get("status") for v in crawl.values() if isinstance(v, dict)]
out["didiplums_com"] = {"crawl_urls": len(crawl), "status_200": st.count(200), "status_404": st.count(404), "saved_pages": len(dd),
                        "pages_with_dates": len(withd), "pages_with_dates_pct": round(len(withd) / len(dd) * 100, 1),
                        "dates": sorted({(r["datePublished"] or "")[:10] for r in withd})}

# sơ đồ trang (sitemap) của didiplums.com / colors. / newsletter.: lastmod tự khai
import collections
def sm_stats(path):
    t = Path(path).read_text(encoding="utf-8", errors="replace")
    rows = re.findall(r"<url>\s*<loc>([^<]+)</loc>\s*(?:<lastmod>([^<]+)</lastmod>)?", t)
    lm = [m for _, m in rows if m]
    return {"urls": len(rows), "with_lastmod": len(lm), "dates": dict(sorted(collections.Counter(m[:10] for m in lm).items())),
            "max_lastmod": max(lm) if lm else None, "in_window": sum(1 for m in lm if W0 <= iso(m if "T" in m else m + "T00:00:00Z") <= W1)}
out["sitemaps_lastmod"] = {"www.didiplums.com": sm_stats(SCR / "site" / "www.didiplums.com_sitemap.xml__chrome__dsm__200.xml"),
                           "colors.didiplums.com": sm_stats(SCR / "site" / "colors.didiplums.com_sitemap.xml__chrome__dsm__200.xml"),
                           "newsletter.didiplums.com": sm_stats(SCR / "site" / "newsletter.didiplums.com_sitemap.xml__chrome__dsm__200.xml")}

# ---------------------------------------------------------------- 9. Custom Product Page vs trang mặc định
cpp_n = len(list((SCR / "cpp").glob("cpp_nl_20261001_phone_0*.jpg")))
def_n = len(list((SCR / "cpp").glob("default_phone_*.jpg")))
cc = jload(WEB / "cpp_compare.json")
out["cpp"] = {"screens_cpp": cpp_n, "screens_default": def_n, "image_ids_shared": cc["diff"]["shared"], "only_default": len(cc["diff"]["only_default"]),
              "only_cpp": len(cc["diff"]["only_cpp"])}

# ---------------------------------------------------------------- 10. nhật ký yêu cầu
def nrows(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return sum(1 for _ in csv.reader(f)) - 1


out["fetch_logs"] = {"collector": nrows(WEB / "fetch_log.csv"), "verifier_0311": nrows(VER / "fetch_log.csv"), "verifier_0411": nrows(VER / "fetch_log_20261104.csv")}
out["fetch_logs"]["total"] = sum(out["fetch_logs"].values())

# ---------------------------------------------------------------- 11. ghi chú iOS (không có nhắc web app)
vh = list(csv.DictReader(open(VERSION_CSV, encoding="utf-8-sig", newline="")))
out["ios_version_notes_web_mentions"] = {"versions": len(vh), "web_mentions": sum(1 for r in vh if re.search(r"\bweb\b|browser|desktop|getcolora\.com", " ".join(r.values()), re.I))}

# ---------------------------------------------------------------- 12. số liệu thời gian khác dùng trong mục
out["time_gaps"] = {
    "newsletter_0110_to_window_start_days": out["newsletter"]["after_last_issue_to_window_start_days"],
    "linktree_to_window_start_days": out["linktree"]["days_before_window_start"],
    "privacy_terms_label_0924_to_window_start_days": round(days(iso("2026-09-24T00:00:00Z"), W0), 1),
    "cookies_dmca_label_0825_to_window_start_days": round(days(iso("2026-08-25T00:00:00Z"), W0), 1),
}

with open(HERE / "web_recompute_output.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
