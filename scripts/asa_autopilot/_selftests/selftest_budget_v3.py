"""selftest nhóm "budget_v3" (gói A4, SPEC v3 §B.4 / §G.3): nhánh NGÂN SÁCH của R5 v3 trên lõi budget_ladder.

ASA-1…7 (§B.5), R5_BUDGET_DOWN (−10% / −20%), G14 cho NEEDS_APPROVAL ≤ 50%, bỏ vế install/tap và 0,9 × KPI ô, cổng
tiền lệ CPI biên, "hết ngân sách" chỉ đếm ngày sau lần đổi, mốc thang = ngân sách thấp nhất 28 ngày, tự hoàn theo r_max
(watch.ladder_results), phanh tỉ trọng keyword cốt lõi ở camp ADVANTAGE chia cho chi non-brand cả thị trường (§C.3).
Sản phẩm giả ZZ, thị trường M1/M2, dữ kiện dựng tay trong bộ nhớ (không CSV, không mạng)."""
from __future__ import annotations

import copy
import math
import sys
from dataclasses import replace
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Optional

import pandas as pd

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import model as M  # noqa: E402
from asa_autopilot import fakes  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402

K = M.EntityKind
R = M.RuleId
AS_OF = date(2026, 11, 5)
NOW = datetime(2026, 11, 7, 10, 0, tzinfo=timezone.utc)
TODAY = date(2026, 11, 7)
DAILY_COLS = ["date", "level", "entity_key", "campaign_id", "adgroup_id", "keyword_id", "keyword", "match_type",
              "market", "ctype", "impressions", "taps", "installs", "spend"]
CH_COLS = ["ts", "date", "entity_type", "entity_key", "campaign_id", "adgroup_id", "entity_id", "field", "old_value",
           "new_value", "user_type", "modified_by", "is_bot"]
GREEN = {"M1": {"state": M.QualityState.GREEN}, "M2": {"state": M.QualityState.GREEN}}


def day(offset: int) -> date:
    """Ngày dữ liệu tương đối AS_OF (0 = AS_OF, −1 = hôm trước)."""
    return AS_OF + timedelta(days=offset)


class BW:
    """Thế giới một camp: chuỗi chi / install theo ngày (dòng cấp camp + ad group), lịch sử đổi ngân sách."""

    def __init__(self, ctype: str = "GENERIC", budget: float = 100.0, market: str = "M1", cid: str = "C1",
                 mixed: bool = False) -> None:
        self.cid, self.mkt, self.ctype, self.budget = cid, market, ctype, budget
        self.ents: dict[str, M.EntityState] = {}
        r = M.EntityRef(K.CAMPAIGN, cid)
        self.ents[r.key()] = M.EntityState(r, name=f"{market}_ZZ_{ctype.title()}", status="ENABLED",
                                           daily_budget=budget, currency="USD", adam_id=fakes.FAKE_ADAM,
                                           countries=(market,), market=market, ctype=M.CampaignType(ctype), mixed=mixed)
        ra = M.EntityRef(K.ADGROUP, cid, "A1")
        self.ents[ra.key()] = M.EntityState(ra, name="exact", status="ENABLED", market=market,
                                            ctype=M.CampaignType(ctype))
        self.series: dict[date, tuple[float, float, float]] = {}      # ngày → (chi, install, tap)
        self.changes: list[dict] = []
        self.sov: list[dict] = []
        self.extra_rows: list[dict] = []

    def cpa_goal(self, v: float) -> "BW":
        self.ents[f"C:{self.cid}/A:A1"].cpa_goal = v
        return self

    def days(self, lo: int, hi: int, spend: Any, cpi: float, taps_x: float = 2.0) -> "BW":
        """Ngày lo…hi (tương đối AS_OF, gồm hai đầu): chi = số hoặc list; install = chi ÷ cpi."""
        rng = list(range(lo, hi + 1))
        sp = spend if isinstance(spend, (list, tuple)) else [spend] * len(rng)
        for o, s in zip(rng, sp):
            self.series[day(o)] = (float(s), float(s) / cpi, float(s) / cpi * taps_x)
        return self

    def change(self, offset: int, old: float, new: float, bot: bool = False) -> "BW":
        t = datetime.combine(day(offset), datetime.min.time(), tzinfo=timezone.utc) + timedelta(hours=9)
        self.changes.append({"ts": t, "date": day(offset), "entity_type": "campaign", "entity_key": f"C:{self.cid}",
                             "campaign_id": self.cid, "adgroup_id": None, "entity_id": self.cid,
                             "field": "dailyBudgetAmount", "old_value": old, "new_value": new, "user_type": "USER",
                             "modified_by": "bot" if bot else "người", "is_bot": bot})
        return self

    def brand_share(self, share: float, text: str = "zzapp") -> "BW":
        rk = M.EntityRef(K.KEYWORD, self.cid, "A1", "KB", text, "EXACT")
        self.ents[rk.key()] = M.EntityState(rk, name=text, status="ENABLED", bid=1.0, market=self.mkt,
                                            ctype=M.CampaignType(self.ctype))
        for i in range(14):
            self.sov.append({"date": AS_OF - timedelta(days=i), "market": self.mkt, "search_term": text,
                             "popularity": 4, "share_low": share - 0.02, "share_high": share + 0.02,
                             "share_mid": share})
        return self

    def rows(self) -> list[dict]:
        out = []
        for d, (s, i, t) in sorted(self.series.items()):
            base = dict(date=d, campaign_id=self.cid, keyword_id=None, keyword=None, match_type=None,
                        market=self.mkt, ctype=self.ctype, impressions=t * 10, taps=t, installs=i, spend=s)
            out.append(dict(base, level="campaign", entity_key=f"C:{self.cid}", adgroup_id=None))
            out.append(dict(base, level="adgroup", entity_key=f"C:{self.cid}/A:A1", adgroup_id="A1"))
        return out + self.extra_rows

    def facts(self, integrity_ok: bool = True) -> M.Facts:
        return M.Facts(product=fakes.FAKE_CODE, as_of=AS_OF, org_id=fakes.FAKE_ORG, adam_id=fakes.FAKE_ADAM,
                       currency="USD", entities=copy.deepcopy(self.ents),
                       daily=pd.DataFrame(self.rows(), columns=DAILY_COLS),
                       searchterms=pd.DataFrame(columns=["date", "campaign_id", "adgroup_id", "keyword_id", "keyword",
                                                         "match_type", "search_term", "source", "market", "ctype",
                                                         "impressions", "taps", "installs", "spend"]),
                       sov=pd.DataFrame(self.sov, columns=["date", "market", "search_term", "popularity", "share_low",
                                                           "share_high", "share_mid"]),
                       changes=pd.DataFrame(self.changes, columns=CH_COLS), perf=pd.DataFrame(),
                       user_ads=pd.DataFrame(), sibling_kw=pd.DataFrame(columns=["market", "keyword", "app_code",
                                                                                 "campaign_id", "bid"]),
                       snapshot_date=AS_OF, integrity={"_ok": integrity_ok})


def mk_bundle(fr: fakes.FakeRoot, kpi_m1: float = 0.5) -> M.Bundle:
    pol = fr.load_policy()
    merged = {**pol["_default"], "global": pol["global"]}
    ctl = fakes.sample_control()
    ctl["kpi_cpi_by_market"] = {"M1": kpi_m1, "M2": kpi_m1}
    return M.Bundle(product=fakes.FAKE_CODE, policy=merged, control=ctl, hashes={}, activated=True, mode=M.Mode.LIVE,
                    org_id=fakes.FAKE_ORG, adam_id=fakes.FAKE_ADAM, currency="USD", timezone="UTC", kpi_cpi=kpi_m1,
                    budget_month=30000.0, core=fakes.core_obj())


def mk_alloc(kpi: float = 0.5, **kw: Any) -> M.Allocation:
    base = dict(month="2026-11", budget_month=30000.0, kpi_cpi=kpi, spend_mtd=1000.0, installs_mtd=2400.0,
                cpi_mtd=0.42, projection_month=15000.0, projection_pct=0.5, auto_ceiling_pct=1.2,
                approved_ceiling_pct=1.2, hard_ceiling_pct=1.5, regime=M.Regime.HOLD,
                cell_kpi={f"M1|{t}": kpi for t in ("GENERIC", "BRAND", "DISCOVERY", "ADVANTAGE")},
                cell_marginal_cpi={}, cell_daily_cap={"M1|GENERIC": 5000.0, "M1|BRAND": 5000.0,
                                                      "M1|ADVANTAGE": 5000.0},
                experiment_spend_mtd=0.0, experiment_cap=3000.0)
    base.update(kw)
    a = M.Allocation(**base)
    a.projection_pct = a.projection_month / a.budget_month
    return a


def mk_ctx() -> M.RunContext:
    return M.RunContext(product=fakes.FAKE_CODE, now=NOW, as_of=AS_OF, slot=M.Slot.MAIN, mode=M.Mode.LIVE,
                        is_runner=False)


def ls(actions: Optional[list] = None) -> SimpleNamespace:
    return SimpleNamespace(actions={a["action_id"]: a for a in (actions or [])}, human_edits=[])


def bot_step(aid: str, offset_today: int, before: float, after: float, cid: str = "C1", kpi: float = 0.5) -> dict:
    """Lệnh tăng ngân sách R5 của bot đã áp `offset_today` ngày trước HÔM NAY (TODAY)."""
    t = datetime.combine(TODAY + timedelta(days=offset_today), datetime.min.time(), tzinfo=timezone.utc) \
        + timedelta(hours=10)
    return {"action_id": aid, "rule_id": R.R5_SCALE.value, "entity": {"kind": K.CAMPAIGN.value, "campaign_id": cid},
            "entity_key": f"C:{cid}", "field": M.Field.DAILY_BUDGET.value, "op": M.Op.SET.value, "before": before,
            "after": after, "direction": M.Direction.UP.value, "state": M.ActionState.EXECUTED.value,
            "executed_at": t.isoformat(), "cell": "M1|GENERIC", "evidence": {"kpi_cell": kpi}, "history": [],
            "eval_after_days": 7}


def plan(w: BW, b: M.Bundle, *, alloc: Optional[M.Allocation] = None, ledger: Any = None,
         memory: Optional[M.Memory] = None, skipped: Optional[list] = None, quality: Optional[dict] = None,
         classify: bool = True) -> list[M.Action]:
    from asa_autopilot import policy
    acts = policy.plan_numeric(w.facts(), alloc or mk_alloc(), quality or GREEN, [], ledger or ls(),
                               memory or M.Memory(), b, mk_ctx(), skipped=skipped)
    if classify:
        policy.classify(acts, alloc or mk_alloc(), b, day=TODAY)
    return acts


def camp_act(acts: list[M.Action], cid: str = "C1") -> Optional[M.Action]:
    return next((a for a in acts if a.entity.key() == f"C:{cid}" and a.field == M.Field.DAILY_BUDGET), None)


def asa1(ctype: str = "GENERIC", **kw: Any) -> BW:
    """ASA-1: KPI ô 0,50; CPA goal hiệu lực 0,45; CPI7 0,44; chạm 5/7 ngày; ngân sách 100."""
    w = BW(ctype=ctype, **kw).cpa_goal(0.45)
    w.days(-41, -7, 90.0, 0.44)
    w.days(-6, 0, [96, 97, 95, 98, 96, 80, 70], 0.44)
    return w


# ===================================================================================== phép thử
def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("budget_v3")
    with fakes.fake_root(tmp / "root"):
        b = mk_bundle(fakes.FakeRoot(root=Path(__import__("os").environ["CLAUDE_PROJECT_DIR"])))
        _asa_cases(h, b)
        _down(h, b)
        _guards(h, b)
        _ladder(h, b)
        _precedent(h, b)
        _advantage(h, b)
        _watch_ladder(h, b)
        _fix_review(h, b)
    return h.result()


def _fix_review(h: Harness, b: M.Bundle) -> None:
    """Hồi quy vòng phản biện v3.1 phía ASA: budget BUD-4 (thang cũ đã chấm không khoá thang mới) và BUD-5 (G17 cho
    bước ngân sách v3 ≤ 10% khi chất lượng MẤT DỮ LIỆU; THIẾU MẪU không đề xuất tăng)."""
    from asa_autopilot import guards as G
    from asa_autopilot import watch as W
    b1 = replace(b, kpi_cpi=1.0, control={**b.control, "kpi_cpi_by_market": {"M1": 1.0}})
    # ---- BUD-4
    w = BW(budget=130.0)
    w.days(-41, -16, 100.0, 0.777)
    w.days(-15, -9, 106.0, 0.825)
    w.days(-8, 0, 116.0, 0.825)
    new = [bot_step("AS-ZZ-20261022-01", -16, 100.0, 120.0, kpi=1.0),
           bot_step("AS-ZZ-20261029-01", -9, 120.0, 130.0, kpi=1.0)]
    old0 = bot_step("AS-ZZ-20260818-01", -80, 100.0, 120.0, kpi=1.0)
    old1 = bot_step("AS-ZZ-20260825-01", -73, 120.0, 130.0, kpi=1.0)
    old1["rolled_back_by"] = "AS-ZZ-20260901-01"
    wr = M.WatchResult(action_id=old0["action_id"], verdict=M.Verdict.REVERT,
                       metrics={"mode": "ladder", "ladder": True, "ladder_verdict": "REVERT_FULL", "final": True})
    old0["history"] = [{"event": "WATCH_RESULT", "ts": "2026-08-30T10:00:00+00:00", **W.ledger_fields(wr, old0)}]
    rb = {"action_id": "AS-ZZ-20260901-01", "rule_id": R.W_REVERT.value, "entity": {"kind": "campaign",
                                                                                   "campaign_id": "C1"},
          "entity_key": "C:C1", "field": M.Field.DAILY_BUDGET.value, "op": "SET", "before": 130.0, "after": 100.0,
          "direction": "DOWN", "state": "EXECUTED", "executed_at": "2026-08-25T11:00:00+00:00", "cell": "M1|GENERIC",
          "evidence": {}, "history": [], "parent_action_id": old1["action_id"]}
    res = W.ladder_results(w.facts(), ls([old0, old1, rb] + new), b1, today=TODAY)
    h.check("BUD-4: thang cũ đã bị chấm HOÀN (dòng ladder trên lệnh đầu thang cũ) không khoá thang mới — thang mới CPI14 "
            "vượt ngưỡng vẫn HOÀN về 100, cha lệnh hoàn = bước cuối thang MỚI",
            len(res) == 1 and res[0].action_id == "AS-ZZ-20261022-01" and res[0].rollback is not None
            and res[0].rollback.after == 100.0 and res[0].rollback.parent_action_id == "AS-ZZ-20261029-01",
            str([(r.action_id, r.rollback and (r.rollback.after, r.rollback.parent_action_id)) for r in res]))
    n0 = dict(new[0])
    wr2 = M.WatchResult(action_id=n0["action_id"], verdict=M.Verdict.REVERT,
                        metrics={"mode": "ladder", "ladder": True, "ladder_verdict": "REVERT_FULL", "final": True})
    n0["history"] = [{"event": "WATCH_RESULT", "ts": NOW.isoformat(), **W.ledger_fields(wr2, n0)}]
    res2 = W.ladder_results(w.facts(), ls([old0, old1, rb, n0, new[1]]), b1, today=TODAY)
    h.check("BUD-4: thang MỚI đã chấm rồi → không chấm lại (không hoàn hai lần)", res2 == [],
            str([(r.action_id, r.note_vi) for r in res2]))

    # ---- BUD-5
    ref = M.EntityRef(K.CAMPAIGN, "C1")

    def up(after: float, rule=R.R5_SCALE, v3: bool = True) -> M.Action:
        return M.Action(action_id="AS-ZZ-20261107-05", product="ZZ", rule_id=rule, entity=ref,
                        field=M.Field.DAILY_BUDGET, op=M.Op.SET, before=100.0, after=after, direction=M.Direction.UP,
                        cell="M1|GENERIC", step_pct=round(after / 100.0 - 1, 6), cls=M.ActionClass.AUTO,
                        evidence={"budget_v3": True} if v3 else {})

    def g17(a: M.Action, st: M.QualityState) -> M.GuardResult:
        gctx = SimpleNamespace(bundle=b, quality={"M1": {"state": st, "detail": {}}}, facts=SimpleNamespace(integrity={}))
        return G.g17_quality(a, gctx, M.Phase.PLAN, None)
    miss = M.QualityState.DATA_MISSING
    r10, r20 = g17(up(110.0), miss), g17(up(120.0), miss)
    r_old, r_ins = g17(up(110.0, v3=False), miss), g17(up(110.0), M.QualityState.INSUFFICIENT)
    h.check("BUD-5 G17: chất lượng MẤT DỮ LIỆU — bước ngân sách v3 +10% QUA; +20% CHẶN; lệnh không phải ngân sách v3 "
            "CHẶN; THIẾU MẪU CHẶN",
            r10.outcome == M.GuardOutcome.PASS and r20.outcome == M.GuardOutcome.BLOCK
            and r_old.outcome == M.GuardOutcome.BLOCK and r_ins.outcome == M.GuardOutcome.BLOCK,
            str((r10.detail, r20.detail, r_old.detail, r_ins.detail)))
    wq = BW()
    wq.days(-41, 0, 98.0, 0.40)
    a = camp_act(plan(wq, b, quality={"M1": {"state": miss}}))
    ga = g17(a, miss) if a is not None else None
    h.check("BUD-5 e2e: policy đề xuất +10% khi MẤT DỮ LIỆU và chính G17 cho lệnh đó qua (luật tăng không còn bị chặn "
            "chết)", a is not None and a.after == 110.0 and ga is not None and ga.outcome == M.GuardOutcome.PASS,
            str((a and a.after, ga and ga.detail)))
    sk: list = []
    a = camp_act(plan(wq, b, quality={"M1": {"state": M.QualityState.INSUFFICIENT}}, skipped=sk))
    h.check("BUD-5: chất lượng THIẾU MẪU → policy không đề xuất tăng (khớp G17), có ghi lý do",
            (a is None or a.direction != M.Direction.UP) and any("thiếu mẫu" in s["reason_vi"] for s in sk),
            str((a and a.after, [s["reason_vi"] for s in sk][:3])))
    # BUD-5 (vòng chốt): thang 100→120→130 đã GIỮ + A mạnh → nhánh đề xuất vượt thang +30%. XANH → đề xuất (G17 PASS);
    # MẤT DỮ LIỆU → policy KHÔNG sinh lệnh mà G17 chắc chắn chặn (+30% > quality_missing_max_step), có ghi lý do
    for st, want in ((M.QualityState.GREEN, True), (miss, False)):
        wp = BW(budget=130.0)
        wp.days(-41, -17, 98.0, 0.40)
        wp.days(-16, -10, 117.0, 0.40)
        wp.days(-9, 0, 127.0, 0.40)
        ledp = ls([bot_step("AS-ZZ-20261021-01", -18, 100.0, 120.0), bot_step("AS-ZZ-20261028-01", -11, 120.0, 130.0)])
        skp: list = []
        a = camp_act(plan(wp, b, ledger=ledp, quality={"M1": {"state": st}, "M2": {"state": st}}, skipped=skp))
        if want:
            ga = g17(a, st) if a is not None else None
            h.check("BUD-5 thang GIỮ + A mạnh + XANH → đề xuất vượt thang 130 → 169 (NEEDS_APPROVAL), G17 PASS",
                    a is not None and abs(float(a.after) - 169.0) < 1e-6 and a.evidence.get("propose")
                    and ga is not None and ga.outcome == M.GuardOutcome.PASS, str((a and a.after, ga and ga.detail)))
        else:
            h.check("BUD-5 thang GIỮ + A mạnh + MẤT DỮ LIỆU → không sinh lệnh +30% mà G17 chặn, có ghi lý do",
                    (a is None or a.direction != M.Direction.UP)
                    and any("đòi XANH" in s["reason_vi"] for s in skp), str((a and a.after,
                                                                            [s["reason_vi"] for s in skp][:3])))


def _asa_cases(h: Harness, b: M.Bundle) -> None:
    # ---- ASA-1
    a = camp_act(plan(asa1(), b))
    h.check("ASA-1: chạm 5/7, CPI7 0,44 < CPA goal 0,45 ≤ KPI 0,50, HOLD → +10% AUTO (100 → 110)",
            a is not None and a.rule_id == R.R5_SCALE and a.after == 110.0 and a.cls == M.ActionClass.AUTO
            and a.evidence.get("budget_v3"), str(a and (a.rule_id, a.after, a.cls, a.evidence.get("needs_approval"))))
    h.check("ASA-1: Δ chi tháng = 10 USD × 24 ngày còn lại = 240", a is not None and abs(a.month_spend_delta - 240.0)
            < 0.01, str(a and a.month_spend_delta))
    h.check("ASA-1: lý do tiếng Việt có số (chạm / CPI / luỹ kế 28 ngày)", a is not None and "hết ngân sách" in
            a.reason_vi and "0,44" in a.reason_vi and "luỹ kế 28 ngày" in a.reason_vi, a.reason_vi if a else "")
    # ---- CPI7 ≥ CPA goal hiệu lực → không tăng
    w = asa1().cpa_goal(0.43)
    sk: list = []
    a = camp_act(plan(w, b, skipped=sk))
    h.check("ASA-1': CPI7 0,44 không dưới CPA goal hiệu lực 0,43 → không tăng",
            a is None and any("mục tiêu" in s["reason_vi"] for s in sk), str(sk[:3]))
    # ---- ASA-2 Brand share 0,90
    sk = []
    a = camp_act(plan(asa1("BRAND").brand_share(0.90), b, skipped=sk))
    h.check("ASA-2: camp Brand share hiển thị 14 ngày 0,90 ≥ 0,80 → không tăng",
            a is None and any("share hiển thị" in s["reason_vi"] for s in sk), str(sk[:3]))
    a = camp_act(plan(asa1("BRAND").brand_share(0.60), b))
    h.check("ASA-2': camp Brand share 0,60 < 0,80 → được tăng +10%", a is not None and a.after == 110.0,
            str(a and a.after))
    # ---- ASA-3 chế độ CUT
    a = camp_act(plan(asa1(), b, alloc=mk_alloc(regime=M.Regime.CUT)))
    h.check("ASA-3: chế độ tháng CUT → không tăng", a is None or a.direction != M.Direction.UP, str(a and a.after))
    a = camp_act(plan(asa1(), b, alloc=mk_alloc(regime=M.Regime.SCALE)))
    h.check("ASA-3': chế độ SCALE vẫn tăng", a is not None and a.after == 110.0, str(a and a.after))
    # ---- ASA-4 camp UNKNOWN — bản gộp 14/11/2026 (LuongTD 11/11/2026, thay luật v3 "UNKNOWN tăng → LEADER"): camp
    # chưa phân loại máy không đụng — không lệnh, không đề xuất tăng chờ duyệt; dòng bỏ ghi lý do "máy không đụng"
    sk = []
    a = camp_act(plan(asa1("UNKNOWN"), b, skipped=sk))
    h.check("ASA-4: camp UNKNOWN đủ A + B → KHÔNG lệnh nào (kể cả đề xuất chờ LEADER); lý do 'chưa phân loại — máy "
            "không đụng'",
            a is None and any("chưa phân loại" in str(s.get("reason_vi")) and "máy không đụng" in str(s.get("reason_vi"))
                              for s in sk),
            str((a and (a.cls, a.tier), sk[:3])))
    a = camp_act(plan(asa1(mixed=True), b))
    h.check("ASA-4': camp khai mixed → NEEDS_APPROVAL (LEADER)", a is not None and a.cls ==
            M.ActionClass.NEEDS_APPROVAL, str(a and a.cls))
    # ---- ASA-6 lần tăng trước phản ứng 0,10
    w = BW().cpa_goal(0.45)
    w.days(-41, -21, 98.0, 0.44)
    w.change(-20, 100.0, 200.0)
    w.days(-20, -17, 110.0, 0.44)             # phản ứng (110 − 98) / 100 = 0,12 < 0,30
    w.days(-16, 0, 196.0, 0.44)
    w.ents["C:C1"].daily_budget = 200.0
    sk = []
    a = camp_act(plan(w, b, skipped=sk))
    h.check("ASA-6: lần tăng trước (trong 28 ngày) phản ứng chi 0,12 < 0,30 → không tăng (chưa xác minh)",
            a is None and any("phản ứng" in s["reason_vi"] or "chi tăng" in s["reason_vi"] for s in sk), str(sk[:3]))
    # ---- ASA-7 luỹ kế 28 ngày
    w = BW().cpa_goal(0.45)
    w.days(-41, -21, 58.0, 0.44)
    w.change(-20, 60.0, 100.0)
    w.days(-20, -7, 90.0, 0.44)
    w.days(-6, 0, [96, 97, 95, 98, 96, 80, 70], 0.44)
    a = camp_act(plan(w, b))
    h.check("ASA-7: ngân sách thấp nhất 28 ngày 60, bước +10% → 110 ÷ 60 = × 1,83 → NEEDS_APPROVAL (LEADER)",
            a is not None and a.after == 110.0 and a.cls == M.ActionClass.NEEDS_APPROVAL and "cum28" in
            (a.evidence.get("needs_approval") or []) and abs(float(a.evidence.get("cum28_x")) - 110 / 60) < 1e-3,
            str(a and (a.after, a.cls, a.evidence.get("cum28_x"))))
    w = BW().cpa_goal(0.45)
    w.days(-41, -21, 50.0, 0.44)
    w.change(-20, 52.0, 100.0)
    w.days(-20, -7, 90.0, 0.44)
    w.days(-6, 0, [96, 97, 95, 98, 96, 80, 70], 0.44)
    sk = []
    a = camp_act(plan(w, b, skipped=sk))
    h.check("ASA-7': luỹ kế × 2,12 > 2,0 → CẤM (không đề xuất)", a is None and any("CẤM" in s["reason_vi"] for s in sk),
            str((a and a.after, sk[:2])))
    # ---- bỏ vế install/tap và 0,9 × KPI ô
    w = BW()
    w.days(-41, 0, 96.0, 0.48, taps_x=0.5)     # CPI 0,48 = 0,96 × KPI ô; install/tap = 2 (>1)
    a = camp_act(plan(w, b))
    h.check("Bỏ vế cũ: CPI ô 0,96 × KPI (> 0,9) và install/tap 2 > 1 vẫn tăng ngân sách (luật chủ sở hữu §B.4)",
            a is not None and a.direction == M.Direction.UP and a.rule_id == R.R5_SCALE, str(a and a.after))
    h.check("7/7 chạm, chất lượng XANH, CPI14 ≤ 0,9 × KPI? (0,96 × KPI > 0,9) → bước thường +10% (không mạnh)",
            a is not None and a.after == 110.0, str(a and a.after))
    w = BW()
    w.days(-41, 0, 98.0, 0.40)
    a = camp_act(plan(w, b))
    h.check("Bước mạnh +20%: chạm 7/7, CPI7 hi80 ≤ KPI, CPI14 ≤ 0,9 × KPI, XANH → 120",
            a is not None and a.after == 120.0 and a.cls == M.ActionClass.AUTO, str(a and (a.after, a.cls)))
    a = camp_act(plan(w, b, quality={"M1": {"state": M.QualityState.DATA_MISSING}}))
    h.check("Chất lượng MẤT DỮ LIỆU → chỉ +10% (quality_missing_max_step)", a is not None and a.after == 110.0,
            str(a and a.after))
    sk = []
    a = camp_act(plan(w, b, quality={"M1": {"state": M.QualityState.AMBER}}, skipped=sk))
    h.check("Chất lượng VÀNG → không tăng", a is None, str(a and a.after))
    # ---- chỉ đếm ngày sau lần đổi (B13)
    w = BW().cpa_goal(0.45)
    w.days(-41, -4, 98.0, 0.44)
    w.change(-2, 100.0, 110.0)
    w.days(-3, 0, [98, 109, 101, 108], 0.44)
    w.ents["C:C1"].daily_budget = 110.0
    sk = []
    a = camp_act(plan(w, b, skipped=sk))
    h.check("Hết ngân sách chỉ đếm ngày SAU lần đổi: 2/3 ngày chạm 104,5 (cần 3/3) → không tăng dù 4 ngày trước chạm",
            a is None and any("sau lần đổi" in s["reason_vi"] for s in sk), str(sk[:3]))
    # ---- thiếu ngày dữ liệu (U7)
    w = BW().cpa_goal(0.45)
    w.days(-2, 0, 99.0, 0.44)
    a = camp_act(plan(w, b))
    h.check("Chỉ 3 ngày có dữ liệu, cả 3 chạm → không tăng (thiếu min_data_days)", a is None, str(a and a.after))


def _down(h: Harness, b: M.Bundle) -> None:
    w = BW(budget=10.0).cpa_goal(0.45)
    w.days(-41, 0, [9.6] * 42, 0.52)
    a = camp_act(plan(w, b))
    h.check("R5_BUDGET_DOWN: hết ngân sách, CPI7 0,52 > 1,1 × min(CPA goal, KPI) 0,495 và CPI14 > KPI → −10% AUTO",
            a is not None and a.rule_id == R.R5_BUDGET_DOWN and a.after == 9.0 and a.direction == M.Direction.DOWN
            and a.cls == M.ActionClass.AUTO, str(a and (a.rule_id, a.after, a.cls)))
    w = BW(budget=10.0)
    w.days(-41, 0, [9.6] * 42, 0.70)
    a = camp_act(plan(w, b))
    h.check("R5_BUDGET_DOWN: CPI7 cận dưới 80% > KPI → −20% (10 → 8)", a is not None and a.rule_id == R.R5_BUDGET_DOWN
            and a.after == 8.0, str(a and (a.rule_id, a.after)))
    w = BW(budget=10.0)
    w.days(-41, 0, [6.0] * 42, 0.70)
    a = camp_act(plan(w, b))
    h.check("Camp KHÔNG hết ngân sách (chi 60%), CPI cao → không giảm ngân sách (đòn bẩy là bid / CPA goal)",
            a is None or a.rule_id != R.R5_BUDGET_DOWN, str(a and (a.rule_id, a.after)))
    w = BW(budget=10.0).cpa_goal(0.45)
    w.days(-41, 0, [9.6] * 42, 0.52)
    led = ls([bot_step("AS-ZZ-20261105-01", -2, 9.0, 10.0)])
    sk: list = []
    a = camp_act(plan(w, b, ledger=led, skipped=sk))
    h.check("R5_BUDGET_DOWN theo nhịp: bot vừa đổi ngân sách 2 ngày trước → chưa giảm",
            a is None or a.rule_id != R.R5_BUDGET_DOWN, str((a and a.rule_id, sk[:2])))


def _guards(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import guards as G
    gctx = SimpleNamespace(bundle=b)
    ref = M.EntityRef(K.CAMPAIGN, "C1")

    def act(after: float, cls: M.ActionClass, direction=M.Direction.UP, rule=R.R5_SCALE) -> M.Action:
        return M.Action(action_id="AS-ZZ-20261107-01", product="ZZ", rule_id=rule, entity=ref,
                        field=M.Field.DAILY_BUDGET, op=M.Op.SET, before=100.0, after=after, direction=direction,
                        cell="M1|GENERIC", step_pct=round(after / 100.0 - 1, 6), cls=cls)
    r1 = G.g14_step_cap(act(130.0, M.ActionClass.NEEDS_APPROVAL), gctx, M.Phase.PLAN, None)
    r2 = G.g14_step_cap(act(130.0, M.ActionClass.AUTO), gctx, M.Phase.PLAN, None)
    r3 = G.g14_step_cap(act(160.0, M.ActionClass.NEEDS_APPROVAL), gctx, M.Phase.PLAN, None)
    r4 = G.g14_step_cap(act(80.0, M.ActionClass.AUTO, M.Direction.DOWN, R.R5_BUDGET_DOWN), gctx, M.Phase.PLAN,
                        None)
    h.check("G14: đề xuất +30% NEEDS_APPROVAL qua (≤ 50%); cùng bước AUTO bị chặn (> 20%); +60% chặn (> 50% cứng)",
            r1.outcome == M.GuardOutcome.PASS and r2.outcome == M.GuardOutcome.BLOCK
            and r3.outcome == M.GuardOutcome.BLOCK, str((r1.detail, r2.detail, r3.detail)))
    h.check("G14: R5_BUDGET_DOWN −20% qua (trần bước giảm R7 20%)", r4.outcome == M.GuardOutcome.PASS, r4.detail)


def _ladder(h: Harness, b: M.Bundle) -> None:
    # ---- thang đã chạm +30% so mốc 100 (bước bot 100 → 120 → 130), giữ đủ, chấm GIỮ, A mạnh → đề xuất +30% LEADER
    w = BW(budget=130.0)
    w.days(-41, -17, 98.0, 0.40)
    w.days(-16, -10, 117.0, 0.40)
    w.days(-9, 0, 127.0, 0.40)
    led = ls([bot_step("AS-ZZ-20261021-01", -18, 100.0, 120.0), bot_step("AS-ZZ-20261028-01", -11, 120.0, 130.0)])
    a = camp_act(plan(w, b, ledger=led))
    h.check("ASA-5 / thang KEEP: thang chạm +30% so mốc 100, chấm GIỮ, A mạnh, hi80 ≤ 0,9 × KPI → đề xuất +30% "
            "(130 → 169) NEEDS_APPROVAL LEADER",
            a is not None and a.after == 169.0 and a.cls == M.ActionClass.NEEDS_APPROVAL and a.tier ==
            M.ApprovalTier.LEADER and a.evidence.get("propose"), str(a and (a.after, a.cls, a.evidence)))
    # ---- thang đã đóng (B14): mốc = ngân sách thấp nhất 28 ngày → không AUTO thêm
    w = BW(budget=130.0)
    w.days(-41, -17, 98.0, 0.40)
    w.days(-16, -10, 117.0, 0.40)
    w.days(-9, 0, [127, 127, 127, 127, 127, 110, 110, 127, 110, 127], 0.40)
    sk: list = []
    a = camp_act(plan(w, b, ledger=led, skipped=sk))
    h.check("B14: thang 100 → 130 đã đóng, chạm 5/7 (không mạnh) → mốc 100 (thấp nhất 28 ngày) đã +30%: không AUTO",
            (a is None or a.cls != M.ActionClass.AUTO) and any("thang" in s["reason_vi"] for s in sk),
            str((a and (a.after, a.cls), sk[:2])))
    # ---- nhịp: bước +20% bot 4 ngày trước → chưa bước tiếp (cách 7 ngày)
    w = BW(budget=120.0)
    w.days(-41, -6, 98.0, 0.40)
    w.days(-5, 0, 118.0, 0.40)
    led2 = ls([bot_step("AS-ZZ-20261103-01", -4, 100.0, 120.0)])
    sk = []
    a = camp_act(plan(w, b, ledger=led2, skipped=sk))
    h.check("Nhịp: bot +20% 4 ngày trước → chưa bước tiếp (cần 7 ngày)", a is None or a.direction != M.Direction.UP,
            str((a and a.after, sk[:3])))


def _precedent(h: Harness, b: M.Bundle) -> None:
    def world(ratios: list) -> BW:
        w = BW()
        offs = [-300, -250, -200, -150][:len(ratios)]
        for o, r in zip(offs, ratios):
            w.days(o - 14, o - 1, 50.0, 0.5)
            w.change(o, 50.0, 60.0)
            for k in range(1, 15):
                d = day(o + k)
                w.series[d] = (60.0, 100.0 + 20.0 / r, 200.0)
        w.days(-41, 0, 98.0, 0.40)
        return w
    a = camp_act(plan(world([4.2, 1.7, 4.2, 2.2]), b))
    h.check("Cổng tiền lệ: 4 lần người tăng, trung vị CPI biên ÷ CPI trước = 3,2; CPI7 0,40 × 3,2 > KPI → T1 "
            "(NEEDS_APPROVAL LEADER, precedent_block)",
            a is not None and a.cls == M.ActionClass.NEEDS_APPROVAL and a.evidence.get("precedent_block")
            and abs(float((a.evidence.get("precedent") or {}).get("m_camp") or 0) - 3.2) < 1e-6,
            str(a and (a.cls, a.evidence.get("precedent"))))
    # budget BUD-1 (vòng chốt): facts.load_facts cắt daily / changes còn 60 ngày; cổng tiền lệ phải đọc chuỗi DÀI
    # (facts.precedent_daily / precedent_changes) — các lần người tăng cách as_of 150–300 ngày vẫn chặn AUTO
    from asa_autopilot import facts as AF, policy as PL
    w = world([4.2, 1.7, 4.2, 2.2])
    full = w.facts()
    start = AS_OF - timedelta(days=AF.WINDOW_DAYS - 1)
    w.series = {d: v for d, v in w.series.items() if d >= start}
    w.changes = [c for c in w.changes if c["date"] >= start - timedelta(days=AF.WINDOW_DAYS)]
    cut = w.facts()
    fd = full.daily
    cut.precedent_daily = fd[fd["level"] == "campaign"][["date", "entity_key", "spend", "installs"]].reset_index(drop=True)
    cut.precedent_changes = full.changes
    acts = PL.plan_numeric(cut, mk_alloc(), GREEN, [], ls(), M.Memory(), b, mk_ctx())
    PL.classify(acts, mk_alloc(), b, day=TODAY)
    a = camp_act(acts)
    h.check("BUD-1 ASA: daily / change history cắt 60 ngày như load_facts, chuỗi dài precedent_* có 4 lần người tăng "
            "cách 150–300 ngày → vẫn precedent_block, NEEDS_APPROVAL (không tự +%)",
            a is not None and a.cls == M.ActionClass.NEEDS_APPROVAL and a.evidence.get("precedent_block")
            and int((a.evidence.get("precedent") or {}).get("n") or 0) == 4,
            str(a and (a.cls, a.evidence.get("precedent"))))
    a = camp_act(plan(world([4.2, 1.7]), b))
    h.check("Cổng tiền lệ: chỉ 2 lần đo → không áp cổng, AUTO, lý do ghi 'chưa có tiền lệ riêng'",
            a is not None and a.cls == M.ActionClass.AUTO and not a.evidence.get("precedent_block")
            and "chưa có tiền lệ riêng" in a.reason_vi, str(a and (a.cls, a.reason_vi[-160:])))


def _advantage(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import policy
    core_kw = fakes.CORE_TERM
    w = BW(ctype="ADVANTAGE", cid="C7")
    w.days(-41, 0, 10.0, 0.25)
    ents = w.ents
    rows = []

    def kw(cid: str, ctype: str, kid: str, text: str, spend: float, inst: float) -> None:
        r = M.EntityRef(K.KEYWORD, cid, "A1", kid, text, "EXACT")
        ents[r.key()] = M.EntityState(r, name=text, status="ENABLED", bid=1.0, market="M1",
                                      ctype=M.CampaignType(ctype))
        for i in range(28):
            rows.append(dict(date=AS_OF - timedelta(days=i), level="keyword", entity_key=r.key(), campaign_id=cid,
                             adgroup_id="A1", keyword_id=kid, keyword=text, match_type="EXACT", market="M1",
                             ctype=ctype, impressions=100, taps=20, installs=inst, spend=spend))
    kw("C7", "ADVANTAGE", "K1", core_kw, 7.0, 28.0)       # 70% chi ô ADVANTAGE, CPI 0,25 ≤ KPI 0,5
    kw("C7", "ADVANTAGE", "K2", "xx dictionary app", 3.0, 12.0)
    c1 = M.EntityRef(K.CAMPAIGN, "C1")
    ents[c1.key()] = M.EntityState(c1, name="M1_ZZ_Category", status="ENABLED", daily_budget=100.0, currency="USD",
                                   market="M1", ctype=M.CampaignType.GENERIC)
    ag1 = M.EntityRef(K.ADGROUP, "C1", "A1")
    ents[ag1.key()] = M.EntityState(ag1, name="exact", status="ENABLED", market="M1", ctype=M.CampaignType.GENERIC)
    for i in range(28):
        rows.append(dict(date=AS_OF - timedelta(days=i), level="campaign", entity_key="C:C1", campaign_id="C1",
                         adgroup_id=None, keyword_id=None, keyword=None, match_type=None, market="M1", ctype="GENERIC",
                         impressions=500, taps=100, installs=100, spend=25.0))
    w.extra_rows = rows
    f = w.facts()
    acts = policy.plan_numeric(f, mk_alloc(cell_kpi={"M1|ADVANTAGE": 0.5, "M1|GENERIC": 0.5}), GREEN, [], ls(),
                               M.Memory(), b, mk_ctx())
    k1 = M.EntityRef(K.KEYWORD, "C7", "A1", "K1", core_kw, "EXACT").key()
    a = next((x for x in acts if x.entity.key() == k1), None)
    h.check("ADVANTAGE: keyword cốt lõi 70% chi ô ADVANTAGE nhưng 20% chi non-brand thị trường → KHÔNG R1_BRAKE "
            "(CORE_SPEND_SHARE)", a is None or a.rule_id != R.R1_BRAKE, str(a and (a.rule_id, a.evidence)))
    # cùng keyword ở camp CATEGORY chiếm > 35% chi ô → vẫn phanh như cũ
    w2 = BW(ctype="GENERIC", cid="C2")
    w2.days(-41, 0, 10.0, 0.25)
    rows2: list = []
    ents2 = w2.ents
    for kid, text, sp, ins in (("K1", core_kw, 7.0, 28.0), ("K2", "other words", 3.0, 12.0)):
        r = M.EntityRef(K.KEYWORD, "C2", "A1", kid, text, "EXACT")
        ents2[r.key()] = M.EntityState(r, name=text, status="ENABLED", bid=1.0, market="M1",
                                       ctype=M.CampaignType.GENERIC)
        for i in range(28):
            rows2.append(dict(date=AS_OF - timedelta(days=i), level="keyword", entity_key=r.key(), campaign_id="C2",
                              adgroup_id="A1", keyword_id=kid, keyword=text, match_type="EXACT", market="M1",
                              ctype="GENERIC", impressions=100, taps=20, installs=ins, spend=sp))
    w2.extra_rows = rows2
    acts2 = policy.plan_numeric(w2.facts(), mk_alloc(cell_kpi={"M1|GENERIC": 0.5}), GREEN, [], ls(), M.Memory(), b,
                                mk_ctx())
    k2 = M.EntityRef(K.KEYWORD, "C2", "A1", "K1", core_kw, "EXACT").key()
    a2 = next((x for x in acts2 if x.entity.key() == k2), None)
    h.check("CATEGORY: cùng keyword cốt lõi chiếm 70% chi ô (> 35%) → vẫn R1_BRAKE hạ bid về sàn (như cũ)",
            a2 is not None and a2.rule_id == R.R1_BRAKE and "CORE_SPEND_SHARE" in (a2.evidence.get("core_escalate")
                                                                                   or []),
            str(a2 and (a2.rule_id, a2.evidence.get("core_escalate"))))


def _watch_ladder(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import watch as W
    b1 = replace(b, kpi_cpi=1.0, control={**b.control, "kpi_cpi_by_market": {"M1": 1.0}})

    def world(cpi_after: float) -> BW:
        w = BW(budget=130.0)
        w.days(-41, -16, 100.0, 0.777)
        w.days(-15, -9, 106.0, cpi_after)
        w.days(-8, 0, 116.0, cpi_after)
        return w
    led = ls([bot_step("AS-ZZ-20261022-01", -16, 100.0, 120.0, kpi=1.0),
              bot_step("AS-ZZ-20261029-01", -9, 120.0, 130.0, kpi=1.0)])
    res = W.ladder_results(world(0.825).facts(), led, b1, today=TODAY)
    rb = res[0].rollback if res else None
    h.check("r_max (B15): thang +30%, Δ chi ≈ +11%, CPI14 0,777 → 0,825 (+6,2%) > clamp(r_max ≈ 2,3%, 5%) → hoàn cả thang "
            "về mốc 100 (W_REVERT), REVERT trên lệnh đầu thang",
            len(res) == 1 and res[0].verdict == M.Verdict.REVERT and res[0].action_id == "AS-ZZ-20261022-01"
            and rb is not None and rb.rule_id == R.W_REVERT and rb.after == 100.0 and rb.before == 130.0
            and rb.direction == M.Direction.DOWN, str([(r.verdict, r.metrics.get("ladder_verdict"),
                                                        r.metrics.get("r_max"), r.note_vi) for r in res]))
    h.check("r_max: ngưỡng hoàn kẹp sàn 5% (r_max thuần ≈ 2,3% thấp hơn nhiễu 14v14)",
            bool(res) and abs(float(res[0].metrics.get("threshold") or 0) - 0.05) < 1e-9
            and float(res[0].metrics.get("r_max") or 1) < 0.05, str(res and res[0].metrics))
    res2 = W.ladder_results(world(0.80).facts(), led, b1, today=TODAY)
    h.check("r_max: CPI14 tăng 3,0% ≤ 5% → GIỮ thang, không hoàn", res2 == [], str([(r.verdict, r.note_vi)
                                                                                for r in res2]))
    w = world(0.825)
    w.ents["C:C1"].daily_budget = 125.0
    res3 = W.ladder_results(w.facts(), led, b1, today=TODAY)
    h.check("r_max: người đã sửa ngân sách (125 ≠ đỉnh thang 130) → không tự hoàn, ghi rõ",
            len(res3) == 1 and res3[0].rollback is None and "người đã sửa" in res3[0].note_vi,
            str([(r.rollback, r.note_vi) for r in res3]))
    # bộ nhớ: REVERT trên lệnh đầu thang → điểm bão hoà = ngân sách trước thang
    from asa_autopilot import memory as MEM
    a0 = dict(led.actions["AS-ZZ-20261022-01"])
    a0["history"] = [{"event": "WATCH_RESULT", "ts": NOW.isoformat(), **W.ledger_fields(res[0], a0)}] if res else []
    a0["watch"] = {"verdict": "REVERT"}
    led_mem = ls([a0, led.actions["AS-ZZ-20261029-01"]])
    try:
        mem = MEM.derive(led_mem, b1)
        sat = (mem.budget_saturation or {}).get("C1")
    except Exception as e:  # noqa: BLE001
        sat = f"{type(e).__name__}: {e}"
    h.check("r_max: hoàn thang ghi điểm bão hoà = 100 (ngân sách trước thang) vào bộ nhớ", sat == 100.0, str(sat))
    # win_condition: khoá mới và khoá cũ (structure.win) cùng đọc ra một lược đồ
    old = {"metric": "cpi", "max": 0.5, "eval_after_days": 14, "kill": {"spend_x_kpi": 5.0, "cpi_x_kpi": 1.5,
                                                                        "kpi": 0.5}, "on_fail": "PAUSE"}
    new = {"eval_days": 14, "kill_spend_x_kpi": 5.0, "kill_cpi_x_kpi": 1.5, "max_cpi_x_kpi": 1.0, "min_installs": 1}
    n_old, n_new = W.normalize_win_condition(old, 0.5), W.normalize_win_condition(new, 0.5)
    h.check("win_condition: khoá cũ (max / eval_after_days / kill{}) và khoá mới chuẩn hoá về cùng lược đồ",
            n_old["eval_days"] == n_new["eval_days"] == 14 and n_old["kill_spend_x_kpi"] == 5.0
            and n_old["kill_cpi_x_kpi"] == 1.5 and abs(n_old["max_cpi_x_kpi"] - 1.0) < 1e-9
            and n_new["min_installs"] == 1 and set(n_old) == set(W.WIN_KEYS), str((n_old, n_new)))
    _ = math
