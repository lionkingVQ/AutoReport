#!/usr/bin/env python3
"""Loop Framework — ADAPTER 'google_ads_content' (read-only). PRODUCT-AGNOSTIC.

COLLECT: pull text content + số thật (impr/clicks/cost/conv) per text-asset từ Google Ads
App Campaign, aggregate cả kỳ per (asset × market × slot), trả raw units cho family content.
MEASURE: đo cấp campaign trước/sau ngày áp (ground truth).
"""
import sys, datetime
from pathlib import Path
from collections import defaultdict

_SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_SCRIPTS))
import google_ads_pull as G

SOURCE = "google_ads"


def collect(project, start, end):
    c = G.load_creds()
    at = G.access_token(c)
    account = c["customer_id"].replace("-", "")

    q_txt = "SELECT asset.id, asset.text_asset.text FROM asset WHERE asset.type = 'TEXT'"
    text_by_id = {}
    for r in G.run_query(c, at, account, q_txt):
        d = G.flatten(r)
        aid = str(d.get("asset.id", ""))
        txt = d.get("asset.textAsset.text", "")
        if aid and txt:
            text_by_id[aid] = txt

    q_perf = (
        "SELECT campaign.name, asset.id, ad_group_ad_asset_view.field_type, "
        "metrics.impressions, metrics.clicks, metrics.cost_micros, metrics.conversions "
        "FROM ad_group_ad_asset_view "
        f"WHERE segments.date BETWEEN '{start}' AND '{end}' "
        "AND ad_group_ad_asset_view.field_type IN ('HEADLINE','DESCRIPTION')"
    )
    proj = project.strip().upper() if project else None
    agg = defaultdict(lambda: {"impr": 0.0, "clk": 0.0, "cost": 0.0, "conv": 0.0,
                               "market": "", "field": "", "asset_id": ""})
    for row in G.run_query(c, at, account, q_perf):
        d = G.flatten(row)
        p = G.parse_campaign_name(d.get("campaign.name", ""))
        if proj and p["camp_project"] != proj:
            continue
        aid = str(d.get("asset.id", ""))
        field = d.get("adGroupAdAssetView.fieldType", "")
        a = agg[(aid, p["camp_country"] or "??", field)]
        a["asset_id"], a["market"], a["field"] = aid, p["camp_country"] or "??", field
        a["impr"] += float(d.get("metrics.impressions", 0) or 0)
        a["clk"] += float(d.get("metrics.clicks", 0) or 0)
        a["cost"] += float(d.get("metrics.costMicros", 0) or 0)
        a["conv"] += float(d.get("metrics.conversions", 0) or 0)

    return [{"source": SOURCE, "asset_id": k[0], "market": k[1], "field_type": k[2],
             "text": text_by_id.get(k[0], ""), "impr": v["impr"], "clicks": v["clk"],
             "cost": v["cost"], "conv": v["conv"]} for k, v in agg.items()]


def _agg_window(rows, project, market, d0, d1):
    s = {"impr": 0.0, "clk": 0.0, "cost": 0.0, "conv": 0.0, "days": (d1 - d0).days}
    for d in rows:
        dt = d.get("segments.date")
        if not dt or not (d0.isoformat() <= dt < d1.isoformat()):
            continue
        p = G.parse_campaign_name(d.get("campaign.name", ""))
        if p["camp_project"] != project or (market and p["camp_country"] != market):
            continue
        s["impr"] += float(d.get("metrics.impressions", 0) or 0)
        s["clk"] += float(d.get("metrics.clicks", 0) or 0)
        s["cost"] += float(d.get("metrics.costMicros", 0) or 0)
        s["conv"] += float(d.get("metrics.conversions", 0) or 0)
    s["ctr"] = s["clk"] / s["impr"] * 100 if s["impr"] else 0
    s["cpc_conv"] = s["cost"] / s["conv"] if s["conv"] else 0
    s["conv_day"] = s["conv"] / s["days"] if s["days"] else 0
    return s


def measure(project, applied, window=14, lag=7, market=None):
    a_date = datetime.date.fromisoformat(applied)
    b0 = a_date - datetime.timedelta(days=window)
    a0 = a_date + datetime.timedelta(days=lag)
    a1 = a0 + datetime.timedelta(days=window)
    c = G.load_creds(); at = G.access_token(c); account = c["customer_id"].replace("-", "")
    q = ("SELECT segments.date, campaign.name, metrics.impressions, metrics.clicks, "
         "metrics.cost_micros, metrics.conversions FROM campaign "
         f"WHERE segments.date BETWEEN '{b0}' AND '{a1}'")
    rows = [G.flatten(r) for r in G.run_query(c, at, account, q)]
    b = _agg_window(rows, project, market, b0, a_date)
    a = _agg_window(rows, project, market, a0, a1)

    def d(x, y):
        return f"{(y-x)/x*100:+.1f}%" if x else "n/a"
    scope = project + (f"·{market}" if market else "")
    print(f"MEASURE {scope} | áp {applied} (lag {lag}d, mỗi phía {window}d)")
    print(f"  TRƯỚC {b0}→{a_date}: CTR {b['ctr']:.2f}% | cost/đổi {b['cpc_conv']:,.0f} | conv/ngày {b['conv_day']:.1f}")
    print(f"  SAU   {a0}→{a1}: CTR {a['ctr']:.2f}% | cost/đổi {a['cpc_conv']:,.0f} | conv/ngày {a['conv_day']:.1f}")
    print(f"  DELTA: CTR {d(b['ctr'],a['ctr'])} | cost/đổi {d(b['cpc_conv'],a['cpc_conv'])} (âm=rẻ hơn=tốt) | conv/ngày {d(b['conv_day'],a['conv_day'])}")
    print("  → playbook nói WIN mà cost/đổi KHÔNG giảm → verifier/bài học sai, xem lại.")
    print("  ⚠️ Tín hiệu cấp campaign (còn nhiễu mùa vụ/bid), không phải nhân quả tuyệt đối.")
