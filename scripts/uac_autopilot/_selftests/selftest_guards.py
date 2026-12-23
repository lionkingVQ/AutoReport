"""Selftest nhóm `guards` — chủ: guards (guards.py).

Hợp đồng: contract.md §6. Phải phủ: bảng chân trị — mỗi guard G01–G26 một fixture rớt ĐÚNG guard đó (kill file
hỏng, app_id lạ, lệch tiền tệ, ngân sách dùng chung, learning, máy không giữ khoá sản phẩm, worktree đường ghi bẩn,
chưa kích hoạt, trần luỹ kế, dao động…); nhiều máy (14/11/2026): G03 theo khoá sản phẩm, G04 mã khoá, G05 không ràng
buộc commit + bẩn chỉ cho lệnh giảm, G16/G24 chia trần theo số máy; đọc lỗi (trường None) = BLOCK; round_safe không bao giờ vượt trần sau làm tròn; hoàn tăng chi không lọt
khung đóng băng; G19 trả DEFER (không BLOCK) cho lệnh tăng ngoài khung giờ.
Quy ước: `run(tmp) -> types.SelftestResult`; dựng GuardContext bằng tay hoặc qua fakes; bọc `fakes.no_network()`;
< 60 giây. Guard là hàm thuần → không cần gốc giả; mọi giá trị giả lấy từ fakes (ZZ, 111…, com.example.*, XYZ).

Chạy riêng:  python scripts/uac_autopilot/_selftests/selftest_guards.py
"""
from __future__ import annotations

import copy
import dataclasses
import random
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Callable, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import fakes as F  # noqa: E402
from uac_autopilot import guards as GU  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

G = T.GuardId
TZ = timezone(timedelta(hours=7))               # khớp F.FAKE_TZ (Etc/GMT-7)
NOW = datetime(2026, 11, 4, 11, 0, tzinfo=TZ)  # thứ Tư, trong khung giờ tăng
AS_OF = NOW.date()
CID = "502"
AID = f"GA-{F.FAKE_CODE}-20261104-01"
HASHES = {k: T.sha256_hex(k) for k in ("control_sha", "policy_sha", "engine_sha", "approvers_sha")}
COMMIT = "ab" * 20


# ============================================================================ dựng fixture
def _control(mode: str = "AUTO") -> T.ControlFile:
    raw = F.sample_control(mode=mode)
    cells = {}
    for c in raw["cells"]:
        cells[c["cell"]] = T.Cell(cell=c["cell"], market=c["market"], platform=T.Platform(c["platform"]),
                                  objective=c["objective"], cpi_definition=c["cpi_definition"],
                                  multi_country=c["multi_country"], countries=list(c["countries"]),
                                  plan=[T.PlanMonth(**pm) for pm in c["plan"]], tcpa_floor=c["tcpa_floor"],
                                  pre_autopilot_cpi=c["pre_autopilot_cpi"], owner_handle=c["owner_handle"])
    camps = {}
    for c in raw["campaigns"]:
        camps[c["campaign_id"]] = T.ManagedCampaign(
            campaign_id=c["campaign_id"], customer_id=c["customer_id"], app_id=c["app_id"], cell=c["cell"],
            allowed_levers=[T.Field(x) for x in c["allowed_levers"]], mode=T.Mode(c["mode"]),
            owner_handle=c["owner_handle"], name_hint=c["name_hint"], replaces=list(c["replaces"]),
            pre_autopilot=dict(c["pre_autopilot"]))
    return T.ControlFile(product=raw["product"], mode=T.Mode(raw["mode"]), currency=raw["currency"],
                         time_zone=raw["time_zone"], accounts=[a["customer_id"] for a in raw["accounts"]],
                         cells=cells, campaigns=camps, approver_tiers=raw["approver_tiers"],
                         recipients=raw["recipients"], no_campaign_quality_policy=raw["no_campaign_quality_policy"],
                         blackouts=[], activation=T.ActivationBlock(**{k: HASHES[k] for k in HASHES}),
                         sha=HASHES["control_sha"])


def _cm(cid: str, cell: str, ipd: float, cpi: float, tcpa: float, budget: float) -> T.CampaignMetrics:
    spend = ipd * cpi
    ci = T.CI(cpi, cpi * 0.9, cpi * 1.1)
    return T.CampaignMetrics(
        campaign_id=cid, cell=cell, as_of=AS_OF, window_end=AS_OF - timedelta(days=2), spend7=spend * 7,
        spend14=spend * 14, installs7=ipd * 7, installs14=ipd * 14, conv7=ipd * 7, cpi7=ci, cpi14=ci, cpi28=cpi,
        phi=1.0, installs_per_day=ipd, tcpa=tcpa, budget=budget, spend_avg7=spend, u7=spend / budget,
        binding_b=cpi / tcpa, binding=T.BindingState.BINDING, budget_state=T.BudgetState.NOT_LIMITED,
        learning=False, learning_days=0, expected_spend=spend, mcpi=None, cpr3=None, eps_hat=2.0,
        eps_source="prior", mde_rel=None,
        extra={"labels": [], "status": "ENABLED", "primary_status": "ELIGIBLE", "bidding_system_status": "ENABLED"})


def _verdict(cid: Optional[str], state: T.QualityState, cause=T.QualityCause.NONE,
             level=T.QualityLevel.CAMPAIGN) -> T.QualityVerdict:
    return T.QualityVerdict(campaign_id=cid, cell=F.CELL_M1, level=level, state=state, cause=cause)


def _proposal(field_: T.Field = T.Field.DAILY_BUDGET, before: Any = 250.0, after: Any = 300.0,
              rule: T.RuleId = T.RuleId.R4_SCALE_BUDGET, cid: str = CID, cell: str = F.CELL_M1) -> T.Proposal:
    d = T.direction_of(field_, before, after)
    return T.Proposal(product=F.FAKE_CODE, customer_id=F.FAKE_ACCOUNT, campaign_id=cid, app_id=F.FAKE_APP, cell=cell,
                      rule_id=rule, field=field_, before=before, after=after, step_pct=T.step_pct(field_, before, after),
                      direction=d, currency=F.FAKE_CURRENCY, evidence={}, expectation=None, rollback_condition=None,
                      review_date=None, is_increase=d is T.Direction.UP)


def _set_after(fx: SimpleNamespace, after: Any) -> None:
    p = fx.p
    d = T.direction_of(p.field, p.before, after)
    fx.p = dataclasses.replace(p, after=after, step_pct=T.step_pct(p.field, p.before, after), direction=d,
                               is_increase=d is T.Direction.UP)


def _live(cid: str = CID, *, budget: float = 250.0, tcpa: float = 9.0, status: str = "ENABLED") -> dict[str, Any]:
    return {"id": cid, "name": f"{F.FAKE_CODE}_M1_and_{cid}", "status": status, "bidding": "TARGET_CPA",
            "portfolio": "", "app_id": F.FAKE_APP, "goal": F.INSTALL_GOAL, "currency": F.FAKE_CURRENCY,
            "tcpa_micros": int(round(tcpa * F.MICROS)),
            "budget_resource": f"customers/{F.FAKE_ACCOUNT}/campaignBudgets/{cid}9",
            "budget_micros": int(round(budget * F.MICROS)), "budget_explicitly_shared": False,
            "budget_reference_count": 1, "labels": []}


def _base() -> SimpleNamespace:
    policy = T.PolicyBundle(product=F.FAKE_CODE, global_=copy.deepcopy(F.SAMPLE_POLICY["global"]),
                            params=copy.deepcopy(F.SAMPLE_POLICY["_default"]), sha=HASHES["policy_sha"])
    metrics = {"501": _cm("501", F.CELL_M1, 120, 9.0, 9.5, 1500.0), "502": _cm("502", F.CELL_M1, 40, 6.0, 9.0, 250.0),
               "503": _cm("503", F.CELL_M2, 20, 14.0, 12.0, 400.0)}
    cells = {F.CELL_M1: T.CellMetrics(
        cell=F.CELL_M1, month="2026-11", kpi_cpi=10.0, monthly_budget=60000.0, spend_mtd=4710.0, installs_mtd=600.0,
        cpi_mtd=7.85, days_elapsed=3, days_in_month=30, envelope_day=2050.0, expected_spend_day=1560.0,
        unmanaged_load=240.0, b_ratio=0.76, pace=1.0, cpi7_lo80=7.0, cpi14_hi80=8.5, projected_month_spend=None),
        F.CELL_M2: T.CellMetrics(
        cell=F.CELL_M2, month="2026-11", kpi_cpi=10.0, monthly_budget=15000.0, spend_mtd=840.0, installs_mtd=60.0,
        cpi_mtd=14.0, days_elapsed=3, days_in_month=30, envelope_day=550.0, expected_spend_day=280.0,
        unmanaged_load=0.0, b_ratio=0.5, pace=0.6, cpi7_lo80=12.0, cpi14_hi80=15.0, projected_month_spend=None)}
    return SimpleNamespace(
        policy=policy, control=_control("AUTO"),
        ctx=T.ProductCtx(code=F.FAKE_CODE, name="Synthetic ZZ", accounts=[F.FAKE_ACCOUNT],
                         app_ids={F.FAKE_APP: T.Platform.ANDROID, F.FAKE_APP_IOS: T.Platform.IOS},
                         direct_accounts=set(), autopilot_enabled=True),
        now=NOW, host=F.SAMPLE_POLICY["global"]["runner_host"], user=F.SAMPLE_POLICY["global"]["runner_user"],
        is_runner=True, dry_run=False,
        activation=T.Activation(status=T.ActivationStatus.ACTIVE, computed=dict(HASHES), declared=dict(HASHES),
                                ledger=dict(HASHES, commit=COMMIT)),
        ledger=T.LedgerState(product=F.FAKE_CODE, activation=dict(HASHES, commit=COMMIT),
                             last_approver_activity="2026-11-02T03:00:00+00:00"),
        integrity=T.IntegrityResult(product=F.FAKE_CODE, as_of=AS_OF, passed=True, checks=[],
                                    allowed_directions=[T.Direction.UP, T.Direction.DOWN]),
        metrics=metrics, cells=cells,
        quality={c: _verdict(c, T.QualityState.GREEN) for c in ("501", "502", "503")},
        freeze=[], acct={F.FAKE_ACCOUNT: 0}, api_left=400, mode=T.Mode.AUTO, live=_live(), events=[],
        validated_delta_s=60, clean=True, commit=COMMIT, lock=True, plan=None,
        p=_proposal(), cls=T.ActionClass.AUTO, state=T.ActionState.INTENT, ledger_state=T.ActionState.INTENT,
        approvals=[], created_at=datetime(2026, 11, 4, 9, 0, tzinfo=TZ),
        veto_deadline=datetime(2026, 11, 4, 10, 30, tzinfo=TZ), validate_override=None)


def _finish(fx: SimpleNamespace, phase: T.Phase = T.Phase.EXECUTE) -> tuple[T.Action, T.GuardContext]:
    created = fx.created_at
    act = T.Action(action_id=AID, proposal=fx.p, classification=T.Classification(fx.cls), state=fx.state,
                   run_id="ZZ-20261104T100000-MAIN", created_at=created.isoformat(),
                   expires_at=(created + timedelta(hours=24)).isoformat(),
                   veto_deadline=fx.veto_deadline.isoformat() if fx.veto_deadline else None,
                   approvals=list(fx.approvals))
    led = fx.ledger
    if fx.ledger_state is not None:
        led.actions[AID] = dataclasses.replace(act, state=fx.ledger_state)
    run = T.RunContext(run_id="ZZ-20261104T110000-MAIN", product=F.FAKE_CODE, slot=T.RunSlot.MAIN, now=fx.now,
                       as_of=fx.now.date(), is_runner=fx.is_runner, dry_run=fx.dry_run, host=fx.host, user=fx.user)
    vr = fx.validate_override or T.ExecResult(
        action_id=AID, state=T.ActionState.APPROVED, writer_outcome="DRY_RUN_OK", exit_code=0,
        writer_record={"validate": "OK", "action_id": AID, "campaign_id": fx.p.campaign_id,
                       "field": T.Field(fx.p.field).value if fx.p.field else None, "after": fx.p.after})
    execute = phase is T.Phase.EXECUTE
    g = T.GuardContext(
        run=run, ctx=fx.ctx, control=fx.control, policy=fx.policy, activation=fx.activation, ledger=led,
        integrity=fx.integrity, metrics=fx.metrics, cells=fx.cells, quality=fx.quality, freeze_windows=fx.freeze,
        account_changes_today=fx.acct, api_ops_left=fx.api_left, effective_mode=fx.mode,
        live=fx.live if execute else None, live_change_events=fx.events if execute else None,
        validate_result=vr if execute else None,
        validated_at=(fx.now - timedelta(seconds=fx.validated_delta_s)) if execute else None,
        worktree_clean=fx.clean, worktree_commit=fx.commit, lock_held=fx.lock,
        todays_plan=fx.plan if fx.plan is not None else [dataclasses.replace(fx.p)])
    return act, g


def build(mut: Optional[Callable[[SimpleNamespace], None]] = None,
          phase: T.Phase = T.Phase.EXECUTE) -> tuple[T.Action, T.GuardContext]:
    fx = _base()
    if mut is not None:
        mut(fx)
    return _finish(fx, phase)


def _non_pass(results: list[T.GuardResult]) -> dict[str, T.GuardOutcome]:
    return {r.guard_id.value: r.outcome for r in results if r.outcome is not T.GuardOutcome.PASS}


def _chg(days_ago: float, field_: T.Field, before: Any, after: Any, *, actor: str = "bot", rule: Optional[str] = None,
         rollback: bool = False, cid: str = CID, aid: Optional[str] = "GA-ZZ-20261020-01") -> T.ChangeRecord:
    return T.ChangeRecord(ts=(NOW - timedelta(days=days_ago)).astimezone(timezone.utc).isoformat(), campaign_id=cid,
                          field=field_, before=before, after=after, actor_kind=actor, rule_id=rule,
                          action_id=aid if actor == "bot" else None, is_rollback=rollback)


# ============================================================================ bảng chân trị
def _set(path: str, value: Any) -> Callable[[SimpleNamespace], None]:
    def f(fx: SimpleNamespace) -> None:
        obj = fx
        parts = path.split(".")
        for part in parts[:-1]:
            obj = obj[part] if isinstance(obj, dict) else getattr(obj, part)
        last = parts[-1]
        if isinstance(obj, dict):
            obj[last] = value
        else:
            setattr(obj, last, value)
    return f


def _m(*fs: Callable[[SimpleNamespace], None]) -> Callable[[SimpleNamespace], None]:
    def f(fx: SimpleNamespace) -> None:
        for x in fs:
            x(fx)
    return f


TRUTH: dict[str, tuple[str, Callable[[SimpleNamespace], None], T.GuardOutcome]] = {
    "G01": ("công tắc dừng toàn cục bật", _set("policy.global_.kill_switch", True), T.GuardOutcome.BLOCK),
    "G02": ("chế độ hiệu lực SHADOW", _set("mode", T.Mode.SHADOW), T.GuardOutcome.BLOCK),
    "G03": ("máy không giữ khoá sản phẩm", _set("is_runner", False), T.GuardOutcome.BLOCK),
    "G04": ("chưa kích hoạt / mã băm lệch", _set("activation.status", T.ActivationStatus.HASH_MISMATCH),
            T.GuardOutcome.BLOCK),
    "G05": ("worktree đường ghi bẩn (lệnh tăng)", _set("clean", False), T.GuardOutcome.BLOCK),
    "G06": ("tài khoản không thuộc sản phẩm", _set("ctx.accounts", ["9990000001"]), T.GuardOutcome.BLOCK),
    "G07": ("app_id live lạ", _set("live.app_id", F.FAKE_OTHER_APP), T.GuardOutcome.BLOCK),
    "G08": ("lệch tiền tệ", _set("live.currency", "ABC"), T.GuardOutcome.BLOCK),
    "G09": ("ngân sách dùng chung", _m(_set("live.budget_explicitly_shared", True),
                                       _set("live.budget_reference_count", 2)), T.GuardOutcome.BLOCK),
    "G10": ("trượt cổng toàn vẹn", _m(_set("integrity.passed", False),
                                      _set("integrity.allowed_directions", [T.Direction.DOWN])), T.GuardOutcome.BLOCK),
    "G11": ("đang learning", lambda fx: setattr(fx.metrics["502"], "learning", True), T.GuardOutcome.BLOCK),
    "G12": ("HUMAN_OWNED", lambda fx: fx.ledger.human_owned.update({"502|daily_budget": "2026-11-01T00:00:00+00:00"}),
            T.GuardOutcome.BLOCK),
    # đổi theo SPEC v3 §B.3.6: bước thang (R4_* sau R4_*) đi nhịp 3 / 7 ngày của policy, không cooldown 7 ngày → lần
    # đổi trước là luật ngân sách khác (R8_REALLOC_ADD) thì cooldown vẫn chặn
    "G13": ("cooldown ngân sách", lambda fx: fx.ledger.changes.append(
        _chg(3, T.Field.DAILY_BUDGET, 227.0, 250.0, rule="R8_REALLOC_ADD")), T.GuardOutcome.BLOCK),
    "G14": ("vượt trần AUTO", lambda fx: _set_after(fx, 315.0), T.GuardOutcome.BLOCK),
    "G15": ("Σ ngân sách ngày vượt trần", lambda fx: setattr(fx.metrics["501"], "budget", 2000.0),
            T.GuardOutcome.BLOCK),
    "G16": ("tài khoản hết lượt đổi hôm nay", _set("acct", {F.FAKE_ACCOUNT: 10}), T.GuardOutcome.BLOCK),
    "G17": ("chất lượng VÀNG", lambda fx: fx.quality.update({"502": _verdict("502", T.QualityState.AMBER)}),
            T.GuardOutcome.BLOCK),
    "G18": ("live lệch giá trị trước", _set("live.budget_micros", 260 * F.MICROS), T.GuardOutcome.BLOCK),
    "G19": ("ngoài khung giờ tăng", _set("now", datetime(2026, 11, 4, 18, 0, tzinfo=TZ)), T.GuardOutcome.DEFER),
    "G20": ("độ lớn phi lý (lỗi đơn vị)", lambda fx: setattr(fx.metrics["502"], "spend_avg7", 50.0),
            T.GuardOutcome.BLOCK),
    "G21": ("dead-man", _set("ledger.last_approver_activity", "2026-10-20T00:00:00+00:00"), T.GuardOutcome.BLOCK),
    "G22": ("kế hoạch hôm nay không còn sinh", _set("plan", []), T.GuardOutcome.BLOCK),
    "G23": ("validate quá 5 phút", _set("validated_delta_s", 600), T.GuardOutcome.BLOCK),
    "G24": ("hết quota (phần an toàn đã giữ)", _set("api_left", 50), T.GuardOutcome.BLOCK),
    "G25": ("đổi ngược chiều trong 28 ngày ở lớp AUTO", lambda fx: fx.ledger.changes.append(
        _chg(10, T.Field.DAILY_BUDGET, 280.0, 250.0, rule="R5_BUDGET_TRIM")), T.GuardOutcome.BLOCK),
    "G26": ("chưa làm tròn đúng bước", lambda fx: _set_after(fx, 299.5), T.GuardOutcome.BLOCK),
}


def _truth_table(h: Harness) -> None:
    act, g = build()
    res = GU.evaluate(act, g, T.Phase.EXECUTE)
    # lệnh tiền/trạng thái: đủ 26 guard G01–G26 (G27 chỉ chạy cho lệnh thay chữ — selftest_text_swap; G28 / G29 chỉ
    # cho lệnh đổi khung / test — selftest_struct_exec; enum thêm G28 / G29 theo SPEC v3, bàn giao U3 → Z)
    h.check("all-pass EXECUTE: đủ 26 guard", len(res) == 26
            and {r.guard_id for r in res} == set(G) - {G.G27, G.G28, G.G29})
    h.check("all-pass EXECUTE: không guard nào chặn", not _non_pass(res),
            "; ".join(f"{r.guard_id.value}: {r.reason}" for r in res if not r.passed))
    h.check("all-pass EXECUTE: phase ghi đúng", all(r.phase is T.Phase.EXECUTE for r in res))
    act, g = build(phase=T.Phase.PLAN)
    res = GU.evaluate(act, g, T.Phase.PLAN)
    h.check("all-pass PLAN: 18 guard, không chặn", len(res) == len(GU.PLAN_GUARDS) and not _non_pass(res),
            "; ".join(f"{r.guard_id.value}: {r.reason}" for r in res if not r.passed))
    h.check("truth table phủ đủ G01–G26", set(TRUTH) == {x.value for x in G} - {"G27", "G28", "G29"})
    for gid, (name, mut, expect) in TRUTH.items():
        act, g = build(mut)
        res = GU.evaluate(act, g, T.Phase.EXECUTE)
        np_ = _non_pass(res)
        h.check(f"{gid} rớt đúng chỗ — {name}", np_ == {gid: expect},
                "; ".join(f"{r.guard_id.value}={r.outcome.value}: {r.reason}" for r in res if not r.passed))
        hit = next(r for r in res if r.guard_id.value == gid)
        h.check(f"{gid} có lý do tiếng Việt", bool(hit.reason) and hit.phase is T.Phase.EXECUTE)


# ============================================================================ đọc lỗi = từ chối
def _read_errors(h: Harness) -> None:
    cases = [
        ("integrity None → G10", _set("integrity", None), "G10"),
        ("thiếu metrics camp → G11", lambda fx: fx.metrics.pop("502"), "G11"),
        ("live None ở EXECUTE → G18", _set("live", None), "G18"),
        ("change_event live None → G12", _set("events", None), "G12"),
        ("quota None → G24", _set("api_left", None), "G24"),
        ("bộ đếm tài khoản thiếu → G16", _set("acct", {}), "G16"),
        ("worktree chưa đọc được → G05", _set("clean", None), "G05"),
        ("quality None → G17", _set("quality", None), "G17"),
        ("kill_switch không phải bool (file hỏng) → G01", _set("policy.global_.kill_switch", "có lẽ"), "G01"),
        ("thiếu khoá global.kill_switch → G01", lambda fx: fx.policy.global_.pop("kill_switch"), "G01"),
        ("không đọc được nhãn camp (ảnh chụp lẫn live) → G01",
         lambda fx: (fx.metrics["502"].extra.pop("labels"), fx.live.pop("labels")), "G01"),
        # hồi quy ML-05: pha thực thi phải có nhãn LIVE (ảnh chụp có thể cũ hơn lúc người gắn claude-hold)
        ("pha thực thi thiếu nhãn LIVE → G01", lambda fx: fx.live.pop("labels"), "G01"),
        ("claude-hold gắn LIVE sau lượt kéo (ảnh chụp rỗng) → G01",
         lambda fx: fx.live.__setitem__("labels", ["claude-hold"]), "G01"),
        ("thiếu kế hoạch tháng của ô → G04", lambda fx: setattr(fx.control.cells[F.CELL_M1], "plan", []), "G04"),
        ("now không có múi giờ → G19", _set("now", datetime(2026, 11, 4, 11, 0)), "G19"),
    ]
    for name, mut, gid in cases:
        act, g = build(mut)
        res = {r.guard_id.value: r for r in GU.evaluate(act, g, T.Phase.EXECUTE)}
        h.check(f"đọc lỗi: {name}", res[gid].outcome is T.GuardOutcome.BLOCK, res[gid].reason)
    # guard ném lỗi bất ngờ → BLOCK của chính guard đó, evaluate không sập
    act, g = build(lambda fx: setattr(fx.metrics["502"], "spend_avg7", "abc"))
    res = {r.guard_id.value: r for r in GU.evaluate(act, g, T.Phase.EXECUTE)}
    h.check("số rác trong metrics → G20 BLOCK, không sập", res["G20"].outcome is T.GuardOutcome.BLOCK, res["G20"].reason)
    # MANUAL không ghi
    act, g = build(_set("cls", T.ActionClass.MANUAL))
    res = {r.guard_id.value: r for r in GU.evaluate(act, g, T.Phase.EXECUTE)}
    h.check("lớp MANUAL → G02 BLOCK", res["G02"].outcome is T.GuardOutcome.BLOCK)


# ============================================================================ evaluate / run_all
def _evaluate_semantics(h: Harness) -> None:
    act, g = build(_m(_set("policy.global_.kill_switch", True), _set("api_left", 50)))
    res, first = GU.run_all(act, g, T.Phase.EXECUTE)
    np_ = _non_pass(res)
    h.check("evaluate không dừng sớm (báo cả G01 lẫn G24)", set(np_) == {"G01", "G24"}, str(np_))
    h.check("run_all trả guard trượt đầu tiên theo thứ tự", first is not None and first.guard_id is G.G01)
    act, g = build()
    res, first = GU.run_all(act, g, T.Phase.EXECUTE)
    h.check("run_all all-pass → first None", first is None)
    r = GU.g18_cas(act, g)
    h.check("gọi lẻ một guard: phase suy từ live", r.phase is T.Phase.EXECUTE and r.passed)


# ============================================================================ từng guard (ca biên)
def _kill_sources(h: Harness) -> None:
    for name, mut in [
        ("KILL trong sổ", lambda fx: setattr(fx.ledger, "kill", T.KillState(active=True, scope=F.FAKE_CODE,
                                                                             source="ledger", reason="test"))),
        ("DUNG email", lambda fx: setattr(fx.ledger, "kill", T.KillState(active=True, scope="ALL", source="email"))),
        ("run.py kill", lambda fx: setattr(fx.ledger, "kill", T.KillState(active=True, scope=F.FAKE_CODE,
                                                                           source="cli"))),
        ("nhãn claude-hold", lambda fx: fx.metrics["502"].extra.update({"labels": "foo|Claude-Hold"})),
        ("control mode OFF", lambda fx: setattr(fx.control, "mode", T.Mode.OFF)),
        ("chuỗi sổ hỏng", lambda fx: setattr(fx.ledger, "chain_ok", False)),
    ]:
        act, g = build(mut)
        h.check(f"G01 chặn: {name}", not GU.g01_kill(act, g).passed)
    # phanh cũng bị kill chặn
    act, g = build(_m(lambda fx: setattr(fx, "p", _proposal(before=250.0, after=125.0, rule=T.RuleId.R1_BRAKE)),
                      _set("policy.global_.kill_switch", True)))
    h.check("G01 không miễn phanh", not GU.g01_kill(act, g).passed)


def _mode_cases(h: Harness) -> None:
    act, g = build(_set("mode", T.Mode.APPROVE))
    h.check("G02 APPROVE: AUTO tăng chưa DUYET → BLOCK", not GU.g02_mode(act, g).passed)
    brake = _proposal(before=250.0, after=125.0, rule=T.RuleId.R1_BRAKE)
    act, g = build(_m(_set("mode", T.Mode.APPROVE), _set("p", brake)))
    h.check("G02 APPROVE: phanh AUTO vẫn chạy", GU.g02_mode(act, g).passed)
    rec = T.ApprovalRecord(verb=T.ApprovalVerb.DUYET, by_handle="ZzLead1", at=NOW.isoformat(), header_sha256="0" * 64)
    act, g = build(_m(_set("mode", T.Mode.APPROVE), _set("approvals", [rec])))
    h.check("G02 APPROVE: AUTO đã DUYET → PASS", GU.g02_mode(act, g).passed)
    act, g = build(lambda fx: setattr(fx.control.campaigns["502"], "mode", T.Mode.SHADOW))
    h.check("G02 lấy chế độ thấp nhất (camp SHADOW)", not GU.g02_mode(act, g).passed)


class _Hold:
    def __init__(self, ok: bool, lease_until: Optional[str] = None, reason: str = "") -> None:
        self.ok, self.reason, self.offline = ok, reason, False
        self.claim = {"lease_until": lease_until} if lease_until else None


def _runner_cases(h: Harness) -> None:
    for name, mut in [("không giữ khoá sản phẩm", _set("is_runner", False)),
                      ("không giữ khoá lượt chạy", _set("lock", False)), ("dry_run", _set("dry_run", True))]:
        act, g = build(mut)
        h.check(f"G03 chặn: {name}", not GU.g03_runner(act, g).passed)
    act, g = build(_m(_set("host", "MAY-BAT-KY"), _set("user", "ai-cung-duoc")))
    h.check("G03 không còn so host/user (mọi máy giữ khoá đều chạy được)", GU.g03_runner(act, g).passed)
    act, g = build(lambda fx: (fx.policy.global_.pop("runner_host", None), fx.policy.global_.pop("runner_user", None)))
    h.check("G03 không cần global.runner_host / runner_user", GU.g03_runner(act, g).passed)
    act, g = build()
    g.wall_clock = lambda: NOW          # giờ thật lúc ghi (SAFETY-6) — ghim theo đồng hồ giả của bộ thử
    g.claim_hold = _Hold(True, (NOW + timedelta(hours=10)).astimezone(timezone.utc).isoformat())
    h.check("G03 khoá còn hạn (claim_hold) → PASS", GU.g03_runner(act, g).passed)
    # SAFETY-6: lượt mở lúc khoá còn 5 phút; tới lúc GHI (pha EXECUTE) đã quá hạn 20 phút → chặn theo GIỜ THẬT, dù
    # run.now (giờ BẮT ĐẦU lượt) vẫn trước hạn; pha PLAN vẫn so run.now
    g.claim_hold = _Hold(True, (NOW + timedelta(minutes=5)).astimezone(timezone.utc).isoformat())
    g.wall_clock = lambda: NOW + timedelta(minutes=25)
    r = GU.g03_runner(act, g)
    h.check("G03 SAFETY-6: pha EXECUTE so hạn khoá với giờ THẬT lúc ghi (lượt dài vượt hạn khoá) → BLOCK",
            not r.passed and "hết hạn" in r.reason, r.reason)
    actp, gp = build(phase=T.Phase.PLAN)
    gp.claim_hold, gp.wall_clock = g.claim_hold, g.wall_clock
    h.check("G03 SAFETY-6: pha PLAN vẫn so với run.now (khoá còn hạn lúc mở lượt) → PASS",
            GU.g03_runner(actp, gp, T.Phase.PLAN).passed)
    g.wall_clock = lambda: NOW
    g.claim_hold = _Hold(True, (NOW + timedelta(hours=10)).astimezone(timezone.utc).isoformat())
    g.claim_hold = _Hold(True, (NOW - timedelta(minutes=1)).astimezone(timezone.utc).isoformat().replace("+00:00", "Z"))
    r = GU.g03_runner(act, g)
    h.check("G03 khoá hết hạn giữa lượt → BLOCK", not r.passed and "hết hạn" in r.reason, r.reason)
    g.claim_hold = _Hold(False, reason="khoá GG ZZ đang ở PC-KHAC")
    r = GU.g03_runner(act, g)
    h.check("G03 claim_hold ok=False → BLOCK nêu lý do", not r.passed and "PC-KHAC" in r.reason, r.reason)
    g.claim_hold = {"ok": True, "claim": {"lease_until": "2099-01-01T00:00:00Z"}}
    h.check("G03 claim_hold dạng dict cũng đọc được", GU.g03_runner(act, g).passed)
    # G05 — D5: bỏ ràng buộc commit
    act, g = build(_set("commit", "cd" * 20))
    h.check("G05 commit khác commit kích hoạt → PASS (pull code mới chạy ngay)", GU.g05_worktree(act, g).passed)
    act, g = build(lambda fx: (fx.activation.ledger.pop("commit"), fx.ledger.activation.pop("commit")))
    h.check("G05 sổ không ghi commit kích hoạt → PASS", GU.g05_worktree(act, g).passed)
    # bẩn → chỉ cho lệnh giảm / phanh / dừng, lý do nêu tên file
    act, g = build(_set("clean", False))
    g.worktree_dirty = ["scripts/uac_autopilot/guards.py", "config/uac_autopilot.json"]
    r = GU.g05_worktree(act, g)
    h.check("G05 bẩn + lệnh TĂNG → BLOCK nêu tên file", not r.passed and "scripts/uac_autopilot/guards.py" in r.reason
            and "giảm" in r.reason, r.reason)
    act, g = build(_m(_set("clean", False), _set("p", _proposal(before=250.0, after=225.0,
                                                                rule=T.RuleId.R4_BUDGET_DOWN))))
    g.worktree_dirty = ["scripts/uac_autopilot/guards.py"]
    h.check("G05 bẩn + lệnh GIẢM ngân sách → PASS", GU.g05_worktree(act, g).passed)
    act, g = build(_m(_set("clean", False), _set("p", _proposal(before=250.0, after=125.0, rule=T.RuleId.R1_BRAKE))))
    h.check("G05 bẩn + PHANH → PASS", GU.g05_worktree(act, g).passed)
    act, g = build(_m(_set("clean", None), _set("commit", None),
                      _set("p", _proposal(T.Field.STATUS, "ENABLED", "PAUSED", T.RuleId.R1_BRAKE))))
    h.check("G05 không đọc được git + TẠM DỪNG camp → PASS", GU.g05_worktree(act, g).passed)
    act, g = build(_m(_set("clean", None), _set("commit", None)))
    r = GU.g05_worktree(act, g)
    h.check("G05 không đọc được git + lệnh tăng → BLOCK", not r.passed and "git" in r.reason, r.reason)
    act, g = build()
    g.worktree_dirty = ["scripts/autopilot_core/claims.py"]
    h.check("G05 worktree_clean=True nhưng danh sách bẩn có file → vẫn BLOCK lệnh tăng",
            not GU.g05_worktree(act, g).passed)
    act, g = build()
    g.worktree_dirty = []
    h.check("G05 sạch + danh sách rỗng → PASS", GU.g05_worktree(act, g).passed)


def _selfcheck_cases(h: Harness) -> None:
    """D5: engine đổi mà tự kiểm chưa đạt → G04 chỉ cho lệnh giảm / phanh / dừng."""
    act, g = build()
    h.check("G04 không có engine_selfcheck → PASS (như cũ)", GU.g04_activation(act, g).passed)
    g.engine_selfcheck = True
    h.check("G04 tự kiểm đạt → PASS", GU.g04_activation(act, g).passed)
    g.engine_selfcheck = False
    r = GU.g04_activation(act, g)
    h.check("G04 tự kiểm CHƯA đạt + lệnh tăng → BLOCK", not r.passed and "SELFCHECK" in r.reason, r.reason)
    act, g = build(_set("p", _proposal(before=250.0, after=225.0, rule=T.RuleId.R4_BUDGET_DOWN)))
    g.engine_selfcheck = False
    h.check("G04 tự kiểm CHƯA đạt + lệnh giảm → PASS", GU.g04_activation(act, g).passed)
    act, g = build(_set("activation.computed", dict(HASHES, engine_sha="1" * 64, policy_sha="2" * 64)))
    h.check("G04 D5: engine_sha / policy_sha khác lần kích hoạt → vẫn PASS (mã kiểm toán)",
            GU.g04_activation(act, g).passed)
    act, g = build(_set("activation.computed", dict(HASHES, approvers_sha="3" * 64)))
    h.check("G04 approvers_sha khác lần kích hoạt → BLOCK", not GU.g04_activation(act, g).passed)
    act, g = build(_set("activation.declared", {}))
    h.check("G04 D5: khối activation của control trống → vẫn PASS (không còn bắt buộc)",
            GU.g04_activation(act, g).passed)


def _shared_caps(h: Harness) -> None:
    """D7: trần cấp tài khoản (G16) / quota API (G24) chia cho số máy đang giữ khoá."""
    act, g = build(_set("acct", {F.FAKE_ACCOUNT: 4}))
    h.check("G16 1 máy: 4/10 lần → PASS", GU.g16_rate(act, g).passed)
    g.account_holders = {F.FAKE_ACCOUNT: 2}
    h.check("G16 2 máy: trần 5, đã 4 → PASS", GU.g16_rate(act, g).passed)
    act, g = build(_set("acct", {F.FAKE_ACCOUNT: 5}))
    g.account_holders = {F.FAKE_ACCOUNT: 2}
    r = GU.g16_rate(act, g)
    h.check("G16 2 máy: trần 5, đã 5 → BLOCK nêu chia máy", not r.passed and "2 máy" in r.reason
            and r.detail.get("account_cap") == 5, r.reason)
    act, g = build(_set("acct", {F.FAKE_ACCOUNT: 0}))
    g.account_holders = {F.FAKE_ACCOUNT: 50}
    h.check("G16 50 máy: trần max(1, 0) = 1 → lần đầu PASS", GU.g16_rate(act, g).passed)
    act, g = build(_set("acct", {F.FAKE_ACCOUNT: 1}))
    g.account_holders = {F.FAKE_ACCOUNT: 50}
    h.check("G16 50 máy: lần thứ hai BLOCK", not GU.g16_rate(act, g).passed)
    act, g = build(_set("acct", {F.FAKE_ACCOUNT: 9}))
    g.account_holders = {"9990000009": 5}
    h.check("G16 tài khoản khác trong bảng → 1 máy (trần 10)", GU.g16_rate(act, g).passed)
    act, g = build(_m(_set("acct", {F.FAKE_ACCOUNT: 9}),
                      _set("p", _proposal(before=250.0, after=125.0, rule=T.RuleId.R1_BRAKE))))
    g.account_holders = {F.FAKE_ACCOUNT: 5}
    h.check("G16 phanh không bị trần chia máy chặn", GU.g16_rate(act, g).passed)
    act, g = build()
    g.account_holders = {F.FAKE_ACCOUNT: 0}
    h.check("G16 số máy sai (0) → BLOCK (đọc lỗi = từ chối)", not GU.g16_rate(act, g).passed)
    # G24: quota 500, giữ 100 cho an toàn; máy này đã dùng 500 − 400 = 100
    act, g = build()
    h.check("G24 1 máy: còn 400 → PASS", GU.g24_wal_quota(act, g).passed)
    g.api_holders = 2
    r = GU.g24_wal_quota(act, g)
    h.check("G24 2 máy: phần 250, đã dùng 100 → còn 150 ≥ 6 + 50 → PASS", r.passed and r.detail.get("left") == 150,
            str(r.detail))
    g.api_holders = 4
    r = GU.g24_wal_quota(act, g)
    h.check("G24 4 máy: phần 125, đã dùng 100 → còn 25 < 6 + 25 → BLOCK", not r.passed and "4 máy" in r.reason,
            r.reason)
    act, g = build(_set("p", _proposal(before=250.0, after=125.0, rule=T.RuleId.R1_BRAKE)))
    g.api_holders = 4
    h.check("G24 4 máy: phanh chỉ cần 6 lượt → PASS", GU.g24_wal_quota(act, g).passed)
    g.api_holders = "x"
    h.check("G24 số máy sai dạng → BLOCK", not GU.g24_wal_quota(act, g).passed)


def _worktree_helper(h: Harness) -> None:
    seen: list[list[str]] = []

    def fake(head: tuple[int, str] = (0, COMMIT + "\n"), status: tuple[int, str] = (0, "")):
        def runner(argv, **kw):
            seen.append(list(argv))
            rc, out = head if argv[3:5] == ["rev-parse", "HEAD"] else status
            return SimpleNamespace(returncode=rc, stdout=out, stderr="")
        return runner
    clean = GU.worktree_state(Path("."), runner=fake())
    h.check("worktree_state sạch", clean == (True, COMMIT), str(clean))
    st = [a for a in seen if "status" in a][-1]
    h.check("git status chỉ quét scripts / config / products (pathspec) + untracked", "--untracked-files=all" in st
            and st[-3:] == ["scripts", "config", "products"], str(st))
    GU.worktree_state(Path("."), product="zz", runner=fake())
    st = [a for a in seen if "status" in a][-1]
    h.check("có product → chỉ quét thư mục control của sản phẩm đó",
            st[-1] == "products/ZZ/product-info/ua-campaign-specs", str(st))
    dirty = GU.worktree_state(Path("."), runner=fake(status=(0, " M scripts/uac_autopilot/guards.py\n")))
    h.check("worktree_state bẩn (mã engine sửa dở)", dirty == (False, COMMIT), str(dirty))
    planted = GU.worktree_state(Path("."), runner=fake(status=(0, "?? scripts/autopilot_core/evil.py\n")))
    h.check("worktree_state bẩn (file lạ trong lõi autopilot)", planted == (False, COMMIT), str(planted))
    for path in ("scripts/google_ads_update.py", "scripts/google_ads_creds.py", "scripts/asa_update.py",
                 "scripts/send_email.py", "scripts/lib/overhead.py", "config/projects.json",
                 "config/asa_autopilot.json", "config/autopilot_core.json", "scripts/asa_autopilot/run.py",
                 "products/ZZ/product-info/ua-campaign-specs/google_uac_control.json",
                 "products/ZZ/product-info/ua-campaign-specs/product_core.json"):
        h.check(f"đường ghi: {path}", GU.is_write_path(path, "ZZ"))
    for path in ("docs/uac-autopilot.md", ".claude/rules/uac-autopilot.md", "AGENTS.md", "scripts/evil.py",
                 "scripts/google_ads_pull.py", "config/brand_safety_lexicon.json",
                 "products/ZZ/Raw Data/UA/Paid Ads/_pull_coverage.json",
                 "products/ZZ/knowledge-base/insights/loops/_registry.json",
                 "products/YY/product-info/ua-campaign-specs/google_uac_control.json",
                 "scripts/sql/_autogen_uac_quality_ZZ.sql", "Portfolio/Audited/x.json"):
        h.check(f"KHÔNG phải đường ghi: {path}", not GU.is_write_path(path, "ZZ"))
    h.check("không truyền product → control của mọi sản phẩm là đường ghi",
            GU.is_write_path("products/YY/product-info/ua-campaign-specs/google_uac_control.json"))
    for path in ("scripts/uac_autopilot/.DS_Store", "scripts/autopilot_core/._run.py", "config/.DS_Store",
                 "scripts/autopilot_core/.AppleDouble/", "scripts/uac_autopilot/.LSOverride"):
        h.check(f"rác Finder (máy Mac) KHÔNG phải đường ghi: {path}", not GU.is_write_path(path, "ZZ"))
    h.check("rác Finder chưa track trong lõi KHÔNG làm bẩn; file .py lạ vẫn bẩn",
            GU.worktree_state(Path("."), runner=fake(status=(0, "?? scripts/autopilot_core/.DS_Store\n"
                                                                "?? scripts/uac_autopilot/._guards.py\n")))[0] is True
            and GU.worktree_state(Path("."), runner=fake(status=(0, "?? scripts/autopilot_core/evil.py\n")))[0]
            is False)
    # docs / dữ liệu / .claude sửa dở không làm bẩn (D5)
    data = GU.worktree_state(Path("."), runner=fake(status=(0, (
        " M docs/uac-autopilot.md\n M .claude/rules/uac-autopilot.md\n"
        " M products/ZZ/Raw Data/UA/Paid Ads/_pull_coverage.json\n"
        " M products/ZZ/knowledge-base/insights/loops/_registry.json\n"
        "?? scripts/sql/_autogen_uac_quality_ZZ.sql\n?? scripts/tmp_note.py\n"))))
    h.check("worktree_state: docs / dữ liệu / file ngoài đường ghi không tính là bẩn", data == (True, COMMIT), str(data))
    files = GU.worktree_dirty_files(Path("."), product="ZZ", runner=fake(status=(0, (
        " M products/ZZ/Raw Data/x.csv\n M config/uac_autopilot.json\n"
        " M products/ZZ/product-info/ua-campaign-specs/google_uac_control.json\n"))))
    h.check("worktree_dirty_files nêu đúng file đường ghi (config + control)",
            files == ["config/uac_autopilot.json", "products/ZZ/product-info/ua-campaign-specs/google_uac_control.json"],
            str(files))
    moved = GU.worktree_state(Path("."), runner=fake(status=(0, "R  scripts/uac_autopilot/a.py -> products/ZZ/a.py\n")))
    h.check("worktree_state: đổi tên từ đường ghi vẫn bẩn", moved == (False, COMMIT), str(moved))
    err = GU.worktree_state(Path("."), runner=fake(head=(128, "")))
    h.check("worktree_state lỗi git → (None, None)", err == (None, None))
    h.check("worktree_dirty_files lỗi git → None",
            GU.worktree_dirty_files(Path("."), runner=fake(status=(128, ""))) is None)

    def boom(argv, **kw):
        raise OSError("không có git")
    h.check("worktree_state không có git → (None, None)", GU.worktree_state(Path("."), runner=boom) == (None, None))


def _scope_cases(h: Harness) -> None:
    act, g = build(lambda fx: setattr(fx, "p", dataclasses.replace(fx.p, campaign_id="509")))
    h.check("G07 camp không khai trong control → BLOCK", not GU.g07_allowlist(act, g).passed)
    act, g = build(lambda fx: setattr(fx, "p", _proposal(T.Field.TARGET_CPA, 12.0, 11.4, T.RuleId.R6_PRESSURE,
                                                         cid="503", cell=F.CELL_M2)))
    h.check("G07 đòn bẩy ngoài allowed_levers (503 chỉ ngân sách) → BLOCK", not GU.g07_allowlist(act, g).passed)
    act, g = build(lambda fx: setattr(fx, "p", dataclasses.replace(fx.p, product=F.FAKE_OTHER_CODE)))
    h.check("G06 đề xuất mang mã sản phẩm khác → BLOCK", not GU.g06_scope(act, g).passed)
    act, g = build(lambda fx: setattr(fx.ctx, "autopilot_enabled", False))
    h.check("G06 sản phẩm chưa bật autopilot → BLOCK", not GU.g06_scope(act, g).passed)
    act, g = build(_set("live.bidding", "MAXIMIZE_CONVERSIONS"))
    h.check("G09 không phải TARGET_CPA → BLOCK", not GU.g09_campaign_shape(act, g).passed)
    act, g = build(_set("live.goal", "OPTIMIZE_IN_APP_CONVERSIONS"))
    h.check("G09 goal không phải install → BLOCK", not GU.g09_campaign_shape(act, g).passed)
    act, g = build(_set("live.status", "PAUSED"))
    h.check("G09 camp PAUSED (không phải lệnh bật) → BLOCK", not GU.g09_campaign_shape(act, g).passed)
    act, g = build(_set("live.budget_reference_count", None))
    h.check("G09 không đọc được số camp dùng ngân sách → BLOCK", not GU.g09_campaign_shape(act, g).passed)


def _integrity_learning(h: Harness) -> None:
    down = _proposal(before=250.0, after=225.0, rule=T.RuleId.R5_BUDGET_TRIM)
    act, g = build(_m(_set("p", down), _set("integrity.passed", False),
                      _set("integrity.allowed_directions", [T.Direction.DOWN])))
    h.check("G10 trượt cổng vẫn cho giảm", GU.g10_integrity(act, g).passed)
    press = _proposal(T.Field.TARGET_CPA, 9.0, 8.55, T.RuleId.R6_PRESSURE)
    act, g = build(_m(_set("p", press), _set("integrity.conv_action_changed", True)))
    h.check("G10 conversion_action đổi → chặn ép giá", not GU.g10_integrity(act, g).passed)
    act, g = build(_set("integrity.as_of", AS_OF - timedelta(days=1)))
    h.check("G10 cổng của hôm qua → BLOCK", not GU.g10_integrity(act, g).passed)
    act, g = build(_m(_set("p", down), lambda fx: setattr(fx.metrics["502"], "learning", True)))
    h.check("G11 learning vẫn cho giảm", GU.g11_status(act, g).passed)
    act, g = build(lambda fx: fx.metrics["502"].extra.update({"bidding_system_status": "LEARNING_COMPOSITION_CHANGE"}))
    h.check("G11 nhận learning từ bidding_system_status", not GU.g11_status(act, g).passed)
    act, g = build(lambda fx: fx.metrics["502"].extra.update({"primary_status": "NOT_ELIGIBLE"}))
    h.check("G11 primary_status bị chặn → BLOCK", not GU.g11_status(act, g).passed)


def _human_cases(h: Harness) -> None:
    ev = T.ChangeEventRow(ts=NOW - timedelta(hours=2), customer_id=F.FAKE_ACCOUNT, campaign_id=CID,
                          resource_type="CAMPAIGN_BUDGET", operation="UPDATE", client_type="GOOGLE_ADS_WEB_CLIENT",
                          user_hash="h" * 64, is_bot=False, changed_fields="amount_micros")
    act, g = build(_set("events", [ev]))
    h.check("G12 change_event live: người vừa sửa ngân sách → BLOCK", not GU.g12_human(act, g).passed)
    act, g = build(_set("events", [dataclasses.replace(ev, is_bot=True)]))
    h.check("G12 change_event của bot không đóng băng", GU.g12_human(act, g).passed)
    asset = dataclasses.replace(ev, resource_type="AD_GROUP_AD", changed_fields="ad.app_ad.headlines")
    tdown = _proposal(T.Field.TARGET_CPA, 9.0, 8.55, T.RuleId.R6_PRESSURE)
    act, g = build(_m(_set("p", tdown), _set("events", [asset])))
    h.check("G12 sửa asset → khoá tCPA 3 ngày", not GU.g12_human(act, g).passed)
    bdown = _proposal(before=250.0, after=225.0, rule=T.RuleId.R5_BUDGET_TRIM)
    act, g = build(_m(_set("p", bdown), _set("events", [asset])))
    h.check("G12 sửa asset không khoá ngân sách", GU.g12_human(act, g).passed)
    act, g = build(lambda fx: fx.ledger.changes.append(_chg(5, T.Field.DAILY_BUDGET, 300.0, 250.0, actor="human")))
    h.check("G12 người sửa ngân sách 5 ngày trước → khoá 14 ngày", not GU.g12_human(act, g).passed)
    act, g = build(lambda fx: fx.ledger.changes.append(_chg(5, T.Field.TARGET_CPA, 9.5, 9.0, actor="human")))
    h.check("G12 người sửa tCPA 5 ngày trước → ngân sách hết khoá (3 ngày)", GU.g12_human(act, g).passed)
    act, g = build(lambda fx: fx.ledger.changes.append(_chg(20, T.Field.DAILY_BUDGET, 300.0, 250.0, actor="human")))
    h.check("G12 không đặt lại đúng giá trị người đã bỏ", not GU.g12_human(act, g).passed)
    act, g = build(lambda fx: fx.ledger.lever_frozen_until.update({"502|daily_budget": "2026-11-10"}))
    h.check("G12 lever_frozen_until còn hạn → BLOCK", not GU.g12_human(act, g).passed)


def _cooldown_cases(h: Harness) -> None:
    tup = _proposal(T.Field.TARGET_CPA, 9.0, 9.9, T.RuleId.R5_SCALE_BID)
    act, g = build(_m(_set("p", tup), lambda fx: fx.ledger.changes.append(_chg(8, T.Field.TARGET_CPA, 8.5, 9.0))))
    h.check("G13 tCPA 8 ngày, đủ conversion → PASS", GU.g13_cooldown(act, g).passed,
            GU.g13_cooldown(act, g).reason)
    act, g = build(_m(_set("p", tup), lambda fx: fx.ledger.changes.append(_chg(8, T.Field.TARGET_CPA, 8.5, 9.0)),
                      lambda fx: setattr(fx.metrics["502"], "installs_per_day", 10.0)))
    h.check("G13 tCPA volume thấp (<15/ngày) cần 14 ngày", not GU.g13_cooldown(act, g).passed)
    act, g = build(_m(_set("p", tup), lambda fx: fx.ledger.changes.append(_chg(8, T.Field.TARGET_CPA, 8.5, 9.0)),
                      lambda fx: fx.metrics["502"].extra.update({"conv_since_last_tcpa_change": 80})))
    h.check("G13 tCPA chưa đủ 100 conversion → BLOCK", not GU.g13_cooldown(act, g).passed)
    brake = _proposal(before=250.0, after=125.0, rule=T.RuleId.R1_BRAKE)
    act, g = build(_m(_set("p", brake), lambda fx: fx.ledger.changes.append(
        _chg(1, T.Field.DAILY_BUDGET, 227.0, 250.0))))
    h.check("G13 phanh được miễn cooldown", GU.g13_cooldown(act, g).passed)
    act, g = build(lambda fx: fx.ledger.changes.append(_chg(10, T.Field.DAILY_BUDGET, 300.0, 250.0, rollback=True)))
    h.check("G13 sau hoàn 14 ngày", not GU.g13_cooldown(act, g).passed)
    act, g = build(lambda fx: fx.ledger.suppressed_until.update({"502|R4_SCALE_BUDGET|UP": "2026-11-08"}))
    h.check("G13 vừa TUCHOI → không đề xuất lại", not GU.g13_cooldown(act, g).passed)


def _caps_cases(h: Harness) -> None:
    # tCPA vượt 1,2 × KPI (KPI ô = 10) → trần cứng
    act, g = build(_m(_set("p", _proposal(T.Field.TARGET_CPA, 11.0, 12.5, T.RuleId.R5_SCALE_BID)),
                      _set("cls", T.ActionClass.T3)))
    r = GU.g14_caps(act, g)
    h.check("G14 tCPA > 1,2 × KPI → BLOCK kể cả T3", not r.passed, r.reason)
    act, g = build(_m(_set("p", _proposal(T.Field.TARGET_CPA, 8.5, 9.35, T.RuleId.R5_SCALE_BID))))
    h.check("G14 AUTO tCPA lên 0,935 × KPI > 0,90 → BLOCK", not GU.g14_caps(act, g).passed)
    act, g = build(_m(_set("p", _proposal(T.Field.TARGET_CPA, 8.5, 9.35, T.RuleId.R5_SCALE_BID)),
                      _set("cls", T.ActionClass.T1)))
    h.check("G14 T1 tCPA 0,935 × KPI → PASS", GU.g14_caps(act, g).passed, GU.g14_caps(act, g).reason)
    act, g = build(_m(_set("p", _proposal(before=250.0, after=400.0)), _set("cls", T.ActionClass.T2)))
    h.check("G14 bước ngân sách +60% vượt trần cứng 50%", not GU.g14_caps(act, g).passed)
    press = _proposal(T.Field.TARGET_CPA, 9.0, 8.55, T.RuleId.R6_PRESSURE)
    act, g = build(_m(_set("p", press), lambda fx: fx.ledger.changes.extend([
        _chg(20, T.Field.TARGET_CPA, 10.0, 9.5, aid="GA-ZZ-20261015-01"),
        _chg(10, T.Field.TARGET_CPA, 9.5, 9.0, aid="GA-ZZ-20261025-01")])))
    r = GU.g14_caps(act, g)
    h.check("G14 luỹ kế 28 ngày tCPA −14,5% ≤ 15% AUTO → PASS", r.passed, r.reason)
    act, g = build(_m(_set("p", _proposal(T.Field.TARGET_CPA, 9.0, 8.33, T.RuleId.R6_PRESSURE)),
                      lambda fx: fx.ledger.changes.extend([
                          _chg(20, T.Field.TARGET_CPA, 10.0, 9.5, aid="GA-ZZ-20261015-01"),
                          _chg(10, T.Field.TARGET_CPA, 9.5, 9.0, aid="GA-ZZ-20261025-01")])))
    r = GU.g14_caps(act, g)
    h.check("G14 luỹ kế 28 ngày tCPA −16,7% > 15% AUTO → BLOCK", not r.passed, r.reason)
    act, g = build(_m(_set("p", _proposal(before=250.0, after=300.0)), lambda fx: fx.ledger.changes.extend([
        _chg(20, T.Field.DAILY_BUDGET, 180.0, 210.0, aid="GA-ZZ-20261015-01"),
        _chg(12, T.Field.DAILY_BUDGET, 210.0, 250.0, aid="GA-ZZ-20261023-01")])))
    r = GU.g14_caps(act, g)
    h.check("G14 luỹ kế ngân sách ×1,67 > ×1,5 AUTO → BLOCK", not r.passed, r.reason)
    trim = _proposal(before=250.0, after=190.0, rule=T.RuleId.R5_BUDGET_TRIM)
    act, g = build(_set("p", trim))
    h.check("G14 AUTO cắt ngân sách −24% trên chi thực → BLOCK", not GU.g14_caps(act, g).passed)
    brake = _proposal(before=250.0, after=125.0, rule=T.RuleId.R1_BRAKE)
    act, g = build(_set("p", brake))
    h.check("G14 phanh −50% (trong trần cứng) → PASS", GU.g14_caps(act, g).passed, GU.g14_caps(act, g).reason)
    act, g = build(_set("p", _proposal(T.Field.STATUS, "PAUSED", "ENABLED", T.RuleId.R1_RESTORE)))
    h.check("G14 bật camp ở lớp AUTO → BLOCK", not GU.g14_caps(act, g).passed)


def _absolute_cases(h: Harness) -> None:
    # sàn tCPA = max(0,5 × KPI = 5; 0,8 × CPI trước autopilot 9 = 7,2) = 7,2
    act, g = build(_set("p", _proposal(T.Field.TARGET_CPA, 7.5, 7.1, T.RuleId.R6_PRESSURE)))
    h.check("G15 tCPA dưới sàn → BLOCK", not GU.g15_absolute(act, g).passed)
    act, g = build(_m(_set("p", _proposal(T.Field.TARGET_CPA, 7.5, 7.3, T.RuleId.R6_PRESSURE)),
                      lambda fx: setattr(fx.ledger, "memory", {CID: T.CampaignMemory(
                          campaign_id=CID, floor_memory=7.4, floor_memory_until="2026-11-30")})))
    h.check("G15 sàn nhớ còn hạn → BLOCK", not GU.g15_absolute(act, g).passed)
    # 50 × tCPA: ngân sách 250, tCPA 4,9 → 5,3 (ratio 51 → 47) chặn; giảm ngân sách không bị chặn
    act, g = build(_m(_set("p", _proposal(T.Field.TARGET_CPA, 4.9, 5.3, T.RuleId.R5_SCALE_BID)),
                      _set("cls", T.ActionClass.T1)))
    r = GU.g15_absolute(act, g)
    h.check("G15 tăng tCPA làm ngân sách < 50 × tCPA → BLOCK", not r.passed, r.reason)
    act, g = build(_m(_set("p", _proposal(before=250.0, after=200.0, rule=T.RuleId.R5_BUDGET_TRIM)),
                      lambda fx: setattr(fx.metrics["502"], "tcpa", 9.0)))
    h.check("G15 giảm ngân sách không bị luật 50 × tCPA chặn", GU.g15_absolute(act, g).passed)
    # dự phóng tháng: T2 được vượt 20%, AUTO thì không
    big = lambda fx: setattr(fx.cells[F.CELL_M1], "projected_month_spend", 59000.0)  # noqa: E731
    act, g = build(big)
    h.check("G15 dự phóng tháng vượt trần ở lớp AUTO → BLOCK", not GU.g15_absolute(act, g).passed)
    act, g = build(_m(big, _set("cls", T.ActionClass.T2)))
    h.check("G15 lớp T2 được vượt trong biên +20%", GU.g15_absolute(act, g).passed, GU.g15_absolute(act, g).reason)
    # hồi quy ML-09: camp người quản cùng nền tảng chưa gán ô → tải cố định thiếu → không cho tăng
    loose = lambda fx: setattr(fx.cells[F.CELL_M1], "unassigned_unmanaged", ["509"])  # noqa: E731
    act, g = build(loose)
    h.check("G15 tải cố định chưa gán ô → chặn lệnh tăng", not GU.g15_absolute(act, g).passed)
    act, g = build(_m(loose, _set("p", _proposal(before=250.0, after=200.0, rule=T.RuleId.R5_BUDGET_TRIM))))
    h.check("G15 tải cố định chưa gán ô → vẫn cho giảm", GU.g15_absolute(act, g).passed)
    # hồi quy F16: sàn tCPA của guard = sàn của policy (CPI28 trước autopilot của CAMP trước, của ô sau)
    act, g = build(_m(_set("p", _proposal(T.Field.TARGET_CPA, 9.0, 8.0, T.RuleId.R6_PRESSURE)),
                      lambda fx: fx.control.campaigns[CID].pre_autopilot.update({"cpi28": 10.5})))
    h.check("G15 sàn tCPA dùng CPI28 trước autopilot của camp (0,8 × 10,5 = 8,4 > 8,0) → BLOCK",
            not GU.g15_absolute(act, g).passed, GU.g15_absolute(act, g).reason)


def _restore_case(h: Harness) -> None:
    # hồi quy F17: R1_RESTORE sau phanh R1 của bot không chờ cooldown ngân sách 7 ngày tính từ lần phanh
    rp = _proposal(before=125.0, after=250.0, rule=T.RuleId.R1_RESTORE)
    rp.parent_id = "GA-ZZ-20261101-01"
    act, g = build(_m(_set("p", rp), lambda fx: fx.ledger.changes.append(
        _chg(3, T.Field.DAILY_BUDGET, 250.0, 125.0, rule="R1_BRAKE", aid="GA-ZZ-20261101-01"))))
    r = GU.g13_cooldown(act, g)
    h.check("G13: R1_RESTORE sau phanh R1 → miễn cooldown ngân sách", r.passed, r.reason)
    up = _proposal(before=125.0, after=150.0, rule=T.RuleId.R4_SCALE_BUDGET)
    act, g = build(_m(_set("p", up), lambda fx: fx.ledger.changes.append(
        _chg(3, T.Field.DAILY_BUDGET, 250.0, 125.0, rule="R1_BRAKE", aid="GA-ZZ-20261101-01"))))
    h.check("G13: lệnh tăng thường sau phanh vẫn chờ cooldown", not GU.g13_cooldown(act, g).passed)


def _rate_cases(h: Harness) -> None:
    other = T.Action(action_id="GA-ZZ-20261104-02", proposal=_proposal(cid="501", before=1500.0, after=1350.0,
                                                                      rule=T.RuleId.R5_BUDGET_TRIM),
                     classification=T.Classification(T.ActionClass.AUTO), state=T.ActionState.EXECUTED,
                     run_id="r", created_at=(NOW - timedelta(hours=1)).isoformat(),
                     executed_at=(NOW - timedelta(hours=1)).isoformat())
    act, g = build(lambda fx: fx.ledger.actions.update({other.action_id: other}))
    r = GU.g16_rate(act, g)
    h.check("G16 ≤ 40% camp đổi trong 3 ngày (3 camp → tối đa 1)", not r.passed, r.reason)
    same = dataclasses.replace(other, proposal=_proposal(before=250.0, after=240.0, rule=T.RuleId.R5_BUDGET_TRIM))
    act, g = build(lambda fx: fx.ledger.actions.update({same.action_id: same}))
    h.check("G16 1 lần/camp/ngày", not GU.g16_rate(act, g).passed)
    brake = _proposal(before=250.0, after=125.0, rule=T.RuleId.R1_BRAKE)
    act, g = build(_m(_set("p", brake), lambda fx: fx.ledger.actions.update({same.action_id: same})))
    h.check("G16 phanh không bị chặn bởi nhịp", GU.g16_rate(act, g).passed)
    yday = dataclasses.replace(same, executed_at=(NOW - timedelta(days=1)).isoformat(),
                               created_at=(NOW - timedelta(days=1)).isoformat())
    act, g = build(lambda fx: fx.ledger.actions.update({yday.action_id: yday}))
    h.check("G16 đổi hôm qua không tính vào hôm nay", GU.g16_rate(act, g).passed, GU.g16_rate(act, g).reason)


def _quality_cases(h: Harness) -> None:
    press = _proposal(T.Field.TARGET_CPA, 9.0, 8.55, T.RuleId.R6_PRESSURE)
    act, g = build(_m(_set("p", press), lambda fx: fx.quality.update(
        {"502": _verdict("502", T.QualityState.RED, T.QualityCause.TRAFFIC_QUALITY)})))
    h.check("G17 ĐỎ traffic chặn ép giá", not GU.g17_quality(act, g).passed)
    act, g = build(_m(_set("p", press), lambda fx: fx.quality.update(
        {"502": _verdict("502", T.QualityState.RED, T.QualityCause.APP_OR_SEASON)})))
    h.check("G17 ĐỎ app/mùa cho ép giá", GU.g17_quality(act, g).passed)
    act, g = build(_m(_set("p", press), lambda fx: fx.quality.update({"502": _verdict("502", T.QualityState.AMBER)})))
    h.check("G17 VÀNG cho ép giá", GU.g17_quality(act, g).passed)
    trim = _proposal(before=250.0, after=225.0, rule=T.RuleId.R5_BUDGET_TRIM)
    act, g = build(_m(_set("p", trim), lambda fx: fx.quality.pop("502")))
    h.check("G17 MẤT DỮ LIỆU vẫn cho giảm", GU.g17_quality(act, g).passed)
    act, g = build(lambda fx: fx.quality.pop("502"))
    h.check("G17 MẤT DỮ LIỆU chặn tăng", not GU.g17_quality(act, g).passed)
    act, g = build(_m(lambda fx: fx.quality.update({"502": _verdict("502", T.QualityState.NOT_MEASURED,
                                                                    level=T.QualityLevel.CELL),
                                                    f"cell:{F.CELL_M1}": _verdict(None, T.QualityState.RED,
                                                                                  level=T.QualityLevel.CELL)})))
    h.check("G17 chưa đo cấp camp → dùng verdict cấp ô (ĐỎ chặn tăng)", not GU.g17_quality(act, g).passed)
    act, g = build(_m(lambda fx: fx.quality.update({"502": _verdict("502", T.QualityState.NOT_MEASURED,
                                                                    level=T.QualityLevel.NONE)}),
                      lambda fx: setattr(fx.control, "no_campaign_quality_policy", "BLOCK")))
    h.check("G17 no_campaign_quality_policy = BLOCK chặn tăng", not GU.g17_quality(act, g).passed)


def _time_cases(h: Harness) -> None:
    sat_night = datetime(2026, 11, 7, 23, 0, tzinfo=TZ)
    trim = _proposal(before=250.0, after=225.0, rule=T.RuleId.R5_BUDGET_TRIM)
    act, g = build(_m(_set("p", trim), _set("now", sat_night)))
    h.check("G19 giảm chạy được 23:00 thứ Bảy", GU.g19_time(act, g).passed)
    fri = datetime(2026, 11, 6, 11, 0, tzinfo=TZ)
    act, g = build(_set("now", fri))
    r = GU.g19_time(act, g)
    h.check("G19 AUTO tăng thứ Sáu → DEFER (không BLOCK)", r.outcome is T.GuardOutcome.DEFER, r.reason)
    act, g = build(_m(_set("now", fri), _set("cls", T.ActionClass.T1)))
    h.check("G19 T1 đã duyệt tăng thứ Sáu 11:00 → PASS", GU.g19_time(act, g).passed)
    act, g = build(_set("now", datetime(2026, 11, 7, 11, 0, tzinfo=TZ)))
    h.check("G19 tăng ngày cuối tuần → DEFER", GU.g19_time(act, g).outcome is T.GuardOutcome.DEFER)
    act, g = build(_set("now", datetime(2026, 11, 30, 11, 0, tzinfo=TZ)))
    h.check("G19 AUTO tăng 2 ngày cuối tháng → DEFER", GU.g19_time(act, g).outcome is T.GuardOutcome.DEFER)
    act, g = build(lambda fx: fx.policy.global_.update({"holidays": ["2026-11-04"]}))
    h.check("G19 ngày lễ → DEFER", GU.g19_time(act, g).outcome is T.GuardOutcome.DEFER)
    fw = T.FreezeWindow(start=date(2026, 11, 3), end=date(2026, 11, 5), scope="M1", why="lịch giả")
    rb_up = _proposal(T.Field.TARGET_CPA, 8.55, 9.0, T.RuleId.WATCH_ROLLBACK)
    act, g = build(_m(_set("p", rb_up), _set("freeze", [fw])))
    r = GU.g19_time(act, g)
    h.check("G19 lịch đóng băng chặn hoàn làm tăng chi (BLOCK)", r.outcome is T.GuardOutcome.BLOCK, r.reason)
    rb_dn = _proposal(T.Field.TARGET_CPA, 9.9, 9.0, T.RuleId.WATCH_ROLLBACK)
    act, g = build(_m(_set("p", rb_dn), _set("freeze", [fw])))
    h.check("G19 lịch đóng băng không chặn hoàn chiều giảm", GU.g19_time(act, g).passed)
    fw2 = dataclasses.replace(fw, scope="M2")
    act, g = build(_set("freeze", [fw2]))
    h.check("G19 lịch của thị trường khác không áp", GU.g19_time(act, g).passed)


def _approval_cases(h: Harness) -> None:
    rec = lambda who, verb=T.ApprovalVerb.DUYET: T.ApprovalRecord(  # noqa: E731
        verb=verb, by_handle=who, at=(NOW - timedelta(minutes=30)).isoformat(), header_sha256="0" * 64)
    act, g = build(_set("cls", T.ActionClass.T2))
    h.check("G22 T2 chưa DUYET → BLOCK", not GU.g22_fresh(act, g).passed)
    act, g = build(_m(_set("cls", T.ActionClass.T2), _set("approvals", [rec("ZzLead1")])))
    h.check("G22 T2 do người T1 duyệt → BLOCK", not GU.g22_fresh(act, g).passed)
    act, g = build(_m(_set("cls", T.ActionClass.T2), _set("approvals", [rec("ZzOwner")])))
    h.check("G22 T2 do người T3 duyệt → PASS", GU.g22_fresh(act, g).passed, GU.g22_fresh(act, g).reason)
    act, g = build(_set("approvals", [rec("ZzLead1", T.ApprovalVerb.VETO)]))
    h.check("G22 đã VETO → BLOCK", not GU.g22_fresh(act, g).passed)
    act, g = build(_set("veto_deadline", datetime(2026, 11, 4, 12, 0, tzinfo=TZ)))
    h.check("G22 còn trong cửa sổ phủ quyết → BLOCK", not GU.g22_fresh(act, g).passed)
    act, g = build(_set("created_at", NOW - timedelta(hours=25)))
    h.check("G22 quá 24 giờ → BLOCK", not GU.g22_fresh(act, g).passed)
    act, g = build(lambda fx: setattr(fx, "plan", [dataclasses.replace(fx.p, rule_id=T.RuleId.R5B_VOLUME_BUDGET)]))
    h.check("G22 kế hoạch hôm nay sinh luật khác → STALE", not GU.g22_fresh(act, g).passed)
    act, g = build(_set("state", T.ActionState.PENDING_APPROVAL))
    h.check("G22 chưa ở APPROVED/INTENT → BLOCK", not GU.g22_fresh(act, g).passed)
    act, g = build(lambda fx: setattr(fx, "validate_override", T.ExecResult(
        action_id=AID, state=T.ActionState.APPROVED, writer_outcome="DRY_RUN_OK", exit_code=0,
        writer_record={"validate": "OK", "action_id": AID, "campaign_id": CID, "field": "daily_budget",
                       "after": 310.0})))
    h.check("G23 payload validate khác payload ghi → BLOCK", not GU.g23_validated(act, g).passed)
    act, g = build(lambda fx: setattr(fx, "validate_override", T.ExecResult(
        action_id=AID, state=T.ActionState.FAILED, writer_outcome="VALIDATE_FAILED", exit_code=4)))
    h.check("G23 validate thất bại → BLOCK", not GU.g23_validated(act, g).passed)


def _wal_cases(h: Harness) -> None:
    act, g = build(_m(_set("state", T.ActionState.APPROVED), _set("ledger_state", T.ActionState.APPROVED)))
    h.check("G24 chưa có dòng INTENT → BLOCK", not GU.g24_wal_quota(act, g).passed)
    act, g = build(_set("ledger_state", T.ActionState.EXECUTED))
    h.check("G24 action_id đã EXECUTED → BLOCK (idempotent)", not GU.g24_wal_quota(act, g).passed)
    brake = _proposal(before=250.0, after=125.0, rule=T.RuleId.R1_BRAKE)
    act, g = build(_m(_set("p", brake), _set("api_left", 50)))
    h.check("G24 phanh dùng được phần quota an toàn", GU.g24_wal_quota(act, g).passed)
    act, g = build(_m(_set("p", brake), _set("api_left", 3)))
    h.check("G24 phanh hết hẳn quota → BLOCK", not GU.g24_wal_quota(act, g).passed)


def _oscillation_cases(h: Harness) -> None:
    act, g = build(_m(_set("cls", T.ActionClass.T1), lambda fx: fx.ledger.changes.append(
        _chg(10, T.Field.DAILY_BUDGET, 280.0, 250.0))))
    h.check("G25 đổi ngược chiều ở lớp T1 → PASS (đã nâng lớp)", GU.g25_oscillation(act, g).passed)
    tup = _proposal(T.Field.TARGET_CPA, 9.0, 9.9, T.RuleId.R5_SCALE_BID)
    act, g = build(_m(_set("p", tup), _set("cls", T.ActionClass.T1), lambda fx: fx.ledger.changes.extend([
        _chg(12, T.Field.TARGET_CPA, 8.5, 8.8, aid="GA-ZZ-20261023-01"),
        _chg(9, T.Field.TARGET_CPA, 8.8, 9.0, aid="GA-ZZ-20261026-01")])))
    h.check("G25 ≤ 2 lần đổi tCPA/14 ngày", not GU.g25_oscillation(act, g).passed)
    act, g = build(_m(_set("p", tup), _set("cls", T.ActionClass.T1), lambda fx: fx.ledger.changes.append(
        _chg(15, T.Field.TARGET_CPA, 9.5, 9.0, rule="R6_PRESSURE"))))
    r = GU.g25_oscillation(act, g)
    h.check("G25 R5 sau R6 chưa đủ 21 ngày → BLOCK", not r.passed, r.reason)
    press = _proposal(T.Field.TARGET_CPA, 9.0, 8.55, T.RuleId.R6_PRESSURE)
    act, g = build(_m(_set("p", press), lambda fx: setattr(fx.ledger, "memory", {CID: T.CampaignMemory(
        campaign_id=CID, reverted_values=[{"field": "target_cpa", "value": 8.5, "until": "2026-11-20"}])})))
    h.check("G25 tCPA trong ±3% mức từng bị HOÀN → BLOCK", not GU.g25_oscillation(act, g).passed)


def _rounding_cases(h: Harness) -> None:
    pol = T.PolicyBundle(product=F.FAKE_CODE, global_=copy.deepcopy(F.SAMPLE_POLICY["global"]),
                         params=copy.deepcopy(F.SAMPLE_POLICY["_default"]), sha="")
    up = GU.round_safe(_proposal(before=1234.0, after=1234.0 * 1.2), F.FAKE_CURRENCY, pol)
    h.check("round_safe tăng → tròn xuống (1480,8 → 1480)", up.after == 1480.0 and up.step_pct == T.step_pct(
        "daily_budget", 1234.0, 1480.0), str(up.after))
    dn = GU.round_safe(_proposal(before=1234.0, after=1234.0 * 0.8, rule=T.RuleId.R5_BUDGET_TRIM),
                       F.FAKE_CURRENCY, pol)
    h.check("round_safe giảm → tròn lên (987,2 → 988)", dn.after == 988.0, str(dn.after))
    t = GU.round_safe(_proposal(T.Field.TARGET_CPA, 4.9, 4.9 * 0.95, T.RuleId.R6_PRESSURE), F.FAKE_CURRENCY, pol)
    h.check("round_safe tCPA nhỏ dùng bước nhỏ (4,655 → 4,66)", abs(t.after - 4.66) < 1e-9, str(t.after))
    noop = GU.round_safe(_proposal(T.Field.TARGET_CPA, 9.5, 9.53, T.RuleId.R5_SCALE_BID), F.FAKE_CURRENCY, pol)
    h.check("round_safe không đổi chiều (9,53 → 9,5 = no-op)", noop.after == 9.5 and
            noop.direction is T.Direction.NONE, str(noop.after))
    act, g = build(_set("p", noop))
    h.check("G26 chặn no-op sau làm tròn", not GU.g26_rounding(act, g).passed)
    h.raises("round_safe tiền tệ chưa khai → ConfigError", T.ConfigError, GU.round_safe, _proposal(), "QQQ", pol)
    # thuộc tính: không bao giờ vượt giá trị thô, không đổi chiều, idempotent, G26 nhận
    rng = random.Random(11)
    bad = []
    for _ in range(4000):
        f = rng.choice([T.Field.DAILY_BUDGET, T.Field.TARGET_CPA])
        before = round(rng.uniform(0.5, 5000.0), rng.choice([0, 1, 2, 3]))
        k = rng.uniform(-0.5, 0.5)
        raw = before * (1 + k)
        if raw <= 0:
            continue
        r = GU.round_safe(_proposal(f, before, raw, T.RuleId.R5_SCALE_BID), F.FAKE_CURRENCY, pol)
        if raw > before and not (before <= r.after <= raw + 1e-9):
            bad.append(("tăng", f.value, before, raw, r.after))
        if raw < before and not (raw - 1e-9 <= r.after <= before):
            bad.append(("giảm", f.value, before, raw, r.after))
        again = GU.round_safe(r, F.FAKE_CURRENCY, pol)
        if again.after != r.after:
            bad.append(("không idempotent", f.value, before, raw, r.after, again.after))
    h.check("round_safe: 4000 ca ngẫu nhiên không vượt giá trị thô / không đổi chiều / idempotent", not bad,
            str(bad[:3]))
    # làm tròn rồi kiểm lại trần: +20% của 1234 làm tròn vẫn ≤ trần AUTO
    act, g = build(_set("p", dataclasses.replace(up, campaign_id=CID)))
    h.check("sau round_safe G26 nhận giá trị", GU.g26_rounding(act, g).passed, GU.g26_rounding(act, g).reason)


def _magnitude_cases(h: Harness) -> None:
    act, g = build(_set("p", _proposal(T.Field.TARGET_CPA, 9.0, 9000000.0, T.RuleId.R5_SCALE_BID)))
    h.check("G20 tCPA ở đơn vị micros → BLOCK", not GU.g20_magnitude(act, g).passed)
    act, g = build(lambda fx: setattr(fx.metrics["502"], "cpi28", None) or setattr(
        fx, "p", _proposal(T.Field.TARGET_CPA, 9.0, 8.55, T.RuleId.R6_PRESSURE)))
    h.check("G20 thiếu CPI28 → BLOCK", not GU.g20_magnitude(act, g).passed)
    act, g = build(_set("ledger.last_approver_activity", None))
    h.check("G21 chưa từng có người duyệt tương tác → AUTO tăng BLOCK", not GU.g21_dead_man(act, g).passed)
    act, g = build(_m(_set("ledger.last_approver_activity", None),
                      _set("p", _proposal(before=250.0, after=225.0, rule=T.RuleId.R5_BUDGET_TRIM))))
    h.check("G21 dead-man không chặn AUTO giảm", GU.g21_dead_man(act, g).passed)


def _agnostic(h: Harness) -> None:
    src = Path(GU.__file__).read_text(encoding="utf-8")
    leaks = [x for x in (F.FAKE_CODE + "_", F.FAKE_ACCOUNT, F.FAKE_APP, F.FAKE_CURRENCY,
                         F.SAMPLE_POLICY["global"]["runner_host"]) if x in src]
    h.check("guards.py không chứa giá trị riêng (mã giả, tài khoản, app, tiền tệ, máy)", not leaks, str(leaks))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("guards")
    with F.no_network():
        for name, fn in [("truth", _truth_table), ("read_errors", _read_errors), ("evaluate", _evaluate_semantics),
                         ("kill", _kill_sources), ("mode", _mode_cases), ("runner", _runner_cases),
                         ("worktree", _worktree_helper), ("shared_caps", _shared_caps), ("selfcheck", _selfcheck_cases), ("scope", _scope_cases),
                         ("integrity", _integrity_learning), ("human", _human_cases), ("cooldown", _cooldown_cases),
                         ("caps", _caps_cases), ("absolute", _absolute_cases), ("rate", _rate_cases),
                         ("quality", _quality_cases), ("time", _time_cases), ("approval", _approval_cases),
                         ("wal", _wal_cases), ("oscillation", _oscillation_cases), ("rounding", _rounding_cases),
                         ("magnitude", _magnitude_cases), ("agnostic", _agnostic), ("restore", _restore_case)]:
            h.guarded(f"khối {name}", lambda fn=fn: fn(h))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    with tempfile.TemporaryDirectory(prefix="uac_guards_") as d:
        res = run(Path(d))
    for f in res.failures:
        print(f"  ✗ {f}")
    print(f"guards {res.passed}/{res.total} {'ĐẠT' if res.passed == res.total else 'TRƯỢT'}")
    sys.exit(0 if res.passed == res.total and res.total else 1)
