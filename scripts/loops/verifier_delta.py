#!/usr/bin/env python3
"""Loop Framework — VERIFIER 'delta' (trước/sau một thay đổi, bóc đối chứng). PRODUCT-AGNOSTIC.

CHỜ DUYỆT (Leader MKT): dùng cho các context family `change` (`change--google-ads--all`, `change--asa--all`). Đổi CONFIG = verifier v2 → trình duyệt lại + audit lại.

Trục chấm (số thật cấp campaign, KHÔNG dùng nhãn nền tảng):
  eff = -(Δ CPA ròng so với đối chứng)      CPA = cost / chuyển đổi, âm = rẻ hơn = tốt
  vol = Δ chuyển đổi/ngày ròng so với đối chứng
Bậc (chỉ chấm khi: không bị thay đổi khác chồng khung, đủ mẫu ở cả 2 cửa sổ, CÓ đối chứng). Với T = ngưỡng (sàn 10% hoặc
phân vị 80 của nhiễu nền — ngày giả — của chính sản phẩm, lấy số lớn hơn) và V = ngưỡng lượng (sàn 25% hoặc nhiễu nền):
  WIN : (eff ≥ +T và vol ≥ -T)  hoặc  (eff ≥ -T/2 và vol ≥ +V)   — rẻ hơn mà không mất lượng, hoặc mở lượng mà giá giữ nguyên
  CUT : (eff ≤ -T và vol < +V)  hoặc  (vol ≤ -max(30%,V) và eff < +T)  — đắt hơn mà không bù lượng, hoặc mất lượng mà không rẻ hơn
  MID : còn lại (đánh đổi giá↔lượng, hoặc nằm trong nhiễu)
Không có đối chứng → `NO_CONTROL` (có số thô, KHÔNG xếp bậc: số thô còn dính mùa vụ/giá thầu chung).
Bậc là TƯƠNG QUAN CÓ HƯỚNG: người chỉnh thường chỉnh SAU khi CPA xấu đi → hồi quy về trung bình có thể giả làm "WIN".
`audit` đo nhiễu nền bằng ngày GIẢ (placebo) để biết ngưỡng 10%/25% có thoát khỏi nhiễu không.
"""
import statistics
from collections import defaultdict

VERSION = "delta-v0"
APPROVED_BY = "(chờ duyệt - Leader MKT)"
APPROVED_DATE = None
MONEY_FIELD = "net_cpa_delta"

CONFIG = {
    "win_eff": 0.10, "win_vol_floor": -0.10,
    "win_alt_eff_floor": -0.05, "win_alt_vol": 0.25,
    "cut_eff": -0.10, "cut_vol_cap": 0.25,
    "cut_vol_loss": -0.30, "cut_eff_cap": 0.10,
}


def _f(x):
    try:
        return None if x in ("", None) else float(x)
    except Exception:
        return None


def thresholds(noise_cpa=None, noise_vol=None, cfg=CONFIG):
    """Ngưỡng = max(sàn cứng, phân vị 80 của nhiễu nền đo bằng ngày giả của CHÍNH sản phẩm). Chưa đo được nhiễu → dùng sàn."""
    te = max(cfg["win_eff"], noise_cpa or 0.0)
    tv = max(cfg["win_alt_vol"], noise_vol or 0.0)
    return {"eff": te, "eff_alt": cfg["win_alt_eff_floor"] * te / cfg["win_eff"], "vol": tv,
            "vol_floor": cfg["win_vol_floor"] * te / cfg["win_eff"], "vol_loss": -max(-cfg["cut_vol_loss"], tv)}


def tier_of(eff, vol, noise_cpa=None, noise_vol=None, cfg=CONFIG):
    t = thresholds(noise_cpa, noise_vol, cfg)
    if (eff >= t["eff"] and vol >= t["vol_floor"]) or (eff >= t["eff_alt"] and vol >= t["vol"]):
        return "WIN"
    if (eff <= -t["eff"] and vol < t["vol"]) or (vol <= t["vol_loss"] and eff < t["eff"]):
        return "CUT"
    return "MID"


def score(units):
    for u in units:
        u["clickbait"] = False
        st = u.get("status", "")
        net, vol = _f(u.get("net_cpa_delta")), _f(u.get("net_conv_pd_delta"))
        u["has_control"] = net is not None
        u["composite"] = None
        if st == "CONFOUNDED":
            u["tier"] = "CONFOUNDED"
        elif st != "OK":
            u["tier"] = "INSUFFICIENT"
        elif net is None or vol is None:
            u["tier"] = "NO_CONTROL"
        else:
            eff = -net
            u["tier"] = tier_of(eff, vol, _f(u.get("noise_cpa")), _f(u.get("noise_vol")))
            u["composite"] = round(0.6 * max(-1, min(1, eff)) + 0.4 * max(-1, min(1, vol)), 4)
    return units


def _med(v):
    v = [x for x in v if x is not None]
    return round(statistics.median(v), 4) if v else None


def build_aggregates(units):
    groups = defaultdict(list)
    for u in units:
        groups[u["field_type"]].append(u)
        groups[f"{u['market']}|{u['field_type']}"].append(u)
        groups["_all"].append(u)
    out = {}
    for k, us in groups.items():
        tiers = defaultdict(int)
        for u in us:
            tiers[u["tier"]] += 1
        scored = [u for u in us if u["tier"] in ("WIN", "MID", "CUT")]
        out[k] = {"n_units": len(us), "tiers": dict(tiers), "n_scored": len(scored),
                  "win_pct": round(100 * tiers["WIN"] / len(scored), 1) if scored else None,
                  "cut_pct": round(100 * tiers["CUT"] / len(scored), 1) if scored else None,
                  "net_cpa_delta_median": _med([_f(u.get("net_cpa_delta")) for u in scored]),
                  "net_conv_pd_delta_median": _med([_f(u.get("net_conv_pd_delta")) for u in scored])}
    return out


# =====================================================================================================================
# delta-v1 — THÊM cho context `autopilot--google-ads--all` (vỏ: verifier_delta_v1.py). Mọi thứ ở TRÊN (delta-v0) giữ
# nguyên từng dòng: context `change--*` vẫn chấm bằng v0. CHỜ DUYỆT sau audit; trước đó gate vàng (bài học chỉ sinh đề xuất).
#
# v1 = v0 (cùng ngưỡng sàn / nhiễu nền, cùng bậc WIN/MID/CUT) + bốn phần:
#   1. ĐỐI CHỨNG ORGANIC: trục lượng = Δ lượt cài/ngày của camp ÷ Δ lượt cài organic cùng thị trường (cùng cửa sổ).
#      Autopilot hay đổi nhiều camp cùng thị trường một lúc → đối chứng camp trả phí thường rỗng; organic sạch hơn.
#      Trục giá (CPA) vẫn bóc bằng đối chứng camp trả phí; chỉ có organic → giá CHƯA bóc đối chứng → trần bậc MID.
#   2. ε (độ co giãn) = Δ lượng ròng ÷ Δ đòn bẩy (ratio − 1), CÓ DẤU theo hướng bước: bước giảm mà mất lượng → ε dương
#      (cùng độ lớn với "Δconversion% ÷ |ΔtCPA%|" của plan §3.4 khi ép giảm). Bước tCPA giảm chấm phán quyết:
#      GIỮ ε ≤ 2 · BIÊN 2 < ε ≤ 3,5 · HOÀN ε > 3,5 → HOÀN = CUT, BIÊN = trần MID.
#   3. CPR3 = chi ÷ (install × R3): xấu đi > 10% (sau ÷ trước − 1) → CUT (rẻ mà mua user rác không phải thắng).
#   4. NỀN NHIỄU từ ngày giả (placebo) đo bằng ĐÚNG hai trục v1 (`v1_axes`) — adapter đặt noise_cpa / noise_vol.
# Cột net_cpa_delta / net_conv_pd_delta của unit sau khi chấm = hai trục v1 (để phiếu/audit/tổng hợp đọc đúng trục đã
# xếp bậc); số bóc bằng đối chứng camp trả phí giữ trong features.paid_net_*.
# =====================================================================================================================
VERSION_V1 = "delta-v1"
CONFIG_V1 = {
    **CONFIG,
    "eps_keep_max": 2.0,          # GIỮ
    "eps_marginal_max": 3.5,      # BIÊN tới đây; trên = HOÀN
    "eps_min_lever": 0.005,       # đòn bẩy đổi < 0,5% → không tính ε
    "cpr3_worse_cut": 0.10,       # CPR3 xấu hơn > 10% → CUT
}
V1_EXTRA_FIELDS = ("org_conv_pd_delta", "cpr3_pre", "cpr3_post", "cpr3_delta", "expect_hit")


def _features(u):
    import json as _json
    f = u.get("features")
    if isinstance(f, str):
        try:
            f = _json.loads(f) if f.strip() else {}
        except ValueError:
            f = {}
    return dict(f) if isinstance(f, dict) else {}


def v1_axes(u):
    """(eff, vol, ctrl_kind) của một unit theo v1. eff = −Δ CPA ròng (dương = rẻ hơn), vol = Δ lượng/ngày ròng.

    ctrl_kind: "organic+paid" (lượng bóc organic, giá bóc camp trả phí) · "paid" (cả hai bóc camp trả phí, như v0) ·
    "organic" (lượng bóc organic, giá là số THÔ) · None (không có đối chứng nào → NO_CONTROL)."""
    f = _features(u)
    pick = lambda k: _f(u.get(k)) if u.get(k) not in (None, "") else _f(f.get(k))   # noqa: E731
    cpa_raw, conv_raw = _f(u.get("cpa_delta")), _f(u.get("conv_pd_delta"))
    net_cpa = pick("paid_net_cpa_delta") if "paid_net_cpa_delta" in f else _f(u.get("net_cpa_delta"))
    net_vol = pick("paid_net_conv_pd_delta") if "paid_net_conv_pd_delta" in f else _f(u.get("net_conv_pd_delta"))
    org = pick("org_conv_pd_delta")
    vol_org = (1 + conv_raw) / (1 + org) - 1 if conv_raw is not None and org is not None and 1 + org > 0 else None
    if vol_org is not None:
        vol, kv = vol_org, "organic"
    elif net_vol is not None:
        vol, kv = net_vol, "paid"
    else:
        vol, kv = None, None
    if net_cpa is not None:
        eff, kc = -net_cpa, "paid"
    elif vol_org is not None and cpa_raw is not None:
        eff, kc = -cpa_raw, "raw"
    else:
        eff, kc = None, None
    if vol is None or eff is None:
        return eff, vol, None
    kind = "paid" if (kv, kc) == ("paid", "paid") else ("organic+paid" if kc == "paid" else "organic")
    return eff, vol, kind


def eps_verdict(eps, cfg=CONFIG_V1):
    """Phán quyết ép tCPA theo ε (plan §3.4): KEEP (GIỮ) · MARGINAL (BIÊN) · REVERT (HOÀN)."""
    if eps is None:
        return None
    if eps <= cfg["eps_keep_max"]:
        return "KEEP"
    return "MARGINAL" if eps <= cfg["eps_marginal_max"] else "REVERT"


def score_v1(units, cfg=CONFIG_V1):
    for u in units:
        u["clickbait"] = False
        st = u.get("status", "")
        feat = _features(u)
        if "paid_net_cpa_delta" not in feat:      # lần chấm đầu: cất số bóc bằng camp trả phí trước khi cột bị ghi trục v1
            feat["paid_net_cpa_delta"] = _f(u.get("net_cpa_delta"))
            feat["paid_net_conv_pd_delta"] = _f(u.get("net_conv_pd_delta"))
        for k in V1_EXTRA_FIELDS:
            if u.get(k) not in (None, ""):
                feat[k] = u[k]
        u["features"] = feat
        eff, vol, kind = v1_axes(u)
        ratio = _f(u.get("ratio"))
        lever = ratio - 1 if ratio else None
        eps = (round(vol / lever, 3) if vol is not None and lever is not None and abs(lever) >= cfg["eps_min_lever"]
               else None)
        cpr3 = _f(feat.get("cpr3_delta"))
        verdict, reasons = None, []
        u["has_control"] = kind is not None
        u["composite"] = None
        u["net_cpa_delta"] = round(-eff, 4) if eff is not None else None
        u["net_conv_pd_delta"] = round(vol, 4) if vol is not None else None
        if st == "CONFOUNDED":
            u["tier"] = "CONFOUNDED"
        elif st != "OK":
            u["tier"] = "INSUFFICIENT"
        elif kind is None:
            u["tier"] = "NO_CONTROL"
        else:
            tier = tier_of(eff, vol, _f(u.get("noise_cpa")), _f(u.get("noise_vol")), cfg)
            if kind == "organic" and tier == "WIN":
                tier, _ = "MID", reasons.append("giá chưa bóc đối chứng camp trả phí")
            if u.get("change_type") == "tcpa" and u.get("direction") == "down":
                verdict = eps_verdict(eps, cfg)
                if verdict == "REVERT":
                    tier, _ = "CUT", reasons.append(f"ε {eps} > {cfg['eps_marginal_max']}")
                elif verdict == "MARGINAL" and tier == "WIN":
                    tier, _ = "MID", reasons.append(f"ε {eps} ở vùng BIÊN")
            if cpr3 is not None and cpr3 > cfg["cpr3_worse_cut"]:
                tier, _ = "CUT", reasons.append(f"CPR3 xấu đi {cpr3:+.0%}")
                if verdict:
                    verdict = "REVERT"
            u["tier"] = tier
            u["composite"] = round(0.6 * max(-1, min(1, eff)) + 0.4 * max(-1, min(1, vol)), 4)
        feat.update({"v": VERSION_V1, "eps": eps, "ctrl_kind": kind, "verdict": verdict, "reasons": reasons})
    return units


def _q(v, p):
    v = sorted(x for x in v if x is not None)
    if not v:
        return None
    return round(v[min(len(v) - 1, max(0, int(round(p * (len(v) - 1)))))], 4)


def build_aggregates_v1(units):
    """Tổng hợp v0 (theo loại · thị trường|loại · _all) + nhóm theo luật (`rule|<rule_id>`) + ε (trung vị, p10/p90,
    số bước), CPR3, phán quyết, loại đối chứng, tỉ lệ trúng kỳ vọng. Chỉ unit đã xếp bậc vào số ε/CPR3."""
    out = build_aggregates(units)
    groups = defaultdict(list)
    for u in units:
        groups[u["field_type"]].append(u)
        groups[f"{u['market']}|{u['field_type']}"].append(u)
        groups["_all"].append(u)
        src = _features(u).get("src")
        rules = (src or {}).get("rule_ids") if isinstance(src, dict) else None
        for r in sorted(set(rules or [])):
            groups[f"rule|{r}"].append(u)
    for k, us in groups.items():
        if k not in out:
            out[k] = build_aggregates(us)["_all"]
        scored = [u for u in us if u.get("tier") in ("WIN", "MID", "CUT")]
        fs = [_features(u) for u in scored]
        eps = [_f(f.get("eps")) for f in fs]
        verdicts, kinds = defaultdict(int), defaultdict(int)
        for f in fs:
            if f.get("verdict"):
                verdicts[f["verdict"]] += 1
            kinds[str(f.get("ctrl_kind"))] += 1
        hits = [f.get("expect_hit") for f in fs if f.get("expect_hit") in (True, False)]
        out[k].update({
            "verifier": VERSION_V1,
            "eps_n": sum(1 for e in eps if e is not None),
            "eps_steps": sum(int(_f(u.get("n_steps")) or 1) for u, f in zip(scored, fs) if _f(f.get("eps")) is not None),
            "eps_median": _med(eps), "eps_p10": _q(eps, 0.10), "eps_p90": _q(eps, 0.90),
            "cpr3_delta_median": _med([_f(f.get("cpr3_delta")) for f in fs]),
            "verdicts": dict(verdicts), "ctrl_kinds": dict(kinds),
            "expect_hit_pct": round(100 * sum(1 for h in hits if h) / len(hits), 1) if hits else None,
        })
    return out
