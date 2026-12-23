"""Selftest nhóm multimachine — ASA Autopilot chạy trên NHIỀU máy (14/11/2026, asa-2: run / executor / writer / guard).

Offline tuyệt đối: gốc repo giả (fakes.fake_root), sổ khoá GIẢ (_selftests.CLAIMS — không git, không mạng), Task
Scheduler GIẢ (autopilot_core.taskreg.FakeRunner — không đăng ký task thật), chìa ghi GIẢ (file JSON chỉ có orgId, client
giả), hộp thư giả (fakes.FakeMailbox). Kịch bản:
  MM1 (D3) quyền chạy = máy GIỮ khoá (ASA, MÃ): is_runner/claim_hold theo sổ khoá, lỗi sổ khoá → không giữ (fail-closed).
  MM2 (D3) khoá HMAC của máy TỰ SINH (ensure_keys): đủ 4 khoá, không ghi đè, khoá hỏng → báo lỗi, không in nội dung.
  MM3 (D8) install: không --yes chỉ in kế hoạch (0 task); --yes → machine.json + khoá + claim + nhập bản sao + đăng ký
       task (Interactive, không mật khẩu) + installed.json + khoá LOOP; máy khác đang giữ → từ chối, 0 task.
  MM4 (D8) uninstall: gỡ đúng task đã ghi, đẩy bản sao cuối + nhả khoá, nhả LOOP khi hết sản phẩm; offline → task vẫn
       gỡ, in lệnh thử lại.
  MM5 (D3) writer NOT_CLAIM_HOLDER trước MỌI lệnh ghi thật (kể cả lệnh tay); chạy thử + client giả không bị chặn.
  MM6 (D7) tìm chìa ghi: .secrets riêng org > mặc định (orgId khác → bỏ) > config/asa-write-*-credentials.json khớp
       orgId; nhiều file khớp → mơ hồ, không chọn; vai trò Read Only; GET /me + vai trò qua HttpAsaClient (mạng giả).
  MM7 (D7) năng lực ghi: NOT_HOLDER / NO_HMAC / NO_WRITE_KEY / KEY_ORG_UNSEEN / READ_ONLY_KEY / WRITE_OK (+ cache /me).
  MM8 (D6/D7) lượt chạy: thiếu chìa → SHADOW, báo cáo ngày VẪN gửi, dòng đầu "CHỈ BÁO CÁO", không MAT_PHANH; SHADOW
       chưa kích hoạt vẫn gửi báo cáo + Cc always_cc; máy không giữ khoá → không thư nào.
  MM9 (D2/D4) đầu lượt MAIN: nhịp tim khoá + bản sao sổ; máy không giữ khoá → không nhịp tim.
  MM10 (D5) mã engine/policy đổi → ENGINE_UPDATE / POLICY_UPDATE (một lần), vẫn LIVE, không KICHHOAT; tóm tắt nới/siết.
  MM11 (D6) hộp thư của máy (machine.json) thắng projects.json; always_cc thiếu email → P1 trong báo cáo; danh bạ
       chung ∪ cục bộ (cục bộ thắng); biên nhận MAIN khi báo cáo ngày không gửi được.
"""
from __future__ import annotations

import io
import json
import contextlib
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import sys

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from asa_autopilot import fakes  # noqa: E402
from asa_autopilot import model as M  # noqa: E402
from asa_autopilot._selftests import CLAIMS, Harness  # noqa: E402

CODE = fakes.FAKE_CODE
ORG = fakes.FAKE_ORG


def _E():
    from asa_autopilot._selftests import selftest_e2e as E
    return E


def _P():
    from asa_autopilot._selftests import selftest_people as P
    return P


def _addrs(header: str) -> set:
    from email.utils import getaddresses
    return {a.lower() for _, a in getaddresses([header or ""]) if a}


# ----------------------------------------------------------------------------------------------- MM1 + MM2
def _t_claims_and_keys(h: Harness) -> None:
    from asa_autopilot import paths, run as RUN
    with fakes.fake_root() as fr:
        h.check("MM1 chưa nhận khoá → không giữ (is_runner(MÃ) False, lý do nêu khoá)",
                not RUN.is_runner(CODE) and "khoá" in RUN.claim_hold(CODE).reason)
        CLAIMS.grant(fr.root, CODE)
        h.check("MM1 nhận khoá (ASA, ZZ) → giữ; không truyền mã / mã khác → không giữ",
                RUN.is_runner(CODE) and not RUN.is_runner() and not RUN.is_runner("YY"))
        saved = RUN.CLAIMS_MOD

        class Boom:
            def holds(self, *a: Any, **k: Any) -> Any:
                raise OSError("git hỏng")
        RUN.CLAIMS_MOD = Boom()
        try:
            hr = RUN.claim_hold(CODE)
            h.check("MM1 sổ khoá đọc lỗi → không giữ (fail-closed), lý do rõ", not hr.ok and "sổ khoá" in hr.reason,
                    hr.reason)
        finally:
            RUN.CLAIMS_MOD = saved
        CLAIMS.revoke(fr.root, CODE)
        h.check("MM1 nhả khoá → không giữ", not RUN.is_runner(CODE))
        # ---- MM2 khoá HMAC tự sinh
        sd = paths.secrets_dir()
        for n in M.SECRET_KEY_NAMES:
            (sd / f"{n}-hmac.key").unlink()
        res = RUN.ensure_keys()
        keys = RUN.load_keys()
        h.check("MM2 thiếu cả 4 khoá → tự sinh đủ 4 (32 byte), đọc lại được",
                sorted(res["created"]) == sorted(M.SECRET_KEY_NAMES) and not res["errors"]
                and all(len(keys.get(n, b"")) == 32 for n in M.SECRET_KEY_NAMES), str(res))
        before = {n: (sd / f"{n}-hmac.key").read_text(encoding="utf-8") for n in M.SECRET_KEY_NAMES}
        res2 = RUN.ensure_keys()
        after = {n: (sd / f"{n}-hmac.key").read_text(encoding="utf-8") for n in M.SECRET_KEY_NAMES}
        h.check("MM2 chạy lại → giữ nguyên khoá cũ (không ghi đè sổ đã ký)",
                before == after and sorted(res2["kept"]) == sorted(M.SECRET_KEY_NAMES) and not res2["created"])
        h.check("MM2 kết quả không chứa nội dung khoá", not any(v in json.dumps(res2) for v in after.values()))
        (sd / "permit-hmac.key").write_text("khong-phai-hex", encoding="utf-8")
        res3 = RUN.ensure_keys()
        h.check("MM2 khoá có sẵn nhưng hỏng → báo lỗi, KHÔNG ghi đè",
                res3["errors"] and (sd / "permit-hmac.key").read_text(encoding="utf-8") == "khong-phai-hex",
                str(res3))


# ----------------------------------------------------------------------------------------------- MM3 + MM4
def _t_install(h: Harness) -> None:
    from asa_autopilot import paths, run as RUN
    from autopilot_core import machine as MC, taskreg as TR
    with fakes.fake_root() as fr:
        root = Path(fr.root)
        sd = paths.secrets_dir()
        for n in M.SECRET_KEY_NAMES:
            (sd / f"{n}-hmac.key").unlink()
        out: list = []
        fake = TR.FakeRunner()
        rc = RUN.cmd_install(CODE, yes=False, runner=fake, platform="win32", git_hooks=False, out=out.append)
        h.check("MM3 install không --yes → chỉ in kế hoạch: 0 lời gọi PowerShell, chưa machine.json, chưa khoá",
                rc == 0 and not fake.calls and MC.machine_config(root) is None and not RUN.load_keys()
                and any("KẾ HOẠCH" in x for x in out) and any("ASA-Autopilot-ZZ-MAIN" in x for x in out),
                "\n".join(out[:12]))
        out.clear()
        CLAIMS.calls.clear()
        rc = RUN.cmd_install(CODE, yes=True, mailbox="bot-zz", handle="ZzOwner", runner=fake, platform="win32",
                             git_hooks=False, address_of=lambda label: "bot.zz@example.test", out=out.append)
        cfg = MC.machine_config(root) or {}
        inst = TR.load_installed(root)["entries"].get("ASA:ZZ") or {}
        scr = fake.calls[0]["script"] if fake.calls else ""
        h.check("MM3 install --yes → mã 0; machine.json (máy id, người, hộp thư máy + địa chỉ)",
                rc == 0 and cfg.get("machine_id") and cfg.get("handle") == "ZzOwner" and cfg.get("mailbox") == "bot-zz"
                and cfg.get("mailbox_address") == "bot.zz@example.test", f"rc={rc} {cfg}\n" + "\n".join(out))
        h.check("MM3 khoá HMAC tự sinh đủ 4 (không in nội dung)",
                len(RUN.load_keys()) == 4 and not any(k.hex() in "\n".join(out) for k in RUN.load_keys().values()))
        h.check("MM3 xin khoá (ASA, ZZ) → máy giữ khoá; tải bản sao sổ của máy trước",
                ("claim", "ASA", "ZZ", False, None) in CLAIMS.calls and ("download_mirror", "ASA", "ZZ") in CLAIMS.calls
                and RUN.is_runner(CODE), str(CLAIMS.calls))
        h.check("MM3 đăng ký 7 task cho NGƯỜI DÙNG HIỆN TẠI (Interactive, Limited, không mật khẩu), tên task cũ",
                len(fake.calls) == 1 and scr.count("Register-ScheduledTask") == 7 and "-LogonType Interactive" in scr
                and "-Password" not in scr and "ASA-Autopilot-ZZ-MAIN" in scr and "-RunLevel Limited" in scr,
                scr[:400])
        h.check("MM3 installed.json ghi (ASA, ZZ): 7 task + dấu vân tay lịch",
                len(inst.get("tasks") or []) == 7 and inst.get("fingerprint") and inst.get("network") == "ASA", str(inst))
        h.check("MM3 khoá learning loop (ASA, LOOP) còn trống → máy xin",
                any(c[:3] == ("claim", "ASA", "LOOP") for c in CLAIMS.calls), str(CLAIMS.calls))
        # máy khác đang giữ → từ chối, không đăng ký task
        CLAIMS.revoke(root, CODE)
        CLAIMS.others[("ASA", CODE)] = CLAIMS.claim_doc("ASA", CODE, mine=False)
        fake2 = TR.FakeRunner()
        out.clear()
        rc = RUN.cmd_install(CODE, yes=True, runner=fake2, platform="win32", git_hooks=False, out=out.append)
        h.check("MM3 máy KHÁC đang giữ khoá → từ chối (mã 4), nêu máy/người đang giữ, KHÔNG đăng ký task",
                rc == 4 and not fake2.calls and any("MAY-KHAC" in x for x in out), "\n".join(out))
        with contextlib.redirect_stdout(io.StringIO()):
            rc_t = RUN.main(["--product", CODE, "install", "--yes", "--takeover"])
        h.check("MM3 install --takeover thiếu --reason → mã 2 (không xin khoá)", rc_t == 2, str(rc_t))
        CLAIMS.others.clear()
        CLAIMS.grant(root, CODE)
        # ---- MM4 uninstall
        out.clear()
        CLAIMS.calls.clear()
        rc = RUN.cmd_uninstall(CODE, yes=False, runner=fake, platform="win32", out=out.append)
        h.check("MM4 uninstall không --yes → chỉ in kế hoạch (không gỡ, không nhả)",
                rc == 0 and len(fake.calls) == 1 and not any(c[0] == "release" for c in CLAIMS.calls))
        rc = RUN.cmd_uninstall(CODE, yes=True, reason="gỡ máy thử", runner=fake, platform="win32", out=out.append)
        un = fake.calls[-1]["script"] if fake.calls else ""
        h.check("MM4 uninstall --yes → gỡ ĐÚNG 7 task đã ghi (Unregister, không xoá gì khác), nhả khoá (ASA, ZZ)",
                rc == 0 and "Unregister-ScheduledTask" in un and "ASA-Autopilot-ZZ-MAIN" in un
                and ("release", "ASA", "ZZ", "gỡ máy thử") in CLAIMS.calls and not RUN.is_runner(CODE)
                and "ASA:ZZ" not in TR.load_installed(root)["entries"], "\n".join(out))
        h.check("MM4 hết sản phẩm ASA trên máy → nhả khoá LOOP",
                any(c[:3] == ("release", "ASA", "LOOP") for c in CLAIMS.calls), str(CLAIMS.calls))
        # offline khi nhả: task vẫn gỡ, in lệnh thử lại
        RUN.cmd_install(CODE, yes=True, runner=fake, platform="win32", git_hooks=False, out=lambda _x: None)
        CLAIMS.offline = True
        out.clear()
        rc = RUN.cmd_uninstall(CODE, yes=True, reason="mất mạng", runner=fake, platform="win32", out=out.append)
        CLAIMS.offline = False
        h.check("MM4 nhả khoá lỗi mạng → task VẪN gỡ, mã ≠ 0, in lệnh thử lại claims.py release",
                rc != 0 and "ASA:ZZ" not in TR.load_installed(root)["entries"]
                and any("claims.py release" in x for x in out), "\n".join(out))


# ----------------------------------------------------------------------------------------------- MM5 writer
def _t_writer_claim(h: Harness, tmp: Path) -> None:
    import asa_update as W
    from asa_autopilot._selftests import selftest_writer as SW
    from asa_autopilot.model import WriteStatus
    with fakes.fake_root() as fr:
        logd = tmp / "mm_writer_log"

        def wr(r: Any, c: Any) -> Any:
            return W.write(r, c, now=SW.NOW, log_dir=logd, permit_key=SW.PK, sleep=lambda _s: None)
        c = SW._client()
        c.is_fake = False
        res = wr(SW._req(apply=True, manual_order="ZzLead"), c)
        h.check("MM5 lệnh tay --apply trên máy KHÔNG giữ khoá → REFUSED NOT_CLAIM_HOLDER, 0 lệnh gửi",
                res.status == WriteStatus.REFUSED and res.refused_reason == "NOT_CLAIM_HOLDER" and c.sends == 0,
                f"{res.status} {res.refused_reason} {res.detail}")
        c = SW._client()
        c.is_fake = False
        res = wr(SW._apply(SW._req()), c)
        h.check("MM5 executor --action-id (giấy phép hợp lệ) trên máy không giữ khoá → NOT_CLAIM_HOLDER",
                res.refused_reason == "NOT_CLAIM_HOLDER" and c.sends == 0, res.refused_reason)
        c = SW._client()
        c.is_fake = False
        res = wr(SW._req(), c)
        h.check("MM5 chạy thử (không --apply) không cần khoá → DRY_RUN", res.status == WriteStatus.DRY_RUN,
                res.refused_reason)
        c = SW._client()
        res = wr(SW._req(apply=True, manual_order="ZzLead"), c)
        h.check("MM5 client GIẢ (is_fake, không đụng Apple) → không kiểm khoá (APPLIED như cũ)",
                res.status == WriteStatus.APPLIED, f"{res.status} {res.refused_reason}")
        CLAIMS.grant(fr.root, CODE)
        c = SW._client()
        c.is_fake = False
        res = wr(SW._req(apply=True, manual_order="ZzLead"), c)
        h.check("MM5 máy GIỮ khoá → qua cổng khoá (writer kiểm tiếp các trần/chìa như cũ)",
                res.refused_reason != "NOT_CLAIM_HOLDER", f"{res.status} {res.refused_reason}")
        saved = W.CLAIMS_MOD

        class Boom:
            def holds(self, *a: Any, **k: Any) -> Any:
                raise RuntimeError("hỏng")
        W.CLAIMS_MOD = Boom()
        try:
            c = SW._client()
            c.is_fake = False
            res = wr(SW._req(apply=True, manual_order="ZzLead"), c)
            h.check("MM5 sổ khoá đọc lỗi → NOT_CLAIM_HOLDER (fail-closed)", res.refused_reason == "NOT_CLAIM_HOLDER",
                    res.refused_reason)
        finally:
            W.CLAIMS_MOD = saved
        CLAIMS.revoke(fr.root, CODE)


# ----------------------------------------------------------------------------------------------- MM6 chìa ghi
def _t_discover(h: Harness, tmp: Path) -> None:
    import asa_update as W
    sd, cd = tmp / "mm_secrets", tmp / "mm_config"
    sd.mkdir(parents=True, exist_ok=True)
    cd.mkdir(parents=True, exist_ok=True)

    def put(p: Path, org: Any) -> Path:
        p.write_text(json.dumps({"clientId": "GIA", "orgId": org} if org is not None else {"clientId": "GIA"}),
                     encoding="utf-8")
        return p
    f = W.discover_write_key(ORG, secrets_dir=sd, config_dir=cd)
    h.check("MM6 không có chìa nào → path None + lý do nêu đủ 3 chỗ tìm", f["path"] is None and "config/" in f["error"]
            and M.WRITE_CREDENTIALS_FILE in f["error"], f["error"])
    c1 = put(cd / "asa-write-a-credentials.json", ORG)
    put(cd / "asa-write-b-credentials.json", 8496940)
    f = W.discover_write_key(ORG, secrets_dir=sd, config_dir=cd)
    h.check("MM6 config/asa-write-*-credentials.json khớp orgId → chọn đúng file đó (file org khác bị bỏ)",
            f["path"] == c1 and f["source"] == "config", str(f))
    put(cd / "asa-write-c-credentials.json", int(ORG))
    f = W.discover_write_key(ORG, secrets_dir=sd, config_dir=cd)
    h.check("MM6 HAI file config/ cùng org → không chọn, báo MƠ HỒ", f["path"] is None and "MƠ HỒ" in f["error"]
            and len(f["candidates"]) == 2, str(f))
    d = put(sd / M.WRITE_CREDENTIALS_FILE, 8496940)
    f = W.discover_write_key(ORG, secrets_dir=sd, config_dir=cd)
    h.check("MM6 chìa mặc định trong .secrets khai org KHÁC → bỏ qua (không bao giờ dùng chìa org khác)",
            f["path"] is None and "MƠ HỒ" in f["error"], str(f))
    put(d, None)
    f = W.discover_write_key(ORG, secrets_dir=sd, config_dir=cd)
    h.check("MM6 chìa mặc định .secrets (không khai org) thắng config/", f["path"] == d and f["source"] ==
            "secrets-default", str(f))
    po = put(sd / M.WRITE_CREDENTIALS_ORG_FILE.format(org=ORG), ORG)
    f = W.discover_write_key(ORG, secrets_dir=sd, config_dir=cd)
    h.check("MM6 chìa riêng org trong .secrets thắng mọi chỗ", f["path"] == po and f["source"] == "secrets-org", str(f))
    h.check("MM6 orgId không phải dãy số → không tìm", W.discover_write_key("abc", secrets_dir=sd, config_dir=cd)["path"]
            is None)
    h.check("MM6 vai trò: chỉ 'API Read Only' → chỉ đọc; Campaign Manager / trộn / rỗng → không kết luận chỉ đọc",
            W.key_read_only(["API Read Only"]) and not W.key_read_only(["API Campaign Manager"])
            and not W.key_read_only(["API Read Only", "API Account Manager"]) and not W.key_read_only([])
            and not W.key_read_only(None))
    # HttpAsaClient (mạng giả): vai trò từ /acls, userId từ /me; endpoint /me chỉ GET
    sent: list = []

    class Stub(W.HttpAsaClient):
        def _request(self, method: str, path: str, body: Any = None, *, retry_401: bool = True,
                     context: bool = True) -> Any:
            why = W.endpoint_refusal(self.profile, method, path, body)
            if why:
                raise W.Refused(*why)
            sent.append((method, path))
            if path == "/acls":
                return {"data": [{"orgId": int(ORG), "roleNames": ["API Read Only"]}]}, "r1"
            if path == "/me":
                return {"data": {"userId": 4242, "parentOrgId": int(ORG)}}, "r2"
            raise AssertionError(path)
    cl = Stub(po, ORG, profile="v5")
    h.check("MM6 HttpAsaClient v5: vai trò của chìa trong org đọc từ GET /acls (roleNames)",
            cl.org_roles() == ["API Read Only"] and sent == [("GET", "/acls")], str(sent))
    h.check("MM6 HttpAsaClient: userId của chìa qua GET /me (chỉ đọc)", cl.me_user_id() == "4242"
            and sent[-1] == ("GET", "/me"), str(sent))
    h.check("MM6 ENDPOINT_ALLOWLIST: GET /me được (v5, v1); PUT/POST /me vẫn bị chặn",
            W.endpoint_refusal("v5", "GET", "/me") is None and W.endpoint_refusal("v1", "GET", "/me") is None
            and W.endpoint_refusal("v5", "PUT", "/me") is not None and W.endpoint_refusal("v5", "POST", "/me") is not None)


# ----------------------------------------------------------------------------------------------- MM7 năng lực ghi
def _t_capability(h: Harness) -> None:
    import asa_update as W
    from asa_autopilot import config, paths, run as RUN
    with fakes.fake_root() as fr:
        cap = RUN.write_capability(CODE)
        h.check("MM7 không giữ khoá → NOT_HOLDER (dòng nêu máy, chỉ báo cáo)", cap["status"] == RUN.NOT_HOLDER
                and "chỉ báo cáo" in cap["line"], str(cap))
        CLAIMS.grant(fr.root, CODE)
        cap = RUN.write_capability(CODE, keys={"ledger": b"x" * 32})
        h.check("MM7 giữ khoá nhưng thiếu khoá HMAC duyệt/giấy phép → NO_HMAC (gợi ý install --yes)",
                cap["status"] == RUN.NO_HMAC and "install --yes" in cap["line"], str(cap))
        cap = RUN.write_capability(CODE)
        h.check("MM7 không có chìa ghi → NO_WRITE_KEY (một dòng rõ, không lỗi)", cap["status"] == RUN.NO_WRITE_KEY
                and "không có chìa ghi" in cap["line"], str(cap))
        kf = paths.secrets_dir() / M.WRITE_CREDENTIALS_FILE
        kf.write_text(json.dumps({"clientId": "GIA", "orgId": ORG}), encoding="utf-8")
        try:
            def unseen(c: Any, o: Any) -> Any:
                def v() -> None:
                    raise W.KeyOrgUnseen(f"chìa không thấy org {o}")
                return SimpleNamespace(verify_org_access=v, profile="v5")
            cap = RUN.write_capability(CODE, client_factory=unseen)
            h.check("MM7 chìa không thấy org → KEY_ORG_UNSEEN", cap["status"] == RUN.KEY_ORG_UNSEEN, str(cap))

            def boom(c: Any, o: Any) -> Any:
                raise W.ApiError(503, "tạm lỗi")
            cap = RUN.write_capability(CODE, client_factory=boom)
            h.check("MM7 không kiểm được chìa (lỗi tạm) → KEY_ORG_UNSEEN (lượt này không ghi — fail-closed)",
                    cap["status"] == RUN.KEY_ORG_UNSEEN and "không kiểm được" in cap["detail"], str(cap))
            ro = lambda c, o: SimpleNamespace(verify_org_access=lambda: None, org_roles=lambda: ["API Read Only"],  # noqa
                                              profile="v5")
            cap = RUN.write_capability(CODE, client_factory=ro)
            h.check("MM7 chìa chỉ quyền đọc (/acls Read Only) → READ_ONLY_KEY", cap["status"] == RUN.READ_ONLY_KEY,
                    str(cap))
            ok = lambda c, o: SimpleNamespace(verify_org_access=lambda: None,  # noqa: E731
                                              org_roles=lambda: ["API Campaign Manager"], me_user_id=lambda: "777001",
                                              profile="v5")
            cap = RUN.write_capability(CODE, client_factory=ok)
            h.check("MM7 chìa thấy org, vai trò ghi → WRITE_OK; userId (/me) vào cache bot_user_ids của máy",
                    cap["status"] == RUN.WRITE_OK and cap.get("user_ids") == ["777001"]
                    and config.cached_bot_user_ids(ORG) == ["777001"], str(RUN.cap_public(cap)))
            b = config.load_bundle(CODE, now=_E().NOW)
            h.check("MM7 bot_user_ids hiệu lực của bundle gồm userId /me (không ghi control → mã khoá không đổi)",
                    "777001" in (b.policy["global"].get("bot_user_ids") or []))
            h.check("MM7 bản in được (cap_public) không mang đối tượng client", "_client" not in RUN.cap_public(cap))
        finally:
            kf.unlink()
        CLAIMS.revoke(fr.root, CODE)


# ----------------------------------------------------------------------------------------------- MM8–MM11 lượt chạy
def _t_cycle(h: Harness) -> None:
    from asa_autopilot import paths, run as RUN
    from asa_autopilot.core import ledger as L
    from asa_autopilot.fake_client import FakeAsaClient
    from autopilot_core import machine as MC
    E, P = _E(), _P()
    box = fakes.FakeMailbox()
    saved_send = RUN.send_mail
    RUN.send_mail = box
    try:
        # ---- MM8a: máy giữ khoá + đã kích hoạt, KHÔNG có chìa ghi → SHADOW, báo cáo vẫn đi, không MAT_PHANH
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr)
            E._prep(fr)
            E._activate(fr, E.NOW)
            box.sent.clear()
            CLAIMS.calls.clear()
            out = RUN.cycle(CODE, now=E.NOW, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
            run = out["run"]
            rep = [m for m in box.sent if not m["subject"].startswith("[")]
            h.check("MM8 giữ khoá, thiếu chìa ghi → năng lực NO_WRITE_KEY, chế độ hiệu lực SHADOW, không lệnh nào ghi",
                    (out.get("write_cap") or {}).get("status") == "NO_WRITE_KEY" and run.bundle.mode == M.Mode.SHADOW
                    and not any(a.state in M.APPLIED_STATES for a in run.actions), str(out.get("write_cap")))
            h.check("MM8 KHÔNG cảnh báo MAT_PHANH khi chỉ là thiếu chìa", not any(a.get("kind") == "MAT_PHANH"
                                                                              for a in run.alerts))
            h.check("MM8 báo cáo ngày VẪN gửi; dòng đầu 'CHỈ BÁO CÁO — máy chưa ghi gì lên Apple' + lý do chìa; Cc "
                    "always_cc", len(rep) == 1 and rep[0]["text"].startswith("CHỈ BÁO CÁO — máy chưa ghi gì lên Apple")
                    and "chìa ghi" in rep[0]["text"].split("\n")[0] and P.BOSS in _addrs(rep[0]["cc"]),
                    str([(m["subject"], m["text"][:160]) for m in box.sent]))
            md = Path(out["report"]["md_path"]).read_text(encoding="utf-8")
            h.check("MM8 báo cáo .md: mục Chốt có dòng CHỈ BÁO CÁO; mục Cách dừng nêu hộp thư nhận DUNG",
                    "**CHỈ BÁO CÁO — máy chưa ghi gì lên Apple:**" in md and f"DUNG {CODE} vào hộp" in md, md[:600])
            h.check("MM9 đầu lượt MAIN trên máy giữ khoá: nhịp tim khoá + đẩy bản sao sổ (sổ máy + _handover.json)",
                    ("heartbeat", "ASA", CODE) in CLAIMS.calls and CLAIMS.mirror_sent
                    and any(x.endswith(".jsonl") for x in CLAIMS.mirror_sent[-1][2])
                    and any(x.endswith("_handover.json") for x in CLAIMS.mirror_sent[-1][2])
                    and ("holds", "ASA", CODE, True) in CLAIMS.calls, str(CLAIMS.calls[:8]))
            # ---- MM10 mã engine đổi so với lần kích hoạt → ENGINE_UPDATE, vẫn LIVE (có chìa: client giả)
            b = E._bundle(E.NOW)
            L.append(paths.ledger_dir(CODE), [L.entry(M.LedgerEvent.ACTIVATE, product=CODE,
                                                      hashes={**b.hashes, "engine": "0" * 64, "policy": "1" * 64},
                                                      handle="ZzOwner", source="selftest")],
                     key=fakes.FAKE_SECRET_KEYS["ledger"], now=E.NOW + timedelta(minutes=5))
            client = FakeAsaClient.from_facts(run.facts)
            box.sent.clear()
            out2 = RUN.cycle(CODE, now=E.NOW + timedelta(hours=1), client=client, sleep=E._noop, worktree_ok=True,
                             pull=False, report=False, force=True, slot=M.Slot.AFTERNOON)
            lines = E._lines()
            eu = [x for x in lines if x.get("event") == "ENGINE_UPDATE"]
            pu = [x for x in lines if x.get("event") == "POLICY_UPDATE"]
            h.check("MM10 mã engine + policy khác lần kích hoạt → ghi ENGINE_UPDATE {from,to,commit} + POLICY_UPDATE; "
                    "VẪN LIVE (không cần KICHHOAT), không thư KICHHOAT",
                    len(eu) == 1 and eu[0]["from"] == "0" * 64 and eu[0]["to"] == b.hashes["engine"] and "commit" in eu[0]
                    and len(pu) == 1 and out2["run"].bundle.mode == M.Mode.LIVE
                    and not [m for m in box.sent if "KICH-HOAT" in m["subject"]],
                    f"{eu} {pu} {out2['run'].bundle.mode}")
            h.check("MM10 báo cáo nêu mã engine mới áp ngay + tự kiểm writer trước lệnh tăng chi",
                    any("Mã engine mới" in a.get("text", "") and "tự kiểm writer" in a.get("text", "")
                        for a in out2["run"].audit), str(out2["run"].audit))
            out3 = RUN.cycle(CODE, now=E.NOW + timedelta(hours=2), client=client, sleep=E._noop, worktree_ok=True,
                             pull=False, report=False, force=True, slot=M.Slot.EVENING)
            h.check("MM10 lượt sau (mã không đổi nữa) → KHÔNG ghi thêm ENGINE_UPDATE / POLICY_UPDATE",
                    len([x for x in E._lines() if x.get("event") in ("ENGINE_UPDATE", "POLICY_UPDATE")]) == 2
                    and not out3["run"].audit, str(out3["run"].audit))
        # ---- MM9b: khoá của máy này nhưng bản sao sổ trên nhánh do máy KHÁC đẩy (nhận khoá ngoài install) → nhập
        #      trước khi đẩy bản của mình
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr)
            E._prep(fr)
            mid = MC.ensure_machine_config(handle="ZzOwner", root=fr.root)["machine_id"]
            saved_doc = CLAIMS.claim_doc
            rel = (Path(paths.ledger_dir(CODE)).resolve().relative_to(Path(fr.root).resolve()) / "2026-11.jsonl")

            def doc(net: str, code: str, mine: bool = True) -> dict:
                d = saved_doc(net, code, mine)
                d["holder"]["machine_id"] = mid if mine else "selftest-other"
                d["mirror"] = {"holder": {"machine_id": "may-truoc", "host": "MAY-TRUOC"}, "at": "t",
                               "files": {rel.as_posix(): {"sha256": "0" * 64}}}
                return d
            CLAIMS.claim_doc = doc
            CLAIMS.calls.clear()
            CLAIMS.write_kw.clear()
            try:
                RUN.cycle(CODE, now=E.NOW, sleep=E._noop, worktree_ok=True, pull=False, narrate=False, send=False,
                          report=False)
            finally:
                CLAIMS.claim_doc = saved_doc
            names = [c[0] for c in CLAIMS.calls]
            h.check("MM9 bản sao sổ do máy KHÁC đẩy → máy giữ khoá NHẬP (tải bản sao) TRƯỚC nhịp tim đẩy bản của mình",
                    "download_mirror" in names and "heartbeat" in names
                    and names.index("download_mirror") < names.index("heartbeat"), str(CLAIMS.calls))
            h.check("MM9 (SAFETY-1) bản sao của máy khác CHƯA nhập được → nhịp tim KHÔNG kèm bản sao của máy này (không "
                    "đè KILL / lịch sử của máy trước)",
                    all(k[3]["files"] == 0 for k in CLAIMS.write_kw if k[0] == "heartbeat"), str(CLAIMS.write_kw))
        # ---- MM8b: giữ khoá, CHƯA kích hoạt (SHADOW), client giả → báo cáo vẫn gửi + Cc always_cc + thư KICHHOAT
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr)
            E._prep(fr)
            client = FakeAsaClient.from_facts(RUN.build_run(CODE, now=E.NOW).facts)
            box.sent.clear()
            out = RUN.cycle(CODE, now=E.NOW, client=client, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
            rep = [m for m in box.sent if not m["subject"].startswith("[")]
            h.check("MM8 SHADOW (chưa KICHHOAT) trên máy giữ khoá → báo cáo ngày GỬI (trước: chỉ khi LIVE), dòng đầu "
                    "CHỈ BÁO CÁO + 'chưa KICHHOAT', To = recipients.to, Cc gồm always_cc",
                    out["run"].bundle.mode == M.Mode.SHADOW and len(rep) == 1
                    and rep[0]["text"].startswith("CHỈ BÁO CÁO") and "KICHHOAT" in rep[0]["text"].split("\n")[0]
                    and _addrs(rep[0]["to"]) == {P.UA, P.LEAD} and P.BOSS in _addrs(rep[0]["cc"]),
                    str([(m["subject"], m["to"], m["cc"]) for m in box.sent]))
            h.check("MM8 SHADOW: thư ĐỀ XUẤT scale không gửi (chỉ khi LIVE); thư KICHHOAT có (máy tự xin kích hoạt)",
                    not [m for m in box.sent if m["subject"].startswith(f"[{M.SUBJECT_TAG}-DUYET]")
                         and "xem lại KPI" not in m["subject"]]
                    and [m for m in box.sent if "KICH-HOAT" in m["subject"]], str(box.subjects()))
        # ---- MM8c: máy KHÔNG giữ khoá → không thư, không sổ; báo cáo nêu lý do
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr, runner_here=False)
            E._prep(fr)
            box.sent.clear()
            CLAIMS.calls.clear()
            out = RUN.cycle(CODE, now=E.NOW, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
            md = Path(out["report"]["md_path"]).read_text(encoding="utf-8")
            h.check("MM8 máy KHÔNG giữ khoá → không thư nào, không sổ; báo cáo ghi 'CHỈ BÁO CÁO … không giữ khoá'",
                    not box.sent and not paths.ledger_dir(CODE).exists()
                    and "không giữ khoá ASA ZZ" in md, md[:500])
            h.check("MM9 máy không giữ khoá → KHÔNG nhịp tim (không đẩy gì lên nhánh khoá)",
                    not any(c[0] == "heartbeat" for c in CLAIMS.calls), str(CLAIMS.calls))
        # ---- MM11: hộp thư của máy, always_cc thiếu email, biên nhận MAIN khi báo cáo không gửi được
        with fakes.fake_root(control=P._control()) as fr:
            P._setup(fr, people={"super_approvers": ["ZzBoss"], "always_cc": ["ZzBoss", "ZzGhost"]})
            E._prep(fr)
            MC.ensure_machine_config(handle="ZzOwner", mailbox="bot-may", mailbox_address="bot.may@example.test",
                                     root=fr.root)
            h.check("MM11 hộp thư của MÁY (machine.json) thắng projects.json; địa chỉ đọc từ machine.json (không Gmail)",
                    RUN.bot_mailbox(CODE) == "bot-may" and RUN.bot_address(CODE) == "bot.may@example.test",
                    f"{RUN.bot_mailbox(CODE)} {RUN.bot_address(CODE)}")
            client = FakeAsaClient.from_facts(RUN.build_run(CODE, now=E.NOW).facts)
            got: list = []

            def flaky(code: str, msg: Any) -> Any:
                subj = str(msg.get("Subject", ""))
                if subj.startswith("[AUTOPILOT-NHIP]"):
                    got.append((subj, str(msg.get("To", "")), str(msg.get("Cc", "") or "")))
                    return None
                return "lỗi gửi giả" if not subj.startswith("[") else None
            RUN.send_mail = flaky
            out = RUN.cycle(CODE, now=E.NOW, client=client, sleep=E._noop, worktree_ok=True, pull=False, narrate=False)
            RUN.send_mail = box
            md = Path(out["report"]["md_path"]).read_text(encoding="utf-8")
            h.check("MM11 always_cc thiếu email (ZzGhost) → P1 'chưa Cc được ZzGhost' trong báo cáo, thư VẪN gửi",
                    "chưa Cc được ZzGhost" in md and any("chưa Cc được ZzGhost" in x for x in out["run"].mail_problems),
                    md[md.find("## 0."):md.find("## 0.") + 900])
            h.check("MM11 báo cáo ngày gửi lỗi → biên nhận MAIN '[AUTOPILOT-NHIP] ZZ ASA MAIN <ngày>' tới hộp của máy "
                    "(máy canh không báo thiếu)", got and "ASA MAIN" in got[0][0]
                    and "bot.may@example.test" in got[0][1] and out.get("receipt_error") is None, str(got))
            h.check("MM11 thư ngày: 'trả lời DUNG vào hộp <địa chỉ của máy>'",
                    "DUNG ZZ vào hộp bot.may@example.test" in out["report"]["msg"].get_body(
                        preferencelist=("plain",)).get_content())
            # danh bạ email chung ∪ cục bộ — MUST-1 (15/11/2026): trùng handle → GỘP email (cục bộ trước), không thay
            fr.write_json(fr.root / "config" / "autopilot_people.json",
                          {"_doc": "selftest", "directory": {"ZzShared": "shared@example.test",
                                                             "ZzLead": "khac@example.test"}})
            h.check("MM11 danh bạ: handle chỉ có trong config/autopilot_people.json → có email; trùng handle → GỘP "
                    "email cục bộ ∪ chung (MUST-1, không thay thế)", RUN._emails_for(["ZzShared"]) == ["shared@example.test"]
                    and RUN._emails_for(["ZzLead"]) == [E.LEAD, "khac@example.test"],
                    f"{RUN._emails_for(['ZzShared'])} {RUN._emails_for(['ZzLead'])}")
    finally:
        RUN.send_mail = saved_send


def _t_policy_summary(h: Harness) -> None:
    from asa_autopilot import run as RUN
    old = {"rules": {"R5_scale": {"budget_ladder_max": 2.0}}, "global": {"x": 1, "bot_user_ids": ["1"]}}
    new_t = {"rules": {"R5_scale": {"budget_ladder_max": 1.5}}, "global": {"x": 1, "bot_user_ids": ["2"]}}
    new_l = {"rules": {"R5_scale": {"budget_ladder_max": 2.5}}, "global": {"x": 2}}
    st, sl = RUN.policy_change_summary(old, new_t), RUN.policy_change_summary(old, new_l)
    h.check("MM10 tóm tắt policy: hạ trần thang ngân sách = siết; nâng = NỚI; khoá không đăng ký chiều = đổi; khoá động "
            "(bot_user_ids) bỏ qua", st["tightened"] == ["rules.R5_scale.budget_ladder_max"] and not st["loosened"]
            and not st["changed"] and sl["loosened"] == ["rules.R5_scale.budget_ladder_max"]
            and sl["changed"] == ["global.x"], f"{st} {sl}")
    h.check("MM10 chưa có ảnh chụp policy trước → baseline False (không đoán)",
            RUN.policy_change_summary(None, new_t)["baseline"] is False)


def run(tmp: Path) -> tuple[int, int, list[str]]:
    h = Harness("multimachine")
    _t_claims_and_keys(h)
    _t_install(h)
    _t_writer_claim(h, tmp)
    _t_discover(h, tmp)
    _t_capability(h)
    _t_cycle(h)
    _t_policy_summary(h)
    return h.result()
