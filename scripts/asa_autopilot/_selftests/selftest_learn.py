"""selftest nhóm learn — watch / memory / reconcile trên dữ liệu dựng tay (DataFrame nhỏ + LedgerState giả).

Sản phẩm giả ZZ, thị trường giả M1. Không mạng, không ghi file ngoài thư mục tạm."""
from __future__ import annotations

import json
import sys
from dataclasses import asdict
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import pandas as pd  # noqa: E402

from asa_autopilot import fakes as F  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402

CELL = "M1|GENERIC"
XDAY = date(2026, 10, 10)
TODAY = XDAY + timedelta(days=16)
AS_OF = XDAY + timedelta(days=14)
KPI = 2.0


def _policy() -> dict:
    raw = json.loads((F.REAL_ROOT / "config" / M.POLICY_FILE).read_text(encoding="utf-8"))
    pol = json.loads(json.dumps(raw["_default"]))
    pol["global"] = raw["global"]
    return pol


def _bundle() -> M.Bundle:
    return M.Bundle(product=F.FAKE_CODE, policy=_policy(), control=F.sample_control(kpi=KPI), hashes={},
                    activated=False, mode=M.Mode.SHADOW, org_id=F.FAKE_ORG, adam_id=F.FAKE_ADAM, currency="USD",
                    timezone="UTC", kpi_cpi=KPI, budget_month=3000.0, core=F.core_obj())


def kw(kid: str, cid: str = "C1", agid: str = "A1") -> M.EntityRef:
    return M.EntityRef(M.EntityKind.KEYWORD, cid, agid, kid)


def add(rows: list, ref: M.EntityRef, start: date, end: date, inst: float, spend: float, taps: float = 10.0,
        impr: float = 200.0, cell: str = CELL) -> None:
    mkt, ct = cell.split("|")
    d = start
    while d <= end:
        rows.append({"date": d, "level": "keyword", "entity_key": ref.key(), "campaign_id": ref.campaign_id,
                     "adgroup_id": ref.adgroup_id, "keyword_id": ref.keyword_id, "keyword": "", "match_type": "EXACT",
                     "market": mkt, "ctype": ct, "impressions": impr, "taps": taps, "installs": inst, "spend": spend})
        d += timedelta(days=1)


def before_after(rows, ref, b_inst, b_spend, a_inst, a_spend, *, taps=10.0, a_taps=None, impr=200.0, a_impr=None):
    add(rows, ref, XDAY - timedelta(days=14), XDAY - timedelta(days=1), b_inst, b_spend, taps, impr)
    add(rows, ref, XDAY, XDAY + timedelta(days=20), a_inst, a_spend, a_taps if a_taps is not None else taps,
        a_impr if a_impr is not None else impr)


def controls(rows, n=2, inst=2.0, spend=3.0):
    for i in range(n):
        before_after(rows, kw(f"KC{i}"), inst, spend, inst, spend)


def ts(d: date, h: int = 10) -> str:
    return datetime(d.year, d.month, d.day, h, 0, tzinfo=timezone.utc).isoformat()


def act(aid, rule, ref, field, before, after, direction, *, day=XDAY, state="EXECUTED", op="SET", **extra) -> dict:
    a = {"action_id": aid, "product": F.FAKE_CODE, "rule_id": rule.value,
         "entity": {"kind": ref.kind.value, "campaign_id": ref.campaign_id, "adgroup_id": ref.adgroup_id,
                    "keyword_id": ref.keyword_id, "text": ref.text, "match_type": ref.match_type},
         "entity_key": ref.key(), "field": field.value, "op": op, "before": before, "after": after,
         "direction": direction.value, "cell": CELL, "evidence": {"kpi_cell": KPI}, "eval_after_days": 14,
         "is_experiment": False, "win_condition": {}, "state": state, "executed_at": ts(day),
         "history": [{"event": "EXECUTED", "ts": ts(day)}], "rolled_back_by": None, "parent_action_id": None}
    a.update(extra)
    return a


def state_of(*actions, human_edits=None) -> SimpleNamespace:
    return SimpleNamespace(actions={a["action_id"]: a for a in actions}, killed=False, kill_reason="",
                           activations=[], human_edits=list(human_edits or []), approvals={}, commands=[],
                           memory={}, selfcheck=None, runs=[], alerts=[])


def facts_of(rows, entities=None, changes=None, coverage=None) -> SimpleNamespace:
    return SimpleNamespace(product=F.FAKE_CODE, as_of=AS_OF, daily=pd.DataFrame(rows), entities=entities or {},
                           changes=changes if changes is not None else pd.DataFrame(), coverage=coverage or {})


def ent(ref, **kw_) -> M.EntityState:
    return M.EntityState(ref=ref, **kw_)


NO_BW = (None, Decimal("300"))


def _fake_bw(label):
    return (lambda d_cpt, d_impr, d_new, d_sov: (label, [f"giả {label}"]), Decimal("300"))


# ----------------------------------------------------------------------------------------------- watch


def t_watch(h: Harness) -> None:
    from asa_autopilot import watch as W
    b = _bundle()
    T = kw("K1")

    def one(rows, a, entities=None, st=None, bw=NO_BW, today=TODAY):
        res = W.evaluate(facts_of(rows, entities), st or state_of(a), b, today=today, bid_verdict=bw)
        return [r for r in res if r.action_id == a["action_id"]]

    # 1 KEEP — tăng bid, CPI biên 1,5 ≤ 1,0 × KPI
    rows = []; before_after(rows, T, 2, 3, 3, 4.5); controls(rows)
    a = act("AS-ZZ-20261010-01", M.RuleId.R5_SCALE, T, M.Field.BID, 1.00, 1.10, M.Direction.UP)
    r = one(rows, a, {T.key(): ent(T, bid=1.10)})
    h.check("watch KEEP khi CPI biên ≤ KPI", len(r) == 1 and r[0].verdict == M.Verdict.KEEP and r[0].rollback is None,
            str(r and (r[0].verdict, r[0].metrics.get("marginal_cpi"))))
    h.check("watch KEEP: metrics có CPI trước/sau + đối chứng", r and r[0].metrics.get("control_n") == 2
            and r[0].metrics.get("cpi_before") == 1.5 and r[0].metrics.get("final") is True)

    # 2 MARGINAL — CPI biên 2,2 ∈ (1,0; 1,2] × KPI → hoàn nửa
    rows = []; before_after(rows, T, 2, 3, 3, 5.2); controls(rows)
    r = one(rows, a, {T.key(): ent(T, bid=1.10)})
    ok = r and r[0].verdict == M.Verdict.MARGINAL and r[0].rollback is not None
    h.check("watch MARGINAL khi CPI biên trong (1,0;1,2]×KPI", ok, str(r and r[0].verdict))
    if ok:
        rb = r[0].rollback
        h.check("MARGINAL → W_HALF_REVERT về giữa 1,05, chiều DOWN",
                rb.rule_id == M.RuleId.W_HALF_REVERT and abs(rb.after - 1.05) < 1e-9 and rb.before == 1.10
                and rb.direction == M.Direction.DOWN, f"{rb.rule_id} {rb.after} {rb.direction}")

    # 3 REVERT — CPI biên 3,0 > 1,2 × KPI
    rows = []; before_after(rows, T, 2, 3, 3, 6.0); controls(rows)
    r = one(rows, a, {T.key(): ent(T, bid=1.10)})
    ok = r and r[0].verdict == M.Verdict.REVERT and r[0].rollback is not None
    h.check("watch REVERT khi CPI biên > 1,2×KPI", ok, str(r and r[0].verdict))
    if ok:
        rb = r[0].rollback
        h.check("REVERT → W_REVERT before=after cũ, after=before cũ, parent, chiều DOWN",
                rb.rule_id == M.RuleId.W_REVERT and rb.before == 1.10 and rb.after == 1.00
                and rb.parent_action_id == a["action_id"] and rb.direction == M.Direction.DOWN)
        h.check("lệnh hoàn có mã AS-ZZ-<ngày>-nn và reason_vi có số",
                rb.action_id.startswith(f"AS-ZZ-{TODAY:%Y%m%d}-") and "USD" in rb.reason_vi and "3,00" in rb.reason_vi,
                f"{rb.action_id} | {rb.reason_vi}")
        h.check("reason_vi tất định (chấm lại cùng đầu vào ⇒ cùng chữ)",
                one(rows, a, {T.key(): ent(T, bid=1.10)})[0].rollback.reason_vi == rb.reason_vi)

    # 4 người đã sửa → không hoàn
    r = one(rows, a, {T.key(): ent(T, bid=1.30)})
    h.check("REVERT nhưng người đã sửa giá trị → không tạo lệnh hoàn, có note",
            r and r[0].verdict == M.Verdict.REVERT and r[0].rollback is None and "người đã sửa" in r[0].note_vi
            and r[0].metrics.get("rollback_skipped") == "human_changed", str(r and r[0].note_vi))
    r = one(rows, a, {})
    h.check("REVERT nhưng không biết giá trị hiện tại → không hoàn", r and r[0].rollback is None)

    # 5 NO_CONTROL — mọi đối chứng đều bị máy đổi trong khung
    others = [act(f"AS-ZZ-20261005-0{i}", M.RuleId.R3_REPAIR, kw(f"KC{i}"), M.Field.BID, 1.0, 0.9,
                  M.Direction.DOWN, day=XDAY - timedelta(days=5)) for i in range(2)]
    st = state_of(a, *others)
    r = one(rows, a, {T.key(): ent(T, bid=1.10)}, st=st)
    h.check("NO_CONTROL khi đối chứng cùng ô đều bị đổi", r and r[0].verdict == M.Verdict.NO_CONTROL
            and r[0].rollback is None, str(r and r[0].verdict))
    # camp cha bị đổi ngân sách cũng loại đối chứng
    camp = act("AS-ZZ-20261008-01", M.RuleId.R7_PACING, M.EntityRef(M.EntityKind.CAMPAIGN, "C1"),
               M.Field.DAILY_BUDGET, 50, 40, M.Direction.DOWN, day=XDAY - timedelta(days=2))
    r = one(rows, a, {T.key(): ent(T, bid=1.10)}, st=state_of(a, camp))
    h.check("đối chứng bị loại khi camp cha bị máy đổi", r and r[0].verdict == M.Verdict.NO_CONTROL)

    # 6 INSUFFICIENT
    rows2 = []; before_after(rows2, T, 0.3, 0.5, 0.3, 0.5); controls(rows2)
    r = one(rows2, a, {T.key(): ent(T, bid=1.10)})
    h.check("INSUFFICIENT khi install < min_installs", r and r[0].verdict == M.Verdict.INSUFFICIENT
            and r[0].metrics.get("final") is False)

    # 7 chưa đủ ngày / 8 đã có kết quả cuối / 9 đã bị hoàn
    h.check("chưa đủ eval_after_days → không chấm", one(rows, a, today=XDAY + timedelta(days=10)) == [])
    a_done = dict(a, history=a["history"] + [{"event": "WATCH_RESULT", "verdict": "KEEP", "final": True,
                                              "ts": ts(TODAY - timedelta(days=1))}])
    h.check("đã có WATCH_RESULT cuối → không chấm lại", one(rows, a_done) == [])
    h.check("đã bị hoàn (rolled_back_by) → không chấm", one(rows, dict(a, rolled_back_by="X")) == [])

    # 10 DOWN REVERT — install ròng −50%, CPI tăng
    a_dn = act("AS-ZZ-20261010-02", M.RuleId.R3_REPAIR, T, M.Field.BID, 1.00, 0.90, M.Direction.DOWN)
    rows = []; before_after(rows, T, 4, 6, 2, 3.6); controls(rows)
    r = one(rows, a_dn, {T.key(): ent(T, bid=0.90)})
    ok = r and r[0].verdict == M.Verdict.REVERT and r[0].rollback is not None
    h.check("DOWN: install giảm >25% mà CPI không giảm → REVERT", ok, str(r and (r[0].verdict, r[0].metrics)))
    if ok:
        h.check("hoàn lệnh DOWN → chiều UP, trả 1,00", r[0].rollback.direction == M.Direction.UP
                and r[0].rollback.after == 1.00)

    # 11 DOWN + asa_bid_watch ĐỎ / VÀNG (tín hiệu phụ, taps trước ≥ 300)
    rows = []; before_after(rows, T, 4, 6, 4, 6, taps=30); controls(rows)
    r = one(rows, a_dn, {T.key(): ent(T, bid=0.90)}, bw=_fake_bw("ĐỎ"))
    h.check("DOWN bid + asa_bid_watch ĐỎ → REVERT", r and r[0].verdict == M.Verdict.REVERT
            and r[0].metrics.get("bid_watch", {}).get("verdict") == "ĐỎ")
    r = one(rows, a_dn, {T.key(): ent(T, bid=0.90)}, bw=_fake_bw("VÀNG"))
    h.check("DOWN bid + VÀNG → MARGINAL, không tạo lệnh hoàn (giữ, nhớ sàn)",
            r and r[0].verdict == M.Verdict.MARGINAL and r[0].rollback is None)
    r = one(rows, a, {T.key(): ent(T, bid=1.10)}, bw=_fake_bw("ĐỎ"))
    h.check("UP bid không dùng asa_bid_watch (CPT tăng là cơ chế)", r and r[0].verdict == M.Verdict.KEEP
            and "bid_watch" not in r[0].metrics)

    # 12 tạm dừng — chấm cấp ô
    a_pz = act("AS-ZZ-20261010-03", M.RuleId.R1_BRAKE, T, M.Field.STATUS, "ENABLED", "PAUSED", M.Direction.DOWN)
    rows = []; before_after(rows, T, 0, 4, 0, 0); controls(rows)
    r = one(rows, a_pz, {T.key(): ent(T, status="PAUSED")})
    h.check("tạm dừng: chấm cấp ô, install ô giữ ⇒ KEEP", r and r[0].verdict == M.Verdict.KEEP
            and r[0].metrics.get("mode") == "cell", str(r and r[0].verdict))

    # 13 thứ mới thua sớm → S6_PAUSE_LOSER
    K9 = kw("K9")
    a_ex = act("AS-ZZ-20261022-01", M.RuleId.S1_HARVEST, M.EntityRef(M.EntityKind.KEYWORD, "C1", "A1", None, "abc",
               "EXACT"), M.Field.EXISTENCE, None, {"text": "abc"}, M.Direction.UP, day=XDAY + timedelta(days=10),
               op="CREATE", is_experiment=True, created_id="K9",
               win_condition={"eval_days": 14, "max_cpi_x_kpi": 0.9, "min_installs": 5})
    rows = []; add(rows, K9, XDAY + timedelta(days=11), AS_OF, 0.25, 12.0); controls(rows)
    r = one(rows, a_ex, {K9.key(): ent(K9, status="ENABLED")})
    ok = r and r[0].verdict == M.Verdict.REVERT and r[0].rollback is not None
    h.check("thứ mới tiêu ≥5×KPI mà CPI >1,5×KPI → thua sớm", ok, str(r and (r[0].verdict, r[0].note_vi)))
    if ok:
        rb = r[0].rollback
        h.check("thua → S6_PAUSE_LOSER đặt PAUSED đúng id Apple, chiều DOWN",
                rb.rule_id == M.RuleId.S6_PAUSE_LOSER and rb.after == "PAUSED" and rb.entity.keyword_id == "K9"
                and rb.direction == M.Direction.DOWN and rb.field == M.Field.STATUS)
    r = one(rows, a_ex, {K9.key(): ent(K9, status="PAUSED")})
    h.check("thứ mới thua nhưng đã PAUSED → không tạo lệnh", r and r[0].rollback is None)
    # thắng sau eval
    a_ex2 = dict(a_ex, executed_at=ts(XDAY - timedelta(days=1)), history=[{"event": "EXECUTED", "ts": ts(XDAY)}])
    rows = []; add(rows, K9, XDAY, AS_OF, 2.0, 2.4); controls(rows)
    r = one(rows, a_ex2, {K9.key(): ent(K9, status="ENABLED")})
    h.check("thứ mới đạt win_condition → KEEP, không dừng", r and r[0].verdict == M.Verdict.KEEP
            and r[0].rollback is None, str(r and r[0].note_vi))
    rows = []; add(rows, K9, XDAY + timedelta(days=11), AS_OF, 1.0, 1.0); controls(rows)
    h.check("thứ mới chưa tới ngày chấm, chưa thua → không có kết quả", one(rows, a_ex, {}) == [])

    # 14 nhiều lệnh hoàn cùng lượt → mã không trùng; ledger_fields đủ trường cho memory
    T2 = kw("K2")
    rows = []; before_after(rows, T, 2, 3, 3, 6.0); before_after(rows, T2, 2, 3, 3, 6.0); controls(rows)
    a2 = act("AS-ZZ-20261010-05", M.RuleId.R5_SCALE, T2, M.Field.BID, 1.00, 1.10, M.Direction.UP)
    res = W.evaluate(facts_of(rows, {T.key(): ent(T, bid=1.10), T2.key(): ent(T2, bid=1.10)}), state_of(a, a2), b,
                     today=TODAY, bid_verdict=NO_BW)
    ids = [x.rollback.action_id for x in res if x.rollback]
    h.check("hai lệnh hoàn cùng lượt có mã khác nhau", len(ids) == 2 and len(set(ids)) == 2, str(ids))
    lf = W.ledger_fields(res[0], a)
    h.check("ledger_fields có verdict/final/rule/cell/field", lf["verdict"] in ("REVERT", "KEEP", "MARGINAL")
            and lf["final"] is True and lf["rule_id"] == "R5_SCALE" and lf["cell"] == CELL and lf["field"] == "bid")


def t_bid_watch_import(h: Harness, tmp: Path) -> None:
    from asa_autopilot import watch as W
    W._BID_WATCH.clear()
    with F.fake_root(tmp / "bw"):
        fn, mt = W.load_bid_verdict(F.FAKE_CODE)
        h.check("import trễ asa_bid_watch.verdict trên gốc giả", fn is not None and mt == Decimal("300"))
        if fn is not None:
            h.check("asa_bid_watch.verdict thật: CPT +20% → ĐỎ",
                    fn(Decimal("0.20"), Decimal("-0.1"), Decimal("0"), None)[0] == "ĐỎ")
    W._BID_WATCH.clear()


# ----------------------------------------------------------------------------------------------- memory


def _wline(day: date, verdict: str, **kw_) -> dict:
    d = {"event": "WATCH_RESULT", "ts": ts(day, 11), "verdict": verdict, "final": True}
    d.update(kw_)
    return d


def _mem_state() -> SimpleNamespace:
    acts = []
    d0 = date(2026, 9, 1)
    # R3: 10 kết quả, 6 REVERT → luật bị tắt; mỗi lệnh bid −10%, install ròng −5% (co giãn 0,5)
    for i in range(10):
        v = "REVERT" if i < 6 else "KEEP"
        ref = kw(f"R3K{i}")
        a = act(f"AS-ZZ-20260901-{i + 1:02d}", M.RuleId.R3_REPAIR, ref, M.Field.BID, 1.00, 0.90, M.Direction.DOWN,
                day=d0 + timedelta(days=i), state="VERIFIED" if v == "KEEP" else "ROLLED_BACK", step_pct=-0.10)
        a["history"].append(_wline(d0 + timedelta(days=i + 14), v, metrics={"net_d_installs_pct": -0.05}))
        acts.append(a)
    # R5 bid: 8 KEEP → bước bid lên đầu trên dải
    for i in range(8):
        a = act(f"AS-ZZ-20260902-{i + 1:02d}", M.RuleId.R5_SCALE, kw(f"R5K{i}"), M.Field.BID, 1.00, 1.10,
                M.Direction.UP, day=d0 + timedelta(days=i), state="VERIFIED", step_pct=0.10)
        a["history"].append(_wline(d0 + timedelta(days=i + 14), "KEEP", metrics={"net_d_installs_pct": 0.08}))
        acts.append(a)
    # R5 ngân sách: MARGINAL 50 → 60 ⇒ bão hoà 50
    a = act("AS-ZZ-20260903-01", M.RuleId.R5_SCALE, M.EntityRef(M.EntityKind.CAMPAIGN, "C7"), M.Field.DAILY_BUDGET,
            50.0, 60.0, M.Direction.UP, day=d0, state="EXECUTED")
    a["history"].append(_wline(d0 + timedelta(days=14), "MARGINAL"))
    acts.append(a)
    # kết quả không cuối (INSUFFICIENT final False) bị bỏ qua
    a = act("AS-ZZ-20260904-01", M.RuleId.R6_SQUEEZE, kw("R6K"), M.Field.BID, 1.0, 0.95, M.Direction.DOWN, day=d0)
    a["history"].append(_wline(d0 + timedelta(days=14), "INSUFFICIENT", final=False))
    acts.append(a)
    return state_of(*acts)


def t_memory(h: Harness) -> None:
    from asa_autopilot import memory as MM
    b = _bundle()
    st = _mem_state()
    m1 = MM.derive(st, b)
    m2 = MM.derive(st, b)
    h.check("memory.derive tái lập được (cùng sổ ⇒ cùng kết quả)", asdict(m1) == asdict(m2))
    s = m1.rule_stats.get("R3_REPAIR", {})
    h.check("rule_stats đếm đúng R3 (n=10, revert=6, keep=4)", s.get("n") == 10 and s.get("revert") == 6
            and s.get("keep") == 4, str(s))
    h.check("R3 tỉ lệ HOÀN 60% trên ≥ 8 lần → bị tắt 28 ngày",
            m1.disabled_rules.get("R3_REPAIR") == (date(2026, 9, 1) + timedelta(days=9 + 14 + 28)).isoformat(),
            str(m1.disabled_rules))
    h.check("R5 ít HOÀN → không bị tắt", "R5_SCALE" not in m1.disabled_rules)
    h.check("elasticity theo ô = trung vị %Δinstall/%Δbid", m1.elasticity.get(CELL) == 0.5,
            str(m1.elasticity))
    h.check("bid_floor: lệnh hạ bid bị HOÀN ⇒ sàn = mức trước 1,00", m1.bid_floor.get(kw("R3K0").key()) == 1.00
            and kw("R3K9").key() not in m1.bid_floor, str(list(m1.bid_floor.items())[:2]))
    h.check("budget_saturation: tăng ngân sách bị BIÊN ⇒ 50", m1.budget_saturation.get("C7") == 50.0)
    h.check("reverted_levels ghi mức 0,90 bị hoàn", m1.reverted_levels.get(f"{kw('R3K0').key()}|bid") == [0.9])
    h.check("kết quả không cuối không vào thống kê", "R6_SQUEEZE" not in m1.rule_stats or
            m1.rule_stats["R6_SQUEEZE"]["n"] == 0)
    tun = b.policy["tuning"]
    lo, hi = tun["rules.R5_scale.bid_step"]
    h.check("R5 thắng 100% → bước bid = đầu trên dải 0,15", m1.tuned.get("rules.R5_scale.bid_step") == hi,
            str(m1.tuned))
    lo3, hi3 = tun["rules.R3_repair.step"]
    v3 = m1.tuned.get("rules.R3_repair.step")
    h.check("R3 thắng 40% → bước R3 nằm trong dải, rụt rè (gần -0,05)", v3 is not None and lo3 <= v3 <= hi3
            and v3 > -0.10, str(v3))
    h.check("mọi giá trị tuned nằm trong dải", all(min(tun[k]) <= v <= max(tun[k]) for k, v in m1.tuned.items()))
    h.check("budget_step chưa đủ mẫu → không chỉnh", "rules.R5_scale.budget_step" not in m1.tuned)

    pol = b.policy
    mem_bad = M.Memory(tuned={"rules.R5_scale.bid_step": 0.50, "rules.R3_repair.step": -0.90,
                              "rules.R1_brake.min_taps": 99, "structure.harvest.min_installs_28d": 2.4})
    out = MM.apply_tuning(pol, mem_bad)
    h.check("apply_tuning kẹp giá trị vượt dải (0,50 → 0,15; −0,90 → −0,20)",
            out["rules"]["R5_scale"]["bid_step"] == 0.15 and out["rules"]["R3_repair"]["step"] == -0.20)
    h.check("apply_tuning bỏ khoá không có trong dải tuning", out["rules"]["R1_brake"]["min_taps"]
            == pol["rules"]["R1_brake"]["min_taps"])
    h.check("apply_tuning giữ kiểu số nguyên + kẹp (2,4 → 3)", out["structure"]["harvest"]["min_installs_28d"] == 3
            and isinstance(out["structure"]["harvest"]["min_installs_28d"], int))
    h.check("apply_tuning không sửa policy gốc", pol["rules"]["R5_scale"]["bid_step"] == 0.10)
    raw = json.loads((F.REAL_ROOT / "config" / M.POLICY_FILE).read_text(encoding="utf-8"))
    out2 = MM.apply_tuning(raw, M.Memory(tuned={"rules.R5_scale.bid_step": 0.12}))
    h.check("apply_tuning nhận cả dạng file (_default)", out2["_default"]["rules"]["R5_scale"]["bid_step"] == 0.12)


# ----------------------------------------------------------------------------------------------- reconcile


def _chg(t: datetime, eid: str, field: str, old, new, bot=True, et="KEYWORD", cid="C1", agid="A1", ek=None) -> dict:
    return {"ts": t, "date": t.date(), "entity_type": et, "entity_key": ek, "campaign_id": cid, "adgroup_id": agid,
            "entity_id": eid, "field": field, "old_value": old, "new_value": new,
            "user_type": "API" if bot else "UI", "modified_by": "bot" if bot else "người", "is_bot": bot}


def t_reconcile(h: Harness) -> None:
    from asa_autopilot import reconcile as R
    b = _bundle()
    U = timezone.utc
    a1 = act("AS-ZZ-20261010-01", M.RuleId.R5_SCALE, kw("K1"), M.Field.BID, 1.00, 1.10, M.Direction.UP)
    a2 = act("AS-ZZ-20261012-01", M.RuleId.R3_REPAIR, kw("K2"), M.Field.BID, 1.00, 0.90, M.Direction.DOWN,
             day=date(2026, 10, 12))
    a3 = act("AS-ZZ-20261020-01", M.RuleId.R3_REPAIR, kw("K3"), M.Field.BID, 1.00, 0.90, M.Direction.DOWN,
             day=date(2026, 10, 20))
    a3["executed_at"] = datetime(2026, 10, 20, 6, tzinfo=U).isoformat()
    a4 = act("AS-ZZ-20261011-01", M.RuleId.R1_BRAKE, kw("K4"), M.Field.STATUS, "ENABLED", "PAUSED",
             M.Direction.DOWN, day=date(2026, 10, 11))
    a5 = act("AS-ZZ-20261013-01", M.RuleId.R3_REPAIR, kw("K5"), M.Field.BID, 1.00, 0.90, M.Direction.DOWN,
             day=date(2026, 10, 13), state="ALREADY_APPLIED", history=[{"event": "ALREADY_APPLIED",
                                                                         "ts": ts(date(2026, 10, 13))}])
    changes = pd.DataFrame([
        _chg(datetime(2026, 10, 10, 10, 1, tzinfo=U), "K1", "bidAmount.amount", "1.0", "1.1"),
        _chg(datetime(2026, 10, 11, 10, 2, tzinfo=U), "K4", "status", "ACTIVE", "PAUSED"),
        _chg(datetime(2026, 10, 15, 9, 0, tzinfo=U), "K7", "bidAmount.amount", "1.0", "1.5"),
        _chg(datetime(2026, 10, 16, 9, 0, tzinfo=U), "C1", "dailyBudgetAmount.amount", "50", "80", bot=False,
             et="CAMPAIGN", agid=None),
        _chg(datetime(2026, 10, 20, 12, 0, tzinfo=U), "K8", "bidAmount.amount", "1.0", "1.2", bot=False),
    ])
    st = state_of(a1, a2, a3, a4, a5)
    out = R.reconcile(facts_of([], changes=changes), st, b)
    bw = out["bot_without_ledger"]
    h.check("reconcile: change bot không có dòng sổ → bot_without_ledger", len(bw) == 1 and bw[0]["entity_id"] == "K7",
            str(bw))
    lw = [x["action_id"] for x in out["ledger_without_apple"]]
    h.check("reconcile: sổ EXECUTED > 24 giờ không thấy change → ledger_without_apple", lw == [a2["action_id"]],
            str(lw))
    h.check("reconcile: chưa đủ 24 giờ phủ → không kết luận lệch", a3["action_id"] not in lw)
    h.check("reconcile: ALREADY_APPLIED không gửi lệnh → không xét", a5["action_id"] not in lw)
    h.check("reconcile: status ACTIVE/PAUSED khớp ENABLED/PAUSED của sổ", a4["action_id"] not in lw
            and not any(x["entity_id"] == "K4" for x in bw))
    he = out["human_edits"]
    h.check("reconcile: thay đổi của người → human_edits (2 dòng)", len(he) == 2, str(he))
    h.check("human_edits có entity_key/field chuẩn hoá/ts/old/new",
            he and he[0]["entity_key"] == "C:C1" and he[0]["field"] == "daily_budget" and he[0]["old"] == "50"
            and he[0]["new"] == "80" and he[0]["ts"].startswith("2026-10-16"), str(he[:1]))
    h.check("reconcile: ok = False khi có lệch", out["ok"] is False)

    st2 = state_of(a1, a2, a3, a4, a5, human_edits=[{"entity_key": "C:C1", "field": "daily_budget",
                                                    "ts": datetime(2026, 10, 16, 9, 0, tzinfo=U).isoformat()}])
    ch_ok = changes[~changes["entity_id"].isin(["K7"])]
    ch_ok = pd.concat([ch_ok, pd.DataFrame([_chg(datetime(2026, 10, 12, 10, 3, tzinfo=U), "K2", "bidAmount",
                                                 "1.00", "0.899")])], ignore_index=True)
    out2 = R.reconcile(facts_of([], changes=ch_ok), st2, b)
    h.check("reconcile sạch → ok True (khớp ±0,01, tên trường phẳng)", out2["ok"] is True, json.dumps(out2, default=str))
    h.check("human edit đã có trong sổ → không ghi lại", len(out2["human_edits"]) == 1
            and out2["human_edits"][0]["entity_key"].endswith("K:K8"))
    out3 = R.reconcile(facts_of([], changes=pd.DataFrame([_chg(datetime(2026, 10, 10, 10, 5, tzinfo=U), "K9",
                                                               "servingStateReasons", None, "X")])), state_of(a1), b)
    h.check("trường lạ của bot trên thực thể không có trong sổ → lệch (đọc lỗi = từ chối)",
            out3["ok"] is False and out3["bot_without_ledger"][0]["reason"] == "trường chưa ánh xạ")

    mp = {"bidAmount.amount": M.Field.BID, "defaultBidAmount.amount": M.Field.DEFAULT_BID,
          "dailyBudgetAmount.amount": M.Field.DAILY_BUDGET, "cpaGoal.amount": M.Field.CPA_GOAL,
          "status": M.Field.STATUS, "automatedKeywordsOptIn": M.Field.SEARCH_MATCH, "daily_budget": M.Field.DAILY_BUDGET}
    bad = {k: R.map_field(k) for k, v in mp.items() if R.map_field(k) != v}
    h.check("ánh xạ field change history → model.Field", not bad and R.map_field("modificationTime") is None, str(bad))


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("learn")
    for fn in (t_watch, t_memory, t_reconcile):
        try:
            fn(h)
        except Exception:  # noqa: BLE001
            import traceback
            h.check(f"{fn.__name__} không ném lỗi", False, traceback.format_exc())
    try:
        t_bid_watch_import(h, tmp)
    except Exception:  # noqa: BLE001
        import traceback
        h.check("t_bid_watch_import không ném lỗi", False, traceback.format_exc())
    return h.result()
