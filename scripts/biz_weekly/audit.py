#!/usr/bin/env python3
"""audit.py — rà ĐỘC LẬP độ chính xác của `<nhóm>_facts.json` trước khi viết báo cáo.

Không tin bộ tính số: cộng lại từ dòng ngày của Business Metrics bằng pandas thuần (không qua
build_bus.payload), đọc thẳng file chi phí chung, tính lại mọi chỉ số dẫn xuất theo công thức nguồn,
rồi so từng con số với facts. Kèm các phép khép (Re = IAP+Admob+Mobile+Web, User tổng = Ads+Organic,
ME 7 khoản), chuỗi xu hướng tuần, đơn vị khai cho mọi chỉ số được in, và (tuỳ chọn) đối chiếu tổng
tháng trên đĩa với chính Power BI.

Dùng:
    python scripts/biz_weekly/audit.py --group <nhóm> --week <nhãn tuần>          # vd 2026-09-13_2026-09-19
    python scripts/biz_weekly/audit.py --group <nhóm> --week <nhãn tuần> --powerbi   # + đối chiếu Power BI
Ghi `Portfolio/Audited/biz-weekly/<tuần>/<nhóm>_audit.md`. Mã thoát 1 nếu có điểm lệch.
"""
from __future__ import annotations

import argparse
import glob
import json
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402
import render_md as R  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

PERIODS = ("cur", "pop", "yoy")
RAW_MAP = {"re": "Re", "iap": "IAP", "admob": "Admob", "mobile": "Mobile", "web": "Web",
           "orders": "Số đơn", "users": "User tổng", "users_ads": "User Ads", "users_org": "User Organic",
           "me_ads_i": "ME Ads Install"}
OH_MAP = {"me_book": "ME Booking", "me_brand": "ME Branding", "me_tool": "ME Tool", "me_hr": "Lương NS"}
#: lệch tuyệt đối cho phép: facts làm tròn từng ô (≤0,5 VND/ô × vài chục ô)
TOL_ABS = 60.0
TOL_REL = 1e-6


def close(a, b) -> bool:
    if a is None and b in (None, 0):
        return True
    if b is None and a in (None, 0):
        return True
    if a is None or b is None:
        return False
    return abs(a - b) <= max(TOL_ABS, TOL_REL * max(abs(a), abs(b)))


def windows_of(f: dict) -> dict:
    p = f["_period"]
    return {k: (date.fromisoformat(p[k][0]), date.fromisoformat(p[k][1])) for k in PERIODS}


def raw_sums(bb, code: str, a: date, b: date) -> dict:
    df = F.raw_daily(bb, code, a, b)
    out = {k: (float(df[c].sum()) if c in df else None) for k, c in RAW_MAP.items()}
    return out


def overhead_sums(product, code: str, a: date, b: date) -> dict:
    import pandas as pd
    base = product.raw_dir("Business Metrics", code=code)
    pref = product.file_prefix(code)
    frames = []
    for y in range(a.year, b.year + 1):
        for f in glob.glob(str(base / str(y) / (pref + "busMetrics_Overhead_" + str(y) + ".csv"))):
            frames.append(pd.read_csv(f))
    if not frames:
        return {k: None for k in OH_MAP}
    df = pd.concat(frames)
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce", format="mixed")
    df = df[(df["Date"] >= pd.Timestamp(a)) & (df["Date"] <= pd.Timestamp(b))]
    out = {}
    for k, c in OH_MAP.items():
        if c not in df:
            out[k] = None
            continue
        s = pd.to_numeric(df[c], errors="coerce")
        out[k] = float(s.sum()) if s.notna().any() else None
    return out


def derived(s: dict, me_total) -> dict:
    d = lambda x, y: (x / y) if (x is not None and y) else None  # noqa: E731
    arppu_num = (s["iap"] or 0) + (s["mobile"] or 0) + (s["web"] or 0)
    return {
        "cr_tong": d(s["orders"], s["users"]),
        "arppu": d(arppu_num, s["orders"]),
        "cpi_ads": d(s["me_ads_i"], s["users_ads"]),
        "me_re": d(me_total, s["re"]),
        "me_re_noadmob": d(me_total, (s["re"] or 0) - (s["admob"] or 0)),
        "net": ((s["re"] or 0) - (s["admob"] or 0) - me_total) if me_total is not None else None,
        "cpo_ads": d(s["me_ads_i"], s["orders"]),
        "re_per_me_ads": d(s["re"], s["me_ads_i"]),
    }


def audit(group: str, week: str, powerbi: bool) -> tuple[list, list]:
    grp, _ = F.load_group(group)
    products = list(grp["products"])
    F._bootstrap(products)
    import build_bus as bb  # noqa: E402
    import product  # noqa: E402

    f = json.loads((F.out_dir(week) / f"{group}_facts.json").read_text(encoding="utf-8"))
    W = windows_of(f)
    fails, notes = [], []
    #: bản sớm: facts cố ý để trống kỳ cur của mọi chỉ số dựa trên User tổng (nguồn chưa về đủ)
    early = set(F.USER_METRICS) if f.get("_ban_som") else set()
    if early:
        notes.append("BẢN SỚM — User tổng tuần báo cáo chưa về đủ; không rà các chỉ số dựa trên user ở kỳ này")

    for code in products:
        h = f["products"][code]["headline"]
        masked = set(h.get("_khong_cung_pham_vi_chi_phi") or [])
        for p in PERIODS:
            a, b = W[p]
            s = raw_sums(bb, code, a, b)
            oh = overhead_sums(product, code, a, b)
            # 1. số cộng được: raw vs facts
            for k, v in s.items():
                if p == "cur" and k in early:
                    continue
                if not close(v, h[k][p]):
                    fails.append(f"{code} · {p} · {R._NAME.get(k, k)}: cộng lại từ dòng ngày = {v:,.0f}, facts = {h[k][p]}")
            for k, v in oh.items():
                fv = h[k][p]
                if not close(v, fv):
                    fails.append(f"{code} · {p} · {R._NAME.get(k, k)}: file chi phí chung = {v}, facts = {fv}")
            # 2. phép khép trên số độc lập
            parts = sum((s[k] or 0) for k in ("iap", "admob", "mobile", "web"))
            if not close(parts, s["re"]):
                fails.append(f"{code} · {p} · Re ≠ IAP+Admob+Mobile+Web ({s['re']:,.0f} so với {parts:,.0f})")
            if s["users"] is not None and not (p == "cur" and early) and not close((s["users_ads"] or 0) + (s["users_org"] or 0), s["users"]):
                fails.append(f"{code} · {p} · User tổng ≠ User Ads + User Organic")
            # 3. chỉ số dẫn xuất tính lại
            me_total = h["me_total"][p]
            if me_total is not None:
                me_ind = (h["me"][p] or 0) + sum((oh[k] or 0) for k in OH_MAP)
                if not close(me_ind, me_total):
                    fails.append(f"{code} · {p} · ME (7 khoản) = {me_total:,.0f} nhưng ME Ads + 4 khoản chung = {me_ind:,.0f}")
            for k, v in derived(s, me_total).items():
                if p in masked and k in F.COST_SCOPE_METRICS:
                    continue
                if p == "cur" and k in early:
                    continue
                fv = h[k][p]
                if v is None and fv is None:
                    continue
                if v is None or fv is None or abs(v - fv) > 1e-6 * max(1.0, abs(v)):
                    fails.append(f"{code} · {p} · {R._NAME.get(k, k)}: tính lại = {v}, facts = {fv}")
        # 4. chuỗi xu hướng: Re + Số đơn từng tuần, năm nay và năm trước
        for block in ("trend", "trend_prev_year"):
            rows = f[block]["products"][code]
            for i, r in enumerate(rows):
                w = r["week"]
                if "_" in w:
                    a, b = (date.fromisoformat(x) for x in w.split("_"))
                else:
                    y, n = w.split("-W")
                    a = date.fromisocalendar(int(y), int(n), 1)
                    b = a + timedelta(days=6)
                s = raw_sums(bb, code, a, b)
                for k in ("re", "orders", "users"):
                    if early and block == "trend" and i == len(rows) - 1 and k in early:
                        continue
                    if not close(s[k], r.get(k)):
                        fails.append(f"{code} · {block} {F.week_label_vn(w)} · {R._NAME[k]}: cộng lại = {s[k]:,.0f}, facts = {r.get(k)}")
        # 5. tuần sau (chỉ khi đủ ngày)
        nw = f.get("next_week", {}).get("products", {}).get(code) or {}
        if nw.get("du_ngay"):
            a, b = date.fromisoformat(f["next_week"]["tu"]), date.fromisoformat(f["next_week"]["den"])
            s = raw_sums(bb, code, a, b)
            if not close(s["re"], nw["re"]):
                fails.append(f"{code} · tuần sau · Re: cộng lại = {s['re']:,.0f}, facts = {nw['re']}")
        # 6. paid: tổng chi các kênh so ME Ads Install
        for p, rec in (f["products"][code]["paid"].get("doi_chieu_bm") or {}).items():
            if rec["lech_pct"] is not None and abs(rec["lech_pct"]) > F.RECONCILE_PCT:
                notes.append(f"{code} · {p} · tổng chi paid lệch ME Ads Install {rec['lech_pct']:+.1f}% — "
                             f"bảng kênh của kỳ này chỉ để tham khảo, phân rã CPI đã tự bỏ")

    # 7. nhóm = Σ app
    g = f["group"]["headline"]
    for k in RAW_MAP:
        for p in PERIODS:
            if p == "cur" and k in early:
                continue
            sm = sum((f["products"][c]["headline"][k][p] or 0) for c in products)
            if g[k][p] is not None and not close(sm, g[k][p]):
                fails.append(f"Nhóm · {p} · {R._NAME[k]}: {g[k][p]} ≠ Σ app {sm}")
    # 8. đơn vị: mọi chỉ số có nhãn phải có đơn vị khai
    for k in R._NAME:
        if k not in R.UNIT:
            fails.append(f"Chỉ số {R._NAME[k]} chưa khai đơn vị (render_md.UNIT)")
    # 9. Power BI (tuỳ chọn): tổng tháng trên đĩa so với chính Power BI
    if powerbi:
        months = sorted({(W[p][0].replace(day=1), W[p][1]) for p in PERIODS})
        for code in products:
            for a, b in months:
                end = min(b, date.today() - timedelta(days=1))
                cmd = [sys.executable, "scripts/powerbi_api_pull.py", "--product", code,
                       "--start", a.isoformat(), "--end", end.isoformat(), "--verify"]
                r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
                txt = (r.stdout + r.stderr)
                if "[ĐỎ]" in txt or r.returncode not in (0,):
                    fails.append(f"{code} · Power BI {a:%m/%Y}: đĩa lệch Power BI — {txt.strip().splitlines()[-1] if txt.strip() else r.returncode}")
                else:
                    notes.append(f"{code} · Power BI {a:%m/%Y}: tổng trên đĩa khớp Power BI")
    return fails, notes


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--group", required=True)
    ap.add_argument("--week", required=True, help="nhãn tuần như tên thư mục trong Portfolio/Audited/biz-weekly/")
    ap.add_argument("--powerbi", action="store_true", help="đối chiếu thêm tổng tháng trên đĩa với Power BI")
    a = ap.parse_args(argv)
    fails, notes = audit(a.group, a.week, a.powerbi)
    out = F.out_dir(a.week) / f"{a.group}_audit.md"
    lines = [f"# Rà độ chính xác số — {a.group} · {F.week_label_vn(a.week)}", "",
             f"Kết quả: **{'ĐẠT' if not fails else 'CÓ ĐIỂM LỆCH'}** · {len(fails)} điểm lệch · {len(notes)} ghi chú", ""]
    if fails:
        lines += ["## Điểm lệch", ""] + [f"- {x}" for x in fails] + [""]
    if notes:
        lines += ["## Ghi chú", ""] + [f"- {x}" for x in notes] + [""]
    lines += ["## Đã kiểm", "",
              "- Re, IAP, Admob, Mobile, Web, Số đơn, User tổng/Ads/Organic, ME Ads Install: cộng lại từ dòng ngày, 3 kỳ, từng app.",
              "- ME Booking, ME Branding, ME Tool, Lương NS: đọc thẳng file chi phí chung.",
              "- Phép khép: Re = IAP + Admob + Mobile + Web; User tổng = User Ads + User Organic; ME (7 khoản).",
              "- Chỉ số dẫn xuất tính lại: %CR_Tổng, ARPPU, CPI Ads, Me/Re, Me/Re NoAdmob, Lợi nhuận ròng, ME Ads Install / Số đơn, Re / ME Ads Install.",
              "- Chuỗi 8 tuần năm nay + năm trước (Re, Số đơn, User tổng) và tuần sau.",
              "- Nhóm = tổng các app; mọi chỉ số có nhãn đều khai đơn vị."]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[audit] {'ĐẠT' if not fails else 'CÓ ĐIỂM LỆCH'} · {len(fails)} lệch · {len(notes)} ghi chú → {out.relative_to(ROOT)}")
    for x in fails[:30]:
        print("  ✗", x)
    for x in notes[:10]:
        print("  ·", x)
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
