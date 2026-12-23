"""Selftest nhóm `struct_exec` — đường ghi lệnh cấu trúc qua engine (SPEC v3 §G.2 "struct_exec"). Chủ: gói U3.

SE1 lớp duyệt (classify, §A.8 + §B): tạm dừng ad group thường → AUTO; ad group ENABLED cuối của camp / ad group cốt lõi
    cuối / camp ENABLED cuối của ô → T1; R3_PAUSE → AUTO trừ camp cuối; R5_BUDGET_TRIM, R4_BUDGET_DOWN → AUTO (cắt > 20%
    so chi thực → T1); R4_SCALE_PROPOSE → T1; R4_SCALE_BUDGET có precedent_block / cum28_x 1,7 → T1, 2,1 → CẤM; bật camp
    mới: Δ = ngân sách (trong phong bì AUTO, vượt → T2), thiếu Δ → CẤM; bật ad group trong camp đang chạy Δ = 100 − 60 =
    40; bật lại thực thể test đã đóng / người đã dừng → CẤM; R3_REENABLE → T1; tạo trong khuôn → AUTO + VETO, ô chưa
    opt-in → T1, thiếu đòn → CẤM, vượt trần policy → T1, vượt trần writer → CẤM; việc tay đổi khung → MANUAL.
SE2 camp đăng ký qua effective_control (I19): tạm dừng camp đăng ký → AUTO (không CẤM); to_write_request không lỗi; R1
    phanh bắn trên camp đăng ký chi mà 0 chuyển đổi; G07 nhận; control.sha không đổi; `ignore` / `unmanaged_assign`.
SE3 G28 từ chối từng điều kiện (policy tắt, ô chưa opt-in ở lớp AUTO, thiếu đòn, spec lệch camp, trần writer / policy,
    thiếu cây live, tên đích đã có, quá số ad group, media ngoài sản phẩm, chữ bị cổng chữ từ chối, test thiếu TEST_PLAN,
    pha ghi: hình dạng nguồn) + G12 người sửa tay 3 ngày.
SE4 executor: argv có chỗ giữ chỗ + cờ --ad-group-status / --ad-status / --end-date; INTENT mang spec_sha256 +
    intent_key trong `after`; EXECUTED mang resource_names + tree_sha256; STRUCT_CREATED (detail) ghi được (ledger không
    ném "khoá lạ") và đăng ký camp mới; tên đích đã có → ALREADY_APPLIED + đăng ký, không gọi writer; KILL → không ghi.
SE5 đối soát: 1 lệnh tạo + 6 change_event cùng resource_names → không KILL; REMOVE của bot → KILL + P1; lệnh trạng thái
    ad group khớp change_event AD_GROUP; CREATE lạ → KILL.
SE6 KILL mà còn camp máy tạo ENABLED → P1 (liệt kê + ngày tự dừng); lượt chạy (run.py) dựng control hiệu lực, nhận
    ignore / unmanaged_assign, DUNG HOAN thêm lệnh dừng test.
Client giả không bao giờ nhận khoá xoá trong mọi ca của area.

Quy ước: `run(tmp) -> types.SelftestResult`; gốc giả `fakes.fake_root`; bọc `fakes.no_network()`; < 60 giây. Writer
được thay bằng writer giả trong tiến trình ở SE4 (đầu-cuối qua writer thật là việc của gói Z).

Chạy riêng:  python scripts/uac_autopilot/_selftests/selftest_struct_exec.py
"""
from __future__ import annotations

import copy
import dataclasses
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
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

A = T.ActionClass
R = T.RuleId
FL = T.Field
CODE = F.FAKE_CODE
ACCT = F.FAKE_ACCOUNT
TZ = timezone(timedelta(hours=7))
NOW = datetime(2026, 11, 4, 11, 0, tzinfo=TZ)          # thứ Tư — trong khung giờ tăng
AS_OF = NOW.date()
NEW = "70001"                                          # camp máy tạo (thematic) đăng ký qua STRUCT_CREATED
NEW_TEST = "70002"                                     # camp test máy tạo
TEST_ID = "GA-ZZ-20261101-9001"
CELL, CELL_KC, CELL2 = F.CELL_M1, F.CELL_M1_KC, F.CELL_M2
KC, KC2 = F.FAKE_KC_THEME, F.FAKE_KC_THEME2
ASSET = f"customers/{ACCT}/assets/"
COPY_POLICY = {"anchor_terms": {}, "banned_terms": {"*": ["zebra"]}, "number_whitelist": [], "brand_terms": []}
QH = ["Quiz every single day", "Daily quiz practice", "Learn faster with a quiz", "Short quiz drills",
      "Quiz your memory"]
QD = ["Take a quiz in a few minutes each day", "Practice with a daily quiz and track progress",
      "Study smarter with short drills", "Build memory with spaced review", "Learn at your own pace offline"]
_RM = "re" + "move"                                    # khoá xoá — ghép chuỗi (SPEC Luật chung)


# ============================================================================ fixture
def _raw(mode: str = "AUTO") -> dict:
    raw = F.sample_control_v2(mode=mode)
    raw["copy_policy"] = copy.deepcopy(COPY_POLICY)
    for c in raw["campaigns"]:
        if c["campaign_id"] == "503":              # ô M2 KHÔNG opt-in đổi khung nhưng camp có đòn tạo ad group
            c["allowed_levers"] = list(c["allowed_levers"]) + ["ad_group_create", "ad_group_status"]
    return raw


def _ts(days_ago: float = 0.0) -> str:
    return (NOW - timedelta(days=days_ago)).astimezone(timezone.utc).isoformat(timespec="seconds")


def _rec(**kw: Any) -> dict:
    base = dict(campaign_id=NEW, cell=CELL_KC, ad_group_ids=["7101"], ad_ids=["9301"], daily_budget=500.0,
                end_date="2026-12-06", action_id="GA-ZZ-20261101-01")
    base.update(kw)
    return F.struct_created_record(**base)


def _state(*recs: tuple[dict, float]) -> T.LedgerState:
    st = T.LedgerState(product=CODE)
    for i, (r, days_ago) in enumerate(recs):
        st.struct_created.append({**r, "_ts": _ts(days_ago), "_seq": i + 1})
    for cid in ("501", "502", "503"):      # một lần chạm cũ (60 ngày) — luật "lần đầu chạm" không che phép thử
        st.changes.append(T.ChangeRecord(ts=_ts(60), campaign_id=cid, field=FL.DAILY_BUDGET, before=1000.0,
                                         after=1000.0, actor_kind="bot", rule_id="R3_REPAIR_BUDGET",
                                         action_id="GA-ZZ-20260905-01"))
    return st


def _ad(ad_id: str, ag: str, cid: str, *, imgs=(ASSET + "5001",), vids=(ASSET + "5002",), status="ENABLED") -> T.LiveAd:
    return T.LiveAd(ad_id=ad_id, ad_group_id=ag, campaign_id=cid, status=status, approval_status="APPROVED",
                    images=tuple(imgs), videos=tuple(vids), headlines=tuple(QH), descriptions=tuple(QD))


def _ag(ag: str, cid: str, name: str, *, status="ENABLED", kc=(), ads=()) -> T.LiveAdGroup:
    return T.LiveAdGroup(ad_group_id=ag, campaign_id=cid, name=name, status=status, key_content=tuple(kc),
                         kc_source="declared", language="en", ads=list(ads))


def _camp(cid: str, *, status="ENABLED", budget=1500.0, cell=CELL, ags=(), registered=False, end=None,
          name=None) -> T.LiveCampaign:
    return T.LiveCampaign(campaign_id=cid, customer_id=ACCT, name=name or f"ZZ_M_and_{cid}", status=status,
                          app_id=F.FAKE_APP, budget=budget, tcpa=9.5, end_date=end, managed=True,
                          registered=registered, cell=cell, ad_groups={g.ad_group_id: g for g in ags})


def _tree(*, s7011="ENABLED", s7012="ENABLED", s502="ENABLED", s503="ENABLED", s_new="PAUSED",
          extra_501=(), new_name: Optional[str] = None) -> T.LiveTree:
    c501 = _camp("501", ags=[_ag("7011", "501", "EN quiz", status=s7011, kc=(KC,), ads=[_ad("9101", "7011", "501")]),
                             _ag("7012", "501", "EN best", status=s7012, kc=(F.FAKE_CORE_THEME,),
                                 ads=[_ad("9102", "7012", "501", imgs=(), vids=())]), *extra_501])
    camps = {"501": c501, "502": _camp("502", status=s502), "503": _camp("503", status=s503, cell=CELL2),
             NEW: _camp(NEW, status=s_new, budget=500.0, cell=CELL_KC, registered=True, end="2026-12-06",
                        name=new_name, ags=[_ag("7101", NEW, "quiz_en_ap0", kc=(KC,),
                                                ads=[_ad("9301", "7101", NEW)])]),
             NEW_TEST: _camp(NEW_TEST, status="ENABLED", budget=200.0, cell=CELL, registered=True, end="2026-11-22",
                             ags=[_ag("7201", NEW_TEST, "quiz_en_ap1", kc=(KC,), ads=[_ad("9401", "7201", NEW_TEST)])])}
    return T.LiveTree(product=CODE, as_of=AS_OF, settings_date=AS_OF, ad_groups_date=AS_OF, ads_date=AS_OF,
                      campaigns=camps)


def _cm(cell: str, *, mb: float, proj: float) -> T.CellMetrics:
    return T.CellMetrics(cell=cell, month="2026-11", kpi_cpi=10.0, monthly_budget=mb, spend_mtd=proj / 10,
                         installs_mtd=100.0, cpi_mtd=9.0, days_elapsed=3, days_in_month=30, envelope_day=mb / 28,
                         expected_spend_day=proj / 30, unmanaged_load=0.0, b_ratio=0.8, pace=1.0, cpi7_lo80=8.0,
                         cpi14_hi80=9.0, projected_month_spend=proj, kpi_control=10.0)


def _verdict(cid: str, cell: str = CELL) -> T.QualityVerdict:
    return T.QualityVerdict(campaign_id=cid, cell=cell, level=T.QualityLevel.CAMPAIGN, state=T.QualityState.GREEN,
                            cause=T.QualityCause.NONE)


class Env:
    """Gốc giả + control v2 (đã nạp product_core + copy_policy) + bản hiệu lực + policy + cây live."""

    def __init__(self, fr: Any, *, mode: str = "AUTO", raw: Optional[dict] = None):
        from uac_autopilot import config as C
        fr.write_control(raw or _raw(mode))
        fr.write_core(F.sample_product_core_v2())
        self.C = C
        self.fr = fr
        self.pctx = dataclasses.replace(C.product_ctx(CODE), quality_level=T.QualityLevel.CAMPAIGN)
        self.ctl = C.load_control(CODE, self.pctx)
        self.pol = C.load_policy(CODE)
        self.state = _state((_rec(), 3.0), (_rec(campaign_id=NEW_TEST, cell=CELL, purpose="test", test_id=TEST_ID,
                                                 ad_group_ids=["7201"], ad_ids=["9401"], daily_budget=200.0,
                                                 end_date="2026-11-22", action_id="GA-ZZ-20261101-02"), 3.0))
        self.eff = C.effective_control(self.ctl, self.state)
        self.tree = _tree()
        self.cells = {CELL: _cm(CELL, mb=60000.0, proj=30000.0), CELL_KC: _cm(CELL_KC, mb=15000.0, proj=1000.0),
                      CELL2: _cm(CELL2, mb=15000.0, proj=8000.0)}
        self.quality = {c: _verdict(c) for c in ("501", "502")}
        self.quality["503"] = _verdict("503", CELL2)

    def cls(self, p: T.Proposal, *, state: Optional[T.LedgerState] = None, tree: Any = "default",
            cells: Optional[dict] = None, pol: Optional[T.PolicyBundle] = None) -> T.Classification:
        from uac_autopilot import classify as CL
        return CL.classify(p, ctx=self.pctx, control=self.eff, policy=pol or self.pol, cells=cells or self.cells,
                           quality=self.quality, ledger=state if state is not None else self.state, as_of=AS_OF,
                           tree=self.tree if tree == "default" else tree)


def prop(rule: R, fld: Optional[FL], before: Any, after: Any, *, cid: str = "501", cell: str = CELL,
         ev: Optional[dict] = None, step: Optional[float] = None) -> T.Proposal:
    d = T.direction_of(fld, before, after) if fld is not None else T.Direction.NONE
    if step is None and fld in (FL.DAILY_BUDGET, FL.TARGET_CPA):
        step = T.step_pct(fld, before, after)
    return T.Proposal(product=CODE, customer_id=ACCT, campaign_id=cid, app_id=F.FAKE_APP, cell=cell, rule_id=rule,
                      field=fld, before=before, after=after, step_pct=step, direction=d, currency=F.FAKE_CURRENCY,
                      evidence=dict(ev or {}), expectation=None, rollback_condition=None, review_date=None,
                      is_increase=d is T.Direction.UP, source="structure")


def ag_status(ag: str, b: str, a: str, *, rule: R = R.STRUCT_PAUSE_LOSER, cid: str = "501", cell: str = CELL,
              ev: Optional[dict] = None) -> T.Proposal:
    return prop(rule, FL.AD_GROUP_STATUS, T.entity_status_value(FL.AD_GROUP_STATUS, ad_group_id=ag, status=b),
                T.entity_status_value(FL.AD_GROUP_STATUS, ad_group_id=ag, status=a), cid=cid, cell=cell, ev=ev)


def create_prop(*, cid: str = "501", cell: str = CELL, kc: str = KC, lang: str = "en", purpose: str = "key_content",
                test_id: Optional[str] = None, imgs=(ASSET + "5001",), vids=(ASSET + "5002",), h=None, d=None,
                gen: int = 1, rule: R = R.STRUCT_KEY_CONTENT, spec_cid: Optional[str] = None) -> T.Proposal:
    from autopilot_core import structops as S
    intent = {"product": CODE, "network": "GG", "kind": "ad_group_create", "parent": cid, "purpose": purpose,
              "key_content": [kc], "language": lang, "market": cell.split("|")[0], "test_id": test_id,
              "generation": gen}
    ik = S.intent_key(intent)
    name = S.machine_name([kc, lang], ik[:8], prefix="")
    spec = {"kind": "ad_group_create", "product": CODE, "customer_id": ACCT, "campaign_id": spec_cid or cid,
            "cell": cell, "purpose": purpose, "test_id": test_id, "intent_key": ik,
            "ad_groups": [{"name": name, "key_content": [kc], "language": lang,
                           "ad": {"headlines": list(h or QH), "descriptions": list(d or QD), "images": list(imgs),
                                  "youtube_videos": list(vids)}}]}
    before, after = T.struct_create_values(FL.AD_GROUP_CREATE, spec=spec, intent_key=ik, parent_campaign_id=cid)
    return prop(rule, FL.AD_GROUP_CREATE, before, after, cid=cid, cell=cell, ev={"generation": gen})


def _pol_set(pol: T.PolicyBundle, dotted: str, value: Any) -> T.PolicyBundle:
    params = copy.deepcopy(pol.params)
    cur = params
    parts = dotted.split(".")
    for part in parts[:-1]:
        cur = cur.setdefault(part, {})
    cur[parts[-1]] = value
    return dataclasses.replace(pol, params=params)


def _cls_of(c: T.Classification) -> A:
    return c.action_class


# ============================================================================ SE1 lớp duyệt
def _t_classify(h: Harness, tmp: Path) -> None:
    from uac_autopilot import classify as CL
    with F.fake_root(tmp / "se1") as fr:
        e = Env(fr)
        c = e.cls(ag_status("7011", "ENABLED", "PAUSED"))
        h.check("SE1 tạm dừng ad group thường → AUTO", c.action_class is A.AUTO, str(c.reasons))
        c = e.cls(ag_status("7012", "ENABLED", "PAUSED"))
        h.check("SE1 dừng ad group cuối mang chủ đề cốt lõi trong camp → T1",
                c.action_class is A.T1 and any("cốt lõi" in r for r in c.reasons), str(c.reasons))
        e.tree = _tree(s7012="PAUSED")
        c = e.cls(ag_status("7011", "ENABLED", "PAUSED"))
        h.check("SE1 dừng ad group ENABLED cuối của camp → T1",
                c.action_class is A.T1 and any("ad group ENABLED cuối" in r for r in c.reasons), str(c.reasons))
        e.tree = _tree()
        c = e.cls(ag_status("7011", "ENABLED", "PAUSED"), tree=None)
        h.check("SE1 không có cây live → tạm dừng ở T1 (không CẤM)", c.action_class is A.T1, str(c.reasons))
        c = e.cls(prop(R.R3_PAUSE, FL.STATUS, "ENABLED", "PAUSED", cid="502", ev={"spend_avg7": 900.0}))
        h.check("SE1 R3_PAUSE → AUTO (không còn luôn-T1)", c.action_class is A.AUTO, str(c.reasons))
        c = e.cls(prop(R.R3_PAUSE, FL.STATUS, "ENABLED", "PAUSED", cid="503", cell=CELL2, ev={"spend_avg7": 400.0}))
        h.check("SE1 R3_PAUSE camp ENABLED cuối của ô → T1",
                c.action_class is A.T1 and any("camp ENABLED cuối" in r for r in c.reasons), str(c.reasons))
        c = e.cls(prop(R.R5_BUDGET_TRIM, FL.DAILY_BUDGET, 1500.0, 1250.0, ev={"spend_avg7": 1200.0}))
        h.check("SE1 R5_BUDGET_TRIM → AUTO", c.action_class is A.AUTO, str(c.reasons))
        c = e.cls(prop(R.R4_BUDGET_DOWN, FL.DAILY_BUDGET, 1500.0, 1350.0, ev={"spend_avg7": 1500.0}))
        h.check("SE1 R4_BUDGET_DOWN −10% → AUTO", c.action_class is A.AUTO, str(c.reasons))
        c = e.cls(prop(R.R4_BUDGET_DOWN, FL.DAILY_BUDGET, 1500.0, 1100.0, ev={"spend_avg7": 1500.0}))
        h.check("SE1 R4_BUDGET_DOWN cắt > 20% so chi thực → T1", c.action_class is A.T1, str(c.reasons))
        c = e.cls(prop(R.R4_SCALE_PROPOSE, FL.DAILY_BUDGET, 1500.0, 1650.0))
        h.check("SE1 R4_SCALE_PROPOSE → T1", c.action_class is A.T1, str(c.reasons))
        base_up = prop(R.R4_SCALE_BUDGET, FL.DAILY_BUDGET, 1500.0, 1650.0)
        c0 = e.cls(base_up)
        h.check("SE1 R4_SCALE_BUDGET +10% trong mọi trần → AUTO (tiền đề)", c0.action_class is A.AUTO, str(c0.reasons))
        c = e.cls(dataclasses.replace(base_up, evidence={"precedent_block": True}))
        h.check("SE1 R4_SCALE_BUDGET precedent_block → T1", c.action_class is A.T1, str(c.reasons))
        c = e.cls(dataclasses.replace(base_up, evidence={"cum28_x": 1.7}))
        h.check("SE1 R4_SCALE_BUDGET cum28_x 1,7 → T1", c.action_class is A.T1, str(c.reasons))
        c = e.cls(dataclasses.replace(base_up, evidence={"cum28_x": 2.1}))
        h.check("SE1 R4_SCALE_BUDGET cum28_x 2,1 → CẤM", c.action_class is A.FORBIDDEN, str(c.reasons))
        # bật camp máy tạo (I3): Δ = ngân sách ngày live của camp
        d = CL.struct_enable_delta(FL.STATUS, camp_budget=500.0)
        en = prop(R.STRUCT_ENABLE, FL.STATUS, "PAUSED", "ENABLED", cid=NEW, cell=CELL_KC, ev={"delta_spend_day": d})
        c = e.cls(en)
        h.check("SE1 bật camp mới: Δ = ngân sách, trong phong bì → AUTO + VETO",
                d == 500.0 and c.action_class is A.AUTO and c.veto_minutes and c.overspend_pct_after is not None,
                f"{d} {c.action_class} {c.reasons}")
        hot = dict(e.cells, **{CELL_KC: _cm(CELL_KC, mb=15000.0, proj=3000.0)})
        c = e.cls(en, cells=hot)
        h.check("SE1 bật camp mới vượt phong bì ≤ 20% → T2 (overspend_after dùng Δ = ngân sách)",
                c.action_class is A.T2 and abs((c.overspend_pct_after or 0) - 10.0) < 1e-6,
                f"{c.action_class} {c.overspend_pct_after}")
        c = e.cls(dataclasses.replace(en, evidence={}))
        h.check("SE1 bật camp mới thiếu delta_spend_day → CẤM (không còn lùi về 0)",
                c.action_class is A.FORBIDDEN and any("delta_spend_day" in r for r in c.reasons), str(c.reasons))
        h.check("SE1 overspend_after: luật đổi khung thiếu Δ → None",
                CL.overspend_after(dataclasses.replace(en, evidence={}), e.cells[CELL_KC]) is None)
        d2 = CL.struct_enable_delta(FL.AD_GROUP_STATUS, camp_budget=100.0, camp_status="ENABLED", camp_spend_avg7=60.0)
        h.check("SE1 bật ad group trong camp đang chạy: ngân sách 100, chi TB7 60 → Δ = 40", d2 == 40.0, str(d2))
        h.check("SE1 Δ ad group: camp chứa PAUSED → 0; thiếu chi TB7 → None",
                CL.struct_enable_delta(FL.AD_GROUP_STATUS, camp_budget=100.0, camp_status="PAUSED") == 0.0
                and CL.struct_enable_delta(FL.AD_GROUP_STATUS, camp_budget=100.0, camp_status="ENABLED",
                                           camp_spend_avg7=None) is None)
        e.tree = _tree(s7011="PAUSED")
        c = e.cls(ag_status("7011", "PAUSED", "ENABLED", rule=R.STRUCT_ENABLE, ev={"delta_spend_day": d2}))
        h.check("SE1 bật ad group trong camp đang chạy (Δ 40) → AUTO", c.action_class is A.AUTO, str(c.reasons))
        st_h = _state((_rec(), 3.0))
        st_h.changes.append(T.ChangeRecord(ts=_ts(1), campaign_id="501", field=FL.AD_GROUP_STATUS,
                                           before={"ad_group_id": "7011", "status": "ENABLED"},
                                           after={"ad_group_id": "7011", "status": "PAUSED"}, actor_kind="human"))
        c = e.cls(ag_status("7011", "PAUSED", "ENABLED", rule=R.STRUCT_ENABLE, ev={"delta_spend_day": d2}), state=st_h)
        h.check("SE1 bật lại ad group NGƯỜI đã dừng → CẤM (I12)", c.action_class is A.FORBIDDEN, str(c.reasons))
        e.tree = _tree()
        st_t = copy.deepcopy(e.state)
        st_t.changes.append(T.ChangeRecord(ts=_ts(1), campaign_id=NEW_TEST, field=FL.STATUS, before="ENABLED",
                                           after="PAUSED", actor_kind="bot", rule_id="T_CLOSE",
                                           action_id="GA-ZZ-20261103-01"))
        c = e.cls(prop(R.STRUCT_ENABLE, FL.STATUS, "PAUSED", "ENABLED", cid=NEW_TEST, ev={"delta_spend_day": 200.0,
                                                                                          "test_id": TEST_ID}),
                  state=st_t)
        h.check("SE1 bật lại camp test đã đóng → CẤM (I21)", c.action_class is A.FORBIDDEN, str(c.reasons))
        c = e.cls(prop(R.T_EXTEND, FL.DAILY_BUDGET, 200.0, 220.0, cid=NEW_TEST, ev={"delta_spend_day": 20.0}))
        h.check("SE1 tăng ngân sách camp test → CẤM (I21)", c.action_class is A.FORBIDDEN, str(c.reasons))
        c = e.cls(prop(R.R3_REENABLE, FL.STATUS, "PAUSED", "ENABLED", cid="502", ev={"spend_avg7": 100.0}),
                  tree=_tree(s502="PAUSED"))
        h.check("SE1 R3_REENABLE → T1", c.action_class is A.T1, str(c.reasons))
        # tạo
        cp = create_prop()
        c = e.cls(cp)
        h.check("SE1 tạo ad group trong khuôn (ô opt-in) → AUTO + VETO structure.veto_minutes_create",
                c.action_class is A.AUTO and c.veto_minutes == int(e.pol.get("structure.veto_minutes_create")),
                f"{c.action_class} {c.veto_minutes} {c.reasons}")
        c = e.cls(create_prop(cid="503", cell=CELL2))
        h.check("SE1 tạo ad group ở ô chưa opt-in (camp có đòn) → T1", c.action_class is A.T1, str(c.reasons))
        c = e.cls(create_prop(cid="502"))
        h.check("SE1 tạo ad group thiếu đòn ad_group_create → CẤM", c.action_class is A.FORBIDDEN, str(c.reasons))
        st2 = _state(*[(_rec(kind="ad_group_create", campaign_id="501", cell=CELL, ad_group_ids=[f"81{i}"],
                             ad_ids=[], action_id=f"GA-ZZ-20261104-0{i}", generation=i + 1), 0.1)
                       for i in range(2)])
        c = e.cls(create_prop(), state=st2)
        h.check("SE1 vượt trần policy (2 ad group / ngày) còn trong trần writer → T1",
                c.action_class is A.T1 and any("trần policy" in r for r in c.reasons), str(c.reasons))
        st3 = _state(*[(_rec(kind="ad_group_create", campaign_id="501", cell=CELL, ad_group_ids=[f"82{i}"],
                             ad_ids=[], action_id=f"GA-ZZ-20261104-1{i}", generation=i + 1), 0.1)
                       for i in range(3)])
        c = e.cls(create_prop(), state=st3)
        h.check("SE1 vượt trần writer (3 ad group / ngày) → CẤM",
                c.action_class is A.FORBIDDEN and any("trần writer" in r for r in c.reasons), str(c.reasons))
        c = e.cls(create_prop(), pol=_pol_set(e.pol, "structure.enabled", False))
        h.check("SE1 policy structure.enabled = false → CẤM", c.action_class is A.FORBIDDEN, str(c.reasons))
        man = dataclasses.replace(prop(R.STRUCT_KEY_CONTENT, None, None, None), manual_text="cần media")
        c = e.cls(man)
        h.check("SE1 việc tay đổi khung (không trường ghi) → MANUAL", c.action_class is A.MANUAL, str(c.reasons))
        c = e.cls(ag_status("7011", "ENABLED", "REMOVED"))
        h.check("SE1 trạng thái REMOVED → CẤM (không bao giờ xoá)", c.action_class is A.FORBIDDEN, str(c.reasons))
        st_ok = CL.initial_state(e.cls(cp), T.Mode.AUTO, T.summarize_guards([]), is_increase=True, rule_id=cp.rule_id)
        h.check("SE1 lệnh tạo AUTO ở chế độ AUTO → PENDING_VETO (run.make_action coi tạo như lệnh có VETO)",
                st_ok is T.ActionState.PENDING_VETO, str(st_ok))


# ============================================================================ SE2 camp đăng ký
def _t_registered(h: Harness, tmp: Path) -> None:
    from uac_autopilot import executor as EX
    from uac_autopilot import guards as GU
    from uac_autopilot import policy as P
    from uac_autopilot._selftests import selftest_guards as SG
    with F.fake_root(tmp / "se2") as fr:
        e = Env(fr)
        h.check("SE2 effective_control đăng ký camp máy tạo, control.sha giữ nguyên",
                NEW in e.eff.campaigns and e.eff.campaigns[NEW].registered and e.eff.sha == e.ctl.sha
                and NEW not in e.ctl.campaigns, f"{sorted(e.eff.campaigns)}")
        c = e.cls(prop(R.T_CLOSE, FL.STATUS, "ENABLED", "PAUSED", cid=NEW_TEST, cell=CELL), tree=_tree())
        h.check("SE2 tạm dừng camp đăng ký → AUTO (không CẤM)", c.action_class is A.AUTO, str(c.reasons))
        c = e.cls(prop(R.STRUCT_PAUSE_LOSER, FL.STATUS, "ENABLED", "PAUSED", cid=NEW, cell=CELL_KC),
                  tree=_tree(s_new="ENABLED"))
        h.check("SE2 tạm dừng camp đăng ký là camp ENABLED cuối của ô chuyên đề → T1 (không CẤM)",
                c.action_class is A.T1, str(c.reasons))
        act = T.Action(action_id="GA-ZZ-20261104-01",
                       proposal=prop(R.STRUCT_PAUSE_LOSER, FL.STATUS, "ENABLED", "PAUSED", cid=NEW, cell=CELL_KC),
                       classification=c, state=T.ActionState.APPROVED, run_id="r", created_at=_ts(0))
        try:
            req = EX.to_write_request(act, e.pctx, e.eff, actor="bot")
            ok = req.campaign_id == NEW and req.field is FL.STATUS
        except Exception as exc:  # noqa: BLE001
            ok, req = False, exc
        h.check("SE2 to_write_request trên camp đăng ký không lỗi", ok, str(req))
        try:
            EX.to_write_request(act, e.pctx, e.ctl, actor="bot")
            h.check("SE2 control file nguyên văn (không hiệu lực) → không có camp máy tạo", False)
        except T.ConfigError:
            h.check("SE2 control file nguyên văn (không hiệu lực) → không có camp máy tạo", True)
        # R1 phanh trên camp đăng ký chi mà 0 chuyển đổi
        camp = e.eff.campaigns[NEW]
        m = SG._cm(NEW, CELL_KC, 0.0001, 9.0, 9.5, 500.0)
        m = dataclasses.replace(m, spend_avg7=480.0, spend7=3360.0, installs7=0.0, conv7=0.0, installs_per_day=0.0)
        flag = T.Flag(code=T.DiagCode.D08, p=T.Priority.P1, where=f"camp {NEW}", flag="chi mà 0 conversion",
                      detail={"spend": 3360.0, "live_zero": True}, campaign_id=NEW, cell=CELL_KC)
        integ = T.IntegrityResult(product=CODE, as_of=AS_OF, passed=True, checks=[],
                                  allowed_directions=[T.Direction.UP, T.Direction.DOWN])
        try:
            p1 = P.plan_campaign(camp, ctx=e.pctx, control=e.eff, policy=e.pol, metrics=m, cell=e.cells[CELL_KC],
                                 regime=T.CellRegime.NEUTRAL, quality=None, flags=[flag], integrity=integ,
                                 ledger=e.state, as_of=AS_OF)
        except Exception as exc:  # noqa: BLE001
            p1 = exc
        h.check("SE2 R1 phanh bắn trên camp đăng ký có chi mà 0 chuyển đổi",
                isinstance(p1, T.Proposal) and p1.rule_id is R.R1_BRAKE and p1.campaign_id == NEW, str(p1))
        if isinstance(p1, T.Proposal):
            c = e.cls(p1)
            h.check("SE2 R1 phanh camp đăng ký → AUTO", c.action_class is A.AUTO, str(c.reasons))
        # G07 nhận camp đăng ký
        fx = SG._base()
        fx.control = e.eff
        fx.p = prop(R.STRUCT_PAUSE_LOSER, FL.STATUS, "ENABLED", "PAUSED", cid=NEW, cell=CELL_KC)
        fx.live = dict(SG._live(NEW, budget=500.0, status="ENABLED"))
        a, g = SG._finish(fx, T.Phase.PLAN)
        r = GU.GUARDS[T.GuardId.G07](a, g, T.Phase.PLAN)
        h.check("SE2 G07 nhận camp đăng ký", r.outcome is T.GuardOutcome.PASS, r.reason)
        fx.control = e.ctl
        a, g = SG._finish(fx, T.Phase.PLAN)
        r = GU.GUARDS[T.GuardId.G07](a, g, T.Phase.PLAN)
        h.check("SE2 G07 trên control file nguyên văn → chặn (camp không khai)", r.outcome is T.GuardOutcome.BLOCK)
        fx.control = e.eff
        fx.p = prop(R.R3_PAUSE, FL.STATUS, "ENABLED", "PAUSED", cid="509", cell=CELL)
        a, g = SG._finish(fx, T.Phase.PLAN)
        r = GU.GUARDS[T.GuardId.G07](a, g, T.Phase.PLAN)
        h.check("SE2 G07: camp unmanaged_assign → chặn ghi (chỉ tính tải)",
                r.outcome is T.GuardOutcome.BLOCK and "unmanaged_assign" in r.reason, r.reason)
        c = e.cls(prop(R.R3_PAUSE, FL.STATUS, "ENABLED", "PAUSED", cid="509", cell=CELL))
        h.check("SE2 classify: camp unmanaged_assign → CẤM ghi", c.action_class is A.FORBIDDEN, str(c.reasons))


# ============================================================================ SE3 G28
def _g28(e: Env, p: T.Proposal, *, cls: A = A.AUTO, phase: T.Phase = T.Phase.PLAN, tree: Any = "default",
         state: Optional[T.LedgerState] = None, pol: Optional[T.PolicyBundle] = None,
         live: Optional[dict] = None, guard: Any = None) -> Any:
    from uac_autopilot import guards as GU
    from uac_autopilot._selftests import selftest_guards as SG
    fx = SG._base()
    fx.control = e.eff
    fx.policy = pol or e.pol
    fx.ledger = copy.deepcopy(state if state is not None else e.state)
    fx.p = p
    fx.cls = cls
    fx.now = NOW
    if live is not None:
        fx.live = live
    a, g = SG._finish(fx, phase)
    g.tree = e.tree if tree == "default" else tree   # type: ignore[attr-defined]
    if guard == "evaluate":
        return GU.evaluate(a, g, phase)
    fn = GU.g28_struct if guard is None else (guard if callable(guard) else GU.GUARDS[guard])
    return fn(a, g, phase)


def _t_g28(h: Harness, tmp: Path) -> None:
    from uac_autopilot._selftests import selftest_guards as SG
    with F.fake_root(tmp / "se3") as fr:
        e = Env(fr)
        ok = _g28(e, create_prop())
        h.check("SE3 G28 lệnh tạo trong khuôn → qua", ok.outcome is T.GuardOutcome.PASS, ok.reason)
        bad: list[tuple[str, Callable[[], T.GuardResult]]] = [
            ("policy structure.enabled ≠ true", lambda: _g28(e, create_prop(),
                                                             pol=_pol_set(e.pol, "structure.enabled", False))),
            ("ô chưa opt-in ở lớp AUTO", lambda: _g28(e, create_prop(cid="503", cell=CELL2))),
            ("thiếu đòn ad_group_create", lambda: _g28(e, create_prop(cid="502"))),
            ("spec trỏ camp khác camp của lệnh", lambda: _g28(e, create_prop(spec_cid="502"))),
            ("vượt trần writer (3 ad group hôm nay)", lambda: _g28(e, create_prop(), state=_state(
                *[(_rec(kind="ad_group_create", campaign_id="501", cell=CELL, ad_group_ids=[f"83{i}"], ad_ids=[],
                        action_id=f"GA-ZZ-20261104-2{i}", generation=i + 1), 0.1) for i in range(3)]))),
            ("vượt trần policy ở lớp AUTO", lambda: _g28(e, create_prop(), state=_state(
                *[(_rec(kind="ad_group_create", campaign_id="501", cell=CELL, ad_group_ids=[f"84{i}"], ad_ids=[],
                        action_id=f"GA-ZZ-20261104-3{i}", generation=i + 1), 0.1) for i in range(2)]))),
            ("không có cây live", lambda: _g28(e, create_prop(), tree=None)),
            ("tên đích đã có trong camp", lambda: _g28(e, create_prop(), tree=_tree(extra_501=[_ag(
                "7019", "501", T.spec_target_name(FL.AD_GROUP_CREATE, create_prop().after["spec"]) or "")]))),
            ("camp chứa vượt số ad group policy ở lớp AUTO", lambda: _g28(e, create_prop(), tree=_tree(extra_501=[
                _ag(str(7300 + i), "501", f"x{i}", status="PAUSED") for i in range(29)]))),
            ("asset ngoài sản phẩm", lambda: _g28(e, create_prop(imgs=(ASSET + "6666",)))),
            ("chữ bị cổng chữ từ chối (từ cấm)", lambda: _g28(e, create_prop(h=QH[:4] + ["Zebra quiz deals"]))),
            ("test thiếu thuật ngữ TEST_PLAN trên sổ", lambda: _g28(e, create_prop(purpose="test",
                                                                                  test_id=TEST_ID))),
            ("pha ghi: camp chứa dùng chiến lược danh mục", lambda: _g28(
                e, create_prop(), phase=T.Phase.EXECUTE,
                live={**SG._live("501", budget=1500.0, status="ENABLED"), "portfolio": "customers/1/biddingStrategies/9",
                      "target_found": None})),
        ]
        for name, fn in bad:
            try:
                r = fn()
                blocked = r.outcome is not T.GuardOutcome.PASS and str(r.reason).startswith("G28")
                h.check(f"SE3 G28 chặn: {name}", blocked, f"{r.outcome} {r.reason}")
            except Exception as exc:  # noqa: BLE001
                h.check(f"SE3 G28 chặn: {name}", False, f"{type(exc).__name__}: {exc}")
        r = _g28(e, create_prop(cid="503", cell=CELL2), cls=A.T1)
        h.check("SE3 G28 ô chưa opt-in nhưng lệnh đã ở T1 (DUYET) → qua", r.outcome is T.GuardOutcome.PASS, r.reason)
        r = _g28(e, create_prop(), phase=T.Phase.EXECUTE,
                 live={**SG._live("501", budget=1500.0, status="ENABLED"), "target_found": None})
        h.check("SE3 G28 pha ghi, nguồn đúng hình dạng → qua", r.outcome is T.GuardOutcome.PASS, r.reason)
        r = _g28(e, ag_status("7011", "ENABLED", "PAUSED"))
        h.check("SE3 G28 không chặn tạm dừng (chiều giảm)", r.outcome is T.GuardOutcome.PASS, r.reason)
        r = _g28(e, ag_status("7099", "PAUSED", "ENABLED", rule=R.STRUCT_ENABLE, ev={"delta_spend_day": 10.0}))
        h.check("SE3 G28 bật ad group không thuộc camp theo cây live → chặn", r.outcome is not T.GuardOutcome.PASS)
        st_h = copy.deepcopy(e.state)
        st_h.changes.append(T.ChangeRecord(ts=_ts(1), campaign_id="501", field=FL.TEXT_ASSETS, before=None, after=None,
                                           actor_kind="human"))
        r = _g28(e, create_prop(), state=st_h, guard=T.GuardId.G12)
        h.check("SE3 G12: người sửa tay camp chứa 1 ngày trước → không tạo vào camp đó",
                r.outcome is not T.GuardOutcome.PASS, r.reason)
        r = _g28(e, ag_status("7011", "ENABLED", "PAUSED"), state=st_h, guard=T.GuardId.G12)
        h.check("SE3 G12: tạm dừng ad group không bị đóng băng đòn khác chặn", r.outcome is T.GuardOutcome.PASS,
                r.reason)
        from uac_autopilot import guards as GU
        res = _g28(e, create_prop(), guard="evaluate")
        ids = {x.guard_id for x in res}
        # G28 / G29 mượn mã G09 / G14 tới khi T.GuardId có mã riêng (ghi chú bàn giao) — xét số guard + guard tiền
        h.check("SE3 bộ guard lệnh cấu trúc: đúng STRUCT_PLAN_GUARDS (không G17 / G20 / G25 / G26 của lệnh tiền)",
                len(res) == len(GU.STRUCT_PLAN_GUARDS) and not ids & {T.GuardId.G17, T.GuardId.G20, T.GuardId.G25,
                                                                     T.GuardId.G26},
                str(sorted(i.value for i in ids)))
        r = _g28(e, create_prop(purpose="test", test_id=TEST_ID, rule=R.T_OPEN), guard=GU._V3_GUARDS["G29"])
        h.check("SE3 G29: lệnh mở test mà test không có trên sổ máy → chặn",
                r.outcome is not T.GuardOutcome.PASS and str(r.reason).startswith("G29"), r.reason)
        r = _g28(e, prop(R.T_CLOSE, FL.STATUS, "ENABLED", "PAUSED", cid=NEW_TEST, ev={"test_id": TEST_ID}),
                 guard=GU._V3_GUARDS["G29"])
        h.check("SE3 G29: tạm dừng thực thể test không bị chặn", r.outcome is T.GuardOutcome.PASS, r.reason)
        # testing F2: ad group gộp T_MERGE sinh lúc test RUNNING / JUDGED; lệnh mở T_OPEN chạy ở pha EXECUTE sau khi
        # review() đã ghi TEST_OPEN (OPENING)
        sha = "b" * 64
        base = {"TEST_REQUEST": {"test_id": TEST_ID, "product": CODE, "network": "GG", "market": "M1", "requester": "h",
                                 "source": "email", "request": {"x": 1}, "cell": CELL},
                "TEST_PLAN": {"test_id": TEST_ID, "plan": {"cell": CELL, "split": "CAMP", "budget_daily": 200.0,
                                                           "budget_total": 4200.0, "end_date": "2026-11-22",
                                                           "terms": {"en": ["quiz"]}},
                              "plan_sha256": sha, "confirm_expires_at": "2026-11-05T00:00:00+00:00"},
                "TEST_CONFIRM": {"test_id": TEST_ID, "plan_sha256": sha, "by": "h", "channel": "email"},
                "TEST_OPEN": {"test_id": TEST_ID, "action_ids": ["GA-ZZ-20261101-02"], "split": "CAMP",
                              "end_date": "2026-11-22"},
                "TEST_CHECK": {"test_id": TEST_ID, "day": 20, "interim": "JUDGE_NOW", "state": "RUNNING"},
                "TEST_RESULT": {"test_id": TEST_ID, "verdict": "WIN", "flags": {"cannibal": False},
                                "numbers": {"n": 1}}}

        def st_with(*evs: str) -> T.LedgerState:
            st = copy.deepcopy(e.state)
            st.test_lines = [{"event": ev, "ts": "2026-11-01T03:00:00+00:00", "seq": i, "detail": dict(base[ev])}
                             for i, ev in enumerate(evs)]
            return st
        run_ = ("TEST_REQUEST", "TEST_PLAN", "TEST_CONFIRM", "TEST_OPEN", "TEST_CHECK")
        pm = create_prop(purpose="merge", test_id=TEST_ID, rule=R.T_MERGE)
        pm.evidence = {**(pm.evidence or {}), "test_id": TEST_ID, "purpose": "merge", "stage": "create"}
        res_m = {name: _g28(e, pm, state=st_with(*evs), guard=GU._V3_GUARDS["G29"]).outcome
                 for name, evs in (("RUNNING", run_), ("JUDGED", run_ + ("TEST_RESULT",)),
                                   ("CONFIRMED", run_[:3]))}
        h.check("SE3 testing F2: G29 cho lệnh tạo ad group gộp T_MERGE khi test RUNNING / JUDGED; CONFIRMED vẫn chặn",
                res_m["RUNNING"] is T.GuardOutcome.PASS and res_m["JUDGED"] is T.GuardOutcome.PASS
                and res_m["CONFIRMED"] is not T.GuardOutcome.PASS, str(res_m))
        # testing F2 (vòng chốt): tháng mới ngân sách ô nhỏ hơn (cam kết test cũ 4.200 > 20% × 15.000) → lệnh gộp (tạo
        # PAUSED / chuyển bật ad group thường) KHÔNG làm tăng cam kết test → G29 không chặn (trước: chặn lặp mỗi lượt)
        cell0 = e.eff.cells[CELL]
        pm0 = cell0.month_plan("2026-11")
        eff0 = e.eff
        e.eff = dataclasses.replace(eff0, cells={**eff0.cells, CELL: dataclasses.replace(
            cell0, plan=[dataclasses.replace(pm0, monthly_budget=15000.0)])})
        try:
            sw = ag_status("7011", "PAUSED", "ENABLED", rule=R.T_MERGE, ev={"test_id": TEST_ID, "stage": "switch"})
            st_j = st_with(*run_, "TEST_RESULT")
            r_c = _g28(e, pm, state=st_j, guard=GU._V3_GUARDS["G29"])
            r_s = _g28(e, sw, state=st_j, guard=GU._V3_GUARDS["G29"])
        finally:
            e.eff = eff0
        h.check("SE3 testing F2: ngân sách ô tháng mới nhỏ (cam kết cũ > 20%) → G29 vẫn cho lệnh gộp T_MERGE (tạo + "
                "chuyển) qua", r_c.outcome is T.GuardOutcome.PASS and r_s.outcome is T.GuardOutcome.PASS,
                f"{r_c.reason} | {r_s.reason}")
        r = _g28(e, create_prop(purpose="test", test_id=TEST_ID, rule=R.T_OPEN), state=st_with(*run_[:4]),
                 guard=GU._V3_GUARDS["G29"], phase=T.Phase.EXECUTE)
        h.check("SE3 testing F2: lệnh mở T_OPEN ở pha EXECUTE khi test đã OPENING → qua", r.outcome is T.GuardOutcome.PASS,
                r.reason)


# ============================================================================ SE4 executor
class _StubWriter:
    """Writer giả trong tiến trình: ghi lại argv; chạy thử → DRY_RUN_OK; ghi thật → APPLIED + resource_names."""

    def __init__(self, rns: list[str], tree_sha: str):
        self.rns, self.tree_sha = rns, tree_sha
        self.calls: list[dict[str, Any]] = []

    def __call__(self, req: T.WriteRequest, client: Any, *, real: bool, now: datetime, **kw: Any):
        from uac_autopilot import executor as EX
        self.calls.append({"real": real, "argv": EX.writer_argv(req, real=real, spec_file="SPEC.json")})
        if not real:
            return 0, {"outcome": "DRY_RUN_OK", "validate": "OK", "request_ids": ["v1"]}
        return 0, {"outcome": "APPLIED", "applied": True, "request_ids": ["r1"], "resource_names": list(self.rns),
                   "tree_sha256": self.tree_sha, "readback": {"ok": True}}


def _exec_env(e: Env, client: Any, act: T.Action, *, kill: bool = False) -> T.GuardContext:
    from uac_autopilot import ledger as L
    led = L.load_state(CODE, key=F.FAKE_SECRET_KEYS["ledger"], now=NOW)
    led.actions[act.action_id] = act
    if kill:
        led.kill = T.KillState(active=True, scope=CODE, reason="DUNG thử")
    run = T.RunContext(run_id="ZZ-20261104T110000-MAIN", product=CODE, slot=T.RunSlot.MAIN, now=NOW, as_of=AS_OF,
                       is_runner=True, dry_run=False, host="h", user="u")
    act_ok = T.Activation(status=T.ActivationStatus.ACTIVE, computed={}, declared={}, ledger=None)
    g = T.GuardContext(run=run, ctx=e.pctx, control=e.eff, policy=e.pol, activation=act_ok, ledger=led,
                       integrity=None, metrics={}, cells=e.cells, quality={}, freeze_windows=[],
                       account_changes_today={ACCT: 0}, api_ops_left=400, effective_mode=T.Mode.AUTO)
    g.tree = e.tree   # type: ignore[attr-defined]
    return g


def _patched(EX: Any, GU: Any, stub: Any) -> Callable[[], None]:
    saved = (EX._run_writer, EX._time_guard, EX._reserve, EX._core_kill_now, GU.evaluate)
    EX._run_writer = stub
    EX._time_guard = lambda a, g: None
    EX._reserve = lambda a, g, k, n: None
    EX._core_kill_now = lambda: None
    GU.evaluate = lambda a, g, ph: [T.GuardResult(T.GuardId.G01, T.GuardOutcome.PASS, "", phase=ph)]

    def restore() -> None:
        EX._run_writer, EX._time_guard, EX._reserve, EX._core_kill_now, GU.evaluate = saved
    return restore


def _no_remove(client: Any) -> bool:
    def walk(o: Any) -> bool:
        if isinstance(o, dict):
            return all(str(k).lower() != _RM and walk(v) for k, v in o.items())
        if isinstance(o, list):
            return all(walk(x) for x in o)
        return True
    return all(walk(c.get("body")) for c in client.calls)


def _t_executor(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    from uac_autopilot import executor as EX
    from uac_autopilot import guards as GU
    from uac_autopilot import ledger as L
    with F.fake_root(tmp / "se4") as fr:
        e = Env(fr)
        keys = dict(F.FAKE_SECRET_KEYS)
        # argv + cờ
        cp = create_prop()
        act = T.Action(action_id="GA-ZZ-20261104-01", proposal=cp, classification=T.Classification(A.AUTO),
                       state=T.ActionState.APPROVED, run_id="r", created_at=_ts(0.1), veto_deadline=_ts(0.05))
        req = EX.to_write_request(act, e.pctx, e.eff, actor="bot")
        argv = EX.writer_argv(req, real=True)
        h.check("SE4 argv lệnh tạo: --create-ad-group --spec-file <chỗ giữ chỗ> --campaign-id, có --apply",
                "--create-ad-group" in argv and argv[argv.index("--spec-file") + 1] == EX.SPEC_FILE_PLACEHOLDER
                and argv[argv.index("--campaign-id") + 1] == "501" and EX.REAL_FLAG in argv, str(argv))
        sp = ag_status("7011", "ENABLED", "PAUSED")
        a2 = EX.writer_argv(EX.to_write_request(dataclasses.replace(act, proposal=sp), e.pctx, e.eff, actor="bot"),
                            real=False)
        h.check("SE4 argv trạng thái ad group: --ad-group-id --ad-group-status PAUSED --expect-before ENABLED",
                a2[a2.index("--ad-group-id") + 1] == "7011" and a2[a2.index("--ad-group-status") + 1] == "PAUSED"
                and a2[a2.index("--expect-before") + 1] == "ENABLED" and "--status" not in a2, str(a2))
        ad_p = prop(R.STRUCT_DISAPPROVED_PAUSE, FL.AD_STATUS,
                    T.entity_status_value(FL.AD_STATUS, ad_group_id="7011", ad_id="9101", status="ENABLED"),
                    T.entity_status_value(FL.AD_STATUS, ad_group_id="7011", ad_id="9101", status="PAUSED"))
        e.eff.campaigns["501"].allowed_levers.append(FL.AD_STATUS) if FL.AD_STATUS not in \
            e.eff.campaigns["501"].allowed_levers else None
        a3 = EX.writer_argv(EX.to_write_request(dataclasses.replace(act, proposal=ad_p), e.pctx, e.eff, actor="bot"),
                            real=False)
        h.check("SE4 argv trạng thái ad: --ad-id --ad-status", a3[a3.index("--ad-id") + 1] == "9101"
                and a3[a3.index("--ad-status") + 1] == "PAUSED", str(a3))
        ed = prop(R.T_EXTEND, FL.END_DATE, "2026-12-06", "2026-12-13", cid=NEW, cell=CELL_KC,
                  ev={"delta_spend_day": 500.0})
        a4 = EX.writer_argv(EX.to_write_request(dataclasses.replace(act, proposal=ed), e.pctx, e.eff, actor="bot"),
                            real=False)
        h.check("SE4 argv hạn camp: --end-date 2026-12-13 --expect-before 2026-12-06",
                a4[a4.index("--end-date") + 1] == "2026-12-13" and a4[a4.index("--expect-before") + 1] == "2026-12-06",
                str(a4))
        # thực thi lệnh tạo với writer giả
        client = F.FakeGoogleAdsClient({"501": F.FakeGoogleAdsClient.camp_state(name="ZZ_M_and_501", cid="501",
                                                                              budget=1500.0, tcpa=9.5)})
        client.add_ad_group("7011", "501", name="EN quiz")
        rns = [f"customers/{ACCT}/adGroups/80001", f"customers/{ACCT}/adGroupAds/80001~90001"]
        stub = _StubWriter(rns, "ab" * 32)
        restore = _patched(EX, GU, stub)
        try:
            gx = _exec_env(e, client, act)
            res = EX.execute_action(act, gx, client, keys=keys, now=NOW)
        finally:
            restore()
        lines = [dict(x) for x in L.read(CODE)]
        intent = next((x for x in lines if x.get("event") == "INTENT"), {})
        h.check("SE4 executor: lệnh tạo → EXECUTED, đúng một lần ghi thật",
                res.state is T.ActionState.EXECUTED and sum(1 for c in stub.calls if c["real"]) == 1,
                f"{res.state} {res.writer_outcome} {res.message}")
        h.check("SE4 INTENT mang spec_sha256 + intent_key trong `after` (không khoá cấp đầu)",
                (intent.get("after") or {}).get("spec_sha256") == cp.after["spec_sha256"]
                and (intent.get("after") or {}).get("intent_key") == cp.after["intent_key"]
                and "spec_sha256" not in intent, str(sorted(intent)))
        h.check("SE4 INTENT băm argv có chỗ giữ chỗ tệp spec",
                (intent.get("detail") or {}).get("argv_sha256")
                == T.sha256_hex(T.canonical_json(EX.writer_argv(
                    EX.to_write_request(act, e.pctx, e.eff, actor=EX._actor(gx)), real=True))))
        exe = next((x for x in lines if x.get("event") == "EXECUTED"), {})
        h.check("SE4 EXECUTED: detail.resource_names + tree_sha256 (writer trả)",
                (exe.get("detail") or {}).get("resource_names") == rns
                and (exe.get("detail") or {}).get("tree_sha256") == "ab" * 32, str(exe.get("detail")))
        sc = [x for x in lines if x.get("event") == "STRUCT_CREATED"]
        det = (sc[0].get("detail") or {}) if sc else {}
        h.check("SE4 STRUCT_CREATED ghi được (đủ trường §A.7 trong detail): ad group 80001, ad 90001, PAUSED trong camp "
                "đang chạy", len(sc) == 1 and det.get("ad_group_ids") == ["80001"] and det.get("ad_ids") == ["90001"]
                and det.get("created_status") == "PAUSED" and det.get("intent_key") == cp.after["intent_key"]
                and det.get("kind") == "ad_group_create", str(det))
        st = L.load_state(CODE, key=keys["ledger"], now=NOW)
        eff2 = C.effective_control(e.ctl, st)
        h.check("SE4 sau STRUCT_CREATED: ad group máy tạo vào bản hiệu lực của camp chứa",
                eff2.campaigns["501"].ad_group("80001") is not None
                and eff2.campaigns["501"].ad_group("80001").registered, str(eff2.campaigns["501"].ad_groups))
        h.check("SE4 client giả không nhận khoá xoá", _no_remove(client))
        # tên đích đã có → ALREADY_APPLIED + đăng ký, không gọi writer
        name = T.spec_target_name(FL.AD_GROUP_CREATE, cp.after["spec"])
        client.add_ad_group("80777", "501", name=name)
        act2 = dataclasses.replace(act, action_id="GA-ZZ-20261104-02")
        stub2 = _StubWriter([], "cd" * 32)
        restore = _patched(EX, GU, stub2)
        try:
            res2 = EX.execute_action(act2, _exec_env(e, client, act2), client, keys=keys, now=NOW)
        finally:
            restore()
        lines = [dict(x) for x in L.read(CODE)]
        sc2 = [x for x in lines if x.get("event") == "STRUCT_CREATED"
               and (x.get("detail") or {}).get("action_id") == "GA-ZZ-20261104-02"]
        h.check("SE4 tên đích đã có → ALREADY_APPLIED, không gọi writer, đăng ký đúng ad group tìm thấy",
                res2.state is T.ActionState.ALREADY_APPLIED and not stub2.calls and len(sc2) == 1
                and (sc2[0].get("detail") or {}).get("ad_group_ids") == ["80777"],
                f"{res2.state} {res2.message} {len(stub2.calls)}")
        # KILL → không ghi
        act3 = dataclasses.replace(act, action_id="GA-ZZ-20261104-03", proposal=create_prop(kc=KC2))
        stub3 = _StubWriter(rns, "ef" * 32)
        restore = _patched(EX, GU, stub3)
        try:
            res3 = EX.execute_action(act3, _exec_env(e, client, act3, kill=True), client, keys=keys, now=NOW)
        finally:
            restore()
        h.check("SE4 sản phẩm đang KILL → không lệnh ghi nào (kể cả chạy thử)",
                res3.writer_outcome == "KILLED" and not stub3.calls, f"{res3.writer_outcome} {len(stub3.calls)}")
        # đọc live trạng thái ad group (đúng camp)
        try:
            live = EX.read_entity(client, sp)
            h.check("SE4 read_entity: ad group live + camp chứa", live.get("status") == "ENABLED"
                    and live.get("campaign_id") == "501", str(live))
        except Exception as exc:  # noqa: BLE001
            h.check("SE4 read_entity: ad group live + camp chứa", False, f"{type(exc).__name__}: {exc}")
        h.check("SE4 client giả không nhận khoá xoá (mọi ca)", _no_remove(client))


# ============================================================================ SE5 đối soát
def _row(ts: datetime, rt: str, rn: str, op: str, *, cid: str = "501", bot: bool = True, changed: str = ""
         ) -> T.ChangeEventRow:
    return T.ChangeEventRow(ts=ts.astimezone(timezone.utc), customer_id=ACCT, campaign_id=cid, resource_type=rt,
                            operation=op, client_type="GOOGLE_ADS_API", user_hash=T.sha256_hex(F.FAKE_BOT),
                            is_bot=bot, changed_fields=changed, resource_name=rn)


def _t_reconcile(h: Harness, tmp: Path) -> None:
    from uac_autopilot import reconcile as RC
    with F.fake_root(tmp / "se5") as fr:
        e = Env(fr)
        t0 = NOW - timedelta(hours=30)
        rns = [f"customers/{ACCT}/campaignBudgets/71001", f"customers/{ACCT}/campaigns/{NEW}",
               f"customers/{ACCT}/campaignCriteria/{NEW}~1", f"customers/{ACCT}/campaignCriteria/{NEW}~2",
               f"customers/{ACCT}/adGroups/7101", f"customers/{ACCT}/adGroupAds/7101~9301"]
        exe = {"event": "EXECUTED", "product": CODE, "action_id": "GA-ZZ-20261103-01", "campaign_id": "501",
               "field": "campaign_clone", "ts": t0.astimezone(timezone.utc).isoformat(),
               "after": {"intent_key": "x"}, "detail": {"resource_names": rns, "tree_sha256": "ab" * 32}}
        kinds = ["CAMPAIGN_BUDGET", "CAMPAIGN", "CAMPAIGN_CRITERION", "CAMPAIGN_CRITERION", "AD_GROUP", "AD_GROUP_AD"]
        evs = [_row(t0 - timedelta(seconds=30), k, rn, "CREATE", cid=NEW) for k, rn in zip(kinds, rns)]
        rr = RC.reconcile(CODE, [exe], evs, bot_identities=[F.FAKE_BOT], control=e.eff, policy=e.pol, now=NOW)
        h.check("SE5 1 lệnh tạo + 6 change_event cùng resource_names → không KILL (ghép nhiều-một)",
                not rr.kill and not rr.mismatches, str(rr.mismatches))
        rr = RC.reconcile(CODE, [exe], evs[:5], bot_identities=[F.FAKE_BOT], control=e.eff, policy=e.pol, now=NOW)
        h.check("SE5 dòng tạo khớp (đủ một change_event) → không báo 'thực thi mà không có change_event'",
                not rr.kill, str(rr.mismatches))
        rm = _row(t0, "AD_GROUP", f"customers/{ACCT}/adGroups/7011", "RE" + "MOVE")
        rr = RC.reconcile(CODE, [exe], evs + [rm], bot_identities=[F.FAKE_BOT], control=e.eff, policy=e.pol, now=NOW)
        ents = RC.ledger_entries(rr, T.RunContext(run_id="x", product=CODE, slot=T.RunSlot.MAIN, now=NOW,
                                                  as_of=AS_OF, is_runner=True, dry_run=False, host="h", user="u"))
        h.check("SE5 change_event xoá của bot → bot_remove → KILL + P1",
                rr.kill and any(m.get("kind") == "bot_remove" and m.get("p") == "P1" for m in rr.mismatches)
                and any(x.get("event") == "KILL" for x in ents)
                and any(x.get("event") == "ALERT" and (x.get("detail") or {}).get("code") == "BOT_REMOVE"
                        for x in ents), str(rr.mismatches))
        stl = {"event": "EXECUTED", "product": CODE, "action_id": "GA-ZZ-20261103-02", "campaign_id": "501",
               "field": "ad_group_status", "ts": t0.astimezone(timezone.utc).isoformat(),
               "before": {"ad_group_id": "7011", "status": "ENABLED"},
               "after": {"ad_group_id": "7011", "status": "PAUSED"}}
        ev_s = _row(t0 - timedelta(seconds=20), "AD_GROUP", f"customers/{ACCT}/adGroups/7011", "UPDATE",
                    changed="status")
        rr = RC.reconcile(CODE, [stl], [ev_s], bot_identities=[F.FAKE_BOT], control=e.eff, policy=e.pol, now=NOW)
        h.check("SE5 lệnh trạng thái ad group khớp change_event AD_GROUP của đúng ad group", not rr.kill,
                str(rr.mismatches))
        ev_o = _row(t0, "AD_GROUP", f"customers/{ACCT}/adGroups/7999", "CREATE")
        rr = RC.reconcile(CODE, [exe], evs + [ev_o], bot_identities=[F.FAKE_BOT], control=e.eff, policy=e.pol,
                          now=NOW)
        h.check("SE5 CREATE của bot không thuộc dòng sổ nào → KILL", rr.kill
                and any(m.get("kind") == "bot_change_without_ledger" for m in rr.mismatches), str(rr.mismatches))
        reg = {"event": "STRUCT_CREATED", "product": CODE, "ts": NOW.astimezone(timezone.utc).isoformat(),
               "detail": _rec(campaign_id="70009", ad_group_ids=["7109"], ad_ids=["9309"])}
        ev_r = [_row(t0, "CAMPAIGN", f"customers/{ACCT}/campaigns/70009", "CREATE", cid="70009"),
                _row(t0, "AD_GROUP", f"customers/{ACCT}/adGroups/7109", "CREATE", cid="70009")]
        rr = RC.reconcile(CODE, [reg], ev_r, bot_identities=[F.FAKE_BOT], control=e.eff, policy=e.pol, now=NOW)
        h.check("SE5 CREATE của thực thể đã đăng ký (tìm thấy tên đích, I4) → không KILL", not rr.kill,
                str(rr.mismatches))


# ============================================================================ SE6 KILL + lượt chạy
def _t_kill_run(h: Harness, tmp: Path) -> None:
    from uac_autopilot import executor as EX
    with F.fake_root(tmp / "se6") as fr:
        e = Env(fr)
        kill = T.KillState(active=True, scope=CODE, reason="DUNG thử")
        al = EX.kill_struct_alert(e.eff, _tree(s_new="ENABLED"), kill)
        h.check("SE6 KILL mà còn camp máy tạo ENABLED → P1 liệt kê camp + ngày nền tảng tự dừng",
                al is not None and al["p"] == "P1" and NEW in al["text"] and "06/12/2026" in al["text"],
                str(al))
        h.check("SE6 không KILL → không cảnh báo", EX.kill_struct_alert(e.eff, _tree(s_new="ENABLED"),
                                                                        T.KillState()) is None)
        al = EX.kill_struct_alert(e.eff, None, kill)
        h.check("SE6 KILL + không đọc được cây live → vẫn P1 (trạng thái '?')",
                al is not None and "trạng thái ?" in al["text"], str(al))
        try:
            from uac_autopilot import run as RN
        except Exception as exc:  # noqa: BLE001 — run.py không nạp được (vd file phụ thuộc hỏng) = trượt rõ lý do
            h.check("SE6 run.py nạp được", False, f"{type(exc).__name__}: {exc}")
            return
        notes: list[str] = []
        eff = RN.effective_control_for(e.ctl, e.state, notes)
        h.check("SE6 run.effective_control_for: đăng ký camp máy tạo, giữ control.sha",
                NEW in eff.campaigns and eff.sha == e.ctl.sha)
        h.check("SE6 lượt chạy kéo cây live mỗi ngày (preset ad_groups + ad_group_ad_media, cấp tài khoản)",
                {"ad_groups", "ad_group_ad_media"} <= {p for p, _d, _x in RN.PULL_PRESETS}
                and {"ad_groups", "ad_group_ad_media"} <= set(RN.ACCOUNT_LEVEL_PRESETS))
        sess = SimpleNamespace(kill=kill, control=eff, alerts=[], notes=[])
        RN._kill_struct_alert(sess, _tree(s_new="ENABLED"))
        RN._kill_struct_alert(sess, _tree(s_new="ENABLED"))
        h.check("SE6 run: P1 KILL_MACHINE_ENTITIES mỗi lượt, không lặp trong một lượt",
                [x.get("code") for x in sess.alerts] == ["KILL_MACHINE_ENTITIES"], str(sess.alerts))
        # nodelete F3(a): camp máy tạo ENABLED mà ô của nó bị gỡ khỏi control → control hiệu lực bỏ → P1 mỗi lượt
        # (không chỉ ghi chú) + có trong danh sách KILL
        orphan_st = _state((_rec(), 3.0), (_rec(campaign_id="70012", cell="M9|android|install", ad_group_ids=["7112"],
                                                ad_ids=["9312"], action_id="GA-ZZ-20261101-03"), 3.0))
        eff_o = RN.effective_control_for(e.ctl, orphan_st, [])
        tr_o = _tree(s_new="ENABLED")
        tr_o.campaigns["70012"] = _camp("70012", status="ENABLED", budget=300.0, registered=True,
                                        name="[AP] M9_ZZ_AND_x_ap1a2b3c4d")
        orph = RN.orphan_machine_entities(eff_o, orphan_st, tr_o)
        h.check("SE6 nodelete F3a: camp máy tạo có ô không còn trong control → thực thể mồ côi",
                "70012" not in eff_o.campaigns and [x["id"] for x in orph] == ["70012"], str(orph))
        sess_o = SimpleNamespace(kill=T.KillState(), control=eff_o, ledger=orphan_st, alerts=[], notes=[])
        RN._kill_struct_alert(sess_o, tr_o)
        h.check("SE6 nodelete F3a: không KILL → P1 STRUCT_UNMANAGED_ENABLED nêu camp 70012",
                [(x.get("p"), x.get("code")) for x in sess_o.alerts] == [("P1", "STRUCT_UNMANAGED_ENABLED")]
                and "70012" in sess_o.alerts[0]["text"], str(sess_o.alerts))
        sess_k = SimpleNamespace(kill=kill, control=eff_o, ledger=orphan_st, alerts=[], notes=[])
        RN._kill_struct_alert(sess_k, tr_o)
        h.check("SE6 nodelete F3a: đang KILL → P1 KILL_MACHINE_ENTITIES liệt kê cả camp mồ côi 70012",
                [x.get("code") for x in sess_k.alerts] == ["KILL_MACHINE_ENTITIES"]
                and "70012" in sess_k.alerts[0]["text"] and NEW in sess_k.alerts[0]["text"], str(sess_k.alerts))
        sess_n = SimpleNamespace(kill=T.KillState(), control=eff_o, ledger=orphan_st, alerts=[], notes=[])
        tr_o.campaigns["70012"] = _camp("70012", status="PAUSED", registered=True)
        RN._kill_struct_alert(sess_n, tr_o)
        h.check("SE6 nodelete F3a: camp mồ côi đã PAUSED → không cảnh báo", sess_n.alerts == [], str(sess_n.alerts))
        # nodelete F3 (vòng chốt): đọc lỗi — không có cây / cây không thấy camp mồ côi → VẪN liệt kê (trạng thái '?'),
        # cả khi không KILL (P1 STRUCT_UNMANAGED_ENABLED) lẫn khi KILL (KILL_MACHINE_ENTITIES, lời nói rõ gỡ dừng vô ích)
        for lbl, trx in (("không có cây", None), ("cây thiếu camp 70012", _tree(s_new="ENABLED"))):
            orph_x = RN.orphan_machine_entities(eff_o, orphan_st, trx)
            h.check(f"SE6 nodelete F3: {lbl} → camp mồ côi 70012 vẫn liệt kê, trạng thái '?'",
                    [(x["id"], x["status"]) for x in orph_x] == [("70012", "?")], str(orph_x))
            for klbl, kst, code in (("không KILL", T.KillState(), "STRUCT_UNMANAGED_ENABLED"),
                                    ("KILL", kill, "KILL_MACHINE_ENTITIES")):
                sx = SimpleNamespace(kill=kst, control=eff_o, ledger=orphan_st, alerts=[], notes=[])
                RN._kill_struct_alert(sx, trx)
                h.check(f"SE6 nodelete F3: {lbl} + {klbl} → P1 {code} nêu đúng camp mồ côi 70012",
                        [(x.get("p"), x.get("code")) for x in sx.alerts] == [("P1", code)]
                        and "70012" in sx.alerts[0]["text"]
                        and "70012" in [str(e.get("id")) for e in sx.alerts[0].get("entities") or []],
                        str(sx.alerts))
                if code == "KILL_MACHINE_ENTITIES":
                    h.check(f"SE6 nodelete F3: {lbl} + KILL → lời cảnh báo nói thực thể mồ côi chỉ tắt bằng tay",
                            "gỡ dừng không giúp gì" in sx.alerts[0]["text"], sx.alerts[0]["text"])
        plan = T.PlanResult(proposals=[prop(R.R4_SCALE_BUDGET, FL.DAILY_BUDGET, 1500.0, 1650.0)], manual=[],
                            envelope=[]) if _has_planresult_defaults() else None
        if plan is not None:
            c1, c2 = create_prop(), create_prop(kc=KC2)
            merged = RN._merge_proposals(plan, [], [c1, c2, c1])
            h.check("SE6 run._merge_proposals: hai lệnh tạo khác ý định cùng camp đều giữ, bản trùng bỏ",
                    sum(1 for p in merged if p.field is FL.AD_GROUP_CREATE) == 2, str(len(merged)))
        ab = F.struct_created_record  # noqa: F841 — tiện đọc
        k_line = {"event": "KILL", "actor": "human:ZzLead1",
                  "approval": {"verb": "DUNG_HOAN", "by": "ZzLead1", "header_sha256": "h", "message_id_sha256": "m"},
                  "detail": {"scope": CODE, "stop_rollback": True}}
        sess2 = SimpleNamespace(ledger=e.state, run=SimpleNamespace(now=NOW), alerts=[])
        try:
            out, aborts = RN._stop_all_tests(sess2, k_line)
            okay = isinstance(out, list) and isinstance(aborts, list) and all(
                (x.get("detail") or {}).get("stop_all") and x.get("event") == "PROPOSED" and not x.get("action_id")
                for x in out)
        except Exception as exc:  # noqa: BLE001
            okay, out = False, exc
        h.check("SE6 DUNG HOAN: lệnh dừng test (testing_uac.stop_all) thành dòng hoàn qua thư (không mã, cờ stop_all)",
                okay, str(out))
    _t_run_analyze(h, tmp / "analyze")


def _t_run_analyze(h: Harness, tmp: Path) -> None:
    """Lượt phân tích thật (run.analyze trên dữ liệu giả 30 ngày): control hiệu lực một lần mỗi lượt, camp
    `unmanaged_assign` cộng tải đúng ô, camp `ignore` bỏ qua — ô cùng nền tảng không mất quyền tăng."""
    from uac_autopilot import ledger as L
    from uac_autopilot import run as RN
    now = datetime(F.FAKE_AS_OF.year, F.FAKE_AS_OF.month, F.FAKE_AS_OF.day, 10, 0, tzinfo=TZ)

    def one(sub: str, mutate: Callable[[dict], None], specs: Optional[list] = None) -> tuple[Any, Any]:
        with F.fake_root(tmp / sub) as fr:
            F.make_scenario(fr, as_of=F.FAKE_AS_OF, days=30, with_ga4=False, human_edit=False, specs=specs)
            raw = _raw("SHADOW")
            mutate(raw)
            fr.write_control(raw)
            fr.write_core(F.sample_product_core_v2())
            L.append(CODE, {"event": "STRUCT_CREATED", "campaign_id": NEW, "actor": "system", "detail": _rec()},
                     key=F.FAKE_SECRET_KEYS["ledger"], now=now)
            sess = RN.open_session(CODE, slot=T.RunSlot.MAIN, now=now, is_runner=True, host="FAKE-RUNNER",
                                   user="uacrunner", worktree=(True, "ab" * 20), bot_identities=[F.FAKE_BOT])
            return sess, RN.analyze(sess)

    def _assign(raw: dict) -> None:
        raw["ignore"] = []
        raw["unmanaged_assign"] = {"509": CELL}

    def _ignore(raw: dict) -> None:
        raw["ignore"] = ["509"]
        raw["unmanaged_assign"] = {}

    def _none(raw: dict) -> None:
        raw["ignore"] = []
        raw["unmanaged_assign"] = {}

    s1, a1 = one("assign", _assign)
    h.check("SE6 lượt chạy: control hiệu lực đăng ký camp máy tạo một lần đầu lượt, control.sha không đổi",
            NEW in s1.control.campaigns and s1.control_file is not None and NEW not in s1.control_file.campaigns
            and s1.control.sha == s1.control_file.sha, str(sorted(s1.control.campaigns)))
    load_assign = a1.cells.get(CELL).unmanaged_load if a1.cells.get(CELL) else None
    h.check("SE6 unmanaged_assign: camp người quản cộng tải đúng ô khai, không 'chưa gán ô'",
            "509" not in a1.unassigned and load_assign is not None and load_assign > 0
            and not a1.cells[CELL].unassigned_unmanaged, f"{a1.unassigned} {load_assign}")
    ended = [dataclasses.replace(sp, status="PAUSED") if sp.campaign_id == "509" else sp
             for sp in F.default_campaign_specs()]
    s2, a2 = one("ignore", _ignore, specs=ended)
    load_ignore = a2.cells.get(CELL).unmanaged_load if a2.cells.get(CELL) else None
    h.check("SE6 ignore: camp đã dừng (không chi 7 ngày) bị bỏ qua hẳn (không tải, không 'chưa gán ô') — ô không mất "
            "quyền tăng",
            "509" not in a2.unassigned and load_ignore is not None and load_ignore < (load_assign or 0)
            and not a2.cells[CELL].unassigned_unmanaged, f"{a2.unassigned} {load_ignore}")
    s2b, a2b = one("ignore_spending", _ignore)
    h.check("SE6 structure R7: camp `ignore` CHI LẠI → không bỏ im: coi như chưa gán ô (G15 chỉ cho giảm) + mục thiếu số",
            "509" in a2b.unassigned and "509" in (a2b.cells[CELL].unassigned_unmanaged or [])
            and any(g.get("field") == "camp `ignore` chi lại" and "509" in g.get("why", "") for g in s2b.data_gaps),
            f"{a2b.unassigned} {s2b.data_gaps}")
    s3, a3 = one("none", _none)
    h.check("SE6 đối chứng: không khai → camp người quản chưa gán ô (hai ô cùng nền tảng)", "509" in a3.unassigned,
            str(a3.unassigned))


def _has_planresult_defaults() -> bool:
    try:
        T.PlanResult(proposals=[], manual=[], envelope=[])
        return True
    except TypeError:
        return False


# ============================================================================ chạy
def run(tmp: Path) -> T.SelftestResult:
    h = Harness("struct_exec")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with F.no_network():
        for name, fn in (("classify", _t_classify), ("registered", _t_registered), ("g28", _t_g28),
                         ("executor", _t_executor), ("reconcile", _t_reconcile), ("kill_run", _t_kill_run)):
            h.guarded(f"khối {name}", lambda fn=fn, name=name: fn(h, tmp / name))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    r = run(Path(tempfile.mkdtemp(prefix="uac_struct_exec_")))
    for f in r.failures:
        print("  ✗", f)
    print(f"struct_exec {r.passed}/{r.total}")
    sys.exit(0 if r.passed == r.total else 1)
