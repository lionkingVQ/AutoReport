#!/usr/bin/env python3
"""selftest.py — phép tự kiểm của bộ tính số báo cáo kinh doanh tuần.

Chạy trên `<nhóm>_facts.json` đã dựng (không đọc lại nguồn):
  1. Re = IAP + Admob + Mobile + Web (từng app, từng kỳ, lệch ≤ 1 VND/lát).
  2. Tổng nhóm = Σ từng app ở mọi trường cộng được.
  3. Phân rã Δ Re khép: ΔAdmob + ΔWeb + ΔUser + ΔCR + ΔARPPU = Δ Re (phần dư ≈ 0).
  4. Trọng số đóng góp Δ của các app cộng ra 100%.
  5. CR mix + rate = CR_cur − CR_base; ARPPU mix + price (+ dư) = ARPPU_cur − ARPPU_base.
  6. Đục lỗ: bơm lệch vào bản sao → các phép trên PHẢI đỏ (phép kiểm còn sống).

Dùng:
    python scripts/biz_weekly/selftest.py --group <nhóm> --week 2026-W37
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

SUMMABLE = ("re", "iap", "admob", "mobile", "web", "transfer", "orders", "orders_app", "users",
            "users_ads", "users_org", "me", "me_market", "me_product")
TOL = 2.0


def check(f: dict) -> list:
    errs = []
    n = len(f["_products"])
    for code, e in f["products"].items():
        h = e["headline"]
        for p in ("cur", "pop", "yoy"):
            parts = sum((h[k][p] or 0) for k in ("iap", "admob", "mobile", "web"))
            if h["re"][p] is not None and abs(parts - h["re"][p]) > TOL * 40:
                errs.append(f"[1] {code}.{p}: Re {h['re'][p]:,.0f} ≠ IAP+Admob+Mobile+Web {parts:,.0f}")
        for base in ("pop", "yoy"):
            d = e["decomp"][base]
            if d:
                # bản sớm tách theo Số đơn × ARPPU (user/cr = None) — cộng nhánh nào có giá trị
                s = sum(d["parts"].get(k) or 0 for k in ("admob", "web", "user", "cr", "don", "arppu"))
                if abs(s - d["total"]) > TOL * 40:
                    errs.append(f"[3] {code}.{base}: Σ nhánh {s:,.0f} ≠ Δ Re {d['total']:,.0f}")
            m = e["cr_mix_rate"][base]
            if m and abs((m["mix"] + m["rate"]) - (m["cr_cur"] - m["cr_base"])) > 1e-9:
                errs.append(f"[5] {code}.{base}: CR mix+rate không khép")
            a = e["arppu_mix_price"][base]
            if a and abs((a["mix"] + a["price"] + a["du"]) - (a["arppu_cur"] - a["arppu_base"])) > 1e-6:
                errs.append(f"[5] {code}.{base}: ARPPU mix+price không khép")
    g = f["group"]["headline"]
    for k in SUMMABLE:
        for p in ("cur", "pop", "yoy"):
            s = sum((f["products"][c]["headline"][k][p] or 0) for c in f["_products"])
            if g[k][p] is not None and abs(s - g[k][p]) > TOL * n:
                errs.append(f"[2] nhóm.{k}.{p}: {g[k][p]:,.0f} ≠ Σ app {s:,.0f}")
    for base in ("pop", "yoy"):
        sh = [f["products"][c].get("share_of_group_d", {}).get(base) for c in f["_products"]]
        if all(x is not None for x in sh) and abs(sum(sh) - 100) > 0.01:
            errs.append(f"[4] trọng số Δ {base} cộng ra {sum(sh):.2f}% ≠ 100%")
    return errs


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--group", required=True)
    ap.add_argument("--week", required=True)
    a = ap.parse_args(argv)
    f = json.loads((F.out_dir(a.week) / f"{a.group}_facts.json").read_text(encoding="utf-8"))
    fails = []

    errs = check(f)
    print(f"[tự kiểm] số thật: {len(errs)} điểm chưa đạt")
    for e in errs[:10]:
        print("   ", e)
    if errs:
        fails.append("số thật chưa qua")

    code = f["_products"][0]
    # bản sớm: kỳ cur không có user, phân rã tách Số đơn × ARPPU, không có CR mix → đục lỗ chỗ tương ứng
    early = bool(f.get("_ban_som"))
    up, dk = ("pop", "don") if early else ("cur", "cr")
    probes = {
        "[1]": lambda x: x["products"][code]["headline"]["iap"].__setitem__("cur", x["products"][code]["headline"]["iap"]["cur"] + 1_000_000),
        "[2]": lambda x: x["group"]["headline"]["users"].__setitem__(up, x["group"]["headline"]["users"][up] + 50),
        "[3]": lambda x: x["products"][code]["decomp"]["pop"]["parts"].__setitem__(dk, x["products"][code]["decomp"]["pop"]["parts"][dk] + 5_000_000),
        "[4]": lambda x: x["products"][code]["share_of_group_d"].__setitem__("pop", x["products"][code]["share_of_group_d"]["pop"] + 3),
    }
    if not early:
        probes["[5]"] = lambda x: x["products"][code]["cr_mix_rate"]["pop"].__setitem__("mix", x["products"][code]["cr_mix_rate"]["pop"]["mix"] + 0.01)
    for tag, poke in probes.items():
        g = copy.deepcopy(f)
        poke(g)
        hit = [e for e in check(g) if e.startswith(tag)]
        print(f"[tự kiểm] đục lỗ {tag}: {'đỏ đúng chỗ' if hit else 'KHÔNG kêu'}")
        if not hit:
            fails.append(f"phép {tag} không kêu khi bị đục lỗ")

    print("[tự kiểm] " + ("ĐẠT" if not fails else "CHƯA ĐẠT: " + "; ".join(fails)))
    return 0 if not fails else 1


if __name__ == "__main__":
    raise SystemExit(main())
