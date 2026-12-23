# -*- coding: utf-8 -*-
"""Kênh ads_meta (Colora, cửa sổ 13-31/10/2026, thu 03/11/2026): tính lại mọi số của mục báo cáo từ dữ liệu thô trên đĩa.

Chỉ ĐỌC file có sẵn (không gọi mạng, không dùng token). Chạy:
    set PROJECT_CODE=AA & set PYTHONIOENCODING=utf-8 & python -I -X utf8 recompute_ads_meta.py
Đầu ra: in ra màn hình + ghi recompute_ads_meta_output.json cạnh script.
"""
import csv
import collections
import datetime as dt
import json
import os
import re
import statistics

ROOT = r"C:\QH\products\AA"
RES = ROOT + r"\Audited\research\colora_comms_20261013_20261031"
ADS = RES + r"\ads_meta"
VER = ADS + r"\verify"
MEDIA = ROOT + r"\scratchpad\colora-comms-20261103\media\ads_meta"
OUT = RES + r"\synthesis\_scripts\recompute_ads_meta_output.json"

WIN_S = dt.date(2026, 10, 13)
WIN_E = dt.date(2026, 10, 31)


def d(s):
    return dt.date.fromisoformat(s) if s else None


def read_csv(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


R = {}  # kết quả

# ---------------------------------------------------------------- 1. Kiểm kê 51 ID
inv = read_csv(ADS + r"\ads_inventory.csv")
for r in inv:
    r["start"] = d(r["bat_dau_ngay_pt"])
    r["stop"] = d(r["dung_ngay_pt"])  # None nếu còn Active
R["n_ids"] = len(inv)
R["status"] = dict(collections.Counter(r["trang_thai_0311"] for r in inv))


def classify(r):
    s, e = r["start"], r["stop"]
    if s > WIN_E:
        return "sau"
    if e is not None and e < WIN_S:
        return "d"           # dừng trước cửa sổ
    if s < WIN_S:
        return "a" if (e is None or e > WIN_E) else "c"
    return "b"               # bắt đầu trong cửa sổ


cls = collections.Counter(classify(r) for r in inv)
R["class_counts"] = dict(cls)
R["class_vs_collector_label"] = {
    "mismatch": [
        (r["ad_id"], r["lop_so_voi_cua_so"], classify(r))
        for r in inv
        if r["lop_so_voi_cua_so"].split("+")[0] != classify(r)
        and not (r["lop_so_voi_cua_so"] == "b+c" and classify(r) == "b")
    ]
}
active_in_window = [r for r in inv if classify(r) in ("a", "b", "c")]
R["ids_active_in_window"] = len(active_in_window)
starts_in = [r for r in inv if WIN_S <= r["start"] <= WIN_E]
stops_in = [r for r in inv if r["stop"] is not None and WIN_S <= r["stop"] <= WIN_E]
R["starts_in_window"] = len(starts_in)
R["stops_in_window"] = len(stops_in)
R["starts_and_stops_in_window"] = len([r for r in starts_in if r["stop"] is not None and r["stop"] <= WIN_E])
R["starts_by_date"] = dict(sorted(collections.Counter(r["start"].isoformat() for r in starts_in).items()))
R["stops_by_date"] = dict(sorted(collections.Counter(r["stop"].isoformat() for r in stops_in).items()))
R["starts_after_15_10_cut"] = len([r for r in inv if r["start"] > dt.date(2026, 10, 15)])
R["starts_on_or_before_15_10"] = len([r for r in inv if r["start"] <= dt.date(2026, 10, 15)])
R["starts_after_window_by_date"] = dict(
    collections.Counter(r["start"].isoformat() for r in inv if r["start"] > WIN_E)
)

# ---------------------------------------------------------------- 2. Chuỗi ngày (múi giờ PT như Library)
daily = []
day = WIN_S
while day <= WIN_E:
    n_active = sum(1 for r in inv if r["start"] <= day and (r["stop"] is None or day <= r["stop"]))
    n_new = sum(1 for r in inv if r["start"] == day)
    n_stop = sum(1 for r in inv if r["stop"] == day)
    daily.append({"day": day.isoformat(), "active": n_active, "new": n_new, "stop": n_stop})
    day += dt.timedelta(days=1)
R["daily"] = daily
coll = {x["ngay_PT"]: x for x in read_csv(ADS + r"\daily_active_count.csv")}
diff = []
for x in daily:
    c = coll[x["day"]]
    if int(c["so_qc_dang_chay_theo_Library_0311"]) != x["active"] or int(c["qc_moi_bat_dau"]) != x["new"] or int(c["qc_dung"]) != x["stop"]:
        diff.append((x["day"], x, c["so_qc_dang_chay_theo_Library_0311"], c["qc_moi_bat_dau"], c["qc_dung"]))
R["daily_mismatch_vs_collector"] = diff
R["daily_min_max"] = {
    "min": min(daily, key=lambda z: z["active"]),
    "max": max(daily, key=lambda z: z["active"]),
}

# ---------------------------------------------------------------- 3. Nước (Library liệt kê theo bộ lọc nước + minh bạch EU)
cnt = collections.Counter()
for r in inv:
    for c in r["nhom_dia_ly"].split("+"):
        cnt[c] += 1
R["country_counts_from_group"] = dict(sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])))
R["n_countries"] = len(cnt)
# nước mới trong cửa sổ = nước mà ID sớm nhất của nước đó bắt đầu trong cửa sổ
first_start = {}
for r in inv:
    for c in r["nhom_dia_ly"].split("+"):
        if c not in first_start or r["start"] < first_start[c]:
            first_start[c] = r["start"]
R["country_first_start"] = {k: v.isoformat() for k, v in sorted(first_start.items(), key=lambda kv: kv[1])}
R["countries_first_start_in_window"] = sorted(k for k, v in first_start.items() if WIN_S <= v <= WIN_E)
R["countries_first_start_before_window"] = sorted(k for k, v in first_start.items() if v < WIN_S)
base_1510 = {"GB", "CA", "AU", "US", "DE", "IE"}  # nước báo cáo 15/10 liệt kê
R["countries_not_in_1510_list"] = sorted(set(cnt) - base_1510)

# ---------------------------------------------------------------- 4. Minh bạch EU/UK (payer, đối tượng khai, reach)
live = {r["ad_id"]: r for r in read_csv(VER + r"\live_vs_collector.csv")}
details_live = {r["ad_id"]: r for r in read_csv(VER + r"\details_live.csv")}
eu_ids = [r["ad_id"] for r in inv if r["payer_beneficiary"]]
R["n_eu_payer_ids"] = len(eu_ids)
R["payer_values"] = dict(collections.Counter(r["payer_beneficiary"] for r in inv if r["payer_beneficiary"]))
uk_eu_ids = [r["ad_id"] for r in inv if r["tiep_can_EU_UK"]]
R["n_ids_with_eu_uk_reach"] = len(uk_eu_ids)
aud = collections.defaultdict(list)
for r in inv:
    if r["gioi_tinh_tuoi_EU_UK"]:
        aud[r["gioi_tinh_tuoi_EU_UK"]].append((r["ad_id"], r["start"].isoformat()))
R["declared_audience"] = {k: {"n": len(v), "start_dates": sorted(set(x[1] for x in v))} for k, v in aud.items()}

# reach (đọc lại 03/11 10:2xZ của verifier nếu có, nếu không thì collector)
def reach_of(r):
    lv = live.get(r["ad_id"])
    if lv and lv["live_reach"]:
        return int(lv["live_reach"]), int(lv["collector_reach"]) if lv["collector_reach"] else None
    if r["tiep_can_EU_UK"]:
        return int(r["tiep_can_EU_UK"]), int(r["tiep_can_EU_UK"])
    return None, None

reach_rows = []
for r in inv:
    lr, cr = reach_of(r)
    if lr is not None:
        reach_rows.append({"ad_id": r["ad_id"], "creative": r["creative"], "grp": r["nhom_dia_ly"],
                           "start": r["start"].isoformat(), "stop": r["stop"].isoformat() if r["stop"] else None,
                           "reach_live": lr, "reach_collector": cr})
R["reach_rows"] = reach_rows
R["reach_top5"] = sorted(reach_rows, key=lambda z: -z["reach_live"])[:5]
R["reach_live_vs_collector_changed"] = [
    (z["ad_id"], z["creative"], z["reach_collector"], z["reach_live"], z["reach_live"] - z["reach_collector"])
    for z in reach_rows if z["reach_collector"] is not None and z["reach_live"] != z["reach_collector"]
]
grp_sum = collections.defaultdict(lambda: {"n": 0, "sum": 0})
for z in reach_rows:
    if WIN_S <= d(z["start"]) <= WIN_E:
        key = z["grp"]
        grp_sum[key]["n"] += 1
        grp_sum[key]["sum"] += z["reach_live"]
R["reach_sum_by_group_for_ads_started_in_window"] = dict(grp_sum)
R["reach_sum_total_ads_started_in_window_raw_not_deduped"] = sum(v["sum"] for v in grp_sum.values())
R["n_eu_uk_ads_started_in_window"] = sum(v["n"] for v in grp_sum.values())

# ---------------------------------------------------------------- 5. Reach theo giới/tuổi (chi tiết minh bạch của Library, thô)
DET = MEDIA + r"\raw\adetails_all"


def breakdown(aid):
    p = os.path.join(DET, f"detail_{aid}.json")
    if not os.path.exists(p):
        return None
    t = json.loads(json.load(open(p, encoding="utf-8"))["text"])
    ad = t["data"]["ad_library_main"]["ad_details"]
    tb = ad.get("transparency_by_location") or {}
    blk = tb.get("eu_transparency") or tb.get("uk_transparency")
    if not blk:
        return None
    tot = blk.get("eu_total_reach") if "eu_total_reach" in blk else blk.get("total_reach")
    agg = collections.defaultdict(lambda: {"male": 0, "female": 0, "unknown": 0})
    for c in blk.get("age_country_gender_reach_breakdown") or []:
        for b in c["age_gender_breakdowns"]:
            for k in ("male", "female", "unknown"):
                agg[b["age_range"]][k] += b.get(k) or 0
    return {"total_reported": tot, "age": {k: dict(v) for k, v in agg.items()}}


bd = {}
for r in inv:
    b = breakdown(r["ad_id"])
    if b:
        bd[r["ad_id"]] = b
R["n_ads_with_age_gender_breakdown"] = len(bd)


def summarize(ids):
    male = female = unk = 0
    age = collections.defaultdict(int)
    rep = 0
    for i in ids:
        b = bd.get(i)
        if not b:
            continue
        rep += b["total_reported"] or 0
        for a, v in b["age"].items():
            male += v["male"]; female += v["female"]; unk += v["unknown"]
            age[a] += v["male"] + v["female"] + v["unknown"]
    tot = male + female + unk
    order = ["18-24", "25-34", "35-44", "45-54", "55-64", "65+"]
    return {
        "n_ads": len([i for i in ids if i in bd]),
        "sum_breakdown": tot,
        "sum_total_reported": rep,
        "female_share": round(female / tot, 4) if tot else None,
        "male_share": round(male / tot, 4) if tot else None,
        "unknown_share": round(unk / tot, 4) if tot else None,
        "age_share": {a: round(age[a] / tot, 4) for a in order if a in age} if tot else {},
        "age_counts": {a: age[a] for a in order if a in age},
        "female_pct": round(female / tot * 100, 1) if tot else None,
        "male_pct": round(male / tot * 100, 1) if tot else None,
        "unknown_pct": round(unk / tot * 100, 1) if tot else None,
        "age_pct": {a: round(age[a] / tot * 100, 1) for a in order if a in age} if tot else {},
    }


all_ids = list(bd)
in_win_ids = [r["ad_id"] for r in inv if r["ad_id"] in bd and WIN_S <= r["start"] <= WIN_E]
eu_only = [i for i in all_ids if i in set(eu_ids)]
old_18_65 = [r["ad_id"] for r in inv if r["ad_id"] in bd and r["gioi_tinh_tuoi_EU_UK"].endswith("18–65") or (r["ad_id"] in bd and "18-65" in r["gioi_tinh_tuoi_EU_UK"])]
new_25_65 = [r["ad_id"] for r in inv if r["ad_id"] in bd and "25" in r["gioi_tinh_tuoi_EU_UK"]]
R["age_gender_all_eu_uk_ads"] = summarize(all_ids)
R["age_gender_ads_started_in_window"] = summarize(in_win_ids)
R["age_gender_eu_ads_only"] = summarize(eu_only)
R["age_gender_declared_18_65_ads"] = summarize(sorted(set(old_18_65)))
R["age_gender_declared_25_65_ads"] = summarize(sorted(set(new_25_65)))
R["age_gender_gb_ads_27_09_start_18_65"] = summarize(["1344453340912635", "960443653766616"])
R["age_gender_gb_ads_21_10_start_25_65"] = summarize(["1441185741450000", "2627455534367911", "893087963793847", "1758074015483060"])

# ---------------------------------------------------------------- 6. Creative (26 file video)
cg = read_csv(ADS + r"\creative_groups.csv")
R["n_creative_files"] = len(cg)


def family(name):
    if name.startswith("EN-N"):
        return "new_30_10"
    if name.startswith("EN-S"):
        return "sep"
    if name in ("EN-A", "EN-B", "EN-C"):
        return "en_base"
    return "localized"


fam = collections.defaultdict(list)
for c in cg:
    fam[family(c["creative"])].append(c)
R["creative_family_counts"] = {k: len(v) for k, v in fam.items()}
R["creative_old_15_files"] = len(fam["en_base"]) + len(fam["localized"])
R["files_with_activity_in_window"] = 0
id2start = {r["ad_id"]: r for r in inv}
active_files = []
for c in cg:
    ids = c["ad_ids"].split()
    if any(classify(id2start[i]) in ("a", "b", "c") for i in ids):
        active_files.append(c["creative"])
R["files_with_activity_in_window"] = len(active_files)
R["files_without_activity_in_window"] = sorted(set(c["creative"] for c in cg) - set(active_files))
for k, v in fam.items():
    ds = sorted(float(x["do_dai_s"]) for x in v)
    R[f"duration_{k}"] = {"n": len(ds), "min": ds[0], "median": round(statistics.median(ds), 2), "max": ds[-1]}
ds_new_wo_pov = sorted(float(x["do_dai_s"]) for x in fam["new_30_10"] if "POV" not in x["creative"])
R["duration_new_30_10_without_pov"] = {"n": len(ds_new_wo_pov), "min": ds_new_wo_pov[0], "max": ds_new_wo_pov[-1]}
R["asset_created_estimate_by_family"] = {
    k: sorted(set(x["ngay_tao_asset_uoc_tinh"] for x in v)) for k, v in fam.items()
}
R["ids_per_creative_top"] = sorted(((c["creative"], int(c["so_qc"])) for c in cg), key=lambda z: -z[1])[:4]

# ---------------------------------------------------------------- 7. Quét chữ trong lời thoại + OCR của 26 video
EXT = MEDIA + r"\extract"
pat = {
    "never_ai": re.compile(r"never\s+ai|niemals von ki|jamais une ia|nunca una (ia|ella)|nooit door ai|aldrig av ai|ei tekoälyltä", re.I),
    "15000": re.compile(r"15[,. ]?000"),
    "real_artist": re.compile(r"real artist|echte[nr]? (künstler|zeichner)|vrai artiste|artista de verdad|echte kunstenaar|riktig konstnär|aidolta tai|aidolta taiteilijalta", re.I),
    "price_offer": re.compile(r"\bfree trial\b|\bdiscount\b|% off|\bsale\b|\bdeal\b|\$\s?\d|€\s?\d|\bpremium\b|subscri", re.I),
    "didi": re.compile(r"didi", re.I),
    "ohuhu": re.compile(r"ohuhu", re.I),
    "season": re.compile(r"spooky|halloween|autumn|christmas|holiday|\bfall\b|hygge|trick or treat|wreath", re.I),
    "undo": re.compile(r"\bundo\b|go back|one tap and (you're back|it's gone)", re.I),
}
sha2name = {c["sha16"]: c["creative"] for c in cg}
scan = {}
for sha, name in sha2name.items():
    p = os.path.join(EXT, sha, "manifest.json")
    if not os.path.exists(p):
        scan[name] = None
        continue
    m = json.load(open(p, encoding="utf-8"))
    tr = " ".join(s.get("text", "") for s in (m.get("transcript") or {}).get("segments", []))
    ocr = " ".join((f.get("ocr_text") or "") for f in m.get("frames", []))
    row = {"family": family(name)}
    for k, rx in pat.items():
        row[k + "_transcript"] = bool(rx.search(tr))
        row[k + "_ocr"] = bool(rx.search(ocr))
    scan[name] = row
R["text_scan_raw"] = scan
by_fam = collections.defaultdict(lambda: collections.Counter())
n_fam = collections.Counter()
for name, row in scan.items():
    if not row:
        continue
    f = row["family"]
    n_fam[f] += 1
    for k in pat:
        if row[k + "_transcript"] or row[k + "_ocr"]:
            by_fam[f][k] += 1
R["text_scan_by_family"] = {f: {"n_files": n_fam[f], **dict(by_fam[f])} for f in n_fam}

# claim theo cột 'claim' của creative_groups (collector) để đối chiếu
claim_cnt = collections.defaultdict(collections.Counter)
for c in cg:
    f = family(c["creative"])
    cl = c["claim"].lower()
    claim_cnt[f]["n"] += 1
    for key, rx in (("never_ai", r"never ai|niemals von ki|jamais une ia|nunca una ia|nooit door ai|aldrig av ai|ei tekoälyltä"),
                    ("15000", r"15[,. ]?000"), ("real_artist", r"real artist"), ("thousands", r"thousands"),
                    ("undo", r"undo")):
        if re.search(rx, cl):
            claim_cnt[f][key] += 1
R["claim_column_by_family"] = {f: dict(v) for f, v in claim_cnt.items()}

# ---------------------------------------------------------------- 8. Chỉ số khác
R["ig_followers"] = {
    "before_17_10": 614, "after_03_11_library_page_info": 1009,
    "delta": 1009 - 614, "delta_pct": round((1009 - 614) / 614 * 100, 1),
    "graph_03_11_from_task_text": 1007,
    "delta_pct_graph": round((1007 - 614) / 614 * 100, 1),
}
R["fr_b_reach_reads"] = {"collector_0736_0847Z": 76020, "verifier_1026Z": 76050, "verifier_1103Z": 76132}

# 2 ID GB 21/10 chạy <1 giờ: tổng thời gian chạy (giây) theo Library
short = [(r["ad_id"], int(r["tong_thoi_gian_chay_Library"])) for r in inv if r["tong_thoi_gian_chay_Library"] and r["ad_id"] in ("893087963793847", "1758074015483060")]
R["short_lived_gb_ads_active_seconds"] = [(i, s, round(s / 60, 1)) for i, s in short]

# ID 2 ngày 02/11 (sau cửa sổ): số lượng + nhóm
after = [r for r in inv if r["start"] > WIN_E]
R["after_window_ids"] = {
    "n": len(after),
    "by_group": dict(collections.Counter(r["nhom_dia_ly"] for r in after)),
    "by_creative": dict(collections.Counter(r["creative"] for r in after)),
    "platforms": dict(collections.Counter(r["nen_tang"] for r in after)),
}
R["platforms_in_window_ids"] = dict(collections.Counter(r["nen_tang"] for r in inv if classify(r) in ("a", "b", "c")))
R["cta_link_check"] = "đọc live_vs_collector.csv: link_live"
links = collections.Counter(v["link_live"] for v in live.values())
R["link_live_values"] = dict(links)
R["ai_flag_live_values"] = dict(collections.Counter(v["ai_flag_live"] for v in live.values()))
R["n_live_rows"] = len(live)

# 9. Kiểm đặc tính thư viện: Inactive đều có reach EU/UK, ID không có reach đều Active
R["dinh_dang"] = dict(collections.Counter(r["dinh_dang"] for r in inv))
R["inactive_total"] = len([r for r in inv if r["trang_thai_0311"] == "Inactive"])
R["inactive_with_eu_uk_reach"] = len([r for r in inv if r["trang_thai_0311"] == "Inactive" and r["tiep_can_EU_UK"]])
_noreach = [r for r in inv if not r["tiep_can_EU_UK"]]
R["ids_without_eu_uk_reach"] = len(_noreach)
R["ids_without_eu_uk_reach_all_active"] = all(r["trang_thai_0311"] == "Active" for r in _noreach)
R["ids_without_eu_uk_reach_by_group"] = dict(collections.Counter(r["nhom_dia_ly"] for r in _noreach))
R["us_ids"] = {
    "n": len([r for r in inv if "US" in r["nhom_dia_ly"].split("+")]),
    "active": len([r for r in inv if "US" in r["nhom_dia_ly"].split("+") and r["trang_thai_0311"] == "Active"]),
}
R["start_21_10_by_group"] = dict(collections.Counter(r["nhom_dia_ly"] for r in inv if r["start"] == dt.date(2026, 10, 21)))
R["us_new_ids_in_window"] = {
    "16_10": [r["ad_id"] for r in inv if r["start"] == dt.date(2026, 10, 16)],
    "30_10": len([r for r in inv if r["start"] == dt.date(2026, 10, 30)]),
}
# nhắc lại quan hệ 3 ID cũ 'hết hạn' (không còn trong Library): lấy từ đối soát 17/10
R["ids_seen_before_now_gone"] = ["1077907595137622", "2853345585065605", "970171499463005", "2179927342568126"]
# số ID cần có để khớp báo cáo 15/10: 16 Active theo báo cáo vs dựng lại từ Library 03/11
active_1510_rebuilt = sum(1 for r in inv if r["start"] <= dt.date(2026, 10, 15) and (r["stop"] is None or r["stop"] >= dt.date(2026, 10, 15)))
active_1510_rebuilt_wo_fr = active_1510_rebuilt - 2  # 2 ID FR bắt đầu đúng 15/10, có thể chưa hiện lúc kéo 15/10
R["active_15_10_rebuilt"] = {"incl_fr": active_1510_rebuilt, "excl_fr": active_1510_rebuilt_wo_fr,
                             "plus_2_us_seen_17_10": active_1510_rebuilt_wo_fr + 2,
                             "report_15_10_active": 16,
                             "missing_lower_bound": 16 - (active_1510_rebuilt_wo_fr + 2),
                             "missing_if_fr_not_counted": 16 - (active_1510_rebuilt_wo_fr + 2),
                             "missing_if_fr_counted": 16 - (active_1510_rebuilt + 2)}

# in ra
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(R, f, ensure_ascii=False, indent=1, default=str)

def show(k):
    print("##", k)
    print(json.dumps(R[k], ensure_ascii=False, default=str)[:1800])

for k in ("n_ids", "status", "class_counts", "class_vs_collector_label", "ids_active_in_window", "starts_in_window",
          "stops_in_window", "starts_and_stops_in_window", "starts_by_date", "stops_by_date",
          "starts_after_15_10_cut", "starts_on_or_before_15_10", "starts_after_window_by_date",
          "daily_mismatch_vs_collector", "daily_min_max", "country_counts_from_group", "n_countries",
          "country_first_start", "countries_first_start_in_window", "countries_first_start_before_window",
          "countries_not_in_1510_list", "n_eu_payer_ids", "payer_values", "n_ids_with_eu_uk_reach",
          "declared_audience", "reach_top5", "reach_live_vs_collector_changed",
          "reach_sum_by_group_for_ads_started_in_window", "reach_sum_total_ads_started_in_window_raw_not_deduped",
          "n_eu_uk_ads_started_in_window", "n_ads_with_age_gender_breakdown",
          "age_gender_all_eu_uk_ads", "age_gender_ads_started_in_window", "age_gender_eu_ads_only",
          "age_gender_declared_18_65_ads", "age_gender_declared_25_65_ads",
          "age_gender_gb_ads_27_09_start_18_65", "age_gender_gb_ads_21_10_start_25_65",
          "n_creative_files", "creative_family_counts", "creative_old_15_files", "files_with_activity_in_window",
          "files_without_activity_in_window", "duration_new_30_10", "duration_new_30_10_without_pov",
          "duration_en_base", "duration_localized", "duration_sep", "asset_created_estimate_by_family",
          "ids_per_creative_top", "text_scan_by_family", "claim_column_by_family", "ig_followers",
          "short_lived_gb_ads_active_seconds", "after_window_ids", "platforms_in_window_ids",
          "link_live_values", "ai_flag_live_values", "n_live_rows", "dinh_dang", "inactive_total",
          "inactive_with_eu_uk_reach", "ids_without_eu_uk_reach", "ids_without_eu_uk_reach_all_active",
          "ids_without_eu_uk_reach_by_group", "us_ids", "start_21_10_by_group", "us_new_ids_in_window",
          "active_15_10_rebuilt"):
    show(k)
print("OUT", OUT)
