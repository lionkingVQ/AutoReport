"""fake_data — dữ liệu CSV GIẢ đúng khuôn file thật cho sản phẩm giả ZZ (+ app anh em YY cùng org giả).

    with fakes.fake_root() as fr:
        sc = fake_data.make_scenario(fr, as_of=date(2026, 6, 20))
        facts = facts.load_facts(bundle, as_of=sc["as_of"])

Ghi qua paths.py (gốc repo = fr.root): daily campaign/adgroup/keyword (kèm một file cũ chồng ngày với số SAI để
thử khử trùng), snapshot cài đặt có ngày, change history (một lần bot sửa + một lần NGƯỜI sửa; tên file theo ngày sự
kiện như puller thật) + sổ độ phủ change history (Portfolio, mục org_id/status OK phủ tới hôm nay), search term,
SOV, ảnh bid portfolio, productPerf iOS (+ Android phải bị lọc), BusMetrics `User Ads` iOS, sổ độ phủ.
Dòng của YY nằm lẫn trong file của ZZ — engine phải lọc sạch.

Vai trò từ khoá (trả về trong dict `keywords`): scale (rẻ, share thấp), repair (CPI > 1,5×KPI), brake (chi 0
install), headroom (share cao, bid/CPT cao), broad_offterm (Broad lạc đề). Search term: harvest (Discovery tốt),
negative (phí), sibling_brand ("yyapp …"). Camp chạm ngân sách: `capped_campaign`.

knobs: drop_snapshot, snapshot_age_days, drop_perf, drop_change_history (bỏ cả file lẫn sổ độ phủ change history),
drop_change_history_file (giữ sổ), change_history_ledger ("ok" | "legacy" = chưa org_id/status | "not_ok" | None = không
sổ), change_history_ledger_age_days, change_history_ledger_depth_days (covered_from lùi bao nhiêu ngày, mặc định 180;
nhỏ = sổ chỉ phủ liền mạch gần đây — lượt kéo bỏ cách), drop_coverage, coverage_ok,
human_edit_entity (keyword id), quality_drop_market + quality_drop ("red"|"amber") [+ quality_drop_new_user: New User
iOS/ngày của thị trường sụt — nhỏ ⇒ ASA chiếm phần lớn user mới], quality_low_volume_market,
overspend (hệ số chi, True = 1,8), bad_cpi, growth, user_ads_factor, yy_rows, currency, stale_file."""
from __future__ import annotations

import csv
import json
import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import paths  # noqa: E402

CODE, SIB = fakes.FAKE_CODE, fakes.FAKE_SIBLING
ORG, ADAM, SIB_ADAM = fakes.FAKE_ORG, fakes.FAKE_ADAM, fakes.FAKE_SIBLING_ADAM
BOT_USER = "777001"
HUMAN_USER = "555001"

# (campaign_id, tên, market, loai_campaign, ngân sách ngày, ctype kỳ vọng)
CAMPAIGNS = [
    ("1001", "M1_ZZ_Brand", "M1", "Brand", 14.0, "BRAND"),
    ("1002", "M1_ZZ_Category", "M1", "Category", 28.5, "GENERIC"),       # chạm ngân sách
    ("1003", "M1_ZZ_Competitor", "M1", "Competitor", 14.0, "COMPETITOR"),
    ("1004", "M1_ZZ_Discovery", "M1", "Discovery", 7.5, "DISCOVERY"),
    ("2001", "M2_ZZ_Brand", "M2", "Brand", 9.5, "BRAND"),
    ("2002", "M2_ZZ_Category", "M2", "", 36.0, "GENERIC"),               # nhãn rỗng → phân loại theo taxonomy
    ("2003", "M2_ZZ_misc", "M2", "Other", 2.0, "UNKNOWN"),               # không phân loại được → máy không đụng
]
# (adgroup_id, campaign_id, tên, search_match)
ADGROUPS = [
    ("10011", "1001", "Brand Exact", False), ("10021", "1002", "Generic Exact", False),
    ("10022", "1002", "Generic Broad", False), ("10031", "1003", "Competitor", False),
    ("10041", "1004", "Discovery", True), ("20011", "2001", "Brand Exact", False),
    ("20021", "2002", "Generic", False), ("20031", "2003", "Misc", False),
]
# (keyword_id, campaign_id, adgroup_id, chữ, match, bid, chi/ngày, CPI (None = 0 install), tap/ngày, impr/ngày, vai trò)
KEYWORDS = [
    ("300001", "1001", "10011", "zzapp", "EXACT", 1.8, 6.0, 1.0, 12, 40, "headroom"),
    ("300002", "1001", "10011", "zzapp dictionary", "EXACT", 0.8, 2.0, 1.0, 5, 20, ""),
    ("300003", "1002", "10021", "learn xx", "EXACT", 1.0, 4.0, 1.0, 8, 60, "scale"),
    ("300004", "1002", "10021", "xx words", "EXACT", 1.5, 7.0, 3.5, 9, 70, "repair"),
    ("300005", "1002", "10021", "xx grammar", "EXACT", 1.2, 1.5, None, 3, 30, "brake"),
    ("300006", "1002", "10021", "xx flashcards", "EXACT", 1.2, 3.6, 1.8, 6, 50, ""),
    ("300007", "1002", "10021", "xx vocab", "EXACT", 1.1, 3.2, 1.6, 6, 45, ""),
    ("300008", "1002", "10022", "xx app", "BROAD", 1.3, 4.4, 2.6, 8, 70, "broad_offterm"),
    ("300009", "1002", "10022", "xx study", "BROAD", 1.2, 4.8, 2.0, 9, 70, ""),
    ("300010", "1003", "10031", "rivalco", "EXACT", 1.6, 5.6, 2.8, 8, 60, ""),
    ("300011", "1003", "10031", "rivalco xx", "BROAD", 1.5, 3.0, 3.0, 5, 40, ""),
    ("300012", "1004", "10041", "xx", "BROAD", 1.0, 2.4, 2.2, 6, 60, ""),
    ("300013", "2001", "20011", "zzapp", "EXACT", 1.0, 4.0, 0.8, 9, 30, ""),
    ("300014", "2001", "20011", "zzapp xx", "EXACT", 0.9, 2.0, 1.0, 4, 20, ""),
    ("300015", "2002", "20021", "learn xx", "EXACT", 1.2, 3.8, 1.9, 7, 50, ""),
    ("300016", "2002", "20021", "xx test", "EXACT", 1.2, 4.2, 2.1, 7, 50, ""),
    ("300017", "2002", "20021", "xx glyph", "BROAD", 1.3, 4.8, 2.4, 8, 60, ""),
    ("300018", "2002", "20021", "xx reader", "EXACT", 1.0, 3.0, 1.5, 6, 40, ""),
    ("300019", "2002", "20021", "xx quiz", "EXACT", 1.0, 3.4, 1.7, 6, 40, ""),
    ("300020", "2002", "20021", "xx lessons", "EXACT", 1.1, 4.0, 2.0, 7, 50, ""),
    ("300021", "2003", "20031", "xx misc", "EXACT", 0.8, 1.0, 2.0, 2, 10, ""),
]
AUTO_ADGROUP = ("1004", "10041", 2.0, 1.6, 5, 50)        # Search Match: chi/ngày, CPI, tap, impr
# (campaign, adgroup, keyword_id, chữ keyword, match, search term, nguồn, chi/ngày, install/ngày, tap/ngày, vai trò)
SEARCH_TERMS = [
    ("1004", "10041", "", "", "", "xx dictionary pro", "AUTO", 0.9, 0.8, 2, "harvest"),
    ("1004", "10041", "", "", "", "yyapp xx", "AUTO", 0.6, 0.3, 1, "sibling_brand"),
    ("1004", "10041", "", "", "", "zz misc", "AUTO", 0.5, 0.1, 1, ""),
    ("1002", "10022", "300008", "xx app", "BROAD", "xx free download", "TARGETED", 1.4, 0.0, 2, "negative"),
    ("1002", "10022", "300008", "xx app", "BROAD", "xx translator", "TARGETED", 1.8, 0.6, 3, ""),
    ("1002", "10022", "300008", "xx app", "BROAD", "xx app", "TARGETED", 1.2, 1.1, 3, ""),
]
YY_CAMPAIGN = ("5001", "M1_YY_Category", "M1", "Category")
YY_ADGROUP = "50011"
YY_KEYWORDS = [("500001", "learn xx", "EXACT", 1.2, "ENABLED"), ("500002", "yyapp", "EXACT", 0.9, "ENABLED"),
               ("500003", "xx words", "EXACT", 1.1, "PAUSED")]


def _w(path: Path, header: list[str], rows: list[dict]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=header, extrasaction="ignore")
        wr.writeheader()
        for r in rows:
            wr.writerow({k: ("" if r.get(k) is None else r.get(k)) for k in header})
    return path


def _int_series(expected: list[float]) -> list[int]:
    """Làm tròn luỹ kế: tổng số nguyên bám sát tổng kỳ vọng."""
    out, cum, prev = [], 0.0, 0
    for e in expected:
        cum += max(0.0, e)
        cur = int(math.floor(cum + 0.5))
        out.append(cur - prev)
        prev = cur
    return out


def make_scenario(fr: Any, *, as_of: date, days: int = 35, **knobs: Any) -> dict:
    lag = 2
    today = as_of + timedelta(days=lag)
    growth = float(knobs.get("growth", 0.015))
    ov = knobs.get("overspend")
    spend_x = 1.8 if ov is True else (float(ov) if ov else 1.0)
    inst_x = spend_x * (0.45 if knobs.get("bad_cpi") else 1.0)
    currency = str(knobs.get("currency", "USD"))
    yy_rows = knobs.get("yy_rows", True)
    dates = [as_of - timedelta(days=days - 1 - i) for i in range(days)]
    start = dates[0]
    capped = "1002"
    cmeta = {c[0]: c for c in CAMPAIGNS}
    agmeta = {a[0]: a for a in ADGROUPS}

    def g(i: int, cid: str) -> float:
        if cid == capped:                                   # phẳng 8 ngày cuối = đúng ngân sách
            return (1 + growth) ** (min(i, days - 8) - (days - 8))
        return (1 + growth) ** (i - (days - 1))

    # ---- chuỗi theo ngày cấp từ khoá (+ Search Match), rồi gộp lên ad group / camp
    kw_rows: list[dict] = []
    ag_acc: dict[tuple, dict] = {}
    for (kid, cid, agid, text, match, bid, sp, cpi, taps, impr, _role) in KEYWORDS:
        exp_i = [(sp * g(i, cid) / cpi) * inst_x if cpi else 0.0 for i in range(days)]
        ins = _int_series(exp_i)
        for i, d in enumerate(dates):
            row = {"date": d.isoformat(), "orgId": ORG, "campaignId": cid, "campaignName": cmeta[cid][1],
                   "adGroupId": agid, "keyword": text, "matchType": match,
                   "impressions": int(round(impr * g(i, cid))), "taps": int(round(taps * g(i, cid))),
                   "installs": ins[i], "spend": round(sp * g(i, cid) * spend_x, 4), "currency": currency,
                   "avgCPT": "", "avgCPA": "", "ttr": "", "conversionRate": ""}
            kw_rows.append(row)
            a = ag_acc.setdefault((d, agid), {"impressions": 0, "taps": 0, "installs": 0, "spend": 0.0})
            for k in ("impressions", "taps", "installs", "spend"):
                a[k] += row[k]
    cid_a, agid_a, sp_a, cpi_a, taps_a, impr_a = AUTO_ADGROUP
    ins_a = _int_series([sp_a * g(i, cid_a) / cpi_a * inst_x for i in range(days)])
    for i, d in enumerate(dates):
        a = ag_acc.setdefault((d, agid_a), {"impressions": 0, "taps": 0, "installs": 0, "spend": 0.0})
        a["impressions"] += int(round(impr_a * g(i, cid_a)))
        a["taps"] += int(round(taps_a * g(i, cid_a)))
        a["installs"] += ins_a[i]
        a["spend"] += round(sp_a * g(i, cid_a) * spend_x, 4)
    ag_rows, camp_acc = [], {}
    for (d, agid), v in sorted(ag_acc.items()):
        ag = agmeta[agid]
        c = cmeta[ag[1]]
        ag_rows.append({"date": d.isoformat(), "campaignId": c[0], "campaignName": c[1], "adGroupId": agid,
                        "adGroupName": ag[2], "market": c[2], "loai_campaign": c[3], **v,
                        "spend": round(v["spend"], 4), "currency": currency})
        ca = camp_acc.setdefault((d, c[0]), {"impressions": 0, "taps": 0, "installs": 0, "spend": 0.0})
        for k in ("impressions", "taps", "installs", "spend"):
            ca[k] += v[k]
    camp_rows = []
    for (d, cid), v in sorted(camp_acc.items()):
        c = cmeta[cid]
        camp_rows.append({"date": d.isoformat(), "campaignId": cid, "campaignName": c[1], "adamId": ADAM,
                          "market": c[2], "loai_campaign": c[3], **v, "spend": round(v["spend"], 4),
                          "currency": currency})
    if yy_rows:                                   # app anh em lẫn trong file của ZZ → phải bị lọc
        for d in dates:
            camp_rows.append({"date": d.isoformat(), "campaignId": YY_CAMPAIGN[0], "campaignName": YY_CAMPAIGN[1],
                              "adamId": SIB_ADAM, "market": "M1", "loai_campaign": "Category", "impressions": 99,
                              "taps": 9, "installs": 5, "spend": 777.0, "currency": currency})
            ag_rows.append({"date": d.isoformat(), "campaignId": YY_CAMPAIGN[0], "campaignName": YY_CAMPAIGN[1],
                            "adGroupId": YY_ADGROUP, "adGroupName": "YY", "market": "M1",
                            "loai_campaign": "Category", "impressions": 99, "taps": 9, "installs": 5,
                            "spend": 777.0, "currency": currency})
            kw_rows.append({"date": d.isoformat(), "orgId": ORG, "campaignId": YY_CAMPAIGN[0],
                            "campaignName": YY_CAMPAIGN[1], "adGroupId": YY_ADGROUP, "keyword": "learn xx",
                            "matchType": "EXACT", "impressions": 99, "taps": 9, "installs": 5, "spend": 777.0,
                            "currency": currency})

    cdir = paths.cleaned_dir(CODE)
    camp_h = ["date", "campaignId", "campaignName", "adamId", "market", "loai_campaign", "impressions", "taps",
              "installs", "spend", "currency", "tapInstalls", "viewInstalls", "tapNewDownloads", "tapRedownloads",
              "totalNewDownloads", "totalRedownloads"]
    ag_h = ["date", "campaignId", "campaignName", "adGroupId", "adGroupName", "market", "loai_campaign",
            "impressions", "taps", "installs", "spend", "currency", "tapInstalls", "viewInstalls", "tapNewDownloads",
            "tapRedownloads", "totalNewDownloads", "totalRedownloads"]
    kw_h = ["date", "orgId", "campaignId", "campaignName", "adGroupId", "keyword", "matchType", "impressions", "taps",
            "installs", "spend", "currency", "avgCPT", "avgCPA", "ttr", "conversionRate"]
    s, e = start.isoformat(), as_of.isoformat()
    files: dict[str, Any] = {}
    files["campaign"] = _w(cdir / f"asa_campaign_daily_usd_{CODE}_{s}_{e}.csv", camp_h, camp_rows)
    files["adgroup"] = _w(cdir / f"asa_adgroup_daily_usd_{CODE}_{s}_{e}.csv", ag_h, ag_rows)
    files["keyword"] = _w(cdir / f"asa_api_keywords_{CODE}_{s}_{e}.csv", kw_h, kw_rows)
    if knobs.get("stale_file", True):              # file cũ chồng ngày, số SAI ×10 → khử trùng phải bỏ
        old_end = as_of - timedelta(days=3)

        def stale(rows: list[dict]) -> list[dict]:
            return [{**r, "spend": round(float(r["spend"]) * 10, 4)} for r in rows if r["date"] <= old_end.isoformat()]
        _w(cdir / f"asa_campaign_daily_usd_{CODE}_{s}_{old_end.isoformat()}.csv", camp_h, stale(camp_rows))
        _w(cdir / f"asa_adgroup_daily_usd_{CODE}_{s}_{old_end.isoformat()}.csv", ag_h, stale(ag_rows))
        _w(cdir / f"asa_api_keywords_{CODE}_{s}_{old_end.isoformat()}.csv", kw_h, stale(kw_rows))

    # ---- snapshot cài đặt (ZZ + 1 camp YY phải bị lọc) + snapshot của YY
    from asa_autopilot import facts as F
    tax = F.taxonomy_for(CODE)
    snap_rows: list[dict] = []
    for cid, name, mkt, label, budget, _ct in CAMPAIGNS:
        snap_rows.append({"level": "campaign", "campaign_id": cid, "name": name, "status": "ENABLED",
                          "serving_status": "RUNNING", "daily_budget": round(budget * spend_x, 2),
                          "currency": currency, "adam_id": ADAM, "countries": mkt, "market": mkt,
                          "ctype": F.ctype_of(label, name, tax).value, "deleted": "False"})
    for agid, cid, name, sm in ADGROUPS:
        c = cmeta[cid]
        snap_rows.append({"level": "adgroup", "campaign_id": cid, "adgroup_id": agid, "name": name,
                          "status": "ENABLED", "serving_status": "RUNNING", "default_bid": 1.0, "cpa_goal": "",
                          "search_match": str(sm), "currency": currency, "market": c[2], "deleted": "False"})
    for (kid, cid, agid, text, match, bid, *_r) in KEYWORDS:
        snap_rows.append({"level": "keyword", "campaign_id": cid, "adgroup_id": agid, "keyword_id": kid,
                          "name": text, "keyword": text, "match_type": match, "status": "ENABLED", "bid": bid,
                          "currency": currency, "market": cmeta[cid][2], "deleted": "False"})
    snap_rows.append({"level": "negative", "campaign_id": "1004", "adgroup_id": "10041", "keyword_id": "390001",
                      "name": "xx pdf", "keyword": "xx pdf", "match_type": "EXACT", "status": "ENABLED",
                      "market": "M1", "deleted": "False"})
    snap_rows.append({"level": "campaign", "campaign_id": YY_CAMPAIGN[0], "name": YY_CAMPAIGN[1],
                      "status": "ENABLED", "daily_budget": 50, "currency": currency, "adam_id": SIB_ADAM,
                      "countries": "M1", "market": "M1", "ctype": "GENERIC"})
    snap_rows.append({"level": "keyword", "campaign_id": YY_CAMPAIGN[0], "adgroup_id": YY_ADGROUP,
                      "keyword_id": "500001", "keyword": "learn xx", "match_type": "EXACT", "status": "ENABLED",
                      "bid": 1.2, "currency": currency})
    snap_day = today - timedelta(days=int(knobs.get("snapshot_age_days", 0)))
    if not knobs.get("drop_snapshot"):
        files["snapshot"] = _w(paths.snapshot_path(CODE, snap_day), F.SNAPSHOT_COLUMNS, snap_rows)
    yy_snap = [{"level": "campaign", "campaign_id": YY_CAMPAIGN[0], "name": YY_CAMPAIGN[1], "status": "ENABLED",
                "daily_budget": 50, "currency": "USD", "adam_id": SIB_ADAM, "countries": "M1", "market": "M1",
                "ctype": "GENERIC"}]
    for kid, text, match, bid, st in YY_KEYWORDS:
        yy_snap.append({"level": "keyword", "campaign_id": YY_CAMPAIGN[0], "adgroup_id": YY_ADGROUP,
                        "keyword_id": kid, "name": text, "keyword": text, "match_type": match, "status": st,
                        "bid": bid, "currency": "USD", "market": "M1"})
    files["yy_snapshot"] = _w(paths.snapshot_path(SIB, today), F.SNAPSHOT_COLUMNS, yy_snap)

    # ---- ảnh bid portfolio (ZZ + YY)
    bids_h = ["app_code", "adamId", "market", "campaignId", "campaignName", "campaignStatus", "dailyBudget",
              "adGroupId", "adGroupName", "adGroupStatus", "adGroupServingStatus", "defaultBid", "cpaGoal",
              "adGroupBiddingStrategy", "pricingModel", "automatedKeywordsOptIn", "keywordId", "keyword", "matchType",
              "keywordStatus", "keywordBid", "keywordModified"]
    bids = []
    for (kid, cid, agid, text, match, bid, *_r) in KEYWORDS:
        c, ag = cmeta[cid], agmeta[agid]
        bids.append({"app_code": CODE, "adamId": ADAM, "market": c[2], "campaignId": cid, "campaignName": c[1],
                     "campaignStatus": "ENABLED", "dailyBudget": round(c[4] * spend_x, 2), "adGroupId": agid,
                     "adGroupName": ag[2], "adGroupStatus": "ENABLED", "adGroupServingStatus": "RUNNING",
                     "defaultBid": 1.0, "cpaGoal": "", "adGroupBiddingStrategy": "MANUAL_CPT", "pricingModel": "CPC",
                     "automatedKeywordsOptIn": str(ag[3]), "keywordId": kid, "keyword": text, "matchType": match,
                     "keywordStatus": "ACTIVE", "keywordBid": bid, "keywordModified": f"{start.isoformat()}T00:00:00"})
    for kid, text, match, bid, st in YY_KEYWORDS:
        bids.append({"app_code": SIB, "adamId": SIB_ADAM, "market": "M1", "campaignId": YY_CAMPAIGN[0],
                     "campaignName": YY_CAMPAIGN[1], "campaignStatus": "ENABLED", "dailyBudget": 50,
                     "adGroupId": YY_ADGROUP, "adGroupName": "YY", "adGroupStatus": "ENABLED",
                     "keywordId": kid, "keyword": text, "matchType": match,
                     "keywordStatus": "ACTIVE" if st == "ENABLED" else "PAUSED", "keywordBid": bid})
    pf = paths.portfolio_raw_dir()
    files["bids"] = _w(pf / f"asa_pf_bids_{CODE}_{SIB}.csv", bids_h, bids)

    # ---- search term (ZZ + 1 dòng YY)
    st_h = ["period_start", "app_code", "adamId", "market", "campaignId", "campaignName", "adGroupId", "adGroupName",
            "keywordId", "keyword", "matchType", "bidAmount", "keywordStatus", "searchTermText", "searchTermSource",
            "impressions", "taps", "ttr", "localSpend", "avgCPT", "avgCPM", "tapInstalls", "viewInstalls",
            "totalInstalls", "tapNewDownloads", "tapRedownloads", "totalNewDownloads", "totalRedownloads",
            "tapInstallRate", "totalInstallRate", "tapInstallCPI", "totalAvgCPI", "currency"]
    st_rows = []
    for (cid, agid, kid, kwt, match, term, src, sp, ins, taps, _role) in SEARCH_TERMS:
        c = cmeta[cid]
        ints = _int_series([ins * inst_x] * days)
        for i, d in enumerate(dates):
            st_rows.append({"period_start": d.isoformat(), "app_code": CODE, "adamId": ADAM, "market": c[2],
                            "campaignId": cid, "campaignName": c[1], "adGroupId": agid,
                            "adGroupName": agmeta[agid][2], "keywordId": kid, "keyword": kwt, "matchType": match,
                            "searchTermText": term, "searchTermSource": src, "impressions": taps * 8, "taps": taps,
                            "localSpend": round(sp * spend_x, 4), "totalInstalls": ints[i],
                            "tapInstalls": ints[i], "currency": currency})
    if yy_rows:
        for d in dates:
            st_rows.append({"period_start": d.isoformat(), "app_code": SIB, "adamId": SIB_ADAM, "market": "M1",
                            "campaignId": YY_CAMPAIGN[0], "campaignName": YY_CAMPAIGN[1], "adGroupId": YY_ADGROUP,
                            "keywordId": "500001", "keyword": "learn xx", "matchType": "EXACT",
                            "searchTermText": "learn xx", "searchTermSource": "TARGETED", "impressions": 50,
                            "taps": 5, "localSpend": 555.0, "totalInstalls": 3, "currency": currency})
    files["searchterms"] = _w(pf / f"asa_pf_searchterms_{CODE}_{SIB}_{s}_{e}.csv", st_h, st_rows)

    # ---- SOV theo tuần
    sov_h = ["date", "adamId", "app_code", "appName", "countryOrRegion", "searchTerm", "searchPopularity",
             "lowImpressionShare", "highImpressionShare", "rank"]
    sov_rows = []
    for w in range(0, days, 7):
        d = (as_of - timedelta(days=w)).isoformat()
        for mkt, term, lo, hi, pop in (("M1", "zzapp", 0.85, 1.0, 3), ("M1", "learn xx", 0.1, 0.3, 4),
                                        ("M1", "xx words", 0.3, 0.5, 4), ("M2", "zzapp", 0.8, 0.9, 3),
                                        ("M2", "learn xx", 0.2, 0.4, 3)):
            sov_rows.append({"date": d, "adamId": ADAM, "app_code": CODE, "appName": "Synthetic ZZ",
                             "countryOrRegion": mkt, "searchTerm": term, "searchPopularity": pop,
                             "lowImpressionShare": lo, "highImpressionShare": hi, "rank": 1})
        if yy_rows:
            sov_rows.append({"date": d, "adamId": SIB_ADAM, "app_code": SIB, "appName": "Synthetic YY",
                             "countryOrRegion": "M1", "searchTerm": "yyapp", "searchPopularity": 2,
                             "lowImpressionShare": 0.9, "highImpressionShare": 1.0, "rank": 1})
    files["sov"] = _w(pf / f"asa_pf_sov_{CODE}_{SIB}_{s}_{e}.csv", sov_h, sov_rows)

    # ---- change history: bot sửa + NGƯỜI sửa + dòng YY
    he_kid = str(knobs.get("human_edit_entity", "300004"))
    kmeta = {k[0]: k for k in KEYWORDS}
    hk = kmeta[he_kid]
    ch_h = ["event_ts_utc", "event_date", "ad_account_id", "product", "map_basis", "user_type", "modified_by",
            "transaction_id", "event_type", "entity_type", "entity_id", "campaign_id", "campaign_name", "ad_group_id",
            "adam_id", "entity_name", "match_type", "field", "old_value", "new_value", "snap_status", "snap_bid",
            "detail_id"]
    bot_ts = datetime.combine(as_of - timedelta(days=5), datetime.min.time(), tzinfo=timezone.utc) + timedelta(hours=3)
    hum_ts = datetime.combine(as_of - timedelta(days=3), datetime.min.time(), tzinfo=timezone.utc) + timedelta(hours=4)
    ch_rows = [
        {"event_ts_utc": bot_ts.strftime("%Y-%m-%dT%H:%M:%S.000"), "event_date": bot_ts.date().isoformat(),
         "ad_account_id": ORG, "product": CODE, "map_basis": "adam", "user_type": "CUSTOMER",
         "modified_by": BOT_USER, "transaction_id": "tx-bot-1", "event_type": "UPDATE", "entity_type": "Keyword",
         "entity_id": "300003", "campaign_id": "1002", "campaign_name": "M1_ZZ_Category", "ad_group_id": "10021",
         "adam_id": ADAM, "entity_name": "learn xx", "match_type": "EXACT", "field": "bid.amount",
         "old_value": "0.9", "new_value": "1.0", "detail_id": "Keyword.300003.tx-bot-1"},
        {"event_ts_utc": hum_ts.strftime("%Y-%m-%dT%H:%M:%S.000"), "event_date": hum_ts.date().isoformat(),
         "ad_account_id": ORG, "product": CODE, "map_basis": "adam", "user_type": "CUSTOMER",
         "modified_by": HUMAN_USER, "transaction_id": "tx-hum-1", "event_type": "UPDATE", "entity_type": "Keyword",
         "entity_id": he_kid, "campaign_id": hk[1], "campaign_name": cmeta[hk[1]][1], "ad_group_id": hk[2],
         "adam_id": ADAM, "entity_name": hk[3], "match_type": hk[4], "field": "bid.amount",
         "old_value": str(round(hk[5] + 0.1, 2)), "new_value": str(hk[5]), "detail_id": f"Keyword.{he_kid}.tx-hum-1"},
    ]
    if yy_rows:
        ch_rows.append({"event_ts_utc": hum_ts.strftime("%Y-%m-%dT%H:%M:%S.000"),
                        "event_date": hum_ts.date().isoformat(), "ad_account_id": ORG, "product": SIB,
                        "map_basis": "adam", "user_type": "CUSTOMER", "modified_by": HUMAN_USER,
                        "transaction_id": "tx-yy-1", "event_type": "UPDATE", "entity_type": "Keyword",
                        "entity_id": "500001", "campaign_id": YY_CAMPAIGN[0], "campaign_name": YY_CAMPAIGN[1],
                        "ad_group_id": YY_ADGROUP, "adam_id": SIB_ADAM, "entity_name": "learn xx",
                        "field": "bid.amount", "old_value": "1.0", "new_value": "1.2",
                        "detail_id": "Keyword.500001.tx-yy-1"})
    # Tên file như puller thật: khoảng NGÀY SỰ KIỆN của các dòng (không phải cửa sổ đã kéo) → thay đổi cuối ở as_of-3,
    # tức tài khoản "yên" 5 ngày tới hôm nay: chỉ sổ độ phủ chứng minh được lượt kéo đã phủ tới hôm nay.
    if not knobs.get("drop_change_history") and not knobs.get("drop_change_history_file"):
        ev = sorted(r["event_date"] for r in ch_rows)
        files["change_history"] = _w(paths.asa_raw_dir(CODE) / f"asa_change_history_{ORG}_{CODE}_{ev[0]}_{ev[-1]}.csv",
                                     ch_h, ch_rows)
    led_mode = knobs.get("change_history_ledger", "ok")
    if not knobs.get("drop_change_history") and led_mode:
        cov_to = today - timedelta(days=int(knobs.get("change_history_ledger_age_days", 0)))
        depth = int(knobs.get("change_history_ledger_depth_days", 180))
        entry: dict[str, Any] = {"covered_from": (today - timedelta(days=depth)).isoformat(),
                                 "covered_to": cov_to.isoformat(), "last_run": f"{cov_to.isoformat()}T03:00:00+00:00",
                                 "entity_changes_in_window": {"Keyword": len(ch_rows)}, "rows_written": {},
                                 "note": "sổ độ phủ change history GIẢ"}
        if led_mode != "legacy":                     # legacy = mục do puller cũ ghi: chưa có org_id/status
            entry = {"org_id": ORG, "status": "OK" if led_mode == "ok" else "GAP", **entry}
        lp = paths.change_history_ledger()
        lp.parent.mkdir(parents=True, exist_ok=True)
        lp.write_text(json.dumps({ORG: entry}, ensure_ascii=False, indent=1), encoding="utf-8")
        files["change_history_ledger"] = lp
    ctl_p = paths.control_path(CODE)
    ctl = json.loads(ctl_p.read_text(encoding="utf-8"))
    ctl["bot_user_ids"] = [BOT_USER]
    ctl_p.write_text(json.dumps(ctl, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---- productPerf iOS (+ Android phải bị lọc)
    drop_mkt = knobs.get("quality_drop_market")
    severity = str(knobs.get("quality_drop", "red")).lower()
    low_mkt = knobs.get("quality_low_volume_market")
    perf_h = ["Date", "Market", "Platform", "R1 Rate1", "R7 Rate1", "R30 Rate1", "New User1", "DAU1", "WAU1", "MAU1",
              "DAU/WAU1", "DAU/MAU1", "Duration/AU", "Session/AU1", "Onboarding CR1", "All User1"]
    if not knobs.get("drop_perf"):
        p_start = as_of - timedelta(days=130)
        by_year: dict[int, list[dict]] = {}
        n = 0
        d = p_start
        while d <= as_of:
            for mkt in fakes.MARKETS:
                r1 = 0.30 + 0.004 * math.sin(n * 1.7 + (0 if mkt == "M1" else 1))
                if drop_mkt == mkt and (as_of - d).days < 14:
                    r1 = 0.21 if severity == "red" else 0.26   # tuần cohort 7 ngày: 0,26 → z ≈ −2,2 (AMBER, không RED)
                nu = 20.0 if low_mkt == mkt else 150.0
                if drop_mkt == mkt and knobs.get("quality_drop_new_user"):
                    nu = float(knobs["quality_drop_new_user"])   # ít user mới ⇒ ASA chiếm phần lớn ⇒ R1 tụt quy được cho ASA
                by_year.setdefault(d.year, []).append({"Date": d.isoformat(), "Market": mkt, "Platform": "iOS",
                                                       "R1 Rate1": round(r1, 5), "New User1": nu})
                by_year[d.year].append({"Date": d.isoformat(), "Market": mkt, "Platform": "Android",
                                        "R1 Rate1": 0.05, "New User1": 900.0})
            d += timedelta(days=1)
            n += 1
        for y, rows in by_year.items():
            files[f"perf_{y}"] = _w(paths.perf_dir(CODE, y) / f"{paths.file_prefix(CODE)}productPerf_daily_{y}.csv",
                                    perf_h, rows)

    # ---- BusMetrics User Ads iOS (= install ASA × hệ số)
    ua_x = float(knobs.get("user_ads_factor", 1.0))
    mk_inst: dict[tuple, float] = {}
    for r in camp_rows:
        if r["adamId"] != ADAM:
            continue
        mk_inst[(r["date"], r["market"])] = mk_inst.get((r["date"], r["market"]), 0) + r["installs"]
    by_file: dict[tuple, list[dict]] = {}
    for (ds, mkt), v in sorted(mk_inst.items()):
        dd = date.fromisoformat(ds)
        by_file.setdefault((mkt, dd.year, (dd.month - 1) // 3 + 1), []).append(
            {"Date": ds, "User Ads": round(v * ua_x, 1), "User Organic": 50, "Re": 0})
    for (mkt, y, q), rows in by_file.items():
        _w(paths.busmetrics_dir(CODE, y) / f"{paths.file_prefix(CODE)}busMetrics_{mkt}_iOS_Q{q}_{y}.csv",
           ["Date", "Re", "User Ads", "User Organic"], rows)

    # ---- sổ độ phủ
    if not knobs.get("drop_coverage"):
        cov = {"_doc": "sổ độ phủ GIẢ", CODE: {"asa": {
            "channel": "asa", "project": CODE, "window": {"start": s, "end": e},
            "status": "OK" if knobs.get("coverage_ok", True) else "GAP", "currency": currency,
            "days_missing": 0 if knobs.get("coverage_ok", True) else 2, "reportable": True}}}
        cf = paths.coverage_file(CODE)
        cf.parent.mkdir(parents=True, exist_ok=True)
        cf.write_text(json.dumps(cov, ensure_ascii=False, indent=1), encoding="utf-8")

    from asa_autopilot.model import EntityKind as K, EntityRef as R
    roles = {k[10]: k[0] for k in KEYWORDS if k[10]}
    kw_key = {k[0]: R(K.KEYWORD, k[1], k[2], k[0]).key() for k in KEYWORDS}
    return {
        "as_of": as_of, "today": today, "start": start, "days": days, "org": ORG, "adam": ADAM,
        "campaigns": {c[0]: {"name": c[1], "market": c[2], "label": c[3], "budget": round(c[4] * spend_x, 2),
                             "ctype": c[5]} for c in CAMPAIGNS},
        "keywords": roles, "keyword_keys": kw_key,
        "search_terms": {t[10]: t[5] for t in SEARCH_TERMS if t[10]},
        "capped_campaign": capped, "yy_campaign": YY_CAMPAIGN[0], "yy_keywords": [k[1] for k in YY_KEYWORDS],
        "human_edit": {"keyword_id": he_kid, "entity_key": kw_key[he_kid], "field": M.Field.BID.value,
                       "ts": hum_ts, "modified_by": HUMAN_USER},
        "bot_user": BOT_USER, "snapshot_date": None if knobs.get("drop_snapshot") else snap_day,
        "spend_x": spend_x, "files": {k: str(v) for k, v in files.items()},
    }
