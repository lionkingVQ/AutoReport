"""Selftest nhóm `budget_v3` — luật ngân sách v3 của UAC qua policy + classify + watch (SPEC v3 §B.3, §G.2 "budget_v3").
Chủ: U4.

BV1 B1–B16 của bảng §B.5 (sản phẩm giả ZZ: KPI 1.000, tCPA 900, ngân sách 100.000/ngày, kế hoạch tháng 3.000.000,
    tháng 30 ngày) qua policy.plan_campaign + classify.classify; B5 / B6 / B15 nhiều ngày qua watch.due + watch.evaluate
    (phán quyết CẢ THANG); B11 qua guards.g19_time; B17 qua classify.overspend_after + hằng số writer.
BV2 R5B_VOLUME_BUDGET không còn sinh; U7 chỉ đếm ngày có dữ liệu; TIGHTEN_RULES của scale_v3 (siết nhận, nới từ chối)
    và khối đã siết đổi đúng bước.
BV3 điểm bão hoà khởi tạo từ lịch sử → chỉ R4_SCALE_PROPOSE (T1); cổng tiền lệ: M_camp từ chuỗi ngân sách ngày, bỏ
    bước của bot; R4_SCALE_PROPOSE in CPI biên ngầm định + nhãn "dưới ngưỡng đo được".
BV4 test đang mở (testing_uac thật của U5, dựng qua khung selftest_testing.Sim): camp test không nhận R3–R6 / lệnh tăng;
    R8 tắt ở ô cha có test mở; phong bì ngày ô cha trừ phần giữ chỗ; D15 bắn cho camp test dưới 50 × tCPA (không miễn);
    đọc lỗi trạng thái test → chỉ giảm.
Mọi giá trị là GIẢ (sản phẩm ZZ, ô M1/M2, tiền tệ XYZ của fakes). Quy ước: run(tmp) -> types.SelftestResult; < 60 giây.

Chạy riêng:  python scripts/uac_autopilot/_selftests/selftest_budget_v3.py
"""
from __future__ import annotations

import copy
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Optional, Sequence

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import fakes as Fk  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402
from uac_autopilot._selftests import selftest_decide as SD  # noqa: E402 — dựng control / chất lượng / sổ bằng tay

AS_OF = Fk.FAKE_AS_OF                       # 2026-11-06 (thứ Sáu)
KPI, TCPA, B0, PLAN = 1000.0, 900.0, 100_000.0, 3_000_000.0
CID, CELL = "501", Fk.CELL_M1
R, A, F = T.RuleId, T.ActionClass, T.Field
UP_RULES = ("R4_SCALE_BUDGET", "R4_SCALE_BEYOND", "R4_SCALE_PROPOSE")
UTC = timezone.utc
B1_LAST7 = [99_000.0, 98_000.0, 97_000.0, 99_000.0, 100_000.0, 96_000.0, 98_000.0]


# ============================================================================ dựng đầu vào bằng tay
def _days(n: int) -> timedelta:
    return timedelta(days=n)


def _control() -> T.ControlFile:
    """Control giả của decide, ô M1 đặt KPI 1.000 / kế hoạch 3.000.000 cho T10–T12 (watch chấm theo tháng của ngày)."""
    c = SD._control()
    c.cells[CELL].plan = [T.PlanMonth(month=m, kpi_cpi=KPI, monthly_budget=PLAN)
                          for m in ("2026-10", "2026-11", "2026-12")]
    return c


def _policy(**v3: Any) -> T.PolicyBundle:
    pol = SD._policy()
    if v3:
        pol.params["scale_v3"] = {**pol.params["scale_v3"], **v3}
    return pol


def DAY(d: date, spend: float, budget: float, *, as_of: date = AS_OF, cpi: float = 800.0,
        inst: Optional[float] = None, cid: str = CID) -> T.CampaignDay:
    n = spend / cpi if inst is None else inst
    return T.CampaignDay(date=d, customer_id=Fk.FAKE_ACCOUNT, campaign_id=cid, campaign_name=f"ZZ_{cid}",
                         app_id=Fk.FAKE_APP, platform=T.Platform.ANDROID, cell=CELL, managed=True, cost=spend,
                         impressions=spend * 50.0, clicks=spend / 10.0, conversions=n, installs=n, install_share=1.0,
                         tcpa=TCPA, budget=budget, status="ENABLED", primary_status="ELIGIBLE",
                         settled=d <= as_of - _days(2))


def series(spends: Sequence[float], *, end: date, budget: Any = B0, as_of: date = AS_OF, cpi: float = 800.0,
           cid: str = CID) -> list[T.CampaignDay]:
    """spends[i] = chi của ngày end − (len − 1 − i) (cũ → mới); budget hằng hoặc danh sách cùng độ dài."""
    n = len(spends)
    return [DAY(end - _days(n - 1 - i), float(s), float(budget[i] if isinstance(budget, (list, tuple)) else budget),
                as_of=as_of, cpi=cpi, cid=cid) for i, s in enumerate(spends)]


def MM(*, as_of: date = AS_OF, cpi7: float = 800.0, lo: Optional[float] = None, hi: float = 900.0,
       cpi14: float = 850.0, tcpa: Optional[float] = TCPA, budget: float = B0, spend: float = 98_000.0,
       phi: float = 1.5, cid: str = CID, ipd: float = 120.0) -> T.CampaignMetrics:
    return T.CampaignMetrics(
        campaign_id=cid, cell=CELL, as_of=as_of, window_end=as_of - _days(2), spend7=spend * 7, spend14=spend * 14,
        installs7=ipd * 7, installs14=ipd * 14, conv7=ipd * 7,
        cpi7=T.CI(cpi7, cpi7 * 0.95 if lo is None else lo, hi), cpi14=T.CI(cpi14, cpi14 * 0.96, cpi14 * 1.04),
        cpi28=cpi14, phi=phi, installs_per_day=ipd, tcpa=tcpa, budget=budget, spend_avg7=spend,
        u7=spend / budget if budget else None, binding_b=(cpi14 / tcpa) if tcpa else None,
        binding=T.BindingState.MIDDLE, budget_state=T.BudgetState.LIMITED, learning=False, learning_days=0,
        expected_spend=spend, mcpi=None, cpr3=None, eps_hat=2.0, eps_source="prior", mde_rel=None, extra={})


def CMM(*, proj: float = 2_400_000.0) -> T.CellMetrics:
    return SD.CM(CELL, kpi=KPI, mb=PLAN, elapsed=5, dim=30, envelope=110_000.0, expected=98_000.0, proj=proj,
                 cpi_mtd=850.0, lo80=800.0, hi80=900.0)


def QQ(state: T.QualityState = T.QualityState.GREEN) -> T.QualityVerdict:
    return SD.Q(CID, state, cell=CELL)


def _ts(d: date, hour: int = 3) -> str:
    return datetime(d.year, d.month, d.day, hour, 0, tzinfo=UTC).isoformat()


def LED() -> T.LedgerState:
    return SD.touched(CID)


def step(lg: T.LedgerState, d: date, before: float, after: float, *, rule: T.RuleId = R.R4_SCALE_BUDGET,
         aid: str, rollback: bool = False, cid: str = CID) -> T.Action:
    """Bước ngân sách của bot đã áp ngày d: ChangeRecord + Action EXECUTED (watch đọc cả hai)."""
    lg.changes.append(T.ChangeRecord(ts=_ts(d), campaign_id=cid, field=F.DAILY_BUDGET, before=before, after=after,
                                     actor_kind="bot", rule_id=rule.value, action_id=aid, is_rollback=rollback))
    dr = T.direction_of(F.DAILY_BUDGET, before, after)
    p = T.Proposal(product=Fk.FAKE_CODE, customer_id=Fk.FAKE_ACCOUNT, campaign_id=cid, app_id=Fk.FAKE_APP, cell=CELL,
                   rule_id=rule, field=F.DAILY_BUDGET, before=before, after=after,
                   step_pct=T.step_pct(F.DAILY_BUDGET, before, after), direction=dr, currency=Fk.FAKE_CURRENCY,
                   evidence={}, expectation=None, rollback_condition=None, review_date=None,
                   is_increase=dr is T.Direction.UP)
    a = T.Action(action_id=aid, proposal=p, classification=T.Classification(A.AUTO), state=T.ActionState.EXECUTED,
                 run_id="ZZ-run", created_at=_ts(d), executed_at=_ts(d), executed_after=after)
    lg.actions[aid] = a
    return a


def verdict(a: T.Action, kind: str, d: date) -> None:
    """Phán quyết thang watch đã ghi (WATCH_RESULT → Action.watch) — lượt sau policy đọc."""
    a.watch.append({"ts": _ts(d, 5), "verdict": "KEEP" if kind == "KEEP" else "REVERT",
                    "numbers": {"ladder": {"kind": kind}}})


def _rid(p: Optional[T.Proposal]) -> Optional[str]:
    return p.rule_id.value if p is not None else None


def _close(a: Any, b: float, tol: float = 1e-6) -> bool:
    try:
        return abs(float(a) - b) <= tol * max(1.0, abs(b))
    except (TypeError, ValueError):
        return False


class Kit:
    def __init__(self) -> None:
        from uac_autopilot import classify as C
        from uac_autopilot import diagnose as D
        from uac_autopilot import guards as G
        from uac_autopilot import policy as P
        from uac_autopilot import stats as S
        from uac_autopilot import watch as W
        self.C, self.D, self.G, self.P, self.S, self.W = C, D, G, P, S, W
        self.ctl = _control()
        self.pol = _policy()
        self.ctx = SD._ctx()
        self.inp: Any = None

    def pc(self, m: T.CampaignMetrics, days: Sequence[T.CampaignDay], *, ledger: Optional[T.LedgerState] = None,
           q: Optional[T.QualityVerdict] = None, cm: Optional[T.CellMetrics] = None, as_of: date = AS_OF,
           pol: Optional[T.PolicyBundle] = None, flags: Sequence[T.Flag] = (), settings: Optional[dict] = None,
           regime: T.CellRegime = T.CellRegime.NEUTRAL, cell_sum: Optional[float] = None,
           history: Sequence[T.CampaignDay] = ()) -> Optional[T.Proposal]:
        camp = self.ctl.campaigns[m.campaign_id]
        self.inp = self.P.CampaignInputs(days=list(days), settings=dict(settings or {}),
                                         quality_level=T.QualityLevel.CAMPAIGN, cell_budget_sum=cell_sum,
                                         history=list(history))
        return self.P.plan_campaign(camp, ctx=self.ctx, control=self.ctl, policy=pol or self.pol, metrics=m,
                                    cell=cm or CMM(), regime=regime, quality=q if q is not None else QQ(),
                                    flags=list(flags), integrity=SD.OK_INTEGRITY(),
                                    ledger=ledger if ledger is not None else LED(), as_of=as_of, inputs=self.inp)

    def bc(self) -> Any:
        return self.inp.budget_ctx[1] if self.inp is not None and isinstance(self.inp.budget_ctx, tuple) else None

    def cls(self, p: T.Proposal, *, cm: Optional[T.CellMetrics] = None, q: Optional[T.QualityVerdict] = None,
            ledger: Optional[T.LedgerState] = None, as_of: date = AS_OF) -> T.Classification:
        return self.C.classify(p, ctx=self.ctx, control=self.ctl, policy=self.pol, cells={CELL: cm or CMM()},
                               quality={p.campaign_id: q or QQ()}, ledger=ledger if ledger is not None else LED(),
                               as_of=as_of)

    def evaluate(self, a: T.Action, days: Sequence[T.CampaignDay], m: T.CampaignMetrics, lg: T.LedgerState, *,
                 as_of: date, pol: Optional[T.PolicyBundle] = None) -> T.WatchResult:
        return self.W.evaluate(a, SD.BUNDLE(days=days), {m.campaign_id: m}, {}, self.ctl, pol or self.pol, lg,
                               as_of=as_of, cells={CELL: CMM()})


def _b1_days(end: date = AS_OF - _days(1), *, as_of: date = AS_OF) -> list[T.CampaignDay]:
    return series([98_000.0] * 23 + B1_LAST7, end=end, as_of=as_of)


# ============================================================================ BV1 — bảng §B.5
def _b1_b4(h: Harness, k: Kit) -> None:
    p = k.pc(MM(), _b1_days())
    h.check("B1 đủ A mạnh + B + XANH → R4_SCALE_BUDGET +20% → 120.000",
            _rid(p) == "R4_SCALE_BUDGET" and _close(p.after, 120_000.0), str(p and (p.rule_id, p.after)))
    if p is not None:
        c = k.cls(p)
        h.check("B1 phân lớp AUTO", c.action_class is A.AUTO, str(c.reasons))
        bv = p.evidence.get("budget_v3") or {}
        h.check("B1 evidence: A mạnh 7/7, luỹ kế 28 ngày × 1,2, không chặn tiền lệ",
                bv.get("held") and bv.get("strong") and bv.get("hit_days") == 7 and _close(p.evidence.get("cum28_x"), 1.2)
                and p.evidence.get("precedent_block") is False, str({**bv, "cum": p.evidence.get("cum28_x")}))
        rules = [r.get("kind") for r in (p.rollback_condition.rules if p.rollback_condition else [])]
        h.check("B1 điều kiện hoàn là của THANG (dừng / CPI7 / r_max / mCPI / ĐỎ)",
                {"spend_response_lt", "cpi7_gt_kpi", "cpi14_rise_gt_rmax"} <= set(rules), str(rules))
    # B2 — chạm 4/7, CPI7 880 (< 900, ≤ 1.000), CPI14 950, MẤT DỮ LIỆU → +10% AUTO
    d2 = series([98_000.0] * 23 + [98e3, 90e3, 98e3, 90e3, 98e3, 90e3, 98e3], end=AS_OF - _days(1))
    q2 = QQ(T.QualityState.DATA_MISSING)
    p = k.pc(MM(cpi7=880.0, hi=950.0, cpi14=950.0), d2, q=q2)
    h.check("B2 chạm 4/7 + MẤT DỮ LIỆU → +10% → 110.000", _rid(p) == "R4_SCALE_BUDGET" and _close(p.after, 110_000.0),
            str(p and (p.rule_id, p.after)))
    if p is not None:
        c = k.cls(p, q=q2)
        h.check("B2 phân lớp AUTO (+10% khi MẤT DỮ LIỆU, §B.3.3)", c.action_class is A.AUTO, str(c.reasons))
    p = k.pc(MM(cpi7=880.0, hi=950.0, cpi14=950.0), d2, q=QQ(T.QualityState.AMBER))
    h.check("B2 biến thể VÀNG → không tăng", _rid(p) not in UP_RULES, str(_rid(p)))
    # BUD-6: ba tầng cùng một nghĩa "thiếu dữ liệu chất lượng" — THIẾU MẪU / CHƯA CÓ NỀN không đề xuất tăng (G17 chặn
    # chiều tăng → phiếu duyệt không bao giờ chạy được); CHƯA ĐO CẤP CAMP vẫn +10% (classify T1, G17 không chặn)
    for st in (T.QualityState.INSUFFICIENT, T.QualityState.NO_BASELINE):
        p = k.pc(MM(cpi7=880.0, hi=950.0, cpi14=950.0), d2, q=QQ(st))
        h.check(f"BUD-6 {T.QUALITY_LABEL_VI[st]} → không đề xuất tăng, có ghi chú lý do",
                _rid(p) not in UP_RULES and any(T.QUALITY_LABEL_VI[st] in n for n in k.inp.notes),
                str((_rid(p), k.inp.notes)))
    q_nm = QQ(T.QualityState.NOT_MEASURED)
    p = k.pc(MM(cpi7=880.0, hi=950.0, cpi14=950.0), d2, q=q_nm)
    h.check("BUD-6 CHƯA ĐO CẤP CAMP → +10% → phân lớp T1 (không AUTO)",
            _rid(p) == "R4_SCALE_BUDGET" and _close(p.after, 110_000.0)
            and k.cls(p, q=q_nm).action_class is A.T1, str(p and (p.rule_id, p.after)))
    # BUD-6 (vòng chốt): R4_SCALE_BEYOND +10% khi MẤT DỮ LIỆU (dự phóng vượt kế hoạch) — policy → classify → G17 ở cả
    # PLAN lẫn EXECUTE không được chặn chết (ngoại lệ ≤ quality_missing_max_step_pct như R4_SCALE_BUDGET)
    cm_b = CMM(proj=3_300_000.0)
    p = k.pc(MM(cpi7=880.0, hi=950.0, cpi14=950.0), d2, q=q2, cm=cm_b)
    h.check("BUD-6 MẤT DỮ LIỆU + dự phóng vượt kế hoạch → R4_SCALE_BEYOND +10% → 110.000",
            _rid(p) == "R4_SCALE_BEYOND" and _close(p.after, 110_000.0), str(p and (p.rule_id, p.after)))
    if p is not None and p.field is not None:
        c = k.cls(p, q=q2, cm=cm_b)
        act = T.Action(action_id="GA-ZZ-20261106-01", proposal=p, classification=c, state=T.ActionState.PROPOSED,
                       run_id="r", created_at="2026-11-06T00:00:00+00:00")
        gx = SimpleNamespace(quality={p.campaign_id: q2}, control=k.ctl, policy=k.pol, live=None)
        outs = [k.G.g17_quality(act, gx, ph).outcome for ph in (T.Phase.PLAN, T.Phase.EXECUTE)]
        h.check("BUD-6 R4_SCALE_BEYOND +10% khi MẤT DỮ LIỆU: G17 PASS ở PLAN và EXECUTE (không thành lệnh chết)",
                all(o is T.GuardOutcome.PASS for o in outs) and c.action_class is not A.FORBIDDEN,
                str((outs, c.action_class)))
    # B3 — tCPA 1.050, CPI7 1.020 (< tCPA, > KPI) → không tăng
    p = k.pc(MM(tcpa=1050.0, cpi7=1020.0, hi=1100.0, cpi14=990.0), _b1_days())
    h.check("B3 CPI7 < tCPA nhưng > KPI → không tăng (so min(tCPA, KPI))", _rid(p) not in UP_RULES, str(_rid(p)))
    # B4 — dự phóng sau lệnh 1,15 / 1,25 / 1,35 × kế hoạch → T2 / T3 / không đề xuất (CẤM)
    for proj, want, name in ((2_950_000.0, A.T2, "1,15 → T2"), (3_250_000.0, A.T3, "1,25 → T3"),
                             (3_550_000.0, A.FORBIDDEN, "1,35 → CẤM")):
        p = k.pc(MM(), _b1_days(), cm=CMM(proj=proj))
        c = k.cls(p, cm=CMM(proj=proj)) if p is not None else None
        h.check(f"B4 dự phóng {name} (R4_SCALE_BEYOND)",
                _rid(p) == "R4_SCALE_BEYOND" and c is not None and c.action_class is want,
                str(p and (p.rule_id, c and c.action_class, c and c.reasons)))


def _b5(h: Harness, k: Kit) -> None:
    """B5: ngày 0 +20%; ngày 7 +10% cắt còn 130 (thang +30%); ngày 14 CPI7 1.080 > KPI → hoàn cả thang về 100.000,
    điểm bão hoà 28 ngày; ngày 15 không tăng quá 100.000; khi hết cooldown sau hoàn chỉ R4_SCALE_PROPOSE (T1)."""
    d0 = date(2026, 11, 1)
    data = (series([98_000.0] * 30, end=d0 - _days(1), as_of=d0 + _days(30))
            + series([118_000.0] * 7, end=d0 + _days(6), budget=120_000.0, as_of=d0 + _days(30))
            + series([128_000.0] * 7, end=d0 + _days(13), budget=130_000.0, as_of=d0 + _days(30))
            + series([98_000.0] * 16, end=d0 + _days(29), as_of=d0 + _days(30)))

    def upto(as_of: date) -> list[T.CampaignDay]:
        return [dataclass_settled(x, as_of) for x in data if x.date < as_of]
    p0 = k.pc(MM(as_of=d0), upto(d0), as_of=d0)
    h.check("B5 ngày 0: +20% → 120.000", _rid(p0) == "R4_SCALE_BUDGET" and _close(p0.after, 120_000.0),
            str(p0 and (p0.rule_id, p0.after)))
    lg = LED()
    a1 = step(lg, d0, 100_000.0, 120_000.0, aid="GA-ZZ-20261101-01")
    d7 = d0 + _days(7)
    p7 = k.pc(MM(as_of=d7, budget=120_000.0, spend=118_000.0), upto(d7), ledger=lg, as_of=d7)
    h.check("B5 ngày 7: bước +10% bị cắt theo trần thang → 130.000",
            _rid(p7) == "R4_SCALE_BUDGET" and _close(p7.after, 130_000.0), str(p7 and (p7.rule_id, p7.after)))
    if p7 is not None:
        bv = p7.evidence.get("budget_v3") or {}
        h.check("B5 ngày 7: mốc thang 100.000, A tính 6 ngày sau lần đổi (không 'mạnh')",
                _close((bv.get("ladder") or {}).get("anchor"), 100_000.0) and bv.get("since_change") == d0.isoformat()
                and not bv.get("strong"), str(bv))
        h.check("B5 ngày 7: bước trong thang không bị cooldown ngân sách 7 ngày chặn, phân lớp AUTO",
                k.cls(p7, ledger=lg, as_of=d7).action_class is A.AUTO, str(k.cls(p7, ledger=lg, as_of=d7).reasons))
    a2 = step(lg, d7, 120_000.0, 130_000.0, aid="GA-ZZ-20261108-01")
    d14 = d0 + _days(14)
    due = k.W.due(lg, as_of=d14, policy=k.pol)
    h.check("B5 ngày 14: watch chỉ chấm bước CUỐI của thang", a2.action_id in due and a1.action_id not in due, str(due))
    wr = k.evaluate(a2, upto(d14), MM(as_of=d14, cpi7=1080.0, hi=1150.0, cpi14=1000.0, budget=130_000.0,
                                      spend=128_000.0), lg, as_of=d14)
    rb = wr.rollback
    h.check("B5 ngày 14: CPI7 1.080 > KPI sau 7 ngày từ bước cuối → HOÀN cả thang (WATCH_ROLLBACK 130.000 → 100.000)",
            wr.verdict is T.WatchVerdict.REVERT and rb is not None and rb.rule_id is R.WATCH_ROLLBACK
            and _close(rb.before, 130_000.0) and _close(rb.after, 100_000.0), str((wr.verdict, rb and (rb.before, rb.after),
                                                                                  wr.numbers.get("ladder"))))
    h.check("B5 ngày 14: ghi điểm bão hoà 28 ngày (bộ nhớ) + phán quyết thang vào numbers.ladder",
            (wr.memory_update or {}).get("saturation_until") == (d14 + _days(28)).isoformat()
            and (wr.numbers.get("ladder") or {}).get("kind") == "REVERT_FULL", str(wr.memory_update))
    entries = k.W.watch_entries([wr])
    h.check("B5 dòng WATCH_RESULT mang numbers.ladder (policy đọc lượt sau)",
            any(((e.get("detail") or {}).get("numbers") or {}).get("ladder", {}).get("kind") == "REVERT_FULL"
                for e in entries))
    a2.watch.append({"ts": _ts(d14, 5), **(entries[0].get("detail") or {})})
    step(lg, d14, 130_000.0, 100_000.0, rule=R.WATCH_ROLLBACK, aid="GA-ZZ-20261115-01", rollback=True)
    lg.memory[CID] = T.CampaignMemory(CID, saturation_until=(d14 + _days(28)).isoformat())
    d15 = d14 + _days(1)
    p15 = k.pc(MM(as_of=d15, hi=850.0), upto(d15), ledger=lg, as_of=d15)
    h.check("B5 ngày 15: không tăng quá 100.000", p15 is None or not p15.is_increase, str(p15 and (p15.rule_id, p15.after)))
    d29 = d0 + _days(29)
    cm29 = CMM(proj=2_000_000.0)
    p29 = k.pc(MM(as_of=d29, hi=850.0), upto(d29), ledger=lg, as_of=d29, cm=cm29)
    h.check("B5 ngày 29 (hết cooldown sau hoàn, còn bão hoà): chỉ R4_SCALE_PROPOSE +30% → 130.000",
            _rid(p29) == "R4_SCALE_PROPOSE" and _close(p29.after, 130_000.0), str(p29 and (p29.rule_id, p29.after)))
    if p29 is not None:
        c = k.cls(p29, ledger=lg, as_of=d29, cm=cm29)
        h.check("B5 R4_SCALE_PROPOSE phân lớp T1", c.action_class is A.T1, str(c.reasons))
        h.check("B5 evidence ghi điểm bão hoà 100.000",
                _close((p29.evidence.get("budget_v3") or {}).get("saturation_level"), 100_000.0))
    # BUD-6 (vòng chốt): cùng ca nhưng chất lượng MẤT DỮ LIỆU → +30% chắc chắn bị G17 chặn → policy không đề xuất
    p29m = k.pc(MM(as_of=d29, hi=850.0), upto(d29), ledger=lg, as_of=d29, cm=cm29, q=QQ(T.QualityState.DATA_MISSING))
    h.check("BUD-6 B5 ngày 29 + MẤT DỮ LIỆU → không đề xuất R4_SCALE_PROPOSE (+30% đòi XANH), có ghi chú",
            _rid(p29m) not in UP_RULES and any("đòi XANH" in n for n in k.inp.notes),
            str((_rid(p29m), k.inp.notes[-2:])))


def dataclass_settled(x: T.CampaignDay, as_of: date) -> T.CampaignDay:
    """Bản sao ngày với cờ `settled` theo ngày chạy (≤ D-2)."""
    import dataclasses
    return dataclasses.replace(x, settled=x.date <= as_of - _days(2))


def _b6(h: Harness, k: Kit) -> None:
    """B6: sau +10% (100 → 110) chi TB 3 ngày 98 → 100 nghìn (phản ứng 0,20) → thang DỪNG (không hoàn); 14 ngày không
    tăng nữa; hết 14 ngày ngân sách > 1,5 × chi → R5_BUDGET_TRIM về 1,25 × chi."""
    s = AS_OF - _days(10)
    data = (series([98_000.0] * 20, end=s - _days(1))
            + series([100_000.0, 100_000.0, 100_000.0, 100_000.0] + [106_000.0] * 6, end=s + _days(9),
                     budget=110_000.0))
    lg = LED()
    a = step(lg, s, 100_000.0, 110_000.0, aid="GA-ZZ-20261027-01")
    d4 = s + _days(4)
    h.check("B6 watch: bước cuối được chấm từ +3 ngày", a.action_id in k.W.due(lg, as_of=d4, policy=k.pol))
    wr = k.evaluate(a, [dataclass_settled(x, d4) for x in data if x.date < d4],
                    MM(as_of=d4, budget=110_000.0, spend=100_000.0), lg, as_of=d4)
    lad = wr.numbers.get("ladder") or {}
    h.check("B6 phản ứng 0,20 < 0,30 → thang DỪNG (BIÊN), không hoàn",
            lad.get("kind") == "STOP" and wr.verdict is T.WatchVerdict.MARGINAL and wr.rollback is None
            and _close(lad.get("response3"), 0.2, 1e-6), str((wr.verdict, lad)))
    a.watch.append({"ts": _ts(d4, 5), "verdict": "MARGINAL", "numbers": {"ladder": lad}})
    d6 = s + _days(6)
    h.check("B6 sau khi DỪNG: vẫn chấm tiếp các vế hoàn (BUD-2 — DỪNG không phải phán quyết cuối)",
            a.action_id in k.W.due(lg, as_of=d6, policy=k.pol))
    wr6 = k.evaluate(a, [dataclass_settled(x, d6) for x in data if x.date < d6],
                     MM(as_of=d6, budget=110_000.0, spend=100_000.0), lg, as_of=d6)
    h.check("B6 DỪNG lặp lại → CHỜ (không ghi BIÊN lần hai), không hoàn",
            wr6.verdict is T.WatchVerdict.PENDING and wr6.rollback is None
            and (wr6.numbers.get("ladder") or {}).get("kind") == "STOP", str((wr6.verdict, wr6.numbers.get("ladder"))))
    # BUD-2: thang đã DỪNG nhưng +7 ngày từ bước cuối CPI7 1.300 > KPI → HOÀN về 100.000 (trước: DỪNG che vế hoàn)
    d8 = s + _days(8)
    lg2 = LED()
    a2 = step(lg2, s, 100_000.0, 110_000.0, aid="GA-ZZ-20261027-02")
    a2.watch.append({"ts": _ts(d4, 5), "verdict": "MARGINAL", "numbers": {"ladder": lad}})
    wr8 = k.evaluate(a2, [dataclass_settled(x, d8) for x in data if x.date < d8],
                     MM(as_of=d8, budget=110_000.0, spend=100_000.0, cpi7=1300.0), lg2, as_of=d8)
    h.check("B6/BUD-2 thang DỪNG rồi CPI7 1.300 > KPI sau 8 ngày → HOÀN cả thang về 100.000",
            a2.action_id in k.W.due(lg2, as_of=d8, policy=k.pol) and wr8.verdict is T.WatchVerdict.REVERT
            and wr8.rollback is not None and _close(wr8.rollback.after, 100_000.0),
            str((wr8.verdict, wr8.numbers.get("ladder"), wr8.rollback and wr8.rollback.after)))
    p = k.pc(MM(budget=110_000.0, spend=104_000.0, hi=850.0), [x for x in data if x.date < AS_OF], ledger=lg)
    bc = k.bc()
    h.check("B6 trong 14 ngày: A + B đạt nhưng lần tăng chi không ăn thêm → không tăng",
            _rid(p) not in UP_RULES and bc is not None and bc.held.held and bc.response_block,
            str((_rid(p), bc and (bc.held, bc.responses))))
    h.check("B6 ghi chú lý do cho báo cáo", any("chi không ăn thêm" in n for n in k.inp.notes), str(k.inp.notes))
    later = AS_OF + _days(5)
    ext = data + series([106_000.0] * 5, end=later - _days(1), budget=110_000.0, as_of=later)
    k.pc(MM(as_of=later, budget=110_000.0, spend=106_000.0, hi=850.0), ext, ledger=lg, as_of=later)
    h.check("B6 qua 14 ngày: hết chặn phản ứng chi", k.bc() is not None and not k.bc().response_block,
            str(k.bc() and k.bc().responses))
    # +14 ngày sau bước: chấm lại một lần để cắt ngân sách không tiêu
    d14 = s + _days(14)
    h.check("B6 +14 ngày: thang DỪNG được chấm lại (cắt ngân sách)", a.action_id in k.W.due(lg, as_of=d14,
                                                                                            policy=k.pol))
    wr = k.evaluate(a, ext, MM(as_of=d14, budget=110_000.0, spend=100_000.0), lg, as_of=d14)
    h.check("B6 ngân sách 110 ≤ 1,5 × chi 100 → không cắt, ghi đã xét", wr.rollback is None
            and (wr.numbers.get("ladder") or {}).get("trim") is True, str(wr.numbers.get("ladder")))
    wr = k.evaluate(a, ext, MM(as_of=d14, budget=200_000.0, spend=100_000.0), lg, as_of=d14)
    rb = wr.rollback
    h.check("B6 biến thể ngân sách 200 > 1,5 × chi 100 → R5_BUDGET_TRIM về 125.000",
            rb is not None and rb.rule_id is R.R5_BUDGET_TRIM and _close(rb.before, 200_000.0)
            and _close(rb.after, 125_000.0) and rb.direction is T.Direction.DOWN, str(rb and (rb.rule_id, rb.after)))
    if rb is not None:
        # sổ không có bước tăng của bot trong 28 ngày (luật "đổi ngược chiều" của classify là việc của U3 — ghi bàn giao)
        c = k.cls(rb, ledger=LED())
        h.check("B6 R5_BUDGET_TRIM phân lớp AUTO (cắt phần không tiêu, tính trên chi thực)", c.action_class is A.AUTO,
                str(c.reasons))
    a.watch.append({"ts": _ts(d14, 5), "verdict": "MARGINAL", "numbers": {"ladder": {"kind": "STOP", "trim": True}}})
    wr15 = k.evaluate(a, ext, MM(as_of=d14 + _days(1), budget=200_000.0, spend=100_000.0), lg, as_of=d14 + _days(1))
    h.check("B6 đã xét cắt → không xét cắt lần hai (vẫn chấm vế hoàn tới khi GIỮ / HOÀN)",
            a.action_id in k.W.due(lg, as_of=d14 + _days(1), policy=k.pol) and wr15.rollback is None
            and wr15.verdict is T.WatchVerdict.PENDING, str((wr15.verdict, wr15.numbers.get("ladder"))))


def _bud3(h: Harness, k: Kit) -> None:
    """BUD-3: thang +10% ngày 0, +10% ngày 4, cắt còn 130 nghìn ngày 8; CPI14 gần như không đổi nhưng CPI7 từ ngày 6 là
    1.050 > KPI. Ngày 14 (bước cuối mới giữ 6 ngày) → CHỜ, không GIỮ; ngày 15 → HOÀN theo vế CPI7 (trước: GIỮ ở ngày 14
    là phán quyết cuối, vế CPI7 không bao giờ được xét)."""
    d0 = AS_OF - _days(20)
    far = AS_OF + _days(20)
    pre = [DAY(d0 - _days(j), 98_000.0, B0, as_of=far) for j in range(30, 0, -1)]
    post = [DAY(d0 + _days(i), b * 0.985, b, as_of=far, cpi=600.0 if i <= 5 else 1050.0)
            for i in range(25) for b in [110_000.0 if i < 4 else (121_000.0 if i < 8 else 130_000.0)]]
    data = pre + post
    lg = LED()
    step(lg, d0, B0, 110_000.0, aid="GA-ZZ-20261024-01")
    step(lg, d0 + _days(4), 110_000.0, 121_000.0, aid="GA-ZZ-20261028-01")
    a3 = step(lg, d0 + _days(8), 121_000.0, 130_000.0, aid="GA-ZZ-20261101-01")

    def ev(dd: int) -> T.WatchResult:
        as_of = d0 + _days(dd)
        return k.evaluate(a3, [dataclass_settled(x, as_of) for x in data if x.date < as_of],
                          MM(as_of=as_of, cpi7=1050.0, lo=993.0, hi=1113.0, cpi14=860.0, budget=130_000.0,
                             spend=128_050.0), lg, as_of=as_of)
    w14, w15 = ev(14), ev(15)
    h.check("BUD-3 ngày 14: bước cuối mới giữ 6/7 ngày → CHỜ (không GIỮ)",
            w14.verdict is T.WatchVerdict.PENDING and (w14.numbers.get("ladder") or {}).get("kind") == "NONE",
            str((w14.verdict, w14.numbers.get("ladder"))))
    h.check("BUD-3 ngày 15: vẫn được chấm và CPI7 1.050 > KPI → HOÀN về 100.000",
            a3.action_id in k.W.due(lg, as_of=d0 + _days(15), policy=k.pol) and w15.verdict is T.WatchVerdict.REVERT
            and w15.rollback is not None and _close(w15.rollback.after, B0),
            str((w15.verdict, w15.numbers.get("ladder"), w15.rollback and w15.rollback.after)))


def _ladder_case(top_day: int, first_day: int, *, keep: bool) -> tuple[list[T.CampaignDay], T.LedgerState]:
    """Thang 100 → 120 (AS_OF − first_day) → 130 (AS_OF − top_day); install gần như không đổi sau thang (CPI biên
    ngầm định dưới ngưỡng đo được)."""
    f, t = AS_OF - _days(first_day), AS_OF - _days(top_day)
    pre = [DAY(f - _days(i), 98_000.0, B0, inst=122.5) for i in range(30, 0, -1)]
    mid = [DAY(f + _days(i), 118_000.0, 120_000.0, inst=123.5) for i in range(0, (t - f).days)]
    top = [DAY(t + _days(i), 128_000.0, 130_000.0, inst=123.5) for i in range(0, top_day)]
    lg = LED()
    step(lg, f, B0, 120_000.0, aid="GA-ZZ-20261020-01")
    a2 = step(lg, t, 120_000.0, 130_000.0, aid="GA-ZZ-20261027-02")
    if keep:
        verdict(a2, "KEEP", t + _days(7))
    return pre + mid + top, lg


def _b7_b14(h: Harness, k: Kit) -> None:
    days, lg = _ladder_case(8, 15, keep=True)
    m = MM(budget=130_000.0, spend=128_000.0, hi=850.0)
    cm = CMM(proj=1_500_000.0)
    p = k.pc(m, days, ledger=lg, cm=cm)
    h.check("B7 thang chạm +30%, giữ, GIỮ; chạm 7/7; hi80 850 → R4_SCALE_PROPOSE +30% → 169.000",
            _rid(p) == "R4_SCALE_PROPOSE" and _close(p.after, 169_000.0), str(p and (p.rule_id, p.after)))
    if p is not None:
        c = k.cls(p, ledger=lg, cm=cm)
        h.check("B7 R4_SCALE_PROPOSE phân lớp T1", c.action_class is A.T1, str(c.reasons))
        note = str(p.evidence.get("note_vi") or "")
        h.check("B7 in CPI biên ngầm định của thang vừa xong + nhãn 'dưới ngưỡng đo được'",
                p.evidence.get("implied_mcpi") is not None and p.evidence.get("implied_mcpi_label") == "dưới ngưỡng đo được"
                and "CPI biên ngầm định" in note and "dưới ngưỡng đo được" in note, note)
    days, lg = _ladder_case(10, 17, keep=True)
    p = k.pc(m, days, ledger=lg)
    bv = (p.evidence.get("budget_v3") or {}) if p is not None else {}
    h.check("B14 thang 100 → 130 kết thúc 10 ngày trước (GIỮ): mốc = thấp nhất 28 ngày 100.000 → không AUTO, chỉ "
            "R4_SCALE_PROPOSE", _rid(p) == "R4_SCALE_PROPOSE" and _close((bv.get("ladder") or {}).get("next_anchor"),
                                                                        100_000.0), str(p and (p.rule_id, bv)))
    days, lg = _ladder_case(10, 17, keep=False)
    p = k.pc(m, days, ledger=lg)
    h.check("B14 biến thể thang chưa được chấm GIỮ → không đề xuất vượt", _rid(p) not in UP_RULES, str(_rid(p)))


def _b8_b10(h: Harness, k: Kit) -> None:
    d8 = series([98_000.0] * 23 + [98e3, 97e3, 90e3, 98e3, 96e3, 85e3, 99e3], end=AS_OF - _days(1))
    p = k.pc(MM(cpi7=1150.0, lo=980.0, hi=1300.0, cpi14=1050.0), d8)
    h.check("B8 chạm 5/7, CPI7 1.150 > 1,1 × 900, CPI14 1.050 > KPI → R4_BUDGET_DOWN −10% → 90.000",
            _rid(p) == "R4_BUDGET_DOWN" and _close(p.after, 90_000.0), str(p and (p.rule_id, p.after)))
    if p is not None:
        h.check("B8 −10% phân lớp AUTO", k.cls(p).action_class is A.AUTO, str(k.cls(p).reasons))
    p = k.pc(MM(cpi7=1150.0, lo=1020.0, hi=1300.0, cpi14=1050.0), d8)
    h.check("B8 biến thể CPI7_lo80 1.020 > KPI → −20% → 80.000",
            _rid(p) == "R4_BUDGET_DOWN" and _close(p.after, 80_000.0), str(p and (p.rule_id, p.after)))
    if p is not None:
        h.check("B8 −20% (cắt ≤ 20% so chi thực) phân lớp AUTO", k.cls(p).action_class is A.AUTO, str(k.cls(p).reasons))
    d9 = series([60_000.0] * 30, end=AS_OF - _days(1))
    p = k.pc(MM(cpi7=1300.0, lo=1250.0, hi=1350.0, cpi14=1300.0, spend=60_000.0), d9, flags=[SD.FL("D04")])
    h.check("B9 chi 60% ngân sách, CPI7 1.300 → không cắt ngân sách; R3_REPAIR_TCPA như cũ",
            _rid(p) == "R3_REPAIR_TCPA", str(p and (p.rule_id, p.after)))
    p = k.pc(MM(), series([99_000.0, 98_000.0, 99_000.0], end=AS_OF - _days(1)))
    h.check("B10 chỉ 3 ngày có dữ liệu (cả 3 chạm) → không tăng (thiếu min_data_days, sửa lỗi U7)",
            _rid(p) not in UP_RULES and k.bc() is not None and not k.bc().held.held, str(k.bc() and k.bc().held))


def _b11(h: Harness, k: Kit) -> None:
    p = k.pc(MM(), _b1_days())
    if p is None:
        h.check("B11 có đề xuất như B1", False)
        return
    act = T.Action(action_id="GA-ZZ-20261106-01", proposal=p, classification=k.cls(p), state=T.ActionState.PROPOSED,
                   run_id="r", created_at=_ts(AS_OF))

    def g19(now: datetime, as_of: date) -> T.GuardResult:
        g = SimpleNamespace(run=SimpleNamespace(as_of=as_of, now=now), control=k.ctl, policy=k.pol, freeze_windows=[])
        return k.G.g19_time(act, g, T.Phase.PLAN)
    fri = g19(datetime(2026, 11, 6, 4, 0, tzinfo=UTC), AS_OF)
    h.check("B11 thứ Sáu: đề xuất có, G19 hoãn (không tự tăng T6–CN)", fri.outcome is T.GuardOutcome.DEFER,
            f"{fri.outcome} {fri.reason}")
    thu = g19(datetime(2026, 11, 5, 4, 0, tzinfo=UTC), AS_OF - _days(1))
    h.check("B11 đối chứng thứ Năm 11:00 → G19 qua", thu.outcome is T.GuardOutcome.PASS, f"{thu.outcome} {thu.reason}")


def _b12_days(ratios: Sequence[float], *, bot: bool = True) -> list[T.CampaignDay]:
    """Lịch sử 230 ngày ngân sách 100.000, chi 98.000, CPI 800. Mỗi lần NGƯỜI tăng 100 → 125 nghìn (cách nhau 30 ngày,
    > 90 ngày trước hôm nay) có CPI biên = r × CPI trước, rồi người hạ về 100 nghìn sau 16 ngày. Một bước của BOT
    100 → 110 nghìn (ngày −80, CPI biên cực xấu) phải bị loại khỏi tiền lệ."""
    start = AS_OF - _days(230)
    by: dict[date, T.CampaignDay] = {}
    d = start
    while d < AS_OF:
        by[d] = DAY(d, 98_000.0, B0, inst=122.5)
        d += _days(1)
    n = len(ratios)
    for i, r in enumerate(ratios):
        e = AS_OF - _days(110 + 30 * (n - 1 - i))
        by[e] = DAY(e, 110_000.0, 125_000.0, inst=122.5)
        for j in range(1, 16):
            by[e + _days(j)] = DAY(e + _days(j), 120_000.0, 125_000.0, inst=122.5 + 22_000.0 / (r * 800.0))
    if bot:
        e = AS_OF - _days(80)
        for j in range(0, 16):
            by[e + _days(j)] = DAY(e + _days(j), 108_000.0, 110_000.0, inst=122.6)
    return [by[x] for x in sorted(by)][:-7] + series(B1_LAST7, end=AS_OF - _days(1))


def _b12(h: Harness, k: Kit) -> None:
    lg = LED()
    step(lg, AS_OF - _days(80), B0, 110_000.0, aid="GA-ZZ-20260818-01")
    step(lg, AS_OF - _days(64), 110_000.0, B0, rule=R.R4_BUDGET_DOWN, aid="GA-ZZ-20260903-01")
    p = k.pc(MM(), _b12_days([4.2, 1.7, 4.2, 2.2]), ledger=lg)
    pr = (p.evidence.get("precedent") or {}) if p is not None else {}
    h.check("B12 4 lần người tăng, CPI biên ÷ CPI trước [4,2; 1,7; 4,2; 2,2] → M_camp 3,2 (bước của bot bị loại)",
            _close(pr.get("m_camp"), 3.2, 1e-4) and pr.get("n") == 4, str(pr))
    h.check("B12 CPI7 800 × 3,2 = 2.560 > KPI → R4_SCALE_BUDGET +20% kèm precedent_block, in CPI biên dự kiến",
            _rid(p) == "R4_SCALE_BUDGET" and _close(p.after, 120_000.0) and p.evidence.get("precedent_block") is True
            and _close(p.evidence.get("expected_marginal_cpi"), 2560.0, 1e-4)
            and "2.560" in str(p.evidence.get("note_vi")), str(p and (p.rule_id, p.evidence.get("note_vi"))))
    if p is not None:
        c = k.cls(p, ledger=lg)
        h.check("B12 cổng tiền lệ → T1", c.action_class is A.T1 and any("tiền lệ" in r for r in c.reasons),
                str(c.reasons))
    # BUD-1: lượt thật chỉ nạp 60 ngày vào `days`; tiền lệ phải đọc chuỗi DÀI (facts.precedent_history → history)
    full = _b12_days([4.2, 1.7, 4.2, 2.2])
    last60 = [x for x in full if x.date >= AS_OF - _days(60)]
    p60 = k.pc(MM(), last60, ledger=lg)
    pr60 = (p60.evidence.get("precedent") or {}) if p60 is not None else {}
    ph = k.pc(MM(), last60, ledger=lg, history=full)
    prh = (ph.evidence.get("precedent") or {}) if ph is not None else {}
    h.check("BUD-1 chỉ 60 ngày: không thấy lần tăng nào của người (n = 0, không chặn) — đúng lỗi cũ",
            not pr60.get("n") and not (p60 is not None and p60.evidence.get("precedent_block")), str(pr60))
    h.check("BUD-1 có chuỗi dài: thấy đủ 4 lần (> 90 ngày trước) → precedent_block, T1",
            prh.get("n") == 4 and ph is not None and ph.evidence.get("precedent_block") is True
            and k.cls(ph, ledger=lg).action_class is A.T1, str(prh))
    pol = _policy(precedent_portfolio_x=1.61)
    p = k.pc(MM(), _b12_days([4.2, 2.2], bot=False), pol=pol)
    pr = (p.evidence.get("precedent") or {}) if p is not None else {}
    h.check("B12 biến thể 2 lần đo → không áp cổng, AUTO; in 'ước theo hệ số danh mục 1,61 = 1.288'",
            _rid(p) == "R4_SCALE_BUDGET" and p.evidence.get("precedent_block") is False and pr.get("m_camp") is None
            and _close(pr.get("portfolio_mcpi"), 1288.0, 1e-4) and "1,61" in str(p.evidence.get("note_vi"))
            and "1.288" in str(p.evidence.get("note_vi")), str(p and p.evidence.get("note_vi")))
    if p is not None:
        h.check("B12 biến thể phân lớp AUTO", k.cls(p).action_class is A.AUTO, str(k.cls(p).reasons))


def _b13(h: Harness, k: Kit) -> None:
    s = AS_OF - _days(4)
    days = (series([98_000.0] * 20, end=s - _days(1))
            + series([105_000.0, 109_000.0, 101_000.0, 108_000.0], end=AS_OF - _days(1), budget=110_000.0))
    lg = LED()
    step(lg, s, B0, 110_000.0, aid="GA-ZZ-20261102-01")
    p = k.pc(MM(budget=110_000.0, spend=106_000.0), days, ledger=lg)
    bc = k.bc()
    h.check("B13 sau +10%: chỉ đếm 3 ngày sau lần đổi (cần 3/3), ngày chạm ngân sách CŨ không tính → không tăng",
            _rid(p) not in UP_RULES and bc is not None and not bc.held.held and bc.held.since == s
            and bc.held.days == 3, str(bc and bc.held))


def _b15(h: Harness, k: Kit) -> None:
    s = AS_OF - _days(14)
    days = ([DAY(s - _days(i), 100_000.0, B0, cpi=777.0) for i in range(30, 0, -1)]
            + [DAY(s, 105_000.0, 120_000.0, cpi=777.0)]
            + [DAY(s + _days(i), 108_000.0, 120_000.0 if i < 7 else 130_000.0, cpi=825.0) for i in range(1, 8)]
            + [DAY(s + _days(i), 117_600.0, 130_000.0, cpi=825.0) for i in range(8, 14)])
    lg = LED()
    step(lg, s, B0, 120_000.0, aid="GA-ZZ-20261023-01")
    a2 = step(lg, s + _days(7), 120_000.0, 130_000.0, aid="GA-ZZ-20261030-01")
    m = MM(cpi7=820.0, hi=900.0, budget=130_000.0, spend=117_600.0)
    wr = k.evaluate(a2, days, m, lg, as_of=AS_OF)
    lad = wr.numbers.get("ladder") or {}
    h.check("B15 r_max = 1,12 ÷ (1 + 0,12 × 0,777) − 1 ≈ 2,4% → kẹp 5%; CPI14 +6,2% > 5% → hoàn cả thang về 100.000",
            wr.verdict is T.WatchVerdict.REVERT and lad.get("kind") == "REVERT_FULL" and _close(lad.get("r_max"), 0.0245, 2e-2)
            and _close(lad.get("threshold"), 0.05) and _close(lad.get("rise"), 825.0 / 777.0 - 1.0, 1e-3)
            and wr.rollback is not None and _close(wr.rollback.after, 100_000.0),
            str((wr.verdict, {x: lad.get(x) for x in ("kind", "r_max", "threshold", "rise", "delta_spend", "why")})))
    wr = k.evaluate(a2, days, m, lg, as_of=AS_OF, pol=_policy(revert_rise_floor_pct=15, revert_rise_cap_pct=15))
    h.check("B15 đối chứng ngưỡng cố định 15% (bản v3) → GIỮ thang", wr.verdict is T.WatchVerdict.KEEP
            and (wr.numbers.get("ladder") or {}).get("kind") == "KEEP", str(wr.numbers.get("ladder")))


def _b16_b17(h: Harness, k: Kit) -> None:
    days = (series([68_000.0] * 20, end=AS_OF - _days(21), budget=70_000.0)
            + series([90_000.0] + [98_000.0] * 12 + B1_LAST7, end=AS_OF - _days(1)))
    p = k.pc(MM(), days)
    h.check("B16 ngân sách thấp nhất 28 ngày 70.000 → 120.000 ÷ 70.000 = × 1,71",
            _rid(p) == "R4_SCALE_BUDGET" and _close(p.evidence.get("cum28_x"), 120_000.0 / 70_000.0, 1e-3)
            and _close(p.evidence.get("floor28"), 70_000.0), str(p and (p.rule_id, p.evidence.get("cum28_x"))))
    if p is not None:
        c = k.cls(p)
        h.check("B16 luỹ kế 28 ngày > × 1,5 → T1", c.action_class is A.T1 and any("luỹ kế 28 ngày" in r for r in c.reasons),
                str(c.reasons))
    # B17 — bật camp máy tạo 300.000/ngày khi Σ ngân sách ENABLED ô 120.000, ô 3.000.000 / 30 ngày
    import google_ads_update as W
    from autopilot_core import budget_ladder as BL
    ceil = BL.cell_daily_ceiling(PLAN, 30, float(W.HARD_CELL_DAILY_CEILING_X))
    h.check("B17 trần ô của writer = 1,5 × 100.000 < 120.000 + 300.000 (writer CELL_CEILING)",
            _close(ceil, 150_000.0) and 120_000.0 + 300_000.0 > ceil, str(ceil))
    # engine tính trước trần ô của writer cho lệnh tăng (để không bị writer từ chối CELL_CEILING)
    p = k.pc(MM(), _b1_days(), cell_sum=40_000.0)
    h.check("trần ô writer: camp khác 40.000 → còn chỗ 110.000 → B1 +20% cắt còn 110.000",
            _rid(p) == "R4_SCALE_BUDGET" and _close(p.after, 110_000.0), str(p and (p.rule_id, p.after)))
    p = k.pc(MM(), _b1_days(), cell_sum=48_000.0)
    h.check("trần ô writer: còn chỗ 102.000 (+2% < bước tối thiểu 5%) → không đề xuất",
            _rid(p) not in UP_RULES and any("trần ô" in n for n in k.inp.notes), str((_rid(p), k.inp.notes)))
    orig = k.P._writer_cell_x
    k.P._writer_cell_x = lambda: None
    try:
        p = k.pc(MM(), _b1_days(), cell_sum=0.0)
    finally:
        k.P._writer_cell_x = orig
    h.check("trần ô writer đọc lỗi → không tăng (đọc lỗi = từ chối)", _rid(p) not in UP_RULES, str(_rid(p)))
    # BUD-7: camp `unmanaged_assign` của ô (người quản, 40.000/ngày đang chạy) vào Σ ngân sách ô như writer cộng
    import dataclasses as _dc
    ctl_u = _dc.replace(k.ctl, unmanaged_assign={"509": CELL})
    bun = SD.BUNDLE(days=[DAY(AS_OF - _days(i), 39_000.0, 40_000.0, cid="509") for i in range(1, 4)]
                    + [DAY(AS_OF - _days(i), 1_000.0, 50_000.0, cid="510") for i in range(1, 4)])
    bun.settings_latest = {"502": {"campaign.status": "PAUSED"}, "503": {"campaign.status": "PAUSED"}}
    live = k.P.cell_live_budgets(ctl_u, bun, {CID: MM()})
    h.check("BUD-7 Σ ngân sách ô của engine gồm camp unmanaged_assign (40.000) như writer; camp không khai thì không",
            live.get("509") == (CELL, 40_000.0) and live.get(CID) == (CELL, B0) and "510" not in live, str(live))
    p = k.pc(MM(), _b1_days(), cell_sum=sum(v for c, (cl, v) in live.items() if cl == CELL and c != CID))
    h.check("BUD-7 còn chỗ 150.000 − 40.000 = 110.000 → +20% cắt còn 110.000 (writer không còn từ chối CELL_CEILING)",
            _rid(p) == "R4_SCALE_BUDGET" and _close(p.after, 110_000.0), str(p and (p.rule_id, p.after)))
    # BUD-7 (vòng chốt): camp được quản 502 cùng ô ENABLED chưa có dòng ngày / chỉ số, ảnh chụp cài đặt 60.000 → vào Σ
    # (như writer check_cell_ceiling đọc live); không đọc được ngân sách → Σ không biết → R4 không tăng
    bun2 = SD.BUNDLE(days=[])
    bun2.settings_latest = {"502": {"campaign.status": "ENABLED", "campaignBudget.amountMicros": "60000"},
                            "503": {"campaign.status": "PAUSED"}}
    live2 = k.P.cell_live_budgets(k.ctl, bun2, {CID: MM()})
    h.check("BUD-7 camp được quản ENABLED chưa có dòng ngày nhưng có ảnh chụp cài đặt 60.000 → được cộng vào Σ ô",
            live2.get("502") == (CELL, 60_000.0), str(live2))
    p = k.pc(MM(), _b1_days(), cell_sum=sum(v for c, (cl, v) in live2.items() if cl == CELL and c != CID))
    h.check("BUD-7 Σ khác 60.000 → còn chỗ 90.000 < 100.000 hiện tại → không đề xuất tăng (writer sẽ từ chối)",
            _rid(p) not in UP_RULES, str(p and (p.rule_id, p.after)))
    bun3 = SD.BUNDLE(days=[])
    bun3.settings_latest = {"503": {"campaign.status": "PAUSED"}}
    live3 = k.P.cell_live_budgets(k.ctl, bun3, {CID: MM()})
    h.check("BUD-7 camp cùng ô có thể ENABLED mà không đọc được ngân sách → giá trị 'không biết' (None), không coi là 0",
            "502" in live3 and live3["502"][1] is None, str(live3))
    k.pc(MM(), _b1_days())
    k.inp.cell_budget_sum, k.inp.cell_budget_unknown = 0.0, ["502"]
    camp = k.ctl.campaigns[CID]
    p = k.P.plan_campaign(camp, ctx=k.ctx, control=k.ctl, policy=k.pol, metrics=MM(), cell=CMM(),
                          regime=T.CellRegime.NEUTRAL, quality=QQ(), flags=[], integrity=SD.OK_INTEGRITY(),
                          ledger=LED(), as_of=AS_OF, inputs=k.inp)
    h.check("BUD-7 Σ ô không biết (camp 502) → R4 không tăng, ghi chú nêu camp (đọc lỗi = từ chối)",
            _rid(p) not in UP_RULES and any("502" in n and "không tăng" in n for n in k.inp.notes),
            str((_rid(p), k.inp.notes[-2:])))
    pe = T.Proposal(product=Fk.FAKE_CODE, customer_id=Fk.FAKE_ACCOUNT, campaign_id=CID, app_id=Fk.FAKE_APP, cell=CELL,
                    rule_id=R.STRUCT_ENABLE, field=F.STATUS, before="PAUSED", after="ENABLED", step_pct=None,
                    direction=T.Direction.UP, currency=Fk.FAKE_CURRENCY, evidence={"delta_spend_day": 300_000.0},
                    expectation=None, rollback_condition=None, review_date=None, is_increase=True)
    over = k.C.overspend_after(pe, CMM())
    h.check("B17 Δ chi = ngân sách live của camp bật → vượt chi tháng ≫ 30% (classify CẤM)",
            over is not None and over > 30.0, str(over))
    # money F1: ô bị phanh LTV/CAC k = 0,7 (phong bì máy 2.100.000), dự phóng đúng bằng phong bì: bật camp máy tạo Δ
    # 30.000/ngày vượt phong bì k 36% → T2 (trước: AUTO vì so kế hoạch gốc 3.000.000); G15 lớp AUTO cũng chặn
    import dataclasses as _dc2
    base = k.ctl.campaigns[CID]
    ctl_k = _dc2.replace(k.ctl, campaigns={**k.ctl.campaigns, "9001": _dc2.replace(
        base, campaign_id="9001", registered=True, purpose="thematic",
        allowed_levers=[F.DAILY_BUDGET, F.STATUS, F.AD_GROUP_STATUS, F.AD_STATUS, F.AD_GROUP_CREATE])})
    cm_k = _dc2.replace(CMM(proj=2_100_000.0), budget_factor=0.7, monthly_budget_eff=2_100_000.0)
    pk = _dc2.replace(pe, campaign_id="9001", evidence={"delta_spend_day": 30_000.0, "entity": "campaign"},
                      source="structure")
    ck = k.C.classify(pk, ctx=k.ctx, control=ctl_k, policy=k.pol, cells={CELL: cm_k}, quality={}, ledger=LED(),
                      as_of=AS_OF)
    h.check("money F1: bật camp máy tạo vượt phong bì k (kế hoạch × 0,7) → T2, không AUTO",
            ck.action_class is A.T2 and any("phong bì LTV/CAC" in r for r in ck.reasons),
            str((ck.action_class, ck.reasons)))
    ck0 = k.C.classify(pk, ctx=k.ctx, control=ctl_k, policy=k.pol,
                       cells={CELL: _dc2.replace(cm_k, budget_factor=None, monthly_budget_eff=None)}, quality={},
                       ledger=LED(), as_of=AS_OF)
    h.check("money F1 đối chứng: không phanh k (dự phóng 2,85 tr ≤ kế hoạch 3 tr) → không lý do phong bì k",
            not any("phong bì LTV/CAC" in r for r in ck0.reasons), str((ck0.action_class, ck0.reasons)))
    from uac_autopilot import guards as GU
    from uac_autopilot._selftests import selftest_guards as SG

    def g15_k(eff: Optional[float]) -> Any:
        def mut(fx: Any) -> None:
            c = fx.cells[Fk.CELL_M1]          # kế hoạch 60.000; k = 0,7 → phong bì 42.000; dự phóng đúng 42.000
            fx.cells[Fk.CELL_M1] = _dc2.replace(c, budget_factor=0.7 if eff else None, monthly_budget_eff=eff,
                                                projected_month_spend=42_000.0)
            p0 = SG._proposal(F.STATUS, "PAUSED", "ENABLED", R.STRUCT_ENABLE)
            fx.p = _dc2.replace(p0, evidence={"delta_spend_day": 500.0, "entity": "campaign"})
            fx.cls = A.AUTO
        act, g = SG.build(mut)
        return GU.g15_absolute(act, g)
    rk, r0 = g15_k(42_000.0), g15_k(None)
    h.check("money F1: G15 lớp AUTO chặn bật camp máy tạo khi dự phóng vượt phong bì k (42.000); không k → qua",
            not rk.passed and r0.passed, str((rk.reason, r0.reason)))
    # money F1 (vòng chốt) — thứ tự trong cùng lượt: STRUCT_ENABLE AUTO tự nó trong phong bì k (40.000 + 27 × 70 =
    # 41.890 ≤ 42.000) áp trước → executor.advance_context cộng dồn dự phóng → R4 AUTO (lúc lập kế hoạch cũng trong k)
    # chạy sau trên dự phóng 43.780 > 42.000 → G15 chặn (trước: chỉ so kế hoạch gốc, cho qua)
    from uac_autopilot import executor as EXm

    def mk15(proj: float, p_fn: Any) -> tuple:
        def mut(fx: Any) -> None:
            c = fx.cells[Fk.CELL_M1]
            fx.cells[Fk.CELL_M1] = _dc2.replace(c, budget_factor=0.7, monthly_budget_eff=42_000.0,
                                                projected_month_spend=proj)
            fx.p = p_fn()
            fx.cls = A.AUTO
            cs = fx.control.cells[Fk.CELL_M1]
            cs.plan = [_dc2.replace(x, daily_budget_ceiling=99_999.0) for x in cs.plan]
        return SG.build(mut)
    a1, g1 = mk15(40_000.0, lambda: _dc2.replace(SG._proposal(F.STATUS, "PAUSED", "ENABLED", R.STRUCT_ENABLE),
                                                 evidence={"delta_spend_day": 70.0, "entity": "campaign"}))
    r1 = GU.g15_absolute(a1, g1)
    g2 = EXm.advance_context(g1, a1, T.ExecResult(action_id=a1.action_id, state=T.ActionState.EXECUTED,
                                                  writer_outcome="APPLIED", exit_code=0),
                             datetime(2026, 11, 4, 11, tzinfo=UTC))
    a3, _g3 = mk15(40_000.0, lambda: SG._proposal(F.DAILY_BUDGET, 1500.0, 1570.0, R.R4_SCALE_BUDGET))
    r3 = GU.g15_absolute(a3, g2)
    a4, g4 = mk15(40_000.0, lambda: SG._proposal(F.DAILY_BUDGET, 1500.0, 1570.0, R.R4_SCALE_BUDGET))
    r4 = GU.g15_absolute(a4, g4)
    h.check("money F1: STRUCT_ENABLE AUTO áp trước rồi R4 AUTO cùng ô → G15 chặn R4 (dự phóng cộng dồn vượt phong bì k); "
            "R4 đứng một mình trong k → qua", r1.passed and not r3.passed and r4.passed,
            str((r1.reason, r3.reason, r4.reason)))
    # money F3: bật camp test — Δ chi/ngày vẫn = ngân sách live (I3, không bao giờ 0); phần giữ chỗ ĐÃ cộng vào dự phóng ô
    # (stats.apply_test_reserve → test_reserve_unspent_daily) không cộng lần hai ở classify / G15 / executor
    pt = _dc2.replace(pe, rule_id=R.STRUCT_ENABLE, evidence={"delta_spend_day": 300_000.0, "entity": "campaign",
                                                             "purpose": "test", "reserved_daily_counted": 300_000.0})
    cm_r = CMM()
    k.S.apply_test_reserve(cm_r, 300_000.0)
    o_res, o_raw = k.C.overspend_after(pt, cm_r), k.C.overspend_after(pt, CMM())
    o_fake = k.C.overspend_after(pt, CMM(proj=float(cm_r.projected_month_spend)))
    h.check("money F3: ô đã giữ chỗ cho camp test → bật camp test không cộng Δ lần hai (dự phóng sau = dự phóng đã giữ "
            "chỗ); ô CHƯA áp giữ chỗ → cộng đủ ngân sách live (evidence không tự nới được phong bì)",
            o_res is not None and o_raw is not None and o_fake is not None
            and abs(o_res - (float(cm_r.projected_month_spend) / float(cm_r.monthly_budget) - 1) * 100) < 1e-3
            and o_fake > o_res + 1.0 and o_raw > o_res - 1e-9, str((o_res, o_raw, o_fake)))
    h.check("money F3: thiếu delta_spend_day vẫn CẤM (giữ chỗ không thay được Δ)",
            k.C.overspend_after(_dc2.replace(pt, evidence={"reserved_daily_counted": 300_000.0}), cm_r) is None)

    def g15_res(reserve: bool) -> Any:
        def mut(fx: Any) -> None:
            c = fx.cells[Fk.CELL_M1]          # kế hoạch 60.000; dự phóng 59.500 đã gồm 1.000 giữ chỗ (500/ngày × 2 ngày)
            c2 = _dc2.replace(c, projected_month_spend=59_500.0, days_elapsed=int(c.days_in_month) - 2)
            if reserve:
                c2.test_reserved_daily, c2.test_reserve_unspent_daily = 500.0, 500.0
            fx.cells[Fk.CELL_M1] = c2
            p0 = SG._proposal(F.STATUS, "PAUSED", "ENABLED", R.STRUCT_ENABLE)
            fx.p = _dc2.replace(p0, evidence={"delta_spend_day": 500.0, "entity": "campaign", "purpose": "test",
                                              "reserved_daily_counted": 500.0})
            fx.cls = A.AUTO
        act, g = SG.build(mut)
        return GU.g15_absolute(act, g), g, act
    (rr, g_r, act_r), (rn, _g, _a) = g15_res(True), g15_res(False)
    h.check("money F3: G15 — ô đã giữ chỗ 500/ngày → bật camp test 500/ngày qua (59.500 ≤ 60.000); ô chưa giữ chỗ → "
            "cộng đủ 2 × 500 = 60.500 → chặn",
            rr.passed and not rn.passed, str((rr.reason, rn.reason)))
    from uac_autopilot import executor as EXg
    g2 = EXg.advance_context(g_r, act_r, T.ExecResult(action_id=act_r.action_id, state=T.ActionState.EXECUTED,
                                                      writer_outcome="APPLIED", exit_code=0),
                             datetime(AS_OF.year, AS_OF.month, AS_OF.day, 12, tzinfo=UTC))
    c_after = g2.cells[Fk.CELL_M1]
    h.check("money F3: executor sau khi bật — dự phóng ô không cộng phần đã giữ chỗ, giữ chỗ coi như đã dùng (lệnh sau "
            "không dùng lại)",
            abs(float(c_after.projected_month_spend) - 59_500.0) < 1e-6
            and float(getattr(c_after, "test_reserve_unspent_daily", -1)) == 0.0,
            str((c_after.projected_month_spend, getattr(c_after, "test_reserve_unspent_daily", None))))
    # money F3 (vòng chốt): gia hạn camp test ĐANG CHẠY (T_EXTEND) — chi kỳ vọng của camp test (50.000/ngày) đã nằm trong
    # dự phóng ô tới hết tháng → không đếm hai lần (trước: Δ = ngân sách ngày cộng thêm → vượt chi ảo → CẤM gia hạn).
    # Số khai trong evidence bị kẹp theo chi kỳ vọng của ô; thiếu in_projection_daily → tính đủ Δ (chặt hơn)
    pex = _dc2.replace(pe, rule_id=R.T_EXTEND, field=F.END_DATE, before="2026-11-22", after="2026-11-29",
                       evidence={"delta_spend_day": 50_000.0, "test_id": "X", "extend_days": 7,
                                 "in_projection_daily": 50_000.0})
    cm_x = CMM(proj=2_850_000.0)
    o_ext = k.C.overspend_after(pex, cm_x)
    o_ext_raw = k.C.overspend_after(_dc2.replace(pex, evidence={"delta_spend_day": 50_000.0, "test_id": "X"}), cm_x)
    h.check("money F3: T_EXTEND camp test đang chạy — vượt chi sau lệnh = vượt chi của dự phóng hiện có (không cộng Δ lần "
            "hai); thiếu in_projection_daily → cộng đủ Δ",
            o_ext is not None and o_ext_raw is not None
            and abs(o_ext - (2_850_000.0 / float(cm_x.monthly_budget) - 1) * 100) < 1e-3 and o_ext_raw > o_ext + 1.0,
            str((o_ext, o_ext_raw)))


# ============================================================================ BV2 — luật cũ bỏ, U7, TIGHTEN
def _bv2(h: Harness, k: Kit) -> None:
    from uac_autopilot import config as CF
    d = _b1_days()
    p = k.pc(MM(cpi7=950.0, hi=1000.0, cpi14=950.0), d, flags=[SD.FL("D01"), SD.FL("D17", cid=None, cell=CELL)],
             cm=SD.CM(CELL, kpi=KPI, mb=PLAN, pace=0.9, cpi_mtd=850.0, proj=2_400_000.0))
    h.check("R5B_VOLUME_BUDGET không còn sinh (D01 + D17 + XANH, volume chậm)", _rid(p) != "R5B_VOLUME_BUDGET",
            str(_rid(p)))
    # U7 chỉ đếm ngày có dữ liệu: 7 ngày lịch nhưng mới về 3 ngày
    rows = series([98_000.0] * 3, end=AS_OF - _days(5))
    m = k.S.campaign_metrics(rows, as_of=AS_OF, policy=k.pol, platform=T.Platform.ANDROID)
    h.check("U7 đã sửa: 3 ngày có dữ liệu → U7 = 294 ÷ 300 (không 294 ÷ 700), bị giới hạn ngân sách",
            _close(m.u7, 0.98) and m.extra.get("u7_days") == 3 and m.budget_state is T.BudgetState.LIMITED,
            str((m.u7, m.extra.get("u7_days"), m.budget_state)))
    # TIGHTEN_RULES scale_v3: siết nhận, nới từ chối; khối đã siết đổi đúng bước
    def errs(block: dict) -> list[str]:
        raw = copy.deepcopy(Fk.SAMPLE_POLICY)
        raw[Fk.FAKE_CODE] = block
        return CF.validate_policy(raw)
    h.check("TIGHTEN scale_v3.step_pct 10 → 5 (siết) nhận", not errs({"scale_v3": {"step_pct": 5}}))
    h.check("TIGHTEN scale_v3.strong_step_pct 20 → 25 (nới) từ chối", bool(errs({"scale_v3": {"strong_step_pct": 25}})))
    h.check("TIGHTEN scale_v3.ladder_max_pct 30 → 50 (nới) từ chối", bool(errs({"scale_v3": {"ladder_max_pct": 50}})))
    h.check("TIGHTEN scale_v3.hit_days_min 4 → 5 (siết) nhận", not errs({"scale_v3": {"hit_days_min": 5}}))
    h.check("TIGHTEN scale_v3.precedent_min_events 3 → 4 (nới) từ chối",
            bool(errs({"scale_v3": {"precedent_min_events": 4}})))
    p = k.pc(MM(cpi7=880.0, hi=950.0, cpi14=950.0), d, q=QQ(T.QualityState.DATA_MISSING), pol=_policy(step_pct=5))
    h.check("khối đã siết step_pct 5 → bước +5% → 105.000", _rid(p) == "R4_SCALE_BUDGET" and _close(p.after, 105_000.0),
            str(p and p.after))
    p = k.pc(MM(), d, pol=_policy(strong_step_pct=15))
    h.check("khối đã siết strong_step_pct 15 → B1 bước +15% → 115.000", _close(p and p.after, 115_000.0),
            str(p and p.after))


# ============================================================================ BV3 — bão hoà từ lịch sử
def _bv3(h: Harness, k: Kit) -> None:
    e = AS_OF - _days(40)
    by = {}
    for i in range(70, 40, -1):
        by[AS_OF - _days(i)] = DAY(AS_OF - _days(i), 78_000.0, 80_000.0, inst=97.5)
    by[e] = DAY(e, 90_000.0, B0, inst=105.0)
    for i in range(39, 7, -1):
        by[AS_OF - _days(i)] = DAY(AS_OF - _days(i), 98_000.0, B0, inst=97.5 + 20_000.0 / 1500.0)
    days = [by[x] for x in sorted(by)] + series(B1_LAST7, end=AS_OF - _days(1))
    p = k.pc(MM(hi=850.0), days, cm=CMM(proj=2_000_000.0))
    bv = (p.evidence.get("budget_v3") or {}) if p is not None else {}
    h.check("BV3 lần người tăng 80 → 100 nghìn 40 ngày trước, |z| ≥ 2 và CPI biên 1.500 > KPI → trần mềm 80.000",
            _close(bv.get("saturation_level"), 80_000.0) and "lịch sử" in str(bv.get("saturation_why")), str(bv))
    h.check("BV3 điểm bão hoà từ lịch sử chặn tăng quá trần mềm → chỉ R4_SCALE_PROPOSE",
            _rid(p) == "R4_SCALE_PROPOSE", str(p and (p.rule_id, p.after)))
    if p is not None:
        h.check("BV3 R4_SCALE_PROPOSE → T1", k.cls(p, cm=CMM(proj=2_000_000.0)).action_class is A.T1,
                str(k.cls(p, cm=CMM(proj=2_000_000.0)).reasons))
    pol = _policy(saturation_seed_from_history=False)
    p = k.pc(MM(hi=850.0), days, pol=pol, cm=CMM(proj=2_000_000.0))
    h.check("BV3 đối chứng tắt khởi tạo từ lịch sử → R4_SCALE_BUDGET (+20%)", _rid(p) == "R4_SCALE_BUDGET",
            str(p and (p.rule_id, p.after)))


# ============================================================================ BV4 — test đang mở (testing_uac thật)
def _bv4(h: Harness, tmp: Path) -> None:
    from uac_autopilot import diagnose as D
    from uac_autopilot import policy as P
    from uac_autopilot import testing_uac as TU
    from uac_autopilot._selftests import selftest_testing as STT
    with Fk.fake_root(tmp / "bv4") as fr:
        s = STT.Sim(fr)
        s.open_camp_test()
        fx = s.fx
        as_of = STT.day(3).date()
        tc = STT.TEST_CAMP
        eff = fx.C.effective_control(fx.ctl, fx.state)
        h.check("BV4 camp test đăng ký qua effective_control (purpose test)",
                tc in eff.campaigns and eff.campaigns[tc].purpose == "test", str(sorted(eff.campaigns)))
        frozen, cells_open, reserve, err = P.test_state(fx.state, list(eff.cells), as_of=as_of)
        h.check("BV4 test_state: camp test đóng băng, ô cha có test mở, giữ chỗ phong bì > 0",
                tc in frozen and STT.CELL in cells_open and reserve.get(STT.CELL, 0.0) > 0 and not err,
                str((frozen, cells_open, reserve, err)))
        mc_ok = T.MCPI(7.0, 6.0, 8.0, 3.0, True, "control")
        metrics = {"501": SD.M("501", cpi7=6.0, cpi14=6.0, hi=6.3, tcpa=8.0, budget=1000.0, u7=0.95, limited=True,
                               mcpi=mc_ok),
                   "502": SD.M("502", cpi7=9.0, cpi14=9.0, tcpa=8.5, budget=1500.0, u7=0.95, limited=True),
                   tc: SD.M(tc, cpi7=12.5, lo=12.0, cpi14=11.5, tcpa=9.5, budget=300.0, u7=0.95, limited=True)}
        hit = [DAY(as_of - _days(i), 295.0, 300.0, as_of=as_of, cpi=8.0, cid=tc) for i in range(1, 11)]
        flags = [SD.FL("D01", "501"), SD.FL("D01", "502"), SD.FL("D04", tc), SD.FL("D01", tc)]
        quality = {c: SD.Q(c, cell=STT.CELL) for c in metrics}
        bundle = SD.BUNDLE(days=hit)

        def run_plan(ledger: T.LedgerState) -> tuple[T.PlanResult, T.CellMetrics]:
            cm = SD.CM(STT.CELL, b=1.0, envelope=2000.0, expected=1900.0)
            res = P.plan(fx.pctx, eff, fx.pol, bundle, metrics, {STT.CELL: cm}, quality, flags, SD.OK_INTEGRITY(),
                         ledger, [], as_of=as_of)
            return res, cm
        res, cm = run_plan(fx.state)
        tprops = [p for p in res.proposals if p.campaign_id == tc]
        h.check("BV4 camp test: không R3–R6, không lệnh tăng (đóng băng luật số, §D.5)",
                not any(p.rule_id.value.startswith(("R3", "R4", "R5", "R6")) or p.is_increase for p in tprops),
                str([(p.rule_id, p.after) for p in tprops]))
        h.check("BV4 camp test nằm trong danh sách đóng băng kèm lý do",
                any("camp test đang mở" in r for r in res.frozen.get(tc, [])), str(res.frozen.get(tc)))
        r8 = [p for p in res.proposals if p.rule_id in (R.R8_REALLOC_CUT, R.R8_REALLOC_ADD)]
        h.check("BV4 R8 tắt ở ô cha có test mở", not r8 and any("R8 tắt" in n for n in res.notes),
                str([(p.campaign_id, p.rule_id) for p in r8]))
        res_free, _ = run_plan(T.LedgerState(product=Fk.FAKE_CODE))
        r8f = {(p.campaign_id, p.rule_id.value) for p in res_free.proposals
               if p.rule_id in (R.R8_REALLOC_CUT, R.R8_REALLOC_ADD)}
        h.check("BV4 đối chứng không có test → R8 dời được (camp test máy tạo không tham gia R8)",
                ("502", "R8_REALLOC_CUT") in r8f and ("501", "R8_REALLOC_ADD") in r8f
                and not any(c == tc for c, _ in r8f), str(r8f))
        good = SD.M(tc, cpi7=8.0, cpi14=8.5, hi=8.4, tcpa=9.5, budget=300.0, u7=0.98, limited=True)
        pt = P.plan_campaign(eff.campaigns[tc], ctx=fx.pctx, control=eff, policy=fx.pol, metrics=good,
                             cell=SD.CM(STT.CELL), regime=T.CellRegime.NEUTRAL, quality=quality[tc], flags=[],
                             integrity=SD.OK_INTEGRITY(), ledger=T.LedgerState(product=Fk.FAKE_CODE), as_of=as_of,
                             inputs=P.CampaignInputs(days=hit, quality_level=T.QualityLevel.CAMPAIGN))
        h.check("BV4 camp test (purpose test) không nhận R4 kể cả khi chưa nằm trong tập đóng băng",
                _rid(pt) not in UP_RULES, str(_rid(pt)))
        res_amt = float(reserve.get(STT.CELL) or 0.0)
        h.check("BV4 phong bì ngày ô cha trừ phần giữ chỗ cho camp test",
                _close(cm.envelope_day, 2000.0 - res_amt) and _close(getattr(cm, "test_reserved_daily", None), res_amt),
                str((cm.envelope_day, res_amt)))
        fl = D.diagnose(fx.pctx, eff, fx.pol, bundle, metrics, {STT.CELL: cm}, quality, SD.OK_INTEGRITY(), fx.state,
                        as_of=as_of)
        d15 = [f for f in fl if f.code.value == "D15" and f.campaign_id == tc]
        h.check("BV4 D15 bắn cho camp test dưới 50 × tCPA (không còn miễn)",
                bool(d15) and d15[0].detail.get("purpose") == "test", str([f.detail for f in d15]))
        flags15 = flags + [SD.FL("D15", tc, budget_x_tcpa=31.6, min_x_tcpa=50.0, purpose="test")]
        res15 = P.plan(fx.pctx, eff, fx.pol, bundle, metrics, {STT.CELL: SD.CM(STT.CELL)}, quality, flags15,
                       SD.OK_INTEGRITY(), fx.state, [], as_of=as_of)
        man = [p for p in res15.manual if p.campaign_id == tc and p.rule_id is R.R9_CONSOLIDATE]
        h.check("BV4 việc tay cấp vốn cho camp test thiếu ngân sách nêu camp máy tạo",
                bool(man) and "máy tạo" in man[0].manual_text, str([p.manual_text for p in man]))
        # đọc lỗi trạng thái test → chỉ giảm / phanh, R8 tắt
        orig = TU.frozen_entities_at

        def boom(*a: Any, **kw: Any) -> Any:
            raise RuntimeError("sổ test hỏng")
        TU.frozen_entities_at = boom
        try:
            res_err, _ = run_plan(fx.state)
        finally:
            TU.frozen_entities_at = orig
        h.check("BV4 đọc lỗi trạng thái test → không lệnh tăng nào, R8 tắt, có ghi chú",
                not any(p.is_increase for p in res_err.proposals)
                and not any(p.rule_id in (R.R8_REALLOC_CUT, R.R8_REALLOC_ADD) for p in res_err.proposals)
                and any("trạng thái test" in n for n in res_err.notes), str(res_err.notes[:3]))


# ============================================================================ chạy
def run(tmp: Path) -> T.SelftestResult:
    h = Harness("budget_v3")
    tmp.mkdir(parents=True, exist_ok=True)
    with Fk.no_network():
        k = h.guarded("dựng bộ thử ngân sách v3", Kit)
        if k is None:
            return h.result()
        for name, fn in (("B1–B4", _b1_b4), ("B5", _b5), ("B6", _b6), ("B7 / B14", _b7_b14), ("B8–B10", _b8_b10),
                         ("B11", _b11), ("B12", _b12), ("B13", _b13), ("B15", _b15), ("B16 / B17", _b16_b17),
                         ("BV2 luật cũ bỏ / U7 / TIGHTEN", _bv2), ("BV3 bão hoà từ lịch sử", _bv3),
                         ("BUD-3 GIỮ sau khi giữ đủ", _bud3)):
            h.guarded(f"khối {name}", lambda fn=fn: fn(h, k))
        h.guarded("khối BV4 test đang mở", lambda: _bv4(h, tmp))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    with tempfile.TemporaryDirectory() as td:
        r = run(Path(td))
    for f in r.failures:
        print("✗", f)
    print(f"budget_v3: {r.passed}/{r.total} đạt")
    sys.exit(0 if r.passed == r.total else 1)
