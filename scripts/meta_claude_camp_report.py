#!/usr/bin/env python3
"""Meta Ads — DỮ LIỆU report hằng ngày cho các campaign do Claude tự lên (tên chứa `_claude_`).

CHỈ ĐỌC. Kéo số ngày hôm qua + từ lúc bắt đầu, theo campaign / ad set / ad, đặt cạnh mốc so sánh là
các campaign cùng thị trường KHÔNG do Claude lên, rồi gắn cờ vấn đề theo luật cố định (in ở cuối).
Không viết lời phân tích — phần đó do skill/Claude làm trên file JSON này.

Campaign được chọn theo TÊN (quy tắc đặt tên: `{Thị trường}_{MÃ}_{nền tảng}_claude_{ngày/tháng}`), không
theo danh sách ID, nên camp Claude lên sau này tự vào report. Tài khoản + trần ngân sách đọc từ các file
khai báo `products/<MÃ>/product-info/ua-campaign-specs/*.json`.

Ví dụ:
  python scripts/meta_claude_camp_report.py --product <MÃ>
  python scripts/meta_claude_camp_report.py --product <MÃ> --date 2026-10-28 --out data.json
"""
import argparse
import json
import statistics
import sys
import time
from datetime import date, timedelta
from pathlib import Path

import requests

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = Path(__file__).resolve().parent.parent
CRED = ROOT / "config" / "meta-credentials.json"
G = "https://graph.facebook.com/v23.0"
TAG = "_claude_"
INSTALL = ("mobile_app_install", "app_install")
INS_FIELDS = "spend,impressions,reach,frequency,clicks,ctr,cpm,actions,video_thruplay_watched_actions"

# Luật gắn cờ (đổi ngưỡng ở đây, và ghi lại trong skill)
UNDERDELIVER = 0.5      # chi < 50% ngân sách ngày
OVERDELIVER = 1.25      # chi > 125% ngân sách ngày
FREQ_MAX = 2.5
NO_INSTALL_SPEND_X = 2  # đã chi ≥ 2× ngân sách ngày mà 0 lượt cài
CPI_BAD = 1.3           # CPI > 130% mốc so sánh
CPI_GOOD = 0.9          # CPI ≤ 90% mốc so sánh


def tok():
    return json.loads(CRED.read_text(encoding="utf-8"))["access_token"]


RATE_CODES = ('"code":17', '"code":4,', '"code":32', '"code":613', '"code":80000', '"code":80004')


def _req(url, params, what):
    """GET có chờ + thử lại khi Meta giới hạn tốc độ (lỗi 17/4/32/613/8000x) — lịch chạy không được chết vì nghẽn tạm."""
    for i in range(6):
        r = requests.get(url, params=params)
        if r.status_code == 200:
            return r.json()
        if r.status_code in (500, 502, 503, 504) and i < 5:  # lỗi tạm phía Meta (502 gặp 02/11/2026): chờ rồi thử lại, không để lịch chết
            wait = 20 * (i + 1)
            print(f"  (Meta lỗi tạm HTTP {r.status_code} khi đọc {what}, chờ {wait}s, lần {i + 1})", file=sys.stderr)
            time.sleep(wait)
            continue
        if any(c in r.text for c in RATE_CODES) and i < 5:
            wait = 60 * (i + 1)
            print(f"  (Meta giới hạn tốc độ khi đọc {what}, chờ {wait}s, lần {i + 1})", file=sys.stderr)
            time.sleep(wait)
            continue
        break
    sys.exit(f"Meta từ chối đọc {what}: HTTP {r.status_code} {r.text[:500]}")


def get(path, **p):
    return _req(f"{G}/{path}", {"access_token": TOKEN, **p}, path)


def get_all(path, **p):
    out, url, pp = [], f"{G}/{path}", {"access_token": TOKEN, "limit": 200, **p}
    while url:
        j = _req(url, pp, path)
        out += j.get("data", [])
        url, pp = j.get("paging", {}).get("next"), None
    return out


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def row(i):
    """Một dòng insights → số đã chuẩn hoá. `installs` None nếu nguồn không trả action cài."""
    if not i:
        return {"spend": 0, "impressions": 0, "reach": 0, "frequency": 0, "clicks": 0, "ctr": 0, "cpm": 0,
                "installs": 0, "cpi": None, "thruplay": 0, "cvr": None, "ipm": None}
    inst = sum(num(a["value"]) for a in i.get("actions", []) if a["action_type"] in INSTALL)
    spend = num(i.get("spend"))
    imp, clk = num(i.get("impressions")), num(i.get("clicks"))
    tp = sum(num(a["value"]) for a in i.get("video_thruplay_watched_actions", []))
    # Tách yếu tố của CPI: CPI = CPM ÷ IPM, với IPM = ipm (cài / 1000 hiển thị) = CTR × cvr (cài / click) × 10
    return {"spend": spend, "impressions": imp, "reach": num(i.get("reach")),
            "frequency": num(i.get("frequency")), "clicks": clk, "ctr": num(i.get("ctr")),
            "cpm": num(i.get("cpm")), "installs": inst, "cpi": round(spend / inst) if inst else None, "thruplay": tp,
            "cvr": round(inst / clk * 100, 2) if clk else None, "ipm": round(inst / imp * 1000, 3) if imp else None}


def insights(obj_id, level, since, until):
    if since > until:  # camp bắt đầu SAU ngày báo cáo (vd chạy ngày đầu) → chưa có số, không gọi Meta
        return []
    rows = get_all(f"{obj_id}/insights", fields=INS_FIELDS, level=level,
                   time_range=json.dumps({"since": since, "until": until}))
    return rows


def ins_map(camp_id, level, since, until, daily):
    """MỘT lệnh gọi lấy insights của MỌI đối tượng ở `level` trong campaign → {(id, ngày|'all'): dòng}.
    daily=True tách theo ngày (time_increment=1). Gọi theo campaign thay vì từng ad để không chạm trần tốc độ."""
    if since > until:
        return {}
    p = {"fields": INS_FIELDS + f",{level}_id,date_start", "level": level,
         "time_range": json.dumps({"since": since, "until": until})}
    if daily:
        p["time_increment"] = 1
    return {(r[f"{level}_id"], r["date_start"] if daily else "all"): r for r in get_all(f"{camp_id}/insights", **p)}


def main():
    global TOKEN
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True, help="Mã sản phẩm (đọc khai báo ở products/<MÃ>/product-info/ua-campaign-specs)")
    ap.add_argument("--date", help="Ngày cần báo cáo YYYY-MM-DD (mặc định: hôm qua)")
    ap.add_argument("--out", help="Ghi JSON ra file này (mặc định: in ra màn hình)")
    ap.add_argument("--span", type=int, default=1,
                    help="Số ngày mỗi kỳ: 1 = ngày (day vs ngày trước); 7 = tuần (--date là Chủ nhật cuối tuần; day = tuần đó, prev = tuần liền trước)")
    ap.add_argument("--all-active", action="store_true",
                    help="Báo cáo MỌI campaign đang bật trong tài khoản (không chỉ `_claude_`); mỗi camp gắn `by_claude`")
    a = ap.parse_args()
    TOKEN = tok()

    specs = sorted((ROOT / "products" / a.product / "product-info" / "ua-campaign-specs").glob("*.json"))
    specs = [json.loads(p.read_text(encoding="utf-8")) for p in specs]
    specs = [s for s in specs if "account" in s]
    if not specs:
        sys.exit(f"Thiếu khai báo campaign ở products/{a.product}/product-info/ua-campaign-specs/.")
    acct = specs[0]["account"]
    ceiling = max((s.get("scale_ceiling_vnd") or 0) for s in specs) or None
    day = a.date or (date.today() - timedelta(days=1)).isoformat()
    span = max(1, a.span)
    cur_since = (date.fromisoformat(day) - timedelta(days=span - 1)).isoformat()
    prev_end = (date.fromisoformat(cur_since) - timedelta(days=1)).isoformat()
    prev_since = (date.fromisoformat(prev_end) - timedelta(days=span - 1)).isoformat()
    prev = prev_end  # kỳ liền trước (span=1: ngày liền trước)

    camps = get_all(f"{acct}/campaigns", fields="id,name,status,effective_status,daily_budget,created_time,start_time",
                    effective_status=json.dumps(["ACTIVE", "PAUSED", "WITH_ISSUES"]))
    mine = [c for c in camps if TAG in c["name"] or (a.all_active and c["effective_status"] == "ACTIVE")]
    others = [c for c in camps if TAG not in c["name"] and c["status"] == "ACTIVE" and c["name"].split("_")[0] in
              {m["name"].split("_")[0] for m in mine}]
    if not mine:
        sys.exit("Không có campaign nào chứa '_claude_' (hoặc đang bật, khi --all-active) trong tài khoản.")

    # Mốc so sánh: CPI gộp 14 ngày của camp cùng thị trường không do Claude lên (chỉ camp có ≥1 lượt cài)
    base_since = (date.fromisoformat(day) - timedelta(days=max(14, 2 * span) - 1)).isoformat()
    base = []
    for c in others:
        r = row((insights(c["id"], "campaign", base_since, day) or [None])[0])
        if r["installs"]:
            base.append({"name": c["name"], "spend": r["spend"], "installs": r["installs"], "cpi": r["cpi"]})
    # CPI GỘP (tổng chi ÷ tổng Install) chứ không lấy trung vị các camp: camp ít Install (1–5) làm trung vị nhảy mạnh giữa các ngày
    base_cpi = round(sum(b["spend"] for b in base) / sum(b["installs"] for b in base)) if base else None
    base_median = statistics.median([b["cpi"] for b in base]) if base else None

    out = {"date": day, "span_days": span, "period": f"{cur_since}..{day}", "prev_period": f"{prev_since}..{prev_end}", "prev_date": prev, "account": acct, "scale_ceiling_vnd": ceiling, "baseline": {
        "window": f"{base_since}..{day}", "campaigns": base, "pooled_cpi_vnd": base_cpi, "median_cpi_vnd": base_median}, "campaigns": [], "flags": []}
    flags = out["flags"]

    for c in mine:
        start = (c.get("start_time") or c["created_time"])[:10]
        adsets_l = get_all(f"{c['id']}/adsets", fields="id,name,status,effective_status,daily_budget")
        # Ngân sách tầng campaign; camp đặt ngân sách tầng ad set (campaign không có daily_budget) → cộng ngân sách các ad set ĐANG BẬT
        budget = (num(c.get("daily_budget")) or sum(num(s.get("daily_budget")) for s in adsets_l if s["status"] == "ACTIVE")) * span  # cả kỳ (span ngày)
        # 6 lệnh gọi cho cả campaign (3 cấp × [ngày liền trước + ngày báo cáo | cộng dồn]) thay vì 3 lệnh/đối tượng
        if span == 1:
            im = {lv: (ins_map(c["id"], lv, prev, day, True), ins_map(c["id"], lv, start, day, False))
                  for lv in ("campaign", "adset", "ad")}
        else:  # kỳ nhiều ngày: 3 lệnh/cấp (kỳ này · kỳ trước · cộng dồn), mỗi lệnh gộp cả kỳ (không tách ngày)
            im = {lv: (ins_map(c["id"], lv, cur_since, day, False), ins_map(c["id"], lv, prev_since, prev_end, False),
                       ins_map(c["id"], lv, start, day, False)) for lv in ("campaign", "adset", "ad")}

        def rows3(level, oid):
            if span == 1:
                dly, life = im[level]
                return {"day": row(dly.get((oid, day))), "prev": row(dly.get((oid, prev))),
                        "lifetime": row(life.get((oid, "all")))}
            cur_m, prev_m, life = im[level]
            return {"day": row(cur_m.get((oid, "all"))), "prev": row(prev_m.get((oid, "all"))),
                    "lifetime": row(life.get((oid, "all")))}

        camp = {"id": c["id"], "name": c["name"], "by_claude": TAG in c["name"], "status": c["status"], "effective_status": c["effective_status"],
                "daily_budget": budget, "start": start, **rows3("campaign", c["id"]), "adsets": []}
        ads_all = get_all(f"{c['id']}/ads", fields="id,name,status,effective_status,issues_info,adset_id")
        for s in adsets_l:
            sd = {"id": s["id"], "name": s["name"], "status": s["status"], "effective_status": s["effective_status"],
                  "daily_budget": num(s.get("daily_budget")) * span, **rows3("adset", s["id"]), "ads": []}
            # Cờ cấp ad set / ad cho camp Claude (đầu vào cho mục "Camp do Claude lên" của report) — cùng ngưỡng với cấp camp
            if TAG in c["name"] and s["status"] == "ACTIVE":
                sb, sl = sd["daily_budget"], sd["lifetime"]
                if sb and sl["spend"] >= NO_INSTALL_SPEND_X * sb and not sl["installs"]:
                    flags.append({"p": "P1", "where": f"adset {s['name']}", "flag": "Đã chi ≥ 2× ngân sách ngày nhưng 0 lượt cài",
                                  "detail": f"chi cộng dồn {sl['spend']:,.0f}, ngân sách ngày {sb:,.0f}"})
                if base_cpi and sl["cpi"] and sl["cpi"] / base_cpi > CPI_BAD:
                    flags.append({"p": "P1", "where": f"adset {s['name']}", "flag": "CPI cộng dồn cao hơn mốc so sánh",
                                  "detail": f"{sl['cpi']:,.0f} vs mốc {base_cpi:,.0f} ({sl['cpi'] / base_cpi:.0%}); {sl['installs']:.0f} Install"})
                elif base_cpi and sl["cpi"] and sl["cpi"] / base_cpi <= CPI_GOOD and sb and (sd["day"]["spend"] or 0) >= 0.8 * sb:
                    flags.append({"p": "P3", "where": f"adset {s['name']}", "flag": "CPI tốt hơn mốc và chi ≥ 80% ngân sách — đủ điều kiện xét tăng ngân sách",
                                  "detail": f"{sl['cpi']:,.0f} vs mốc {base_cpi:,.0f}; ngân sách ngày {sb:,.0f}"})
            for ad in (x for x in ads_all if x["adset_id"] == s["id"]):
                ai = {"id": ad["id"], "name": ad["name"], "status": ad["status"],
                      "effective_status": ad["effective_status"], "issues": ad.get("issues_info"),
                      **rows3("ad", ad["id"])}
                sd["ads"].append(ai)
                if TAG in c["name"] and ad["status"] == "ACTIVE" and s["status"] == "ACTIVE":
                    al, sb = ai["lifetime"], sd["daily_budget"]
                    if sb and al["spend"] >= NO_INSTALL_SPEND_X * sb / max(sum(1 for x in ads_all if x["adset_id"] == s["id"]), 1) and not al["installs"]:
                        flags.append({"p": "P2", "where": f"ad {ad['name']}", "flag": "Chi ≥ 2× phần ngân sách ngày chia đều cho ad nhưng 0 lượt cài",
                                      "detail": f"chi cộng dồn {al['spend']:,.0f}"})
                    elif base_cpi and al["cpi"] and al["installs"] >= 3 and al["cpi"] / base_cpi > CPI_BAD:
                        flags.append({"p": "P2", "where": f"ad {ad['name']}", "flag": "CPI cộng dồn cao hơn mốc so sánh",
                                      "detail": f"{al['cpi']:,.0f} vs mốc {base_cpi:,.0f} ({al['cpi'] / base_cpi:.0%}); {al['installs']:.0f} Install"})
                if ad["effective_status"] in ("DISAPPROVED", "WITH_ISSUES"):
                    flags.append({"p": "P1", "where": f"ad {ad['name']}", "flag": f"{ad['effective_status']}",
                                  "detail": ad.get("issues_info")})
                elif ad["status"] == "ACTIVE" and s["status"] == "ACTIVE" and not ai["day"]["impressions"] \
                        and ad["effective_status"] == "ACTIVE":
                    flags.append({"p": "P2", "where": f"ad {ad['name']}", "flag": "Đang bật nhưng 0 hiển thị trong ngày"})
            camp["adsets"].append(sd)

        d, lt = camp["day"], camp["lifetime"]
        if c["status"] == "ACTIVE" and budget:
            if d["spend"] < UNDERDELIVER * budget:
                flags.append({"p": "P2", "where": c["name"], "flag": "Chi tiêu thấp hơn ngân sách",
                              "detail": f"chi {d['spend']:,.0f} / ngân sách {budget:,.0f} ({d['spend'] / budget:.0%})"})
            if d["spend"] > OVERDELIVER * budget:
                flags.append({"p": "P2", "where": c["name"], "flag": "Chi vượt ngân sách ngày",
                              "detail": f"chi {d['spend']:,.0f} / ngân sách {budget:,.0f}"})
            if lt["spend"] >= NO_INSTALL_SPEND_X * budget and not lt["installs"]:
                flags.append({"p": "P1", "where": c["name"], "flag": "Đã chi ≥ 2× ngân sách ngày nhưng 0 lượt cài",
                              "detail": f"chi cộng dồn {lt['spend']:,.0f}"})
        if d["frequency"] > FREQ_MAX:
            flags.append({"p": "P2", "where": c["name"], "flag": f"Tần suất {d['frequency']:.1f} > {FREQ_MAX}"})
        if base_cpi and lt["cpi"]:
            ratio = lt["cpi"] / base_cpi
            if ratio > CPI_BAD:
                flags.append({"p": "P1", "where": c["name"], "flag": "CPI cộng dồn cao hơn mốc so sánh",
                              "detail": f"{lt['cpi']:,.0f} vs mốc {base_cpi:,.0f} ({ratio:.0%})"})
            elif ratio <= CPI_GOOD and budget and ceiling and budget < ceiling:
                flags.append({"p": "P3", "where": c["name"], "flag": "CPI tốt hơn mốc — đủ điều kiện xét tăng ngân sách",
                              "detail": f"{lt['cpi']:,.0f} vs mốc {base_cpi:,.0f}; ngân sách {budget:,.0f}, trần {ceiling:,.0f}"})
        out["campaigns"].append(camp)

    txt = json.dumps(out, ensure_ascii=False, indent=1)
    if a.out:
        Path(a.out).write_text(txt, encoding="utf-8")
        print(f"Đã ghi {a.out} — {len(mine)} campaign, {len(flags)} cờ.")
    else:
        print(txt)


if __name__ == "__main__":
    main()
