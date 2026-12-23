"""selftest_people — NGƯỜI DUYỆT / NGƯỜI NHẬN / HỘP THƯ BOT của ASA Autopilot (gọi từ nhóm shared, 11/11/2026).

Owner decision 11/11/2026 (LuongTD), áp cho ASA:
  P1 khối approval_people (config/autopilot_core.json) vào mã băm policy (KIỂM TOÁN); khối rỗng/không có = mã băm như
     cũ; super_approvers thuộc mã KHOÁ approvers (D5, 14/11/2026: đổi = về SHADOW), always_cc KHÔNG thuộc khoá (đổi =
     áp ngay, vẫn LIVE); email trong danh bạ không thuộc khoá, bậc thì có; super_approvers gộp vào
     control.approvers.owner (guards._approval, feasible._approver_ok).
  P2 handle trong control sai dạng → ConfigError; control.recipients {to, cc} + lùi về khai báo cũ (không đổi).
  P3 always_cc ở điểm gửi DUY NHẤT (_deliver) cho mọi loại thư; private=True không Cc; không trùng To.
  P4 hộp thư bot: ĐỊA CHỈ (không phải nhãn) cho biên nhận / so người gửi / is_receipt.
  P5 hộp thư không đọc được trên runner → lượt KHÔNG dừng ngang, CHỈ phanh/giảm + cảnh báo P1 HOP_THU (không fail-open).
  P6 preflight: handle không có trong danh bạ, super approver không OWNER/ALL, hộp bot là hộp người duyệt, nhãn personal.
Offline: gốc giả (fakes), client ASA giả, bộ gửi giả; danh bạ người duyệt giả nằm trong gốc giả; không mạng, không Gmail."""
from __future__ import annotations

import json
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
from typing import Any

from asa_autopilot import fakes
from asa_autopilot import model as M

CODE = fakes.FAKE_CODE
DOM = fakes.FAKE_DOMAIN
BOSS, UA, CMO, LEAD, OWNER = (f"boss@{DOM}", f"ua@{DOM}", f"cmo@{DOM}", f"lead@{DOM}", f"owner@{DOM}")
PEOPLE_ON = {"super_approvers": ["ZzBoss"], "always_cc": ["ZzBoss"]}


def _E():
    from asa_autopilot._selftests import selftest_e2e as E
    return E


def _approvers() -> dict:
    a = fakes.sample_approvers()
    a["approvers"].update({"ZzBoss": {"emails": [BOSS], "tier": "OWNER", "products": ["ALL"]},
                           "ZzUa": {"emails": [UA], "products": [CODE]},
                           "ZzCmo": {"emails": [CMO], "products": [CODE]}})
    return a


def _control(**over: Any) -> dict:
    c = fakes.sample_control(kpi=2.4, budget=1960.0)
    c["recipients"] = {"to": ["ZzUa", "ZzLead"], "cc": ["ZzCmo"]}
    c.update(over)
    return c


def _addrs(header: str) -> set:
    from email.utils import getaddresses
    return {a.lower() for _, a in getaddresses([header or ""]) if a}


def _setup(fr: Any, *, people: Any = PEOPLE_ON, runner_here: bool = True) -> None:
    """Gốc giả + file chung (approval_people) + danh bạ máy. `runner_here` (tên cũ): máy (selftest) GIỮ khoá (ASA, ZZ)
    trong sổ khoá GIẢ (D3 — thay runner host/user; khối runner cũ trong file chung bị bỏ qua)."""
    from asa_autopilot._selftests import CLAIMS
    fr.write_core_settings(fakes.sample_core_settings(runner_here=runner_here, approval_people=people))
    fr.write_json(fr.secrets_dir() / M.APPROVERS_FILE, _approvers())
    (CLAIMS.grant if runner_here else CLAIMS.revoke)(fr.root, CODE)


# ----------------------------------------------------------------------------------------------- P1 + P2
def _t_hash_merge(h: Any) -> None:
    from asa_autopilot import config, feasible as FE, guards as G
    E = _E()
    with fakes.fake_root(control=_control()) as fr:
        h0 = config.load_bundle(CODE, now=E.NOW).hashes
        fr.write_core_settings(fakes.sample_core_settings())
        h1 = config.load_bundle(CODE, now=E.NOW).hashes
        fr.write_core_settings(fakes.sample_core_settings(approval_people={"super_approvers": [], "always_cc": []}))
        h_empty = config.load_bundle(CODE, now=E.NOW).hashes
        _setup(fr)
        b2 = config.load_bundle(CODE, now=E.NOW)
        h.check("P1 (D3) có / không có file chung, khối rỗng → CÙNG mã băm (danh tính máy không vào mã nào)",
                h_empty == h1 == h0, f"{h0['policy'][:8]} {h1['policy'][:8]} {h_empty['policy'][:8]}")
        h.check("P1 khai approval_people → mã POLICY (kiểm toán) + mã APPROVERS (khoá: super_approvers) đổi; "
                "control/engine KHÔNG đổi",
                b2.hashes["policy"] != h1["policy"] and b2.hashes["approvers"] != h1["approvers"]
                and b2.hashes["control"] == h1["control"] and b2.hashes["engine"] == h1["engine"])
        fr.write_core_settings(fakes.sample_core_settings(approval_people={"always_cc": ["ZzBoss"],
                                                                           "super_approvers": ["ZzBoss", "ZzBoss"]}))
        h.check("P1 cùng khối, khác thứ tự / trùng → CÙNG mã băm (dạng chuẩn)",
                config.load_bundle(CODE, now=E.NOW).hashes["policy"] == b2.hashes["policy"])
        # đã KICHHOAT với khối hiện hành → đổi always_cc ⇒ chỉ mã policy (kiểm toán) đổi, VẪN kích hoạt (D5 · R6);
        # đổi super_approvers ⇒ mã KHOÁ approvers đổi ⇒ SHADOW tới KICHHOAT
        _setup(fr)
        E._prep(fr)
        E._activate(fr, E.NOW, quality_week=False)
        st = E._state(E.NOW)
        b_on = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        fr.write_core_settings(fakes.sample_core_settings(approval_people={"super_approvers": ["ZzBoss"],
                                                                           "always_cc": ["ZzBoss", "ZzCmo"]}))
        b_cc = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        h.check("P1 (D5) đã KICHHOAT → đổi approval_people.always_cc ⇒ mã policy đổi nhưng VẪN kích hoạt (áp ngay)",
                b_on.activated and b_cc.activated and b_cc.hashes["policy"] != b_on.hashes["policy"]
                and b_cc.hashes["approvers"] == b_on.hashes["approvers"] and b_cc.mode == b_on.mode,
                f"{b_on.mode.value}/{b_on.activated} → {b_cc.mode.value}/{b_cc.activated}")
        fr.write_core_settings(fakes.sample_core_settings(approval_people={"super_approvers": ["ZzBoss", "ZzCmo"],
                                                                           "always_cc": ["ZzBoss"]}))
        b_off = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        h.check("P1 (D5) đã KICHHOAT → đổi approval_people.super_approvers ⇒ mã KHOÁ approvers đổi ⇒ SHADOW tới KICHHOAT",
                b_on.activated and not b_off.activated and b_off.mode == M.Mode.SHADOW
                and b_off.hashes["approvers"] != b_on.hashes["approvers"],
                f"{b_on.mode.value}/{b_on.activated} → {b_off.mode.value}/{b_off.activated}")
        _setup(fr)
        ap = _approvers()
        ap["approvers"]["ZzLead"]["emails"] = [f"lead.moi@{DOM}"]
        fr.write_json(fr.secrets_dir() / M.APPROVERS_FILE, ap)
        b_mail = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        h.check("P1 (D5) đổi EMAIL một người trong danh bạ cục bộ → mã khoá KHÔNG đổi, vẫn kích hoạt",
                b_mail.activated and b_mail.hashes["approvers"] == b_on.hashes["approvers"],
                f"{b_mail.activated} {b_mail.hashes['approvers'][:8]} {b_on.hashes['approvers'][:8]}")
        ap["approvers"]["ZzLead"]["tier"] = "OWNER"
        fr.write_json(fr.secrets_dir() / M.APPROVERS_FILE, ap)
        b_tier = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        h.check("P1 (D5) đổi BẬC một người trong danh bạ cục bộ → mã khoá approvers đổi ⇒ SHADOW",
                not b_tier.activated and b_tier.hashes["approvers"] != b_on.hashes["approvers"])
        fr.write_json(fr.secrets_dir() / M.APPROVERS_FILE, _approvers())
        _setup(fr)
        ctl = config.load_control(CODE)
        raw = json.loads(fr.control_path().read_text(encoding="utf-8"))
        h.check("P1 super_approvers gộp vào control.approvers.owner (leader giữ nguyên; file control không đổi)",
                ctl["approvers"] == {"leader": ["ZzLead"], "owner": ["ZzOwner", "ZzBoss"]}
                and raw["approvers"] == {"leader": ["ZzLead"], "owner": ["ZzOwner"]}, str(ctl["approvers"]))
        b = config.load_bundle(CODE, now=E.NOW)
        h.check("P1 feasible._approver_ok: người duyệt toàn cục duyệt được bậc OWNER (nâng KPI) và LEADER",
                FE._approver_ok(b, "ZzBoss", "OWNER") and FE._approver_ok(b, "ZzBoss", "LEADER")
                and not FE._approver_ok(b, "ZzLead", "OWNER"))

        def approve(handle: str, tier: str, need: M.ApprovalTier, bundle: M.Bundle):
            ap = {"AS-ZZ-20261107-01": {"tier": tier, "handle": handle, "ts": E.NOW.isoformat(), "ceiling_pct": 1.2}}
            g = SimpleNamespace(ledger_state=SimpleNamespace(approvals=ap), approvals={}, bundle=bundle,
                                ctx=SimpleNamespace(now=E.NOW))
            a = SimpleNamespace(group_id=None, action_id="AS-ZZ-20261107-01", tier=need)
            return G._approval(a, g)
        ok_owner, _ = approve("ZzBoss", "OWNER", M.ApprovalTier.OWNER, b)
        ok_leader, _ = approve("ZzBoss", "OWNER", M.ApprovalTier.LEADER, b)
        _bad, why_lead = approve("ZzLead", "LEADER", M.ApprovalTier.OWNER, b)
        h.check("P1 guards._approval (G22): duyệt của người duyệt toàn cục hợp lệ cho mục OWNER và LEADER; "
                "bậc LEADER vẫn không qua mục OWNER", ok_owner is not None and ok_leader is not None and _bad is None,
                f"{ok_owner} {ok_leader} {why_lead}")
        fr.write_core_settings(fakes.sample_core_settings())
        b_none = config.load_bundle(CODE, now=E.NOW)
        no_owner, why_no = approve("ZzBoss", "OWNER", M.ApprovalTier.OWNER, b_none)
        h.check("P1 không có khối → ZzBoss KHÔNG duyệt được (gộp chỉ đến từ khối đã băm)",
                no_owner is None and "ZzBoss" in why_no, why_no)

    # P2 — kiểm handle trong control
    for label, over in (("recipients.to rỗng", {"recipients": {"to": [], "cc": ["ZzCmo"]}}),
                        ("recipients handle sai dạng", {"recipients": {"to": ["Zz Ua"]}}),
                        ("recipients khoá lạ bcc", {"recipients": {"to": ["ZzUa"], "bcc": ["ZzCmo"]}}),
                        ("recipients chuỗi đơn", {"recipients": {"to": "ZzUa"}}),
                        ("approvers.leader chuỗi đơn", {"approvers": {"leader": "ZzLead", "owner": ["ZzOwner"]}}),
                        ("approvers khoá lạ", {"approvers": {"boss": ["ZzOwner"]}}),
                        ("report_recipients email thay handle", {"report_recipients": [LEAD]}),
                        ("report_recipients không phải danh sách", {"report_recipients": "ZzLead"})):
        with fakes.fake_root(control=_control(**over)):
            h.raises(f"P2 control: {label} → ConfigError", M.ConfigError, config.load_control, CODE)
    with fakes.fake_root(control=_control(recipients={"to": ["ZzUa"], "_note": "x"})):
        h.check("P2 control: recipients hợp lệ (khoá '_…' bỏ qua) → nạp được",
                config.load_control(CODE)["recipients"]["to"] == ["ZzUa"])


def _t_recipients(h: Any) -> None:
    from asa_autopilot import run as RUN
    legacy = {"approvers": {"leader": ["ZzLead"], "owner": ["ZzOwner"]}, "report_recipients": ["ZzUa"]}
    got = {k: RUN.mail_recipients(legacy, k) for k in RUN.MAIL_KINDS}
    h.check("P2 chưa khai recipients → người nhận như trước 11/11 (báo cáo = report_recipients, đề xuất = người duyệt, "
            "cảnh báo = cả hai, TIEPTUC = owner+leader, KICHHOAT = owner; không Cc)",
            got == {"REPORT": (["ZzUa"], []), "PROPOSAL": (["ZzLead", "ZzOwner"], []),
                    "KPI_REVIEW": (["ZzLead", "ZzOwner"], []), "ALERT": (["ZzUa", "ZzLead", "ZzOwner"], []),
                    "TIEPTUC": (["ZzOwner", "ZzLead"], []), "KICHHOAT": (["ZzOwner"], [])}, str(got))
    ctl = dict(legacy, recipients={"to": ["ZzUa", "ZzLead"], "cc": ["ZzCmo", "ZzUa"]})
    got = {k: RUN.mail_recipients(ctl, k) for k in RUN.MAIL_KINDS}
    h.check("P2 khai recipients {to, cc} → To/Cc theo khối; thư cần duyệt thêm người duyệt còn thiếu vào Cc; "
            "thư MANG MÃ chỉ tới người được dùng mã (TIEPTUC = leader/owner giữ vị trí To/Cc, bỏ UA/CMO; KICHHOAT chỉ "
            "owner); Cc không trùng To",
            got["REPORT"] == (["ZzUa", "ZzLead"], ["ZzCmo"]) and got["ALERT"] == (["ZzUa", "ZzLead"], ["ZzCmo"])
            and got["PROPOSAL"] == (["ZzUa", "ZzLead"], ["ZzCmo", "ZzOwner"])
            and got["TIEPTUC"] == (["ZzLead"], ["ZzOwner"]) and got["KICHHOAT"] == (["ZzOwner"], []),
            str(got))
    only_cc = dict(legacy, recipients={"to": ["ZzUa"], "cc": ["ZzOwner"]})
    h.check("P2 TIEPTUC: không người được dùng mã nào ở To → người có quyền lên To (thư không bao giờ thiếu To)",
            RUN.mail_recipients(only_cc, "TIEPTUC") == (["ZzOwner", "ZzLead"], []),
            str(RUN.mail_recipients(only_cc, "TIEPTUC")))
    h.check("P2 command_verb_approvers: KICHHOAT = owner; TIEPTUC = owner ∪ leader; động từ khác → ValueError",
            RUN.command_verb_approvers(ctl, "KICHHOAT") == ["ZzOwner"]
            and RUN.command_verb_approvers(ctl, "TIEPTUC") == ["ZzOwner", "ZzLead"])
    h.raises("P2 command_verb_approvers('DUYET') → ValueError", ValueError, RUN.command_verb_approvers, ctl, "DUYET")
    h.check("P2 control hỏng (đọc thô cho cảnh báo khai báo) → không ném, không người nhận",
            RUN.mail_recipients({"approvers": "x", "recipients": {"to": "ZzUa"}}, "ALERT") == ([], [])
            and RUN.mail_recipients(None, "REPORT") == ([], []))
    h.raises("P2 loại thư lạ → ValueError (không gửi nhầm người)", ValueError, RUN.mail_recipients, legacy, "KHAC")


# ----------------------------------------------------------------------------------------------- P3 + P4
def _t_cc_choke(h: Any) -> None:
    from asa_autopilot import paths, run as RUN
    from autopilot_core import receipts as RC
    E = _E()
    with fakes.fake_root(control=_control()) as fr:
        _setup(fr)
        h.check("P3 tiền đề: máy giữ khoá (ASA, ZZ) trên gốc giả (sổ khoá giả — D3)", RUN.is_runner(CODE))
        box = fakes.FakeMailbox()
        m = RUN.build_mail(CODE, to=[LEAD], subject="[ASA-CANH-BAO] thử", text="thử")
        err, _ = RUN._deliver(CODE, m, mailer=box)
        h.check("P3 _deliver: always_cc (ZzBoss) vào Cc của thư bất kỳ", err is None and box.sent
                and _addrs(box.sent[-1]["cc"]) == {BOSS} and _addrs(box.sent[-1]["to"]) == {LEAD}, str(box.sent[-1:]))
        m2 = RUN.build_mail(CODE, to=[BOSS, LEAD], subject="x", text="x")
        RUN._deliver(CODE, m2, mailer=box)
        h.check("P3 người luôn Cc đã ở To → không thêm Cc trùng", not box.sent[-1]["cc"], box.sent[-1]["cc"])
        m3 = RUN.build_mail(CODE, to=[LEAD], subject="x", text="x")
        RUN._deliver(CODE, m3, mailer=box, private=True)
        h.check("P3 thư riêng (private=True) → KHÔNG Cc", not box.sent[-1]["cc"], box.sent[-1]["cc"])
        sent = []
        err = RUN.declaration_alert(CODE, M.ConfigError("budget_month cho 2026-12 phải là số > 0"), now=E.NOW,
                                    sender=lambda code, msg: sent.append(msg))
        h.check("P3 cảnh báo khai báo: To = recipients.to, Cc = recipients.cc + always_cc",
                err is None and sent and _addrs(str(sent[0]["To"])) == {UA, LEAD}
                and _addrs(str(sent[0]["Cc"])) == {CMO, BOSS}, str([(x["To"], x["Cc"]) for x in sent]))
        fr.control_path().write_text("{hỏng", encoding="utf-8")
        sent.clear()
        err = RUN.declaration_alert(CODE, M.ConfigError("control hỏng"), now=E.NOW,
                                    sender=lambda code, msg: sent.append(msg))
        h.check("P3 control hỏng → cảnh báo khai báo vẫn tới người luôn Cc (To = always_cc)",
                err is None and sent and _addrs(str(sent[0]["To"])) == {BOSS}, str([x["To"] for x in sent]))
        fr.write_control(_control())
        rec = fakes.FakeMailbox()
        err = RUN.send_receipt(CODE, "QUALITY", E.AS_OF, sender=rec)
        h.check("P4 biên nhận: To = ĐỊA CHỈ hộp thư bot; + Cc always_cc",
                err is None and rec.sent and _addrs(rec.sent[0]["to"]) == {fakes.FAKE_MAILBOX}
                and _addrs(rec.sent[0]["cc"]) == {BOSS}, str(rec.sent))
        # P4 nhãn token (không phải địa chỉ): runner tra địa chỉ thật qua send_email.mailbox_address
        import registry
        import send_email as SE
        proj = json.loads((fr.root / "config" / "projects.json").read_text(encoding="utf-8"))
        proj["projects"][CODE]["asa_autopilot_mailbox"] = "bot-zz"
        fr.write_json(fr.root / "config" / "projects.json", proj)
        registry._load.cache_clear()
        saved = SE.mailbox_address
        SE.mailbox_address = lambda label: {"bot-zz": "bot.zz@example.test"}[label]
        try:
            rec = fakes.FakeMailbox()
            err = RUN.send_receipt(CODE, "QUALITY", E.AS_OF, sender=rec)
            h.check("P4 nhãn 'bot-zz' → biên nhận gửi TỚI địa chỉ thật (không tới nhãn)",
                    err is None and _addrs(rec.sent[0]["to"]) == {"bot.zz@example.test"}, str(rec.sent))
            E._prep(fr)
            E._activate(fr, E.NOW, quality_week=False)
            keys = dict(fakes.FAKE_SECRET_KEYS)
            ldir = paths.ledger_dir(CODE)
            from asa_autopilot.core import ledger as L
            rsubj = RC.receipt("ASA", CODE, "QUALITY", E.AS_OF)[0]
            mb = E._mail("Bot <bot.zz@example.test>", "DUNG ZZ")
            mb.subject = rsubj
            res = RUN.process_commands(CODE, [mb], now=E.NOW, ledger_dir=ldir, keys=keys, fake=True, worktree_ok=True,
                                       sleep=E._noop)
            h.check("P4 biên nhận từ ĐỊA CHỈ thật của hộp bot → bỏ qua (trước: so với nhãn, không bao giờ khớp)",
                    res == [] and not L.derive_state(L.read(ldir), now=E.NOW).killed, str(res))
            mb2 = E._mail("bot.zz@example.test", "DUNG ZZ")
            from asa_autopilot.core import commands as C
            ok_b, _hb, why_b = C.verify_sender(mb2, _approvers(), domains=[DOM], need_tier=None, product=CODE,
                                               bot_mailbox=RUN.bot_address(CODE))
            h.check("P4 verify_sender với bot_address → từ chối thư từ chính hộp bot", not ok_b and "hộp thư bot" in why_b,
                    why_b)
        finally:
            SE.mailbox_address = saved
            registry._load.cache_clear()
    with fakes.fake_root(control=_control()) as fr:
        import registry
        proj = json.loads((fr.root / "config" / "projects.json").read_text(encoding="utf-8"))
        proj["projects"][CODE]["asa_autopilot_mailbox"] = "bot-zz"
        fr.write_json(fr.root / "config" / "projects.json", proj)
        registry._load.cache_clear()
        why: list = []
        h.check("P4 máy không giữ khoá + nhãn → không tra địa chỉ (None + lý do nêu khoá), không gọi Gmail",
                RUN.bot_address(CODE, why=why) is None and why and "giữ khoá" in why[0], str(why))
        h.check("P4 không tra được địa chỉ → biên nhận KHÔNG gửi tới nhãn", "không gửi biên nhận" in
                str(RUN.send_receipt(CODE, "QUALITY", E.AS_OF, sender=fakes.FakeMailbox())))
        registry._load.cache_clear()


# ----------------------------------------------------------------------------------------------- P3 + P5 trọn vòng
def _world(fr: Any) -> Any:
    E = _E()
    _setup(fr)
    E._prep(fr)
    E._activate(fr, E.NOW)
    from asa_autopilot.fake_client import FakeAsaClient
    from asa_autopilot import run as RUN
    return FakeAsaClient.from_facts(RUN.build_run(CODE, now=E.NOW).facts)


def _t_cycle(h: Any) -> None:
    from asa_autopilot import run as RUN
    E = _E()
    box = fakes.FakeMailbox()
    saved_send, saved_fetch = RUN.send_mail, RUN.fetch_mail
    RUN.send_mail = box
    try:
        # ---- hộp thư đọc được (rỗng): báo cáo + đề xuất mang Cc đúng
        RUN.fetch_mail = lambda code, **_k: []
        with fakes.fake_root(control=_control()) as fr:
            client = _world(fr)
            box.sent.clear()
            out = RUN.cycle(CODE, now=E.NOW, client=client, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
            run = out["run"]
            h.check("P5 tiền đề: hộp thư đọc được → LIVE, có lệnh TĂNG đã áp", run.bundle.mode == M.Mode.LIVE and any(
                a.direction == M.Direction.UP and a.state == M.ActionState.EXECUTED for a in run.actions)
                and not out.get("mail_note"), out.get("mail_note", ""))
            rep = [m for m in box.sent if not m["subject"].startswith("[")]       # báo cáo ngày (không thẻ [ASA-…])
            h.check("P3 báo cáo ngày: To = recipients.to, Cc = recipients.cc + always_cc",
                    len(rep) == 1 and _addrs(rep[0]["to"]) == {UA, LEAD} and _addrs(rep[0]["cc"]) == {CMO, BOSS},
                    str([(m["subject"], m["to"], m["cc"]) for m in box.sent]))
            prop = [m for m in box.sent if m["subject"].startswith(f"[{M.SUBJECT_TAG}-DUYET]")
                    and "xem lại KPI" not in m["subject"]]
            h.check("P3 thư đề xuất: To = recipients.to; Cc = recipients.cc + người duyệt còn thiếu (owner, người duyệt "
                    "toàn cục) — người có quyền duyệt luôn nhận", len(prop) == 1 and _addrs(prop[0]["to"]) == {UA, LEAD}
                    and _addrs(prop[0]["cc"]) == {CMO, OWNER, BOSS}, str([(m["to"], m["cc"]) for m in prop]))
            others = [m for m in box.sent if BOSS not in _addrs(m["to"]) | _addrs(m["cc"])]
            h.check("P3 MỌI thư của lượt (báo cáo, đề xuất, xem lại KPI, cảnh báo, biên nhận) có người luôn Cc",
                    box.sent and not others, str([(m["subject"], m["to"], m["cc"]) for m in others]))
            # D5 (14/11/2026): đổi CHỈ always_cc (mã policy — kiểm toán) → vẫn LIVE, KHÔNG thư KICHHOAT, sổ ghi
            # POLICY_UPDATE (thông tin, không chặn)
            fr.write_core_settings(fakes.sample_core_settings(approval_people={"super_approvers": ["ZzBoss"],
                                                                               "always_cc": ["ZzBoss", "ZzCmo"]}))
            box.sent.clear()
            out1 = RUN.cycle(CODE, now=E.NOW + timedelta(minutes=30), client=client, sleep=E._noop, worktree_ok=True,
                             pull=False, report=False, force=True, slot=M.Slot.AFTERNOON)
            pu = [x for x in E._lines() if x.get("event") == "POLICY_UPDATE"]
            h.check("P3 (D5) đổi CHỈ always_cc → vẫn LIVE, không thư KICHHOAT; sổ ghi POLICY_UPDATE (thông tin)",
                    out1["run"].bundle.mode == M.Mode.LIVE and not [m for m in box.sent if "KICH-HOAT" in m["subject"]]
                    and len(pu) == 1 and pu[0].get("from") and pu[0].get("to") and pu[0]["from"] != pu[0]["to"],
                    f"{out1['run'].bundle.mode} {[m['subject'] for m in box.sent]} {pu}")
            # đổi super_approvers (thuộc mã KHOÁ người duyệt) → về SHADOW → thư cấp mã KICHHOAT chỉ tới chủ sở hữu
            fr.write_core_settings(fakes.sample_core_settings(approval_people={"super_approvers": ["ZzBoss", "ZzOwner"],
                                                                               "always_cc": ["ZzBoss", "ZzCmo"]}))
            box.sent.clear()
            out2 = RUN.cycle(CODE, now=E.NOW + timedelta(hours=1), client=client, sleep=E._noop, worktree_ok=True,
                             pull=False, report=False, force=True, slot=M.Slot.AFTERNOON)
            kh = [m for m in box.sent if "KICH-HOAT" in m["subject"]]
            h.check("P3 đổi super_approvers (khoá người duyệt) → SHADOW + thư KICHHOAT: To = owner + người duyệt toàn cục "
                    "(không UA/leader); always_cc (ZzCmo) KHÔNG phải chủ sở hữu → không nhận mã kích hoạt (S1/S6)",
                    out2["run"].bundle.mode == M.Mode.SHADOW and len(kh) == 1
                    and _addrs(kh[0]["to"]) == {OWNER, BOSS} and not _addrs(kh[0]["cc"]),
                    str([(m["subject"], m["to"], m["cc"]) for m in box.sent]))
            body = kh[0]["text"] if kh else ""
            h.check("P3/S5 thư KICHHOAT in người hiệu lực theo vai (owner gồm người duyệt toàn cục, leader, "
                    "super_approvers, always_cc) cạnh mã băm; phần KHOÁ (người duyệt) tách khỏi phần thông tin "
                    "(policy — đã áp ngay)",
                    "ZzBoss, ZzOwner" in body and "(duyệt bậc LEADER, được TIEPTUC): ZzLead" in body
                    and "(approval_people.super_approvers): ZzBoss, ZzOwner" in body
                    and "(approval_people.always_cc): ZzBoss, ZzCmo" in body
                    and "Thay đổi người so với lần kích hoạt trước: sổ không có ảnh chụp" in body
                    and "KHOÁ đã đổi (cần KICHHOAT) — danh sách người duyệt:" in body
                    and "đã áp ngay" in body and "policy chung:" in body
                    and "file điều khiển" not in body and "event:" not in body,
                    body[:1500])
            tok = next((c["token"] for c in out2.get("command_mails") or [] if c["verb"] == "KICHHOAT"), "")
            res = RUN.process_commands(CODE, [E._mail(BOSS, f"KICHHOAT {CODE} {tok}")], now=E.NOW + timedelta(hours=2),
                                       ledger_dir=Path(out2["ledger_dir"]), keys=dict(fakes.FAKE_SECRET_KEYS),
                                       fake=True, worktree_ok=True, sleep=E._noop)
            h.check("P3 người duyệt toàn cục KICHHOAT bằng thư → kích hoạt", bool(tok) and res and res[0]["ok"],
                    str(res))
        # ---- hộp thư KHÔNG đọc được: lượt chạy trọn, chỉ phanh/giảm, cảnh báo P1 có Cc
        calls: list = []

        def broken(code: str, *, why: Any = None, **_k: Any):
            calls.append(code)
            if why is not None:
                why.append("SystemExit: token Gmail hết hạn (giả)")
            return None
        RUN.fetch_mail = broken
        with fakes.fake_root(control=_control()) as fr:
            client = _world(fr)
            box.sent.clear()
            out = RUN.cycle(CODE, now=E.NOW, client=client, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
            run = out.get("run")
            ups = [a for a in (run.actions if run else []) if a.direction != M.Direction.DOWN
                   and a.state in M.APPLIED_STATES]
            downs = [a for a in (run.actions if run else []) if a.direction == M.Direction.DOWN
                     and a.state == M.ActionState.EXECUTED]
            g = (run.facts.integrity or {}).get("mailbox") if run else None
            h.check("P5 hộp thư hỏng → lượt KHÔNG dừng ngang: có kết quả + báo cáo ngày", calls == [CODE] and run is not None
                    and bool(out.get("report")) and "token Gmail hết hạn" in str(out.get("mail_note")),
                    str(out.get("mail_note")))
            h.check("P5 hộp thư hỏng → cổng 'mailbox' trượt, KHÔNG lệnh tăng nào được áp, phanh/giảm vẫn chạy",
                    isinstance(g, dict) and not g.get("ok") and not run.facts.integrity_ok and not ups and bool(downs),
                    f"{g} ups={[(a.rule_id.value, a.state.value) for a in ups]} downs={len(downs)}")
            al = [a for a in run.alerts if a.get("kind") == "HOP_THU"]
            h.check("P5 cảnh báo P1 HOP_THU khẩn (một, không lặp DU_LIEU cho cổng mailbox)",
                    len(al) == 1 and al[0].get("urgent") and not any(
                        a.get("kind") == "DU_LIEU" and "'mailbox'" in str(a.get("text")) for a in run.alerts),
                    str([a.get("kind") for a in run.alerts]))
            am = [m for m in box.sent if "CANH-BAO" in m["subject"]]
            h.check("P5 thư [ASA-CANH-BAO] hộp thư: To = recipients.to, Cc gồm always_cc",
                    am and "hộp thư bot" in am[0]["subject"] and _addrs(am[0]["to"]) == {UA, LEAD}
                    and BOSS in _addrs(am[0]["cc"]), str([(m["subject"], m["to"], m["cc"]) for m in am]))
    finally:
        RUN.send_mail, RUN.fetch_mail = saved_send, saved_fetch


# ----------------------------------------------------------------------------------------------- P7–P10 (rà soát 12/11)
def _world_with(fr: Any, approvers: dict) -> Any:
    """Như _world nhưng danh bạ runner do bên gọi đưa — ghi TRƯỚC khi kích hoạt (danh bạ nằm trong mã băm người duyệt)."""
    E = _E()
    _setup(fr)
    fr.write_json(fr.secrets_dir() / M.APPROVERS_FILE, approvers)
    E._prep(fr)
    E._activate(fr, E.NOW)
    from asa_autopilot.fake_client import FakeAsaClient
    from asa_autopilot import run as RUN
    return FakeAsaClient.from_facts(RUN.build_run(CODE, now=E.NOW).facts)


def _t_code_mails(h: Any) -> None:
    """P7 (ASA-2/S1): thư mang mã TIEPTUC/KICHHOAT chỉ tới người được dùng mã; nhận lệnh đòi CẢ bậc danh bạ runner LẪN
    có tên trong control.approvers hiệu lực. P8 (S5): thư KICHHOAT so người với ảnh chụp trên dòng ACTIVATE.
    P9 (CFG-4): chìa ghi chưa đạt → giữ thư KICHHOAT (TIEPTUC vẫn đi) + ghi chú báo cáo. P10 (S7 → D6 14/11/2026):
    hộp bot trùng hộp người duyệt → cảnh báo P2, không chặn."""
    from asa_autopilot import paths, run as RUN
    from asa_autopilot.core import ledger as L
    import asa_update as W
    E = _E()
    box = fakes.FakeMailbox()
    saved_send, saved_fetch = RUN.send_mail, RUN.fetch_mail
    RUN.send_mail = box
    RUN.fetch_mail = lambda code, **_k: []
    keys = dict(fakes.FAKE_SECRET_KEYS)

    def cmd(mail: Any, at: Any) -> list:
        return RUN.process_commands(CODE, [mail], now=at, ledger_dir=paths.ledger_dir(CODE), keys=keys, fake=True,
                                    worktree_ok=True, sleep=E._noop)

    def state(at: Any) -> Any:
        return L.derive_state(L.read(paths.ledger_dir(CODE)), now=at)

    def cyc(client: Any, at: Any) -> dict:
        box.sent.clear()
        return RUN.cycle(CODE, now=at, client=client, sleep=E._noop, worktree_ok=True, pull=False, report=False,
                         force=True, slot=M.Slot.AFTERNOON)
    try:
        # ---- P7: danh bạ runner RỘNG hơn control: ZzCmo OWNER/ALL trong danh bạ nhưng không có trong control.approvers
        wide = _approvers()
        wide["approvers"]["ZzCmo"].update({"tier": "OWNER", "products": ["ALL"]})
        with fakes.fake_root(control=_control()) as fr:
            client = _world_with(fr, wide)
            t0 = E.NOW
            r = cmd(E._mail(LEAD, f"DUNG {CODE}"), t0)
            h.check("P7 tiền đề: DUNG từ leader → sản phẩm dừng", r and r[0]["ok"] and state(t0).killed, str(r))
            out = cyc(client, t0 + timedelta(hours=1))
            tm = [m for m in box.sent if "TIEPTUC" in m["subject"]]
            h.check("P7 thư cấp mã TIEPTUC: To = leader (giữ vị trí To của recipients), Cc = owner + người duyệt toàn "
                    "cục; UA/CMO (không có quyền chạy tiếp) KHÔNG nhận mã",
                    len(tm) == 1 and _addrs(tm[0]["to"]) == {LEAD} and _addrs(tm[0]["cc"]) == {OWNER, BOSS}
                    and not ({UA, CMO} & (_addrs(tm[0]["to"]) | _addrs(tm[0]["cc"]))),
                    str([(m["subject"], m["to"], m["cc"]) for m in box.sent]))
            tok = next((c["token"] for c in out.get("command_mails") or [] if c["verb"] == "TIEPTUC"), "")
            r = cmd(E._mail(CMO, f"TIEPTUC {CODE} {tok}"), t0 + timedelta(hours=2))
            h.check("P7 TIEPTUC từ người chỉ có bậc trong DANH BẠ runner (không có trong control.approvers) → từ chối, "
                    "sản phẩm vẫn DỪNG", bool(tok) and r and not r[0]["ok"] and "control.approvers" in r[0]["detail"]
                    and state(t0 + timedelta(hours=2)).killed, str(r))
            r = cmd(E._mail(LEAD, f"TIEPTUC {CODE} {tok}"), t0 + timedelta(hours=3))
            h.check("P7 cùng mã đó (chưa bị tiêu bởi lần từ chối) — leader của control TIEPTUC → chạy tiếp",
                    r and r[0]["ok"] and not state(t0 + timedelta(hours=3)).killed, str(r))
            # KICHHOAT: đổi super_approvers (khoá người duyệt — D5) → SHADOW → thư KICHHOAT; người OWNER chỉ trong danh
            # bạ không kích hoạt được
            fr.write_core_settings(fakes.sample_core_settings(approval_people={"super_approvers": ["ZzBoss", "ZzOwner"],
                                                                               "always_cc": ["ZzBoss", "ZzCmo"]}))
            out = cyc(client, t0 + timedelta(hours=4))
            ktok = next((c["token"] for c in out.get("command_mails") or [] if c["verb"] == "KICHHOAT"), "")
            r = cmd(E._mail(CMO, f"KICHHOAT {CODE} {ktok}"), t0 + timedelta(hours=5))
            h.check("P7 KICHHOAT từ người OWNER/ALL trong danh bạ nhưng không phải owner của control → từ chối, chưa "
                    "kích hoạt", bool(ktok) and r and not r[0]["ok"] and "control.approvers" in r[0]["detail"]
                    and "owner" in r[0]["detail"], str(r))
            r = cmd(E._mail(OWNER, f"KICHHOAT {CODE} {ktok}"), t0 + timedelta(hours=6))
            act = (state(t0 + timedelta(hours=6)).activations or [{}])[-1]
            h.check("P7 owner của control KICHHOAT cùng mã → kích hoạt; P8 dòng ACTIVATE lưu ảnh chụp người (chỉ handle)",
                    r and r[0]["ok"] and act.get("people", {}).get("always_cc") == ["ZzBoss", "ZzCmo"]
                    and act["people"].get("owner") == ["ZzBoss", "ZzOwner"], f"{r} {act.get('people')}")
            # ---- P8: đổi người lần nữa → thư KICHHOAT nói rõ thêm/bớt so với ảnh chụp
            fr.write_core_settings(fakes.sample_core_settings(approval_people={"super_approvers": ["ZzBoss"],
                                                                               "always_cc": ["ZzBoss"]}))
            out = cyc(client, t0 + timedelta(hours=7))
            kh = [m for m in box.sent if "KICH-HOAT" in m["subject"]]
            h.check("P8 thư KICHHOAT: 'Luôn nhận Cc …: bớt ZzCmo' so với lần kích hoạt trước",
                    len(kh) == 1 and "Luôn nhận Cc (approval_people.always_cc): bớt ZzCmo" in kh[0]["text"],
                    kh[0]["text"][:1500] if kh else str(box.subjects()))

        # ---- P9 (CFG-4): chìa ghi không thấy org → không cấp/gửi mã KICHHOAT, có ghi chú; chìa đạt → cấp như cũ
        with fakes.fake_root(control=_control()) as fr:
            client = _world(fr)
            fr.write_core_settings(fakes.sample_core_settings(approval_people={"super_approvers": ["ZzBoss", "ZzOwner"],
                                                                               "always_cc": ["ZzBoss", "ZzCmo"]}))
            calls: list = []

            def unseen() -> None:
                calls.append(1)
                raise W.KeyOrgUnseen(f"GET /acls (v5): chìa asa-write-credentials.json không thấy org {fakes.FAKE_ORG}")
            client.verify_org_access = unseen
            out = cyc(client, E.NOW + timedelta(hours=1))
            notes = [a for a in out["run"].alerts if a.get("kind") == "CHO_CHIA_GHI"]
            h.check("P9 SHADOW cần KICHHOAT + chìa ghi KHÔNG thấy org → không thư KICHHOAT, không mã nào cấp/ghi sổ",
                    out["run"].bundle.mode == M.Mode.SHADOW and not [m for m in box.sent if "KICH-HOAT" in m["subject"]]
                    and not out.get("command_mails") and calls
                    and not any(ln.get("kind") == "KICHHOAT" for ln in L.read(paths.ledger_dir(CODE))),
                    str((box.subjects(), out.get("command_mails"))))
            h.check("P9 ghi chú (không khẩn) vào báo cáo ngày: vì sao chưa có thư kích hoạt + lý do chìa",
                    len(notes) == 1 and not notes[0].get("urgent")
                    and "không thấy org" in notes[0]["text"] and out.get("kichhoat_held")
                    and any(a.get("kind") == "CHO_CHIA_GHI" for a in (out.get("summary") or {}).get("alerts") or []),
                    str(notes))
            client.verify_org_access = lambda: None
            out = cyc(client, E.NOW + timedelta(hours=2))
            h.check("P9 chìa đạt → thư KICHHOAT cấp như cũ, không còn ghi chú giữ thư",
                    [c["verb"] for c in out.get("command_mails") or []] == ["KICHHOAT"] and not out.get("kichhoat_held")
                    and len([m for m in box.sent if "KICH-HOAT" in m["subject"]]) == 1, str(out.get("command_mails")))
            client.verify_org_access = unseen
            r = cmd(E._mail(LEAD, f"DUNG {CODE}"), E.NOW + timedelta(hours=3))
            out = cyc(client, E.NOW + timedelta(hours=4))
            h.check("P9 chìa hỏng KHÔNG giữ thư TIEPTUC (gỡ dừng không cần chìa ghi)",
                    "TIEPTUC" in [c["verb"] for c in out.get("command_mails") or []], str(out.get("command_mails")))
            sd = fr.secrets_dir()
            h.check("P9 kichhoat_key_hold (runner, không tiêm client): thiếu file chìa → giữ, nêu tên file cần cấp",
                    "Thiếu chìa API ghi" in (RUN.kichhoat_key_hold(CODE) or ""), str(RUN.kichhoat_key_hold(CODE)))
            (sd / M.WRITE_CREDENTIALS_FILE).write_text("{}", encoding="utf-8")
            try:
                bad = RUN.kichhoat_key_hold(CODE, client_factory=lambda c, o: SimpleNamespace(
                    verify_org_access=unseen, profile="v5"))
                ok = RUN.kichhoat_key_hold(CODE, client_factory=lambda c, o: SimpleNamespace(
                    verify_org_access=lambda: None, profile="v5"))

                def boom(c, o):
                    raise W.ApiError(503, "tạm lỗi")
                err = RUN.kichhoat_key_hold(CODE, client_factory=boom)
                h.check("P9 kichhoat_key_hold: chìa không thấy org → giữ; không kiểm được → giữ (fail-closed); thấy org "
                        "→ None", "KHÔNG thấy org" in (bad or "") and "Không kiểm được" in (err or "") and ok is None,
                        f"{bad} | {err} | {ok}")
                h.check("P9 kichhoat_key_hold: client giả khai is_fake (không phép kiểm) → None; lớp bọc không phải giả "
                        "→ giữ", RUN.kichhoat_key_hold(CODE, client=fakes_client()) is None
                        and RUN.kichhoat_key_hold(CODE, client=SimpleNamespace(is_fake=False)) is not None)
            finally:
                (sd / M.WRITE_CREDENTIALS_FILE).unlink()

        # ---- P10 (S7): hộp thư bot trùng hộp thư người duyệt
        clash = _approvers()
        clash["approvers"]["ZzOwner"]["emails"] = [OWNER, fakes.FAKE_MAILBOX.upper()]
        h.check("P10 bot_approver_conflict: so ĐỊA CHỈ hộp bot (không phân biệt hoa thường) với email danh bạ",
                _conflict_in_root(clash) == "ZzOwner" and _conflict_in_root(_approvers()) is None)
        with fakes.fake_root(control=_control()) as fr:
            client = _world_with(fr, clash)
            box.sent.clear()
            out = RUN.cycle(CODE, now=E.NOW, client=client, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
            run = out.get("run")
            ups = [a for a in (run.actions if run else []) if a.direction != M.Direction.DOWN
                   and a.state in M.APPLIED_STATES]
            downs = [a for a in (run.actions if run else []) if a.direction == M.Direction.DOWN
                     and a.state == M.ActionState.EXECUTED]
            al = [a for a in (run.alerts if run else []) if a.get("kind") == "HOP_THU_TRUNG"]
            am = [m for m in box.sent if "CANH-BAO" in m["subject"]]
            rep = [m for m in box.sent if not m["subject"].startswith("[")]
            h.check("P10 (D6, 14/11/2026) hộp bot trùng hộp người duyệt → cảnh báo P2 HOP_THU_TRUNG (không khẩn) nêu tên "
                    "người, nằm trong báo cáo ngày; KHÔNG thư [ASA-CANH-BAO] riêng",
                    len(al) == 1 and not al[0].get("urgent") and al[0].get("priority") == "P2"
                    and "ZzOwner" in al[0]["text"] and out.get("bot_conflict") and not am and rep
                    and "ZzOwner" in rep[0]["text"], str([(a.get("kind"), a.get("urgent")) for a in
                                                         (run.alerts if run else [])]))
            g = (run.facts.integrity or {}).get("mailbox") if run else None
            h.check("P10 → KHÔNG chặn (D6): cổng 'mailbox' không trượt, lượt chạy bình thường (lệnh tăng vẫn áp)",
                    g is None and bool(ups) and bool(downs),
                    f"{g} ups={[(a.rule_id.value, a.state.value) for a in ups]} downs={len(downs)}")
    finally:
        RUN.send_mail, RUN.fetch_mail = saved_send, saved_fetch


def fakes_client() -> Any:
    from asa_autopilot.fake_client import FakeAsaClient
    return FakeAsaClient()


def _conflict_in_root(approvers: dict) -> Any:
    from asa_autopilot import run as RUN
    with fakes.fake_root(control=_control()):
        return RUN.bot_approver_conflict(CODE, approvers)


# ----------------------------------------------------------------------------------------------- P6
def _t_preflight(h: Any) -> None:
    from asa_autopilot import run as RUN
    with fakes.fake_root(control=_control()) as fr:
        _setup(fr, runner_here=False)
        good = lambda label: "bot@example.test"  # noqa: E731
        ok, miss = RUN.people_preflight(CODE, runner=False, approvers=_approvers(), address_of=good)
        h.check("P6 đủ: mọi handle có email, người duyệt toàn cục OWNER/ALL, hộp bot riêng → không thiếu gì",
                miss == [] and any("không phải hộp thư của người duyệt" in s for s in ok)
                and any("ZzBoss" in s for s in ok), str(miss))
        fr.write_control(_control(recipients={"to": ["ZzUaa", "ZzLead"], "cc": ["ZzCmo"]}))
        _ok, miss = RUN.people_preflight(CODE, runner=False, approvers=_approvers(), address_of=good)
        h.check("P6 handle gõ sai (ZzUaa) → THIẾU, nêu chỗ khai", any("ZzUaa" in s and "recipients.to" in s for s in miss),
                str(miss))
        fr.write_control(_control())
        appr = _approvers()
        appr["approvers"]["ZzBoss"].update({"tier": "LEADER", "products": [CODE]})
        _ok, miss = RUN.people_preflight(CODE, runner=False, approvers=appr, address_of=good)
        h.check("P6 người duyệt toàn cục chỉ LEADER trong danh bạ runner → THIẾU (không duyệt được mọi thứ qua thư)",
                any("ZzBoss" in s and "OWNER" in s for s in miss), str(miss))
        _ok, miss = RUN.people_preflight(CODE, runner=False, approvers=_approvers(), address_of=lambda label: BOSS)
        h.check("P6 hộp thư bot là hộp thư của người duyệt → THIẾU", any("ZzBoss" in s and "hộp thư của người duyệt"
                                                                          in s for s in miss), str(miss))

        def dead(label: str) -> str:
            raise SystemExit("token hết hạn")
        _ok, miss = RUN.people_preflight(CODE, runner=False, approvers=_approvers(), address_of=dead)
        h.check("P6 không tra được địa chỉ hộp bot → THIẾU kèm lý do", any("token hết hạn" in s for s in miss), str(miss))
        import registry
        proj = json.loads((fr.root / "config" / "projects.json").read_text(encoding="utf-8"))
        proj["projects"][CODE]["asa_autopilot_mailbox"] = "personal"
        fr.write_json(fr.root / "config" / "projects.json", proj)
        registry._load.cache_clear()
        _ok, miss = RUN.people_preflight(CODE, runner=False, approvers=_approvers())
        h.check("P6 nhãn 'personal' làm hộp thư bot → THIẾU", any("personal" in s for s in miss), str(miss))
        registry._load.cache_clear()
    from asa_autopilot import config
    pol = json.loads((fakes.REAL_ROOT / "config" / M.POLICY_FILE).read_text(encoding="utf-8"))
    doms = pol["global"].get("company_domains") or []
    h.check("P6 policy thật: company_domains đã khai (lệnh thư không còn bị từ chối hết)",
            bool(doms) and all("@" not in d and "." in d for d in doms), str(doms))
    h.check("P6 engine không chứa tên người duyệt thật (tên chỉ nằm trong config)",
            not any(n in Path(config.__file__).read_text(encoding="utf-8")
                    + Path(RUN.__file__).read_text(encoding="utf-8") for n in _real_people()))


def _real_people() -> list[str]:
    """Handle THẬT khai ở config/autopilot_core.json (đọc lúc chạy — selftest không ghi tên người)."""
    try:
        raw = json.loads((fakes.REAL_ROOT / "config" / "autopilot_core.json").read_text(encoding="utf-8"))
        ap = raw.get("approval_people") or {}
        return sorted({h for k in ("super_approvers", "always_cc") for h in (ap.get(k) or []) if isinstance(h, str)})
    except Exception:  # noqa: BLE001
        return []


def checks(h: Any, tmp: Path) -> None:
    for fn in (_t_hash_merge, _t_recipients, _t_cc_choke, _t_cycle, _t_code_mails, _t_preflight):
        try:
            fn(h)
        except Exception:  # noqa: BLE001
            import traceback
            h.check(f"people.{fn.__name__} không ném lỗi", False, traceback.format_exc()[-1500:])
