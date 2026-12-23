"""Selftest nhóm `contract` — kiểu dùng chung (types.py) + đồ giả (fakes.py). Chủ: kiến trúc P0b.

Chạy riêng (offline, < 5 giây):
    python scripts/uac_autopilot/_selftests/selftest_contract.py
"""
from __future__ import annotations

import io
import json
import socket
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import fakes as F  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402


def _types(h: Harness) -> None:
    h.check("mode_min lấy chế độ thấp nhất", T.mode_min("AUTO", T.Mode.SHADOW, "APPROVE") is T.Mode.SHADOW)
    h.check("mode_min rỗng = OFF", T.mode_min() is T.Mode.OFF)
    h.check("direction tăng ngân sách = UP", T.direction_of("daily_budget", 100, 120) is T.Direction.UP)
    h.check("direction tắt camp = DOWN", T.direction_of("status", "ENABLED", "PAUSED") is T.Direction.DOWN)
    h.check("step_pct", T.step_pct("target_cpa", 10, 9.5) == -5.0)
    h.check("chuyển PENDING_VETO→APPROVED hợp lệ", T.can_transition("PENDING_VETO", "APPROVED"))
    h.check("chuyển SHADOW_ONLY→INTENT bị cấm", not T.can_transition("SHADOW_ONLY", "INTENT"))
    h.check("chuyển PROPOSED→INTENT bị cấm", not T.can_transition("PROPOSED", "INTENT"))
    h.check("mọi trạng thái cuối không đi tiếp", all(not T.ALLOWED_TRANSITIONS[s] for s in T.TERMINAL_STATES))
    h.check("tier T3 duyệt thay T1", T.tier_at_least("T3", "T1") and not T.tier_at_least("T1", "T2"))
    h.check("max_class FORBIDDEN thắng", T.max_class("AUTO", "T2", "FORBIDDEN") is T.ActionClass.FORBIDDEN)
    h.check("canonical_json ổn định", T.canonical_json({"b": 1, "a": [T.Mode.AUTO]}) == '{"a":["AUTO"],"b":1}')
    h.check("action id khớp writer", bool(T.ACTION_ID_RE.match("GA-ZZ-20261106-01")))
    p = T.Proposal(product="ZZ", customer_id=F.FAKE_ACCOUNT, campaign_id="501", app_id=F.FAKE_APP, cell=F.CELL_M1,
                   rule_id=T.RuleId.R6_PRESSURE, field=T.Field.TARGET_CPA, before=9.5, after=9.03, step_pct=-4.95,
                   direction=T.Direction.DOWN, currency=F.FAKE_CURRENCY, evidence={"cpi7": 9.1},
                   expectation=T.Expectation("CPI7", 8.6, 9.0, ["2026-11-13"], "2026-11-20"),
                   rollback_condition=T.RollbackCondition("ε > 3,5", [{"kind": "eps_gt", "value": 3.5}]),
                   review_date="2026-11-20", diag_codes=[T.DiagCode.D02])
    a = T.Action(action_id="GA-ZZ-20261106-01", proposal=p,
                 classification=T.Classification(T.ActionClass.AUTO), state=T.ActionState.PENDING_VETO,
                 run_id="ZZ-20261106T030000-MAIN", created_at="2026-11-06T03:00:00+00:00",
                 guards=[T.GuardResult(T.GuardId.G19, T.GuardOutcome.DEFER, "ngoài khung giờ")])
    back = T.action_from_dict(json.loads(T.canonical_json(a)))
    h.check("Action đi-về JSON giữ enum", back.state is T.ActionState.PENDING_VETO
            and back.proposal.rule_id is T.RuleId.R6_PRESSURE and back.guards[0].outcome is T.GuardOutcome.DEFER
            and back.proposal.diag_codes == [T.DiagCode.D02])
    h.check("Action đi-về JSON giữ nguyên nội dung", T.canonical_json(back) == T.canonical_json(a))


def _types_v3(h: Harness) -> None:
    """SPEC v3 §A.5.3-a (U2): đòn / luật / sự kiện mới + hợp đồng sổ lệnh cấu trúc (I5)."""
    from autopilot_core import structops as S
    from autopilot_core import testing as TS
    fv = {f.value for f in T.Field}
    h.check("v3: Field có 5 đòn cấu trúc", {"campaign_clone", "ad_group_create", "ad_group_status", "ad_status",
                                           "end_date"} <= fv)
    h.check("v3: đòn cấu trúc KHÔNG vào DEFAULT_LEVERS (opt-in như text_assets)",
            T.DEFAULT_LEVERS == ("daily_budget", "target_cpa", "status") and not T.STRUCT_FIELDS & {
                T.Field(x) for x in T.DEFAULT_LEVERS})
    h.check("v3: control khai tay không được bật end_date", "end_date" not in T.DECLARABLE_STRUCT_LEVERS)
    new_rules = {"STRUCT_THEMATIC_CAMP", "STRUCT_KEY_CONTENT", "STRUCT_ENABLE", "STRUCT_PAUSE_LOSER",
                 "STRUCT_DISAPPROVED_PAUSE", "STRUCT_OVERLAP_PAUSE", "T_OPEN", "T_BRAKE", "T_EXTEND", "T_MERGE",
                 "T_CLOSE", "R4_SCALE_PROPOSE", "R4_BUDGET_DOWN"}
    h.check("v3: RuleId mới đủ 13", new_rules <= {r.value for r in T.RuleId})
    h.check("v3: STRUCT_RULES = 6 STRUCT_* + 5 T_*", len(T.STRUCT_RULES) == 11
            and {r.value for r in T.STRUCT_RULES} == new_rules - {"R4_SCALE_PROPOSE", "R4_BUDGET_DOWN"})
    h.check("v3: R5B_VOLUME_BUDGET giữ enum (đọc sổ cũ)", T.RuleId("R5B_VOLUME_BUDGET") is T.RuleId.R5B_VOLUME_BUDGET)
    h.check("v3: LedgerEvent STRUCT_CREATED + 8 TEST_*",
            {"STRUCT_CREATED", "TEST_REQUEST", "TEST_PLAN", "TEST_CONFIRM", "TEST_OPEN", "TEST_CHECK", "TEST_RESULT",
             "TEST_CLOSE", "TEST_ABORT"} <= {e.value for e in T.LedgerEvent}
            and {e.value for e in T.TEST_EVENTS} == set(TS.RECORDS))
    h.check("v3: ApprovalVerb.TEST, không cần mã, tier tối thiểu T1",
            T.ApprovalVerb("TEST") is T.ApprovalVerb.TEST and T.VERB_NEEDS_TOKEN[T.ApprovalVerb.TEST] is False
            and T.VERB_MIN_TIER[T.ApprovalVerb.TEST] is T.ActionClass.T1)
    h.check("v3: TEST_SEQ_MIN = lõi testing (9000)", T.TEST_SEQ_MIN == TS.TEST_SEQ_MIN == 9000
            and T.TEST_SEQ_MAX == TS.TEST_SEQ_MAX)
    h.check("v3: mã test khớp ACTION_ID_RE và nhận ra được",
            bool(T.ACTION_ID_RE.match("GA-ZZ-20261111-9001")) and T.is_test_action_id("GA-ZZ-20261111-9001")
            and not T.is_test_action_id("GA-ZZ-20261111-01") and not T.is_test_action_id("GA-ZZ-20261111-8999"))
    h.check("v3: purpose khớp lõi", T.STRUCT_PURPOSES == S.PURPOSES)
    agd = lambda s: {"ad_group_id": "7011", "status": s}  # noqa: E731
    h.check("v3: bật ad group = UP, dừng ad = DOWN", T.direction_of("ad_group_status", agd("PAUSED"), agd("ENABLED"))
            is T.Direction.UP and T.direction_of("ad_status", {"ad_group_id": "1", "ad_id": "2", "status": "ENABLED"},
                                                 {"ad_group_id": "1", "ad_id": "2", "status": "PAUSED"})
            is T.Direction.DOWN)
    h.check("v3: lệnh tạo không đổi chi (tạo PAUSED, I3)", T.direction_of("campaign_clone", None, {"spec": {}})
            is T.Direction.NONE and T.direction_of("ad_group_create", None, {}) is T.Direction.NONE)
    h.check("v3: gia hạn = UP, rút ngắn = DOWN, đặt hạn mới = DOWN",
            T.direction_of("end_date", "2026-12-01", "2026-12-08") is T.Direction.UP
            and T.direction_of("end_date", "2026-12-08", "2026-12-01") is T.Direction.DOWN
            and T.direction_of("end_date", None, "2026-12-01") is T.Direction.DOWN)
    h.check("v3: step_pct đòn cấu trúc = None", T.step_pct("ad_group_status", agd("A"), agd("B")) is None
            and T.step_pct("end_date", "2026-12-01", "2026-12-08") is None)
    h.check("v3: money_or_status chuẩn hoá", T.money_or_status("ad_group_status", agd("paused"))["status"] == "PAUSED"
            and T.money_or_status("end_date", "2026-12-01T00:00:00") == "2026-12-01"
            and T.money_or_status("campaign_clone", {"spec": {"a": 1}}) == {"spec": {"a": 1}})
    ik = "1a2b3c4d5e"
    spec = {"kind": "campaign_clone", "product": "ZZ", "source_campaign_id": "501", "intent_key": ik,
            "name": f"[AP] M1_ZZ_AND_quiz_ap{ik[:8]}", "cell": "M1|android|install"}
    b, a = T.struct_create_values("campaign_clone", spec=spec, intent_key=ik, parent_campaign_id="501")
    h.check("I5: before/after lệnh nhân bản đúng khuôn, biết từ lúc lập kế hoạch",
            b == {"source_campaign_id": "501", "absent": spec["name"]} and a["spec_sha256"] == S.spec_sha256(spec)
            and a["intent_key"] == ik and T.validate_struct_values("campaign_clone", b, a, campaign_id="501") == [])
    h.check("I5: spec_sha256 của types = lõi structops", T.spec_sha256(spec) == S.spec_sha256(spec))
    h.check("I5: spec_sha256 lệch → lỗi", bool(T.validate_struct_values("campaign_clone", b,
                                                                         dict(a, spec_sha256="0" * 64))))
    h.check("I5: before trỏ camp khác dòng sổ → lỗi", bool(T.validate_struct_values("campaign_clone", b, a,
                                                                                      campaign_id="502")))
    h.check("I5: khoá lạ trong after → lỗi", bool(T.validate_struct_values("campaign_clone", b, {**a, "x": 1})))
    spec2 = dict(spec, name="[AP] M1_ZZ_AND_quiz_noap")
    b2, a2 = T.struct_create_values("campaign_clone", spec=spec2, intent_key=ik, parent_campaign_id="501")
    h.check("I5: tên đích thiếu _ap<intent8> → lỗi", bool(T.validate_struct_values("campaign_clone", b2, a2)))
    aspec = {"kind": "ad_group_create", "campaign_id": "501", "intent_key": ik,
             "ad_groups": [{"name": f"quiz_en_ap{ik[:8]}", "key_content": ["quiz"], "language": "en"}]}
    b3, a3 = T.struct_create_values("ad_group_create", spec=aspec, intent_key=ik, parent_campaign_id="501")
    h.check("I5: lệnh tạo ad group dùng container_campaign_id", set(b3) == {"container_campaign_id", "absent"}
            and T.validate_struct_values("ad_group_create", b3, a3, campaign_id="501") == [])
    h.check("I5: trạng thái ad group đúng khuôn", T.validate_struct_values(
        "ad_group_status", T.entity_status_value("ad_group_status", ad_group_id="7011", status="enabled"),
        T.entity_status_value("ad_group_status", ad_group_id="7011", status="PAUSED")) == [])
    h.check("I5: trạng thái xoá bị từ chối (không bao giờ xoá)", bool(T.validate_struct_values(
        "ad_group_status", agd("ENABLED"), agd("RE" + "MOVED"))))
    h.check("I5: before / after trỏ hai ad khác nhau → lỗi", bool(T.validate_struct_values(
        "ad_status", {"ad_group_id": "1", "ad_id": "2", "status": "ENABLED"},
        {"ad_group_id": "1", "ad_id": "3", "status": "PAUSED"})))
    h.check("I5: end_date dạng ngày", T.validate_struct_values("end_date", None, "2026-12-03") == []
            and bool(T.validate_struct_values("end_date", "x", "2026-13-03")))
    line = {"product": "ZZ", "customer_id": F.FAKE_ACCOUNT, "campaign_id": "501", "field": "campaign_clone",
            "after": a, "action_id": "GA-ZZ-20261111-01"}
    msg = S.struct_permit_message(**T.struct_permit_fields(line))
    h.check("I5: giấy phép cấu trúc = structops.struct_permit_message trên trường của dòng sổ",
            isinstance(msg, bytes) and set(T.STRUCT_PERMIT_KEYS) == set(T.struct_permit_fields(line)))
    h.raises("I5: dòng không phải lệnh tạo → ValueError", ValueError, T.struct_permit_fields,
             {**line, "field": "status"})
    c = T.Cell(cell="M1|android|install", market="M1", platform=T.Platform.ANDROID)
    m = T.ManagedCampaign(campaign_id="1", customer_id="1", app_id="a", cell="x")
    h.check("v3: Cell / ManagedCampaign mặc định = v1 (core, không khung, không đăng ký)",
            c.role == "core" and not c.structure.allow_create and not c.structure.allow_test and c.on_end == "pause"
            and m.ad_groups == () and not m.registered and m.purpose is None and m.unlisted_ad_groups == "report_only")
    h.check("v3: ChangeEventRow có resource_name", T.ChangeEventRow(
        ts=datetime(2026, 11, 6, tzinfo=timezone.utc), customer_id="1", campaign_id="1", resource_type="AD_GROUP",
        operation="CREATE", client_type="GOOGLE_ADS_API", user_hash="", is_bot=True, changed_fields="",
        resource_name="customers/1/adGroups/2").resource_name.endswith("/2"))
    p = T.Proposal(product="ZZ", customer_id=F.FAKE_ACCOUNT, campaign_id="501", app_id=F.FAKE_APP, cell=F.CELL_M1,
                   rule_id=T.RuleId.STRUCT_PAUSE_LOSER, field=T.Field.AD_GROUP_STATUS, before=agd("ENABLED"),
                   after=agd("PAUSED"), step_pct=None, direction=T.Direction.DOWN, currency=F.FAKE_CURRENCY,
                   evidence={}, expectation=None, rollback_condition=None, review_date=None)
    back = T.proposal_from_dict(json.loads(T.canonical_json(p)))
    h.check("v3: Proposal đòn cấu trúc đi-về JSON giữ enum + giá trị dict", back.field is T.Field.AD_GROUP_STATUS
            and back.rule_id is T.RuleId.STRUCT_PAUSE_LOSER and back.after == agd("PAUSED"))


def _skeletons(h: Harness) -> None:
    """Giao diện cố định giữa các gói (§H): structure / testing_uac có đủ hàm, khung trả rỗng để U3 / U4 chạy được."""
    import inspect
    from uac_autopilot import structure as ST
    from uac_autopilot import testing_uac as TU
    want = {ST: {"plan": ["ctx"], "watch": ["ctx"], "rollback_for": ["action", "ledger"]},
            TU: {"plan": ["ctx"], "watch": ["ctx"], "handle_command": ["cmd", "sender", "product", "ledger", "now"],
                 "frozen_entities": ["state"], "reserved_daily": ["cell_id", "state", "as_of"],
                 "stop_all": ["state", "now"]}}
    for mod, fns in want.items():
        for fn, params in fns.items():
            got = list(inspect.signature(getattr(mod, fn)).parameters) if hasattr(mod, fn) else None
            h.check(f"giao diện {mod.__name__.rsplit('.', 1)[-1]}.{fn}{tuple(params)}", got == params, str(got))
    st = T.LedgerState(product="ZZ")
    now = datetime(2026, 11, 6, 3, 0, tzinfo=timezone.utc)
    if ST.SKELETON:
        h.check("khung structure: không đề xuất gì", ST.plan(None) == [] and ST.watch(None) == []
                and ST.rollback_for(None, st) is None)
    if TU.SKELETON:
        h.check("khung testing_uac: rỗng / 0", TU.plan(None) == [] and TU.watch(None) == []
                and TU.frozen_entities(st) == set() and TU.reserved_daily("M1|android|install", st, now.date()) == 0.0
                and TU.stop_all(st, now) == [] and TU.handle_command(None, None, product="ZZ", ledger=st, now=now) is None)


def _clone_ops(acct: str, name: str, ag_name: str) -> list[dict]:
    """Lệnh nhân bản mẫu (cha trước con, id tạm âm): ngân sách → camp → 2 criterion → ad group → ad."""
    def r(kind: str, n: int) -> str:
        return f"customers/{acct}/{kind}/-{n}"
    return [
        {"campaignBudgetOperation": {"create": {"resourceName": r("campaignBudgets", 1), "amountMicros": "500000000",
                                                "explicitlyShared": False}}},
        {"campaignOperation": {"create": {
            "resourceName": r("campaigns", 2), "name": name, "status": "PAUSED", "campaignBudget": r("campaignBudgets", 1),
            "advertisingChannelType": "MULTI_CHANNEL", "advertisingChannelSubType": "APP_CAMPAIGN",
            "targetCpa": {"targetCpaMicros": "9000000"}, "endDateTime": "2026-12-03 23:59:59",
            "appCampaignSetting": {"appId": F.FAKE_APP, "appStore": "GOOGLE_APP_STORE",
                                   "biddingStrategyGoalType": F.INSTALL_GOAL},
            "selectiveOptimization": {"conversionActions": [F.INSTALL_ACTION]}}}},
        {"campaignCriterionOperation": {"create": {"campaign": r("campaigns", 2), "negative": False,
                                                   "location": {"geoTargetConstant": "geoTargetConstants/9000001"}}}},
        {"campaignCriterionOperation": {"create": {"campaign": r("campaigns", 2),
                                                   "language": {"languageConstant": "languageConstants/1000"}}}},
        {"adGroupOperation": {"create": {"resourceName": r("adGroups", 3), "name": ag_name,
                                         "campaign": r("campaigns", 2), "status": "ENABLED"}}},
        {"adGroupAdOperation": {"create": {"adGroup": r("adGroups", 3), "status": "ENABLED", "ad": {"appAd": {
            "headlines": [{"text": "h1"}, {"text": "h2"}], "descriptions": [{"text": "d1"}],
            "images": [{"asset": f"customers/{acct}/assets/5001"}],
            "youtubeVideos": [{"asset": f"customers/{acct}/assets/5002"}]}}}}},
    ]


def _fake_struct(h: Harness) -> None:
    """Client giả hiểu GoogleAdsService.Mutate nhiều operation (id tạm), AdGroupService / AdGroupAdService đổi status,
    truy vấn đọc cây; kịch bản trùng tên / quá giờ sau khi Google đã tạo / RESOURCE_LIMIT / 6 change_event / ad
    DISAPPROVED / người tạm dừng ad group; operation xoá → RemoveReachedClient (§A.5.3-k)."""
    acct = F.FAKE_ACCOUNT
    base = f"https://fake.invalid/v24/customers/{acct}/"
    url_batch, url_ag, url_ad = base + "googleAds:mutate", base + "adGroups:mutate", base + "adGroupAds:mutate"
    url_search = base + "googleAds:searchStream"
    t0 = datetime(2026, 11, 6, 3, 0, tzinfo=timezone.utc)
    fc = F.FakeGoogleAdsClient.from_specs(F.default_campaign_specs(), clock=lambda: t0)
    fc.add_ad_group("7011", "501", name="EN quiz")
    fc.add_media_ad("9101", "501", "7011", images=[f"customers/{acct}/assets/5001"],
                    videos=[f"customers/{acct}/assets/5002"])
    name, ag = "[AP] M1_ZZ_AND_quiz_ap1a2b3c4d", "quiz_en_ap1a2b3c4d"
    n_camps = len(fc.camps)
    st, _txt, _ = fc.transport(url_batch, json_body={"mutateOperations": _clone_ops(acct, name, ag),
                                                     "validateOnly": True, "partialFailure": False})
    h.check("client giả: validate_only lệnh nhân bản → 200, không đổi trạng thái",
            st == 200 and len(fc.camps) == n_camps and not fc.create_events() and fc.validations())
    st, txt, _ = fc.transport(url_batch, json_body={"mutateOperations": _clone_ops(acct, name, ag),
                                                    "partialFailure": False})
    res = json.loads(txt).get("mutateOperationResponses") or []
    cid = fc.find_campaign(name)
    h.check("client giả: lệnh nhân bản nguyên tử → camp PAUSED + ngân sách riêng + hạn + 2 criterion + ad group + ad",
            st == 200 and cid and fc.camps[cid]["status"] == "PAUSED" and fc.camps[cid]["budget"] == 500 * F.MICROS
            and fc.value(cid, "end_date") == "2026-12-03" and len(fc.criteria[cid]) == 2
            and fc.find_ad_group(cid, ag) and len(res) == 6, f"{st} {txt[:300]}")
    ce = fc.create_events()
    h.check("client giả: 6 change_event CREATE cho MỘT lệnh, mỗi cái mang resource name trả về (đối soát nhiều-một)",
            len(ce) == 6 and {e["change_resource_name"] for e in ce} == {next(iter(r.values()))["resourceName"]
                                                                          for r in res}
            and all(e["user_email"] == F.FAKE_BOT and e["client_type"] == "GOOGLE_ADS_API" for e in ce),
            str([e["change_resource_type"] for e in ce]))
    st, txt, _ = fc.transport(url_batch, json_body={"mutateOperations": _clone_ops(acct, name, ag)})
    h.check("client giả: trùng tên camp → 400 DUPLICATE_CAMPAIGN_NAME, không tạo thêm",
            st == 400 and "DUPLICATE_CAMPAIGN_NAME" in txt and len(fc.create_events()) == 6)
    rm = "re" + "move"
    try:
        fc.transport(url_batch, json_body={"mutateOperations": [
            {"adGroupOperation": {rm: f"customers/{acct}/adGroups/7011"}}]})
        h.check("client giả: operation xoá → RemoveReachedClient", False, "không ném")
    except F.RemoveReachedClient:
        h.check("client giả: operation xoá → RemoveReachedClient", fc.ad_group_status("7011") == "ENABLED")
    try:
        fc.transport(url_ag, json_body={"operations": [{"update": {"resourceName": f"customers/{acct}/adGroups/7011",
                                                                   "status": rm.upper() + "D"}}]})
        h.check("client giả: trạng thái xoá → RemoveReachedClient", False, "không ném")
    except F.RemoveReachedClient:
        h.check("client giả: trạng thái xoá → RemoveReachedClient", fc.ad_group_status("7011") == "ENABLED")
    fc.script["real"].append("resource_limit")
    st, txt, _ = fc.transport(url_batch, json_body={"mutateOperations": _clone_ops(acct, "[AP] x_ap0f0f0f0f", ag)})
    h.check("client giả: kịch bản RESOURCE_LIMIT → 400, không tạo", st == 400 and "RESOURCE_LIMIT" in txt
            and fc.find_campaign("[AP] x_ap0f0f0f0f") is None)
    fc.script["real"].append("timeout_after_commit")
    try:
        fc.transport(url_batch, json_body={"mutateOperations": _clone_ops(acct, "[AP] late_ap0e0e0e0e",
                                                                          "late_en_ap0e0e0e0e")})
        h.check("client giả: quá giờ sau khi Google đã tạo", False, "không ném")
    except Exception as e:  # noqa: BLE001
        h.check("client giả: quá giờ sau khi Google đã tạo → ném quá giờ NHƯNG camp đã có (tìm theo tên thấy)",
                "quá giờ" in str(e) and fc.find_campaign("[AP] late_ap0e0e0e0e") is not None, str(e))
    st, _, _ = fc.transport(url_ag, json_body={"operations": [{"update": {
        "resourceName": f"customers/{acct}/adGroups/7011", "status": "PAUSED"}, "updateMask": "status"}]})
    h.check("client giả: AdGroupService đổi status ad group + change_event AD_GROUP UPDATE",
            st == 200 and fc.ad_group_status("7011") == "PAUSED" and fc.events[-1]["change_resource_type"] == "AD_GROUP")
    st, _, _ = fc.transport(url_ad, json_body={"operations": [{"update": {
        "resourceName": f"customers/{acct}/adGroupAds/7011~9101", "status": "PAUSED"}, "updateMask": "status"}]})
    h.check("client giả: AdGroupAdService đổi status ad", st == 200 and fc.ad_status("9101") == "PAUSED")
    st, txt, _ = fc.transport(url_ag, json_body={"operations": [{"update": {
        "resourceName": f"customers/{acct}/adGroups/999999", "status": "PAUSED"}}]})
    h.check("client giả: ad group không tồn tại → 400", st == 400 and "AD_GROUP_NOT_FOUND" in txt)

    def q(query: str) -> list[dict]:
        _s, t, _h = fc.transport(url_search, json_body={"query": query})
        return [x for ch in json.loads(t) for x in ch.get("results", [])]
    rows = q(f"SELECT campaign.id, campaign.name FROM campaign WHERE campaign.name = '{name}'")
    h.check("đọc cây: camp theo tên (+ sub type, conversion action, hạn)",
            len(rows) == 1 and rows[0]["campaign"]["id"] == cid
            and rows[0]["campaign"]["advertisingChannelSubType"] == "APP_CAMPAIGN"
            and rows[0]["campaign"]["selectiveOptimization"]["conversionActions"] == [F.INSTALL_ACTION]
            and rows[0]["campaign"]["endDateTime"].startswith("2026-12-03"))
    rows = q(f"SELECT ad_group.id, ad_group.name, ad_group.status FROM ad_group WHERE campaign.id = {cid}")
    h.check("đọc cây: ad group theo camp", [r["adGroup"]["name"] for r in rows] == [ag])
    rows = q("SELECT ad_group_ad.ad.id, ad_group_ad.ad.app_ad.images FROM ad_group_ad WHERE campaign.id = 501")
    h.check("đọc cây: ad + ảnh / video của camp", len(rows) == 1 and rows[0]["adGroupAd"]["ad"]["appAd"]["images"]
            == [{"asset": f"customers/{acct}/assets/5001"}])
    rows = q(f"SELECT campaign_criterion.type FROM campaign_criterion WHERE campaign.id = {cid}")
    h.check("đọc cây: criterion camp (vị trí + ngôn ngữ, negative false)",
            sorted(r["campaignCriterion"]["type"] for r in rows) == ["LANGUAGE", "LOCATION"]
            and not any(r["campaignCriterion"]["negative"] for r in rows))
    fc.add_ad_group_criterion("7011")
    rows = q("SELECT ad_group_criterion.type FROM ad_group_criterion WHERE campaign.id = 501")
    h.check("đọc cây: criterion ad group (audience) của nguồn", len(rows) == 1)
    rows = q(f"SELECT asset.id, asset.type FROM asset WHERE asset.resource_name IN ('customers/{acct}/assets/5002')")
    h.check("đọc cây: asset theo resource name", [r["asset"]["type"] for r in rows] == ["YOUTUBE_VIDEO"])
    fc.human_pause_ad_group(fc.find_ad_group(cid, ag))
    h.check("kịch bản: người tạm dừng ad group → change_event của người",
            fc.events[-1]["client_type"] == "GOOGLE_ADS_WEB_CLIENT" and fc.events[-1]["change_resource_type"] == "AD_GROUP")
    fc.disapprove_created_ads = True
    fc.transport(url_batch, json_body={"mutateOperations": _clone_ops(acct, "[AP] dis_ap0d0d0d0d", "dis_en_ap0d0d0d0d")})
    newest = max(fc.ads, key=int)
    h.check("kịch bản: ad mới bị DISAPPROVED", fc.ads[newest]["approval"] == "DISAPPROVED")


def _root(h: Harness, tmp: Path) -> None:
    with F.fake_root(tmp / "root") as fr:
        import product
        import registry
        h.check("registry đọc gốc giả", registry.repo_root() == fr.root.resolve())
        h.check("sản phẩm giả khai đúng", registry.project("ZZ")["play_package"] == F.FAKE_APP)
        h.raises("sản phẩm thật không có trong gốc giả", Exception, registry.project, "QQ")
        aud = product.audited_dir(T.AUDIT_AREA, "ledger", code="ZZ")
        h.check("audited_dir nằm trong gốc giả", str(aud).startswith(str(fr.root.resolve())) or
                str(aud).startswith(str(fr.root)), str(aud))
        ctl = product.product_info_dir(T.CONTROL_SUBDIR, code="ZZ") / T.CONTROL_FILE_NAME
        h.check("control file ở đúng chỗ product_info_dir", ctl.exists(), str(ctl))
        h.raises("assert_owner chặn tên file mang mã sản phẩm khác", Exception, product.assert_owner,
                 aud / "YY_export.jsonl", "ZZ")
        h.check("khoá runner giả có đủ", all((fr.secrets_dir() / f"{n}-hmac.key").exists()
                                             for n in T.SECRET_KEY_NAMES))
        sc = F.make_scenario(fr, days=30)
        cd = sc.files["campaign_daily"][0]
        h.check("tên file campaign_daily đúng khuôn pull --by-app",
                cd.name == f"google_ads_campaign_daily_{F.FAKE_ACCOUNT}_{F.FAKE_CODE}_{sc.start}_{sc.end}.csv", cd.name)
        head = cd.read_text(encoding="utf-8-sig").splitlines()[0].split(",")
        h.check("cột campaign_daily có metrics.costMicros + app_id",
                "metrics.costMicros" in head and "app_id" in head and "segments.date" in head)
        h.check("có 14 snapshot cài đặt", len(sc.files["campaign_settings"]) == 14)
        cov = json.loads((fr.product_dir() / "Raw Data" / "UA" / "Paid Ads" / "_pull_coverage.json")
                         .read_text(encoding="utf-8"))
        h.check("sổ độ phủ khoá theo sản phẩm → kênh", "google_ads:campaign_daily" in cov.get("ZZ", {}))
    import registry
    h.check("thoát khối trả lại gốc thật", registry.repo_root() != (tmp / "root").resolve())


def _client(h: Harness, tmp: Path) -> None:
    import google_ads_update as gau
    with F.fake_root(tmp / "root2"):
        import registry
        fc = F.FakeGoogleAdsClient.from_specs(F.default_campaign_specs())
        cur = fc.read_campaign(F.FAKE_ACCOUNT, "501")
        h.check("read_campaign qua hàm của writer", cur["currency"] == F.FAKE_CURRENCY and
                cur["tcpa_micros"] == 9_500_000 and cur["budget_reference_count"] == 1)
        ns = gau.build_parser().parse_args(["--product", "ZZ", "--campaign-id", "501", "--target-cpa", "9.0",
                                            "--expect-before", "9.5", "--currency", F.FAKE_CURRENCY, "--json"])
        code, rec = gau.execute(ns, transport=fc.transport, sleep=fc.sleep,
                                projects=registry._load("projects.json")["projects"], creds=fc.creds,
                                out=io.StringIO(), err=io.StringIO(), env={}, log_dir=str(tmp / "wlog"))
        h.check("writer chạy thử trên client giả: DRY_RUN_OK", code == 0 and rec["outcome"] == "DRY_RUN_OK",
                f"{code} {rec.get('outcome')} {rec.get('error')}")
        h.check("chạy thử chỉ validate, không ghi thật", len(fc.validations()) == 1 and not fc.real_writes())
        h.check("giá trị live không đổi sau chạy thử", fc.value("501", "target_cpa") == 9.5)
        ns2 = gau.build_parser().parse_args(["--product", "ZZ", "--campaign-id", "601", "--daily-budget", "310"])
        code2, rec2 = gau.execute(ns2, transport=fc.transport, sleep=fc.sleep,
                                  projects=registry._load("projects.json")["projects"], creds=fc.creds,
                                  out=io.StringIO(), err=io.StringIO(), env={}, log_dir=str(tmp / "wlog"))
        h.check("writer từ chối camp của app sản phẩm khác", code2 == 2 and rec2["refusal"] == "APP_NOT_IN_PRODUCT",
                f"{code2} {rec2.get('refusal')}")
        t0 = datetime.now(timezone.utc) - timedelta(minutes=1)
        fc.human_edit("503", "daily_budget", 420.0)
        ev = fc.read_change_events(F.FAKE_ACCOUNT, "503", t0)
        h.check("sửa tay sinh change_event của người", len(ev) == 1 and ev[0]["client_type"] ==
                "GOOGLE_ADS_WEB_CLIENT" and ev[0]["new_budget"] == 420.0)


def _mail(h: Harness) -> None:
    mb = F.FakeMailbox()
    m = mb.add_reply(from_addr=f"lead1@{F.FAKE_DOMAIN}", text="DUYET GA-ZZ-20261106-01 ABCDEFGHIJ",
                     thread_id="t-1")
    h.check("thư giả có header xác thực", any(n == "Authentication-Results" and "dkim=pass" in v
                                              for n, v in m.headers))
    try:
        import send_email
        ah = send_email.auth_headers_from_pairs(m.headers)
        h.check("send_email đọc được header giả", ah["dkim_domains"] == [F.FAKE_DOMAIN])
    except Exception as e:  # noqa: BLE001
        h.check("send_email đọc được header giả", False, f"{type(e).__name__}: {e}")
    h.check("send giả không ra mạng", mb.send(object())["id"].startswith("sent-") and len(mb.sent) == 1)


def _aggregator(h: Harness) -> None:
    """Bộ gom selftest.py: kết quả XANH/ĐỎ chỉ theo đúng/sai; quá trần thời gian chỉ cảnh báo, trừ `--strict-time`.
    Chỉ gọi `verdict`/`run`/`main` với `run_area`/`run` giả — không chạy lại các nhóm thật (tránh đệ quy)."""
    import contextlib
    from uac_autopilot import selftest as ST

    def res(passed: int, total: int, slow: bool) -> dict:
        return {"passed": passed, "total": total, "failures": [] if passed == total else ["[a] x"],
                "seconds": 61.0 if slow else 1.0, "slow": slow}

    h.check("trần thời gian P0b vẫn là 60 giây", ST.BUDGET_S == 60)
    h.check("đạt đủ, không chậm → XANH", ST.verdict({"a": res(3, 3, False)}) is True)
    h.check("đạt đủ nhưng chậm → vẫn XANH (chỉ cảnh báo)", ST.verdict({"a": res(3, 3, True)}) is True)
    h.check("đạt đủ nhưng chậm + strict_time → ĐỎ", ST.verdict({"a": res(3, 3, True)}, strict_time=True) is False)
    h.check("strict_time không đổi kết quả khi không chậm",
            ST.verdict({"a": res(3, 3, False)}, strict_time=True) is True)
    h.check("thiếu phép → ĐỎ (cả hai chế độ)", ST.verdict({"a": res(2, 3, False)}) is False
            and ST.verdict({"a": res(2, 3, False)}, strict_time=True) is False)
    h.check("nhóm rỗng (total = 0) → ĐỎ", ST.verdict({"a": res(0, 0, False)}) is False)
    h.check("một nhóm trượt giữa nhóm đạt → ĐỎ", ST.verdict({"a": res(3, 3, True), "b": res(0, 1, False)}) is False)

    # run(): cờ `slow` + dấu "QUÁ 60 s" theo BUDGET_S (run_area giả trả số giây định sẵn)
    orig_run_area, orig_run = ST.run_area, ST.run
    try:
        for secs, want in ((61.0, True), (59.9, False)):
            ST.run_area = lambda area, fn, tmp, _s=secs: (T.SelftestResult(2, 2, []), _s)  # type: ignore[assignment]
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                out = ST.run(["contract"])
            line = buf.getvalue()
            h.check(f"run(): {secs} s → slow={want}, JSON giữ cờ + số giây",
                    out["contract"]["slow"] is want and out["contract"]["seconds"] == secs, str(out))
            h.check(f"run(): {secs} s → {'có' if want else 'không có'} dấu 'QUÁ 60 s'",
                    ("QUÁ 60 s" in line) is want, line)
    finally:
        ST.run_area = orig_run_area

    # main(): mã thoát + dòng CẢNH BÁO, có/không --strict-time (run giả, không chạy nhóm nào)
    def fake_run(results: dict):
        return lambda areas, *, keep=False, verbose=False: {k: dict(v) for k, v in results.items()}

    def call(argv: list[str], results: dict) -> tuple[int, str]:
        ST.run = fake_run(results)  # type: ignore[assignment]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = ST.main(argv)
        return code, buf.getvalue()

    try:
        code, txt = call(["--area", "contract"], {"contract": res(4, 4, True)})
        h.check("main(): chậm nhưng đạt đủ → mã 0, XANH, có CẢNH BÁO nêu tên nhóm",
                code == 0 and "— XANH" in txt and "CẢNH BÁO" in txt and "contract" in txt.split("CẢNH BÁO")[1], txt)
        code, txt = call(["--area", "contract", "--strict-time"], {"contract": res(4, 4, True)})
        h.check("main(): --strict-time + chậm → mã 1, ĐỎ", code == 1 and "— ĐỎ" in txt and "CẢNH BÁO" in txt, txt)
        code, txt = call(["--area", "contract"], {"contract": res(4, 4, False)})
        h.check("main(): không chậm → mã 0, không CẢNH BÁO", code == 0 and "CẢNH BÁO" not in txt, txt)
        code, txt = call(["--area", "contract"], {"contract": res(3, 4, False)})
        h.check("main(): thiếu phép → mã 1 dù không --strict-time", code == 1 and "— ĐỎ" in txt, txt)
        code, txt = call(["--area", "contract", "--json"], {"contract": res(4, 4, True)})
        js = json.loads(txt[txt.index("{"):txt.rindex("}") + 1])
        h.check("main(): --json giữ cờ slow + seconds", code == 0 and js["contract"]["slow"] is True
                and js["contract"]["seconds"] == 61.0, txt)
    finally:
        ST.run = orig_run

    from uac_autopilot import run as R
    h.check("run.py selftest chuyển nguyên --strict-time cho selftest.main",
            R.build_parser().parse_args(["selftest", "--area", "contract", "--strict-time"]).rest
            == ["--area", "contract", "--strict-time"])


def _net(h: Harness) -> None:
    with F.no_network():
        s = socket.socket()
        try:
            s.connect(("127.0.0.1", 9))
            ok = False
        except OSError:
            ok = True
        finally:
            s.close()
    h.check("no_network chặn kết nối", ok)


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("contract")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with F.no_network():
        h.guarded("types", lambda: _types(h))
        h.guarded("types v3", lambda: _types_v3(h))
        h.guarded("giao diện khung", lambda: _skeletons(h))
        h.guarded("client giả đổi khung", lambda: _fake_struct(h))
        h.guarded("gốc giả", lambda: _root(h, tmp))
        h.guarded("client giả", lambda: _client(h, tmp))
        h.guarded("hộp thư giả", lambda: _mail(h))
        h.guarded("bộ gom selftest", lambda: _aggregator(h))
    h.guarded("chặn mạng", lambda: _net(h))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    r = run(Path(tempfile.mkdtemp(prefix="uac_selftest_contract_")))
    for f in r.failures:
        print("✗", f)
    print(f"contract: {r.passed}/{r.total} đạt")
    sys.exit(0 if r.passed == r.total else 1)
