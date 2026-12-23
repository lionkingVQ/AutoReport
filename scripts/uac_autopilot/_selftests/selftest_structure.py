"""Selftest nhóm `structure` — luật đổi khung UAC (SPEC v3 §C.4.1, §G.2 "structure" + "Hoàn lệnh cấu trúc"). Chủ: U5.

ST1 STRUCT_THEMATIC_CAMP: spec nhân bản (ad group theo key content × ngôn ngữ, chữ dùng lại nguyên văn khi đủ,
    copygen bù tới 5 + 5, ngân sách = kế hoạch tháng ÷ số ngày, tCPA = min(nguồn, 0,9 × KPI), end_date = end_after);
    dưới 50 × tCPA → việc tay kèm số, không tạo; ô đã có camp → không tạo.
ST2 STRUCT_KEY_CONTENT: thiếu → tạo (PAUSED trong camp đang chạy); không media → việc tay brief media; trần policy /
    writer; vòng "tạo → thua → dừng → tạo lại": thua 30 ngày trước → khoá; 100 ngày trước → thế hệ 2; thế hệ 4 → không;
    DISAPPROVED → tạm dừng → tạo lại tối đa 2 lần / 30 ngày rồi việc tay.
ST3 theo dõi: STRUCT_ENABLE (camp: Δ = ngân sách live; ad group trong camp chạy: ngân sách − chi TB 7 ngày; thiếu số →
    không ghi Δ); STRUCT_PAUSE_LOSER chỉ thực thể máy tạo (0 chuyển đổi với 10 × tCPA → bắn; 3 install / 5 × KPI ở
    ngày 7 → không; thua sớm cận dưới CI80; ad group người tạo kém → việc tay); STRUCT_DISAPPROVED_PAUSE;
    STRUCT_OVERLAP_PAUSE sau 100 chuyển đổi (máy tạo → creator machine, người tạo → human = T1 ở classify).
ST4 hoàn lệnh cấu trúc: nhân bản → MỘT lệnh tạm dừng camp; tạo ad group → MỘT lệnh tạm dừng ad group; trạng thái ad
    group → đảo; approvals._rollback_line rẽ nhánh (STOP_ROLLBACK giữ luật); không có bản ghi → không hoàn.
ST5 thay chữ theo K (text_swap + copy_gate + core_text 6.6): ad group K không bị ép thuật ngữ cốt lõi; ad group chưa
    khai → không thay; mixed → luật v2; camp thematic không bị ép chữ cốt lõi (D21 không bắn).
Mọi đề xuất là dữ liệu: không payload ghi, không id tạm, không khoá xoá.
Quy ước: `run(tmp) -> types.SelftestResult`; gốc giả `fakes.fake_root`; bọc `fakes.no_network()`; < 60 giây.

Chạy riêng:  python scripts/uac_autopilot/_selftests/selftest_structure.py
"""
from __future__ import annotations

import copy
import dataclasses
import json
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Iterable, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import fakes as F  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = F.FAKE_CODE
AS_OF = F.FAKE_AS_OF                                    # 2026-11-06
NOW = datetime(AS_OF.year, AS_OF.month, AS_OF.day, 3, 0, tzinfo=timezone.utc)
ASSET = f"customers/{F.FAKE_ACCOUNT}/assets/"
KC, KC2, CORE = F.FAKE_KC_THEME, F.FAKE_KC_THEME2, F.FAKE_CORE_THEME
CELL, CELL_KC = F.CELL_M1, F.CELL_M1_KC
NEW_CAMP = "70001"
COPY_POLICY = {"anchor_terms": {}, "banned_terms": {"*": ["zebra"]}, "number_whitelist": [], "brand_terms": []}
QH = ["Quiz every single day", "Daily quiz practice", "Learn faster with a quiz", "Short quiz drills",
      "Quiz your memory"]
QD = ["Take a quiz in a few minutes each day", "Practice with a daily quiz and track progress",
      "Study smarter with short drills", "Build memory with spaced review", "Learn at your own pace offline"]
GH = ["Glyph practice daily", "Write each glyph right", "Glyph drills for you", "Master every glyph",
      "Glyph lessons on the go"]
GD = ["Trace each glyph step by step", "Glyph writing practice in minutes", "Learn strokes with clear guides",
      "Review glyph shapes every day", "Practice writing anywhere"]


# ============================================================================ fixture dùng chung (structure + testing)
def control_raw(*, thematic_budget: float = 15000.0, glyph_media: bool = True) -> dict:
    """Control v2 giả: sample_control_v2 + copy_policy + camp 502 khai ad group glyph (nguồn chữ / media của K2)."""
    raw = F.sample_control_v2()
    raw["copy_policy"] = copy.deepcopy(COPY_POLICY)
    for c in raw["cells"]:
        if c["cell"] == CELL_KC:
            c["plan"][0]["monthly_budget"] = thematic_budget
    for c in raw["campaigns"]:
        if c["campaign_id"] == "502":
            c["text_languages"] = ["en"]
            c["ad_groups"] = [{"ad_group_id": "7021", "name_hint": "EN glyph", "key_content": [KC2],
                               "language": "en"}]
            c["allowed_levers"] = list(c["allowed_levers"]) + ["ad_group_status"]
    return raw


def live_ad(ad_id: str, ag: str, cid: str, *, h: Iterable[str], d: Iterable[str], images=(), videos=(),
            status: str = "ENABLED", approval: str = "APPROVED") -> T.LiveAd:
    return T.LiveAd(ad_id=ad_id, ad_group_id=ag, campaign_id=cid, status=status, approval_status=approval,
                    images=tuple(images), videos=tuple(videos), headlines=tuple(h), descriptions=tuple(d))


def live_ag(ag: str, cid: str, name: str, *, status: str = "ENABLED", kc: tuple = (), lang: Optional[str] = "en",
            src: str = "declared", ads: Iterable[T.LiveAd] = ()) -> T.LiveAdGroup:
    return T.LiveAdGroup(ad_group_id=ag, campaign_id=cid, name=name, status=status, key_content=tuple(kc),
                         kc_source=src, language=lang, ads=list(ads))


def live_camp(cid: str, name: str, *, status: str = "ENABLED", budget: Optional[float] = 1500.0,
              tcpa: Optional[float] = 9.5, cell: Optional[str] = CELL, ags: Iterable[T.LiveAdGroup] = (),
              registered: bool = False, end_date: Optional[str] = None) -> T.LiveCampaign:
    return T.LiveCampaign(campaign_id=cid, customer_id=F.FAKE_ACCOUNT, name=name, status=status, app_id=F.FAKE_APP,
                          budget=budget, tcpa=tcpa, end_date=end_date, managed=True, registered=registered, cell=cell,
                          ad_groups={g.ad_group_id: g for g in ags})


def base_tree(*, glyph_media: bool = True, quiz_media: bool = True) -> T.LiveTree:
    q_ad = live_ad("9101", "7011", "501", h=QH, d=QD, images=[ASSET + "5001"] if quiz_media else [],
                   videos=[ASSET + "5002"] if quiz_media else [])
    m_ad = live_ad("9102", "7012", "501", h=["Glossary for every day", "Look up any term", "Learn new words fast"],
                   d=["Your wordbook in one app", "Daily practice made simple"])
    g_ad = live_ad("9201", "7021", "502", h=GH, d=GD, images=[ASSET + "5011"] if glyph_media else [],
                   videos=[ASSET + "5012"] if glyph_media else [])
    c501 = live_camp("501", "ZZ_M_and_501", ags=[live_ag("7011", "501", "EN quiz", kc=(KC,), ads=[q_ad]),
                                                 live_ag("7012", "501", "EN best", kc=(CORE,), src="mixed",
                                                         ads=[m_ad])])
    c502 = live_camp("502", "ZZ_M_and_502", ags=[live_ag("7021", "502", "EN glyph", kc=(KC2,), ads=[g_ad])])
    c503 = live_camp("503", "ZZ_M_and_503", cell=F.CELL_M2)
    return T.LiveTree(product=CODE, as_of=AS_OF, settings_date=AS_OF, ad_groups_date=AS_OF, ads_date=AS_OF,
                      campaigns={"501": c501, "502": c502, "503": c503})


def cday(cid: str, d: date, cost: float, inst: float, *, cell: str = CELL, budget: float = 1500.0) -> T.CampaignDay:
    return T.CampaignDay(date=d, customer_id=F.FAKE_ACCOUNT, campaign_id=cid, campaign_name=f"c{cid}",
                         app_id=F.FAKE_APP, platform=T.Platform.ANDROID, cell=cell, managed=True, cost=cost,
                         impressions=cost * 100, clicks=cost, conversions=inst, installs=inst, install_share=1.0,
                         budget=budget)


def nday(cid: str, ag: str, d: date, cost: float, inst: float, network: str = "SEARCH") -> T.NetworkDay:
    return T.NetworkDay(date=d, campaign_id=cid, network=network, cost=cost, impressions=cost * 100, clicks=cost,
                        conversions=inst, installs=inst, ad_group_id=ag)


def base_days(days: int = 40) -> list[T.CampaignDay]:
    out = []
    for i in range(days):
        d = AS_OF - timedelta(days=i)
        out += [cday("501", d, 1200.0, 130.0), cday("502", d, 900.0, 100.0), cday("503", d, 400.0, 40.0,
                                                                                 cell=F.CELL_M2)]
    return out


def metrics(cid: str, *, budget: float = 1500.0, spend_avg7: Optional[float] = 1200.0, tcpa: float = 9.5,
            phi: float = 1.4, limited: bool = False, cpi7: Optional[float] = 9.2) -> SimpleNamespace:
    return SimpleNamespace(campaign_id=cid, budget=budget, spend_avg7=spend_avg7, tcpa=tcpa, phi=phi,
                           budget_state=T.BudgetState.LIMITED if limited else T.BudgetState.NOT_LIMITED,
                           cpi7=SimpleNamespace(value=cpi7) if cpi7 is not None else None, extra={})


def settings() -> dict[str, dict]:
    row = {"campaign.advertisingChannelSubType": "APP_CAMPAIGN", "campaign.biddingStrategyType": "TARGET_CPA",
           "campaign.appCampaignSetting.biddingStrategyGoalType": F.INSTALL_GOAL,
           "campaign.selectiveOptimization.conversionActions": F.INSTALL_ACTION}
    return {"501": dict(row), "502": dict(row)}


class Fx:
    """Một lượt giả: control (gốc giả) + policy + sổ dựng tay + cây live + số theo ngày. `ctx()` → structure.Ctx với
    bản control HIỆU LỰC (config.effective_control trên sổ)."""

    def __init__(self, fr: F.FakeRoot, *, raw: Optional[dict] = None, tree: Optional[T.LiveTree] = None):
        from uac_autopilot import config as C
        fr.write_control(raw or control_raw())
        fr.write_core(F.sample_product_core_v2())
        self.C = C
        self.pctx = C.product_ctx(CODE)
        self.ctl = C.load_control(CODE, self.pctx)
        self.pol = C.load_policy(CODE)
        self.state = T.LedgerState(product=CODE)
        self.tree = tree or base_tree()
        self.days = base_days()
        self.network: list[T.NetworkDay] = []
        self.metrics = {"501": metrics("501"), "502": metrics("502")}
        self.cells: dict[str, Any] = {}
        self.now, self.as_of = NOW, AS_OF
        self.generator = None
        self.seq = 0

    # ---- sổ
    def created(self, rec: dict, ts: datetime) -> dict:
        self.state.struct_created.append({**rec, "_ts": ts.isoformat(), "_seq": len(self.state.struct_created) + 1})
        return rec

    def action(self, p: T.Proposal, *, state: T.ActionState = T.ActionState.EXECUTED,
               at: Optional[datetime] = None, aid: Optional[str] = None) -> T.Action:
        self.seq += 1
        at = at or (self.now - timedelta(days=1))
        a = T.Action(action_id=aid or f"GA-ZZ-{at:%Y%m%d}-{self.seq:02d}", proposal=p,
                     classification=T.Classification(T.ActionClass.AUTO), state=state, run_id="r",
                     created_at=at.isoformat(),
                     executed_at=at.isoformat() if state in T.APPLIED_STATES else None)
        self.state.actions[a.action_id] = a
        return a

    def ctx(self, **kw: Any) -> Any:
        from uac_autopilot import structure as ST
        eff = self.C.effective_control(self.ctl, self.state)
        facts = SimpleNamespace(days=list(self.days), network=list(self.network), settings_latest=settings(),
                                tree=self.tree, change_events=[], data_through=self.as_of)
        base = dict(code=CODE, control=eff, policy=self.pol, ledger=self.state, now=self.now, as_of=self.as_of,
                    product=self.pctx, facts=facts, metrics=dict(self.metrics), cells=dict(self.cells),
                    generator=self.generator, root=None)
        base.update(kw)
        return ST.Ctx(**base)


def prop(rule: T.RuleId, fld: T.Field, before: Any, after: Any, *, cid: str = "501", cell: str = CELL,
         evidence: Optional[dict] = None, currency: str = F.FAKE_CURRENCY) -> T.Proposal:
    d = T.direction_of(fld, before, after)
    return T.Proposal(product=CODE, customer_id=F.FAKE_ACCOUNT, campaign_id=cid, app_id=F.FAKE_APP, cell=cell,
                      rule_id=rule, field=fld, before=before, after=after, step_pct=None, direction=d,
                      currency=currency, evidence=dict(evidence or {}), expectation=None, rollback_condition=None,
                      review_date=None, is_increase=d is T.Direction.UP)


def agv(ag: str, status: str) -> dict:
    return T.entity_status_value(T.Field.AD_GROUP_STATUS, ad_group_id=ag, status=status)


def _no_remove(obj: Any) -> bool:
    """Đề xuất là dữ liệu: không khoá xoá / trạng thái xoá ở bất kỳ đâu (khoá dựng bằng ghép chuỗi)."""
    rm = "re" + "move"
    s = T.canonical_json(T.to_jsonable(obj)).lower()
    return f'"{rm}"' not in s and f'"{rm}d"' not in s and "customers/" + F.FAKE_ACCOUNT + "/campaigns/-" not in s


def by_rule(props: Iterable[T.Proposal], rule: T.RuleId, *, manual: Optional[bool] = None) -> list[T.Proposal]:
    out = [p for p in props if p.rule_id is rule]
    if manual is not None:
        out = [p for p in out if (p.field is None) == manual]
    return out


# ============================================================================ ST1 camp chuyên đề
def _thematic(h: Harness, tmp: Path) -> None:
    from autopilot_core import structops as S
    from uac_autopilot import structure as ST
    from uac_autopilot import copygen
    with F.fake_root(tmp / "a") as fr:
        fx = Fx(fr)
        res = ST.plan_result(fx.ctx())
        th = by_rule(res["proposals"], T.RuleId.STRUCT_THEMATIC_CAMP, manual=False)
        p = th[0] if th else None
        spec = (p.after or {}).get("spec") if p is not None else {}
        h.check("ST1 STRUCT_THEMATIC_CAMP: ô thematic chưa có camp → MỘT lệnh nhân bản camp core của ô cha (501)",
                len(th) == 1 and p.field is T.Field.CAMPAIGN_CLONE and p.campaign_id == "501"
                and p.cell == CELL_KC and spec.get("source_campaign_id") == "501", str(res["notes"])[:400])
        if p is None:
            return
        ags = spec.get("ad_groups") or []
        ad = (ags[0].get("ad") if ags else {}) or {}
        h.check("ST1 spec: một ad group theo key content × ngôn ngữ của ad group nguồn (quiz / en), tên khớp mẫu máy",
                [(g.get("key_content"), g.get("language")) for g in ags] == [([KC], "en")]
                and S.name_intent(spec["name"]) == p.evidence["intent_key"][:8]
                and spec["name"].startswith("[AP] M1_ZZ_AND_") and ags[0]["name"].startswith("quiz_en_ap"),
                str(ags)[:300])
        h.check("ST1 chữ dùng lại NGUYÊN VĂN khi đủ (5 + 5 từ ad group nguồn cùng K + ngôn ngữ), không gọi bộ sinh",
                ad.get("headlines") == QH and ad.get("descriptions") == QD and p.evidence.get("reused") == 10
                and p.evidence.get("generated") == 0, str(ad)[:300])
        h.check("ST1 media dùng lại của ad group cùng K cùng thị trường (≥ 1 ảnh + ≥ 1 video)",
                ad.get("images") == [ASSET + "5001"] and ad.get("youtube_videos") == [ASSET + "5002"])
        h.check("ST1 ngân sách = kế hoạch tháng ô ÷ số ngày (15.000 ÷ 30 = 500); tCPA = min(nguồn 9,5; 0,9 × KPI 10)",
                spec.get("daily_budget") == 500.0 and spec.get("target_cpa") == 9.0, str(spec.get("daily_budget")))
        h.check("ST1 end_date = end_after của ô; purpose thematic; expect_source lấy từ CSV cài đặt (app, bid, goal)",
                spec.get("end_date") == "2026-12-06" and spec.get("purpose") == "thematic"
                and spec["expect_source"].get("app_id") == F.FAKE_APP
                and spec["expect_source"].get("goal") == F.INSTALL_GOAL)
        h.check("ST1 hợp đồng I5: before = {source_campaign_id, absent: tên đích}; after = {spec, spec_sha256, "
                "intent_key}; chiều không chi (NONE)",
                p.before.get("source_campaign_id") == "501" and p.before.get("absent") == spec["name"]
                and p.after.get("spec_sha256") and p.after.get("intent_key") == p.evidence["intent_key"]
                and not p.is_increase, str(p.before))
        h.check("ST1 đề xuất là dữ liệu: không khoá xoá, không id tạm", _no_remove(p))
        kc = by_rule(res["proposals"], T.RuleId.STRUCT_KEY_CONTENT, manual=False)
        h.check("ST2 cùng lượt: STRUCT_KEY_CONTENT tạo ad group glyph / en còn thiếu trong 501 (ad_group_plan)",
                len(kc) == 1 and kc[0].field is T.Field.AD_GROUP_CREATE and kc[0].campaign_id == "501"
                and kc[0].after["spec"]["ad_groups"][0]["key_content"] == [KC2]
                and kc[0].after["spec"]["ad_groups"][0]["ad"]["headlines"] == GH
                and kc[0].before.get("container_campaign_id") == "501"
                and kc[0].evidence.get("container_status") == "ENABLED", str(res["notes"])[:300])
        h.check("ST2 trần trong CÙNG lượt: camp (1 ad group) + ad group thứ 2 = 2 ≤ trần 1 ngày (2) → không vượt",
                not p.evidence.get("over_policy_cap") and kc and not kc[0].evidence.get("over_policy_cap"))
        h.check("ST1 tất định: chạy lại cùng ngữ cảnh ra cùng intent_key / spec_sha256",
                [x.after.get("spec_sha256") for x in ST.plan(fx.ctx()) if x.field is not None]
                == [x.after.get("spec_sha256") for x in res["proposals"] if x.field is not None])

        # copygen bù khi chữ dùng lại thiếu
        fx.tree.campaigns["501"].ad_groups["7011"].ads[0] = live_ad(
            "9101", "7011", "501", h=QH[:2], d=QD[:1], images=[ASSET + "5001"], videos=[ASSET + "5002"])
        gen = copygen.FakeGenerator(lambda pk: (["Quiz drills that stick", "Your quiz coach", "Quiz with friends"]
                                                if pk["field_type"] == "HEADLINE" else
                                                ["Quiz yourself with short daily sets", "Answer and review quickly",
                                                 "Practice with focused sets of questions"]))
        p2 = by_rule(ST.plan(fx.ctx(generator=gen)), T.RuleId.STRUCT_THEMATIC_CAMP, manual=False)
        ad2 = p2[0].after["spec"]["ad_groups"][0]["ad"] if p2 else {}
        pk = gen.packets[0] if gen.packets else {}
        h.check("ST1 chữ thiếu → copygen viết phần thiếu tới 5 + 5 (qua copy_gate), gói có ad_group_name / "
                "key_content / required_terms / avoid_terms",
                len(ad2.get("headlines") or []) == 5 and len(ad2.get("descriptions") or []) == 4
                and ad2["headlines"][:2] == QH[:2] and pk.get("key_content") == [KC]
                and KC in (pk.get("required_terms") or []) and KC2 in (pk.get("avoid_terms") or [])
                and pk.get("ad_group_name", "").startswith("quiz_en_ap"), f"{ad2} {str(pk)[:200]}")
        p3 = ST.plan_result(fx.ctx(generator=None))
        h.check("ST1 chữ dưới sàn 3 + 2 sau bộ kiểm (không bộ sinh) → không tạo, việc tay viết thêm dòng",
                not by_rule(p3["proposals"], T.RuleId.STRUCT_THEMATIC_CAMP, manual=False)
                and any("sàn" in x.manual_text for x in by_rule(p3["proposals"], T.RuleId.STRUCT_THEMATIC_CAMP,
                                                                 manual=True)), str(p3["notes"])[:200])

    with F.fake_root(tmp / "b") as fr:
        fx = Fx(fr, raw=control_raw(thematic_budget=12000.0))
        res = ST.plan_result(fx.ctx())
        man = by_rule(res["proposals"], T.RuleId.STRUCT_THEMATIC_CAMP, manual=True)
        h.check("ST1 ngân sách ngày ô (400) < 50 × tCPA (450) → KHÔNG tạo, việc tay kèm số cần / ô cho",
                not by_rule(res["proposals"], T.RuleId.STRUCT_THEMATIC_CAMP, manual=False) and man
                and "450" in man[0].manual_text and "400" in man[0].manual_text
                and man[0].evidence.get("min_daily") == 450.0, man[0].manual_text if man else str(res["notes"]))
    with F.fake_root(tmp / "c") as fr:
        fx = Fx(fr, tree=base_tree(quiz_media=False))
        res = ST.plan_result(fx.ctx())
        man = by_rule(res["proposals"], T.RuleId.STRUCT_THEMATIC_CAMP, manual=True)
        h.check("ST1 không có ảnh / video cùng K → việc tay brief media, không tạo camp",
                not by_rule(res["proposals"], T.RuleId.STRUCT_THEMATIC_CAMP, manual=False) and man
                and "media" in man[0].manual_text.lower())
        # ô đã có camp máy tạo (STRUCT_CREATED) → không tạo thêm
        fx.tree = base_tree()
        fx.created(F.struct_created_record(campaign_id=NEW_CAMP, ad_group_ids=["80001"]), NOW - timedelta(days=3))
        fx.tree.campaigns[NEW_CAMP] = live_camp(NEW_CAMP, "x", status="PAUSED", budget=500.0, cell=CELL_KC,
                                                registered=True)
        res = ST.plan_result(fx.ctx())
        h.check("ST1 ô đã có camp (máy đã tạo, đăng ký qua effective_control) → không tạo lại",
                not by_rule(res["proposals"], T.RuleId.STRUCT_THEMATIC_CAMP))
        res = ST.plan_result(fx.ctx(control=fx.C.effective_control(fx.ctl, fx.state), facts=SimpleNamespace(
            days=fx.days, network=[], settings_latest=settings(), tree=None, change_events=[])))
        h.check("ST đọc lỗi: lượt không có cây live → không tạo gì, ghi chú", not res["proposals"]
                and any("cây live" in x for x in res["notes"]))


# ============================================================================ ST2 ad group key content
def _key_content(h: Harness, tmp: Path) -> None:
    from autopilot_core import structops as S
    from uac_autopilot import structure as ST
    base = {"product": CODE, "network": "GG", "kind": "ad_group_create", "parent": "501", "purpose": "key_content",
            "key_content": [KC2], "language": "en", "market": "M1", "test_id": None}

    def kc_props(fx: Fx) -> tuple[list, list, list]:
        r = ST.plan_result(fx.ctx())
        return (by_rule(r["proposals"], T.RuleId.STRUCT_KEY_CONTENT, manual=False),
                by_rule(r["proposals"], T.RuleId.STRUCT_KEY_CONTENT, manual=True), r["notes"])

    def gen_rec(fx: Fx, gen: int, ag: str, ts: datetime) -> dict:
        rec = F.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="key_content", cell=CELL,
                                      key_content=(KC2,), language="en", ad_group_ids=[ag], ad_ids=[f"9{ag}"],
                                      generation=gen, action_id=f"GA-ZZ-{ts:%Y%m%d}-{gen:02d}",
                                      source_campaign_id=None, parent="501")
        return fx.created(rec, ts)

    def paused(fx: Fx, ag: str, rule: T.RuleId, at: datetime, ik: str) -> None:
        fx.action(prop(rule, T.Field.AD_GROUP_STATUS, agv(ag, "ENABLED"), agv(ag, "PAUSED"),
                       evidence={"intent_key": ik, "ad_group_id": ag}), at=at)
        fx.tree.campaigns["501"].ad_groups[ag] = live_ag(ag, "501", f"glyph_en_ap{ik[:8]}", status="PAUSED",
                                                         kc=(KC2,), src="registered")

    with F.fake_root(tmp / "a") as fr:
        fx = Fx(fr, tree=base_tree(glyph_media=False))
        ok, man, notes = kc_props(fx)
        h.check("ST2 không media + allow_text_only false → việc tay brief media cho key content, không tạo",
                not ok and man and "media" in man[0].manual_text.lower() and KC2 in man[0].manual_text, str(notes))
    with F.fake_root(tmp / "b") as fr:
        fx = Fx(fr)
        r1 = gen_rec(fx, 1, "80001", NOW - timedelta(days=40))
        paused(fx, "80001", T.RuleId.STRUCT_PAUSE_LOSER, NOW - timedelta(days=30), r1["intent_key"])
        ok, man, notes = kc_props(fx)
        h.check("ST2 thế hệ trước thua 30 ngày trước → khoá 90 ngày, không tạo lại", not ok and not man
                and any("glyph" in x for x in notes), str(notes))
    with F.fake_root(tmp / "c") as fr:
        fx = Fx(fr)
        r1 = gen_rec(fx, 1, "80001", NOW - timedelta(days=130))
        paused(fx, "80001", T.RuleId.STRUCT_PAUSE_LOSER, NOW - timedelta(days=100), r1["intent_key"])
        ok, man, notes = kc_props(fx)
        ik2 = S.intent_key({**base, "generation": 2})
        h.check("ST2 thua 100 ngày trước → được tạo lại, thế hệ 2 (intent_key khác thế hệ 1)",
                len(ok) == 1 and ok[0].evidence.get("generation") == 2 and ok[0].after["intent_key"] == ik2
                and ik2 != r1["intent_key"], str(notes))
        # thế hệ 4 → không
        for g in (2, 3):
            rg = gen_rec(fx, g, f"8000{g}", NOW - timedelta(days=130 - g))
            paused(fx, f"8000{g}", T.RuleId.STRUCT_DISAPPROVED_PAUSE, NOW - timedelta(days=120 - g),
                   rg["intent_key"])
        ok, man, notes = kc_props(fx)
        h.check("ST2 đã đủ 3 thế hệ → thế hệ 4 không tạo", not ok and any("thế hệ" in x or "3" in x for x in notes),
                str(notes))
    with F.fake_root(tmp / "d") as fr:
        fx = Fx(fr)
        r1 = gen_rec(fx, 1, "80001", NOW - timedelta(days=10))
        paused(fx, "80001", T.RuleId.STRUCT_DISAPPROVED_PAUSE, NOW - timedelta(days=8), r1["intent_key"])
        ok, man, notes = kc_props(fx)
        h.check("ST2 ad group máy tạo bị DISAPPROVED → đã dừng → tạo lại thế hệ 2 (chữ khác do lượt sinh mới)",
                len(ok) == 1 and ok[0].evidence.get("generation") == 2, str(notes))
        r2 = gen_rec(fx, 2, "80002", NOW - timedelta(days=6))
        paused(fx, "80002", T.RuleId.STRUCT_DISAPPROVED_PAUSE, NOW - timedelta(days=4), r2["intent_key"])
        ok, man, notes = kc_props(fx)
        h.check("ST2 bị từ chối 2 lần / 30 ngày → việc tay, không tạo thế hệ 3",
                not ok and man and "từ chối" in man[0].manual_text, str(notes))
    with F.fake_root(tmp / "e") as fr:
        fx = Fx(fr)
        r1 = gen_rec(fx, 1, "80001", NOW - timedelta(hours=5))
        fx.tree.campaigns["501"].ad_groups["80001"] = live_ag("80001", "501", "x", status="PAUSED", kc=(KC2,),
                                                              src="registered")
        ok, man, notes = kc_props(fx)
        h.check("ST2 ad group máy vừa tạo còn PAUSED chờ bật → không tạo thêm (chống tạo trùng)", not ok and not man)
        live = prop(T.RuleId.STRUCT_KEY_CONTENT, T.Field.AD_GROUP_CREATE, {"container_campaign_id": "501"}, {},
                    evidence={"base_intent_key": S.intent_key({**base, "generation": 1})})
    with F.fake_root(tmp / "f") as fr:
        fx = Fx(fr)
        fx.action(live, state=T.ActionState.PENDING_VETO)
        ok, man, notes = kc_props(fx)
        h.check("ST2 lệnh tạo cùng ý định còn sống trên sổ → không đề xuất trùng", not ok)
    with F.fake_root(tmp / "f2") as fr:
        fx = Fx(fr)
        r1 = gen_rec(fx, 1, "80001", NOW - timedelta(days=10))
        paused(fx, "80001", T.RuleId.EMAIL_ROLLBACK, NOW - timedelta(days=8), r1["intent_key"])
        ok, man, notes = kc_props(fx)
        h.check("ST2 người HOAN ad group máy tạo → máy không tự tạo lại (chỉ tạo lại sau thua / bị từ chối)",
                not ok and not man and any("không tạo lại" in x for x in notes), str(notes))
    with F.fake_root(tmp / "g") as fr:
        fx = Fx(fr)
        # 1 ad group máy tạo hôm nay + 1 ad group của camp chuyên đề đề xuất CÙNG lượt → ad group glyph là cái thứ 3:
        # vượt trần policy 1 ngày (2), còn trong trần writer (3)
        fx.created(F.struct_created_record(campaign_id="502", kind="ad_group_create", purpose="key_content",
                                           cell=CELL, key_content=(KC,), ad_group_ids=["81000"],
                                           action_id="GA-ZZ-20261106-10", source_campaign_id=None,
                                           parent="502"), NOW - timedelta(hours=2))
        ok, man, notes = kc_props(fx)
        h.check("ST2 vượt trần policy (tính cả đề xuất tạo cùng lượt, còn trong trần writer) → vẫn đề xuất, đánh dấu "
                "over_policy_cap (classify → T1)", ok and ok[0].evidence.get("over_policy_cap") is True, str(notes))
        fx.created(F.struct_created_record(campaign_id="502", kind="ad_group_create", purpose="key_content",
                                           cell=CELL, key_content=(KC,), ad_group_ids=["81009"],
                                           action_id="GA-ZZ-20261106-19", source_campaign_id=None, parent="502"),
                   NOW - timedelta(hours=1))
        ok, man, notes = kc_props(fx)
        h.check("ST2 vượt trần writer (3 ad group / ngày) → không đề xuất, ghi chú", not ok
                and any("trần writer" in x for x in notes), str(notes))


# ============================================================================ ST3 theo dõi
def _watch(h: Harness, tmp: Path) -> None:
    from uac_autopilot import structure as ST
    with F.fake_root(tmp / "a") as fr:
        fx = Fx(fr)
        rec = fx.created(F.struct_created_record(campaign_id=NEW_CAMP, ad_group_ids=["80001"], ad_ids=["90001"]),
                         NOW - timedelta(days=1))
        fx.tree.campaigns[NEW_CAMP] = live_camp(NEW_CAMP, rec["name"], status="PAUSED", budget=500.0, cell=CELL_KC,
                                                registered=True, ags=[live_ag("80001", NEW_CAMP, "q", kc=(KC,),
                                                                              src="registered")])
        rag = fx.created(F.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="key_content",
                                                 cell=CELL, key_content=(KC2,), ad_group_ids=["80002"],
                                                 action_id="GA-ZZ-20261105-02", source_campaign_id=None,
                                                 parent="501"), NOW - timedelta(days=1))
        fx.tree.campaigns["501"].ad_groups["80002"] = live_ag("80002", "501", "g", status="PAUSED", kc=(KC2,),
                                                              src="registered")
        w = ST.watch(fx.ctx())
        en = by_rule(w, T.RuleId.STRUCT_ENABLE)
        camp_en = [p for p in en if p.field is T.Field.STATUS]
        ag_en = [p for p in en if p.field is T.Field.AD_GROUP_STATUS]
        h.check("ST3 STRUCT_ENABLE camp máy tạo: PAUSED → ENABLED, chiều TĂNG, delta_spend_day = ngân sách live (500)",
                len(camp_en) == 1 and camp_en[0].campaign_id == NEW_CAMP and camp_en[0].after == "ENABLED"
                and camp_en[0].is_increase and camp_en[0].evidence.get("delta_spend_day") == 500.0, str(en))
        h.check("ST3 STRUCT_ENABLE ad group trong camp đang chạy: Δ = ngân sách camp 1.500 − chi TB 7 ngày 1.200 = 300",
                len(ag_en) == 1 and ag_en[0].after == agv("80002", "ENABLED")
                and ag_en[0].evidence.get("delta_spend_day") == 300.0, str(ag_en))
        fx.metrics["501"] = metrics("501", spend_avg7=None)
        fx.tree.campaigns[NEW_CAMP].budget = None
        w = ST.watch(fx.ctx())
        h.check("ST3 thiếu số (ngân sách live / chi TB 7 ngày) → không ghi delta_spend_day (classify: FORBIDDEN)",
                all("delta_spend_day" not in p.evidence and p.evidence.get("delta_missing")
                    for p in by_rule(w, T.RuleId.STRUCT_ENABLE)) and len(by_rule(w, T.RuleId.STRUCT_ENABLE)) == 2)
        fx.state.changes.append(T.ChangeRecord(ts=(NOW - timedelta(hours=3)).isoformat(), campaign_id=NEW_CAMP,
                                               field=T.Field.STATUS, before="ENABLED", after="PAUSED",
                                               actor_kind="human"))
        h.check("ST3 người đã đụng camp máy tạo sau khi tạo → máy không tự bật",
                not [p for p in by_rule(ST.watch(fx.ctx()), T.RuleId.STRUCT_ENABLE) if p.campaign_id == NEW_CAMP])
        h.check("ST3 lệnh theo dõi là dữ liệu (không khoá xoá)", _no_remove(w))
        fx.tree.campaigns[NEW_CAMP].status = "ENABLED"
        fx.tree.campaigns[NEW_CAMP].end_date = "2026-12-06"
        en_rows = ST.enabled_machine_entities(fx.state, fx.tree)
        h.check("ST3 KILL: danh sách thực thể máy tạo còn ENABLED kèm ngày nền tảng tự dừng (cho cảnh báo P1 của run)",
                [(r["kind"], r["id"], r["end_date"]) for r in en_rows] == [("campaign", NEW_CAMP, "2026-12-06")],
                str(en_rows))

    # STRUCT_PAUSE_LOSER
    with F.fake_root(tmp / "b") as fr:
        fx = Fx(fr)
        t0 = NOW - timedelta(days=7)
        rec = fx.created(F.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="key_content",
                                                 cell=CELL, key_content=(KC2,), ad_group_ids=["80002"],
                                                 action_id="GA-ZZ-20261030-02", source_campaign_id=None,
                                                 parent="501"), t0)
        fx.tree.campaigns["501"].ad_groups["80002"] = live_ag("80002", "501", "g", kc=(KC2,), src="registered")

        def losers() -> list:
            return [p for p in by_rule(ST.watch(fx.ctx()), T.RuleId.STRUCT_PAUSE_LOSER) if p.field is not None]
        # 3 install, chi 50 (5 × KPI) tới ngày 7 → không bắn (luật v3 bị bỏ)
        fx.network = [nday("501", "80002", (t0 + timedelta(days=i)).date(), 50.0 / 7, 3.0 / 7) for i in range(7)]
        h.check("ST3 3 install / chi 5 × KPI ở ngày 7 → KHÔNG bắn (luật v3 đã bỏ)", not losers())
        # 0 chuyển đổi, chi ≥ 10 × tCPA (95)
        fx.network = [nday("501", "80002", (t0 + timedelta(days=i)).date(), 20.0, 0.0) for i in range(7)]
        lz = losers()
        h.check("ST3 0 chuyển đổi với chi ≥ 10 × tCPA → STRUCT_PAUSE_LOSER tạm dừng ad group máy tạo",
                len(lz) == 1 and lz[0].after == agv("80002", "PAUSED") and lz[0].evidence.get("creator") == "machine"
                and "0 chuyển đổi" in lz[0].evidence.get("why", ""), str(lz))
        # thua sớm: sau burn-in, ≥ 7 ngày chín, cận dưới CI80 > 1,5 × KPI
        t1 = NOW - timedelta(days=20)
        fx.state.struct_created[-1]["_ts"] = t1.isoformat()
        fx.network = [nday("501", "80002", (t1 + timedelta(days=i)).date(), 100.0, 3.0) for i in range(20)]
        le = losers()
        h.check("ST3 thua sớm: sau 7 ngày học, ≥ 7 ngày chín, cận dưới CI80 của CPI (33) > 1,5 × KPI → bắn",
                len(le) == 1 and "thua sớm" in le[0].evidence.get("why", "") and le[0].evidence.get("ci_lo", 0) > 15,
                str([p.evidence for p in le]))
        fx.network = [nday("501", "80002", (t1 + timedelta(days=i)).date(), 100.0, 9.0) for i in range(20)]
        h.check("ST3 CPI ≈ 11 (cận dưới CI80 < 1,5 × KPI) → không thua sớm", not losers())
        # ad group NGƯỜI tạo kém → việc tay
        fx.network = [nday("501", "7011", AS_OF - timedelta(days=i), 100.0, 0.0) for i in range(28)]
        w = ST.watch(fx.ctx())
        man = [p for p in by_rule(w, T.RuleId.STRUCT_PAUSE_LOSER) if p.field is None]
        h.check("ST3 ad group do NGƯỜI tạo kém → chỉ việc tay (MANUAL), máy không tự dừng",
                man and man[0].evidence.get("ad_group_id") == "7011"
                and not [p for p in by_rule(w, T.RuleId.STRUCT_PAUSE_LOSER) if p.field is not None
                         and (p.after or {}).get("ad_group_id") == "7011"], str(man))

    # DISAPPROVED + OVERLAP
    with F.fake_root(tmp / "c") as fr:
        fx = Fx(fr)
        fx.tree.campaigns["501"].ad_groups["7011"].ads[0] = live_ad("9101", "7011", "501", h=QH, d=QD,
                                                                     approval="DISAPPROVED")
        dp = by_rule(ST.watch(fx.ctx()), T.RuleId.STRUCT_DISAPPROVED_PAUSE)
        h.check("ST3 ad bị DISAPPROVED, ad group không còn ad chạy được → STRUCT_DISAPPROVED_PAUSE tạm dừng ad group",
                len(dp) == 1 and dp[0].after == agv("7011", "PAUSED") and dp[0].evidence.get("creator") == "human"
                and dp[0].direction is T.Direction.DOWN, str(dp))
    with F.fake_root(tmp / "d") as fr:
        fx = Fx(fr)
        rec = fx.created(F.struct_created_record(campaign_id=NEW_CAMP, ad_group_ids=["80001"]),
                         NOW - timedelta(days=30))
        fx.tree.campaigns[NEW_CAMP] = live_camp(NEW_CAMP, rec["name"], budget=500.0, cell=CELL_KC, registered=True)
        fx.days += [cday(NEW_CAMP, AS_OF - timedelta(days=i), 450.0, 4.0, cell=CELL_KC) for i in range(20)]
        h.check("ST3 camp chuyên đề < 100 chuyển đổi (80) → chưa STRUCT_OVERLAP_PAUSE",
                not by_rule(ST.watch(fx.ctx()), T.RuleId.STRUCT_OVERLAP_PAUSE))
        fx.days += [cday(NEW_CAMP, AS_OF - timedelta(days=i), 450.0, 2.0, cell=CELL_KC) for i in range(20, 26)]
        fx.days += [cday(NEW_CAMP, AS_OF - timedelta(days=i), 450.0, 4.0, cell=CELL_KC) for i in range(3)]
        mrec = fx.created(F.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="key_content",
                                                  cell=CELL, key_content=(KC,), ad_group_ids=["80009"],
                                                  action_id="GA-ZZ-20261001-09", source_campaign_id=None,
                                                  parent="501"), NOW - timedelta(days=40))
        fx.tree.campaigns["501"].ad_groups["80009"] = live_ag("80009", "501", "quiz_m", kc=(KC,), src="registered")
        ov = by_rule(ST.watch(fx.ctx()), T.RuleId.STRUCT_OVERLAP_PAUSE)
        who = {(p.after or {}).get("ad_group_id"): p.evidence.get("creator") for p in ov}
        h.check("ST3 camp chuyên đề K qua 100 chuyển đổi → STRUCT_OVERLAP_PAUSE ad group mang đúng K trong camp core: "
                "máy tạo → creator machine (AUTO), người tạo → human (T1); ad group mixed không đụng",
                who == {"80009": "machine", "7011": "human"} and all(p.campaign_id == "501" for p in ov), str(who))


# ============================================================================ ST4 hoàn lệnh cấu trúc
def _rollback(h: Harness, tmp: Path) -> None:
    from autopilot_core import structops as S
    from uac_autopilot import approvals as AP
    from uac_autopilot import structure as ST
    with F.fake_root(tmp / "a") as fr:
        fx = Fx(fr)
        rec = fx.created(F.struct_created_record(campaign_id=NEW_CAMP, ad_group_ids=["80001"], ad_ids=["90001"],
                                                 action_id="GA-ZZ-20261105-01"), NOW - timedelta(days=1))
        clone = fx.action(prop(T.RuleId.STRUCT_THEMATIC_CAMP, T.Field.CAMPAIGN_CLONE,
                               {"source_campaign_id": "501", "absent": rec["name"]},
                               {"spec": {}, "spec_sha256": "0" * 64, "intent_key": rec["intent_key"]}),
                          aid="GA-ZZ-20261105-01", at=NOW - timedelta(days=1))
        rb = ST.rollback_for(clone, fx.state)
        h.check("ST4 HOAN lệnh nhân bản → MỘT lệnh tạm dừng CAMP máy tạo (structops.rollback_target)",
                rb is not None and rb.field is T.Field.STATUS and rb.campaign_id == NEW_CAMP and rb.after == "PAUSED"
                and rb.parent_id == clone.action_id and rb.rule_id is T.RuleId.EMAIL_ROLLBACK
                and S.rollback_target({k: v for k, v in rec.items() if not k.startswith("_")})["id"] == NEW_CAMP,
                str(rb))
        rag = fx.created(F.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="key_content",
                                                 cell=CELL, key_content=(KC2,), ad_group_ids=["80002"],
                                                 action_id="GA-ZZ-20261105-02", source_campaign_id=None,
                                                 parent="501"), NOW - timedelta(days=1))
        agc = fx.action(prop(T.RuleId.STRUCT_KEY_CONTENT, T.Field.AD_GROUP_CREATE, {"container_campaign_id": "501"},
                             {"spec": {}, "spec_sha256": "1" * 64, "intent_key": rag["intent_key"]}),
                        aid="GA-ZZ-20261105-02", at=NOW - timedelta(days=1))
        fx.action(prop(T.RuleId.STRUCT_ENABLE, T.Field.AD_GROUP_STATUS, agv("80002", "PAUSED"),
                       agv("80002", "ENABLED")), at=NOW - timedelta(hours=10))
        rb2 = ST.rollback_for(agc, fx.state)
        h.check("ST4 HOAN lệnh tạo ad group → MỘT lệnh tạm dừng AD GROUP (before = trạng thái máy đặt cuối: ENABLED)",
                rb2 is not None and rb2.field is T.Field.AD_GROUP_STATUS and rb2.campaign_id == "501"
                and rb2.after == agv("80002", "PAUSED") and rb2.before == agv("80002", "ENABLED")
                and rb2.direction is T.Direction.DOWN, str(rb2))
        st_act = fx.action(prop(T.RuleId.STRUCT_PAUSE_LOSER, T.Field.AD_GROUP_STATUS, agv("7011", "ENABLED"),
                                agv("7011", "PAUSED")))
        rb3 = ST.rollback_for(st_act, fx.state)
        h.check("ST4 HOAN lệnh trạng thái ad group → đảo trạng thái (khuôn hoàn cũ)",
                rb3 is not None and rb3.before == agv("7011", "PAUSED") and rb3.after == agv("7011", "ENABLED"))
        orphan = fx.action(prop(T.RuleId.STRUCT_KEY_CONTENT, T.Field.AD_GROUP_CREATE, {}, {}), aid="GA-ZZ-20261104-07")
        h.check("ST4 lệnh tạo không có bản ghi STRUCT_CREATED → không có lệnh hoàn (None)",
                ST.rollback_for(orphan, fx.state) is None)
        mail = T.InboundMail(message_id="<m1@example.test>", thread_id="t", received_at=NOW.isoformat(),
                             from_addr=F.FAKE_HUMAN, subject="re", text="HOAN", html="", headers={})
        sender = T.SenderCheck(ok=True, handle="ZzLead1", max_tier=T.ActionClass.T3)
        cmd = T.ApprovalCommand(verb=T.ApprovalVerb.HOAN, target=clone.action_id, token="X", line="HOAN")
        ln = AP._rollback_line(clone, T.RuleId.STOP_ROLLBACK, cmd, sender, mail, "ZzLead1", CODE, fx.state)
        h.check("ST4 approvals._rollback_line rẽ nhánh lệnh cấu trúc → structure.rollback_for; luật hoàn của người "
                "gọi (STOP_ROLLBACK) giữ nguyên",
                ln.get("event") == "PROPOSED" and ln.get("rule_id") == "STOP_ROLLBACK" and ln.get("field") == "status"
                and ln.get("campaign_id") == NEW_CAMP and ln.get("after") == "PAUSED"
                and ln.get("parent_id") == clone.action_id, str(ln)[:300])
        ln2 = AP._rollback_line(orphan, T.RuleId.EMAIL_ROLLBACK, cmd, sender, mail, "ZzLead1", CODE, fx.state)
        h.check("ST4 không hoàn tự động được → cảnh báo (ALERT), không dựng lệnh ghi",
                ln2.get("event") == "ALERT" and "ROLLBACK_UNAVAILABLE" in str(ln2), str(ln2)[:200])
        ln3 = AP._rollback_line(fx.action(prop(T.RuleId.R4_SCALE_BUDGET, T.Field.DAILY_BUDGET, 1500.0, 1650.0)),
                                T.RuleId.EMAIL_ROLLBACK, cmd, sender, mail, "ZzLead1", CODE, fx.state)
        h.check("ST4 lệnh số (ngân sách) vẫn đi watch.rollback_proposal như cũ",
                ln3.get("event") == "PROPOSED" and ln3.get("field") == "daily_budget" and ln3.get("after") == 1500.0,
                str(ln3)[:200])
        # HOAN qua apply_command (mã HMAC) → lệnh hoàn; HOAN lần hai → ALREADY_ROLLED_BACK
        keys = {"approval": (b"fake-approval-key-" * 3)[:32]}
        tok = AP.issue_token(AP.action_scope(clone, T.ApprovalVerb.HOAN, ttl_hours=AP._ttl(None)), keys["approval"])
        hcmd = T.ApprovalCommand(verb=T.ApprovalVerb.HOAN, target=clone.action_id, token=tok,
                                 line=f"HOAN {clone.action_id} {tok}")
        # bản gộp 14/11/2026: mọi lệnh trừ DUNG cần bậc HIỆU LỰC trong control (ZzLead1 = T1 của control giả)
        ctl_eff = fx.C.effective_control(fx.ctl, fx.state)
        out = AP.apply_command(hcmd, sender, product=CODE, ledger=fx.state, keys=keys, now=NOW, mail=mail,
                               control=ctl_eff)
        h.check("ST4 HOAN <lệnh nhân bản> <mã> qua email → MỘT đề xuất tạm dừng camp máy tạo",
                [(x.get("event"), x.get("field"), x.get("campaign_id"), x.get("after")) for x in out]
                == [("PROPOSED", "status", NEW_CAMP, "PAUSED")], str(out)[:300])
        child = T.proposal_from_dict(out[0]["detail"]["proposal"]) if out and out[0].get("detail", {}).get(
            "proposal") else prop(T.RuleId.EMAIL_ROLLBACK, T.Field.STATUS, "PAUSED", "PAUSED", cid=NEW_CAMP)
        child.parent_id = clone.action_id
        fx.action(child, state=T.ActionState.PENDING_APPROVAL, at=NOW)
        tok2 = AP.issue_token(AP.action_scope(clone, T.ApprovalVerb.HOAN, ttl_hours=AP._ttl(None)), keys["approval"])
        out2 = AP.apply_command(dataclasses.replace(hcmd, token=tok2), sender, product=CODE, ledger=fx.state,
                                keys=keys, now=NOW, mail=mail, control=ctl_eff)
        h.check("ST4 HOAN lần hai trên cùng lệnh tạo → ALREADY_ROLLED_BACK (mỗi hành động chỉ hoàn một lần)",
                "ALREADY_ROLLED_BACK" in str(out2), str(out2)[:200])
        # DUNG HOAN: gom lệnh tăng 7 ngày — STRUCT_ENABLE ad group (rẽ structure) + STRUCT_ENABLE camp (watch)
        fx2 = Fx(fr)
        en_ag = fx2.action(prop(T.RuleId.STRUCT_ENABLE, T.Field.AD_GROUP_STATUS, agv("80002", "PAUSED"),
                                agv("80002", "ENABLED"), evidence={"delta_spend_day": 300.0}), at=NOW - timedelta(days=2))
        en_ag.proposal.is_increase = True
        fx2.action(prop(T.RuleId.STRUCT_ENABLE, T.Field.STATUS, "PAUSED", "ENABLED", cid=NEW_CAMP, cell=CELL_KC,
                        evidence={"delta_spend_day": 500.0}), at=NOW - timedelta(days=3))
        dh = T.ApprovalCommand(verb=T.ApprovalVerb.DUNG_HOAN, target=CODE, line="DUNG HOAN ZZ")
        out3 = AP.apply_command(dh, sender, product=CODE, ledger=fx2.state, keys=keys, now=NOW, mail=mail,
                                control=fx2.C.effective_control(fx2.ctl, fx2.state))
        got = sorted((x.get("field"), x.get("rule_id"), json.dumps(x.get("after"), sort_keys=True))
                     for x in out3 if x.get("event") == "PROPOSED")
        h.check("ST4 DUNG HOAN gom STRUCT_ENABLE 7 ngày (lệnh tăng): ad group → tạm dừng (rẽ structure), camp → tạm "
                "dừng (watch); kèm KILL",
                [x.get("event") for x in out3][0] == "KILL"
                and got == sorted([("ad_group_status", "STOP_ROLLBACK", json.dumps(agv("80002", "PAUSED"),
                                                                                    sort_keys=True)),
                                   ("status", "STOP_ROLLBACK", json.dumps("PAUSED"))]), str(got))


# ============================================================================ ST5 thay chữ theo K + 6.6
def _text_k(h: Harness, tmp: Path) -> None:
    from uac_autopilot import copy_gate as CG
    from uac_autopilot import core_text as CT
    from uac_autopilot import text_swap as TX
    with F.fake_root(tmp / "a") as fr:
        fx = Fx(fr)
        eff = fx.C.effective_control(fx.ctl, fx.state)
        anchor, why = CG.ad_group_anchor(eff, "501", "7011")
        h.check("ST5 neo chữ ad group 7011 = K quiz (khai báo), ngôn ngữ en", anchor and anchor["mode"] == "k"
                and anchor["k"] == (KC,) and anchor["language"] == "en", str(anchor or why))
        a2, why2 = CG.ad_group_anchor(eff, "501", "7099")
        h.check("ST5 ad group chưa khai → không thay chữ", a2 is None and "chưa khai" in why2)
        a3, _w = CG.ad_group_anchor(eff, "501", "7012")
        h.check("ST5 ad group mixed → luật cốt lõi v2", a3 and a3["mode"] == "v2" and a3["mixed"])
        lines = [("HEADLINE", x) for x in QH] + [("DESCRIPTION", x) for x in QD]
        h.check("ST5 ad group K: dòng riêng lẻ KHÔNG bắt buộc mang thuật ngữ K / thuật ngữ cốt lõi (không ép "
                "'dictionary')", not CG.check_line(eff, "Study smarter with short drills", k=(KC,), lang="en",
                                                   field_type="DESCRIPTION"))
        h.check("ST5 độ phủ K theo cả ad group: đủ ≥ 1 + 1 dòng mang 'quiz' → qua",
                not CG.check_ad_group(eff, lines, k=(KC,), lang="en"))
        h.check("ST5 dòng mang chủ đề ngoài K (glyph) trong ad group quiz → bị chặn",
                bool(CG.check_line(eff, "Glyph drills for you", k=(KC,), lang="en", field_type="HEADLINE")))
        # 6.6: camp thematic (máy đăng ký) không bị ép mức tối thiểu cốt lõi cấp camp
        fx.created(F.struct_created_record(campaign_id=NEW_CAMP, ad_group_ids=["80001"]), NOW - timedelta(days=3))
        eff = fx.C.effective_control(fx.ctl, fx.state)
        extra = {"asset_texts": [{"field_type": ft, "text": t, "enabled": True} for ft, t in lines]}
        cov_t = CT.coverage(eff, extra, campaign_id=NEW_CAMP)
        cov_c = CT.coverage(eff, extra, campaign_id="501")
        h.check("ST5 core_text 6.6: camp thematic thiếu chủ đề cốt lõi → KHÔNG có gaps (D21 không bắn); camp core "
                "cùng chữ → có gaps",
                cov_t is not None and cov_t["gaps"] == [] and cov_t["core_exempt"]
                and cov_c is not None and cov_c["gaps"] and not cov_c["core_exempt"], f"{cov_t} {cov_c}")
        pick, kept = CT.split_candidates(eff, {"asset_texts": [{"asset_id": "a1", "field_type": "HEADLINE",
                                                                "text": "Glossary for every day", "enabled": True}]},
                                         "HEADLINE", ["a1"], 1, campaign_id=NEW_CAMP)
        h.check("ST5 core_text 6.6: camp thematic → dòng mang chủ đề cốt lõi gỡ được (không giữ vì cốt lõi)",
                pick == ["a1"] and not kept)
        h.check("ST5 text_swap: K-mode dùng frozen_entities_at (đọc sổ được) — không lỗi", TX._test_frozen(
            fx.state, AS_OF) == set())


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("structure")
    with F.no_network():
        for name, fn in (("thematic", _thematic), ("key_content", _key_content), ("watch", _watch),
                         ("rollback", _rollback), ("text_k", _text_k)):
            h.guarded(f"khối {name} chạy hết", lambda fn=fn, name=name: fn(h, tmp / name))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        r = run(Path(d))
    for f in r.failures:
        print("  ✗", f)
    print(f"structure: {r.passed}/{r.total} đạt")
    sys.exit(0 if r.passed == r.total else 1)
