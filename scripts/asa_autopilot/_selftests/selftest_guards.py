"""selftest_guards — 33 guard G01–G31 + G32_STRUCT / G33_TEST (SPEC v3): mỗi guard có ít nhất một fixture rớt ĐÚNG tại
guard đó (các guard còn lại PASS),
cộng các ca chính sách: phanh DOWN qua khi toàn vẹn trượt, UP bị chặn khi chất lượng chưa GREEN, trần cứng thiếu
import ⇒ BLOCK, bậc dự phóng tháng 1,19/1,21/1,30/1,40/1,51 theo bậc duyệt, ngoài giờ ⇒ DEFER.

Đầu vào dựng TAY trong bộ nhớ (Bundle/Facts/Allocation/EntityState + LedgerState giả bằng SimpleNamespace) trên gốc
repo giả của fakes (sản phẩm ZZ, app anh em YY, thị trường M1/M2). Không mạng, không đọc bí mật thật."""
from __future__ import annotations

import copy
import sys
import types
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

import pandas as pd  # noqa: E402

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402
from asa_autopilot.model import (  # noqa: E402
    Action, ActionClass, ApprovalTier, CampaignType, Direction, EntityKind, EntityRef, EntityState, Field, GuardId,
    GuardOutcome, Mode, Op, Phase, QualityState, RuleId,
)

NOW = datetime(2026, 11, 7, 12, 0, tzinfo=timezone.utc)      # giờ org (UTC giả) = 12h, trong khung tăng chi
AS_OF = date(2026, 11, 5)
CID, AGID, KID = "5001", "6001", "7001"
CELL = "M1|GENERIC"
HARD = dict(HARD_BID_STEP=0.25, HARD_CPA_STEP=0.20, HARD_BUDGET_STEP=0.50, HARD_BID_MAX_X_KPI=1.0,
            HARD_CPA_MAX_X_KPI=1.2, HARD_MONTH_CEILING=1.5)


# ----------------------------------------------------------------------------------------------- dựng fixture


def _policy(fr) -> dict:
    raw = fr.load_policy()
    pol = copy.deepcopy(raw["_default"])
    pol["global"] = copy.deepcopy(raw["global"])
    return pol


def _bundle(fr, **kw) -> M.Bundle:
    b = M.Bundle(product=fakes.FAKE_CODE, policy=_policy(fr), control=fakes.sample_control(), hashes={},
                 activated=True, mode=Mode.LIVE, org_id=fakes.FAKE_ORG, adam_id=fakes.FAKE_ADAM, currency="USD",
                 timezone=fakes.FAKE_TZ, kpi_cpi=2.0, budget_month=3000.0, core=fakes.core_obj())
    for k, v in kw.items():
        setattr(b, k, v)
    return b


def _ref_c(cid=CID):
    return EntityRef(EntityKind.CAMPAIGN, cid)


def _ref_a(cid=CID, ag=AGID):
    return EntityRef(EntityKind.ADGROUP, cid, ag)


def _ref_k(cid=CID, ag=AGID, kid=KID, text="learn xx", mt="EXACT"):
    return EntityRef(EntityKind.KEYWORD, cid, ag, kid, text, mt)


def _entities() -> dict:
    camp = EntityState(_ref_c(), name="M1 Generic Search", status="ENABLED", daily_budget=50.0, currency="USD",
                       adam_id=fakes.FAKE_ADAM, countries=("M1",), market="M1", ctype=CampaignType.GENERIC)
    ag = EntityState(_ref_a(), name="Exact core", status="ENABLED", default_bid=1.0, search_match=False,
                     market="M1", ctype=CampaignType.GENERIC)
    kw = EntityState(_ref_k(), name="learn xx", status="ENABLED", bid=1.0, market="M1", ctype=CampaignType.GENERIC)
    return {s.ref.key(): s for s in (camp, ag, kw)}


def _daily(cpt: float = 0.8) -> pd.DataFrame:
    rows = []
    for i in range(28):
        d = AS_OF - timedelta(days=i)
        rows.append({"date": d, "level": "keyword", "entity_key": _ref_k().key(), "taps": 10, "spend": 10 * cpt,
                     "installs": 5, "impressions": 200})
        rows.append({"date": d, "level": "campaign", "entity_key": _ref_c().key(), "taps": 50, "spend": 40.0,
                     "installs": 20, "impressions": 1000})
    return pd.DataFrame(rows)


def _facts(**kw) -> M.Facts:
    f = M.Facts(product=fakes.FAKE_CODE, as_of=AS_OF, org_id=fakes.FAKE_ORG, adam_id=fakes.FAKE_ADAM,
                currency="USD", entities=_entities(), daily=_daily(), searchterms=pd.DataFrame(),
                sov=pd.DataFrame(), changes=pd.DataFrame(), perf=pd.DataFrame(), user_ads=pd.DataFrame(),
                sibling_kw=pd.DataFrame(), integrity={"_ok": True})
    for k, v in kw.items():
        setattr(f, k, v)
    return f


def _alloc(**kw) -> M.Allocation:
    a = M.Allocation(month="2026-11", budget_month=3000.0, kpi_cpi=2.0, spend_mtd=500.0, installs_mtd=300.0,
                     cpi_mtd=1.67, projection_month=2700.0, projection_pct=0.9, auto_ceiling_pct=1.20,
                     approved_ceiling_pct=1.20, hard_ceiling_pct=1.50, regime=M.Regime.SCALE,
                     cell_kpi={CELL: 2.0, "M2|BRAND": 1.0}, cell_marginal_cpi={CELL: 1.5},
                     cell_daily_cap={CELL: 200.0}, experiment_spend_mtd=100.0, experiment_cap=300.0)
    for k, v in kw.items():
        setattr(a, k, v)
    return a


def _ledger(**kw) -> SimpleNamespace:
    st = SimpleNamespace(actions={}, killed=False, kill_reason="", activations=[], human_edits=[], approvals={},
                         commands=[], memory={}, selfcheck=None, runs=[], alerts=[])
    for k, v in kw.items():
        setattr(st, k, v)
    return st


def _siblings(rows=None) -> pd.DataFrame:
    return pd.DataFrame(rows or [], columns=["market", "keyword", "app_code", "campaign_id", "bid"])


def _quality(**over) -> dict:
    q = {"M1": {"state": QualityState.GREEN, "detail": {}}, "M2": {"state": QualityState.GREEN, "detail": {}}}
    for m, st in over.items():
        q[m] = {"state": st, "detail": {}}
    return q


def _ctx(now=NOW, mode=Mode.LIVE) -> M.RunContext:
    return M.RunContext(product=fakes.FAKE_CODE, now=now, as_of=AS_OF, slot=M.Slot.MAIN, mode=mode, is_runner=True)


def _gctx(fr, tmp: Path, **kw):
    from asa_autopilot.guards import GuardContext
    base = dict(bundle=_bundle(fr), ctx=_ctx(), facts=_facts(), alloc=_alloc(), quality=_quality(),
                ledger_state=_ledger(), memory=M.Memory(), siblings=_siblings(),
                today_counts={"by_entity": {}, "numeric": 0, "by_rule": {}, "total": 0}, org_count=0,
                approvals={}, runner_ok=True, worktree_ok=True, plan_actions=[], live_fetched_at=NOW,
                kill_file=tmp / "KILL")
    base.update(kw)
    return GuardContext(**base)


def _bid_up(after=1.10, before=1.00, **kw) -> Action:
    a = Action(action_id="AS-ZZ-20261107-01", product=fakes.FAKE_CODE, rule_id=RuleId.R5_SCALE, entity=_ref_k(),
               field=Field.BID, op=Op.SET, before=before, after=after, direction=Direction.UP, cell=CELL,
               step_pct=round((after - before) / before, 6), month_spend_delta=30.0)
    for k, v in kw.items():
        setattr(a, k, v)
    return a


def _pause_brake(**kw) -> Action:
    a = Action(action_id="AS-ZZ-20261107-02", product=fakes.FAKE_CODE, rule_id=RuleId.R1_BRAKE, entity=_ref_k(),
               field=Field.STATUS, op=Op.SET, before="ENABLED", after="PAUSED", direction=Direction.DOWN, cell=CELL,
               month_spend_delta=-20.0)
    for k, v in kw.items():
        setattr(a, k, v)
    return a


def _harvest(text="xx grammar", **kw) -> Action:
    ref = EntityRef(EntityKind.KEYWORD, CID, AGID, None, text, "EXACT")
    a = Action(action_id="AS-ZZ-20261107-03", product=fakes.FAKE_CODE, rule_id=RuleId.S1_HARVEST, entity=ref,
               field=Field.EXISTENCE, op=Op.CREATE, before=None, after=None, direction=Direction.UP, cell=CELL,
               month_spend_delta=15.0, is_experiment=True, experiment_cost_cap=50.0,
               create_payload={"text": text, "matchType": "EXACT", "bidAmount": 0.9, "status": "ACTIVE"})
    for k, v in kw.items():
        setattr(a, k, v)
    return a


def _negative(text, **kw) -> Action:
    ref = EntityRef(EntityKind.NEGATIVE, CID, AGID, None, text, "EXACT")
    a = Action(action_id="AS-ZZ-20261107-04", product=fakes.FAKE_CODE, rule_id=RuleId.S2_NEGATIVE, entity=ref,
               field=Field.EXISTENCE, op=Op.CREATE, before=None, after=None, direction=Direction.DOWN, cell=CELL,
               month_spend_delta=-5.0, create_payload={"text": text, "matchType": "EXACT"})
    for k, v in kw.items():
        setattr(a, k, v)
    return a


def _intent(mkt="M2", ct="BRAND", purpose="template") -> dict:
    """Ý định chuẩn tắc của lệnh dựng khuôn (cùng dạng structure.intent_for)."""
    return {"product": fakes.FAKE_CODE, "network": "ASA", "kind": "campaign_create", "parent": f"{mkt}|{ct}",
            "purpose": purpose, "key_content": [], "language": None, "market": mkt, "test_id": None}


def _new_campaign(status="PAUSED", *, gen=1, name=None, base=None, **kw) -> Action:
    """Lệnh tạo camp theo SPEC v3: tên máy dựng <MKT>_<MÃ>_<LOẠI>_ap<intent8>, intent_key + ý định trong evidence."""
    from autopilot_core import structops as SO
    base = base or _intent()
    ik = SO.intent_key({**base, "generation": gen})
    name = name or SO.machine_name(["M2", fakes.FAKE_CODE, "BRAND"], ik[:8], prefix="")
    a = Action(action_id="AS-ZZ-20261107-05", product=fakes.FAKE_CODE, rule_id=RuleId.S5_NEW_CAMPAIGN,
               entity=EntityRef(EntityKind.CAMPAIGN, "NEW:M2-BRAND:camp"), field=Field.EXISTENCE, op=Op.CREATE,
               before=None, after=None, direction=Direction.UP, cell="M2|BRAND", month_spend_delta=40.0,
               is_experiment=True, experiment_cost_cap=60.0, group_id="AS-ZZ-20261107-05",
               evidence={"intent": base, "generation": gen}, intent_key=ik, placeholder="NEW:M2-BRAND:camp",
               purpose="template",
               create_payload={"name": name, "adamId": fakes.FAKE_ADAM, "countriesOrRegions": ["M2"],
                               "dailyBudgetAmount": 50.0, "status": status, "_intent_key": ik})
    for k, v in kw.items():
        setattr(a, k, v)
    return a


def _bundle_v3(fr, markets=None, **kw) -> M.Bundle:
    """Bundle có khối control.structure (thị trường opt-in dựng khuôn)."""
    b = _bundle(fr, **kw)
    b.control = dict(b.control, structure={"markets": markets if markets is not None else
                                           {"M1": {"allow_create": True, "allow_split": True,
                                                   "allow_cross_negative": True},
                                            "M2": {"allow_create": True}}})
    return b


def _gctx_v3(fr, tmp: Path, **kw):
    base = dict(bundle=_bundle_v3(fr), lines=[])
    base.update(kw)
    return _gctx(fr, tmp, **base)


def _live(**kw) -> EntityState:
    s = copy.deepcopy(_entities()[_ref_k().key()])
    for k, v in kw.items():
        setattr(s, k, v)
    return s


def _intent_ledger(action: Action, **kw) -> SimpleNamespace:
    d = action.to_json()
    d.update(state="INTENT", history=[{"event": "INTENT", "ts": NOW.isoformat()}], executed_at=None,
             rolled_back_by=None)
    return _ledger(actions={action.action_id: d}, **kw)


def _executed(action_id: str, *, days_ago: float, direction="UP", after=1.0, rule="R5_SCALE", ekey=None,
              fld="bid", rolled_back_by=None, kind="KEYWORD", op="SET") -> dict:
    return {"action_id": action_id, "entity_key": ekey or _ref_k().key(), "field": fld, "direction": direction,
            "rule_id": rule, "after": after, "op": op, "entity": {"kind": kind, "campaign_id": CID},
            "state": "EXECUTED", "history": [{"event": "INTENT"}, {"event": "EXECUTED"}],
            "executed_at": (NOW - timedelta(days=days_ago)).isoformat(), "rolled_back_by": rolled_back_by}


# ----------------------------------------------------------------------------------------------- test


def run(tmp: Path):
    h = Harness("guards")
    from asa_autopilot import guards as GD

    saved = {k: sys.modules.get(k) for k in ("asa_update",)}
    fake_writer = types.ModuleType("asa_update")
    for k, v in HARD.items():
        setattr(fake_writer, k, v)
    sys.modules["asa_update"] = fake_writer
    try:
        with fakes.fake_root(tmp / "root") as fr:
            _run(h, GD, fr, tmp)
            _run_fixes(h, GD, fr, tmp)
            _run_v3(h, GD, fr, tmp)
    finally:
        for k, v in saved.items():
            if v is None:
                sys.modules.pop(k, None)
            else:
                sys.modules[k] = v
    return h.result()


def _bad(results) -> dict:
    return {r.gid: r for r in results if r.outcome != GuardOutcome.PASS}


def _only(h: Harness, label: str, results, gid: GuardId, out: GuardOutcome = GuardOutcome.BLOCK) -> None:
    bad = _bad(results)
    ok = set(bad) == {gid} and bad[gid].outcome == out
    h.check(label, ok, "; ".join(f"{g.value}={r.outcome.value}:{r.detail}" for g, r in bad.items()) or "không guard nào chặn")


def _run(h: Harness, GD, fr, tmp: Path) -> None:
    P, X = Phase.PLAN, Phase.EXECUTE
    chk = GD.check

    # ---- nền: action tăng bid hợp lệ qua đủ 33 guard ở cả hai pha
    g = _gctx(fr, tmp)
    res = chk(_bid_up(), g, P)
    h.check("trả đủ 33 kết quả theo thứ tự G01–G31 rồi G32–G33",
            [r.gid for r in res] == list(GuardId) + list(M.GuardIdV3))
    h.check("nền PLAN: PASS cả 33", GD.outcome(res) == GuardOutcome.PASS, str(_bad(res)))
    h.check("PLAN: G18 chờ pha EXECUTE", "chờ pha EXECUTE" in res[17].detail)
    a = _bid_up()
    gx = _gctx(fr, tmp, ledger_state=_intent_ledger(a))
    resx = chk(a, gx, X, _live())
    h.check("nền EXECUTE: PASS cả 33", GD.outcome(resx) == GuardOutcome.PASS, str(_bad(resx)))
    hv = _harvest()
    h.check("nền harvest CREATE keyword: PASS", GD.outcome(chk(hv, _gctx(fr, tmp), P)) == GuardOutcome.PASS,
            str(_bad(chk(hv, _gctx(fr, tmp), P))))
    nc = _new_campaign()
    h.check("nền camp mới PAUSED (tên máy, thị trường opt-in, thế hệ 1): PASS",
            GD.outcome(chk(nc, _gctx_v3(fr, tmp), P)) == GuardOutcome.PASS, str(_bad(chk(nc, _gctx_v3(fr, tmp), P))))

    # ---- mỗi guard một fixture rớt đúng chỗ
    _only(h, "G01 sổ DỪNG", chk(_bid_up(), _gctx(fr, tmp, ledger_state=_ledger(killed=True, kill_reason="DUNG")), P),
          GuardId.G01_KILL)
    (tmp / "KILL").write_text("x", encoding="utf-8")
    _only(h, "G01 file KILL", chk(_bid_up(), _gctx(fr, tmp), P), GuardId.G01_KILL)
    (tmp / "KILL").unlink()
    r = chk(_bid_up(), _gctx(fr, tmp, bundle=_bundle(fr, mode=Mode.SHADOW)), P)
    _only(h, "G02 SHADOW", r, GuardId.G02_MODE)
    h.check("G02 detail = SHADOW", _bad(r).get(GuardId.G02_MODE) and _bad(r)[GuardId.G02_MODE].detail == "SHADOW")
    _only(h, "G03 máy không giữ khoá (ASA, sản phẩm) (EXECUTE)",
          chk(a, _gctx(fr, tmp, ledger_state=_intent_ledger(a), runner_ok=False), X, _live()), GuardId.G03_RUNNER)
    h.check("G03 PLAN không xét", GD.outcome(chk(_bid_up(), _gctx(fr, tmp, runner_ok=False), P)) == GuardOutcome.PASS)
    r3 = GD.g03_runner(a, _gctx(fr, tmp, runner_ok=False), X, _live())
    h.check("G03 (D3) lý do nêu khoá ASA của sản phẩm, không còn chữ 'runner'",
            r3.outcome == GuardOutcome.BLOCK and "khoá ASA" in r3.detail and "runner" not in r3.detail, r3.detail)
    ctx_h = _ctx()
    ctx_h.is_runner = False
    ctx_h.holds_claim = True
    h.check("G03 ctx.holds_claim (trường mới) thắng is_runner cũ",
            GD.g03_runner(a, _gctx(fr, tmp, ctx=ctx_h), X, _live()).outcome == GuardOutcome.PASS)
    ctx_n = _ctx()
    ctx_n.holds_claim = False
    h.check("G03 ctx.holds_claim = False → BLOCK dù is_runner cũ True",
            GD.g03_runner(a, _gctx(fr, tmp, ctx=ctx_n), X, _live()).outcome == GuardOutcome.BLOCK)
    _only(h, "G04 chưa kích hoạt", chk(_bid_up(), _gctx(fr, tmp, bundle=_bundle(fr, activated=False)), P),
          GuardId.G04_ACTIVATION)
    h.check("G04 (D5) lý do nêu mã khoá control / người duyệt (không còn '4 mã băm')",
            "người duyệt" in GD.g04_activation(a, _gctx(fr, tmp, bundle=_bundle(fr, activated=False)), P, None).detail)
    _only(h, "G05 file đường ghi bẩn (EXECUTE)",
          chk(a, _gctx(fr, tmp, ledger_state=_intent_ledger(a), worktree_ok=False,
                       worktree_dirty=["scripts/asa_autopilot/policy.py"]), X, _live()), GuardId.G05_WORKTREE)
    r5 = GD.g05_worktree(a, _gctx(fr, tmp, worktree_ok=False, worktree_dirty=["scripts/asa_autopilot/policy.py"]), X,
                         _live())
    h.check("G05 (D5) lệnh TĂNG bị chặn, lý do nêu tên file + 'chỉ giảm/phanh/DUNG'",
            r5.outcome == GuardOutcome.BLOCK and "scripts/asa_autopilot/policy.py" in r5.detail
            and "chỉ giảm/phanh/DUNG" in r5.detail, r5.detail)
    gw = _gctx(fr, tmp, worktree_ok=False, worktree_dirty=["config/asa_autopilot.json"])
    for rid in (RuleId.R1_BRAKE, RuleId.T_BRAKE, RuleId.T_CLOSE, RuleId.R5_BUDGET_DOWN):
        r = GD.g05_worktree(_pause_brake(rule_id=rid), gw, X, None)
        h.check(f"G05 đường ghi bẩn: {rid.value} chiều DOWN → PASS (lượt chỉ phanh/giảm)",
                r.outcome == GuardOutcome.PASS and "config/asa_autopilot.json" in r.detail, r.detail)
    r = GD.g05_worktree(_pause_brake(rule_id=RuleId.T_CLOSE, direction=Direction.UP), gw, X, None)
    h.check("G05 đường ghi bẩn: chiều UP (kể cả luật phanh) → BLOCK", r.outcome == GuardOutcome.BLOCK, r.detail)
    r = GD.g05_worktree(_bid_up(), _gctx(fr, tmp, worktree_ok=False), X, None)
    h.check("G05 git status đọc lỗi (không có danh sách file) → BLOCK lệnh tăng, nêu 'đọc lỗi'",
            r.outcome == GuardOutcome.BLOCK and "đọc lỗi" in r.detail, r.detail)
    h.check("G05 PLAN không xét", GD.g05_worktree(_bid_up(), gw, P, None).outcome == GuardOutcome.PASS)
    ents = _entities()
    ents[_ref_c().key()].adam_id = "999999999"
    _only(h, "G06 camp thuộc adamId lạ", chk(_bid_up(), _gctx(fr, tmp, facts=_facts(entities=ents)), P),
          GuardId.G06_PRODUCT)
    _only(h, "G06 live adamId lạ (EXECUTE)", chk(a, gx, X, _live(adam_id="999999999")), GuardId.G06_PRODUCT)
    b7 = _bundle(fr)
    b7.control["scope"]["exclude_campaign_ids"] = [CID]
    _only(h, "G07 camp bị loại khỏi phạm vi", chk(_bid_up(), _gctx(fr, tmp, bundle=b7), P), GuardId.G07_ALLOWLIST)
    _only(h, "G07 camp của app anh em",
          chk(_bid_up(), _gctx(fr, tmp, siblings=_siblings([["M9", "other", "YY", CID, 1.0]])), P),
          GuardId.G07_ALLOWLIST)
    _only(h, "G08 live lệch tiền tệ (EXECUTE)", chk(a, gx, X, _live(currency="EUR")), GuardId.G08_CURRENCY)
    ents = _entities()
    ents[_ref_k().key()].deleted = True
    _only(h, "G09 thực thể đã xoá", chk(_bid_up(), _gctx(fr, tmp, facts=_facts(entities=ents)), P),
          GuardId.G09_ENTITY_STATE)
    _only(h, "G10 toàn vẹn trượt chặn UP",
          chk(_bid_up(), _gctx(fr, tmp, facts=_facts(integrity={"_ok": False, "snapshot": {"ok": False}})), P),
          GuardId.G10_INTEGRITY)
    # gộp v3 ↔ luongtd (TK-1): hộp thư bot hỏng (cổng 'mailbox') ⇒ lượt CHỈ phanh/giảm — lệnh giảm chi chiều DOWN của v3
    # (phanh / đóng camp test kể cả lệnh dừng test của DUNG HOAN, giảm ngân sách đối xứng) phải qua G10; UP vẫn chặn
    gm = _gctx(fr, tmp, facts=_facts(integrity={"_ok": False, "mailbox": {"ok": False}}))
    for rid in (RuleId.R1_BRAKE, RuleId.T_BRAKE, RuleId.T_CLOSE, RuleId.R5_BUDGET_DOWN):
        r = GD.g10_integrity(_pause_brake(rule_id=rid), gm, P, None)
        h.check(f"G10 hộp thư hỏng: {rid.value} chiều DOWN → PASS (lượt chỉ phanh/giảm)",
                r.outcome == GuardOutcome.PASS, r.detail)
    r = GD.g10_integrity(_pause_brake(rule_id=RuleId.T_CLOSE, direction=Direction.UP), gm, P, None)
    h.check("G10 hộp thư hỏng: T_CLOSE chiều UP → BLOCK", r.outcome == GuardOutcome.BLOCK, r.detail)
    r = GD.g10_integrity(_pause_brake(rule_id=RuleId.S12_DEDUPE), gm, P, None)
    h.check("G10 cổng trượt: S12_DEDUPE vẫn BLOCK (structure.run không lập S12 khi cổng trượt)",
            r.outcome == GuardOutcome.BLOCK, r.detail)
    ents = _entities()
    ents[_ref_c().key()].name = f"M1 Generic {M.HOLD_TOKEN}"
    _only(h, "G11 claude-hold trong tên camp", chk(_bid_up(), _gctx(fr, tmp, facts=_facts(entities=ents)), P),
          GuardId.G11_HOLD)
    b11 = _bundle(fr)
    b11.control["hold"] = [_ref_a().key()]
    _only(h, "G11 control.hold ad group", chk(_bid_up(), _gctx(fr, tmp, bundle=b11), P), GuardId.G11_HOLD)
    he = [{"entity_key": _ref_k().key(), "field": "bid", "ts": (NOW - timedelta(days=2)).isoformat(), "old": 0.9,
           "new": 1.0}]
    _only(h, "G12 người sửa cùng đòn bẩy 2 ngày trước",
          chk(_bid_up(), _gctx(fr, tmp, ledger_state=_ledger(human_edits=he)), P), GuardId.G12_HUMAN)
    he2 = [{"entity_key": _ref_k().key(), "field": "bidAmount", "ts": (NOW - timedelta(days=20)).isoformat(),
            "old": 1.10, "new": 1.0}]
    _only(h, "G12 không sửa ngược giá trị trước của người",
          chk(_bid_up(), _gctx(fr, tmp, ledger_state=_ledger(human_edits=he2)), P), GuardId.G12_HUMAN)
    he3 = [{"entity_key": _ref_k().key(), "field": "status", "ts": (NOW - timedelta(days=1)).isoformat(),
            "old": "PAUSED", "new": "ENABLED"}]
    _only(h, "G12 người sửa đòn khác 1 ngày trước",
          chk(_bid_up(), _gctx(fr, tmp, ledger_state=_ledger(human_edits=he3)), P), GuardId.G12_HUMAN)
    led13 = _ledger(actions={"AS-ZZ-20261104-01": _executed("AS-ZZ-20261104-01", days_ago=3, after=1.0)})
    _only(h, "G13 cooldown bid 7 ngày", chk(_bid_up(), _gctx(fr, tmp, ledger_state=led13), P), GuardId.G13_COOLDOWN)
    _only(h, "G14 bước 30% vượt trần", chk(_bid_up(after=1.30), _gctx(fr, tmp), P), GuardId.G14_STEP_CAP)
    _only(h, "G14 bước 12% vượt trần policy 10% (dưới trần cứng)", chk(_bid_up(after=1.12), _gctx(fr, tmp), P),
          GuardId.G14_STEP_CAP)
    _only(h, "G15 bid > 1,0 × KPI ô", chk(_bid_up(), _gctx(fr, tmp, alloc=_alloc(cell_kpi={CELL: 1.05})), P),
          GuardId.G15_ABS_CAP)
    _only(h, "G16 thực thể đã đổi hôm nay",
          chk(_bid_up(), _gctx(fr, tmp, today_counts={"by_entity": {_ref_k().key(): 1}, "numeric": 1,
                                                      "by_rule": {}, "total": 1}), P), GuardId.G16_RATE)
    _only(h, "G16 org dùng hết quota thường (UP)", chk(_bid_up(), _gctx(fr, tmp, org_count=100), P), GuardId.G16_RATE)
    others = []
    for i in range(45):
        o = _bid_up(action_id=f"AS-ZZ-20261107-{i + 10:02d}",
                    entity=EntityRef(EntityKind.KEYWORD, CID, AGID, f"K{i}", None, None))
        o.guards = [M.GuardResult(GuardId.G01_KILL, GuardOutcome.PASS)]
        others.append(o)
    g16p = GD.g16_rate(_bid_up(), _gctx(fr, tmp, plan_actions=others), P, None)
    h.check("G16 pha PLAN: 45 lệnh số đã qua trong kế hoạch ⇒ chặn lệnh thứ 46 (≤ 40/ngày)",
            g16p.outcome == GuardOutcome.BLOCK, g16p.detail)
    g16x = GD.g16_rate(_bid_up(), _gctx(fr, tmp, plan_actions=others), X, None)
    h.check("G16 pha EXECUTE: không đếm trùng lệnh mới qua guard lúc lập kế hoạch (executor tự cộng lệnh đã áp)",
            g16x.outcome == GuardOutcome.PASS, g16x.detail)
    h.check("G16 phanh DOWN được dùng quota dự phòng",
            GD.outcome(chk(_pause_brake(), _gctx(fr, tmp, org_count=100), P)) == GuardOutcome.PASS)
    _only(h, "G17 chất lượng INSUFFICIENT chặn UP",
          chk(_bid_up(), _gctx(fr, tmp, quality=_quality(M1=QualityState.INSUFFICIENT)), P), GuardId.G17_QUALITY)
    _only(h, "G18 so-và-đặt lệch (EXECUTE)", chk(a, gx, X, _live(bid=1.05)), GuardId.G18_CAS)
    _only(h, "G19 ngoài khung giờ ⇒ DEFER", chk(_bid_up(), _gctx(fr, tmp, ctx=_ctx(NOW.replace(hour=20))), P),
          GuardId.G19_TIME, GuardOutcome.DEFER)
    _only(h, "G20 bid < 0,3 × CPT28", chk(_bid_up(), _gctx(fr, tmp, facts=_facts(daily=_daily(cpt=5.0))), P),
          GuardId.G20_MAGNITUDE)
    _only(h, "G21 dự phóng 1,21 không duyệt", chk(_bid_up(month_spend_delta=930.0), _gctx(fr, tmp), P),
          GuardId.G21_BUDGET_CEILING)
    _only(h, "G22 cần duyệt mà chưa có",
          chk(_bid_up(cls=ActionClass.NEEDS_APPROVAL, tier=ApprovalTier.LEADER), _gctx(fr, tmp), P),
          GuardId.G22_APPROVAL)
    _only(h, "G23 GET live cũ 10 phút (EXECUTE)",
          chk(a, _gctx(fr, tmp, ledger_state=_intent_ledger(a), live_fetched_at=NOW - timedelta(minutes=10)), X,
              _live()), GuardId.G23_PAYLOAD)
    _only(h, "G24 thiếu dòng INTENT (EXECUTE)", chk(a, _gctx(fr, tmp), X, _live()), GuardId.G24_IDEMPOTENT)
    led24 = _ledger(actions={a.action_id: dict(a.to_json(), state="ALREADY_APPLIED", history=[], executed_at=None)})
    _only(h, "G24 action_id đã áp", chk(_bid_up(), _gctx(fr, tmp, ledger_state=led24), P), GuardId.G24_IDEMPOTENT)
    mem = M.Memory(reverted_levels={f"{_ref_k().key()}|bid": [1.10]})
    _only(h, "G25 mức từng bị hoàn", chk(_bid_up(), _gctx(fr, tmp, memory=mem), P), GuardId.G25_OSCILLATION)
    led25 = _ledger(actions={"AS-ZZ-20261029-01": _executed("AS-ZZ-20261029-01", days_ago=9, after=1.0),
                             "AS-ZZ-20261031-01": _executed("AS-ZZ-20261031-01", days_ago=8, after=1.0)})
    _only(h, "G25 ≤ 2 lần đổi bid/14 ngày", chk(_bid_up(), _gctx(fr, tmp, ledger_state=led25), P),
          GuardId.G25_OSCILLATION)
    _only(h, "G26 chưa làm tròn 0,01", chk(_bid_up(after=1.095), _gctx(fr, tmp), P), GuardId.G26_ROUNDING)
    _only(h, "G26 làm tròn LÊN ở lệnh UP", chk(_bid_up(evidence={"after_raw": 1.091}), _gctx(fr, tmp), P),
          GuardId.G26_ROUNDING)
    sib = _siblings([["M1", "Learn XX", fakes.FAKE_SIBLING, "9001", 1.2]])
    _only(h, "G27 trùng từ khoá app anh em", chk(_bid_up(), _gctx(fr, tmp, siblings=sib), P),
          GuardId.G27_SIBLING_OVERLAP)
    h.check("G27 trùng nhưng CPI biên thấp hơn ≥ 20% ⇒ PASS",
            GD.outcome(chk(_bid_up(evidence={"marginal_cpi": 1.0, "sibling_marginal_cpi": 2.0}),
                           _gctx(fr, tmp, siblings=sib), P)) == GuardOutcome.PASS)
    _only(h, "G28 harvest brand app anh em", chk(_harvest("yyapp dictionary"), _gctx(fr, tmp), P), GuardId.G28_BRAND)
    _only(h, "G28 negative brand chính mình", chk(_negative("zzapp"), _gctx(fr, tmp), P), GuardId.G28_BRAND)
    _only(h, "G28 negative brand anh em", chk(_negative("yyapp pro"), _gctx(fr, tmp), P), GuardId.G28_BRAND)
    h.check("G28 negative thường ⇒ PASS",
            GD.outcome(chk(_negative("free xx game"), _gctx(fr, tmp), P)) == GuardOutcome.PASS)
    _only(h, "G29 vượt quỹ thử nghiệm 10%", chk(_harvest(experiment_cost_cap=250.0), _gctx(fr, tmp), P),
          GuardId.G29_EXPERIMENT_BUDGET)
    _only(h, "G30 tạo camp ở trạng thái bật", chk(_new_campaign(status="ENABLED"), _gctx_v3(fr, tmp), P),
          GuardId.G30_CREATE_PAUSED)
    rdel = chk(_pause_brake(after="DELETED"), _gctx(fr, tmp), P)
    h.check("G30 xoá thực thể ⇒ BLOCK", _bad(rdel).get(GuardId.G30_CREATE_PAUSED) is not None)

    # ---- chính sách
    bad_facts = _facts(integrity={"_ok": False, "coverage": {"ok": False}})
    rb = chk(_pause_brake(), _gctx(fr, tmp, facts=bad_facts, quality=_quality(M1=QualityState.RED),
                                   ctx=_ctx(NOW.replace(hour=22))), P)
    h.check("phanh DOWN qua được khi toàn vẹn trượt + chất lượng ĐỎ + ngoài giờ",
            GD.outcome(rb) == GuardOutcome.PASS, str(_bad(rb)))
    rb2 = chk(_pause_brake(month_spend_delta=-20.0), _gctx(fr, tmp, alloc=_alloc(projection_month=4800.0)), P)
    h.check("phanh DOWN qua G21 dù dự phóng đã > 150%", _bad(rb2).get(GuardId.G21_BUDGET_CEILING) is None)
    for st in (QualityState.DATA_MISSING, QualityState.AMBER, QualityState.RED):
        _only(h, f"UP bị chặn khi chất lượng {st.value}",
              chk(_bid_up(), _gctx(fr, tmp, quality=_quality(M1=st)), P), GuardId.G17_QUALITY)
    q_gap = _quality()
    q_gap["M1"]["detail"] = {"user_ads_gap": 0.08}
    _only(h, "UP bị chặn khi lệch User Ads > 5%", chk(_bid_up(), _gctx(fr, tmp, quality=q_gap), P),
          GuardId.G17_QUALITY)

    sys.modules["asa_update"] = None          # import trần cứng thất bại
    try:
        rh = chk(_bid_up(), _gctx(fr, tmp), P)
    finally:
        sys.modules["asa_update"] = _writer_back()
    h.check("trần cứng thiếu import ⇒ G14 BLOCK", _bad(rh).get(GuardId.G14_STEP_CAP) is not None, str(_bad(rh)))
    h.check("trần cứng thiếu import ⇒ G21 BLOCK", _bad(rh).get(GuardId.G21_BUDGET_CEILING) is not None)
    broken = types.ModuleType("asa_update")
    broken.HARD_BID_STEP = 0.25
    sys.modules["asa_update"] = broken        # thiếu hằng số
    try:
        rh2 = chk(_bid_up(), _gctx(fr, tmp), P)
    finally:
        sys.modules["asa_update"] = _writer_back()
    h.check("writer thiếu hằng số ⇒ G14 BLOCK", _bad(rh2).get(GuardId.G14_STEP_CAP) is not None)

    def proj(pct, *, tier=ApprovalTier.NONE, appr=None, cls=ActionClass.AUTO):
        act = _bid_up(month_spend_delta=round(pct * 3000.0 - 2700.0, 6), cls=cls, tier=tier)
        g2 = _gctx(fr, tmp, approvals=appr or {}, plan_actions=[act])
        return chk(act, g2, P)

    def ap(handle, tier, ceiling, hours_ago=1.0):
        return {"AS-ZZ-20261107-01": {"handle": handle, "tier": tier, "ceiling_pct": ceiling,
                                      "ts": (NOW - timedelta(hours=hours_ago)).isoformat()}}

    h.check("dự phóng 1,19 tự làm ⇒ PASS", GD.outcome(proj(1.19)) == GuardOutcome.PASS, str(_bad(proj(1.19))))
    _only(h, "dự phóng 1,21 không duyệt ⇒ G21 BLOCK", proj(1.21), GuardId.G21_BUDGET_CEILING)
    r130 = proj(1.30, tier=ApprovalTier.LEADER, cls=ActionClass.NEEDS_APPROVAL, appr=ap("ZzLead", "LEADER", 1.35))
    h.check("dự phóng 1,30 duyệt LEADER ⇒ PASS", GD.outcome(r130) == GuardOutcome.PASS, str(_bad(r130)))
    r140l = proj(1.40, tier=ApprovalTier.OWNER, cls=ActionClass.NEEDS_APPROVAL, appr=ap("ZzLead", "LEADER", 1.40))
    h.check("dự phóng 1,40 duyệt LEADER ⇒ G21 BLOCK", _bad(r140l).get(GuardId.G21_BUDGET_CEILING) is not None)
    h.check("dự phóng 1,40 duyệt LEADER ⇒ G22 BLOCK", _bad(r140l).get(GuardId.G22_APPROVAL) is not None)
    r140o = proj(1.40, tier=ApprovalTier.OWNER, cls=ActionClass.NEEDS_APPROVAL, appr=ap("ZzOwner", "OWNER", 1.50))
    h.check("dự phóng 1,40 duyệt OWNER ⇒ PASS", GD.outcome(r140o) == GuardOutcome.PASS, str(_bad(r140o)))
    r151 = proj(1.51, tier=ApprovalTier.OWNER, cls=ActionClass.NEEDS_APPROVAL, appr=ap("ZzOwner", "OWNER", 1.50))
    h.check("dự phóng 1,51 ⇒ G21 BLOCK dù OWNER duyệt", _bad(r151).get(GuardId.G21_BUDGET_CEILING) is not None)
    rexp = proj(1.30, tier=ApprovalTier.LEADER, cls=ActionClass.NEEDS_APPROVAL,
                appr=ap("ZzLead", "LEADER", 1.35, hours_ago=30))
    h.check("duyệt quá 24 giờ ⇒ BLOCK", GD.outcome(rexp) == GuardOutcome.BLOCK)
    rfake = proj(1.30, tier=ApprovalTier.LEADER, cls=ActionClass.NEEDS_APPROVAL, appr=ap("Mallory", "OWNER", 1.50))
    h.check("người duyệt ngoài control.approvers ⇒ BLOCK", GD.outcome(rfake) == GuardOutcome.BLOCK)
    act_st = _bid_up(month_spend_delta=1200.0, cls=ActionClass.NEEDS_APPROVAL, tier=ApprovalTier.LEADER)
    rst = chk(act_st, _gctx(fr, tmp, approvals=ap("ZzLead", "LEADER", 1.35), plan_actions=[]), P)
    h.check("kế hoạch hôm nay không còn việc đã duyệt ⇒ G22 BLOCK (STALE)",
            _bad(rst).get(GuardId.G22_APPROVAL) is not None)

    rout = chk(_bid_up(), _gctx(fr, tmp, ctx=_ctx(NOW.replace(hour=6))), P)
    h.check("ngoài giờ ⇒ outcome DEFER (không BLOCK)", GD.outcome(rout) == GuardOutcome.DEFER)
    fr.write_json(fr.root / "config" / "seasonal_calendar.json", {"markets": {"M1": [
        {"loai_moc": "ngay_le", "ten_moc": "Lễ giả M1", "ngay_bat_dau": "2026-11-07", "ngay_ket_thuc": "2026-11-07",
         "trang_thai": "đã công bố"}]}})
    _only(h, "lịch mùa vụ chặn UP ⇒ DEFER", chk(_bid_up(), _gctx(fr, tmp), P), GuardId.G19_TIME, GuardOutcome.DEFER)
    h.check("lịch mùa vụ không chặn phanh DOWN", GD.outcome(chk(_pause_brake(), _gctx(fr, tmp), P)) == GuardOutcome.PASS)

    rnolive = chk(a, gx, X, None)
    h.check("EXECUTE SET thiếu live ⇒ BLOCK (G18)", _bad(rnolive).get(GuardId.G18_CAS) is not None)
    h.check("EXECUTE SET thiếu live ⇒ BLOCK (G09)", _bad(rnolive).get(GuardId.G09_ENTITY_STATE) is not None)
    h.check("thiếu facts ⇒ BLOCK (đọc lỗi)", GD.outcome(chk(_bid_up(), _gctx(fr, tmp, facts=None), P))
            == GuardOutcome.BLOCK)
    h.check("outcome rỗng ⇒ BLOCK", GD.outcome([]) == GuardOutcome.BLOCK)
    h.check("outcome DEFER khi chỉ có DEFER",
            GD.outcome([M.GuardResult(GuardId.G19_TIME, GuardOutcome.DEFER),
                        M.GuardResult(GuardId.G01_KILL, GuardOutcome.PASS)]) == GuardOutcome.DEFER)
    h.check("outcome BLOCK thắng DEFER",
            GD.outcome([M.GuardResult(GuardId.G19_TIME, GuardOutcome.DEFER),
                        M.GuardResult(GuardId.G14_STEP_CAP, GuardOutcome.BLOCK)]) == GuardOutcome.BLOCK)


def _gres(results, gid: GuardId):
    return next((r for r in results if r.gid == gid), None)


def _run_fixes(h: Harness, GD, fr, tmp: Path) -> None:
    """Khoá lỗi phản biện 07/11: duyệt không nâng trần chung · bật camp tạm dừng phải qua trần Σ ngân sách ngày ·
    camp chưa phân loại (UNKNOWN): máy không đụng — không tăng, không giảm (chủ sở hữu 11/11/2026 thay luật 07/11 "vẫn được
    phanh"); chỉ luật hoàn lệnh cũ của chính máy được qua G07."""
    P = Phase.PLAN
    chk = GD.check
    # 1) duyệt scale của việc KHÁC không cho lệnh này tự vượt 120%
    al = _alloc(projection_month=3750.0, approved_ceiling_pct=1.35)
    other = {"AS-ZZ-20261106-09": {"handle": "ZzLead", "tier": "LEADER", "ts": NOW.isoformat(), "ceiling_pct": 1.35,
                                   "expires_at": (NOW + timedelta(hours=20)).isoformat()}}
    a = _bid_up(tier=ApprovalTier.LEADER, cls=ActionClass.NEEDS_APPROVAL)
    r = _gres(chk(a, _gctx(fr, tmp, alloc=al, ledger_state=_ledger(approvals=dict(other)), approvals=dict(other)), P),
              GuardId.G21_BUDGET_CEILING)
    h.check("G21 duyệt của action KHÁC không nâng trần: dự phóng 126% → BLOCK",
            r is not None and r.outcome == GuardOutcome.BLOCK, r.detail if r else "")
    mine = {a.action_id: dict(other["AS-ZZ-20261106-09"])}
    r = _gres(chk(a, _gctx(fr, tmp, alloc=al, ledger_state=_ledger(approvals=dict(mine)), approvals=dict(mine)), P),
              GuardId.G21_BUDGET_CEILING)
    h.check("G21 duyệt ĐÚNG action này (135%): dự phóng 126% → PASS", r is not None and r.outcome == GuardOutcome.PASS,
            r.detail if r else "")
    # 2) bật camp đang tạm dừng = thêm ngân sách ngày của nó vào Σ (A4)
    ents = _entities()
    big = EntityState(_ref_c("5009"), name="M1 Generic paused", status="PAUSED", daily_budget=5000.0, currency="USD",
                      adam_id=fakes.FAKE_ADAM, countries=("M1",), market="M1", ctype=CampaignType.GENERIC)
    small = EntityState(_ref_c("5010"), name="M1 Generic paused 2", status="PAUSED", daily_budget=40.0, currency="USD",
                        adam_id=fakes.FAKE_ADAM, countries=("M1",), market="M1", ctype=CampaignType.GENERIC)
    ents.update({big.ref.key(): big, small.ref.key(): small})

    def enable(cid: str) -> Action:
        return Action(action_id="AS-ZZ-20261107-11", product=fakes.FAKE_CODE, rule_id=RuleId.S9_REENABLE,
                      entity=_ref_c(cid), field=Field.STATUS, op=Op.SET, before="PAUSED", after="ENABLED",
                      direction=Direction.UP, cell=CELL, month_spend_delta=20.0)
    g = _gctx(fr, tmp, facts=_facts(entities=ents))
    r = _gres(chk(enable("5009"), g, P), GuardId.G15_ABS_CAP)
    h.check("G15 bật camp tạm dừng ngân sách 5.000/ngày → BLOCK (Σ ngân sách ngày vượt trần)",
            r is not None and r.outcome == GuardOutcome.BLOCK, r.detail if r else "")
    r = _gres(chk(enable("5010"), _gctx(fr, tmp, facts=_facts(entities=ents)), P), GuardId.G15_ABS_CAP)
    h.check("G15 bật camp tạm dừng ngân sách 40/ngày trong trần → PASS",
            r is not None and r.outcome == GuardOutcome.PASS, r.detail if r else "")
    # 3) camp UNKNOWN: máy không đụng — không tăng, KHÔNG giảm (11/11 thay luật 07/11); hoàn lệnh cũ của máy được qua
    r = _gres(chk(_bid_up(cell="M1|UNKNOWN"), _gctx(fr, tmp), P), GuardId.G07_ALLOWLIST)
    h.check("G07 camp chưa phân loại (UNKNOWN): lệnh tăng → BLOCK", r is not None and r.outcome == GuardOutcome.BLOCK,
            r.detail if r else "")
    _only(h, "G07 camp chưa phân loại (UNKNOWN): phanh dừng từ khoá → BLOCK (chỉ G07 chặn — trước 11/11 lọt cả 31 guard)",
          chk(_pause_brake(cell="M1|UNKNOWN"), _gctx(fr, tmp), P), GuardId.G07_ALLOWLIST)
    r = _gres(chk(_pause_brake(cell="M1|UNKNOWN"), _gctx(fr, tmp), P), GuardId.G07_ALLOWLIST)
    h.check("G07 UNKNOWN: lý do nói rõ 'máy không đụng', không phải 'chỉ cho chiều giảm'",
            r is not None and "máy không đụng" in r.detail and "chiều giảm" not in r.detail, r.detail if r else "")
    budget_cut = Action(action_id="AS-ZZ-20261107-12", product=fakes.FAKE_CODE, rule_id=RuleId.R1_BRAKE,
                        entity=_ref_c(), field=Field.DAILY_BUDGET, op=Op.SET, before=50.0, after=25.0,
                        direction=Direction.DOWN, cell="M1|UNKNOWN", step_pct=-0.5, month_spend_delta=-100.0)
    _only(h, "G07 UNKNOWN: R1 cắt ngân sách ngày camp 50 → 25 → BLOCK (chỉ G07)", chk(budget_cut, _gctx(fr, tmp), P),
          GuardId.G07_ALLOWLIST)
    _only(h, "G07 UNKNOWN: S2 negative trên camp chưa phân loại → BLOCK (chỉ G07)",
          chk(_negative("free games", cell="M1|UNKNOWN"), _gctx(fr, tmp), P), GuardId.G07_ALLOWLIST)
    sm_off = Action(action_id="AS-ZZ-20261107-13", product=fakes.FAKE_CODE, rule_id=RuleId.S4_SEARCH_MATCH,
                    entity=_ref_a(), field=Field.SEARCH_MATCH, op=Op.SET, before=True, after=False,
                    direction=Direction.DOWN, cell="M1|UNKNOWN", month_spend_delta=-10.0)
    r = _gres(chk(sm_off, _gctx(fr, tmp), P), GuardId.G07_ALLOWLIST)
    h.check("G07 UNKNOWN: S4 tắt Search Match → BLOCK", r is not None and r.outcome == GuardOutcome.BLOCK,
            r.detail if r else "")
    # hai nguồn: ô của lệnh đã phân loại nhưng camp trong facts là UNKNOWN (phân loại trôi) → vẫn BLOCK
    ents_u = _entities()
    ents_u[_ref_c().key()].ctype = CampaignType.UNKNOWN
    r = _gres(chk(_pause_brake(), _gctx(fr, tmp, facts=_facts(entities=ents_u)), P), GuardId.G07_ALLOWLIST)
    h.check("G07 ô GENERIC nhưng camp trong facts UNKNOWN → BLOCK (hai nguồn, fail-closed)",
            r is not None and r.outcome == GuardOutcome.BLOCK, r.detail if r else "")
    r = _gres(chk(_pause_brake(), _gctx(fr, tmp), P), GuardId.G07_ALLOWLIST)
    h.check("G07 (đối chứng) camp đã phân loại GENERIC: phanh → PASS", r is not None and r.outcome == GuardOutcome.PASS,
            r.detail if r else "")
    # miễn: hoàn lệnh cũ của chính máy (W_REVERT / Q_REVERT / CMD_REVERT) trên ô UNKNOWN
    for rule, d in ((RuleId.W_REVERT, Direction.UP), (RuleId.Q_REVERT, Direction.DOWN),
                    (RuleId.CMD_REVERT, Direction.UP)):
        rb = Action(action_id="AS-ZZ-20261107-14", product=fakes.FAKE_CODE, rule_id=rule, entity=_ref_k(),
                    field=Field.STATUS, op=Op.SET, before="PAUSED" if d == Direction.UP else "ENABLED",
                    after="ENABLED" if d == Direction.UP else "PAUSED", direction=d, cell="M1|UNKNOWN",
                    parent_action_id="AS-ZZ-20261101-01")
        r = _gres(chk(rb, _gctx(fr, tmp, facts=_facts(entities=ents_u)), P), GuardId.G07_ALLOWLIST)
        h.check(f"G07 UNKNOWN: {rule.value} {d.value} (hoàn lệnh cũ của chính máy) → PASS",
                r is not None and r.outcome == GuardOutcome.PASS, r.detail if r else "")
    # G15: ô UNKNOWN không có KPI ô — lý do nói rõ camp chưa phân loại (trước 11/11 chỉ ghi "thiếu KPI ô")
    cpa_cut = Action(action_id="AS-ZZ-20261107-15", product=fakes.FAKE_CODE, rule_id=RuleId.R3_REPAIR, entity=_ref_a(),
                     field=Field.CPA_GOAL, op=Op.SET, before=1.0, after=0.85, direction=Direction.DOWN,
                     cell="M1|UNKNOWN", step_pct=-0.15, month_spend_delta=-5.0)
    r = _gres(chk(cpa_cut, _gctx(fr, tmp), P), GuardId.G15_ABS_CAP)
    h.check("G15 ô UNKNOWN: 'thiếu KPI ô' kèm lý do camp chưa phân loại",
            r is not None and r.outcome == GuardOutcome.BLOCK and "chưa phân loại" in r.detail, r.detail if r else "")


def _struct_line(rec: dict, ts: datetime) -> dict:
    return {"event": "STRUCT_CREATED", "ts": ts.isoformat(), "product": fakes.FAKE_CODE, **rec}


def _run_v3(h: Harness, GD, fr, tmp: Path) -> None:
    """SPEC v3: G32_STRUCT (opt-in thị trường, tên máy dựng, ý định / thế hệ, generation_allowed, camp mixed / A17 chỉ
    giảm, policy structure.enabled), G33_TEST (gọi testing_asa.fund_check), G14 cho NEEDS_APPROVAL tới 50%, G28 khớp
    dài nhất, G29 quỹ chung (test giữ chỗ trước)."""
    from autopilot_core import structops as SO
    P, X = Phase.PLAN, Phase.EXECUTE
    chk = GD.check
    G32, G33 = M.GuardIdV3.G32_STRUCT, M.GuardIdV3.G33_TEST

    def g32(a, gc, phase=P, live=None):
        return _gres(chk(a, gc, phase, live), G32)

    # ---- (1) opt-in thị trường
    r = g32(_new_campaign(), _gctx(fr, tmp, lines=[]))
    h.check("G32 tạo camp ở thị trường CHƯA opt-in structure.markets (AUTO) → BLOCK (ngoài khuôn, cần LEADER)",
            r.outcome == GuardOutcome.BLOCK and "opt-in" in r.detail, r.detail)
    r = g32(_new_campaign(cls=ActionClass.NEEDS_APPROVAL, tier=ApprovalTier.LEADER), _gctx(fr, tmp, lines=[]))
    h.check("G32 cùng lệnh nhưng đã là NEEDS_APPROVAL (LEADER) → G32 PASS (G22 xét duyệt)",
            r.outcome == GuardOutcome.PASS, r.detail)
    r = g32(_new_campaign(), _gctx_v3(fr, tmp, bundle=_bundle_v3(fr, markets={"M2": {"allow_create": False}})))
    h.check("G32 thị trường khai allow_create=false → BLOCK", r.outcome == GuardOutcome.BLOCK, r.detail)
    bpol = _bundle_v3(fr)
    bpol.policy = copy.deepcopy(bpol.policy)
    bpol.policy.setdefault("structure", {})["enabled"] = False
    r = g32(_new_campaign(), _gctx_v3(fr, tmp, bundle=bpol))
    h.check("G32 policy structure.enabled = false → không tạo (BLOCK)", r.outcome == GuardOutcome.BLOCK, r.detail)
    # ---- (2) tên máy dựng + ý định
    r = g32(_new_campaign(name="M2 Brand"), _gctx_v3(fr, tmp))
    h.check("G32 tên camp không theo mẫu tên máy → BLOCK", r.outcome == GuardOutcome.BLOCK and "mẫu tên" in r.detail,
            r.detail)
    ik = SO.intent_key({**_intent(), "generation": 1})
    r = g32(_new_campaign(name=SO.machine_name(["M2", fakes.FAKE_SIBLING, "BRAND"], ik[:8], prefix="")),
            _gctx_v3(fr, tmp))
    h.check("G32 tên mang mã sản phẩm khác → BLOCK", r.outcome == GuardOutcome.BLOCK and "mã sản phẩm" in r.detail,
            r.detail)
    bad = _new_campaign()
    bad.evidence = {"intent": _intent(ct="GENERIC"), "generation": 1}
    r = g32(bad, _gctx_v3(fr, tmp))
    h.check("G32 intent_key không khớp ý định chuẩn tắc → BLOCK", r.outcome == GuardOutcome.BLOCK, r.detail)
    nop = _new_campaign()
    nop.create_payload = {k: v for k, v in nop.create_payload.items() if k != "_intent_key"}
    r = g32(nop, _gctx_v3(fr, tmp))
    h.check("G32 payload thiếu _intent_key → BLOCK", r.outcome == GuardOutcome.BLOCK, r.detail)
    r = g32(_new_campaign(), _gctx_v3(fr, tmp, lines=None))
    h.check("G32 không có dòng sổ (đọc lỗi) → BLOCK", r.outcome == GuardOutcome.BLOCK, r.detail)
    nc = _new_campaign()
    ents = _entities()
    dup = EntityState(_ref_c("5099"), name=nc.create_payload["name"], status="PAUSED", daily_budget=10.0,
                      currency="USD", adam_id=fakes.FAKE_ADAM, countries=("M2",), market="M2", ctype=CampaignType.BRAND)
    ents[dup.ref.key()] = dup
    r = g32(nc, _gctx_v3(fr, tmp, facts=_facts(entities=ents)))
    h.check("G32 tên đã có trên Apple → không tạo lại (BLOCK, writer đăng ký)", r.outcome == GuardOutcome.BLOCK, r.detail)
    # ---- (3) thế hệ + generation_allowed (3 thế hệ, khoá 90 ngày sau khi thua)
    rec1 = dict(fakes.struct_created(campaign_id="5101", ctype="BRAND", market="M2"))
    rec1.update(intent_key=ik, generation=1)
    lines1 = [_struct_line(rec1, NOW - timedelta(days=40))]
    r = g32(_new_campaign(gen=1), _gctx_v3(fr, tmp, lines=lines1))
    h.check("G32 thế hệ 1 đã có trên sổ mà lệnh vẫn khai thế hệ 1 → BLOCK", r.outcome == GuardOutcome.BLOCK
            and "thế hệ" in r.detail, r.detail)
    # nodelete F1 (vòng chốt, đổi kỳ vọng): thế hệ 1 chưa thua mà vắng mặt trong dữ liệu thực thể → lớp chặn thứ hai
    # của G32 (độc lập lượt lập kế hoạch) từ chối thế hệ 2 — trước đây ca này PASS
    r = g32(_new_campaign(gen=2), _gctx_v3(fr, tmp, lines=lines1))
    h.check("G32 thế hệ 2 khi thế hệ 1 chưa thua và vắng mặt trong dữ liệu (đọc lỗi) → BLOCK (chống camp trùng)",
            r.outcome == GuardOutcome.BLOCK and "chưa dừng vì thua" in r.detail, r.detail)
    ents_g1 = _entities()
    g1 = EntityState(_ref_c("5101"), name="g1", status="PAUSED", daily_budget=10.0, currency="USD",
                     adam_id=fakes.FAKE_ADAM, countries=("M2",), market="M2", ctype=CampaignType.BRAND)
    ents_g1[g1.ref.key()] = g1
    r = g32(_new_campaign(gen=2), _gctx_v3(fr, tmp, lines=lines1, facts=_facts(entities=ents_g1)))
    h.check("G32 thế hệ 2 khi thế hệ 1 còn đó (PAUSED, không thua, không do người) → BLOCK",
            r.outcome == GuardOutcome.BLOCK and "chưa dừng vì thua" in r.detail, r.detail)
    ents_d = copy.deepcopy(ents_g1)
    ents_d[g1.ref.key()].deleted = True
    r = g32(_new_campaign(gen=2), _gctx_v3(fr, tmp, lines=lines1, facts=_facts(entities=ents_d)))
    h.check("G32 thế hệ 2 khi camp thế hệ 1 đã bị người xoá trên Apple → PASS", r.outcome == GuardOutcome.PASS, r.detail)
    lost = {"event": "EXECUTED", "ts": (NOW - timedelta(days=10)).isoformat(), "product": fakes.FAKE_CODE,
            "action": {"rule_id": "S6_PAUSE_LOSER", "intent_key": ik, "entity": {"kind": "CAMPAIGN",
                                                                                 "campaign_id": "5101"}}}
    r = g32(_new_campaign(gen=2), _gctx_v3(fr, tmp, lines=lines1 + [lost]))
    h.check("G32 thế hệ 1 bị S6 dừng vì thua 10 ngày trước → dựng lại trong 90 ngày BLOCK",
            r.outcome == GuardOutcome.BLOCK and "thua" in r.detail, r.detail)
    old_lost = dict(lost, ts=(NOW - timedelta(days=100)).isoformat())
    r = g32(_new_campaign(gen=2), _gctx_v3(fr, tmp, lines=lines1 + [old_lost]))
    h.check("G32 thua đã quá 90 ngày → được dựng lại thế hệ 2", r.outcome == GuardOutcome.PASS, r.detail)
    three = []
    for g in (1, 2, 3):
        rc = dict(rec1, intent_key=SO.intent_key({**_intent(), "generation": g}), generation=g,
                  campaign_id=f"51{g:02d}")
        three.append(_struct_line(rc, NOW - timedelta(days=200 - g)))
    r = g32(_new_campaign(gen=4), _gctx_v3(fr, tmp, lines=three))
    h.check("G32 đã đủ 3 thế hệ → không tạo thế hệ 4", r.outcome == GuardOutcome.BLOCK, r.detail)
    # ---- (4) camp mixed / A17: chỉ được giảm khi máy tự quyết
    ents = _entities()
    ents[_ref_c().key()].mixed = True
    gm = _gctx(fr, tmp, facts=_facts(entities=ents))
    r = g32(_bid_up(), gm)
    h.check("G32 tăng bid trong camp khai mixed (AUTO) → BLOCK", r.outcome == GuardOutcome.BLOCK and "mixed" in r.detail,
            r.detail)
    r = g32(_bid_up(cls=ActionClass.NEEDS_APPROVAL, tier=ApprovalTier.LEADER), gm)
    h.check("G32 tăng bid camp mixed đã là NEEDS_APPROVAL → PASS", r.outcome == GuardOutcome.PASS, r.detail)
    r = g32(_pause_brake(), gm)
    h.check("G32 phanh trong camp mixed → PASS", r.outcome == GuardOutcome.PASS, r.detail)
    d17 = M.Diag(code="A17", entity_key=_ref_c().key(), cell=CELL, priority="P2", detail={"campaign_id": CID})
    r = g32(_bid_up(), _gctx(fr, tmp, diags=[d17]))
    h.check("G32 tăng bid trong camp A17 (tên lệch keyword) → BLOCK", r.outcome == GuardOutcome.BLOCK
            and "A17" in r.detail, r.detail)
    # ---- (5) S11 negative chéo theo cờ allow_cross_negative
    neg11 = _negative("learn words", rule_id=RuleId.S11_CROSS_NEG)
    r = g32(neg11, _gctx_v3(fr, tmp, bundle=_bundle_v3(fr, markets={"M1": {"allow_create": True}})))
    h.check("G32 S11 ở thị trường chưa bật allow_cross_negative → BLOCK", r.outcome == GuardOutcome.BLOCK, r.detail)
    r = g32(neg11, _gctx_v3(fr, tmp))
    h.check("G32 S11 ở thị trường opt-in → PASS", r.outcome == GuardOutcome.PASS, r.detail)
    # ---- G33 test: gọi testing_asa.fund_check
    t_open = _new_campaign(rule_id=RuleId.T_OPEN, test_id="AS-ZZ-20261107-9001", purpose="test")
    r = _gres(chk(t_open, _gctx_v3(fr, tmp), P), G33)
    h.check("G33 lệnh test → testing_asa.fund_check (khung: BLOCK, chưa có vòng đời test)",
            r is not None and r.outcome == GuardOutcome.BLOCK, r.detail if r else "")
    r = _gres(chk(_bid_up(), _gctx(fr, tmp), P), G33)
    h.check("G33 lệnh không thuộc test → PASS", r is not None and r.outcome == GuardOutcome.PASS)
    # ---- G14: NEEDS_APPROVAL tới trần cứng 50% (ngân sách ngày)
    def bud(after, **kw):
        return Action(action_id="AS-ZZ-20261107-01", product=fakes.FAKE_CODE, rule_id=RuleId.R5_SCALE, entity=_ref_c(),
                      field=Field.DAILY_BUDGET, op=Op.SET, before=50.0, after=after, direction=Direction.UP, cell=CELL,
                      step_pct=round(after / 50.0 - 1, 6), month_spend_delta=10.0, **kw)
    r = _gres(chk(bud(70.0), _gctx(fr, tmp), P), GuardId.G14_STEP_CAP)
    h.check("G14 ngân sách +40% AUTO → BLOCK (AUTO ≤ bước mạnh 20%)", r.outcome == GuardOutcome.BLOCK, r.detail)
    r = _gres(chk(bud(60.0), _gctx(fr, tmp), P), GuardId.G14_STEP_CAP)
    h.check("G14 ngân sách +20% AUTO → PASS", r.outcome == GuardOutcome.PASS, r.detail)
    r = _gres(chk(bud(70.0, cls=ActionClass.NEEDS_APPROVAL, tier=ApprovalTier.LEADER), _gctx(fr, tmp), P),
              GuardId.G14_STEP_CAP)
    h.check("G14 ngân sách +40% NEEDS_APPROVAL → PASS (≤ 50%)", r.outcome == GuardOutcome.PASS, r.detail)
    r = _gres(chk(bud(80.0, cls=ActionClass.NEEDS_APPROVAL, tier=ApprovalTier.LEADER), _gctx(fr, tmp), P),
              GuardId.G14_STEP_CAP)
    h.check("G14 ngân sách +60% NEEDS_APPROVAL → BLOCK (trần cứng writer 50%)", r.outcome == GuardOutcome.BLOCK,
            r.detail)
    # ---- G28 khớp dài nhất: đoạn khớp anh em KHÔNG dài hơn đoạn khớp brand chủ → không là anh em
    r = _gres(chk(_harvest("zzapp yyapp"), _gctx(fr, tmp), P), GuardId.G28_BRAND)
    h.check("G28 'zzapp yyapp' (anh em không dài hơn brand chủ) → không chặn tạo keyword",
            r.outcome == GuardOutcome.PASS, r.detail)
    r = _gres(chk(_negative("zzapp yyapp"), _gctx(fr, tmp), P), GuardId.G28_BRAND)
    h.check("G28 negative 'zzapp yyapp' vẫn bị chặn (khớp thô, phía an toàn)", r.outcome == GuardOutcome.BLOCK, r.detail)
    # ---- G29 quỹ chung: không test nào mở → như v2; có test mở mà chưa tính được cam kết → BLOCK (đọc lỗi)
    r = _gres(chk(_harvest(), _gctx(fr, tmp, lines=[]), P), GuardId.G29_EXPERIMENT_BUDGET)
    h.check("G29 sổ không có test mở → quỹ thám hiểm như cũ (PASS)", r.outcome == GuardOutcome.PASS, r.detail)
    from asa_autopilot import testing_asa as TA
    saved_open, saved_res = TA.open_tests, getattr(TA, "reserved_month", None)
    try:
        TA.open_tests = lambda lines, now=None: {"AS-ZZ-20261101-9001": "RUNNING"}
        if hasattr(TA, "reserved_month"):
            delattr(TA, "reserved_month")
        r = _gres(chk(_harvest(), _gctx(fr, tmp, lines=[]), P), GuardId.G29_EXPERIMENT_BUDGET)
        h.check("G29 có test đang mở mà chưa tính được cam kết → BLOCK (đọc lỗi = từ chối)",
                r.outcome == GuardOutcome.BLOCK, r.detail)
        TA.reserved_month = lambda lines, now=None, bundle=None: 560.0    # 20% × 3.000 − 560 = 40 < quỹ 300
        r = _gres(chk(_harvest(experiment_cost_cap=50.0), _gctx(fr, tmp, lines=[]), P), GuardId.G29_EXPERIMENT_BUDGET)
        h.check("G29 test giữ chỗ 560 → quỹ thám hiểm còn 40 (đã dùng 100) → BLOCK", r.outcome == GuardOutcome.BLOCK
                and "quỹ chung" in r.detail, r.detail)
        TA.reserved_month = lambda lines, now=None, bundle=None: 100.0    # 600 − 100 = 500 ≥ 300 → quỹ 300 giữ
        r = _gres(chk(_harvest(experiment_cost_cap=50.0), _gctx(fr, tmp, lines=[]), P), GuardId.G29_EXPERIMENT_BUDGET)
        h.check("G29 test giữ chỗ 100 → quỹ thám hiểm vẫn 300 → PASS", r.outcome == GuardOutcome.PASS, r.detail)
    finally:
        TA.open_tests = saved_open
        if saved_res is not None:
            TA.reserved_month = saved_res
        elif hasattr(TA, "reserved_month"):
            delattr(TA, "reserved_month")


_WRITER_SINGLETON: list = []


def _writer_back():
    if not _WRITER_SINGLETON:
        m = types.ModuleType("asa_update")
        for k, v in HARD.items():
            setattr(m, k, v)
        _WRITER_SINGLETON.append(m)
    return _WRITER_SINGLETON[0]


if __name__ == "__main__":
    import tempfile
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    p, t, f = run(Path(tempfile.mkdtemp(prefix="asa_guards_")))
    print(f"{p}/{t}")
    sys.exit(0 if p == t else 1)
