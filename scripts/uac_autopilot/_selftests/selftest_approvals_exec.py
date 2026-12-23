"""Selftest nhóm `approvals_exec` — chủ: approvals-exec (approvals.py, executor.py, watch.py, reconcile.py).

Hợp đồng: contract.md §6. Phải phủ:
- duyệt: giả mạo From, dkim/spf trượt, sai luồng, mã nằm trong phần trích dẫn, dùng lại, hết hạn, đổi giá trị,
  sai tier, thư mang send_email.SENDER_HEADER, DUNG từ người trong domain không cần mã;
- thực thi với fakes.FakeGoogleAdsClient (gọi hàm của executor, KHÔNG dựng tham số writer ở đây): 429 lùi, trôi
  giá trị → ABORTED, đọc lại lệch → KILL, chết giữa INTENT và ghi (recover_intents), chạy lại idempotent,
  timeout sau khi Google nhận → ALREADY_APPLIED, chế độ SHADOW → 0 lần ghi thật;
- watch GIỮ/BIÊN/HOÀN + hoàn nửa; reconcile lệch → KILL; client_type tự động hoá → đóng băng camp.
Quy ước: `run(tmp) -> types.SelftestResult`; sản phẩm giả `fakes.fake_root(tmp / "...")`; bọc `fakes.no_network()`;
< 60 giây.
"""
from __future__ import annotations

import contextlib
import copy
import dataclasses
import json
import math
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterator, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

UTC = timezone.utc
NOW = datetime(2026, 11, 6, 3, 30, tzinfo=UTC)          # 10:30 theo múi giờ giả của tài khoản
AS_OF = date(2026, 11, 6)
CODE = fakes.FAKE_CODE
KEYS = dict(fakes.FAKE_SECRET_KEYS)
HASHES = {"control_sha": "c" * 64, "policy_sha": "p" * 64, "engine_sha": "e" * 64, "approvers_sha": "a" * 64}
MICROS = fakes.MICROS


# ----------------------------------------------------------------------------- dựng đối tượng
def _policy() -> T.PolicyBundle:
    sp = copy.deepcopy(fakes.SAMPLE_POLICY)
    return T.PolicyBundle(product=CODE, global_=sp["global"], params=sp["_default"], sha="p" * 64)


def _control(mode: str = "APPROVE", camp_modes: Optional[dict[str, str]] = None) -> T.ControlFile:
    raw = fakes.sample_control(CODE, mode=mode)
    cells = {}
    for c in raw["cells"]:
        cells[c["cell"]] = T.Cell(cell=c["cell"], market=c["market"], platform=T.Platform(c["platform"]),
                                  countries=list(c["countries"]),
                                  plan=[T.PlanMonth(**p) for p in c["plan"]], tcpa_floor=c["tcpa_floor"],
                                  pre_autopilot_cpi=c["pre_autopilot_cpi"], owner_handle=c["owner_handle"])
    camps = {}
    for c in raw["campaigns"]:
        cm = (camp_modes or {}).get(c["campaign_id"], c["mode"])
        camps[c["campaign_id"]] = T.ManagedCampaign(
            campaign_id=c["campaign_id"], customer_id=c["customer_id"], app_id=c["app_id"], cell=c["cell"],
            allowed_levers=[T.Field(x) for x in c["allowed_levers"]], mode=T.Mode(cm), owner_handle=c["owner_handle"],
            name_hint=c["name_hint"], pre_autopilot=dict(c["pre_autopilot"]))
    return T.ControlFile(product=CODE, mode=T.Mode(mode), currency=raw["currency"], time_zone=raw["time_zone"],
                         accounts=[fakes.FAKE_ACCOUNT], cells=cells, campaigns=camps,
                         approver_tiers=raw["approver_tiers"], recipients=raw["recipients"], sha="c" * 64)


def _directory() -> T.ApproversDirectory:
    raw = fakes.sample_approvers()
    return T.ApproversDirectory(allowed_domains=raw["allowed_domains"], approvers={
        h: T.ApproverEntry(handle=h, emails=v["emails"], max_tier=T.ActionClass(v["max_tier"]), products=v["products"])
        for h, v in raw["approvers"].items()}, sha="d" * 64)


def _ctx() -> T.ProductCtx:
    return T.ProductCtx(code=CODE, name="Synthetic ZZ", accounts=[fakes.FAKE_ACCOUNT],
                        app_ids={fakes.FAKE_APP: T.Platform.ANDROID}, autopilot_enabled=True,
                        mailbox_account=fakes.FAKE_MAILBOX)


def _proposal(cid: str = "501", field: T.Field = T.Field.DAILY_BUDGET, before: Any = 1500.0, after: Any = 1650.0,
              rule: T.RuleId = T.RuleId.R4_SCALE_BUDGET, cell: str = fakes.CELL_M1, **kw: Any) -> T.Proposal:
    d = T.direction_of(field, before, after)
    p = T.Proposal(product=CODE, customer_id=fakes.FAKE_ACCOUNT, campaign_id=cid, app_id=fakes.FAKE_APP, cell=cell,
                   rule_id=rule, field=field, before=before, after=after, step_pct=T.step_pct(field, before, after),
                   direction=d, currency=fakes.FAKE_CURRENCY, evidence={"cpi7": 7.2, "kpi": 10.0},
                   expectation=T.Expectation("CPI7", 7.0, 9.0, ["2026-11-13"], "2026-11-13"),
                   rollback_condition=T.RollbackCondition("mCPI_lo80 > 1,2 × KPI ở +7 ngày", []),
                   review_date="2026-11-13", campaign_name=f"{CODE}_M1_and_{cid}", is_increase=d is T.Direction.UP)
    for k, v in kw.items():
        setattr(p, k, v)
    return p


def _action(aid: str, prop: T.Proposal, *, cls: T.ActionClass = T.ActionClass.T1,
            state: T.ActionState = T.ActionState.APPROVED, executed_at: Optional[datetime] = None) -> T.Action:
    return T.Action(action_id=aid, proposal=prop, classification=T.Classification(cls), state=state,
                    run_id="ZZ-20261106T030000-MAIN", created_at=(NOW - timedelta(hours=1)).isoformat(),
                    expires_at=(NOW + timedelta(hours=23)).isoformat(),
                    veto_deadline=(NOW + timedelta(hours=1)).isoformat() if cls is T.ActionClass.AUTO else None,
                    executed_at=executed_at.isoformat() if executed_at else None,
                    executed_after=prop.after if executed_at else None,
                    policy_sha="p" * 64, control_sha="c" * 64)


def _run(now: datetime = NOW, *, runner: bool = True) -> T.RunContext:
    return T.RunContext(run_id=f"{CODE}-{now:%Y%m%dT%H%M%S}-MAIN", product=CODE, slot=T.RunSlot.MAIN, now=now,
                        as_of=AS_OF, is_runner=runner, dry_run=not runner, host="FAKE-RUNNER", user="uacrunner")


def _state(*actions: T.Action, **kw: Any) -> T.LedgerState:
    st = T.LedgerState(product=CODE, actions={a.action_id: a for a in actions})
    for k, v in kw.items():
        setattr(st, k, v)
    return st


SEED_RUN_ID = "ZZ-SEED-APPROVED"


def _seed(*actions: T.Action) -> None:
    """Điều kiện có trước của mọi lệnh ghi thật: sổ trên đĩa có dòng DUYỆT (state APPROVED) của action — writer
    P0b đối chiếu sổ trước khi ghi. Idempotent; chỉ cho action đang APPROVED; ngoài gốc giả thì bỏ qua."""
    from uac_autopilot import ledger as L
    try:
        lines = L.read(CODE)
    except Exception:  # noqa: BLE001
        return
    have = {str(x.get("action_id")) for x in lines if x.get("state") == T.ActionState.APPROVED.value}
    run = dataclasses.replace(_run(), run_id=SEED_RUN_ID)
    for a in actions:
        if a.state is T.ActionState.APPROVED and a.action_id not in have:
            L.append(CODE, L.action_entry(T.LedgerEvent.APPROVED, a, run, HASHES, actor="human:ZzLead1"),
                     key=KEYS["ledger"], now=NOW - timedelta(minutes=30))
            have.add(a.action_id)


def _gctx(state: T.LedgerState, *, mode: T.Mode = T.Mode.APPROVE, control: Optional[T.ControlFile] = None,
          run: Optional[T.RunContext] = None) -> T.GuardContext:
    _seed(*state.actions.values())
    return T.GuardContext(run=run or _run(), ctx=_ctx(), control=control or _control(), policy=_policy(),
                          activation=T.Activation(T.ActivationStatus.ACTIVE, dict(HASHES), dict(HASHES), dict(HASHES)),
                          ledger=state, integrity=None, metrics={}, cells={}, quality={}, freeze_windows=[],
                          account_changes_today={}, api_ops_left=400, effective_mode=mode, lock_held=True)


def _client() -> fakes.FakeGoogleAdsClient:
    return fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs(), clock=lambda: NOW)


@contextlib.contextmanager
def _root(tmp: Path, name: str, **kw: Any) -> Iterator[fakes.FakeRoot]:
    import send_email
    with fakes.fake_root(tmp / name, control_mode=kw.pop("control_mode", "APPROVE"), **kw) as fr:
        send_email._registry_codes.cache_clear()
        try:
            yield fr
        finally:
            send_email._registry_codes.cache_clear()


@contextlib.contextmanager
def _guards(outcome: T.GuardOutcome = T.GuardOutcome.PASS, gid: T.GuardId = T.GuardId.G12,
            g19: T.GuardOutcome = T.GuardOutcome.PASS) -> Iterator[list]:
    """Guard giả (phép thử executor độc lập với nhóm guards): mọi guard = `outcome`; G19 = `g19`."""
    from uac_autopilot import guards
    calls: list = []
    saved_eval, saved_19 = guards.evaluate, guards.GUARDS.get(T.GuardId.G19)

    def fake_eval(a, g, phase):
        calls.append((a.action_id, T.Phase(phase), g.live is not None, g.validate_result is not None))
        return [T.GuardResult(gid, outcome, "" if outcome is T.GuardOutcome.PASS else "guard giả chặn",
                              phase=T.Phase(phase))]

    def fake_19(a, g, *rest):
        return T.GuardResult(T.GuardId.G19, g19, "" if g19 is T.GuardOutcome.PASS else "ngoài khung giờ (giả)")

    guards.evaluate = fake_eval
    guards.GUARDS[T.GuardId.G19] = fake_19
    try:
        yield calls
    finally:
        guards.evaluate = saved_eval
        if saved_19 is not None:
            guards.GUARDS[T.GuardId.G19] = saved_19


def _events(aid: Optional[str] = None) -> list[str]:
    from uac_autopilot import ledger
    return [str(ln.get("event")) for ln in ledger.read(CODE)
            if (aid is None or ln.get("action_id") == aid) and ln.get("run_id") != SEED_RUN_ID]


# ----------------------------------------------------------------------------- approvals
def _t_approvals(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    import send_email
    key = KEYS["approval"]
    with _root(tmp, "appr"):
        d = _directory()
        pol = _policy()
        a1 = _action("GA-ZZ-20261106-01", _proposal(), cls=T.ActionClass.T1, state=T.ActionState.PENDING_APPROVAL)
        a2 = _action("GA-ZZ-20261106-02", _proposal("502", T.Field.TARGET_CPA, 9.0, 9.6, rule=T.RuleId.R5_SCALE_BID),
                     cls=T.ActionClass.T2, state=T.ActionState.PENDING_APPROVAL)
        a3 = _action("GA-ZZ-20261106-03", _proposal("503", before=400.0, after=440.0, cell=fakes.CELL_M2),
                     cls=T.ActionClass.AUTO, state=T.ActionState.PENDING_VETO)
        tok1 = A.issue_token(A.action_scope(a1, T.ApprovalVerb.DUYET), key)
        tok2 = A.issue_token(A.action_scope(a2, T.ApprovalVerb.DUYET), key)
        h.check("mã 10 ký tự base32", T.TOKEN_RE.match(tok1) and tok1 != tok2, tok1)
        h.check("verify_token đúng phạm vi", A.verify_token(tok1, A.action_scope(a1, T.ApprovalVerb.DUYET), key))
        changed = dataclasses.replace(a1, proposal=dataclasses.replace(a1.proposal, after=1700.0))
        h.check("đổi giá trị → mã cũ vô hiệu", not A.verify_token(tok1, A.action_scope(changed, T.ApprovalVerb.DUYET), key))

        # thư đề xuất
        msg = A.build_proposal_email(_ctx(), _control(), [a1, a2, a3], {a1.action_id: tok1, a2.action_id: tok2}, d,
                                     now=NOW)
        body = msg.get_body(preferencelist=("plain",)).get_content()
        h.check("tiêu đề [UAC-DUYET] <MÃ> dd/mm — n đề xuất", msg["Subject"] == "[UAC-DUYET] ZZ 06/11 — 3 đề xuất",
                msg["Subject"])
        h.check("thư đề xuất có id + mã + trước→sau + luật + kỳ vọng + hoàn",
                all(s in body for s in (f"DUYET {a1.action_id} {tok1}", "1.500 → 1.650", "R4_SCALE_BUDGET",
                                        "Kỳ vọng", "Điều kiện hoàn", f"VETO {a3.action_id}", "Guard đã chạm")))
        h.check("thư đề xuất gắn header máy role=autopilot", "role=autopilot" in str(msg[send_email.SENDER_HEADER]))
        h.check("người nhận từ control + cc lớp T2", "lead1@" in msg["To"] and "lead2@" in (msg["Cc"] or ""))
        h.raises("thiếu mã cho đề xuất cần duyệt → từ chối dựng", T.ApprovalError, A.build_proposal_email, _ctx(),
                 _control(), [a1], {}, d, now=NOW)
        mb = fakes.FakeMailbox()
        sent = mb.send(msg)
        h.check("gửi qua hộp thư giả (không gửi thật)", len(mb.sent) == 1 and sent["threadId"])
        nl = A.notified_line(CODE, [a1, a2, a3], sent)
        h.check("dòng NOTIFIED lưu luồng, không lưu địa chỉ", nl["detail"]["thread_id"] == sent["threadId"]
                and "@" not in json.dumps(nl))
        thread = sent["threadId"]
        state = _state(a1, a2, a3)

        def inbox(*mails, now=NOW, st=None, threads=(thread,), activation_request=None, control="DEFAULT"):
            box = fakes.FakeMailbox()
            for m in mails:
                box.add_reply(**m)
            # như run.read_inbox: luôn truyền control (TIEPTUC/KICHHOAT kiểm bậc HIỆU LỰC trong control)
            return A.process_inbox(CODE, box, ledger=copy.deepcopy(st or state), directory=d, policy=pol, keys=KEYS,
                                   now=now, thread_ids=list(threads), activation_request=activation_request,
                                   control=_control() if control == "DEFAULT" else control)

        def evs(lines):
            return [ln["event"] for ln in lines]

        quoted = "\n\nVào Th 6, 6 thg 11, 2026 vào lúc 10:30 Bot <zz-bot@example.test>\nđã viết:\n"
        ok = inbox(dict(from_addr="lead1@example.test", thread_id=thread,
                        text=f"DUYET {a1.action_id} {tok1}{quoted}> DUYET {a2.action_id} {tok2}"))
        appr = [ln for ln in ok if ln["event"] == "APPROVED"]
        h.check("DUYET hợp lệ → APPROVED (chỉ phần chữ mới)", len(appr) == 1 and appr[0]["action_id"] == a1.action_id,
                str(evs(ok)))
        h.check("dòng duyệt có handle + băm header + băm mã, không có email",
                appr and appr[0]["approval"]["by"] == "ZzLead1" and appr[0]["approval"].get("token_sha256")
                and "@" not in json.dumps(appr[0]))
        # ghi được vào sổ thật (ledger.append chấp nhận khoá + không email)
        from uac_autopilot import ledger as L
        try:
            seed = L.action_entry(T.LedgerEvent.PROPOSED, a1, _run(), HASHES, actor="system",
                                  state=T.ActionState.PENDING_APPROVAL)
            L.append(CODE, seed, key=KEYS["ledger"], now=NOW)
            L.append(CODE, dict(appr[0], run_id=_run().run_id), key=KEYS["ledger"], now=NOW)
            st2 = L.load_state(CODE, key=KEYS["ledger"], now=NOW, policy=pol)
            h.check("sổ nhận dòng duyệt → APPROVED + mã vào used_tokens",
                    st2.actions[a1.action_id].state is T.ActionState.APPROVED
                    and T.sha256_hex(tok1) in st2.used_tokens)
        except Exception as exc:  # noqa: BLE001
            h.check("sổ nhận dòng duyệt", False, f"{type(exc).__name__}: {exc}")

        only_quoted = inbox(dict(from_addr="lead1@example.test", thread_id=thread,
                                 text=f"Cảm ơn, mình xem sau.{quoted}> DUYET {a1.action_id} {tok1}"))
        h.check("mã nằm trong phần trích dẫn → không duyệt", "APPROVED" not in evs(only_quoted))
        html_q = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text="",
                            html=f"<div>ok</div><div class=\"gmail_quote\">DUYET {a1.action_id} {tok1}</div>"))
        h.check("mã trong khối gmail_quote (HTML) → không duyệt", "APPROVED" not in evs(html_q))
        spoof = inbox(dict(from_addr="lead1@example.test", thread_id=thread, domain="evil.test",
                           text=f"DUYET {a1.action_id} {tok1}"))
        h.check("giả mạo From (chữ ký domain khác) → từ chối", "APPROVED" not in evs(spoof)
                and any(ln["detail"].get("code") == "SENDER_REJECTED" for ln in spoof))
        ext = inbox(dict(from_addr="lead1@gmail.test", thread_id=thread, text=f"DUYET {a1.action_id} {tok1}"))
        h.check("domain ngoài công ty → từ chối", "APPROVED" not in evs(ext))
        bad_dkim = inbox(dict(from_addr="lead1@example.test", thread_id=thread, dkim="fail",
                              text=f"DUYET {a1.action_id} {tok1}"))
        h.check("DKIM trượt → từ chối", "APPROVED" not in evs(bad_dkim))
        bad_spf = inbox(dict(from_addr="lead1@example.test", thread_id=thread, spf="softfail",
                             text=f"DUYET {a1.action_id} {tok1}"))
        h.check("SPF trượt → từ chối", "APPROVED" not in evs(bad_spf))
        wrong_thread = inbox(dict(from_addr="lead1@example.test", thread_id="thread-khac",
                                  text=f"DUYET {a1.action_id} {tok1}"))
        h.check("sai luồng → từ chối", "APPROVED" not in evs(wrong_thread))
        machine = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"DUYET {a1.action_id} {tok1}",
                             extra_headers=[(send_email.SENDER_HEADER, send_email.sender_header_value(CODE))]))
        h.check("thư mang header máy gửi → từ chối", "APPROVED" not in evs(machine))
        reuse = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"DUYET {a1.action_id} {tok1}"),
                      st=_state(a1, a2, a3, used_tokens={T.sha256_hex(tok1)}))
        h.check("mã đã dùng → TOKEN_REUSED", any(ln["detail"].get("code") == "TOKEN_REUSED" for ln in reuse)
                and "APPROVED" not in evs(reuse))
        twice = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"DUYET {a1.action_id} {tok1}"),
                      dict(from_addr="lead1@example.test", thread_id=thread, text=f"DUYET {a1.action_id} {tok1}"))
        h.check("cùng mã trong hai thư một mẻ → chỉ một lần duyệt", evs(twice).count("APPROVED") == 1, str(evs(twice)))
        late = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"DUYET {a1.action_id} {tok1}"),
                     now=NOW + timedelta(hours=25))
        h.check("mã hết hạn 24 giờ → TOKEN_EXPIRED", any(ln["detail"].get("code") == "TOKEN_EXPIRED" for ln in late))
        st_changed = _state(changed, a2, a3)
        chg = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"DUYET {a1.action_id} {tok1}"),
                    st=st_changed)
        h.check("giá trị đề xuất đổi → TOKEN_INVALID", any(ln["detail"].get("code") == "TOKEN_INVALID" for ln in chg))
        tier_low = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"DUYET {a2.action_id} {tok2}"))
        h.check("sai tier (T1 duyệt việc T2) → TIER_TOO_LOW",
                any(ln["detail"].get("code") == "TIER_TOO_LOW" for ln in tier_low) and "APPROVED" not in evs(tier_low))
        tier_ok = inbox(dict(from_addr="lead2@example.test", thread_id=thread, text=f"DUYET {a2.action_id} {tok2}"))
        h.check("người T2 duyệt việc T2 → APPROVED", "APPROVED" in evs(tier_ok))
        rej = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"TUCHOI {a1.action_id} CPI chưa ổn"))
        h.check("TUCHOI → REJECTED kèm hạn chặn đề xuất lại", "REJECTED" in evs(rej)
                and any(ln.get("detail", {}).get("suppress_days") == 7 for ln in rej))
        veto = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"VETO {a3.action_id}"))
        h.check("VETO hành động AUTO đang chờ → VETOED", "VETOED" in evs(veto))
        dung = inbox(dict(from_addr="nhanvien@example.test", thread_id="thu-moi", text="DUNG ZZ"))
        h.check("DUNG từ người trong domain, không mã, thư mới → KILL", "KILL" in evs(dung), str(evs(dung)))
        dung_ext = inbox(dict(from_addr="ai.do@outside.test", thread_id=thread, text="DUNG ZZ"))
        h.check("DUNG từ ngoài domain → không dừng", "KILL" not in evs(dung_ext))
        order = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"DUYET {a1.action_id} {tok1}"),
                      dict(from_addr="lead2@example.test", thread_id=thread, text="DUNG ZZ"))
        main = [e for e in evs(order) if e != "ALERT"]
        h.check("DUNG được xử lý trước mọi lệnh khác", main[:1] == ["KILL"], str(main))
        many = inbox(dict(from_addr="lead1@example.test", thread_id=thread,
                          text="\n".join(f"VETO GA-ZZ-20261106-{i:02d}" for i in range(1, 8))))
        h.check("quá 5 lệnh/thư → chỉ đọc 5 + ghi chú",
                any("quá 5 lệnh" in ln["detail"].get("text", "") for ln in many))
        cmds = A.parse_commands("duyet GA-ZZ-20261106-01 abcdefghij\nDUNG HOAN ZZ\nTIEPTUC ZZ ABCDEFGHIJ\nchào bạn")
        h.check("tách lệnh: chữ thường + DUNG HOAN + TIEPTUC", [c.verb for c in cmds] ==
                [T.ApprovalVerb.DUYET, T.ApprovalVerb.DUNG_HOAN, T.ApprovalVerb.TIEPTUC]
                and cmds[0].token == "ABCDEFGHIJ", str(cmds))

        # HOAN — biên nhận + mã hoàn
        a4 = _action("GA-ZZ-20261105-04", _proposal(), cls=T.ActionClass.T1, state=T.ActionState.EXECUTED,
                     executed_at=NOW - timedelta(hours=2))
        tok_h = A.issue_token(A.action_scope(a4, T.ApprovalVerb.HOAN), key)
        res = T.ExecResult(a4.action_id, T.ActionState.EXECUTED, "APPLIED", 0, after_live=1650.0,
                           request_ids=["rid-1"])
        rec = A.build_receipt_email(_ctx(), a4, res, tok_h, "f" * 64, d, _control())
        rtext = rec.get_body(preferencelist=("plain",)).get_content()
        h.check("biên nhận có đầu chuỗi sổ + dòng HOAN", "f" * 64 in rtext and f"HOAN {a4.action_id} {tok_h}" in rtext)
        hoan = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"HOAN {a4.action_id} {tok_h}"),
                     st=_state(a4))
        prop = [ln for ln in hoan if ln["event"] == "PROPOSED"]
        h.check("HOAN hợp lệ → đề xuất hoàn (parent = action, đã duyệt sẵn)",
                prop and prop[0]["parent_id"] == a4.action_id and prop[0]["after"] == 1500.0
                and prop[0]["rule_id"] == "EMAIL_ROLLBACK" and prop[0]["approval"].get("token_sha256"))
        dh = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text="DUNG HOAN ZZ"), st=_state(a4))
        h.check("DUNG HOAN → KILL + hoàn lần tăng 7 ngày", evs(dh)[:1] == ["KILL"]
                and any(ln.get("rule_id") == "STOP_ROLLBACK" for ln in dh), str(evs(dh)))

        # TIEPTUC (T2) + KICHHOAT (T3, thư thứ hai)
        kill_since = NOW - timedelta(hours=1)
        st_k = _state(a1, kill=T.KillState(True, CODE, kill_since.isoformat(), "auto", "x", "ledger"))
        tok_t = A.issue_token(A.product_scope(T.ApprovalVerb.TIEPTUC, CODE,
                                              expires_at=(kill_since + timedelta(hours=24)).isoformat()), key)
        tt1 = inbox(dict(from_addr="lead1@example.test", thread_id=thread, text=f"TIEPTUC ZZ {tok_t}"), st=st_k)
        h.check("TIEPTUC bởi T1 → TIER_TOO_LOW", "RESUME" not in evs(tt1))
        tt2 = inbox(dict(from_addr="lead2@example.test", thread_id=thread, text=f"TIEPTUC ZZ {tok_t}"), st=st_k)
        h.check("TIEPTUC bởi T2 với mã đúng → RESUME", "RESUME" in evs(tt2))
        req = {"hashes": dict(HASHES), "nonce": "n0nce", "expires_at": (NOW + timedelta(hours=20)).isoformat()}
        tok_k = A.issue_token(A.product_scope(T.ApprovalVerb.KICHHOAT, CODE, expires_at=req["expires_at"],
                                              hashes=req["hashes"], nonce=req["nonce"]), key)
        m1, m2 = A.build_activation_emails(_ctx(), _control(), "mode: SHADOW → APPROVE", tok_k, d)
        t1 = m1.get_body(preferencelist=("plain",)).get_content()
        t2 = m2.get_body(preferencelist=("plain",)).get_content()
        h.check("kích hoạt: thư 1 có diff, KHÔNG có mã; thư 2 có mã; chỉ gửi T3",
                "SHADOW → APPROVE" in t1 and tok_k not in t1 and f"KICHHOAT ZZ {tok_k}" in t2
                and m1["To"] == "owner@example.test" and m2["To"] == "owner@example.test")
        k2 = inbox(dict(from_addr="lead2@example.test", thread_id=thread, text=f"KICHHOAT ZZ {tok_k}"),
                   activation_request=req)
        h.check("KICHHOAT bởi T2 → từ chối", "CONTROL_ACTIVATE" not in evs(k2))
        k3 = inbox(dict(from_addr="owner@example.test", thread_id=thread, text=f"KICHHOAT ZZ {tok_k}"),
                   activation_request=req)
        act = [ln for ln in k3 if ln["event"] == "CONTROL_ACTIVATE"]
        h.check("KICHHOAT bởi T3 + mã thư 2 → CONTROL_ACTIVATE mang 4 mã băm",
                act and all(act[0][k] == v for k, v in HASHES.items()))
        # bậc HIỆU LỰC của control (không chỉ danh bạ runner): người T2/T3 trong danh bạ (products ALL) mà control
        # không khai → TIEPTUC / KICHHOAT bị từ chối TIER_TOO_LOW (sau hai lệnh này không còn guard nào kiểm lại người)
        c_no_lead2 = _control()
        c_no_lead2.approver_tiers = {"T1": ["ZzLead1"], "T2": [], "T3": ["ZzOwner"]}
        tt3 = inbox(dict(from_addr="lead2@example.test", thread_id=thread, text=f"TIEPTUC ZZ {tok_t}"), st=st_k,
                    control=c_no_lead2)
        h.check("TIEPTUC bởi người chỉ có trong danh bạ (control không khai) → TIER_TOO_LOW, không RESUME",
                "RESUME" not in evs(tt3) and any((ln.get("detail") or {}).get("code") == "TIER_TOO_LOW"
                                                 and "approver_tiers" in str(ln.get("note")) for ln in tt3), str(tt3)[:300])
        tt4 = inbox(dict(from_addr="lead2@example.test", thread_id=thread, text=f"TIEPTUC ZZ {tok_t}"), st=st_k,
                    control=None)
        h.check("TIEPTUC khi không có control → từ chối (không chỉ dựa danh bạ)", "RESUME" not in evs(tt4))
        c_lead2_t1 = _control()
        c_lead2_t1.approver_tiers = {"T1": ["ZzLead1", "ZzLead2"], "T3": ["ZzOwner"]}
        tt5 = inbox(dict(from_addr="lead2@example.test", thread_id=thread, text=f"TIEPTUC ZZ {tok_t}"), st=st_k,
                    control=c_lead2_t1)
        h.check("TIEPTUC: danh bạ T2 nhưng control chỉ T1 → TIER_TOO_LOW (lấy bậc thấp hơn của hai nơi)",
                "RESUME" not in evs(tt5) and "chỉ có lớp T1" in json.dumps(tt5, ensure_ascii=False))
        c_no_owner = _control()
        c_no_owner.approver_tiers = {"T1": ["ZzLead1"], "T2": ["ZzLead2"], "T3": []}
        k4 = inbox(dict(from_addr="owner@example.test", thread_id=thread, text=f"KICHHOAT ZZ {tok_k}"),
                   activation_request=req, control=c_no_owner)
        h.check("KICHHOAT bởi T3 của danh bạ mà control không có ở T3 → từ chối",
                "CONTROL_ACTIVATE" not in evs(k4) and any((ln.get("detail") or {}).get("code") == "TIER_TOO_LOW"
                                                           for ln in k4), str(evs(k4)))
        c_boss = _control()
        c_boss.approver_tiers = {"T1": ["ZzLead1"], "T2": ["ZzLead2"], "T3": ["ZzOwner"]}
        h.check("control_tier: bậc cao nhất của handle trong control; không có → None",
                A.control_tier(c_boss, "ZzOwner") is T.ActionClass.T3 and A.control_tier(c_boss, "ZzLead2")
                is T.ActionClass.T2 and A.control_tier(c_boss, "ZzX") is None and A.control_tier(None, "ZzOwner") is None)

        # lệnh tay — mã 6 số
        wr = T.WriteRequest(product=CODE, customer_id=fakes.FAKE_ACCOUNT, campaign_id="501",
                            field=T.Field.DAILY_BUDGET, after=1600.0, expect_before=1500.0,
                            currency=fakes.FAKE_CURRENCY, kpi=None, reason="lệnh tay", manual_order="ZzLead1")
        nonce = A.new_manual_nonce()
        issued = A.manual_issue_minute(NOW)
        c6 = A.issue_manual_confirm("ZzLead1", wr, key, now=NOW, nonce=nonce)

        def vmc(code6, handle, req, at, n=nonce, minute=issued):
            return A.verify_manual_confirm(code6, handle, req, key, now=at, issued_minute=minute, nonce=n)

        h.check("mã xác nhận 6 số còn hạn ở +29 phút",
                T.CONFIRM_CODE_RE.match(c6) and vmc(c6, "ZzLead1", wr, NOW + timedelta(minutes=29)))
        h.check("mã xác nhận hết hạn ở +31 phút", not vmc(c6, "ZzLead1", wr, NOW + timedelta(minutes=31)))
        h.check("mã xác nhận gắn đúng lệnh + đúng người",
                not vmc(c6, "ZzLead1", dataclasses.replace(wr, after=1700.0), NOW)
                and not vmc(c6, "ZzLead2", wr, NOW))
        h.check("mã xác nhận gắn đúng lần phát (nonce khác / phút phát khác / trước phút phát → không nhận)",
                not vmc(c6, "ZzLead1", wr, NOW, n=A.new_manual_nonce())
                and not vmc(c6, "ZzLead1", wr, NOW + timedelta(minutes=2), minute=issued + 1)
                and not vmc(c6, "ZzLead1", wr, NOW - timedelta(minutes=1)))
        h.raises("phát mã thiếu nonce → ApprovalError", T.ApprovalError, A.issue_manual_confirm, "ZzLead1", wr, key,
                 now=NOW, nonce="")
        h.check("mã chữ số Unicode → không nhận, không ném lỗi", not vmc("١٢٣٤٥٦", "ZzLead1", wr, NOW))
        mc = A.build_manual_confirm_email(_ctx(), "ZzLead1", wr, c6, d)
        h.check("thư mã xác nhận chỉ tới chính người ra lệnh", mc["To"] == "lead1@example.test" and not mc["Cc"])

        # chống tự duyệt + tổng hợp tuần + G22
        cfg = tmp / "cfgcheck"
        cfg.mkdir(parents=True, exist_ok=True)
        (cfg / f"gmail-{fakes.FAKE_MAILBOX}-credentials.json").write_text("{}", encoding="utf-8")
        h.check("preflight sạch khi chỉ có token hộp thư bot",
                A.preflight_self_approval(d, config_dir=cfg, mailboxes={fakes.FAKE_MAILBOX}) == [])
        (cfg / "gmail-personal-credentials.json").write_text("{}", encoding="utf-8")
        (cfg / "other-credentials.json").write_text('{"user": "owner@example.test"}', encoding="utf-8")
        probs = A.preflight_self_approval(d, config_dir=cfg, mailboxes={fakes.FAKE_MAILBOX})
        h.check("preflight CẢNH BÁO P2 (D6) token Gmail cá nhân + chìa gắn email người duyệt, không nêu email",
                len(probs) == 2 and all(x.startswith("[P2]") for x in probs)
                and not any("owner@" in x for x in probs), str(probs))
        try:
            warn = A.assert_no_self_approval(d, config_dir=cfg, mailboxes={fakes.FAKE_MAILBOX})
            raised = False
        except T.ApprovalError:
            warn, raised = [], True
        h.check("assert_no_self_approval KHÔNG còn ném (D6: không DỪNG sản phẩm) — trả cảnh báo", not raised
                and warn == probs, str(warn))
        a_dig = dataclasses.replace(a1, approvals=[T.ApprovalRecord(T.ApprovalVerb.DUYET, "ZzLead1",
                                                                     (NOW - timedelta(days=2)).isoformat(), "h")])
        dig = A.build_weekly_digests(_ctx(), _state(a_dig), d, now=NOW)
        h.check("tổng hợp tuần: một thư cho người đã duyệt", list(dig) == ["ZzLead1"]
                and a1.action_id in dig["ZzLead1"].get_body(preferencelist=("plain",)).get_content())
        same = _proposal(after=1652.0)
        h.check("G22 still_valid: cùng luật+chiều, lệch trong bước làm tròn", A.still_valid(a1, [same]))
        h.check("G22 still_valid: chiều ngược → hết hiệu lực",
                not A.still_valid(a1, [_proposal(after=1400.0)]) and not A.still_valid(a1, []))


# ----------------------------------------------------------------------------- executor
def _t_executor(h: Harness, tmp: Path) -> None:
    from uac_autopilot import executor as X
    from uac_autopilot import ledger as L
    aid = "GA-ZZ-20261106-01"

    # writer_argv: chỉ khác nhau đúng cờ ghi thật; tCPA bắt buộc KPI
    with _root(tmp, "argv"):
        a = _action(aid, _proposal("501", T.Field.TARGET_CPA, 9.5, 9.0, rule=T.RuleId.R6_PRESSURE))
        req = X.to_write_request(a, _ctx(), _control(), actor="uac-autopilot@FAKE-RUNNER")
        dry, real = X.writer_argv(req, real=False), X.writer_argv(req, real=True)
        h.check("argv thật = argv thử + đúng một cờ ghi", len(real) == len(dry) + 1 and set(real) - set(dry) == {X.REAL_FLAG})
        h.check("argv mang action-id + KPI ô + expect-before + tiền tệ control",
                all(x in dry for x in ("--action-id", aid, "--kpi", "10", "--expect-before", "9.5", "--currency",
                                       fakes.FAKE_CURRENCY)))
        h.raises("đòn bẩy không cho phép trên camp → từ chối", T.ConfigError, X.to_write_request,
                 _action(aid, _proposal("503", T.Field.TARGET_CPA, 12.0, 11.0, cell=fakes.CELL_M2)), _ctx(),
                 _control(), actor="x")
        import google_ads_update as gau
        p1 = X.permit_for(dry, KEYS["permit"])
        h.check("giấy phép HMAC tất định theo lệnh, đổi giá trị → đổi giấy phép, cờ ghi thật không đổi giấy phép",
                p1 == X.permit_for(real, KEYS["permit"]) and p1 != X.permit_for(
                    X.writer_argv(dataclasses.replace(req, after=9.1), real=True), KEYS["permit"])
                and p1 == T.hmac_hex(KEYS["permit"], gau.permit_message(gau.build_parser().parse_args(dry))))

    # đường thành công + 429 lùi + idempotent + đối soát khớp
    with _root(tmp, "happy"), _guards() as gcalls:
        c = _client()
        c.script["real"] = ["429"]
        a = _action(aid, _proposal())
        st = _state(a)
        r = X.execute_action(a, _gctx(st), c, keys=KEYS, now=NOW)
        h.check("thực thi → EXECUTED, giá trị live = đích", r.state is T.ActionState.EXECUTED
                and abs(c.value("501", "daily_budget") - 1650.0) < 1e-6, f"{r.state} {r.writer_outcome} {r.message}")
        h.check("429 → lùi 5 giây rồi gửi lại, chỉ áp một lần", 5 in c.slept and len(c.real_writes()) == 2
                and sum(1 for e in c.events if e["client_type"] == "GOOGLE_ADS_API") == 1, str(c.slept))
        kinds = c.kinds()
        h.check("validateOnly chạy trước lệnh ghi thật", "validate" in kinds and kinds.index("validate") < kinds.index("real"))
        h.check("guard pha EXECUTE chạy lại với live + validate", gcalls and gcalls[0][1] is T.Phase.EXECUTE
                and gcalls[0][2] and gcalls[0][3], str(gcalls))
        ev = _events(aid)
        h.check("sổ: INTENT rồi đúng một dòng kết thúc EXECUTED", ev == ["INTENT", "EXECUTED"], str(ev))
        n_calls = len(c.calls)
        r2 = X.execute_action(a, _gctx(st), c, keys=KEYS, now=NOW)
        h.check("chạy lại với trạng thái cũ → không gọi Google, không ghi thêm", r2.writer_outcome == "SKIPPED"
                and len(c.calls) == n_calls and _events(aid) == ["INTENT", "EXECUTED"], r2.message)
        from uac_autopilot import reconcile as R
        rows = X._change_rows(c.events, fakes.FAKE_ACCOUNT, c.bot_identity)
        rr = R.reconcile(CODE, L.read(CODE), rows, bot_identities=[c.bot_identity], control=_control(), policy=_policy(),
                         now=NOW + timedelta(hours=30))
        h.check("đối soát sổ thật ↔ change_event của bot → khớp", rr.ok and not rr.kill, str(rr.mismatches))
        lsx = L.load_state(CODE, key=KEYS["ledger"], now=NOW)
        h.check("sổ suy ra EXECUTED + giá trị đọc lại", lsx.actions[aid].state is T.ActionState.EXECUTED
                and abs(float(lsx.actions[aid].executed_after) - 1650.0) < 1e-6)

    # SHADOW / camp SHADOW / không phải runner → 0 lần gọi
    with _root(tmp, "shadow"), _guards():
        c = _client()
        a = _action(aid, _proposal())
        r = X.execute_action(a, _gctx(_state(a), mode=T.Mode.SHADOW), c, keys=KEYS, now=NOW)
        h.check("SHADOW → không gọi Google (kể cả validate), không ghi sổ",
                r.writer_outcome == "NOT_EXECUTED" and c.calls == [] and _events() == [], r.message)
        ctl = _control(camp_modes={"501": "SHADOW"})
        r = X.execute_action(a, _gctx(_state(a), control=ctl), c, keys=KEYS, now=NOW)
        h.check("camp khai SHADOW trong chế độ APPROVE → không gọi Google", c.calls == [] and not c.real_writes())
        r = X.execute_action(a, _gctx(_state(a), run=_run(runner=False)), c, keys=KEYS, now=NOW)
        h.check("máy không phải runner → không gọi Google", c.calls == [])
        auto = _action(aid, _proposal(), cls=T.ActionClass.AUTO)
        X.execute_action(auto, _gctx(_state(auto), mode=T.Mode.APPROVE), c, keys=KEYS, now=NOW)
        h.check("lớp AUTO ở chế độ APPROVE → không gọi Google", c.calls == [])
        r = X.validate_action(a, _gctx(_state(a)), c)
        h.check("validate_action chỉ chạy validateOnly", r.writer_outcome == "DRY_RUN_OK" and not c.real_writes()
                and c.validations(), r.message)

    # trôi giá trị trước khi ghi → ABORTED, không validate, không ghi
    with _root(tmp, "drift"), _guards():
        c = _client()
        c.human_edit("501", "daily_budget", 1400.0, at=NOW - timedelta(minutes=5))
        a = _action(aid, _proposal())
        r = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        h.check("live lệch giá trị trước (G18) → ABORTED, 0 validate, 0 ghi", r.state is T.ActionState.ABORTED
                and not c.validations() and not c.real_writes() and _events(aid) == ["INTENT", "ABORTED"],
                f"{r.state} {_events(aid)}")

    # guard pha thực thi chặn → ABORTED (đã validate, không ghi)
    with _root(tmp, "guardblock"), _guards(T.GuardOutcome.BLOCK, T.GuardId.G12):
        c = _client()
        a = _action(aid, _proposal())
        r = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        h.check("guard chặn ở pha thực thi → ABORTED, không ghi", r.state is T.ActionState.ABORTED
                and not c.real_writes() and "G12" in r.message, r.message)
    with _root(tmp, "defer"), _guards(g19=T.GuardOutcome.DEFER):
        c = _client()
        a = _action(aid, _proposal())
        r = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        h.check("G19 hoãn → giữ APPROVED cho lượt sau, không dòng sổ, không gọi Google",
                r.writer_outcome == "DEFERRED" and r.state is T.ActionState.APPROVED and c.calls == []
                and _events() == [])

    # đọc lại lệch → READBACK_MISMATCH + KILL, không ghi sửa
    with _root(tmp, "readback"), _guards():
        c = _client()
        c.drift = lambda camp: camp.__setitem__("budget", camp["budget"] + 7 * MICROS)
        a = _action(aid, _proposal())
        r = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        h.check("đọc lại lệch → READBACK_MISMATCH + KILL", r.state is T.ActionState.READBACK_MISMATCH and r.kill
                and "KILL" in _events(), f"{r.state} {_events()}")
        h.check("đọc lại sau 10 s và 60 s, không ghi sửa", 10 in c.slept and 60 in c.slept and len(c.real_writes()) == 1)
        b = _action("GA-ZZ-20261106-02", _proposal("502", before=250.0, after=270.0))
        r = X.execute_action(b, _gctx(_state(b)), c, keys=KEYS, now=NOW)
        h.check("sản phẩm đã dừng → lệnh sau không chạy", r.writer_outcome == "KILLED" and len(c.real_writes()) == 1)

    # timeout sau khi Google đã nhận → ALREADY_APPLIED, không gửi lần hai
    with _root(tmp, "timeout"), _guards():
        c = _client()
        c.script["real"] = ["timeout_after_apply"]
        a = _action(aid, _proposal())
        r = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        h.check("timeout sau khi áp → ALREADY_APPLIED, đúng 1 lần gửi", r.state is T.ActionState.ALREADY_APPLIED
                and len(c.real_writes()) == 1 and not r.kill, f"{r.state} {r.writer_outcome}")

    # live đổi từ chỗ khác giữa chừng → UNKNOWN + KILL, không gửi lại
    with _root(tmp, "unknown"), _guards():
        c = _client()
        c.script["real"] = ["timeout_other"]
        a = _action(aid, _proposal("501", T.Field.TARGET_CPA, 9.5, 9.0, rule=T.RuleId.R6_PRESSURE), cls=T.ActionClass.T1)
        r = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        h.check("UNKNOWN_NEEDS_RECONCILE → UNKNOWN + KILL, đúng 1 lần gửi", r.state is T.ActionState.UNKNOWN and r.kill
                and len(c.real_writes()) == 1, f"{r.state} {r.writer_outcome}")

    # chết giữa INTENT và lệnh ghi → khôi phục WAL
    for name, setup, want in (("wal-notsent", None, T.ActionState.FAILED),
                              ("wal-applied", 1650.0, T.ActionState.ALREADY_APPLIED),
                              ("wal-other", 1777.0, T.ActionState.UNKNOWN)):
        with _root(tmp, name), _guards():
            c = _client()
            a = _action(aid, _proposal())
            L.append(CODE, L.action_entry(T.LedgerEvent.PROPOSED, a, _run(), HASHES, actor="system",
                                          state=T.ActionState.APPROVED), key=KEYS["ledger"], now=NOW)
            L.append(CODE, L.action_entry(T.LedgerEvent.INTENT, a, _run(), HASHES, actor="uac-autopilot@FAKE-RUNNER",
                                          state=T.ActionState.INTENT), key=KEYS["ledger"], now=NOW)
            if setup is not None:
                c.camps["501"]["budget"] = int(setup * MICROS)
            st = L.load_state(CODE, key=KEYS["ledger"], now=NOW)
            rs = X.recover_intents(CODE, st, c, keys=KEYS, now=NOW, run=_run())
            h.check(f"khôi phục WAL ({name}) → {want.value}", len(rs) == 1 and rs[0].state is want
                    and not c.real_writes() and not c.validations(),
                    str([(x.state, x.writer_outcome) for x in rs]))
            if want is T.ActionState.UNKNOWN:
                h.check("khôi phục WAL lệch cả hai giá trị → KILL", rs and rs[0].kill and "KILL" in _events())
            st2 = L.load_state(CODE, key=KEYS["ledger"], now=NOW)
            h.check(f"khôi phục WAL ({name}) idempotent", X.recover_intents(CODE, st2, c, keys=KEYS, now=NOW,
                                                                           run=_run()) == [])

    # sổ bị sửa → từ chối + KILL, không gọi Google
    with _root(tmp, "tamper"), _guards():
        c = _client()
        a = _action(aid, _proposal())
        X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        files = sorted(L.ledger_dir(CODE).glob("*.jsonl"))
        import re
        raw = files[0].read_text(encoding="utf-8")
        txt = re.sub(r'"after":\s*1650\.0', '"after": 1950.0', raw, count=1)
        h.check("đã sửa tay một dòng sổ (chuẩn bị phép thử)", txt != raw)
        files[0].write_text(txt, encoding="utf-8")
        n = len(c.calls)
        b = _action("GA-ZZ-20261106-02", _proposal("502", before=250.0, after=270.0))
        r = X.execute_action(b, _gctx(_state(b)), c, keys=KEYS, now=NOW)
        h.check("sổ bị sửa tay → LEDGER_BROKEN + kill, không gọi Google", r.writer_outcome == "LEDGER_BROKEN"
                and r.kill and len(c.calls) == n, r.message)
        r = X.execute_action(b, _gctx(_state(b, chain_ok=False)), c, keys=KEYS, now=NOW)
        h.check("state chuỗi hỏng → không gọi Google", r.kill and len(c.calls) == n)

    # P0b: lệnh ghi thật mang giấy phép hợp lệ (ký bằng khoá permit trên permit_message của writer)
    import google_ads_update as gau
    with _root(tmp, "permit"), _guards():
        c = _client()
        seen: list = []
        orig_exec = gau.execute

        def spy(ns, **kw):
            seen.append((ns, kw.get("authz")))
            return orig_exec(ns, **kw)

        gau.execute = spy
        try:
            a = _action(aid, _proposal())
            r = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        finally:
            gau.execute = orig_exec
        real_ns = [ns for ns, _ in seen if ns.apply]
        h.check("P0b: lệnh ghi thật mang --permit = HMAC(khoá permit, permit_message) + nguồn uỷ quyền tiêm",
                r.state is T.ActionState.EXECUTED and len(real_ns) == 1
                and real_ns[0].permit == T.hmac_hex(KEYS["permit"], gau.permit_message(real_ns[0]))
                and all(az is not None for ns, az in seen if ns.apply)
                and r.writer_record.get("authorization") == "permit", f"{r.state} {r.writer_outcome} {r.message}")
        h.check("P0b: lượt validateOnly không mang giấy phép, không cần sổ",
                all(ns.permit is None and az is None for ns, az in seen if not ns.apply) and len(seen) == 2)

    # P0b: sổ bị đụng GIỮA dòng INTENT và lệnh ghi thật → writer từ chối, 0 lệnh ghi, KILL
    def _tamper_between(name: str, tamper) -> None:
        with _root(tmp, name), _guards():
            c = _client()
            a = _action(aid, _proposal())
            orig_reserve = X._reserve

            def reserve_then_tamper(*args, **kw):
                tamper(a)
                return orig_reserve(*args, **kw)

            X._reserve = reserve_then_tamper
            try:
                r = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
            finally:
                X._reserve = orig_reserve
            # chuỗi đã hỏng thì sổ từ chối mọi dòng mới (kể cả KILL) — lượt sau executor tự dừng vì LEDGER_BROKEN
            h.check(f"P0b ({name}): writer từ chối sau INTENT, 0 lệnh ghi thật, dừng sản phẩm",
                    r.state is T.ActionState.REFUSED and not c.real_writes() and r.kill
                    and ("KILL" in _events() or name == "tamper-raw")
                    and c.validations() and abs(c.value("501", "daily_budget") - 1500.0) < 1e-6,
                    f"{r.state} {r.writer_outcome} {r.refusal} {r.message}")
            return r

    def _raw_edit(a: T.Action) -> None:
        f = sorted(L.ledger_dir(CODE).glob("*.jsonl"))[-1]
        lines = f.read_text(encoding="utf-8").splitlines()
        x = json.loads(lines[-1])
        x["after"] = 1950.0
        lines[-1] = json.dumps(x, ensure_ascii=False)
        f.write_text("\n".join(lines) + "\n", encoding="utf-8")

    def _hashed_veto(a: T.Action) -> None:
        L.append(CODE, L.action_entry(T.LedgerEvent.VETOED, a, _run(), HASHES, actor="human:ZzLead1"),
                 key=KEYS["ledger"], now=NOW)

    r1 = _tamper_between("tamper-raw", _raw_edit)
    h.check("P0b: sửa tay dòng INTENT (sai HMAC) → LEDGER_UNVERIFIED", r1 is not None
            and r1.refusal == "LEDGER_UNVERIFIED", str(r1 and r1.refusal))
    # dòng VETO HỢP LỆ (đúng chuỗi HMAC) chen vào giữa INTENT và lệnh ghi = người thắng đua, không phải sổ bị đụng:
    # writer vẫn từ chối (0 lệnh ghi) nhưng executor chỉ huỷ action, KHÔNG dừng sản phẩm
    with _root(tmp, "veto-race"), _guards():
        c = _client()
        a = _action(aid, _proposal())
        orig_reserve = X._reserve

        def reserve_then_veto(*args, **kw):
            _hashed_veto(a)
            return orig_reserve(*args, **kw)

        X._reserve = reserve_then_veto
        try:
            r2 = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        finally:
            X._reserve = orig_reserve
        h.check("P0b: VETO hợp lệ chen vào sau INTENT → writer từ chối, 0 lệnh ghi, action ABORTED, KHÔNG KILL",
                r2.refusal == "NOT_APPROVED_IN_LEDGER" and r2.state is T.ActionState.ABORTED and not r2.kill
                and "KILL" not in _events() and not c.real_writes(),
                f"{r2.state} {r2.refusal} kill={r2.kill} {_events()}")

    # VETO hợp lệ đã nằm trên đĩa TRƯỚC lượt thực thi (snapshot trong bộ nhớ còn APPROVED) → SKIPPED, không INTENT
    with _root(tmp, "veto-before"), _guards():
        c = _client()
        a = _action(aid, _proposal())
        _hashed_veto(a)
        r3 = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        h.check("P0b: VETO đã trên đĩa trước lượt chạy (bộ nhớ cũ còn APPROVED) → SKIPPED, không INTENT, 0 gọi Google",
                r3.writer_outcome == "SKIPPED" and "INTENT" not in _events(aid) and not c.real_writes()
                and not r3.kill, f"{r3.writer_outcome} {r3.message} {_events(aid)}")

    # P0b: runner thiếu khoá permit → NOT_EXECUTED, không dòng INTENT, không gọi Google
    with _root(tmp, "nopermit"), _guards():
        c = _client()
        a = _action(aid, _proposal())
        keys = {k: v for k, v in KEYS.items() if k != "permit"}
        r = X.execute_action(a, _gctx(_state(a)), c, keys=keys, now=NOW)
        h.check("P0b: thiếu khoá permit → NOT_EXECUTED, không INTENT, 0 lời gọi Google",
                r.writer_outcome == "NOT_EXECUTED" and "permit" in r.message and _events(aid) == []
                and c.calls == [], f"{r.writer_outcome} {r.message} {_events(aid)}")

    # execute_due: mỗi camp ≤ 1 lệnh/lượt; cặp R8 chỉ cộng khi lệnh cắt đã chạy
    with _root(tmp, "due"), _guards():
        c = _client()
        a1 = _action("GA-ZZ-20261106-01", _proposal())
        a2 = _action("GA-ZZ-20261106-02", _proposal("501", T.Field.TARGET_CPA, 9.5, 9.0, rule=T.RuleId.R6_PRESSURE))
        a3 = _action("GA-ZZ-20261106-03", _proposal("502", before=250.0, after=275.0, rule=T.RuleId.R8_REALLOC_ADD,
                                                    parent_id="GA-ZZ-20261106-09"))
        rs = X.execute_due(CODE, _run(), _gctx(_state(a1, a2, a3)), c, keys=KEYS, now=NOW)
        h.check("execute_due: một lệnh/camp, R8 cộng chờ lệnh cắt", [x.action_id for x in rs] == ["GA-ZZ-20261106-01"]
                and len([x for x in c.real_writes()]) == 1, str([(x.action_id, x.writer_outcome) for x in rs]))


# ----------------------------------------------------------------------------- watch
def _bundle(cid: str, ipd, cost_pd, *, start: date, end: date, settled_end: date) -> T.FactsBundle:
    days = []
    d = start
    while d <= end:
        i = ipd(d)
        days.append(T.CampaignDay(date=d, customer_id=fakes.FAKE_ACCOUNT, campaign_id=cid, campaign_name=cid,
                                  app_id=fakes.FAKE_APP, platform=T.Platform.ANDROID, cell=fakes.CELL_M1, managed=True,
                                  cost=float(cost_pd(d)), impressions=0, clicks=0, conversions=float(i), installs=float(i),
                                  install_share=1.0, settled=d <= settled_end))
        d += timedelta(days=1)
    return T.FactsBundle(product=CODE, as_of=AS_OF, data_through=settled_end, account_tz=fakes.FAKE_TZ,
                         currency=fakes.FAKE_CURRENCY, days=days, network=[], conv_actions=[], settings_latest={},
                         settings_snapshot_date=AS_OF, timeline=[], change_events=[], lineage={}, coverage={}, sources={})


def _t_watch(h: Harness, tmp: Path) -> None:
    from uac_autopilot import watch as W
    pol, ctl = _policy(), _control()
    settled = AS_OF - timedelta(days=2)
    d0 = AS_OF - timedelta(days=16)
    org = {d0 + timedelta(days=i): 400.0 for i in range(-40, 20)}

    def pressure(post: float, *, q=None, organic=org, organic_post=None):
        a = _action("GA-ZZ-20261021-01", _proposal("501", T.Field.TARGET_CPA, 10.0, 9.25, rule=T.RuleId.R6_PRESSURE,
                                                    review_date=(d0 + timedelta(days=14)).isoformat()),
                    cls=T.ActionClass.AUTO, state=T.ActionState.EXECUTED,
                    executed_at=datetime.combine(d0, datetime.min.time(), tzinfo=UTC).replace(hour=4))
        b = _bundle("501", lambda d: 200.0 if d <= d0 else post, lambda d: 1800.0, start=d0 - timedelta(days=30),
                    end=AS_OF - timedelta(days=1), settled_end=settled)
        series = organic
        if organic_post is not None:
            series = {d: (400.0 if d <= d0 else organic_post) for d in org}
        return W.evaluate(a, b, {}, q or {}, ctl, pol, _state(a), as_of=AS_OF, control_series=series)

    keep = pressure(195.0)
    h.check("ép tCPA, volume giữ → GIỮ", keep.verdict is T.WatchVerdict.KEEP and keep.rollback is None,
            f"{keep.verdict} {keep.eps}")
    marg = pressure(162.5)
    h.check("ép tCPA, ε trong (2; 3,5] → BIÊN + sàn nhớ 28 ngày", marg.verdict is T.WatchVerdict.MARGINAL
            and marg.memory_update.get("floor_memory") and marg.memory_update.get("floor_memory_until"),
            f"{marg.verdict} {marg.eps}")
    rev = pressure(140.0)
    h.check("ép tCPA, ε > 3,5 → HOÀN về tCPA cũ", rev.verdict is T.WatchVerdict.REVERT and rev.rollback is not None
            and rev.rollback.after == 10.0 and rev.rollback.parent_id == "GA-ZZ-20261021-01"
            and rev.rollback.is_increase, f"{rev.verdict} {rev.eps}")
    ctrl = pressure(160.0, organic_post=320.0)
    h.check("organic cùng thị trường giảm như camp → đối chứng trừ đi → GIỮ", ctrl.verdict is T.WatchVerdict.KEEP,
            f"{ctrl.verdict} {ctrl.numbers.get('adjusted_change')}")
    noc = pressure(140.0, organic=None)
    h.check("không có đối chứng → NO_CONTROL, không hoàn", noc.verdict is T.WatchVerdict.NO_CONTROL and noc.rollback is None)
    red_q = {"501": T.QualityVerdict("501", fakes.CELL_M1, T.QualityLevel.CAMPAIGN, T.QualityState.RED,
                                     T.QualityCause.TRAFFIC_QUALITY)}
    redv = pressure(195.0, q=red_q)
    h.check("ĐỎ ở cuối cửa sổ ép → HOÀN", redv.verdict is T.WatchVerdict.REVERT)

    # tăng ngân sách: +3 chờ; +7 mCPI
    def budget(post_ipd: float, days_ago: int = 9):
        e0 = AS_OF - timedelta(days=days_ago)
        a = _action("GA-ZZ-20261028-01", _proposal("501", T.Field.DAILY_BUDGET, 1000.0, 1200.0),
                    state=T.ActionState.EXECUTED,
                    executed_at=datetime.combine(e0, datetime.min.time(), tzinfo=UTC).replace(hour=4))
        b = _bundle("501", lambda d: 100.0 if d <= e0 else post_ipd, lambda d: 1000.0 if d <= e0 else 1200.0,
                    start=e0 - timedelta(days=20), end=AS_OF - timedelta(days=1), settled_end=settled)
        return a, W.evaluate(a, b, {}, {}, ctl, pol, _state(a), as_of=AS_OF)

    _, early = budget(105.0, days_ago=4)
    h.check("tăng ngân sách ở +4 ngày → CHỜ (chỉ kiểm guard)", early.verdict is T.WatchVerdict.PENDING)
    _, good = budget(125.0)
    h.check("tăng ngân sách, mCPI tốt → GIỮ", good.verdict is T.WatchVerdict.KEEP, str(good.numbers.get("mcpi_lo80_x_kpi")))
    a_half, half = budget(112.0)
    h.check("mCPI_lo80 trong (1,0; 1,2] × KPI → HOÀN NỬA", half.verdict is T.WatchVerdict.HALF_REVERT
            and half.rollback is not None and abs(half.rollback.after - 1100.0) < 1e-6
            and half.rollback.rule_id is T.RuleId.WATCH_HALF_ROLLBACK, str(half.numbers.get("mcpi_lo80_x_kpi")))
    _, bad = budget(105.0)
    h.check("mCPI_lo80 > 1,2 × KPI → HOÀN HẾT", bad.verdict is T.WatchVerdict.REVERT and bad.rollback.after == 1000.0)
    h.check("hoàn làm GIẢM chi → is_increase False", not bad.rollback.is_increase)
    done = dataclasses.replace(a_half, rolled_back_by="GA-ZZ-20261105-07")
    b2 = _bundle("501", lambda d: 100.0 if d <= AS_OF - timedelta(days=9) else 105.0, lambda d: 1200.0,
                 start=AS_OF - timedelta(days=29), end=AS_OF - timedelta(days=1), settled_end=settled)
    once = W.evaluate(done, b2, {}, {}, ctl, pol, _state(done), as_of=AS_OF)
    h.check("mỗi action chỉ hoàn một lần", once.rollback is None)
    h.check("due: mốc +7 của lần tăng ngân sách", "GA-ZZ-20261030-01" in W.due(
        _state(_action("GA-ZZ-20261030-01", _proposal(), state=T.ActionState.EXECUTED,
                       executed_at=datetime.combine(AS_OF - timedelta(days=7), datetime.min.time(), tzinfo=UTC))),
        as_of=AS_OF, policy=pol))

    # ĐỎ / VÀNG trong 7 ngày sau lần tăng của bot
    inc = _action("GA-ZZ-20261103-01", _proposal(), state=T.ActionState.EXECUTED, executed_at=NOW - timedelta(days=3))
    old = _action("GA-ZZ-20261025-01", _proposal("502", before=250.0, after=275.0), state=T.ActionState.EXECUTED,
                  executed_at=NOW - timedelta(days=12))
    h.check("ĐỎ chỉ do retention (không CPR3 xấu, không cờ rác) → KHÔNG hoàn R2 (plan R2)",
            W.quality_rollbacks(_state(inc, old), red_q, pol, as_of=AS_OF) == [])
    red_cpr3 = {"501": dataclasses.replace(red_q["501"], metrics={"cpr3": {"rel": 0.25, "state": "AMBER"}})}
    rq = W.quality_rollbacks(_state(inc, old), red_cpr3, pol, as_of=AS_OF)
    h.check("ĐỎ do traffic + CPR3 xấu trong 7 ngày sau lần tăng → hoàn hết (R2)", len(rq) == 1
            and rq[0].rule_id is T.RuleId.R2_QUALITY_ROLLBACK and rq[0].after == 1500.0, str(rq))
    amb = {"501": dataclasses.replace(red_q["501"], state=T.QualityState.AMBER)}
    aq = W.quality_rollbacks(_state(inc), amb, pol, as_of=AS_OF)
    h.check("VÀNG → hoàn một nửa lần tăng", len(aq) == 1 and abs(aq[0].after - 1575.0) < 1e-6)
    rel = {"501": dataclasses.replace(red_q["501"], cause=T.QualityCause.APP_RELEASE)}
    h.check("ĐỎ do bản phát hành app → không hoàn", W.quality_rollbacks(_state(inc), rel, pol, as_of=AS_OF) == [])
    # nhịp TUẦN: verdict mang tuần cohort T2 26/10–CN 01/11 (chấm từ thứ Năm 05/11); "trong 7 ngày sau thay đổi" so
    # TUẦN COHORT với ngày thay đổi, không so ngày chạy
    red_wk = {"501": dataclasses.replace(red_cpr3["501"], week="2026-10-26")}

    def inc_at(d: date, aid: str) -> T.Action:
        return _action(aid, _proposal(), state=T.ActionState.EXECUTED,
                       executed_at=datetime.combine(d, datetime.min.time(), tzinfo=UTC).replace(hour=5))
    # W4: lần tăng T2–T5 sau tuần cohort, khi verdict tuần đó CÒN CHỜ (lượt QUALITY thứ Năm chưa kéo) → chịu verdict đó
    pend_wk = inc_at(date(2026, 11, 3), "GA-ZZ-20261103-09")
    rp = W.quality_rollbacks(_state(pend_wk), red_wk, pol, as_of=AS_OF)
    h.check("tuần: tăng 03/11 khi verdict tuần 26/10 còn chờ → tuần đó ĐỎ thì hoàn R2",
            len(rp) == 1 and rp[0].parent_id == "GA-ZZ-20261103-09" and rp[0].after == 1500.0, str(rp))
    thu_am = inc_at(date(2026, 11, 5), "GA-ZZ-20261105-09")
    h.check("tuần: tăng sáng thứ Năm 05/11 (trước lượt kéo tuần) → vẫn chịu verdict tuần 26/10",
            len(W.quality_rollbacks(_state(thu_am), red_wk, pol, as_of=AS_OF)) == 1)
    after_wk = inc_at(date(2026, 11, 6), "GA-ZZ-20261106-09")
    h.check("tuần: tăng thứ Sáu 06/11 (verdict tuần 26/10 đã bắt buộc có) → không quy lỗi, không hoàn",
            W.quality_rollbacks(_state(after_wk), red_wk, pol, as_of=AS_OF) == [])
    h.check("tuần: quality_week_pending_at — T2–T5 sau tuần còn chờ, thứ Sáu thì không, trong tuần thì không",
            T.quality_week_pending_at(date(2026, 10, 26), date(2026, 11, 2))
            and T.quality_week_pending_at(date(2026, 10, 26), date(2026, 11, 5))
            and not T.quality_week_pending_at(date(2026, 10, 26), date(2026, 11, 6))
            and not T.quality_week_pending_at(date(2026, 10, 26), date(2026, 11, 1)))
    red_ev = W.evaluate(inc_at(date(2026, 11, 2), "GA-ZZ-20261102-09"), _bundle(
        "501", lambda d: 100.0, lambda d: 1000.0, start=AS_OF - timedelta(days=10), end=AS_OF - timedelta(days=1),
        settled_end=settled), {}, red_wk, ctl, pol, _state(), as_of=AS_OF)
    h.check("watch: tăng 02/11, tuần 26/10 ra ĐỎ ở lượt thứ Năm → HOÀN ở mốc theo dõi (không chờ tuần sau)",
            red_ev.verdict is T.WatchVerdict.REVERT and red_ev.rollback is not None, str(red_ev.verdict))
    # W2: hai lần tăng chồng nhau (A1 09/11 1500→1950, A2 16/11 1950→2535); tuần 09/11 ĐỎ ra 19/11 → MỘT đề xuất,
    # cha = A2 (before = giá trị đang chạy 2535, G18 khớp), về giá trị trước A1 (1500)
    red_w2 = {"501": dataclasses.replace(red_cpr3["501"], week="2026-11-09")}
    a1 = _action("GA-ZZ-20261109-01", _proposal(before=1500.0, after=1950.0), state=T.ActionState.EXECUTED,
                 executed_at=datetime(2026, 11, 9, 5, tzinfo=UTC))
    a2 = _action("GA-ZZ-20261116-01", _proposal(before=1950.0, after=2535.0), state=T.ActionState.EXECUTED,
                 executed_at=datetime(2026, 11, 16, 5, tzinfo=UTC))
    for day in (date(2026, 11, 19), date(2026, 11, 20), date(2026, 11, 25)):
        st2 = W.quality_rollbacks(_state(a1, a2), red_w2, pol, as_of=day)
        h.check(f"W2 chồng tăng {day:%d/%m}: 1 đề xuất, cha A2, 2535 → 1500",
                len(st2) == 1 and st2[0].parent_id == "GA-ZZ-20261116-01" and st2[0].before == 2535.0
                and st2[0].after == 1500.0 and st2[0].direction is T.Direction.DOWN,
                str([(x.parent_id, x.before, x.after) for x in st2]))
    # lần tăng SAU lần được chấm (tự nó không được chấm: thứ Sáu sau ngày kéo) vẫn vào cùng đề xuất → before đúng
    b1 = inc_at(date(2026, 10, 28), "GA-ZZ-20261028-01")
    b2_ = _action("GA-ZZ-20261106-01", _proposal(before=1650.0, after=2000.0), state=T.ActionState.EXECUTED,
                  executed_at=datetime(2026, 11, 6, 5, tzinfo=UTC))
    sb = W.quality_rollbacks(_state(b1, b2_), red_wk, pol, as_of=date(2026, 11, 9))
    h.check("W2 lần tăng sau lần được chấm vào cùng đề xuất: cha = lần cuối, before 2000 → 1500",
            len(sb) == 1 and sb[0].parent_id == "GA-ZZ-20261106-01" and sb[0].before == 2000.0
            and sb[0].after == 1500.0, str([(x.parent_id, x.before, x.after) for x in sb]))
    in_wk = inc_at(date(2026, 10, 28), "GA-ZZ-20261028-09")
    rw = W.quality_rollbacks(_state(in_wk), red_wk, pol, as_of=AS_OF)
    h.check("tuần: tăng giữa tuần cohort ĐỎ (28/10, 9 ngày trước lượt chạy) → vẫn hoàn R2",
            len(rw) == 1 and rw[0].rule_id is T.RuleId.R2_QUALITY_ROLLBACK, str(rw))
    edge = inc_at(date(2026, 10, 20), "GA-ZZ-20261020-09")
    h.check("tuần: tăng 20/10 (7 ngày sau phủ T2 26/10) → hoàn",
            len(W.quality_rollbacks(_state(edge), red_wk, pol, as_of=AS_OF)) == 1)
    early = inc_at(date(2026, 10, 19), "GA-ZZ-20261019-09")
    h.check("tuần: tăng 19/10 (7 ngày sau hết trước tuần cohort) → không hoàn",
            W.quality_rollbacks(_state(early), red_wk, pol, as_of=AS_OF) == [])
    h.check("tuần: verdict áp cả tuần sau — chạy 11/11 vẫn hoàn lần tăng 28/10",
            len(W.quality_rollbacks(_state(in_wk), red_wk, pol, as_of=date(2026, 11, 11))) == 1)

    # nhịp chi
    cm = T.CellMetrics(cell=fakes.CELL_M1, month="2026-11", kpi_cpi=10.0, monthly_budget=60000.0, spend_mtd=12000.0,
                       installs_mtd=1300.0, cpi_mtd=9.2, days_elapsed=5, days_in_month=30, envelope_day=1920.0,
                       expected_spend_day=2600.0, unmanaged_load=300.0, b_ratio=1.35, pace=1.0, cpi7_lo80=None,
                       cpi14_hi80=None, projected_month_spend=None)
    bp = _bundle("501", lambda d: 100.0, lambda d: 1000.0, start=AS_OF - timedelta(days=3), end=AS_OF - timedelta(days=1),
                 settled_end=settled)
    bp.settings_latest = {"501": {"campaignBudget.amountMicros": 2000.0}, "502": {"campaignBudget.amountMicros": 1000.0}}
    pc = W.pacing(_ctx(), ctl, pol, bp, {fakes.CELL_M1: cm}, _state(), as_of=AS_OF)
    h.check("nhịp chi 1,2× kế hoạch → PACING_CUT, không dưới mức trước autopilot",
            len(pc) == 1 and pc[0].campaign_id == "501" and pc[0].rule_id is T.RuleId.PACING_CUT
            and pc[0].after >= 1500.0 - 1e-6 and pc[0].direction is T.Direction.DOWN, str([(p.campaign_id, p.after) for p in pc]))
    al = W.pacing_alerts(ctl, pol, bp, {fakes.CELL_M1: cm}, as_of=AS_OF)
    h.check("phần vượt bot không gánh được → báo chủ camp + đóng băng tăng", al and al[0]["freeze_increases"]
            and al[0]["uncovered_per_day"] > 0 and al[0]["owner"] == "ZzLead1")
    calm = dataclasses.replace(cm, spend_mtd=9000.0)
    h.check("nhịp chi trong kế hoạch → không cắt", W.pacing(_ctx(), ctl, pol, bp, {fakes.CELL_M1: calm}, _state(),
                                                             as_of=AS_OF) == [])

    # thang ép luỹ kế
    s1 = _action("GA-ZZ-20261001-01", _proposal("501", T.Field.TARGET_CPA, 10.0, 9.25, rule=T.RuleId.R6_PRESSURE),
                 state=T.ActionState.VERIFIED, executed_at=NOW - timedelta(days=36))
    s2 = _action("GA-ZZ-20261015-01", _proposal("501", T.Field.TARGET_CPA, 9.25, 8.6, rule=T.RuleId.R6_PRESSURE),
                 state=T.ActionState.EXECUTED, executed_at=NOW - timedelta(days=22))
    start = (NOW - timedelta(days=36)).date()
    bl = _bundle("501", lambda d: 200.0 if d <= start else 160.0, lambda d: 1800.0, start=start - timedelta(days=20),
                 end=AS_OF - timedelta(days=1), settled_end=settled)
    flat = {start + timedelta(days=i): 400.0 for i in range(-30, 40)}
    lad = W.ladder("501", _state(s1, s2), bl, pol, as_of=AS_OF, control_series=flat)
    h.check("thang ép: volume ròng 0,8 < 0,85 lúc đầu → không đạt, hoàn về đầu thang",
            lad["steps"] == [s1.action_id, s2.action_id] and lad["ok"] is False and lad.get("rollback_to") == 10.0,
            str(lad))

    # dòng sổ vòng học ngắn → ledger chấp nhận + suy ra bộ nhớ
    with _root(tmp, "memory"):
        from uac_autopilot import ledger as L
        try:
            ents = W.memory_updates([marg]) + W.watch_entries([keep])
            a_keep = _action("GA-ZZ-20261021-01", _proposal("501", T.Field.TARGET_CPA, 10.0, 9.25,
                                                            rule=T.RuleId.R6_PRESSURE), state=T.ActionState.EXECUTED)
            L.append(CODE, L.action_entry(T.LedgerEvent.EXECUTED, a_keep, _run(), HASHES, actor="system"),
                     key=KEYS["ledger"], now=NOW)
            for e in ents:
                L.append(CODE, dict(e, run_id=_run().run_id), key=KEYS["ledger"], now=NOW)
            st = L.load_state(CODE, key=KEYS["ledger"], now=NOW, policy=pol)
            mem = st.memory.get("501")
            h.check("MEMORY_UPDATE → sàn nhớ trong bộ nhớ camp; GIỮ → VERIFIED",
                    mem and mem.floor_memory and st.actions["GA-ZZ-20261021-01"].state is T.ActionState.VERIFIED,
                    str(mem))
        except Exception as exc:  # noqa: BLE001
            h.check("dòng sổ watch ghi được", False, f"{type(exc).__name__}: {exc}")


# ----------------------------------------------------------------------------- reconcile
def _row(cid: str, ts: datetime, *, client: str = "GOOGLE_ADS_API", user: str = fakes.FAKE_BOT,
         rtype: str = "CAMPAIGN_BUDGET", new_budget: Optional[float] = None, new_tcpa: Optional[float] = None,
         fields: str = "") -> T.ChangeEventRow:
    return T.ChangeEventRow(ts=ts, customer_id=fakes.FAKE_ACCOUNT, campaign_id=cid, resource_type=rtype,
                            operation="UPDATE", client_type=client, user_hash=T.sha256_hex(user.lower()),
                            is_bot=user == fakes.FAKE_BOT,
                            changed_fields=fields or ("amount_micros" if rtype == "CAMPAIGN_BUDGET"
                                                      else "target_cpa.target_cpa_micros"),
                            new_budget=new_budget, new_tcpa=new_tcpa)


def _t_reconcile(h: Harness, tmp: Path) -> None:
    from uac_autopilot import reconcile as R
    pol, ctl = _policy(), _control()
    t_exec = NOW - timedelta(hours=30)
    lines = [{"event": "EXECUTED", "product": CODE, "action_id": "GA-ZZ-20261105-01", "campaign_id": "501",
              "field": "daily_budget", "before": 1500.0, "after": 1650.0, "ts": t_exec.isoformat()}]
    bots = [fakes.FAKE_BOT]

    def rec(evts, lns=lines, now=NOW):
        return R.reconcile(CODE, lns, evts, bot_identities=bots, control=ctl, policy=pol, now=now)

    ok = rec([_row("501", t_exec - timedelta(seconds=40), new_budget=1650.0)])
    h.check("bot ghi khớp dòng sổ → ok", ok.ok and not ok.kill, str(ok.mismatches))
    stray = rec([_row("501", t_exec - timedelta(seconds=40), new_budget=1650.0),
                 _row("502", NOW - timedelta(hours=3), new_budget=300.0)])
    h.check("bot đổi mà không có dòng sổ → KILL", stray.kill and any(m["kind"] == "bot_change_without_ledger"
                                                                    for m in stray.mismatches))
    missing = rec([])
    h.check("sổ EXECUTED quá 24 giờ không có change_event → KILL", missing.kill
            and any(m["kind"] == "executed_without_change" for m in missing.mismatches))
    fresh = rec([], now=t_exec + timedelta(hours=2))
    h.check("trong thời gian chờ 24 giờ → chưa coi là lệch", not fresh.kill)
    api = rec([_row("501", t_exec - timedelta(seconds=40), new_budget=1650.0),
               _row("501", NOW - timedelta(hours=1), user="script@example.test", new_budget=1700.0)])
    h.check("đổi qua API bởi user khác bot → KILL + P1", api.kill and any(m["kind"] == "api_non_bot" and m["p"] == "P1"
                                                                            for m in api.mismatches))
    auto = rec([_row("501", t_exec - timedelta(seconds=40), new_budget=1650.0),
                _row("502", NOW - timedelta(hours=1), client="RECOMMENDATIONS", user="", rtype="CAMPAIGN",
                     new_tcpa=8.0)])
    h.check("client_type RECOMMENDATIONS → cảnh báo + đóng băng camp, không KILL", not auto.kill
            and auto.freeze_campaigns == ["502"] and auto.automation_hits and not auto.ok)
    for ct in ("AUTOMATED_RULE", "SCRIPTS", "INTERNAL_TOOL", "RECOMMENDATIONS_SUBSCRIPTION"):
        r = R.classify_actor(_row("501", NOW, client=ct, user="x@example.test"), bot_identities=bots, policy=pol)
        h.check(f"{ct} → tự động hoá Google", r == "google_auto", r)
    h.check("chìa bot dùng ngoài API → coi là API lạ",
            R.classify_actor(_row("501", NOW, client="GOOGLE_ADS_WEB_CLIENT"), bot_identities=bots,
                             policy=pol) == "api_other")
    hum = rec([_row("501", t_exec - timedelta(seconds=40), new_budget=1650.0),
               _row("501", NOW - timedelta(hours=2), client="GOOGLE_ADS_WEB_CLIENT", user=fakes.FAKE_HUMAN,
                    rtype="CAMPAIGN", new_tcpa=15.0),
               _row("501", NOW - timedelta(hours=1), client="GOOGLE_ADS_WEB_CLIENT", user=fakes.FAKE_HUMAN,
                    new_budget=1500.0)])
    tc = [e for e in hum.human_edits if e.lever == "target_cpa"]
    h.check("người đặt tCPA ngoài dải chính sách → HUMAN_OWNED", tc and tc[0].outside_policy_band and not hum.kill)
    h.check("người sửa lại giá trị bot vừa đặt → REVERTED_BY_HUMAN (không dừng)",
            any(m["kind"] == "reverted_by_human" and not m["kill"] for m in hum.mismatches))
    ents = R.ledger_entries(hum, _run())
    evs = [e["event"] for e in ents]
    h.check("dòng sổ: RECONCILE + HUMAN_EDIT + HUMAN_OWNED + REVERTED_BY_HUMAN",
            all(x in evs for x in ("RECONCILE", "HUMAN_EDIT", "HUMAN_OWNED", "REVERTED_BY_HUMAN")), str(evs))
    kent = R.ledger_entries(stray, _run())
    h.check("đối soát lệch → dòng KILL + ALERT", [e["event"] for e in kent][:2] == ["RECONCILE", "KILL"]
            and any(e["event"] == "ALERT" for e in kent))
    with _root(tmp, "reconcile"):
        from uac_autopilot import ledger as L
        try:
            for e in R.ledger_entries(auto, _run()) + kent + ents:
                if e["event"] == "REVERTED_BY_HUMAN":
                    continue        # cần action có sẵn trong sổ — đã phủ ở dạng dòng
                L.append(CODE, e, key=KEYS["ledger"], now=NOW)
            st = L.load_state(CODE, key=KEYS["ledger"], now=NOW, policy=pol)
            h.check("sổ nhận dòng đối soát → KILL + đóng băng camp tự động hoá + HUMAN_OWNED",
                    st.kill.active and any(k.startswith("502|") for k in st.lever_frozen_until)
                    and "501|target_cpa" in st.human_owned, f"{st.kill} {st.lever_frozen_until} {st.human_owned}")
        except Exception as exc:  # noqa: BLE001
            h.check("sổ nhận dòng đối soát", False, f"{type(exc).__name__}: {exc}")


# ----------------------------------------------------------------------------- hồi quy lỗi review P0b
def _t_review_fixes(h: Harness, tmp: Path) -> None:
    from uac_autopilot import classify, config
    from uac_autopilot import executor as X
    from uac_autopilot import guards as GU
    from uac_autopilot import watch as W
    from uac_autopilot import approvals as A
    from uac_autopilot._selftests import selftest_guards as SG
    ok_g = T.GuardSummary(passed=True, blocked=[], deferred=[])

    # ML-01: chế độ APPROVE — phanh / cắt nhịp / hoàn chiều giảm lớp AUTO PHẢI tới được Google
    for rule in (T.RuleId.R1_BRAKE, T.RuleId.PACING_CUT, T.RuleId.WATCH_ROLLBACK):
        st0 = classify.initial_state(T.Classification(T.ActionClass.AUTO), T.Mode.APPROVE, ok_g, is_increase=False,
                                     rule_id=rule)
        h.check(f"APPROVE: {rule.value} chiều giảm lớp AUTO → APPROVED", st0 is T.ActionState.APPROVED, st0.value)
    with _root(tmp, "ml01"), _guards():
        c = _client()
        a = _action("GA-ZZ-20261106-01", _proposal("501", T.Field.DAILY_BUDGET, 1500.0, 750.0, rule=T.RuleId.R1_BRAKE),
                    cls=T.ActionClass.AUTO)
        r = X.execute_action(a, _gctx(_state(a), mode=T.Mode.APPROVE), c, keys=KEYS, now=NOW)
        h.check("APPROVE: phanh R1 lớp AUTO → EXECUTED (1 lệnh ghi thật)",
                r.state is T.ActionState.EXECUTED and len(c.real_writes()) == 1, f"{r.writer_outcome} {r.message}")
        up = _action("GA-ZZ-20261106-02", _proposal("502", T.Field.DAILY_BUDGET, 250.0, 300.0), cls=T.ActionClass.AUTO)
        r = X.execute_action(up, _gctx(_state(up), mode=T.Mode.APPROVE), c, keys=KEYS, now=NOW)
        h.check("APPROVE: tăng lớp AUTO chưa DUYET → không gọi Google", r.writer_outcome == "NOT_EXECUTED"
                and len(c.real_writes()) == 1, r.message)
        up.approvals = [T.ApprovalRecord(verb=T.ApprovalVerb.DUYET, by_handle="ZzLead1", at=NOW.isoformat(),
                                        header_sha256="h" * 64)]
        r = X.execute_action(up, _gctx(_state(up), mode=T.Mode.APPROVE), c, keys=KEYS, now=NOW)
        h.check("APPROVE: tăng lớp AUTO đã DUYET → EXECUTED", r.state is T.ActionState.EXECUTED, r.message)
    act, g = SG.build(lambda fx: setattr(fx, "mode", T.Mode.APPROVE))
    act.approvals = [T.ApprovalRecord(verb=T.ApprovalVerb.HOAN, by_handle="ZzLead1", at=NOW.isoformat(),
                                     header_sha256="h" * 64)]
    h.check("G02: APPROVE + lớp AUTO mang HOAN của người → qua", GU.g02_mode(act, g, T.Phase.EXECUTE).passed)

    # ML-05: nhãn camp đọc LIVE ở pha thực thi; đọc lỗi = huỷ, không ghi
    with _root(tmp, "ml05"), _guards():
        c = _client()
        c.script["labels"] = ["boom"]
        a = _action("GA-ZZ-20261106-01", _proposal())
        r = X.execute_action(a, _gctx(_state(a)), c, keys=KEYS, now=NOW)
        h.check("đọc nhãn live lỗi → ABORTED READ_FAILED, không validate/ghi", r.state is T.ActionState.ABORTED
                and r.writer_outcome == "READ_FAILED" and not c.real_writes() and not c.validations(), r.message)

    # ML-02: hai lệnh tăng cùng ô trong MỘT lượt — lệnh thứ hai phải thấy lệnh thứ nhất (G16 giãn nhịp, G15 trần ô)
    with _root(tmp, "ml02", control_mode="AUTO"):
        fx = SG._base()
        p1 = GU.round_safe(SG._proposal(T.Field.DAILY_BUDGET, 1500.0, 1680.0, cid="501"), fx.control.currency,
                           fx.policy)
        p2 = GU.round_safe(SG._proposal(T.Field.DAILY_BUDGET, 250.0, 300.0, cid="502"), fx.control.currency, fx.policy)
        fx.p, fx.plan, fx.state, fx.ledger_state = p1, [p1, p2], T.ActionState.APPROVED, None
        a1, g = SG._finish(fx, T.Phase.PLAN)
        a1 = dataclasses.replace(a1, action_id="GA-ZZ-20261104-01", state=T.ActionState.APPROVED)
        a2 = dataclasses.replace(a1, action_id="GA-ZZ-20261104-02", proposal=p2)
        g.ledger.actions = {a1.action_id: a1, a2.action_id: a2}
        _seed(a1, a2)
        g = dataclasses.replace(g, live=None, live_change_events=None, validate_result=None, validated_at=None)
        plan_ok = all(r.outcome is T.GuardOutcome.PASS for a in (a1, a2) for r in GU.evaluate(a, g, T.Phase.PLAN))
        c = fakes.FakeGoogleAdsClient.from_specs(fakes.default_campaign_specs(), clock=lambda: fx.now)
        rs = {r.action_id: r for r in X.execute_due(CODE, g.run, g, c, keys=KEYS, now=fx.now)}
        r2 = rs.get(a2.action_id)
        h.check("cùng lượt: từng lệnh riêng lẻ qua guard PLAN", plan_ok)
        h.check("cùng lượt: lệnh 1 EXECUTED, lệnh 2 bị guard chặn (đếm lệnh 1 vừa áp)",
                rs.get(a1.action_id) is not None and rs[a1.action_id].state is T.ActionState.EXECUTED
                and r2 is not None and r2.state is T.ActionState.ABORTED and "G16" in (r2.message or "")
                and len(c.real_writes()) == 1, str([(k, v.state.value, v.message[:80]) for k, v in rs.items()]))
        g3 = X.advance_context(g, a1, rs[a1.action_id], fx.now)
        h.check("advance_context: sổ + bộ đếm tài khoản + ngân sách camp + dự phóng ô cập nhật",
                g3.ledger.actions[a1.action_id].state is T.ActionState.EXECUTED
                and g3.account_changes_today[fakes.FAKE_ACCOUNT] == g.account_changes_today[fakes.FAKE_ACCOUNT] + 1
                and abs(float(g3.metrics["501"].budget) - float(p1.after)) < 1e-9
                and (g3.cells[fakes.CELL_M1].projected_month_spend or 0) > (g.cells[fakes.CELL_M1].projected_month_spend
                                                                             or 0))

    # ML-06: thiếu time_zone → không bao giờ ghi; phanh không bị G16 chặn vì bộ đếm
    ctl = dataclasses.replace(_control(), time_zone=None)
    act_ = T.Activation(T.ActivationStatus.ACTIVE, dict(HASHES), dict(HASHES), dict(HASHES))
    h.check("thiếu time_zone → chế độ hiệu lực tối đa SHADOW",
            config.effective_mode(ctl, act_, T.KillState(), is_runner=True) is T.Mode.SHADOW)

    def _no_tz_brake(fx):
        fx.control.time_zone = None
        fx.p = SG._proposal(T.Field.DAILY_BUDGET, 250.0, 125.0, rule=T.RuleId.R1_BRAKE)
    a, g = SG.build(_no_tz_brake)
    old = dataclasses.replace(a, action_id="GA-ZZ-20261015-01", state=T.ActionState.EXECUTED,
                              executed_at=(NOW - timedelta(days=20)).isoformat())
    g.ledger.actions[old.action_id] = old
    r16 = GU.GUARDS[T.GuardId.G16](a, g, T.Phase.PLAN)
    h.check("G16: phanh không bị chặn vì thiếu múi giờ / bộ đếm", r16.outcome is T.GuardOutcome.PASS, r16.reason)

    # ML-03: con hoàn SHADOW_ONLY / BLOCKED không khoá việc hoàn sau này
    parent = _action("GA-ZZ-20261101-01", _proposal(), state=T.ActionState.EXECUTED,
                     executed_at=NOW - timedelta(hours=2))
    kid = _action("GA-ZZ-20261101-02", dataclasses.replace(_proposal("501", T.Field.DAILY_BUDGET, 1650.0, 1500.0,
                                                                     rule=T.RuleId.STOP_ROLLBACK),
                                                           parent_id=parent.action_id),
                  state=T.ActionState.SHADOW_ONLY)
    stx = _state(parent, kid)
    h.check("watch: con SHADOW_ONLY không tính là đã có lệnh hoàn", not W._has_rollback(stx, parent.action_id))
    stx.actions[kid.action_id] = dataclasses.replace(kid, state=T.ActionState.APPROVED)
    h.check("watch: con APPROVED vẫn chặn đề xuất hoàn trùng", W._has_rollback(stx, parent.action_id))
    with _root(tmp, "ml03"):
        stx.actions[kid.action_id] = dataclasses.replace(kid, state=T.ActionState.SHADOW_ONLY)
        scope = A.action_scope(parent, T.ApprovalVerb.HOAN, ttl_hours=24)
        tok = A.issue_token(scope, KEYS["approval"])
        mail = T.InboundMail(message_id="<m-ml03@x>", thread_id="t", received_at=NOW,
                             from_addr=f"lead1@{fakes.FAKE_DOMAIN}", subject="Re",
                             text=f"HOAN {parent.action_id} {tok}", html="", headers=[])
        sender = T.SenderCheck(ok=True, handle="ZzLead1", max_tier=T.ActionClass.T3)
        cmd = A.parse_commands(f"HOAN {parent.action_id} {tok}")[0]
        lines = A.apply_command(cmd, sender, product=CODE, ledger=stx, keys=KEYS, now=NOW, mail=mail,
                                policy=_policy(), control=_control())
        h.check("HOAN: con SHADOW_ONLY không làm từ chối ALREADY_ROLLED_BACK",
                any(ln.get("rule_id") == T.RuleId.EMAIL_ROLLBACK.value for ln in lines),
                str([(ln.get("event"), ln.get("note")) for ln in lines]))

    # F08/F09: ĐỎ do app/mùa vụ và VÀNG chỉ do chỉ số phụ KHÔNG hoàn lệnh của bot (chỉ cấm tăng)
    inc = _action("GA-ZZ-20261103-01", _proposal(), state=T.ActionState.EXECUTED, executed_at=NOW - timedelta(days=3))
    st_q = _state(inc)

    def qv(state: T.QualityState, cause: T.QualityCause = T.QualityCause.TRAFFIC_QUALITY, aux: bool = False):
        return {"501": T.QualityVerdict(campaign_id="501", cell=fakes.CELL_M1, level=T.QualityLevel.CAMPAIGN,
                                        state=state, cause=cause, metrics={"flags": {"aux_only": True} if aux else {}})}
    h.check("VÀNG chỉ do chỉ số phụ → không hoàn nửa",
            W.quality_rollbacks(st_q, qv(T.QualityState.AMBER, aux=True), _policy(), as_of=AS_OF) == [])
    h.check("VÀNG do app/mùa → không hoàn nửa",
            W.quality_rollbacks(st_q, qv(T.QualityState.AMBER, T.QualityCause.APP_OR_SEASON), _policy(),
                                as_of=AS_OF) == [])
    h.check("VÀNG do traffic → vẫn hoàn nửa (đối chứng)",
            len(W.quality_rollbacks(st_q, qv(T.QualityState.AMBER), _policy(), as_of=AS_OF)) == 1)
    b0 = _bundle("501", lambda d: 100.0, lambda d: 900.0, start=AS_OF - timedelta(days=30),
                 end=AS_OF - timedelta(days=1), settled_end=AS_OF - timedelta(days=2))
    wr = W.evaluate(inc, b0, {}, qv(T.QualityState.RED, T.QualityCause.APP_RELEASE), _control(), _policy(), st_q,
                    as_of=AS_OF)
    h.check("ĐỎ do bản phát hành app trong 7 ngày → KHÔNG hoàn lần tăng", wr.verdict is not T.WatchVerdict.REVERT
            and wr.rollback is None, wr.verdict.value)
    wr = W.evaluate(inc, b0, {}, qv(T.QualityState.RED), _control(), _policy(), st_q, as_of=AS_OF)
    h.check("ĐỎ do traffic trong 7 ngày → hoàn (đối chứng)", wr.verdict is T.WatchVerdict.REVERT)

    # F05: mCPI liên tục quanh Δinstall = 0 (nhiễu không lật GIỮ ↔ HOÀN)
    d0 = AS_OF - timedelta(days=10)
    def days_for(post_ipd: float) -> dict:
        out = {}
        for i in range(1, 15):
            d = d0 - timedelta(days=i)
            out[d] = T.CampaignDay(date=d, customer_id="x", campaign_id="501", campaign_name="", app_id="a",
                                   platform=T.Platform.ANDROID, cell=None, managed=True, cost=100.0, impressions=0,
                                   clicks=0, conversions=20.0, installs=20.0, install_share=1.0, settled=True)
        for i in range(1, 8):
            d = d0 + timedelta(days=i)
            out[d] = T.CampaignDay(date=d, customer_id="x", campaign_id="501", campaign_name="", app_id="a",
                                   platform=T.Platform.ANDROID, cell=None, managed=True, cost=120.0, impressions=0,
                                   clicks=0, conversions=post_ipd, installs=post_ipd, install_share=1.0, settled=True)
        return out
    up_, _ = W._mcpi(days_for(20.05), d0, d0 + timedelta(days=7), 1.0, 1.28, None)
    dn_, _ = W._mcpi(days_for(19.95), d0, d0 + timedelta(days=7), 1.0, 1.28, None)
    h.check("mCPI: Δinstall ±0,05/ngày cho lo80 gần nhau (không nhảy ∞)",
            dn_.lo80 is not None and math.isfinite(dn_.lo80) and abs(dn_.lo80 - up_.lo80) / up_.lo80 < 0.05,
            f"{up_.lo80} vs {dn_.lo80}")
    h.check("mCPI: |z| dưới ngưỡng → không dùng được (đứng yên)", not up_.usable and not dn_.usable)
    gone, _ = W._mcpi(days_for(10.0), d0, d0 + timedelta(days=7), 1.0, 1.28, None)
    h.check("mCPI: mất hẳn volume (cận lạc quan ≤ 0) → lo80 = ∞", gone.lo80 is not None and math.isinf(gone.lo80))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("approvals_exec")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        for name, fn in (("approvals", _t_approvals), ("executor", _t_executor), ("watch", _t_watch),
                         ("reconcile", _t_reconcile), ("review_fixes", _t_review_fixes)):
            h.guarded(f"khối {name} chạy trọn", lambda fn=fn: fn(h, tmp / name))
    return h.result()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    import tempfile
    res = run(Path(tempfile.mkdtemp(prefix="uac_ae_")))
    for f in res.failures:
        print("  ✗", f)
    print(f"approvals_exec {res.passed}/{res.total}")
    sys.exit(0 if res.passed == res.total else 1)
