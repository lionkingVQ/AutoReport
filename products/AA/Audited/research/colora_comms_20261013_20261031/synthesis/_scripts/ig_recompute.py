# -*- coding: utf-8 -*-
"""Tính lại mọi số phái sinh của kênh Instagram (Colora, cửa sổ 13–31/10/2026 UTC, ngày đọc 03/11/2026).

Chạy:  PYTHONIOENCODING=utf-8 python -I -X utf8 ig_recompute.py
Chỉ ĐỌC dữ liệu thô đã có trên đĩa trong products/AA (không gọi mạng, không đọc thư mục sản phẩm khác).
Ghi kết quả vào ig_recompute_output.json cạnh script này. Không in/ghi URL ký (media_url) hay token.
"""
import csv
import json
import re
import statistics as st
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]          # c:/QH
AA = ROOT / "products" / "AA"
RES = AA / "Audited" / "research" / "colora_comms_20261013_20261031"
IGD = RES / "ig"
VER = IGD / "verify"
RAW = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ig" / "_raw"
GV = AA / "Raw Data" / "Social Data" / "Graph Voice"
BASE_CSV = AA / "Audited" / "research" / "gtm_us_coloring_20261017" / "social" / "social_presence_by_app.csv"
OUT = Path(__file__).resolve().parent / "ig_recompute_output.json"

UTC = timezone.utc
W0 = datetime(2026, 10, 13, 0, 0, 0, tzinfo=UTC)
W1 = datetime(2026, 10, 31, 23, 59, 59, tzinfo=UTC)
READ = datetime(2026, 11, 3, 8, 11, 45, tzinfo=UTC)      # lần đọc Graph có view_count (lệnh 16/17)


def pt(s):
    s = s.strip()
    if s.endswith("Z"):
        return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%S%z").astimezone(UTC)


def iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")


def days(a, b):
    return (b - a).total_seconds() / 86400.0


def hms(td):
    s = int(round(td.total_seconds()))
    return f"{s // 3600} giờ {(s % 3600) // 60} phút {s % 60} giây"


def pct(a, b):
    return round((a / b - 1.0) * 100.0, 2)


def ratio(a, b):
    return round(a / b, 2) if b else None


R = {}

# ---------------------------------------------------------------- 1. danh sách Graph 239 bài
listing = list(csv.DictReader(open(IGD / "graph_media_listing_20261103.csv", encoding="utf-8-sig")))
for r in listing:
    r["_ts"] = pt(r["timestamp_utc"])
by_acc = Counter(r["account"] for r in listing)
ptype = Counter(r["media_product_type"] for r in listing)
inwin = sorted([r for r in listing if W0 <= r["_ts"] <= W1], key=lambda r: r["_ts"])
R["listing"] = {
    "rows": len(listing),
    "by_account": dict(by_acc),
    "media_product_type_all": dict(ptype),
    "story_rows": ptype.get("STORY", 0),
    "in_window": [
        {"account": r["account"], "ts": iso(r["_ts"]), "type": r["media_product_type"], "code": r["permalink"].rstrip("/").split("/")[-1]}
        for r in inwin
    ],
    "in_window_by_account": dict(Counter(r["account"] for r in inwin)),
    "latest_per_account": {a: iso(max(r["_ts"] for r in listing if r["account"] == a)) for a in by_acc},
    "oldest_per_account": {a: iso(min(r["_ts"] for r in listing if r["account"] == a)) for a in by_acc},
}

# ---------------------------------------------------------------- 2. nhịp đăng
col = sorted([r for r in listing if r["account"] == "colora_app"], key=lambda r: r["_ts"])
gaps = [(iso(a["_ts"]), iso(b["_ts"]), round(days(a["_ts"], b["_ts"]), 2)) for a, b in zip(col, col[1:])]
R["colora_cadence"] = {
    "posts": [iso(r["_ts"]) for r in col],
    "gaps_days": gaps,
    "days_from_last_post_to_graph_read": round(days(col[-1]["_ts"], READ), 2),
    "window_day_of_post": round(days(W0, col[-1]["_ts"]), 2),
    "span_first_four_days": round(days(col[0]["_ts"], col[3]["_ts"]), 2),
}

did = sorted([r for r in listing if r["account"] == "didiplums"], key=lambda r: r["_ts"])
m2026 = Counter(r["_ts"].strftime("%Y-%m") for r in did if r["_ts"].year == 2026)
own_gaps = [(iso(a["_ts"]), iso(b["_ts"]), round(days(a["_ts"], b["_ts"]), 2)) for a, b in zip(did, did[1:]) if a["_ts"].year == 2026 or b["_ts"].year == 2026]
biggest = max(own_gaps, key=lambda g: g[2])
# các cửa sổ 19 ngày liền trước cửa sổ, đếm bài riêng của Didi
wlen = timedelta(days=19)
prev = []
end = W0
for i in range(12):
    start = end - wlen
    n = sum(1 for r in did if start <= r["_ts"] < end)
    prev.append({"from": start.strftime("%Y-%m-%d"), "to": (end - timedelta(seconds=1)).strftime("%Y-%m-%d"), "own_posts": n})
    end = start
R["didi_cadence"] = {
    "own_posts_listed": len(did),
    "own_posts_by_month_2026": dict(sorted(m2026.items())),
    "own_posts_in_window": sum(1 for r in did if W0 <= r["_ts"] <= W1),
    "biggest_gap_2026": {"from": biggest[0], "to": biggest[1], "days": biggest[2]},
    "prev_12_windows_of_19_days": prev,
    "prev_12_windows_median": st.median([p["own_posts"] for p in prev]),
    "prev_12_windows_min_max": [min(p["own_posts"] for p in prev), max(p["own_posts"] for p in prev)],
}

# ---------------------------------------------------------------- 3. số tương tác tại ngày đọc + trung vị
_txt = open(IGD / "metrics_20261103.csv", encoding="utf-8-sig").read().split("\n\n")[0]   # phần 2 của file là bảng nền do thu thập tính — bỏ qua, tính lại ở dưới
met = list(csv.DictReader(_txt.splitlines()))
for r in met:
    r["_ts"] = pt(r["timestamp_utc"])
    r["like"] = int(r["like"]); r["comments"] = int(r["comments"])
    r["views"] = int(r["view_count"]) if r["view_count"] else None
d_reels12 = [r for r in met if r["account"] == "didiplums" and r["in_last12_reels"] == "true"]
d_any12 = [r for r in met if r["account"] == "didiplums" and r["in_last12_any"] == "true"]
c_all = [r for r in met if r["account"] == "colora_app"]
base = {
    "didi_reels12_n": len(d_reels12),
    "didi_reels12_span": [iso(min(r["_ts"] for r in d_reels12)), iso(max(r["_ts"] for r in d_reels12))],
    "didi_reels12_median_like": st.median(r["like"] for r in d_reels12),
    "didi_reels12_median_comments": st.median(r["comments"] for r in d_reels12),
    "didi_reels12_median_views": st.median(r["views"] for r in d_reels12),
    "didi_any12_n": len(d_any12),
    "didi_any12_span": [iso(min(r["_ts"] for r in d_any12)), iso(max(r["_ts"] for r in d_any12))],
    "didi_any12_median_like": st.median(r["like"] for r in d_any12),
    "didi_any12_median_comments": st.median(r["comments"] for r in d_any12),
    "colora_all5_median_like": st.median(r["like"] for r in c_all),
    "colora_all5_median_comments": st.median(r["comments"] for r in c_all),
    "colora_all5_median_views": st.median(r["views"] for r in c_all),
}
c_prior4 = [r for r in c_all if r["_ts"] < W0]
base.update({
    "colora_prior4_median_like": st.median(r["like"] for r in c_prior4),
    "colora_prior4_median_comments": st.median(r["comments"] for r in c_prior4),
    "colora_prior4_median_views": st.median(r["views"] for r in c_prior4),
    "colora_prior4_views_min_max": [min(r["views"] for r in c_prior4), max(r["views"] for r in c_prior4)],
})
# nền "12 reel ngay trước cửa sổ" của Didi (từ JSON Graph thô 50 bài, có view_count) — không chứa bài trong cửa sổ
_vd = json.load(open(RAW / "bd_views_didiplums_20261103T081145Z.json", encoding="utf-8"))["business_discovery"]["media"]["data"]
_pre = sorted([m for m in _vd if m["media_product_type"] == "REELS" and pt(m["timestamp"]) < W0], key=lambda m: pt(m["timestamp"]), reverse=True)[:12]
base.update({
    "didi_prewindow_reels12_n": len(_pre),
    "didi_prewindow_reels12_span": [iso(min(pt(m["timestamp"]) for m in _pre)), iso(max(pt(m["timestamp"]) for m in _pre))],
    "didi_prewindow_reels12_age_days_min_max": [round(min(days(pt(m["timestamp"]), READ) for m in _pre), 1), round(max(days(pt(m["timestamp"]), READ) for m in _pre), 1)],
    "didi_prewindow_reels12_median_views": st.median(int(m["view_count"]) for m in _pre),
    "didi_prewindow_reels12_median_like": st.median(int(m["like_count"]) for m in _pre),
    "didi_prewindow_reels12_median_comments": st.median(int(m["comments_count"]) for m in _pre),
})
R["baselines"] = base

items = {}
code2id = {"DefUMnNCkR3": "ig-01", "Dew0NRcK7Ug": "ig-02", "DexSQiLOIVH": "ig-03", "DfK0wrtuCTv": "ig-04",
           "Dd4R6nMKhhi": "ig-05", "DdsHUK-K9Ba": "ig-06", "DdWdiLCqkQJ": "ig-07", "Dd96LK4AGd8": "ig-08",
           "Dd1lqwIOg4R": "ig-09", "DdwJeUqu2u0": "ig-10", "DdUyqWzKSBw": "ig-11", "DdCQht0OA--": "ig-12",
           "Dctyr97uHgq": "ig-13", "DXC8bdkDoGB": "ig-14", "DWW2WG_jN7G": "ig-15"}
for r in met:
    iid = code2id.get(r["code"])
    if not iid:
        continue
    is_colora = r["account"] == "colora_app"
    b_like = base["colora_prior4_median_like"] if is_colora else base["didi_reels12_median_like"]
    entry = {
        "account": r["account"], "ts": iso(r["_ts"]), "code": r["code"], "type": r["type"],
        "like": r["like"], "comments": r["comments"], "views": r["views"],
        "age_days_at_graph_read": round(days(r["_ts"], READ), 1),
        "days_from_window": None,
    }
    if r["_ts"] < W0:
        entry["days_from_window"] = round(days(r["_ts"], W0), 2)
    elif r["_ts"] > W1:
        entry["days_from_window"] = round(days(W1, r["_ts"]), 2)
    else:
        entry["hours_to_nearest_edge"] = round(min((r["_ts"] - W0).total_seconds(), (W1 - r["_ts"]).total_seconds()) / 3600, 2)
        entry["boundary_flag_le_12h"] = entry["hours_to_nearest_edge"] <= 12
        entry["time_to_window_end"] = hms(W1 - r["_ts"])
    if r["views"]:
        entry["like_per_view_pct"] = round(100.0 * r["like"] / r["views"], 2)
    items[iid] = entry
# tỉ lệ so với nền
for iid in ("ig-01", "ig-03", "ig-04"):
    e = items[iid]
    e["x_vs_didi_reels12"] = {
        "like": ratio(e["like"], base["didi_reels12_median_like"]),
        "comments": ratio(e["comments"], base["didi_reels12_median_comments"]),
        "views": ratio(e["views"], base["didi_reels12_median_views"]),
    }
    e["x_vs_didi_any12"] = {
        "like": ratio(e["like"], base["didi_any12_median_like"]),
        "comments": ratio(e["comments"], base["didi_any12_median_comments"]),
    }
    e["x_vs_didi_prewindow_reels12"] = {
        "like": ratio(e["like"], base["didi_prewindow_reels12_median_like"]),
        "comments": ratio(e["comments"], base["didi_prewindow_reels12_median_comments"]),
        "views": ratio(e["views"], base["didi_prewindow_reels12_median_views"]),
    }
e = items["ig-02"]
e["x_vs_colora_all5_median(vòng tròn: chính nó là trung vị lượt xem)"] = {
    "like": ratio(e["like"], base["colora_all5_median_like"]),
    "comments": ratio(e["comments"], base["colora_all5_median_comments"]),
    "views": ratio(e["views"], base["colora_all5_median_views"]),
}
e["x_vs_colora_prior4_median"] = {
    "like": ratio(e["like"], base["colora_prior4_median_like"]),
    "comments": ratio(e["comments"], base["colora_prior4_median_comments"]),
    "views": ratio(e["views"], base["colora_prior4_median_views"]),
}
# hạng theo lượt xem trong 5 reel Colora
rank = sorted(c_all, key=lambda r: -r["views"])
e["rank_by_views_among_5_colora_reels"] = [code2id[r["code"]] for r in rank]
e["views_per_colora_followers_1007"] = round(e["views"] / 1007, 1)
R["items"] = items

collab_codes = {"DdUyqWzKSBw", "DdsHUK-K9Ba", "Dd4R6nMKhhi", "Dew0NRcK7Ug"}
cv = sorted(r["views"] for r in c_all if r["code"] in collab_codes)
R["colora_collab_vs_non"] = {
    "collab_views_sorted": cv,
    "collab_views_min_max": [cv[0], cv[-1]],
    "collab_views_median": st.median(cv),
    "non_collab_views": [r["views"] for r in c_all if r["code"] not in collab_codes],
    "collab_like_sorted": sorted(r["like"] for r in c_all if r["code"] in collab_codes),
    "non_collab_like": [r["like"] for r in c_all if r["code"] not in collab_codes],
}

# ---------------------------------------------------------------- 4. đọc lại của kiểm chứng (09:27Z)
rr = json.load(open(VER / "graph_reread_20261103T092721Z.json", encoding="utf-8"))
def reread(acc):
    bd = rr[acc]["business_discovery"]
    return {"followers": bd["followers_count"], "follows": bd["follows_count"], "media_count": bd["media_count"],
            "media": {m["permalink"].rstrip("/").split("/")[-1]: {"like": m["like_count"], "comments": m["comments_count"], "views": m.get("view_count")} for m in bd["media"]["data"]}}
rr_c, rr_d = reread("colora_app"), reread("didiplums")
drift = {}
for code in ("Dew0NRcK7Ug", "DefUMnNCkR3", "DexSQiLOIVH", "DfK0wrtuCTv", "Dd4R6nMKhhi", "DdsHUK-K9Ba", "DdWdiLCqkQJ", "DdUyqWzKSBw", "DdwJeUqu2u0", "Dd1lqwIOg4R", "DdCQht0OA--", "Dctyr97uHgq"):
    src = rr_c["media"].get(code) or rr_d["media"].get(code)
    mine = next((r for r in met if r["code"] == code), None)
    if src and mine and mine["views"] is not None and src["views"] is not None:
        drift[code2id[code]] = {"views_0811Z": mine["views"], "views_0927Z": src["views"], "delta": src["views"] - mine["views"],
                                "like_delta": src["like"] - mine["like"], "comments_delta": src["comments"] - mine["comments"]}
R["reread_0927Z"] = {"colora_followers": rr_c["followers"], "colora_follows": rr_c["follows"], "colora_media_count": rr_c["media_count"],
                     "didi_followers": rr_d["followers"], "didi_follows": rr_d["follows"], "didi_media_count": rr_d["media_count"],
                     "view_drift": drift,
                     "view_delta_min_max": [min(v["delta"] for v in drift.values()), max(v["delta"] for v in drift.values())]}

# ---------------------------------------------------------------- 5. follower
gv = {r["ig_username"]: r for r in csv.DictReader(open(GV / "competitor_profiles_20261103.csv", encoding="utf-8-sig"))}
base_f = {"colora_592_15_10": 592, "colora_614_17_10": 614, "didi_69010_15_10": 69010, "didi_69032_17_10": 69032}
c_now = {"0722Z_raw_data": int(gv["colora_app"]["followers_count"]), "0733Z_graph": 1007, "0748Z_page": 1008, "0811Z_graph": 1009, "0912Z_page": 1009, "0927Z_graph": rr_c["followers"]}
d_now = {"0722Z_raw_data": int(gv["didiplums"]["followers_count"]), "0733Z_graph": 69119, "0811Z_graph": 69117, "0927Z_graph": rr_d["followers"]}
d17 = days(datetime(2026, 10, 17, tzinfo=UTC), datetime(2026, 11, 3, tzinfo=UTC))   # 17 ngày theo lịch
F = {"baseline": base_f, "colora_now": c_now, "didi_now": d_now, "calendar_days_17_10_to_03_11": d17}
for k, v in c_now.items():
    F[f"colora_delta_vs_614_{k}"] = {"abs": v - 614, "pct": pct(v, 614), "per_day": round((v - 614) / d17, 1)}
F["colora_delta_vs_592_1007"] = {"abs": 1007 - 592, "pct": pct(1007, 592)}
F["colora_delta_vs_592_1009"] = {"abs": 1009 - 592, "pct": pct(1009, 592)}
F["colora_delta_15_17_10"] = {"abs": 614 - 592, "per_day": round((614 - 592) / 2.0, 1)}
for k, v in d_now.items():
    F[f"didi_delta_vs_69032_{k}"] = {"abs": v - 69032, "pct": round((v / 69032 - 1) * 100, 3), "per_day": round((v - 69032) / d17, 1)}
F["didi_delta_vs_69010_69119"] = {"abs": 69119 - 69010, "pct": round((69119 / 69010 - 1) * 100, 3)}
F["didi_followers_range_03_11"] = [min(d_now.values()), max(d_now.values())]
F["ratio_colora_to_didi_pct"] = {"15_10": round(100 * 592 / 69010, 2), "17_10": round(100 * 614 / 69032, 2), "03_11_1007_69119": round(100 * 1007 / 69119, 2)}
F["og_cache_994"] = {"vs_614_abs": 994 - 614, "vs_1009_abs": 1009 - 994, "note": "994 là cache og:description, ngày lập không rõ nhưng sau 21/10 vì hiển thị 5 bài"}
F["search_snippet_424"] = {"vs_592_abs": 592 - 424, "note": "snippet máy tìm, 4 bài + 20 đang theo dõi → trước 21/10, nhiều khả năng trước 15/10"}
F["colora_follows"] = {"15_10": 21, "03_11": rr_c["follows"], "delta": rr_c["follows"] - 21}
R["followers"] = F

# like trên 4 reel cũ của @colora_app: 17/10 (CSV nền) → 03/11
brows = list(csv.DictReader(open(BASE_CSV, encoding="utf-8-sig")))
tp = next(r for r in brows if r["platform"] == "Instagram" and r["handle_or_url"].strip().lower().startswith("@colora_app"))["top_posts"]
old17 = {}
for seg in tp.split(" || "):
    m = re.match(r"(\d{4}-\d{2}-\d{2}) \| REELS \| (\d+) like/(\d+) b", seg.strip())
    if m:
        old17[m.group(1)] = (int(m.group(2)), int(m.group(3)))
now3 = {r["_ts"].strftime("%Y-%m-%d"): (r["like"], r["comments"]) for r in c_all if r["_ts"] < W0}
cmp_old = {}
for d_, (l17, c17) in sorted(old17.items()):
    l3, c3 = now3[d_]
    cmp_old[d_] = {"like_17_10": l17, "like_03_11": l3, "like_delta": l3 - l17, "comments_17_10": c17, "comments_03_11": c3, "comments_delta": c3 - c17}
tot17 = sum(v["like_17_10"] for v in cmp_old.values()); tot3 = sum(v["like_03_11"] for v in cmp_old.values())
R["colora_old_reels_like_17_10_vs_03_11"] = {"per_reel": cmp_old, "like_total_17_10": tot17, "like_total_03_11": tot3,
                                              "like_total_delta": tot3 - tot17, "like_total_pct": pct(tot3, tot17),
                                              "comments_total_17_10": sum(v["comments_17_10"] for v in cmp_old.values()),
                                              "comments_total_03_11": sum(v["comments_03_11"] for v in cmp_old.values())}

# ---------------------------------------------------------------- 6. caption của Didi: nhắc Colora?
p1 = json.load(open(RAW / "bd_didiplums_p1_20261103T073310Z.json", encoding="utf-8"))["business_discovery"]["media"]["data"]
pat = re.compile(r"colora(?!ndblend)", re.I)
caps = [(pt(m["timestamp"]), m.get("caption") or "", m["media_product_type"]) for m in p1]
hits = [iso(t) for t, c, _ in caps if pat.search(c)]
win_caps = [(iso(t), bool(pat.search(c))) for t, c, _ in caps if W0 <= t <= W1]
R["didi_caption_scan"] = {
    "captions_scanned": len(caps), "span": [iso(min(t for t, _, _ in caps)), iso(max(t for t, _, _ in caps))],
    "regex": "colora(?!ndblend), không phân biệt hoa thường",
    "hits": hits, "hits_n": len(hits), "in_window_captions": win_caps,
    "last_hit_before_window": max(h for h in hits if pt(h) < W0) if hits else None,
    "hits_after_last": [h for h in hits if pt(h) > pt(max(h2 for h2 in hits if pt(h2) < W0))],
}

# ---------------------------------------------------------------- 7. đối tác (kiểm chứng): caption nhắc Colora/Didi/Palette Generator?
pm = list(csv.DictReader(open(VER / "_graph" / "competitor_media_scrubbed_20261103.csv", encoding="utf-8-sig")))
part = defaultdict(lambda: {"n": 0, "in_window": 0, "mention_all": 0, "mention_in_window": 0, "mention_dates": [], "latest": None, "oldest": None})
for r in pm:
    a = r["competitor"]; t = pt(r["created_time_utc"]); flag = str(r["caption_mentions_colora_or_didi_or_palette_generator"]).strip().lower() in ("1", "true", "yes")
    p = part[a]; p["n"] += 1
    p["latest"] = max(filter(None, [p["latest"], t])); p["oldest"] = min(filter(None, [p["oldest"], t]))
    if W0 <= t <= W1:
        p["in_window"] += 1
        p["mention_in_window"] += int(flag)
    p["mention_all"] += int(flag)
    if flag:
        p["mention_dates"].append(iso(t))
R["partners_caption_scan"] = {a: {**{k: v for k, v in p.items() if k not in ("latest", "oldest")}, "latest": iso(p["latest"]), "oldest": iso(p["oldest"])} for a, p in part.items()}
R["partners_in_window_total"] = sum(p["in_window"] for p in part.values())
R["partners_mentions_in_window_total"] = sum(p["mention_in_window"] for p in part.values())

# ---------------------------------------------------------------- 8. Threads đăng chéo
thr = json.load(open(VER / "threads_posts_20261103.json", encoding="utf-8"))
tcalc = {}
for t in thr:
    main_dt = pt(t["times"][0]["dt"].replace(".000Z", "Z"))
    tcalc[t["label"]] = main_dt
ig31 = pt("2026-10-31T18:42:41Z"); ig21 = pt("2026-10-21T20:39:44Z")
R["threads_crosspost"] = {
    "thr_31oct": {"threads": iso(tcalc["thr_31oct"]), "ig": iso(ig31), "seconds_after_ig": int((tcalc["thr_31oct"] - ig31).total_seconds())},
    "thr_21oct": {"threads": iso(tcalc["thr_21oct"]), "ig": iso(ig21), "seconds_after_ig": int((tcalc["thr_21oct"] - ig21).total_seconds())},
}

# ---------------------------------------------------------------- 9. thẻ vị trí / cờ trả phí trong JSON nhúng
pf = json.load(open(IGD / "post_facts_20261103.json", encoding="utf-8"))["posts"]
R["post_facts"] = {
    "n_posts": len(pf),
    "location_USA": sum(1 for p in pf if p.get("location_name") == "USA"),
    "is_paid_partnership_non_null": sum(1 for p in pf if p.get("is_paid_partnership") not in (None, False)),
    "sponsor_tags_non_empty": sum(1 for p in pf if p.get("sponsor_tags")),
    "branded_keys_non_empty": sum(1 for p in pf if p.get("has_branded_content_keys")),
    "coauthor_colora_posts": [p["code"] for p in pf if p.get("owner") == "colora_app" and "didiplums" in (p.get("coauthor_producers") or [])],
}

# ---------------------------------------------------------------- 10. bình luận (nội dung, ngày, like — đã bỏ tên)
cm = json.load(open(VER / "comments_text_only_20261103.json", encoding="utf-8"))
cma = json.load(open(VER / "comments_text_only_anchors_20261103.json", encoding="utf-8"))
def indate(d):
    return W0 <= datetime.strptime(d, "%Y-%m-%d").replace(tzinfo=UTC) <= W1
R["comments"] = {
    "ig-02_shown": len(cm["ig-02"]), "ig-02_count_graph": 8,
    "ig-03_shown": len(cm["ig-03"]), "ig-03_count_graph": 5,
    "ig-01_shown": len(cm["ig-01"]), "ig-01_count_graph": 10,
    "ig-04_shown": len(cm["ig-04"]), "ig-04_count_graph": 2,
    "ig-05_shown": len(cma["ig-05"]), "ig-05_count_graph": 18,
    "ig-06_shown": len(cma["ig-06"]), "ig-06_count_graph": 8,
    "ig-07_shown": len(cma["ig-07"]), "ig-07_count_graph": 5,
    "anchor_comments_dated_in_window": [{"post": k, "date": c["date"], "likes": c["likes"], "text": c["text"]} for k, v in cma.items() for c in v if indate(c["date"])],
    "ig-01_ask_price_or_where": sum(1 for c in cm["ig-01"] if re.search(r"how much|where can i|possible in europe", c["text"], re.I)),
    "ig-02_about_name_or_platform": sum(1 for c in cm["ig-02"] if re.search(r"name|qual app|ios or android|android", c["text"], re.I)),
}

# ---------------------------------------------------------------- 11. thời lượng, số khung, OCR và lời thoại của 4 reel trong cửa sổ + 3 reel neo Colora
MEDIA = AA / "scratchpad" / "colora-comms-20261103" / "media" / "ig"
folders = {"ig-01": "didiplums/20261014_DefUMnNCkR3", "ig-02": "colora_app/20261021_Dew0NRcK7Ug", "ig-03": "didiplums/20261021_DexSQiLOIVH",
           "ig-04": "didiplums/20261031_DfK0wrtuCTv", "ig-05": "colora_app/20260929_Dd4R6nMKhhi", "ig-06": "colora_app/20260924_DdsHUK-K9Ba",
           "ig-07": "colora_app/20260916_DdWdiLCqkQJ"}
ocr_pat = re.compile(r"colora|getcolora|app\s*store|download|\.com|google\s*play", re.I)
media = {}
for iid, fo in folders.items():
    mf = json.load(open(MEDIA / fo / "manifest.json", encoding="utf-8"))
    frames = mf.get("frames", [])
    hits = [fr["t_sec"] for fr in frames if ocr_pat.search(fr.get("ocr_text") or "")]
    media[iid] = {"duration_sec": mf.get("duration_sec"), "n_frames_1fps": mf.get("n_frames"), "whisper_segments": len(mf.get("transcript", {}).get("segments", [])),
                  "ocr_frames_matching_colora_or_cta": hits, "ocr_non_empty_frames": sum(1 for fr in frames if (fr.get("ocr_text") or "").strip())}
inw_dur = [media[i]["duration_sec"] for i in ("ig-01", "ig-02", "ig-03", "ig-04")]
R["media"] = {"per_item": media, "in_window_durations": inw_dur, "in_window_median_duration": st.median(inw_dur),
              "in_window_frames_total": sum(media[i]["n_frames_1fps"] for i in ("ig-01", "ig-02", "ig-03", "ig-04")),
              "colora_prior3_durations": [media[i]["duration_sec"] for i in ("ig-05", "ig-06", "ig-07")]}

# ---------------------------------------------------------------- 12. đối chiếu 3 nguồn: Graph (07:33/08:11Z) vs yt-dlp (09:10–09:46Z) vs embed (09:26Z)
yt = []
for fn in ("ytdlp_meta_20261103T091136Z.json", "ytdlp_meta_20261103T094621Z.json"):
    yt += json.load(open(VER / fn, encoding="utf-8"))
mism = []
checked = 0
_gr = {}
for m_ in p1 + json.load(open(RAW / "bd_colora_app_20261103T073310Z.json", encoding="utf-8"))["business_discovery"]["media"]["data"]:
    _gr[m_["permalink"].rstrip("/").split("/")[-1]] = (pt(m_["timestamp"]), int(m_["like_count"]), int(m_["comments_count"]))
for it in yt:
    code = it["meta"]["id"]
    g = _gr.get(code)
    if not g:
        continue
    checked += 1
    if pt(it["timestamp_utc"]) != g[0] or int(it["meta"]["like_count"]) != g[1] or int(it["meta"]["comment_count"]) != g[2]:
        mism.append({"code": code, "ytdlp": [it["timestamp_utc"], it["meta"]["like_count"], it["meta"]["comment_count"]], "graph_0733Z": [iso(g[0]), g[1], g[2]]})
emb = json.load(open(VER / "embed_tagged_20261103T092644Z.json", encoding="utf-8"))["embeds"]
emb_like = {}
for e_ in emb:
    m_ = re.search(r"(\d[\d,\.]*) likes", e_["visible_text"])
    emb_like[e_["label"]] = int(m_.group(1).replace(",", "")) if m_ else None
R["cross_source_check"] = {"ytdlp_items_checked_vs_graph": checked, "mismatches": mism, "embed_like": emb_like,
                           "embed_like_equals_graph": {k: (emb_like[k] == items[k.replace("embed_", "")]["like"]) for k in emb_like}}

# ---------------------------------------------------------------- 13. tìm kiếm công khai (kiểm chứng): số truy vấn và số liên kết instagram.com
sd = json.load(open(VER / "search_discovery_20261103T091626Z.json", encoding="utf-8"))["runs"]
bing_runs = [r for r in sd if r["engine"] == "bing_rss"]
ddg_runs = [r for r in sd if r["engine"] == "ddg_html"]
b1 = json.load(open(VER / "bing_rss_followup_20261103.json", encoding="utf-8"))
b2 = json.load(open(VER / "bing_rss_followup2_20261103.json", encoding="utf-8"))
sd_ig = [x["url"] for r in bing_runs for x in r["results"] if "instagram.com" in x["url"]]
generic = [u for u in sd_ig if re.fullmatch(r"https://(www\.|about\.)?instagram\.com/(\?hl=vi|about-us/|p/signin/)?", u)]
R["search_check"] = {
    "bing_queries": len(bing_runs) + len({x["q"] for x in b1}) + len({x["q"] for x in b2}),
    "bing_result_rows": sum(len(r["results"]) for r in bing_runs) + len(b1) + len(b2),
    "ddg_runs": len(ddg_runs), "ddg_status": sorted({r["status"] for r in ddg_runs}),
    "instagram_dot_com_links_total": len(sd_ig) + sum(1 for x in b1 + b2 if "instagram.com" in x["url"]),
    "instagram_links_generic_pages": len(generic),
    "instagram_links_about_colora": sum(1 for u in sd_ig if re.search(r"colora|didiplums", u, re.I)) + sum(1 for x in b1 + b2 if "instagram.com" in x["url"] and re.search(r"colora|didiplums", x["url"], re.I)),
}

# ---------------------------------------------------------------- 14. Linktree: mốc thời gian và vị trí
lt = json.load(open(VER / "linktree_reread_20261103.json", encoding="utf-8"))
R["linktree"] = {"read_utc": lt["read_utc"], "og_updated_time_ms": lt["meta"]["og:updated_time"],
                 "og_updated_time_utc": iso(datetime.fromtimestamp(int(lt["meta"]["og:updated_time"]) / 1000, UTC)),
                 "account_updatedAt_equals_og": int(lt["meta"]["og:updated_time"]) == lt["account_updatedAt"],
                 "links_struct_first4": [{"position": s.get("position"), "id": s.get("id"), "title": s.get("title")} for s in lt["links_struct"][:4]],
                 "challenge_end_to_read_days": round(days(datetime(2026, 10, 10, 23, 59, 59, tzinfo=UTC), datetime(2026, 11, 3, 9, 28, 32, tzinfo=UTC)), 1),
                 "updated_to_window_start_days": round(days(datetime.fromtimestamp(int(lt["meta"]["og:updated_time"]) / 1000, UTC), W0), 1)}

OUT.write_text(json.dumps(R, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
print(json.dumps(R, ensure_ascii=False, indent=1, default=str))
