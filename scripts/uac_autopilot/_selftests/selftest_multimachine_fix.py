"""Selftest nhóm `multimachine_fix` — vá vòng phản biện nhiều máy (15/11/2026) của UAC Autopilot. Gốc giả + sổ khoá GIẢ +
hộp thư GIẢ: không mạng, không git push / fetch, không gửi thư thật, không đăng ký Task Scheduler thật.

F1 MUST-1 danh bạ HỢP NHẤT: email GỘP theo handle (cục bộ ∪ chung); máy mới KHÔNG có approvers.json → vẫn có danh bạ
   (bậc theo control / super_approvers), người duyệt toàn cục trả lời KICHHOAT từ địa chỉ thứ hai (ngoài domain công ty,
   có ghi tên ở config/autopilot_people.json) được nhận; địa chỉ lạ cùng domain đó bị từ chối; thư đề nghị + thư ngày
   tới / Cc đủ 2 địa chỉ; preflight_people không báo lỗi người chỉ có ở danh bạ chung; mã khoá kích hoạt không đổi.
F2 MUST-2 nhịp tim / nhả khoá: bản sao trên nhánh khoá do máy KHÁC đẩy → nhập trước rồi mới đẩy (imported_from = máy
   đó); nhập lỗi → không đẩy bản sao (chỉ gia hạn); bản sao của chính máy → đẩy thẳng; máy không giữ khoá → không nhập.
F3 MUST-3 sau lượt có dòng ghi quan trọng (KILL / EXECUTED / STRUCT_CREATED / CONTROL_ACTIVATE …) → heartbeat(force)
   đẩy bản sao ngay (kể cả lệnh `kill` qua _dispatch); chỉ dòng thường → không đẩy; sổ khoá lỗi → không ném.
F4 MAIL-ACTIVATION-1 bàn giao: đề nghị KICHHOAT / phiếu test máy cũ phát (dòng nhập) không tính → máy mới gửi đề nghị
   với mã của mình ngay; mã máy cũ không kích hoạt được, mã máy mới kích hoạt được; phiếu test PLANNED gửi lại.
F5 SAFETY-5 DUNG lạc hộp: thư DUNG (cú pháp / câu tự nhiên) cho sản phẩm máy này đã bàn giao → P1 + trả lời người gửi
   (hộp mới) + chuyển yêu cầu dừng lên sổ khoá (claims.request_stop); người gửi không qua kiểm → không chuyển; máy giữ
   khoá đọc yêu cầu dừng chuyển tiếp → KILL (một lần, TIEPTUC sau đó thắng); máy nhận khoá báo đổi hộp MỘT lần.
F6 SAFETY-6 writer trong tiến trình hỏi LẠI khoá theo giờ thật mỗi lệnh ghi (hold có) ; claim_lost_now.
F7 SAFETY-7 G16 pha EXECUTE: bộ đếm CHUNG (lịch sử thay đổi live — mọi máy) chặn khi tài khoản đã đủ trần ngày dù bộ đếm
   máy này = 0 và trần chia máy còn chỗ; pha PLAN không dùng; account_api_writes_today đếm một lần ghi / (người, camp,
   giây), chỉ client API.
F8 E2E-REAL-3 install đọc địa chỉ hộp SAU khi nhận khoá → machine.json + nhịp tim ép; không in hướng dẫn gmail_oauth
   thừa; lượt chạy đọc được địa chỉ → ghi lại machine.json.
F9 E2E-REAL-6/7 xem trước install: Windows không in crontab, máy khác KHÔNG HỖ TRỢ; install --yes ngoài Windows bị
   từ chối TRƯỚC khi xin khoá; khoá của máy khác còn hạn → "SẼ BỊ TỪ CHỐI".
F10 E2E-REAL-5 lịch đã cài + lần tự cập nhật sau pull lỗi → preflight cảnh báo [P1] (autoupdate.health).

Chạy riêng:  python scripts/uac_autopilot/selftest.py --area multimachine_fix
"""
from __future__ import annotations

import contextlib
import io
import json
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from uac_autopilot import types as T  # noqa: E402
from uac_autopilot import fakes  # noqa: E402
from uac_autopilot._selftests import Harness  # noqa: E402

CODE = fakes.FAKE_CODE
OTHER = fakes.FAKE_OTHER_CODE
D = fakes.FAKE_DOMAIN
BOSS, BOSS2 = f"boss@{D}", "boss.rieng@thu-rieng.test"      # người duyệt toàn cục: địa chỉ công ty + địa chỉ thứ hai
OWNER, LEAD1, LEAD2 = f"owner@{D}", f"lead1@{D}", f"lead2@{D}"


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


def _CL():
    from autopilot_core import claims as CL
    return CL


def _people_file(fr: fakes.FakeRoot, directory: dict[str, Any]) -> None:
    (Path(fr.root) / "config" / "autopilot_people.json").write_text(
        json.dumps({"_doc": "giả", "directory": directory}, ensure_ascii=False), encoding="utf-8")


def _shared_all() -> dict[str, Any]:
    return {"ZzLead1": LEAD1, "ZzLead2": LEAD2, "ZzOwner": OWNER, "ZzBoss": [BOSS, BOSS2]}


def _core() -> dict[str, Any]:
    return fakes.sample_core_settings(super_approvers=("ZzBoss",), always_cc=("ZzBoss",))


def _text(msg: Any) -> str:
    return msg.get_body(preferencelist=("plain",)).get_content()


def _addrs(v: Any) -> set[str]:
    return {a.strip().lower() for a in str(v or "").split(",") if a.strip()}


def _token(box: fakes.FakeMailbox, k: int = -1) -> str:
    import re
    m = re.search(rf"KICHHOAT {CODE} ([A-Z2-7]{{10}})", _text(box.sent[k]["msg"]))
    return m.group(1) if m else ""


class FakeClaims:
    """Sổ khoá giả: holds trả file khoá `claim`; download_mirror chép `mirror_src`; ghi lại mọi lời gọi."""

    def __init__(self, *, claim: Optional[dict] = None, held: bool = True, mirror_src: Optional[Path] = None,
                 stops: Optional[list] = None, view: Optional[list] = None, hb_raise: bool = False) -> None:
        self.cur, self.held, self.mirror_src = claim, held, mirror_src
        self.stops, self.view, self.hb_raise = list(stops or []), list(view or []), hb_raise
        self.calls: list[tuple] = []
        self.claimed = False

    def holds(self, net: str, code: str, *, fetch: bool = True, **kw: Any) -> Any:
        self.calls.append(("holds", net, code, fetch))
        return _CL().HoldResult(self.held, "giả", self.cur)

    def status(self, network: Any = None, product: Any = None, fetch: bool = True, **kw: Any) -> Any:
        self.calls.append(("status", network, product, fetch))
        return _CL().StatusResult(True, False, True, "tip", [dict(c) for c in self.view])

    def claim(self, net: str, code: str, **kw: Any) -> Any:
        self.calls.append(("claim", net, code))
        self.claimed = True
        return _CL().ClaimResult(True, "acquired", f"ĐÃ NHẬN khoá {net} {code}.", claim=self.cur, written=True)

    def heartbeat(self, net: str, code: str, *, force: bool = False, mirror_files: Any = None, **kw: Any) -> Any:
        self.calls.append(("heartbeat", net, code, force, sorted(mirror_files or {}) if mirror_files else None,
                           kw.get("imported_from")))
        if self.hb_raise:
            raise RuntimeError("git hỏng (giả)")
        return _CL().ClaimResult(True, "heartbeat", "đã gia hạn (giả)", claim=self.cur, written=True)

    def release(self, net: str, code: str, *, reason: str, mirror_files: Any = None, **kw: Any) -> Any:
        self.calls.append(("release", net, code, reason, sorted(mirror_files or {}) if mirror_files else None,
                           kw.get("imported_from")))
        return _CL().ClaimResult(True, "released", "ĐÃ NHẢ (giả)")

    def download_mirror(self, net: str, code: str, dest: Any, *, fetch: bool = True, **kw: Any) -> Any:
        self.calls.append(("download", net, code, fetch))
        if self.mirror_src is not None and self.mirror_src.exists():
            shutil.copytree(self.mirror_src, dest, dirs_exist_ok=True)
        return SimpleNamespace(ok=True, message="", source={"host": "MAY-CU", "machine_id": "m-cu"},
                               manifest={"commit": "1" * 40, "files": {}}, commit="2" * 40)

    def request_stop(self, net: str, code: str, *, reason: str, by: str = "", via: str = "cli", **kw: Any) -> Any:
        self.calls.append(("request_stop", net, code, by, via, reason))
        return _CL().ClaimResult(True, "stop_requested", "ĐÃ GHI yêu cầu DỪNG (giả)", written=True)

    def stop_requests(self, net: str, code: str, *, since: Any = None, fetch: bool = False, **kw: Any) -> list:
        self.calls.append(("stop_requests", net, code, fetch))
        return [dict(x) for x in self.stops]

    def ops(self, name: str) -> list[tuple]:
        return [c for c in self.calls if c[0] == name]


def _machine(root: Path, **kw: Any) -> str:
    from autopilot_core import machine as MC
    return str(MC.ensure_machine_config(root=root, **kw).get("machine_id"))


def _old_mirror(dest: Path, *, bad: bool = False) -> None:
    """Bản sao sổ của MÁY CŨ (khoá sổ khác): một dòng KILL đang hiệu lực."""
    from uac_autopilot import ledger as L
    with fakes.fake_root(dest.parent / (dest.name + "_old")):
        old_key = bytes(reversed(fakes.FAKE_SECRET_KEYS["ledger"]))
        L.append(CODE, {"event": "KILL", "run_id": "r", "actor": "human:ZzLead1", "note": "DUNG qua email",
                        "detail": {"scope": CODE, "source": "email", "by": "ZzLead1"}}, key=old_key,
                 now=_E().NOW - timedelta(days=2))
        for rel, f in L.mirror_files(CODE).items():
            out = dest / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            data = f.read_bytes()
            if bad:
                data = data.replace(f'"product": "{CODE}"'.encode(), b'"product": "YY"')
            out.write_bytes(data)


# ----------------------------------------------------------------------------- F1 MUST-1
def _t_directory(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from uac_autopilot import approvals as A
    from uac_autopilot import config as C
    # (a) GỘP email theo handle: danh bạ cục bộ chỉ ghi 1 địa chỉ của ZzBoss, file chung ghi 2
    raw = fakes.sample_approvers()
    raw["approvers"]["ZzBoss"] = {"emails": [BOSS], "max_tier": "T3", "products": ["ALL"]}
    with fakes.fake_root(tmp / "f1a", control_mode="APPROVE", approvers=raw, core_settings=_core()) as fr:
        _people_file(fr, {"ZzBoss": [BOSS, BOSS2]})
        s = E._session(T.RunSlot.MAIN, E.NOW)
        e = s.directory.approvers.get("ZzBoss") if s.directory else None
        h.check("F1 (a) email GỘP theo handle: cục bộ 1 địa chỉ ∪ chung 2 → đủ 2 (không thay thế), bậc cục bộ giữ",
                e is not None and e.emails == [BOSS, BOSS2.lower()] and e.max_tier is T.ActionClass.T3
                and s.directory.origin.get("ZzBoss") == "local", str(e))
        h.check("F1 (a) always_cc Cc đủ 2 địa chỉ (danh bạ hợp nhất)", R.always_cc_emails(s) == [BOSS, BOSS2.lower()],
                str(R.always_cc_emails(s)))
    # (b)(e) máy MỚI: không có approvers.json — chỉ danh bạ chung
    with fakes.fake_root(tmp / "f1b", control_mode="APPROVE", with_approvers=False, core_settings=_core()) as fr:
        _people_file(fr, _shared_all())
        h.check("F1 (đối chứng) danh bạ cục bộ không có trên máy", C.load_approvers() is None)
        s0 = E._session(T.RunSlot.ADHOC, E.NOW)
        d = s0.directory
        h.check("F1 (b) máy mới: vẫn có danh bạ (hợp nhất từ file chung); người duyệt toàn cục = T3 ALL, người trong "
                "control = bậc control; allowed_domains = approval.company_domains",
                d is not None and d.approvers["ZzBoss"].max_tier is T.ActionClass.T3
                and d.approvers["ZzBoss"].products == ["ALL"] and d.approvers["ZzLead2"].max_tier is T.ActionClass.T2
                and d.approvers["ZzLead1"].products == [CODE] and d.allowed_domains == [D]
                and d.origin.get("ZzBoss") == "shared", str(d)[:300])
        h.check("F1 (b) kích hoạt kiểm được (NOT_ACTIVATED, không UNVERIFIABLE) — máy tự xin KICHHOAT",
                s0.activation.status is T.ActivationStatus.NOT_ACTIVATED, s0.activation.status.value)
        h.check("F1 (d) preflight_people: người duyệt toàn cục / always_cc chỉ có ở danh bạ chung → KHÔNG lỗi",
                A.preflight_people(d, C.approval_people(s0.policy), CODE) == []
                and A.preflight_control_people(d, s0.control, CODE) == [],
                str(A.preflight_people(d, C.approval_people(s0.policy), CODE)))
        h.check("F1 mã khoá kích hoạt: người chỉ có ở danh bạ chung KHÔNG vào authority_limits (máy có / không có danh "
                "bạ cục bộ cùng quyền → cùng mã)",
                C.authority_limits(d) == {} and C.approvers_sha(s0.control, d) == C.approvers_sha(s0.control, None))
        box = fakes.FakeMailbox(always_cc=R.always_cc_emails(s0))
        r0 = R.request_activation(s0, box)
        to2 = _addrs(box.sent[1]["msg"]["To"]) if len(box.sent) > 1 else set()
        h.check("F1 (c) thư đề nghị KICHHOAT 1/2 + 2/2 tới người T3 qua danh bạ hợp nhất — đủ 2 địa chỉ người duyệt "
                "toàn cục", r0.get("sent") and len(box.sent) == 2 and {BOSS, BOSS2.lower(), OWNER} <= to2,
                f"{r0} {to2}")
        tok, thread = _token(box), box.sent[1]["threadId"]
        box.add_reply(from_addr="ke.la@thu-rieng.test", text=f"KICHHOAT {CODE} {tok}", thread_id=thread,
                      received_at=E.NOW + timedelta(minutes=5))
        sp = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=10))
        R.cycle(sp, mailbox=box)
        h.check("F1 (đối chứng) địa chỉ KHÔNG ghi tên, cùng domain ngoài công ty → từ chối (DOMAIN), không kích hoạt",
                not any(x.get("event") == "CONTROL_ACTIVATE" for x in sp.lines)
                and any("DOMAIN" in str((x.get("detail") or {}).get("text") or "") for x in sp.lines),
                str([(x.get("event"), (x.get("detail") or {}).get("code")) for x in sp.lines][-5:]))
        box.add_reply(from_addr=BOSS2, text=f"KICHHOAT {CODE} {tok}", thread_id=thread,
                      received_at=E.NOW + timedelta(minutes=15))
        sp2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30))
        R.cycle(sp2, mailbox=box)
        act = [x for x in sp2.lines if x.get("event") == "CONTROL_ACTIVATE"]
        h.check("F1 (e) máy mới KHÔNG approvers.json: người duyệt toàn cục trả lời KICHHOAT từ địa chỉ thứ hai → được "
                "nhận (CONTROL_ACTIVATE by ZzBoss) → ACTIVE",
                len(act) == 1 and (act[0].get("approval") or {}).get("by") == "ZzBoss"
                and sp2.activation.status is T.ActivationStatus.ACTIVE, json.dumps(act)[:300])
        box2 = fakes.FakeMailbox(always_cc=R.always_cc_emails(sp2))
        built = {"email": (f"Synthetic {CODE} UAC Autopilot", "<html><body><p>x</p></body></html>", "nội dung"),
                 "hoan_ids": []}
        R.send_daily(sp2, built, box2)
        m = box2.sent[0]["msg"] if box2.sent else None
        h.check("F1 (e) thư ngày Cc đủ 2 địa chỉ của người always_cc (máy mới, danh bạ chung)",
                m is not None and {BOSS, BOSS2.lower()} <= _addrs(m["Cc"]) | _addrs(m["To"]),
                f"{m['To'] if m else ''} | {m['Cc'] if m else ''}")


# ----------------------------------------------------------------------------- F2 + F3 MUST-2 / MUST-3
def _t_mirror(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from uac_autopilot import config as C
    from uac_autopilot import ledger as L
    src = tmp / "f2_mirror"
    _old_mirror(src)
    bad = tmp / "f2_bad"
    _old_mirror(bad, bad=True)
    with fakes.fake_root(tmp / "f2", control_mode="APPROVE") as fr:
        root = Path(fr.root)
        mid = _machine(root, handle="ZzOwner")
        foreign = {"status": "ACTIVE", "holder": {"machine_id": mid, "host": "MAY-NAY"},
                   "mirror": {"holder": {"machine_id": "m-cu", "host": "MAY-CU"}, "at": "2026-11-03T00:00:00Z"}}
        fb = FakeClaims(claim=foreign, mirror_src=bad)
        R.claim_heartbeat(CODE, claims_mod=fb)
        hb = fb.ops("heartbeat")[-1]
        h.check("F2 MUST-2 bản sao của máy KHÁC + nhập lỗi → KHÔNG đẩy bản sao của máy này (chỉ gia hạn), "
                "imported_from None", hb[4] is None and hb[5] is None and fb.ops("download")
                and L.read(CODE) == [], str(hb))
        fc = FakeClaims(claim=foreign, mirror_src=src)
        L.append(CODE, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "dòng riêng (mới hơn)",
                        "detail": {"p": "P2", "code": "X", "text": "riêng"}}, key=C.load_secret_key("ledger"),
                 now=E.NOW)
        res = R.claim_heartbeat(CODE, claims_mod=fc)
        hb = fc.ops("heartbeat")[-1]
        st = L.load_state(CODE, key=C.load_secret_key("ledger"), now=E.NOW)
        h.check("F2 MUST-2 bản sao của máy KHÁC → NHẬP trước (IMPORT + KILL của máy cũ, kể cả khi sổ máy này có dòng "
                "mới hơn — SAFETY-2) rồi mới đẩy, imported_from = máy đó",
                hb[5] == "m-cu" and hb[4] and st.kill.active and any(x["event"] == "IMPORT" for x in L.read(CODE))
                and "MUST-2" in str((getattr(res, "mirror_plan", None) or {}).get("note") or ""), str(hb))
        own = dict(foreign, mirror={"holder": {"machine_id": mid}})
        fo = FakeClaims(claim=own)
        R.claim_heartbeat(CODE, claims_mod=fo, force=True)
        hb = fo.ops("heartbeat")[-1]
        h.check("F2 bản sao của CHÍNH máy → đẩy thẳng (không tải), imported_from None, force giữ nguyên",
                hb[3] is True and hb[4] and hb[5] is None and not fo.ops("download"), str(hb))
        fl = FakeClaims(claim={"status": "ACTIVE", "holder": {"machine_id": "m-khac"},
                               "mirror": {"holder": {"machine_id": "m-cu"}}}, held=False, mirror_src=src)
        R.claim_heartbeat(CODE, claims_mod=fl)
        hb = fl.ops("heartbeat")[-1]
        h.check("F2 máy KHÔNG giữ khoá → không nhập, không đẩy bản sao", hb[4] is None and not fl.ops("download"),
                str(hb))
        s1 = R.open_session(CODE, now=E.NOW, dry_run=True)
        fu = FakeClaims(claim=foreign, mirror_src=src)
        from autopilot_core import taskreg as TR
        R.uninstall(s1, yes=True, claims_mod=fu, taskreg_runner=TR.FakeRunner(), platform="win32")
        rel = next((c for c in fu.ops("release") if c[2] == CODE), ())
        h.check("F2 uninstall: nhả khoá kèm bản sao + imported_from (bản sao trên nhánh của máy khác đã nhập)",
                rel and rel[4] and rel[5] == "m-cu", str(rel))
        # ---------------- F3 MUST-3
        seq0 = R.ledger_last_seq(CODE)
        fp = FakeClaims(claim=own)
        h.check("F3 không có dòng mới → không đẩy", R.push_mirror_after_run(CODE, seq0, claims_mod=fp) is None
                and not fp.ops("heartbeat"))
        L.append(CODE, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "thường",
                        "detail": {"p": "P3", "code": "X", "text": "thường"}}, key=C.load_secret_key("ledger"),
                 now=E.NOW + timedelta(minutes=1))
        h.check("F3 chỉ dòng thường (ALERT) → không đẩy", R.push_mirror_after_run(CODE, seq0, claims_mod=fp) is None
                and not fp.ops("heartbeat"))
        for ev, extra in (("STRUCT_CREATED", None), ("CONTROL_ACTIVATE", None)):
            pass
        L.append(CODE, {"event": "RESUME", "run_id": "r", "actor": "human:ZzOwner", "note": "TIEPTUC",
                        "detail": {"scope": CODE, "by": "ZzOwner"}}, key=C.load_secret_key("ledger"),
                 now=E.NOW + timedelta(minutes=2))
        pm = R.push_mirror_after_run(CODE, seq0, claims_mod=fp)
        hb = fp.ops("heartbeat")[-1] if fp.ops("heartbeat") else ()
        h.check("F3 MUST-3 lượt có dòng quan trọng (RESUME) → heartbeat(force=True) đẩy bản sao NGAY",
                pm and pm["ok"] and pm["events"] == ["RESUME"] and hb and hb[3] is True and hb[4], str(pm))
        fx = FakeClaims(claim=own, hb_raise=True)
        pm2 = R.push_mirror_after_run(CODE, seq0, claims_mod=fx)
        h.check("F3 sổ khoá lỗi khi đẩy → không ném, trả ok=False (lượt không hỏng)", pm2 and not pm2["ok"], str(pm2))
        pushed_before = dict(own, mirror={"holder": {"machine_id": mid}, "at": E.NOW.isoformat()})
        fr2 = FakeClaims(claim=pushed_before)
        R.claim_heartbeat(CODE, claims_mod=fr2)
        hb = fr2.ops("heartbeat")[-1]
        h.check("F3 MUST-3 lần đẩy trước lỗi (sổ có RESUME sau mirror.at) → nhịp tim ĐẦU lượt sau tự ép đẩy lại",
                hb[3] is True and hb[4], str(hb))
        fresh = dict(own, mirror={"holder": {"machine_id": mid},      # đẩy SAU mọi dòng (kể cả IMPORT giờ thật ở F2)
                                  "at": (datetime.now(timezone.utc) + timedelta(days=1)).isoformat()})
        fr3 = FakeClaims(claim=fresh)
        R.claim_heartbeat(CODE, claims_mod=fr3)
        h.check("F3 bản sao đã có mọi sự kiện quan trọng → nhịp tim thường (không ép)",
                fr3.ops("heartbeat")[-1][3] is False, str(fr3.ops("heartbeat")))
        # lệnh `kill` qua _dispatch → đẩy bản sao sau lệnh
        hold = _CL().HoldResult(True, "máy này giữ khoá (giả)", own)
        fk = FakeClaims(claim=own)
        ns = R._sub_parser("kill").parse_args(["--reason", "thử MUST-3", "--by", "ZzOwner"])
        with _patched(C, claim_hold=lambda code, **k: hold), _patched(R, _claims_mod=lambda: fk, _now=lambda: E.NOW), \
                contextlib.redirect_stdout(io.StringIO()):
            rc = R._dispatch(CODE, "kill", ns)
        hb = fk.ops("heartbeat")[-1] if fk.ops("heartbeat") else ()
        h.check("F3 MUST-3 `kill` (dòng KILL mới) qua _dispatch → đẩy bản sao ngay sau lệnh (force)",
                rc == 0 and hb and hb[3] is True and any(x["event"] == "KILL" for x in L.read(CODE)[-2:]), str(hb))


# ----------------------------------------------------------------------------- F4 MAIL-ACTIVATION-1
def _t_activation_handover(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from uac_autopilot import config as C
    from uac_autopilot import ledger as L
    raw = fakes.sample_approvers()
    mirror = tmp / "f4_mirror"
    tid = f"GA-{CODE}-20261101-9001"
    with fakes.fake_root(tmp / "f4a", control_mode="APPROVE", approvers=raw) as fra:
        sa = E._session(T.RunSlot.ADHOC, E.NOW)
        boxa = fakes.FakeMailbox()
        R.request_activation(sa, boxa)
        tok_a, th_a = _token(boxa), boxa.sent[1]["threadId"]
        k = C.load_secret_key("ledger")
        plan = {"test_id": tid, "split": "CAMP", "cell": fakes.CELL_M1, "market": "M1", "budget_daily": 400.0,
                "budget_total": 8400.0, "end_date": "2026-11-22"}
        from autopilot_core import testing as TS
        L.append(CODE, {"event": "TEST_REQUEST", "detail": {"test_id": tid, "product": CODE, "network": "GG",
                                                            "market": "M1", "requester": "ZzLead1", "source": "email",
                                                            "request": {"theme": "quiz"}}}, key=k, now=E.NOW)
        L.append(CODE, {"event": "TEST_PLAN", "detail": {"test_id": tid, "plan": plan,
                                                         "plan_sha256": TS.plan_sha256(plan),
                                                         "confirm_expires_at": "2026-11-07T03:00:00+00:00"}},
                 key=k, now=E.NOW + timedelta(minutes=1))
        L.append(CODE, {"event": "NOTIFIED", "actor": "system", "note": "phiếu test (máy cũ)",
                        "detail": {"kind": R.TEST_TICKET_KIND, "test_id": tid, "state": "PLANNED",
                                   "thread_id": "thread-cu"}}, key=k, now=E.NOW + timedelta(minutes=2))
        for rel, f in L.mirror_files(CODE).items():
            out = mirror / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(f.read_bytes())
        assert fra
    with fakes.fake_root(tmp / "f4b", control_mode="APPROVE", approvers=raw) as frb:
        sd = frb.secrets_dir()      # máy B: khoá HMAC KHÁC máy A (mã của A không kiểm được trên B)
        for name in T.SECRET_KEY_NAMES:
            (sd / f"{name}-hmac.key").write_text(bytes(reversed(fakes.FAKE_SECRET_KEYS[name])).hex(), encoding="utf-8")
        kb = C.load_secret_key("ledger")
        imp = L.import_mirror(CODE, mirror, key=kb, now=E.NOW + timedelta(hours=1),
                              source={"host": "PC-A", "machine_id": "m-aaaa"}, my_machine_id="m-bbbb")
        sb = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=2))
        h.check("F4 (chuẩn bị) B nhập sổ A (có đề nghị KICHHOAT + phiếu test A đã gửi)", imp["ok"]
                and any((x.get("detail") or {}).get("activation_request") for x in sb.lines), json.dumps(imp)[:200])
        boxt = fakes.FakeMailbox()
        R.send_test_tickets(sb, boxt)
        h.check("F4 MAIL-ACTIVATION-1 phiếu test PLANNED máy cũ đã gửi (dòng nhập) → máy B gửi lại phiếu (mã mới)",
                any(tid in str(x["msg"]["Subject"]) for x in boxt.sent), str([x["msg"]["Subject"] for x in boxt.sent]))
        sb = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=2))
        boxb = fakes.FakeMailbox()
        rb = R.request_activation(sb, boxb)
        tok_b = _token(boxb) if len(boxb.sent) >= 2 else ""
        h.check("F4 MAIL-ACTIVATION-1 đề nghị của máy CŨ (dòng nhập) không tính → B gửi đề nghị với mã của mình NGAY "
                "(không chờ hạn / renotify_days)", rb.get("sent") and len(boxb.sent) == 2 and tok_b and tok_b != tok_a,
                str(rb))
        boxb.add_reply(from_addr=OWNER, text=f"KICHHOAT {CODE} {tok_a}", thread_id=th_a,
                       received_at=E.NOW + timedelta(hours=2, minutes=5))
        sp = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=2, minutes=10))
        R.cycle(sp, mailbox=boxb)
        h.check("F4 KICHHOAT bằng mã của máy CŨ vào máy B → không kích hoạt (mã ký khoá máy cũ)",
                not any(x.get("event") == "CONTROL_ACTIVATE" for x in sp.lines)
                and sp.activation.status is not T.ActivationStatus.ACTIVE, sp.activation.status.value)
        boxb.add_reply(from_addr=OWNER, text=f"KICHHOAT {CODE} {tok_b}", thread_id=boxb.sent[1]["threadId"],
                       received_at=E.NOW + timedelta(hours=2, minutes=20))
        sp2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=2, minutes=30))
        R.cycle(sp2, mailbox=boxb)
        h.check("F4 KICHHOAT bằng mã của máy B → ACTIVE", sp2.activation.status is T.ActivationStatus.ACTIVE,
                sp2.activation.status.value)


# ----------------------------------------------------------------------------- F5 SAFETY-5
def _t_stop_relay(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from uac_autopilot import approvals as A
    from uac_autopilot import config as C
    from uac_autopilot import ledger as L
    with fakes.fake_root(tmp / "f5", control_mode="APPROVE") as fr:
        root = Path(fr.root)
        mid = _machine(root, handle="ZzOwner")
        k = C.load_secret_key("ledger")
        L.append(OTHER, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "máy này từng chạy YY",
                         "detail": {"p": "P3", "code": "X", "text": "x"}}, key=k, now=E.NOW - timedelta(days=3))
        view = [{"network": "GG", "product": OTHER, "status": "ACTIVE", "_mine": False,
                 "holder": {"host": "MAY-B", "user": "b", "machine_id": "m-bbbb"},
                 "mailbox": {"label": "bot-b", "address": "bot.b@example.test"}},
                {"network": "GG", "product": CODE, "status": "ACTIVE", "_mine": True,
                 "holder": {"host": "MAY-NAY", "machine_id": mid}}]
        fc = FakeClaims(view=view)
        with _patched(R, _claims_mod=lambda: fc):
            s = E._session(T.RunSlot.POLL, E.NOW)
            ho = R.handed_over_products(s)
            h.check("F5 sản phẩm đã bàn giao = có sổ cục bộ + khoá đang ở máy khác (nêu hộp mới)",
                    list(ho) == [OTHER] and "bot.b@example.test" in ho[OTHER], str(ho))
            box = fakes.FakeMailbox()
            box.add_reply(from_addr=LEAD1, text=f"DUNG {OTHER}", thread_id="t-cu-1",
                          subject=f"Re: [UAC-BAO-CAO] {OTHER} báo cáo ngày", received_at=E.NOW - timedelta(hours=1))
            box.add_reply(from_addr=LEAD2, text="Dừng giúp mình nhé, số đang xấu", thread_id="t-cu-2",
                          subject=f"Re: [UAC-BAO-CAO] {OTHER} báo cáo ngày", received_at=E.NOW - timedelta(minutes=50))
            box.add_reply(from_addr=f"gia.mao@{D}", text=f"DUNG {OTHER}", thread_id="t-cu-3", dkim="fail",
                          subject=f"Re: [UAC-BAO-CAO] {OTHER}", received_at=E.NOW - timedelta(minutes=40))
            R.read_inbox(s, box)
            ho_lines = [x for x in s.lines if (x.get("detail") or {}).get("code") == A.HANDED_OVER_STOP]
            stops = fc.ops("request_stop")
            replies = [x for x in box.sent if "bot.b@example.test" in _text(x["msg"])]
            h.check("F5 SAFETY-5 DUNG (cú pháp + câu 'dừng' tự nhiên) cho sản phẩm đã bàn giao → P1 HANDED_OVER_STOP, "
                    "chuyển yêu cầu dừng (claims.request_stop GG YY) cho cả hai thư",
                    len(ho_lines) == 2 and all((x.get("detail") or {}).get("p") == "P1" for x in ho_lines)
                    and len(stops) == 2 and all(c[1:3] == ("GG", OTHER) and c[4] == "mail" for c in stops),
                    f"{[(x.get('detail') or {}).get('code') for x in s.lines]} {stops}")
            h.check("F5 SAFETY-5 trả lời ĐÚNG người gửi: sản phẩm đã chuyển sang hộp mới (+ NOTIFIED HANDOVER_REDIRECT)",
                    len(replies) == 2 and {next(iter(_addrs(x["msg"]["To"]))) for x in replies} == {LEAD1, LEAD2}
                    and len([x for x in s.lines if (x.get("detail") or {}).get("kind")
                             == A.HANDOVER_REDIRECT_KIND]) == 2, str([x["msg"]["To"] for x in box.sent]))
            h.check("F5 người gửi KHÔNG qua kiểm (DKIM fail) → không chuyển yêu cầu dừng, không trả lời",
                    not any(c[3] and "gia.mao" in c[3] for c in stops) and len(stops) == 2
                    and not any("gia.mao" in str(x["msg"]["To"]) for x in box.sent))
            # (C) máy GIỮ khoá: yêu cầu dừng chuyển tiếp → KILL một lần; TIEPTUC sau đó thắng
            fc.stops = [{"id": "s1", "at": (E.NOW + timedelta(minutes=1)).isoformat(), "by": "ZzLead1",
                         "via": "mail", "reason": "thư DUNG vào hộp cũ"}]
            s2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=5))
            w = R.apply_stop_requests(s2)
            h.check("F5 SAFETY-5 máy giữ khoá đọc yêu cầu dừng chuyển tiếp → KILL (source relay) → sản phẩm DỪNG",
                    len(w) == 1 and s2.kill.active and (w[0].get("detail") or {}).get("relay_id") == "s1",
                    str(w)[:200])
            s3 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=10))
            h.check("F5 yêu cầu đã áp → không KILL lặp", R.apply_stop_requests(s3) == [])
            L.append(CODE, {"event": "RESUME", "run_id": "r", "actor": "human:ZzOwner", "note": "TIEPTUC",
                            "detail": {"scope": CODE, "by": "ZzOwner"}}, key=k, now=E.NOW + timedelta(minutes=20))
            fc.stops.append({"id": "s0", "at": E.NOW.isoformat(), "by": "x", "reason": "cũ hơn TIEPTUC"})
            s4 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30))
            h.check("F5 yêu cầu cũ hơn TIEPTUC → không dừng lại", R.apply_stop_requests(s4) == [] and not s4.kill.active)
    # (A) máy NHẬN khoá: báo đổi hộp MỘT lần sau IMPORT
    mirror = tmp / "f5_mirror"
    with fakes.fake_root(tmp / "f5a", control_mode="APPROVE"):
        L.append(CODE, {"event": "ALERT", "run_id": "r", "actor": "system", "note": "sổ máy cũ",
                        "detail": {"p": "P3", "code": "X", "text": "x"}}, key=bytes(reversed(
                            fakes.FAKE_SECRET_KEYS["ledger"])), now=E.NOW - timedelta(days=1))
        for rel, f in L.mirror_files(CODE).items():
            out = mirror / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(f.read_bytes())
    with fakes.fake_root(tmp / "f5b", control_mode="APPROVE"):
        L.import_mirror(CODE, mirror, key=C.load_secret_key("ledger"), now=E.NOW,
                        source={"host": "MAY-CU", "user": "cu", "machine_id": "m-cu"}, my_machine_id="m-moi")
        s = E._session(T.RunSlot.MAIN, E.NOW + timedelta(hours=1))
        box = fakes.FakeMailbox()
        w = R.send_handover_notice(s, box)
        t = _text(box.sent[0]["msg"]) if box.sent else ""
        h.check("F5 SAFETY-5 máy NHẬN khoá báo một lần: 'từ nay trả lời vào hộp <địa chỉ>; thư cũ từ hộp máy trước "
                "không còn hiệu lực'", len(w) == 1 and fakes.FAKE_BOT in t and "MAY-CU" in t and "KHÔNG còn hiệu lực" in t
                and "[UAC-BAN-GIAO]" in str(box.sent[0]["msg"]["Subject"]), t[:300])
        s2 = E._session(T.RunSlot.MAIN, E.NOW + timedelta(hours=2))
        h.check("F5 thư đổi hộp không gửi lặp", R.send_handover_notice(s2, fakes.FakeMailbox()) == [])


# ----------------------------------------------------------------------------- F6 SAFETY-6 + F7 SAFETY-7
def _t_write_time(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    from uac_autopilot import executor as X
    from uac_autopilot import guards as GU
    from uac_autopilot._selftests import selftest_guards as SG
    asked: list = []

    def lost(code: str, **kw: Any) -> Any:
        asked.append((code, kw.get("fetch")))
        return _CL().HoldResult(False, "khoá GG ZZ đã hết hạn lúc … (máy B takeover)")
    hold = _CL().HoldResult(True, "giữ lúc mở phiên", {"lease_until": "2026-11-04T03:35:00Z"})
    with _patched(C, claim_hold=lost):
        w = X._writer_authz({}, is_runner=True, hold=hold)
        w0 = X._writer_authz({}, is_runner=True)
        why = X.claim_lost_now(CODE, SimpleNamespace(claim_hold=hold))
    h.check("F6 SAFETY-6 writer trong tiến trình hỏi LẠI khoá (config.holds_claim fetch=False) mỗi lệnh ghi — mất khoá "
            "giữa lượt → False; không có sổ khoá (selftest tiêm is_runner) → True",
            w["holds_claim"](CODE) is False and w["is_runner"](CODE) is False and w0["holds_claim"](CODE) is True
            and asked and all(a == (CODE, False) for a in asked), str(asked))
    h.check("F6 SAFETY-6 executor.claim_lost_now nêu lý do mất khoá ngay trước lệnh ghi", "hết hạn" in why, why)
    # F7: G16 bộ đếm chung
    act, g = SG.build()
    g.account_holders = {fakes.FAKE_ACCOUNT: 2}
    cap = int(GU._pol(g, "caps.per_account_day"))
    r0 = GU.g16_rate(act, g)
    g.account_changes_live = {fakes.FAKE_ACCOUNT: cap}
    r1 = GU.g16_rate(act, g)
    actp, gp = SG.build(phase=T.Phase.PLAN)
    gp.account_holders, gp.account_changes_live = g.account_holders, g.account_changes_live
    r2 = GU.g16_rate(actp, gp, T.Phase.PLAN)
    h.check("F7 (đối chứng) không có bộ đếm chung: máy này 0 lần, trần chia 2 máy còn chỗ → PASS", r0.passed, r0.reason)
    h.check("F7 SAFETY-7 pha EXECUTE: tài khoản đã đủ trần ngày trên MỌI máy (lịch sử thay đổi live) → BLOCK dù bộ đếm "
            "máy này = 0", not r1.passed and "MỌI máy" in r1.reason, r1.reason)
    h.check("F7 pha PLAN không dùng bộ đếm live (không đọc Google lúc lập kế hoạch)", r2.passed, r2.reason)
    rows = [{"client_type": "GOOGLE_ADS_API", "user_email": "bot-a@x.test", "campaign.id": "501",
             "change_date_time": "2026-11-04 01:00:00"},
            {"client_type": "GOOGLE_ADS_API", "user_email": "bot-a@x.test", "campaign.id": "501",
             "change_date_time": "2026-11-04 01:00:00"},           # cùng một lần ghi (nhiều dòng tài nguyên)
            {"client_type": "GOOGLE_ADS_API", "user_email": "bot-b@x.test", "campaign.id": "777",
             "change_date_time": "2026-11-04 02:00:00"},           # bot máy KHÁC, sản phẩm khác cùng tài khoản
            {"client_type": "GOOGLE_ADS_WEB_CLIENT", "user_email": "nguoi@x.test", "campaign.id": "501",
             "change_date_time": "2026-11-04 02:30:00"}]
    seen: list = []
    cl = SimpleNamespace(read_change_events=lambda a, c, since: (seen.append((a, c, since)), rows)[1])
    n = X.account_api_writes_today(cl, fakes.FAKE_ACCOUNT, g)
    h.check("F7 account_api_writes_today: đọc CẢ tài khoản (campaign None) từ đầu ngày tài khoản, đếm mỗi lần ghi API "
            "một lần (mọi máy), bỏ sửa tay trên web", n == 2 and seen and seen[0][1] is None, f"{n} {seen}")
    cl2 = SimpleNamespace(read_change_events=lambda *a: (_ for _ in ()).throw(RuntimeError("lỗi đọc")))
    h.check("F7 đọc lỗi → None (G16 giữ trần chia máy như trước)", X.account_api_writes_today(cl2, "1", g) is None)


# ----------------------------------------------------------------------------- F8 + F9 install
def _t_install(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from autopilot_core import machine as MC
    from autopilot_core import taskreg as TR
    with fakes.fake_root(tmp / "f8", control_mode="APPROVE") as fr:
        root = Path(fr.root)
        fc = FakeClaims(claim={"status": "ACTIVE"})

        def gated_reader(label: str) -> str:
            # như send_email.assert_mailbox_allowed(bot_ok=True): nhãn của máy là hộp bot CHỈ khi machine.json đã ghi
            # nhãn đó VÀ máy đã giữ khoá
            if not fc.claimed or (MC.machine_config(root) or {}).get("mailbox") != label:
                raise SystemExit(f"Hộp thư dùng chung '{label}' chưa gắn với sản phẩm nào")
            return "bot.may@example.test"
        s = R.open_session(CODE, now=E.NOW, dry_run=True)
        res = R.install(s, yes=True, mailbox="bot-may", handle="ZzOwner", claims_mod=fc,
                        taskreg_runner=TR.FakeRunner(), platform="win32", address_reader=gated_reader,
                        git_hooks=False)
        hb = fc.ops("heartbeat")
        h.check("F8 E2E-REAL-3 install đọc địa chỉ hộp SAU khi nhận khoá → machine.json có địa chỉ + nhịp tim ép ghi "
                "vào file khoá; không in hướng dẫn gmail_oauth thừa",
                res["ok"] and res["machine"]["mailbox_address"] == "bot.may@example.test"
                and (MC.machine_config(root) or {}).get("mailbox_address") == "bot.may@example.test"
                and any(c[3] is True for c in hb) and not res.get("mailbox_note"), json.dumps(res.get("machine")))
        MC.ensure_machine_config(mailbox_address="", root=root)
        hold = _CL().HoldResult(True, "giữ (giả)", {"status": "ACTIVE"})
        s2 = R.open_session(CODE, now=E.NOW, holds=lambda net, code, **k: hold, worktree=(True, E.COMMIT))
        if s2.ctx.mailbox_account != "bot-may":
            s2.ctx = __import__("dataclasses").replace(s2.ctx, mailbox_account="bot-may")
        R.mailbox_address(s2, fakes.FakeMailbox(address="bot.may@example.test"))
        h.check("F8 lượt chạy (máy giữ khoá) đọc được địa chỉ hộp → ghi lại machine.json (lượt sau vào file khoá)",
                (MC.machine_config(root) or {}).get("mailbox_address") == "bot.may@example.test",
                str(MC.machine_config(root)))
    # F9
    with fakes.fake_root(tmp / "f9", control_mode="APPROVE"):
        other = {"network": "GG", "product": CODE, "status": "ACTIVE", "_mine": False, "_expired": False,
                 "holder": {"host": "MAY-B", "user": "b", "machine_id": "m-b", "handle": "ZzLead2"},
                 "mailbox": {"label": "bot-b"}, "lease_until": "2026-11-06T00:00:00Z"}
        fc = FakeClaims(view=[other])
        s = R.open_session(CODE, now=E.NOW, dry_run=True)
        res = R.install(s, yes=False, claims_mod=fc)
        outw, outl = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(outw):
            R._print_install(res, yes=False, as_json=False, platform_name="win32")
        with contextlib.redirect_stdout(outl):
            R._print_install(res, yes=False, as_json=False, platform_name="linux")
        h.check("F9 E2E-REAL-6/7 xem trước: Windows KHÔNG in khối crontab; máy không phải Windows: KHÔNG HỖ TRỢ (không "
                "in lịch thay thế, không xin khoá)",
                "crontab" not in outw.getvalue() and "KHÔNG HỖ TRỢ" not in outw.getvalue()
                and "KHÔNG HỖ TRỢ" in outl.getvalue() and "crontab" not in outl.getvalue(), outl.getvalue()[-300:])
        fc2 = FakeClaims()
        bad = ""
        try:
            R.install(s, yes=True, claims_mod=fc2, platform="linux", register_loop=False)
        except T.ConfigError as exc:
            bad = str(exc)
        h.check("F9 E2E-REAL-6 install --yes trên máy không phải Windows → TỪ CHỐI TRƯỚC khi xin khoá (0 claim)",
                "Windows" in bad and not fc2.ops("claim") and not fc2.claimed, bad)
        # E2E-REAL-5: lịch đã cài + lần tự cập nhật sau pull lỗi → preflight / cảnh báo đầu thư ngày (autoupdate.health)
        import sys as _sys
        from autopilot_core import autoupdate as AU, taskreg as TR
        from uac_autopilot import config as C
        root = Path(C._claims_root())
        h.check("F10 (đối chứng) máy chưa cài lịch → không cảnh báo lịch", R.schedule_health_problems() == [],
                str(R.schedule_health_problems()))
        TR.record_install(root, "GG", CODE, TR.plan(root, "GG", CODE, python=_sys.executable), python=_sys.executable)
        lp = root.joinpath(*AU.LAST_REL)
        lp.parent.mkdir(parents=True, exist_ok=True)
        lp.write_text(json.dumps({"ok": False, "hook": "post-merge", "at": "2026-11-15T01:00:00Z",
                                  "failed": ["GG:ZZ: đăng ký lại lỗi (giả)"]}), encoding="utf-8")
        w = R.preflight_warnings(s)
        h.check("F10 E2E-REAL-5 lịch đã cài, lần tự cập nhật sau pull LỖI → preflight cảnh báo [P1] Lịch Task Scheduler",
                any(x.startswith("[P1] Lịch Task Scheduler") for x in w), str(w)[-400:])
        # MAC-REAL-10: máy Mac (installed.json ghi nền darwin) → "Lịch launchd (LaunchAgent) của máy", không ghi cứng
        # "Task Scheduler" (macOS không có) — cả preflight lẫn dòng cảnh báo đầu thư ngày dùng chung schedule_label
        TR.record_install(root, "GG", CODE, TR.plan(root, "GG", CODE, python=_sys.executable), python=_sys.executable,
                          platform="darwin")
        wm = R.preflight_warnings(s)
        # (thân dòng do autoupdate.health dựng theo nền ĐANG chạy — selftest chạy trên Windows; trên Mac thật là launchd)
        h.check("F10 MAC-REAL-10 nền darwin trong installed.json → preflight '[P1] Lịch launchd (LaunchAgent) của máy', "
                "không dòng nào mở đầu 'Lịch Task Scheduler'",
                R.schedule_label() == "Lịch launchd (LaunchAgent) của máy"
                and any(x.startswith("[P1] Lịch launchd (LaunchAgent) của máy:") for x in wm)
                and not any(x.split("] ", 1)[-1].startswith("Lịch Task Scheduler") for x in wm), str(wm)[-400:])
        TR.record_install(root, "GG", CODE, TR.plan(root, "GG", CODE, python=_sys.executable), python=_sys.executable,
                          platform="win32")
        h.check("F10 MAC-REAL-10 nền win32 → 'Lịch Task Scheduler của máy'",
                R.schedule_label() == "Lịch Task Scheduler của máy", R.schedule_label())
        h.check("F9 E2E-REAL-7 bước 3: khoá ACTIVE còn hạn của máy khác → 'SẼ BỊ TỪ CHỐI' nêu máy đang giữ",
                "SẼ BỊ TỪ CHỐI" in outw.getvalue() and "MAY-B" in outw.getvalue(), outw.getvalue()[:600])
        exp = R._install_verdict(dict(other, _expired=True))
        h.check("F9 khoá quá hạn → chỉ nhận bằng --takeover --reason; của máy này → làm mới; trống → nhận",
                "--takeover" in exp and "LÀM MỚI" in R._install_verdict(dict(other, _mine=True))
                and "NHẬN" in R._install_verdict(None), exp)


def run(tmp: Path) -> T.SelftestResult:
    import os
    h = Harness("multimachine_fix", verbose=os.environ.get("UAC_SELFTEST_VERBOSE") == "1")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    with fakes.no_network():
        for name, fn in (("F1 danh bạ hợp nhất (MUST-1)", _t_directory), ("F2/F3 bản sao sổ (MUST-2/3)", _t_mirror),
                         ("F4 mã máy cũ sau bàn giao", _t_activation_handover), ("F5 DUNG lạc hộp", _t_stop_relay),
                         ("F6/F7 khoá + trần theo giờ ghi", _t_write_time), ("F8/F9 install", _t_install)):
            h.guarded(name, lambda fn=fn: fn(h, tmp))
    return h.result()


if __name__ == "__main__":
    import os
    import tempfile
    if sys.platform == "win32":
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    os.environ.setdefault("UAC_SELFTEST_VERBOSE", "1")
    os.environ.setdefault("UAC_AUTOPILOT_SELFCHECK_CHILD", "1")
    with tempfile.TemporaryDirectory(prefix="uac_mmfix_") as d:
        r = run(Path(d))
    print(f"multimachine_fix: {r.passed}/{r.total}")
    for x in r.failures:
        print("  ✗", x)
    sys.exit(0 if r.passed == r.total and r.total else 1)
