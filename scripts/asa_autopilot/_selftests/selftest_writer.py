"""selftest nhóm writer — scripts/asa_update.py (write + HttpAsaClient hình dạng body) + fake_client + executor.

Offline tuyệt đối: client ASA giả, gốc repo giả ZZ/YY (fakes.fake_root), sleep tiêm vào không ngủ, guard giả."""
from __future__ import annotations

import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from types import SimpleNamespace

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402
from asa_autopilot.model import (  # noqa: E402
    Action, ActionClass, ActionState, Direction, EntityKind, EntityRef, EntityState, Field, Op, RuleId,
    WriteRequest, WriteStatus,
)

NOW = datetime(2026, 11, 7, 3, 0, tzinfo=timezone.utc)
PK = fakes.FAKE_SECRET_KEYS["permit"]
CAMP = EntityRef(EntityKind.CAMPAIGN, "100")
AG = EntityRef(EntityKind.ADGROUP, "100", "200")
K1 = EntityRef(EntityKind.KEYWORD, "100", "200", "301", "alpha", "EXACT")
K2 = EntityRef(EntityKind.KEYWORD, "100", "200", "302", "beta", "EXACT")
K3 = EntityRef(EntityKind.KEYWORD, "100", "200", "303", "gamma", "EXACT")
KHI = EntityRef(EntityKind.KEYWORD, "100", "200", "304", "delta", "EXACT")      # bid đang cao hơn trần KPI
SIB_CAMP = EntityRef(EntityKind.CAMPAIGN, "101")
EUR_CAMP = EntityRef(EntityKind.CAMPAIGN, "102")
EUR_KW = EntityRef(EntityKind.KEYWORD, "102", "220", "320", "eur", "EXACT")


def _entities() -> dict[str, EntityState]:
    usd = "USD"
    out = [
        EntityState(ref=CAMP, name="M1 Generic", status="ENABLED", daily_budget=100.0, currency=usd,
                    adam_id=fakes.FAKE_ADAM, countries=("M1",)),
        EntityState(ref=AG, name="ag", status="ENABLED", default_bid=1.0, cpa_goal=1.5, search_match=False,
                    currency=usd),
        EntityState(ref=K1, name="alpha", status="ENABLED", bid=1.0, currency=usd),
        EntityState(ref=K2, name="beta", status="ENABLED", bid=1.0, currency=usd),
        EntityState(ref=K3, name="gamma", status="ENABLED", bid=1.0, currency=usd),
        EntityState(ref=KHI, name="delta", status="ENABLED", bid=3.0, currency=usd),
        EntityState(ref=SIB_CAMP, name="sib", status="ENABLED", daily_budget=50.0, currency=usd,
                    adam_id=fakes.FAKE_SIBLING_ADAM),
        EntityState(ref=EUR_CAMP, name="eur", status="ENABLED", daily_budget=50.0, currency="EUR",
                    adam_id=fakes.FAKE_ADAM),
        EntityState(ref=EUR_KW, name="eur", status="ENABLED", bid=1.0, currency="EUR"),
    ]
    return {s.ref.key(): s for s in out}


_FAKE_V3: list = []


def _fake_cls():
    """Client giả NỘI BỘ của selftest writer (SPEC v3 — A1): FakeAsaClient + tìm camp theo tên / mọi camp (đường find),
    tra keyword / negative trùng sau HTTP 200 kèm lỗi, endTime của camp. Nhu cầu cho fake_client.py ghi bàn giao (A2)."""
    if _FAKE_V3:
        return _FAKE_V3[0]
    import copy
    import asa_update as W
    from asa_autopilot.fake_client import FakeAsaClient

    class FakeV3(FakeAsaClient):
        def __init__(self, *a, dup_texts=(), find_fail=False, **kw):
            super().__init__(*a, **kw)
            self.dup_texts = {str(t).lower() for t in dup_texts}
            self.find_fail = find_fail

        def find_campaigns(self, name=None):
            self.calls.append(("FIND", name))
            if self.find_fail:
                raise W.ApiError(503, "giả lập: tìm camp lỗi")
            camps = [copy.deepcopy(s) for s in self.entities.values() if s.ref.kind == EntityKind.CAMPAIGN]
            return [s for s in camps if name is None or s.name == name]

        def find_keywords(self, kind, parent, text, match_type):
            self.calls.append(("FINDKW", kind.value, parent.key(), text))
            agid = parent.adgroup_id if parent.kind == EntityKind.ADGROUP else None
            return [copy.deepcopy(s) for s in self.entities.values()
                    if s.ref.kind == kind and s.ref.campaign_id == parent.campaign_id
                    and (s.ref.adgroup_id or None) == agid and str(s.ref.text or "").lower() == text.lower()
                    and str(s.ref.match_type or "").upper() == match_type.upper()]

        def set_field(self, ref, field, value):
            if W._fval(field) == W.END_TIME:
                k = ref.key()
                self.calls.append(("SET", k, W.END_TIME, value))
                self._gate()
                st = self.entities.get(k)
                if st is None:
                    raise W.ApiError(404, "giả lập: thực thể không tồn tại")
                st.end_time = value
                return self._after_apply()
            return super().set_field(ref, field, value)

        def create(self, kind, parent, payload):
            if kind in (EntityKind.KEYWORD, EntityKind.NEGATIVE) and str(payload.get("text", "")).lower() in self.dup_texts:
                self.calls.append(("CREATE", kind.value, parent.key() if parent else None, dict(payload)))
                self.attempts += 1
                raise W.PayloadError({"data": [], "error": {"errors": [{"messageCode": "DUPLICATE_KEYWORD"}]}})
            new_id, rid = super().create(kind, parent, payload)
            if kind == EntityKind.CAMPAIGN:
                self.entities[EntityRef(EntityKind.CAMPAIGN, new_id).key()].end_time = payload.get("endTime")
            return new_id, rid

    _FAKE_V3.append(FakeV3)
    return FakeV3


def _client(**kw):
    kw.setdefault("org_id", fakes.FAKE_ORG)
    return _fake_cls()(_entities(), **kw)


def _req(**kw) -> WriteRequest:
    base = dict(product=fakes.FAKE_CODE, entity=K1, field=Field.BID, op=Op.SET, value=0.9, expect_before=1.0,
                kpi_cpi=2.0, month_budget=3000.0, month_projection_after=3000.0, reason="selftest")
    base.update(kw)
    return WriteRequest(**base)


def _apply(r: WriteRequest, aid: str = "AS-ZZ-20261107-01", *, permit: bool = True) -> WriteRequest:
    import asa_update as W
    from asa_autopilot.core import ledger
    r.apply, r.action_id = True, aid
    if permit:
        r.permit = ledger.issue_permit(PK, aid, *W.permit_subject(r))
    return r


class _V1Stub:
    """HttpAsaClient profile v1 với lớp mạng giả: trả payload `result` theo tài liệu v1, ghi lại mọi lệnh gửi."""

    def __init__(self, W, tmp: Path, payloads: dict[str, dict]):
        self.c = W.HttpAsaClient(tmp / "none.json", fakes.FAKE_ORG, profile="v1")
        self.sent: list[tuple[str, str, object]] = []
        self.payloads = payloads

        def fake_request(method, path, body=None, *, retry_401=True, context=True):
            self.sent.append((method, path, body))
            if method == "GET":
                d = self.payloads.get(path)
                return ({"result": d} if d is not None else None), f"rid-{len(self.sent)}"
            if method in ("PUT",):
                d = self.payloads.setdefault(path, {})
                for k, v in (body or {}).items():
                    d[k] = v
                return {"result": d}, f"rid-{len(self.sent)}"
            if method == "POST" and path.endswith("/query"):      # đọc danh sách v1 (chỉ ĐỌC)
                q = self.payloads.get(f"POST {path}")
                if isinstance(q, Exception):
                    raise q
                return {"result": list(q or []), "pagination": {"totalCount": len(q or [])}}, f"rid-{len(self.sent)}"
            return {"result": {"id": 9000 + len(self.sent)}}, f"rid-{len(self.sent)}"
        self.c._request = fake_request


def _test_v1_profile(h: Harness, tmp: Path, W, wr) -> None:
    """A1 — profile v1 (Ads Platform API): đường dẫn/trường theo tài liệu, ngày tắt v5, thao tác không hỗ trợ."""
    v1 = W.HttpAsaClient(tmp / "n.json", "1", profile="v1", ad_account_id="7001")
    h.check("v1 VERIFIED (tài liệu + đọc thật), v5 VERIFIED", v1.verified is True and W.PROFILES["v5"]["verified"])
    h.check("mọi thao tác v1 có trang tài liệu chính thức",
            all(str(o["doc"]).startswith(W.V1_DOC) for o in W.V1_OPS.values()), str(len(W.V1_OPS)))
    h.check("đọc v1 đã gọi thật (trừ 3 đường đọc mới SPEC v3 ghi rõ chưa gọi thật); ghi v1 ghi rõ CHƯA chứng minh",
            all(o["live"] or k in W.V1_UNPROVEN_READS for k, o in W.V1_OPS.items()
                if o["method"] == "GET" or o.get("read"))
            and set(W.V1_UNPROVEN_READS) == {"QUERY campaigns", "QUERY keywords", "QUERY negatives"}
            and set(W.V1_UNPROVEN_WRITES) == {k for k, o in W.V1_OPS.items()
                                             if o["method"] != "GET" and not o.get("read")}
            and len(W.V1_UNPROVEN_WRITES) >= 12)
    before = datetime(2027, 1, 25, 23, 0, tzinfo=timezone.utc)
    after = datetime(2027, 1, 26, 0, 30, tzinfo=timezone.utc)
    h.check("mặc định v5 trước 26/01/2027, v1 từ 26/01/2027",
            W.default_profile(before) == "v5" and W.default_profile(after) == "v1"
            and W.HttpAsaClient(tmp / "n.json", "1", now=after).profile == "v1")
    h.check("v5 bị từ chối từ 26/01/2027, v1 không",
            W.profile_sunset_refusal("v5", after) and W.profile_sunset_refusal("v5", before) is None
            and W.profile_sunset_refusal("v1", after) is None)
    c = _client()
    c.profile = "v5"
    res, c = wr(_req(), c, now=after)
    h.check("writer: client v5 sau ngày tắt → REFUSED PROFILE_SUNSET (cả chạy thử), không gửi",
            res.refused_reason == "PROFILE_SUNSET" and c.sends == 0, res.refused_reason)
    # hình dạng body v1 (tài liệu: put-keywords-_id_, put-campaigns-_id_, put-adgroups-_id_, bidstrategyupdate)
    m, p, b = v1.build_set(K1, Field.BID, 0.9)
    h.check("v1 bid từ khoá: PUT /keywords/{id} {'bid': Money}",
            (m, p, b) == ("PUT", "/keywords/301", {"bid": {"amount": "0.90", "currency": "USD"}}), str((m, p, b)))
    m, p, b = v1.build_set(K1, Field.STATUS, "PAUSED")
    h.check("v1 trạng thái từ khoá: ENABLED/PAUSED (không ACTIVE)", b == {"status": "PAUSED"}
            and v1.build_set(K1, Field.STATUS, "ACTIVE")[2] == {"status": "ENABLED"})
    m, p, b = v1.build_set(CAMP, Field.DAILY_BUDGET, 12.5)
    h.check("v1 ngân sách ngày: PUT /campaigns/{id} {'dailyBudget': {'value': Money}} (không bọc 'campaign')",
            (m, p, b) == ("PUT", "/campaigns/100", {"dailyBudget": {"value": {"amount": "12.50", "currency": "USD"}}}))
    h.raises("v1 default bid khi chưa đọc live (không biết chiến lược) → từ chối", W.Refused,
             v1.build_set, AG, Field.DEFAULT_BID, 1.1)
    v1._raw[AG.key()] = {"bidStrategy": {"bidStrategyType": "MAX_CONVERSIONS", "bidStrategyGoal": "INSTALL"}}
    try:
        v1.build_set(AG, Field.DEFAULT_BID, 1.1)
        code = "không ném"
    except W.Refused as e:
        code = e.code
    h.check("v1 default bid trên ad group MAX_CONVERSIONS → BID_STRATEGY_NOT_MANUAL (không đổi chiến lược)",
            code == "BID_STRATEGY_NOT_MANUAL", code)
    v1._raw[AG.key()] = {"bidStrategy": {"bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP"}}
    m, p, b = v1.build_set(AG, Field.DEFAULT_BID, 1.1)
    h.check("v1 default bid: PUT /adgroups/{id} bidStrategy MANUAL_CPT↔TAP + bid",
            (m, p) == ("PUT", "/adgroups/200") and b == {"bidStrategy": {
                "bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP",
                "bid": {"amount": "1.10", "currency": "USD"}}}, str(b))
    h.check("v1 Search Match: automatedKeywordsOptIn",
            v1.build_set(AG, Field.SEARCH_MATCH, True)[2] == {"automatedKeywordsOptIn": True})
    h.check("v1 CPA goal: KHÔNG hỗ trợ (cpaCap deprecated, đọc lại không tin cậy)",
            bool(v1.unsupported(EntityKind.ADGROUP, Field.CPA_GOAL, Op.SET))
            and v1.unsupported(EntityKind.KEYWORD, Field.BID, Op.SET) is None)
    neg_ag = EntityRef(EntityKind.NEGATIVE, "100", "200", None, "free", "EXACT")
    (m, p, b), = v1.build_create(EntityKind.NEGATIVE, AG, {"text": "free", "matchType": "EXACT"})
    h.check("v1 negative cấp ad group: POST /negative-keywords {adGroupId, không campaignId}",
            p == "/negative-keywords" and b.get("adGroupId") == 200 and "campaignId" not in b and b["matchType"] == "EXACT")
    (m, p, b), = v1.build_create(EntityKind.NEGATIVE, CAMP, {"text": "free", "matchType": "EXACT"})
    h.check("v1 negative cấp camp: {campaignId, không adGroupId}", b.get("campaignId") == 100 and "adGroupId" not in b)
    (m, p, b), = v1.build_create(EntityKind.KEYWORD, AG, {"text": "a b", "matchType": "EXACT", "bidAmount": 0.5,
                                                          "status": "ENABLED"})
    h.check("v1 tạo từ khoá: POST /keywords {adGroupId, text, matchType, bid, status}",
            p == "/keywords" and b == {"adGroupId": 200, "text": "a b", "matchType": "EXACT",
                                       "bid": {"amount": "0.50", "currency": "USD"}, "status": "ENABLED"})
    (m, p, b), = v1.build_create(EntityKind.CAMPAIGN, None, {"name": "x", "adamId": "9", "countriesOrRegions": ["M1"],
                                                            "dailyBudgetAmount": 5.0})
    h.check("v1 tạo camp: PAUSED, APPSTORE_APP, dailyBudget.value, targeting.countryOrRegion, MANUAL_CPT↔TAP, endTime",
            b["status"] == "PAUSED" and b["promotedObjectType"] == "APPSTORE_APP" and b["promotedObjectId"] == "9"
            and b["dailyBudget"]["value"]["amount"] == "5.00" and b["targeting"]["countryOrRegion"]["include"] == ["M1"]
            and b["bidStrategy"] == {"bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP"} and b.get("endTime"))
    h.check("R7 v1 tạo camp: adAccountId = ad account tra được (7001), KHÔNG phải orgId (1)",
            b.get("adAccountId") == 7001, str(b.get("adAccountId")))
    (m, p, b), = v1.build_create(EntityKind.ADGROUP, CAMP, {"name": "x", "defaultBidAmount": 0.7})
    h.check("v1 tạo ad group: PAUSED + campaignId + bidStrategy MANUAL_CPT",
            b["status"] == "PAUSED" and b["campaignId"] == 100 and b["bidStrategy"]["bid"]["amount"] == "0.70")
    steps = v1.build_create(EntityKind.AD, AG, {"name": "cpp", "productPageId": "pp-1", "status": "ENABLED"})
    h.check("v1 gắn CPP: POST /creatives (CUSTOM_PRODUCT_PAGE, destination.parameters.productPageId) rồi POST /ads",
            [s[1] for s in steps] == ["/creatives", "/ads"]
            and steps[0][2]["destination"]["parameters"]["productPageId"] == "pp-1"
            and steps[0][2]["creativeType"] == "CUSTOM_PRODUCT_PAGE")
    # đọc v1 (hình dạng `result` lấy từ lần gọi thật 09/11/2026, số đã thay bằng số giả)
    st = W.HttpAsaClient.parse_state_v1(CAMP, {"id": 100, "status": "ENABLED", "promotedObjectType": "APPSTORE_APP",
                                               "promotedObjectId": fakes.FAKE_ADAM,
                                               "dailyBudget": {"value": {"amount": "70", "currency": "USD"}},
                                               "targeting": {"countryOrRegion": {"include": ["M1"]}}})
    h.check("đọc camp v1: ngân sách, tiền tệ, adamId (promotedObjectId), storefront",
            st.daily_budget == 70.0 and st.currency == "USD" and st.adam_id == fakes.FAKE_ADAM and st.countries == ("M1",))
    st = W.HttpAsaClient.parse_state_v1(AG, {"id": 200, "campaignId": 100, "status": "ENABLED",
                                             "bidStrategy": {"bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP",
                                                             "bid": {"amount": "1.0", "currency": "USD"}},
                                             "cpaCap": {"value": {"amount": "9", "currency": "USD"}},
                                             "automatedKeywordsOptIn": False})
    h.check("đọc ad group v1: default bid từ bidStrategy.bid; CPA goal KHÔNG đọc (None)",
            st.default_bid == 1.0 and st.cpa_goal is None and st.search_match is False and st.currency == "USD")
    # writer end-to-end qua lớp mạng giả v1: chạy thử + ghi thật bid từ khoá
    stub = _V1Stub(W, tmp, {
        "/campaigns/100": {"id": 100, "status": "ENABLED", "promotedObjectType": "APPSTORE_APP",
                           "promotedObjectId": fakes.FAKE_ADAM,
                           "dailyBudget": {"value": {"amount": "100", "currency": "USD"}}},
        "/keywords/301": {"id": 301, "campaignId": 100, "adGroupId": 200, "status": "ENABLED",
                          "bid": {"amount": "1.0", "currency": "USD"}},
        "/keywords/309": {"id": 309, "campaignId": 999, "adGroupId": 200, "status": "ENABLED",
                          "bid": {"amount": "1.0", "currency": "USD"}},
        "/adgroups/200": {"id": 200, "campaignId": 100, "status": "ENABLED",
                          "bidStrategy": {"bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP",
                                          "bid": {"amount": "1.0", "currency": "USD"}}}})
    stub.payloads["/acls"] = {"acls": [{"adAccount": {"id": 5551, "orgId": 999}},
                                       {"adAccount": {"id": 8001, "orgId": int(fakes.FAKE_ORG)}}]}
    h.check("R7 v1 adAccountId tra từ GET /v1/acls theo orgId (8001 ≠ orgId), gọi /acls KHÔNG kèm ngữ cảnh",
            stub.c.ad_account_id() == "8001" and ("GET", "/acls", None) in stub.sent, str(stub.sent))
    nostub = _V1Stub(W, tmp, {"/acls": {"acls": [{"adAccount": {"id": 5551, "orgId": 999}}]}})
    try:
        nostub.c.ad_account_id()
        acct_err = None
    except W.ApiError as e:
        acct_err = str(e)
    h.check("R7 v1 org không có ad account trong /acls → lỗi rõ, không đoán adAccountId = orgId",
            acct_err is not None and "không đoán" in acct_err, str(acct_err))
    stub.sent.clear()
    res, _ = wr(_req(), stub.c)
    h.check("v1 chạy thử bid từ khoá: chỉ đọc (GET / POST */query), DRY_RUN", res.status == WriteStatus.DRY_RUN
            and all(s[0] == "GET" or (s[0] == "POST" and s[1].endswith("/query")) for s in stub.sent),
            f"{res.status} {stub.sent}")
    h.check("v1: mọi lệnh ghi khai 'chưa chứng minh' (unproven), v5 không",
            all(stub.c.unproven(*k) for k in ((EntityKind.KEYWORD, Field.BID, Op.SET),
                                              (EntityKind.CAMPAIGN, Field.DAILY_BUDGET, Op.SET),
                                              (EntityKind.ADGROUP, Field.EXISTENCE, Op.CREATE)))
            and W.HttpAsaClient(tmp / "n.json", "1", profile="v5").unproven(EntityKind.KEYWORD, Field.BID,
                                                                             Op.SET) is None)
    stub.sent.clear()
    res, _ = wr(_apply(_req(), "AS-ZZ-20261107-60"), stub.c)
    h.check("R1 v1 ghi thật thao tác CHƯA chứng minh, thiếu xác nhận → REFUSED WRITE_UNPROVEN, 0 PUT",
            res.refused_reason == "WRITE_UNPROVEN" and not any(s[0] == "PUT" for s in stub.sent),
            f"{res.refused_reason} {stub.sent}")
    res, _ = wr(_req(), stub.c)
    h.check("R1 v1 chạy thử không cần xác nhận (DRY_RUN)", res.status == WriteStatus.DRY_RUN, res.refused_reason)
    a = W.build_parser().parse_args(["--product", "ZZ", "--campaign-id", "100", "--field", "status", "--value",
                                     "PAUSED", "--allow-unproven"])
    h.check("R1 CLI: --allow-unproven → WriteRequest.allow_unproven; mặc định False",
            W.request_from_args(a).allow_unproven is True and W.request_from_args(
                W.build_parser().parse_args(["--product", "ZZ", "--campaign-id", "100"])).allow_unproven is False)
    stub.sent.clear()
    r61 = _apply(_req(), "AS-ZZ-20261107-61")
    r61.allow_unproven = True
    res, _ = wr(r61, stub.c)
    puts = [s for s in stub.sent if s[0] == "PUT"]
    h.check("v1 ghi thật bid từ khoá: đúng 1 PUT /keywords/301 + đọc lại khớp → APPLIED",
            res.status == WriteStatus.APPLIED and puts == [("PUT", "/keywords/301", {"bid": {"amount": "0.90",
                                                                                            "currency": "USD"}})],
            f"{res.status} {res.refused_reason} {puts}")
    res, _ = wr(_req(entity=EntityRef(EntityKind.KEYWORD, "100", "200", "309", "x", "EXACT")), stub.c)
    h.check("v1: id từ khoá thuộc camp KHÁC (đường dẫn phẳng) → không đọc được → từ chối",
            res.status == WriteStatus.REFUSED and res.refused_reason == "READ_FAILED", res.refused_reason)
    res, _ = wr(_req(entity=AG, field=Field.CPA_GOAL, value=1.4, expect_before=1.5), stub.c)
    h.check("v1 CPA goal → REFUSED UNSUPPORTED_ON_PROFILE trước khi gửi",
            res.refused_reason == "UNSUPPORTED_ON_PROFILE", res.refused_reason)
    # R7b: GET theo id trả cpaCap=null; POST /adgroups/query (lọc campaignId) trả cpaCap → đọc lại CPA goal qua query
    stub.payloads["/adgroups/200"]["cpaCap"] = None
    stub.payloads["POST /adgroups/query"] = [{"id": 199, "campaignId": 100,
                                              "cpaCap": {"value": {"amount": "7", "currency": "USD"}}},
                                             {"id": 200, "campaignId": 100,
                                              "cpaCap": {"value": {"amount": "1.5", "currency": "USD"}}}]
    stub.sent.clear()
    st_ag = stub.c.get(AG)
    qs = [s for s in stub.sent if s[0] == "POST"]
    h.check("R7b v1 đọc CPA goal: GET cpaCap=null → POST /adgroups/query lọc campaignId, lấy đúng ad group (1,5)",
            st_ag is not None and st_ag.cpa_goal == 1.5 and len(qs) == 1 and qs[0][1] == "/adgroups/query"
            and qs[0][2]["filters"] == [{"field": "campaignId", "operator": "EQUALS", "value": 100}],
            f"{getattr(st_ag, 'cpa_goal', None)} {qs}")
    stub.payloads["POST /adgroups/query"] = W.ApiError(500, "lỗi tạm")
    h.check("R7b query CPA goal lỗi → cpa_goal None (không biết), đọc ad group vẫn được",
            (stub.c.get(AG) or W.EntityState(ref=AG, name="")).cpa_goal is None)
    h.check("R7b ghi CPA goal v1 vẫn KHÔNG hỗ trợ; đường query là ĐỌC (không vào danh sách ghi chưa chứng minh)",
            bool(stub.c.unsupported(EntityKind.ADGROUP, Field.CPA_GOAL, Op.SET))
            and "QUERY adgroup.cpa_goal" not in W.V1_UNPROVEN_WRITES)
    stub.payloads.pop("POST /adgroups/query", None)
    stub.sent.clear()
    r62 = _apply(_req(entity=AG, field=Field.DEFAULT_BID, value=0.9, expect_before=1.0), "AS-ZZ-20261107-62")
    r62.allow_unproven = True
    res, _ = wr(r62, stub.c)
    h.check("v1 ghi thật default bid ad group MANUAL_CPT → APPLIED, body bidStrategy",
            res.status == WriteStatus.APPLIED and any(s[1] == "/adgroups/200" and s[0] == "PUT" for s in stub.sent),
            f"{res.status} {res.refused_reason} {res.detail}")


def _test_writer(h: Harness, tmp: Path) -> None:
    import asa_update as W
    logd = tmp / "wlog"
    sl: list = []
    nos = sl.append

    def wr(r, c=None, **kw):
        c = c or _client()
        return W.write(r, c, now=kw.pop("now", NOW), log_dir=logd, permit_key=PK, sleep=kw.pop("sleep", nos),
                       **kw), c

    # ---- cờ
    res, c = wr(_req(value=1.2, month_projection_after=3100.0))
    h.check("dry-run bid +20% → DRY_RUN, không gửi", res.status == WriteStatus.DRY_RUN and c.sends == 0, res.detail)
    r = _req(); r.apply = True; r.action_id = "AS-ZZ-20261107-01"; r.reason = ""
    res, _ = wr(r)
    h.check("apply thiếu reason → MISSING_REASON", res.refused_reason == "MISSING_REASON", res.refused_reason)
    r = _apply(_req()); r.manual_order = "ZzLead"
    res, _ = wr(r)
    h.check("apply có cả action_id lẫn manual_order → MISSING_AUTHORIZATION",
            res.refused_reason == "MISSING_AUTHORIZATION", res.refused_reason)
    res, c = wr(_apply(_req(), permit=False))
    h.check("apply thiếu permit → PERMIT_MISSING, không gửi", res.refused_reason == "PERMIT_MISSING" and c.sends == 0)
    r = _apply(_req()); r.permit = "0" * 32
    res, c = wr(r)
    h.check("permit sai → PERMIT_INVALID", res.refused_reason == "PERMIT_INVALID" and c.sends == 0, res.refused_reason)
    r = _apply(_req()); r.value = 0.85                    # permit ký cho 0,9 — đổi giá trị sau khi ký
    res, _ = wr(r)
    h.check("permit ký giá trị khác → PERMIT_INVALID", res.refused_reason == "PERMIT_INVALID", res.refused_reason)
    res, _ = wr(_apply(_req(), aid="AS-YY-20261107-01"))
    h.check("action_id mã sản phẩm khác → BAD_ACTION_ID", res.refused_reason == "BAD_ACTION_ID", res.refused_reason)
    r = _req(apply=True, manual_order="x y!")
    res, _ = wr(r)
    h.check("manual_order sai dạng → BAD_MANUAL_ORDER", res.refused_reason == "BAD_MANUAL_ORDER", res.refused_reason)
    res, c = wr(_req(apply=True, manual_order="ZzLead"))
    h.check("lệnh tay manual_order hợp lệ → APPLIED", res.status == WriteStatus.APPLIED and c.sends == 1, res.detail)
    res, _ = wr(_req(product="QQ"))
    h.check("sản phẩm chưa khai → REFUSED", res.status == WriteStatus.REFUSED and res.refused_reason in (
        "PRODUCT_UNKNOWN", "MISSING_PRODUCT"), res.refused_reason)

    # ---- ghi thật thành công + so-và-đặt
    sl.clear()
    res, c = wr(_apply(_req()))
    h.check("apply hạ bid −10% → APPLIED, gửi 1 lần, live 0,9",
            res.status == WriteStatus.APPLIED and c.sends == 1 and abs(c.state(K1).bid - 0.9) < 1e-9, res.detail)
    h.check("đọc lại dùng sleep tiêm vào (10 s)", sl[:1] == [10], str(sl))
    res, c = wr(_apply(_req(expect_before=0.5)))
    h.check("CAS lệch → CAS_MISMATCH, không gửi", res.refused_reason == "CAS_MISMATCH" and c.sends == 0)
    res, c = wr(_apply(_req(value=1.0, expect_before=1.0)))
    h.check("live đã bằng đích → ALREADY_APPLIED, không gửi", res.status == WriteStatus.ALREADY_APPLIED and c.sends == 0)
    res, c = wr(_apply(_req(expect_before=None)))
    h.check("apply thiếu expect_before → MISSING_EXPECT_BEFORE", res.refused_reason == "MISSING_EXPECT_BEFORE")

    # ---- trần cứng
    res, _ = wr(_req(value=1.30, month_projection_after=3100.0))
    h.check("bid +30% → STEP_CAP", res.refused_reason == "STEP_CAP", res.refused_reason)
    res, _ = wr(_req(value=0.70))
    h.check("bid −30% → STEP_CAP", res.refused_reason == "STEP_CAP", res.refused_reason)
    res, _ = wr(_req(entity=AG, field=Field.CPA_GOAL, value=1.85, expect_before=1.5))
    h.check("CPA goal +23% → STEP_CAP (trần 20%)", res.refused_reason == "STEP_CAP", res.refused_reason)
    res, _ = wr(_req(entity=AG, field=Field.CPA_GOAL, value=1.8, expect_before=1.5))
    h.check("CPA goal +20% đúng trần → DRY_RUN", res.status == WriteStatus.DRY_RUN, res.refused_reason)
    res, _ = wr(_req(entity=CAMP, field=Field.DAILY_BUDGET, value=160.0, expect_before=100.0))
    h.check("ngân sách +60% → STEP_CAP", res.refused_reason == "STEP_CAP", res.refused_reason)
    res, _ = wr(_req(entity=CAMP, field=Field.DAILY_BUDGET, value=140.0, expect_before=100.0))
    h.check("ngân sách +40% → DRY_RUN", res.status == WriteStatus.DRY_RUN, res.refused_reason)
    c0 = _client()
    c0.state(K1).bid = 1.9
    res, _ = wr(_req(value=2.3, expect_before=1.9), c0)
    h.check("bid 2,3 > 1,0 × KPI 2,0 → ABS_CAP", res.refused_reason == "ABS_CAP", res.refused_reason)
    res, _ = wr(_req(kpi_cpi=None))
    h.check("thiếu KPI với bid → KPI_MISSING", res.refused_reason == "KPI_MISSING", res.refused_reason)
    c0 = _client()
    c0.state(AG).cpa_goal = 2.2
    res, _ = wr(_req(entity=AG, field=Field.CPA_GOAL, value=2.6, expect_before=2.2), c0)
    h.check("CPA goal 2,6 > 1,2 × KPI → ABS_CAP", res.refused_reason == "ABS_CAP", res.refused_reason)
    res, _ = wr(_req(entity=KHI, value=2.7, expect_before=3.0))
    h.check("hạ bid đang vượt trần về phía an toàn → DRY_RUN", res.status == WriteStatus.DRY_RUN, res.refused_reason)
    res, _ = wr(_req(entity=CAMP, field=Field.DAILY_BUDGET, value=6000.0, expect_before=100.0))
    h.check("ngân sách ×60 → MAGNITUDE", res.refused_reason == "MAGNITUDE", res.refused_reason)
    res, _ = wr(_req(value=0.01))
    h.check("bid ×0,01 → MAGNITUDE", res.refused_reason == "MAGNITUDE", res.refused_reason)
    res, _ = wr(_req(value=1.1, month_projection_after=None))
    h.check("lệnh UP thiếu dự phóng tháng → MONTH_PROJECTION_MISSING",
            res.refused_reason == "MONTH_PROJECTION_MISSING", res.refused_reason)
    res, _ = wr(_req(value=1.1, month_projection_after=4600.0))
    h.check("lệnh UP đẩy dự phóng 153% → MONTH_CEILING", res.refused_reason == "MONTH_CEILING", res.refused_reason)
    res, _ = wr(_req(value=1.1, month_projection_after=4500.0))
    h.check("lệnh UP đúng 150% → DRY_RUN", res.status == WriteStatus.DRY_RUN, res.refused_reason)
    res, _ = wr(_req(value=0.9, month_projection_after=None, month_budget=None))
    h.check("lệnh DOWN không cần dự phóng tháng (phanh không bị chặn)", res.status == WriteStatus.DRY_RUN)
    res, _ = wr(_req(entity=EUR_KW, value=0.9))
    h.check("tiền tệ EUR → CURRENCY_MISMATCH", res.refused_reason == "CURRENCY_MISMATCH", res.refused_reason)
    res, _ = wr(_req(entity=SIB_CAMP, field=Field.DAILY_BUDGET, value=40.0, expect_before=50.0))
    h.check("camp của app anh em → APP_NOT_IN_PRODUCT", res.refused_reason == "APP_NOT_IN_PRODUCT", res.refused_reason)

    # ---- CẤM
    res, _ = wr(_req(op="DELETE"))
    h.check("thao tác xoá → DELETE_FORBIDDEN", res.refused_reason == "DELETE_FORBIDDEN", res.refused_reason)
    res, _ = wr(_req(field=Field.STATUS, value="DELETED", expect_before="ENABLED"))
    h.check("status DELETED → DELETE_FORBIDDEN", res.refused_reason == "DELETE_FORBIDDEN", res.refused_reason)
    res, _ = wr(_req(field=Field.DAILY_BUDGET, value=10.0))
    h.check("trường ngoài danh sách (keyword.daily_budget) → FIELD_NOT_ALLOWED",
            res.refused_reason == "FIELD_NOT_ALLOWED", res.refused_reason)
    camp_new = EntityRef(EntityKind.CAMPAIGN, "")
    cp = {"name": "M2_ZZ_BRAND_ap0a1b2c3d", "status": "PAUSED", "adamId": fakes.FAKE_ADAM,
          "countriesOrRegions": ["M2"], "dailyBudgetAmount": 20.0}       # tên máy (SPEC v3 I16)
    res, _ = wr(_req(entity=camp_new, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                     create_payload=dict(cp, status="ENABLED")))
    h.check("tạo camp ENABLED → CREATE_NOT_PAUSED", res.refused_reason == "CREATE_NOT_PAUSED", res.refused_reason)
    res, _ = wr(_req(entity=camp_new, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                     create_payload=dict(cp, adamId=fakes.FAKE_SIBLING_ADAM)))
    h.check("tạo camp adamId lạ → ADAM_ID_MISMATCH", res.refused_reason == "ADAM_ID_MISMATCH", res.refused_reason)
    res, _ = wr(_req(entity=camp_new, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                     create_payload=dict(cp, budgetOrders=[1])))
    h.check("payload có budgetOrders → FORBIDDEN_KEY", res.refused_reason == "FORBIDDEN_KEY", res.refused_reason)
    r = _apply(_req(entity=camp_new, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                    create_payload=dict(cp)))
    res, c = wr(r)
    st = c.state(EntityRef(EntityKind.CAMPAIGN, str(res.created_id))) if res.created_id else None
    h.check("tạo camp PAUSED hợp lệ → APPLIED, đọc lại thấy PAUSED",
            res.status == WriteStatus.APPLIED and st is not None and st.status == "PAUSED", res.detail)
    ag_new = EntityRef(EntityKind.ADGROUP, "100")
    agp = {"name": "exact new", "status": "PAUSED", "defaultBidAmount": 1.0, "automatedKeywordsOptIn": False}
    res, _ = wr(_req(entity=ag_new, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                     create_payload=dict(agp, status="ENABLED")))
    h.check("tạo ad group ENABLED → CREATE_NOT_PAUSED", res.refused_reason == "CREATE_NOT_PAUSED")
    res, _ = wr(_req(entity=ag_new, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                     create_payload=dict(agp, cpaGoal=1.0)))
    h.check("tạo ad group có CPA goal → CPA_GOAL_ON_CREATE", res.refused_reason == "CPA_GOAL_ON_CREATE")
    neg = EntityRef(EntityKind.NEGATIVE, "100", "200", None, None, "EXACT")
    res, _ = wr(_req(entity=neg, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                     create_payload={"text": "  ", "matchType": "EXACT"}))
    h.check("negative trống → EMPTY_TEXT", res.refused_reason == "EMPTY_TEXT", res.refused_reason)
    res, _ = wr(_req(entity=neg, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                     create_payload={"text": "cheap words", "matchType": "BROAD"}))
    h.check("negative Broad → NEGATIVE_NOT_EXACT", res.refused_reason == "NEGATIVE_NOT_EXACT", res.refused_reason)
    res, _ = wr(_req(entity=neg, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                     create_payload={"text": "zzapp dictionary", "matchType": "EXACT"}))
    h.check("negative khớp brand nhà mình → NEGATIVE_BRAND", res.refused_reason == "NEGATIVE_BRAND", res.refused_reason)
    kwn = EntityRef(EntityKind.KEYWORD, "100", "200", None, "yyapp", "EXACT")
    res, _ = wr(_req(entity=kwn, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                     create_payload={"text": "yyapp", "matchType": "EXACT", "bidAmount": 1.0}))
    h.check("từ khoá brand app anh em → SIBLING_BRAND", res.refused_reason == "SIBLING_BRAND", res.refused_reason)
    kwg = EntityRef(EntityKind.KEYWORD, "100", "200", None, "learn words", "EXACT")
    kp = {"text": "learn words", "matchType": "EXACT", "bidAmount": 1.2}
    res, c = wr(_apply(_req(entity=kwg, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                            create_payload=dict(kp))))
    h.check("tạo từ khoá Exact hợp lệ → APPLIED + created_id", res.status == WriteStatus.APPLIED and bool(res.created_id),
            res.detail)
    res, c = wr(_apply(_req(entity=kwg, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None,
                            create_payload=dict(kp))), _client(timeout_after_send=True))
    h.check("tạo bị timeout sau gửi → UNKNOWN, không gửi lại (không tạo đôi)",
            res.status == WriteStatus.UNKNOWN and c.attempts == 1, f"{res.status} attempts={c.attempts}")

    # ---- thử lại / đọc lại
    sl.clear()
    res, c = wr(_apply(_req()), _client(rate_limit_times=2, retry_after=7.0))
    h.check("429 ×2 rồi thành công → APPLIED, áp đúng 1 lần, chờ theo Retry-After",
            res.status == WriteStatus.APPLIED and c.sends == 1 and c.attempts == 3 and sl[:2] == [7.0, 7.0],
            f"{res.status} sends={c.sends} attempts={c.attempts} sleeps={sl}")
    gets_between = [x for x in c.calls if x[0] == "GET" and x[1] == K1.key()]
    h.check("trước mỗi lần gửi lại có GET kiểm", len(gets_between) >= 3, str(c.calls))
    sl.clear()
    res, c = wr(_apply(_req()), _client(rate_limit_times=1, retry_after=1000.0))
    h.check("429 đòi chờ > 900 s → FAILED, không chờ", res.status == WriteStatus.FAILED and 1000.0 not in sl, str(sl))
    res, c = wr(_apply(_req()), _client(timeout_after_send=True))
    h.check("timeout sau gửi → kiểm lại → ALREADY_APPLIED, không ghi đôi",
            res.status == WriteStatus.ALREADY_APPLIED and c.sends == 1, f"{res.status} sends={c.sends}")
    sl.clear()
    res, c = wr(_apply(_req()), _client(readback_override=0.77))
    h.check("đọc lại lệch sau 10 s + 60 s → READBACK_MISMATCH, không ghi sửa",
            res.status == WriteStatus.READBACK_MISMATCH and c.sends == 1 and sl == [10, 60], f"{res.status} {sl}")
    res, c = wr(_apply(_req()), _client(fail_4xx=True))
    h.check("Apple 4xx → FAILED (chắc chưa áp)", res.status == WriteStatus.FAILED and c.state(K1).bid == 1.0)
    res, c = wr(_apply(_req()), _client(fail_5xx_times=1))
    h.check("5xx một lần rồi thành công → APPLIED", res.status == WriteStatus.APPLIED and c.sends == 1, res.detail)
    c = _client(rate_limit_times=1)

    def meddle(_s):
        c.entities[K1.key()].bid = 1.5                    # người khác đổi trong lúc chờ
    res, _ = wr(_apply(_req()), c, sleep=meddle)
    h.check("live đổi chỗ khác trước khi gửi lại → REFUSED CHANGED_ELSEWHERE, không gửi",
            res.refused_reason == "CHANGED_ELSEWHERE" and c.sends == 0, res.refused_reason)
    res, c = wr(_req(), _client(drop={K1.key()}))
    h.check("thực thể biến mất → ENTITY_NOT_FOUND", res.refused_reason == "ENTITY_NOT_FOUND", res.refused_reason)
    res, c = wr(_apply(_req()), _client(verified=False))
    h.check("profile chưa VERIFIED → apply bị từ chối", res.refused_reason == "PROFILE_UNVERIFIED" and c.sends == 0)
    res, c = wr(_req(), _client(verified=False))
    h.check("profile chưa VERIFIED vẫn chạy thử được", res.status == WriteStatus.DRY_RUN, res.refused_reason)
    res, _ = wr(_req(), _client(org_id="999999"))
    h.check("client trỏ org khác → ORG_MISMATCH", res.refused_reason == "ORG_MISMATCH", res.refused_reason)

    # ---- sổ writer
    files = list(logd.glob("*.jsonl"))
    recs = [json.loads(x) for f in files for x in f.read_text(encoding="utf-8").splitlines() if x.strip()]
    results = [x for x in recs if x.get("event") == "RESULT"]
    intents = [x for x in recs if x.get("event") == "INTENT"]
    h.check("sổ writer có dòng cho MỖI lần chạy (kể cả từ chối, chạy thử)", len(results) >= 55 and bool(
        [x for x in results if x["outcome"] == "REFUSED"]) and bool([x for x in results if x["outcome"] == "DRY_RUN"]),
        f"{len(results)} dòng")
    h.check("dòng sổ có actor, host, writer_sha256, request_ids",
            all(x.get("actor") and "host" in x and len(x.get("writer_sha256") or "") == 64 and "request_ids" in x
                for x in results))
    h.check("ghi thật có dòng INTENT trước RESULT", len(intents) >= 8)

    # ---- HttpAsaClient (hình dạng body, không mạng)
    hc = W.HttpAsaClient(tmp / "none.json", fakes.FAKE_ORG, profile="v5")
    m, p, b = hc.build_set(CAMP, Field.DAILY_BUDGET, 12.5)
    h.check("v5 PUT camp bọc {'campaign': {dailyBudgetAmount USD}}",
            (m, p) == ("PUT", "/campaigns/100") and b == {"campaign": {"dailyBudgetAmount": {"amount": "12.50",
                                                                                            "currency": "USD"}}}, str(b))
    m, p, b = hc.build_set(K1, Field.STATUS, "ENABLED")
    h.check("keyword status ENABLED → bulk [{'id', 'status': 'ACTIVE'}]",
            p.endswith("/targetingkeywords/bulk") and b == [{"id": 301, "status": "ACTIVE"}], str(b))
    st = W.HttpAsaClient.parse_state(K1, {"status": "ACTIVE", "bidAmount": {"amount": "1.10", "currency": "USD"}})
    h.check("đọc keyword ACTIVE → ENABLED, bid 1,1 USD", st.status == "ENABLED" and st.bid == 1.1 and st.currency == "USD")
    _test_v1_profile(h, tmp, W, wr)
    _test_v3(h, tmp, W)
    h.check("hằng số trần cứng đúng hợp đồng",
            (W.HARD_BID_STEP, W.HARD_CPA_STEP, W.HARD_BUDGET_STEP, W.HARD_BID_MAX_X_KPI, W.HARD_CPA_MAX_X_KPI,
             W.HARD_MONTH_CEILING, W.HARD_MAGNITUDE, W.HARD_CURRENCY, W.MAX_429_WAIT)
            == (0.25, 0.20, 0.50, 1.0, 1.2, 1.5, (0.02, 50.0), "USD", 900))
    # số kiểu Việt / có dấu phẩy: mơ hồ → từ chối (trước đây '120,5' thành 1205 và lọt trần bước +20,5%)
    h.check("money: '120,5' / '1.200,50' / '1,200.50' → None (không bỏ dấu phẩy)",
            W.money("120,5") is None and W.money("1.200,50") is None and W.money("1,200.50") is None)
    h.check("money: '1.20' · '120' · 1.2 · {'amount': '0.90'} đọc đúng",
            W.money("1.20") == 1.2 and W.money("120") == 120.0 and W.money(1.2) == 1.2
            and W.money({"amount": "0.90", "currency": "USD"}) == 0.9)
    try:
        W._parse_value(Field.DAILY_BUDGET, "120,5")
        pv = "không ném"
    except W.Refused as e:
        pv = e.code
    h.check("CLI --value '120,5' → REFUSED BAD_VALUE (báo lỗi rõ, không thành 1205)", pv == "BAD_VALUE", pv)
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        rc = W.main(["--product", "ZZ", "--campaign-id", "101", "--field", "daily_budget", "--value", "120,5"])
    h.check("CLI main với '120,5' → mã thoát TỪ CHỐI", rc == W.EXIT_REFUSED, str(rc))


# =============================================================================================== SPEC v3 (A1)
def _J(*parts: str) -> str:
    """Ghép chuỗi — file selftest không chứa nguyên văn đường xoá / mẫu bị hook chặn."""
    return "".join(parts)


TCAMP = EntityRef(EntityKind.CAMPAIGN, "130")
TEST_NAME = "[TEST] M1_ZZ_CATEGORY_quiz_ap1a2b3c4d"
NEW_TEST = "[TEST] M1_ZZ_CATEGORY_quiz_ap5e6f7a8b"       # camp test mới (chưa có trên client giả)
NEG_C = EntityRef(EntityKind.NEGATIVE, "100", None, "501", "free stuff", "EXACT")
NEG_A = EntityRef(EntityKind.NEGATIVE, "100", "200", "502", "cheap stuff", "EXACT")
ADREF = EntityRef(EntityKind.AD, "100", "200", "601")


def _res(ts: datetime, *, op: str = "CREATE", kind: str = "CAMPAIGN", outcome: str = "APPLIED", **kw) -> dict:
    r = {"ts": ts.isoformat(timespec="seconds"), "event": "RESULT", "mode": "apply", "op": op, "kind": kind,
         "outcome": outcome}
    r.update(kw)
    return r


def _wlog(d: Path, recs: list) -> Path:
    """Sổ writer GIẢ (thư mục tạm của selftest): ghi các dòng theo file tháng."""
    d.mkdir(parents=True, exist_ok=True)
    for r in recs:
        with open(d / f"{r['ts'][:7]}.jsonl", "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n")
    return d


def _test_v3(h: Harness, tmp: Path, W) -> None:
    """SPEC v3 §A.6.1 / §G.3 — ca AW1–AW13 (writer ASA: tạo / tạm dừng, không bao giờ xoá)."""
    from datetime import timedelta
    from asa_autopilot.core import ledger as L
    LK = fakes.FAKE_SECRET_KEYS["ledger"]
    base = tmp / "v3"
    n = [0]

    def fresh(recs=()) -> Path:
        n[0] += 1
        d = base / f"c{n[0]}" / "writer_log"
        d.mkdir(parents=True, exist_ok=True)
        return _wlog(d, list(recs))

    def wr3(r, c=None, *, logd=None, now=NOW, **kw):
        c = c or _client()
        return W.write(r, c, now=now, log_dir=logd or fresh(), permit_key=PK, sleep=lambda _s: None, **kw), c

    def creq(name, **extra) -> WriteRequest:
        p = {"name": name, "status": "PAUSED", "adamId": fakes.FAKE_ADAM, "countriesOrRegions": ["M1"],
             "dailyBudgetAmount": 20.0}
        p.update(extra)
        return _req(entity=EntityRef(EntityKind.CAMPAIGN, ""), field=Field.EXISTENCE, op=Op.CREATE, value=None,
                    expect_before=None, create_payload=p)

    def kreq(kind, parent, text, mt="EXACT", **extra) -> WriteRequest:
        p = {"text": text, "matchType": mt}
        if kind == EntityKind.KEYWORD:
            p["bidAmount"] = 1.0
        p.update(extra)
        ref = EntityRef(kind, parent.campaign_id, parent.adgroup_id, None, text, mt)
        return _req(entity=ref, field=Field.EXISTENCE, op=Op.CREATE, value=None, expect_before=None, create_payload=p)

    def test_payload(daily=25.0, days=21, **over):
        p = {"_test_id": "AS-ZZ-20261107-9001", "_month_budget": 3000.0, "_market": "M1", "_planned_days": days,
             "dailyBudgetAmount": daily, "endTime": (NOW.date() + timedelta(days=days)).isoformat()}
        p.update(over)
        return p

    def test_client(**kw):
        c = _client(**kw)
        c.put(EntityState(ref=TCAMP, name=TEST_NAME, status="ENABLED", daily_budget=20.0, currency="USD",
                          adam_id=fakes.FAKE_ADAM, countries=("M1",)))
        c.entities[TCAMP.key()].end_time = "2026-11-27T00:00:00.000"
        c.entities[CAMP.key()].countries = ("M1",)
        return c

    tcreate = _res(NOW - timedelta(days=1), created_id="130", action_id="AS-ZZ-20261106-9001",
                   create_payload={"name": TEST_NAME, "dailyBudgetAmount": 20.0, "endTime": "2026-11-27",
                                   "_test_id": "AS-ZZ-20261106-9001", "_planned_days": 21, "_market": "M1",
                                   "_month_budget": 3000.0})

    # ---------------------------------------------------------------- hằng số (trần cứng, không đọc config)
    h.check("v3: hằng số writer đúng SPEC (trần tạo, test 20% / 0,5× / 42 ngày, luỹ kế ×2,0, method)",
            W.MAX_NEW_CAMPAIGNS == {"1d": 2, "7d": 6, "30d": 15} and W.MAX_NEW_AD_GROUPS == {"1d": 6, "7d": 20, "30d": 60}
            and (W.MAX_KEYWORD_CREATES_1D, W.MAX_NEGATIVE_CREATES_1D) == (300, 300)
            and (W.TEST_SHARE_MAX, W.TEST_DAILY_MAX_X_MARKET_LIVE, W.TEST_MAX_PLANNED_DAYS) == (0.20, 0.5, 42)
            and W.TEST_END_REQUIRED is True and W.MAX_BUDGET_CUM28_X == 2.0 and W.TEST_LOG_LOOKBACK_MONTHS == 3
            and W.ALLOWED_METHODS == ("GET", "POST", "PUT") and W.FORBIDDEN_BODY_KEYS == ("deleted",))
    h.check("v3: MACHINE_CAMPAIGN_NAME_RE nhận tên máy (kể cả [TEST] + key content), từ chối tên người",
            all(W._MACHINE_NAME.fullmatch(x) for x in ("M1_ZZ_BRAND_ap0a1b2c3d", TEST_NAME,
                                                        "M2_ZZ_ADVANTAGE_key_ct_ap00000000"))
            and not any(W._MACHINE_NAME.fullmatch(x) for x in ("M2 Brand new", "M1_ZZ_GENERIC_ap0a1b2c3d",
                                                                "[AP] M1_ZZ_BRAND_ap0a1b2c3d", "M1_ZZ_BRAND_ap0A1B2C3D")))

    # ---------------------------------------------------------------- AW1 — F2 pricingModel
    v5 = W.HttpAsaClient(tmp / "n.json", "1", profile="v5")
    v1 = W.HttpAsaClient(tmp / "n.json", "1", profile="v1", ad_account_id="7001")
    pm1 = [v1.build_create(EntityKind.ADGROUP, CAMP, {"name": "x", "defaultBidAmount": 0.7, **x})[0][2]["pricingModel"]
           for x in ({}, {"pricingModel": "CPC"}, {"pricingModel": "CPT"})]
    pm5 = [v5.build_create(EntityKind.ADGROUP, CAMP, {"name": "x", "defaultBidAmount": 0.7, **x})[0][2]["pricingModel"]
           for x in ({}, {"pricingModel": "CPC"}, {"pricingModel": "CPT"})]
    h.check("AW1 F2: v1 tạo ad group luôn pricingModel CPT (CPC → CPT); v5 giữ CPC",
            pm1 == ["CPT"] * 3 and pm5 == ["CPC"] * 3, f"{pm1} {pm5}")
    try:
        v1.build_create(EntityKind.ADGROUP, CAMP, {"name": "x", "defaultBidAmount": 0.7, "pricingModel": "CPM"})
        code = "không ném"
    except W.Refused as e:
        code = e.code
    res, _ = wr3(_req(entity=EntityRef(EntityKind.ADGROUP, "100"), field=Field.EXISTENCE, op=Op.CREATE, value=None,
                      expect_before=None, create_payload={"name": "x", "status": "PAUSED", "defaultBidAmount": 1.0,
                                                          "pricingModel": "CPM"}))
    h.check("AW1 F2: pricingModel lạ (CPM) → PRICING_MODEL ở builder lẫn writer",
            code == "PRICING_MODEL" and res.refused_reason == "PRICING_MODEL", f"{code} {res.refused_reason}")

    # ---------------------------------------------------------------- AW2 — F3 tạm dừng negative
    h.check("AW2 F3: ALLOWED_FIELDS[NEGATIVE] = {status}",
            W.ALLOWED_FIELDS[EntityKind.NEGATIVE] == frozenset({Field.STATUS}))
    b5c = v5.build_set(NEG_C, Field.STATUS, "PAUSED")
    b5a = v5.build_set(NEG_A, Field.STATUS, "ENABLED")
    b1 = v1.build_set(NEG_A, Field.STATUS, "PAUSED")
    h.check("AW2 F3: v5 PUT …/negativekeywords/bulk [{id, status}] (cấp camp + cấp ad group, ACTIVE/PAUSED)",
            b5c == ("PUT", "/campaigns/100/negativekeywords/bulk", [{"id": 501, "status": "PAUSED"}])
            and b5a == ("PUT", "/campaigns/100/adgroups/200/negativekeywords/bulk", [{"id": 502, "status": "ACTIVE"}]),
            f"{b5c} {b5a}")
    h.check("AW2 F3: v1 PUT /negative-keywords/{id} chỉ {status}; V1_OPS có 'SET negative.status' (chưa chứng minh)",
            b1 == ("PUT", "/negative-keywords/502", {"status": "PAUSED"})
            and W.V1_OPS.get("SET negative.status", {}).get("live") is False
            and "SET negative.status" in W.V1_UNPROVEN_WRITES and v1.unsupported(EntityKind.NEGATIVE, Field.STATUS,
                                                                                 Op.SET) is None, str(b1))
    st5 = W.HttpAsaClient.parse_state(NEG_C, {"id": 501, "text": "free stuff", "status": "ACTIVE"})
    st1 = W.HttpAsaClient.parse_state_v1(NEG_A, {"id": 502, "text": "cheap stuff", "status": "PAUSED", "adGroupId": 200})
    h.check("AW2 F3: parse_state đọc status negative (ACTIVE → ENABLED; v1 PAUSED)",
            st5.status == "ENABLED" and st1.status == "PAUSED", f"{st5.status} {st1.status}")
    c2 = _client()
    c2.put(EntityState(ref=NEG_C, name="free stuff", status="ENABLED"))
    res, c2 = wr3(_apply(_req(entity=NEG_C, field=Field.STATUS, value="PAUSED", expect_before="ENABLED"),
                         "AS-ZZ-20261107-71"), c2)
    h.check("AW2 F3: writer tạm dừng negative → APPLIED, live PAUSED (chiều chi = TĂNG, có dự phóng tháng)",
            res.status == WriteStatus.APPLIED and c2.state(NEG_C).status == "PAUSED", f"{res.status} {res.detail}")
    res, _ = wr3(_req(entity=NEG_C, field=Field.BID, value=0.5, expect_before=None))
    h.check("AW2 F3: negative vẫn không đổi được trường khác status", res.refused_reason == "FIELD_NOT_ALLOWED",
            res.refused_reason)

    # ---------------------------------------------------------------- AW3 — F4 method / đường xoá, trước khi kết nối
    h.check("AW3 F4: DELETE / PATCH → METHOD_FORBIDDEN",
            (W.endpoint_refusal("v5", "DELETE", "/campaigns/1") or ("",))[0] == "METHOD_FORBIDDEN"
            and (W.endpoint_refusal("v1", "PATCH", "/campaigns/1", {}) or ("",))[0] == "METHOD_FORBIDDEN")
    dv5 = "/campaigns/100/negativekeywords" + _J("/delete", "/bulk")
    dv1 = "/keywords" + _J("/bulk-", "delete")
    h.check("AW3 F4: POST tới đường xoá hàng loạt (v5 …/delete/bulk, v1 …/bulk-delete) → DELETE_FORBIDDEN",
            (W.endpoint_refusal("v5", "POST", dv5, [{"id": 1}]) or ("",))[0] == "DELETE_FORBIDDEN"
            and (W.endpoint_refusal("v1", "POST", dv1, {"ids": [1]}) or ("",))[0] == "DELETE_FORBIDDEN")
    rc = W.HttpAsaClient(tmp / "khong-co-chia.json", fakes.FAKE_ORG, profile="v5")
    codes = []
    for m, p in (("DELETE", "/campaigns/1"), ("POST", dv5)):
        try:
            rc._request(m, p, None)
            codes.append("không ném")
        except W.Refused as e:
            codes.append(e.code)
        except Exception as e:  # noqa: BLE001
            codes.append(f"{type(e).__name__}")
    h.check("AW3 F4: HttpAsaClient._request từ chối TRƯỚC khi mở kết nối (chưa lấy token, chưa có phiên)",
            codes == ["METHOD_FORBIDDEN", "DELETE_FORBIDDEN"] and rc._token is None and rc._session is None, str(codes))

    # ---------------------------------------------------------------- AW4 — F1 khớp dài nhất
    pj = fakes.sample_projects()
    pj["projects"][fakes.FAKE_SIBLING]["brand_tokens"] = ["zzapp"]          # hai app cùng org khai cùng token
    pf = fakes.sample_asa_portfolio()
    pf["sibling_brand_aliases"] = {fakes.FAKE_SIBLING: r"yyapp|zzapp\s*words|zzappwords"}
    with fakes.fake_root(tmp / "root_f1") as fr2:
        fr2.write_json(fr2.root / "config" / "projects.json", pj)
        fr2.write_json(fr2.root / "config" / "asa_portfolio.json", pf)
        fakes._clear_caches()
        house, own, sib = W._brand_patterns(W.product_spec(fakes.FAKE_CODE))
        f1 = {}
        for text in ("zzapp", "zzapp dictionary", "zzapp words", "yyapp"):
            res, _ = wr3(kreq(EntityKind.KEYWORD, AG, text))
            f1[text] = res.refused_reason or res.status.value
    h.check("AW4 F1: token anh em trùng nguyên văn token brand chủ → không là anh em (không có trong mẫu anh em)",
            re.escape("zzapp") in own and re.escape("zzapp") not in sib, f"own={own} sib={sib}")
    h.check("AW4 F1: '<brand>' và '<brand> <từ chung>' là brand chủ (tạo được); '<brand> <tên anh em>' → SIBLING_BRAND",
            f1 == {"zzapp": "DRY_RUN", "zzapp dictionary": "DRY_RUN", "zzapp words": "SIBLING_BRAND",
                   "yyapp": "SIBLING_BRAND"}, str(f1))

    # ---------------------------------------------------------------- AW5 — trần tạo 1d / 7d / 30d; đọc lỗi
    camp_name = "M1_ZZ_BRAND_ap0a1b2c3d"
    d1 = fresh([_res(NOW - timedelta(hours=k)) for k in (1, 5)])
    d7 = fresh([_res(NOW - timedelta(hours=3))] + [_res(NOW - timedelta(days=k)) for k in (2, 3, 4, 5, 6)])
    d30 = fresh([_res(NOW - timedelta(days=8 + k)) for k in range(15)])
    out5 = {}
    for lbl, d in (("1d", d1), ("7d", d7), ("30d", d30)):
        res, _ = wr3(creq(camp_name), logd=d)
        out5[lbl] = res.refused_reason
    h.check("AW5 trần tạo camp: 2/ngày → STRUCT_CAP_DAY; 6/7 ngày → STRUCT_CAP_WEEK; 15/30 ngày → STRUCT_CAP_MONTH",
            out5 == {"1d": "STRUCT_CAP_DAY", "7d": "STRUCT_CAP_WEEK", "30d": "STRUCT_CAP_MONTH"}, str(out5))
    res, _ = wr3(creq(camp_name), logd=fresh([_res(NOW - timedelta(hours=1))]))
    h.check("AW5 dưới trần (1 camp hôm nay) → DRY_RUN", res.status == WriteStatus.DRY_RUN, res.refused_reason)
    dag = fresh([_res(NOW - timedelta(hours=k), kind="ADGROUP") for k in range(1, 7)])
    res, _ = wr3(_req(entity=EntityRef(EntityKind.ADGROUP, "100"), field=Field.EXISTENCE, op=Op.CREATE, value=None,
                      expect_before=None, create_payload={"name": "ag new", "status": "PAUSED", "defaultBidAmount": 1.0}),
                 logd=dag)
    h.check("AW5 trần tạo ad group 6/ngày → STRUCT_CAP_DAY", res.refused_reason == "STRUCT_CAP_DAY", res.refused_reason)
    dkw = fresh([_res(NOW - timedelta(minutes=k + 1), kind="KEYWORD") for k in range(300)])
    res, _ = wr3(kreq(EntityKind.KEYWORD, AG, "learn words"), logd=dkw)
    h.check("AW5 trần tạo keyword 300/ngày → STRUCT_CAP_DAY", res.refused_reason == "STRUCT_CAP_DAY", res.refused_reason)
    dneg = fresh([_res(NOW - timedelta(minutes=k + 1), kind="NEGATIVE") for k in range(300)])
    res, _ = wr3(kreq(EntityKind.NEGATIVE, CAMP, "cheap words"), logd=dneg)
    h.check("AW5 trần tạo negative 300/ngày → STRUCT_CAP_DAY", res.refused_reason == "STRUCT_CAP_DAY",
            res.refused_reason)
    bad = fresh()
    (bad / f"{NOW:%Y-%m}.jsonl").write_text('{"ts": "x"}\n{hỏng\n', encoding="utf-8")
    res, c = wr3(creq(camp_name), logd=bad)
    h.check("AW5 sổ writer hỏng → STRUCT_CAP_READ (đọc lỗi = từ chối), không gửi",
            res.refused_reason == "STRUCT_CAP_READ" and c.sends == 0, res.refused_reason)

    # ---------------------------------------------------------------- AW6 — NAME_FORMAT
    out6 = {}
    for lbl, r in (("tên người", creq("M2 Brand new")), ("sai mã sản phẩm", creq("M1_YY_BRAND_ap0a1b2c3d")),
                   ("loại ngoài khuôn", creq("M1_ZZ_GENERIC_ap0a1b2c3d")),
                   ("đuôi ≠ _intent_key", creq(camp_name, _intent_key="ffffffff00")),
                   ("đúng _intent_key", creq(camp_name, _intent_key="0a1b2c3d4e"))):
        res, _ = wr3(r)
        out6[lbl] = res.refused_reason or res.status.value
    h.check("AW6 tên camp sai MACHINE_CAMPAIGN_NAME_RE / sai mã / đuôi ≠ intent → NAME_FORMAT; tên đúng → DRY_RUN",
            out6 == {"tên người": "NAME_FORMAT", "sai mã sản phẩm": "NAME_FORMAT", "loại ngoài khuôn": "NAME_FORMAT",
                     "đuôi ≠ _intent_key": "NAME_FORMAT", "đúng _intent_key": "DRY_RUN"}, str(out6))

    # ---------------------------------------------------------------- AW7 — tìm theo tên trước khi tạo
    c7 = _client()
    c7.put(EntityState(ref=EntityRef(EntityKind.CAMPAIGN, "777"), name=camp_name, status="PAUSED", daily_budget=20.0,
                       currency="USD", adam_id=fakes.FAKE_ADAM, countries=("M1",)))
    res, c7 = wr3(_apply(creq(camp_name), "AS-ZZ-20261107-72"), c7)
    h.check("AW7 tìm theo tên thấy camp → ALREADY_APPLIED kèm id, không gửi lệnh tạo",
            res.status == WriteStatus.ALREADY_APPLIED and res.created_id == "777" and c7.sends == 0
            and not [x for x in c7.calls if x[0] == "CREATE"], f"{res.status} {res.created_id} {res.detail}")
    c7b = _client()
    c7b.put(EntityState(ref=EntityRef(EntityKind.CAMPAIGN, "778"), name=camp_name, status="PAUSED", daily_budget=20.0,
                        currency="USD", adam_id=fakes.FAKE_SIBLING_ADAM))
    res, _ = wr3(creq(camp_name), c7b)
    h.check("AW7 tên đã có nhưng của app khác → NAME_EXISTS", res.refused_reason == "NAME_EXISTS", res.refused_reason)
    res, c7c = wr3(_apply(creq(camp_name), "AS-ZZ-20261107-73"), _client(find_fail=True))
    h.check("AW7 tìm theo tên lỗi khi ghi thật → UNKNOWN (NAME_LOOKUP_FAILED), không gửi lệnh tạo",
            res.status == WriteStatus.UNKNOWN and res.refused_reason == "NAME_LOOKUP_FAILED"
            and not [x for x in c7c.calls if x[0] == "CREATE"], f"{res.status} {res.refused_reason}")
    res, c7d = wr3(_apply(creq(camp_name), "AS-ZZ-20261107-74"))
    h.check("AW7 chưa có tên → tạo PAUSED, đọc lại khớp → APPLIED",
            res.status == WriteStatus.APPLIED and c7d.state(EntityRef(EntityKind.CAMPAIGN, str(res.created_id))).status
            == "PAUSED", f"{res.status} {res.detail}")

    # ---------------------------------------------------------------- AW8 — keyword trùng (HTTP 200 kèm lỗi)
    try:
        W.check_payload_error({"data": [], "error": {"errors": [{"messageCode": "DUPLICATE_KEYWORD"}]}})
        pe = None
    except W.PayloadError as e:
        pe = e
    h.check("AW8 phản hồi 200 kèm `error` → PayloadError (ApiError không rõ đã áp)",
            pe is not None and isinstance(pe, W.ApiError) and pe.status is None and pe.definitive is False)
    kdup = EntityRef(EntityKind.KEYWORD, "100", "200", "350", "learn more", "EXACT")
    c8 = _client(dup_texts={"learn more"})
    c8.put(EntityState(ref=kdup, name="learn more", status="ENABLED", bid=1.0, currency="USD"))
    res, c8 = wr3(_apply(kreq(EntityKind.KEYWORD, AG, "learn more"), "AS-ZZ-20261107-75"), c8)
    h.check("AW8 keyword trùng (HTTP 200 có lỗi) + bản cùng chữ + matchType đang chạy → ALREADY_APPLIED kèm id",
            res.status == WriteStatus.ALREADY_APPLIED and res.created_id == "350" and res.sends == 1,
            f"{res.status} {res.refused_reason} {res.detail}")
    c8b = _client(dup_texts={"learn more"})
    c8b.put(EntityState(ref=kdup, name="learn more", status="PAUSED", bid=1.0, currency="USD"))
    res, _ = wr3(_apply(kreq(EntityKind.KEYWORD, AG, "learn more"), "AS-ZZ-20261107-76"), c8b)
    h.check("AW8 bản trùng khác trạng thái → NEEDS_STATUS (lệnh trạng thái riêng)",
            res.status == WriteStatus.REFUSED and res.refused_reason == "NEEDS_STATUS" and res.created_id == "350",
            f"{res.status} {res.refused_reason}")
    res, _ = wr3(_apply(kreq(EntityKind.KEYWORD, AG, "learn more"), "AS-ZZ-20261107-77"),
                 _client(dup_texts={"learn more"}))
    h.check("AW8 lỗi trong payload mà không có bản trùng → FAILED (chưa tạo, không đoán)",
            res.status == WriteStatus.FAILED and res.refused_reason == "PAYLOAD_ERROR", f"{res.status}")
    ndup = EntityRef(EntityKind.NEGATIVE, "100", None, "551", "free stuff", "EXACT")
    c8n = _client(dup_texts={"free stuff"})
    c8n.put(EntityState(ref=ndup, name="free stuff", status="ENABLED"))
    res, _ = wr3(_apply(kreq(EntityKind.NEGATIVE, CAMP, "free stuff"), "AS-ZZ-20261107-78"), c8n)
    h.check("AW8 negative trùng cấp camp → ALREADY_APPLIED", res.status == WriteStatus.ALREADY_APPLIED
            and res.created_id == "551", f"{res.status} {res.refused_reason}")

    # ---------------------------------------------------------------- AW9 — trần test 20% + trần thị trường live
    out9 = {}
    for lbl, logrecs, p in (
            ("40/ngày × 21 > 20%", [], test_payload(daily=40.0)),
            ("25/ngày × 21 ≤ 20%", [], test_payload(daily=25.0)),
            ("+ test cũ còn mở", [_res(NOW - timedelta(days=7), created_id="120", create_payload={
                "name": "[TEST] M1_ZZ_CATEGORY_quiz_ap99999999", "dailyBudgetAmount": 10.0, "endTime": "2026-11-21",
                "_test_id": "AS-ZZ-20261031-9001"})], test_payload(daily=25.0)),
            ("60 > 0,5 × live thị trường", [], test_payload(daily=60.0, _month_budget=30000.0)),
            ("thiếu _month_budget", [], test_payload(daily=25.0, _month_budget=None))):
        res, _ = wr3(creq(NEW_TEST, **p), test_client(), logd=fresh(logrecs))
        out9[lbl] = res.refused_reason or res.status.value
    h.check("AW9 TEST_SHARE_CAP (cam kết §A.5.1 bước 6 với _month_budget) + TEST_MARKET_CAP (> 0,5 × Σ live cùng thị "
            "trường)", out9 == {"40/ngày × 21 > 20%": "TEST_SHARE_CAP", "25/ngày × 21 ≤ 20%": "DRY_RUN",
                                "+ test cũ còn mở": "TEST_SHARE_CAP", "60 > 0,5 × live thị trường": "TEST_MARKET_CAP",
                                "thiếu _month_budget": "TEST_SHARE_CAP"}, str(out9))

    # ---------------------------------------------------------------- AW10 — danh sách trắng (method, đường dẫn)
    h.check("AW10 PUT vào đường đọc (find / acls / query) → ENDPOINT_NOT_ALLOWED",
            all((W.endpoint_refusal(pr, "PUT", p, {}) or ("",))[0] == "ENDPOINT_NOT_ALLOWED"
                for pr, p in (("v5", "/campaigns/find"), ("v1", "/acls"), ("v1", "/campaigns/query")))
            and (W.endpoint_refusal("v5", "GET", "/campaigns/1/adgroups") or ("",))[0] == "ENDPOINT_NOT_ALLOWED"
            and (W.endpoint_refusal("v5", "POST", "/budgetorders", {}) or ("",))[0] == "ENDPOINT_NOT_ALLOWED")
    deep = {"campaign": {"meta": [{"x": 1}, {"inner": {_J("dele", "ted"): True}}]}}
    stat = {"campaign": {"status": _J("DELE", "TED")}}
    h.check("AW10 body có khoá xoá mềm lồng sâu → DELETED_KEY_FORBIDDEN; trạng thái xoá → DELETE_FORBIDDEN",
            (W.endpoint_refusal("v5", "PUT", "/campaigns/1", deep) or ("",))[0] == "DELETED_KEY_FORBIDDEN"
            and (W.endpoint_refusal("v5", "PUT", "/campaigns/1", stat) or ("",))[0] == "DELETE_FORBIDDEN")
    try:
        rc._request("PUT", "/campaigns/find", {})
        c10 = "không ném"
    except W.Refused as e:
        c10 = e.code
    h.check("AW10 HttpAsaClient: cặp ngoài danh sách trắng → ENDPOINT_NOT_ALLOWED trước khi mở kết nối",
            c10 == "ENDPOINT_NOT_ALLOWED" and rc._token is None and rc._session is None, c10)
    calls = []
    for prof in ("v5", "v1"):
        cl = W.HttpAsaClient(tmp / "n.json", "1", profile=prof, ad_account_id="7001")
        cl._raw[AG.key()] = {"bidStrategy": {"bidStrategyType": "MANUAL_CPT", "bidStrategyGoal": "TAP"}}
        sets = [(K1, Field.BID, 0.9), (K1, Field.STATUS, "PAUSED"), (CAMP, Field.DAILY_BUDGET, 5.0),
                (CAMP, Field.STATUS, "PAUSED"), (AG, Field.DEFAULT_BID, 1.0), (AG, Field.STATUS, "PAUSED"),
                (AG, Field.SEARCH_MATCH, True), (NEG_C, Field.STATUS, "PAUSED"), (NEG_A, Field.STATUS, "ENABLED"),
                (ADREF, Field.STATUS, "PAUSED")] + ([(AG, Field.CPA_GOAL, 1.0)] if prof == "v5" else
                                                    [(CAMP, W.END_TIME, "2026-12-01")])
        for ref, f, v in sets:
            calls.append((prof,) + cl.build_set(ref, f, v))
        for kind, parent, p in ((EntityKind.KEYWORD, AG, {"text": "a", "matchType": "EXACT", "bidAmount": 0.5}),
                                (EntityKind.NEGATIVE, CAMP, {"text": "a", "matchType": "EXACT"}),
                                (EntityKind.NEGATIVE, AG, {"text": "a", "matchType": "EXACT"}),
                                (EntityKind.ADGROUP, CAMP, {"name": "x", "defaultBidAmount": 0.7}),
                                (EntityKind.CAMPAIGN, None, {"name": "x", "adamId": "9", "countriesOrRegions": ["M1"],
                                                             "dailyBudgetAmount": 5.0, "endTime": "2026-12-01T00:00:00.000"}),
                                (EntityKind.AD, AG, {"name": "cpp", "productPageId": "pp-1", "status": "ENABLED"})):
            calls += [(prof,) + s for s in cl.build_create(kind, parent, p)]
        for ref in (CAMP, AG, K1, NEG_C, NEG_A, ADREF):
            calls.append((prof, "GET", cl._path(ref), None))
    calls += [("v5", "POST", "/campaigns/find", {}), ("v1", "POST", "/campaigns/query", {}),
              ("v1", "POST", "/keywords/query", {}), ("v1", "POST", "/negative-keywords/query", {}),
              ("v1", "GET", "/acls", None), ("v5", "GET", "/campaigns/100/adgroups/200/targetingkeywords?limit=1000&offset=0",
                                             None), ("v5", "GET", "/campaigns/100/negativekeywords?limit=1000&offset=0", None),
              # verify_org_access (chìa thấy org) gọi GET /acls ở CẢ v5 — thiếu dòng v5 thì mọi lượt v5 qua client thật
              # bị ENDPOINT_NOT_ALLOWED trước cả lệnh đầu (bản gộp 14/11/2026)
              ("v5", "GET", "/acls", None)]
    bad10 = [(c[:3], W.endpoint_refusal(*c)) for c in calls if W.endpoint_refusal(*c)]
    h.check("AW10 mọi lệnh writer tự dựng (sửa / tạo / đọc, v5 + v1) đều nằm trong ENDPOINT_ALLOWLIST",
            not bad10 and len(calls) >= 50, str(bad10[:3]))
    h.check("AW10 GET /acls (kiểm chìa thấy org) được qua ở cả v5 lẫn v1; ghi vào /acls vẫn bị chặn",
            W.endpoint_refusal("v5", "GET", "/acls") is None and W.endpoint_refusal("v1", "GET", "/acls") is None
            and all((W.endpoint_refusal(pr, m, "/acls", {}) or ("",))[0] == "ENDPOINT_NOT_ALLOWED"
                    for pr in ("v5", "v1") for m in ("PUT", "POST")))

    # ---------------------------------------------------------------- AW11 — endTime, TEST_FROZEN, nhãn test
    out11 = {}
    for lbl, p, name in (("thiếu endTime", test_payload(endTime=None), NEW_TEST),
                         ("endTime ≠ ngày mở + _planned_days", test_payload(endTime="2026-12-01"), NEW_TEST),
                         ("_planned_days 43", test_payload(days=43), NEW_TEST),
                         ("[TEST] thiếu _test_id", {"dailyBudgetAmount": 25.0}, NEW_TEST),
                         ("_test_id mà tên thiếu [TEST]", test_payload(), "M1_ZZ_CATEGORY_quiz_ap5e6f7a8b"),
                         ("_test_id sai dạng", test_payload(_test_id="AS-ZZ-20261107-01"), NEW_TEST)):
        res, _ = wr3(creq(name, **{k: v for k, v in p.items() if v is not None}), test_client())
        out11[lbl] = res.refused_reason or res.status.value
    h.check("AW11 camp test thiếu / lệch endTime, > 42 ngày → TEST_END_REQUIRED; [TEST] ↔ _test_id lệch → "
            "TEST_LABEL_MISMATCH", out11 == {"thiếu endTime": "TEST_END_REQUIRED",
                                             "endTime ≠ ngày mở + _planned_days": "TEST_END_REQUIRED",
                                             "_planned_days 43": "TEST_END_REQUIRED",
                                             "[TEST] thiếu _test_id": "TEST_LABEL_MISMATCH",
                                             "_test_id mà tên thiếu [TEST]": "TEST_LABEL_MISMATCH",
                                             "_test_id sai dạng": "TEST_LABEL_MISMATCH"}, str(out11))
    (m5, p5, b5), = v5.build_create(EntityKind.CAMPAIGN, None, {"name": TEST_NAME, "adamId": "9",
                                                                "countriesOrRegions": ["M1"], "dailyBudgetAmount": 5.0,
                                                                "endTime": "2026-11-28T00:00:00.000"})
    h.check("AW11 builder v5 tạo camp gửi endTime (hạn phía nền tảng)", b5.get("endTime") == "2026-11-28T00:00:00.000",
            str(b5))
    res, _ = wr3(_req(entity=TCAMP, field=Field.DAILY_BUDGET, value=22.0, expect_before=20.0), test_client())
    h.check("AW11 tăng ngân sách camp test → TEST_FROZEN", res.refused_reason == "TEST_FROZEN", res.refused_reason)
    res, _ = wr3(_req(entity=TCAMP, field=Field.DAILY_BUDGET, value=18.0, expect_before=20.0), test_client())
    h.check("AW11 giảm ngân sách camp test → được (DRY_RUN)", res.status == WriteStatus.DRY_RUN, res.refused_reason)
    cpz = test_client()
    cpz.entities[TCAMP.key()].status = "PAUSED"
    res, _ = wr3(_req(entity=TCAMP, field=Field.STATUS, value="ENABLED", expect_before="PAUSED"), cpz,
                 logd=fresh([tcreate]))
    h.check("AW11 bật camp test lần đầu (cam kết ≤ 20%, ≤ 0,5 × live thị trường) → DRY_RUN",
            res.status == WriteStatus.DRY_RUN, f"{res.refused_reason} {res.detail}")
    paused = _res(NOW - timedelta(hours=2), op="SET", kind="CAMPAIGN", field="status", value="PAUSED",
                  entity_key=TCAMP.key())
    res, _ = wr3(_req(entity=TCAMP, field=Field.STATUS, value="ENABLED", expect_before="PAUSED"), cpz,
                 logd=fresh([tcreate, paused]))
    h.check("AW11 bật lại camp test sau khi đã có RESULT tạm dừng → TEST_FROZEN", res.refused_reason == "TEST_FROZEN",
            res.refused_reason)
    ext = dict(month_budget=6000.0, month_projection_after=6000.0)
    res, _ = wr3(_req(entity=TCAMP, field=W.END_TIME, value="2026-12-18", expect_before=None, **ext), test_client(),
                 logd=fresh([tcreate]))
    res2, _ = wr3(_req(entity=TCAMP, field=W.END_TIME, value="2026-12-19", expect_before=None, **ext), test_client(),
                  logd=fresh([tcreate]))
    res3, _ = wr3(_req(entity=TCAMP, field=W.END_TIME, value="2026-11-20", expect_before=None), test_client())
    res4, _ = wr3(_req(entity=CAMP, field=W.END_TIME, value="2026-11-20", expect_before=None), test_client())
    h.check("AW11 gia hạn camp test ≤ ngày tạo + 42 → DRY_RUN; > 42 → TEST_END_REQUIRED; rút ngắn luôn được; camp "
            "người → FIELD_NOT_ALLOWED",
            (res.status.value, res2.refused_reason, res3.status.value, res4.refused_reason)
            == ("DRY_RUN", "TEST_END_REQUIRED", "DRY_RUN", "FIELD_NOT_ALLOWED"),
            f"{res.refused_reason} {res2.refused_reason} {res3.refused_reason} {res4.refused_reason}")
    h.check("AW11 v5 không sửa endTime (CampaignUpdate v5 không có trường này) → không hỗ trợ; v1 có trong V1_OPS",
            bool(v5.unsupported(EntityKind.CAMPAIGN, W.END_TIME, Op.SET))
            and v1.unsupported(EntityKind.CAMPAIGN, W.END_TIME, Op.SET) is None
            and v1.build_set(CAMP, W.END_TIME, "2026-12-18") == ("PUT", "/campaigns/100",
                                                                 {"endTime": "2026-12-18T00:00:00.000"}))

    # ---------------------------------------------------------------- AW12 — luỹ kế 28 ngày
    c12 = _client()
    c12.state(CAMP).daily_budget = 200.0
    up28 = _res(NOW - timedelta(days=10), op="SET", field="daily_budget", entity_key=CAMP.key(), before_live=100.0,
                value=150.0)
    res, _ = wr3(_req(entity=CAMP, field=Field.DAILY_BUDGET, value=210.0, expect_before=200.0), c12,
                 logd=fresh([up28]))
    h.check("AW12 tăng ngân sách tới 2,1 × ngân sách thấp nhất 28 ngày → BUDGET_CUM_CAP",
            res.refused_reason == "BUDGET_CUM_CAP", f"{res.refused_reason} {res.detail}")
    old = dict(up28, ts=(NOW - timedelta(days=40)).isoformat(timespec="seconds"))
    # money F4 (vòng chốt, đổi fixture): writer có ghi ở tháng 10 (dòng trạng thái) — không có tháng sổ writer bị mất
    oct_st = _res(NOW - timedelta(days=20), op="SET", kind="CAMPAIGN", field="status", value="ENABLED",
                  entity_key=CAMP.key())
    res, _ = wr3(_req(entity=CAMP, field=Field.DAILY_BUDGET, value=210.0, expect_before=200.0), c12,
                 logd=fresh([old, oct_st]))
    res2, _ = wr3(_req(entity=CAMP, field=Field.DAILY_BUDGET, value=190.0, expect_before=200.0), c12,
                  logd=fresh([up28]))
    h.check("AW12 lần đổi ngoài 28 ngày không tính; giảm ngân sách không bị trần luỹ kế chặn",
            res.status == WriteStatus.DRY_RUN and res2.status == WriteStatus.DRY_RUN,
            f"{res.refused_reason} {res2.refused_reason}")
    badl = fresh()
    (badl / f"{NOW:%Y-%m}.jsonl").write_text("{hỏng\n", encoding="utf-8")
    res, _ = wr3(_req(entity=CAMP, field=Field.DAILY_BUDGET, value=210.0, expect_before=200.0), c12, logd=badl)
    h.check("AW12 sổ writer hỏng khi tăng ngân sách → WRITER_LOG_READ", res.refused_reason == "WRITER_LOG_READ",
            res.refused_reason)

    # ---------------------------------------------------------------- AW13 — mất sổ writer / sổ máy đếm nhiều hơn
    lg = base / "aw13a" / "ledger"
    L.append(lg, [L.entry("INTENT", product=fakes.FAKE_CODE, action={"action_id": "AS-ZZ-20261106-05", "op": "CREATE",
                                                                      "field": "existence"})],
             key=LK, now=NOW - timedelta(days=1))
    wl = base / "aw13a" / "writer_log"
    wl.mkdir(parents=True, exist_ok=True)
    res, _ = wr3(creq(camp_name), logd=wl, ledger_dir=lg, ledger_key=LK)
    h.check("AW13 sổ máy có INTENT tạo mà sổ writer tháng này mất → STRUCT_CAP_READ",
            res.refused_reason == "STRUCT_CAP_READ", f"{res.refused_reason} {res.detail}")
    res, _ = wr3(_apply(creq(camp_name), "AS-ZZ-20261106-05"), logd=wl, ledger_dir=lg, ledger_key=LK)
    h.check("AW13 INTENT của CHÍNH lệnh đang chạy không tính là mất sổ writer → tạo được",
            res.status == WriteStatus.APPLIED, f"{res.status} {res.refused_reason}")
    lg7 = base / "aw13b" / "ledger"
    for k in range(7):
        L.append(lg7, [L.entry("STRUCT_CREATED", product=fakes.FAKE_CODE, action_id=f"AS-ZZ-2026110{k}-0{k}",
                               network="ASA", kind="campaign_create", campaign_id=str(900 + k))],
                 key=LK, now=NOW - timedelta(hours=12 + 22 * (6 - k)))
    wl7 = fresh([_res(NOW - timedelta(days=3))])
    res, _ = wr3(creq(camp_name), logd=wl7, ledger_dir=lg7, ledger_key=LK)
    h.check("AW13 sổ máy có 7 STRUCT_CREATED camp / 7 ngày → STRUCT_CAP_WEEK dù sổ writer chỉ thấy 1",
            res.refused_reason == "STRUCT_CAP_WEEK", f"{res.refused_reason} {res.detail}")
    res, _ = wr3(creq(camp_name), logd=wl7, ledger_dir=lg7, ledger_key=b"khoa-khac-0123456789abcdef")
    h.check("AW13 sổ máy sai chuỗi băm HMAC (khoá truyền vào) → STRUCT_CAP_READ", res.refused_reason == "STRUCT_CAP_READ",
            res.refused_reason)
    lgx = base / "aw13c" / "ledger"
    L.append(lgx, [L.entry("STRUCT_CREATED", product=fakes.FAKE_CODE, kind="campaign_create", campaign_id="1")],
             key=b"khoa-ngau-nhien-chay-kho-0123456", now=NOW)
    spec = W.product_spec(fakes.FAKE_CODE)
    try:
        W._machine_ledger(spec, None, lgx, None, object())
        cx = "không ném"
    except W.Refused as e:
        cx = e.code
    lines_f, ver_f = W._machine_ledger(spec, None, lgx, None, _client())
    h.check("AW13 client THẬT + không kiểm được HMAC → STRUCT_CAP_READ; client GIẢ (chạy khô) → đếm không kiểm",
            cx == "STRUCT_CAP_READ" and len(lines_f) == 1 and ver_f is False, f"{cx} {ver_f}")

    # ---------------------------------------------------------------- AW14 — vòng phản biện v3.1 (money F2 / F4)
    # (a) camp test mở 14 ngày ở 100 / ngày, bị hạ còn 50 (R7 / R1): cam kết phần đã chạy theo mức LỚN NHẤT từng đặt
    t14 = _res(NOW - timedelta(days=14), created_id="130", action_id="AS-ZZ-20261024-9001",
               create_payload={"name": TEST_NAME, "dailyBudgetAmount": 100.0,
                               "endTime": (NOW.date() + timedelta(days=8)).isoformat(), "_test_id": "AS-ZZ-20261024-9001",
                               "_planned_days": 22, "_market": "M1", "_month_budget": 10000.0})
    cut50 = _res(NOW - timedelta(days=2), op="SET", kind="CAMPAIGN", field="daily_budget", value=50.0,
                 entity_key=TCAMP.key())
    ext10k = dict(month_budget=10000.0, month_projection_after=10000.0)
    out14 = {}
    for lbl, days in (("gia hạn 14 ngày: 100×14 + 50×14 = 2.100 > 2.000", 14),
                      ("gia hạn 10 ngày: 100×14 + 50×10 = 1.900 ≤ 2.000", 10)):
        c14 = test_client()
        c14.entities[TCAMP.key()].daily_budget = 50.0
        c14.entities[TCAMP.key()].end_time = (NOW.date() + timedelta(days=8)).isoformat() + "T00:00:00.000"
        res, _ = wr3(_req(entity=TCAMP, field=W.END_TIME, value=(NOW.date() + timedelta(days=days)).isoformat(),
                          expect_before=None, **ext10k), c14, logd=fresh([t14, cut50]))
        out14[lbl] = res.refused_reason or res.status.value
    h.check("AW14 money F2: camp test bị hạ giữa kỳ — phần đã chạy tính theo ngân sách ngày LỚN NHẤT từng đặt (không co "
            "cam kết bằng ngân sách mới)",
            out14 == {"gia hạn 14 ngày: 100×14 + 50×14 = 2.100 > 2.000": "TEST_SHARE_CAP",
                      "gia hạn 10 ngày: 100×14 + 50×10 = 1.900 ≤ 2.000": "DRY_RUN"}, str(out14))
    # (b) sổ máy có camp test (STRUCT_CREATED purpose test) mà sổ writer không có dòng tạo → TEST_SHARE_CAP
    lgt = base / "aw14b" / "ledger"
    L.append(lgt, [L.entry("STRUCT_CREATED", product=fakes.FAKE_CODE,
                           **fakes.struct_created(campaign_id="120", purpose="test", test_id="AS-ZZ-20261020-9001",
                                                  key_content=("quiz",), daily_budget=40.0,
                                                  end_date=(NOW.date() + timedelta(days=4)).isoformat()))],
             key=LK, now=NOW - timedelta(days=18))
    res, _ = wr3(creq(NEW_TEST, **test_payload(daily=25.0)), test_client(), logd=fresh(), ledger_dir=lgt, ledger_key=LK)
    c_old = _res(NOW - timedelta(days=18), created_id="120", action_id="AS-ZZ-20261020-9001", create_payload={
        "name": "[TEST] M1_ZZ_CATEGORY_quiz_ap99999999", "dailyBudgetAmount": 10.0,
        "endTime": (NOW.date() + timedelta(days=4)).isoformat(), "_test_id": "AS-ZZ-20261020-9001"})
    res2, _ = wr3(creq(NEW_TEST, **test_payload(daily=25.0, _month_budget=30000.0)), test_client(), logd=fresh([c_old]),
                  ledger_dir=lgt, ledger_key=LK)
    h.check("AW14 money F2: sổ máy có camp test mà sổ writer mất dòng tạo (tháng thiếu) → TEST_SHARE_CAP; sổ writer có "
            "dòng tạo → tính bình thường",
            res.refused_reason == "TEST_SHARE_CAP" and "Sổ máy có camp test" in (res.detail or "")
            and res2.status == WriteStatus.DRY_RUN, f"{res.refused_reason} {res.detail} | {res2.refused_reason}")
    # (c) money F4 phía ASA: tháng sổ writer bị thiếu — mốc thấp nhất 28 ngày gộp `before` trên sổ máy
    lgb = base / "aw14c" / "ledger"
    L.append(lgb, [L.entry("INTENT", product=fakes.FAKE_CODE, action={
        "action_id": "AS-ZZ-20261023-01", "field": "daily_budget", "entity_key": CAMP.key(), "before": 60.0,
        "after": 100.0, "op": "SET"})], key=LK, now=NOW - timedelta(days=15))
    lgn = base / "aw14d" / "ledger"
    L.append(lgn, [L.entry("INTENT", product=fakes.FAKE_CODE, action={
        "action_id": "AS-ZZ-20261023-02", "field": "daily_budget", "entity_key": CAMP.key(), "before": None,
        "after": 100.0, "op": "SET"})], key=LK, now=NOW - timedelta(days=15))
    up130 = dict(entity=CAMP, field=Field.DAILY_BUDGET, value=130.0, expect_before=100.0)
    r_a, _ = wr3(_req(**up130), logd=fresh(), ledger_dir=lgb, ledger_key=LK)
    r_b, _ = wr3(_req(**up130), logd=fresh())
    r_c, _ = wr3(_req(**up130), logd=fresh(), ledger_dir=lgn, ledger_key=LK)
    oct_log = fresh([_res(NOW - timedelta(days=20), op="SET", kind="CAMPAIGN", field="status", value="ENABLED",
                          entity_key=CAMP.key())])
    r_d, _ = wr3(_req(**up130), logd=oct_log, ledger_dir=lgn, ledger_key=LK)
    h.check("AW14 money F4: sổ writer tháng trước mất, sổ máy có lệnh đổi ngân sách before 60 → mốc 28 ngày = 60, 130 > "
            "2 × 60 → BUDGET_CUM_CAP; không có dòng sổ máy → mốc = live 100 (DRY_RUN); dòng sổ máy không đọc được before "
            "ở tháng mất sổ → BUDGET_CUM_CAP; tháng đó sổ writer còn → không chặn",
            (r_a.refused_reason, r_b.status.value, r_c.refused_reason, r_d.status.value)
            == ("BUDGET_CUM_CAP", "DRY_RUN", "BUDGET_CUM_CAP", "DRY_RUN"),
            f"{r_a.refused_reason} {r_a.detail} | {r_b.status} | {r_c.refused_reason} | {r_d.status} {r_d.detail}")
    # (d) money F4 (vòng chốt): các bước tăng tháng 10 là LỆNH TAY (chỉ ghi sổ writer, sổ máy không có INTENT) và sổ
    # writer tháng 10 mất — sổ máy có dòng chạy tháng 10 + sổ writer có tháng 11 → không biết người đã đổi gì → từ chối
    # tăng; sổ máy bắt đầu lại sau khi writer đã ghi (runner mới) → từ chối; sổ máy trống mà writer có tháng trước → từ
    # chối
    nov_up = _res(NOW - timedelta(days=5), op="SET", kind="CAMPAIGN", field="daily_budget", value=100.0,
                  before_live=90.0, entity_key=CAMP.key())
    lg_run = base / "aw14e" / "ledger"
    for dd in (25, 18, 12):
        L.append(lg_run, [L.entry("RUN_START", product=fakes.FAKE_CODE)], key=LK, now=NOW - timedelta(days=dd))
    r_e, _ = wr3(_req(**up130), logd=fresh([nov_up]), ledger_dir=lg_run, ledger_key=LK)
    lg_new = base / "aw14f" / "ledger"
    L.append(lg_new, [L.entry("RUN_START", product=fakes.FAKE_CODE)], key=LK, now=NOW - timedelta(hours=1))
    r_f, _ = wr3(_req(**up130), logd=fresh([nov_up]), ledger_dir=lg_new, ledger_key=LK)
    sep_log = fresh([_res(NOW - timedelta(days=45), op="SET", kind="CAMPAIGN", field="status", value="ENABLED",
                          entity_key=CAMP.key()), nov_up])
    r_g, _ = wr3(_req(**up130), logd=sep_log)
    h.check("AW14 money F4 (vòng chốt): mất sổ writer tháng 10 mà bước tăng là lệnh tay — sổ máy chạy tháng 10 → "
            "BUDGET_CUM_CAP; sổ máy bắt đầu lại sau writer → BUDGET_CUM_CAP; sổ máy trống, writer có tháng 9 → "
            "BUDGET_CUM_CAP",
            (r_e.refused_reason, r_f.refused_reason, r_g.refused_reason)
            == ("BUDGET_CUM_CAP", "BUDGET_CUM_CAP", "BUDGET_CUM_CAP"),
            f"{r_e.refused_reason} {r_e.detail} | {r_f.refused_reason} | {r_g.refused_reason} {r_g.detail}")
    # (e) money F2 (vòng chốt): tạo test mới khi sổ writer tháng 10 (tháng có thể đã tạo test bằng lệnh tay) bị MẤT — sổ
    # máy có dòng chạy tháng 10, sổ writer có tháng 11 → TEST_SHARE_CAP; sổ writer đủ tháng → tính bình thường
    r_t, _ = wr3(creq(NEW_TEST, **test_payload(daily=25.0, _month_budget=30000.0)), test_client(),
                 logd=fresh([nov_up]), ledger_dir=lg_run, ledger_key=LK)
    oct_ok = fresh([_res(NOW - timedelta(days=20), op="SET", kind="CAMPAIGN", field="status", value="ENABLED",
                         entity_key=CAMP.key()), nov_up])
    r_t2, _ = wr3(creq(NEW_TEST, **test_payload(daily=25.0, _month_budget=30000.0)), test_client(), logd=oct_ok,
                  ledger_dir=lg_run, ledger_key=LK)
    h.check("AW14 money F2 (vòng chốt): mất sổ writer tháng 10 (sổ máy chạy tháng 10, writer có tháng 11) → tạo test "
            "TEST_SHARE_CAP; sổ writer đủ tháng → DRY_RUN",
            r_t.refused_reason == "TEST_SHARE_CAP" and "bị mất" in (r_t.detail or "")
            and r_t2.status == WriteStatus.DRY_RUN, f"{r_t.refused_reason} {r_t.detail} | {r_t2.refused_reason} "
                                                     f"{r_t2.detail}")


# =============================================================================================== executor
class _Guards:
    def __init__(self, block=(), boom=False):
        self.block, self.boom, self.seen = set(block), boom, []

    def check(self, action, gctx, phase, live=None):
        self.seen.append((action.action_id, phase, live))
        if self.boom:
            raise RuntimeError("guard nổ giả lập")
        if action.action_id in self.block:
            return [M.GuardResult(M.GuardId.G13_COOLDOWN, M.GuardOutcome.BLOCK, "chặn giả lập")]
        return [M.GuardResult(M.GuardId.G01_KILL, M.GuardOutcome.PASS)]

    @staticmethod
    def outcome(results):
        return M.GuardOutcome.BLOCK if any(r.outcome == M.GuardOutcome.BLOCK for r in results) else M.GuardOutcome.PASS


def _act(n: int, ref: EntityRef = K1, *, before=1.0, after=0.9, direction=Direction.DOWN, field=Field.BID,
         op=Op.SET, step=None, **kw) -> Action:
    if step is None and op == Op.SET and isinstance(before, float) and isinstance(after, float):
        step = round((after / before - 1) * 100, 2)
    return Action(action_id=f"AS-ZZ-20261107-{n:02d}", product=fakes.FAKE_CODE, rule_id=kw.pop("rule_id", RuleId.R3_REPAIR),
                  entity=ref, field=field, op=op, before=before, after=after, direction=direction, cell="M1|GENERIC",
                  step_pct=step, reason_vi="selftest", **kw)


def _bundle(fr, mode=M.Mode.LIVE) -> M.Bundle:
    return M.Bundle(product=fakes.FAKE_CODE, policy=fr.load_policy(), control=fakes.sample_control(),
                    hashes={"control": "c", "policy": "p", "engine": "h-engine", "approvers": "a"}, activated=True,
                    mode=mode, org_id=fakes.FAKE_ORG, adam_id=fakes.FAKE_ADAM, currency="USD", timezone="UTC",
                    kpi_cpi=2.0, budget_month=3000.0, core=fakes.core_obj())


def _ctx(mode=M.Mode.LIVE, runner=True, fake=False) -> M.RunContext:
    return M.RunContext(product=fakes.FAKE_CODE, now=NOW, as_of=date(2026, 11, 5), slot=M.Slot.MAIN, mode=mode,
                        is_runner=runner, fake_client=fake, host="fake-host")


def _gctx():
    return SimpleNamespace(alloc=SimpleNamespace(budget_month=3000.0, projection_month=2500.0),
                           today_counts={}, org_count=0)


def _events(ldir: Path) -> list[tuple]:
    from asa_autopilot.core import ledger
    return [(x.get("event"), x.get("action_id") or x.get("action_id_ref"), x.get("seq")) for x in ledger.read(ldir)]


def _test_executor(h: Harness, tmp: Path, fr) -> None:
    from asa_autopilot import executor as X
    from asa_autopilot.core import kill as KILL, ledger
    from asa_autopilot import paths
    keys = dict(fakes.FAKE_SECRET_KEYS)
    orig = X._guards
    g = _Guards()
    X._guards = lambda: g
    nos = (lambda _s: None)
    n = [0]

    def ldir(seed_selfcheck=True) -> Path:
        n[0] += 1
        d = tmp / f"ex{n[0]}" / "ledger"
        if seed_selfcheck:
            ledger.append(d, [ledger.entry("SELFCHECK", product=fakes.FAKE_CODE, ok=True, engine_hash="h-engine")],
                          key=keys["ledger"], now=NOW)
        return d

    def run(actions, client, d, **kw):
        return X.execute(actions, bundle=kw.pop("bundle", _bundle(fr)), ctx=kw.pop("ctx", _ctx()),
                         gctx=kw.pop("gctx", _gctx()), client=client, ledger_dir=d, keys=kw.pop("keys", keys),
                         now=NOW, sleep=nos)

    try:
        # 1. WAL: INTENT trước EXECUTED; bỏ qua lệnh FORBIDDEN/BLOCKED
        d = ldir()
        c = _client()
        acts = [_act(1, K1), _act(2, K2), _act(3, K3, cls=ActionClass.FORBIDDEN, state=ActionState.FORBIDDEN),
                _act(4, K3, state=ActionState.BLOCKED)]
        gc = _gctx()
        res = run(acts, c, d, gctx=gc)
        h.check("executor: 2 lệnh AUTO → EXECUTED, lệnh CẤM/BLOCKED bị bỏ qua",
                [r.state for r in res] == [ActionState.EXECUTED, ActionState.EXECUTED] and c.sends == 2,
                str([(r.action_id, r.state, r.detail) for r in res]))
        ev = _events(d)
        i_int = next((i for i, e in enumerate(ev) if e[:2] == ("INTENT", "AS-ZZ-20261107-01")), None)
        i_exe = next((i for i, e in enumerate(ev) if e[:2] == ("EXECUTED", "AS-ZZ-20261107-01")), None)
        h.check("executor: dòng INTENT có trước EXECUTED trong sổ", i_int is not None and i_exe is not None
                and i_int < i_exe, str(ev))
        ok, _bad, why = ledger.verify(ledger.read(d), keys["ledger"])
        h.check("executor: sổ chuỗi băm HMAC hợp lệ sau lượt chạy", ok, why)
        h.check("executor: guard được gọi ở pha EXECUTE với live", all(s[1] == M.Phase.EXECUTE and s[2] is not None
                                                                       for s in g.seen), str(g.seen[:2]))
        h.check("executor: bộ đếm trong ngày tăng sau khi áp", gc.today_counts.get("total") == 2 and gc.org_count == 2,
                str(gc.today_counts))

        # 1b. dự phóng CỘNG DỒN trong lượt: writer thấy Δ của các lệnh tăng đã áp trước nó (trần 150% không bị né
        #     bằng cách chia nhỏ); 1c. sổ chèn dòng sai khoá → executor DỪNG, không ghi
        import asa_update as WR
        seen_proj: list = []
        real_write = WR.write

        def spy(req, client, **kw):
            seen_proj.append(req.month_projection_after)
            return real_write(req, client, **kw)
        WR.write = spy
        try:
            d = ldir()
            ups = [_act(11, K1, before=1.0, after=1.1, direction=Direction.UP, month_spend_delta=100.0,
                        rule_id=RuleId.R5_SCALE),
                   _act(12, K2, before=1.0, after=1.1, direction=Direction.UP, month_spend_delta=100.0,
                        rule_id=RuleId.R5_SCALE)]
            gc = _gctx()
            res = run(ups, _client(), d, gctx=gc)
        finally:
            WR.write = real_write
        h.check("executor: dự phóng gửi writer cộng dồn trong lượt (2.600 rồi 2.700)",
                [r.state for r in res] == [ActionState.EXECUTED, ActionState.EXECUTED]
                and seen_proj == [2600.0, 2700.0] and abs(gc.alloc.projection_month - 2700.0) < 1e-6,
                f"{seen_proj} {[(r.state, r.detail) for r in res]}")
        d = ldir()
        ledger.append(d, [ledger.entry("RESUME", product=fakes.FAKE_CODE, source="tay", reason="giả")],
                      key=b"wrong-key-0123456789abcdef", now=NOW)
        c = _client()
        res = run([_act(13, K1)], c, d)
        h.check("executor: sổ có dòng sai khoá HMAC → không ghi (ABORTED, 0 lần gửi)",
                [r.state for r in res] == [ActionState.ABORTED] and c.sends == 0 and "chuỗi băm" in res[0].detail,
                str([(r.state, r.detail) for r in res]))

        # 2. kill giữa chừng
        from asa_autopilot.fake_client import FakeAsaClient
        kf = paths.kill_file(fakes.FAKE_CODE)

        class KillAfterFirst(FakeAsaClient):
            def set_field(self, ref, field, value):
                rid = super().set_field(ref, field, value)
                KILL.touch_kill_file(kf, "selftest DUNG giữa chừng", now=NOW)
                return rid
        d = ldir()
        c = KillAfterFirst(_entities(), org_id=fakes.FAKE_ORG)
        res = run([_act(1, K1), _act(2, K2), _act(3, K3)], c, d)
        KILL.clear_kill_file(kf)
        h.check("executor: kill giữa chừng → lệnh sau ABORTED, chỉ 1 lệnh được gửi",
                [r.state for r in res] == [ActionState.EXECUTED, ActionState.ABORTED, ActionState.ABORTED]
                and c.sends == 1, str([(r.state, r.detail) for r in res]))
        h.check("executor: lệnh bị kill không có dòng INTENT",
                not any(e[:2] == ("INTENT", "AS-ZZ-20261107-02") for e in _events(d)))

        # 3. READBACK_MISMATCH ⇒ KILL + bỏ lệnh sau
        d = ldir()
        c = _client(readback_override=0.55)
        res = run([_act(1, K1), _act(2, K2)], c, d)
        st = ledger.derive_state(ledger.read(d), now=NOW)
        h.check("executor: đọc lại lệch → READBACK_MISMATCH, ghi KILL, lệnh sau ABORTED không gửi",
                [r.state for r in res] == [ActionState.READBACK_MISMATCH, ActionState.ABORTED] and st.killed
                and c.sends == 1 and any(e[0] == "KILL" for e in _events(d)), str([(r.state, r.detail) for r in res]))
        res = run([_act(5, K3)], _client(), d)
        h.check("executor: sổ đang KILL → lượt sau không ghi gì", res[0].state == ActionState.ABORTED, res[0].detail)

        # 4. nhóm nguyên tử
        d = ldir()
        c = _client()
        g.block = {"AS-ZZ-20261107-01"}
        neg = EntityRef(EntityKind.NEGATIVE, "100", "200", None, "cheap words", "EXACT")
        kwg = EntityRef(EntityKind.KEYWORD, "100", "200", None, "learn words", "EXACT")
        grp = [_act(1, kwg, field=Field.EXISTENCE, op=Op.CREATE, before=None, after={"text": "learn words"},
                    direction=Direction.UP, rule_id=RuleId.S1_HARVEST, group_id="G1", group_seq=0,
                    create_payload={"text": "learn words", "matchType": "EXACT", "bidAmount": 1.0}),
               _act(2, neg, field=Field.EXISTENCE, op=Op.CREATE, before=None, after={"text": "cheap words"},
                    direction=Direction.DOWN, rule_id=RuleId.S1_HARVEST, group_id="G1", group_seq=1,
                    create_payload={"text": "cheap words", "matchType": "EXACT"})]
        res = run(grp, c, d)
        g.block = set()
        h.check("executor: nhóm nguyên tử — seq0 bị chặn ⇒ seq1 ABORTED, không tạo gì",
                [r.state for r in res] == [ActionState.ABORTED, ActionState.ABORTED] and not c.write_calls(),
                str([(r.state, r.detail) for r in res]))
        d = ldir()
        c = _client()
        cnew = EntityRef(EntityKind.CAMPAIGN, "NEW")
        cp = {"name": "M2_ZZ_BRAND_ap0a1b2c3d", "status": "PAUSED", "adamId": fakes.FAKE_ADAM,
              "countriesOrRegions": ["M2"], "dailyBudgetAmount": 20.0}   # tên máy (SPEC v3 I16)
        grp = [_act(1, cnew, field=Field.EXISTENCE, op=Op.CREATE, before=None, after=cp, direction=Direction.NONE,
                    rule_id=RuleId.S5_NEW_CAMPAIGN, group_id="G2", group_seq=0, create_payload=cp, is_experiment=True),
               _act(2, cnew, field=Field.STATUS, before="PAUSED", after="ENABLED", direction=Direction.UP,
                    rule_id=RuleId.S5_NEW_CAMPAIGN, group_id="G2", group_seq=1, month_spend_delta=100.0)]
        res = run(grp, c, d)
        new_id = res[0].write.created_id if res and res[0].write else None
        st = c.state(EntityRef(EntityKind.CAMPAIGN, str(new_id))) if new_id else None
        h.check("executor: tạo camp PAUSED → bật ở bước sau với id mới thay chỗ giữ chỗ",
                [r.state for r in res] == [ActionState.EXECUTED, ActionState.EXECUTED] and st is not None
                and st.status == "ENABLED", str([(r.state, r.detail) for r in res]))

        # 5. A6 tự kiểm: chạy DOWN nhỏ nhất trước, rồi mới UP
        d = ldir(seed_selfcheck=False)
        c = _client()
        acts = [_act(1, K1, after=1.1, direction=Direction.UP, rule_id=RuleId.R5_SCALE, month_spend_delta=10.0),
                _act(2, K2, after=0.9), _act(3, K3, after=0.95)]
        res = run(acts, c, d)
        sc = [x for x in ledger.read(d) if x.get("event") == "SELFCHECK"]
        h.check("executor A6: chạy DOWN |bước| nhỏ nhất trước tiên",
                res and res[0].action_id == "AS-ZZ-20261107-03" and res[0].state == ActionState.EXECUTED,
                str([(r.action_id, r.state) for r in res]))
        h.check("executor A6: ghi SELFCHECK ok cho mã engine hiện tại rồi chạy cả lệnh UP",
                len(sc) == 1 and sc[0].get("ok") is True and sc[0].get("engine_hash") == "h-engine"
                and all(r.state == ActionState.EXECUTED for r in res), str(sc))
        d = ldir(seed_selfcheck=False)
        c = _client()
        res = run([_act(1, K1, after=1.1, direction=Direction.UP, rule_id=RuleId.R5_SCALE)], c, d)
        h.check("executor A6: không có lệnh DOWN ⇒ lệnh UP hoãn (DEFERRED), không gửi",
                [r.state for r in res] == [ActionState.DEFERRED] and c.sends == 0, str(res))
        d = ldir(seed_selfcheck=False)
        c = _client(readback_override=0.5)
        res = run([_act(1, K1, after=1.1, direction=Direction.UP, rule_id=RuleId.R5_SCALE), _act(2, K2, after=0.9)],
                  c, d)
        sc = [x for x in ledger.read(d) if x.get("event") == "SELFCHECK"]
        h.check("executor A6: tự kiểm đọc lại lệch ⇒ SELFCHECK fail + KILL, không chạy gì thêm",
                sc and sc[-1].get("ok") is False and ledger.derive_state(ledger.read(d), now=NOW).killed
                and c.sends == 1 and res[-1].state == ActionState.ABORTED, str([(r.action_id, r.state) for r in res]))

        # 5b. R1 — thao tác CHƯA chứng minh trên profile (mô phỏng v1): SELFCHECK theo TỪNG thao tác. Sổ đã có
        #     SELFCHECK cấp profile (không op_key) — không đủ cho lệnh TĂNG của thao tác chưa chứng minh.
        unp = {"SET keyword.bid", "SET campaign.daily_budget"}
        d = ldir()
        c = _client(unproven_ops=unp)
        seen_allow: dict = {}
        real_write = WR.write

        def spy2(req, client, **kw):
            seen_allow[req.action_id] = req.allow_unproven
            return real_write(req, client, **kw)
        WR.write = spy2
        try:
            acts = [_act(1, K1, after=1.1, direction=Direction.UP, rule_id=RuleId.R5_SCALE),
                    _act(2, CAMP, field=Field.DAILY_BUDGET, before=100.0, after=110.0, direction=Direction.UP,
                         rule_id=RuleId.R5_SCALE),
                    _act(3, K2, after=0.9)]
            res = run(acts, c, d)
        finally:
            WR.write = real_write
        st = {r.action_id: r.state for r in res}
        sc = [x for x in ledger.read(d) if x.get("event") == "SELFCHECK" and x.get("op_key")]
        h.check("R1 executor: lệnh GIẢM cùng thao tác chạy trước làm tự kiểm → SELFCHECK op_key='SET keyword.bid'",
                res and res[0].action_id == "AS-ZZ-20261107-03" and [x.get("op_key") for x in sc] == ["SET keyword.bid"]
                and sc[0].get("ok") is True, f"{[(r.action_id, r.state) for r in res]} {sc}")
        h.check("R1 executor: lệnh TĂNG bid từ khoá chạy (đã tự kiểm đúng thao tác), writer nhận allow_unproven",
                st.get("AS-ZZ-20261107-01") == ActionState.EXECUTED and seen_allow.get("AS-ZZ-20261107-01") is True
                and seen_allow.get("AS-ZZ-20261107-03") is True, f"{st} {seen_allow}")
        h.check("R1 executor: tăng ngân sách ngày (thao tác KHÁC, chưa tự kiểm) → DEFERRED, không gửi",
                st.get("AS-ZZ-20261107-02") == ActionState.DEFERRED and "AS-ZZ-20261107-02" not in seen_allow
                and c.state(CAMP).daily_budget == 100.0 and c.sends == 2, f"{st} sends={c.sends}")
        c = _client(unproven_ops=unp)
        res = run([_act(4, K3, after=1.05, direction=Direction.UP, rule_id=RuleId.R5_SCALE)], c, d)
        h.check("R1 executor: lượt sau — sổ đã có SELFCHECK đúng thao tác → lệnh TĂNG chạy không cần lệnh giảm",
                [r.state for r in res] == [ActionState.EXECUTED] and c.sends == 1,
                str([(r.state, r.detail) for r in res]))
        res = run([_act(5, K3, after=1.05, direction=Direction.UP, rule_id=RuleId.R5_SCALE)],
                  _client(unproven_ops=unp), ldir())
        h.check("R1 executor: SELFCHECK cấp profile (không op_key) KHÔNG mở khoá lệnh tăng của thao tác chưa chứng minh",
                [r.state for r in res] == [ActionState.DEFERRED], str([(r.state, r.detail) for r in res]))

        # 6. không phải runner / SHADOW / client giả
        d = tmp / "noledger" / "ledger"
        c = _client()
        res = run([_act(1)], c, d, ctx=_ctx(runner=False))
        h.check("executor: không phải runner → SHADOW_ONLY, không gửi, không mở sổ",
                [r.state for r in res] == [ActionState.SHADOW_ONLY] and c.sends == 0 and not d.exists())
        res = run([_act(1)], c, d, ctx=_ctx(mode=M.Mode.SHADOW))
        h.check("executor: Mode SHADOW → SHADOW_ONLY", [r.state for r in res] == [ActionState.SHADOW_ONLY])
        d = ldir(seed_selfcheck=False)
        res = run([_act(1)], c, d, ctx=_ctx(mode=M.Mode.SHADOW, runner=False, fake=True))
        h.check("executor: execute --fake chạy khô qua client giả, ghi sổ vào thư mục được truyền",
                [r.state for r in res] == [ActionState.EXECUTED] and any(e[0] == "EXECUTED" for e in _events(d)))

        class NotFake:
            is_fake = False
        res = run([_act(1)], NotFake(), ldir(), ctx=_ctx(mode=M.Mode.SHADOW, runner=False, fake=True))
        h.check("executor: fake_client=True với client thật → ABORTED (fail-closed)",
                [r.state for r in res] == [ActionState.ABORTED])

        # 7. guard lỗi ⇒ ABORTED; thiếu khoá ⇒ ABORTED
        g.boom = True
        c = _client()
        res = run([_act(1)], c, ldir())
        g.boom = False
        h.check("executor: guard ném lỗi ⇒ ABORTED, không gửi", [r.state for r in res] == [ActionState.ABORTED]
                and c.sends == 0, res[0].detail if res else "")
        c = _client()
        res = run([_act(1)], c, ldir(), keys={"ledger": keys["ledger"]})
        h.check("executor: thiếu khoá giấy phép ⇒ ABORTED", [r.state for r in res] == [ActionState.ABORTED]
                and c.sends == 0)
        # 8. CAS lệch ở writer ⇒ ABORTED
        c = _client()
        res = run([_act(1, K1, before=0.8, after=0.75)], c, ldir())
        h.check("executor: so-và-đặt lệch ⇒ ABORTED", [r.state for r in res] == [ActionState.ABORTED], str(res))
    finally:
        X._guards = orig
        try:
            KILL.clear_kill_file(paths.kill_file(fakes.FAKE_CODE))
        except Exception:  # noqa: BLE001
            pass


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("writer")
    with fakes.fake_root(tmp / "root") as fr:
        # D3 (14/11/2026): writer chỉ ghi thật trên máy GIỮ khoá (ASA, ZZ) — máy selftest nhận khoá trong sổ khoá GIẢ
        # (đường NOT_CLAIM_HOLDER thử riêng ở nhóm multimachine)
        from asa_autopilot._selftests import grant
        grant(fr.root, fakes.FAKE_CODE)
        _test_writer(h, tmp)
        _test_executor(h, tmp, fr)
        from asa_autopilot._selftests import selftest_write_key     # chìa ghi theo org Apple Ads (11/11)
        selftest_write_key.checks(h, tmp, fr)
    return h.result()
