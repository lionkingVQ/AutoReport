"""memory — bộ nhớ học SUY RA từ sổ (plan §6, A12). Tái lập được: cùng sổ ⇒ cùng kết quả (không đọc đồng hồ).

    derive(ledger_state, bundle) -> model.Memory
    apply_tuning(policy, memory) -> dict   (bản sao policy, ghi đè khoá "dotted" của memory.tuned, KẸP trong dải)

Nguồn: các dòng WATCH_RESULT CUỐI trong history của từng action (watch.ledger_fields), cộng thông tin action.
- elasticity[cell]       = trung vị (%Δinstall ròng ÷ %Δbid) của các lệnh bid đã chấm (≥ ELASTICITY_MIN_N mẫu).
- bid_floor[entity_key]  = lệnh HẠ bid bị BIÊN/HOÀN ⇒ sàn = mức sau khi hạ + một bước (= mức trước khi hạ):
                           máy không hạ xuống dưới mức đó nữa. Nhiều lần ⇒ lấy mức cao nhất.
- budget_saturation[cid] = lệnh TĂNG ngân sách ngày bị BIÊN/HOÀN ⇒ mức trước khi tăng là điểm bão hoà (lấy thấp nhất).
- rule_stats[rule]       = {n (KEEP+MARGINAL+REVERT), keep, marginal, revert, no_control, insufficient}.
- disabled_rules[rule]   = đến ngày (ISO) khi n ≥ tuning.rule_disable.min_n và revert/n > revert_rate;
                           mốc = ngày của kết quả mới nhất của luật đó + rule_disable.days.
- reverted_levels["<entity_key>|<field>"] = các mức (after) từng bị HOÀN trong 28 ngày tính tới dòng sổ mới nhất.
- tuned["<dotted>"]      = cỡ bước R3/R5/R6 + ngưỡng harvest theo tỉ lệ thắng (keep/n), ánh xạ TUYỆT ĐỐI lên dải
                           policy.tuning (không cộng dồn qua các ngày) và kẹp trong dải.
"""
from __future__ import annotations

import copy
import math
import statistics
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import watch as W  # noqa: E402

ELASTICITY_MIN_N = 3
REVERTED_LEVEL_DAYS = 28
WIN_LOW, WIN_HIGH = 0.30, 0.90      # tỉ lệ thắng ≤ WIN_LOW ⇒ đầu "rụt rè" của dải; ≥ WIN_HIGH ⇒ đầu "mạnh tay"
JUDGED = (M.Verdict.KEEP, M.Verdict.MARGINAL, M.Verdict.REVERT)

# khoá tuning → (luật, bộ lọc trường, kiểu): "step_neg" = bước âm (độ lớn tăng khi thắng nhiều),
# "step_pos" = bước dương, "threshold_down" = ngưỡng hạ khi thắng nhiều (vd harvest dễ hơn)
TUNABLE = {
    "rules.R3_repair.step": (M.RuleId.R3_REPAIR, None, "step_neg"),
    "rules.R5_scale.bid_step": (M.RuleId.R5_SCALE, frozenset({M.Field.BID, M.Field.DEFAULT_BID}), "step_pos"),
    "rules.R5_scale.budget_step": (M.RuleId.R5_SCALE, frozenset({M.Field.DAILY_BUDGET}), "step_pos"),
    "rules.R6_squeeze.step": (M.RuleId.R6_SQUEEZE, None, "step_neg"),
    "structure.harvest.min_installs_28d": (M.RuleId.S1_HARVEST, None, "threshold_down"),
}


def _tuning(policy: dict[str, Any]) -> dict[str, Any]:
    if "tuning" in policy and isinstance(policy["tuning"], dict):
        return policy["tuning"]
    d = policy.get("_default")
    if isinstance(d, dict) and isinstance(d.get("tuning"), dict):
        return d["tuning"]
    return {}


def _records(ledger_state: Any, tz: str) -> list[dict[str, Any]]:
    """Mỗi action một bản ghi: kết quả WATCH_RESULT cuối mới nhất + thông tin action. Sắp tất định."""
    out = []
    actions = W._get(ledger_state, "actions") or {}
    for aid in sorted(actions):
        a = actions[aid]
        lines = [h for h in W.watch_lines(a)]
        finals = []
        for h in lines:
            v = W._enum(M.Verdict, W.line_field(h, "verdict"))
            if v is None:
                continue
            fin = W.line_field(h, "final")
            if fin is None:
                fin = v in W.FINAL_VERDICTS
            if fin:
                finals.append((W.parse_ts(h.get("ts")) or datetime.min.replace(tzinfo=timezone.utc), h, v))
        if not finals:
            continue
        finals.sort(key=lambda t: (t[0], str(t[1].get("seq", ""))))
        ts, h, v = finals[-1]

        def g(name, default=None):
            val = W.line_field(h, name)
            return a.get(name, default) if val is None else val

        out.append({"action_id": aid, "ts": ts, "day": W.local_day(ts, tz) if ts.year > 1 else None,
                    "verdict": v, "rule": W._enum(M.RuleId, g("rule_id")), "cell": g("cell"),
                    "field": W._enum(M.Field, g("field")), "direction": W._enum(M.Direction, g("direction")),
                    "before": g("before"), "after": g("after"), "step_pct": W._num(g("step_pct")),
                    "entity_key": g("entity_key") or a.get("entity_key"),
                    "campaign_id": str((a.get("entity") or {}).get("campaign_id") or ""),
                    "net_d_installs_pct": W._num(W.line_field(h, "net_d_installs_pct")),
                    "experiment": bool(W.line_field(h, "experiment") or a.get("is_experiment"))})
    return out


def _step_of(r: dict[str, Any]) -> Optional[float]:
    if r["step_pct"] is not None:
        return r["step_pct"]
    b, a = W._num(r["before"]), W._num(r["after"])
    if b and a is not None:
        return (a - b) / b
    return None


def _win_t(win_rate: float) -> float:
    return min(1.0, max(0.0, (win_rate - WIN_LOW) / (WIN_HIGH - WIN_LOW)))


def _clamp(v: float, lo: float, hi: float) -> float:
    lo, hi = min(lo, hi), max(lo, hi)
    return min(hi, max(lo, v))


def derive(ledger_state: Any, bundle: Any) -> M.Memory:
    tz = W._get(bundle, "timezone") or "UTC"
    policy = W._get(bundle, "policy") or {}
    tuning = _tuning(policy)
    rd = tuning.get("rule_disable") or {}
    min_n = int(rd.get("min_n", 8))
    rev_rate = float(rd.get("revert_rate", 0.30))
    dis_days = int(rd.get("days", 28))

    recs = _records(ledger_state, tz)
    mem = M.Memory()

    # rule_stats (+ theo trường cho bước tách bid / ngân sách của R5)
    def bump(store: dict, key: str, v: M.Verdict):
        s = store.setdefault(key, {"n": 0, "keep": 0, "marginal": 0, "revert": 0, "no_control": 0, "insufficient": 0})
        name = {M.Verdict.KEEP: "keep", M.Verdict.MARGINAL: "marginal", M.Verdict.REVERT: "revert",
                M.Verdict.NO_CONTROL: "no_control", M.Verdict.INSUFFICIENT: "insufficient"}.get(v)
        if name:
            s[name] += 1
        if v in JUDGED:
            s["n"] += 1

    last_day: dict[str, date] = {}
    for r in recs:
        if r["rule"] is None:
            continue
        bump(mem.rule_stats, r["rule"].value, r["verdict"])
        if r["day"] and (r["rule"].value not in last_day or r["day"] > last_day[r["rule"].value]):
            last_day[r["rule"].value] = r["day"]

    for rule, s in sorted(mem.rule_stats.items()):
        if s["n"] >= min_n and s["revert"] / s["n"] > rev_rate and rule in last_day:
            mem.disabled_rules[rule] = (last_day[rule] + timedelta(days=dis_days)).isoformat()

    # elasticity theo ô
    el: dict[str, list[float]] = {}
    for r in recs:
        if r["field"] not in W.BID_FIELDS or r["verdict"] not in JUDGED or not r["cell"] or r["experiment"]:
            continue
        st, ni = _step_of(r), r["net_d_installs_pct"]
        if st is None or ni is None or abs(st) < 1e-6:
            continue
        el.setdefault(r["cell"], []).append(ni / st)
    for cell in sorted(el):
        if len(el[cell]) >= ELASTICITY_MIN_N:
            mem.elasticity[cell] = round(float(statistics.median(el[cell])), 4)

    # sàn bid + điểm bão hoà ngân sách
    for r in recs:
        if r["verdict"] not in (M.Verdict.MARGINAL, M.Verdict.REVERT) or r["experiment"]:
            continue
        b, a = W._num(r["before"]), W._num(r["after"])
        if b is None or a is None:
            continue
        if r["field"] in W.BID_FIELDS and a < b and r["entity_key"]:
            floor = round(a + (b - a), 2)              # mức sau khi hạ + một bước = mức trước khi hạ
            mem.bid_floor[r["entity_key"]] = max(mem.bid_floor.get(r["entity_key"], 0.0), floor)
        if r["field"] == M.Field.DAILY_BUDGET and a > b and r["campaign_id"]:
            cur = mem.budget_saturation.get(r["campaign_id"])
            mem.budget_saturation[r["campaign_id"]] = round(b if cur is None else min(cur, b), 2)

    # mức từng bị hoàn (28 ngày tính tới dòng sổ mới nhất — không đọc đồng hồ)
    days = [r["day"] for r in recs if r["day"]]
    if days:
        ref_day = max(days)
        for r in recs:
            if r["verdict"] != M.Verdict.REVERT or not r["day"] or r["field"] is None or not r["entity_key"]:
                continue
            if (ref_day - r["day"]).days > REVERTED_LEVEL_DAYS:
                continue
            lv = W._num(r["after"])
            if lv is None:
                continue
            k = f"{r['entity_key']}|{r['field'].value}"
            lst = mem.reverted_levels.setdefault(k, [])
            if round(lv, 2) not in lst:
                lst.append(round(lv, 2))
        for k in mem.reverted_levels:
            mem.reverted_levels[k].sort()

    # tự chỉnh trong dải
    for key, (rule, fields, kind) in TUNABLE.items():
        band = tuning.get(key)
        if not (isinstance(band, (list, tuple)) and len(band) == 2):
            continue
        sub = [r for r in recs if r["rule"] == rule and r["verdict"] in JUDGED
               and (fields is None or r["field"] in fields)]
        if len(sub) < min_n:
            continue
        win = sum(1 for r in sub if r["verdict"] == M.Verdict.KEEP) / len(sub)
        t = _win_t(win)
        lo, hi = float(band[0]), float(band[1])
        if kind == "step_neg":       # dải âm: [-0,20; -0,05] → thắng nhiều ⇒ gần -0,20
            mag_lo, mag_hi = sorted((abs(lo), abs(hi)))
            val = -(mag_lo + (mag_hi - mag_lo) * t)
        elif kind == "step_pos":
            a_, b_ = sorted((lo, hi))
            val = a_ + (b_ - a_) * t
        else:                         # threshold_down: thắng nhiều ⇒ ngưỡng thấp
            a_, b_ = sorted((lo, hi))
            val = b_ - (b_ - a_) * t
        val = _clamp(val, lo, hi)
        if all(float(x).is_integer() for x in band) and isinstance(band[0], int):
            val = float(int(round(val)))
        mem.tuned[key] = round(val, 4)
    return mem


def _set_dotted(d: dict[str, Any], dotted: str, value: Any) -> bool:
    parts = dotted.split(".")
    cur: Any = d
    for p in parts[:-1]:
        if not isinstance(cur, dict) or p not in cur:
            return False
        cur = cur[p]
    if not isinstance(cur, dict) or parts[-1] not in cur:
        return False
    old = cur[parts[-1]]
    cur[parts[-1]] = int(round(value)) if isinstance(old, int) and not isinstance(old, bool) else value
    return True


def apply_tuning(policy: dict[str, Any], memory: M.Memory) -> dict[str, Any]:
    """Bản sao policy với các khoá trong memory.tuned đã ghi đè. Chỉ khoá có trong policy.tuning (dải [min,max])
    và đã có trong policy; giá trị ngoài dải ⇒ kẹp. Nhận policy đã gộp (có "tuning" ở gốc) hoặc dạng file
    (có "_default")."""
    out = copy.deepcopy(policy)
    target = out if isinstance(out.get("tuning"), dict) else out.get("_default")
    if not isinstance(target, dict):
        return out
    tuning = target.get("tuning") or {}
    for key in sorted((memory.tuned or {})):
        band = tuning.get(key)
        if not (isinstance(band, (list, tuple)) and len(band) == 2) or key == "rule_disable":
            continue
        v = W._num(memory.tuned[key])
        if v is None or math.isinf(v):
            continue
        _set_dotted(target, key, _clamp(v, float(band[0]), float(band[1])))
    return out
