"""Selftest nhóm `decide` — chủ: decide (diagnose.py, policy.py, classify.py).

Hợp đồng: contract.md §6. Phủ: mỗi luật R0–R9 một fixture; tính chất "tCPA không bao giờ tự bằng KPI";
"không đề xuất nào vượt trần cứng sau làm tròn"; "thang ép chỉ dừng ở ngưỡng BIÊN/HOÀN"; mỗi camp ≤ 1 đề xuất
ghi/lượt; D01–D18 mỗi mã một fixture; regime + dải trễ; phân lớp §5 theo vượt chi luỹ kế; iOS / sản phẩm không
GA4 / lần chạm đầu → T1; tCPA > 1,2 × KPI → FORBIDDEN; kịch bản tổng hợp "nhân đôi tCPA" → FORBIDDEN;
initial_state theo chế độ (SHADOW → SHADOW_ONLY).

Chạy riêng (offline, vài giây):
    python scripts/uac_autopilot/_selftests/selftest_decide.py
Mọi giá trị là GIẢ (sản phẩm ZZ, ô M1/M2, tiền tệ XYZ của fakes) — dựng tay, không đọc dữ liệu thật.
"""
from __future__ import annotations

import copy
import math
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import fakes as Fk  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

AS_OF = Fk.FAKE_AS_OF
KPI = 10.0
CELL1, CELL2 = Fk.CELL_M1, Fk.CELL_M2
CELL_IOS = "M3|ios|install"
R = T.RuleId
A = T.ActionClass
F = T.Field


# ----------------------------------------------------------------------------- dựng đầu vào bằng tay
def _policy() -> T.PolicyBundle:
    return T.PolicyBundle(product=Fk.FAKE_CODE, global_=copy.deepcopy(Fk.SAMPLE_POLICY["global"]),
                          params=copy.deepcopy(Fk.SAMPLE_POLICY["_default"]), sha="selftest")


def _control(*, ios: bool = False, ncqp: str = "T1") -> T.ControlFile:
    d = Fk.sample_control()
    if ios:
        d["cells"].append({"cell": CELL_IOS, "market": "M3", "platform": "ios", "objective": "install",
                           "cpi_definition": "google_install_conversions", "multi_country": False,
                           "countries": ["M3"], "plan": [{"month": "2026-11", "kpi_cpi": KPI,
                                                          "monthly_budget": 30000.0}],
                           "tcpa_floor": None, "pre_autopilot_cpi": 9.0, "owner_handle": "ZzLead1"})
        d["campaigns"].append({"campaign_id": "504", "customer_id": Fk.FAKE_ACCOUNT, "app_id": Fk.FAKE_APP_IOS,
                               "cell": CELL_IOS, "allowed_levers": ["daily_budget", "target_cpa", "status"],
                               "mode": "SHADOW", "owner_handle": "ZzLead1", "name_hint": "ios", "replaces": [],
                               "pre_autopilot": {"cpi28": 9.0}})
    cells = {}
    for c in d["cells"]:
        cells[c["cell"]] = T.Cell(cell=c["cell"], market=c["market"], platform=T.Platform(c["platform"]),
                                  objective=c["objective"], cpi_definition=c["cpi_definition"],
                                  multi_country=c["multi_country"], countries=list(c["countries"]),
                                  plan=[T.PlanMonth(**pm) for pm in c["plan"]], tcpa_floor=c["tcpa_floor"],
                                  pre_autopilot_cpi=c["pre_autopilot_cpi"], owner_handle=c["owner_handle"])
    camps = {}
    for c in d["campaigns"]:
        camps[c["campaign_id"]] = T.ManagedCampaign(
            campaign_id=c["campaign_id"], customer_id=c["customer_id"], app_id=c["app_id"], cell=c["cell"],
            allowed_levers=[T.Field(x) for x in c["allowed_levers"]], mode=T.Mode(c["mode"]),
            owner_handle=c["owner_handle"], name_hint=c["name_hint"], replaces=list(c["replaces"]),
            pre_autopilot=dict(c["pre_autopilot"]))
    return T.ControlFile(product=Fk.FAKE_CODE, mode=T.Mode(d["mode"]), currency=d["currency"],
                         time_zone=d["time_zone"], accounts=[a["customer_id"] for a in d["accounts"]], cells=cells,
                         campaigns=camps, approver_tiers=d["approver_tiers"], recipients=d["recipients"],
                         no_campaign_quality_policy=ncqp)


def _ctx(level: T.QualityLevel = T.QualityLevel.CAMPAIGN) -> T.ProductCtx:
    return T.ProductCtx(code=Fk.FAKE_CODE, name="Synthetic ZZ", accounts=[Fk.FAKE_ACCOUNT],
                        app_ids={Fk.FAKE_APP: T.Platform.ANDROID, Fk.FAKE_APP_IOS: T.Platform.IOS},
                        autopilot_enabled=True, quality_level=level)


def M(cid: str = "501", *, cell: str = CELL1, cpi7: float = 9.0, cpi14: Optional[float] = None,
      lo: Optional[float] = None, hi: Optional[float] = None, tcpa: Optional[float] = 9.5, budget: float = 1500.0,
      u7: float = 0.7, ipd: float = 100.0, conv7: Optional[float] = None,
      binding: T.BindingState = T.BindingState.MIDDLE, limited: bool = False, learning: bool = False,
      learning_days: int = 0, mcpi: Optional[T.MCPI] = None, eps: float = 2.0, cpr3: Optional[float] = None,
      extra: Optional[dict] = None, spend_avg7: Optional[float] = None) -> T.CampaignMetrics:
    c14 = cpi7 if cpi14 is None else cpi14
    spend = budget * u7 if spend_avg7 is None else spend_avg7
    return T.CampaignMetrics(
        campaign_id=cid, cell=cell, as_of=AS_OF, window_end=AS_OF - timedelta(days=2), spend7=spend * 7,
        spend14=spend * 14, installs7=ipd * 7, installs14=ipd * 14, conv7=ipd * 7 if conv7 is None else conv7,
        cpi7=T.CI(cpi7, cpi7 * 0.95 if lo is None else lo, cpi7 * 1.05 if hi is None else hi),
        cpi14=T.CI(c14, c14 * 0.96, c14 * 1.04), cpi28=c14, phi=1.5, installs_per_day=ipd, tcpa=tcpa,
        budget=budget, spend_avg7=spend, u7=u7, binding_b=(c14 / tcpa) if tcpa else None, binding=binding,
        budget_state=T.BudgetState.LIMITED if limited else T.BudgetState.NOT_LIMITED, learning=learning,
        learning_days=learning_days, expected_spend=spend, mcpi=mcpi, cpr3=cpr3, eps_hat=eps,
        eps_source="prior", mde_rel=None, extra=dict(extra or {}))


def CM(cell: str = CELL1, *, kpi: Optional[float] = KPI, mb: float = 60000.0, elapsed: int = 5, dim: int = 30,
       envelope: float = 2000.0, expected: float = 1800.0, b: Optional[float] = None, pace: float = 1.05,
       cpi_mtd: float = 8.5, lo80: Optional[float] = None, hi80: Optional[float] = None,
       proj: Optional[float] = 50000.0, valid: bool = True) -> T.CellMetrics:
    return T.CellMetrics(cell=cell, month="2026-11", kpi_cpi=kpi, monthly_budget=mb, spend_mtd=mb * elapsed / dim,
                         installs_mtd=1000.0, cpi_mtd=cpi_mtd, days_elapsed=elapsed, days_in_month=dim,
                         envelope_day=envelope, expected_spend_day=expected, unmanaged_load=0.0,
                         b_ratio=expected / envelope if b is None else b, pace=pace,
                         cpi7_lo80=lo80 if lo80 is not None else cpi_mtd * 0.9,
                         cpi14_hi80=hi80 if hi80 is not None else cpi_mtd * 1.1, projected_month_spend=proj,
                         valid=valid, invalid_reason="" if valid else "thiếu plan")


def Q(cid: Optional[str] = "501", state: T.QualityState = T.QualityState.GREEN, *,
      cause: T.QualityCause = T.QualityCause.NONE, level: T.QualityLevel = T.QualityLevel.CAMPAIGN,
      metrics: Optional[dict] = None, cell: str = CELL1) -> T.QualityVerdict:
    return T.QualityVerdict(campaign_id=cid, cell=cell, level=level, state=state, cause=cause,
                            metrics=dict(metrics or {}), n=2000)


def FL(code: str, cid: Optional[str] = "501", cell: Optional[str] = None, **detail: Any) -> T.Flag:
    return T.Flag(code=T.DiagCode(code), p=T.Priority.P2, where=f"camp {cid}", flag=code, detail=detail,
                  campaign_id=cid, cell=cell)


def OK_INTEGRITY() -> T.IntegrityResult:
    return T.IntegrityResult(product=Fk.FAKE_CODE, as_of=AS_OF, passed=True, checks=[],
                             allowed_directions=[T.Direction.UP, T.Direction.DOWN])


def _ts(days_ago: int) -> str:
    return datetime.combine(AS_OF - timedelta(days=days_ago), datetime.min.time(),
                            tzinfo=timezone.utc).replace(hour=3).isoformat()


def CR(cid: str, field_: F, before: Any, after: Any, days_ago: int, *, rule: Optional[R] = None,
       aid: Optional[str] = None, rollback: bool = False, actor: str = "bot") -> T.ChangeRecord:
    return T.ChangeRecord(ts=_ts(days_ago), campaign_id=cid, field=field_, before=before, after=after,
                          actor_kind=actor, rule_id=rule.value if rule else None, action_id=aid, is_rollback=rollback)


def ACT(aid: str, cid: str, field_: Optional[F], before: Any, after: Any, *, rule: R, state: T.ActionState,
        days_ago: int, evidence: Optional[dict] = None, quality: Optional[T.QualityState] = None,
        cell: str = CELL1) -> T.Action:
    p = T.Proposal(product=Fk.FAKE_CODE, customer_id=Fk.FAKE_ACCOUNT, campaign_id=cid, app_id=Fk.FAKE_APP,
                   cell=cell, rule_id=rule, field=field_, before=before, after=after,
                   step_pct=T.step_pct(field_, before, after) if field_ else None,
                   direction=T.direction_of(field_, before, after) if field_ else T.Direction.NONE,
                   currency=Fk.FAKE_CURRENCY, evidence=dict(evidence or {}), expectation=None,
                   rollback_condition=None, review_date=None, quality_state=quality)
    return T.Action(action_id=aid, proposal=p, classification=T.Classification(A.AUTO), state=state,
                    run_id="ZZ-run", created_at=_ts(days_ago), executed_at=_ts(days_ago))


def touched(*cids: str) -> T.LedgerState:
    """Sổ có một lần chạm cũ (60 ngày trước, ngoài mọi cửa sổ) cho mỗi camp — để luật 'lần chạm đầu' không che."""
    lg = T.LedgerState(product=Fk.FAKE_CODE)
    for cid in cids or ("501", "502", "503", "504"):
        lg.changes.append(CR(cid, F.DAILY_BUDGET, 1000.0, 1000.0, 60, rule=R.R3_REPAIR_BUDGET))
    return lg


def DAY(cid: str, d: date, *, cost: float, conv: float, clicks: float = 1000.0, impr: float = 50000.0,
        tcpa: Optional[float] = 9.5, app: str = Fk.FAKE_APP) -> T.CampaignDay:
    return T.CampaignDay(date=d, customer_id=Fk.FAKE_ACCOUNT, campaign_id=cid, campaign_name=f"ZZ_{cid}", app_id=app,
                         platform=T.Platform.ANDROID, cell=CELL1, managed=True, cost=cost, impressions=impr,
                         clicks=clicks, conversions=conv, installs=conv, install_share=1.0, tcpa=tcpa,
                         budget=1500.0, status="ENABLED", primary_status="ELIGIBLE")


def BUNDLE(days=(), network=(), timeline=()) -> T.FactsBundle:
    return T.FactsBundle(product=Fk.FAKE_CODE, as_of=AS_OF, data_through=AS_OF - timedelta(days=1),
                         account_tz=Fk.FAKE_TZ, currency=Fk.FAKE_CURRENCY, days=list(days), network=list(network),
                         conv_actions=[], settings_latest={}, settings_snapshot_date=None, timeline=list(timeline),
                         change_events=[], lineage={}, coverage={}, sources={})


def NET(cid: str, d: date, net: str, *, cost: float, impr: float, clicks: float, conv: float) -> T.NetworkDay:
    return T.NetworkDay(date=d, campaign_id=cid, network=net, cost=cost, impressions=impr, clicks=clicks,
                        conversions=conv, installs=conv)


# ----------------------------------------------------------------------------- chạy plan_campaign / classify
class _Kit:
    def __init__(self) -> None:
        from uac_autopilot import classify as C
        from uac_autopilot import diagnose as D
        from uac_autopilot import policy as P
        self.C, self.D, self.P = C, D, P
        self.pol = _policy()
        self.control = _control()
        self.ctx = _ctx()

    def pc(self, m: T.CampaignMetrics, *, flags=(), q: Any = "G", regime=T.CellRegime.NEUTRAL,
           cellm: Optional[T.CellMetrics] = None, ledger: Optional[T.LedgerState] = None,
           integrity: Optional[T.IntegrityResult] = None, inputs=None, control=None, ctx=None,
           pol=None) -> Optional[T.Proposal]:
        control = control or self.control
        camp = control.campaigns[m.campaign_id]
        qv = Q(m.campaign_id, cell=camp.cell) if q == "G" else q
        return self.P.plan_campaign(camp, ctx=ctx or self.ctx, control=control, policy=pol or self.pol, metrics=m,
                                    cell=cellm or CM(camp.cell), regime=regime, quality=qv, flags=list(flags),
                                    integrity=integrity or OK_INTEGRITY(),
                                    ledger=ledger if ledger is not None else touched(), as_of=AS_OF, inputs=inputs)

    def cls(self, p: T.Proposal, *, cells=None, quality=None, ledger=None, control=None, ctx=None) -> T.Classification:
        cells = cells or {CELL1: CM(CELL1), CELL2: CM(CELL2, mb=15000.0, proj=12000.0), CELL_IOS: CM(CELL_IOS)}
        quality = quality if quality is not None else {p.campaign_id: Q(p.campaign_id, cell=p.cell or CELL1)}
        return self.C.classify(p, ctx=ctx or self.ctx, control=control or self.control, policy=self.pol,
                               cells=cells, quality=quality, ledger=ledger if ledger is not None else touched(),
                               as_of=AS_OF)

    def prop(self, field_: Optional[F], before: Any, after: Any, *, rule: R = R.MANUAL_ORDER, cid: str = "501",
             cell: str = CELL1, app: str = Fk.FAKE_APP, evidence: Optional[dict] = None,
             currency: str = Fk.FAKE_CURRENCY) -> T.Proposal:
        d = T.direction_of(field_, before, after) if field_ else T.Direction.NONE
        return T.Proposal(product=Fk.FAKE_CODE, customer_id=Fk.FAKE_ACCOUNT, campaign_id=cid, app_id=app, cell=cell,
                          rule_id=rule, field=field_, before=before, after=after,
                          step_pct=T.step_pct(field_, before, after) if field_ else None, direction=d,
                          currency=currency, evidence=dict(evidence or {"spend_avg7": 1000.0}), expectation=None,
                          rollback_condition=None, review_date=None, is_increase=d is T.Direction.UP)


def _rid(p: Optional[T.Proposal]) -> Optional[str]:
    return p.rule_id.value if p is not None else None


def _full(p: Optional[T.Proposal]) -> bool:
    return (p is not None and bool(p.evidence) and p.expectation is not None and p.rollback_condition is not None
            and bool(p.review_date))


# ----------------------------------------------------------------------------- diagnose
def _diagnose(h: Harness, k: _Kit) -> None:
    D = k.D
    d1 = AS_OF - timedelta(days=1)
    cells = {CELL1: CM(CELL1, pace=0.8, cpi_mtd=8.0), CELL2: CM(CELL2, mb=15000.0)}

    def run(metrics, *, quality=None, bundle=None, cells_=None):
        return D.diagnose(k.ctx, k.control, k.pol, bundle or BUNDLE(), metrics, cells_ or cells, quality or {},
                          OK_INTEGRITY(), T.LedgerState(product="ZZ"), as_of=AS_OF)

    def codes(fl, cid="501"):
        return {f.code.value for f in fl if f.campaign_id == cid}

    calm = M(cpi7=8.0, tcpa=8.5, budget=1000.0)
    base = codes(run({"501": calm}, cells_={CELL1: CM(CELL1)}))
    h.check("D: camp ổn định không có cờ nặng", not (base & {"D04", "D05", "D08", "D09", "D16"}), str(base))
    h.check("D01 giới hạn ngân sách", "D01" in codes(run({"501": M(limited=True)})))
    h.check("D02 target ràng buộc", "D02" in codes(run({"501": M(binding=T.BindingState.BINDING)})))
    h.check("D03 slack", "D03" in codes(run({"501": M(binding=T.BindingState.SLACK)})))
    h.check("D04 CPI vượt KPI", "D04" in codes(run({"501": M(cpi7=12.5, lo=12.0, cpi14=11.5, tcpa=12.0)})))
    h.check("D04 không bật khi CPI14 chưa vượt", "D04" not in codes(run({"501": M(cpi7=12.5, lo=12.0, cpi14=10.5,
                                                                              tcpa=12.0)})))
    fl05 = run({"501": M(cpi7=10.0, lo=9.0, tcpa=8.0)})
    h.check("D05 CPI vượt target (CI không chứa 1)", "D05" in codes(fl05))
    h.check("D06 tCPA lệch > 20%", "D06" in codes(fl05))
    h.check("D07 learning", "D07" in codes(run({"501": M(learning=True, learning_days=3)})))
    fl18 = codes(run({"501": M(learning=True, learning_days=20)}))
    h.check("D18 kẹt learning > 14 ngày", "D18" in fl18 and "D07" in fl18)
    b08 = BUNDLE(days=[DAY("501", d1, cost=50.0, conv=0.0), DAY("502", d1, cost=200.0, conv=25.0)])
    f08 = [f for f in run({"501": M()}, bundle=b08) if f.code.value == "D08"]
    h.check("D08 chi mà 0 conversion", bool(f08) and f08[0].p is T.Priority.P1, str(f08))
    b08b = BUNDLE(days=b08.days + [DAY("501", AS_OF, cost=10.0, conv=2.0)])
    h.check("D08 không bật khi live hôm nay có conversion", "D08" not in codes(run({"501": M()}, bundle=b08b)))
    b08c = BUNDLE(days=[DAY("501", d1, cost=50.0, conv=0.0), DAY("502", d1, cost=200.0, conv=0.0)])
    h.check("D08 không bật khi cả app 0 conversion (việc của cổng toàn vẹn)",
            "D08" not in codes(run({"501": M()}, bundle=b08c)))
    h.check("D09 chất lượng VÀNG", "D09" in codes(run({"501": M()}, quality={"501": Q(state=T.QualityState.AMBER)})))
    h.check("D10 traffic rác", "D10" in codes(run({"501": M()}, quality={"501": Q(metrics={
        "onboarding": {"p": 0.2, "median": 0.5}})})))
    end = AS_OF - timedelta(days=2)
    net11 = []
    for i in range(28):
        d = end - timedelta(days=i)
        post = i < 14
        net11.append(NET("501", d, "SEARCH", cost=100.0, impr=10000.0, clicks=300.0, conv=7.0 if post else 10.0))
    h.check("D11 creative mỏi", "D11" in codes(run({"501": M()}, bundle=BUNDLE(network=net11))))
    net14 = []
    for i in range(28):
        d = end - timedelta(days=i)
        post = i < 14
        net14.append(NET("501", d, "SEARCH", cost=50.0 if post else 80.0, impr=10000.0, clicks=300.0, conv=9.0))
        net14.append(NET("501", d, "YOUTUBE_WATCH", cost=50.0 if post else 20.0, impr=10000.0, clicks=300.0,
                         conv=1.0 if post else 3.0))
    h.check("D14 network trôi sang YouTube/Display khi CVR giảm",
            "D14" in codes(run({"501": M()}, bundle=BUNDLE(network=net14))))
    assets = [{"asset_id": "a1", "field_type": "HEADLINE", "impressions": 40000, "installs": 10},
              {"asset_id": "a2", "field_type": "HEADLINE", "impressions": 40000, "installs": 80},
              {"asset_id": "a3", "field_type": "HEADLINE", "impressions": 40000, "installs": 90}]
    h.check("D12 asset yếu", "D12" in codes(run({"501": M(extra={"assets": assets})})))
    geo = [{"country": "M1", "cost": 900.0, "installs": 100}, {"country": "Q9", "cost": 100.0, "installs": 5}]
    h.check("D13 geo lệch (chi ngoài nước mục tiêu > 5%)", "D13" in codes(run({"501": M(extra={"geo": geo})})))
    # hồi quy F01: run.analyze gắn khối của facts.load_geo (dict), không phải danh sách dòng — không được sập
    blk = {"spend": 1000.0, "offgeo_spend": 100.0, "unknown_spend": 0.0, "countries": {"M1": 900.0, "Q9": 100.0},
           "offgeo_share": 0.1}
    try:
        got = codes(run({"501": M(extra={"geo": blk})}))
        h.check("D13 nhận khối load_geo (dict) — lệch geo vẫn bắt", "D13" in got, str(got))
    except Exception as exc:  # noqa: BLE001
        h.check("D13 nhận khối load_geo (dict) — lệch geo vẫn bắt", False, f"{type(exc).__name__}: {exc}")
    ok_blk = {"spend": 1000.0, "offgeo_spend": 0.0, "unknown_spend": 200.0, "countries": {"M1": 800.0},
              "offgeo_share": 0.0}
    h.check("D13 khối load_geo: chi chưa tra được nước không tính là lệch",
            "D13" not in codes(run({"501": M(extra={"geo": ok_blk})})))
    h.check("D15 thiếu ngân sách (< 50 × tCPA)", "D15" in codes(run({"501": M(budget=300.0)})))
    tl = [T.SettingChange(ts=datetime.combine(AS_OF - timedelta(days=3), datetime.min.time(), tzinfo=timezone.utc),
                          campaign_id="501", field="target_cpa", before=9.0, after=9.5, source="change_event",
                          actor_kind="human", client_type="GOOGLE_ADS_WEB_CLIENT")]
    h.check("D16 có sửa từ ngoài", "D16" in codes(run({"501": M()}, bundle=BUNDLE(timeline=tl))))
    f17 = [f for f in run({"501": M()}) if f.code.value == "D17"]
    h.check("D17 volume chậm kế hoạch (cờ cấp ô)", bool(f17) and f17[0].cell == CELL1 and f17[0].campaign_id is None)
    allf = run({"501": M(learning=True, learning_days=20, limited=True)})
    shape = all(isinstance(f.where, str) and isinstance(f.flag, str) and isinstance(f.detail, dict) for f in allf)
    h.check("cờ có hình {p, where, flag, detail}", shape and all(f.p in T.Priority for f in allf))
    by = D.flags_by_campaign(allf)
    h.check("flags_by_campaign gom theo camp + 'cell:<ô>'", "501" in by and f"cell:{CELL1}" in by)
    # LMDI: cpm + ctr + cvr + mix = ΔlnCPI
    pre = [NET("501", end - timedelta(days=8), "SEARCH", cost=100, impr=10000, clicks=300, conv=10),
           NET("501", end - timedelta(days=8), "YOUTUBE", cost=50, impr=20000, clicks=100, conv=3)]
    post = [NET("501", end, "SEARCH", cost=120, impr=11000, clicks=290, conv=9),
            NET("501", end, "YOUTUBE", cost=80, impr=25000, clicks=120, conv=3),
            NET("501", end, "CONTENT", cost=20, impr=9000, clicks=40, conv=1)]
    lm = D.lmdi_cpi(pre, post)
    tot = lm["cpm"] + lm["ctr"] + lm["cvr"] + lm["mix"]
    obs = math.log((220 / 13) / (150 / 13))
    h.check("LMDI cộng khớp ΔlnCPI", abs(tot - lm["total"]) < 1e-5 and abs(lm["total"] - obs) < 1e-5,
            f"{tot} vs {lm['total']} vs {obs}")
    h.check("LMDI có phân rã theo network", set(lm["by_network"]) == {"SEARCH", "YOUTUBE", "CONTENT"})


# ----------------------------------------------------------------------------- policy: regime, sàn, R0
def _regime_floor_r0(h: Harness, k: _Kit) -> None:
    P = k.P
    reg = lambda b, prev=None, **kw: P.cell_regime(CM(b=b, **kw), prev, k.pol)  # noqa: E731
    h.check("regime B < 0,85 → SCALE", reg(0.80) is T.CellRegime.SCALE)
    h.check("regime 0,85 ≤ B < 0,95 → NEUTRAL", reg(0.90) is T.CellRegime.NEUTRAL)
    h.check("regime B ≥ 0,95 → CPI_DOWN", reg(1.00) is T.CellRegime.CPI_DOWN)
    h.check("dải trễ: đang SCALE, B 0,86 vẫn SCALE", reg(0.86, T.CellRegime.SCALE) is T.CellRegime.SCALE)
    h.check("dải trễ: đang CPI_DOWN, B 0,93 vẫn CPI_DOWN", reg(0.93, T.CellRegime.CPI_DOWN) is T.CellRegime.CPI_DOWN)
    h.check("dải trễ: NEUTRAL mà B 0,86 không vào SCALE", reg(0.86, T.CellRegime.NEUTRAL) is T.CellRegime.NEUTRAL)
    h.check("REPAIR đè khi CPI7_lo80 ô > KPI", reg(0.5, lo80=10.5) is T.CellRegime.REPAIR)
    # hồi quy F15: ô đã chi chạm trần tháng (phong bì 0, B None) → CPI_DOWN, không về NEUTRAL
    spent = CM()
    spent.envelope_day, spent.b_ratio = 0.0, None
    h.check("phong bì 0 (hết trần) → CPI_DOWN", P.cell_regime(spent, None, k.pol) is T.CellRegime.CPI_DOWN)
    h.check("phong bì 0 khi đang CPI_DOWN → giữ CPI_DOWN",
            P.cell_regime(spent, T.CellRegime.CPI_DOWN, k.pol) is T.CellRegime.CPI_DOWN)
    h.check("dải trễ khi VÀO: NEUTRAL, B 0,84 chưa vào SCALE", reg(0.84, T.CellRegime.NEUTRAL) is T.CellRegime.NEUTRAL)
    cell = k.control.cells[CELL1]
    pm = cell.month_plan("2026-11")
    camp = k.control.campaigns["501"]
    h.check("sàn = max(0,5×KPI, 0,8×CPI trước autopilot)", abs(P.tcpa_floor(cell, pm, camp, None, k.pol) - 7.2) < 1e-9)
    mem = T.CampaignMemory("501", floor_memory=8.0, floor_memory_until=(AS_OF + timedelta(days=5)).isoformat())
    h.check("sàn nhớ còn hạn được tính", abs(P.tcpa_floor(cell, pm, camp, mem, k.pol, as_of=AS_OF) - 8.0) < 1e-9)
    mem2 = T.CampaignMemory("501", floor_memory=8.0, floor_memory_until=(AS_OF - timedelta(days=1)).isoformat())
    h.check("sàn nhớ hết hạn bị bỏ", abs(P.tcpa_floor(cell, pm, camp, mem2, k.pol, as_of=AS_OF) - 7.2) < 1e-9)
    fr = lambda **kw: P.freeze_reasons(camp, kw.pop("m", M()), kw.pop("integ", OK_INTEGRITY()),  # noqa: E731
                                       kw.pop("ledger", touched()), kw.pop("win", []), kw.pop("labels", []),
                                       as_of=AS_OF, policy=k.pol, **kw)
    bad = T.IntegrityResult(product="ZZ", as_of=AS_OF, passed=False, checks=[], allowed_directions=[T.Direction.DOWN])
    h.check("R0: trượt cổng toàn vẹn", any("toàn vẹn" in r for r in fr(integ=bad)))
    h.check("R0: nhãn claude-hold", any("claude-hold" in r for r in fr(labels=["claude-hold"])))
    h.check("R0: learning", any("learning" in r for r in fr(m=M(learning=True, learning_days=3))))
    h.check("R0: trạng thái ngoài danh sách", any("PAUSED" in r for r in fr(status="PAUSED")))
    win = [T.FreezeWindow(AS_OF - timedelta(days=1), AS_OF + timedelta(days=1), "M1", "mùa giả")]
    h.check("R0: lịch đóng băng", any("đóng băng" in r for r in fr(win=win)))
    lg = touched()
    lg.human_owned["501|target_cpa"] = _ts(2)
    h.check("R0: HUMAN_OWNED", any("HUMAN_OWNED" in r for r in fr(ledger=lg)))
    lg2 = touched()
    lg2.rule_disabled_until["501|R6_PRESSURE"] = (AS_OF + timedelta(days=9)).isoformat()
    h.check("R0: luật bị tắt do người sửa ngược", any("bị tắt" in r for r in fr(ledger=lg2)))
    lg3 = touched()
    lg3.changes.append(CR("501", F.DAILY_BUDGET, 1000.0, 900.0, 2, rule=R.R3_REPAIR_BUDGET))
    h.check("R0: cooldown", any("cooldown" in r for r in fr(ledger=lg3)))
    h.check("R0: camp sạch không đóng băng", fr() == [])
    # R0 đóng băng thật sự chặn luật: claude-hold chặn cả phanh; learning vẫn cho phanh
    fi_hold = P._freeze_info(camp, M(), OK_INTEGRITY(), touched(), [], ["claude-hold"], as_of=AS_OF, policy=k.pol)
    fi_learn = P._freeze_info(camp, M(learning=True), OK_INTEGRITY(), touched(), [], [], as_of=AS_OF, policy=k.pol)
    fl08 = [FL("D08", live_zero=None)]
    p_hold = k.pc(M(u7=0.6), flags=fl08, inputs=P.CampaignInputs(freeze=fi_hold))
    p_learn = k.pc(M(u7=0.6, learning=True), flags=fl08, inputs=P.CampaignInputs(freeze=fi_learn))
    h.check("R0: claude-hold chặn cả phanh", p_hold is None)
    h.check("R0: learning vẫn cho phanh (giảm)", _rid(p_learn) == "R1_BRAKE")
    p_learn6 = k.pc(M(ipd=400, binding=T.BindingState.BINDING, tcpa=9.0, cpi7=8.6, learning=True),
                    regime=T.CellRegime.CPI_DOWN, inputs=P.CampaignInputs(freeze=fi_learn))
    h.check("R0: learning chặn ép giá", p_learn6 is None)


# ----------------------------------------------------------------------------- policy: R1–R6
def _rules(h: Harness, k: _Kit) -> None:
    P = k.P
    # R1 phanh
    p = k.pc(M(u7=0.6), flags=[FL("D08", live_zero=None)])
    h.check("R1 phanh khi D08", _rid(p) == "R1_BRAKE" and p.after == 750.0, str(p and p.after))
    h.check("R1 phanh không vượt trần cứng bước 50%", p is not None and p.after >= 1500.0 * 0.5 - 1e-9)
    h.check("đề xuất đủ evidence/expectation/review_date/rollback_condition", _full(p))
    p = k.pc(M(u7=0.6, budget=3000.0, tcpa=200.0), flags=[FL("D08")])
    h.check("R1 phanh không xuống dưới 10 × tCPA", p is None or p.after >= 2000.0 - 1e-9, str(p and p.after))
    # R1 khôi phục
    lg = touched()
    lg.changes.append(CR("501", F.DAILY_BUDGET, 1500.0, 750.0, 4, rule=R.R1_BRAKE, aid="GA-ZZ-20261102-01"))
    lg.actions["GA-ZZ-20261102-01"] = ACT("GA-ZZ-20261102-01", "501", F.DAILY_BUDGET, 1500.0, 750.0,
                                          rule=R.R1_BRAKE, state=T.ActionState.EXECUTED, days_ago=4,
                                          evidence={"cpi14": 9.0, "cvr14": 0.10})
    days = [DAY("501", AS_OF - timedelta(days=i), cost=720.0, conv=80.0, clicks=800.0) for i in (1, 2, 3)]
    p = k.pc(M(budget=750.0, u7=0.95), ledger=lg, inputs=P.CampaignInputs(days=days))
    h.check("R1 khôi phục sau 2 ngày ổn định (từng bước trong trần cứng)",
            _rid(p) == "R1_RESTORE" and abs(p.after - 1120.0) < 1e-6 and p.parent_id == "GA-ZZ-20261102-01",
            str(p and (p.rule_id, p.after)))
    bad_days = [DAY("501", AS_OF - timedelta(days=i), cost=720.0, conv=0.0 if i == 1 else 80.0, clicks=800.0)
                for i in (1, 2, 3)]
    h.check("R1 không khôi phục khi còn ngày 0 conversion",
            _rid(k.pc(M(budget=750.0, u7=0.95), ledger=lg, inputs=P.CampaignInputs(days=bad_days))) != "R1_RESTORE")
    # R2 chất lượng
    lg = touched()
    lg.changes.append(CR("501", F.DAILY_BUDGET, 1000.0, 1200.0, 3, rule=R.R4_SCALE_BUDGET, aid="GA-ZZ-20261103-01"))
    lg.actions["GA-ZZ-20261103-01"] = ACT("GA-ZZ-20261103-01", "501", F.DAILY_BUDGET, 1000.0, 1200.0,
                                          rule=R.R4_SCALE_BUDGET, state=T.ActionState.EXECUTED, days_ago=3)
    red = Q(state=T.QualityState.RED, cause=T.QualityCause.TRAFFIC_QUALITY, metrics={"cpr3": {"rel": 0.2}})
    p = k.pc(M(budget=1200.0), q=red, ledger=lg)
    h.check("R2 ĐỎ traffic + CPR3 xấu → hoàn lần tăng của bot",
            _rid(p) == "R2_QUALITY_ROLLBACK" and p.after == 1000.0 and p.parent_id == "GA-ZZ-20261103-01")
    red_only = Q(state=T.QualityState.RED, cause=T.QualityCause.TRAFFIC_QUALITY)
    h.check("R2 ĐỎ chỉ có retention (không CPR3/rác) → không hoàn",
            _rid(k.pc(M(budget=1200.0), q=red_only, ledger=lg)) != "R2_QUALITY_ROLLBACK")
    amber = Q(state=T.QualityState.AMBER)
    p = k.pc(M(budget=1200.0), q=amber, ledger=lg)
    h.check("R2 VÀNG → hoàn nửa lần tăng", _rid(p) == "R2_QUALITY_HALF_ROLLBACK" and p.after == 1100.0
            and p.fraction == 0.5, str(p and p.after))
    red2 = Q(state=T.QualityState.RED, cause=T.QualityCause.TRAFFIC_QUALITY,
             metrics={"cpr3": {"rel": 0.2}, "red_weeks": 2})
    p = k.pc(M(), q=red2)
    h.check("R2 ĐỎ kéo 2 tuần → đề xuất −20% (T1)", _rid(p) == "R2_QUALITY_CUT" and p.after == 1200.0)
    h.check("R2_QUALITY_CUT phân lớp T1", p is not None and k.cls(p).action_class is A.T1)
    # R3 sửa
    d04 = [FL("D04")]
    p = k.pc(M(cpi7=12.5, cpi14=11.5, tcpa=9.5, u7=0.7), flags=d04)
    h.check("R3 bị target ràng buộc → tCPA −10%", _rid(p) == "R3_REPAIR_TCPA" and abs(p.after - 8.55) < 1e-9)
    p = k.pc(M(cpi7=12.5, cpi14=11.5, tcpa=9.5, u7=0.95), flags=d04)
    h.check("R3 bị ngân sách ràng buộc → −20% trên chi thực",
            _rid(p) == "R3_REPAIR_BUDGET" and abs(p.after - 1500.0 * 0.95 * 0.8) < 1e-6, str(p and p.after))
    p = k.pc(M(cpi7=16.0, cpi14=16.0, tcpa=12.0, u7=0.95), flags=d04)
    h.check("R3 CPI14 > 1,5 × KPI kéo dài → đề xuất tắt", _rid(p) == "R3_PAUSE" and p.after == "PAUSED")
    h.check("R3 cần conv7 ≥ 30", _rid(k.pc(M(cpi7=12.5, cpi14=11.5, u7=0.7, conv7=20), flags=d04)) not in
            ("R3_REPAIR_TCPA", "R3_REPAIR_BUDGET", "R3_PAUSE"))
    # R4 scale ngân sách — đổi theo SPEC v3 §B.3: điều kiện A đếm chi TỪNG NGÀY so ngân sách của chính ngày đó (chuỗi
    # ngày ở CampaignInputs.days, không còn cờ D01 + U7), B so min(tCPA, KPI); +20% khi A mạnh + hi80 ≤ KPI + CPI14 ≤
    # 0,90 × KPI + XANH. Ca đầy đủ B1–B17 ở area budget_v3.
    d01 = [FL("D01")]
    hit = lambda: P.CampaignInputs(days=[DAY("501", AS_OF - timedelta(days=i), cost=1480.0, conv=160.0)  # noqa: E731
                                         for i in range(1, 11)])
    p = k.pc(M(cpi7=8.0, cpi14=8.5, hi=8.4, u7=0.95, limited=True), flags=d01, cellm=CM(proj=50000.0), inputs=hit())
    h.check("R4 v3 +20% trong phong bì (A mạnh 7/7, XANH)", _rid(p) == "R4_SCALE_BUDGET" and abs(p.after - 1800.0) < 1e-6,
            str(p and (p.rule_id, p.after)))
    p = k.pc(M(cpi7=8.0, cpi14=8.5, hi=8.4, u7=0.95, limited=True), flags=d01, cellm=CM(proj=59000.0), inputs=hit())
    h.check("R4 vượt phong bì → SCALE-BEYOND có số vượt", _rid(p) == "R4_SCALE_BEYOND"
            and p.evidence.get("overspend_amount") is not None and p.evidence["overspend_amount"] > 0)
    h.check("R4 v3 không tăng khi thiếu chuỗi ngày (A không chứng minh được — đổi theo SPEC v3 §B.3.1)",
            _rid(k.pc(M(cpi7=8.0, cpi14=8.5, hi=8.4, u7=0.95, limited=True), flags=d01))
            not in ("R4_SCALE_BUDGET", "R4_SCALE_BEYOND", "R4_SCALE_PROPOSE"))
    sat = touched()
    sat.memory["501"] = T.CampaignMemory("501", saturation_until=(AS_OF + timedelta(days=10)).isoformat())
    p = k.pc(M(cpi7=8.0, cpi14=8.5, hi=8.4, limited=True), flags=d01, ledger=sat, inputs=hit(),
             cellm=CM(proj=40000.0))
    h.check("R4 bão hoà → không tự tăng, chỉ R4_SCALE_PROPOSE (T1) — đổi theo SPEC v3 §B.3.7",
            _rid(p) == "R4_SCALE_PROPOSE"
            and k.cls(p, ledger=sat, cells={CELL1: CM(proj=40000.0)}).action_class is A.T1, str(p and p.rule_id))
    h.check("R4 không scale khi chất lượng VÀNG",
            _rid(k.pc(M(cpi7=8.0, cpi14=8.5, hi=8.4, limited=True), flags=d01, q=Q(state=T.QualityState.AMBER),
                      inputs=hit())) not in ("R4_SCALE_BUDGET", "R4_SCALE_BEYOND", "R4_SCALE_PROPOSE"))
    # R5 scale giá + điều kiện trước
    d02 = [FL("D02")]
    p = k.pc(M(cpi7=6.0, tcpa=8.0, u7=0.95), flags=d02)
    h.check("R5 tCPA +10% khi mCPI kỳ vọng ≤ KPI", _rid(p) == "R5_SCALE_BID" and abs(p.after - 8.8) < 1e-9
            and p.evidence.get("mcpi_expected") is not None and p.evidence["mcpi_expected"] <= KPI)
    h.check("R5 không lên khi mCPI kỳ vọng > KPI", k.pc(M(cpi7=7.5, tcpa=8.0, u7=0.95), flags=d02) is None)
    p = k.pc(M(cpi7=6.0, tcpa=8.0, budget=3000.0, u7=0.475), flags=d02)
    # đổi theo SPEC v3 §B.3.7: R5_BUDGET_TRIM sang AUTO (cắt phần ngân sách không tiêu thì không đổi chi)
    h.check("R5 ngân sách > 1,5 × chi thực → kéo ngân sách trước (AUTO)", _rid(p) == "R5_BUDGET_TRIM"
            and p.after < 3000.0 and k.cls(p).action_class is A.AUTO, str(p and k.cls(p)))
    p = k.pc(M(cpi7=6.0, tcpa=8.9, u7=0.95), flags=d02)
    h.check("R5 không vượt trần AUTO 0,90 × KPI", p is None or p.after <= 0.9 * KPI + 1e-9, str(p and p.after))
    # R5b bù volume
    d17 = [FL("D17", cid=None, cell=CELL1)]
    p = k.pc(M(cpi7=8.5, tcpa=8.0, u7=0.95, eps=10.0), flags=d02 + d17)
    h.check("R5b bị target ràng buộc → tCPA +5%", _rid(p) == "R5B_VOLUME_TCPA" and abs(p.after - 8.4) < 1e-9,
            str(p and (p.rule_id, p.after)))
    p = k.pc(M(cpi7=9.0, tcpa=9.5, u7=0.95, limited=True), flags=d01 + d17, cellm=CM(pace=0.9))
    # đổi theo SPEC v3 §B.3.10: R5B_VOLUME_BUDGET bị bỏ (volume chậm mà hết ngân sách đã nằm trong A + B của R4 v3)
    h.check("R5b nhánh ngân sách không còn sinh (R5B_VOLUME_BUDGET)", _rid(p) != "R5B_VOLUME_BUDGET",
            str(p and (p.rule_id, p.after)))
    # R6 ép CPI
    b = T.BindingState.BINDING
    cd = T.CellRegime.CPI_DOWN
    for ipd, step, cls_ in ((400, -5.0, "AUTO"), (100, -7.5, "AUTO"), (20, -10.0, "T1")):
        p = k.pc(M(ipd=ipd, binding=b, tcpa=9.0, cpi7=8.8, cpi14=8.7), regime=cd)
        ok = _rid(p) == "R6_PRESSURE" and abs(p.step_pct - step) < 0.01 and p.evidence.get("tier_class") == cls_
        h.check(f"R6 bậc {ipd} install/ngày → {step}% ({cls_})", ok, str(p and (p.rule_id, p.step_pct)))
        if p is not None:
            h.check(f"R6 bậc {ipd} phân lớp {cls_}", k.cls(p).action_class is A(cls_), str(k.cls(p)))
    h.check("R6 < 15 install/ngày → chỉ theo dõi", k.pc(M(ipd=10, binding=b, tcpa=9.0, cpi7=8.8), regime=cd) is None)
    h.check("R6 không ép ở SCALE (trừ kéo về trần)", k.pc(M(ipd=400, binding=b, tcpa=9.0, cpi7=8.8),
                                                         regime=T.CellRegime.SCALE) is None)
    h.check("R6 nhịp volume < 1 → không ép", k.pc(M(ipd=400, binding=b, tcpa=9.0, cpi7=8.8), regime=cd,
                                                 cellm=CM(pace=0.97, cpi_mtd=8.5)) is None)
    p = k.pc(M(ipd=400, binding=T.BindingState.SLACK, tcpa=9.0, cpi7=7.0, cpi14=7.0), regime=cd)
    h.check("R6 slack → một bước về max(1,05 × CPI14, sàn), tối đa −15%", _rid(p) == "R6_SLACK"
            and abs(p.after - 7.65) < 1e-9, str(p and p.after))
    h.check("R6 slack −15% cần T1", p is not None and k.cls(p).action_class is A.T1)
    p = k.pc(M(ipd=400, tcpa=9.6, cpi7=8.8), regime=T.CellRegime.SCALE)
    h.check("R6 tCPA > 0,90 × KPI → kéo về trần ở mọi chế độ", _rid(p) == "R6_PULL_TO_CAP"
            and p.after <= 0.9 * KPI + 1e-9)
    p = k.pc(M(ipd=400, binding=b, tcpa=7.4, cpi7=7.3, cpi14=7.3), regime=cd)
    h.check("R6 không ép dưới sàn", p is None or p.after >= 7.2 - 1e-9, str(p and p.after))
    # cửa sổ theo dõi mở: không đụng đòn bẩy (trừ phanh)
    lgw = touched()
    lgw.changes.append(CR("501", F.TARGET_CPA, 9.5, 9.0, 3, rule=R.R6_PRESSURE, aid="GA-ZZ-20261103-02"))
    lgw.actions["GA-ZZ-20261103-02"] = ACT("GA-ZZ-20261103-02", "501", F.TARGET_CPA, 9.5, 9.0,
                                           rule=R.R6_PRESSURE, state=T.ActionState.EXECUTED, days_ago=3)
    h.check("cửa sổ theo dõi mở → không ép tiếp",
            k.pc(M(ipd=400, binding=b, tcpa=9.0, cpi7=8.8), regime=cd, ledger=lgw) is None)
    h.check("cửa sổ theo dõi mở → phanh vẫn chạy",
            _rid(k.pc(M(u7=0.6), flags=[FL("D08")], ledger=lgw)) == "R1_BRAKE")
    # chống dao động: R5 ↔ R6 cách 21 ngày
    lgo = touched()
    lgo.changes.append(CR("501", F.TARGET_CPA, 8.0, 7.6, 15, rule=R.R6_PRESSURE))
    h.check("R5 không chạy trong 21 ngày sau R6", k.pc(M(cpi7=6.0, tcpa=7.6, u7=0.95), flags=d02, ledger=lgo) is None)


# ----------------------------------------------------------------------------- policy.plan: R8, R9, phong bì, ratchet, phanh toàn vẹn
def _plan(h: Harness, k: _Kit) -> None:
    P = k.P
    sat = touched()
    sat.memory["501"] = T.CampaignMemory("501", saturation_until=(AS_OF + timedelta(days=10)).isoformat())
    mc_ok = T.MCPI(7.0, 6.0, 8.0, 3.0, True, "control")
    metrics = {"501": M("501", cpi7=6.0, cpi14=6.0, hi=6.3, tcpa=8.0, budget=1000.0, u7=0.95, limited=True,
                       mcpi=mc_ok),
               "502": M("502", cpi7=9.0, cpi14=9.0, tcpa=8.5, budget=1500.0, u7=0.95, limited=True),
               "503": M("503", cell=CELL2, cpi7=9.0, tcpa=None, budget=400.0)}
    cells = {CELL1: CM(CELL1, b=1.0), CELL2: CM(CELL2, mb=15000.0, proj=12000.0)}
    quality = {c: Q(c, cell=metrics[c].cell) for c in metrics}
    flags = [FL("D01", "501"), FL("D01", "502"), FL("D12", "502", weak=[{"asset_id": "x"}]),
             FL("D13", "503", offgeo_spend_share=0.08), FL("D14", "503", content_spend_share_delta_pp=16),
             FL("D15", "503", budget_x_tcpa=40)]
    res = P.plan(k.ctx, k.control, k.pol, BUNDLE(), metrics, cells, quality, flags, OK_INTEGRITY(), sat, [],
                 as_of=AS_OF)
    rules = {(p.campaign_id, p.rule_id.value) for p in res.proposals}
    h.check("R8 dời ngân sách trong ô CPI_DOWN: cắt B, cộng A",
            ("502", "R8_REALLOC_CUT") in rules and ("501", "R8_REALLOC_ADD") in rules, str(rules))
    cut = next((p for p in res.proposals if p.rule_id is R.R8_REALLOC_CUT), None)
    add = next((p for p in res.proposals if p.rule_id is R.R8_REALLOC_ADD), None)
    h.check("R8 tổng chi không đổi (cắt = cộng) và có khoá cặp",
            cut is not None and add is not None and abs((cut.before - cut.after) - (add.after - add.before)) < 1e-6
            and add.evidence.get("r8_pair", {}).get("cut_campaign_id") == "502")
    h.check("R8 phân lớp AUTO cả hai vế", cut is not None and add is not None
            and k.cls(cut).action_class is A.AUTO and k.cls(add).action_class is A.AUTO,
            str(cut and k.cls(cut)) + str(add and k.cls(add)))
    mrules = {(p.campaign_id, p.rule_id.value) for p in res.manual}
    h.check("R9 MANUAL: asset / geo / định dạng / gộp-cấp vốn",
            {("502", "R9_ASSET"), ("503", "R9_GEO"), ("503", "R9_FORMAT"), ("503", "R9_CONSOLIDATE")} <= mrules,
            str(mrules))
    h.check("R9 không có trường ghi + có chữ cho người", all(p.field is None and p.manual_text for p in res.manual))
    h.check("R9 phân lớp MANUAL", all(k.cls(p).action_class is A.MANUAL for p in res.manual))
    h.check("regime gán vào PlanResult + CellMetrics", res.regimes.get(CELL1) is T.CellRegime.CPI_DOWN
            and cells[CELL1].regime is T.CellRegime.CPI_DOWN)
    # mỗi camp ≤ 1 đề xuất ghi/lượt (trừ cặp R8)
    m2 = {"501": M("501", u7=0.6, cpi7=12.5, cpi14=11.5, limited=True), "502": M("502")}
    fl2 = [FL("D08", "501"), FL("D04", "501"), FL("D01", "501")]
    d1 = AS_OF - timedelta(days=1)
    res2 = P.plan(k.ctx, k.control, k.pol, BUNDLE(days=[DAY("501", d1, cost=50, conv=0)]), m2,
                  {CELL1: CM(CELL1), CELL2: CM(CELL2)}, {c: Q(c) for c in m2}, fl2, OK_INTEGRITY(), touched(), [],
                  as_of=AS_OF)
    per = {}
    for p in res2.proposals:
        per[p.campaign_id] = per.get(p.campaign_id, 0) + 1
    h.check("mỗi camp tối đa 1 đề xuất ghi/lượt (luật đầu tiên khớp = phanh)",
            per.get("501") == 1 and _rid(next(p for p in res2.proposals if p.campaign_id == "501")) == "R1_BRAKE")
    # R0 qua plan(): nhãn claude-hold trong snapshot → frozen, không đề xuất
    bh = BUNDLE()
    bh.settings_latest = {"501": {"label_names": "claude-hold", "campaign.status": "ENABLED"}}
    res3 = P.plan(k.ctx, k.control, k.pol, bh, {"501": M("501", u7=0.6)}, {CELL1: CM(CELL1)}, {"501": Q()},
                  [FL("D08", "501")], OK_INTEGRITY(), touched(), [], as_of=AS_OF)
    h.check("R0 trong plan(): claude-hold → frozen, 0 đề xuất", not res3.proposals and "501" in res3.frozen)
    # INTEGRITY_BRAKE
    zero = T.IntegrityResult(product="ZZ", as_of=AS_OF, passed=False, checks=[], allowed_directions=[T.Direction.DOWN],
                             app_zero_conv=True)
    res4 = P.plan(k.ctx, k.control, k.pol, BUNDLE(), {"501": M("501", u7=0.6)}, {CELL1: CM(CELL1)}, {"501": Q()},
                  [], zero, touched(), [], as_of=AS_OF)
    ib = next((p for p in res4.proposals if p.rule_id is R.INTEGRITY_BRAKE), None)
    h.check("INTEGRITY_BRAKE khi cả app 0 conversion mà vẫn chi", ib is not None and ib.after < 1500.0
            and ib.source == "integrity")
    h.check("INTEGRITY_BRAKE là AUTO", ib is not None and k.cls(ib).action_class is A.AUTO)
    # hồi quy F07: app KHÁC 0 conversion → không phanh camp của app này
    other = T.IntegrityResult(product="ZZ", as_of=AS_OF, passed=False, checks=[], allowed_directions=[T.Direction.DOWN],
                              app_zero_conv=True, zero_conv_apps=["com.example.another"])
    res5 = P.plan(k.ctx, k.control, k.pol, BUNDLE(), {"501": M("501", u7=0.6)}, {CELL1: CM(CELL1)}, {"501": Q()},
                  [], other, touched(), [], as_of=AS_OF)
    h.check("INTEGRITY_BRAKE chỉ phanh camp của app 0 conversion (app khác → không phanh)",
            not any(p.rule_id is R.INTEGRITY_BRAKE for p in res5.proposals))
    # mở rộng phong bì (2 kỳ XANH) + ratchet
    lgg = touched()
    lgg.actions["GA-ZZ-20261029-01"] = ACT("GA-ZZ-20261029-01", "501", F.DAILY_BUDGET, 1000.0, 1100.0,
                                           rule=R.R4_SCALE_BUDGET, state=T.ActionState.VERIFIED, days_ago=8,
                                           quality=T.QualityState.GREEN)
    lgg.memory["501"] = T.CampaignMemory("501", saturation_until=(AS_OF + timedelta(days=10)).isoformat())
    m5 = {"501": M("501", cpi7=6.0, cpi14=6.0, hi=6.3, budget=1000.0, u7=0.95, limited=True, mcpi=mc_ok)}
    c5 = {CELL1: CM(CELL1, b=1.0, hi80=8.0, cpi_mtd=8.0, elapsed=29, proj=58000.0, pace=1.02)}
    res5 = P.plan(k.ctx, k.control, k.pol, BUNDLE(), m5, c5, {"501": Q()}, [FL("D01", "501")], OK_INTEGRITY(),
                  lgg, [], as_of=AS_OF)
    env = {p.rule_id.value: p for p in res5.envelope}
    h.check("đề xuất mở rộng phong bì (CPI_DOWN, hi80 ≤ 0,85 × KPI, D01 mCPI ≤ KPI, XANH 2 kỳ)",
            "ENVELOPE_EXPAND" in env and env["ENVELOPE_EXPAND"].field is None, str(list(env)))
    if "ENVELOPE_EXPAND" in env:
        h.check("mở rộng phong bì ≤ +20% → T2", k.cls(env["ENVELOPE_EXPAND"]).action_class is A.T2)
    h.check("ratchet tháng (T3), KPI mới không cắt quá trần quý",
            "RATCHET" in env and abs(env["RATCHET"].after - 9.0) < 1e-9
            and k.cls(env["RATCHET"]).action_class is A.T3, str(env.get("RATCHET") and env["RATCHET"].after))


# ----------------------------------------------------------------------------- classify
def _classify(h: Harness, k: _Kit) -> None:
    C = k.C
    cls = lambda p, **kw: k.cls(p, **kw).action_class  # noqa: E731
    # vụ tổng hợp "nhân đôi tCPA" (lệnh tay đặt tCPA gấp đôi) → CẤM
    incident = k.prop(F.TARGET_CPA, 9.0, 18.0, rule=R.MANUAL_ORDER)
    c = k.cls(incident)
    h.check("replay tổng hợp: nhân đôi tCPA → FORBIDDEN", c.action_class is A.FORBIDDEN, str(c.reasons))
    h.check("nhân đôi tCPA → FORBIDDEN kể cả ở SHADOW (initial_state)",
            C.initial_state(c, T.Mode.SHADOW, T.summarize_guards([]), is_increase=True) is T.ActionState.FORBIDDEN)
    nokpi = {CELL1: CM(CELL1, kpi=None, valid=False)}
    h.check("nhân đôi tCPA ở ô chưa khai KPI → FORBIDDEN", cls(incident, cells=nokpi) is A.FORBIDDEN)
    h.check("tCPA > 1,2 × KPI → FORBIDDEN", cls(k.prop(F.TARGET_CPA, 11.0, 12.5)) is A.FORBIDDEN)
    h.check("tCPA (0,90; 1,00] × KPI → T1", cls(k.prop(F.TARGET_CPA, 9.0, 9.5)) is A.T1)
    h.check("tCPA (1,00; 1,10] × KPI → T2", cls(k.prop(F.TARGET_CPA, 10.0, 10.5)) is A.T2)
    h.check("tCPA (1,10; 1,20] × KPI → T3", cls(k.prop(F.TARGET_CPA, 11.0, 11.5)) is A.T3)
    up_ok = k.prop(F.TARGET_CPA, 8.0, 8.8, rule=R.R5_SCALE_BID)
    c = k.cls(up_ok)
    h.check("tCPA +10% tới ≤ 0,90 × KPI → AUTO + cửa sổ phủ quyết 120'", c.action_class is A.AUTO
            and c.veto_minutes == 120, str(c))
    h.check("tCPA = KPI không bao giờ AUTO", cls(k.prop(F.TARGET_CPA, 9.5, 10.0, rule=R.R5_SCALE_BID)) is not A.AUTO)
    h.check("bước tCPA > 20% → FORBIDDEN", cls(k.prop(F.TARGET_CPA, 8.0, 6.0, rule=R.R6_PRESSURE)) is A.FORBIDDEN)
    h.check("tăng ngân sách 20% trong phong bì, Android, XANH → AUTO",
            cls(k.prop(F.DAILY_BUDGET, 1000.0, 1200.0, rule=R.R4_SCALE_BUDGET)) is A.AUTO)
    h.check("tăng ngân sách 30% → T1", cls(k.prop(F.DAILY_BUDGET, 1000.0, 1300.0, rule=R.R4_SCALE_BUDGET)) is A.T1)
    h.check("bước ngân sách 60% → FORBIDDEN", cls(k.prop(F.DAILY_BUDGET, 1000.0, 1600.0)) is A.FORBIDDEN)
    h.check("giảm ngân sách ≤ 20% chi thực → AUTO", cls(k.prop(F.DAILY_BUDGET, 1000.0, 820.0,
                                                               rule=R.R3_REPAIR_BUDGET)) is A.AUTO)
    # vượt chi luỹ kế SAU hành động: dự phóng 60000 × (1 + x) với 25 ngày còn lại, +200/ngày = +5000
    for proj, want in ((61000.0, A.T2), (70000.0, A.T3), (78000.0, A.FORBIDDEN)):
        cm = {CELL1: CM(CELL1, proj=proj)}
        p = k.prop(F.DAILY_BUDGET, 1000.0, 1200.0, rule=R.R4_SCALE_BUDGET)
        got = k.cls(p, cells=cm)
        h.check(f"vượt chi sau hành động {got.overspend_pct_after}% → {want.value}", got.action_class is want,
                str(got.reasons))
    ov = C.overspend_after(k.prop(F.DAILY_BUDGET, 1000.0, 1200.0), CM(CELL1, proj=50000.0))
    h.check("overspend_after = (dự phóng + Δ × ngày còn lại) ÷ trần − 1", abs(ov - ((50000 + 200 * 25) / 60000 - 1) * 100)
            < 1e-3, str(ov))
    # iOS, sản phẩm không GA4, lần chạm đầu, đổi ngược chiều
    ctl_ios = _control(ios=True)
    pi = k.prop(F.DAILY_BUDGET, 1000.0, 900.0, rule=R.R3_REPAIR_BUDGET, cid="504", cell=CELL_IOS, app=Fk.FAKE_APP_IOS)
    h.check("iOS → tối thiểu T1", cls(pi, control=ctl_ios, quality={"504": Q("504", cell=CELL_IOS)}) is A.T1)
    cellq = {"cell:" + CELL1: Q(None, level=T.QualityLevel.CELL)}
    up = k.prop(F.DAILY_BUDGET, 1000.0, 1100.0, rule=R.R4_SCALE_BUDGET)
    h.check("sản phẩm không GA4: lệnh tăng → T1 (no_campaign_quality_policy)",
            cls(up, ctx=_ctx(T.QualityLevel.CELL), quality=cellq) is A.T1)
    h.check("sản phẩm không GA4, chính sách BLOCK → FORBIDDEN",
            cls(up, ctx=_ctx(T.QualityLevel.CELL), quality=cellq, control=_control(ncqp="BLOCK")) is A.FORBIDDEN)
    h.check("sản phẩm không GA4, chính sách T2 → T2",
            cls(up, ctx=_ctx(T.QualityLevel.CELL), quality=cellq, control=_control(ncqp="T2")) is A.T2)
    pr = k.prop(F.TARGET_CPA, 9.0, 8.55, rule=R.R6_PRESSURE, evidence={"tier_class": "AUTO", "tier_step_pct": -5.0})
    h.check("ép bậc AUTO ở camp đã chạm → AUTO", cls(pr) is A.AUTO)
    h.check("lần đầu chạm vào camp mới khai → T1", cls(pr, ledger=T.LedgerState(product="ZZ")) is A.T1)
    br = k.prop(F.DAILY_BUDGET, 1500.0, 750.0, rule=R.R1_BRAKE)
    h.check("phanh ở camp chưa chạm vẫn AUTO", cls(br, ledger=T.LedgerState(product="ZZ")) is A.AUTO)
    lgr = touched()
    lgr.changes.append(CR("501", F.DAILY_BUDGET, 1000.0, 1200.0, 10, rule=R.R4_SCALE_BUDGET))
    h.check("đổi ngược chiều trong 28 ngày → T1",
            cls(k.prop(F.DAILY_BUDGET, 1200.0, 1100.0, rule=R.R3_REPAIR_BUDGET), ledger=lgr) is A.T1)
    # trần luỹ kế 28 ngày
    lgt = touched()
    lgt.changes.append(CR("501", F.TARGET_CPA, 9.4, 8.5, 10, rule=R.R6_PRESSURE))
    h.check("tCPA lệch > 15% mốc 28 ngày → T1",
            cls(k.prop(F.TARGET_CPA, 8.5, 7.9, rule=R.R6_PRESSURE,
                       evidence={"tier_class": "AUTO", "tier_step_pct": -10.0}), ledger=lgt) is A.T1)
    h.check("tCPA lệch > 25% mốc 28 ngày → FORBIDDEN",
            cls(k.prop(F.TARGET_CPA, 8.5, 6.9, rule=R.R6_PRESSURE), ledger=lgt) is A.FORBIDDEN)
    lgb = touched()
    lgb.changes.append(CR("501", F.DAILY_BUDGET, 1000.0, 1400.0, 10, rule=R.R4_SCALE_BUDGET))
    h.check("ngân sách × > 1,5 mốc 28 ngày → T1",
            cls(k.prop(F.DAILY_BUDGET, 1400.0, 1600.0, rule=R.R4_SCALE_BUDGET), ledger=lgb) is A.T1)
    h.check("ngân sách × > 2 mốc 28 ngày → FORBIDDEN",
            cls(k.prop(F.DAILY_BUDGET, 1400.0, 2100.0, rule=R.R4_SCALE_BUDGET), ledger=lgb) is A.FORBIDDEN)
    # phạm vi
    h.check("đòn bẩy ngoài allowed_levers → FORBIDDEN",
            cls(k.prop(F.TARGET_CPA, 12.0, 11.0, cid="503", cell=CELL2), quality={"503": Q("503", cell=CELL2)})
            is A.FORBIDDEN)
    h.check("camp không khai trong control → FORBIDDEN", cls(k.prop(F.DAILY_BUDGET, 300.0, 280.0, cid="509"))
            is A.FORBIDDEN)
    h.check("app của sản phẩm khác → FORBIDDEN",
            cls(k.prop(F.DAILY_BUDGET, 1000.0, 900.0, app=Fk.FAKE_OTHER_APP)) is A.FORBIDDEN)
    h.check("lệch tiền tệ → FORBIDDEN", cls(k.prop(F.DAILY_BUDGET, 1000.0, 900.0, currency="QQQ")) is A.FORBIDDEN)
    h.check("trạng thái REMOVED → FORBIDDEN", cls(k.prop(F.STATUS, "ENABLED", "REMOVED")) is A.FORBIDDEN)
    h.check("bật/tắt camp → T1", cls(k.prop(F.STATUS, "ENABLED", "PAUSED", rule=R.R3_PAUSE)) is A.T1)
    h.check("ô không hợp lệ: tCPA → FORBIDDEN, phanh → T1",
            cls(k.prop(F.TARGET_CPA, 9.0, 8.5), cells=nokpi) is A.FORBIDDEN and cls(br, cells=nokpi) is A.T1)
    env = k.prop(None, 60000.0, 69000.0, rule=R.ENVELOPE_EXPAND, evidence={"expand_pct": 15.0})
    h.check("phong bì +15% → T2, +25% → T3", cls(env) is A.T2 and
            cls(k.prop(None, 60000.0, 75000.0, rule=R.ENVELOPE_EXPAND, evidence={"expand_pct": 25.0})) is A.T3)
    # initial_state theo chế độ
    S = T.ActionState
    ok = T.summarize_guards([])
    blk = T.summarize_guards([T.GuardResult(T.GuardId.G13, T.GuardOutcome.BLOCK, "cooldown")])
    ca, c1 = T.Classification(A.AUTO), T.Classification(A.T1)
    st = C.initial_state
    h.check("SHADOW → SHADOW_ONLY", st(ca, T.Mode.SHADOW, ok, is_increase=False) is S.SHADOW_ONLY)
    h.check("OFF → SHADOW_ONLY", st(c1, T.Mode.OFF, ok, is_increase=True) is S.SHADOW_ONLY)
    h.check("MANUAL → MANUAL_OPEN", st(T.Classification(A.MANUAL), T.Mode.AUTO, ok, is_increase=False)
            is S.MANUAL_OPEN)
    h.check("guard BLOCK → BLOCKED", st(ca, T.Mode.AUTO, blk, is_increase=False) is S.BLOCKED)
    h.check("APPROVE: lớp ghi → PENDING_APPROVAL", st(ca, T.Mode.APPROVE, ok, is_increase=True,
                                                      rule_id=R.R4_SCALE_BUDGET) is S.PENDING_APPROVAL)
    h.check("APPROVE: phanh AUTO → APPROVED (ngoại lệ)", st(ca, T.Mode.APPROVE, ok, is_increase=False,
                                                            rule_id=R.R1_BRAKE) is S.APPROVED)
    h.check("AUTO: AUTO tăng → PENDING_VETO", st(ca, T.Mode.AUTO, ok, is_increase=True) is S.PENDING_VETO)
    h.check("AUTO: AUTO giảm → APPROVED", st(ca, T.Mode.AUTO, ok, is_increase=False) is S.APPROVED)
    h.check("AUTO: T1 → PENDING_APPROVAL", st(c1, T.Mode.AUTO, ok, is_increase=False) is S.PENDING_APPROVAL)
    # required_tier
    V = T.ApprovalVerb
    a2 = ACT("GA-ZZ-20261106-01", "501", F.TARGET_CPA, 10.0, 10.5, rule=R.MANUAL_ORDER,
             state=T.ActionState.PENDING_APPROVAL, days_ago=0)
    a2.classification = T.Classification(A.T2)
    af = ACT("GA-ZZ-20261106-02", "501", F.TARGET_CPA, 9.0, 18.0, rule=R.MANUAL_ORDER,
             state=T.ActionState.FORBIDDEN, days_ago=0)
    af.classification = T.Classification(A.FORBIDDEN)
    rt = C.required_tier
    h.check("required_tier: TIEPTUC T2, KICHHOAT T3, DUNG ai cũng được",
            rt(V.TIEPTUC, None) is A.T2 and rt(V.KICHHOAT, None) is A.T3 and rt(V.DUNG, None) is A.AUTO)
    h.check("required_tier: DUYET theo lớp action", rt(V.DUYET, a2) is A.T2)
    h.check("required_tier: action CẤM / không có action → không ai duyệt được",
            rt(V.DUYET, af) is A.FORBIDDEN and rt(V.DUYET, None) is A.FORBIDDEN
            and not T.tier_at_least("T3", rt(V.DUYET, af)))


# ----------------------------------------------------------------------------- tính chất
def _rounded_both(policy: T.PolicyBundle, field_: F, value: float) -> tuple[float, float]:
    grid = [(None if r[0] is None else float(r[0]), float(r[1]))
            for r in policy.get("rounding")[Fk.FAKE_CURRENCY][field_.value]]
    st = next(s for u, s in grid if u is None or value < u)
    q = value / st
    return math.floor(q + 1e-9) * st, math.ceil(q - 1e-9) * st


def _sweep(k: _Kit) -> list[T.Proposal]:
    out: list[T.Proposal] = []
    regimes = (T.CellRegime.CPI_DOWN, T.CellRegime.NEUTRAL, T.CellRegime.SCALE)
    tcpas = [round(6.0 + 0.1 * i, 2) for i in range(71)]                 # 6,0 … 13,0
    for tcpa in tcpas:
        for binding in (T.BindingState.BINDING, T.BindingState.SLACK):
            for regime in regimes:
                for ipd in (400, 100, 20):
                    for cpi in (tcpa * 0.75, tcpa * 0.97):
                        m = M(ipd=ipd, binding=binding, tcpa=tcpa, cpi7=cpi, cpi14=cpi, u7=0.95, eps=10.0)
                        for fl in ([], [FL("D02")], [FL("D02"), FL("D17", cid=None, cell=CELL1)]):
                            p = k.pc(m, flags=fl, regime=regime, cellm=CM(pace=1.05, cpi_mtd=7.5))
                            if p is not None:
                                out.append(p)
    for budget in (101.0, 333.0, 999.0, 1000.0, 1003.0, 1500.0, 7777.0):
        for u7 in (0.05, 0.3, 0.6, 0.95):
            for tcpa in (0.5, 9.5, 40.0):
                for fl in ([FL("D08")], [FL("D04")], [FL("D01")]):
                    m = M(budget=budget, u7=u7, tcpa=tcpa, cpi7=12.5 if fl[0].code.value == "D04" else 8.0,
                          cpi14=11.5 if fl[0].code.value == "D04" else 8.5, hi=8.4, limited=True)
                    p = k.pc(m, flags=fl)
                    if p is not None:
                        out.append(p)
    return out


def _properties(h: Harness, k: _Kit) -> None:
    caps = k.C.hard_caps()
    props = _sweep(k)
    tc = [p for p in props if p.field is F.TARGET_CPA]
    h.check("quét tính chất có đủ mẫu (tCPA + ngân sách)", len(tc) > 50 and len(props) - len(tc) > 20,
            f"{len(tc)} / {len(props)}")
    bad_kpi, auto_n = [], 0
    for p in tc:
        c = k.cls(p)
        if c.action_class is A.AUTO:
            auto_n += 1
            lo, hi = _rounded_both(k.pol, F.TARGET_CPA, float(p.after))
            if abs(float(p.after) - KPI) < 1e-9 or hi >= KPI - 1e-9 or float(p.after) > 0.9 * KPI + 1e-9:
                bad_kpi.append((p.rule_id.value, p.before, p.after))
    h.check("tính chất: tCPA không bao giờ AUTO đặt bằng KPI (≤ 0,90 × KPI kể cả sau làm tròn)",
            not bad_kpi and auto_n > 0, f"{bad_kpi[:5]} (AUTO={auto_n})")
    h.check("tính chất: policy không bao giờ đề xuất tCPA = KPI", all(abs(float(p.after) - KPI) > 1e-9 for p in tc))
    over = []
    for p in props:
        if p.field is None or p.field is F.STATUS:
            continue
        b = float(p.before)
        cap = caps["tcpa_step"] if p.field is F.TARGET_CPA else caps["budget_step"]
        for v in _rounded_both(k.pol, p.field, float(p.after)):
            if abs(v / b - 1.0) > cap + 1e-9 or (p.field is F.TARGET_CPA and v > caps["tcpa_kpi_ratio"] * KPI + 1e-9):
                over.append((p.rule_id.value, b, p.after, v))
    h.check("tính chất: không đề xuất nào vượt trần cứng sau làm tròn (cả hai chiều)", not over, str(over[:5]))
    # thang ép chỉ dừng ở ngưỡng BIÊN/HOÀN (ε) hoặc khi bộ nhớ đã đặt ngừng / volume ròng hụt
    vv = k.pol.get("pressure.verdict")
    base = M(ipd=400, binding=T.BindingState.BINDING, tcpa=9.0, cpi7=8.8, cpi14=8.7)

    def ladder(mem: T.CampaignMemory) -> Optional[T.Proposal]:
        lg = touched()
        lg.memory["501"] = mem
        return k.pc(base, regime=T.CellRegime.CPI_DOWN, ledger=lg)

    keep = [ladder(T.CampaignMemory("501", eps_samples=[e])) for e in (0.5, 1.0, 1.9, vv["keep_eps_max"])]
    h.check("thang: ε ≤ ngưỡng GIỮ → bước đủ", all(p is not None and abs(p.step_pct + 5.0) < 0.01 for p in keep),
            str([p and p.step_pct for p in keep]))
    marg = [ladder(T.CampaignMemory("501", eps_samples=[e])) for e in (2.1, 3.0, vv["marginal_eps_max"])]
    h.check("thang: ε vùng BIÊN → vẫn bước (nửa bước), không dừng",
            all(p is not None and abs(p.step_pct + 2.5) < 0.01 for p in marg), str([p and p.step_pct for p in marg]))
    stop = [ladder(T.CampaignMemory("501", eps_samples=[e])) for e in (3.6, 5.0)]
    h.check("thang: ε vùng HOÀN → dừng", all(p is None for p in stop))
    h.check("thang: 1 phán quyết xấu chưa dừng",
            ladder(T.CampaignMemory("501", bad_verdicts_in_row=int(vv["stop_after_bad_verdicts"]) - 1)) is not None)
    h.check("thang: BIÊN/HOÀN liên tiếp đủ ngưỡng → dừng",
            ladder(T.CampaignMemory("501", bad_verdicts_in_row=int(vv["stop_after_bad_verdicts"]))) is None)
    h.check("thang: bộ nhớ đặt ngừng ép 28 ngày → dừng",
            ladder(T.CampaignMemory("501", pressure_stop_until=(AS_OF + timedelta(days=3)).isoformat())) is None)
    h.check("thang: ngừng ép đã hết hạn → chạy lại",
            ladder(T.CampaignMemory("501", pressure_stop_until=(AS_OF - timedelta(days=1)).isoformat())) is not None)
    # hồi quy F04: 2 phán xấu + mốc dừng 28 ngày ĐÃ QUA → ép lại được (không dừng vĩnh viễn)
    h.check("thang: phán xấu đủ ngưỡng nhưng mốc dừng đã qua → chạy lại",
            ladder(T.CampaignMemory("501", bad_verdicts_in_row=int(vv["stop_after_bad_verdicts"]),
                                    pressure_stop_until=(AS_OF - timedelta(days=1)).isoformat())) is not None)
    # hồi quy F12: cả thang luỹ kế (watch.ladder, có đối chứng) trượt → R6 dừng
    bl = M(ipd=400, binding=T.BindingState.BINDING, tcpa=9.0, cpi7=8.8, cpi14=8.7)
    bl.extra["ladder"] = {"ok": False, "net_volume_ratio": 0.7}
    h.check("thang luỹ kế trượt (volume ròng < 0,85) → R6 dừng",
            k.pc(bl, regime=T.CellRegime.CPI_DOWN, ledger=touched()) is None)
    h.check("thang: volume ròng < 0,85 × đầu thang → dừng",
            ladder(T.CampaignMemory("501", ladder_start={"conv_pd": 500.0})) is None
            and ladder(T.CampaignMemory("501", ladder_start={"conv_pd": 450.0})) is not None)
    h.check("thang: không đặt tCPA trong ±3% mức từng bị HOÀN",
            ladder(T.CampaignMemory("501", reverted_values=[{"field": "target_cpa", "value": 8.6,
                                                            "until": (AS_OF + timedelta(days=5)).isoformat()}]))
            is None)


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("decide")
    tmp.mkdir(parents=True, exist_ok=True)
    with Fk.no_network():
        with Fk.fake_root(tmp / "r", control_mode="SHADOW"):
            k = h.guarded("nạp module decide", _Kit)
            if k is None:
                return h.result()
            h.guarded("diagnose D01–D18 + LMDI", lambda: _diagnose(h, k))
            h.guarded("regime + sàn + R0", lambda: _regime_floor_r0(h, k))
            h.guarded("luật R1–R6", lambda: _rules(h, k))
            h.guarded("plan: R8, R9, phong bì, ratchet, phanh toàn vẹn", lambda: _plan(h, k))
            h.guarded("classify §5", lambda: _classify(h, k))
            h.guarded("tính chất", lambda: _properties(h, k))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    r = run(Path(tempfile.mkdtemp(prefix="uac_selftest_decide_")))
    for f in r.failures:
        print("✗", f)
    print(f"decide: {r.passed}/{r.total} đạt")
    sys.exit(0 if r.passed == r.total else 1)
