#!/usr/bin/env python3
"""Loop Framework — VERIFIER 'tofu' (demand-gen / TOFU). CHỜ DATA META ĐỂ CALIBRATE.

Cho context meta·prospecting, tiktok·prospecting. Outcome đo được = GIỮ ATTENTION (ThruPlay),
KHÔNG phải conversion (cold audience chưa sẵn sàng). Conversion + outbound-CTR chỉ THEO DÕI ở
MEASURE, KHÔNG chấm. Thiết kế intent — số thật sẽ chốt khi nối Meta. KHÔNG chạy được cho tới khi
có adapter cung cấp metric thruplay/3s-view per asset.

ThruPlay là tín hiệu cấp VIDEO → gán per text-asset kiểu 'tham gia' (Dynamic Creative). Thiếu
ThruPlay per-asset → lùi cost/3s-view.
"""
import statistics
from collections import defaultdict

VERSION = "tofu-v0 (chờ data Meta calibrate)"
APPROVED_BY = "Leader MKT - LuongTD (design intent)"
APPROVED_DATE = "2026-06-27"
MONEY_FIELD = "cost_per_thruplay"       # trục discrimination khi audit (thấp = tốt)

CONFIG = {
    "min_impr": 2000, "min_thruplay": 50,
    "w_cost_per_thruplay": 0.45, "w_hold_rate": 0.35, "w_thruplay_volume": 0.20,
    "win_pct": 0.75, "cut_pct": 0.25, "min_group": 4,
    "bait_hook_pct": 0.66, "bait_hold_pct": 0.33,   # hook cao + hold thấp = "hook lừa" → CUT
}

# Unit cần các field (do adapter Meta cung cấp khi có): impr, three_sec, thruplay, cost.
# Derived: cost_per_thruplay = cost/thruplay; hold_rate = thruplay/three_sec; hook_rate = three_sec/impr.


def _pct_rank(value, sorted_vals):
    n = len(sorted_vals)
    if n <= 1:
        return 0.5
    return sum(1 for v in sorted_vals if v < value) / (n - 1)


def _derive(u):
    impr = u.get("impr", 0); tp = u.get("thruplay", 0); s3 = u.get("three_sec", 0)
    cost = u.get("cost", 0)
    u["cost_per_thruplay"] = round(cost / tp) if tp else None
    u["hold_rate"] = round(tp / s3 * 100, 2) if s3 else 0
    u["hook_rate"] = round(s3 / impr * 100, 3) if impr else 0
    return u


def score(units):
    cfg = CONFIG
    groups = defaultdict(list)
    for u in units:
        _derive(u)
        u["rankable"] = (u["text"] != "" and u.get("impr", 0) >= cfg["min_impr"]
                         and u.get("thruplay", 0) >= cfg["min_thruplay"])
        # TOFU peer group: thêm placement
        groups[(u["market"], u["language"], u.get("placement", ""), u["field_type"])].append(u)

    for gus in groups.values():
        rank = [u for u in gus if u["rankable"]]
        if len(rank) < cfg["min_group"]:
            for u in gus:
                u["tier"] = "SMALL_GROUP" if u["rankable"] else "INSUFFICIENT"
                u["composite"] = None; u["clickbait"] = False
            continue
        cpt = sorted(u["cost_per_thruplay"] for u in rank)
        holds = sorted(u["hold_rate"] for u in rank)
        vols = sorted(u["thruplay"] for u in rank)
        hooks = sorted(u["hook_rate"] for u in rank)
        for u in gus:
            if not u["rankable"]:
                u["tier"] = "INSUFFICIENT"; u["composite"] = None; u["clickbait"] = False
                continue
            eff_p = 1 - _pct_rank(u["cost_per_thruplay"], cpt)
            hold_p = _pct_rank(u["hold_rate"], holds)
            vol_p = _pct_rank(u["thruplay"], vols)
            hook_p = _pct_rank(u["hook_rate"], hooks)
            comp = (cfg["w_cost_per_thruplay"] * eff_p + cfg["w_hold_rate"] * hold_p
                    + cfg["w_thruplay_volume"] * vol_p)
            u["eff_pct"] = round(eff_p, 3); u["vol_pct"] = round(vol_p, 3)
            u["composite"] = round(comp, 4)
            # anti-bait: hook cao nhưng KHÔNG giữ được
            u["clickbait"] = (hook_p >= cfg["bait_hook_pct"] and hold_p <= cfg["bait_hold_pct"])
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
    agg = defaultdict(lambda: {"n": 0, "impr": 0, "thruplay": 0, "cost": 0, "cpts": [], "holds": []})
    for u in units:
        a = agg[f"{u['market']}|{u['language']}|{u.get('placement','')}|{u['field_type']}"]
        a["n"] += 1; a["impr"] += u.get("impr", 0); a["thruplay"] += u.get("thruplay", 0)
        a["cost"] += u.get("cost", 0)
        if u.get("rankable"):
            if u.get("cost_per_thruplay"):
                a["cpts"].append(u["cost_per_thruplay"])
            a["holds"].append(u.get("hold_rate", 0))
    out = {}
    for k, a in agg.items():
        out[k] = {"n_units": a["n"], "impr": a["impr"], "thruplay": a["thruplay"], "cost": a["cost"],
                  "cost_per_thruplay_median": round(statistics.median(a["cpts"])) if a["cpts"] else None,
                  "hold_rate_median": round(statistics.median(a["holds"]), 2) if a["holds"] else None}
    return out
