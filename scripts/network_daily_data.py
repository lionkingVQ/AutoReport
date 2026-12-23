#!/usr/bin/env python3
"""TikTok Ads + AppLovin — DỮ LIỆU hằng ngày cho report email (CHỈ ĐỌC, không ghi Raw Data).

Kéo trực tiếp từ API, theo campaign: ngày báo cáo (`day`), ngày liền trước (`prev`) và 7 ngày gần nhất
(`last7`). Chọn campaign theo mã app/tên của sản phẩm (cùng bộ khớp với tiktok_ads_pull / applovin_pull),
lấy mọi campaign đang bật hoặc có chi tiêu trong cửa sổ — không giới hạn người tạo.
Đơn vị: tất cả VND — TikTok gốc VND; AppLovin gốc USD, quy đổi theo tỷ giá hiện nay (fx_rate.py).

Ví dụ:
  python scripts/network_daily_data.py --product AA --date 2026-10-28 --out data.json
"""
import argparse
import datetime as dt
import json
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import applovin_pull as AL  # noqa: E402
import registry  # noqa: E402
import tiktok_ads_pull as TT  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def block(spend, imp, clk, inst):
    """Khối số chuẩn hoá — cùng tên trường với report Meta (cpm, ctr %, cvr %, ipm, cpi)."""
    return {"spend": round(spend, 2), "impressions": imp, "clicks": clk, "installs": inst,
            "cpm": round(spend / imp * 1000, 2) if imp else None,
            "ctr": round(clk / imp * 100, 3) if imp else None,
            "cpi": round(spend / inst, 2) if inst else None,
            "cvr": round(inst / clk * 100, 2) if clk else None,
            "ipm": round(inst / imp * 1000, 3) if imp else None}


def sum_rows(rows):
    return block(sum(r[0] for r in rows), sum(r[1] for r in rows), sum(r[2] for r in rows), sum(r[3] for r in rows))


def split(per_day, rng):
    """per_day: {ngày: (spend, imp, click, install)}; rng = {"day": (từ, đến), "prev": (từ, đến), "ref": (từ, đến)} → day / prev / last7.
    `last7` = cửa sổ tham chiếu: 7 ngày gần nhất (kỳ ngày) hoặc 28 ngày gần nhất (kỳ tuần)."""
    g = lambda a, b: [v for d, v in per_day.items() if a <= d <= b]
    return {"day": sum_rows(g(*rng["day"])), "prev": sum_rows(g(*rng["prev"])), "last7": sum_rows(g(*rng["ref"]))}


def usd_vnd(product):
    """Tỷ giá USD/VND HIỆN NAY (ngày chạy) từ scripts/fx_rate.py — không gõ cứng số nào."""
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "fx_rate.py"), "--product", product,
                        "--date", dt.date.today().isoformat(), "--json"], capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise RuntimeError(f"không lấy được tỷ giá USD/VND: {(r.stdout + r.stderr)[-300:]}")
    j = json.loads(r.stdout[r.stdout.index("{"):])
    row = j["rates"][-1] if "rates" in j else j["results"][-1]
    return float(row["rate"]), f"{row['effective_date'] if 'effective_date' in row else j.get('effective_date')} · {row['source'].split(':')[0]}"


def to_vnd(c, rate):
    for k in ("day", "prev", "last7"):
        b = c[k]
        for m in ("spend", "cpm", "cpi"):
            if b.get(m) is not None:
                b[m] = round(b[m] * rate)
    c["sales_vnd_7d"] = round(c.pop("sales_usd_7d") * rate)
    return c


def tiktok(product, rng):
    proj = registry.project(product)
    adv = str(proj.get("tiktok_advertiser_id") or "").strip()
    if not adv:
        return {"network": "TikTok", "currency": "VND", "error": f"{product} chưa khai tiktok_advertiser_id"}
    creds = TT.load_credentials(TT.DEFAULT_CONFIG)
    client = TT.TikTokClient(str(creds["access_token"]))
    camps, _ = TT.fetch_campaigns(client, adv, product)
    rows, _ = client.get_all(
        "/report/integrated/get/", step="daily_net",
        params={"advertiser_id": adv, "report_type": "BASIC", "data_level": "AUCTION_CAMPAIGN",
                "dimensions": ["campaign_id", "stat_time_day"], "metrics": TT.REPORT_METRICS,
                "start_date": rng["since"], "end_date": rng["day"][1]})
    by = {}
    for r in rows:
        d, m = r.get("dimensions", {}), r.get("metrics", {})
        cid = str(d.get("campaign_id"))
        # Install = SỐ TỔNG của network (gộp MỘT lần conversion + skan_app_install từ API thô); report không tách/nhắc riêng số SKAN
        inst = f(m.get("conversion")) + f(m.get("skan_app_install"))
        by.setdefault(cid, {})[str(d.get("stat_time_day"))[:10]] = (f(m.get("spend")), f(m.get("impressions")),
                                                                      f(m.get("clicks")), inst)
    out = []
    for cid, info in camps.items():
        per = by.get(cid, {})
        if info.operation_status != "ENABLE" and not any(v[0] for v in per.values()):
            continue  # tắt và không chi trong 7 ngày → bỏ
        out.append({"id": cid, "name": info.campaign_name, "status": info.operation_status,
                    "secondary_status": info.secondary_status, "objective": info.objective_type,
                    "created": info.create_time[:10], **split(per, rng)})
    return {"network": "TikTok", "currency": "VND", "advertiser": adv, "campaigns": out,
            "note": "Install = số tổng của network (không tách số SKAN)."}


def applovin(product, rng):
    rate, rate_src = usd_vnd(product)
    ids = AL.store_ids(product)
    client = AL.Client(AL.load_credentials(AL.DEFAULT_CONFIG))
    cols = ["day", "campaign", "campaign_id_external", "campaign_type", "platform", "country",
            "impressions", "clicks", "conversions", "cost", "sales"]
    rows = AL.fetch_rows(client, dt.date.fromisoformat(rng["since"]), dt.date.fromisoformat(rng["day"][1]), cols,
                         {"filter_campaign_store_id": ",".join(ids)})
    by, meta = {}, {}
    for r in rows:
        if not r.get("country"):  # AppLovin có dòng trống không gắn nước, 0 hiển thị — bỏ
            continue
        cid = r["campaign_id_external"]
        meta[cid] = (r["campaign"], r.get("campaign_type"), r.get("platform"))
        a = by.setdefault(cid, {}).setdefault(r["day"][:10], [0, 0, 0, 0, 0])
        for i, k in enumerate(("cost", "impressions", "clicks", "conversions", "sales")):
            a[i] += f(r.get(k))
    out = []
    for cid, per in by.items():
        sales = sum(v[4] for v in per.values())
        pd_ = {d: (v[0], v[1], v[2], v[3]) for d, v in per.items()}
        out.append(to_vnd({"id": cid, "name": meta[cid][0], "type": meta[cid][1], "platform": meta[cid][2],
                           **split(pd_, rng), "sales_usd_7d": round(sales, 2)}, rate))
    return {"network": "AppLovin", "currency": "VND", "fx_usd_vnd": round(rate, 2), "fx_source": rate_src, "campaigns": out,
            "note": f"Gốc USD, đã quy đổi VND theo tỷ giá hiện nay 1 USD = {rate:,.0f} VND ({rate_src}); một tỷ giá cho cả ngày báo cáo, ngày trước và 7 ngày. Ngày theo UTC. `sales_vnd_7d` = doanh thu AppLovin ghi nhận, chỉ để tham khảo."}


def totals(nets, keys):
    """Tổng TikTok + AppLovin (đều VND) theo kỳ; Meta cộng ở report từ file Meta."""
    return {k: sum_rows([(c[k]["spend"], c[k]["impressions"], c[k]["clicks"], c[k]["installs"])
                         for n in nets if n.get("currency") == "VND" for c in n.get("campaigns", [])]) for k in keys}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--product", required=True)
    ap.add_argument("--date", help="Ngày báo cáo YYYY-MM-DD (mặc định: hôm qua)")
    ap.add_argument("--span", type=int, default=1, help="Số ngày mỗi kỳ: 1 = ngày; 7 = tuần (--date là Chủ nhật cuối tuần)")
    ap.add_argument("--out")
    a = ap.parse_args()
    day = a.date or (dt.date.today() - dt.timedelta(days=1)).isoformat()
    d0 = dt.date.fromisoformat(day)
    n = max(1, a.span)
    iso = lambda d: d.isoformat()
    cur_s = d0 - dt.timedelta(days=n - 1)
    prev_e = cur_s - dt.timedelta(days=1)
    prev_s = prev_e - dt.timedelta(days=n - 1)
    ref_s = d0 - dt.timedelta(days=(27 if n > 1 else 6))
    rng = {"day": (iso(cur_s), day), "prev": (iso(prev_s), iso(prev_e)), "ref": (iso(ref_s), day),
           "since": iso(min(prev_s, ref_s))}
    prev, since = iso(prev_e), rng["since"]
    nets, errs = [], []
    for fn in (tiktok, applovin):
        try:
            nets.append(fn(a.product, rng))
        except BaseException as e:  # một network hỏng không được làm mất cả email
            errs.append(f"{fn.__name__}: {e}")
            nets.append({"network": fn.__name__, "error": str(e)[:400]})
    out = {"date": day, "span_days": n, "period": f"{rng['day'][0]}..{day}", "prev_period": f"{rng['prev'][0]}..{prev}",
           "prev_date": prev, "last7_from": rng["ref"][0], "networks": nets}
    out["total_vnd_ex_meta"] = totals(nets, ("day", "prev", "last7"))
    txt = json.dumps(out, ensure_ascii=False, indent=1)
    if a.out:
        Path(a.out).write_text(txt, encoding="utf-8")
        print(f"Đã ghi {a.out} — " + ", ".join(f"{n['network']}: {len(n.get('campaigns', []))} camp" for n in nets)
              + (f" | LỖI: {errs}" if errs else ""))
    else:
        print(txt)


if __name__ == "__main__":
    main()
