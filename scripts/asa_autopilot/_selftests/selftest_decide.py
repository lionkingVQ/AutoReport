"""selftest nhóm "decide": diagnose.py · policy.py · structure.py trên Facts dựng tay (DataFrame nhỏ trong bộ nhớ).

Sản phẩm giả ZZ (app anh em YY), thị trường giả M1/M2, gốc repo giả (fakes.fake_root) cho alias brand."""
from __future__ import annotations

import copy
import math
import re
import sys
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
DAY = date(2026, 11, 7)
DAILY_COLS = ["date", "level", "entity_key", "campaign_id", "adgroup_id", "keyword_id", "keyword", "match_type",
              "market", "ctype", "impressions", "taps", "installs", "spend"]
ST_COLS = ["date", "campaign_id", "adgroup_id", "keyword_id", "keyword", "match_type", "search_term", "source",
           "market", "ctype", "impressions", "taps", "installs", "spend"]


def _days() -> list[date]:
    return [AS_OF - timedelta(days=i) for i in range(28)]


class W:
    """Thế giới dựng tay: thực thể + số ngày 28 ngày (kết thúc AS_OF)."""

    def __init__(self) -> None:
        self.ents: dict[str, M.EntityState] = {}
        self.kw_rows: list[dict] = []
        self.camp_override: dict[str, tuple] = {}
        self.st: list[dict] = []
        self.sov: list[dict] = []
        self.sib: list[dict] = []
        self.changes: list[dict] = []
        self.cpp: Optional[pd.DataFrame] = None
        self.st_fresh = True                  # cổng 'searchterms' của facts (False = search term thiếu/cũ)

    def camp(self, cid, mkt, ct, budget=100.0, name=None, status="ENABLED") -> "W":
        r = M.EntityRef(K.CAMPAIGN, cid)
        self.ents[r.key()] = M.EntityState(r, name=name or f"{mkt}_ZZ_{ct.title()}", status=status,
                                           daily_budget=budget, currency="USD", adam_id=fakes.FAKE_ADAM,
                                           countries=(mkt,), market=mkt, ctype=M.CampaignType(ct))
        return self

    def ag(self, cid, agid, name="exact group", sm=False, cpa=None, status="ENABLED") -> "W":
        c = self.ents[f"C:{cid}"]
        r = M.EntityRef(K.ADGROUP, cid, agid)
        self.ents[r.key()] = M.EntityState(r, name=name, status=status, search_match=sm, cpa_goal=cpa,
                                           market=c.market, ctype=c.ctype)
        return self

    def kw(self, cid, agid, kid, text, bid, mt="EXACT", status="ENABLED", d14=(0, 0, 0, 0), d7=None, prev=None) -> str:
        """d14/d7/prev = tổng (spend, taps, installs, impressions) của 14 ngày gần nhất / 7 ngày gần nhất / ngày 15–28."""
        c = self.ents[f"C:{cid}"]
        r = M.EntityRef(K.KEYWORD, cid, agid, kid, text, mt)
        self.ents[r.key()] = M.EntityState(r, name=text, status=status, bid=bid, market=c.market, ctype=c.ctype)
        per = [x / 14 for x in d14]
        p7 = [x / 7 for x in d7] if d7 else per
        p8 = [(a - b) / 7 for a, b in zip(d14, d7)] if d7 else per
        pp = [x / 14 for x in prev] if prev else per
        for i, d in enumerate(_days()):
            v = p7 if i < 7 else (p8 if i < 14 else pp)
            self.kw_rows.append(dict(date=d, level="keyword", entity_key=r.key(), campaign_id=cid, adgroup_id=agid,
                                     keyword_id=kid, keyword=text, match_type=mt, market=c.market, ctype=c.ctype.value,
                                     impressions=v[3], taps=v[1], installs=v[2], spend=v[0]))
        return r.key()

    def camp_daily(self, cid, per_day: tuple) -> "W":
        """(spend, taps, installs, impressions) MỖI NGÀY cho dòng cấp camp (28 ngày)."""
        self.camp_override[cid] = per_day
        return self

    def st_row(self, cid, agid, kid, kw, mt, term, source, spend, taps, inst, impr=100) -> "W":
        c = self.ents[f"C:{cid}"]
        self.st.append(dict(date=AS_OF - timedelta(days=3), campaign_id=cid, adgroup_id=agid, keyword_id=kid,
                            keyword=kw, match_type=mt, search_term=term, source=source, market=c.market,
                            ctype=c.ctype.value, impressions=impr, taps=taps, installs=inst, spend=spend))
        return self

    def sov_row(self, mkt, term, share) -> "W":
        for i in range(14):
            self.sov.append(dict(date=AS_OF - timedelta(days=i), market=mkt, search_term=term, popularity=3,
                                 share_low=share - 0.05, share_high=share + 0.05, share_mid=share))
        return self

    def facts(self, integrity_ok: bool = True) -> M.Facts:
        kw = pd.DataFrame(self.kw_rows, columns=DAILY_COLS)
        rows = list(self.kw_rows)
        for key, c in self.ents.items():
            if c.ref.kind == K.ADGROUP:
                sub = kw[(kw["campaign_id"] == c.ref.campaign_id) & (kw["adgroup_id"] == c.ref.adgroup_id)]
                for d, g in sub.groupby("date"):
                    rows.append(dict(date=d, level="adgroup", entity_key=key, campaign_id=c.ref.campaign_id,
                                     adgroup_id=c.ref.adgroup_id, keyword_id=None, keyword=None, match_type=None,
                                     market=c.market, ctype=c.ctype.value, impressions=g["impressions"].sum(),
                                     taps=g["taps"].sum(), installs=g["installs"].sum(), spend=g["spend"].sum()))
            if c.ref.kind != K.CAMPAIGN:
                continue
            cid = c.ref.campaign_id
            if cid in self.camp_override:
                sp, tp, ins, im = self.camp_override[cid]
                for d in _days():
                    rows.append(dict(date=d, level="campaign", entity_key=key, campaign_id=cid, adgroup_id=None,
                                     keyword_id=None, keyword=None, match_type=None, market=c.market,
                                     ctype=c.ctype.value, impressions=im, taps=tp, installs=ins, spend=sp))
                continue
            sub = kw[kw["campaign_id"] == cid]
            for d, g in sub.groupby("date"):
                rows.append(dict(date=d, level="campaign", entity_key=key, campaign_id=cid, adgroup_id=None,
                                 keyword_id=None, keyword=None, match_type=None, market=c.market, ctype=c.ctype.value,
                                 impressions=g["impressions"].sum(), taps=g["taps"].sum(),
                                 installs=g["installs"].sum(), spend=g["spend"].sum()))
        f = M.Facts(product=fakes.FAKE_CODE, as_of=AS_OF, org_id=fakes.FAKE_ORG, adam_id=fakes.FAKE_ADAM,
                    currency="USD", entities=dict(self.ents), daily=pd.DataFrame(rows, columns=DAILY_COLS),
                    searchterms=pd.DataFrame(self.st, columns=ST_COLS),
                    sov=pd.DataFrame(self.sov, columns=["date", "market", "search_term", "popularity", "share_low",
                                                        "share_high", "share_mid"]),
                    changes=pd.DataFrame(self.changes, columns=["ts", "date", "entity_type", "entity_key",
                                                                "campaign_id", "adgroup_id", "entity_id", "field",
                                                                "old_value", "new_value", "user_type", "modified_by",
                                                                "is_bot"]),
                    perf=pd.DataFrame(), user_ads=pd.DataFrame(),
                    sibling_kw=pd.DataFrame(self.sib, columns=["market", "keyword", "app_code", "campaign_id", "bid"]),
                    snapshot_date=AS_OF,
                    integrity={"_ok": integrity_ok,
                               "searchterms": {"ok": self.st_fresh, "detail": "giả", "advisory": True},
                               **({} if integrity_ok else
                                  {"snapshot": {"ok": False, "detail": "snapshot cũ 3 ngày"}})})
        if self.cpp is not None:
            setattr(f, "cpp", self.cpp)
        return f


def mk_bundle(fr: fakes.FakeRoot) -> M.Bundle:
    pol = fr.load_policy()
    merged = {**pol["_default"], "global": pol["global"]}
    return M.Bundle(product=fakes.FAKE_CODE, policy=merged, control=fakes.sample_control(), hashes={},
                    activated=True, mode=M.Mode.LIVE, org_id=fakes.FAKE_ORG, adam_id=fakes.FAKE_ADAM,
                    currency="USD", timezone="UTC", kpi_cpi=2.0, budget_month=3000.0, core=fakes.core_obj())


def _struct_bundle(b: M.Bundle, *, audience: bool = False) -> M.Bundle:
    """Bundle có khối control.structure (SPEC v3 §C.3): chỉ M2 opt-in dựng khuôn, khuôn chỉ bật BRAND (cô lập ca S5 cũ);
    `audience` = bật S8 bằng policy structure.audience.enabled (mặc định tắt, §C.4.2 mục 7)."""
    from dataclasses import replace as _rep
    ctl = copy.deepcopy(b.control)
    ctl["structure"] = {"markets": {"M2": {"allow_create": True}},
                        "template_default": {"BRAND": "required", "COMPETITOR": "off", "CATEGORY": "off",
                                             "ADVANTAGE": "off", "DISCOVERY": "off"}}
    pol = copy.deepcopy(b.policy)
    if audience:
        pol.setdefault("structure", {}).setdefault("audience", {})["enabled"] = True
    return _rep(b, control=ctl, policy=pol)


def mk_alloc(**kw: Any) -> M.Allocation:
    base = dict(month="2026-11", budget_month=3000.0, kpi_cpi=2.0, spend_mtd=500.0, installs_mtd=312.0, cpi_mtd=1.6,
                projection_month=2700.0, projection_pct=0.9, auto_ceiling_pct=1.2, approved_ceiling_pct=1.2,
                hard_ceiling_pct=1.5, regime=M.Regime.SCALE,
                cell_kpi={"M1|GENERIC": 2.0, "M1|DISCOVERY": 2.0, "M1|BRAND": 1.0, "M2|GENERIC": 2.0,
                          "M2|DISCOVERY": 2.0, "M2|BRAND": 1.0},
                cell_marginal_cpi={}, cell_daily_cap={"M1|GENERIC": 1000.0, "M2|GENERIC": 1000.0},
                experiment_spend_mtd=0.0, experiment_cap=300.0)
    base.update(kw)
    a = M.Allocation(**base)
    a.projection_pct = a.projection_month / a.budget_month
    return a


def mk_ctx() -> M.RunContext:
    return M.RunContext(product=fakes.FAKE_CODE, now=NOW, as_of=AS_OF, slot=M.Slot.MAIN, mode=M.Mode.LIVE,
                        is_runner=False)


GREEN = {"M1": {"state": M.QualityState.GREEN}, "M2": {"state": M.QualityState.GREEN}}


def ls(actions: Optional[list[dict]] = None, human: Optional[list[dict]] = None) -> SimpleNamespace:
    return SimpleNamespace(actions={a["action_id"]: a for a in (actions or [])}, human_edits=human or [])


def plan(w: W, b: M.Bundle, *, alloc=None, quality=None, ledger=None, memory=None, integrity_ok=True,
         skipped=None) -> list[M.Action]:
    from asa_autopilot import policy
    f = w.facts(integrity_ok)
    return policy.plan_numeric(f, alloc or mk_alloc(), quality or GREEN, [], ledger or ls(), memory or M.Memory(), b,
                               mk_ctx(), skipped=skipped)


def by_key(actions: list[M.Action]) -> dict[str, M.Action]:
    return {a.entity.key(): a for a in actions}


def cents_ok(x: Any) -> bool:
    return not isinstance(x, (int, float)) or abs(x * 100 - round(x * 100)) < 1e-6


def base_world() -> W:
    w = W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1")
    return w


# ===================================================================================== phép thử
def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("decide")
    with fakes.fake_root(tmp / "root"):
        b = mk_bundle(fakes.FakeRoot(root=Path(__import__("os").environ["CLAUDE_PROJECT_DIR"])))
        _numeric(h, b)
        _classify(h, b)
        _structure(h, b)
        _structure_fixes(h, b)
        _structure_cpp_audience(h, b)
        _diagnose(h, b)
        from asa_autopilot._selftests import selftest_unclassified   # camp chưa phân loại: máy không đụng (11/11)
        selftest_unclassified.checks(h, b)
    return h.result()


def _numeric(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import diagnose as D
    # ---- R3 cứng (CPI 2× KPI ô → −15%)
    w = base_world()
    k1 = w.kw("C1", "A1", "K1", "alpha", 1.50, d14=(56, 112, 14, 2000))
    acts = plan(w, b)
    a = by_key(acts).get(k1)
    h.check("R3 khớp: CPI 4,00 = 2× KPI ô → hạ bid", a is not None and a.rule_id == R.R3_REPAIR and a.direction ==
            M.Direction.DOWN, str([x.rule_id for x in acts]))
    h.check("R3 làm tròn XUỐNG 1,50×0,85=1,275 → 1,27", a is not None and a.after == 1.27, str(a and a.after))
    h.check("R3 reason_vi có số kiểu Việt", a is not None and "CPI 14 ngày 4,00 USD = 2,00 × KPI ô" in a.reason_vi
            and "14 install" in a.reason_vi and "chi 56,00 USD" in a.reason_vi and "hạ bid 15%" in a.reason_vi,
            a.reason_vi if a else "")
    h.check("R3 điền evidence/expectation/rollback/eval", a is not None and a.evidence.get("cpi14") and
            a.expectation.get("metric") == "cpi" and a.rollback_rule.get("revert_to") == 1.50 and a.eval_after_days > 0
            and a.action_id.startswith("PENDING-"))
    # ---- R3 mềm (1,3× → −10%)
    w = base_world()
    k1 = w.kw("C1", "A1", "K1", "alpha", 1.50, d14=(36.4, 80, 14, 2000))
    a = by_key(plan(w, b)).get(k1)
    h.check("R3 mềm: CPI 1,3× → −10% (1,35)", a is not None and a.after == 1.35, str(a and a.after))
    # ---- R3 không khớp
    w = base_world()
    k1 = w.kw("C1", "A1", "K1", "alpha", 1.50, d14=(30.8, 80, 14, 2000))
    h.check("R3 không khớp: CPI 1,1× KPI ô → không action", k1 not in by_key(plan(w, b)))
    # ---- R1 phanh từ khoá
    w = base_world()
    w.kw("C1", "A1", "K1", "alpha", 1.0, d14=(20, 40, 14, 2000))
    k3 = w.kw("C1", "A1", "K3", "zero", 1.0, d14=(7, 14, 0, 300))
    a = by_key(plan(w, b)).get(k3)
    h.check("R1 khớp: chi 7 ≥ 2×KPI, 14 tap, 0 install → PAUSED", a is not None and a.rule_id == R.R1_BRAKE and
            a.after == "PAUSED" and a.direction == M.Direction.DOWN)
    w = base_world()
    w.kw("C1", "A1", "K1", "alpha", 1.0, d14=(20, 40, 14, 2000))
    k3 = w.kw("C1", "A1", "K3", "zero", 1.0, d14=(7, 7, 0, 300))
    h.check("R1 không khớp: 7 tap < 10", k3 not in by_key(plan(w, b)))
    # ---- R1 cả camp 0 install
    w = W().camp("C9", "M2", "GENERIC", budget=100.0).ag("C9", "A9")
    w.kw("C9", "A9", "K9", "nada", 1.0, d14=(140, 280, 0, 3000))
    a = by_key(plan(w, b)).get("C:C9")
    h.check("R1 camp 0 install → ngân sách 100 → 50 (kẹp trần bước 50%)", a is not None and a.rule_id == R.R1_BRAKE
            and a.field == M.Field.DAILY_BUDGET and a.after == 50.0, str(a and (a.rule_id, a.after)))
    # ---- R4 headroom
    w = base_world()
    k4 = w.kw("C1", "A1", "K4", "beta", 1.80, d14=(14, 28, 14, 280))
    w.sov_row("M1", "beta", 0.9)
    a = by_key(plan(w, b)).get(k4)
    h.check("R4 khớp: share 90%, bid/CPT 3,6 → −20% = 1,44", a is not None and a.rule_id == R.R4_HEADROOM and
            a.after == 1.44, str(a and (a.rule_id, a.after)))
    w = base_world()
    k4 = w.kw("C1", "A1", "K4", "beta", 1.00, d14=(14, 28, 14, 280))
    w.sov_row("M1", "beta", 0.9)
    h.check("R4 không khớp: bid/CPT 2,0 < 2,5", k4 not in by_key(plan(w, b)))
    # ---- R5 scale bid
    def r5_world() -> tuple[W, str]:
        w = base_world()
        k = w.kw("C1", "A1", "K5", "gamma", 1.00, d14=(84, 168, 70, 7000))
        w.sov_row("M1", "gamma", 0.3)
        return w, k
    w, k5 = r5_world()
    a = by_key(plan(w, b)).get(k5)
    h.check("R5 khớp: share 30%, CPI7 0,6× → bid +10% = 1,10", a is not None and a.rule_id == R.R5_SCALE and
            a.direction == M.Direction.UP and a.after == 1.10, str(a and (a.rule_id, a.after)))
    h.check("R5 month_spend_delta = chi TB 6 × 24 ngày còn lại × 10% = 14,40", a is not None and
            abs(a.month_spend_delta - 14.4) < 0.01, str(a and a.month_spend_delta))
    h.check("R5 reason có Δ chi tháng", a is not None and "Δ chi tháng ước 14,40 USD" in a.reason_vi,
            a.reason_vi if a else "")
    w, k5 = r5_world()
    h.check("R5 không khớp khi regime CUT", k5 not in by_key(plan(w, b, alloc=mk_alloc(regime=M.Regime.CUT))))
    w, k5 = r5_world()
    sk: list = []
    h.check("R5 không khớp khi chất lượng VÀNG", k5 not in by_key(plan(
        w, b, quality={"M1": {"state": M.QualityState.AMBER}, "M2": {"state": M.QualityState.GREEN}}, skipped=sk))
        and any("AMBER" in s["reason_vi"] for s in sk))
    w, k5 = r5_world()
    h.check("R5 không khớp khi cổng toàn vẹn trượt", k5 not in by_key(plan(w, b, integrity_ok=False)))
    # ---- R5 ngân sách
    def bud_world() -> W:
        w = W().camp("C1", "M1", "GENERIC", budget=100.0).ag("C1", "A1")
        w.camp_daily("C1", (98.0, 200.0, 70.0, 5000.0))
        return w
    a = by_key(plan(bud_world(), b)).get("C:C1")
    h.check("R5 ngân sách: chạm 7/7 ngày, CPI ô 1,4 → 100 → 120", a is not None and a.rule_id == R.R5_SCALE and
            a.after == 120.0 and abs(a.month_spend_delta - 480.0) < 0.01, str(a and (a.after, a.month_spend_delta)))
    a = by_key(plan(bud_world(), b, alloc=mk_alloc(cell_daily_cap={"M1|GENERIC": 110.0}))).get("C:C1")
    h.check("R5 ngân sách kẹp headroom ô → 110", a is not None and a.after == 110.0, str(a and a.after))
    sk_sat: list = []
    a = by_key(plan(bud_world(), b, memory=M.Memory(budget_saturation={"C1": 100.0}), skipped=sk_sat)).get("C:C1")
    # SPEC v3 §B.4 (B.3.7 mục 2): vượt điểm bão hoà chỉ qua ĐỀ XUẤT duyệt (bước đề xuất, LEADER) — không tự tăng
    h.check("R5 ngân sách: đã ở điểm bão hoà 100 (bộ nhớ) → không TỰ tăng; chỉ đề xuất duyệt, có lý do",
            (a is None or a.direction != M.Direction.UP or (a.evidence.get("propose") and
                                                            "propose" in (a.evidence.get("needs_approval") or [])))
            and (a is not None and "bão hoà" in a.reason_vi or any("bão hoà" in str(s) for s in sk_sat)),
            str((a and a.after, a and a.evidence.get("needs_approval"), sk_sat[:2])))
    a = by_key(plan(bud_world(), b, memory=M.Memory(budget_saturation={"C1": 108.0}))).get("C:C1")
    h.check("R5 ngân sách: điểm bão hoà 108 → tăng tối đa tới 108", a is not None and a.after == 108.0,
            str(a and a.after))
    a = by_key(plan(bud_world(), b, memory=M.Memory(budget_saturation={"C9": 100.0}))).get("C:C1")
    h.check("R5 ngân sách: điểm bão hoà của camp khác không chặn", a is not None and a.after == 120.0,
            str(a and a.after))
    # ---- R6
    w = base_world()
    k6 = w.kw("C1", "A1", "K6", "delta", 1.00, d14=(66.5, 133, 35, 3000))
    a = by_key(plan(w, b)).get(k6)
    h.check("R6 khớp: 35 install, CPI 0,95× → −5% = 0,95", a is not None and a.rule_id == R.R6_SQUEEZE and
            a.after == 0.95)
    w = base_world()
    k6 = w.kw("C1", "A1", "K6", "delta", 1.00, d14=(38, 76, 20, 3000))
    h.check("R6 không khớp: 20 install < 30", k6 not in by_key(plan(w, b)))
    # ---- R7 nhịp chi
    w = W().camp("C1", "M1", "GENERIC").camp("C3", "M2", "GENERIC")
    w.camp_daily("C1", (90.0, 180.0, 30.0, 4000.0)).camp_daily("C3", (90.0, 180.0, 60.0, 4000.0))
    # bước cắt đo trên NGÂN SÁCH ĐANG ĐẶT, ≤ |cut_step| 20% (cùng cách guard G14 đo) → 100 → 80, không 100 → 72
    al = mk_alloc(projection_month=3780.0, regime=M.Regime.CUT, cell_marginal_cpi={"M1|GENERIC": 3.0, "M2|GENERIC": 1.5})
    acts = plan(w, b, alloc=al)
    bk = by_key(acts)
    a = bk.get("C:C1")
    h.check("R7 cắt ô CPI biên cao nhất (M1): 100 → 80 (bước ≤ cut_step)", a is not None and a.rule_id == R.R7_PACING
            and a.after == 80.0 and "126%" in a.reason_vi, str(a and (a.after, a.reason_vi)))
    h.check("R7 không cắt ô CPI biên thấp khi đã đủ phần vượt", "C:C3" not in bk)
    h.check("CUT ⇒ mọi action đều DOWN", acts and all(x.direction == M.Direction.DOWN for x in acts))
    w = W().camp("C1", "M1", "GENERIC").camp_daily("C1", (90.0, 180.0, 30.0, 4000.0))
    h.check("R7 không khớp khi dự phóng 90% và CPI tháng ≤ KPI", "C:C1" not in by_key(plan(w, b)))
    # ---- R2 Q_REVERT
    w = base_world()
    w.camp("C3", "M2", "GENERIC").ag("C3", "A3")
    k5 = w.kw("C1", "A1", "K5", "gamma", 1.10, d14=(30, 60, 20, 2000))
    k7 = w.kw("C3", "A3", "K7", "eta", 1.10, d14=(30, 60, 20, 2000))
    up = lambda aid, cid, ag, kid, cell: {  # noqa: E731
        "action_id": aid, "rule_id": "R5_SCALE", "entity": {"kind": "KEYWORD", "campaign_id": cid, "adgroup_id": ag,
                                                            "keyword_id": kid}, "field": "bid", "op": "SET",
        "before": 1.0, "after": 1.1, "direction": "UP", "cell": cell, "state": "EXECUTED",
        "executed_at": "2026-11-04T10:00:00+00:00", "month_spend_delta": 14.4, "eval_after_days": 7}
    led = ls([up("AS-ZZ-20261104-01", "C1", "A1", "K5", "M1|GENERIC"), up("AS-ZZ-20261104-02", "C3", "A3", "K7",
                                                                           "M2|GENERIC")])
    acts = plan(w, b, ledger=led, quality={"M1": {"state": M.QualityState.RED}, "M2": {"state": M.QualityState.GREEN}})
    bk = by_key(acts)
    a = bk.get(k5)
    h.check("R2 ĐỎ → Q_REVERT về before 1,00, parent = lệnh gốc", a is not None and a.rule_id == R.Q_REVERT and
            a.after == 1.0 and a.before == 1.1 and a.parent_action_id == "AS-ZZ-20261104-01")
    h.check("R2 không hoàn thị trường XANH", k7 not in bk)
    # ---- R2 theo TUẦN: Q_REVERT phát một lần cho mỗi tuần ĐỎ × thị trường
    red_wk = {"M1": {"state": M.QualityState.RED, "week": "2026-W44", "assessed_at": "2026-11-05T13:30:00+00:00"},
              "M2": {"state": M.QualityState.GREEN, "week": "2026-W44"}}
    a = by_key(plan(w, b, ledger=led, quality=red_wk)).get(k5)
    h.check("R2 tuần ĐỎ: Q_REVERT mang mã tuần trong evidence", a is not None and a.rule_id == R.Q_REVERT
            and a.evidence.get("quality_week") == "2026-W44" and a.evidence.get("market") == "M1",
            str(a and a.evidence))
    prior = {"action_id": "AS-ZZ-20261106-01", "rule_id": "Q_REVERT", "state": "EXECUTED", "direction": "DOWN",
             "entity": {"kind": "KEYWORD", "campaign_id": "C9", "adgroup_id": "A9", "keyword_id": "K9"},
             "field": "bid", "op": "SET", "cell": "M1|GENERIC", "executed_at": "2026-11-06T10:00:00+00:00",
             "evidence": {"market": "M1", "quality": "RED", "quality_week": "2026-W44"}}
    led2 = ls([up("AS-ZZ-20261104-01", "C1", "A1", "K5", "M1|GENERIC"), prior])
    sk = []
    acts = plan(w, b, ledger=led2, quality=red_wk, skipped=sk)
    h.check("R2 tuần ĐỎ đã phát hoàn hôm trước → hôm nay KHÔNG phát lại (ghi vào mục cân nhắc)",
            not any(x.rule_id == R.Q_REVERT for x in acts)
            and any(s.get("rule_id") == "Q_REVERT" and "không phát lại" in s.get("reason_vi", "") for s in sk),
            str([(x.rule_id, x.entity.key()) for x in acts]))
    blocked = dict(prior, state="BLOCKED")
    acts = plan(w, b, ledger=ls([up("AS-ZZ-20261104-01", "C1", "A1", "K5", "M1|GENERIC"), blocked]), quality=red_wk)
    h.check("R2 lần hoàn trước bị chặn (chưa gửi) → lượt sau thử lại", k5 in by_key(acts)
            and by_key(acts)[k5].rule_id == R.Q_REVERT)
    nxt = {"M1": dict(red_wk["M1"], week="2026-W45", assessed_at="2026-11-07T09:00:00+00:00"), "M2": red_wk["M2"]}
    acts = plan(w, b, ledger=led2, quality=nxt)
    h.check("R2 tuần ĐỎ MỚI (tuần kế) → được phát hoàn lại", k5 in by_key(acts) and by_key(acts)[k5].rule_id == R.Q_REVERT)
    old_up = dict(up("AS-ZZ-20261028-01", "C1", "A1", "K5", "M1|GENERIC"), executed_at="2026-10-28T10:00:00+00:00")
    mid_up = dict(up("AS-ZZ-20261030-01", "C1", "A1", "K5", "M1|GENERIC"), executed_at="2026-10-30T10:00:00+00:00")
    h.check("R2 cửa sổ 7 ngày neo ở lúc chấm tuần: tăng 30/10 (≤ 7 ngày trước lúc chấm 05/11) vẫn hoàn dù hôm nay "
            "07/11; tăng 28/10 (> 7 ngày trước lúc chấm) không hoàn",
            k5 in by_key(plan(w, b, ledger=ls([mid_up]), quality=red_wk))
            and k5 not in by_key(plan(w, b, ledger=ls([old_up]), quality=red_wk)))
    # ---- R0 đóng băng
    w = W().camp("C1", "M1", "GENERIC", name="M1 generic claude-hold").ag("C1", "A1")
    k1 = w.kw("C1", "A1", "K1", "alpha", 1.50, d14=(56, 112, 14, 2000))
    sk = []
    h.check("R0 claude-hold → không action", k1 not in by_key(plan(w, b, skipped=sk)) and sk)
    w = base_world()
    k1 = w.kw("C1", "A1", "K1", "alpha", 1.50, d14=(56, 112, 14, 2000))
    w.changes.append(dict(ts=NOW - timedelta(days=5), date=(NOW - timedelta(days=5)).date(), entity_type="KEYWORD",
                          entity_key=k1, campaign_id="C1", adgroup_id="A1", entity_id="K1", field="bidAmount",
                          old_value=1.2, new_value=1.5, user_type="USER", modified_by="someone", is_bot=False))
    h.check("R0 người vừa sửa bid 5 ngày → không action", k1 not in by_key(plan(w, b)))
    w = base_world()
    k1 = w.kw("C1", "A1", "K1", "alpha", 1.50, d14=(56, 112, 14, 2000))
    h.check("Chống dao động: không đặt lại mức từng bị hoàn (1,27)", k1 not in by_key(plan(
        w, b, memory=M.Memory(reverted_levels={f"{k1}|bid": [1.27]}))))
    w = base_world()
    k1 = w.kw("C1", "A1", "K1", "alpha", 1.50, d14=(56, 112, 14, 2000))
    prev = {"action_id": "AS-ZZ-20261105-01", "rule_id": "R3_REPAIR", "entity": {"kind": "KEYWORD", "campaign_id": "C1",
            "adgroup_id": "A1", "keyword_id": "K1"}, "field": "bid", "op": "SET", "before": 1.7, "after": 1.5,
            "direction": "DOWN", "cell": "M1|GENERIC", "state": "VERIFIED", "executed_at": "2026-11-05T10:00:00+00:00"}
    h.check("Cooldown 7 ngày trường bid → không action", k1 not in by_key(plan(w, b, ledger=ls([prev]))))
    # ---- R3 CPA goal ở ad group
    w = W().camp("C1", "M1", "GENERIC").ag("C1", "A1", cpa=3.0)
    w.kw("C1", "A1", "K1", "alpha", 1.0, d14=(36.4, 80, 14, 2000))
    w.kw("C1", "A1", "K2", "beta2", 1.0, d14=(36.4, 80, 14, 2000))
    a = by_key(plan(w, b)).get("C:C1/A:A1")
    h.check("R3 CPA goal ad group → 3,00 → 2,70", a is not None and a.field == M.Field.CPA_GOAL and a.after == 2.70,
            str(a and (a.field, a.after)))
    # ---- toàn cục: 1 action/thực thể + làm tròn
    w = base_world()
    w.camp("C3", "M2", "GENERIC").ag("C3", "A3")
    w.kw("C1", "A1", "K1", "alpha", 1.50, d14=(56, 112, 14, 2000))
    w.kw("C1", "A1", "K4", "beta", 1.80, d14=(14, 28, 14, 280))
    w.kw("C1", "A1", "K5", "gamma", 1.00, d14=(84, 168, 70, 7000))
    w.kw("C1", "A1", "K6", "delta", 1.00, d14=(66.5, 133, 35, 3000))
    w.kw("C3", "A3", "K7", "eta", 1.33, d14=(70, 140, 20, 2000))
    w.sov_row("M1", "beta", 0.9).sov_row("M1", "gamma", 0.3)
    acts = plan(w, b)
    keys = [x.entity.key() for x in acts]
    h.check("Không 2 action / thực thể", len(keys) == len(set(keys)) and len(acts) >= 4, str(keys))
    h.check("Mọi giá trị tiền đích làm tròn 0,01", all(cents_ok(x.after) for x in acts))
    h.check("Làm tròn về phía an toàn (giảm: after ≤ before×(1+step) chính xác; tăng: after ≤ trần)",
            all((x.after <= x.before + 1e-9) if x.direction == M.Direction.DOWN else (x.after <= x.before * 1.15 + 1e-9)
                for x in acts if isinstance(x.after, float)))
    h.check("Mọi reason_vi có chữ số và dấu phẩy thập phân", all(any(ch.isdigit() for ch in x.reason_vi) and "," in
                                                                    x.reason_vi for x in acts))
    h.check("fnum kiểu Việt: 1234,5 → 1.234,50", D.fnum(1234.5) == "1.234,50" and D.fnum(3.1) == "3,10")


def _act(field=M.Field.BID, before=1.0, after=1.1, direction=M.Direction.UP, delta=0.0, kind=K.KEYWORD,
         op=M.Op.SET, text=None, payload=None, cell="M1|GENERIC") -> M.Action:
    ref = M.EntityRef(kind, "C1", "A1" if kind != K.CAMPAIGN else None, "K1" if kind == K.KEYWORD else None, text,
                      "EXACT" if text else None)
    return M.Action(action_id="X", product=fakes.FAKE_CODE, rule_id=R.R5_SCALE, entity=ref, field=field, op=op,
                    before=before, after=after, direction=direction, cell=cell, month_spend_delta=delta,
                    create_payload=payload or {})


def _classify(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import policy
    al = mk_alloc(projection_month=3000.0)

    def cls(delta: float, alloc=al) -> M.Action:
        a = _act(delta=delta)
        policy.classify([a], alloc, b, day=DAY)
        return a
    a = cls(600.0)
    h.check("classify 120% đúng biên → AUTO", a.cls == M.ActionClass.AUTO, f"{a.cls}")
    a = cls(601.0)
    h.check("classify 120,03% → NEEDS_APPROVAL LEADER", a.cls == M.ActionClass.NEEDS_APPROVAL and
            a.tier == M.ApprovalTier.LEADER, f"{a.cls} {a.tier}")
    a = cls(1050.0)
    h.check("classify 135% đúng biên → LEADER", a.tier == M.ApprovalTier.LEADER and a.cls == M.ActionClass.NEEDS_APPROVAL)
    a = cls(1051.0)
    h.check("classify 135,03% → OWNER", a.tier == M.ApprovalTier.OWNER and a.cls == M.ActionClass.NEEDS_APPROVAL)
    a = cls(1500.0)
    h.check("classify 150% đúng biên → OWNER", a.tier == M.ApprovalTier.OWNER and a.cls == M.ActionClass.NEEDS_APPROVAL)
    a = cls(1503.0)
    h.check("classify > 150% → FORBIDDEN", a.cls == M.ActionClass.FORBIDDEN)
    a = cls(900.0, mk_alloc(projection_month=3000.0, approved_ceiling_pct=1.35))
    h.check("classify 130% khi có duyệt 135% của việc KHÁC → vẫn NEEDS_APPROVAL (duyệt không nâng trần chung)",
            a.cls == M.ActionClass.NEEDS_APPROVAL and a.tier == M.ApprovalTier.LEADER, f"{a.cls} {a.tier}")
    a = cls(700.0)
    h.check("Đề xuất scale gom group_id SCALE-<ngày>", a.group_id == "SCALE-20261107")
    xs = [_act(delta=400.0), _act(delta=400.0)]
    xs[1].entity = M.EntityRef(K.KEYWORD, "C1", "A1", "K2")
    policy.classify(xs, al, b, day=DAY)
    h.check("Cộng dồn: lệnh 1 (113%) AUTO, lệnh 2 (127%) LEADER", xs[0].cls == M.ActionClass.AUTO and
            xs[1].cls == M.ActionClass.NEEDS_APPROVAL)
    forb = [
        ("bid vượt 1,0 × KPI → FORBIDDEN", _act(before=2.1, after=2.5)),
        ("bước bid +30% → FORBIDDEN", _act(before=1.0, after=1.3)),
        ("tạo camp ENABLED → FORBIDDEN", _act(kind=K.CAMPAIGN, field=M.Field.EXISTENCE, op=M.Op.CREATE, before=None,
                                             after={}, payload={"status": "ENABLED", "name": "x"})),
        ("negative brand chủ → FORBIDDEN", _act(kind=K.NEGATIVE, field=M.Field.EXISTENCE, op=M.Op.CREATE, before=None,
                                               after={}, text="zzapp login", direction=M.Direction.DOWN)),
        ("negative brand anh em → FORBIDDEN", _act(kind=K.NEGATIVE, field=M.Field.EXISTENCE, op=M.Op.CREATE,
                                                  before=None, after={}, text="yyapp", direction=M.Direction.DOWN)),
        ("xoá thực thể (status DELETED) → FORBIDDEN", _act(field=M.Field.STATUS, before="ENABLED", after="DELETED",
                                                          direction=M.Direction.DOWN)),
    ]
    for label, a in forb:
        policy.classify([a], al, b, day=DAY)
        h.check(label, a.cls == M.ActionClass.FORBIDDEN, f"{a.cls} {a.evidence}")
    a = _act(kind=K.NEGATIVE, field=M.Field.EXISTENCE, op=M.Op.CREATE, before=None, after={}, text="free games",
             direction=M.Direction.DOWN)
    policy.classify([a], al, b, day=DAY)
    h.check("negative thường → AUTO", a.cls == M.ActionClass.AUTO)
    a = _act(before=30.0, after=25.5, direction=M.Direction.DOWN)
    policy.classify([a], al, b, day=DAY)
    h.check("hạ bid từ mức đang trên trần cứng về phía an toàn → AUTO (khớp writer)", a.cls == M.ActionClass.AUTO,
            f"{a.cls} {a.evidence}")
    a = _act(before=30.0, after=31.0)
    policy.classify([a], al, b, day=DAY)
    h.check("tăng bid khi đã trên trần cứng → FORBIDDEN", a.cls == M.ActionClass.FORBIDDEN, f"{a.cls}")


def struct_world() -> W:
    w = W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1", name="M1 exact")
    w.kw("C1", "A1", "K1", "glyph", 1.0, d14=(10, 20, 8, 1000))
    w.camp("C2", "M1", "DISCOVERY").ag("C2", "A2", name="search match", sm=True)
    w.camp("C5", "M1", "BRAND").ag("C5", "A5", name="brand exact")
    w.kw("C5", "A5", "K5", "zzapp", 0.8, d14=(10, 20, 20, 1000))
    w.camp("C3", "M2", "GENERIC").ag("C3", "A3", name="broad group")
    w.kw("C3", "A3", "K3", "vocab", 1.0, mt="BROAD", d14=(5, 10, 1, 500))
    w.camp("C4", "M2", "DISCOVERY").ag("C4", "A4", name="search match", sm=True)
    w.camp("C6", "M2", "COMPETITOR").ag("C6", "A6", name="rival exact")
    w.kw("C6", "A6", "K6", "rival words", 1.0, d14=(20, 40, 0.5, 1000))
    # harvest
    w.st_row("C2", "A2", None, None, None, "learn words", "AUTO", 8, 16, 8)
    w.st_row("C2", "A2", None, None, None, "zzapp dictionary", "AUTO", 3, 6, 6)
    w.st_row("C2", "A2", None, None, None, "yyapp words", "AUTO", 5, 10, 10)
    w.st_row("C2", "A2", None, None, None, "rivalco quiz", "AUTO", 5, 10, 10)
    w.st_row("C2", "A2", None, None, None, "glyph study", "AUTO", 5, 10, 10)
    w.st_row("C4", "A4", None, None, None, "grammar drills", "AUTO", 7, 14, 7)
    w.st_row("C4", "A4", None, None, None, "random stuff", "AUTO", 20, 15, 0)
    # phí
    w.st_row("C1", "A1", "K1", "glyph", "EXACT", "free games", "TARGETED", 5, 25, 0)
    w.st_row("C1", "A1", "K1", "glyph", "EXACT", "zzapp login", "TARGETED", 5, 25, 0)
    w.st_row("C1", "A1", "K1", "glyph", "EXACT", "yyapp", "TARGETED", 5, 25, 0)
    # Broad → Exact
    w.st_row("C3", "A3", "K3", "vocab", "BROAD", "vocab", "TARGETED", 2, 4, 1)
    w.st_row("C3", "A3", "K3", "vocab", "BROAD", "vocab games", "TARGETED", 8, 10, 1)
    w.sib += [dict(market="M1", keyword="glyph study", app_code="YY", campaign_id="Y1", bid=1.0),
              dict(market="M1", keyword="glyph", app_code="YY", campaign_id="Y1", bid=0.9)]
    # S9: hai từ khoá máy đã pause
    w.kw("C1", "A1", "K8", "old one", 1.0, status="PAUSED")
    w.kw("C1", "A1", "K9", "new one", 1.0, status="PAUSED")
    return w


def _pause(aid: str, kid: str, days_ago: int) -> dict:
    return {"action_id": aid, "rule_id": "R1_BRAKE", "entity": {"kind": "KEYWORD", "campaign_id": "C1",
            "adgroup_id": "A1", "keyword_id": kid}, "field": "status", "op": "SET", "before": "ENABLED",
            "after": "PAUSED", "direction": "DOWN", "cell": "M1|GENERIC", "state": "VERIFIED",
            "executed_at": (NOW - timedelta(days=days_ago)).isoformat()}


def _structure(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import structure, diagnose as D
    w = struct_world()
    f = w.facts()
    diags: list = []
    led = ls([_pause("AS-ZZ-20261023-01", "K8", 15), _pause("AS-ZZ-20261028-01", "K9", 10)])
    acts = structure.plan_structure(f, mk_alloc(experiment_cap=3000.0), GREEN, diags, led, M.Memory(), b, mk_ctx())
    texts = lambda rule, kind: [D.norm(a.entity.text) for a in acts if a.rule_id == rule and a.entity.kind == kind]  # noqa: E731
    h1 = [a for a in acts if a.rule_id == R.S1_HARVEST and a.entity.text == "learn words"]
    h.check("S1 harvest 'learn words': cặp nguyên tử keyword (seq0) → negative (seq1)",
            len(h1) == 2 and h1[0].entity.kind == K.KEYWORD and h1[0].group_seq == 0 and
            h1[1].entity.kind == K.NEGATIVE and h1[1].group_seq == 1 and h1[0].group_id == h1[1].group_id and
            h1[1].parent_action_id == h1[0].action_id, str([(a.entity.kind, a.group_seq) for a in h1]))
    h.check("S1 keyword vào ad group Exact của camp Generic, negative ở camp Discovery nguồn",
            h1 and h1[0].entity.campaign_id == "C1" and h1[0].entity.adgroup_id == "A1" and
            h1[1].entity.campaign_id == "C2" and h1[0].entity.match_type == "EXACT")
    h.check("S1 bid khởi điểm = min(CPT 0,50 × 1,1; 0,8 × trần) = 0,55",
            h1 and h1[0].create_payload.get("bidAmount") == 0.55, str(h1 and h1[0].create_payload))
    h.check("S1 thứ mới: is_experiment + cost cap + win_condition", h1 and h1[0].is_experiment and
            h1[0].experiment_cost_cap > 0 and h1[0].win_condition.get("metric") == "cpi")
    hb = [a for a in acts if a.rule_id == R.S1_HARVEST and a.entity.text == "zzapp dictionary"
          and a.entity.kind == K.KEYWORD]
    h.check("S1 term brand chủ → camp Brand", hb and hb[0].entity.campaign_id == "C5", str(hb))
    kw_harv = texts(R.S1_HARVEST, K.KEYWORD)
    h.check("S1 bỏ term brand anh em / đối thủ", "yyapp words" not in kw_harv and "rivalco quiz" not in kw_harv)
    h.check("S1 bỏ term app anh em đang bid cùng thị trường", "glyph study" not in kw_harv)
    g2 = sorted([a for a in acts if a.rule_id == R.S1_HARVEST and a.entity.campaign_id in ("C3", "C4")
                 and a.group_id and a.group_id.startswith("S1-AG")], key=lambda a: a.group_seq)
    h.check("S1 chưa có ad group Exact: CREATE ADGROUP PAUSED → ENABLE → keyword → negative",
            [(a.entity.kind, a.op, a.field) for a in g2] ==
            [(K.ADGROUP, M.Op.CREATE, M.Field.EXISTENCE), (K.ADGROUP, M.Op.SET, M.Field.STATUS),
             (K.KEYWORD, M.Op.CREATE, M.Field.EXISTENCE), (K.NEGATIVE, M.Op.CREATE, M.Field.EXISTENCE)]
            and g2[0].create_payload.get("status") == "PAUSED" and g2[1].after == "ENABLED",
            str([(a.entity.kind, a.op, a.group_seq) for a in g2]))
    negs = [D.norm(a.entity.text) for a in acts if a.entity.kind == K.NEGATIVE]
    h.check("S2 negative 'free games' (chi 5, 25 tap, 0 install)", "free games" in texts(R.S2_NEGATIVE, K.NEGATIVE))
    h.check("Không negative nào khớp brand chủ / anh em", not any(x in ("zzapp login", "yyapp") or "zzapp" in x or
                                                                  "yyapp" in x for x in negs), str(negs))
    s3 = sorted([a for a in acts if a.rule_id == R.S3_MATCH_TYPE], key=lambda a: a.group_seq)
    h.check("S3 Broad→Exact: tạo Exact (seq0) rồi pause Broad (seq1)", len(s3) == 2 and s3[0].op == M.Op.CREATE and
            s3[0].entity.match_type == "EXACT" and s3[1].after == "PAUSED" and s3[1].entity.match_type == "BROAD")
    s4 = [a for a in acts if a.rule_id == R.S4_SEARCH_MATCH]
    h.check("S4 tắt Search Match ad group Discovery M2 (CPI 3,86 > 1,3×KPI)",
            any(a.entity.adgroup_id == "A4" and a.after is False for a in s4), str([(a.entity.key(), a.after) for a in s4]))
    # SPEC v3 §C.4.2 mục 1 (gói A3): S5 thành bộ dựng khuôn — chỉ chạy ở thị trường opt-in structure.markets[M]
    # .allow_create; tên do structops.machine_name dựng (<MKT>_<MÃ>_<LOẠI>_ap<intent8>). Đổi theo SPEC v3 §C.4.2 / §C.5.
    b5 = _struct_bundle(b)
    acts5 = structure.plan_structure(w.facts(), mk_alloc(experiment_cap=3000.0), GREEN, [], led, M.Memory(), b5,
                                     mk_ctx())
    s5 = sorted([a for a in acts5 if a.rule_id == R.S5_NEW_CAMPAIGN], key=lambda a: a.group_seq)
    camp_create = [a for a in s5 if a.entity.kind == K.CAMPAIGN and a.op == M.Op.CREATE]
    h.check("S5 camp Brand mới ở M2, payload PAUSED, tên theo quy ước, ngân sách 2% = 60",
            len(camp_create) == 1 and camp_create[0].create_payload.get("status") == "PAUSED" and
            re.fullmatch(r"M2_ZZ_BRAND_ap[0-9a-f]{8}", str(camp_create[0].create_payload.get("name"))) is not None
            and camp_create[0].create_payload.get("dailyBudgetAmount") == 60.0 and
            camp_create[0].create_payload.get("adamId") == fakes.FAKE_ADAM, str(camp_create and camp_create[0].create_payload))
    h.check("S5 camp mới: CREATE PAUSED đi đầu, ENABLE camp đi cuối", s5 and s5[0] is camp_create[0] and
            s5[-1].entity.kind == K.CAMPAIGN and s5[-1].after == "ENABLED" and s5[-1].month_spend_delta > 0)
    h.check("S5 không tạo camp ở thị trường chưa opt-in (M1)", not any(D.cell_market(a.cell) == "M1" for a in s5))
    h.check("S5 control không có khối structure → không dựng khuôn (SPEC v3 §C.5)",
            not any(a.rule_id == R.S5_NEW_CAMPAIGN for a in acts))
    h.check("Mọi CREATE camp/ad group đều PAUSED", all(a.create_payload.get("status") == "PAUSED" for a in acts
                                                        if a.op == M.Op.CREATE and a.entity.kind in (K.CAMPAIGN, K.ADGROUP)))
    h.check("S6 tạm dừng camp thua (CPI 28 ngày 40 > 1,5×KPI, chi 40 ≥ 10×KPI)",
            any(a.rule_id == R.S6_PAUSE_LOSER and a.entity.key() == "C:C6" and a.after == "PAUSED" for a in acts))
    h.check("S7 thiếu CPP → bỏ qua + Diag A13", not any(a.rule_id == R.S7_CPP for a in acts) and
            any(d.code == "A13" and d.detail.get("source") == "cpp" for d in diags))
    s9 = {a.entity.keyword_id for a in acts if a.rule_id == R.S9_REENABLE}
    h.check("S9 bật lại từ khoá máy pause 15 ngày (không bật cái 10 ngày)", s9 == {"K8"}, str(s9))
    owner: dict[str, set] = {}
    for a in acts:
        owner.setdefault(a.entity.key(), set()).add(a.group_id or a.action_id)
    h.check("Structure: không 2 action / thực thể (ngoài cặp tạo→bật trong cùng nhóm)",
            all(len(g) == 1 for g in owner.values()), str(owner))
    h.check("S1 harvest brand chủ không kèm negative", not any(a.entity.kind == K.NEGATIVE and
                                                               a.entity.text == "zzapp dictionary" for a in acts))
    acts_cut = structure.plan_structure(w.facts(), mk_alloc(experiment_cap=3000.0, regime=M.Regime.CUT), GREEN, [],
                                        led, M.Memory(), b, mk_ctx())
    h.check("Structure CUT ⇒ chỉ DOWN, không negative lẻ của harvest", acts_cut and
            all(a.direction == M.Direction.DOWN for a in acts_cut) and
            not any(a.rule_id == R.S1_HARVEST for a in acts_cut))
    acts_lo = structure.plan_structure(w.facts(), mk_alloc(experiment_cap=100.0), GREEN, [], led, M.Memory(), b5,
                                       mk_ctx())
    h.check("Quỹ thử nghiệm không đủ (100/14 ngày < 10 × KPI ô) → không mở camp mới",
            not any(a.rule_id == R.S5_NEW_CAMPAIGN for a in acts_lo))
    # Stress test 10/11/2026: 2% ngân sách tháng × 14 ngày (28%) > quỹ 10% ⇒ camp mới trước đây KHÔNG BAO GIỜ mở.
    # Nay ngân sách ngày khởi điểm co theo quỹ còn lại: 300/14 = 21,42 USD ≥ 10 × KPI 2 ⇒ mở, ngân sách ≤ quỹ/14.
    acts_mid = structure.plan_structure(w.facts(), mk_alloc(experiment_cap=300.0), GREEN, [], led, M.Memory(), b5,
                                        mk_ctx())
    cr = [a for a in acts_mid if a.rule_id == R.S5_NEW_CAMPAIGN and a.op == M.Op.CREATE
          and a.entity.kind == K.CAMPAIGN]
    h.check("S5 quỹ 300 USD: mở camp với ngân sách ngày co theo quỹ (≤ 300/14), không vượt quỹ",
            bool(cr) and float(cr[0].create_payload.get("dailyBudgetAmount") or 0) <= 300.0 / 14 + 1e-9
            and float(cr[0].experiment_cost_cap) <= 300.0 + 1e-9,
            str([(a.create_payload.get("dailyBudgetAmount"), a.experiment_cost_cap) for a in cr]))


def _structure_fixes(h: Harness, b: M.Bundle) -> None:
    """Khoá lỗi phản biện 07/11: harvest dưới CPT, S3 term rỗng, S4 bật lại vì 0 dòng AUTO, search term cũ,
    R5 ngân sách ô không trần."""
    from asa_autopilot import structure
    # S1: term có CPT cao (view-through: install > tap) → bid khởi điểm bị trần kẹp dưới CPT → KHÔNG harvest
    w = struct_world()
    w.st_row("C2", "A2", None, None, None, "view words", "AUTO", 10, 2, 10)
    sk: list = []
    acts = structure.plan_structure(w.facts(), mk_alloc(experiment_cap=3000.0), GREEN, [], ls(), M.Memory(), b,
                                    mk_ctx(), skipped=sk)
    h.check("S1 không harvest khi bid khởi điểm bị trần kẹp dưới 1,1×CPT (term CPT 5,00)",
            not any(a.rule_id == R.S1_HARVEST and a.entity.text == "view words" for a in acts)
            and any("view words" in str(s.get("entity_key")) and "CPT" in s.get("reason_vi", "") for s in sk),
            str([s for s in sk if "view" in str(s.get("entity_key"))]))
    # S3: phần lớn chi Broad ở search term ẩn (chữ rỗng) → không coi là "lệch term"
    w = W()
    w.camp("C3", "M2", "GENERIC").ag("C3", "A3", name="broad group")
    w.kw("C3", "A3", "K3", "vocab", 1.0, mt="BROAD", d14=(5, 10, 1, 500))
    w.st_row("C3", "A3", "K3", "vocab", "BROAD", "vocab", "TARGETED", 2, 4, 1)
    w.st_row("C3", "A3", "K3", "vocab", "BROAD", "", "TARGETED", 8, 10, 1)
    acts = structure.plan_structure(w.facts(), mk_alloc(experiment_cap=3000.0), GREEN, [], ls(), M.Memory(), b,
                                    mk_ctx())
    h.check("S3 bỏ qua khi 80% chi Broad nằm ở search term ẩn (rỗng)",
            not any(a.rule_id == R.S3_MATCH_TYPE for a in acts), str([a.rule_id for a in acts]))
    # S4: ad group Discovery tắt Search Match, 0 dòng AUTO → bật lại; nhưng KHÔNG nếu chính máy vừa tắt nó
    def s4_world() -> W:
        w = W()
        w.camp("C4", "M2", "DISCOVERY").ag("C4", "A4", name="search match", sm=False)
        return w
    acts = structure.plan_structure(s4_world().facts(), mk_alloc(experiment_cap=3000.0), GREEN, [], ls(), M.Memory(),
                                    b, mk_ctx())
    h.check("S4 (đối chứng): 0 dòng AUTO, chưa từng tắt → bật lại Search Match",
            any(a.rule_id == R.S4_SEARCH_MATCH and a.after is True for a in acts))
    off = {"action_id": "AS-ZZ-20261010-01", "rule_id": "S4_SEARCH_MATCH", "entity_key": "C:C4/A:A4",
           "entity": {"kind": "ADGROUP", "campaign_id": "C4", "adgroup_id": "A4"}, "field": "search_match",
           "op": "SET", "before": True, "after": False, "direction": "DOWN", "cell": "M2|DISCOVERY",
           "state": "VERIFIED", "executed_at": (NOW - timedelta(days=28)).isoformat()}
    acts = structure.plan_structure(s4_world().facts(), mk_alloc(experiment_cap=3000.0), GREEN, [], ls([off]),
                                    M.Memory(), b, mk_ctx())
    h.check("S4 KHÔNG bật lại Search Match máy đã tắt 28 ngày trước (0 dòng AUTO là hệ quả của việc tắt)",
            not any(a.rule_id == R.S4_SEARCH_MATCH and a.after is True for a in acts))
    # search term thiếu/cũ → bỏ S1–S4
    w = struct_world()
    w.st_fresh = False
    acts = structure.plan_structure(w.facts(), mk_alloc(experiment_cap=3000.0), GREEN, [], ls(), M.Memory(), b,
                                    mk_ctx())
    st_rules = {R.S1_HARVEST, R.S2_NEGATIVE, R.S3_MATCH_TYPE, R.S4_SEARCH_MATCH}
    h.check("Cổng search term trượt → không S1/S2/S3/S4", not any(a.rule_id in st_rules for a in acts),
            str(sorted({a.rule_id.value for a in acts})))
    # R5 ngân sách: ô không có trần ngân sách ngày (vd camp UNKNOWN) → không tăng (trước đây headroom = vô hạn)
    w = W().camp("C1", "M1", "GENERIC", budget=100.0).ag("C1", "A1")
    w.camp_daily("C1", (98.0, 200.0, 70.0, 5000.0))
    a = by_key(plan(w, b, alloc=mk_alloc(cell_daily_cap={}))).get("C:C1")
    h.check("R5 ngân sách: ô không có trần ngân sách ngày → không tăng", a is None or a.direction != M.Direction.UP,
            str(a and (a.rule_id, a.after)))


def _diagnose(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import diagnose as D

    def codes(w: W, **kw) -> dict[str, list[M.Diag]]:
        f = w.facts(kw.pop("integrity_ok", True))
        out: dict[str, list] = {}
        for d in D.diagnose(f, kw.pop("alloc", mk_alloc()), kw.pop("quality", GREEN), b):
            out.setdefault(d.code, []).append(d)
        return out
    w = W().camp("C1", "M1", "GENERIC", budget=100.0).ag("C1", "A1")
    w.camp_daily("C1", (98.0, 200.0, 70.0, 5000.0))
    c = codes(w)
    h.check("A01 camp chạm ngân sách 7/7 ngày", "A01" in c and c["A01"][0].detail["days_capped"] == 7)
    w = base_world()
    w.kw("C1", "A1", "K1", "alpha", 1.50, d14=(56, 112, 14, 2000))
    c = codes(w)
    h.check("A02 CPI ô vượt KPI ô (lo80 > 1,1×)", "A02" in c and c["A02"][0].cell == "M1|GENERIC" and
            c["A02"][0].detail["cpi14"] == 4.0)
    w = base_world()
    w.kw("C1", "A1", "K5", "gamma", 1.00, d14=(84, 168, 70, 7000))
    w.sov_row("M1", "gamma", 0.3)
    c = codes(w)
    h.check("A02 không khớp ô CPI 0,6× KPI", "A02" not in c)
    h.check("A05 thiếu hiển thị mà rẻ (share 30%, CPI28 0,6×)", "A05" in c)
    w = base_world()
    w.kw("C1", "A1", "K1", "alpha", 1.0, d14=(20, 40, 14, 2000))
    w.kw("C1", "A1", "K3", "zero", 1.0, d14=(7, 14, 0, 300))
    h.check("A03 từ khoá chi mà 0 install", any(d.detail.get("level") == "keyword" for d in codes(w).get("A03", [])))
    w = base_world()
    w.kw("C1", "A1", "K4", "beta", 1.80, d14=(14, 28, 14, 280))
    w.sov_row("M1", "beta", 0.9)
    h.check("A04 thừa bid (share 90%, bid/CPT 3,6)", "A04" in codes(w))
    w = W().camp("C1", "M1", "GENERIC").ag("C1", "A1", cpa=2.0)
    w.kw("C1", "A1", "K1", "alpha", 1.0, d14=(28, 60, 14, 2000))
    h.check("A06 CPA goal đang ghìm (CPI 2,0 ≥ 0,9×2,0)", "A06" in codes(w))
    w = struct_world()
    c = codes(w)
    h.check("A07 harvest + A08 search term phí", "A07" in c and "A08" in c)
    h.check("A09 chồng lấn app anh em ('glyph' ở M1)", any(d.detail.get("keyword") == "glyph" for d in c.get("A09", [])))
    h.check("A10 rò brand chủ ở Generic/Discovery", "A10" in c)
    w = base_world()
    k1 = w.kw("C1", "A1", "K1", "alpha", 1.0, d14=(10, 20, 10, 2000), prev=(10, 20, 20, 2000))
    w.changes.append(dict(ts=NOW - timedelta(days=4), date=None, entity_type="KEYWORD", entity_key=k1, campaign_id="C1",
                          adgroup_id="A1", entity_id="K1", field="bidAmount", old_value=1.1, new_value=1.0,
                          user_type="USER", modified_by="someone", is_bot=False))
    c = codes(w)
    h.check("A11 người sửa", "A11" in c and c["A11"][0].detail["field"] == "bid")
    h.check("A12 yield −50% 14v14 với impression ổn", "A12" in c)
    h.check("A13 cổng toàn vẹn trượt", "A13" in codes(base_world(), integrity_ok=False))
    h.check("A13 không khớp khi cổng đạt", "A13" not in codes(base_world()))
    h.check("A14 chất lượng ĐỎ", "A14" in codes(base_world(), quality={"M1": {"state": M.QualityState.RED}}))
    w = W().camp("C1", "M1", "GENERIC", budget=15.0)
    h.check("A15 ngân sách 15 < 10×KPI", "A15" in codes(w))
    h.check("A16 nhịp chi vượt (130%)", any(d.detail["direction"] == "over" for d in codes(
        base_world(), alloc=mk_alloc(projection_month=3900.0)).get("A16", [])))


def _structure_cpp_audience(h: Harness, b: M.Bundle) -> None:
    """A6 — S7 gắn CPP có sẵn khi facts có bảng CPP theo thị trường; S8 tách khách cũ khi facts có đối tượng."""
    from asa_autopilot import structure
    w = W()
    w.camp("C1", "M1", "GENERIC").ag("C1", "A1", name="good").ag("C1", "A2", name="weak").ag("C1", "A3", name="mid")
    w.kw("C1", "A1", "K1", "alpha", 1.0, d14=(40, 200, 40, 2000), prev=(40, 200, 40, 2000))
    w.kw("C1", "A2", "K2", "beta", 1.0, d14=(20, 100, 4, 2000), prev=(20, 100, 4, 2000))
    w.kw("C1", "A3", "K3", "gamma", 1.0, d14=(30, 150, 30, 2000), prev=(30, 150, 30, 2000))
    for agid in ("A1", "A2", "A3"):
        w.ents[f"C:C1/A:{agid}"].default_bid = 1.0
    w.cpp = pd.DataFrame([{"cpp_id": "pp-m1", "name": "CPP M1", "state": "VISIBLE", "market": "M1", "locales": "xx",
                           "source": "apple_ads+asc"},
                          {"cpp_id": "pp-m2", "name": "CPP M2", "state": "VISIBLE", "market": "M2", "locales": "yy",
                           "source": "apple_ads"}])
    f = w.facts()
    ad1 = M.EntityRef(K.AD, "C1", "A1", "AD1")       # snapshot có dòng ad (A1 đã có ad) ⇒ biết ad group nào chưa có
    f.entities[ad1.key()] = M.EntityState(ad1, name="ad A1", status="ENABLED")
    f.audience = pd.DataFrame([{"campaign_id": "C1", "adgroup_id": a, "market": "M1", "ctype": "GENERIC",
                                "app_downloader_include": "", "app_downloader_exclude": "", "device": "IPHONE",
                                "split": False} for a in ("A1", "A2", "A3")])
    diags: list = []
    b8 = _struct_bundle(b, audience=True)       # S8 mặc định tắt (SPEC v3 §C.4.2 mục 7) — bật bằng policy để kiểm
    acts = structure.plan_structure(f, mk_alloc(experiment_cap=3000.0), GREEN, diags, ls(), M.Memory(), b8, mk_ctx())
    s7 = [a for a in acts if a.rule_id == R.S7_CPP]
    h.check("A6 S7 gắn CPP có sẵn đúng thị trường vào ad group yield thấp (A2), không tạo CPP",
            len(s7) == 1 and s7[0].entity.kind == K.AD and s7[0].entity.adgroup_id == "A2"
            and s7[0].create_payload.get("productPageId") == "pp-m1",
            str([(a.entity.key(), a.create_payload) for a in s7]))
    # SPEC v3 F6 (gói A3): S8 là MỘT nhóm tạo bản sao PAUSED → chép keyword → bật bản sao; lệnh tạo đứng đầu nhóm
    s8 = sorted([a for a in acts if a.rule_id == R.S8_AUDIENCE and a.op == M.Op.CREATE
                 and a.entity.kind == K.ADGROUP], key=lambda a: a.group_seq)
    h.check("A6 S8 tách khách cũ: CREATE ad group PAUSED cho ad group nhiều install nhất (A1), bid 0,7×, appDownloaders",
            len(s8) == 1 and s8[0].entity.kind == K.ADGROUP and s8[0].create_payload.get("status") == "PAUSED"
            and s8[0].create_payload.get("defaultBidAmount") == 0.7
            and s8[0].create_payload["targetingDimensions"]["appDownloaders"]["included"] == [fakes.FAKE_ADAM]
            and "good" in s8[0].create_payload.get("name", ""), str([(a.entity.key(), a.create_payload) for a in s8]))
    h.check("A6 có CPP + đối tượng → không còn Diag A13 cho cpp/audience",
            not any(d.code == "A13" and d.detail.get("source") in ("cpp", "audience") for d in diags))
    # R2: ô M1 không có CPP nào mang tín hiệu thị trường M1 (chỉ CPP của M2) → không gắn CPP M2, Diag A13 cpp_market
    f_m2 = copy.copy(f)
    f_m2.cpp = w.cpp[w.cpp["market"] == "M2"].reset_index(drop=True)
    d_m2: list = []
    acts_m2 = structure.plan_structure(f_m2, mk_alloc(experiment_cap=3000.0), GREEN, d_m2, ls(), M.Memory(), b,
                                       mk_ctx())
    h.check("R2 S7 không CPP nào khớp thị trường M1 → KHÔNG gắn CPP thị trường khác, Diag A13 'cpp_market' M1",
            not any(a.rule_id == R.S7_CPP for a in acts_m2)
            and any(d.code == "A13" and d.detail.get("source") == "cpp_market" and d.detail.get("market") == "M1"
                    for d in d_m2), str([(d.code, d.detail) for d in d_m2 if d.code == "A13"]))
    f_noad = copy.copy(f)
    f_noad.entities = {k: e for k, e in f.entities.items() if e.ref.kind != K.AD}
    d_noad: list = []
    acts_noad = structure.plan_structure(f_noad, mk_alloc(experiment_cap=3000.0), GREEN, d_noad, ls(), M.Memory(), b,
                                         mk_ctx())
    h.check("F8 snapshot KHÔNG có dòng ad nào (trước A6 / pf_bids) → S7 bỏ qua + Diag A13 'ads' (không gắn CPP trùng)",
            not any(a.rule_id == R.S7_CPP for a in acts_noad)
            and any(d.code == "A13" and d.detail.get("source") == "ads" for d in d_noad))
    h.check("A6 S8 nhóm nguyên tử: tạo bản sao → chép keyword → bật bản sao (F6)",
            bool(s8) and any(a.rule_id == R.S8_AUDIENCE and a.group_id == s8[0].group_id and a.op == M.Op.SET
                             and a.after == "ENABLED" for a in acts))
    acts_off = structure.plan_structure(f, mk_alloc(experiment_cap=3000.0), GREEN, [], ls(), M.Memory(), b, mk_ctx())
    h.check("A6 S8 mặc định tắt (policy structure.audience.enabled = false) → không tách",
            not any(a.rule_id == R.S8_AUDIENCE for a in acts_off))
    f.audience.loc[f.audience["adgroup_id"] == "A3", "split"] = True
    acts2 = structure.plan_structure(f, mk_alloc(experiment_cap=3000.0), GREEN, [], ls(), M.Memory(), b8, mk_ctx())
    h.check("A6 S8 ô đã có ad group tách khách cũ/mới → không tách thêm",
            not any(a.rule_id == R.S8_AUDIENCE for a in acts2))
    import asa_update as W_
    v1 = W_.HttpAsaClient(Path("none.json"), fakes.FAKE_ORG, profile="v1")
    body = {}
    if s8:
        (_m, _p, body), = v1.build_create(K.ADGROUP, M.EntityRef(K.CAMPAIGN, "100"), dict(s8[0].create_payload))
    h.check("A6 writer v1 ánh xạ appDownloaders.included → targeting.appDownloader.include",
            body.get("targeting") == {"appDownloader": {"include": [fakes.FAKE_ADAM]}}, str(body))
    h.raises("A6 writer v1 từ chối chiều đối tượng chưa đối chiếu tài liệu", W_.Refused, v1.build_create, K.ADGROUP,
             M.EntityRef(K.CAMPAIGN, "100"), {"name": "x", "defaultBidAmount": 0.5,
                                               "targetingDimensions": {"gender": {"included": ["M"]}}})
