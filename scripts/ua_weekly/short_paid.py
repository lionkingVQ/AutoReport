#!/usr/bin/env python3
"""Câu "vì sao" + "hụt/được ở đâu" của MỖI lát trong tab Paid Ads — tính trực tiếp từ file nguồn.

CẤU TRÚC KHOÁ CỨNG:
  - Phân rã giá mỗi lượt cài thành 3 yếu tố nhân tính (giá mỗi 1.000 hiển thị x tỷ lệ bấm
    x tỷ lệ bấm->cài), quy về điểm phần trăm rồi lấy yếu tố đóng góp mạnh nhất. KHÔNG
    dùng văn của agent, nên tuần nào cũng chạy lại được và ra cùng cách đọc.
  - "Hụt/được ở đâu" xếp theo |thay đổi lượt cài| TRONG KÊNH, tối đa 2 đơn vị mỗi tầng
    (campaign / nhóm từ khoá / mạng phân phối / vị trí đặt) rồi lấy 3 dòng mạnh nhất.
  - Bẫy độ hạt đã chốt: thư mục portfolio ASA trộn file THEO NGÀY với file GỘP THEO
    THÁNG; file <10 mốc ngày bị loại, nếu không một tháng bị cộng vào một tuần.
  - Bẫy đếm trùng: các file portfolio là cửa sổ 14 ngày CHỒNG NHAU -> chống trùng theo
    khoá dòng (ngày, campaign, nhóm QC, từ khoá, kiểu khớp).

Chạy:
    python scripts/ua_weekly/short_paid.py --week 2026-W28
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import math
import re
from collections import defaultdict
from pathlib import Path

import product  # noqa: E402
from common import PAID_DIR as PAID
import registry  # noqa: E402
from common import (REPORT_DIR, keyword_groups, main_product,
                    market_of, resolve_market_pool,
                    markets as core_markets, num, pick_daily, product_codes,
                    utf8_stdout)
from period import Period

# Dữ liệu Apple Search Ads cấp tài khoản vốn chứa NHIỀU app cùng nhà nên thuộc tầng
# danh mục (Portfolio/), không nằm trong cây của một sản phẩm. Để bộ giải quyết định
# theo config/data_scopes.json thay vì ghép tay vào PAID.
ASA_PF = product.raw_dir("UA", "Paid Ads", "ASA Portfolio")


utf8_stdout()

KW_CFG = keyword_groups()


# Xem ghi chú ở build_paid: một hàm gộp dùng chung, không chép lại.
mkt_of = market_of


def adam_map() -> dict:
    """{mã app của Apple: mã sản phẩm} — gán chiến dịch về đúng app, không đoán theo tên."""
    out = {}
    for code in product_codes():
        try:
            adam = (registry.project(code) or {}).get("asa_adam_id")
        except Exception:
            adam = None
        if adam:
            out[str(adam)] = code
    return out


def plat_from_name(n):
    n = f" {(n or '').lower()} "
    if re.search(r"[_\s](and|android|adr)[_\s]", n):
        return "Android"
    if re.search(r"[_\s](ios|iphone)[_\s]", n):
        return "iOS"
    return None


def build(P):
    resolve_market_pool(P)
    CUR = (P.cur[0].isoformat(), P.cur[1].isoformat())
    POP = (P.pop[0].isoformat(), P.pop[1].isoformat())
    CODE = main_product()

    def per_of(d):
        if CUR[0] <= d <= CUR[1]:
            return "cur"
        if POP[0] <= d <= POP[1]:
            return "pop"
        return None

    # ── gom theo đơn vị trong kênh: (market, plat, channel, kind, unit, per) ──
    # Khoá mang MÃ SẢN PHẨM: một tài khoản quảng cáo chạy cho nhiều app; thiếu chiều
    # này thì phần "hụt/được ở đâu" của app A hiện trên báo cáo của app B.
    U = defaultdict(lambda: {"spend": 0.0, "install": 0.0, "impr": 0.0, "click": 0.0, "days": set()})
    BY_ADAM = adam_map()


    def bump(prod, mkt, plat, ch, kind, unit, per, d, spend=0.0, install=0.0, impr=0.0, click=0.0):
        c = U[(prod, mkt, plat, ch, kind, unit, per)]
        c["spend"] += spend; c["install"] += install; c["impr"] += impr; c["click"] += click
        if spend > 0:
            c["days"].add(d)


    # ASA: loại campaign — bản pull cấp TÀI KHOẢN phủ mọi app cùng nhà (mã app trong cột
    # adamId); bản một-sản-phẩm giữ làm bản rớt về.
    asa_f, _ = pick_daily(str(PAID / "Cleaned/asa_campaign_daily_usd_[0-9]*.csv"), P.pop[0], P.cur[1])
    if not asa_f:
        asa_f, _ = pick_daily(str(PAID / f"Cleaned/asa_campaign_daily_usd_{CODE}_*.csv"), P.pop[0], P.cur[1])
    for r in csv.DictReader(open(asa_f, encoding="utf-8-sig")):
        d = (r.get("date") or "")[:10]
        p = per_of(d)
        if not p:
            continue
        adam = str(r.get("adamId") or "").strip()
        prod = BY_ADAM.get(adam) if adam else CODE
        if not prod:
            continue
        bump(prod, mkt_of(r.get("market")), "iOS", "Apple Search Ads", "campaign",
             (r.get("loai_campaign") or "?").strip(),
             p, d, num(r.get("spend")), num(r.get("installs")), num(r.get("impressions")), num(r.get("taps")))

    # ASA: nhóm từ khoá — taxonomy khai ở config/, KHÔNG nhúng trong code
    KW_GROUP = [(re.compile(g["pattern"], re.I), g["name"]) for g in KW_CFG["groups"]]

    def kw_group(k):
        k = (k or "").lower()
        for rx, name in KW_GROUP:
            if rx.search(k):
                return name
        return KW_CFG.get("fallback", "Khác")


    # các file portfolio là cửa sổ 14 ngày CHỒNG NHAU → phải chống đếm trùng theo khoá dòng
    # Có 2 loại file: bản THEO NGÀY (14 mốc) và bản GỘP THEO THÁNG (5 mốc, period_start = đầu tháng).
    # Bản gộp tháng lọt vào cửa sổ tuần sẽ cộng cả tháng vào một tuần → chỉ dùng bản theo ngày.
    kw_seen = set()
    kw_files = []
    for f in sorted(glob.glob(str(ASA_PF / "asa_pf_keywords_*.csv"))):  # agnostic-ok: đọc mọi file portfolio rồi gán từng dòng cho sản phẩm bằng adamId/app_code của chính dòng đó
        marks = {(r.get("period_start") or "")[:10] for r in csv.DictReader(open(f, encoding="utf-8-sig"))}
        if len(marks) >= 10:
            kw_files.append(f)
    for f in kw_files:
        for r in csv.DictReader(open(f, encoding="utf-8-sig")):
            prod = BY_ADAM.get(str(r.get("adamId") or "").strip())                 or (r.get("app_code") or "").strip()
            if not prod:
                continue
            d = (r.get("period_start") or "")[:10]
            p = per_of(d)
            if not p:
                continue
            rk = (d, r.get("campaignId"), r.get("adGroupId"), r.get("keywordId"), r.get("matchType"))
            if rk in kw_seen:
                continue
            kw_seen.add(rk)
            bump(prod, mkt_of(r.get("market")), "iOS", "Apple Search Ads", "nhóm từ khoá",
                 kw_group(r.get("keyword")),
                 p, d, num(r.get("localSpend")), num(r.get("totalInstalls")),
                 num(r.get("impressions")), num(r.get("taps")))

    # Google: campaign
    gf, _ = pick_daily(str(PAID / f"Google Ads/google_ads_campaign_daily_*_{CODE}_*.csv"),
                       P.pop[0], P.cur[1])
    seen = set()
    for r in csv.DictReader(open(gf, encoding="utf-8-sig")):
        d = (r.get("segments.date") or "")[:10]
        p = per_of(d)
        if not p:
            continue
        name = r.get("campaign.name") or ""
        k = (d, r.get("campaign.id") or name)
        if k in seen:
            continue
        seen.add(k)
        mkt = mkt_of((re.match(r"\s*([A-Za-z]{2})[_\-]", name) or [None, ""])[1])
        plat = plat_from_name(name) or "Android"
        short = re.sub(rf"^[A-Za-z]{{2}}_{CODE}_", "", name)[:28]
        bump(CODE, mkt, plat, "Google Ads", "campaign", short, p, d,
             num(r.get("metrics.costMicros")), num(r.get("metrics.conversions")),
             num(r.get("metrics.impressions")), num(r.get("metrics.clicks")))

    # Google: mạng phân phối
    nf0, _ = pick_daily(str(PAID / f"Google Ads/google_ads_campaign_network_daily_*_{CODE}_*.csv"),
                        P.pop[0], P.cur[1])
    nf = [nf0] if nf0 else []
    if nf:
        NET = {"SEARCH": "Mạng tìm kiếm", "SEARCH_PARTNERS": "Đối tác tìm kiếm", "CONTENT": "Mạng hiển thị",
               "YOUTUBE": "YouTube", "YOUTUBE_WATCH": "YouTube", "YOUTUBE_SEARCH": "YouTube",
               "MIXED": "Nhiều mạng", "UNKNOWN": "Không rõ"}
        for r in csv.DictReader(open(nf[-1], encoding="utf-8-sig")):
            d = (r.get("segments.date") or "")[:10]
            p = per_of(d)
            if not p:
                continue
            name = r.get("campaign.name") or ""
            mkt = mkt_of((re.match(r"\s*([A-Za-z]{2})[_\-]", name) or [None, ""])[1])
            plat = plat_from_name(name) or "Android"
            net = NET.get((r.get("segments.adNetworkType") or "").upper(), (r.get("segments.adNetworkType") or "?"))
            bump(CODE, mkt, plat, "Google Ads", "mạng", net, p, d,
                 num(r.get("metrics.costMicros")), num(r.get("metrics.conversions")),
                 num(r.get("metrics.impressions")), num(r.get("metrics.clicks")))

    # Meta: campaign + vị trí đặt
    mp, _ = pick_daily(str(PAID / f"Meta/meta_placement_daily_{CODE}_*.csv"), P.pop[0], P.cur[1])
    me, _ = pick_daily(str(PAID / f"Meta/meta_engagement_daily_{CODE}_*.csv"), P.pop[0], P.cur[1])
    # tỷ trọng chi theo thị trường của từng (ngày, campaign, store) — dùng để chia lượt cài
    eng_share = defaultdict(lambda: defaultdict(float))
    for r in csv.DictReader(open(me, encoding="utf-8-sig")):
        if (r.get("type") or "").strip() != "install":
            continue
        d = (r.get("date") or "")[:10]
        plat = (r.get("platform") or "").strip()
        plat = plat if plat in ("iOS", "Android") else "unknown"
        eng_share[(d, r.get("campaign_name") or "", plat)][mkt_of(r.get("market"))] += num(r.get("spend"))
    for r in csv.DictReader(open(mp, encoding="utf-8-sig")):
        if (r.get("type") or "").strip() != "install":
            continue
        d = (r.get("date") or "")[:10]
        p = per_of(d)
        if not p:
            continue
        name = r.get("campaign_name") or ""
        plat = (r.get("platform") or "").strip()
        plat = plat if plat in ("iOS", "Android") else (plat_from_name(name) or "unknown")
        shares = eng_share.get((d, name, plat)) or {}
        tot_sh = sum(shares.values())
        if not shares:
            continue
        pos = (r.get("platform_position") or "?").replace("facebook_", "FB ").replace("instagram_", "IG ")
        short = re.sub(rf"^[A-Za-z]{{2}}_{CODE}_", "", name)[:28]
        for mk, sv in shares.items():
            w = (sv / tot_sh) if tot_sh else (1.0 / len(shares))
            bump(CODE, mk, plat, "Meta", "campaign", short, p, d,
                 num(r.get("spend")) * w, num(r.get("install")) * w,
                 num(r.get("impression")) * w, num(r.get("click")) * w)
            bump(CODE, mk, plat, "Meta", "vị trí đặt", pos, p, d,
                 num(r.get("spend")) * w, num(r.get("install")) * w,
                 num(r.get("impression")) * w, num(r.get("click")) * w)

    # ── dựng câu ngắn ────────────────────────────────────────────────────────
    def fmtn(v):
        a = abs(v)
        if a >= 1000:
            return f"{round(v):,}".replace(",", ".")
        if a >= 10:
            return f"{v:.1f}".replace(".", ",")
        return f"{v:.2f}".replace(".", ",")


    FACTOR = [("giá mỗi 1.000 hiển thị", lambda c: (c["spend"] / c["impr"] * 1000) if c["impr"] else None, +1),
              ("tỷ lệ bấm", lambda c: (c["click"] / c["impr"] * 100) if c["impr"] and c["click"] else None, -1),
              ("tỷ lệ bấm → cài", lambda c: (c["install"] / c["click"] * 100) if c["click"] and c["install"] else None, -1)]

    short = {}
    keys = {(pd, m, p, ch) for (pd, m, p, ch, _k, _u, _pr) in U}
    for (pd, m, p, ch) in sorted(keys):
        # tổng của kênh trong lát = cộng theo kind 'campaign'
        tot = {}
        for pr in ("cur", "pop"):
            t = {"spend": 0.0, "install": 0.0, "impr": 0.0, "click": 0.0, "days": set()}
            for (pd2, m2, p2, c2, k2, u2, pr2), v in U.items():
                if (pd2, m2, p2, c2, k2, pr2) == (pd, m, p, ch, "campaign", pr):
                    for f in ("spend", "install", "impr", "click"):
                        t[f] += v[f]
                    t["days"] |= v["days"]
            tot[pr] = t
        c1, c0 = tot["cur"], tot["pop"]
        if not (c1["install"] and c0["install"]):
            continue
        cpi1, cpi0 = c1["spend"] / c1["install"], c0["spend"] / c0["install"]
        # Kỳ trước có lượt cài mà KHÔNG có chi tiêu (kênh mới bật giữa kỳ, hoặc lượt cài
        # được ghi nhận trong khi chi tiêu ghi ở kỳ khác) ⇒ CPI kỳ trước = 0 và "phần trăm
        # thay đổi" không định nghĩa được. Bỏ lát này khỏi phần phân rã thay vì chia cho 0.
        if cpi0 <= 0:
            continue
        total = (cpi1 - cpi0) / cpi0 * 100
        # yếu tố nào đóng góp mạnh nhất
        parts = []
        for name, fn, sign in FACTOR:
            v0, v1 = fn(c0), fn(c1)
            if not v0 or not v1:
                continue
            parts.append({"name": name, "l": math.log(v1 / v0) * sign, "v0": v0, "v1": v1})
        why = None
        if parts:
            ssum = sum(x["l"] for x in parts)
            scale = total / ssum if abs(ssum) > 1e-9 else 0
            for x in parts:
                x["pp"] = x["l"] * scale
            # CỔNG TÍNH HỢP LỆ. Tỷ lệ bấm → cài không thể vượt 100%: vượt nghĩa là lượt
            # cài và lượt bấm đang đếm theo hai phạm vi quy công khác nhau (Apple đếm cài
            # theo cửa sổ quy công riêng, không phải theo lượt bấm cùng ngày). Bản cũ vẫn
            # lấy nó làm "chủ yếu do" — kỳ 01–07/08/2026 có 5/40 dòng như vậy, cao nhất
            # 212,5%. Một số đo bất khả không được đứng làm bằng chứng nhân quả.
            def _sane(x):
                return not (x["name"] == "tỷ lệ bấm → cài" and max(x["v0"], x["v1"]) > 100.0)
            usable = [x for x in parts if _sane(x)]
            dropped = [x for x in parts if not _sane(x)]
            top = max(usable or parts, key=lambda x: abs(x["pp"]))
            why = {"total": round(total, 1), "factor": top["name"],
                   "dir": "tăng" if top["v1"] > top["v0"] else "giảm",
                   "from": fmtn(top["v0"]), "to": fmtn(top["v1"]), "pp": round(top["pp"], 1)}
            if dropped:
                d0 = dropped[0]
                why["measure_flag"] = (
                    f"tỷ lệ bấm → cài đo được {fmtn(d0['v0'])}% → {fmtn(d0['v1'])}% — vượt 100% "
                    "nên lượt bấm và lượt cài không cùng phạm vi quy công; yếu tố này bị loại "
                    "khỏi phép phân rã")
                if not usable:
                    why["factor"] = None
                    why["measure_flag"] += " và lát này không còn yếu tố nào đo được"
        # HỤT / ĐƯỢC Ở ĐÂU — MỘT TẦNG DUY NHẤT MỖI DÒNG.
        # Bản cũ gộp top-2 của cả bốn tầng rồi cắt 3 mục. Bốn tầng đó LỒNG NHAU (nhóm từ
        # khoá nằm trong campaign; mạng và vị trí đặt là lát cắt khác của cùng lượt cài),
        # nên danh sách mời người đọc cộng lại và ra gần gấp đôi mức dịch thật: kỳ
        # 01–07/08/2026 có 24/40 dòng trộn tầng, MA|TW|iOS in "+107 · +107 · +92" cho một
        # kênh chỉ dịch +177 — cùng 107 lượt kể hai lần dưới hai cái tên.
        # Nay: chọn tầng có tổng |Δ| lớn nhất và chỉ in tầng đó, kèm tên tầng để người đọc
        # biết mình đang xem cấp nào.
        by_kind = {}
        for kind in ("campaign", "nhóm từ khoá", "mạng", "vị trí đặt"):
            rows = []
            for (pd2, m2, p2, c2, k2, u2, pr2), v in U.items():
                if (pd2, m2, p2, c2, k2) != (pd, m, p, ch, kind) or pr2 != "cur":
                    continue
                v0 = U.get((pd, m, p, ch, kind, u2, "pop"))
                i1, i0 = v["install"], (v0["install"] if v0 else 0.0)
                if not i1 and not i0:
                    continue
                rows.append({"kind": kind, "unit": u2, "i0": round(i0), "i1": round(i1),
                             "d": round(i1 - i0), "stopped": bool(v0 and v0["spend"] > 0 and v["spend"] <= 0.01),
                             "days": len(v["days"])})
            if rows:
                rows.sort(key=lambda x: -abs(x["d"]))
                by_kind[kind] = rows
        where, where_kind = [], None
        if by_kind:
            where_kind = max(by_kind, key=lambda k: sum(abs(r["d"]) for r in by_kind[k]))
            where = by_kind[where_kind][:3]
        short[f"{pd}|{m}|{p}|{ch}"] = {"why": why, "where": where, "where_kind": where_kind,
                                       "where_net": round(sum(r["d"] for r in where)) if where else None,
                                       "chan_net": round(c1["install"] - c0["install"])}

    return short, kw_files


def main(argv=None):
    ap = argparse.ArgumentParser(description="Câu vì-sao / hụt-được-ở-đâu của tab Paid Ads")
    ap.add_argument("--week", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    P = Period.from_iso_week(a.week) if a.week else Period.latest_complete()
    short, kw_files = build(P)
    OUT = Path(a.out) if a.out else (REPORT_DIR / P.label)
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / "paid_short.json"
    p.write_text(json.dumps(short, ensure_ascii=False), encoding="utf-8")
    print(f"Ghi {p} | {len(short)} lát | file từ khoá theo ngày: "
          f"{[Path(x).name[-12:] for x in kw_files]}")
    for k, v in sorted(short.items())[:8]:
        w = v["why"]
        print(f"  {k:32s} CPI {w['total'] if w else '?'}% do {w['factor'] if w else '?'} | "
              + " · ".join(f"{z['kind']} {z['unit']} {z['i0']}→{z['i1']}" for z in v["where"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
