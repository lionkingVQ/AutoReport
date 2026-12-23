"""selftest nhóm "testing" (gói A4, SPEC v3 §D / §G.3): vòng đời test key content ASA qua testing_asa.

Đầu-cuối: thư TEST → phiếu (TEST_REQUEST + TEST_PLAN, KPI = KPI ô CATEGORY) → xác nhận DUYET <test_id> <mã> chỉ từ người
viết thư gốc → nhóm T_OPEN (camp test PAUSED có endTime, CHỈ ad group Exact, keyword Exact, bật → negative N1 ở Discovery)
→ G33 (fund_check) → chạy → chấm CI80 trên search term đã loại term BRAND → THẮNG: gia hạn + gộp keyword sang CATEGORY →
keyword gộp có hiển thị → tạm dừng camp test; không mua được volume → phiếu kết quả in share / độ phổ biến / CPP; chưa
kết luận vì ngân sách giữ → kéo dài một lần; HOAN / DUNG HOAN → tạm dừng; quỹ chung 20% (test giữ chỗ trước); win_condition
khoá mới + cũ; test đóng → S11 tạm dừng N1 sau 7 ngày; client giả không nhận lệnh xoá.
Sản phẩm giả ZZ, thị trường M1/M2, dữ kiện dựng tay (không CSV, không mạng, không ghi sổ thật)."""
from __future__ import annotations

import copy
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
NOW = datetime(2026, 11, 12, 3, 0, tzinfo=timezone.utc)
TODAY = NOW.date()
AS_OF = TODAY - timedelta(days=2)
CODE = fakes.FAKE_CODE
KEY = fakes.FAKE_SECRET_KEYS["approval"]
DAILY_COLS = ["date", "level", "entity_key", "campaign_id", "adgroup_id", "keyword_id", "keyword", "match_type",
              "market", "ctype", "impressions", "taps", "installs", "spend"]
ST_COLS = ["date", "campaign_id", "adgroup_id", "keyword_id", "keyword", "match_type", "search_term", "source",
           "market", "ctype", "impressions", "taps", "installs", "spend"]
TEST_CAMP, TEST_AG, KW1, KW2 = "800001", "800002", "800003", "800004"


def ts(d: date, h: int = 9) -> str:
    return datetime.combine(d, datetime.min.time(), tzinfo=timezone.utc).replace(hour=h).isoformat()


class TW:
    """Thế giới M1: camp CATEGORY C1 (ad group Exact A1), camp Discovery C2; tuỳ chọn camp test 800001."""

    def __init__(self) -> None:
        self.ents: dict[str, M.EntityState] = {}
        self.rows: list[dict] = []
        self.st: list[dict] = []
        self.sov: list[dict] = []
        self.camp("C1", "GENERIC", 300.0)
        self.ag("C1", "A1", "exact")
        self.camp("C2", "DISCOVERY", 100.0)
        self.ag("C2", "A2", "search match", sm=True)
        for i in range(28):
            d = AS_OF - timedelta(days=i)
            for cid, ct, sp, ins in (("C1", "GENERIC", 280.0, 560.0 + (i % 3) * 20), ("C2", "DISCOVERY", 90.0, 150.0)):
                self.rows.append(dict(date=d, level="campaign", entity_key=f"C:{cid}", campaign_id=cid, adgroup_id=None,
                                      keyword_id=None, keyword=None, match_type=None, market="M1", ctype=ct,
                                      impressions=5000, taps=1000, installs=ins, spend=sp))

    def camp(self, cid: str, ct: str, budget: float, status: str = "ENABLED", name: Optional[str] = None,
             purpose: Optional[str] = None, test_id: Optional[str] = None) -> "TW":
        r = M.EntityRef(K.CAMPAIGN, cid)
        self.ents[r.key()] = M.EntityState(r, name=name or f"M1_ZZ_{ct.title()}", status=status, daily_budget=budget,
                                           currency="USD", adam_id=fakes.FAKE_ADAM, countries=("M1",), market="M1",
                                           ctype=M.CampaignType(ct), purpose=purpose, test_id=test_id)
        return self

    def ag(self, cid: str, agid: str, name: str, sm: bool = False, status: str = "ENABLED") -> "TW":
        c = self.ents[f"C:{cid}"]
        r = M.EntityRef(K.ADGROUP, cid, agid)
        self.ents[r.key()] = M.EntityState(r, name=name, status=status, search_match=sm, market="M1", ctype=c.ctype)
        return self

    def kw(self, cid: str, agid: str, kid: str, text: str, status: str = "ENABLED", bid: float = 0.4) -> str:
        c = self.ents[f"C:{cid}"]
        r = M.EntityRef(K.KEYWORD, cid, agid, kid, text, "EXACT")
        self.ents[r.key()] = M.EntityState(r, name=text, status=status, bid=bid, market="M1", ctype=c.ctype)
        return r.key()

    def neg(self, cid: str, nid: str, text: str, status: str = "ENABLED") -> str:
        r = M.EntityRef(K.NEGATIVE, cid, None, nid, text, "EXACT")
        self.ents[r.key()] = M.EntityState(r, name=text, status=status, market="M1",
                                           ctype=self.ents[f"C:{cid}"].ctype)
        return r.key()

    def test_running(self, opened: date, daily: float, spend_x: float, cpi: float, *, until: Optional[date] = None,
                     brand_installs: float = 0.0, camp_status: str = "ENABLED", kw_status: str = "ENABLED") -> "TW":
        """Camp test 800001 (2 keyword Exact) chạy từ `opened`: chi = spend_x × ngân sách ngày, CPI `cpi` (chia đều 2
        keyword); search term gồm cả term brand 'zzapp ai' (install brand rẻ) khi brand_installs > 0."""
        self.camp(TEST_CAMP, "GENERIC", daily, status=camp_status, name="[TEST] M1_ZZ_CATEGORY_ai_ap12345678",
                  purpose="test", test_id=None)
        self.ag(TEST_CAMP, TEST_AG, "M1_ZZ_CATEGORY_ai_exact_ap12345678")
        k1 = self.kw(TEST_CAMP, TEST_AG, KW1, "ai chat", status=kw_status)
        k2 = self.kw(TEST_CAMP, TEST_AG, KW2, "ai tutor", status=kw_status)
        d = opened
        end = until or AS_OF
        while d <= end:
            sp = daily * spend_x
            ins = sp / cpi
            self.rows.append(dict(date=d, level="campaign", entity_key=f"C:{TEST_CAMP}", campaign_id=TEST_CAMP,
                                  adgroup_id=None, keyword_id=None, keyword=None, match_type=None, market="M1",
                                  ctype="GENERIC", impressions=2000, taps=400, installs=ins, spend=sp))
            for kid, key, text in ((KW1, k1, "ai chat"), (KW2, k2, "ai tutor")):
                self.rows.append(dict(date=d, level="keyword", entity_key=key, campaign_id=TEST_CAMP,
                                      adgroup_id=TEST_AG, keyword_id=kid, keyword=text, match_type="EXACT",
                                      market="M1", ctype="GENERIC", impressions=1000, taps=200, installs=ins / 2,
                                      spend=sp / 2))
                self.st.append(dict(date=d, campaign_id=TEST_CAMP, adgroup_id=TEST_AG, keyword_id=kid, keyword=text,
                                    match_type="EXACT", search_term=text, source="TARGETED", market="M1",
                                    ctype="GENERIC", impressions=1000, taps=200, installs=ins / 2, spend=sp / 2))
            d += timedelta(days=1)
        if brand_installs:
            self.st.append(dict(date=AS_OF - timedelta(days=1), campaign_id=TEST_CAMP, adgroup_id=TEST_AG,
                                keyword_id=KW1, keyword="ai chat", match_type="EXACT", search_term="zzapp ai",
                                source="TARGETED", market="M1", ctype="GENERIC", impressions=100, taps=40,
                                installs=brand_installs, spend=brand_installs * 0.05))
        return self

    def facts(self) -> M.Facts:
        return M.Facts(product=CODE, as_of=AS_OF, org_id=fakes.FAKE_ORG, adam_id=fakes.FAKE_ADAM, currency="USD",
                       entities=copy.deepcopy(self.ents), daily=pd.DataFrame(self.rows, columns=DAILY_COLS),
                       searchterms=pd.DataFrame(self.st, columns=ST_COLS),
                       sov=pd.DataFrame(self.sov, columns=["date", "market", "search_term", "popularity", "share_low",
                                                           "share_high", "share_mid"]),
                       changes=pd.DataFrame(columns=["ts", "date", "entity_type", "entity_key", "campaign_id",
                                                     "adgroup_id", "entity_id", "field", "old_value", "new_value",
                                                     "user_type", "modified_by", "is_bot"]),
                       perf=pd.DataFrame(), user_ads=pd.DataFrame(),
                       sibling_kw=pd.DataFrame(columns=["market", "keyword", "app_code", "campaign_id", "bid"]),
                       snapshot_date=AS_OF, integrity={"_ok": True})


def mk_bundle(fr: fakes.FakeRoot) -> M.Bundle:
    pol = fr.load_policy()
    merged = {**pol["_default"], "global": pol["global"]}
    ctl = fakes.sample_control_v2(campaigns=[])
    ctl["kpi_cpi_by_market"] = {"M1": 0.6, "M2": 0.6}
    return M.Bundle(product=CODE, policy=merged, control=ctl, hashes={}, activated=True, mode=M.Mode.LIVE,
                    org_id=fakes.FAKE_ORG, adam_id=fakes.FAKE_ADAM, currency="USD", timezone="UTC", kpi_cpi=0.6,
                    budget_month=30000.0, core=fakes.core_obj())


def mk_alloc(**kw: Any) -> M.Allocation:
    base = dict(month="2026-11", budget_month=30000.0, kpi_cpi=0.6, spend_mtd=3000.0, installs_mtd=6000.0,
                cpi_mtd=0.5, projection_month=20000.0, projection_pct=0.67, auto_ceiling_pct=1.2,
                approved_ceiling_pct=1.2, hard_ceiling_pct=1.5, regime=M.Regime.HOLD,
                cell_kpi={"M1|GENERIC": 0.5, "M1|DISCOVERY": 0.55, "M1|BRAND": 0.2},
                cell_marginal_cpi={}, cell_daily_cap={"M1|GENERIC": 600.0, "M1|DISCOVERY": 300.0,
                                                      "M2|GENERIC": 600.0},
                experiment_spend_mtd=0.0, experiment_cap=3000.0)
    base.update(kw)
    return M.Allocation(**base)


def led(*entries: dict, day: date = TODAY, h: int = 3) -> list[dict]:
    out = []
    for i, e in enumerate(entries):
        x = dict(e)
        x.setdefault("product", CODE)
        x.setdefault("ts", ts(day, h) if "ts" not in e else e["ts"])
        out.append(x)
    return out


def executed(a: M.Action, when: date, **ent: Any) -> dict:
    """Dòng EXECUTED (action = Action.to_json()) — thay id giữ chỗ bằng id thật nếu cần."""
    if ent:
        a = replace(a, entity=replace(a.entity, **ent))
    j = a.to_json()
    j["state"] = M.ActionState.EXECUTED.value
    return {"event": "EXECUTED", "product": CODE, "action_id": a.action_id, "action": j, "ts": ts(when, 10),
            "executed_at": ts(when, 10)}


def gctx_for(lines: list, b: M.Bundle, al: M.Allocation, f: Any = None, now: datetime = NOW) -> Any:
    return SimpleNamespace(lines=lines, ctx=SimpleNamespace(now=now), bundle=b, alloc=al, facts=f)


# ===================================================================================== phép thử
def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("testing")
    with fakes.fake_root(tmp / "root"):
        b = mk_bundle(fakes.FakeRoot(root=Path(__import__("os").environ["CLAUDE_PROJECT_DIR"])))
        st = _flow(h, b)
        if st:
            _running(h, b, st)
        _misc(h, b)
    return h.result()


def _flow(h: Harness, b: M.Bundle) -> Optional[dict]:
    from asa_autopilot import testing_asa as TA
    from autopilot_core import commands as C, testing as TS
    w = TW()
    f, al = w.facts(), mk_alloc()
    cmd = C.parse_commands('TEST ZZ ASA M1 "AI" kw: "ai chat", "ai tutor" 15% 21 ngày', known_codes={CODE})
    h.check("cú pháp TEST ASA tách được (network ASA, M1, kw nguyên văn)", bool(cmd) and cmd[0].verb == "TEST"
            and cmd[0].network == "ASA" and cmd[0].params.get("seed_keywords") == ["ai chat", "ai tutor"],
            str(cmd and cmd[0].params))
    if not cmd:
        return None
    res = TA.handle_command(cmd[0], "ZzLead", product=CODE, lines=[], now=NOW, bundle=b, facts=f, alloc=al)
    tid = res.get("test_id") or ""
    evs = [e["event"] for e in res.get("ledger") or []]
    h.check("TEST → phiếu: ghi TEST_REQUEST + TEST_PLAN, mã test đuôi 9001", res["ok"] and evs == ["TEST_REQUEST",
                                                                                                 "TEST_PLAN"]
            and tid == f"AS-ZZ-{TODAY:%Y%m%d}-9001", str((res.get("detail"), evs, tid)))
    if not res["ok"]:
        return None
    plan_d = next(e for e in res["ledger"] if e["event"] == "TEST_PLAN")
    p = TS.plan_from_dict(plan_d["plan"])
    h.check("phiếu ASA: luôn CAMP, keyword Exact = kw: nguyên văn ∪ thuật ngữ chủ đề (§D.3 mục 8), không Broad",
            p.split == "CAMP" and p.content.get("keywords_exact") == ["ai chat", "ai tutor", "AI"]
            and p.content.get("keywords_broad") == [], str((p.split, p.content)))
    h.check("phiếu: KPI chấm = KPI ô CATEGORY của thị trường (0,50), không KPI sản phẩm trộn brand (0,60)",
            abs(float(p.criteria["kpi"]) - 0.5) < 1e-9, str(p.criteria.get("kpi")))
    mb = TA.market_budget(al, "M1")
    h.check("phiếu: ngân sách test ≤ 15% phần chia tháng của M1 (người xin 15%), 21 ngày, endTime = hôm nay + 21",
            mb is not None and p.budget_total <= 0.15 * mb + 1e-6 and p.days_planned == 21
            and p.end_date == TODAY + timedelta(days=21), str((mb, p.budget_total, p.days_planned, p.end_date)))
    h.check("phiếu tiếng Việt: máy hiểu / keyword / cảnh báo thiếu CPP / hướng dẫn DUYET <test_id> <mã>",
            "Máy hiểu" in res.get("reply", "") and "Keyword (Exact)" in res["reply"] and "CPP" in res["reply"]
            and f"DUYET {tid} <mã>" in res["reply"], res.get("reply", "")[:400])
    lines = led(*res["ledger"])
    h.check("trạng thái sau phiếu = PLANNED", TA.state_of(lines, tid, now=NOW) == "PLANNED")
    # ---- xác nhận
    dc = C.parse_commands(f"DUYET {tid} {C.issue_token(res['confirm_scope'], KEY)}", known_codes={CODE})
    r_other = TA.handle_command(dc[0], "ZzOwner", product=CODE, lines=lines, now=NOW, bundle=b, keys={"approval": KEY})
    h.check("DUYET từ người KHÁC người viết thư gốc → từ chối", not r_other["ok"] and "người viết thư" in
            r_other["detail"], r_other["detail"])
    r_nokey = TA.handle_command(dc[0], "ZzLead", product=CODE, lines=lines, now=NOW, bundle=b)
    h.check("DUYET khi runner không truyền khoá duyệt → không xác nhận (đọc lỗi = từ chối)", not r_nokey["ok"],
            r_nokey["detail"])
    bad = C.parse_commands(f"DUYET {tid} {C.issue_token({**res['confirm_scope'], 'plan_sha256': '0' * 64}, KEY)}",
                           known_codes={CODE})
    r_bad = TA.handle_command(bad[0], "ZzLead", product=CODE, lines=lines, now=NOW, bundle=b,
                              keys={"approval": KEY}) if bad else {"ok": True, "detail": "không tách được"}
    h.check("DUYET mã sai → không xác nhận", not r_bad["ok"], r_bad["detail"])
    r_ok = TA.handle_command(dc[0], "ZzLead", product=CODE, lines=lines, now=NOW, bundle=b, keys={"approval": KEY})
    h.check("DUYET đúng người + đúng mã → TEST_CONFIRM (gắn plan_sha256)", r_ok["ok"] and
            [e["event"] for e in r_ok["ledger"]] == ["TEST_CONFIRM"] and r_ok["ledger"][0]["plan_sha256"] ==
            plan_d["plan_sha256"], str(r_ok))
    lines += led(*r_ok["ledger"], h=4)
    h.check("trạng thái sau xác nhận = CONFIRMED; cam kết giữ chỗ trước = trọn ngân sách test",
            TA.state_of(lines, tid, now=NOW) == "CONFIRMED"
            and abs(TA.reserved_by_market(lines, now=NOW, facts=f).get("M1", 0) - p.budget_total) < 0.05,
            str(TA.reserved_by_market(lines, now=NOW, facts=f)))
    r_again = TA.handle_command(dc[0], "ZzLead", product=CODE, lines=lines, now=NOW, bundle=b, keys={"approval": KEY})
    h.check("DUYET lần hai → không xác nhận lại (mã dùng một lần)", not r_again["ok"], r_again["detail"])
    # ---- mở test (T_OPEN)
    acts = TA.plan(facts=f, alloc=al, bundle=b, ctx=None, lines=lines, now=NOW)
    camp_c = [a for a in acts if a.entity.kind == K.CAMPAIGN and a.op == M.Op.CREATE]
    ag_c = [a for a in acts if a.entity.kind == K.ADGROUP and a.op == M.Op.CREATE]
    kw_c = [a for a in acts if a.entity.kind == K.KEYWORD and a.op == M.Op.CREATE]
    en = [a for a in acts if a.op == M.Op.SET and a.field == M.Field.STATUS]
    n1 = [a for a in acts if a.entity.kind == K.NEGATIVE]
    cp = camp_c[0].create_payload if camp_c else {}
    h.check("T_OPEN: MỘT nhóm nguyên tử, mọi lệnh rule T_OPEN, mang test_id + purpose test",
            bool(acts) and len({a.group_id for a in acts}) == 1 and all(a.rule_id == R.T_OPEN and a.test_id == tid
                                                                        and a.purpose == "test" for a in acts))
    h.check("T_OPEN: camp test PAUSED, tên '[TEST] M1_ZZ_CATEGORY_ai_ap…', endTime = hôm nay + 21, khoá _test_id / "
            "_planned_days / _month_budget / _market",
            len(camp_c) == 1 and cp.get("status") == "PAUSED" and str(cp.get("name", "")).startswith(
                "[TEST] M1_ZZ_CATEGORY_ai_ap") and str(cp.get("endTime", ""))[:10] == (TODAY + timedelta(days=21))
            .isoformat() and cp.get("_test_id") == tid and cp.get("_planned_days") == 21
            and cp.get("_month_budget") == 30000.0 and cp.get("_market"), str(cp))
    h.check("T_OPEN: chỉ ad group Exact (tắt Search Match), PAUSED; keyword đều Exact",
            len(ag_c) == 1 and ag_c[0].create_payload.get("automatedKeywordsOptIn") is False
            and ag_c[0].create_payload.get("status") == "PAUSED" and len(kw_c) == 3
            and all(a.create_payload.get("matchType") == "EXACT" for a in kw_c))
    seq = sorted(acts, key=lambda a: a.group_seq)
    h.check("T_OPEN thứ tự: tạo camp → ad group → keyword → bật ad group → bật camp (UP) → negative N1",
            seq and seq[0] is camp_c[0] and [a.entity.kind for a in seq if a.op == M.Op.SET] == [K.ADGROUP, K.CAMPAIGN]
            and en and en[-1].direction == M.Direction.UP and seq[-1].entity.kind == K.NEGATIVE,
            str([(a.entity.kind.value, a.op.value, a.group_seq) for a in seq]))
    h.check("T_OPEN: negative N1 Exact ở camp Discovery C2 cho từng keyword test (§D.4.2)",
            sorted(a.entity.text for a in n1) == ["ai", "ai chat", "ai tutor"] and all(a.entity.campaign_id == "C2"
                                                                                 for a in n1))
    g = gctx_for(lines, b, al, f)
    res_g = [TA.fund_check(a, g) for a in acts]
    h.check("G33: mọi lệnh của nhóm T_OPEN qua (phiếu khớp, cam kết ≤ 20% phần chia M1)",
            all(r.outcome == M.GuardOutcome.PASS for r in res_g), str([r.detail for r in res_g
                                                                     if r.outcome != M.GuardOutcome.PASS][:3]))
    bk = replace(kw_c[0], create_payload={**kw_c[0].create_payload, "matchType": "BROAD"}) if kw_c else None
    h.check("G33: keyword Broad trong test (asa_exact_only) → chặn", bk is not None and TA.fund_check(bk, g).outcome ==
            M.GuardOutcome.BLOCK)
    tiny = mk_alloc(cell_daily_cap={"M1|GENERIC": 1.0, "M2|GENERIC": 5000.0})
    h.check("G33: cam kết test > 20% phần chia thị trường → chặn bật camp",
            en and TA.fund_check(en[-1], gctx_for(lines, b, tiny, f)).outcome == M.GuardOutcome.BLOCK)
    tamper = [dict(x) for x in lines]
    for x in tamper:
        if x["event"] == "TEST_PLAN":
            x["plan"] = {**x["plan"], "budget_total": float(x["plan"]["budget_total"]) * 2}
    h.check("G33: phiếu trên sổ đổi sau khi xác nhận (plan_sha256 lệch) → chặn",
            en and TA.fund_check(en[-1], gctx_for(tamper, b, al, f)).outcome == M.GuardOutcome.BLOCK)
    h.check("G33: thiếu sổ → chặn; lệnh tạm dừng của test → qua", en and TA.fund_check(en[-1], gctx_for(
        None, b, al, f)).outcome == M.GuardOutcome.BLOCK and TA.fund_check(
        replace(en[-1], after="PAUSED", before="ENABLED", direction=M.Direction.DOWN), gctx_for(None, b, al, f))
        .outcome == M.GuardOutcome.PASS)
    # quỹ chung: test giữ chỗ trước → quỹ thám hiểm co lại (allocate + G29)
    from asa_autopilot import allocate as AL
    try:
        alc = AL.allocate(f, b, M.Memory(), SimpleNamespace(actions={}, approvals={}, human_edits=[]), now=NOW,
                          quality={}, lines=lines)
        exp, want = alc.experiment_cap, min(0.10 * 30000.0, 0.20 * 30000.0 - p.budget_total)
    except Exception as e:  # noqa: BLE001
        exp, want = f"{type(e).__name__}: {e}", None
    h.check("quỹ chung 20%: quỹ thám hiểm = min(10%, 20% − cam kết test) khi có test giữ chỗ",
            want is not None and abs(float(exp) - want) < 0.05, str((exp, want)))
    from asa_autopilot import guards as G
    gg = SimpleNamespace(lines=lines, ctx=SimpleNamespace(now=NOW), bundle=b)
    h.check("G29 đọc cam kết test (testing_asa.reserved_month) = ngân sách test giữ chỗ",
            abs(G._test_reserved(gg) - p.budget_total) < 0.05, str(G._test_reserved(gg)))
    return {"tid": tid, "plan": p, "plan_line": plan_d, "lines": lines, "acts": acts}


def _opened_lines(st: dict, opened: date) -> list[dict]:
    """Sổ sau khi nhóm T_OPEN chạy ở ngày `opened`: STRUCT_CREATED (camp 800001) + EXECUTED bật camp."""
    tid, p = st["tid"], st["plan"]
    sc = fakes.struct_created(campaign_id=TEST_CAMP, ad_group_ids=(TEST_AG,), keyword_ids=(KW1, KW2), purpose="test",
                              test_id=tid, end_date=(opened + timedelta(days=p.days_planned)).isoformat(),
                              key_content=("ai",), daily_budget=p.budget_daily, action_id="AS-ZZ-20261021-01")
    en = [a for a in st["acts"] if a.entity.kind == K.CAMPAIGN and a.op == M.Op.SET][-1]
    lines = [dict(x) for x in st["lines"]]
    for x in lines:
        x["ts"] = ts(opened - timedelta(days=1), 3)
    return lines + [{"event": "STRUCT_CREATED", "product": CODE, "ts": ts(opened, 10), **sc},
                    executed(replace(en, action_id="AS-ZZ-20261021-09"), opened, campaign_id=TEST_CAMP)]


def _running(h: Harness, b: M.Bundle, st: dict) -> None:
    from asa_autopilot import testing_asa as TA
    tid, p = st["tid"], st["plan"]
    al = mk_alloc()
    daily = float(p.budget_daily)
    opened = TODAY - timedelta(days=20)                       # hạn = opened + 21 = mai → chấm cuối trước hạn
    lines = _opened_lines(st, opened)
    h.check("sau T_OPEN đã áp: trạng thái RUNNING (suy từ STRUCT_CREATED + lệnh bật camp)",
            TA.state_of(lines, tid, now=NOW) == "RUNNING", TA.state_of(lines, tid, now=NOW))
    h.check("thực thể test đang chạy bị đóng băng (camp + ad group + keyword)",
            {TEST_CAMP, TEST_AG, KW1, KW2} <= TA.frozen_entities(lines, now=NOW), str(TA.frozen_entities(lines,
                                                                                                         now=NOW)))
    # ---- THẮNG (CPI 0,40 ≤ KPI ô 0,50): gia hạn + gộp keyword sang CATEGORY
    w = TW().test_running(opened, daily, 0.98, 0.40, brand_installs=20.0)
    f = w.facts()
    rv = TA.review(facts=f, alloc=al, bundle=b, lines=lines, now=NOW)
    row = next((r for r in rv["rows"] if r.get("test_id") == tid), {})
    acts = rv["actions"]
    ext = [a for a in acts if a.rule_id == R.T_EXTEND]
    mrg = [a for a in acts if a.rule_id == R.T_MERGE]
    h.check("chấm cuối (CI80, chất lượng iOS chưa đo) → WIN_UNMEASURED", row.get("verdict") == "WIN_UNMEASURED",
            str({k: row.get(k) for k in ("verdict", "cpi", "conversions", "reasons")}))
    h.check("CPI test loại term BRAND: 20 install brand rẻ (0,05) không kéo CPI xuống (CPI giữ 0,40)",
            row.get("brand_installs_excluded") == 20.0 and abs(float(row.get("cpi") or 0) - 0.40) < 1e-6,
            str((row.get("brand_installs_excluded"), row.get("cpi"))))
    h.check("THẮNG: camp test chạy tiếp trong trần — T_EXTEND +7 ngày (endTime), chiều tăng, đi qua G33",
            len(ext) == 1 and str(ext[0].after)[:10] == (opened + timedelta(days=28)).isoformat()
            and ext[0].direction == M.Direction.UP and ext[0].evidence.get("extend_kind") == "win_keep",
            str([(a.before, a.after, a.evidence) for a in ext]))
    h.check("THẮNG: hái keyword thắng sang camp CATEGORY C1 thành Exact (T_MERGE)",
            sorted(a.entity.text for a in mrg) == ["ai chat", "ai tutor"] and all(
                a.entity.campaign_id == "C1" and a.entity.adgroup_id == "A1" and a.op == M.Op.CREATE
                and a.create_payload.get("matchType") == "EXACT" for a in mrg), str([(a.entity.key()) for a in mrg]))
    h.check("THẮNG: chưa gộp xong → chưa tạm dừng camp test", not any(a.rule_id == R.T_CLOSE for a in acts))
    h.check("review ghi dòng sổ TEST_RESULT (WIN_UNMEASURED) cho run.py", any(
        x["event"] == "TEST_RESULT" and x["verdict"] == "WIN_UNMEASURED" for x in rv["lines"]), str(rv["lines"]))
    # đã gia hạn (sổ có T_EXTEND mang phán quyết) + keyword gộp ENABLED có hiển thị → tạm dừng camp test cùng lượt
    lines2 = lines + [executed(replace(ext[0], action_id="AS-ZZ-20261111-07"), TODAY - timedelta(days=1))] if ext else \
        lines
    h.check("đã gia hạn sau THẮNG → trạng thái JUDGED", TA.state_of(lines2, tid, now=NOW) == "JUDGED",
            TA.state_of(lines2, tid, now=NOW))
    w2 = TW().test_running(opened, daily, 0.98, 0.40)
    for kid, text in (("K91", "ai chat"), ("K92", "ai tutor")):
        key = w2.kw("C1", "A1", kid, text)
        for i in range(3):
            w2.rows.append(dict(date=AS_OF - timedelta(days=i), level="keyword", entity_key=key, campaign_id="C1",
                                adgroup_id="A1", keyword_id=kid, keyword=text, match_type="EXACT", market="M1",
                                ctype="GENERIC", impressions=50, taps=10, installs=3, spend=1.0))
    rv2 = TA.review(facts=w2.facts(), alloc=al, bundle=b, lines=lines2, now=NOW + timedelta(days=1))
    cl = [a for a in rv2["actions"] if a.rule_id == R.T_CLOSE]
    h.check("keyword gộp ENABLED + có hiển thị 3 ngày → tạm dừng camp test cùng lượt (T_CLOSE, không xoá)",
            len(cl) == 1 and cl[0].entity.campaign_id == TEST_CAMP and cl[0].after == "PAUSED"
            and not any(a.rule_id == R.T_MERGE for a in rv2["actions"]), str([(a.rule_id, a.reason_vi[:80])
                                                                             for a in rv2["actions"]]))
    # ---- không mua được volume (chi 30% kế hoạch, không bị ngân sách giữ) → LOSE_VOLUME, phiếu in share / phổ biến / CPP
    w3 = TW().test_running(opened, daily, 0.30, 0.40)
    rv3 = TA.review(facts=w3.facts(), alloc=al, bundle=b, lines=lines, now=NOW)
    cl3 = [a for a in rv3["actions"] if a.rule_id == R.T_CLOSE]
    h.check("chi 30% kế hoạch, không bị ngân sách giữ → LOSE_VOLUME, tạm dừng camp test, KHÔNG kéo dài",
            len(cl3) == 1 and cl3[0].evidence.get("verdict") == "LOSE_VOLUME"
            and not any(a.rule_id == R.T_EXTEND for a in rv3["actions"]), str([(a.rule_id, a.evidence)
                                                                              for a in rv3["actions"]]))
    h.check("phiếu kết quả chi thấp in share hiển thị / độ phổ biến / CPP, không ghi thẳng 'cầu thấp'",
            cl3 and "share hiển thị" in cl3[0].reason_vi and "độ phổ biến" in cl3[0].reason_vi
            and "CPP" in cl3[0].reason_vi and "CHƯA kết luận là cầu tìm kiếm thấp" in cl3[0].reason_vi,
            cl3[0].reason_vi if cl3 else "")
    # ---- CHƯA KẾT LUẬN vì ngân sách giữ → kéo dài MỘT lần
    w4 = TW().test_running(opened, daily, 1.0, 0.52)
    rv4 = TA.review(facts=w4.facts(), alloc=al, bundle=b, lines=lines, now=NOW)
    ex4 = [a for a in rv4["actions"] if a.rule_id == R.T_EXTEND]
    h.check("CHƯA KẾT LUẬN (CPI 0,52 > KPI, cận dưới ≤ 1,2 × KPI) + bị ngân sách giữ → T_EXTEND một lần",
            len(ex4) == 1 and ex4[0].evidence.get("extend_kind") == "inconclusive", str([(a.rule_id, a.evidence)
                                                                                       for a in rv4["actions"]]))
    lines4 = lines + [executed(replace(ex4[0], action_id="AS-ZZ-20261111-08"), TODAY - timedelta(days=1))] if ex4 \
        else lines
    h.check("sau kéo dài → trạng thái EXTENDED", TA.state_of(lines4, tid, now=NOW) == "EXTENDED",
            TA.state_of(lines4, tid, now=NOW))
    rv4b = TA.review(facts=w4.facts(), alloc=al, bundle=b, lines=lines4, now=NOW + timedelta(days=7))
    h.check("đã kéo dài một lần, vẫn chưa kết luận → không kéo dài nữa, tạm dừng kèm 'cần thêm … chuyển đổi'",
            not any(a.rule_id == R.T_EXTEND for a in rv4b["actions"]) and any(
                a.rule_id == R.T_CLOSE and "cần thêm" in a.reason_vi for a in rv4b["actions"]),
            str([(a.rule_id, a.reason_vi[:100]) for a in rv4b["actions"]]))
    # ---- HOAN <test_id> / DUNG HOAN
    from autopilot_core import commands as C
    plan_sha = st["plan_line"]["plan_sha256"]
    tok = C.issue_token({k: v for k, v in TA.confirm_scope(tid, plan_sha, "", CODE, verb="HOAN").items()
                         if k != "expires_at"}, KEY)
    hc = C.parse_commands(f"HOAN {tid} {tok}", known_codes={CODE})
    rh = TA.handle_command(hc[0], "ZzLead", product=CODE, lines=lines, now=NOW, bundle=b, keys={"approval": KEY}) \
        if hc else {"ok": False, "detail": "không tách được HOAN"}
    h.check("HOAN <test_id> <mã> → TEST_ABORT", rh["ok"] and [e["event"] for e in rh.get("ledger") or []] ==
            ["TEST_ABORT"], str(rh))
    la = lines + led(*(rh.get("ledger") or []), h=5)
    rva = TA.review(facts=TW().test_running(opened, daily, 0.98, 0.40).facts(), alloc=al, bundle=b, lines=la, now=NOW)
    h.check("sau HOAN: lượt tới tạm dừng camp test (T_CLOSE, không xoá); trạng thái ABORTED",
            TA.state_of(la, tid, now=NOW) == "ABORTED" and [(a.rule_id, a.after) for a in rva["actions"]] ==
            [(R.T_CLOSE, "PAUSED")], str([(a.rule_id, a.after) for a in rva["actions"]]))
    sa = TA.stop_all(lines, now=NOW, facts=TW().test_running(opened, daily, 0.98, 0.40).facts(), bundle=b)
    h.check("DUNG HOAN → testing_asa.stop_all: MỘT lệnh tạm dừng camp test đang mở (bất kể tuổi)",
            len(sa) == 1 and sa[0].entity.campaign_id == TEST_CAMP and sa[0].after == "PAUSED"
            and sa[0].direction == M.Direction.DOWN and sa[0].test_id == tid, str(sa))
    h.check("không có lệnh nào của vòng đời test là xoá", all(
        str(a.after).upper() not in ("DELETED", "REMOVED") and not (a.create_payload or {}).get("deleted")
        for a in st["acts"] + rv["actions"] + rv3["actions"] + sa))
    # ---- người tạm dừng camp test trước hạn → ABORTED, máy không bật lại
    w5 = TW().test_running(opened, daily, 0.98, 0.40, camp_status="PAUSED")
    rv5 = TA.review(facts=w5.facts(), alloc=al, bundle=b, lines=lines, now=NOW - timedelta(days=5))
    h.check("người tạm dừng camp test trước hạn → ghi TEST_ABORT 'người', không lệnh bật lại",
            any(x["event"] == "TEST_ABORT" for x in rv5["lines"]) and not any(
                a.after == "ENABLED" for a in rv5["actions"]), str((rv5["lines"], rv5["actions"])))


def _misc(h: Harness, b: M.Bundle) -> None:
    from asa_autopilot import testing_asa as TA, watch as W, structure as S
    from autopilot_core import testing as TS
    from autopilot_core import commands as C
    # ---- testing F7 (vòng chốt): "<nhãn chủ đề đã khai>" trong ngoặc kép → chủ đề đã khai, không đòi kw:; chủ đề CHƯA
    # khai không kw: → từ chối ở engine (sau resolve_quoted_theme), không lập phiếu
    core7 = fakes.sample_core()
    core7["schema_version"] = 2
    core7["content_themes"] = [{"name": "quiz", "label": "Luyện đề", "terms": {"*": ["quiz"]},
                                "compatible_with": ["dictionary"]}]
    core7["content_theme_rules"] = {"exclusive_default": True, "core_terms_allowed_in_content_lines": True}
    b7 = copy.copy(b)
    b7.core = fakes.core_obj(core7)
    w7 = TW()
    c7 = C.parse_commands('TEST ZZ ASA M1 "Luyện đề" 15% 21 ngày', known_codes={CODE})
    r7 = TA.handle_command(c7[0], "ZzLead", product=CODE, lines=[], now=NOW, bundle=b7, facts=w7.facts(),
                           alloc=mk_alloc()) if c7 else {}
    rq7 = next((e.get("request") or {} for e in r7.get("ledger") or [] if e.get("event") == "TEST_REQUEST"), {})
    h.check("testing F7 ASA: TEST ZZ ASA M1 \"<nhãn đã khai>\" → theme = tên chủ đề đã khai, không lỗi 'cần kw'",
            bool(c7) and c7[0].params.get("errors") == [] and rq7.get("theme") == "quiz"
            and "cần keyword" not in str(r7.get("detail")), str((r7.get("detail"), rq7)))
    c7b = C.parse_commands('TEST ZZ ASA M1 "kaiwa" 21 ngày', known_codes={CODE})
    r7b = TA.handle_command(c7b[0], "ZzLead", product=CODE, lines=[], now=NOW, bundle=b7, facts=w7.facts(),
                            alloc=mk_alloc()) if c7b else {}
    h.check("testing F7 ASA: chủ đề CHƯA khai, thiếu kw: → engine từ chối 'cần keyword nguyên văn', không ghi sổ",
            not r7b.get("ok") and "cần keyword nguyên văn" in str(r7b.get("detail")) and not r7b.get("ledger"),
            str(r7b.get("detail")))
    # ---- thiết kế ASA theo số disc_testing §3.3 (φ 3,65 → n 494; φ 7,36 → cần xác nhận lại)
    w = TW()
    req = TS.TestRequest(product=CODE, network="ASA", market="M1", cell="M1", terms={"*": ["ai"]},
                         seed_keywords=["ai chat"], requester="ZzLead", test_id=f"AS-ZZ-{TODAY:%Y%m%d}-9001")
    ctx = TA.design_context(w.facts(), mk_alloc(cell_kpi={"M1|GENERIC": 0.54}), b, "M1", now=NOW, lines=[],
                            request=req)
    ctx1 = replace(ctx, phi_cell=3.65, kpi=0.54)
    p1 = TS.design(req, ctx1, TA.cfg_of(b))
    h.check("thiết kế ASA M1: φ 3,65 → n mục tiêu 494, luôn CAMP, KPI = KPI ô CATEGORY",
            isinstance(p1, TS.TestPlan) and p1.n_target == 494 and p1.split == "CAMP" and
            abs(p1.criteria["kpi"] - 0.54) < 1e-9, str(p1)[:300])
    p5 = TS.design(req, replace(ctx, phi_cell=7.36, kpi=0.54, monthly_budget=600.0), TA.cfg_of(b))
    h.check("thiết kế ASA thị trường nhỏ (φ 7,36, ngân sách thấp) → needs_reconfirm, phiếu khuyên không test",
            isinstance(p5, TS.TestPlan) and p5.needs_reconfirm, str(p5)[:300])
    h.check("design_context: keyword brand chủ / đối thủ bị chặn (route_term)", "zzapp ai" in TA.design_context(
        w.facts(), mk_alloc(), b, "M1", now=NOW, lines=[], request=replace(req, seed_keywords=["zzapp ai",
                                                                                              "rivalco ai",
                                                                                              "ai chat"]))
        .blocked_terms and "ai chat" not in ctx.blocked_terms)
    # ---- win_condition: khoá mới và khoá cũ đọc đúng trong phép chấm thứ mới
    f = w.facts()
    for label, wc in (("cũ", {"metric": "cpi", "max": 0.5, "eval_after_days": 14,
                              "kill": {"spend_x_kpi": 5.0, "cpi_x_kpi": 1.5, "kpi": 0.5}, "on_fail": "PAUSE"}),
                      ("mới", {"eval_days": 14, "kill_spend_x_kpi": 5.0, "kill_cpi_x_kpi": 1.5, "max_cpi_x_kpi": 1.0,
                               "min_installs": 1})):
        a = {"win_condition": wc, "eval_after_days": 14}
        ref = M.EntityRef(K.CAMPAIGN, "C1")
        v, m, _why = W._judge_experiment(a, b, ref, W._daily(f), AS_OF - timedelta(days=13), AS_OF, 14, 0.5)
        h.check(f"win_condition khoá {label}: đọc đúng (eval 14 ngày, max = 1,0 × KPI, kill 5 × / 1,5 ×) → GIỮ",
                v == M.Verdict.KEEP and m["win_condition"]["max_cpi_x_kpi"] == 1.0
                and m["win_condition"]["kill_spend_x_kpi"] == 5.0, str((v, m.get("win_condition"))))
    # ---- test đóng → S11 tạm dừng N1 sau 7 ngày (đồng bộ hai chiều, gói A3)
    tid = f"AS-ZZ-{TODAY:%Y%m%d}-9001"
    w6 = TW()
    w6.camp(TEST_CAMP, "GENERIC", 50.0, status="PAUSED", name="[TEST] M1_ZZ_CATEGORY_ai_ap12345678", purpose="test")
    w6.ag(TEST_CAMP, TEST_AG, "M1_ZZ_CATEGORY_ai_exact_ap12345678", status="PAUSED")
    key = w6.kw(TEST_CAMP, TEST_AG, KW1, "ai chat", status="PAUSED")
    for i in range(9, 20):
        w6.rows.append(dict(date=AS_OF - timedelta(days=i), level="keyword", entity_key=key, campaign_id=TEST_CAMP,
                            adgroup_id=TEST_AG, keyword_id=KW1, keyword="ai chat", match_type="EXACT", market="M1",
                            ctype="GENERIC", impressions=100, taps=20, installs=5, spend=2.0))
    nkey = w6.neg("C2", "N9", "ai chat")
    nact = {"action_id": "AS-ZZ-20261020-05", "rule_id": R.T_OPEN.value, "op": M.Op.CREATE.value,
            "entity": {"kind": K.NEGATIVE.value, "campaign_id": "C2", "text": "ai chat", "match_type": "EXACT"},
            "entity_key": "x", "field": M.Field.EXISTENCE.value, "state": M.ActionState.EXECUTED.value,
            "executed_at": ts(TODAY - timedelta(days=22)), "created_id": "N9", "history": []}
    closed = [{"event": ev, "product": CODE, "test_id": tid, "ts": ts(TODAY - timedelta(days=25))}
              for ev in ("TEST_REQUEST", "TEST_PLAN", "TEST_CONFIRM", "TEST_OPEN", "TEST_CLOSE")]
    from asa_autopilot._selftests import selftest_budget_v3 as BV
    acts = S.plan_structure(w6.facts(), mk_alloc(), BV.GREEN, [], SimpleNamespace(actions={nact["action_id"]: nact},
                                                                                     human_edits=[]),
                            M.Memory(), b, BV.mk_ctx(), lines=closed)
    s11 = [a for a in acts if a.rule_id == R.S11_CROSS_NEG and a.entity.key() == nkey]
    h.check("test đóng, keyword test dừng ≥ 7 ngày, không bản ENABLED cùng chữ → S11 tạm dừng negative N1 ở Discovery",
            len(s11) == 1 and s11[0].after == "PAUSED" and s11[0].field == M.Field.STATUS,
            str([(a.rule_id, a.entity.key(), a.after) for a in acts if a.entity.kind == K.NEGATIVE]))
    # ---- báo cáo: mục "Khung camp" + "Thử nghiệm nội dung"
    from asa_autopilot import report as RP
    rrun = {"product": CODE, "name": CODE, "today": TODAY.isoformat(), "as_of": AS_OF.isoformat(), "mode": "SHADOW",
            "kpi_cpi": 0.6, "budget_month": 30000.0, "alloc": {}, "cards": {},
            "cells": [{"cell": "M1|GENERIC", "market": "M1", "ctype": "GENERIC", "spend": 10.0, "installs": 20.0,
                       "cpi": 0.5, "ctype_source": "name"}],
            "actions": [], "alerts": [{"kind": "KILL_MAY_TAO", "text": "Sản phẩm đang DỪNG, còn camp test máy tạo"}],
            "tests": [{"test_id": tid, "theme": "ai", "market": "M1", "state": "RUNNING", "day": 9, "days_planned": 21,
                       "spend": 120.0, "cap": 3600.0, "conversions": 250.0, "cpi": 0.41, "ci_lo": 0.37, "ci_hi": 0.45,
                       "kpi": 0.5, "end_date": "2026-12-03", "brand_installs_excluded": 20.0}]}
    out = RP.build_daily(rrun)
    md = out["md"]
    h.check("báo cáo: mục 2b Khung camp (khuôn 5 nhóm, nhãn Category, đánh dấu 'suy từ tên') + mục 2c Thử nghiệm nội "
            "dung (CPI [CI80] / KPI ô, mã HOAN, đã loại install brand)",
            "## 2b. Khung camp" in md and "Category" in md and "(suy từ tên)" in md and "## 2c. Thử nghiệm nội dung" in md
            and f"HOAN {tid} <mã>" in md and "[0,37; 0,45]" in md and "loại 20 install" in md, md[-1800:])
    h.check("báo cáo: đang DỪNG mà còn thực thể máy tạo → dòng Cần quyết (P1) trong mục Chốt và thư",
            "**Cần quyết (P1):** Sản phẩm đang DỪNG" in md and "Cần quyết (P1): Sản phẩm đang DỪNG" in out["text"]
            and "Thử nghiệm nội dung:" in out["text"])
    # ---- client giả không nhận lệnh xoá
    from asa_autopilot import fake_client as FC
    cl = FC.FakeAsaClient({})
    ok = False
    try:
        cl.delete("campaign", TEST_CAMP)
    except FC.DeleteReachedClient:
        ok = True
    h.check("client giả không nhận lệnh xoá (DeleteReachedClient, không áp gì)", ok and cl.delete_attempts == 1)
