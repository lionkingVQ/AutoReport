#!/usr/bin/env python3
"""Tách THAO TÁC ĐÃ GHI NHẬN vs QUAN SÁT TỪ CHI TIÊU cho tab Paid Ads.

LUẬT KHOÁ CỨNG — vì sao phải tách (sự cố 21/08/2026, Leader MKT chất vấn đúng):
    "chi tiêu giảm" KHÔNG phải "đã giảm ngân sách". Apple Search Ads rất thường
    không tiêu hết ngân sách đặt ra; nền tảng cũng có thể tự ngừng phân phối.
    Gắn nhãn "đã triển khai" cho một thứ chỉ suy từ chi tiêu là dựng bằng chứng.

Chỉ vào bảng "Thao tác đã triển khai" (ops) khi có BẢN GHI cài đặt:
    - Google Ads : file change_history — có giá trị cũ -> mới + email người thực hiện
    - Apple      : cột bidAmount trong bản pull portfolio theo ngày (giá thầu từ khoá)
    - Sổ nội bộ  : do người ghi lại (đổi creative, tái cấu trúc nhóm quảng cáo...)
                   khai ở Portfolio/Reports/UA/weekly/<tuần>/week-notes.json -> paid_ops

Mọi thứ suy từ chỉ số vào bảng "Quan sát từ chi tiêu" (obs), nhãn phải nói rõ là quan sát:
    "Bắt đầu chi" / "Ngừng chi" / "Chi tiêu đổi ±x%" — KHÔNG dùng động từ hành động
    ("tắt campaign", "giảm ngân sách").

Chạy:
    python scripts/ua_weekly/ops_paid.py --week 2026-W28
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

import product  # noqa: E402
import registry  # noqa: E402
from common import PAID_DIR as PAID
from common import (REPORT_DIR, main_product, market_of, resolve_market_pool,
                    markets as core_markets,
                    name_order, num, pick_daily, product_codes, utf8_stdout,
                    vn_money)
import manifest
from notes import load as load_notes
from period import Period
from period import iso_week as iso

# Dữ liệu Apple Search Ads cấp tài khoản vốn chứa NHIỀU app cùng nhà nên thuộc tầng
# danh mục (Portfolio/), không nằm trong cây của một sản phẩm. Để bộ giải quyết định
# theo config/data_scopes.json thay vì ghép tay vào PAID.
ASA_PF = product.raw_dir("UA", "Paid Ads", "ASA Portfolio")


utf8_stdout()

SRC_CHANGE = "change history của kênh"
SRC_BID = "cột bidAmount của kênh"
SRC_LOG = "sổ hành động nội bộ"
SRC_SPEND = "suy từ chi tiêu theo ngày"

# Ngưỡng để một dịch chuyển chi tiêu đáng ghi thành quan sát.
SHIFT_MIN_PCT = 25.0
SHIFT_MIN_ABS = 0.05      # phải chiếm >=5% chi của kênh trong kỳ mới đáng nhắc


# --------------------------------------------------------------- tiện ích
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


def plat_of(name: str):
    n = f" {(name or '').lower()} "
    if re.search(r"[_\s](and|android|adr)[_\s]", n):
        return "Android"
    if re.search(r"[_\s](ios|iphone)[_\s]", n):
        return "iOS"
    return None


def camp_mkt(name: str) -> str:
    m = re.match(r"\s*([A-Za-z]{2})[_\-]", name or "")
    return mkt_of(m.group(1) if m else None)


def shortname(name: str) -> str:
    """Bỏ tiền tố “<THỊTRƯỜNG>_<MÃDỰÁN>_” cho gọn nhãn trên chart."""
    return re.sub(rf"^[A-Za-z]{{2}}_{main_product()}_", "", name or "")[:26]


def sig(t: str):
    """Dấu vân tay của một nhãn: các số + tên chiến dịch — để nhận ra hai bản ghi cùng việc."""
    nums = tuple(re.findall(r"\d[\d.,]*", t or ""))
    camp = re.findall(r"[A-Za-z]{2,}_[A-Za-z0-9_/]+", t or "")
    return nums, (camp[0].lower() if camp else "")


# ------------------------------------------------- 1. Google change history
def google_ops(P: Period, add, rec=None):
    """Bản ghi cài đặt Google Ads của MỌI sản phẩm, mỗi bản ghi mang mã sản phẩm của nó.

    Trước 25/08/2026 hàm này chỉ đọc thư mục của sản phẩm focus và gán mọi bản ghi cho
    `main_product()`: bảng "Thao tác đã triển khai" của 11/12 sản phẩm luôn trống, còn
    sản phẩm focus thì nhận cả thao tác của app khác — sai chủ mà trông hợp lý (đúng lớp
    lỗi mà luật 2.5 của bộ này đã cảnh báo cho `paid_ops`/`paid_short`).
    """
    win = (P.trend_from.isoformat(), P.cur[1].isoformat())
    seen = set()
    files = []
    for code in product_codes():
        folder = product.raw_dir("UA", "Paid Ads", code=code)
        for f in name_order(glob.glob(str(folder / "Google Ads/google_ads_change_history_*.csv"))):
            files.append((code, f))
    for prod_code, f in files:
        if "uiexport" in f:
            continue
        n_used, lo, hi = 0, None, None
        with open(f, encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                d = (r.get("change_date_time") or "")[:10]
                if re.match(r"\d{4}-\d{2}-\d{2}", d):
                    n_used += 1
                    lo = d if lo is None else min(lo, d)
                    hi = d if hi is None else max(hi, d)
                if not (win[0] <= d <= win[1]):
                    continue
                name = (r.get("campaign.name") or "").strip()
                if not name:
                    continue
                fields = (r.get("changed_fields") or "").strip()
                old, new = (r.get("old_tcpa") or "").strip(), (r.get("new_tcpa") or "").strip()
                key = (prod_code, d, name, fields[:60], old, new)
                if key in seen:
                    continue
                seen.add(key)
                nf = [x for x in fields.split(",") if x]
                mkt, plat = camp_mkt(name), plat_of(name) or "Android"
                if len(nf) > 8 and "id" in nf and "name" in nf:
                    label = f"Tạo campaign {shortname(name)}" + (f" · tCPA {vn_money(new)}" if new else "")
                    kind = "Tạo campaign"
                elif nf == ["targetCpa.targetCpaMicros"] and old and new:
                    label = f"tCPA {vn_money(old)} → {vn_money(new)} · {shortname(name)}"
                    kind = "Đổi giá thầu"
                elif "campaignBudget" in nf and len(nf) <= 3:
                    label = f"Đổi ngân sách · {shortname(name)}"
                    kind = "Đổi ngân sách"
                elif nf == ["status"]:
                    label = f"Đổi trạng thái · {shortname(name)}"
                    kind = "Đổi trạng thái"
                else:
                    label = f"Đổi cài đặt ({len(nf)} mục) · {shortname(name)}"
                    kind = "Đổi cài đặt"
                detail = (f"{kind} — {fields[:120]}{'…' if len(fields) > 120 else ''}"
                          + (f"; {old or '—'} → {new or '—'}" if (old or new) else "")
                          + f"; người thực hiện {r.get('user_email', '?')}")
                add("ops", prod_code, mkt, plat, "Google Ads", d, label, detail, SRC_CHANGE)
        if rec:
            rec.add(f, "google_ads_history", rows=n_used, dmin=lo, dmax=hi,
                    product=prod_code)


# ------------------------------------------------------- 2. ASA bid history
def asa_ops(P: Period, add, rec=None):
    """bidAmount đổi giữa hai ngày liền kề = giá thầu người đặt (bản ghi thật).

    Bẫy độ hạt: thư mục portfolio trộn file THEO NGÀY với file GỘP THEO THÁNG, cả hai
    đều có cột period_start. File nào có <10 mốc ngày khác nhau thì KHÔNG phải file ngày.

    Một tài khoản Apple Ads chạy cho NHIỀU app, nên mỗi thay đổi giá thầu phải mang mã
    sản phẩm của chính nó. Trước đây hàm này chỉ giữ lại app chính rồi xếp bản ghi theo
    thị trường × store × kênh: mở báo cáo của app khác vẫn thấy thao tác của app chính,
    trông hoàn toàn hợp lý mà sai chủ (phát hiện 22/08/2026, khi kênh này phủ 10 sản phẩm).
    """
    win = (P.trend_from.isoformat(), P.cur[1].isoformat())
    by_adam = adam_map()
    bid = defaultdict(dict)
    for f in name_order(glob.glob(str(ASA_PF / "asa_pf_keywords_*.csv"))):  # agnostic-ok: đọc mọi file portfolio rồi gán từng dòng cho sản phẩm bằng adamId/app_code của chính dòng đó
        with open(f, encoding="utf-8-sig") as fh:
            marks = {(r.get("period_start") or "")[:10] for r in csv.DictReader(fh)}
        if len(marks) < 10:
            continue
        n_used, lo, hi, prods = 0, None, None, set()
        with open(f, encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                prod = by_adam.get(str(r.get("adamId") or "").strip()) \
                    or (r.get("app_code") or "").strip()
                if not prod:
                    continue
                d = (r.get("period_start") or "")[:10]
                if re.match(r"\d{4}-\d{2}-\d{2}", d):
                    n_used += 1
                    prods.add(prod)
                    lo = d if lo is None else min(lo, d)
                    hi = d if hi is None else max(hi, d)
                if not (win[0] <= d <= win[1]):
                    continue
                b = (r.get("bidAmount") or "").strip()
                if b:
                    bid[(prod, mkt_of(r.get("market")), r.get("campaignName"),
                         r.get("keyword"), r.get("matchType"))][d] = b
        if rec:
            # Một bản xuất cấp tài khoản phủ nhiều app: ghi số dòng một lần, rồi ghi
            # thêm từng mã sản phẩm (lượt gọi sau không cộng dồn số dòng).
            rec.add(f, "asa_bid", rows=n_used, dmin=lo, dmax=hi)
            for pr in sorted(prods):
                rec.add(f, "asa_bid", product=pr)
    for (prod, mkt, camp, kw, mt), series in bid.items():
        ds = sorted(series)
        for i in range(1, len(ds)):
            o, n = series[ds[i - 1]], series[ds[i]]
            if o != n:
                add("ops", prod, mkt, "iOS", "Apple Search Ads", ds[i],
                    f"Bid từ khoá “{kw}” {o} → {n}",
                    f"Campaign {shortname(camp)}, khớp {mt}; giá thầu {o} → {n} "
                    "(đơn vị tiền của tài khoản)", SRC_BID)


# ------------------------------------ 3. quan sát suy từ chi tiêu theo ngày
def _daily_campaign_spend(P: Period):
    """{(sản phẩm, kênh, thị trường, store, tên campaign): {ngày: chi}} — chỉ để SUY QUAN SÁT."""
    out = defaultdict(lambda: defaultdict(float))
    need_from, need_to = P.trend_from, P.cur[1]
    code = main_product()

    # Bản pull cấp TÀI KHOẢN phủ mọi app cùng nhà (tên không mang mã dự án); bản
    # một-sản-phẩm giữ làm bản rớt về. Gán về sản phẩm bằng mã app, không đoán theo tên.
    by_adam = adam_map()
    f, _ = pick_daily(str(PAID / "Cleaned/asa_campaign_daily_usd_[0-9]*.csv"), need_from, need_to)
    if not f:
        f, _ = pick_daily(str(PAID / f"Cleaned/asa_campaign_daily_usd_{code}_*.csv"), need_from, need_to)
    if f:
        with open(f, encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                d = (r.get("date") or "")[:10]
                if not re.match(r"\d{4}-\d{2}-\d{2}", d):
                    continue
                if not (need_from.isoformat() <= d <= need_to.isoformat()):
                    continue
                adam = str(r.get("adamId") or "").strip()
                prod = by_adam.get(adam) if adam else code
                if not prod:
                    continue
                out[(prod, "Apple Search Ads", mkt_of(r.get("market")), "iOS",
                     (r.get("campaign") or r.get("campaignName") or "").strip())][d] += num(r.get("spend"))

    f, _ = pick_daily(str(PAID / f"Google Ads/google_ads_campaign_daily_*_{code}_*.csv"),
                      need_from, need_to)
    if f:
        with open(f, encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                d = (r.get("segments.date") or "")[:10]
                if not re.match(r"\d{4}-\d{2}-\d{2}", d):
                    continue
                if not (need_from.isoformat() <= d <= need_to.isoformat()):
                    continue
                name = (r.get("campaign.name") or "").strip()
                out[(code, "Google Ads", camp_mkt(name), plat_of(name) or "Android", name)][d] += \
                    num(r.get("metrics.costMicros"))

    f, _ = pick_daily(str(PAID / f"Meta/meta_engagement_daily_{code}_*.csv"), need_from, need_to)
    if f:
        with open(f, encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                d = (r.get("date_start") or r.get("date") or "")[:10]
                if not re.match(r"\d{4}-\d{2}-\d{2}", d):
                    continue
                if not (need_from.isoformat() <= d <= need_to.isoformat()):
                    continue
                name = (r.get("campaign_name") or "").strip()
                plat = (r.get("platform") or "").strip().lower()
                store = "iOS" if "ios" in plat else ("Android" if "android" in plat else (plat_of(name) or "Android"))
                out[(code, "Meta", mkt_of(r.get("country") or r.get("market")), store, name)][d] += num(r.get("spend"))

    f, _ = pick_daily(str(PAID / f"TikTok/tiktok_platform_daily_{code}_*.csv"), need_from, need_to)
    if f:
        with open(f, encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                d = (r.get("stat_time_day") or r.get("date") or "")[:10]
                if not re.match(r"\d{4}-\d{2}-\d{2}", d):
                    continue
                if not (need_from.isoformat() <= d <= need_to.isoformat()):
                    continue
                name = (r.get("campaign_name") or "").strip()
                store = (r.get("platform") or "").strip()
                store = "iOS" if store.lower().startswith("ios") else ("Android" if store else None)
                out[(code, "TikTok Ads", camp_mkt(name), store or (plat_of(name) or "*"), name)][d] += num(r.get("spend"))
    return out


def spend_obs(P: Period, add):
    """Ba loại quan sát máy tự đọc được: bắt đầu chi, ngừng chi, chi tiêu dịch mức.

    KHÔNG gọi là hành động. Chi tiêu về 0 có thể là hết ngân sách, nền tảng ngừng phân
    phối, hoặc gián đoạn thanh toán — không suy ra được ý định của người vận hành.
    """
    daily = _daily_campaign_spend(P)
    cur0, cur1 = (x.isoformat() for x in P.cur)
    pop0, pop1 = (x.isoformat() for x in P.pop)
    ch_cur = defaultdict(float)
    for (_prod, ch, _m, _p, _c), ser in daily.items():
        for d, v in ser.items():
            if cur0 <= d <= cur1:
                ch_cur[ch] += v

    for (prod, ch, mkt, plat, camp), ser in daily.items():
        days = sorted(d for d, v in ser.items() if v > 0)
        if not days:
            continue
        first, last = days[0], days[-1]
        # bắt đầu chi: ngày chi đầu tiên nằm TRONG cửa sổ và trước đó không có ngày nào
        if first > P.trend_from.isoformat():
            add("obs", prod, mkt, plat, ch, first, f"Bắt đầu chi {shortname(camp)}",
                f"Ngày đầu tiên có chi trong cửa sổ 8 tuần của campaign {camp}.", SRC_SPEND)
        # ngừng chi: sau ngày chi cuối còn ít nhất 3 ngày trong cửa sổ mà không chi
        if last < P.cur[1].isoformat():
            tail = [d for d in ser if d > last]
            if len(tail) >= 3:
                add("obs", prod, mkt, plat, ch, last, f"Ngừng chi {shortname(camp)}",
                    f"Ngày có chi cuối cùng của campaign {camp}; sau đó không còn chi "
                    "trong cửa sổ. Có thể do hết ngân sách, nền tảng ngừng phân phối, "
                    "hoặc gián đoạn thanh toán — bản ghi không nói được ý định.", SRC_SPEND)
        # dịch mức chi liền kỳ
        a = sum(v for d, v in ser.items() if pop0 <= d <= pop1)
        b = sum(v for d, v in ser.items() if cur0 <= d <= cur1)
        if a > 0 and b > 0 and ch_cur[ch] > 0 and b / ch_cur[ch] >= SHIFT_MIN_ABS:
            pct = (b - a) / a * 100
            if abs(pct) >= SHIFT_MIN_PCT:
                add("obs", prod, mkt, plat, ch, cur0,
                    f"Chi tiêu đổi {pct:+.1f}% · {shortname(camp)}".replace(".", ","),
                    f"Chi của campaign {camp}: kỳ liền trước → kỳ này, "
                    f"{pct:+.1f}%. Đây là quan sát, không phải thao tác.".replace(".", ","),
                    SRC_SPEND)


# -------------------------------------------------------------- gom + dọn
def build(P: Period, nt: dict, rec=None) -> dict:
    resolve_market_pool(P)
    ops = defaultdict(list)
    obs = defaultdict(list)

    def add(bucket, prod, mkt, plat, ch, d, label, detail, src):
        # Khoá mang MÃ SẢN PHẨM: một tài khoản quảng cáo chạy cho nhiều app, thiếu
        # chiều này thì thao tác của app A hiện trên báo cáo của app B.
        key = f"{prod or '*'}|{mkt}|{plat or '*'}|{ch}"
        (ops if bucket == "ops" else obs)[key].append(
            {"date": d[5:], "weeks": [iso(date.fromisoformat(d))], "short": label,
             "detail": detail, "src": src})

    google_ops(P, add, rec=rec)
    asa_ops(P, add, rec=rec)
    spend_obs(P, add)

    # `src` KHÔNG có giá trị mặc định cho ops: gán sẵn "sổ hành động nội bộ" cho mục
    # không khai nguồn nghĩa là một mục KHÔNG có bản ghi vẫn vào được bảng "Thao tác
    # đã triển khai" với một nguồn trông hợp lệ. `notes.validate` chặn từ đầu vào.
    for it in nt.get("paid_ops") or []:
        key = (f"{it.get('product', '*')}|{it.get('market', '*')}"
               f"|{it.get('platform', '*')}|{it['channel']}")
        ops[key].append({"date": it["date"], "weeks": it.get("weeks") or [],
                         "short": it["label"], "detail": it.get("detail", ""),
                         "src": (it.get("src") or "").strip()})
    for it in nt.get("paid_obs") or []:
        key = (f"{it.get('product', '*')}|{it.get('market', '*')}"
               f"|{it.get('platform', '*')}|{it['channel']}")
        obs[key].append({"date": it["date"], "weeks": it.get("weeks") or [],
                         "short": it["label"], "detail": it.get("detail", ""),
                         "src": (it.get("src") or SRC_LOG).strip()})

    # Dọn trùng trong ops: change history của kênh là bản ghi gốc, sổ nội bộ chỉ chép lại.
    for k in list(ops):
        keep, seen = [], []
        for a in sorted(ops[k], key=lambda z: 0 if SRC_CHANGE in z.get("src", "") else 1):
            nums, camp = sig(a["short"])
            if any(a["date"] == d and nums and nums == n2 and (not camp or not c2 or camp == c2)
                   for d, n2, c2 in seen):
                continue
            seen.append((a["date"], nums, camp))
            keep.append(a)
        ops[k] = sorted(keep, key=lambda z: z["date"], reverse=True)

    # Quan sát: bỏ dòng nói về giá thầu (đã có bản ghi thật ở ops) và dòng trùng thao tác.
    for k in list(obs):
        op_sig = [(a["date"], *sig(a["short"])) for a in ops.get(k, [])]
        keep = []
        for a in obs[k]:
            if re.search(r"tCPA|[Bb]id|giá thầu", a["short"]):
                continue
            nums, camp = sig(a["short"])
            if any(a["date"] == d and ((nums and nums == n2) or (camp and camp == c2))
                   for d, n2, c2 in op_sig):
                continue
            keep.append(a)
        obs[k] = sorted(keep, key=lambda z: z["date"], reverse=True)

    return {"ops": dict(ops), "obs": {k: v for k, v in obs.items() if v},
            "gaps": nt.get("data_gaps") or []}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Thao tác vs quan sát của tab Paid Ads")
    ap.add_argument("--week", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    P = Period.from_iso_week(a.week) if a.week else Period.latest_complete()
    nt = load_notes(P.label)
    rec = manifest.Recorder("ops_paid")
    res = build(P, nt, rec=rec)
    OUT = Path(a.out) if a.out else (REPORT_DIR / P.label)
    OUT.mkdir(parents=True, exist_ok=True)
    rec.write(OUT)
    p = OUT / "paid_ops.json"
    p.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    no = sum(len(v) for v in res["ops"].values())
    nb = sum(len(v) for v in res["obs"].values())
    print(f"Ghi {p} | {no} thao tác có bản ghi | {nb} quan sát từ chi tiêu")
    for k in sorted(res["ops"]):
        for x in res["ops"][k][:2]:
            print(f"  OP  {k:30s} {x['date']:12s} {x['short'][:58]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
