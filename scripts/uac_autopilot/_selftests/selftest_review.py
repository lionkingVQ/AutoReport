"""Selftest nhóm review — vá các phát hiện rà soát 10/11/2026 (sản phẩm giả ZZ/YY, offline, client + hộp thư giả).

R1 chìa Google lỗi TẠM ở lượt MAIN: dò lại một lần; vẫn lỗi mà còn lượt thử lại → hoãn cả lượt (không RUN_DONE);
   10:20 chìa khoẻ → một thư ngày, đề xuất ghi một lần, RUN_DONE một lần; chạy lại không gửi trùng thư ngày / thư
   duyệt / đề xuất. Lượt thử cuối vẫn lỗi tạm → SHADOW + RUN_DONE. AUTH giữ nguyên (SHADOW + RUN_DONE).
   Thư HOAN (kèm lệnh khác) đọc ở lượt bị hoãn, hoặc ở lượt MAIN SHADOW vì chìa (AUTH / lỗi tạm lượt cuối) → lệnh
   hoàn vẫn APPROVED, POLL chạy. Lỗi tạm 10:00 (P2) rồi AUTH 10:20
   → vẫn đúng một thư P1. Máy không ghi được (chạy thử) không hoãn — vẫn dựng báo cáo.
R2 kéo cấp tài khoản một lần mỗi tài khoản: hai sản phẩm giả chung một tài khoản — preset cấp tài khoản chỉ chạy một
   lần, preset ngày vẫn chạy cho từng sản phẩm; kéo hỏng không để dấu; hai lượt song song không chồng nhau. Có dấu mà
   file của sản phẩm mất → kéo lại; dấu của chính sản phẩm ở lượt lịch chưa RUN_DONE → kéo lại, ở lệnh `pull` (ASSETS
   thử lại) → dùng lại; `--force` → kéo lại.
R4 lịch ASSETS/DIGEST có lượt thử lại, phút riêng; thư tổng tuần gửi lỗi một người không chặn người khác, lượt thử lại
   chỉ gửi người còn thiếu; ghi sổ lỗi sau khi đã gửi không chặn người khác và lượt thử lại không gửi trùng; gửi lỗi
   không rõ đã tới (hết giờ, 5xx) → không ghi FAILED, cảnh báo P2, lượt thử lại không gửi trùng.
R5 nối dây: RUN_DONE băm conversion_action mới ngày D → ngày D+1 chặn tăng/ép qua analyze → conv_change_since →
   classify → guards; `_dispatch('digest')` chọn hộp thư bot + gửi; `_dispatch execute --slot MAIN` chạy đầu dò chìa
   và ép SHADOW khi AUTH.
R6 phát lại: camp tạo SAU ngày phát lại bị bỏ khỏi ảnh chụp dựng ngược; camp đã gỡ (không có trong ảnh chụp thật) còn
   chi quanh ngày đó → ngày bị gắn `partial`, không tính là "cổng đạt".
"""
from __future__ import annotations

import argparse
import contextlib
import dataclasses
import io
import json
import sys
import threading
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

AS_OF = date(2026, 11, 4)                                       # thứ Tư
T1000 = datetime(2026, 11, 4, 3, 0, 10, tzinfo=timezone.utc)    # 10:00 giờ Etc/GMT-7 (lịch + tài khoản giả)
T1020 = datetime(2026, 11, 4, 3, 20, 10, tzinfo=timezone.utc)
T1100 = datetime(2026, 11, 4, 4, 0, 10, tzinfo=timezone.utc)


def _E():
    from uac_autopilot._selftests import selftest_e2e as E
    return E


def _R():
    from uac_autopilot import run as R
    return R


@contextlib.contextmanager
def _patched(obj: Any, **attrs: Any):
    saved = {k: getattr(obj, k) for k in attrs}
    for k, v in attrs.items():
        setattr(obj, k, v)
    try:
        yield
    finally:
        for k, v in saved.items():
            setattr(obj, k, v)


def _hold_ok(code: str, **kw: Any) -> Any:
    """Sổ khoá giả (D3): máy này GIỮ khoá (GG, MÃ) còn hạn — thay cho runner.host/user cũ."""
    from autopilot_core.claims import HoldResult
    return HoldResult(True, f"máy này giữ khoá GG {code} (giả)",
                      {"status": "ACTIVE", "lease_until": "2099-01-01T00:00:00Z"})


def _probe(status: str, calls: list | None = None):
    def pr(account: str) -> dict:
        if calls is not None:
            calls.append(account)
        return {"account": account, "status": status, "currency": fakes.FAKE_CURRENCY if status == "OK" else "",
                "why": "" if status == "OK" else ("HTTP 503 tạm" if status == "ERROR" else "invalid_grant")}
    return pr


def _subjects(box: fakes.FakeMailbox) -> list[str]:
    return [str(s["msg"]["Subject"]) for s in box.sent]


def _daily(box: fakes.FakeMailbox) -> list[str]:
    return [s for s in _subjects(box) if "UAC Autopilot [" in s]


def _ev(sess, event: str, **detail: Any) -> list[dict]:
    return [x for x in sess.lines if x.get("event") == event
            and all((x.get("detail") or {}).get(k) == v for k, v in detail.items())]


# ----------------------------------------------------------------------------- R1
def _t_token_transient(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with _patched(R, TOKEN_RETRY_WAIT_S=0.0), fakes.fake_root(tmp / "r1", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        client, box = E._client(), fakes.FakeMailbox()
        calls: list = []
        s0 = E._session(T.RunSlot.MAIN, T1000)
        h.check("R1 tiền đề: 10:00 không phải lượt thử cuối, 11:00 là lượt cuối",
                not R.main_final_try(s0) and R.main_final_try(E._session(T.RunSlot.MAIN, T1100)))
        o1 = R.cycle(s0, client=client, mailbox=box, token_probes=[_probe("ERROR", calls)])
        n_acc = len(R._accounts(s0))
        h.check("R1 10:00 lỗi tạm: dò lại đúng MỘT lần (2 lượt dò/tài khoản)", len(calls) == 2 * n_acc, str(calls))
        h.check("R1 10:00 lỗi tạm còn lượt thử lại → hoãn: không RUN_DONE, không đề xuất, không thư",
                o1.get("deferred") == "TOKEN_TRANSIENT" and not _ev(s0, "RUN_DONE") and not _ev(s0, "PROPOSED")
                and not box.sent and not R.already_done(E._session(T.RunSlot.MAIN, T1020)),
                f"{o1.get('deferred')} {[x.get('event') for x in s0.lines]} {_subjects(box)}")
        h.check("R1 10:00 lỗi tạm: vẫn ghi cảnh báo P2 một lần (không thư P1)",
                len(_ev(s0, "ALERT", code="TOKEN", p="P2")) == 1, str(_ev(s0, "ALERT")))
        s1 = E._session(T.RunSlot.MAIN, T1020)
        o2 = R.cycle(s1, client=client, mailbox=box, token_probes=[_probe("OK")])
        props = _ev(s1, "PROPOSED")
        duyet = [s for s in _subjects(box) if s.startswith("[UAC-DUYET]")]
        h.check("R1 10:20 chìa khoẻ: lượt chạy trọn (APPROVE), có đề xuất chờ duyệt",
                not o2.get("skipped") and not o2.get("deferred") and s1.mode is T.Mode.APPROVE and props
                and any(x.state is T.ActionState.PENDING_APPROVAL for x in o2["analysis"].actions),
                f"{s1.mode.value} {len(props)}")
        h.check("R1 10:20: một thư ngày, một thư duyệt, RUN_DONE một lần",
                len(_daily(box)) == 1 and len(duyet) == 1 and len(_ev(s1, "RUN_DONE")) == 1
                and len(_ev(s1, "NOTIFIED", kind="DAILY", day=AS_OF.isoformat(), slot="MAIN")) == 1,
                f"{_subjects(box)} {len(_ev(s1, 'RUN_DONE'))}")
        n_sent, n_prop = len(box.sent), len(props)
        s2 = E._session(T.RunSlot.MAIN, T1100)
        o3 = R.cycle(s2, client=client, mailbox=box, token_probes=[_probe("OK")])
        h.check("R1 11:00: RUN_DONE đã có → bỏ qua, không thư mới", o3.get("skipped") and len(box.sent) == n_sent)
        # chạy lại sau khi lượt trước đã gửi (vd chết trước RUN_DONE): không gửi trùng / không ghi trùng
        s3 = E._session(T.RunSlot.MAIN, T1100)
        a3 = R.analyze(s3)
        R.record_plan(s3, a3)
        R.notify_proposals(s3, box)
        sent3 = R.send_daily(s3, R.build_report(s3, a3), box)
        h.check("R1 chạy lại cùng ngày: không ghi trùng đề xuất, không thư duyệt / thư ngày lần hai",
                sent3 is None and len(box.sent) == n_sent and len(_ev(s3, "PROPOSED")) == n_prop
                and any("đã gửi ở lượt trước" in n for n in s3.notes), f"{_subjects(box)} {len(_ev(s3, 'PROPOSED'))}")
    with _patched(R, TOKEN_RETRY_WAIT_S=0.0), fakes.fake_root(tmp / "r1b", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        client, box = E._client(), fakes.FakeMailbox()
        s = E._session(T.RunSlot.MAIN, T1100)
        o = R.cycle(s, client=client, mailbox=box, token_probes=[_probe("ERROR")])
        h.check("R1 lượt thử CUỐI vẫn lỗi tạm → chạy SHADOW + thư ngày + RUN_DONE (không bỏ ngày)",
                not o.get("deferred") and s.mode is T.Mode.SHADOW and len(_ev(s, "RUN_DONE")) == 1
                and len(_daily(box)) == 1 and not client.real_writes(), f"{o.get('deferred')} {_subjects(box)}")
        flaky = {"n": 0}

        def blip(account: str) -> dict:
            flaky["n"] += 1
            return _probe("ERROR" if flaky["n"] <= len(R._accounts(s)) else "OK")(account)
        with fakes.fake_root(tmp / "r1c", control_mode="APPROVE") as fr2:
            E._scenario(fr2, AS_OF)
            E._activate(fr2, "APPROVE")
            box2 = fakes.FakeMailbox()
            sb = E._session(T.RunSlot.MAIN, T1000)
            ob = R.cycle(sb, client=E._client(), mailbox=box2, token_probes=[blip])
            h.check("R1 chập chờn: dò lại thấy khoẻ → lượt 10:00 chạy bình thường (APPROVE, RUN_DONE, không cảnh báo)",
                    not ob.get("deferred") and sb.mode is T.Mode.APPROVE and len(_ev(sb, "RUN_DONE")) == 1
                    and not _ev(sb, "ALERT", code="TOKEN"), f"{sb.mode.value} {ob.get('deferred')}")
    with _patched(R, TOKEN_RETRY_WAIT_S=0.0), fakes.fake_root(tmp / "r1d", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        calls = []
        s = E._session(T.RunSlot.MAIN, T1000)
        o = R.cycle(s, client=E._client(), mailbox=fakes.FakeMailbox(), token_probes=[_probe("AUTH", calls)])
        h.check("R1 AUTH giữ nguyên: không dò lại, SHADOW + RUN_DONE ngay lượt 10:00",
                not o.get("deferred") and s.mode is T.Mode.SHADOW and len(_ev(s, "RUN_DONE")) == 1
                and len(calls) == len(R._accounts(s)), f"{o.get('deferred')} {len(calls)}")
    # lỗi tạm 10:00 (P2, hoãn) rồi AUTH 10:20 → dòng P1 + đúng MỘT thư cảnh báo P1 (dòng P2 không chặn P1)
    with _patched(R, TOKEN_RETRY_WAIT_S=0.0), fakes.fake_root(tmp / "r1e", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        client, box = E._client(), fakes.FakeMailbox()
        R.cycle(E._session(T.RunSlot.MAIN, T1000), client=client, mailbox=box, token_probes=[_probe("ERROR")])
        s1 = E._session(T.RunSlot.MAIN, T1020)
        o1 = R.cycle(s1, client=client, mailbox=box, token_probes=[_probe("AUTH")])
        canh = [x for x in _subjects(box) if x.startswith("[UAC-CANH-BAO]") and "P1" in x]
        h.check("R1 lỗi tạm 10:00 (P2) rồi AUTH 10:20 → dòng P1 + đúng một thư cảnh báo P1, lượt SHADOW + RUN_DONE",
                not o1.get("deferred") and s1.mode is T.Mode.SHADOW and len(canh) == 1
                and [x["detail"]["p"] for x in _ev(s1, "ALERT", code="TOKEN")] == ["P2", "P1"]
                and len(_ev(s1, "RUN_DONE")) == 1, f"{_subjects(box)} {[x['detail']['p'] for x in _ev(s1, 'ALERT')]}")
        s2 = E._session(T.RunSlot.ADHOC, T1100)
        R.token_stage(s2, [_probe("AUTH")], mailbox=box)
        R.token_stage(s2, [_probe("ERROR")], mailbox=box)
        h.check("R1 cùng ngày: AUTH lần hai / lỗi tạm sau P1 không ghi thêm dòng, không thư P1 thứ hai",
                len([x for x in _subjects(box) if x.startswith("[UAC-CANH-BAO]")]) == 1
                and len(_ev(s2, "ALERT", code="TOKEN")) == 2, str([x["detail"]["p"] for x in _ev(s2, "ALERT")]))
        h.check("R1 thứ hạng cảnh báo: P1 nặng hơn P2, mức lạ coi là nặng nhất",
                R._alert_rank("P1") < R._alert_rank("P2") and R._alert_rank(None) < R._alert_rank("P1"))
    # máy không ghi được (chạy thử / không phải runner): lỗi tạm không hoãn — vẫn dựng báo cáo SHADOW
    with _patched(R, TOKEN_RETRY_WAIT_S=0.0), fakes.fake_root(tmp / "r1f", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        sd = E._session(T.RunSlot.MAIN, T1000, is_runner=False)
        od = R.cycle(sd, client=None, mailbox=fakes.FakeMailbox(), token_probes=[_probe("ERROR")])
        h.check("R1 máy không ghi được + lỗi tạm 10:00 → không hoãn, có phân tích + báo cáo SHADOW",
                not sd.can_write and not R.main_final_try(sd) and not od.get("deferred") and od.get("analysis")
                and od.get("report") and sd.mode is T.Mode.SHADOW, f"{od.get('deferred')} {sorted(od)}")
    # thư HOAN kèm một lệnh khác, đọc ở lượt MAIN bị hoãn → lệnh hoàn vẫn được dựng, POLL chạy (không mất)
    d2_1000 = datetime(2026, 11, 5, 3, 0, 10, tzinfo=timezone.utc)
    for mixed in (False, True):
        with _patched(R, TOKEN_RETRY_WAIT_S=0.0), \
                fakes.fake_root(tmp / f"r1g{int(mixed)}", control_mode="APPROVE") as fr:
            E._scenario(fr, E.AS_OF)
            E._activate(fr, "APPROVE")
            client, box = E._client(), fakes.FakeMailbox()
            s = E._session(T.RunSlot.MAIN, E.NOW)
            out = R.cycle(s, client=client, mailbox=box)
            act = E._find(out["analysis"].actions, "501", T.RuleId.R6_PULL_TO_CAP)
            tok = R.tokens_for(s, [s.ledger.actions[act.action_id]])[act.action_id]
            box.add_reply(from_addr=E.LEAD1, text=f"DUYET {act.action_id} {tok}", thread_id=E._thread(s),
                          received_at=E.NOW + timedelta(minutes=10))
            R.cycle(E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30)), client=client, mailbox=box)
            n_w = len(client.real_writes())
            client.clock = lambda: d2_1000
            E._scenario(fr, E.AS_OF2)
            sd = E._session(T.RunSlot.MAIN, d2_1000)
            htok = R.tokens_for(sd, [sd.ledger.actions[act.action_id]], T.ApprovalVerb.HOAN)[act.action_id]
            text = f"HOAN {act.action_id} {htok}" + ("\nDUYET ZZ-20261105-999 ABCDEFGHJK" if mixed else "")
            box.add_reply(from_addr=E.LEAD1, text=text, thread_id=E._thread(sd),
                          received_at=d2_1000 - timedelta(minutes=10))
            od = R.cycle(sd, client=client, mailbox=box, token_probes=[_probe("ERROR")])
            w_def = len(client.real_writes())
            sp = E._session(T.RunSlot.POLL, d2_1000 + timedelta(minutes=10))
            R.cycle(sp, client=client, mailbox=box)
            kids = [x for x in sp.ledger.actions.values() if x.proposal.parent_id == act.action_id]
            h.check(f"R1 HOAN {'kèm lệnh khác' if mixed else 'một mình'} đọc ở lượt MAIN hoãn → lượt hoãn không ghi "
                    "Google; POLL chạy lệnh hoàn (EXECUTED), cha ROLLED_BACK",
                    od.get("deferred") == "TOKEN_TRANSIENT" and not sd.pending_rollbacks and w_def == n_w
                    and [k.state for k in kids] == [T.ActionState.EXECUTED]
                    and sp.ledger.actions[act.action_id].state is T.ActionState.ROLLED_BACK
                    and len(client.real_writes()) == n_w + 1,
                    f"{od.get('deferred')} {[(k.action_id, k.state.value) for k in kids]} "
                    f"{sp.ledger.actions[act.action_id].state.value}")
    # thư HOAN đọc ở lượt MAIN mà kiểm chìa ép SHADOW KHÔNG hoãn (AUTH bất kỳ giờ nào; lỗi tạm ở lượt thử cuối) →
    # lệnh hoàn vẫn APPROVED (không SHADOW_ONLY rồi mất), lượt MAIN không ghi Google, POLL chạy lệnh hoàn
    d2_1050 = datetime(2026, 11, 5, 3, 50, 10, tzinfo=timezone.utc)
    for tag, st, t_main in (("AUTH 10:00", "AUTH", d2_1000), ("lỗi tạm lượt cuối 10:50", "ERROR", d2_1050)):
        with _patched(R, TOKEN_RETRY_WAIT_S=0.0), \
                fakes.fake_root(tmp / f"r1s{st}", control_mode="APPROVE") as fr:
            E._scenario(fr, E.AS_OF)
            E._activate(fr, "APPROVE")
            client, box = E._client(), fakes.FakeMailbox()
            s = E._session(T.RunSlot.MAIN, E.NOW)
            out = R.cycle(s, client=client, mailbox=box)
            act = E._find(out["analysis"].actions, "501", T.RuleId.R6_PULL_TO_CAP)
            tok = R.tokens_for(s, [s.ledger.actions[act.action_id]])[act.action_id]
            box.add_reply(from_addr=E.LEAD1, text=f"DUYET {act.action_id} {tok}", thread_id=E._thread(s),
                          received_at=E.NOW + timedelta(minutes=10))
            R.cycle(E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30)), client=client, mailbox=box)
            n_w = len(client.real_writes())
            client.clock = lambda t=t_main: t
            E._scenario(fr, E.AS_OF2)
            sd = E._session(T.RunSlot.MAIN, t_main)
            htok = R.tokens_for(sd, [sd.ledger.actions[act.action_id]], T.ApprovalVerb.HOAN)[act.action_id]
            box.add_reply(from_addr=E.LEAD1, text=f"HOAN {act.action_id} {htok}", thread_id=E._thread(sd),
                          received_at=t_main - timedelta(minutes=10))
            od = R.cycle(sd, client=client, mailbox=box, token_probes=[_probe(st)])
            k_main = [(x.action_id, x.state) for x in sd.ledger.actions.values() if x.proposal.parent_id == act.action_id]
            w_main = len(client.real_writes())
            t_poll = t_main + timedelta(minutes=10)
            client.clock = lambda t=t_poll: t
            sp = E._session(T.RunSlot.POLL, t_poll)
            R.cycle(sp, client=client, mailbox=box)
            kids = [x for x in sp.ledger.actions.values() if x.proposal.parent_id == act.action_id]
            h.check(f"R1 HOAN đọc ở lượt MAIN SHADOW vì chìa ({tag}) → lệnh hoàn APPROVED (không SHADOW_ONLY), lượt "
                    "MAIN không ghi Google; POLL chạy (EXECUTED), cha ROLLED_BACK",
                    not od.get("deferred") and sd.mode is T.Mode.SHADOW and _ev(sd, "RUN_DONE")
                    and [x[1] for x in k_main] == [T.ActionState.APPROVED] and w_main == n_w
                    and [k.state for k in kids] == [T.ActionState.EXECUTED]
                    and sp.ledger.actions[act.action_id].state is T.ActionState.ROLLED_BACK
                    and len(client.real_writes()) == n_w + 1,
                    f"{od.get('deferred')} {sd.mode.value} main={[(a, b.value) for a, b in k_main]} "
                    f"poll={[(k.action_id, k.state.value) for k in kids]} writes {n_w}->{w_main}->"
                    f"{len(client.real_writes())}")


# ----------------------------------------------------------------------------- R2
def _yy(sess):
    """Phiên của sản phẩm giả thứ hai (YY) dùng CHUNG tài khoản với ZZ — pull chỉ đọc mã, ngày, tài khoản."""
    code = fakes.FAKE_OTHER_CODE
    run = dataclasses.replace(sess.run, product=code, run_id=sess.run.run_id.replace(fakes.FAKE_CODE, code))
    return dataclasses.replace(sess, code=code, run=run, ctx=dataclasses.replace(sess.ctx, code=code),
                               notes=[], data_gaps=[])


def _preset(label: str) -> str:
    parts = label.split()
    return parts[parts.index("--preset") + 1] if "--preset" in parts else ""


def _emit_by_app(cmd) -> None:
    """Giả lập `google_ads_pull --by-app` preset cấp tài khoản: một lượt ghi file của MỌI sản phẩm dùng tài khoản đó
    (ZZ và YY) vào cây riêng của từng sản phẩm. Preset ngày: không ghi gì (không cần cho phép thử dấu)."""
    from uac_autopilot import facts
    R = _R()
    preset, acct = cmd[cmd.index("--preset") + 1], cmd[cmd.index("--account") + 1]
    if preset not in R.ACCOUNT_LEVEL_PRESETS:
        return
    win = "_".join(cmd[cmd.index(f) + 1] for f in ("--start", "--end") if f in cmd) or date.today().isoformat()
    for code in (fakes.FAKE_CODE, fakes.FAKE_OTHER_CODE):
        d = facts.gads_dir(code)
        d.mkdir(parents=True, exist_ok=True)
        (d / f"google_ads_{preset}_{acct}_{code}_{win}.csv").write_text("product\n" + code + "\n", encoding="utf-8")


def _t_account_pull(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    with fakes.fake_root(tmp / "r2", control_mode="SHADOW") as fr:
        E._scenario(fr, AS_OF)
        ran: list[tuple[str, str]] = []

        def fake_run(cmd, **kw):
            ran.append((cmd[cmd.index("--product") + 1] if "--product" in cmd else "",
                        cmd[cmd.index("--preset") + 1] if "--preset" in cmd else ""))
            if "--preset" in cmd:
                _emit_by_app(cmd)
            return type("CP", (), {"returncode": 0})()
        zz = E._session(T.RunSlot.MAIN, T1000)
        yy = _yy(zz)
        acct_level = {p for p, _d, _x in R.PULL_PRESETS if p in R.ACCOUNT_LEVEL_PRESETS}
        daily = {p for p, _d, _x in R.PULL_PRESETS} - acct_level
        h.check("R2 tiền đề: hai sản phẩm giả chung một tài khoản; MAIN có preset cấp tài khoản và preset ngày",
                R._accounts(zz) == R._accounts(yy) and acct_level >= {"conversion_action", "campaign_settings"}
                and "campaign_daily" in daily and "change_events" in daily, f"{acct_level} {daily}")
        r1 = R.pull(zz, runner=fake_run, ga4=False)
        r2 = R.pull(yy, runner=fake_run, ga4=False)
        z_ran = {p for c, p in ran if c == fakes.FAKE_CODE}
        y_ran = {p for c, p in ran if c == fakes.FAKE_OTHER_CODE}
        h.check("R2 sản phẩm đầu kéo đủ; sản phẩm sau cùng tài khoản BỎ preset cấp tài khoản, vẫn kéo preset ngày",
                z_ran == acct_level | daily and y_ran == daily and {_preset(x) for x in r2["skipped"]} == acct_level
                and not r1["skipped"] and not r2["failed"], f"ZZ {sorted(z_ran)} YY {sorted(y_ran)} {r2['skipped']}")
        root = Path(fr.root)
        marks = sorted(p.name for p in root.joinpath(*R.PULL_DONE_REL, AS_OF.isoformat()).glob("*.json"))
        h.check("R2 dấu kéo xong theo TÀI KHOẢN (không mang mã sản phẩm), nằm trong .autopilot-runtime/",
                len(marks) == len(acct_level) and all(fakes.FAKE_ACCOUNT in m and fakes.FAKE_CODE not in m.split("__")[0]
                                                      for m in marks), str(marks))
        # ngày khác / cửa sổ khác → không dùng dấu cũ
        nxt = E._session(T.RunSlot.MAIN, T1000 + timedelta(days=1))
        ran.clear()
        R.pull(nxt, runner=fake_run, ga4=False)
        h.check("R2 ngày hôm sau: kéo lại đủ (dấu theo ngày)", {p for _c, p in ran} == acct_level | daily)
        # kéo hỏng → không để dấu → sản phẩm sau tự kéo
        fail_day = T1000 + timedelta(days=2)
        ran.clear()
        R.pull(E._session(T.RunSlot.MAIN, fail_day), runner=lambda cmd, **kw: (
            ran.append(("ZZ", cmd[cmd.index("--preset") + 1] if "--preset" in cmd else "")),
            type("CP", (), {"returncode": 2})())[1], ga4=False)
        ran.clear()
        r_y = R.pull(_yy(E._session(T.RunSlot.MAIN, fail_day)), runner=fake_run, ga4=False)
        h.check("R2 lượt kéo của sản phẩm đầu hỏng → không dấu → sản phẩm sau tự kéo preset cấp tài khoản",
                {p for _c, p in ran} == acct_level | daily and not r_y["skipped"], str(r_y))
        # lượt ASSETS: cả bốn preset asset đều cấp tài khoản
        ran.clear()
        a_z = R.pull(zz, runner=fake_run, assets=True)
        a_y = R.pull(yy, runner=fake_run, assets=True)
        h.check("R2 ASSETS: sản phẩm sau cùng tài khoản bỏ cả 4 preset asset (thử lại cũng không kéo lại)",
                len(a_z["ok"]) == 4 and not a_y["ok"] and len(a_y["skipped"]) == 4
                and {p for c, p in ran if c == fakes.FAKE_OTHER_CODE} == set(), str(a_y))
        # lượt ASSETS thật là lệnh `pull --assets` (slot ADHOC, không bao giờ RUN_DONE) chạy 09:00/09:10/09:20: lượt
        # thử lại của CHÍNH sản phẩm (run_id mới) dùng lại dấu của nó khi file còn tươi — không kéo lại cả tài khoản
        as_day = T1000 + timedelta(days=6)
        ran.clear()
        x1 = E._session(T.RunSlot.ADHOC, as_day - timedelta(hours=1))
        a_x1 = R.pull(x1, runner=fake_run, assets=True)
        n_first = len(ran)
        retries = []
        for mins in (10, 20):
            xr = E._session(T.RunSlot.ADHOC, as_day - timedelta(hours=1) + timedelta(minutes=mins))
            retries.append((xr.run.run_id != x1.run.run_id, R.pull(xr, runner=fake_run, assets=True), xr.notes))
        h.check("R2 ASSETS: lượt thử lại 09:10/09:20 của chính sản phẩm (lệnh pull, run_id mới) bỏ cả 4 preset asset",
                len(a_x1["ok"]) == 4 and n_first == 4 and len(ran) == 4
                and all(new_id and not r["ok"] and len(r["skipped"]) == 4 and not any("Kéo lại" in n for n in nt)
                        for new_id, r, nt in retries),
                f"{a_x1} {[(r['ok'], r['skipped']) for _i, r, _n in retries]} ran={len(ran)}")
        h.check("R2 GA4 / lệnh không --by-app không bao giờ có dấu",
                R.pull_mark_path(root, AS_OF, ["py", "x/bq_extract.py", "--only", "uac_quality"]) is None
                and R.pull_mark_path(root, AS_OF, ["py", "x/google_ads_pull.py", "--preset", "campaign_daily",
                                                   "--account", "1", "--by-app"]) is None)
        # song song: hai sản phẩm cùng lúc — khoá kéo chung tuần tự hoá, preset cấp tài khoản chỉ chạy MỘT lần
        par_day = T1000 + timedelta(days=3)
        active = {"now": 0, "max": 0}
        par: list[tuple[str, str]] = []
        mu = threading.Lock()

        def slow_run(cmd, **kw):
            with mu:
                active["now"] += 1
                active["max"] = max(active["max"], active["now"])
                par.append((cmd[cmd.index("--product") + 1], cmd[cmd.index("--preset") + 1]))
            _emit_by_app(cmd)
            time.sleep(0.01)
            with mu:
                active["now"] -= 1
            return type("CP", (), {"returncode": 0})()
        sz, sy = E._session(T.RunSlot.MAIN, par_day), None
        sy = _yy(sz)
        ths = [threading.Thread(target=R.pull, args=(s,), kwargs={"runner": slow_run, "ga4": False}) for s in (sz, sy)]
        for t in ths:
            t.start()
        for t in ths:
            t.join(30)
        conv_runs = [c for c, p in par if p == "conversion_action"]
        h.check("R2 hai lượt kéo song song: không chồng nhau (khoá chung), preset cấp tài khoản chạy đúng một lần",
                active["max"] == 1 and len(conv_runs) == 1
                and len([1 for _c, p in par if p == "campaign_daily"]) == 2, f"{active} {conv_runs}")
        # có dấu nhưng file của CHÍNH sản phẩm sau đã mất → sản phẩm đó kéo lại preset đó (không kẹt cả ngày)
        from uac_autopilot import facts
        gone_day = T1000 + timedelta(days=4)
        gz = E._session(T.RunSlot.MAIN, gone_day)
        R.pull(gz, runner=fake_run, ga4=False)
        for f in facts.gads_dir(fakes.FAKE_OTHER_CODE).glob(f"google_ads_conversion_action_*_{fakes.FAKE_OTHER_CODE}_*"):
            f.unlink()
        ran.clear()
        gy = _yy(gz)
        r_g = R.pull(gy, runner=fake_run, ga4=False)
        y_acct = {p for c, p in ran if c == fakes.FAKE_OTHER_CODE} & acct_level
        h.check("R2 dấu còn mà file conversion_action của sản phẩm sau mất → kéo lại đúng preset đó, preset kia vẫn bỏ",
                y_acct == {"conversion_action"} and {_preset(x) for x in r_g["skipped"]} == acct_level - {"conversion_action"}
                and any("Kéo lại conversion_action" in n for n in gy.notes), f"{y_acct} {r_g['skipped']}")
        # dấu do CHÍNH sản phẩm ghi ở lượt chưa RUN_DONE (lượt MAIN kéo xong rồi hỏng) → lượt thử lại kéo lại
        own_day = T1000 + timedelta(days=5)
        o1 = E._session(T.RunSlot.MAIN, own_day)
        R.pull(o1, runner=fake_run, ga4=False)
        ran.clear()
        o2 = E._session(T.RunSlot.MAIN, own_day + timedelta(minutes=20))
        r_o2 = R.pull(o2, runner=fake_run, ga4=False)
        h.check("R2 dấu của chính sản phẩm, lượt trước chưa RUN_DONE → lượt thử lại kéo lại preset cấp tài khoản",
                o2.run.run_id != o1.run.run_id and {p for _c, p in ran} >= acct_level and not r_o2["skipped"], str(r_o2))
        R.run_done(o2, None)
        ran.clear()
        o3 = E._session(T.RunSlot.MAIN, own_day + timedelta(minutes=60))
        r_o3 = R.pull(o3, runner=fake_run, ga4=False)
        h.check("R2 dấu của chính sản phẩm ở lượt ĐÃ RUN_DONE → dùng lại dấu (không kéo lại)",
                {_preset(x) for x in r_o3["skipped"]} == acct_level and not ({p for _c, p in ran} & acct_level),
                str(r_o3))
        # --force: bỏ qua mọi dấu (vd sửa trên giao diện rồi kéo tay)
        ran.clear()
        r_f = R.pull(_yy(o3), runner=fake_run, ga4=False, force=True)
        h.check("R2 pull --force: kéo lại cả preset cấp tài khoản dù có dấu hợp lệ",
                not r_f["skipped"] and {p for c, p in ran if c == fakes.FAKE_OTHER_CODE} >= acct_level, str(r_f))
        h.check("R2 CLI `pull --force` nhận cờ", R._sub_parser("pull").parse_args(["--force"]).force is True
                and R._sub_parser("pull").parse_args([]).force is False)
        # dấu hỏng (không đọc được) → kéo lại, không bỏ
        bad = R.pull_mark_path(root, o3.run.as_of + timedelta(days=1),
                               [sys.executable, "x/google_ads_pull.py", "--product", fakes.FAKE_CODE, "--account",
                                fakes.FAKE_ACCOUNT, "--preset", "conversion_action", "--by-app"])
        h.check("R2 đường dấu tính được cho preset cấp tài khoản", bad is not None)
        if bad is not None:
            bad.parent.mkdir(parents=True, exist_ok=True)
            bad.write_text("{không phải json", encoding="utf-8")
            ok_, why = R._mark_reusable(bad, _yy(o3), ["py", "x/google_ads_pull.py", "--account", fakes.FAKE_ACCOUNT,
                                                       "--preset", "conversion_action", "--by-app"])
            h.check("R2 dấu đọc lỗi → không dùng lại (kéo lại)", not ok_ and "không đọc được dấu" in why, why)


# ----------------------------------------------------------------------------- R4
def _t_retry_jobs(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from autopilot_core import schedule as SCH
    gg = {j["name"]: j for j in SCH.jobs("GG")}
    h.check("R4 ASSETS + DIGEST có 2 lượt thử lại", len(gg["ASSETS"]["times"]) == 3 and len(gg["DIGEST"]["times"]) == 3,
            f"{gg['ASSETS']['times']} {gg['DIGEST']['times']}")
    plan = SCH.runner_plan(overrides={})
    h.check("R4 phút thử lại không trùng job nào của hai engine (kể cả trong UAC)",
            SCH.collisions(plan) == [] and not any(w in x for x in SCH.collisions(plan, scope="engine:GG")
                                                    for w in ("ASSETS", "DIGEST")), str(SCH.collisions(plan)))
    h.check("R4 ASSETS xong trước EXPORT, DIGEST xong trước MAIN",
            max(gg["ASSETS"]["times"]) < min(gg["EXPORT"]["times"]) < min(gg["DIGEST"]["times"])
            and max(gg["DIGEST"]["times"]) < min(gg["MAIN"]["times"]))
    from uac_autopilot import approvals as A
    with fakes.fake_root(tmp / "r4", control_mode="SHADOW") as fr:
        E._scenario(fr, AS_OF)
        later = datetime(2026, 11, 9, 2, 40, tzinfo=timezone.utc)

        def fake_digests(ctx, ledger, directory, *, now, days=7):
            return {hd: A._build(ctx, to=A.resolve_emails([hd], directory), cc=[], subject=f"[UAC-TONG-HOP] {hd}",
                                 text="x") for hd in ("ZzLead1", "ZzLead2")}

        class FlakyBox(fakes.FakeMailbox):
            fail_for = {f"lead2@{fakes.FAKE_DOMAIN}"}

            def send(self, msg, *, thread_id=None):
                if any(a in str(msg["To"]) for a in self.fail_for):
                    # lỗi CHẮC CHẮN chưa tới (máy chủ từ chối 4xx, dạng send_email._api) → lượt thử lại gửi bù
                    raise SystemExit("Gmail báo lỗi (400) ở messages/send: giả")
                return super().send(msg, thread_id=thread_id)
        box = FlakyBox()
        with _patched(A, build_weekly_digests=fake_digests):
            r1 = R.weekly_digest(E._session(T.RunSlot.ADHOC, later), box)
            h.check("R4 thư tổng tuần: người lỗi gửi không chặn người khác, ghi rõ ai lỗi",
                    r1["sent"] == ["ZzLead1"] and r1["failed"] == ["ZzLead2"] and len(box.sent) == 1, str(r1))
            box.fail_for = set()
            s2 = E._session(T.RunSlot.ADHOC, later + timedelta(minutes=10))
            r2 = R.weekly_digest(s2, box)
            h.check("R4 lượt thử lại chỉ gửi người còn thiếu",
                    r2["sent"] == ["ZzLead2"] and r2["skipped"] == ["ZzLead1"] and not r2["failed"]
                    and len(box.sent) == 2, str(r2))
            h.check("R4 sổ ghi đúng một dòng WEEKLY_DIGEST mỗi người",
                    sorted((x.get("detail") or {}).get("handle") for x in _ev(s2, "NOTIFIED", kind="WEEKLY_DIGEST"))
                    == ["ZzLead1", "ZzLead2"])
    # gửi xong mà ghi sổ xác nhận lỗi (vd khoá sổ hết giờ): người khác vẫn nhận thư; lượt thử lại KHÔNG gửi trùng
    with fakes.fake_root(tmp / "r4b", control_mode="SHADOW") as fr:
        E._scenario(fr, AS_OF)
        later = datetime(2026, 11, 9, 2, 40, tzinfo=timezone.utc)
        box = fakes.FakeMailbox()
        real_append = R.append_lines
        boom = {"n": 0}

        def flaky_append(sess, entries):
            d = (entries[0].get("detail") or {}) if entries else {}
            if d.get("kind") == R.DIGEST_SENT and d.get("handle") == "ZzLead1" and not boom["n"]:
                boom["n"] += 1
                raise OSError("khoá sổ hết giờ (giả)")
            return real_append(sess, entries)
        with _patched(A, build_weekly_digests=fake_digests):
            s1 = E._session(T.RunSlot.ADHOC, later)
            try:
                with _patched(R, append_lines=flaky_append):
                    r1 = R.weekly_digest(s1, box)
                raised = ""
            except Exception as exc:  # noqa: BLE001
                r1, raised = {}, f"{type(exc).__name__}: {exc}"
            h.check("R4 ghi sổ lỗi sau khi gửi người đầu → không ném, người sau vẫn được gửi",
                    not raised and boom["n"] == 1 and r1.get("sent") == ["ZzLead1", "ZzLead2"] and len(box.sent) == 2
                    and any("không ghi được sổ xác nhận" in n for n in s1.notes), f"{raised} {r1}")
            r2 = R.weekly_digest(E._session(T.RunSlot.ADHOC, later + timedelta(minutes=10)), box)
            to = [str(x["msg"]["To"]) for x in box.sent]
            h.check("R4 lượt thử lại sau lỗi ghi sổ: không gửi trùng ai (dòng ý định chặn)",
                    r2["sent"] == [] and sorted(r2["skipped"]) == ["ZzLead1", "ZzLead2"] and len(box.sent) == 2
                    and sum(f"lead1@{fakes.FAKE_DOMAIN}" in t for t in to) == 1, f"{r2} {to}")
        # ghi dòng ý định lỗi → không gửi người đó (lượt thử lại gửi bù); người khác vẫn gửi
        box2 = fakes.FakeMailbox()
        boom2 = {"n": 0}

        def flaky_intent(sess, entries):
            d = (entries[0].get("detail") or {}) if entries else {}
            if d.get("kind") == R.DIGEST_SENDING and d.get("handle") == "ZzLead1" and not boom2["n"]:
                boom2["n"] += 1
                raise OSError("khoá sổ hết giờ (giả)")
            return real_append(sess, entries)
        later2 = later + timedelta(days=7)
        with _patched(A, build_weekly_digests=fake_digests):
            with _patched(R, append_lines=flaky_intent):
                r3 = R.weekly_digest(E._session(T.RunSlot.ADHOC, later2), box2)
            r4 = R.weekly_digest(E._session(T.RunSlot.ADHOC, later2 + timedelta(minutes=10)), box2)
            h.check("R4 ghi ý định lỗi → chưa gửi người đó, người khác vẫn gửi; lượt thử lại gửi bù đúng một thư",
                    r3["failed"] == ["ZzLead1"] and r3["sent"] == ["ZzLead2"] and r4["sent"] == ["ZzLead1"]
                    and r4["skipped"] == ["ZzLead2"] and len(box2.sent) == 2, f"{r3} {r4}")
    # gửi lỗi KHÔNG RÕ đã tới chưa (Gmail nhận thư rồi hết giờ / đứt kết nối / 5xx): giữ dòng ý định, không ghi
    # FAILED, cảnh báo P2 — lượt thử lại KHÔNG gửi trùng; lỗi chắc chắn chưa tới (4xx, từ chối trước khi gửi) → gửi bù
    h.check("R4 phân loại lỗi gửi: 4xx / SendRefused / ConnectTimeout / lỗi chìa = chưa tới; hết giờ / đứt kết nối / "
            "5xx / 408 / lỗi lạ = không rõ",
            all(R.digest_send_not_delivered(e) for e in (
                SystemExit("Gmail báo lỗi (400) ở x: y"), SystemExit("Chưa cấp quyền Gmail. Chạy 1 lần: ..."),
                type("SendRefused", (Exception,), {})("từ chối"), type("ConnectTimeout", (OSError,), {})("x"),
                type("E", (Exception,), {"status_code": 403})("x")))
            and not any(R.digest_send_not_delivered(e) for e in (
                TimeoutError("hết giờ"), ConnectionError("đứt"), OSError("x"), RuntimeError("Gmail 503"),
                SystemExit("Gmail báo lỗi (503) ở x: y"), SystemExit("Gmail báo lỗi (408) ở x: y"),
                type("E", (Exception,), {"status_code": 502})("x"))))
    for i, (tag, err) in enumerate((("hết giờ sau khi Gmail đã nhận", TimeoutError("send timeout (giả)")),
                                    ("Gmail 503", SystemExit("Gmail báo lỗi (503) ở messages/send: giả")))):
        with fakes.fake_root(tmp / f"r4u{i}", control_mode="SHADOW") as fr:
            E._scenario(fr, AS_OF)
            later = datetime(2026, 11, 9, 2, 40, tzinfo=timezone.utc)

            class AmbiguousBox(fakes.FakeMailbox):
                def send(self, msg, *, thread_id=None, err=err):
                    if f"lead1@{fakes.FAKE_DOMAIN}" in str(msg["To"]):
                        super().send(msg, thread_id=thread_id)      # thư đã tới, rồi lời gọi báo lỗi
                        raise err
                    return super().send(msg, thread_id=thread_id)
            box3 = AmbiguousBox()
            with _patched(A, build_weekly_digests=fake_digests):
                s5 = E._session(T.RunSlot.ADHOC, later)
                r5 = R.weekly_digest(s5, box3)
                s6 = E._session(T.RunSlot.ADHOC, later + timedelta(minutes=10))
                r6 = R.weekly_digest(s6, box3)
            to = [str(x["msg"]["To"]) for x in box3.sent]
            h.check(f"R4 gửi lỗi không rõ ({tag}): không ghi FAILED, cảnh báo P2 DIGEST_UNCERTAIN, lượt thử lại "
                    "không gửi trùng",
                    r5["sent"] == ["ZzLead2"] and r5["failed"] == ["ZzLead1"] and r5.get("uncertain") == ["ZzLead1"]
                    and not _ev(s6, "NOTIFIED", kind=R.DIGEST_FAILED)
                    and len(_ev(s6, "ALERT", code="DIGEST_UNCERTAIN", handle="ZzLead1", p="P2")) == 1
                    and r6["sent"] == [] and sorted(r6["skipped"]) == ["ZzLead1", "ZzLead2"]
                    and sum(f"lead1@{fakes.FAKE_DOMAIN}" in t for t in to) == 1 and len(box3.sent) == 2,
                    f"{r5} {r6} {to}")


# ----------------------------------------------------------------------------- R5
def _t_wiring(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from uac_autopilot import config, facts, executor
    from uac_autopilot import token_health as TH
    NOW = datetime(2026, 11, 4, 3, 30, tzinfo=timezone.utc)
    d_minus = AS_OF - timedelta(days=1)
    # (a) RUN_DONE băm mới ngày D → ngày D+1 chặn tăng/ép (đi qua analyze, không tiêm tham số)
    with fakes.fake_root(tmp / "r5a", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        base = R.analyze(E._session(T.RunSlot.ADHOC, NOW))
        r6 = E._find(base.actions, "501", T.RuleId.R6_PULL_TO_CAP)
        h.check("R5a đối chứng: không đổi băm → ép tCPA 501 (R6) chờ duyệt",
                r6 is not None and r6.state is T.ActionState.PENDING_APPROVAL)
        ctx, ctl, pol = config.product_ctx(fakes.FAKE_CODE), None, config.load_policy(fakes.FAKE_CODE)
        ctl = config.load_control(fakes.FAKE_CODE, ctx)
        cur = facts.conv_action_hash(facts.load_facts(ctx, ctl, pol, as_of=AS_OF))
        old = f"{facts.conv_hash_version(cur)}:{'0' * 64}"
        s = E._session(T.RunSlot.ADHOC, NOW - timedelta(days=2))
        R.append_lines(s, [{"event": "RUN_DONE", "actor": "system", "note": "Xong lượt MAIN",
                            "detail": {"day": (d_minus - timedelta(days=1)).isoformat(), "slot": "MAIN",
                                       "conv_action_hash": old}},
                           {"event": "RUN_DONE", "actor": "system", "note": "Xong lượt MAIN",
                            "detail": {"day": d_minus.isoformat(), "slot": "MAIN", "conv_action_hash": cur}}])
        s1 = E._session(T.RunSlot.ADHOC, NOW)
        a = R.analyze(s1)
        ups = [x for x in a.actions if x.proposal.field is not None and (x.proposal.is_increase
               or x.proposal.rule_id is T.RuleId.R6_PULL_TO_CAP)]
        live = [x for x in ups if x.state in (T.ActionState.PENDING_APPROVAL, T.ActionState.PENDING_VETO,
                                              T.ActionState.APPROVED)]
        h.check("R5a D+1: analyze đọc ngày đổi từ RUN_DONE của sổ (D) → cổng ở pha CHẶN",
                a.integrity is not None and a.integrity.conv_action_changed
                and a.integrity.conv_action_changed_on == d_minus, str(getattr(a.integrity, "conv_action_changed_on", None)))
        h.check("R5a D+1: không lệnh tăng / ép tCPA nào còn sống (classify + guard)",
                not live and E._find([x for x in a.actions if x.state is T.ActionState.PENDING_APPROVAL], "501",
                                     T.RuleId.R6_PULL_TO_CAP) is None,
                str([(x.action_id, x.proposal.rule_id.value, x.state.value) for x in ups]))
        h.check("R5a D+1: lệnh giảm vẫn không bị chặn bởi cổng đổi conversion",
                T.Direction.DOWN in a.integrity.allowed_directions, str(a.integrity.allowed_directions))

    class FakeGmail(fakes.FakeMailbox):
        made: list = []

        def __init__(self, account: str, always_cc=()):   # cùng chữ ký run.GmailMailClient (Cc toàn cục)
            super().__init__(always_cc=always_cc)
            self.account = account
            FakeGmail.made.append(self)

    def ns(cmd: str, *args: str) -> argparse.Namespace:
        return R._sub_parser(cmd).parse_args(list(args))

    # (b) _dispatch('digest'): chọn hộp thư bot của sản phẩm + gửi
    from uac_autopilot import approvals as A
    with fakes.fake_root(tmp / "r5b", control_mode="SHADOW") as fr:
        E._scenario(fr, AS_OF)
        FakeGmail.made = []
        dig = lambda ctx, ledger, directory, *, now, days=7: {  # noqa: E731
            "ZzLead1": A._build(ctx, to=A.resolve_emails(["ZzLead1"], directory), cc=[], subject="[UAC-TONG-HOP] ZZ",
                                text="x")}
        out = io.StringIO()
        with _patched(config, claim_hold=_hold_ok, is_runner=lambda pol, **k: True), \
                _patched(R, GmailMailClient=FakeGmail, _now=lambda: NOW), \
                _patched(A, build_weekly_digests=dig), contextlib.redirect_stdout(out):
            rc = R._dispatch(fakes.FAKE_CODE, "digest", ns("digest"))
        boxes = FakeGmail.made
        h.check("R5b _dispatch digest: mở hộp thư bot của sản phẩm (uac_autopilot_mailbox) và gửi",
                rc == 0 and len(boxes) == 1 and boxes[0].account == fakes.FAKE_MAILBOX and len(boxes[0].sent) == 1
                and f"lead1@{fakes.FAKE_DOMAIN}" in str(boxes[0].sent[0]["msg"]["To"]), f"{rc} {out.getvalue()[:200]}")
    # (c) _dispatch execute --slot MAIN: chạy đầu dò chìa thật (subprocess + client) — AUTH → SHADOW, không ghi
    with fakes.fake_root(tmp / "r5c", control_mode="APPROVE") as fr:
        E._scenario(fr, AS_OF)
        E._activate(fr, "APPROVE")
        FakeGmail.made = []
        client = E._client()
        seen: dict = {}
        real_open = R.open_session

        def opener(*a, **k):
            k.setdefault("worktree", (True, E.COMMIT))
            s = real_open(*a, **k)
            seen["sess"] = s
            return s

        def sub_probe(code, runner=None, **kw):
            seen["sub_probe"] = code
            return _probe("AUTH")
        out = io.StringIO()
        with _patched(config, claim_hold=_hold_ok, is_runner=lambda pol, **k: True), \
                _patched(executor, live_client=lambda pol: client), \
                _patched(TH, subprocess_probe=sub_probe), \
                _patched(R, GmailMailClient=FakeGmail, _now=lambda: NOW, open_session=opener), \
                contextlib.redirect_stdout(out):
            rc = R._dispatch(fakes.FAKE_CODE, "execute", ns("execute", "--slot", "MAIN", "--no-narrative"))
        s = seen.get("sess")
        h.check("R5c _dispatch execute MAIN: chạy đầu dò chìa đọc (subprocess) của đúng sản phẩm",
                rc == 0 and seen.get("sub_probe") == fakes.FAKE_CODE, f"{rc} {seen.keys()}")
        h.check("R5c AUTH → lượt ép SHADOW, cảnh báo P1, không một lời gọi ghi/validate",
                s is not None and s.mode is T.Mode.SHADOW and s.force_shadow
                and any(x.get("p") == "P1" and x.get("code") == "TOKEN" for x in s.alerts)
                and not client.real_writes() and not client.validations(), f"{s.mode.value if s else None}")
        h.check("R5c hộp thư bot chọn theo khai báo, có thư cảnh báo + thư ngày",
                FakeGmail.made and FakeGmail.made[0].account == fakes.FAKE_MAILBOX
                and any(x.startswith("[UAC-CANH-BAO]") for x in _subjects(FakeGmail.made[0]))
                and len(_daily(FakeGmail.made[0])) == 1, str(_subjects(FakeGmail.made[0]) if FakeGmail.made else ""))


# ----------------------------------------------------------------------------- R6
def _t_replay_partial(h: Harness, tmp: Path) -> None:
    from uac_autopilot import facts
    R = _R()
    tz = timezone(timedelta(hours=7))
    cutoff = datetime(2026, 10, 20, tzinfo=tz)
    until = datetime(2026, 10, 24, tzinfo=tz)
    rows = [{"campaign.id": "A", "campaign.startDateTime": "2026-10-01 09:00:00"},
            {"campaign.id": "B", "campaign.startDateTime": "2026-10-22 11:00:00"},
            {"campaign.id": "C"},
            {"campaign.id": "D", "campaign.startDateTime": "2026-10-23 08:00:00"},
            {"campaign.id": "E", "campaign.startDateTime": "2026-10-25 00:00:00"}]
    ex = facts.replay_existence(
        rows, cutoff=cutoff, until=until, tz=tz,
        created_at={"D": datetime(2026, 10, 5, tzinfo=tz)},
        first_spend={"E": date(2026, 10, 10), "X": date(2026, 9, 1), "Y": date(2026, 9, 1), "Z": date(2026, 8, 1)},
        last_spend={"X": date(2026, 10, 18), "Y": date(2026, 10, 18), "Z": date(2026, 9, 1)},
        removed_at={"Y": datetime(2026, 10, 15, tzinfo=tz), "W": datetime(2026, 10, 21, tzinfo=tz)},
        known={"X", "Y", "Z", "W"})
    h.check("R6 camp tạo SAU ngày phát lại (ngày bắt đầu sau, không chi trước) bị bỏ khỏi ảnh chụp dựng ngược",
            ex["dropped"] == ["B"] and [r["campaign.id"] for r in ex["rows"]] == ["A", "C", "D", "E"], str(ex))
    h.check("R6 dòng tạo trước ngày / có chi trước ngày thắng ngày bắt đầu muộn", "D" not in ex["dropped"]
            and "E" not in ex["dropped"])
    h.check("R6 không rõ ngày tạo → giữ nhưng ghi creation_unknown", ex["creation_unknown"] == ["C"])
    h.check("R6 camp đã gỡ trước ảnh chụp mà còn chạy quanh ngày đó → unknown_settings (X chi gần, W gỡ sau ngày)",
            ex["unknown_settings"] == ["W", "X"] and ex["partial"], str(ex["unknown_settings"]))
    with fakes.fake_root(tmp / "r6", control_mode="SHADOW") as fr:
        fakes.make_scenario(fr, as_of=fakes.FAKE_AS_OF, days=60, with_ga4=False)
        d20 = date(2026, 10, 20)
        clean = R.replay(fakes.FAKE_CODE, d20, d20)
        day0 = clean["days"][0]
        h.check("R6 đối chứng: đủ camp trong ảnh chụp → ngày không partial", day0.get("partial") is False, str(day0)[:300])
        import csv
        for p in fr.gads_dir(fakes.FAKE_CODE).glob(f"google_ads_campaign_settings_{fakes.FAKE_ACCOUNT}_*.csv"):
            with open(p, encoding="utf-8-sig", newline="") as fh:
                rd = csv.DictReader(fh)
                keep, cols = [r for r in rd if r.get("campaign.id") != "503"], rd.fieldnames
            fakes._write_csv(p, keep, cols)
        res = R.replay(fakes.FAKE_CODE, d20, d20)
        day = res["days"][0]
        tot = R.replay_totals(res)
        h.check("R6 camp 503 đã gỡ khỏi ảnh chụp thật nhưng còn chi → ngày partial, nêu camp",
                day.get("partial") is True and "503" in day.get("unknown_settings", [])
                and any("503" in w for w in day.get("partial_why") or []), str(day)[:400])
        h.check("R6 tổng phát lại: ngày partial đếm riêng, không tính là cổng đạt",
                tot["partial_days"] == 1 and tot["integrity_passed_days"] == 0, json.dumps(tot)[:300])
        h.check("R6 tổng phát lại có đếm đề xuất trên camp không rõ learning/eligibility (guard learning không chấm được)",
                "eligibility_unknown_proposals" in tot and "eligibility_unknown_proposals" in day, json.dumps(tot)[:300])
    # Không nhìn trước qua sổ máy: dòng sổ SAU 00:00 ngày phát lại bị bỏ, trạng thái sổ thay bằng rỗng
    from uac_autopilot import facts as _F
    tzv = timezone(timedelta(hours=7))
    lines = [{"ts": "2026-10-19T23:00:00+07:00", "event": "EXECUTED"}, {"ts": "2026-10-20T09:00:00+07:00",
                                                                        "event": "EXECUTED"}]
    kept = _F._ledger_before(lines, datetime(2026, 10, 20, tzinfo=tzv)) or []
    h.check("R6 sổ máy trong phát lại chỉ giữ dòng TRƯỚC 00:00 ngày phát lại", [x["ts"][:10] for x in kept] == ["2026-10-19"],
            str(kept))


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("review")
    with fakes.no_network():
        for name, fn in (("R1", _t_token_transient), ("R2", _t_account_pull), ("R4", _t_retry_jobs),
                         ("R5", _t_wiring), ("R6", _t_replay_partial)):
            h.guarded(f"{name} chạy hết", lambda fn=fn: fn(h, tmp))
    return h.result()


if __name__ == "__main__":
    import tempfile
    r = run(Path(tempfile.mkdtemp(prefix="uac_review_")))
    for f in r.failures:
        print("✗", f)
    print(f"{r.passed}/{r.total}")
    sys.exit(0 if r.passed == r.total else 1)
