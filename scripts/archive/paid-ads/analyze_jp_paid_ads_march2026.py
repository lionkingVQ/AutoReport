"""
JP Paid Ads March 2026 — Campaign-level analysis for UA Paid Ads Audit
"""
import csv
import re
import sys
import io
from collections import defaultdict
from datetime import datetime

# Force UTF-8 output
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

CSV_PATH = r"d:\eUp\Mazii\mazii-strategy\Raw Data\_filtered\paid_ads_2026-03.csv"

# -------------------------------------------------------------------
# 1. Load & filter JP rows
# -------------------------------------------------------------------
rows = []
with open(CSV_PATH, encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for r in reader:
        if r.get("market") == "JP" or r.get("country_code") == "JP":
            # parse numerics
            for col in ["spend", "impression", "click", "conversion", "cpm", "cpc", "cpi", "ctr", "cr"]:
                val = r.get(col, "")
                try:
                    r[col] = float(val) if val else 0.0
                except ValueError:
                    r[col] = 0.0
            rows.append(r)

print(f"Total JP rows loaded: {len(rows)}")
print(f"Date range: {min(r['date'] for r in rows)} ~ {max(r['date'] for r in rows)}")
channels = sorted(set(r["channel"] for r in rows))
print(f"Channels: {channels}")
print()

# -------------------------------------------------------------------
# Helper: format numbers
# -------------------------------------------------------------------
def fmt(n, decimals=0):
    if n == 0:
        return "0"
    if decimals == 0:
        return f"{n:,.0f}"
    return f"{n:,.{decimals}f}"

def fmt_pct(n, decimals=2):
    return f"{n:.{decimals}f}%"

def safe_div(a, b):
    return a / b if b else 0

def print_table(headers, table_rows, col_widths=None):
    """Print a formatted table."""
    if not col_widths:
        col_widths = []
        for i, h in enumerate(headers):
            w = len(str(h))
            for row in table_rows:
                w = max(w, len(str(row[i])) if i < len(row) else 0)
            col_widths.append(w + 2)

    # header
    header_line = ""
    for i, h in enumerate(headers):
        header_line += str(h).ljust(col_widths[i])
    print(header_line)
    print("-" * sum(col_widths))

    for row in table_rows:
        line = ""
        for i, cell in enumerate(row):
            if i < len(col_widths):
                line += str(cell).ljust(col_widths[i])
        print(line)

# -------------------------------------------------------------------
# Helper: classify ASA campaign type
# -------------------------------------------------------------------
def classify_asa(name):
    n = name.lower()
    if "brand" in n:
        return "Brand"
    if "competitor" in n or "comp" in n:
        return "Competitor"
    if "jlpt" in n:
        return "JLPT"
    if "disco" in n or "discovery" in n:
        return "Discovery"
    if "category" in n or "catego" in n:
        return "Category"
    return "Other"

def classify_google(name):
    n = name.lower()
    if "english" in n or "(english)" in n:
        return "English Learner"
    if "jlpt" in n:
        return "JLPT"
    if "install" in n:
        return "Install (Generic)"
    return "Other"

def classify_facebook(name):
    n = name.lower()
    if "tương tác" in n or "tuong tac" in n:
        return "Engagement"
    if "sale" in n:
        return "Sale Promotion"
    if "install" in n and "ios" in n:
        return "Install iOS"
    if "install" in n and ("and" in n or "adr" in n):
        return "Install Android"
    if "install" in n:
        return "Install (Generic)"
    if "tiếp cận" in n or "reach" in n:
        return "Reach"
    return "Other"

# -------------------------------------------------------------------
# Aggregate helper
# -------------------------------------------------------------------
def agg_rows(row_list):
    """Aggregate a list of rows into totals."""
    spend = sum(r["spend"] for r in row_list)
    impression = sum(r["impression"] for r in row_list)
    click = sum(r["click"] for r in row_list)
    conversion = sum(r["conversion"] for r in row_list)
    cpi = safe_div(spend, conversion) if conversion else 0
    ctr = safe_div(click, impression) * 100 if impression else 0
    cr = safe_div(conversion, click) * 100 if click else 0
    return {
        "spend": spend,
        "impression": impression,
        "click": click,
        "conversion": conversion,
        "cpi": cpi,
        "ctr": ctr,
        "cr": cr
    }

# -------------------------------------------------------------------
# 2. ASA Campaign Detail
# -------------------------------------------------------------------
print("=" * 100)
print("1. ASA CAMPAIGN DETAIL — JP March 2026")
print("=" * 100)

asa_rows = [r for r in rows if r["channel"] == "apple search ads"]
print(f"\nTotal ASA rows: {len(asa_rows)}")

# Group by campaign
asa_by_campaign = defaultdict(list)
for r in asa_rows:
    asa_by_campaign[r["campaign_name"]].append(r)

# Campaign detail
print("\n--- Per Campaign ---")
headers = ["Campaign", "Type", "Spend (¥)", "Impression", "Click", "Conv", "CPI (¥)", "CTR", "CR"]
table = []
for camp_name in sorted(asa_by_campaign.keys()):
    agg = agg_rows(asa_by_campaign[camp_name])
    ctype = classify_asa(camp_name)
    table.append([
        camp_name[:55],
        ctype,
        fmt(agg["spend"]),
        fmt(agg["impression"]),
        fmt(agg["click"]),
        fmt(agg["conversion"]),
        fmt(agg["cpi"]),
        fmt_pct(agg["ctr"]),
        fmt_pct(agg["cr"])
    ])

print_table(headers, table, [57, 12, 14, 12, 10, 10, 12, 10, 10])

# Group by type
print("\n--- ASA by Campaign Type ---")
asa_by_type = defaultdict(list)
for r in asa_rows:
    asa_by_type[classify_asa(r["campaign_name"])].append(r)

headers_type = ["Type", "Spend (¥)", "% Spend", "Impression", "Click", "Conv", "CPI (¥)", "CTR", "CR"]
total_asa_spend = sum(r["spend"] for r in asa_rows)
table_type = []
for ctype in ["Brand", "Category", "JLPT", "Discovery", "Competitor", "Other"]:
    if ctype in asa_by_type:
        agg = agg_rows(asa_by_type[ctype])
        pct = safe_div(agg["spend"], total_asa_spend) * 100
        table_type.append([
            ctype,
            fmt(agg["spend"]),
            fmt_pct(pct, 1),
            fmt(agg["impression"]),
            fmt(agg["click"]),
            fmt(agg["conversion"]),
            fmt(agg["cpi"]),
            fmt_pct(agg["ctr"]),
            fmt_pct(agg["cr"])
        ])

# Total row
agg_total = agg_rows(asa_rows)
table_type.append([
    "TOTAL",
    fmt(agg_total["spend"]),
    "100.0%",
    fmt(agg_total["impression"]),
    fmt(agg_total["click"]),
    fmt(agg_total["conversion"]),
    fmt(agg_total["cpi"]),
    fmt_pct(agg_total["ctr"]),
    fmt_pct(agg_total["cr"])
])
print_table(headers_type, table_type, [14, 16, 10, 12, 10, 10, 12, 10, 10])

# -------------------------------------------------------------------
# 3. Google Ads Campaign Detail
# -------------------------------------------------------------------
print("\n" + "=" * 100)
print("2. GOOGLE ADS CAMPAIGN DETAIL — JP March 2026")
print("=" * 100)

gg_rows = [r for r in rows if r["channel"] == "google ads"]
print(f"\nTotal Google Ads rows: {len(gg_rows)}")

# Group by campaign
gg_by_campaign = defaultdict(list)
for r in gg_rows:
    gg_by_campaign[r["campaign_name"]].append(r)

print("\n--- Per Campaign ---")
headers = ["Campaign", "Type", "Spend (¥)", "Impression", "Click", "Conv", "CPI (¥)", "CTR", "CR"]
table = []
for camp_name in sorted(gg_by_campaign.keys()):
    agg = agg_rows(gg_by_campaign[camp_name])
    ctype = classify_google(camp_name)
    table.append([
        camp_name[:55],
        ctype,
        fmt(agg["spend"]),
        fmt(agg["impression"]),
        fmt(agg["click"]),
        fmt(agg["conversion"]),
        fmt(agg["cpi"]),
        fmt_pct(agg["ctr"]),
        fmt_pct(agg["cr"])
    ])

print_table(headers, table, [57, 18, 14, 12, 10, 10, 12, 10, 10])

# Group by type
print("\n--- Google Ads by Campaign Type ---")
gg_by_type = defaultdict(list)
for r in gg_rows:
    gg_by_type[classify_google(r["campaign_name"])].append(r)

total_gg_spend = sum(r["spend"] for r in gg_rows)
table_type = []
for ctype in sorted(gg_by_type.keys()):
    agg = agg_rows(gg_by_type[ctype])
    pct = safe_div(agg["spend"], total_gg_spend) * 100
    table_type.append([
        ctype,
        fmt(agg["spend"]),
        fmt_pct(pct, 1),
        fmt(agg["impression"]),
        fmt(agg["click"]),
        fmt(agg["conversion"]),
        fmt(agg["cpi"]),
        fmt_pct(agg["ctr"]),
        fmt_pct(agg["cr"])
    ])

agg_total_gg = agg_rows(gg_rows)
table_type.append([
    "TOTAL",
    fmt(agg_total_gg["spend"]),
    "100.0%",
    fmt(agg_total_gg["impression"]),
    fmt(agg_total_gg["click"]),
    fmt(agg_total_gg["conversion"]),
    fmt(agg_total_gg["cpi"]),
    fmt_pct(agg_total_gg["ctr"]),
    fmt_pct(agg_total_gg["cr"])
])
print_table(headers_type, table_type, [20, 16, 10, 12, 10, 10, 12, 10, 10])

# -------------------------------------------------------------------
# 3b. Google Ads — Adgroup detail
# -------------------------------------------------------------------
print("\n--- Google Ads Adgroup Detail ---")
gg_by_camp_adgroup = defaultdict(list)
for r in gg_rows:
    key = (r["campaign_name"], r["adgroup_name"])
    gg_by_camp_adgroup[key].append(r)

headers_ag = ["Campaign", "Adgroup", "Spend (¥)", "Impr", "Click", "Conv", "CPI (¥)", "CTR", "CR"]
table_ag = []
for (camp, adg) in sorted(gg_by_camp_adgroup.keys()):
    agg = agg_rows(gg_by_camp_adgroup[(camp, adg)])
    table_ag.append([
        camp[:40],
        adg[:35],
        fmt(agg["spend"]),
        fmt(agg["impression"]),
        fmt(agg["click"]),
        fmt(agg["conversion"]),
        fmt(agg["cpi"]),
        fmt_pct(agg["ctr"]),
        fmt_pct(agg["cr"])
    ])
print_table(headers_ag, table_ag, [42, 37, 14, 10, 10, 10, 12, 10, 10])

# -------------------------------------------------------------------
# 4. Facebook Ads Campaign Detail
# -------------------------------------------------------------------
print("\n" + "=" * 100)
print("3. FACEBOOK ADS CAMPAIGN DETAIL — JP March 2026")
print("=" * 100)

fb_rows = [r for r in rows if r["channel"] == "facebook ads"]
print(f"\nTotal Facebook Ads rows: {len(fb_rows)}")

# Separate install vs non-install
fb_install = [r for r in fb_rows if r.get("type") == "install"]
fb_non_install = [r for r in fb_rows if r.get("type") != "install"]

print(f"  - Install rows: {len(fb_install)}")
print(f"  - Non-install rows: {len(fb_non_install)}")

# Group by campaign
fb_by_campaign = defaultdict(list)
for r in fb_rows:
    fb_by_campaign[r["campaign_name"]].append(r)

print("\n--- Per Campaign (ALL types) ---")
headers = ["Campaign", "Type", "CampType", "Spend (¥)", "Impr", "Click", "Conv", "CPI (¥)", "CTR", "CR"]
table = []
for camp_name in sorted(fb_by_campaign.keys()):
    camp_rows = fb_by_campaign[camp_name]
    agg = agg_rows(camp_rows)
    ad_types = set(r.get("type", "") for r in camp_rows)
    ctype = classify_facebook(camp_name)
    table.append([
        camp_name[:50],
        "/".join(sorted(ad_types)),
        ctype,
        fmt(agg["spend"]),
        fmt(agg["impression"]),
        fmt(agg["click"]),
        fmt(agg["conversion"]),
        fmt(agg["cpi"]) if agg["conversion"] > 0 else "N/A",
        fmt_pct(agg["ctr"]),
        fmt_pct(agg["cr"])
    ])

print_table(headers, table, [52, 14, 18, 14, 10, 10, 10, 12, 10, 10])

# Group by classification
print("\n--- Facebook Ads by Campaign Classification ---")
fb_by_class = defaultdict(list)
for r in fb_rows:
    fb_by_class[classify_facebook(r["campaign_name"])].append(r)

total_fb_spend = sum(r["spend"] for r in fb_rows)
table_fc = []
for ctype in sorted(fb_by_class.keys()):
    agg = agg_rows(fb_by_class[ctype])
    pct = safe_div(agg["spend"], total_fb_spend) * 100
    table_fc.append([
        ctype,
        fmt(agg["spend"]),
        fmt_pct(pct, 1),
        fmt(agg["impression"]),
        fmt(agg["click"]),
        fmt(agg["conversion"]),
        fmt(agg["cpi"]) if agg["conversion"] > 0 else "N/A",
        fmt_pct(agg["ctr"]),
        fmt_pct(agg["cr"])
    ])

agg_total_fb = agg_rows(fb_rows)
table_fc.append([
    "TOTAL",
    fmt(agg_total_fb["spend"]),
    "100.0%",
    fmt(agg_total_fb["impression"]),
    fmt(agg_total_fb["click"]),
    fmt(agg_total_fb["conversion"]),
    fmt(agg_total_fb["cpi"]) if agg_total_fb["conversion"] > 0 else "N/A",
    fmt_pct(agg_total_fb["ctr"]),
    fmt_pct(agg_total_fb["cr"])
])

headers_fc = ["Classification", "Spend (¥)", "% Spend", "Impression", "Click", "Conv", "CPI (¥)", "CTR", "CR"]
print_table(headers_fc, table_fc, [20, 16, 10, 12, 10, 10, 12, 10, 10])

# -------------------------------------------------------------------
# 5. Weekly Trend (Mar 2026)
# -------------------------------------------------------------------
print("\n" + "=" * 100)
print("4. WEEKLY TREND — JP March 2026 (per channel)")
print("=" * 100)

def get_week(date_str):
    day = int(date_str.split("-")[2])
    if day <= 7:
        return "W1 (1-7)"
    elif day <= 14:
        return "W2 (8-14)"
    elif day <= 21:
        return "W3 (15-21)"
    elif day <= 28:
        return "W4 (22-28)"
    else:
        return "W5 (29-31)"

week_order = ["W1 (1-7)", "W2 (8-14)", "W3 (15-21)", "W4 (22-28)", "W5 (29-31)"]

for channel_name in ["apple search ads", "google ads", "facebook ads"]:
    ch_rows = [r for r in rows if r["channel"] == channel_name]
    if not ch_rows:
        continue

    print(f"\n--- {channel_name.upper()} Weekly ---")

    week_data = defaultdict(list)
    for r in ch_rows:
        w = get_week(r["date"])
        week_data[w].append(r)

    headers_w = ["Week", "Days", "Spend (¥)", "Impr", "Click", "Conv", "CPI (¥)", "CTR", "CR", "Spend/Day"]
    table_w = []
    for w in week_order:
        if w in week_data:
            agg = agg_rows(week_data[w])
            dates = set(r["date"] for r in week_data[w])
            n_days = len(dates)
            spend_per_day = safe_div(agg["spend"], n_days)
            table_w.append([
                w,
                n_days,
                fmt(agg["spend"]),
                fmt(agg["impression"]),
                fmt(agg["click"]),
                fmt(agg["conversion"]),
                fmt(agg["cpi"]) if agg["conversion"] > 0 else "N/A",
                fmt_pct(agg["ctr"]),
                fmt_pct(agg["cr"]),
                fmt(spend_per_day)
            ])

    # Total
    agg_ch = agg_rows(ch_rows)
    all_dates = set(r["date"] for r in ch_rows)
    table_w.append([
        "TOTAL",
        len(all_dates),
        fmt(agg_ch["spend"]),
        fmt(agg_ch["impression"]),
        fmt(agg_ch["click"]),
        fmt(agg_ch["conversion"]),
        fmt(agg_ch["cpi"]) if agg_ch["conversion"] > 0 else "N/A",
        fmt_pct(agg_ch["ctr"]),
        fmt_pct(agg_ch["cr"]),
        fmt(safe_div(agg_ch["spend"], len(all_dates)))
    ])

    print_table(headers_w, table_w, [14, 6, 14, 12, 10, 10, 12, 10, 10, 14])

# Cross-channel weekly
print(f"\n--- ALL CHANNELS Weekly (Combined) ---")
week_all = defaultdict(list)
for r in rows:
    w = get_week(r["date"])
    week_all[w].append(r)

headers_w2 = ["Week", "Days", "Total Spend (¥)", "Total Conv", "Blended CPI (¥)"]
table_w2 = []
for w in week_order:
    if w in week_all:
        agg = agg_rows(week_all[w])
        dates = set(r["date"] for r in week_all[w])
        table_w2.append([
            w,
            len(dates),
            fmt(agg["spend"]),
            fmt(agg["conversion"]),
            fmt(agg["cpi"]) if agg["conversion"] > 0 else "N/A"
        ])

agg_all = agg_rows(rows)
table_w2.append([
    "TOTAL",
    len(set(r["date"] for r in rows)),
    fmt(agg_all["spend"]),
    fmt(agg_all["conversion"]),
    fmt(agg_all["cpi"]) if agg_all["conversion"] > 0 else "N/A"
])
print_table(headers_w2, table_w2, [14, 6, 18, 14, 16])

# -------------------------------------------------------------------
# 6. Platform Split (iOS vs Android) for Google & Facebook
# -------------------------------------------------------------------
print("\n" + "=" * 100)
print("5. PLATFORM SPLIT — iOS vs Android (Google & Facebook JP)")
print("=" * 100)

for channel_name in ["google ads", "facebook ads"]:
    ch_rows = [r for r in rows if r["channel"] == channel_name]
    if not ch_rows:
        continue

    print(f"\n--- {channel_name.upper()} ---")

    plat_data = defaultdict(list)
    for r in ch_rows:
        p = r.get("platform", "Unknown")
        plat_data[p].append(r)

    headers_p = ["Platform", "Spend (¥)", "% Spend", "Impr", "Click", "Conv", "CPI (¥)", "CTR", "CR"]
    table_p = []
    total_ch_spend = sum(r["spend"] for r in ch_rows)

    for p in sorted(plat_data.keys()):
        agg = agg_rows(plat_data[p])
        pct = safe_div(agg["spend"], total_ch_spend) * 100
        table_p.append([
            p,
            fmt(agg["spend"]),
            fmt_pct(pct, 1),
            fmt(agg["impression"]),
            fmt(agg["click"]),
            fmt(agg["conversion"]),
            fmt(agg["cpi"]) if agg["conversion"] > 0 else "N/A",
            fmt_pct(agg["ctr"]),
            fmt_pct(agg["cr"])
        ])

    agg_ch_total = agg_rows(ch_rows)
    table_p.append([
        "TOTAL",
        fmt(agg_ch_total["spend"]),
        "100.0%",
        fmt(agg_ch_total["impression"]),
        fmt(agg_ch_total["click"]),
        fmt(agg_ch_total["conversion"]),
        fmt(agg_ch_total["cpi"]) if agg_ch_total["conversion"] > 0 else "N/A",
        fmt_pct(agg_ch_total["ctr"]),
        fmt_pct(agg_ch_total["cr"])
    ])

    print_table(headers_p, table_p, [12, 16, 10, 12, 10, 10, 12, 10, 10])

# -------------------------------------------------------------------
# 7. Top 5 Campaigns by Spend (all channels)
# -------------------------------------------------------------------
print("\n" + "=" * 100)
print("6. TOP 5 CAMPAIGNS BY SPEND — All Channels JP March 2026")
print("=" * 100)

all_by_campaign = defaultdict(list)
for r in rows:
    key = (r["channel"], r["campaign_name"])
    all_by_campaign[key].append(r)

campaign_aggs = []
for (ch, camp), camp_rows in all_by_campaign.items():
    agg = agg_rows(camp_rows)
    agg["channel"] = ch
    agg["campaign_name"] = camp
    campaign_aggs.append(agg)

campaign_aggs.sort(key=lambda x: x["spend"], reverse=True)

print()
headers_top = ["#", "Channel", "Campaign", "Spend (¥)", "Conv", "CPI (¥)", "CTR", "CR"]
table_top = []
for i, c in enumerate(campaign_aggs[:5], 1):
    table_top.append([
        i,
        c["channel"],
        c["campaign_name"][:50],
        fmt(c["spend"]),
        fmt(c["conversion"]),
        fmt(c["cpi"]) if c["conversion"] > 0 else "N/A",
        fmt_pct(c["ctr"]),
        fmt_pct(c["cr"])
    ])

print_table(headers_top, table_top, [4, 20, 52, 16, 10, 12, 10, 10])

total_all_spend = sum(c["spend"] for c in campaign_aggs)
top5_spend = sum(campaign_aggs[i]["spend"] for i in range(min(5, len(campaign_aggs))))
print(f"\nTop 5 spend concentration: {fmt(top5_spend)} / {fmt(total_all_spend)} = {fmt_pct(safe_div(top5_spend, total_all_spend) * 100, 1)}")

# -------------------------------------------------------------------
# 8. Top 5 Campaigns by CPI (worst, spend > 1M)
# -------------------------------------------------------------------
print("\n" + "=" * 100)
print("7. TOP 5 WORST CPI CAMPAIGNS — Spend > ¥1,000,000 JP March 2026")
print("=" * 100)

high_spend = [c for c in campaign_aggs if c["spend"] > 1_000_000 and c["conversion"] > 0]
high_spend.sort(key=lambda x: x["cpi"], reverse=True)

print()
headers_cpi = ["#", "Channel", "Campaign", "Spend (¥)", "Conv", "CPI (¥)", "CTR", "CR"]
table_cpi = []
for i, c in enumerate(high_spend[:5], 1):
    table_cpi.append([
        i,
        c["channel"],
        c["campaign_name"][:50],
        fmt(c["spend"]),
        fmt(c["conversion"]),
        fmt(c["cpi"]),
        fmt_pct(c["ctr"]),
        fmt_pct(c["cr"])
    ])

print_table(headers_cpi, table_cpi, [4, 20, 52, 16, 10, 12, 10, 10])

# -------------------------------------------------------------------
# 9. Channel Summary
# -------------------------------------------------------------------
print("\n" + "=" * 100)
print("CHANNEL SUMMARY — JP March 2026")
print("=" * 100)

print()
headers_sum = ["Channel", "Spend (¥)", "% Share", "Impression", "Click", "Conversion", "CPI (¥)", "CTR", "CR"]
table_sum = []
for ch in ["apple search ads", "google ads", "facebook ads"]:
    ch_rows = [r for r in rows if r["channel"] == ch]
    if not ch_rows:
        continue
    agg = agg_rows(ch_rows)
    pct = safe_div(agg["spend"], total_all_spend) * 100
    table_sum.append([
        ch,
        fmt(agg["spend"]),
        fmt_pct(pct, 1),
        fmt(agg["impression"]),
        fmt(agg["click"]),
        fmt(agg["conversion"]),
        fmt(agg["cpi"]) if agg["conversion"] > 0 else "N/A",
        fmt_pct(agg["ctr"]),
        fmt_pct(agg["cr"])
    ])

agg_grand = agg_rows(rows)
table_sum.append([
    "TOTAL",
    fmt(agg_grand["spend"]),
    "100.0%",
    fmt(agg_grand["impression"]),
    fmt(agg_grand["click"]),
    fmt(agg_grand["conversion"]),
    fmt(agg_grand["cpi"]) if agg_grand["conversion"] > 0 else "N/A",
    fmt_pct(agg_grand["ctr"]),
    fmt_pct(agg_grand["cr"])
])
print_table(headers_sum, table_sum, [20, 16, 10, 14, 12, 12, 12, 10, 10])

# -------------------------------------------------------------------
# 10. Install-only summary (excluding non_install campaigns)
# -------------------------------------------------------------------
print("\n" + "=" * 100)
print("INSTALL-ONLY CHANNEL SUMMARY — JP March 2026 (type=install only)")
print("=" * 100)

install_rows = [r for r in rows if r.get("type") == "install"]
total_install_spend = sum(r["spend"] for r in install_rows)

print()
table_inst = []
for ch in ["apple search ads", "google ads", "facebook ads"]:
    ch_rows = [r for r in install_rows if r["channel"] == ch]
    if not ch_rows:
        continue
    agg = agg_rows(ch_rows)
    pct = safe_div(agg["spend"], total_install_spend) * 100
    table_inst.append([
        ch,
        fmt(agg["spend"]),
        fmt_pct(pct, 1),
        fmt(agg["impression"]),
        fmt(agg["click"]),
        fmt(agg["conversion"]),
        fmt(agg["cpi"]) if agg["conversion"] > 0 else "N/A",
        fmt_pct(agg["ctr"]),
        fmt_pct(agg["cr"])
    ])

agg_inst = agg_rows(install_rows)
table_inst.append([
    "TOTAL",
    fmt(agg_inst["spend"]),
    "100.0%",
    fmt(agg_inst["impression"]),
    fmt(agg_inst["click"]),
    fmt(agg_inst["conversion"]),
    fmt(agg_inst["cpi"]) if agg_inst["conversion"] > 0 else "N/A",
    fmt_pct(agg_inst["ctr"]),
    fmt_pct(agg_inst["cr"])
])
print_table(headers_sum, table_inst, [20, 16, 10, 14, 12, 12, 12, 10, 10])

# Daily active dates check
print(f"\nActive dates in data: {len(set(r['date'] for r in rows))}")
print(f"First date: {min(r['date'] for r in rows)}")
print(f"Last date: {max(r['date'] for r in rows)}")

# Non-install detail
print("\n--- Non-install campaigns detail ---")
non_install = [r for r in rows if r.get("type") != "install"]
if non_install:
    ni_by_camp = defaultdict(list)
    for r in non_install:
        ni_by_camp[(r["channel"], r["campaign_name"])].append(r)

    headers_ni = ["Channel", "Campaign", "Type", "Spend (¥)", "Impr", "Conv"]
    table_ni = []
    for (ch, camp), camp_rows in sorted(ni_by_camp.items()):
        agg = agg_rows(camp_rows)
        types = set(r.get("type", "") for r in camp_rows)
        table_ni.append([
            ch,
            camp[:45],
            "/".join(sorted(types)),
            fmt(agg["spend"]),
            fmt(agg["impression"]),
            fmt(agg["conversion"])
        ])
    print_table(headers_ni, table_ni, [20, 47, 14, 14, 10, 10])
else:
    print("(none)")

print("\n--- END OF ANALYSIS ---")
