#!/usr/bin/env python3
"""Loop Framework — VERIFIER 'capture' (high-intent / capture demand).

ĐÃ DUYỆT 27/06/2026 bởi Leader MKT - LuongTD. Dùng cho context google-uac·new (+ sau:
google-search, *·retargeting). Chấm bằng SỐ THẬT, KHÔNG dùng nhãn nền tảng.
Đổi bất kỳ giá trị nào trong CONFIG = verifier v2 → TRÌNH DUYỆT lại + chạy audit lại.
"""
import statistics
from collections import defaultdict, Counter

VERSION = "capture-v1"
APPROVED_BY = "Leader MKT - LuongTD"
APPROVED_DATE = "2026-06-27"
MONEY_FIELD = "cost_per_conv"          # trục discrimination khi audit (thấp = tốt)

CONFIG = {
    "min_impr": 500, "min_clicks": 30, "min_conv": 10,
    "w_cost_per_conv": 0.50, "w_ctr": 0.30, "w_conv_volume": 0.20,
    "win_pct": 0.75, "cut_pct": 0.25, "min_group": 4,
    "clickbait_ctr_pct": 0.66, "clickbait_eff_pct": 0.33,
}


def _pct_rank(value, sorted_vals):
    n = len(sorted_vals)
    if n <= 1:
        return 0.5
    return sum(1 for v in sorted_vals if v < value) / (n - 1)


def score(units):
    cfg = CONFIG
    groups = defaultdict(list)
    for u in units:
        u["rankable"] = (u["text"] != "" and u["impr"] >= cfg["min_impr"]
                         and u["clicks"] >= cfg["min_clicks"]
                         and u["conv"] is not None and u["conv"] >= cfg["min_conv"])
        groups[(u["market"], u["language"], u["field_type"])].append(u)

    for gus in groups.values():
        rank = [u for u in gus if u["rankable"]]
        if len(rank) < cfg["min_group"]:
            for u in gus:
                u["tier"] = "SMALL_GROUP" if u["rankable"] else "INSUFFICIENT"
                u["composite"] = None
                u["clickbait"] = False
            continue
        ctrs = sorted(u["ctr"] for u in rank)
        costs = sorted(u["cost_per_conv"] for u in rank)
        vols = sorted(u["conv"] for u in rank)
        for u in gus:
            if not u["rankable"]:
                u["tier"] = "INSUFFICIENT"; u["composite"] = None; u["clickbait"] = False
                continue
            ctr_p = _pct_rank(u["ctr"], ctrs)
            eff_p = 1 - _pct_rank(u["cost_per_conv"], costs)
            vol_p = _pct_rank(u["conv"], vols)
            comp = (cfg["w_ctr"] * ctr_p + cfg["w_cost_per_conv"] * eff_p
                    + cfg["w_conv_volume"] * vol_p)
            u["ctr_pct"] = round(ctr_p, 3); u["eff_pct"] = round(eff_p, 3)
            u["vol_pct"] = round(vol_p, 3); u["composite"] = round(comp, 4)
            u["clickbait"] = (ctr_p >= cfg["clickbait_ctr_pct"]
                              and eff_p <= cfg["clickbait_eff_pct"])
        comps = sorted(u["composite"] for u in rank)
        for u in rank:
            cp = _pct_rank(u["composite"], comps)
            if u["clickbait"]:
                u["tier"] = "CUT"
            elif cp >= cfg["win_pct"]:
                u["tier"] = "WIN"
            elif cp <= cfg["cut_pct"]:
                u["tier"] = "CUT"
            else:
                u["tier"] = "MID"
    return units


def build_aggregates(units):
    agg = defaultdict(lambda: {"n": 0, "impr": 0, "clicks": 0, "conv": 0.0, "cost": 0,
                               "ctrs": [], "cpcs": []})
    for u in units:
        a = agg[f"{u['market']}|{u['language']}|{u['field_type']}"]
        a["n"] += 1; a["impr"] += u["impr"]; a["clicks"] += u["clicks"]
        a["conv"] += u["conv"] or 0; a["cost"] += u["cost"]
        if u.get("rankable"):
            a["ctrs"].append(u["ctr"])
            if u["cost_per_conv"]:
                a["cpcs"].append(u["cost_per_conv"])
    out = {}
    for k, a in agg.items():
        out[k] = {"n_units": a["n"], "impr": a["impr"], "clicks": a["clicks"],
                  "conv": round(a["conv"], 1), "cost": a["cost"],
                  "ctr_median": round(statistics.median(a["ctrs"]), 3) if a["ctrs"] else None,
                  "cost_per_conv_median": round(statistics.median(a["cpcs"])) if a["cpcs"] else None}
    return out
