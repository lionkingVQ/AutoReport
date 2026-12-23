"""Selftest nhóm shared — ASA Autopilot trên lõi DÙNG CHUNG scripts/autopilot_core/ (sản phẩm giả ZZ, offline).

S1a (D3, 14/11/2026) có file chung → policy.global KHÔNG còn khối runner (quyền chạy = khoá sản phẩm) · S1b công tắc dừng chung (kill_networks ASA dừng
ASA, GG thì không) · thư "DUNG ZZ GG" không dừng ASA, "DUNG ZZ ASA" / "DUNG ZZ" dừng · lệnh mã GA-… và TIEPTUC trên luồng
[UAC-…] bị bỏ im lặng · S2 khoá kéo chung bị giữ → lượt kéo không chạy lệnh nào · S3 biên nhận QUALITY tới hộp thư bot.
"""
from __future__ import annotations

import json
import sys
import threading
from datetime import timedelta
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE


def _E():
    from asa_autopilot._selftests import selftest_e2e as E
    return E


def _core(fr, data) -> None:
    p = Path(fr.root) / "config" / "autopilot_core.json"
    p.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")


def _good(**kw):
    d = {"kill_switch": False, "kill_networks": [],
         "runner": {"secrets_root": ".secrets", "schedule_tz": "Asia/Ho_Chi_Minh"}}
    d.update(kw)
    return d


def _t_settings(h: Harness) -> None:
    from asa_autopilot import config, run as RUN
    with fakes.fake_root() as fr:
        h.check("S1a không có file chung → không runner (policy thật không còn khối runner)",
                not RUN.is_runner() and "runner" not in config.load_policy(CODE)["global"])
        _core(fr, _good())
        g = RUN.policy_global()
        h.check("S1a (D3) có file chung → policy.global không còn khối runner (quyền chạy = khoá sản phẩm, không "
                "danh tính máy)", "runner" not in g and "runner" not in config.load_policy(CODE)["global"], str(g)[:200])
        _core(fr, _good(runner={"host": "CORE-HOST", "user": "corerunner", "worktree": "", "secrets_root": ".secrets",
                                "schedule_tz": "Asia/Ho_Chi_Minh"}))
        g = RUN.policy_global()
        h.check("S1a file chung CŨ còn host/user → bỏ qua (không thành runner, không dừng)",
                "runner" not in g and g.get("kill_switch") is False, str(g)[:200])
        _core(fr, _good(kill_networks=["ASA"]))
        h.check("S1b kill_networks [ASA] → ASA dừng", config.load_policy(CODE)["global"]["kill_switch"] is True)
        _core(fr, _good(kill_networks=["GG"]))
        h.check("S1b kill_networks [GG] → ASA KHÔNG dừng", config.load_policy(CODE)["global"]["kill_switch"] is False)
        _core(fr, _good(kill_switch=True))
        b = config.load_bundle(CODE, now=_E().NOW)
        h.check("S1b kill_switch chung → bundle OFF", b.mode == M.Mode.OFF, b.mode.value)
        _core(fr, "{hỏng")
        g = RUN.policy_global()
        h.check("S1a file chung hỏng → không runner + đang dừng (fail-closed)",
                "runner" not in g and g["kill_switch"] is True)
        (Path(fr.root) / "config" / "autopilot_core.json").unlink()
    from asa_autopilot import config as C
    names = {p.relative_to(_SCRIPTS).as_posix() for p in C.engine_paths()}
    h.check("engine_sha tính file lõi chung", {"autopilot_core/ledger.py", "autopilot_core/networks.py"} <= names
            and "autopilot_core/selftest.py" not in names)
    h.check("engine_sha tính send_email.py (xác minh người gửi + ràng buộc luồng) và lib/overhead.py (k_m) — như UAC",
            {"send_email.py", "lib/overhead.py"} <= names, str(sorted(names)[-6:]))


def _t_commands(h: Harness) -> None:
    E = _E()
    from asa_autopilot import paths, run as RUN
    from asa_autopilot.core import commands as C, ledger as L
    keys = dict(fakes.FAKE_SECRET_KEYS)
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        E._prep(fr)
        E._activate(fr, E.NOW, quality_week=False)
        ldir = paths.ledger_dir(CODE)

        def mail(text: str, subject: str = "Re: ZZ"):
            m = E._mail(E.LEAD, text)
            m.subject = subject
            return m
        res = RUN.process_commands(CODE, [mail("DUNG ZZ GG"), mail("DUYET GA-ZZ-20261107-01 ABCDEFGHJK"),
                                          mail("TIEPTUC ZZ ABCDEFGHJK", "Re: [UAC-DUYET] ZZ — mã")],
                                   now=E.NOW, ledger_dir=ldir, keys=keys, fake=True, worktree_ok=True, sleep=E._noop)
        st = L.derive_state(L.read(ldir), now=E.NOW)
        h.check("S1b DUNG ZZ GG / lệnh GA-… / TIEPTUC luồng UAC → ASA không xử lý, không dừng, không ghi COMMAND",
                res == [] and not st.killed, str(res))
        res = RUN.process_commands(CODE, [mail("DUNG ZZ ASA")], now=E.NOW + timedelta(minutes=1), ledger_dir=ldir,
                                   keys=keys, fake=True, worktree_ok=True, sleep=E._noop)
        st = L.derive_state(L.read(ldir), now=E.NOW + timedelta(minutes=1))
        h.check("S1b DUNG ZZ ASA → ASA dừng", len(res) == 1 and res[0]["ok"] and st.killed, str(res))
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        E._prep(fr)
        E._activate(fr, E.NOW, quality_week=False)
        ldir = paths.ledger_dir(CODE)
        m = E._mail(E.LEAD, "DUNG ZZ")
        m.subject = "Re: [UAC-CANH-BAO] ZZ"
        res = RUN.process_commands(CODE, [m], now=E.NOW, ledger_dir=ldir, keys=keys, fake=True, worktree_ok=True,
                                   sleep=E._noop)
        h.check("S1b DUNG ZZ (không network) trên luồng UAC vẫn dừng ASA",
                len(res) == 1 and L.derive_state(L.read(ldir), now=E.NOW).killed)
    # S4 biên nhận: ASA bỏ qua ĐÚNG như UAC (autopilot_core.receipts.is_receipt — tiêu đề MỞ ĐẦU bằng TAG + người gửi là
    # hộp thư bot); thư người 'Re: [AUTOPILOT-NHIP] …' / thư người mang đúng tiêu đề biên nhận vẫn là thư lệnh
    from autopilot_core import receipts as RC
    rsubj = RC.receipt("ASA", CODE, "QUALITY", E.AS_OF)[0]
    for label, frm, subj, want_kill in (("thư biên nhận từ hộp thư bot", None, rsubj, False),
                                        ("người trả lời 'Re: [AUTOPILOT-NHIP] …'", E.LEAD, "Re: " + rsubj, True),
                                        ("người gửi mang đúng tiêu đề biên nhận", E.LEAD, rsubj, True)):
        with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
            E._prep(fr)
            E._activate(fr, E.NOW, quality_week=False)
            ldir = paths.ledger_dir(CODE)
            bot = RUN.bot_mailbox(CODE)
            m = E._mail(frm or str(bot), "DUNG ZZ")
            m.subject = subj
            res = RUN.process_commands(CODE, [m], now=E.NOW, ledger_dir=ldir, keys=keys, fake=True, worktree_ok=True,
                                       sleep=E._noop)
            killed = L.derive_state(L.read(ldir), now=E.NOW).killed
            ok = bool(bot) and ((res == [] and not killed) if not want_kill else
                                (len(res) == 1 and res[0]["ok"] and killed))
            h.check(f"S4 {label} → {'DỪNG ASA' if want_kill else 'bỏ qua im lặng, không ghi COMMAND (như UAC)'}",
                    ok, f"bot={bot} res={res} killed={killed}")
    h.check("S4 is_receipt chặt: 'Re:'/'Fwd:' không phải biên nhận; biết hộp thư bot thì người gửi phải là bot",
            RC.is_receipt(rsubj) and not RC.is_receipt("Re: " + rsubj) and not RC.is_receipt("Fwd: khẩn " + rsubj)
            and RC.is_receipt(rsubj, sender="Bot <bot@example.test>", bot_addrs="bot@example.test")
            and not RC.is_receipt(rsubj, sender="lead@example.test", bot_addrs=["bot@example.test"])
            and not RC.is_receipt(rsubj, sender=None, bot_addrs=["bot@example.test"]))
    h.check("S1b bộ đọc lệnh ASA: 'Dừng lại giúp mình nhé' / 'DUNG ZZ vi CPI cao' không phải lệnh",
            C.parse_commands("Dừng lại giúp mình nhé") == [] and C.parse_commands("DUNG ZZ vi CPI cao") == [])


def _t_pull_receipt(h: Harness) -> None:
    E = _E()
    from asa_autopilot import paths, run as RUN
    from autopilot_core import receipts as RC
    from autopilot_core import runner as CR
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        E._prep(fr)
        saved = CR.PULL_LOCK_TIMEOUT_S
        CR.PULL_LOCK_TIMEOUT_S = 0.2
        held, release = threading.Event(), threading.Event()

        def holder():
            with CR.pull_lock(paths.repo_root(), owner="UAC giả"):
                held.set()
                release.wait(10)
        th = threading.Thread(target=holder)
        th.start()
        try:
            held.wait(5)
            out = RUN.run_pull(CODE, now=E.NOW)
        finally:
            release.set()
            th.join(5)
            CR.PULL_LOCK_TIMEOUT_S = saved
        h.check("S2 khoá kéo chung đang bị UAC giữ → không chạy lệnh kéo nào, báo lỗi khoá",
                len(out) == 1 and out[0]["cmd"] == "pull_lock" and "khoá kéo chung" in out[0]["error"], str(out))
        rec = E._SendRecorder()
        err = RUN.send_receipt(CODE, "QUALITY", E.AS_OF, sender=rec)
        subj = rec.calls[0][1] if rec.calls else ""
        h.check("S3 biên nhận QUALITY dựng đúng khuôn máy-đọc và đi qua đường gửi (bộ ghi)",
                err is None and RC.parse(subj) == {"code": CODE, "network": "ASA", "kind": "QUALITY",
                                                   "day": E.AS_OF.isoformat()}, f"{err} {subj}")


def _t_review_fixes(h: Harness) -> None:
    """F1 lời chào đầu thư vẫn dừng · F3 (D3) đổi máy / cấu hình runner KHÔNG đổi mã băm, không về SHADOW · F4 (D6)
    hai hộp thư khác nhau = chỉ thông tin, vẫn LIVE · F6 công tắc dừng chung đọc lại trước mỗi lệnh ghi."""
    E = _E()
    import registry
    from asa_autopilot import config, executor, paths, run as RUN
    from asa_autopilot.core import ledger as L
    keys = dict(fakes.FAKE_SECRET_KEYS)
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        E._prep(fr)
        E._activate(fr, E.NOW, quality_week=False)
        ldir = paths.ledger_dir(CODE)
        m = E._mail(E.LEAD, "Chào anh,\n- DUNG ZZ\nCảm ơn")
        res = RUN.process_commands(CODE, [m], now=E.NOW, ledger_dir=ldir, keys=keys, fake=True, worktree_ok=True,
                                   sleep=E._noop)
        h.check("F1 'Chào anh,' + '- DUNG ZZ' → ASA dừng (như UAC)",
                len(res) == 1 and res[0]["ok"] and L.derive_state(L.read(ldir), now=E.NOW).killed, str(res))
    with fakes.fake_root(control=fakes.sample_control(kpi=2.4, budget=1960.0)) as fr:
        _core(fr, _good())
        E._prep(fr)
        E._activate(fr, E.NOW, quality_week=False)
        st = L.derive_state(L.read(paths.ledger_dir(CODE)), now=E.NOW)
        b1 = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        h.check("F3 tiền đề: đã KICHHOAT → activated", b1.activated, b1.mode.value)
        _core(fr, _good(runner={**_good()["runner"], "host": "MAY-KHAC", "user": "taikhoankhac",
                                "worktree": "D:/khac"}))
        b2 = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        h.check("F3 (D3) khai host/user/worktree khác ở config/autopilot_core.json → KHÔNG đổi mã băm nào, vẫn LIVE",
                b2.hashes == b1.hashes and b2.activated and b2.mode == M.Mode.LIVE, f"{b2.mode.value} {b2.activated}")
        _core(fr, _good(runner={**_good()["runner"], "schedule_tz": "UTC"}))
        b2b = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        h.check("F3 (D5) đổi cấu hình chung khác (schedule_tz) → mã policy (kiểm toán) có thể đổi nhưng VẪN kích hoạt",
                b2b.hashes["control"] == b1.hashes["control"] and b2b.hashes["approvers"] == b1.hashes["approvers"]
                and b2b.activated and b2b.mode == M.Mode.LIVE, f"{b2b.mode.value} {b2b.activated}")
        _core(fr, _good(kill_networks=["GG"]))
        b3 = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        h.check("F3 bật công tắc dừng (GG) KHÔNG đổi mã băm policy", b3.hashes == b1.hashes)
        _core(fr, _good())
        # F6: bản chụp bundle lúc mở phiên chưa dừng; công tắc chung bật sau đó → lệnh kế tiếp vẫn bị chặn
        b = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
        ex = executor._Run(bundle=b, ctx=None, gctx=None, client=None, ledger_dir=paths.ledger_dir(CODE), keys=keys,
                           now=E.NOW, sleep=E._noop, verify_chain=False)
        ok0, _ = ex.killed()
        _core(fr, _good(kill_networks=["ASA"]))
        ok1, why1 = ex.killed()
        h.check("F6 kill_networks [ASA] bật GIỮA phiên → executor thấy ngay trước lệnh ghi kế tiếp",
                not ok0 and ok1 and "kill_networks" in why1, f"{ok0} {ok1} {why1}")
        _core(fr, _good())
        # F4 (D6): sản phẩm bật cả UAC lẫn ASA nhưng khai hai hộp thư khác nhau → CHỈ thông tin (preflight in), vẫn LIVE
        proj = json.loads((Path(fr.root) / "config" / "projects.json").read_text(encoding="utf-8"))
        proj["projects"][CODE].update({"google_uac_autopilot": True, "uac_autopilot_mailbox": "bot-khac@example.test"})
        (Path(fr.root) / "config" / "projects.json").write_text(json.dumps(proj), encoding="utf-8")
        registry._load.cache_clear()
        try:
            b4 = config.load_bundle(CODE, now=E.NOW, ledger_state=st)
            why = config.mailbox_conflict(CODE)
            h.check("F4 (D6) hai hộp thư khác nhau → vẫn LIVE (mỗi máy tự chọn hộp thư); lý do chỉ là thông tin",
                    b4.activated and b4.mode == M.Mode.LIVE and bool(why), f"{b4.mode.value} {why}")
        finally:
            proj["projects"][CODE].pop("google_uac_autopilot")
            proj["projects"][CODE].pop("uac_autopilot_mailbox")
            (Path(fr.root) / "config" / "projects.json").write_text(json.dumps(proj), encoding="utf-8")
            registry._load.cache_clear()
        h.check("F4 gỡ xung đột → hết lý do", config.mailbox_conflict(CODE) is None)


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("shared")
    for fn in (_t_settings, _t_commands, _t_pull_receipt, _t_review_fixes):
        try:
            fn(h)
        except Exception:  # noqa: BLE001
            import traceback
            h.check(f"{fn.__name__} không ném lỗi", False, traceback.format_exc()[-1500:])
    from asa_autopilot._selftests import selftest_people     # người duyệt / người nhận / hộp thư bot (11/11)
    selftest_people.checks(h, tmp)
    return h.result()
