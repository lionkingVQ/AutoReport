"""Selftest nhóm `testing` — test key content theo yêu cầu cho UAC (SPEC v3 §D, §G.2 "testing"). Chủ: U5.

Mức kiểm: đề xuất + dòng sổ của testing_uac / structure (đầu-cuối qua classify + guards + executor + writer giả là việc
của gói Z). Sản phẩm giả ZZ, thị trường M1; khung dùng chung với selftest_structure (Fx).

TU1 thư TEST: qua send_email.is_approval_line + approvals._VERB_RE (tham số tách trên dòng gốc, giữ hoa / thường) →
    TEST_REQUEST + TEST_PLAN (phiếu tiếng Việt, mã test đuôi 9000–9999); thiếu network → hỏi lại; T1 ô không phụ
    trách → từ chối; xin 25% → phiếu cần bậc T3, DUYET không mở; không ảnh / video → "cần media"; `chỉ search` → mở,
    chấm so CPI Search camp cha; tối đa 1 test mở / ô.
TU2 xác nhận: DUYET <mã test> <mã> (scope HMAC loại "test", gắn plan_sha256): mã sai / người khác → từ chối; đúng →
    TEST_CONFIRM; mã dùng một lần.
TU3 mở (cách B): T_OPEN nhân bản camp cha (purpose test, [TEST], end_date, test_budget_total) + cặp hạ ngân sách camp
    cha khi D01; chưa hạ xong → chưa bật; hạ xong → TEST_OPEN → STRUCT_ENABLE (Δ = ngân sách live); đóng băng luật
    số (frozen_entities), giữ chỗ phong bì (reserved_daily).
TU4 phán quyết: WIN → T_EXTEND 7 ngày + đề xuất T2 + ad group gộp PAUSED → ngày 42 → T_MERGE (bật ad group gộp rồi
    tạm dừng camp test cùng lượt); WIN + cannibal → không gộp, không gia hạn; LOSE_VOLUME → tạm dừng, không kéo dài;
    INCONCLUSIVE vì ngân sách giữ → kéo dài một lần → lần sau tạm dừng; thua sớm → T_BRAKE.
TU5 dừng: HOAN <mã test> → ABORTED + tạm dừng; DUNG HOAN → stop_all tạm dừng mọi test mở (kể cả 20 ngày tuổi);
    người dừng thực thể test → ABORTED, máy không bật lại.
TU6 cách A: ad group trong camp cha, test_budget_total giữ chỗ; chi dự phóng chạm ngân sách test → PAUSE_BUDGET.
Mọi đề xuất là dữ liệu (không khoá xoá). Quy ước: `run(tmp) -> types.SelftestResult`; < 60 giây.

Chạy riêng:  python scripts/uac_autopilot/_selftests/selftest_testing.py
"""
from __future__ import annotations

import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import fakes as F  # noqa: E402
from uac_autopilot import types as T  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402
from uac_autopilot._selftests import selftest_structure as SS  # noqa: E402 — khung dùng chung

CODE = F.FAKE_CODE
T0 = datetime(2026, 11, 6, 3, 0, tzinfo=timezone.utc)
KEYS = {"approval": (b"fake-approval-key-" * 3)[:32]}
LEAD = T.SenderCheck(ok=True, handle="ZzLead1", max_tier=T.ActionClass.T1, header_sha256="h")
TEST_CAMP, TEST_AG = "70009", "80009"
CELL = SS.CELL
R = T.RuleId


def day(n: int, hour: int = 3) -> datetime:
    return T0 + timedelta(days=n, hours=hour - 3)


class Sim:
    """Một chuỗi lượt trên sổ dựng tay: thư → dòng sổ; plan / review → đề xuất; 'áp' một đề xuất = action EXECUTED."""

    def __init__(self, fr: F.FakeRoot, *, phi: float = 5.0, parent_limited: bool = True,
                 tree: Optional[T.LiveTree] = None):
        self.fx = SS.Fx(fr, tree=tree)
        self.fx.days = []
        for i in range(-45, 70):
            d = (T0 + timedelta(days=i)).date()
            self.fx.days += [SS.cday("501", d, 1200.0, 130.0), SS.cday("502", d, 900.0, 100.0)]
        self.fx.metrics["501"] = SS.metrics("501", phi=phi, limited=parent_limited)
        self.fx.cells[CELL] = SimpleNamespace(spend_mtd=10000.0, regime=None)
        self.alerts: list[dict] = []
        self.proposed: list[dict] = []
        self.n = 0

    def ctx(self, now: datetime) -> Any:
        return self.fx.ctx(now=now, as_of=now.date())

    def ingest(self, lines: list[dict], now: datetime) -> list[dict]:
        for ln in lines:
            ev = ln.get("event")
            if str(ev).startswith("TEST_"):
                self.n += 1
                self.fx.state.test_lines.append({"event": ev, "ts": now.isoformat(), "seq": self.n,
                                                 "detail": dict(ln.get("detail") or {})})
            tok = (ln.get("approval") or {}).get("token_sha256")
            if tok:
                self.fx.state.used_tokens.add(tok)
            if ev == "ALERT":
                self.alerts.append(ln)
            if ev == "PROPOSED":
                self.proposed.append(ln)
        return lines

    def mail(self, text: str, *, now: datetime = T0, sender: T.SenderCheck = LEAD) -> list[dict]:
        from uac_autopilot import approvals as AP
        from uac_autopilot import testing_uac as TU
        eff = self.fx.C.effective_control(self.fx.ctl, self.fx.state)
        mail = T.InboundMail(message_id=f"<m{self.n}-{len(text)}@example.test>", thread_id="t",
                             received_at=now.isoformat(), from_addr=F.FAKE_HUMAN, subject="re", text=text, html="",
                             headers={})
        out: list[dict] = []
        for cmd in AP.parse_commands(text, codes={CODE}):
            out += AP.apply_command(cmd, sender, product=CODE, ledger=self.fx.state, keys=KEYS, now=now, mail=mail,
                                    policy=self.fx.pol, control=eff,
                                    test_design=lambda req, now=now: TU.design_context(self.ctx(now), req))
        return self.ingest(out, now)

    def tid(self) -> str:
        return [ln["detail"]["test_id"] for ln in self.fx.state.test_lines if ln["event"] == "TEST_REQUEST"][-1]

    def detail(self, event: str) -> dict:
        ds = [ln["detail"] for ln in self.fx.state.test_lines if ln["event"] == event]
        return ds[-1] if ds else {}

    def token(self, verb: str, tid: str) -> str:
        from uac_autopilot import testing_uac as TU
        return TU.issue_token(verb, tid, self.fx.state, product=CODE, key=KEYS["approval"]) or ""

    def state(self, tid: str, now: datetime) -> str:
        from uac_autopilot import testing_uac as TU
        return TU.state_of(self.fx.state, tid, now)

    def review(self, now: datetime) -> dict:
        from uac_autopilot import testing_uac as TU
        r = TU.review(self.ctx(now))
        self.ingest(r["lines"], now)
        return r

    def apply(self, p: T.Proposal, now: datetime, *, aid: Optional[str] = None,
              state: T.ActionState = T.ActionState.EXECUTED) -> T.Action:
        return self.fx.action(p, state=state, at=now, aid=aid)

    def feed(self, cid: str, start: date, end: date, cost: float, inst: float) -> None:
        d = start
        while d <= end:
            self.fx.days.append(SS.cday(cid, d, cost, inst))
            d += timedelta(days=1)

    # ---- dựng sẵn một test cách B đã chạy (đến bước STRUCT_ENABLE đã áp)
    def open_camp_test(self, h: Optional[Harness] = None, text: str = "TEST ZZ GG M1 quiz 21 ngày CAMP") -> str:
        from uac_autopilot import testing_uac as TU
        self.mail(text, now=day(0))
        tid = self.tid()
        self.mail(f"DUYET {tid} {self.token('DUYET', tid)}", now=day(0, 4))
        props = TU.plan(self.ctx(day(0, 5)))
        opn = [p for p in props if p.field is T.Field.CAMPAIGN_CLONE]
        cut = [p for p in props if p.field is T.Field.DAILY_BUDGET]
        a_open = self.apply(opn[0], day(0, 6), aid="GA-ZZ-20261106-03")
        for p in cut:
            self.apply(p, day(0, 6), aid="GA-ZZ-20261106-04")
        spec = opn[0].after["spec"]
        rec = F.struct_created_record(campaign_id=TEST_CAMP, purpose="test", test_id=tid, cell=CELL,
                                      key_content=(SS.KC,), language=None, ad_group_ids=[TEST_AG],
                                      daily_budget=spec["daily_budget"], end_date=spec["end_date"],
                                      action_id=a_open.action_id, generation=1)
        self.fx.created(rec, day(0, 7))
        ad = SS.live_ad("90009", TEST_AG, TEST_CAMP, h=SS.QH, d=SS.QD, images=[SS.ASSET + "5001"],
                        videos=[SS.ASSET + "5002"])
        self.fx.tree.campaigns[TEST_CAMP] = SS.live_camp(TEST_CAMP, rec["name"], status="PAUSED",
                                                         budget=spec["daily_budget"], cell=CELL, registered=True,
                                                         end_date=spec["end_date"],
                                                         ags=[SS.live_ag(TEST_AG, TEST_CAMP, "q", kc=(SS.KC,),
                                                                         src="registered", ads=[ad])])
        self.fx.metrics[TEST_CAMP] = SS.metrics(TEST_CAMP, budget=spec["daily_budget"], spend_avg7=None)
        self.review(day(1))                                     # TEST_OPEN
        en = [p for p in self.review(day(2))["proposals"] if p.rule_id is R.STRUCT_ENABLE]
        self.apply(en[0], day(2, 5))
        self.fx.tree.campaigns[TEST_CAMP].status = "ENABLED"
        return tid


def _no_remove(objs: Any) -> bool:
    return SS._no_remove(objs)


def _with_month_plan(s: Sim, month: str, *, budget: Optional[float] = None) -> None:
    """Chép kế hoạch tháng 11 của ô cha sang tháng `month` (ngân sách `budget` nếu có) trên control của Sim."""
    import dataclasses as _dc
    cell = s.fx.ctl.cells[CELL]
    pm = cell.month_plan("2026-11")
    extra = _dc.replace(pm, month=month, monthly_budget=float(budget if budget is not None else pm.monthly_budget))
    s.fx.ctl.cells[CELL] = _dc.replace(cell, plan=[p for p in cell.plan if p.month != month] + [extra])


# ============================================================================ TU1 + TU2 yêu cầu / phiếu / xác nhận
def _request(h: Harness, tmp: Path) -> None:
    import send_email
    from autopilot_core import testing as TS
    from uac_autopilot import approvals as AP
    with F.fake_root(tmp / "a") as fr:
        s = Sim(fr)
        line = 'TEST ZZ GG M1 "Quiz Pro" chữ: “Quiz Pro”, "Quiz sprint" media: 5001, 5002'
        cmds = AP.parse_commands(line, codes={CODE})
        h.check("TU1 dòng TEST qua send_email.is_approval_line + approvals._VERB_RE; tham số tách trên dòng gốc (giữ hoa "
                "/ thường, nháy cong)",
                send_email.is_approval_line(line) and len(cmds) == 1 and cmds[0].verb is T.ApprovalVerb.TEST
                and cmds[0].params.get("terms") == {"*": ["Quiz Pro", "Quiz sprint"]}
                and cmds[0].params.get("media") == ["5001", "5002"], str(cmds))
        out = s.mail("TEST ZZ M1 quiz")
        h.check("TU1 thiếu network → hỏi lại (cảnh báo), không ghi yêu cầu",
                [x.get("detail", {}).get("code") for x in out] == ["TEST_INCOMPLETE"]
                and not s.fx.state.test_lines, str(out)[:200])
        out = s.mail("TEST ZZ GG M1 quiz 21 ngày CAMP")
        req, pl = s.detail("TEST_REQUEST"), s.detail("TEST_PLAN")
        tid = s.tid()
        plan = TS.plan_from_dict(pl.get("plan") or {}) if pl else None
        h.check("TU1 TEST hợp lệ → TEST_REQUEST + TEST_PLAN; mã test đuôi 9000–9999 khớp ACTION_ID_RE",
                req.get("market") == "M1" and plan is not None and TS.is_test_id(tid) and tid.endswith("-9001")
                and T.ACTION_ID_RE.match(tid) and s.state(tid, T0) == "PLANNED", str(out)[:300])
        h.check("TU1 phiếu cách B: camp test, ngân sách ngày ≥ 50 × tCPA, ≤ 20% ngân sách tháng ô, 21 ngày (7 học + 14 "
                "chấm), end_date phía nền tảng",
                plan.split == "CAMP" and plan.budget_daily >= 50 * 9.5 and plan.budget_total <= 0.2 * 60000
                and plan.days_planned == 21 and plan.end_date == date(2026, 11, 27)
                and any("ngày" in x for x in pl.get("ticket") or []), f"{plan.split} {plan.budget_daily} "
                f"{plan.budget_total} {plan.end_date}")
        bad = s.mail(f"DUYET {tid} AAAAAAAAAA", now=day(0, 4))
        h.check("TU2 DUYET mã sai → từ chối (TOKEN_INVALID), chưa xác nhận",
                bad and bad[0]["event"] == "ALERT" and "TOKEN_INVALID" in str(bad[0]) and s.state(tid, day(0, 4))
                == "PLANNED", str(bad)[:200])
        other = T.SenderCheck(ok=True, handle="ZzLead2", max_tier=T.ActionClass.T2, header_sha256="h")
        nr = s.mail(f"DUYET {tid} {s.token('DUYET', tid)}", now=day(0, 4), sender=other)
        h.check("TU2 người không viết yêu cầu → không xác nhận được phiếu", "TEST_NOT_REQUESTER" in str(nr))
        tok = s.token("DUYET", tid)
        ok = s.mail(f"DUYET {tid} {tok}", now=day(0, 4))
        h.check("TU2 DUYET <mã test> <mã> của người yêu cầu → TEST_CONFIRM (scope 'test' gắn plan_sha256)",
                [x["event"] for x in ok] == ["TEST_CONFIRM"] and s.state(tid, day(0, 4)) == "CONFIRMED"
                and ok[0]["detail"]["plan_sha256"] == pl["plan_sha256"], str(ok)[:200])
        again = s.mail(f"DUYET {tid} {tok}", now=day(0, 5))
        h.check("TU2 dùng lại mã → từ chối", "TEST_STATE" in str(again) or "TOKEN_REUSED" in str(again))
        dup = s.mail("TEST ZZ GG M1 glyph", now=day(0, 6))
        h.check("TU1 ô đã có 1 test mở → yêu cầu thứ hai bị từ chối (max_open_per_cell)", "TEST_OPEN_CAP" in str(dup))
    with F.fake_root(tmp / "b") as fr:
        s = Sim(fr)
        s.mail("TEST ZZ GG M1 quiz 25%")
        tid = s.tid()
        plan = TS.plan_from_dict(s.detail("TEST_PLAN")["plan"])
        h.check("TU1 xin 25% → phiếu cần bậc T3 (needs_tier) kèm phương án", plan.needs_tier == "T3"
                and any("T3" in x for x in s.detail("TEST_PLAN").get("ticket") or []))
        res = s.mail(f"DUYET {tid} {s.token('DUYET', tid)}", now=day(0, 4))
        h.check("TU1 xin > 20% → DUYET không mở test (cảnh báo vượt trần)", "TEST_SHARE_OVER" in str(res)
                and s.state(tid, day(0, 4)) == "PLANNED")
        t1 = T.SenderCheck(ok=True, handle="ZzOther", max_tier=T.ActionClass.T1, header_sha256="h")
        # bản gộp 14/11/2026: TEST cũng cần bậc HIỆU LỰC trong control (người ngoài control → TIER_TOO_LOW trước cả phép
        # chủ ô) — thêm ZzOther vào T1 của control để ca này vẫn thử đúng phép "T1 chỉ ô mình phụ trách"
        s0 = s.mail("TEST ZZ GG M1 glyph", now=day(0, 6), sender=t1)
        h.check("TU1 người không có trong approver_tiers của control gửi TEST → TIER_TOO_LOW (mọi lệnh trừ DUNG)",
                "TIER_TOO_LOW" in str(s0) and "TEST_REQUEST" not in str(s0), str(s0)[:200])
        tiers = {k: list(v) for k, v in (s.fx.ctl.approver_tiers or {}).items()}
        tiers["T1"] = tiers.get("T1", []) + ["ZzOther"]
        s.fx.ctl.approver_tiers = tiers
        s2 = s.mail("TEST ZZ GG M1 glyph", now=day(0, 6), sender=t1)
        h.check("TU1 người bậc T1 yêu cầu ở ô không phụ trách → từ chối", "TEST_NOT_OWNER" in str(s2))
        # gộp v3 ↔ luongtd (MRG-V3-03): luật test dùng bậc HIỆU LỰC = min(danh bạ runner, control) — T2 ở danh bạ (vd
        # T2 ở sản phẩm khác) nhưng chỉ T1 trong control vẫn là T1: không mở test ở ô người khác, không bỏ phiếu người khác
        t2dir = T.SenderCheck(ok=True, handle="ZzOther", max_tier=T.ActionClass.T2, header_sha256="h")
        s3 = s.mail("TEST ZZ GG M1 glyph", now=day(0, 6), sender=t2dir)
        h.check("TU1 danh bạ T2 nhưng control chỉ T1 → vẫn TEST_NOT_OWNER ở ô không phụ trách (bậc hiệu lực)",
                "TEST_NOT_OWNER" in str(s3) and "TEST_REQUEST" not in str(s3), str(s3)[:200])
        tc = s.mail(f"TUCHOI {tid}", now=day(0, 6), sender=t2dir)
        h.check("TU2 danh bạ T2 nhưng control chỉ T1 → không TUCHOI được phiếu người khác (TEST_NOT_REQUESTER)",
                "TEST_NOT_REQUESTER" in str(tc) and s.state(tid, day(0, 6)) == "PLANNED", str(tc)[:200])
        tiers["T2"] = tiers.get("T2", []) + ["ZzOther"]
        s.fx.ctl.approver_tiers = dict(tiers)
        tc2 = s.mail(f"TUCHOI {tid}", now=day(0, 7), sender=t2dir)
        h.check("TU2 (đối chứng) T2 cả danh bạ lẫn control → TUCHOI phiếu người khác được (TEST_ABORT)",
                "TEST_ABORT" in str(tc2) and s.state(tid, day(0, 7)) == "ABORTED", str(tc2)[:200])
    with F.fake_root(tmp / "c") as fr:
        s = Sim(fr)
        s.mail('TEST ZZ GG M1 "Quiz Pro"')
        ab = s.detail("TEST_ABORT")
        h.check("TU1 chủ đề chưa khai, không ảnh / video → phiếu 'cần media', không mở (TEST_ABORT)",
                "media" in str(ab.get("reason", "")).lower() and not s.detail("TEST_PLAN"), str(ab)[:200])
    with F.fake_root(tmp / "d") as fr:
        s = Sim(fr)
        s.mail('TEST ZZ GG M1 "Quiz Pro" chỉ search')
        pl = s.detail("TEST_PLAN")
        plan = TS.plan_from_dict(pl["plan"]) if pl else None
        h.check("TU1 `chỉ search` → mở được không media, chấm so CPI Search camp cha (score_vs)",
                plan is not None and plan.criteria.get("score_vs") == "parent_search_cpi"
                and (plan.content or {}).get("network_scope") == "search_play", str(s.detail("TEST_ABORT"))[:200])
    with F.fake_root(tmp / "e") as fr:
        s = Sim(fr)
        s.mail('TEST ZZ GG M1 "Zeta Pro" chữ: "Zeta sprint" media: 5001, 5002')
        pl = s.detail("TEST_PLAN")
        plan = TS.plan_from_dict(pl["plan"]) if pl else None
        h.check("TU1 media người đưa (asset có trong tài khoản, cùng sản phẩm) → mở; thuật ngữ nguyên văn giữ hoa / "
                "thường", plan is not None and plan.terms.get("*") == ["Zeta Pro", "Zeta sprint"]
                and (plan.content or {}).get("media", {}).get("images") == ["5001"], str(s.detail("TEST_ABORT")))
        from uac_autopilot import copygen
        from uac_autopilot import testing_uac as TU
        tid = s.tid()
        s.mail(f"DUYET {tid} {s.token('DUYET', tid)}", now=day(0, 4))
        gen = copygen.FakeGenerator(
            lambda pk: (["Zeta Pro every day", "Zeta sprint drills", "Try Zeta Pro now"] if pk["field_type"] ==
                        "HEADLINE" else ["Zeta Pro practice in a few minutes", "Zeta sprint sessions each day"]))
        props = TU.plan(s.fx.ctx(now=day(0, 5), as_of=day(0, 5).date(), generator=gen))
        ags = [g for p in props if p.field in T.CREATE_FIELDS for g in (p.after.get("spec") or {}).get("ad_groups") or []]
        h.check("TU1 chủ đề nguyên văn: spec mang key_content không rỗng (K nội bộ của test), media = resource name, chữ "
                "chứa thuật ngữ nguyên văn (copygen nhận thuật ngữ test làm required_terms)",
                ags and all(g["key_content"] for g in ags)
                and ags[0]["ad"]["images"] == [f"customers/{F.FAKE_ACCOUNT}/assets/5001"]
                and any("Zeta Pro" in x for x in ags[0]["ad"]["headlines"])
                and gen.packets and gen.packets[0].get("required_terms") == ["Zeta Pro", "Zeta sprint"],
                str([(p.field, p.manual_text) for p in props])[:300])


# ============================================================================ TU3 mở camp test
def _open(h: Harness, tmp: Path) -> None:
    from autopilot_core import structops as S
    from uac_autopilot import testing_uac as TU
    with F.fake_root(tmp / "a") as fr:
        s = Sim(fr)
        s.mail("TEST ZZ GG M1 quiz 21 ngày CAMP", now=day(0))
        tid = s.tid()
        h.check("TU3 chưa xác nhận → chưa mở gì", not TU.plan(s.ctx(day(0, 3))))
        s.mail(f"DUYET {tid} {s.token('DUYET', tid)}", now=day(0, 4))
        props = TU.plan(s.ctx(day(0, 5)))
        opn = [p for p in props if p.field is T.Field.CAMPAIGN_CLONE]
        cut = [p for p in props if p.field is T.Field.DAILY_BUDGET]
        spec = opn[0].after["spec"] if opn else {}
        h.check("TU3 T_OPEN = nhân bản camp cha (501), purpose test, tên [TEST], end_date = ngày mở + 21, mang "
                "test_id / test_budget_total / planned_days",
                len(opn) == 1 and opn[0].rule_id is R.T_OPEN and spec.get("purpose") == "test"
                and spec.get("test_id") == tid and spec["name"].startswith("[TEST] M1_ZZ_AND_quiz_ap")
                and spec.get("end_date") == "2026-11-27" and spec.get("planned_days") == 21
                and spec.get("test_budget_total") and S.name_intent(spec["name"]) == spec["intent_key"][:8],
                str(spec)[:300])
        h.check("TU3 camp test chỉ chép ad group chủ đề test (một ad group quiz / en, chữ + media dùng lại); tCPA = "
                "min(tCPA camp cha 9,5; 0,9 × KPI 10)",
                [g["key_content"] for g in spec.get("ad_groups") or []] == [[SS.KC]]
                and spec["ad_groups"][0]["ad"]["images"] == [SS.ASSET + "5001"] and spec.get("target_cpa") == 9.0,
                str(spec.get("target_cpa")))
        h.check("TU3 camp cha bị ngân sách giữ (D01) → cặp hạ ngân sách camp cha đúng bằng ngân sách ngày test "
                "(≤ 50%), cùng t_pair", len(cut) == 1 and cut[0].campaign_id == "501"
                and cut[0].before == 1500.0 and abs((cut[0].before - cut[0].after) - spec["daily_budget"]) < 0.01
                and cut[0].evidence.get("t_pair") == spec["intent_key"], str(cut))
        h.check("TU3 lệnh mở là dữ liệu (không khoá xoá)", _no_remove(props))
        a_open = s.apply(opn[0], day(0, 6), aid="GA-ZZ-20261106-03")
        a_cut = s.apply(cut[0], day(0, 6), aid="GA-ZZ-20261106-04", state=T.ActionState.APPROVED)
        rec = F.struct_created_record(campaign_id=TEST_CAMP, purpose="test", test_id=tid, cell=CELL,
                                      key_content=(SS.KC,), language=None, ad_group_ids=[TEST_AG],
                                      daily_budget=spec["daily_budget"], end_date=spec["end_date"],
                                      action_id=a_open.action_id)
        s.fx.created(rec, day(0, 7))
        s.fx.tree.campaigns[TEST_CAMP] = SS.live_camp(TEST_CAMP, rec["name"], status="PAUSED",
                                                      budget=spec["daily_budget"], cell=CELL, registered=True)
        h.check("TU3 đã có lệnh mở → không đề xuất mở lại", not TU.plan(s.ctx(day(1))))
        s.review(day(1))
        h.check("TU3 lệnh mở đã có mã trên sổ → TEST_OPEN (mã lệnh tạo, end_date)",
                s.detail("TEST_OPEN").get("end_date") == "2026-11-27" and s.state(tid, day(1)) == "OPENING")
        r = s.review(day(2))
        h.check("TU3 lệnh hạ camp cha chưa áp xong → CHƯA bật camp test",
                not [p for p in r["proposals"] if p.rule_id is R.STRUCT_ENABLE]
                and any("hạ ngân sách" in x for x in r["notes"]), str(r["notes"]))
        a_cut.state = T.ActionState.EXECUTED
        a_cut.executed_at = day(2, 1).isoformat()
        en = [p for p in s.review(day(2))["proposals"] if p.rule_id is R.STRUCT_ENABLE]
        h.check("TU3 hạ xong → STRUCT_ENABLE camp test, chiều TĂNG, delta_spend_day = ngân sách ngày live, có test_id",
                len(en) == 1 and en[0].campaign_id == TEST_CAMP and en[0].after == "ENABLED" and en[0].is_increase
                and en[0].evidence.get("delta_spend_day") == spec["daily_budget"]
                and en[0].evidence.get("test_id") == tid, str(en))
        s.apply(en[0], day(2, 5))
        frozen = TU.frozen_entities_at(s.fx.state, day(3))
        h.check("TU3 đóng băng luật số: camp test trong frozen_entities; ô cha có test mở (R8 tắt)",
                TEST_CAMP in frozen and CELL in TU.open_test_cells(s.fx.state, day(3)), str(frozen))
        rd = TU.reserved_daily(CELL, s.fx.state, day(3).date())
        h.check("TU3 giữ chỗ phong bì ngày ô cha = ngân sách ngày test (cách B)",
                abs(rd - spec["daily_budget"]) < 0.01, str(rd))
        h.check("TU3 giao diện cố định §H: frozen_entities(state) / stop_all(state, now) / handle_command chạy được",
                isinstance(TU.frozen_entities(s.fx.state), set)
                and isinstance(TU.stop_all(s.fx.state, day(3)), list))


# ============================================================================ TU4 phán quyết
def _verdicts(h: Harness, tmp: Path) -> None:
    from uac_autopilot import testing_uac as TU
    start = day(2).date()
    end = date(2026, 11, 26)                                  # ngày chạy cuối (end_date 27/11)

    def last_result(s: Sim) -> dict:
        return s.detail("TEST_RESULT")

    # WIN → T_EXTEND + T2 + ad group gộp; ngày 42 → T_MERGE
    with F.fake_root(tmp / "win") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        s.feed(TEST_CAMP, start, end, 480.0, 60.0)
        mid = s.review(day(14))
        # testing F5 (vòng chốt, đổi kỳ vọng): camp test bật ngày 2, hạn chốt từ ngày 0 → lệnh neo hạn (T_EXTEND anchor)
        # là lệnh ghi duy nhất được phép giữa kỳ
        h.check("TU4 giữa kỳ: không tuyên thắng (chỉ phanh / thua), TEST_CHECK RUNNING",
                s.state(tid, day(14)) == "RUNNING"
                and not [p for p in mid["proposals"] if p.field is not None and not p.evidence.get("anchor")])
        r = s.review(datetime(2026, 12, 1, 3, tzinfo=timezone.utc))
        res = last_result(s)
        ext = [p for p in r["proposals"] if p.rule_id is R.T_EXTEND]
        t2 = [p for p in r["proposals"] if p.rule_id is R.T_MERGE and p.field is None]
        mg = [p for p in r["proposals"] if p.rule_id is R.T_MERGE and p.field is T.Field.AD_GROUP_CREATE]
        h.check("TU4 WIN (chất lượng chưa đo) → WIN_UNMEASURED, test JUDGED", res.get("verdict") == "WIN_UNMEASURED"
                and s.state(tid, datetime(2026, 12, 1, 4, tzinfo=timezone.utc)) == "JUDGED", str(res)[:300])
        h.check("TU4 WIN cách B → giữ camp test chạy: T_EXTEND 7 ngày (end_date, chiều tăng, qua writer)",
                len(ext) == 1 and ext[0].field is T.Field.END_DATE and ext[0].campaign_id == TEST_CAMP
                and ext[0].after == "2026-12-08", str(ext))
        h.check("TU4 WIN → đề xuất T2 hai phương án (lập ô chuyên đề / gộp) + ad group gộp dựng sẵn PAUSED "
                "(purpose merge) trong camp cha", t2 and t2[0].evidence.get("decision_tier") == "T2"
                and "(a)" in t2[0].manual_text and "(b)" in t2[0].manual_text and len(mg) == 1
                and mg[0].campaign_id == "501" and mg[0].after["spec"]["purpose"] == "merge", str(mg)[:200])
        s.apply(ext[0], datetime(2026, 12, 1, 5, tzinfo=timezone.utc))
        a_mg = s.apply(mg[0], datetime(2026, 12, 1, 5, tzinfo=timezone.utc))
        mrec = F.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="merge", cell=CELL,
                                       key_content=(SS.KC,), ad_group_ids=["80077"], test_id=tid,
                                       action_id=a_mg.action_id, source_campaign_id=None, parent="501")
        s.fx.created(mrec, datetime(2026, 12, 1, 6, tzinfo=timezone.utc))
        s.fx.tree.campaigns["501"].ad_groups["80077"] = SS.live_ag("80077", "501", "m", status="PAUSED",
                                                                   kc=(SS.KC,), src="registered")
        from uac_autopilot import structure as STR
        sw_en = [p for p in STR.watch(s.ctx(datetime(2026, 12, 2, 3, tzinfo=timezone.utc)))
                 if p.rule_id is R.STRUCT_ENABLE and (p.after or {}).get("ad_group_id") == "80077"]
        h.check("TU4 ad group gộp (purpose merge) KHÔNG được STRUCT_ENABLE tự bật — chỉ bật qua T_MERGE (không song "
                "song với camp test)", not sw_en, str(sw_en))
        e2 = s.review(datetime(2026, 12, 7, 3, tzinfo=timezone.utc))
        h.check("TU4 sắp tới hạn gia hạn → T_EXTEND tiếp 7 ngày (chưa tới 42 ngày)",
                [p.after for p in e2["proposals"] if p.rule_id is R.T_EXTEND] == ["2026-12-15"], str(e2["notes"]))
        sw = s.review(datetime(2026, 12, 15, 3, tzinfo=timezone.utc))["proposals"]
        kinds = [(p.rule_id, p.field, p.after if p.field is not T.Field.AD_GROUP_STATUS else p.after["status"])
                 for p in sw]
        h.check("TU4 người im lặng tới ngày 42 → T_MERGE: bật ad group gộp RỒI tạm dừng camp test cùng lượt (không "
                "chạy song song)",
                kinds == [(R.T_MERGE, T.Field.AD_GROUP_STATUS, "ENABLED"), (R.T_CLOSE, T.Field.STATUS, "PAUSED")]
                and sw[1].campaign_id == TEST_CAMP, str(kinds))
        h.check("TU4 đề xuất phán quyết là dữ liệu (không khoá xoá)", _no_remove(sw + r["proposals"]))

    # WIN nhưng người sửa tay camp test → vẫn chấm, ghi human_edited, KHÔNG tự gộp
    with F.fake_root(tmp / "hum") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        s.feed(TEST_CAMP, start, end, 480.0, 60.0)
        s.fx.state.changes.append(T.ChangeRecord(ts=day(6).isoformat(), campaign_id=TEST_CAMP,
                                                 field=T.Field.DAILY_BUDGET, before=482.86, after=470.0,
                                                 actor_kind="human"))
        r = s.review(datetime(2026, 12, 1, 3, tzinfo=timezone.utc))
        res = last_result(s)
        h.check("TU4 người sửa tay thực thể test → vẫn chấm, cờ human_edited, KHÔNG dựng ad group gộp",
                res.get("verdict") in ("WIN", "WIN_UNMEASURED") and (res.get("flags") or {}).get("human_edited")
                and not [p for p in r["proposals"] if p.rule_id is R.T_MERGE and p.field is not None],
                str(res)[:200])
        late = s.review(datetime(2026, 12, 15, 3, tzinfo=timezone.utc))
        h.check("TU4 người sửa tay → tới ngày 42 cũng KHÔNG T_MERGE",
                not [p for p in late["proposals"] if p.rule_id is R.T_MERGE], str(late["proposals"]))

    # WIN + cannibal → không T_MERGE, không gia hạn
    with F.fake_root(tmp / "can") as fr:
        s = Sim(fr, parent_limited=False)           # camp cha không bị cắt ngân sách → không cộng trả phần nhường
        tid = s.open_camp_test()
        s.fx.days = [d for d in s.fx.days if not (d.campaign_id == "501" and d.date >= start)]
        s.feed("501", start, date(2026, 12, 30), 1200.0, 75.0)       # camp cha mất install khi test chạy
        s.feed(TEST_CAMP, start, end, 480.0, 60.0)
        r = s.review(datetime(2026, 12, 1, 3, tzinfo=timezone.utc))
        res = last_result(s)
        h.check("TU4 WIN + cannibal → trần WIN_UNMEASURED kèm cờ, KHÔNG T_MERGE / T_EXTEND",
                res.get("verdict") == "WIN_UNMEASURED" and (res.get("flags") or {}).get("cannibal") is True
                and not [p for p in r["proposals"] if p.rule_id in (R.T_EXTEND,) or
                         (p.rule_id is R.T_MERGE and p.field is not None)], str(res)[:300])

    # LOSE_VOLUME
    with F.fake_root(tmp / "lv") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        s.feed(TEST_CAMP, start, end, 190.0, 25.0)
        r = s.review(datetime(2026, 12, 1, 3, tzinfo=timezone.utc))
        cl = [p for p in r["proposals"] if p.rule_id is R.T_CLOSE and p.field is T.Field.STATUS]
        h.check("TU4 chi < 50% kế hoạch, không bị ngân sách giữ → LOSE_VOLUME, tạm dừng camp test, KHÔNG kéo dài",
                last_result(s).get("verdict") == "LOSE_VOLUME" and len(cl) == 1 and cl[0].after == "PAUSED"
                and not [p for p in r["proposals"] if p.rule_id is R.T_EXTEND], str(last_result(s))[:300])

    # INCONCLUSIVE vì ngân sách giữ → kéo dài một lần → tạm dừng
    with F.fake_root(tmp / "inc") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        # gia hạn chấm ngày 01/12: trần 20% theo ngân sách tháng HIỆN TẠI (writer / G29) — ô còn chỗ (testing F6)
        _with_month_plan(s, "2026-12", budget=100_000.0)
        s.fx.metrics[TEST_CAMP] = SS.metrics(TEST_CAMP, budget=480.0, limited=True)
        s.feed(TEST_CAMP, start, end, 190.0, 17.0)
        r = s.review(datetime(2026, 12, 1, 3, tzinfo=timezone.utc))
        ext = [p for p in r["proposals"] if p.rule_id is R.T_EXTEND]
        h.check("TU4 INCONCLUSIVE vì ngân sách giữ → kéo dài MỘT lần (TEST_CHECK EXTENDED + T_EXTEND)",
                s.state(tid, datetime(2026, 12, 1, 4, tzinfo=timezone.utc)) == "EXTENDED" and len(ext) == 1,
                f"{s.detail('TEST_CHECK')} {r['notes']}")
        s.apply(ext[0], datetime(2026, 12, 1, 5, tzinfo=timezone.utc))
        new_end = date.fromisoformat(ext[0].after)
        # testing F6 (vòng chốt, sửa fixture): camp đứng từ hạn cũ 27/11 tới khi gia hạn áp 01/12 → chạy lại từ 02/12
        # (trước đây fixture cho chi từ 27/11 — giả định sai là camp chạy cả những ngày đã tới hạn)
        s.feed(TEST_CAMP, date(2026, 12, 2), new_end - timedelta(days=1), 190.0, 17.0)
        r2 = s.review(datetime.combine(new_end + timedelta(days=4), datetime.min.time(), tzinfo=timezone.utc))
        h.check("TU4 hết lần kéo dài vẫn chưa kết luận → tạm dừng, báo 'cần thêm N chuyển đổi'",
                last_result(s).get("verdict") == "INCONCLUSIVE"
                and [p.after for p in r2["proposals"] if p.rule_id is R.T_CLOSE] == ["PAUSED"]
                and not [p for p in r2["proposals"] if p.rule_id is R.T_EXTEND]
                and any("cần thêm" in x for x in r2["notes"]), str(r2["notes"]))
    # testing F6 (vòng chốt): chi 55% kế hoạch, gia hạn áp 01/12 (camp đứng 27/11–01/12, chạy lại 02/12) → 5 ngày đứng
    # không vào days_scored / mẫu số volume_ratio → volume 0,55 ≥ 0,5, không LOSE_VOLUME giả (trước: 0,458 → LOSE_VOLUME)
    with F.fake_root(tmp / "inc_gap") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        _with_month_plan(s, "2026-12", budget=100_000.0)
        pl = TU.plan_of(s.fx.state, tid)
        bd, kpi = float(pl.budget_daily), float(pl.criteria["kpi"])
        sp, cv = 0.55 * bd, 0.55 * bd / (kpi * 1.08)
        s.fx.metrics[TEST_CAMP] = SS.metrics(TEST_CAMP, budget=bd, limited=True)
        s.feed(TEST_CAMP, start, end, sp, cv)
        r = s.review(datetime(2026, 12, 1, 3, tzinfo=timezone.utc))
        ext = [p for p in r["proposals"] if p.rule_id is R.T_EXTEND]
        verdict, ds = None, None
        if ext:
            s.apply(ext[0], datetime(2026, 12, 1, 5, tzinfo=timezone.utc))
            new_end = date.fromisoformat(ext[0].after)
            s.fx.metrics[TEST_CAMP] = SS.metrics(TEST_CAMP, budget=bd, limited=False)
            s.feed(TEST_CAMP, date(2026, 12, 2), new_end - timedelta(days=1), sp, cv)
            for k in range(0, 10):
                s.review(datetime.combine(new_end + timedelta(days=k), datetime.min.time(), tzinfo=timezone.utc)
                         + timedelta(hours=3))
                if s.state(tid, datetime.combine(new_end + timedelta(days=k), datetime.min.time(),
                                                 tzinfo=timezone.utc) + timedelta(hours=4)) != "EXTENDED":
                    verdict = last_result(s).get("verdict")
                    ds = (s.detail("TEST_CHECK").get("numbers") or {}).get("days_scored")
                    break
        h.check("testing F6: ngày camp đứng chờ gia hạn không vào days_scored / mẫu số volume → không LOSE_VOLUME giả",
                bool(ext) and verdict not in (None, "LOSE_VOLUME") and ds == 25, str((verdict, ds, last_result(s))))

    # testing F6: hết chỗ trong trần 20% → KHÔNG ghi EXTENDED, đóng CHƯA KẾT LUẬN; T_EXTEND bị chặn → không kéo dài ảo
    with F.fake_root(tmp / "inc_cap") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        _with_month_plan(s, "2026-12")                        # 20% × 60.000 = 12.000 < cam kết sau gia hạn
        s.fx.metrics[TEST_CAMP] = SS.metrics(TEST_CAMP, budget=480.0, limited=True)
        s.feed(TEST_CAMP, start, end, 190.0, 17.0)
        r = s.review(datetime(2026, 12, 1, 3, tzinfo=timezone.utc))
        h.check("TU4/F6 hết trần 20% → không kéo dài: không EXTENDED, không T_EXTEND, CHƯA KẾT LUẬN + tạm dừng",
                s.state(tid, datetime(2026, 12, 1, 4, tzinfo=timezone.utc)) != "EXTENDED"
                and not [p for p in r["proposals"] if p.rule_id is R.T_EXTEND]
                and last_result(s).get("verdict") == "INCONCLUSIVE"
                and any("còn trần 20%" in x for x in r["notes"]), str(r["notes"]))
    with F.fake_root(tmp / "inc_refused") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        _with_month_plan(s, "2026-12", budget=100_000.0)
        s.fx.metrics[TEST_CAMP] = SS.metrics(TEST_CAMP, budget=480.0, limited=True)
        s.feed(TEST_CAMP, start, end, 190.0, 17.0)
        r = s.review(datetime(2026, 12, 1, 3, tzinfo=timezone.utc))
        ext = [p for p in r["proposals"] if p.rule_id is R.T_EXTEND]
        if ext:
            s.apply(ext[0], datetime(2026, 12, 1, 5, tzinfo=timezone.utc), state=T.ActionState.PROPOSED)
        r_wait = s.review(datetime(2026, 12, 2, 3, tzinfo=timezone.utc))
        h.check("TU4/F6 T_EXTEND còn chờ → chưa chấm lại, hạn hiệu lực vẫn là hạn cũ",
                bool(ext) and any("chờ lệnh gia hạn" in x for x in r_wait["notes"])
                and last_result(s).get("verdict") is None, str(r_wait["notes"]))
        if ext:
            s.apply(ext[0], datetime(2026, 12, 2, 5, tzinfo=timezone.utc), aid="GA-ZZ-20261202-77",
                    state=T.ActionState.BLOCKED)
            for a in list(s.fx.state.actions.values()):
                if a.proposal.rule_id is R.T_EXTEND and a.state is T.ActionState.PROPOSED:
                    a.state = T.ActionState.BLOCKED
        r_ref = s.review(datetime(2026, 12, 3, 3, tzinfo=timezone.utc))
        res = last_result(s)
        h.check("TU4/F6 T_EXTEND bị chặn → đóng CHƯA KẾT LUẬN (gia hạn không được áp), không chấm ngày camp đã dừng",
                res.get("verdict") == "INCONCLUSIVE" and (res.get("flags") or {}).get("extend_refused") is True
                and s.state(tid, datetime(2026, 12, 3, 4, tzinfo=timezone.utc)) in ("CLOSING", "CLOSED"),
                str((res, r_ref["notes"])))

    # thua sớm
    with F.fake_root(tmp / "lose") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        s.feed(TEST_CAMP, start, end, 480.0, 12.0)
        r7 = s.review(day(9))
        h.check("TU4 thua sớm không bắn trong giai đoạn học / khi < 7 ngày chín",
                not [p for p in r7["proposals"] if p.rule_id is R.T_BRAKE])
        r = s.review(day(19))
        br = [p for p in r["proposals"] if p.rule_id is R.T_BRAKE]
        h.check("TU4 sau 7 ngày học, ≥ 7 ngày chín, cận dưới CI80 > 1,5 × KPI → T_BRAKE tạm dừng camp test + "
                "TEST_RESULT LOSE", len(br) == 1 and br[0].after == "PAUSED" and br[0].direction is T.Direction.DOWN
                and last_result(s).get("verdict") == "LOSE", str(r["notes"]))


# ============================================================================ TU5 dừng
def _stop(h: Harness, tmp: Path) -> None:
    from uac_autopilot import testing_uac as TU
    with F.fake_root(tmp / "hoan") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        out = s.mail(f"HOAN {tid} {s.token('HOAN', tid)}", now=day(5))
        ev = [x["event"] for x in out]
        pz = [x for x in out if x["event"] == "PROPOSED"]
        h.check("TU5 HOAN <mã test> <mã> → TEST_ABORT + đề xuất tạm dừng camp test (ABORTED)",
                ev[0] == "TEST_ABORT" and len(pz) == 1 and pz[0]["campaign_id"] == TEST_CAMP
                and pz[0]["after"] == "PAUSED" and pz[0]["field"] == "status"
                and s.state(tid, day(5, 4)) == "ABORTED", str(ev))
        h.check("TU5 HOAN không bao giờ sinh khoá xoá", _no_remove(out))
    with F.fake_root(tmp / "dung") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        sp = TU.stop_all(s.fx.state, day(22))
        h.check("TU5 DUNG HOAN → stop_all tạm dừng MỌI thực thể test đang mở, kể cả test 20 ngày tuổi; tiền tệ lấy từ "
                "lệnh tạo trên sổ", len(sp) == 1 and sp[0].campaign_id == TEST_CAMP and sp[0].after == "PAUSED"
                and sp[0].currency == F.FAKE_CURRENCY, str(sp))
    with F.fake_root(tmp / "human") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        s.fx.tree.campaigns[TEST_CAMP].status = "PAUSED"           # người tạm dừng trên giao diện
        r = s.review(day(6))
        h.check("TU5 người tạm dừng camp test → test ABORTED, máy không bật lại",
                s.state(tid, day(6, 4)) == "ABORTED" and not [p for p in r["proposals"] if p.rule_id is R.STRUCT_ENABLE],
                str(r["notes"]))


# ============================================================================ TU6 cách A
def _adgroup(h: Harness, tmp: Path) -> None:
    from uac_autopilot import testing_uac as TU
    from autopilot_core import testing as TS
    with F.fake_root(tmp / "a") as fr:
        s = Sim(fr, phi=1.4, parent_limited=False)
        s.mail("TEST ZZ GG M1 quiz", now=day(0))
        tid = s.tid()
        plan = TS.plan_from_dict(s.detail("TEST_PLAN")["plan"])
        h.check("TU6 không đủ 50 × tCPA cho camp riêng → ADGROUP kèm cảnh báo chênh phát hiện được",
                plan.split == "ADGROUP" and plan.warnings, str(plan.warnings))
        s.mail(f"DUYET {tid} {s.token('DUYET', tid)}", now=day(0, 4))
        props = TU.plan(s.ctx(day(0, 5)))
        ag = [p for p in props if p.field is T.Field.AD_GROUP_CREATE]
        spec = ag[0].after["spec"] if ag else {}
        h.check("TU6 T_OPEN = tạo ad group test trong camp cha, mang test_budget_total (giữ chỗ cam kết test)",
                len(ag) == 1 and ag[0].campaign_id == "501" and spec.get("purpose") == "test"
                and spec.get("test_budget_total") and spec.get("test_id") == tid
                and not [p for p in props if p.field is T.Field.DAILY_BUDGET], str(props))
        a = s.apply(ag[0], day(0, 6))
        rec = F.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="test", test_id=tid,
                                      cell=CELL, key_content=(SS.KC,), ad_group_ids=["80055"], action_id=a.action_id,
                                      source_campaign_id=None, parent="501")
        s.fx.created(rec, day(0, 7))
        s.fx.tree.campaigns["501"].ad_groups["80055"] = SS.live_ag("80055", "501", "t", status="PAUSED", kc=(SS.KC,),
                                                                   src="registered")
        s.review(day(1))
        en = [p for p in s.review(day(2))["proposals"] if p.rule_id is R.STRUCT_ENABLE]
        h.check("TU6 bật ad group test trong camp đang chạy: Δ = ngân sách camp − chi TB 7 ngày",
                len(en) == 1 and en[0].field is T.Field.AD_GROUP_STATUS
                and en[0].evidence.get("delta_spend_day") == 300.0, str(en))
        s.apply(en[0], day(2, 5))
        s.fx.tree.campaigns["501"].ad_groups["80055"].status = "ENABLED"
        total = float(spec["test_budget_total"])
        s.fx.network = [SS.nday("501", "80055", day(2 + i).date(), total / 6.0, 3.0) for i in range(6)]
        r = s.review(day(8))
        br = [p for p in r["proposals"] if p.rule_id is R.T_BRAKE]
        h.check("TU6 chi dự phóng (chi đo + TB 3 ngày × 3 ngày trễ) chạm ngân sách test → PAUSE_BUDGET tạm dừng ad "
                "group test", len(br) == 1 and br[0].field is T.Field.AD_GROUP_STATUS
                and br[0].after["status"] == "PAUSED" and s.detail("TEST_CHECK").get("interim") == "PAUSE_BUDGET",
                f"{s.detail('TEST_CHECK')} {r['notes']}")
    # testing F1 (vòng chốt) — đầu-cuối: ad group test CPI tốt (60 chuyển đổi / ngày) tiêu hết ngân sách test trong 6
    # ngày → tạm dừng → chấm trên cửa sổ ĐANG CHẠY (không LOSE_VOLUME vì những ngày đã dừng) ngay khi số chín (ngày dừng +
    # data_lag) → TEST_CLOSE → ô nhả suất, yêu cầu TEST mới cùng ô được nhận
    with F.fake_root(tmp / "a_e2e") as fr:
        s = Sim(fr, phi=1.4, parent_limited=False)
        s.mail("TEST ZZ GG M1 quiz", now=day(0))
        tid = s.tid()
        s.mail(f"DUYET {tid} {s.token('DUYET', tid)}", now=day(0, 4))
        ag = [p for p in TU.plan(s.ctx(day(0, 5))) if p.field is T.Field.AD_GROUP_CREATE]
        spec = ag[0].after["spec"]
        a = s.apply(ag[0], day(0, 6))
        s.fx.created(F.struct_created_record(campaign_id="501", kind="ad_group_create", purpose="test", test_id=tid,
                                             cell=CELL, key_content=(SS.KC,), ad_group_ids=["80055"],
                                             action_id=a.action_id, source_campaign_id=None, parent="501"), day(0, 7))
        s.fx.tree.campaigns["501"].ad_groups["80055"] = SS.live_ag("80055", "501", "t", status="PAUSED", kc=(SS.KC,),
                                                                   src="registered")
        s.review(day(1))
        en = [p for p in s.review(day(2))["proposals"] if p.rule_id is R.STRUCT_ENABLE]
        s.apply(en[0], day(2, 5))
        s.fx.tree.campaigns["501"].ad_groups["80055"].status = "ENABLED"
        total = float(spec["test_budget_total"])
        s.fx.network = [SS.nday("501", "80055", day(9 + i).date(), total / 6.0, 60.0) for i in range(6)]
        br = [p for p in s.review(day(15))["proposals"] if p.rule_id is R.T_BRAKE]
        ok_br = bool(br) and s.detail("TEST_CHECK").get("interim") == "PAUSE_BUDGET"
        if br:
            s.apply(br[0], day(15, 5))
            s.fx.tree.campaigns["501"].ad_groups["80055"].status = "PAUSED"
        closed_on = None
        for n in range(16, 40):
            s.review(day(n))
            if s.state(tid, day(n)) == "CLOSED":
                closed_on = n
                break
        res = s.detail("TEST_RESULT")
        h.check("testing F1 e2e: ad group test chạm ngân sách ngày 15 → tạm dừng; chấm trên cửa sổ đang chạy ngay khi số "
                "chín (≤ ngày 19), không LOSE_VOLUME, không kéo dài, TEST_CLOSE",
                ok_br and closed_on is not None and closed_on <= 19 and res.get("verdict") in ("WIN", "WIN_UNMEASURED")
                and (res.get("flags") or {}).get("budget_paused"), str((closed_on, res)))
        nxt = s.mail("TEST ZZ GG M1 glyph", now=day(20))
        h.check("testing F1 e2e: sau TEST_CLOSE, yêu cầu TEST mới cùng ô được nhận (không TEST_OPEN_CAP)",
                "TEST_OPEN_CAP" not in str(nxt) and any(x.get("event") == "TEST_REQUEST" for x in nxt), str(nxt)[:300])


def _opened_with_cut(s: Sim, cut_state: T.ActionState) -> tuple[str, list[T.Proposal]]:
    """Mở test cách B (camp cha bị ngân sách giữ → cặp lệnh hạ); lệnh hạ ở `cut_state`; camp test đã tạo (PAUSED)."""
    from uac_autopilot import testing_uac as TU
    s.mail("TEST ZZ GG M1 quiz 21 ngày CAMP", now=day(0))
    tid = s.tid()
    s.mail(f"DUYET {tid} {s.token('DUYET', tid)}", now=day(0, 4))
    props = TU.plan(s.ctx(day(0, 5)))
    opn = [p for p in props if p.field is T.Field.CAMPAIGN_CLONE]
    cut = [p for p in props if p.field is T.Field.DAILY_BUDGET]
    a_open = s.apply(opn[0], day(0, 6), aid="GA-ZZ-20261106-03")
    for p in cut:
        s.apply(p, day(0, 6), aid="GA-ZZ-20261106-04", state=cut_state)
    spec = opn[0].after["spec"]
    rec = F.struct_created_record(campaign_id=TEST_CAMP, purpose="test", test_id=tid, cell=CELL, key_content=(SS.KC,),
                                  language=None, ad_group_ids=[TEST_AG], daily_budget=spec["daily_budget"],
                                  end_date=spec["end_date"], action_id=a_open.action_id, generation=1)
    s.fx.created(rec, day(0, 7))
    ad = SS.live_ad("90009", TEST_AG, TEST_CAMP, h=SS.QH, d=SS.QD, images=[SS.ASSET + "5001"],
                    videos=[SS.ASSET + "5002"])
    s.fx.tree.campaigns[TEST_CAMP] = SS.live_camp(TEST_CAMP, rec["name"], status="PAUSED",
                                                  budget=spec["daily_budget"], cell=CELL, registered=True,
                                                  end_date=spec["end_date"],
                                                  ags=[SS.live_ag(TEST_AG, TEST_CAMP, "q", kc=(SS.KC,),
                                                                  src="registered", ads=[ad])])
    s.fx.metrics[TEST_CAMP] = SS.metrics(TEST_CAMP, budget=spec["daily_budget"], spend_avg7=None)
    return tid, cut


def _review_fixes(h: Harness, tmp: Path) -> None:
    """Các phát hiện review đã vá (testing F3 / F4 / F5 / F7, money F3)."""
    from uac_autopilot import approvals as AP
    from uac_autopilot._selftests import selftest_approvals_exec as SAE
    from uac_autopilot import testing_uac as TU
    import dataclasses as _dcf
    # testing F2 (vòng chốt) — đầu-cuối: camp test THẮNG mà camp cha không có đòn tạo ad group (không gộp được), gia hạn
    # bị writer từ chối → camp tới hạn thì TEST_CLOSE + việc tay, ô nhả suất (không kẹt JUDGED mãi)
    with F.fake_root(tmp / "f2_nolever") as fr:
        s = Sim(fr)
        tid = s.open_camp_test()
        mc0 = s.fx.ctl.campaigns["501"]
        s.fx.ctl.campaigns["501"] = _dcf.replace(mc0, allowed_levers=tuple(
            x for x in mc0.allowed_levers if str(getattr(x, "value", x)) != "ad_group_create"))
        s.feed(TEST_CAMP, day(2).date(), date(2026, 11, 26), 480.0, 60.0)
        d1 = datetime(2026, 12, 1, 3, tzinfo=timezone.utc)
        r = s.review(d1)
        for p in r["proposals"]:
            if p.rule_id is R.T_EXTEND:
                s.apply(p, d1, state=T.ActionState.REFUSED)
        win = s.detail("TEST_RESULT").get("verdict")
        d3 = datetime(2026, 12, 3, 3, tzinfo=timezone.utc)
        r3 = s.review(d3)
        d15 = datetime(2026, 12, 15, 3, tzinfo=timezone.utc)
        s.review(d15)
        h.check("testing F2 e2e: THẮNG, không gộp được (thiếu đòn tạo ad group) + gia hạn bị từ chối → TEST_CLOSE + việc "
                "tay, ô nhả suất",
                win in ("WIN", "WIN_UNMEASURED") and s.state(tid, d15) == "CLOSED"
                and any(p.rule_id is R.T_MERGE and (p.evidence or {}).get("merge_failed") for p in r3["proposals"])
                and not TU.open_test_cells(s.fx.state, d15), str((win, s.state(tid, d15), r3["notes"])))
    # testing F3: lệnh hạ camp cha kết thúc mà không áp → không bật camp test (không cộng thêm tiền vào ô) + đề xuất lại
    for st in (T.ActionState.BLOCKED, T.ActionState.EXPIRED, T.ActionState.REFUSED):
        with F.fake_root(tmp / f"cut_{st.value}") as fr:
            s = Sim(fr)
            tid, cut = _opened_with_cut(s, st)
            r = s.review(day(1))
            en = [p for p in r["proposals"] if p.rule_id is R.STRUCT_ENABLE]
            rc = [p for p in r["proposals"] if p.rule_id is R.T_OPEN and p.field is T.Field.DAILY_BUDGET]
            h.check(f"testing F3: lệnh hạ camp cha {st.value} → KHÔNG bật camp test, đề xuất lại lệnh hạ",
                    bool(cut) and not en and len(rc) == 1 and rc[0].direction is T.Direction.DOWN
                    and (rc[0].evidence or {}).get("recut_of") == "GA-ZZ-20261106-04", str((en, rc, r["notes"])))
    with F.fake_root(tmp / "cut_rejected") as fr:
        s = Sim(fr)
        tid, cut = _opened_with_cut(s, T.ActionState.REJECTED)
        r = s.review(day(1))
        h.check("testing F3: người TỪ CHỐI lệnh hạ → không bật, không tự đề xuất lại (việc của người)",
                not [p for p in r["proposals"] if p.rule_id in (R.STRUCT_ENABLE, R.T_OPEN)]
                and any("người đã từ chối" in x for x in r["notes"]), str(r["notes"]))
        # testing F3 (vòng chốt): người từ chối lệnh hạ → test tự ABORTED (không kẹt OPENING tới ngày 60): nhả suất ô
        h.check("testing F3: người TỪ CHỐI lệnh hạ → test tự ABORTED, ô nhả suất, thực thể test hết đóng băng",
                s.state(tid, day(1)) == "ABORTED" and not TU.open_test_cells(s.fx.state, day(1))
                and not TU.frozen_entities_at(s.fx.state, day(1)), str((s.state(tid, day(1)), r["notes"])))
    # testing F3 (vòng chốt): camp cha bị ngân sách giữ mà máy KHÔNG dựng được lệnh hạ — (a) thiếu đòn daily_budget,
    # (b) không đọc được ngân sách live lúc lập T_OPEN — vẫn KHÔNG bật camp test; tới hạn chưa bật → tự ABORTED
    def _no_lever(s_: Sim) -> None:
        mc_ = s_.fx.ctl.campaigns["501"]
        s_.fx.ctl.campaigns["501"] = _dcf.replace(mc_, allowed_levers=tuple(
            x for x in mc_.allowed_levers if str(getattr(x, "value", x)) != "daily_budget"))

    def _no_budget(s_: Sim) -> None:
        s_.fx.tree.campaigns["501"].budget = None
        s_.fx.metrics["501"].budget = None
    for lbl, mut in (("thiếu đòn daily_budget", _no_lever), ("không đọc được ngân sách live", _no_budget)):
        with F.fake_root(tmp / f"f3_{mut.__name__}") as fr:
            s = Sim(fr)                                         # camp cha LIMITED (D01)
            s.mail("TEST ZZ GG M1 quiz 21 ngày CAMP", now=day(0))
            tid = s.tid()
            s.mail(f"DUYET {tid} {s.token('DUYET', tid)}", now=day(0, 4))
            mut(s)
            props = TU.plan(s.ctx(day(0, 5)))
            opn = [p for p in props if p.field is T.Field.CAMPAIGN_CLONE]
            ok_open = len(opn) == 1 and not [p for p in props if p.field is T.Field.DAILY_BUDGET] \
                and opn[0].evidence.get("parent_limited") is True
            if opn:
                a_open = s.apply(opn[0], day(0, 6))
                spec = opn[0].after["spec"]
                rec = F.struct_created_record(campaign_id=TEST_CAMP, purpose="test", test_id=tid, cell=CELL,
                                              key_content=(SS.KC,), language=None, ad_group_ids=[TEST_AG],
                                              daily_budget=spec["daily_budget"], end_date=spec["end_date"],
                                              action_id=a_open.action_id, generation=1)
                s.fx.created(rec, day(0, 7))
                s.fx.tree.campaigns[TEST_CAMP] = SS.live_camp(TEST_CAMP, rec["name"], status="PAUSED",
                                                              budget=spec["daily_budget"], cell=CELL, registered=True,
                                                              end_date=spec["end_date"],
                                                              ags=[SS.live_ag(TEST_AG, TEST_CAMP, "q", kc=(SS.KC,),
                                                                              src="registered")])
                s.fx.metrics[TEST_CAMP] = SS.metrics(TEST_CAMP, budget=spec["daily_budget"], spend_avg7=None)
            r1 = s.review(day(1))
            h.check(f"testing F3: camp cha bị ngân sách giữ, {lbl} → T_OPEN ghi parent_limited, KHÔNG bật camp test",
                    ok_open and not [p for p in r1["proposals"] if p.rule_id is R.STRUCT_ENABLE]
                    and any("không bật camp test" in x for x in r1["notes"]), str((ok_open, r1["notes"])))
            r60 = s.review(day(60))
            h.check(f"testing F3: {lbl}, tới hạn mà camp test chưa bật → tự ABORTED, ô nhả suất",
                    s.state(tid, day(60)) == "ABORTED" and not TU.open_test_cells(s.fx.state, day(60)),
                    str((s.state(tid, day(60)), r60["notes"])))
    # testing F5 + money F3: thực thể đã tạo → bật NGAY trong lượt ghi TEST_OPEN; Δ chi = ngân sách live, phần giữ chỗ
    # đã tính vào dự phóng ô ghi riêng (reserved_daily_counted) cho phép phong bì
    with F.fake_root(tmp / "same_round") as fr:
        s = Sim(fr)
        tid, _cut = _opened_with_cut(s, T.ActionState.EXECUTED)
        s.fx.cells[CELL] = SimpleNamespace(spend_mtd=10000.0, regime=None, test_reserved_daily=480.0,
                                           test_reserve_unspent_daily=480.0)
        r = s.review(day(1))
        en = [p for p in r["proposals"] if p.rule_id is R.STRUCT_ENABLE]
        opened = [x for x in r["lines"] if x.get("event") == "TEST_OPEN"]
        budget = s.fx.tree.campaigns[TEST_CAMP].budget
        ev = en[0].evidence if en else {}
        h.check("testing F5: TEST_OPEN và lệnh bật camp test trong CÙNG lượt (không mất thêm một ngày phục vụ)",
                len(opened) == 1 and len(en) == 1, str((opened, en, r["notes"])))
        h.check("money F3: Δ chi khi bật = ngân sách live của camp test (I3, không bao giờ 0); phần giữ chỗ đã cộng vào "
                "dự phóng ô ghi riêng ở reserved_daily_counted (phép phong bì không đếm hai lần)",
                float(budget) > 0 and ev.get("delta_spend_day") == float(budget)
                and ev.get("reserved_daily_counted") == min(480.0, float(budget)), str(ev))
    # testing F5 (vòng chốt): T0 là thứ Sáu, G19 hoãn lệnh bật sang thứ Hai (ngày 3) → máy neo lại hạn camp test = ngày bật
    # thật + days_planned (MỘT T_EXTEND anchor) → số ngày phục vụ ≥ days_planned, days_scored ≥ days_planned − burn-in
    with F.fake_root(tmp / "anchor") as fr:
        from autopilot_core import testing as TS_
        s = Sim(fr)
        tid, _cut = _opened_with_cut(s, T.ActionState.EXECUTED)
        en = [p for p in s.review(day(1))["proposals"] if p.rule_id is R.STRUCT_ENABLE]
        s.review(day(2))
        s.apply(en[0], day(3, 5))                               # thứ Hai
        s.fx.tree.campaigns[TEST_CAMP].status = "ENABLED"
        plan = TS_.plan_from_dict(s.detail("TEST_PLAN")["plan"])
        r4 = s.review(day(4))
        anc = [p for p in r4["proposals"] if p.rule_id is R.T_EXTEND and p.evidence.get("anchor")]
        want = (day(3).date() + timedelta(days=int(plan.days_planned))).isoformat()
        h.check("testing F5: bật trễ (G19 hoãn sang thứ Hai) → một T_EXTEND neo hạn = ngày bật + days_planned",
                len(anc) == 1 and anc[0].after == want, str([(p.rule_id, p.after, p.evidence) for p in r4["proposals"]]))
        if anc:
            s.apply(anc[0], day(4, 5))
        end, _d = TU._effective_end(s.fx.state, tid, plan)
        b = float(plan.budget_daily)
        s.feed(TEST_CAMP, day(3).date(), end - timedelta(days=1), b, b / (0.9 * float(plan.criteria["kpi"])))
        scored = None
        for n in range(5, 45):
            s.review(day(n))
            if s.detail("TEST_RESULT"):
                scored = (s.detail("TEST_CHECK").get("numbers") or {}).get("days_scored")
                break
        h.check("testing F5: số ngày phục vụ ≥ days_planned và days_scored ≥ days_planned − 7 (không mất ngày vì bật trễ), "
                "không lặp lệnh neo", (end - day(3).date()).days >= int(plan.days_planned)
                and scored is not None and int(scored) >= int(plan.days_planned) - 7
                and not [p for p in s.review(day(n + 1))["proposals"] if p.evidence.get("anchor")],
                str((end, scored)))
    # testing F7: chủ đề trong ngoặc kép trùng nhãn content theme đã khai → chủ đề đã khai (thuật ngữ theo ngôn ngữ)
    with F.fake_root(tmp / "quoted") as fr:
        s = Sim(fr)
        s.mail('TEST ZZ GG M1 "Luyện đề giả" 21 ngày CAMP', now=day(0))
        req = s.detail("TEST_REQUEST")
        rq = req.get("request") or {}
        h.check("testing F7: \"<nhãn chủ đề đã khai>\" cú pháp cứng → theme = tên chủ đề, không thành thuật ngữ nguyên văn",
                rq.get("theme") == SS.KC and not rq.get("theme_quoted"), str(req)[:300])
    # structure R4: control bật allow_test nhưng chưa khai copy_policy → từ chối ngay lúc yêu cầu (không lập phiếu)
    with F.fake_root(tmp / "no_copy_policy") as fr:
        import dataclasses as _dc
        s = Sim(fr)
        s.fx.ctl = _dc.replace(s.fx.ctl, copy_policy=None)
        out = s.mail("TEST ZZ GG M1 quiz 21 ngày CAMP", now=day(0))
        h.check("structure R4: thiếu copy_policy → TEST_SETUP, không TEST_REQUEST / TEST_PLAN",
                [((x.get("detail") or {}).get("code")) for x in out] == ["TEST_SETUP"] and not s.fx.state.test_lines,
                str(out)[:300])
    # testing F4: hai yêu cầu TEST trong CÙNG một lượt đọc thư thấy nhau (mã test khác nhau, trần đếm cả yêu cầu vừa ghi)
    with F.fake_root(tmp / "inbox") as fr:
        s = Sim(fr)
        eff = s.fx.C.effective_control(s.fx.ctl, s.fx.state)
        box = F.FakeMailbox()
        box.add_reply(thread_id="thr1", received_at=T0, from_addr=SAE._directory().approvers["ZzLead1"].emails[0],
                      text="TEST ZZ GG M1 quiz 21 ngày CAMP\nTEST ZZ GG M1 glyph 21 ngày CAMP")
        out = AP.process_inbox(CODE, box, ledger=s.fx.state, directory=SAE._directory(), policy=s.fx.pol, keys=KEYS,
                               now=T0, thread_ids=["thr1"], codes={CODE}, control=eff, test_design=None)
        reqs = [x["detail"]["test_id"] for x in out if x.get("event") == "TEST_REQUEST"]
        caps = [x for x in out if x.get("event") == "ALERT" and "TEST_OPEN_CAP" in str(x.get("detail"))]
        h.check("testing F4: một thư hai dòng TEST cùng ô → một yêu cầu + TEST_OPEN_CAP (không hai yêu cầu chung mã)",
                len(reqs) == 1 and len(caps) == 1, str([(x.get("event"), (x.get("detail") or {}).get("test_id"))
                                                        for x in out]))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("testing")
    with F.no_network():
        for name, fn in (("request", _request), ("open", _open), ("verdicts", _verdicts), ("stop", _stop),
                         ("adgroup", _adgroup), ("review_fixes", _review_fixes)):
            h.guarded(f"khối {name} chạy hết", lambda fn=fn, name=name: fn(h, tmp / name))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    with tempfile.TemporaryDirectory() as d:
        r = run(Path(d))
    for f in r.failures:
        print("  ✗", f)
    print(f"testing: {r.passed}/{r.total} đạt")
    sys.exit(0 if r.passed == r.total else 1)
