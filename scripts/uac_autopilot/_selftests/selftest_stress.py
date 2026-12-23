"""Selftest nhóm `stress` — stress test UAC Autopilot bằng các tình huống như thực tế (Leader MKT yêu cầu 10/11/2026).

Mỗi kịch bản dựng sản phẩm giả ZZ trong thư mục tạm (fakes.fake_root), ghi CSV đúng khuôn google_ads_pull, kích hoạt
GIẢ (4 mã băm + CONTROL_ACTIVATE), rồi chạy THẬT các lượt của engine (`run.cycle` MAIN/POLL/AUTO_UP/REFRESH, hoặc
`policy`/`classify`/`guards`/`approvals` khi câu hỏi nằm gọn ở một tầng) với `fakes.FakeGoogleAdsClient` +
`fakes.FakeMailbox`. Không mạng, không Google thật, không gửi thư, không đọc cây dữ liệu thật.

Mỗi kịch bản ghi một quan sát {mã câu, kịch bản, kỳ vọng của một UA giỏi, hành vi thực, ĐÚNG/SAI} — bảng này là nguồn
của báo cáo `products/<MÃ>/Reports/UA/uac-autopilot-stress-test_<ngày>.md`. Phép nào trượt = engine hành xử SAI.

Chạy riêng (in bảng quan sát JSON):
    python scripts/uac_autopilot/_selftests/selftest_stress.py [--only Q01,Q02] [--json-out <file>]
Mọi giá trị là GIẢ (ZZ, ô M1/M2, tiền tệ XYZ của fakes).
"""
from __future__ import annotations

import copy
import dataclasses
import json
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

COMMIT = "a" * 40
LEAD1 = f"lead1@{fakes.FAKE_DOMAIN}"
LEAD2 = f"lead2@{fakes.FAKE_DOMAIN}"
OWNER = f"owner@{fakes.FAKE_DOMAIN}"
WED = date(2026, 11, 4)          # thứ Tư — ngày được tự tăng
FRI = date(2026, 11, 6)          # thứ Sáu — cấm tự tăng


# ============================================================================= bộ công cụ
def _R():
    from uac_autopilot import run
    return run


def now_at(d: date, hh: int = 10, mm: int = 5) -> datetime:
    """Giờ tường của lịch giả (Etc/GMT-7 = UTC+7) → UTC."""
    return datetime(d.year, d.month, d.day, hh, mm, tzinfo=timezone.utc) - timedelta(hours=7)


class Obs:
    """Bảng quan sát: mỗi phép check ghi thêm một dòng cho báo cáo."""

    def __init__(self, h: Harness):
        self.h = h
        self.rows: list[dict[str, Any]] = []

    def check(self, q: str, scenario: str, expect: str, observed: Any, ok: Any) -> bool:
        obs = observed if isinstance(observed, str) else json.dumps(observed, ensure_ascii=False, default=str)
        self.rows.append({"q": q, "scenario": scenario, "expect": expect, "observed": obs, "ok": bool(ok)})
        return self.h.check(f"{q} {scenario} — {expect}", ok, obs[:600])


def _write_user_ads(code: str, as_of: date) -> None:
    from uac_autopilot._selftests import selftest_e2e as E2E
    E2E._write_user_ads(code, as_of)


def set_projects(fr: fakes.FakeRoot, **kv: Any) -> None:
    p = fr.root / "config" / "projects.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d["projects"][fakes.FAKE_CODE].update(kv)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    fakes._clear_scope_caches()


def specs(**over: dict) -> list[fakes.CampaignSpec]:
    """501 binding ở tCPA 9,5 (KPI 10) · 502 rẻ, bị giới hạn ngân sách (ứng viên scale) · 503 (ô M2) rẻ, giới hạn
    ngân sách · 601 app sản phẩm khác cùng tài khoản. Không có camp người quản chưa gán ô (509) trừ khi thêm."""
    sp = [s for s in fakes.default_campaign_specs() if s.campaign_id != "509"]
    for s in sp:
        if s.campaign_id == "502":
            s.installs_per_day, s.cpi, s.budget, s.tcpa = 110, 6.0, 600.0, 9.0
        if s.campaign_id == "503":
            s.installs_per_day, s.cpi, s.budget, s.tcpa = 80, 5.0, 400.0, 9.0
    for cid, kv in over.items():
        for s in sp:
            if s.campaign_id == cid:
                for k, v in kv.items():
                    setattr(s, k, v)
    return sp


def control(mode: str = "AUTO", *, levers503: Optional[list[str]] = None, mutate: Optional[Callable] = None) -> dict:
    c = fakes.sample_control(mode=mode)
    if levers503 is not None:
        for camp in c["campaigns"]:
            if camp["campaign_id"] == "503":
                camp["allowed_levers"] = list(levers503)
    if mutate:
        mutate(c)
    return c


def with_months(*months: str) -> Callable[[dict], None]:
    """mutate control: thêm kế hoạch tháng (cùng KPI / ngân sách tháng của tháng mẫu) cho mọi ô."""
    def _m(c: dict) -> None:
        for cell in c["cells"]:
            tpl = dict(cell["plan"][0])
            have = {p["month"] for p in cell["plan"]}
            for mo in months:
                if mo not in have:
                    cell["plan"].append(dict(tpl, month=mo))
    return _m


def activate(fr: fakes.FakeRoot, raw: dict, at: datetime) -> dict:
    """Kích hoạt GIẢ: control.activation = 4 mã băm tính được + dòng CONTROL_ACTIVATE (kèm commit)."""
    from uac_autopilot import config, ledger
    fr.write_control(raw)
    ctx = config.product_ctx(fakes.FAKE_CODE)
    pol = config.load_policy(fakes.FAKE_CODE)
    ctl = config.load_control(fakes.FAKE_CODE, ctx)
    h = config.computed_hashes(ctl, pol, config.load_approvers())
    raw["activation"].update(h)
    raw["activation"].update(requested_by="ZzOwner", requested_at=at.isoformat())
    fr.write_control(raw)
    ledger.append(fakes.FAKE_CODE, {"event": T.LedgerEvent.CONTROL_ACTIVATE.value, "product": fakes.FAKE_CODE,
                                    "actor": "human:ZzOwner", "approval": {"verb": "KICHHOAT", "by": "ZzOwner"}, **h,
                                    "detail": {"hashes": h, "commit": COMMIT}},
                  key=fakes.FAKE_SECRET_KEYS["ledger"], now=at)
    return h


def session(slot: T.RunSlot, now: datetime, **kw: Any):
    base = dict(is_runner=True, host="FAKE-RUNNER", user="uacrunner", worktree=(True, COMMIT),
                bot_identities=[fakes.FAKE_BOT])
    base.update(kw)
    return _R().open_session(fakes.FAKE_CODE, slot=slot, now=now, **base)


def seed_bot_change(cid: str, at: datetime, field: T.Field, before: Any, after: Any, *,
                    rule: T.RuleId = T.RuleId.R3_REPAIR_BUDGET, n: int = 90, approver: Optional[str] = None) -> str:
    """Một lần bot đã ghi (PROPOSED → APPROVED → INTENT → EXECUTED) ở thời điểm `at`. Trả action_id."""
    from uac_autopilot import ledger as L
    from uac_autopilot._selftests import selftest_approvals_exec as SA
    s = session(T.RunSlot.ADHOC, at)
    aid = f"GA-{fakes.FAKE_CODE}-{at:%Y%m%d}-{n:02d}"
    prop = SA._proposal(cid, field, before, after, rule=rule)
    act = SA._action(aid, prop, cls=T.ActionClass.AUTO, state=T.ActionState.PROPOSED)
    ents = [L.action_entry(T.LedgerEvent.PROPOSED, act, s.run, s.hashes, actor="system"),
            L.action_entry(T.LedgerEvent.APPROVED, act, s.run, s.hashes,
                           actor=f"human:{approver}" if approver else "system"),
            L.action_entry(T.LedgerEvent.INTENT, act, s.run, s.hashes, actor="system"),
            L.action_entry(T.LedgerEvent.EXECUTED, act, s.run, s.hashes, actor="system",
                           readback={"ok": True, "value": after})]
    _R().append_lines(s, ents)
    return aid


def ping_approver(at: datetime, handle: str = "ZzLead1") -> None:
    """Một dòng sổ có người duyệt tương tác (G21 dead-man còn tươi)."""
    from uac_autopilot import ledger
    ledger.append(fakes.FAKE_CODE, {"event": T.LedgerEvent.ALERT.value, "product": fakes.FAKE_CODE,
                                    "actor": f"human:{handle}", "detail": {"note": "stress: người duyệt tương tác"}},
                  key=fakes.FAKE_SECRET_KEYS["ledger"], now=at)


def world(fr: fakes.FakeRoot, as_of: date, sp: Optional[list] = None, *, mode: str = "AUTO",
          raw_control: Optional[dict] = None, days: int = 75, ga4: bool = True, touch: bool = True,
          ping: bool = True, **kw: Any) -> list[fakes.CampaignSpec]:
    """Thế giới chuẩn: ZZ có GA4 cấp camp, 75 ngày số, đã kích hoạt `mode`, 3 camp đã từng được bot chạm (30 ngày
    trước — ngoài mọi cooldown), người duyệt tương tác hôm qua."""
    set_projects(fr, ga4_dataset="fake-proj.analytics_0")
    sp = sp if sp is not None else specs()
    fakes.make_scenario(fr, as_of=as_of, days=days, specs=sp, with_ga4=ga4, human_edit=False, **kw)
    fakes.write_productperf(fr, fakes.FAKE_CODE, as_of - timedelta(days=90), as_of - timedelta(days=1))
    _write_user_ads(fakes.FAKE_CODE, as_of)
    activate(fr, raw_control or control(mode), now_at(as_of - timedelta(days=35)))
    if touch:
        for i, cid in enumerate(("501", "502", "503")):
            seed_bot_change(cid, now_at(as_of - timedelta(days=30), 10, 10 + i), T.Field.DAILY_BUDGET, 1000.0,
                            1000.0, n=90 + i)
    if ping:
        ping_approver(now_at(as_of - timedelta(days=1)))
    return sp


def client(sp: list, now: datetime) -> fakes.FakeGoogleAdsClient:
    return fakes.FakeGoogleAdsClient.from_specs(sp, clock=lambda: now)


def find(actions, cid: str, rule_prefix: str = ""):
    for a in actions:
        if str(a.proposal.campaign_id) == cid and a.proposal.rule_id.value.startswith(rule_prefix):
            return a
    return None


def brief(a) -> dict[str, Any]:
    if a is None:
        return {}
    p = a.proposal
    return {"id": a.action_id, "camp": p.campaign_id, "rule": p.rule_id.value,
            "field": p.field.value if p.field else None, "before": p.before, "after": p.after,
            "step_pct": p.step_pct, "class": a.classification.action_class.value,
            "reasons": list(a.classification.reasons or [])[:6], "state": a.state.value,
            "guards_fail": [(g.guard_id.value, g.reason) for g in a.guards if not g.passed][:4]}


def thread_of(sess) -> str:
    from uac_autopilot import approvals
    ts = sorted(approvals.thread_ids_from_lines(sess.lines))
    return ts[-1] if ts else "thread-x"


def token(sess, act, verb: T.ApprovalVerb = T.ApprovalVerb.DUYET) -> str:
    return _R().tokens_for(sess, [sess.ledger.actions[act.action_id]], verb)[act.action_id]


def state_of(sess, aid: str) -> Optional[str]:
    _R().reload_ledger(sess)
    a = sess.ledger.actions.get(aid)
    return a.state.value if a else None


# ============================================================================= Q01 — tăng 30% ngân sách
def _q01(o: Obs, tmp: Path) -> None:
    R = _R()
    sc = "502 + 503 rẻ (CPI ≈ 0,55 × KPI), bị giới hạn ngân sách, chất lượng XANH, thứ Tư 10:05, chế độ AUTO"
    with fakes.fake_root(tmp / "q01", control_mode="AUTO") as fr:
        sp = world(fr, WED, specs(**{"501": {"tcpa": 9.0, "cpi": 8.6}}))
        cl, box = client(sp, now_at(WED)), fakes.FakeMailbox()
        s = session(T.RunSlot.MAIN, now_at(WED))
        a = R.cycle(s, client=cl, mailbox=box)["analysis"]
        up2, up3 = find(a.actions, "502", "R4"), find(a.actions, "503", "R4")
        o.check("Q01", sc, "máy KHÔNG đề xuất +30%: một bước R4 = +20% (trần AUTO)",
                [brief(up2), brief(up3)],
                up3 is not None and abs((up3.proposal.step_pct or 0) - 20.0) < 0.01)
        o.check("Q01", sc, "bước +20% trong phong bì tháng → lớp AUTO, chờ VETO 120 phút (không ghi ngay)",
                brief(up3), up3 is not None and up3.classification.action_class is T.ActionClass.AUTO
                and up3.state is T.ActionState.PENDING_VETO and up3.veto_deadline is not None
                and abs((datetime.fromisoformat(up3.veto_deadline) - now_at(WED)).total_seconds() - 7200) < 5)
        o.check("Q01", sc, "Σ ngân sách ô vượt trần ngày (1,10 × ngân sách tháng ÷ số ngày) → chặn lệnh tăng đó",
                brief(up2), up2 is not None and any(g.guard_id.value == "G15" and not g.passed for g in up2.guards))
        o.check("Q01", sc, "10:05 chưa ghi lệnh tăng nào lên Google", cl.value("503", "daily_budget"),
                abs(cl.value("503", "daily_budget") - 400.0) < 0.01)
        # VETO trước 12:00 chặn; không VETO → 12:00 chạy
        s12 = session(T.RunSlot.AUTO_UP, now_at(WED, 12, 1))
        o12 = R.cycle(s12, client=cl, mailbox=box)
        st3 = state_of(s12, up3.action_id) if up3 else None
        o.check("Q01", sc, "12:01 lượt AUTO_UP: thư báo lúc 10:05 → hạn VETO 12:05 chưa tới → CHƯA chạy (đủ 120 phút)",
                {"state": st3, "results": [(r.action_id, r.state.value) for r in o12.get("results") or []]},
                st3 == "PENDING_VETO")
        sp30 = session(T.RunSlot.POLL, now_at(WED, 12, 30))
        R.cycle(sp30, client=cl, mailbox=box)
        st3b = state_of(sp30, up3.action_id) if up3 else None
        o.check("Q01", sc, "lượt kế tiếp sau hạn VETO (POLL 12:30) → AUTO tăng chạy, đọc lại khớp (không để hết hạn 24 giờ)",
                {"state": st3b, "live": cl.value("503", "daily_budget"),
                 "why": [(x.get("event"), x.get("note"), [(g.get("guard_id"), g.get("reason")) for g in
                                                          (x.get("guards") or []) if g.get("outcome") != "PASS"][:3])
                         for x in sp30.lines if x.get("action_id") == (up3.action_id if up3 else "")
                         and x.get("event") not in ("APPROVED", "PROPOSED", "NOTIFIED")][-2:]},
                st3b == "EXECUTED" and abs(cl.value("503", "daily_budget") - 480.0) < 0.01)
        # luỹ kế: bước 2 sau 7 ngày, bước 3 bị cắt ở +50%/21 ngày
        from uac_autopilot import classify
        a2 = R.analyze(session(T.RunSlot.ADHOC, now_at(WED, 16, 0)))
        nxt = find(a2.actions, "503", "R4") if a2.actions else None
        props = [p for p in (a2.plan.proposals if a2.plan else []) if p.campaign_id == "503" and p.field]
        o.check("Q01", sc, "cùng ngày (cooldown 7 ngày) máy không đề xuất bước +20% thứ hai",
                [(p.rule_id.value, p.before, p.after) for p in props],
                not any(p.rule_id.value.startswith("R4") for p in props))
    # 501 cùng lúc được hạ tCPA (AUTO) → 503 tăng vượt nhịp ≤ 40% camp/3 ngày
    with fakes.fake_root(tmp / "q01s", control_mode="AUTO") as fr:
        sp = world(fr, WED)
        cl, box = client(sp, now_at(WED)), fakes.FakeMailbox()
        a = R.cycle(session(T.RunSlot.MAIN, now_at(WED)), client=cl, mailbox=box)["analysis"]
        up3 = find(a.actions, "503", "R4")
        sp30 = session(T.RunSlot.POLL, now_at(WED, 12, 30))
        R.cycle(sp30, client=cl, mailbox=box)
        st = state_of(sp30, up3.action_id) if up3 else None
        o.check("Q01", "như trên nhưng 501 vừa được hạ tCPA AUTO lúc 10:05 (3 camp được quản)",
                "không đổi quá 40% camp được quản trong 3 ngày: lệnh tăng 503 bị guard nhịp chặn, không ghi",
                {"state": st, "live503": cl.value("503", "daily_budget"), "live501": cl.value("501", "target_cpa")},
                st in ("ABORTED", "BLOCKED") and abs(cl.value("503", "daily_budget") - 400.0) < 0.01)
    # VETO
    with fakes.fake_root(tmp / "q01v", control_mode="AUTO") as fr:
        sp = world(fr, WED, specs(**{"501": {"tcpa": 9.0, "cpi": 8.6}}))
        cl, box = client(sp, now_at(WED)), fakes.FakeMailbox()
        s = session(T.RunSlot.MAIN, now_at(WED))
        a = R.cycle(s, client=cl, mailbox=box)["analysis"]
        up3 = find(a.actions, "503", "R4")
        if up3 is not None:
            box.add_reply(from_addr=LEAD1, text=f"VETO {up3.action_id}", thread_id=thread_of(s),
                          received_at=now_at(WED, 11, 0))
            R.cycle(session(T.RunSlot.POLL, now_at(WED, 11, 30)), client=cl, mailbox=box)
            s12 = session(T.RunSlot.AUTO_UP, now_at(WED, 12, 1))
            R.cycle(s12, client=cl, mailbox=box)
            st = state_of(s12, up3.action_id)
        else:
            st = None
        o.check("Q01", "như trên, UA phụ trách gửi `VETO <id>` lúc 11:00", "lệnh tăng bị VETO, 12:00 không ghi",
                {"state": st, "live": cl.value("503", "daily_budget")},
                st == "VETOED" and abs(cl.value("503", "daily_budget") - 400.0) < 0.01)
    # thứ Sáu
    with fakes.fake_root(tmp / "q01f", control_mode="AUTO") as fr:
        sp = world(fr, FRI, specs(**{"501": {"tcpa": 9.0, "cpi": 8.6}}))
        cl, box = client(sp, now_at(FRI)), fakes.FakeMailbox()
        s = session(T.RunSlot.MAIN, now_at(FRI))
        a = R.cycle(s, client=cl, mailbox=box)["analysis"]
        up3 = find(a.actions, "503", "R4")
        o.check("Q01", "cùng số, nhưng thứ Sáu", "cấm tự tăng T6–CN: lệnh tăng AUTO không chạy (chặn hoặc chờ người)",
                brief(up3), up3 is None or up3.state in (T.ActionState.BLOCKED, T.ActionState.PENDING_APPROVAL))


def human_step(sess, a, cid: str, field: str, before: Any, after: Any) -> dict[str, Any]:
    """Phân lớp một bước NHƯ lệnh tay (MANUAL_ORDER) + trần cứng thật của writer (hàm thuần, không ghi)."""
    return _R().classify_human_step(sess, a, {"campaign_id": cid, "field": field, "before": before, "after": after,
                                              "ts": now_at(WED), "source": "stress"})


def _q01b(o: Obs, tmp: Path) -> None:
    R = _R()
    with fakes.fake_root(tmp / "q01b", control_mode="AUTO") as fr:
        world(fr, WED)
        s = session(T.RunSlot.ADHOC, now_at(WED), report_only=True)
        a = R.analyze(s)
        r30 = human_step(s, a, "503", "daily_budget", 400.0, 520.0)
        o.check("Q01", "người ra lệnh tay +30% ngân sách 503 (400 → 520)",
                "vượt trần AUTO 20% → cần người duyệt (≥ T1; lên T2 nếu làm vượt chi tháng); trong trần cứng 50% → "
                "writer không từ chối", r30, r30["class"] in ("T1", "T2", "T3") and r30["writer_refusal"] is None)
        r60 = human_step(s, a, "503", "daily_budget", 400.0, 640.0)
        o.check("Q01", "lệnh tay +60% ngân sách (400 → 640)", "vượt trần cứng 50%/bước → writer từ chối (STEP_CAP)",
                r60, r60["writer_refusal"] is not None)
    # luỹ kế 21 ngày: đã có 2 bước +20% (16 và 8 ngày trước) → bước 3 tối đa về mốc × 1,5
    with fakes.fake_root(tmp / "q01c", control_mode="AUTO") as fr:
        sp = world(fr, WED, specs(**{"503": {"budget": 576.0}, "501": {"tcpa": 9.0, "cpi": 8.6}}))
        seed_bot_change("503", now_at(WED - timedelta(days=16)), T.Field.DAILY_BUDGET, 400.0, 480.0,
                        rule=T.RuleId.R4_SCALE_BUDGET, n=80)
        seed_bot_change("503", now_at(WED - timedelta(days=8)), T.Field.DAILY_BUDGET, 480.0, 576.0,
                        rule=T.RuleId.R4_SCALE_BUDGET, n=81)
        a = R.analyze(session(T.RunSlot.ADHOC, now_at(WED), report_only=True))
        props = [p for p in a.plan.proposals if p.campaign_id == "503" and p.field is T.Field.DAILY_BUDGET]
        ups = [(p.rule_id.value, p.before, p.after) for p in props if T.direction_of(p.field, p.before, p.after)
               is T.Direction.UP]
        o.check("Q01", "503 đã +20% hai lần trong 21 ngày (400 → 480 → 576), mCPI chưa đo được",
                "không vượt luỹ kế +50%/21 ngày (≤ 600); mCPI chưa xác định sau bước trước → đứng yên",
                ups, all(float(x[2]) <= 600.0 + 0.01 for x in ups))


# ============================================================================= Q02 — CPI vượt KPI, chi không hết
def _q02(o: Obs, tmp: Path) -> None:
    R = _R()
    lev = ["daily_budget", "target_cpa", "status"]
    base = {"installs_per_day": 20, "cpi": 14.0, "tcpa": 12.0}
    cases = [("u7≈0,65 (ngân sách 430, chi ≈ 280)", 430.0, lev)]
    for label, budget, levers in cases:
        with fakes.fake_root(tmp / f"q02_{int(budget)}", control_mode="AUTO") as fr:
            sp = world(fr, WED, specs(**{"503": dict(base, budget=budget)}), raw_control=control(levers503=levers))
            a = R.analyze(session(T.RunSlot.ADHOC, now_at(WED), report_only=True))
            m = a.metrics.get("503")
            p = next((x for x in a.plan.proposals if x.campaign_id == "503"), None)
            o.check("Q02", f"503: CPI ≈ 14 > KPI 10, tCPA 12, bị target ràng buộc, {label}",
                    "camp bị target ràng buộc (không giới hạn ngân sách) → hạ tCPA −10%, KHÔNG cắt ngân sách",
                    {"u7": round(m.u7, 3) if m else None, "binding": m.binding.value if m else None,
                     "budget_state": m.budget_state.value if m else None,
                     "prop": (p.rule_id.value, p.field.value if p.field else None, p.before, p.after) if p else None},
                    p is not None and p.rule_id is T.RuleId.R3_REPAIR_TCPA and abs(float(p.after) - 10.8) < 0.011)
    # vùng xám U7 0,80–0,90 (chỉ số dựng chính xác, chạy thẳng policy.plan_campaign)
    from uac_autopilot._selftests import selftest_decide as SD
    k = SD._Kit()
    ctl = k.control
    ctl.campaigns["503"].allowed_levers = [T.Field.DAILY_BUDGET, T.Field.TARGET_CPA, T.Field.STATUS]
    m = SD.M("503", cell=SD.CELL2, cpi7=14.0, lo=13.2, cpi14=13.9, tcpa=12.0, budget=340.0, u7=0.85, ipd=20.0,
             binding=T.BindingState.BINDING, limited=False)
    fl = [SD.FL("D04", "503", cell=SD.CELL2), SD.FL("D02", "503", cell=SD.CELL2)]
    pg = k.pc(m, flags=fl, cellm=SD.CM(SD.CELL2, mb=15000.0, proj=12000.0), control=ctl)
    o.check("Q02", "503: CPI 14 > KPI 10, tCPA 12, binding, U7 = 0,85 (vùng xám), KHÔNG bị giới hạn ngân sách",
            "bị target ràng buộc → hạ tCPA −10% (12 → 10,8), không cắt ngân sách",
            (pg.rule_id.value, pg.field.value, pg.before, pg.after) if pg else None,
            pg is not None and pg.rule_id is T.RuleId.R3_REPAIR_TCPA and abs(float(pg.after) - 10.8) < 0.011)
    m2 = dataclasses.replace(m, u7=0.97, budget_state=T.BudgetState.LIMITED, binding=T.BindingState.MIDDLE)
    pb = k.pc(m2, flags=[SD.FL("D04", "503", cell=SD.CELL2), SD.FL("D01", "503", cell=SD.CELL2)],
              cellm=SD.CM(SD.CELL2, mb=15000.0, proj=12000.0), control=ctl)
    o.check("Q02", "503: CPI vượt KPI, BỊ giới hạn ngân sách (U7 0,97)", "cắt ngân sách −20% tính trên chi thực",
            (pb.rule_id.value, pb.before, pb.after, (pb.evidence or {}).get("base")) if pb else None,
            pb is not None and pb.rule_id is T.RuleId.R3_REPAIR_BUDGET
            and abs(float(pb.after) - 0.8 * m2.spend_avg7) / m2.spend_avg7 < 0.02)
    # không có quyền đòn bẩy tCPA (camp chỉ cho ngân sách/trạng thái, vd token _anhdm_)
    with fakes.fake_root(tmp / "q02_nolever", control_mode="AUTO") as fr:
        world(fr, WED, specs(**{"503": dict(base, budget=430.0)}))
        a = R.analyze(session(T.RunSlot.ADHOC, now_at(WED), report_only=True))
        p = next((x for x in a.plan.proposals if x.campaign_id == "503"), None)
        o.check("Q02", "như trên (u7≈0,65) nhưng camp KHÔNG được phép đổi tCPA",
                "không im lặng: cắt ngân sách tính trên CHI THỰC (giảm thiệt hại) + ghi rõ người nên hạ tCPA trên UI",
                {"prop": (p.rule_id.value, p.before, p.after, (p.evidence or {}).get("tcpa_lever")) if p else None,
                 "notes": [n for n in a.plan.notes if n.startswith("503")]},
                p is not None and p.rule_id is T.RuleId.R3_REPAIR_BUDGET and float(p.after) < 280.0
                and (p.evidence or {}).get("tcpa_lever") == "not_allowed")
    # kiểm trước: learning, asset bị từ chối, conversion_action đổi
    for label, kw, extra in (("camp đang learning", {"learning": True}, None),
                             ("camp có asset bị từ chối", {}, "assets")):
        with fakes.fake_root(tmp / f"q02_{extra or 'learn'}", control_mode="AUTO") as fr:
            world(fr, WED, specs(**{"503": dict(base, budget=430.0, **kw)}), raw_control=control(levers503=lev))
            if extra == "assets":
                snap = (WED - timedelta(days=2)).isoformat()
                fakes._write_csv(fakes.gads_file(fr, "asset_content", snap), [
                    {"asset.id": "8802", "campaign.id": "503", "field_type": "HEADLINE",
                     "approval_status": "DISAPPROVED", "app_id": fakes.FAKE_APP}])
            a = R.analyze(session(T.RunSlot.ADHOC, now_at(WED), report_only=True))
            p = next((x for x in a.plan.proposals if x.campaign_id == "503"), None)
            o.check("Q02", f"503 CPI vượt KPI nhưng {label}", "R3 kiểm trước → không sửa CPI bằng tCPA/ngân sách",
                    (p.rule_id.value, p.before, p.after) if p else None,
                    p is None or not p.rule_id.value.startswith("R3"))


# ============================================================================= Q03 — tCPA ≠ CPI thực
def _q03(o: Obs, tmp: Path) -> None:
    R = _R()
    with fakes.fake_root(tmp / "q03", control_mode="AUTO") as fr:
        world(fr, WED)
        s = session(T.RunSlot.ADHOC, now_at(WED), report_only=True)
        a = R.analyze(s)
        m = a.metrics["501"]
        o.check("Q03", "501: tCPA 9,5, CPI thực ≈ 9,1 (binding)",
                "máy giữ tCPA và CPI là hai số khác nhau; binding khi CPI14 ÷ tCPA ≥ 0,92 (CPI bám tCPA ±~5%)",
                {"tcpa": m.tcpa, "cpi7": round(m.cpi7.value, 3), "cpi14": round(m.cpi14.value, 3),
                 "b": round(m.binding_b, 3), "binding": m.binding.value},
                m.tcpa == 9.5 and abs(m.cpi14.value - 9.5) > 0.05 and m.binding is T.BindingState.BINDING
                and abs(m.cpi14.value / m.tcpa - 1) < 0.08)
        p = next((x for x in a.plan.proposals if x.campaign_id == "501"), None)
        o.check("Q03", "501: tCPA 9,5 > 0,90 × KPI",
                "máy kéo tCPA về trần tự đặt 0,90 × KPI = 9,0, không bao giờ tự đặt = KPI",
                (p.rule_id.value, p.before, p.after) if p else None,
                p is not None and p.field is T.Field.TARGET_CPA and abs(float(p.after) - 9.0) < 0.011)
        steps = {k: human_step(s, a, "501", "target_cpa", 9.5, v) for k, v in
                 (("=KPI 10", 10.0), ("10,5", 10.5), ("11,4", 11.4), ("12,5 > 1,2×KPI", 12.5))}
        o.check("Q03", "lệnh tay đặt tCPA 501 (đang 9,5) = 10 / 10,5 / 11,4 / 12,5 (KPI 10)",
                "tCPA = KPI cần T1; (1,0;1,1] T2; (1,1;1,2] T3; > 1,2 × KPI CẤM + writer từ chối",
                {k: (v["class"], v["writer_refusal"]) for k, v in steps.items()},
                steps["=KPI 10"]["class"] == "T1" and steps["10,5"]["class"] == "T2"
                and steps["11,4"]["class"] == "T3" and steps["12,5 > 1,2×KPI"]["class"] == "FORBIDDEN"
                and steps["12,5 > 1,2×KPI"]["writer_refusal"] is not None)
    # Google chi 2 × ngân sách trong một ngày
    with fakes.fake_root(tmp / "q03b", control_mode="AUTO") as fr:
        sp = world(fr, WED, specs(**{"501": {"tcpa": 9.0, "cpi": 8.6}}))
        d1 = (WED - timedelta(days=1)).isoformat()
        for path in fr.gads_dir().glob("google_ads_campaign_daily_*.csv"):
            _rewrite(path, lambda r: dict(r, **{"metrics.costMicros": 3000.0}) if r["campaign.id"] == "501"
                     and r["segments.date"] == d1 else r)
        _write_user_ads(fakes.FAKE_CODE, WED)
        a = R.analyze(session(T.RunSlot.ADHOC, now_at(WED), report_only=True))
        p501 = [x for x in a.plan.proposals if x.campaign_id == "501"]
        o.check("Q03", "hôm qua Google chi 501 gấp đôi ngân sách ngày (3.000 / 1.500)",
                "một ngày chi tới 2 × ngân sách là hành vi bình thường của Google — không phanh, không cắt vội",
                {"props": [(x.rule_id.value, x.before, x.after) for x in p501], "flags": sorted(
                    {f.code.value for f in a.flags if f.campaign_id == "501"})},
                not any(x.rule_id in (T.RuleId.R1_BRAKE, T.RuleId.PACING_CUT) for x in p501))


def _rewrite(path: Path, fn: Callable[[dict], dict]) -> None:
    import csv
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return
    header = list(rows[0].keys())
    rows = [fn(dict(r)) for r in rows]
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)


# ============================================================================= Q04 — R1 sụt 30%
def write_quality(fr: fakes.FakeRoot, sp: list, as_of: date, *, shock_cids=("501",), r1x: float = 0.7,
                  r3x: float = 0.7, organic_x: float = 1.0, version: Optional[str] = None,
                  shock_from: date = date(2026, 10, 19), shock_to: date = date(2026, 10, 25), days: int = 75) -> None:
    """Cohort GA4 giả: tuần [shock_from, shock_to] nhân R1/R3 của camp bị sốc (và organic), tuỳ chọn gắn bản app mới."""
    import random
    from uac_autopilot.fakes import _quality_row
    rng = random.Random(11)
    end = as_of - timedelta(days=1)
    start = end - timedelta(days=days - 1)
    rows = []
    d = start
    while d <= end:
        hit = shock_from <= d <= shock_to
        for s in sp:
            if s.product_of_app != fakes.FAKE_CODE:
                continue
            n = max(1, int(s.installs_per_day * 0.97))
            f1 = r1x if (hit and s.campaign_id in shock_cids) else 1.0
            f3 = r3x if (hit and s.campaign_id in shock_cids) else 1.0
            row = _quality_row(d, "uac", s.campaign_id, n, 0.30 * f1, 0.18 * f3, rng)
            if hit and version and s.campaign_id in shock_cids:
                row["app_version"] = version
            rows.append(row)
        fo = organic_x if hit else 1.0
        orow = _quality_row(d, "organic_play", "", 400, 0.33 * fo, 0.198 * fo, rng)
        if hit and version:
            orow["app_version"] = version
        rows.append(orow)
        d += timedelta(days=1)
    qdir = fr.product_dir() / "Raw Data" / "GA4" / "uac_quality"
    for old in qdir.glob("*.csv"):
        old.unlink()
    fakes._write_csv(qdir / f"{fakes.FAKE_CODE}_uac_quality_{start}_{end}.csv", rows, list(T.QUALITY_COLUMNS))


def _q04(o: Obs, tmp: Path) -> None:
    R = _R()
    cases = [("TRAFFIC", "chỉ camp 501 sụt R1 −30%, R3 −30%; organic đứng yên", dict()),
             ("ORGANIC", "501 sụt R1/R3 −30% và organic cùng thị trường cũng sụt −30%", dict(organic_x=0.7)),
             ("RELEASE", "501 sụt −30%, toàn bộ cohort tuần đó ở bản app mới 2.0.0", dict(version="2.0.0")),
             ("R1ONLY", "501 sụt R1 −30%, R3 giữ nguyên (CPR3 không xấu)", dict(r3x=1.0))]
    for key, label, kw in cases:
        with fakes.fake_root(tmp / f"q04_{key}", control_mode="AUTO") as fr:
            sp = world(fr, WED)
            write_quality(fr, sp, WED, **kw)
            # bot đã tăng tCPA 501 (9,0 → 9,5) ngày 29/10 — lúc tuần 19–25/10 chưa có kết quả
            aid = seed_bot_change("501", now_at(date(2026, 10, 29), 10, 30), T.Field.TARGET_CPA, 9.0, 9.5,
                                  rule=T.RuleId.R5_SCALE_BID, n=70)
            sq = session(T.RunSlot.ADHOC, now_at(WED), report_only=True)
            a = R.analyze(sq)
            q = a.quality.get("501")
            from uac_autopilot import policy as _P
            dbg = [(c.ts, c.field, c.before, c.after, c.actor_kind, c.rule_id) for c in sq.ledger.changes
                   if c.campaign_id == "501"]
            props = [x for x in a.plan.proposals + a.extra_proposals if x.campaign_id == "501"]
            rb = [x for x in props if x.rule_id.value.startswith(("R2", "WATCH")) and x.parent_id == aid]
            ups = [x for x in props if T.direction_of(x.field, x.before, x.after) is T.Direction.UP] if props else []
            obs = {"state": q.state.value if q else None, "cause": q.cause.value if q else None,
                   "week": str(q.week) if q else None,
                   "unit": (q.metrics or {}).get("unit", {}).get("sample_weeks") if q else None,
                   "release": ((q.metrics or {}).get("attribution") or {}).get("release") if q else None,
                   "notes": [n for n in a.plan.notes if n.startswith("501")], "frozen": a.plan.frozen.get("501"),
                   "dbg": dbg,
                   "props": [(x.rule_id.value, x.field.value if x.field else None, x.before, x.after) for x in props]}
            if key == "TRAFFIC":
                o.check("Q04", label, "quy cho chất lượng traffic; camp 120 install/ngày phải gộp 2 tuần (n < 1.600) "
                        "nên tối đa VÀNG → hoàn MỘT NỬA lần tăng tCPA của bot (9,5 → 9,25); ĐỎ mới hoàn hết", obs,
                        q is not None and q.cause is T.QualityCause.TRAFFIC_QUALITY and rb and (
                            (q.state is T.QualityState.AMBER and abs(float(rb[0].after) - 9.25) < 0.011)
                            or (q.state is T.QualityState.RED and abs(float(rb[0].after) - 9.0) < 0.011)))
            elif key == "ORGANIC":
                o.check("Q04", label, "quy cho app/mùa (APP_OR_SEASON), KHÔNG hoàn theo chất lượng traffic, không tăng",
                        obs, q is not None and q.cause is T.QualityCause.APP_OR_SEASON and not rb and not ups)
            elif key == "RELEASE":
                o.check("Q04", label, "quy cho bản phát hành (APP_RELEASE), KHÔNG hoàn theo traffic, không tăng", obs,
                        q is not None and q.cause is T.QualityCause.APP_RELEASE and not rb and not ups)
            else:
                o.check("Q04", label, "R1 ĐỎ nhưng CPR3 không xấu → không dùng retention làm căn cứ duy nhất để hoàn; "
                        "vẫn cấm tăng", obs, q is not None and q.state in (T.QualityState.RED, T.QualityState.AMBER)
                        and not ups)
    # bảng GA4 thiếu
    with fakes.fake_root(tmp / "q04_noga4", control_mode="AUTO") as fr:
        world(fr, WED, ga4=False)
        a = R.analyze(session(T.RunSlot.ADHOC, now_at(WED), report_only=True))
        ups = [x for x in a.plan.proposals if T.direction_of(x.field, x.before, x.after) is T.Direction.UP]
        o.check("Q04", "sản phẩm khai GA4 nhưng bảng chất lượng GA4 không có trên đĩa",
                "cổng toàn vẹn trượt → chỉ được giảm, không lệnh tăng nào",
                {"passed": a.integrity.passed, "dirs": [d.value for d in a.integrity.allowed_directions],
                 "fail": [c.check.value for c in a.integrity.checks if not c.ok], "ups": len(ups)},
                not a.integrity.passed and T.Direction.UP not in a.integrity.allowed_directions and not ups)


# ============================================================================= Q05 — ghi sổ, phán quyết, learning loop
def _q05(o: Obs, tmp: Path) -> None:
    R = _R()
    d0 = date(2026, 10, 14)                       # thứ Tư: máy hạ tCPA 501 9,5 → 9,0 (AUTO)
    with fakes.fake_root(tmp / "q05", control_mode="AUTO", project_env=fakes.FAKE_CODE) as fr:
        sp = world(fr, d0, days=75, raw_control=control(mutate=with_months("2026-10")))
        cl, box = client(sp, now_at(d0)), fakes.FakeMailbox()
        s0 = session(T.RunSlot.MAIN, now_at(d0))
        a0 = R.cycle(s0, client=cl, mailbox=box)["analysis"]
        act = find(a0.actions, "501", "R6")
        st0 = state_of(s0, act.action_id) if act else None
        ev = [x.get("event") for x in s0.lines if x.get("action_id") == (act.action_id if act else "")]
        o.check("Q05", "ngày 14/10: 501 tCPA 9,5 > 0,9 × KPI → AUTO hạ về 9,0",
                "sổ máy có đủ chuỗi PROPOSED → APPROVED → INTENT → EXECUTED (đọc lại khớp), kèm kỳ vọng + ngày đánh giá",
                {"state": st0, "events": ev, "review": act.proposal.review_date if act else None,
                 "expect": dataclasses.asdict(act.proposal.expectation) if act and act.proposal.expectation else None},
                st0 == "EXECUTED" and {"PROPOSED", "INTENT", "EXECUTED"} <= set(ev)
                and act.proposal.review_date is not None)
        # 16 ngày sau: dữ liệu thật sau thay đổi (install −3%, CPA −3% từ d0)
        d1 = WED                                   # 21 ngày sau: đủ cửa sổ 14 ngày + độ trễ
        sp1 = specs(**{"501": {"tcpa": 9.0}})
        fakes.make_scenario(fr, as_of=d1, days=75, specs=sp1, with_ga4=True, human_edit=False)
        fakes.write_productperf(fr, fakes.FAKE_CODE, d1 - timedelta(days=90), d1 - timedelta(days=1))
        for path in fr.gads_dir().glob("google_ads_campaign_daily_*_" + f"{d1 - timedelta(days=75)}_*.csv"):
            pass
        for path in list(fr.gads_dir().glob("google_ads_campaign_daily_*.csv")) + \
                list(fr.gads_dir().glob("google_ads_campaign_conv_action_daily_*.csv")):
            def eff(r):
                if r.get("campaign.id") == "501" and r.get("segments.date", "") >= d0.isoformat():
                    for k in ("metrics.conversions",):
                        r[k] = round(float(r[k] or 0) * 0.97, 2)
                    if "metrics.costMicros" in r:
                        r["metrics.costMicros"] = round(float(r["metrics.costMicros"] or 0) * 0.94, 2)
                return r
            _rewrite(path, eff)
        _write_user_ads(fakes.FAKE_CODE, d1)
        cl.clock = lambda: now_at(d1)
        s1 = session(T.RunSlot.MAIN, now_at(d1))
        out1 = R.cycle(s1, client=cl, mailbox=box)
        wr = [x for x in s1.lines if x.get("event") == "WATCH_RESULT" and x.get("action_id") == act.action_id]
        mem = [x for x in s1.lines if x.get("event") == "MEMORY_UPDATE"]
        o.check("Q05", "04/11 (21 ngày sau): lượt MAIN chấm lại thay đổi 14/10",
                "có phán quyết sau thay đổi (GIỮ/BIÊN/HOÀN hoặc NO_CONTROL) ghi sổ + cập nhật bộ nhớ camp (vòng ngắn)",
                {"watch": [(x.get("detail") or {}).get("verdict") or (x.get("detail") or {}) for x in wr][:2],
                 "memory_lines": len(mem)}, bool(wr))
        # bản xuất sổ → learning loop autopilot--google-ads--all (adapter_uac_autopilot + verifier delta-v1)
        paths = R.export_ledger(s1)
        loops = _SCRIPTS / "loops"
        if str(loops) not in sys.path:
            sys.path.insert(0, str(loops))
        from uac_autopilot._selftests import selftest_loops as SL
        SL._purge()
        import adapter_uac_autopilot as ap
        import family_change as fam
        import verifier_delta_v1 as v1
        raw = ap.collect(fakes.FAKE_CODE, (d0 - timedelta(days=30)).isoformat(), d1.isoformat())
        units = v1.score(fam.build_units(raw)) if raw else []
        u = next((x for x in units if x["campaign_id"] == "501" and x["change_type"] == "tcpa"), None)
        o.check("Q05", "bản xuất sổ thật của engine → adapter_uac_autopilot → verifier delta-v1",
                "learning loop đọc được thay đổi của bot thành một unit có ε / bậc chấm (WIN/KEEP/CUT/…)",
                {"export": [str(Path(p).name) for p in paths], "units": len(units),
                 "u501": {k: (u or {}).get(k) for k in ("status", "tier", "old_value", "new_value")},
                 "eps": ((u or {}).get("features") or {}).get("eps"),
                 "stats": {k: v for k, v in ap.LAST_STATS.items() if not isinstance(v, (list, dict)) or k == "export"}},
                u is not None and u.get("tier") not in (None, "") and abs(float(u["old_value"]) - 9.5) < 0.01)
        SL._purge()


# ============================================================================= Q06 — cấu trúc camp, MANUAL
def _q06(o: Obs, tmp: Path) -> None:
    R = _R()
    from uac_autopilot import config
    with fakes.fake_root(tmp / "q06", control_mode="AUTO") as fr:
        world(fr, WED)
        bad = control()
        bad["campaigns"][0]["cell"] = "M9|android|install"
        fr.write_control(bad)
        try:
            config.load_control(fakes.FAKE_CODE, config.product_ctx(fakes.FAKE_CODE))
            err = None
        except T.UacError as exc:
            err = str(exc)[:200]
        o.check("Q06", "control khai camp 501 vào ô chưa khai (M9|android|install)",
                "1 camp = 1 ô đã khai (thị trường × nền tảng × mục tiêu): control sai → báo lỗi, sản phẩm không chạy",
                err, err is not None)
        bad2 = control()
        bad2["cells"][0]["cell"] = "M1-android"
        fr.write_control(bad2)
        try:
            config.load_control(fakes.FAKE_CODE, config.product_ctx(fakes.FAKE_CODE))
            err2 = None
        except T.UacError as exc:
            err2 = str(exc)[:200]
        o.check("Q06", "ô khai sai khuôn (M1-android, thiếu mục tiêu)", "báo lỗi khuôn ô", err2, err2 is not None)
        multi = control(mutate=lambda c: c["cells"][0].update(countries=["M1", "M3"]))
        fr.write_control(multi)
        a = R.analyze(session(T.RunSlot.ADHOC, now_at(WED), report_only=True))
        o.check("Q06", "ô M1 thực chất chạy 2 nước nhưng không khai đa quốc gia",
                "camp trong ô đó chỉ được đề xuất MANUAL (tách geo), không tự ghi",
                {"frozen": {k: v for k, v in a.plan.frozen.items() if k in ("501", "502")},
                 "props": [(p.campaign_id, p.rule_id.value) for p in a.plan.proposals if p.campaign_id in ("501", "502")],
                 "manual": [(p.campaign_id, p.rule_id.value) for p in a.plan.manual]},
                not any(p.campaign_id in ("501", "502") for p in a.plan.proposals)
                and any(p.rule_id is T.RuleId.R9_GEO for p in a.plan.manual))
    with fakes.fake_root(tmp / "q06b", control_mode="AUTO") as fr:
        world(fr, WED)
        from uac_autopilot._selftests import selftest_ops as SO
        SO._asset_files(fr, WED)
        a = R.analyze(session(T.RunSlot.ADHOC, now_at(WED), report_only=True))
        man = [p for p in a.plan.manual if p.rule_id is T.RuleId.R9_ASSET and p.campaign_id == "501"]
        txt = str(man[0].manual_text or "") if man else ""
        o.check("Q06", "501 có 1 headline IPM rất thấp + bị từ chối, ad strength POOR/AVERAGE (số asset tuần)",
                "đề xuất MANUAL xoay asset cụ thể: theo mã asset, ≤ 2/5 headline, sửa asset bị từ chối trước, "
                "mục tiêu ad strength ≥ GOOD; không tự ghi", txt[:400],
                bool(man) and "8002" in txt and "GOOD" in txt and "từ chối" in txt)
    # camp nhiều ad group: 40 headline (như MA JP 10/11/2026) — slot chết phải tính theo phần đều, không theo 10% tổng
    from uac_autopilot._selftests import selftest_decide as SD
    k = SD._Kit()
    assets = [{"asset_id": f"h{i:02d}", "field_type": "HEADLINE", "impressions": 400 + 15 * i, "installs": 5}
              for i in range(38)]
    assets += [{"asset_id": "hBEST", "field_type": "HEADLINE", "impressions": 900, "installs": 101},
               {"asset_id": "hDEAD", "field_type": "HEADLINE", "impressions": 5, "installs": 0}]
    fl = k.D.diagnose(k.ctx, k.control, k.pol, SD.BUNDLE(), {"501": SD.M(extra={"assets": assets})},
                      {SD.CELL1: SD.CM(SD.CELL1)}, {}, SD.OK_INTEGRITY(), T.LedgerState(product="ZZ"), as_of=SD.AS_OF)
    d12 = next((f for f in fl if f.code.value == "D12" and f.campaign_id == "501"), None)
    dead = sorted(x["asset_id"] for x in (d12.detail.get("dead_slots") or [])) if d12 else []
    weak = sorted(x["asset_id"] for x in (d12.detail.get("weak") or [])) if d12 else []
    o.check("Q06", "camp có 40 headline (nhiều ad group): 38 asset bình thường, 1 asset BEST 101 install, 1 asset 5 impression",
            "slot chết chỉ là asset gần như không được phục vụ (hDEAD); KHÔNG bao giờ gợi ý thay asset BEST",
            {"dead": dead, "weak": weak}, dead == ["hDEAD"] and "hBEST" not in weak)
    with fakes.fake_root(tmp / "q06c", control_mode="AUTO") as fr:
        # ĐỎ 3 tuần cohort liền (28/9–18/10 rồi tới 25/10); máy chạy lượt MAIN thật ngày 28/10 rồi 04/11
        d_prev = date(2026, 10, 28)
        sp = world(fr, d_prev, raw_control=control(mutate=with_months("2026-10")))
        write_quality(fr, sp, d_prev, shock_from=date(2026, 9, 28), shock_to=date(2026, 10, 25))
        cl, box = client(sp, now_at(d_prev)), fakes.FakeMailbox()
        a_prev = R.cycle(session(T.RunSlot.MAIN, now_at(d_prev)), client=cl, mailbox=box)["analysis"]
        q_prev = a_prev.quality.get("501")
        fakes.make_scenario(fr, as_of=WED, days=75, specs=sp, with_ga4=False, human_edit=False)
        fakes.write_productperf(fr, fakes.FAKE_CODE, WED - timedelta(days=90), WED - timedelta(days=1))
        _write_user_ads(fakes.FAKE_CODE, WED)
        write_quality(fr, sp, WED, shock_from=date(2026, 9, 28), shock_to=date(2026, 10, 25))
        a = R.analyze(session(T.RunSlot.ADHOC, now_at(WED), report_only=True))
        man = [p for p in a.plan.manual if p.rule_id is T.RuleId.R9_QUALITY_GOAL]
        q = a.quality.get("501")
        o.check("Q06", "501 ĐỎ do traffic hai tuần liền (12–25/10)",
                "đề xuất MANUAL thử mục tiêu chất lượng (T2): nhân bản camp, chia đôi ngân sách 28 ngày, không đổi goal "
                "tại chỗ", {"q_prev": (q_prev.state.value, q_prev.cause.value, str(q_prev.week)) if q_prev else None,
                            "q": (q.state.value, q.cause.value, str(q.week)) if q else None,
                            "props501": [(p.rule_id.value, p.before, p.after) for p in a.plan.proposals
                                         if p.campaign_id == "501"],
                            "manual": [(p.campaign_id, p.rule_id.value) for p in a.plan.manual]},
                bool(man))


# ============================================================================= chạy
SCENARIOS: dict[str, Callable[[Obs, Path], None]] = {
    "Q01": _q01, "Q01b": _q01b, "Q02": _q02, "Q03": _q03, "Q04": _q04, "Q05": _q05, "Q06": _q06,
}


def run(tmp: Path, only: Optional[list[str]] = None, obs_out: Optional[Path] = None) -> T.SelftestResult:
    h = Harness("stress")
    o = Obs(h)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        for key, fn in SCENARIOS.items():
            if only and key not in only:
                continue
            h.guarded(f"{key} chạy hết", lambda fn=fn, key=key: fn(o, tmp / key))
    if obs_out:
        obs_out.write_text(json.dumps(o.rows, ensure_ascii=False, indent=1), encoding="utf-8")
    return h.result()


def main(argv: Optional[list[str]] = None) -> int:
    import argparse
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--json-out", default="")
    a = ap.parse_args(argv)
    tmp = Path(tempfile.mkdtemp(prefix="uac_stress_"))
    only = [x.strip() for x in a.only.split(",") if x.strip()] or None
    res = run(tmp, only, Path(a.json_out) if a.json_out else None)
    for f in res.failures:
        print("✗", f)
    print(f"stress {res.passed}/{res.total}")
    return 0 if res.passed == res.total else 1


if __name__ == "__main__":
    sys.exit(main())
