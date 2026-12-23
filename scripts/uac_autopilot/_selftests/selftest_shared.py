"""Selftest nhóm shared — UAC Autopilot trên lõi DÙNG CHUNG scripts/autopilot_core/ (sản phẩm giả ZZ, offline).

S1a không còn runner cố định (D3 14/11/2026): runner host/user — ở policy riêng hay file chung — bị bỏ, không vào mã
    băm; file chung hỏng → policy nạp được nhưng DỪNG (kill_switch, fail-closed).
S1b dừng chung + ngữ pháp DUNG theo network: kill_networks [GG] dừng UAC (không đổi mã băm policy), [ASA] thì không;
    thư "DUNG ZZ ASA" không ghi KILL (P3 OTHER_NETWORK), "DUNG ZZ GG" / "DUNG ZZ" ghi KILL; DUYET mã AS-… và
    TIEPTUC trên luồng [ASA-…] bị bỏ im lặng; thư biên nhận máy-đọc không thành thư lệnh.
S1c bản xuất sổ mang phong bì chung (export_schema, network=GG) và khung nhìn chung đọc được.
S2  khoá KÉO chung: đang bị engine khác giữ → mọi lệnh kéo của lượt coi như hỏng + ghi khoảng trống.
S3  biên nhận QUALITY gửi tới chính hộp thư bot (hộp thư giả); máy không phải runner không gửi.
engine_sha tính file của lõi chung.
"""
from __future__ import annotations

import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

AS_OF = date(2026, 11, 4)
NOW = datetime(2026, 11, 4, 3, 30, tzinfo=timezone.utc)
LEAD1 = f"lead1@{fakes.FAKE_DOMAIN}"


def _E():
    from uac_autopilot._selftests import selftest_e2e as E
    return E


def _R():
    from uac_autopilot import run as R
    return R


def _core_file(fr, data) -> Path:
    p = Path(fr.root) / "config" / "autopilot_core.json"
    p.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
    return p


def _good(**kw):
    d = {"kill_switch": False, "kill_networks": [],
         "runner": {"host": "CORE-HOST", "user": "corerunner", "worktree": "", "secrets_root": ".secrets",
                    "schedule_tz": "Asia/Ho_Chi_Minh"}}
    d.update(kw)
    return d


def _t_settings(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    with fakes.fake_root(tmp / "s1a", control_mode="SHADOW") as fr:
        base = C.load_policy(fakes.FAKE_CODE)
        h.check("S1a không có file chung (gốc giả) → runner cũ khai trong policy riêng bị BỎ (không băm danh tính máy)",
                "runner_host" not in base.global_ and "runner_user" not in base.global_)
        p = _core_file(fr, _good())
        pol = C.load_policy(fakes.FAKE_CODE)
        h.check("S1a file chung còn runner host/user cũ → không nạp vào policy",
                "runner_host" not in pol.global_ and "runner_user" not in pol.global_, str(sorted(pol.global_)))
        other = _good()
        other["runner"].update(host="MAY-KHAC", user="nguoi-khac")
        _core_file(fr, other)
        h.check("S1a đổi host/user trong file chung KHÔNG đổi mã băm policy (mọi máy cùng mã)",
                C.load_policy(fakes.FAKE_CODE).sha == pol.sha)
        _core_file(fr, _good(kill_networks=["GG"]))
        k = C.load_policy(fakes.FAKE_CODE)
        h.check("S1b kill_networks [GG] → UAC dừng (kill_switch hiệu lực), mã băm policy KHÔNG đổi",
                k.global_["kill_switch"] is True and k.sha == pol.sha and "kill_networks" in
                str(k.global_.get("kill_reason_core")), f"{k.sha[:8]} vs {pol.sha[:8]}")
        ctx = C.product_ctx(fakes.FAKE_CODE)
        ctl = C.load_control(fakes.FAKE_CODE, ctx)
        ks = C.kill_state(fakes.FAKE_CODE, ctl, k, T.LedgerState(product=fakes.FAKE_CODE))
        h.check("S1b kill_state nêu đúng nguồn dừng chung", ks.active and "autopilot_core" in ks.reason, ks.reason)
        _core_file(fr, _good(kill_networks=["ASA"]))
        h.check("S1b kill_networks [ASA] → UAC KHÔNG dừng", C.load_policy(fakes.FAKE_CODE).global_["kill_switch"] is False)
        _core_file(fr, _good(kill_switch=True))
        h.check("S1b kill_switch chung → UAC dừng", C.load_policy(fakes.FAKE_CODE).global_["kill_switch"] is True)
        _core_file(fr, "{hỏng")
        broken = C.load_policy(fakes.FAKE_CODE)
        h.check("S1a file chung hỏng → policy nạp được nhưng DỪNG (kill_switch, fail-closed)",
                broken.global_["kill_switch"] is True and "hỏng" in str(broken.global_.get("kill_reason_core")),
                str(broken.global_.get("kill_reason_core")))
        p.unlink()
    files = {f.relative_to(_SCRIPTS).as_posix() for f in C.engine_files()}
    h.check("engine_sha tính file lõi chung (mã kiểm toán: sửa lõi → ENGINE_UPDATE, không về SHADOW — D5)",
            {"autopilot_core/networks.py", "autopilot_core/schedule.py", "autopilot_core/settings.py"} <= files
            and "autopilot_core/selftest.py" not in files, str(sorted(files)[:5]))
    h.check("engine_sha tính lib/overhead.py (chi phí chung → k_m của value_guard)", "lib/overhead.py" in files)
    h.check("engine_sha tính google_ads_creds.py (writer ghép chìa hai lớp qua đây)", "google_ads_creds.py" in files)


def _t_grammar(h: Harness) -> None:
    from uac_autopilot import approvals as A
    cmds, notes = A.parse_commands_detailed("DUNG ZZ ASA\nDUNG ZZ GG\nDUNG ZZ\nDUNG ALL ASA\nDUNG HOAN ZZ GG")
    h.check("S1b UAC đọc DUNG theo network",
            [(c.verb.value, c.target, c.network) for c in cmds] == [("DUNG", "ZZ", "ASA"), ("DUNG", "ZZ", "GG"),
                                                                   ("DUNG", "ZZ", None), ("DUNG", "ALL", "ASA"),
                                                                   ("DUNG_HOAN", "ZZ", "GG")] and not notes,
            f"{[(c.verb.value, c.target, c.network) for c in cmds]} {notes}")
    cmds, notes = A.parse_commands_detailed("DUYET AS-ZZ-20261104-01 ABCDEFGHJK\nTUCHOI AS-ZZ-20261104-01 cao")
    h.check("S1d lệnh mã AS-… (ASA) → UAC bỏ IM LẶNG (không cảnh báo sai cú pháp)", cmds == [] and notes == [],
            f"{cmds} {notes}")
    cmds, notes = A.parse_commands_detailed("DUNG ZZ vi CPI cao")
    h.check("S1b không có sổ mã: chữ thừa sau mã → sai cú pháp (cảnh báo), không thành lệnh",
            cmds == [] and len(notes) == 1)
    cmds, notes = A.parse_commands_detailed("Dừng ZZ vì CPI cao nhé\nDUNG HOAN ZZ vi cao", codes={fakes.FAKE_CODE, "YY"})
    h.check("S1e có sổ mã: DUNG <mã> + chữ thừa → DỪNG (giống ASA); DUNG HOAN + chữ thừa vẫn sai cú pháp",
            [(c.verb.value, c.target, c.network) for c in cmds] == [("DUNG", fakes.FAKE_CODE, None)] and len(notes) == 1,
            f"{[(c.verb.value, c.target, c.network) for c in cmds]} {notes}")
    _t_parity(h)


def _t_parity(h: Harness) -> None:
    """F1/F2/F5/F7: UAC (approvals) và ASA (autopilot_core.commands) đọc lệnh DỪNG giống hệt nhau."""
    from autopilot_core import commands as CC
    from uac_autopilot import approvals as A
    codes = {fakes.FAKE_CODE, "YY"}

    def uac(body: str, cs: Any = codes) -> list:
        return [(c.target, c.network) for c in A.parse_commands_detailed(body, codes=cs)[0]
                if c.verb.value.startswith("DUNG")]

    def asa(body: str, cs: Any = codes) -> list:
        return [(c.args[0], c.network) for c in CC.parse_commands(body, known_codes=cs) if c.verb.startswith("DUNG")]

    z = fakes.FAKE_CODE
    for body, want in ((f"Chào anh,\nDUNG {z}", [(z, None)]), (f"Anh ơi dừng gấp\nDUNG {z}", [(z, None)]),
                       (f"- DUNG {z}", [(z, None)]), (f"1. DUNG {z}", [(z, None)]), (f"**DUNG {z}**", [(z, None)]),
                       (f"DUNG: {z}", [(z, None)]), ("Dừng GG", [("ALL", "GG")]), ("dung gg", [("ALL", "GG")]),
                       ("DỪNG GG", [("ALL", "GG")]), ("dung asa", [("ALL", "ASA")]), ("Dừng lại giúp mình nhé", []),
                       ("Dừng UAC iOS", []),
                       # vòng 3: ký tự bao/nhấn/ẩn quanh lệnh dừng — ASA đọc, UAC trước đây bỏ qua
                       (f"(Dừng {z})", [(z, None)]), ("[DUNG ALL]", [("ALL", None)]),
                       (f"1. (Dừng {z})", [(z, None)]), ("> [dừng all]", [("ALL", None)]),
                       (f"Dừng ​{z}", [(z, None)]), (f"Dừng **{z}**", [(z, None)]),
                       (f"Dừng** hoàn {z}", [(z, None)])):
        u, a = uac(body), asa(body)
        h.check(f"S1d hai engine đọc DUNG như nhau: {body!r} → {want}", u == want and a == want, f"UAC {u} ASA {a}")
    many = "\n".join(f"DUYET GA-{z}-20261110-0{i} ABCDEFGHJK" for i in range(1, 6)) + f"\nDUNG {z}"
    cmds, notes = A.parse_commands_detailed(many, codes=codes)
    h.check("F5 5 dòng DUYET + DUNG cuối thư → UAC vẫn đọc DUNG (không tính vào trần), không ghi chú 'quá 5 lệnh'",
            [c.verb.value for c in cmds] == ["DUYET"] * 5 + ["DUNG"] and not notes, f"{cmds} {notes}")
    six = "\n".join(f"DUYET GA-{z}-20261110-0{i} ABCDEFGHJK" for i in range(1, 7)) + f"\nDUNG {z}"
    cmds, notes = A.parse_commands_detailed(six, codes=codes)
    h.check("F5 6 DUYET + DUNG → 5 DUYET + DUNG + một ghi chú quá trần",
            [c.verb.value for c in cmds] == ["DUYET"] * 5 + ["DUNG"] and len(notes) == 1, f"{notes}")
    h.check("F5 ASA: cùng thư → DUNG vẫn được đọc", asa(six) == [(z, None)], str(asa(six)))
    h.check("F7 mã thật trùng tên network ('GG' có trong sổ) → 'DUNG GG' là MÃ ở cả hai engine",
            uac("DUNG GG", codes | {"GG"}) == [("GG", None)] and asa("DUNG GG", codes | {"GG"}) == [("GG", None)],
            f"{uac('DUNG GG', codes | {'GG'})} {asa('DUNG GG', codes | {'GG'})}")


def _t_inbox(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "s1d", control_mode="SHADOW") as fr:
        E._scenario(fr, AS_OF)
        box = fakes.FakeMailbox()
        box.add_reply(from_addr=LEAD1, text="DUNG ZZ ASA", thread_id="t-x", subject="Re: [ASA-CANH-BAO] Zeta",
                      received_at=NOW - timedelta(minutes=5))
        box.add_reply(from_addr=LEAD1, text="TIEPTUC ZZ ABCDEFGHJK", thread_id="t-y",
                      subject="Re: [ASA-TIEPTUC] Zeta (ZZ)", received_at=NOW - timedelta(minutes=4))
        box.add_reply(from_addr=fakes.FAKE_BOT, text="Biên nhận", thread_id="t-z",
                      subject="[AUTOPILOT-NHIP] ZZ GG QUALITY 2026-11-04", received_at=NOW - timedelta(minutes=3))
        sess = E._session(T.RunSlot.POLL, NOW)
        R.read_inbox(sess, box)
        ev = [(x.get("event"), (x.get("detail") or {}).get("code")) for x in sess.lines]
        h.check("S1b DUNG ZZ ASA: UAC KHÔNG ghi KILL, ghi P3 OTHER_NETWORK", ("KILL", None) not in ev
                and not any(e == "KILL" for e, _ in ev) and ("ALERT", "OTHER_NETWORK") in ev, str(ev))
        h.check("S1d TIEPTUC trên luồng [ASA-…]: UAC không kiểm mã (không TOKEN_INVALID / NOT_KILLED)",
                not any(c in ("TOKEN_INVALID", "NOT_KILLED", "TOKEN_MISSING") for _, c in ev), str(ev))
        h.check("S3 thư biên nhận máy-đọc không thành thư lệnh (không MAIL_NO_COMMAND / SENDER_REJECTED)",
                not any(c in ("MAIL_NO_COMMAND", "SENDER_REJECTED") for _, c in ev), str(ev))
        h.check("S1b chưa dừng sau DUNG ZZ ASA", not sess.ledger.kill.active)
        box.add_reply(from_addr=LEAD1, text="DUNG ZZ GG", thread_id="t-w", subject="Re: [UAC-DUYET] ZZ",
                      received_at=NOW - timedelta(minutes=1))
        s2 = E._session(T.RunSlot.POLL, NOW + timedelta(minutes=1))
        R.read_inbox(s2, box)
        kills = [x for x in s2.lines if x.get("event") == "KILL"]
        h.check("S1b DUNG ZZ GG: UAC ghi KILL", len(kills) == 1 and "DUNG ZZ" in str(kills[0].get("note")),
                str(kills))
    with fakes.fake_root(tmp / "s1d2", control_mode="SHADOW") as fr:
        E._scenario(fr, AS_OF)
        box = fakes.FakeMailbox()
        box.add_reply(from_addr=LEAD1, text="DUNG ZZ", thread_id="t-a", subject="Re: [ASA-CANH-BAO] Zeta",
                      received_at=NOW - timedelta(minutes=2))
        sess = E._session(T.RunSlot.POLL, NOW)
        R.read_inbox(sess, box)
        h.check("S1b DUNG ZZ (không network) trên luồng ASA vẫn dừng UAC (dừng mọi network)",
                any(x.get("event") == "KILL" for x in sess.lines))
    # S4 biên nhận chặt (cùng phép thử với ASA): chỉ thư MỞ ĐẦU bằng [AUTOPILOT-NHIP] gửi TỪ hộp thư bot mới bị bỏ qua;
    # người trả lời 'Re: [AUTOPILOT-NHIP] …' hoặc người mang đúng tiêu đề biên nhận → DUNG vẫn được đọc
    for i, (label, subj) in enumerate((("người trả lời 'Re: [AUTOPILOT-NHIP] …'", "Re: [AUTOPILOT-NHIP] ZZ GG QUALITY 2026-11-04"),
                                       ("người mang đúng tiêu đề biên nhận", "[AUTOPILOT-NHIP] ZZ GG QUALITY 2026-11-04"))):
        with fakes.fake_root(tmp / f"s4-{i}", control_mode="SHADOW") as fr:
            E._scenario(fr, AS_OF)
            box = fakes.FakeMailbox()
            box.add_reply(from_addr=LEAD1, text="DUNG ZZ", thread_id=f"t-r{i}", subject=subj,
                          received_at=NOW - timedelta(minutes=2))
            sess = E._session(T.RunSlot.POLL, NOW)
            R.read_inbox(sess, box)
            h.check(f"S4 {label} + DUNG ZZ → UAC ghi KILL (không bị coi là biên nhận)",
                    any(x.get("event") == "KILL" for x in sess.lines),
                    str([(x.get("event"), (x.get("detail") or {}).get("code")) for x in sess.lines]))


def _t_pull_lock_receipt(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from autopilot_core import runner as CR
    from uac_autopilot import config as C
    with fakes.fake_root(tmp / "s2", control_mode="SHADOW") as fr:
        E._scenario(fr, AS_OF)
        sess = E._session(T.RunSlot.MAIN, NOW)
        calls: list = []

        def fake_run(cmd, **kw):
            calls.append(cmd)
            return type("CP", (), {"returncode": 0})()
        saved = CR.PULL_LOCK_TIMEOUT_S
        CR.PULL_LOCK_TIMEOUT_S = 0.2
        try:
            import threading
            held, release = threading.Event(), threading.Event()

            def holder():
                with CR.pull_lock(C._registry().repo_root(), owner="ASA giả"):
                    held.set()
                    release.wait(10)
            th = threading.Thread(target=holder)
            th.start()
            held.wait(5)
            res = R.pull(sess, runner=fake_run)
            release.set()
            th.join(5)
            h.check("S2 khoá kéo chung đang bị engine khác giữ → không lệnh kéo nào chạy, tất cả coi như hỏng",
                    calls == [] and res["failed"] and not res["ok"]
                    and any("khoá kéo chung" in g["why"] for g in sess.data_gaps), str(res)[:200])
            sess2 = E._session(T.RunSlot.MAIN, NOW)
            res2 = R.pull(sess2, runner=fake_run)
            h.check("S2 khoá nhả → lượt kéo chạy bình thường", res2["ok"] and not res2["failed"] and calls,
                    str(res2)[:200])
        finally:
            CR.PULL_LOCK_TIMEOUT_S = saved
        box = fakes.FakeMailbox()
        q = E._session(T.RunSlot.QUALITY, NOW)
        sent = R.send_receipt(q, box, "QUALITY")
        subj = str(box.sent[0]["msg"]["Subject"]) if box.sent else ""
        from autopilot_core import receipts as RC
        h.check("S3 biên nhận QUALITY: một thư tới CHÍNH hộp thư bot, tiêu đề máy-đọc",
                sent and len(box.sent) == 1 and fakes.FAKE_BOT in str(box.sent[0]["msg"]["To"])
                and RC.parse(subj) == {"code": "ZZ", "network": "GG", "kind": "QUALITY", "day": "2026-11-04"}, subj)
        nr = E._session(T.RunSlot.QUALITY, NOW, is_runner=False)
        h.check("S3 máy không phải runner: không gửi biên nhận", R.send_receipt(nr, box, "QUALITY") is None
                and len(box.sent) == 1)


def _t_export(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from autopilot_core import export as CE
    from uac_autopilot import ledger
    with fakes.fake_root(tmp / "s1c", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        R.cycle(E._session(T.RunSlot.MAIN, NOW), client=E._client(), mailbox=fakes.FakeMailbox())
        p = ledger.export_sanitized(fakes.FAKE_CODE, "2026-11", key=fakes.FAKE_SECRET_KEYS["ledger"])
        rows = [json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]
        h.check("S1c bản xuất UAC: có dòng hành động, mỗi dòng mang phong bì chung (schema + network GG)",
                rows and all(r.get("export_schema") == CE.EXPORT_SCHEMA and r.get("network") == "GG" for r in rows),
                str(rows[:1])[:200])
        h.check("S1c tên file theo khuôn chung", CE.parse_file_name(p.name) == {
            "code": "ZZ", "area": "uac-autopilot", "period": "2026-11", "network": "GG"}, p.name)
        st: dict = {}
        got = list(CE.iter_export(p.parent, fakes.FAKE_CODE, "GG", st))
        views = [CE.normalize(r) for r in got if r.get("action_id")]
        h.check("S1c bộ đọc chung + khung nhìn chung đọc được bản xuất UAC",
                st["lines"] == len(rows) and views and all(v["network"] == "GG" and v["action_id"].startswith("GA-")
                                                           for v in views), str(st))


def _t_review_fixes(h: Harness, tmp: Path) -> None:
    """F4 hai hộp thư khác nhau → thông tin (D6, không SHADOW) · F6 công tắc dừng chung đọc lại ngay trước lệnh ghi ·
    F1 lời chào đầu thư không làm mất DUNG (đường đọc hộp thư thật của UAC)."""
    E, R = _E(), _R()
    import inspect
    import registry
    from uac_autopilot import executor as X
    with fakes.fake_root(tmp / "rf4", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        s0 = E._session(T.RunSlot.MAIN, NOW)
        h.check("F4 tiền đề: một hộp thư → APPROVE, không ghi chú xung đột",
                s0.mode is T.Mode.APPROVE and not s0.mailbox_conflict, s0.mode.value)
        pj = Path(fr.root) / "config" / "projects.json"
        proj = json.loads(pj.read_text(encoding="utf-8"))
        proj["projects"][fakes.FAKE_CODE].update({"asa_autopilot": True, "asa_autopilot_mailbox": "bot-asa@example.test"})
        pj.write_text(json.dumps(proj), encoding="utf-8")
        registry._load.cache_clear()
        s1 = E._session(T.RunSlot.MAIN, NOW)
        # D6 (nhiều máy, 14/11/2026): hai hộp khác nhau là THÔNG TIN (GG và ASA có thể do hai máy giữ) — không hạ SHADOW;
        # cảnh báo (không chặn) nằm ở preflight_warnings + ghi chú báo cáo
        h.check("F4 D6: UAC + ASA bật, hai hộp thư khác nhau → VẪN APPROVE, ghi chú + cảnh báo preflight (không chặn)",
                s1.mode is T.Mode.APPROVE and s1.mailbox_conflict and s1.mailbox_conflict in s1.notes
                and any("HAI hộp thư" in p for p in R.preflight_warnings(s1))
                and not any("HAI hộp thư" in p for p in R.preflight(s1)), f"{s1.mode.value} {s1.mailbox_conflict}")
        R.reload_ledger(s1)
        h.check("F4 D6: đọc lại sổ giữa lượt vẫn APPROVE (không SHADOW vì hộp thư)", s1.mode is T.Mode.APPROVE,
                s1.mode.value)
        proj["projects"][fakes.FAKE_CODE]["asa_autopilot_mailbox"] = fakes.FAKE_MAILBOX
        pj.write_text(json.dumps(proj), encoding="utf-8")
        registry._load.cache_clear()
        h.check("F4 khai chung một hộp → hết xung đột", E._session(T.RunSlot.MAIN, NOW).mode is T.Mode.APPROVE)
        # F6: công tắc chung đọc LẠI từ đĩa (không qua bản chụp policy của phiên)
        h.check("F6 không có / không bật công tắc chung → không dừng", X._core_kill_now() is None)
        _core_file(fr, _good(kill_networks=["GG"]))
        why = X._core_kill_now()
        h.check("F6 kill_networks [GG] bật giữa lượt → kiểm dừng cuối thấy ngay", bool(why) and "kill_networks" in why,
                str(why))
        _core_file(fr, _good(kill_networks=["ASA"]))
        h.check("F6 kill_networks [ASA] → không chặn UAC", X._core_kill_now() is None)
        _core_file(fr, "{hỏng")
        h.check("F6 file chung hỏng → coi như dừng", bool(X._core_kill_now()))
        (Path(fr.root) / "config" / "autopilot_core.json").unlink()
        src = inspect.getsource(X)
        pre = src[src.index("# kiểm dừng lần cuối ngay trước lệnh ghi"):src.index("# (5)–(6) một lệnh ghi")]
        h.check("F6 kiểm dừng cuối (ngay trước writer) gọi _core_kill_now", "_core_kill_now()" in pre)
    with fakes.fake_root(tmp / "rf1", control_mode="SHADOW") as fr:
        E._scenario(fr, AS_OF)
        box = fakes.FakeMailbox()
        box.add_reply(from_addr=LEAD1, text="Chào anh,\n1. DUNG ZZ\nCảm ơn", thread_id="t-g",
                      subject="Re: [UAC-DUYET] ZZ", received_at=NOW - timedelta(minutes=2))
        sess = E._session(T.RunSlot.POLL, NOW)
        R.read_inbox(sess, box)
        h.check("F1 'Chào anh,' + '1. DUNG ZZ' → UAC ghi KILL", any(x.get("event") == "KILL" for x in sess.lines))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("shared")
    with fakes.no_network():
        for name, fn in (("S1a/b", _t_settings), ("S1d", _t_inbox), ("S2/S3", _t_pull_lock_receipt),
                         ("S1c", _t_export), ("F1/F4/F6", _t_review_fixes)):
            h.guarded(f"{name} chạy hết", lambda fn=fn: fn(h, tmp))
        h.guarded("ngữ pháp chạy hết", lambda: _t_grammar(h))
    return h.result()


if __name__ == "__main__":
    import tempfile
    r = run(Path(tempfile.mkdtemp(prefix="uac_shared_")))
    for f in r.failures:
        print("✗", f)
    print(f"{r.passed}/{r.total}")
    sys.exit(0 if r.passed == r.total else 1)
