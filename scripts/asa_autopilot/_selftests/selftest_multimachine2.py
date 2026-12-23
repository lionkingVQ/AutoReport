"""Selftest nhóm multimachine2 — vòng phản biện 2 của ASA Autopilot nhiều máy (15/11/2026, fix:asa).

Offline tuyệt đối: gốc repo giả (fakes.fake_root), sổ khoá GIẢ (_selftests.CLAIMS — không git, không mạng; bản kê bản
sao sổ `CLAIMS.mirrors` mô phỏng luật MUST-2 của lõi: không đè bản sao của máy khác khi thiếu imported_from), Task
Scheduler GIẢ (taskreg.FakeRunner), hộp thư giả (fakes.FakeMailbox), client ASA giả. Mỗi phép thử đảo vá thì ĐỎ:
  MU1 (MUST-1) danh bạ HỢP NHẤT cho MỌI việc: gộp email theo handle (cục bộ ∪ chung, không thay thế); máy mới KHÔNG có
      approvers.json → người duyệt toàn cục trả lời KICHHOAT từ hộp cá nhân (đã ghi trong file chung) được NHẬN, địa
      chỉ chưa ghi cùng domain bị từ chối; DUNG từ hộp đó nhận; thư ngày + thư KICHHOAT tới đủ mọi địa chỉ; preflight
      không báo thiếu người chỉ có trong file chung. Thêm một lượt trên DỮ LIỆU THẬT đã commit (config/
      autopilot_people.json + approval_people của config/autopilot_core.json — không ghi tên/email nào trong mã).
  MP  (MUST-3) lượt KHÔNG phải MAIN có dòng ghi mới (KILL qua thư) → đẩy bản sao ngay (heartbeat force + file sổ);
      lượt không ghi gì → không đẩy; lỗi mạng → lượt vẫn xong, dấu chờ đẩy, lượt sau đẩy bù; `poll` (DUNG) cũng đẩy.
  SF1 (SAFETY-1) install: nhập bản sao lỗi / ngoài imported|noop|nothing → DỪNG trước khi đăng ký lịch (mã 7); bản
      sao không kiểm được (không phải lỗi mạng) → file KILL cục bộ; lỗi mạng → không KILL. Lượt (mọi slot, kể cả
      AFTERNOON sau `claims.py takeover`) có bản sao của máy khác chưa nhập → chỉ phanh/giảm + P1 BAN_GIAO, không đẩy
      bản sao đè lên; nhập khớp (dòng IMPORT + sha256) → bình thường, đẩy kèm imported_from.
  SF9 (SAFETY-9) — ở nhóm handover (H6).
  MA3 (MAIL-ACTIVATION-3) bàn giao: phiếu test chờ xác nhận → TEST_ABORT (BAN_GIAO), phiếu xem lại KPI → revoked_reviews;
      feasible gửi phiếu mới ngay (mốc renotify dời tới IMPORT); DUYET mã cũ báo rõ; báo cáo ngày nhắc; install không
      hứa "máy gửi lại phiếu".
  MA4 (MAIL-ACTIVATION-4) SELFCHECK của máy cũ (trước IMPORT) không mở lệnh tăng trên máy mới.
  MA6 (MAIL-ACTIVATION-6) báo cáo .md không chứa email (dòng DUNG ghi nhãn hộp); thư vẫn ghi địa chỉ.
  MA7 (MAIL-ACTIVATION-7) máy KHÔNG giữ khoá: dòng DUNG không chỉ hộp của máy này, nêu hộp (nhãn) của máy đang giữ.
  ST  (MAIL-ACTIVATION-2, gate 15/11/2026) (b) DUNG cho sản phẩm máy này ĐÃ BÀN GIAO (sổ cục bộ có, khoá ở máy khác)
      → chuyển yêu cầu dừng lên sổ khoá (request_stop via mail) + trả lời người gửi hộp mới + COMMAND DUNG_CHUYEN, sản
      phẩm của lượt KHÔNG bị dừng; người gửi không qua kiểm → không chuyển; mã không bàn giao → bỏ như cũ; (c) máy giữ
      khoá đọc yêu cầu dừng (stop_requests) → KILL source relay MỘT lần + P1, TIEPTUC sau thắng, yêu cầu mới hơn → KILL
      lại; (a) sau IMPORT của máy khác → MỘT thư [ASA-BAN-GIAO] đổi hộp, không lặp.
  PL  (E2E-REAL-5/6, gate) install --yes trên máy không phải Windows → từ chối TRƯỚC khi xin khoá (mã 2, 0 claim, 0
      task); lịch đã cài có lần tự cập nhật lỗi → schedule_health_problems P1 → dòng P1 đầu báo cáo ngày.
"""
from __future__ import annotations

import json
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from typing import Any

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import CLAIMS, Harness  # noqa: E402

CODE = fakes.FAKE_CODE
UTC = timezone.utc
PRIV_DOM = "thu-rieng.test"                      # domain hộp CÁ NHÂN (ngoài company_domains của gốc giả)
PRIV = f"boss.rieng@{PRIV_DOM}"


def _E():
    from asa_autopilot._selftests import selftest_e2e as E
    return E


def _P():
    from asa_autopilot._selftests import selftest_people as P
    return P


def _addrs(header: str) -> set:
    from email.utils import getaddresses
    return {a.lower() for _, a in getaddresses([header or ""]) if a}


def _inbound(frm: str, text: str) -> Any:
    from asa_autopilot.core import commands as C
    dom = frm.rsplit("@", 1)[-1]
    return C.InboundMail(from_addr=frm, subject="Re: ZZ", text=text, headers={}, message_id=f"<{uuid.uuid4().hex}@t>",
                         auth_results=f"mx.test; dkim=pass header.d={dom}")


def _rel_ledger(fr: Any, name: str = "2026-11.jsonl") -> str:
    from asa_autopilot import paths
    return (Path(paths.ledger_dir(CODE)).resolve().relative_to(Path(fr.root).resolve()) / name).as_posix()


# ----------------------------------------------------------------------------------------------- MU1 (MUST-1)
def _kichhoat_flow(h: Harness, tag: str, *, people: dict, directory: dict, handle: str, addrs: list[str],
                   sender: str, stranger: str) -> None:
    """Máy MỚI giữ khoá (ASA, ZZ), KHÔNG có danh bạ cục bộ; file chung = `directory`; approval_people = `people`.
    Lượt MAIN (SHADOW, chưa kích hoạt) → thư ngày + thư KICHHOAT; `handle` trả lời KICHHOAT từ `sender`."""
    from asa_autopilot import paths, run as RUN
    from asa_autopilot.fake_client import FakeAsaClient
    E, P = _E(), _P()
    box = fakes.FakeMailbox()
    saved = RUN.send_mail
    RUN.send_mail = box
    try:
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr, people=people)
            fr.write_json(fr.root / "config" / "autopilot_people.json", {"_doc": "selftest", "directory": directory})
            (fr.secrets_dir() / M.APPROVERS_FILE).unlink()                  # máy mới: chưa có approvers.json
            E._prep(fr)
            book = RUN.sender_book(CODE)["approvers"]
            ent = book.get(handle) or {}
            h.check(f"MU1 [{tag}] máy mới (không approvers.json): người duyệt toàn cục có bậc OWNER / ALL theo "
                    "super_approvers và ĐỦ mọi email trong file chung",
                    ent.get("tier") == "OWNER" and "ALL" in (ent.get("products") or [])
                    and set(ent.get("emails") or []) == {a.lower() for a in addrs}, json.dumps(ent))
            ok_l, miss = RUN.people_preflight(CODE, runner=False)
            h.check(f"MU1 [{tag}] preflight: người always_cc / duyệt toàn cục chỉ có trong file chung KHÔNG bị báo thiếu "
                    "(kể cả bậc OWNER/ALL)", not [x for x in miss if f"`{handle}`" in x], str(miss))
            client = FakeAsaClient.from_facts(RUN.build_run(CODE, now=E.NOW).facts)
            box.sent.clear()
            out = RUN.cycle(CODE, now=E.NOW, client=client, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
            rep = [m for m in box.sent if not m["subject"].startswith("[")]
            kh = [m for m in box.sent if "KICH-HOAT" in m["subject"]]
            want = {a.lower() for a in addrs}
            h.check(f"MU1 [{tag}] thư ngày (máy mới, SHADOW) Cc ĐỦ mọi địa chỉ của người luôn Cc",
                    len(rep) == 1 and want <= _addrs(rep[0]["cc"]) | _addrs(rep[0]["to"]),
                    str([(m["subject"], m["to"], m["cc"]) for m in box.sent]))
            h.check(f"MU1 [{tag}] thư KICHHOAT (1/2–2/2) tới ĐỦ mọi địa chỉ của người duyệt toàn cục",
                    kh and all(want <= _addrs(m["to"]) | _addrs(m["cc"]) for m in kh),
                    str([(m["subject"], m["to"], m["cc"]) for m in kh]))
            tok = next((c.get("token") for c in out.get("command_mails") or [] if c.get("verb") == "KICHHOAT"), "")
            ldir = Path(out["ledger_dir"])
            res0 = RUN.process_commands(CODE, [_inbound(stranger, f"KICHHOAT {CODE} {tok}")],
                                        now=E.NOW + timedelta(hours=1), ledger_dir=ldir,
                                        keys=dict(fakes.FAKE_SECRET_KEYS), fake=True, worktree_ok=True, sleep=E._noop)
            h.check(f"MU1 [{tag}] địa chỉ CHƯA ghi trong danh bạ (cùng domain cá nhân) trả lời KICHHOAT → TỪ CHỐI "
                    "(chỉ mở đúng địa chỉ đã ghi, không mở cả domain)", bool(tok) and res0 and not res0[0]["ok"],
                    str(res0))
            res = RUN.process_commands(CODE, [_inbound(sender, f"KICHHOAT {CODE} {tok}")],
                                       now=E.NOW + timedelta(hours=1), ledger_dir=ldir,
                                       keys=dict(fakes.FAKE_SECRET_KEYS), fake=True, worktree_ok=True, sleep=E._noop)
            acts = [x for x in E._lines() if x.get("event") == "ACTIVATE"]
            h.check(f"MU1 [{tag}] máy mới: người duyệt toàn cục trả lời KICHHOAT từ hộp đã ghi ngoài domain công ty → "
                    "NHẬN (ACTIVATE)", res and res[0]["ok"] and res[0].get("handle") == handle and acts
                    and acts[-1].get("handle") == handle, str(res))
            res2 = RUN.process_commands(CODE, [_inbound(sender, f"DUNG {CODE}")], now=E.NOW + timedelta(hours=2),
                                        ledger_dir=ldir, keys=dict(fakes.FAKE_SECRET_KEYS), fake=True,
                                        worktree_ok=True, sleep=E._noop)
            h.check(f"MU1 [{tag}] DUNG từ cùng hộp đó → DỪNG", res2 and res2[0]["ok"]
                    and any(x.get("event") == "KILL" for x in E._lines()), str(res2))
            _ = paths
    finally:
        RUN.send_mail = saved


def _t_people(h: Harness) -> None:
    from asa_autopilot import run as RUN
    P = _P()
    # (a) gộp email theo handle — danh bạ cục bộ chỉ 1 địa chỉ, file chung 2
    with fakes.fake_root(control=P._control()) as fr:
        P._setup(fr)
        fr.write_json(fr.root / "config" / "autopilot_people.json",
                      {"_doc": "selftest", "directory": {"ZzBoss": [P.BOSS, PRIV]}})
        got = RUN._emails_for(["ZzBoss"])
        h.check("MU1 danh bạ HỢP NHẤT: cục bộ ghi 1 địa chỉ + file chung 2 → người nhận có ĐỦ 2 (gộp, không thay thế)",
                got == [P.BOSS, PRIV], str(got))
        ent = RUN.sender_book(CODE)["approvers"].get("ZzBoss") or {}
        h.check("MU1 người gửi lệnh: handle có trong danh bạ cục bộ giữ bậc / sản phẩm CỤC BỘ, email = gộp",
                ent.get("tier") == "OWNER" and set(ent.get("emails") or []) == {P.BOSS, PRIV}, json.dumps(ent))
        ap = P._approvers()
        ap["approvers"]["ZzBoss"]["tier"] = "LEADER"
        fr.write_json(fr.secrets_dir() / M.APPROVERS_FILE, ap)
        h.check("MU1 bậc cục bộ THẤP hơn super_approvers vẫn là bậc hiệu lực (danh bạ cục bộ thuộc mã khoá; không nới)",
                (RUN.sender_book(CODE)["approvers"].get("ZzBoss") or {}).get("tier") == "LEADER")
    _kichhoat_flow(h, "giả", people={"super_approvers": ["ZzBoss"], "always_cc": ["ZzBoss"]},
                   directory={"ZzBoss": [P.BOSS, PRIV]}, handle="ZzBoss", addrs=[P.BOSS, PRIV], sender=PRIV,
                   stranger=f"nguoi.la@{PRIV_DOM}")
    # dữ liệu THẬT đã commit: người luôn Cc + duyệt toàn cục, mọi email của họ trong config/autopilot_people.json
    try:
        real_dir = json.loads((fakes.REAL_ROOT / "config" / "autopilot_people.json").read_text(encoding="utf-8"))
        real_core = json.loads((fakes.REAL_ROOT / "config" / "autopilot_core.json").read_text(encoding="utf-8"))
        real_pol = json.loads((fakes.REAL_ROOT / "config" / "asa_autopilot.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        h.check("MU1 [thật] đọc config/autopilot_people.json + autopilot_core.json", False, str(e))
        return
    ppl = {k: v for k, v in (real_core.get("approval_people") or {}).items() if not str(k).startswith("_")}
    sup, acc = list(ppl.get("super_approvers") or []), list(ppl.get("always_cc") or [])
    cands = [x for x in acc if x in sup]
    dirx = {k: v for k, v in (real_dir.get("directory") or {}).items() if not str(k).startswith("_")}
    handle = next((x for x in cands if dirx.get(x)), None)
    if handle is None:
        h.check("MU1 [thật] có người vừa luôn Cc vừa duyệt toàn cục, có email trong file chung", False, str(ppl))
        return
    addrs = [str(x).strip().lower() for x in (dirx[handle] if isinstance(dirx[handle], list) else [dirx[handle]])]
    company = {str(d).lower() for d in ((real_pol.get("global") or {}).get("company_domains") or [])}
    personal = [a for a in addrs if a.rsplit("@", 1)[-1] not in company]
    h.check("MU1 [thật] người luôn Cc có ≥ 2 địa chỉ trong file chung (công ty + cá nhân)", len(addrs) >= 2
            and bool(personal), f"{len(addrs)} địa chỉ, {len(personal)} ngoài domain công ty")
    sender = personal[0] if personal else addrs[0]
    _kichhoat_flow(h, "thật", people={"super_approvers": sup, "always_cc": acc}, directory=dirx, handle=handle,
                   addrs=addrs, sender=sender, stranger="nguoi.la@" + sender.rsplit("@", 1)[-1])


# ----------------------------------------------------------------------------------------------- MP (MUST-3)
def _t_mirror_push(h: Harness) -> None:
    from asa_autopilot import paths, run as RUN
    E, P = _E(), _P()
    box = fakes.FakeMailbox()
    saved_send, saved_fetch = RUN.send_mail, RUN.fetch_mail
    RUN.send_mail = box
    try:
        with fakes.fake_root(control=P._control()) as fr:
            client = P._world(fr)
            CLAIMS.write_kw.clear()
            out = RUN.cycle(CODE, now=E.NOW + timedelta(hours=1), client=client, sleep=E._noop, worktree_ok=True,
                            pull=False, report=False, force=True, slot=M.Slot.AFTERNOON,
                            mails=[E._mail(E.OWNER, f"DUNG {CODE}")])
            hb = [k for k in CLAIMS.write_kw if k[0] == "heartbeat"]
            h.check("MP lượt AFTERNOON có dòng ghi mới (KILL qua thư) → ĐẨY bản sao ngay: heartbeat force + file sổ "
                    "(không chờ nhịp tim 6 giờ của lượt MAIN)",
                    any(x.get("event") == "KILL" for x in E._lines()) and len(hb) == 1 and hb[0][3]["force"]
                    and hb[0][3]["files"] > 0 and (out.get("mirror_push") or {}).get("ok")
                    and "KILL" in (out.get("mirror_push") or {}).get("events", []),
                    f"{hb} {out.get('mirror_push')}")
            CLAIMS.write_kw.clear()
            out2 = RUN.cycle(CODE, now=E.NOW + timedelta(hours=2), client=client, sleep=E._noop, worktree_ok=True,
                             pull=False, report=False, force=True, slot=M.Slot.EVENING)
            h.check("MP lượt không có dòng ghi mới (sản phẩm đang dừng, chỉ RUN_DONE) → KHÔNG đẩy",
                    not [k for k in CLAIMS.write_kw if k[0] == "heartbeat"]
                    and (out2.get("mirror_push") or {}).get("action") == "none", str(out2.get("mirror_push")))
            CLAIMS.offline = True
            out3 = RUN.cycle(CODE, now=E.NOW + timedelta(hours=3), client=client, sleep=E._noop, worktree_ok=True,
                             pull=False, report=False, force=True, slot=M.Slot.POLL,
                             mails=[E._mail(E.OWNER, f"DUNG {CODE}")])
            CLAIMS.offline = False
            st3 = RUN._mirror_state(CODE)
            h.check("MP lỗi mạng khi đẩy → lượt VẪN xong (không ném), kết quả ok=False + mirror_state.pending",
                    out3.get("run") is not None and not (out3.get("mirror_push") or {}).get("ok")
                    and st3.get("pending") is True, f"{out3.get('mirror_push')} {st3}")
            CLAIMS.write_kw.clear()
            out4 = RUN.cycle(CODE, now=E.NOW + timedelta(hours=4), client=client, sleep=E._noop, worktree_ok=True,
                             pull=False, report=False, force=True, slot=M.Slot.EVENING)
            st4 = RUN._mirror_state(CODE)
            h.check("MP lượt sau (không dòng mới) thấy dòng KILL chưa tới bản sao → ĐẨY bù; mốc đã đẩy = đầu chuỗi sổ",
                    (out4.get("mirror_push") or {}).get("ok") and st4.get("pending") is False
                    and st4.get("pushed_head") == RUN._ledger_mark(CODE)["head"]
                    and [k for k in CLAIMS.write_kw if k[0] == "heartbeat" and k[3]["force"]],
                    f"{out4.get('mirror_push')} {st4}")
            # tiến trình bị ngắt SAU khi ghi mà TRƯỚC khi đẩy (mất điện): dòng ghi nằm trên đĩa, không có dấu chờ —
            # lượt sau vẫn đẩy (so với đầu chuỗi đã đẩy lần cuối, không chỉ với đầu lượt)
            from asa_autopilot.core import ledger as L
            L.append(paths.ledger_dir(CODE), [L.entry(M.LedgerEvent.KILL, product=CODE, source="selftest",
                                                      reason="lượt bị ngắt trước khi đẩy")],
                     key=fakes.FAKE_SECRET_KEYS["ledger"], now=E.NOW + timedelta(hours=5))
            CLAIMS.write_kw.clear()
            out5 = RUN.cycle(CODE, now=E.NOW + timedelta(hours=6), client=client, sleep=E._noop, worktree_ok=True,
                             pull=False, report=False, force=True, slot=M.Slot.EVENING)
            h.check("MP lượt bị ngắt giữa ghi và đẩy → lượt kế vẫn ĐẨY dòng KILL chưa tới bản sao",
                    (out5.get("mirror_push") or {}).get("ok") and "KILL" in (out5.get("mirror_push") or {}).get(
                        "events", []), str(out5.get("mirror_push")))
            # `poll` (lệnh thư ngoài cycle): DUNG → KILL → đẩy bản sao
            RUN.fetch_mail = lambda code, **_k: [E._mail(E.OWNER, f"DUNG {CODE}")]
            CLAIMS.write_kw.clear()
            import contextlib
            import io
            with contextlib.redirect_stdout(io.StringIO()):
                rc = RUN.main(["--product", CODE, "poll"])
            h.check("MP `run.py poll` xử lý DUNG (dòng KILL, không có lượt cycle) → đẩy bản sao ngay",
                    rc == 0 and [k for k in CLAIMS.write_kw if k[0] == "heartbeat" and k[3]["force"]
                                 and k[3]["files"] > 0], str(CLAIMS.write_kw))
            _ = paths
    finally:
        RUN.send_mail, RUN.fetch_mail = saved_send, saved_fetch
        CLAIMS.offline = False


# ----------------------------------------------------------------------------------------------- SF1 (SAFETY-1)
def _t_install_import(h: Harness) -> None:
    from asa_autopilot import handover as HO, paths, run as RUN
    from autopilot_core import claims as CL, taskreg as TR
    E = _E()
    cases = (("lỗi sha256 (bản sao bị sửa)", CL.MirrorResult(False, "products/ZZ/…/2026-11.jsonl: sha256 lệch manifest"),
              True),
             ("lỗi mạng", CL.MirrorResult(False, "không tới được remote", offline=True), False))
    for label, mr, want_kill in cases:
        with fakes.fake_root() as fr:
            fake = TR.FakeRunner()
            CLAIMS.download_mirror = (lambda net, code, dest, _mr=mr, **kw: _mr)
            out: list = []
            try:
                rc = RUN.cmd_install(CODE, yes=True, mailbox="bot-zz", handle="ZzOwner", runner=fake, platform="win32",
                                     git_hooks=False, address_of=lambda _l: "", out=out.append, now=E.NOW)
            finally:
                del CLAIMS.download_mirror
            txt = "\n".join(out)
            h.check(f"SF1 install: tải bản sao {label} → DỪNG TRƯỚC khi đăng ký lịch (mã 7, 0 task, không installed.json)",
                    rc == 7 and not fake.calls and "ASA:ZZ" not in (TR.load_installed(Path(fr.root)).get("entries") or {})
                    and "DỪNG CÀI" in txt, f"rc={rc}\n{txt}")
            h.check(f"SF1 install: {label} → file KILL cục bộ {'CÓ' if want_kill else 'KHÔNG'} (fail-closed khi bản sao "
                    "không kiểm được; lỗi mạng thì thử lại sau)", paths.kill_file(CODE).exists() == want_kill, txt)
    # nhập trả kết quả ngoài imported/noop/nothing (sổ cục bộ mới hơn — hai máy cùng ghi?) → cũng dừng
    with fakes.fake_root() as fr:
        fake = TR.FakeRunner()
        saved = HO.receive
        HO.receive = lambda *a, **k: HO.ImportResult(True, "local_newer", "sổ cục bộ MỚI hơn bản sao")
        out = []
        try:
            rc = RUN.cmd_install(CODE, yes=True, mailbox="bot-zz", handle="ZzOwner", runner=fake, platform="win32",
                                 git_hooks=False, address_of=lambda _l: "", out=out.append, now=E.NOW)
        finally:
            HO.receive = saved
        h.check("SF1 install: nhập trả local_newer (ok nhưng không nhập) → DỪNG trước lịch (mã 7, 0 task)",
                rc == 7 and not fake.calls, "\n".join(out))


def _mirror_doc(saved_doc: Any, mid: str, man: dict) -> Any:
    def doc(net: str, code: str, mine: bool = True) -> dict:
        d = saved_doc(net, code, mine)
        d["holder"]["machine_id"] = mid if mine else "selftest-other"
        d["mirror"] = dict(man)
        return d
    return doc


def _t_gate(h: Harness, tmp: Path) -> None:
    from asa_autopilot import handover as HO, paths, run as RUN
    from asa_autopilot.core import ledger as L
    from autopilot_core import machine as MC
    E, P = _E(), _P()
    box = fakes.FakeMailbox()
    saved_send = RUN.send_mail
    RUN.send_mail = box
    try:
        # ---- lượt AFTERNOON (máy nhận khoá bằng claims.py takeover — ngoài install): bản sao của máy khác chưa nhập
        with fakes.fake_root(control=P._control()) as fr:
            client = P._world(fr)                    # đã kích hoạt, LIVE, có lệnh tăng khi bình thường
            mid = MC.ensure_machine_config(handle="ZzOwner", root=fr.root)["machine_id"]
            man = {"holder": {"machine_id": "may-truoc", "host": "MAY-TRUOC"}, "at": "2026-11-07T08:00:00Z",
                   "commit": "c1", "files": {_rel_ledger(fr): {"sha256": "0" * 64}}}
            saved_doc = CLAIMS.claim_doc
            CLAIMS.claim_doc = _mirror_doc(saved_doc, mid, man)
            CLAIMS.mirrors[("ASA", CODE)] = man
            CLAIMS.calls.clear()
            CLAIMS.write_kw.clear()
            try:
                out = RUN.cycle(CODE, now=E.NOW, client=client, sleep=E._noop, worktree_ok=True, pull=False,
                                report=False, force=True, slot=M.Slot.AFTERNOON)
            finally:
                CLAIMS.claim_doc = saved_doc
            run = out["run"]
            ups = [a for a in run.actions if a.direction == M.Direction.UP and a.state in M.APPLIED_STATES]
            g = (run.facts.integrity or {}).get(RUN.HANDOVER_GATE)
            h.check("SF1 lượt AFTERNOON (không phải MAIN) thấy bản sao của máy khác chưa nhập → THỬ NHẬP ngay (tải bản sao)",
                    ("download_mirror", "ASA", CODE) in CLAIMS.calls, str(CLAIMS.calls))
            h.check("SF1 nhập không được → cổng 'handover' trượt: KHÔNG lệnh tăng nào áp (chỉ phanh/giảm) + P1 BAN_GIAO",
                    isinstance(g, dict) and not g.get("ok") and not run.facts.integrity_ok and not ups
                    and any(a.get("kind") == "BAN_GIAO" and a.get("priority") == "P1" for a in run.alerts),
                    f"{g} ups={len(ups)} {[a.get('kind') for a in run.alerts]}")
            h.check("SF1 không đẩy bản sao của máy này đè lên bản của máy trước (không heartbeat kèm file)",
                    not [k for k in CLAIMS.write_kw if k[0] == "heartbeat" and k[3]["files"]]
                    and (CLAIMS.mirrors[("ASA", CODE)]["holder"]["machine_id"] == "may-truoc"),
                    f"{CLAIMS.write_kw} {(out.get('mirror_push') or {}).get('action')}")
            hb = RUN.claim_heartbeat(CODE, now=E.NOW)
            h.check("SF1 claim_heartbeat (MAIN) khi chưa nhập được → action import_error, vẫn gia hạn khoá (không kèm "
                    "bản sao)", getattr(hb, "action", "") == "import_error" and getattr(hb, "gate", {}).get("ok") is False
                    and getattr(getattr(hb, "lease", None), "ok", False), str(hb))
        # ---- nhập KHỚP: sổ có dòng IMPORT nguồn = máy đẩy, sha256 file tháng khớp manifest → bình thường + imported_from
        with fakes.fake_root(control=P._control()) as fr:
            client = P._world(fr)
            mid = MC.ensure_machine_config(handle="ZzOwner", root=fr.root)["machine_id"]
            rel = _rel_ledger(fr)
            L.append(paths.ledger_dir(CODE), [L.entry("IMPORT", product=CODE, network="ASA",
                                                      source={"machine_id": "may-truoc"}, files={rel: {"sha256": "a" * 64}},
                                                      ledger_head={"seq": 1, "hash": "b" * 64})],
                     key=fakes.FAKE_SECRET_KEYS["ledger"], now=E.NOW)
            man = {"holder": {"machine_id": "may-truoc"}, "at": "2026-11-07T08:00:00Z", "commit": "c1",
                   "files": {rel: {"sha256": "a" * 64}}}
            ok_s, src, _why = HO.mirror_import_status(CODE, {"mirror": man}, E._lines(), my_machine_id=mid)
            bad = {**man, "files": {rel: {"sha256": "c" * 64}}}
            ok_b, _s, why_b = HO.mirror_import_status(CODE, {"mirror": bad}, E._lines(), my_machine_id=mid)
            own = {**man, "holder": {"machine_id": mid}}
            ok_o, src_o, _w = HO.mirror_import_status(CODE, {"mirror": own}, E._lines(), my_machine_id=mid)
            h.check("SF1 mirror_import_status: IMPORT cùng máy + sha256 khớp → đã nhập; sha256 lệch (máy kia đẩy bản mới "
                    "sau lần nhập) → CHƯA; bản của chính máy này → đã nhập",
                    ok_s and src == "may-truoc" and not ok_b and "CHƯA" in why_b and ok_o and src_o is None,
                    f"{ok_s} {ok_b} {ok_o}")
            saved_doc = CLAIMS.claim_doc
            CLAIMS.claim_doc = _mirror_doc(saved_doc, mid, man)
            CLAIMS.mirrors[("ASA", CODE)] = man
            CLAIMS.write_kw.clear()
            try:
                out = RUN.cycle(CODE, now=E.NOW + timedelta(hours=1), client=client, sleep=E._noop, worktree_ok=True,
                                pull=False, report=False, force=True, slot=M.Slot.AFTERNOON,
                                mails=[E._mail(E.OWNER, f"DUNG {CODE}")])
            finally:
                CLAIMS.claim_doc = saved_doc
            g = (out["run"].facts.integrity or {}).get(RUN.HANDOVER_GATE)
            hbk = [k for k in CLAIMS.write_kw if k[0] == "heartbeat" and k[3]["files"]]
            h.check("SF1 đã nhập đúng bản sao → cổng 'handover' không trượt; đẩy bản sao kèm imported_from = máy trước "
                    "(lõi cho đè), bản trên nhánh thành của máy này",
                    g is None and hbk and (hbk[-1][3]["imported_from"] or {}).get("machine_id") == "may-truoc"
                    and CLAIMS.mirrors[("ASA", CODE)]["holder"]["machine_id"] != "may-truoc",
                    f"{g} {CLAIMS.write_kw}")
        # ---- receive: tải lỗi không phải mạng → KILL; lỗi mạng → không
        with fakes.fake_root() as fr:
            from autopilot_core import claims as CL
            r1 = HO.receive(CODE, key=fakes.FAKE_SECRET_KEYS["ledger"], now=E.NOW, root=Path(fr.root),
                            download=lambda *a, **k: CL.MirrorResult(False, "sha256 lệch manifest"))
            k1 = paths.kill_file(CODE).exists()
            paths.kill_file(CODE).unlink(missing_ok=True)
            r2 = HO.receive(CODE, key=fakes.FAKE_SECRET_KEYS["ledger"], now=E.NOW, root=Path(fr.root),
                            download=lambda *a, **k: CL.MirrorResult(False, "offline", offline=True))
            h.check("SF1 receive: bản sao không kiểm được → ok False + file KILL cục bộ (KILL thắng); lỗi mạng → không KILL",
                    not r1.ok and r1.kill_file_created and k1 and not r2.ok and not r2.kill_file_created
                    and not paths.kill_file(CODE).exists(), f"{r1} | {r2}")
    finally:
        RUN.send_mail = saved_send


# ----------------------------------------------------------------------------------------------- MA3
def _t_handover_tickets(h: Harness, tmp: Path) -> None:
    from asa_autopilot import feasible as FE, handover as HO, paths, run as RUN, testing_asa as TA
    from asa_autopilot.core import ledger as L
    E = _E()
    now = datetime(2026, 11, 14, 3, 0, tzinfo=UTC)
    t_old = now - timedelta(hours=10)
    key_old = bytes.fromhex("22" * 32)
    with fakes.fake_root() as fr:
        stage = tmp / "ma3_stage"
        rl = Path(paths.ledger_dir(CODE)).resolve().relative_to(Path(fr.root).resolve())
        sl = stage / rl
        scope = {"verb": "DUYET", "kind": FE.REVIEW_KIND, "product": CODE, "proposal_id": "AS-ZZ-20261113-9011",
                 "review_id": "rv-1", "market": "M1", "option": "a", "tier": "OWNER", "month": "2026-11",
                 "expires_at": (now + timedelta(days=3)).isoformat()}
        L.append(sl, [L.entry("ACTIVATE", product=CODE, hashes={}, handle="ZzOwner", source="selftest"),
                      L.entry("NOTIFIED", product=CODE, kind="KPI_REVIEW", proposal_id=scope["proposal_id"],
                              scope=scope),
                      L.entry("TEST_REQUEST", product=CODE, test_id="AS-ZZ-20261113-9001", network="ASA", market="M1",
                              requester="ZzLead", source="email", request={}),
                      L.entry("TEST_PLAN", product=CODE, test_id="AS-ZZ-20261113-9001", plan={}, plan_sha256="0" * 64,
                              confirm_expires_at=(now + timedelta(hours=48)).isoformat(), requester="ZzLead")],
                 key=key_old, now=t_old)
        res = HO.import_mirror(CODE, stage, key=fakes.FAKE_SECRET_KEYS["ledger"], now=now, my_machine_id="m-b",
                               source={"machine_id": "may-cu"})
        lines = L.read(paths.ledger_dir(CODE))
        imp = next((x for x in lines if x.get("event") == "IMPORT"), {})
        ab = [x for x in lines if x.get("event") == "TEST_ABORT"]
        h.check("MA3 bàn giao: phiếu TEST chờ xác nhận (PLANNED, mã ký khoá máy cũ) → dòng TEST_ABORT 'BAN_GIAO' → "
                "ABORTED (không kẹt PLANNED tới hết hạn)",
                res.ok and res.aborted_tests == ["AS-ZZ-20261113-9001"] and len(ab) == 1
                and str(ab[0].get("reason", "")).startswith("BAN_GIAO")
                and TA.state_of(lines, "AS-ZZ-20261113-9001", now=now) == "ABORTED", f"{res.message} {ab}")
        h.check("MA3 bàn giao: phiếu XEM LẠI KPI còn hạn của máy cũ → IMPORT.revoked_reviews",
                imp.get("revoked_reviews") == [scope["proposal_id"]] and res.revoked_reviews == [scope["proposal_id"]],
                json.dumps(imp, default=str)[:300])
        since_new = FE.review_since(lines, now, 7)
        h.check("MA3 feasible: phiếu xem lại KPI của máy cũ (trước IMPORT) KHÔNG tính 'đã gửi gần đây' → gửi phiếu mới "
                "ngay; phiếu máy này gửi SAU IMPORT vẫn tính",
                not FE._notified_recent(lines, CODE, "M1", since_new)
                and FE._notified_recent(lines, CODE, "M1", now - timedelta(days=7))
                and FE._notified_recent(lines + [{"event": "NOTIFIED", "product": CODE, "scope": scope,
                                                  "ts": (now + timedelta(minutes=5)).isoformat()}], CODE, "M1",
                                        FE.review_since(lines, now + timedelta(hours=1), 7)), str(since_new))
        out = RUN._kpi_review_approve(CODE, _inbound(E.OWNER, "x"), SimpleNamespace(args=[scope["proposal_id"], "X"]),
                                      scope, lines=lines, ledger_dir=paths.ledger_dir(CODE),
                                      keys=dict(fakes.FAKE_SECRET_KEYS), now=now, appr={}, domains=[], bot=None)
        h.check("MA3 DUYET mã phiếu xem lại KPI của máy cũ → báo rõ 'máy giữ khoá trước … dùng phiếu mới' (không 'mã sai')",
                not out["ok"] and "máy giữ khoá trước" in out["detail"], out["detail"])
        notes = HO.handover_notes(lines, now + timedelta(days=1))
        h.check("MA3 báo cáo ngày (3 ngày sau IMPORT) nhắc: phiếu test đã HUỶ — người yêu cầu gửi lại TEST; phiếu KPI cũ "
                "hết hiệu lực; sau 3 ngày thôi nhắc",
                any("AS-ZZ-20261113-9001" in x and "gửi lại lệnh TEST" in x for x in notes)
                and any("xem lại KPI" in x for x in notes) and not HO.handover_notes(lines, now + timedelta(days=4))
                and not any("@" in x for x in notes), str(notes))
    # install không còn hứa "máy này gửi lại phiếu"
    src = (Path(RUN.__file__)).read_text(encoding="utf-8")
    h.check("MA3 install không in lời hứa sai 'máy này gửi lại phiếu khi còn cần'",
            "máy này gửi lại phiếu khi còn cần" not in src)


# ----------------------------------------------------------------------------------------------- MA4
def _t_selfcheck(h: Harness) -> None:
    from asa_autopilot import executor as X
    eh = "e" * 64
    t_imp = datetime(2026, 11, 14, 3, 0, tzinfo=UTC)
    # đúng thứ tự handover.import_mirror: IMPORT (ts = lúc nhập) đứng ĐẦU chuỗi, các dòng máy cũ (ts gốc) theo sau
    imp = {"event": "IMPORT", "seq": 1, "source": {"machine_id": "A"}, "ts": t_imp.isoformat()}
    sc_a = {"event": "SELFCHECK", "seq": 5, "ok": True, "engine_hash": eh, "profile": "v5",
            "op_key": "SET campaign.daily_budget", "ts": (t_imp - timedelta(days=2)).isoformat()}
    sc_b = {**sc_a, "seq": 9, "ts": (t_imp + timedelta(hours=3)).isoformat()}
    h.check("MA4 SELFCHECK ok của MÁY CŨ (chép sau dòng IMPORT, ts trước lúc nhập) → máy mới CHƯA tự kiểm (lượt LIVE "
            "đầu: một lệnh giảm khớp trước mọi lệnh tăng)",
            not X._selfcheck_ok([imp, sc_a], eh, "v5")
            and not X._selfcheck_ok([imp, sc_a], eh, "v5", op_key="SET campaign.daily_budget")
            and not X._selfcheck_ok([{"event": "IMPORT", "seq": 1}, {k: v for k, v in sc_a.items() if k != "ts"}],
                                    eh, "v5"))
    h.check("MA4 SELFCHECK ok của máy này SAU lúc nhập → đã tự kiểm; không bàn giao → như cũ",
            X._selfcheck_ok([imp, sc_a, sc_b], eh, "v5") and X._selfcheck_ok([sc_a], eh, "v5"))


# ----------------------------------------------------------------------------------------------- MA6 + MA7
def _t_stop_hint(h: Harness) -> None:
    from asa_autopilot import run as RUN
    from autopilot_core import machine as MC
    E, P = _E(), _P()
    box = fakes.FakeMailbox()
    saved = RUN.send_mail
    RUN.send_mail = box
    try:
        with fakes.fake_root(control=P._control()) as fr:
            client = P._world(fr)
            MC.ensure_machine_config(handle="ZzOwner", mailbox="bot-may", mailbox_address="bot.may@example.test",
                                     root=fr.root)
            box.sent.clear()
            out = RUN.cycle(CODE, now=E.NOW, client=client, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
            md = Path(out["report"]["md_path"]).read_text(encoding="utf-8")
            rep = [m for m in box.sent if not m["subject"].startswith("[")]
            sec6 = md[md.find("## 6."):md.find("## Note")] if "## 6." in md else md
            h.check("MA6 báo cáo .md (products/<MÃ>/Reports/UA, có thể lên git): mục Cách dừng nêu NHÃN hộp, KHÔNG email",
                    "bot.may@example.test" not in md and f"DUNG {CODE} vào hộp" in sec6 and "bot-may" in sec6, sec6)
            h.check("MA6 thư ngày (chỉ người nhận thư thấy) VẪN ghi 'DUNG ZZ vào hộp <địa chỉ>'",
                    rep and f"DUNG {CODE} vào hộp bot.may@example.test" in rep[0]["text"],
                    str([m["text"][-300:] for m in rep]))
    finally:
        RUN.send_mail = saved
    # MA7: máy KHÔNG giữ khoá — hộp của máy này (machine.json) không bao giờ là hộp DUNG
    run = SimpleNamespace(product=CODE, mailbox={"label": "bot-a", "address": "bot.a@example.test"}, simulated=False,
                          ctx=SimpleNamespace(is_runner=False, fake_client=False),
                          hold=SimpleNamespace(ok=False, claim={"mailbox": {"label": "bot-b",
                                                                            "address": "bot.b@example.test"}}))
    hint, hint_md = RUN._stop_hint(run), RUN._stop_hint(run, for_md=True)
    h.check("MA7 máy KHÔNG giữ khoá: dòng DUNG không chỉ hộp của máy này (nhãn / địa chỉ), nói rõ máy này không nhận "
            "DUNG, nêu NHÃN hộp của máy đang giữ (không email)",
            all("bot-a" not in x and "bot.a@" not in x and "bot.b@" not in x and "KHÔNG giữ khoá" in x and "bot-b" in x
                for x in (hint, hint_md)), f"{hint} || {hint_md}")
    run.hold = SimpleNamespace(ok=False, claim=None)
    h.check("MA7 không biết máy đang giữ → chỉ lệnh xem `claims.py status`, không hộp nào",
            "claims.py status" in RUN._stop_hint(run) and "bot-a" not in RUN._stop_hint(run), RUN._stop_hint(run))
    with fakes.fake_root(control=P._control()) as fr:
        P._setup(fr, runner_here=False)
        E._prep(fr)
        MC.ensure_machine_config(handle="ZzLead", mailbox="bot-khac", mailbox_address="bot.khac@example.test",
                                 root=fr.root)
        out = RUN.cycle(CODE, now=E.NOW, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
        md = Path(out["report"]["md_path"]).read_text(encoding="utf-8")
        h.check("MA7 .md của máy không giữ khoá không ghi hộp của CHÍNH máy này làm hộp DUNG",
                "bot-khac" not in md and "bot.khac@" not in md and "KHÔNG giữ khoá" in md, md[md.find("## 6."):][:400])


# ----------------------------------------------------------------------------------------------- ST (MAIL-ACTIVATION-2)
def _t_stop_relay(h: Harness) -> None:
    from asa_autopilot import paths, run as RUN
    from asa_autopilot.core import ledger as L
    E, P = _E(), _P()
    box = fakes.FakeMailbox()
    saved_send = RUN.send_mail
    RUN.send_mail = box
    sib = fakes.FAKE_SIBLING
    keys = dict(fakes.FAKE_SECRET_KEYS)
    try:
        with fakes.fake_root(control=P._control()) as fr:
            client = P._world(fr)
            ydir = paths.ledger_dir(sib, ensure=True)          # máy này từng chạy YY (sổ cục bộ còn)
            (ydir / "2026-11.jsonl").write_text("", encoding="utf-8")
            CLAIMS.others[("ASA", sib)] = {
                "network": "ASA", "product": sib, "status": "ACTIVE", "lease_until": "2099-01-01T00:00:00Z",
                "holder": {"host": "MAY-MOI", "user": "moi", "machine_id": "selftest-other", "handle": "ZzLead"},
                "mailbox": {"label": "bot-moi", "address": "bot.moi@example.test"}}
            ldir = paths.ledger_dir(CODE)
            n0 = len(box.sent)
            res = RUN.process_commands(CODE, [E._mail(E.OWNER, f"DUNG {sib}")], now=E.NOW + timedelta(hours=1),
                                       ledger_dir=ldir, keys=keys, fake=True, worktree_ok=True, sleep=E._noop,
                                       mailer=box)
            rq = [c for c in CLAIMS.calls if c[0] == "request_stop"]
            r0 = res[0] if res else {}
            h.check("ST (b) DUNG YY vào hộp máy đã bàn giao YY → chuyển yêu cầu dừng lên sổ khoá (request_stop ASA YY, "
                    "via mail), kết quả DUNG_CHUYEN ok — KHÔNG bỏ im",
                    r0.get("relay") == sib and r0.get("ok") and r0.get("verb") == RUN.RELAY_VERB and len(rq) == 1
                    and rq[0][1:3] == ("ASA", sib) and rq[0][4] == "mail", f"{res} {rq}")
            rep = [m for m in box.sent[n0:] if "BAN-GIAO" in m["subject"]]
            h.check("ST (b) trả lời NGƯỜI GỬI: sản phẩm đã chuyển máy, nêu hộp của máy đang giữ (thư — có địa chỉ)",
                    len(rep) == 1 and E.OWNER in _addrs(rep[0]["to"]) and "bot.moi@example.test" in rep[0]["text"],
                    str([(m["subject"], m["to"]) for m in box.sent[n0:]]))
            lines = E._lines()
            cmd = [x for x in lines if x.get("event") == "COMMAND" and x.get("verb") == RUN.RELAY_VERB]
            h.check("ST (b) sổ của sản phẩm đang chạy: dòng COMMAND DUNG_CHUYEN (relay YY, không email); sản phẩm ZZ "
                    "KHÔNG bị dừng", len(cmd) == 1 and cmd[0].get("relay") == sib and "@" not in json.dumps(cmd[0])
                    and not any(x.get("event") == "KILL" for x in lines), json.dumps(cmd, ensure_ascii=False)[:400])
            res2 = RUN.process_commands(CODE, [E._mail(E.OWNER, f"DUNG {sib}", dkim=False)],
                                        now=E.NOW + timedelta(hours=1, minutes=5), ledger_dir=ldir, keys=keys,
                                        fake=True, worktree_ok=True, sleep=E._noop, mailer=box)
            h.check("ST (b) người gửi KHÔNG qua kiểm (DKIM hỏng) → không chuyển yêu cầu dừng",
                    res2 and not res2[0].get("ok") and len([c for c in CLAIMS.calls if c[0] == "request_stop"]) == 1,
                    str(res2))
            CLAIMS.others.pop(("ASA", sib), None)
            res3 = RUN.process_commands(CODE, [E._mail(E.OWNER, f"DUNG {sib}")],
                                        now=E.NOW + timedelta(hours=1, minutes=10), ledger_dir=ldir, keys=keys,
                                        fake=True, worktree_ok=True, sleep=E._noop, mailer=box)
            h.check("ST (b) mã KHÔNG phải sản phẩm máy này đã bàn giao → bỏ qua như cũ (lượt của sản phẩm đó đọc)",
                    res3 == [] and len([c for c in CLAIMS.calls if c[0] == "request_stop"]) == 1, str(res3))
            # (c) máy giữ khoá ZZ đọc yêu cầu dừng chuyển qua sổ khoá
            CLAIMS.stops[("ASA", CODE)] = [{"id": "st-1", "at": (E.NOW + timedelta(hours=1)).isoformat(), "by": "ZzLead",
                                            "via": "mail", "reason": "DUNG gửi nhầm hộp máy cũ",
                                            "source": {"host": "MAY-CU", "machine_id": "selftest-other"}}]
            out = RUN.cycle(CODE, now=E.NOW + timedelta(hours=2), client=client, sleep=E._noop, worktree_ok=True,
                            pull=False, report=False, force=True, slot=M.Slot.AFTERNOON)
            kills = [x for x in E._lines() if x.get("event") == "KILL" and x.get("source") == "relay"]
            al = [a for a in (getattr(out.get("run"), "alerts", None) or []) if a.get("kind") == "STOP_RELAYED"]
            h.check("ST (c) máy GIỮ khoá: yêu cầu dừng trên sổ khoá → KILL (source relay, relay_id) + P1 STOP_RELAYED",
                    len(kills) == 1 and kills[0].get("relay_id") == "st-1" and al and al[0].get("urgent"),
                    f"{kills} {al} {out.get('stop_relayed')}")
            RUN.cycle(CODE, now=E.NOW + timedelta(hours=3), client=client, sleep=E._noop, worktree_ok=True,
                      pull=False, report=False, force=True, slot=M.Slot.EVENING)
            h.check("ST (c) lượt sau: cùng yêu cầu KHÔNG ghi KILL lặp",
                    len([x for x in E._lines() if x.get("event") == "KILL" and x.get("source") == "relay"]) == 1)
            L.append(ldir, [L.entry(M.LedgerEvent.RESUME, product=CODE, source="email", reason="TIEPTUC (selftest)")],
                     key=keys["ledger"], now=E.NOW + timedelta(hours=4))
            CLAIMS.stops[("ASA", CODE)].append({"id": "st-0", "at": (E.NOW + timedelta(hours=3, minutes=30)).isoformat(),
                                                "by": "ZzLead", "via": "cli", "reason": "cũ hơn TIEPTUC"})
            RUN.cycle(CODE, now=E.NOW + timedelta(hours=5), client=client, sleep=E._noop, worktree_ok=True,
                      pull=False, report=False, force=True, slot=M.Slot.EVENING)
            n_relay = len([x for x in E._lines() if x.get("event") == "KILL" and x.get("source") == "relay"])
            h.check("ST (c) TIEPTUC SAU yêu cầu dừng → TIEPTUC thắng (không KILL lại)", n_relay == 1, str(n_relay))
            CLAIMS.stops[("ASA", CODE)].append({"id": "st-2", "at": (E.NOW + timedelta(hours=5, minutes=30)).isoformat(),
                                                "by": "ZzLead", "via": "cli", "reason": "dừng lại"})
            RUN.cycle(CODE, now=E.NOW + timedelta(hours=6), client=client, sleep=E._noop, worktree_ok=True,
                      pull=False, report=False, force=True, slot=M.Slot.EVENING)
            n_relay2 = [x.get("relay_id") for x in E._lines() if x.get("event") == "KILL" and x.get("source") == "relay"]
            h.check("ST (c) yêu cầu dừng MỚI hơn TIEPTUC → KILL lại", n_relay2 == ["st-1", "st-2"], str(n_relay2))
            # (a) máy này vừa nhập sổ của máy khác → MỘT thư báo đổi hộp
            L.append(ldir, [L.entry("IMPORT", product=CODE, network="ASA", source_lines=3,
                                    source={"host": "MAY-CU", "user": "cu", "machine_id": "selftest-other"})],
                     key=keys["ledger"], now=E.NOW + timedelta(hours=7))
            n1 = len(box.sent)
            out_a = RUN.cycle(CODE, now=E.NOW + timedelta(hours=8), client=client, sleep=E._noop, worktree_ok=True,
                              pull=False, report=False, force=True, slot=M.Slot.EVENING)
            notes = [m for m in box.sent[n1:] if "BAN-GIAO" in m["subject"] and "đổi hộp" in m["subject"]]
            h.check("ST (a) sau IMPORT của máy khác → MỘT thư [ASA-BAN-GIAO] đổi hộp thư nhận lệnh (người nhận báo "
                    "cáo), nêu hộp máy này + thư cũ hết hiệu lực",
                    len(notes) == 1 and "KHÔNG còn hiệu lực" in notes[0]["text"]
                    and (out_a.get("handover_notice") or {}).get("sent"),
                    f"{[(m['subject']) for m in box.sent[n1:]]} {out_a.get('handover_notice')}")
            n2 = len(box.sent)
            RUN.cycle(CODE, now=E.NOW + timedelta(hours=9), client=client, sleep=E._noop, worktree_ok=True,
                      pull=False, report=False, force=True, slot=M.Slot.EVENING)
            h.check("ST (a) lượt sau: KHÔNG gửi lại thư đổi hộp (dòng NOTIFIED mang import_seq)",
                    not [m for m in box.sent[n2:] if "đổi hộp" in m["subject"]])
    finally:
        RUN.send_mail = saved_send
        CLAIMS.others.pop(("ASA", sib), None)
        CLAIMS.stops.clear()


# ----------------------------------------------------------------------------------------------- PL (E2E-REAL-5/6)
def _t_platform_health(h: Harness) -> None:
    import sys as _sys
    from asa_autopilot import paths, run as RUN
    from autopilot_core import autoupdate as AU, taskreg as TR
    E, P = _E(), _P()
    with fakes.fake_root() as fr:
        fake = TR.FakeRunner()
        CLAIMS.calls.clear()
        out: list = []
        rc = RUN.cmd_install(CODE, yes=True, mailbox="bot-zz", handle="ZzOwner", runner=fake, platform="linux",
                             git_hooks=False, address_of=lambda _l: "", out=out.append, now=E.NOW)
        h.check("PL E2E-REAL-6 install --yes trên máy không phải Windows → TỪ CHỐI trước khi xin khoá (mã 2, 0 claim, "
                "0 task, không installed.json)",
                rc == 2 and not [c for c in CLAIMS.calls if c[0] == "claim"] and not fake.calls
                and not TR.installed_path(Path(fr.root)).exists() and "Windows" in "\n".join(out), "\n".join(out))
    box = fakes.FakeMailbox()
    saved = RUN.send_mail
    RUN.send_mail = box
    try:
        with fakes.fake_root(control=P._control()) as fr:
            client = P._world(fr)
            root = Path(paths.repo_root())
            specs = TR.plan(root, "ASA", CODE, python=_sys.executable)
            TR.record_install(root, "ASA", CODE, specs, python=_sys.executable)
            lp = root.joinpath(*AU.LAST_REL)
            lp.parent.mkdir(parents=True, exist_ok=True)
            lp.write_text(json.dumps({"ok": False, "hook": "post-merge", "at": "2026-11-15T01:00:00Z",
                                      "failed": ["ASA:ZZ: đăng ký lại lỗi (giả)"]}), encoding="utf-8")
            sh = RUN.schedule_health_problems()
            h.check("PL E2E-REAL-5 lịch đã cài, lần tự cập nhật sau pull LỖI → schedule_health_problems có P1",
                    any(x["severity"] == "P1" and "LỖI" in x["text"] for x in sh), str(sh))
            out = RUN.cycle(CODE, now=E.NOW + timedelta(hours=1), client=client, sleep=E._noop, worktree_ok=True,
                            pull=False, report=False, force=True, slot=M.Slot.AFTERNOON)
            mp = list(getattr(out.get("run"), "mail_problems", None) or [])
            h.check("PL E2E-REAL-5 lượt của máy giữ khoá: P1 lịch máy vào mail_problems (dòng P1 đầu báo cáo ngày)",
                    any("Lịch Task Scheduler" in x for x in mp), str(mp))
            # MAC-REAL-10 (như UAC F10): nền darwin ghi trong installed.json → "Lịch launchd (LaunchAgent) của máy",
            # không ghi cứng "Task Scheduler" (macOS không có) — preflight lẫn dòng đầu thư ngày dùng chung schedule_label
            TR.record_install(root, "ASA", CODE, specs, python=_sys.executable, platform="darwin")
            import contextlib
            import io
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                RUN.cmd_preflight(CODE)
            wm = [x for x in buf.getvalue().splitlines() if x.startswith("[CẢNH BÁO]")]
            h.check("PL MAC-REAL-10 nền darwin → preflight '[CẢNH BÁO] [P1] Lịch launchd (LaunchAgent) của máy: …'",
                    any(x.startswith("[CẢNH BÁO] [P1] Lịch launchd (LaunchAgent) của máy:") for x in wm), str(wm)[-400:])
            wm = [x.split("] ", 2)[-1] for x in wm]
            h.check("PL MAC-REAL-10 nền darwin → schedule_label 'Lịch launchd (LaunchAgent) của máy'",
                    RUN.schedule_label() == "Lịch launchd (LaunchAgent) của máy", RUN.schedule_label())
            h.check("PL MAC-REAL-10 máy Mac: không dòng cảnh báo lịch nào mở đầu 'Lịch Task Scheduler'",
                    not any(x.startswith("Lịch Task Scheduler") for x in wm), str(wm)[-400:])
            TR.record_install(root, "ASA", CODE, specs, python=_sys.executable, platform="win32")
            h.check("PL MAC-REAL-10 nền win32 → 'Lịch Task Scheduler của máy'",
                    RUN.schedule_label() == "Lịch Task Scheduler của máy", RUN.schedule_label())
    finally:
        RUN.send_mail = saved
    # SAFETY-4: writer + slot ngoài MAIN đọc khoá với max_age_s (ref cục bộ cũ hơn 15 phút → lõi fetch lại)
    import asa_update as W
    from autopilot_core import claims as CL
    seen: list = []

    class _Holds:
        @staticmethod
        def holds(net: str, code: str, *, fetch: bool = True, root: Any = None, now: Any = None,
                  max_age_s: Any = None) -> Any:
            seen.append((fetch, max_age_s))
            return CL.HoldResult(True, "giả")
    saved_w, saved_r = W.CLAIMS_MOD, RUN.CLAIMS_MOD
    W.CLAIMS_MOD = RUN.CLAIMS_MOD = _Holds
    try:
        ok_w, _why = W.claim_holder_check(CODE)
        hr = RUN.claim_hold(CODE, fetch=False, max_age_s=RUN.HOLD_MAX_AGE_S)
    finally:
        W.CLAIMS_MOD, RUN.CLAIMS_MOD = saved_w, saved_r
    h.check("PL SAFETY-4 writer asa_update + slot ngoài MAIN: holds(fetch=False, max_age_s=900) — không tin ref cục bộ "
            "quá cũ", ok_w and getattr(hr, "ok", False) and seen == [(False, 900.0), (False, 900.0)], str(seen))


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("multimachine2")
    for fn in (_t_people, _t_mirror_push, _t_install_import, _t_selfcheck, _t_stop_hint, _t_stop_relay,
               _t_platform_health):
        try:
            fn(h)
        except Exception:  # noqa: BLE001
            import traceback
            h.check(f"{fn.__name__} không ném lỗi", False, traceback.format_exc()[-1800:])
    for fn2 in (_t_gate, _t_handover_tickets):
        try:
            fn2(h, tmp)
        except Exception:  # noqa: BLE001
            import traceback
            h.check(f"{fn2.__name__} không ném lỗi", False, traceback.format_exc()[-1800:])
    return h.result()
