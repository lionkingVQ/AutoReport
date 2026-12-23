"""Selftest nhóm people_mail — người duyệt + Cc toàn cục, người nhận, hộp thư bot hỏng (sản phẩm giả ZZ, offline).

P1  khối approval_people của config/autopilot_core.json (gốc giả): vào global.approval_people → policy_sha đổi khi
    khối đổi (không phụ thuộc thứ tự); không có file chung → mã băm như cũ; khối hỏng → policy nạp được nhưng DỪNG
    (kill_switch từ file chung hỏng — fail-closed) + không ai duyệt toàn cục. super_approvers gộp vào
    approver_tiers.T3 HIỆU LỰC (T1/T2 giữ nguyên, control_sha không đổi, approvers_sha đổi); sản phẩm đang ACTIVE →
    HASH_MISMATCH chỉ do approvers_sha (D5: policy_sha là mã kiểm toán). G22 (_approver_tier) thấy người duyệt toàn cục; KICHHOAT
    của người duyệt toàn cục qua thư → CONTROL_ACTIVATE (không có khối → TIER_TOO_LOW).
P2  Cc toàn cục ở ĐIỂM GỬI (GmailMailClient + FakeMailbox): thư đề xuất, thư ngày (Cc = cc + t3_cc), biên nhận thực
    thi, cảnh báo P1, thư tổng tuần đều Cc người always_cc; thư mã lệnh tay `private` → không Cc + thư báo riêng KHÔNG mã.
P3  hộp thư bot hỏng (SystemExit của send_email → T.MailboxError): lượt POLL không dừng ngang, lệnh GIẢM đã duyệt vẫn
    chạy, cảnh báo P1 MAILBOX_UNAVAILABLE (sổ một lần/ngày + báo cáo); lượt MAIN: đóng băng mọi lệnh tăng, RUN_DONE,
    không thư; execute_stage chỉ chạy lệnh chiều giảm.
P4  biên nhận gửi tới ĐỊA CHỈ hộp thư bot; preflight: always_cc / super approver thiếu trong danh bạ; hộp gửi của máy
    là hộp thư người duyệt → CẢNH BÁO P2 (D6 14/11/2026: không KILL; thư của người đó bị bỏ như thư từ hộp bot), nhãn
    `personal` vẫn bị từ chối; digest_send_not_delivered hiểu T.MailboxError.
"""
from __future__ import annotations

import dataclasses
import json
import re
import sys
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
BOSS = f"boss@{fakes.FAKE_DOMAIN}"
OWNER = f"owner@{fakes.FAKE_DOMAIN}"
LEAD2 = f"lead2@{fakes.FAKE_DOMAIN}"
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


def _E():
    from uac_autopilot._selftests import selftest_e2e as E
    return E


def _R():
    from uac_autopilot import run as R
    return R


def _approvers(tier: str = "T3", products: tuple[str, ...] = ("ALL",), boss: bool = True) -> dict[str, Any]:
    raw = fakes.sample_approvers()
    if boss:
        raw["approvers"]["ZzBoss"] = {"emails": [BOSS], "max_tier": tier, "products": list(products)}
    return raw


def _cc(msg: Any) -> str:
    return str(msg["Cc"] or "")


def _text(msg: Any) -> str:
    return msg.get_body(preferencelist=("plain",)).get_content()


# ----------------------------------------------------------------------------- P1 khối chung + mã băm
def _t_config(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    from uac_autopilot import config as C
    from uac_autopilot import guards as G
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "cfg", control_mode="APPROVE", approvers=_approvers()) as fr:
        pol0, ctl0, d = C.load_policy(CODE), C.load_control(CODE), C.load_approvers()
        h.check("P1 không có file chung → policy không mang approval_people (mã băm như cũ), T3 = control",
                "approval_people" not in pol0.global_ and ctl0.approver_tiers.get("T3") == ["ZzOwner"]
                and C.approval_people(pol0) == {"super_approvers": [], "always_cc": []}, str(pol0.global_.keys()))
        E._activate(fr, "APPROVE")
        s_act = E._session(T.RunSlot.ADHOC, E.NOW)
        h.check("P1 kích hoạt giả trước khi có khối chung → ACTIVE", s_act.activation.status is T.ActivationStatus.ACTIVE,
                f"{s_act.activation.status.value} {s_act.activation.mismatched}")
        fr.write_core_settings(fakes.sample_core_settings())
        pol1, ctl1 = C.load_policy(CODE), C.load_control(CODE)
        h.check("P1 khối chung → global.approval_people dạng chuẩn, policy_sha đổi",
                pol1.global_.get("approval_people") == {"super_approvers": ["ZzBoss"], "always_cc": ["ZzBoss"]}
                and pol1.sha != pol0.sha and C.approval_people(pol1)["always_cc"] == ["ZzBoss"],
                str(pol1.global_.get("approval_people")))
        h.check("P1 super_approvers gộp vào T3 HIỆU LỰC, T1/T2 giữ nguyên",
                ctl1.approver_tiers.get("T3") == ["ZzOwner", "ZzBoss"]
                and ctl1.approver_tiers.get("T1") == ["ZzLead1"] and ctl1.approver_tiers.get("T2") == ["ZzLead2"],
                str(ctl1.approver_tiers))
        h.check("P1 control_sha băm control NGUYÊN VĂN (không đổi); approvers_sha đổi theo bậc hiệu lực",
                ctl1.sha == ctl0.sha and C.approvers_sha(ctl1, d) != C.approvers_sha(ctl0, d))
        s2 = E._session(T.RunSlot.ADHOC, E.NOW)
        h.check("P1 thêm khối chung → sản phẩm đang ACTIVE về HASH_MISMATCH chỉ do approvers_sha (mã khoá; "
                "policy_sha là mã kiểm toán — D5)",
                s2.activation.status is T.ActivationStatus.HASH_MISMATCH
                and s2.activation.mismatched == ["approvers_sha"] and s2.mode is T.Mode.SHADOW,
                f"{s2.activation.status.value} {s2.activation.mismatched}")
        fr.write_core_settings(fakes.sample_core_settings(always_cc=("ZzBoss", "ZzLead2")))
        pol2 = C.load_policy(CODE)
        fr.write_core_settings(fakes.sample_core_settings(always_cc=("ZzLead2", "ZzBoss", "ZzLead2")))
        pol3 = C.load_policy(CODE)
        h.check("P1 đổi always_cc → policy_sha đổi; thứ tự / trùng không đổi mã băm",
                pol2.sha != pol1.sha and pol3.sha == pol2.sha)
        bad = fakes.sample_core_settings()
        bad["approval_people"]["super_approvers"] = ["1 sai dạng"]
        fr.write_core_settings(bad)
        pbad = C.load_policy(CODE)
        h.check("P1 khối approval_people hỏng → policy nạp nhưng DỪNG (kill_switch, fail-closed) + không ai duyệt "
                "toàn cục", pbad.global_.get("kill_switch") is True and "hỏng" in str(pbad.global_.get("kill_reason_core"))
                and C.approval_people(pbad) == {"super_approvers": [], "always_cc": []},
                str({k: pbad.global_.get(k) for k in ("kill_switch", "kill_reason_core", "approval_people")})[:300])
        h.check("P1 khối hỏng → kill_state DỪNG mọi sản phẩm (OFF)",
                C.kill_state(CODE, C.load_control(CODE), pbad, T.LedgerState(product=CODE)).active)
        h.check("P1 khối hỏng → không gộp ai vào T3", C.load_control(CODE).approver_tiers.get("T3") == ["ZzOwner"])
        fr.write_core_settings(fakes.sample_core_settings())
        g = SimpleNamespace(control=ctl1)
        boss_t = G._approver_tier(g, "ZzBoss")
        h.check("P1 G22 thấy người duyệt toàn cục ở T3 → duyệt được T1/T2/T3; ZzLead1 (T1) vẫn không duyệt được T2",
                boss_t is T.ActionClass.T3 and all(T.tier_at_least(boss_t, c) for c in (T.ActionClass.T1,
                                                                                       T.ActionClass.T2,
                                                                                       T.ActionClass.T3))
                and not T.tier_at_least(G._approver_tier(g, "ZzLead1"), T.ActionClass.T2), str(boss_t))
        # KICHHOAT của người duyệt toàn cục (control KHÔNG khai) qua thư
        key = fakes.FAKE_SECRET_KEYS["approval"]
        req = {"hashes": {k: "a" * 64 for k in ("control_sha", "policy_sha", "engine_sha", "approvers_sha")},
               "nonce": "n0nce-boss", "expires_at": (E.NOW + timedelta(hours=20)).isoformat()}
        tok = A.issue_token(A.product_scope(T.ApprovalVerb.KICHHOAT, CODE, expires_at=req["expires_at"],
                                            hashes=req["hashes"], nonce=req["nonce"]), key)

        def kich(control: T.ControlFile) -> list[dict]:
            box = fakes.FakeMailbox()
            box.add_reply(from_addr=BOSS, text=f"KICHHOAT {CODE} {tok}", thread_id="t-act",
                          received_at=E.NOW - timedelta(minutes=5))
            return A.process_inbox(CODE, box, ledger=T.LedgerState(product=CODE), directory=d, policy=pol1,
                                   keys=fakes.FAKE_SECRET_KEYS, now=E.NOW, thread_ids=["t-act"],
                                   activation_request=req, control=control)
        ok = kich(ctl1)
        no = kich(ctl0)
        h.check("P1 KICHHOAT của người duyệt toàn cục → CONTROL_ACTIVATE", any(x["event"] == "CONTROL_ACTIVATE"
                                                                            for x in ok), str([x["event"] for x in ok]))
        h.check("P1 cùng người khi KHÔNG có khối chung (chỉ có trong danh bạ) → TIER_TOO_LOW",
                not any(x["event"] == "CONTROL_ACTIVATE" for x in no)
                and any((x.get("detail") or {}).get("code") == "TIER_TOO_LOW" for x in no), str(no)[:300])
        # preflight: người duyệt toàn cục / always_cc so với danh bạ
        sp = E._session(T.RunSlot.ADHOC, E.NOW)
        h.check("P4 preflight sạch khi người toàn cục có trong danh bạ (T3, ALL)",
                not any("approval_people" in p for p in R.preflight(sp)), str(R.preflight(sp)))
        dd = A.preflight_people(d, {"super_approvers": ["ZzBoss", "ZzLead2"], "always_cc": ["ZzNo"]}, CODE)
        h.check("P4 preflight_people: thiếu trong danh bạ / không phải T3 → nêu tên, không nêu email",
                any("`ZzNo`" in p and "Cc" in p for p in dd) and any("`ZzLead2`" in p and "T3" in p for p in dd)
                and not any("`ZzBoss`" in p for p in dd) and not any(_EMAIL_RE.search(p) for p in dd), str(dd))
        h.check("P4 preflight_people: chưa có danh bạ → không thêm (đã báo thiếu danh bạ)",
                A.preflight_people(None, {"super_approvers": ["ZzBoss"]}, CODE) == [])
        d_other = dataclasses.replace(d, approvers={**d.approvers, "ZzBoss": T.ApproverEntry(
            handle="ZzBoss", emails=[BOSS], max_tier=T.ActionClass.T3, products=["YY"])})
        h.check("P4 preflight_people: người duyệt toàn cục không có quyền với sản phẩm này → báo",
                any("ZzBoss" in p and CODE in p for p in A.preflight_people(d_other, C.approval_people(pol1), CODE)))
        pb = A.preflight_bot_mailbox(d, label="Personal", address=OWNER)
        h.check("P4 preflight_bot_mailbox: CHỈ nhãn personal là lý do chặn (hộp trùng người duyệt hết chặn — D6)",
                len(pb) == 1 and "personal" in pb[0].lower() and "ZzOwner" not in pb[0]
                and not any(_EMAIL_RE.search(p) for p in pb), str(pb))
        bw = A.bot_mailbox_warnings(d, label=fakes.FAKE_MAILBOX, address=OWNER.upper())
        h.check("P4 bot_mailbox_warnings: hộp gửi của máy trùng người duyệt → MỘT cảnh báo P2 nêu handle, không email",
                len(bw) == 1 and bw[0].startswith("[P2]") and "ZzOwner" in bw[0] and "không duyệt qua thư" in bw[0]
                and not _EMAIL_RE.search(bw[0]), str(bw))
        h.check("P4 self_mailbox_approvers / bot_mailbox_warnings: hộp riêng hoặc chưa biết địa chỉ → không cảnh báo",
                A.self_mailbox_approvers(d, OWNER) == ["ZzOwner"]
                and A.bot_mailbox_warnings(d, label=fakes.FAKE_MAILBOX, address=fakes.FAKE_BOT) == []
                and A.bot_mailbox_warnings(d, label=fakes.FAKE_MAILBOX, address=None) == []
                and A.bot_mailbox_warnings(None, label=fakes.FAKE_MAILBOX, address=OWNER) == [])
        h.check("P4 preflight_bot_mailbox: hộp thư bot riêng → sạch",
                A.preflight_bot_mailbox(d, label=fakes.FAKE_MAILBOX, address=fakes.FAKE_BOT) == [])
        probs = R.preflight(sp, mailbox=fakes.FakeMailbox(address=OWNER))
        h.check("P4 run.preflight: hộp gửi (địa chỉ thật) trùng người duyệt → KHÔNG còn lý do chặn 'tự duyệt' (D6)",
                not any("ZzOwner" in p and "tự duyệt" in p and not p.startswith("[P2]") for p in probs), str(probs))
        sp2 = E._session(T.RunSlot.ADHOC, E.NOW)
        probs2 = R.preflight(sp2, mailbox=fakes.FakeMailbox(fail="token hết hạn"))
        h.check("P4 run.preflight: không đọc được địa chỉ hộp thư bot → lý do (không ném)",
                any("Không đọc được địa chỉ hộp thư bot" in p for p in probs2), str(probs2))
    with fakes.fake_root(tmp / "cfg2", control_mode="APPROVE", core_settings=fakes.sample_core_settings()):
        E = _E()
        sp = E._session(T.RunSlot.ADHOC, E.NOW)
        pr = R.preflight(sp)
        h.check("P4 run.preflight: người toàn cục chưa có trong danh bạ runner → lý do",
                any("`ZzBoss`" in p and "approvers.json" in p for p in pr), str(pr))
        sr = E._session(T.RunSlot.POLL, E.NOW)
        R.read_inbox(sr, fakes.FakeMailbox(address=OWNER))
        kills = [x for x in sr.lines if x.get("event") == "KILL"]
        h.check("P4 D6: đọc thư khi hộp gửi là hộp thư người duyệt → KHÔNG KILL (cảnh báo P2), sổ không có email",
                kills == [] and not sr.kill.active and not _EMAIL_RE.search(json.dumps(sr.lines)), str(kills)[:300])


# ----------------------------------------------------------------------------- P2 Cc ở điểm gửi
def _t_cc(h: Harness, tmp: Path) -> None:
    from uac_autopilot import approvals as A
    from uac_autopilot import token_health as TH
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "cc", control_mode="APPROVE", core_settings=fakes.sample_core_settings(),
                         approvers=_approvers()) as fr:
        E._scenario(fr, E.AS_OF)
        E._activate(fr, "APPROVE")
        sess = E._session(T.RunSlot.MAIN, E.NOW)
        cc = R.always_cc_emails(sess)
        mb = R.mailbox_for(sess)
        h.check("P2 always_cc phân giải qua danh bạ runner; mailbox_for gắn always_cc vào hộp thư thật",
                cc == [BOSS] and isinstance(mb, R.GmailMailClient) and mb.always_cc == [BOSS], f"{cc} {mb}")
        # GmailMailClient: Cc ở điểm gửi, private không Cc, SystemExit → MailboxError (send_email giả, không mạng)
        import send_email as SE
        cap: list = []
        saved_send = SE.send_built_message

        def fake_send(msg, *, account=None, thread_id=None, as_draft=False):
            cap.append((msg, account))
            return {"id": f"g-{len(cap)}", "threadId": "t-g"}
        SE.send_built_message = fake_send
        try:
            gm = R.GmailMailClient(fakes.FAKE_MAILBOX, always_cc=[BOSS])
            m1 = A._build(sess.ctx, to=[fakes.FAKE_HUMAN], cc=[], subject="[UAC-CANH-BAO] ZZ thử", text="x")
            m2 = A._build(sess.ctx, to=[fakes.FAKE_HUMAN], cc=[], subject="[UAC-XAC-NHAN] ZZ thử", text="y")
            gm.send(m1)
            gm.send(m2, private=True)

            def refuse(msg, **kw):
                raise SE.SendRefused("từ chối giả")
            SE.send_built_message = refuse
            err: Any = None
            try:
                gm.send(A._build(sess.ctx, to=[fakes.FAKE_HUMAN], cc=[], subject="s", text="z"))
            except T.MailboxError as exc:
                err = exc
        finally:
            SE.send_built_message = saved_send
        h.check("P2 GmailMailClient.send: Cc người always_cc; private → không Cc; đúng hộp thư bot",
                len(cap) == 2 and BOSS in _cc(cap[0][0]) and not cap[1][0]["Cc"] and cap[0][1] == fakes.FAKE_MAILBOX,
                str([(_cc(m), a) for m, a in cap]))
        h.check("P2 GmailMailClient: SystemExit của send_email → T.MailboxError (mang lớp gốc)",
                isinstance(err, T.MailboxError) and err.origin == "SendRefused"
                and R.digest_send_not_delivered(err), repr(err))
        # trọn lượt MAIN + POLL qua hộp thư giả cùng hành vi điểm gửi
        client, box = E._client(), fakes.FakeMailbox(always_cc=cc)
        out = R.cycle(sess, client=client, mailbox=box)
        subs = [(str(s["msg"]["Subject"]), _cc(s["msg"]), str(s["msg"]["To"])) for s in box.sent]
        prop = [s for s in subs if s[0].startswith("[UAC-DUYET]")]
        daily = [s for s in subs if not s[0].startswith("[UAC-")]
        h.check("P2 thư đề xuất Cc người always_cc", prop and BOSS in prop[0][1], str(subs))
        h.check("P2 thư ngày: To = recipients.to, Cc = recipients.cc + t3_cc + always_cc",
                daily and daily[0][2] == E.LEAD1 and all(x in daily[0][1] for x in (LEAD2, OWNER, BOSS)), str(daily))
        act = E._find(out["analysis"].actions, "501", T.RuleId.R6_PULL_TO_CAP)
        if act is None:
            h.check("P2 có đề xuất giảm 501 để thử biên nhận", False, str([x.action_id for x in out["analysis"].actions]))
            return
        tok = R.tokens_for(sess, [sess.ledger.actions[act.action_id]])[act.action_id]
        box.add_reply(from_addr=E.LEAD1, text=f"DUYET {act.action_id} {tok}", thread_id=E._thread(sess),
                      received_at=E.NOW + timedelta(minutes=10))
        n0 = len(box.sent)
        sp = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30))
        out2 = R.cycle(sp, client=client, mailbox=box)
        rec = [s for s in box.sent[n0:] if "biên nhận" in str(s["msg"]["Subject"])]
        h.check("P2 DUYET → EXECUTED; biên nhận thực thi Cc người always_cc",
                any(r.action_id == act.action_id and r.state is T.ActionState.EXECUTED for r in out2.get("results") or [])
                and rec and BOSS in _cc(rec[0]["msg"]), str([(str(s["msg"]["Subject"]), _cc(s["msg"]))
                                                             for s in box.sent[n0:]]))
        # cảnh báo P1 (chìa Google hỏng) + thư tổng tuần
        n1 = len(box.sent)
        st = E._session(T.RunSlot.MAIN, E.NOW + timedelta(hours=1))
        R.token_stage(st, [lambda a: {"account": a, "status": TH.AUTH, "currency": "", "why": "invalid_grant (giả)"}],
                      mailbox=box)
        al = [s for s in box.sent[n1:] if "CANH-BAO" in str(s["msg"]["Subject"]) or "TOKEN" in str(s["msg"]["Subject"])]
        h.check("P2 thư cảnh báo P1 Cc người always_cc", al and BOSS in _cc(al[0]["msg"]),
                str([str(s["msg"]["Subject"]) for s in box.sent[n1:]]))
        n2 = len(box.sent)
        sd = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(hours=2))
        res = R.weekly_digest(sd, box)
        dg = box.sent[n2:]
        h.check("P2 thư tổng tuần (mỗi người duyệt) Cc người always_cc",
                res["sent"] and dg and all(BOSS in _cc(s["msg"]) for s in dg), f"{res} {[_cc(s['msg']) for s in dg]}")
        # lệnh tay: mã chỉ tới người ra lệnh (private, không Cc) + thư báo KHÔNG mã cho người always_cc
        n3 = len(box.sent)
        sm = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(hours=3))
        out_m = R.manual_confirm(sm, campaign_id="502", field="daily_budget", after="270", expect_before="250",
                                 by="ZzLead1", reason="thử", mailbox=box)
        mm = box.sent[n3:]
        code_mail = [s for s in mm if str(s["msg"]["Subject"]).startswith("[UAC-XAC-NHAN]")]
        notice = [s for s in mm if str(s["msg"]["Subject"]).startswith("[UAC-LENH-TAY]")]
        m = re.search(r"Mã xác nhận[^:]*:\s*(\d{6})", _text(code_mail[0]["msg"])) if code_mail else None
        code6 = m.group(1) if m else ""
        h.check("P2 thư mã lệnh tay: private, To = người ra lệnh, KHÔNG Cc",
                len(code_mail) == 1 and code_mail[0]["private"] and str(code_mail[0]["msg"]["To"]) == E.LEAD1
                and not code_mail[0]["msg"]["Cc"] and bool(code6), str([(str(s["msg"]["Subject"]), s["private"],
                                                                         _cc(s["msg"])) for s in mm]))
        ntext = _text(notice[0]["msg"]) if notice else ""
        h.check("P2 thư báo lệnh tay cho người always_cc: To boss, KHÔNG chứa mã, nêu người + camp + trước → sau",
                len(notice) == 1 and str(notice[0]["msg"]["To"]) == BOSS and code6 and code6 not in ntext
                and "ZzLead1" in ntext and "502" in ntext and out_m.get("notified") == ["ZzBoss"], ntext[:300])
        n4 = len(box.sent)
        sb = E._session(T.RunSlot.ADHOC, E.NOW + timedelta(hours=3, minutes=5))
        R.manual_confirm(sb, campaign_id="502", field="daily_budget", after="270", expect_before="250",
                         by="ZzBoss", reason="thử", mailbox=box)
        h.check("P2 người ra lệnh chính là người always_cc → chỉ thư mã (không tự báo cho mình)",
                len(box.sent) - n4 == 1 and box.sent[-1]["private"], str([str(s["msg"]["Subject"])
                                                                         for s in box.sent[n4:]]))


# ----------------------------------------------------------------------------- P3 hộp thư bot hỏng
def _t_mailbox_down(h: Harness, tmp: Path) -> None:
    import send_email as SE
    from uac_autopilot import executor as X
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "down", control_mode="APPROVE", core_settings=fakes.sample_core_settings(),
                         approvers=_approvers()) as fr:
        E._scenario(fr, E.AS_OF)
        E._activate(fr, "APPROVE")
        client, box = E._client(), fakes.FakeMailbox(always_cc=[BOSS])
        s1 = E._session(T.RunSlot.MAIN, E.NOW)
        out1 = R.cycle(s1, client=client, mailbox=box)
        act = E._find(out1["analysis"].actions, "501", T.RuleId.R6_PULL_TO_CAP)
        if act is None:
            h.check("P3 có đề xuất giảm 501", False)
            return
        tok = R.tokens_for(s1, [s1.ledger.actions[act.action_id]])[act.action_id]
        box.add_reply(from_addr=E.LEAD1, text=f"DUYET {act.action_id} {tok}", thread_id=E._thread(s1),
                      received_at=E.NOW + timedelta(minutes=10))
        s2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30))
        R.cycle(s2, client=None, mailbox=box)          # chỉ đọc thư duyệt, chưa ghi Google
        h.check("P3 chuẩn bị: lệnh giảm đã DUYỆT (APPROVED), chưa chạy",
                s2.ledger.actions[act.action_id].state is T.ActionState.APPROVED,
                s2.ledger.actions[act.action_id].state.value)
        # hộp thư THẬT (GmailMailClient) với send_email._api giả ném SystemExit như token hết hạn — không mạng
        calls: list = []
        saved_api = SE._api

        def broken(method, path, **kw):
            calls.append(path)
            raise SystemExit("Token Gmail hết hạn/bị thu hồi (400). Chạy lại: python scripts/gmail_oauth.py "
                             "--account zz-bot")
        SE._api = broken
        SE._address_cache.pop(fakes.FAKE_MAILBOX, None)
        out3: Any = None
        err: Any = None
        try:
            with fakes.no_network():
                s3 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=60))
                gm = R.GmailMailClient(fakes.FAKE_MAILBOX, always_cc=[BOSS])
                try:
                    gm.list_messages("in:inbox")
                except T.MailboxError as exc:
                    err = exc
                out3 = R.cycle(s3, client=client, mailbox=gm)
        except BaseException as exc:  # noqa: BLE001 — trước bản vá: SystemExit làm dừng ngang lượt
            out3 = {"crash": f"{type(exc).__name__}: {exc}"}
        finally:
            SE._api = saved_api
        h.check("P3 GmailMailClient.list_messages: SystemExit của send_email → T.MailboxError",
                isinstance(err, T.MailboxError) and "hết hạn" in str(err), repr(err))
        res = {r.action_id: r for r in (out3 or {}).get("results") or []}
        h.check("P3 hộp thư hỏng: lượt POLL KHÔNG dừng ngang, lệnh giảm đã duyệt vẫn chạy (EXECUTED)",
                "crash" not in (out3 or {}) and act.action_id in res
                and res[act.action_id].state is T.ActionState.EXECUTED,
                str((out3 or {}).get("crash")) + " " + str([(r.action_id, r.state.value, r.message) for r in res.values()]))
        alerts = [x for x in s3.lines if x.get("event") == "ALERT"
                  and (x.get("detail") or {}).get("code") == R.MAILBOX_ALERT]
        h.check("P3 cảnh báo P1 MAILBOX_UNAVAILABLE: sổ (một dòng, có ngày) + cảnh báo lượt, không email trong sổ",
                len(alerts) == 1 and (alerts[0].get("detail") or {}).get("p") == "P1"
                and (alerts[0].get("detail") or {}).get("day") == E.AS_OF.isoformat()
                and any(a.get("code") == R.MAILBOX_ALERT and a.get("p") == "P1" for a in s3.alerts)
                and s3.mailbox_down and not _EMAIL_RE.search(json.dumps(alerts, ensure_ascii=False)), str(alerts)[:300])
        h.check("P3 đã thử Gmail (đọc địa chỉ / thư) rồi mới kết luận hỏng", bool(calls), str(calls))
        s4 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=90))
        R.read_inbox(s4, fakes.FakeMailbox(fail="token hết hạn"))
        h.check("P3 lượt sau cùng ngày: không ghi thêm dòng cảnh báo (một lần/ngày), vẫn chỉ giảm",
                sum(1 for x in s4.lines if x.get("event") == "ALERT"
                    and (x.get("detail") or {}).get("code") == R.MAILBOX_ALERT) == 1 and s4.mailbox_down)
        # execute_stage: hộp thư hỏng → chỉ lệnh chiều GIẢM (tăng / thay chữ giữ APPROVED cho lượt sau)
        base = s4.ledger.actions[act.action_id]
        up = dataclasses.replace(base, action_id="GA-ZZ-20261104-91", state=T.ActionState.APPROVED,
                                 proposal=dataclasses.replace(base.proposal, direction=T.Direction.UP, is_increase=True))
        txt = dataclasses.replace(base, action_id="GA-ZZ-20261104-93", state=T.ActionState.APPROVED,
                                  proposal=dataclasses.replace(base.proposal, direction=T.Direction.NONE))
        down = dataclasses.replace(base, action_id="GA-ZZ-20261104-92", state=T.ActionState.APPROVED)
        cap: dict[str, Any] = {}
        saved_due = X.execute_due

        def fake_due(code, run, g, cl, *, keys, now, only=None, notify=None):
            cap["only"] = None if only is None else list(only)
            return []
        X.execute_due = fake_due
        try:
            for label, acts, want in (("có lệnh giảm", (up, txt, down), [down.action_id]),
                                      ("chỉ có lệnh tăng/thay chữ", (up, txt), [R._NO_ACTION_ID])):
                s4.ledger.actions = {x.action_id: x for x in acts}
                cap.clear()
                R.execute_stage(s4, R.Analysis(), client)
                h.check(f"P3 execute_stage khi hộp thư hỏng ({label}) → only = {want}", cap.get("only") == want,
                        str(cap))
            # promote_vetoed: hộp thư hỏng → không nâng AUTO tăng (thư VETO không đọc được)
            pv = dataclasses.replace(up, action_id="GA-ZZ-20261104-94", state=T.ActionState.PENDING_VETO, approvals=[],
                                     veto_deadline=(E.NOW - timedelta(hours=4)).isoformat())
            s4.ledger.actions = {pv.action_id: pv}
            s4.lines = list(s4.lines) + [{"event": "NOTIFIED", "ts": (E.NOW - timedelta(hours=5)).isoformat(),
                                          "detail": {"action_ids": [pv.action_id]}}]
            got: list = []
            saved_app = R.append_lines
            R.append_lines = lambda s, e: got.extend(e) or []   # không ghi sổ thật
            try:
                none_down = R.promote_vetoed(s4)
                n_down = len(got)
                s4.mailbox_down = ""
                R.promote_vetoed(s4)
            finally:
                R.append_lines = saved_app
            h.check("P3 promote_vetoed: hộp thư hỏng → không nâng AUTO tăng; hộp thư ổn → nâng như cũ",
                    none_down == [] and n_down == 0 and len(got) == 1 and got[0].get("event") == "APPROVED", str(got)[:200])
            s5 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=95))
            s5.ledger.actions = {x.action_id: x for x in (up, down)}
            cap.clear()
            R.execute_stage(s5, R.Analysis(), client)
            h.check("P3 execute_stage khi hộp thư ổn → không lọc (only None)", "only" in cap and cap["only"] is None,
                    str(cap))
        finally:
            X.execute_due = saved_due
        # lượt MAIN ngày sau với hộp thư hỏng: chỉ giảm, RUN_DONE, báo cáo có cảnh báo, không thư
        E._scenario(fr, E.AS_OF2)
        client.clock = lambda: E.NOW2
        bad = fakes.FakeMailbox(fail="Hộp thư dùng chung 'zz-bot' chưa gắn với sản phẩm nào")
        sm = E._session(T.RunSlot.MAIN, E.NOW2)
        try:
            outm = R.cycle(sm, client=client, mailbox=bad)
        except BaseException as exc:  # noqa: BLE001
            outm = {"crash": f"{type(exc).__name__}: {exc}"}
        a = outm.get("analysis")
        plan = a.plan if a is not None else None
        held = [p for p in ((plan.proposals + plan.text_swaps) if plan else []) if not R._down_only(p)]
        h.check("P3 MAIN hộp thư hỏng: chạy hết (RUN_DONE), kế hoạch chỉ còn lệnh chiều giảm / việc tay",
                "crash" not in outm and f"{E.AS_OF2.isoformat()}/MAIN" in sm.ledger.run_done and plan is not None
                and not held, f"{str(outm)[:200]} held={[(p.campaign_id, p.rule_id.value) for p in held]}")
        doc = json.loads(Path(outm["report"]["decisions"]).read_text(encoding="utf-8")) if outm.get("report") else {}
        h.check("P3 MAIN hộp thư hỏng: báo cáo mang cảnh báo P1 MAILBOX_UNAVAILABLE, không gửi thư nào",
                R.MAILBOX_ALERT in json.dumps(doc, ensure_ascii=False) and not bad.sent, str(doc.get("alerts"))[:300])
        # mailbox_down_hold: tăng / thay chữ ra khỏi kế hoạch hôm nay (lý do ở plan.frozen), giảm + việc tay giữ nguyên
        if plan is not None and a.actions:
            p0 = a.actions[0].proposal
            p_up = dataclasses.replace(p0, campaign_id="7001", direction=T.Direction.UP, is_increase=True)
            p_dn = dataclasses.replace(p0, campaign_id="7002", direction=T.Direction.DOWN, is_increase=False)
            p_tx = dataclasses.replace(p0, campaign_id="7003", field=T.Field.TEXT_ASSETS, direction=T.Direction.NONE)
            p_mn = dataclasses.replace(p0, campaign_id="7004", field=None, direction=T.Direction.NONE)
            fake_plan = dataclasses.replace(plan, proposals=[p_up, p_dn, p_mn], text_swaps=[p_tx], frozen={})
            ax = R.Analysis(plan=fake_plan)
            R.mailbox_down_hold(sm, ax)
            h.check("P3 mailbox_down_hold: giữ lệnh giảm + việc tay, bỏ tăng + thay chữ (lý do ở plan.frozen)",
                    [p.campaign_id for p in ax.plan.proposals] == ["7002", "7004"] and ax.plan.text_swaps == []
                    and set(ax.plan.frozen) == {"7001", "7003"}
                    and all(R.MAILBOX_FREEZE_WHY in r[0] for r in ax.plan.frozen.values()), str(ax.plan.frozen))
            ok_sess = E._session(T.RunSlot.ADHOC, E.NOW2)
            ay = R.Analysis(plan=dataclasses.replace(plan, proposals=[p_up, p_dn], text_swaps=[p_tx], frozen={}))
            R.mailbox_down_hold(ok_sess, ay)
            h.check("P3 mailbox_down_hold: hộp thư ổn → không đụng kế hoạch",
                    len(ay.plan.proposals) == 2 and len(ay.plan.text_swaps) == 1 and not ay.plan.frozen)
        else:
            h.check("P3 có kế hoạch + action để thử mailbox_down_hold", False, str(outm)[:200])


# ----------------------------------------------------------------------------- P4 biên nhận + lỗi gửi
def _t_receipt(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "rcpt", control_mode="SHADOW", core_settings=fakes.sample_core_settings(),
                         approvers=_approvers()):
        q = E._session(T.RunSlot.QUALITY, E.NOW)
        box = fakes.FakeMailbox(address="zz-box@example.test", always_cc=[BOSS])
        sent = R.send_receipt(q, box, "QUALITY")
        h.check("P4 biên nhận QUALITY tới ĐỊA CHỈ hộp thư bot (Gmail profile), không phải danh tính bot Google Ads",
                sent and str(box.sent[0]["msg"]["To"]) == "zz-box@example.test"
                and fakes.FAKE_BOT not in str(box.sent[0]["msg"]["To"]) and BOSS in _cc(box.sent[0]["msg"]),
                str([(s["msg"]["To"], s["msg"]["Cc"]) for s in box.sent]))
        q2 = E._session(T.RunSlot.QUALITY, E.NOW)
        h.check("P4 không đọc được địa chỉ hộp thư bot → không gửi biên nhận, ghi chú (không ném)",
                R.send_receipt(q2, fakes.FakeMailbox(fail="hết hạn"), "QUALITY") is None
                and any("địa chỉ hộp thư bot" in n for n in q2.notes), str(q2.notes))
    me = T.MailboxError
    h.check("P4 digest_send_not_delivered hiểu T.MailboxError: từ chối trước khi gửi / 4xx / chìa hỏng = chưa tới; "
            "5xx / 408 = có thể đã tới",
            R.digest_send_not_delivered(me("x", origin="SendRefused"))
            and R.digest_send_not_delivered(me("x", origin="SystemExit"))
            and R.digest_send_not_delivered(me("x", origin="SystemExit", status=400))
            and not R.digest_send_not_delivered(me("x", origin="SystemExit", status=503))
            and not R.digest_send_not_delivered(me("x", origin="SystemExit", status=408))
            and not R.digest_send_not_delivered(me("x")))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("people_mail")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    for name, fn in (("cấu hình + mã băm + preflight", _t_config), ("Cc ở điểm gửi", _t_cc),
                     ("hộp thư bot hỏng", _t_mailbox_down), ("biên nhận + lỗi gửi", _t_receipt)):
        h.guarded(name, lambda fn=fn: fn(h, tmp))
    return h.result()
