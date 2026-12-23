"""Selftest nhóm `multimachine` — UAC Autopilot chạy trên NHIỀU máy (14/11/2026): run.py / executor / writer theo
D3 (giữ khoá thay runner) · D5 (cập nhật engine / policy, tự kiểm) · D6 (hộp thư của máy, Cc always_cc) · D7 (năng lực
ghi) · D8 (install / uninstall / heartbeat). Gốc giả + sổ khoá GIẢ + PowerShell GIẢ: không mạng, không git push / fetch,
không đăng ký Task Scheduler thật, không gửi thư thật.

M1 open_session đọc sổ khoá (HoldResult giả): giữ khoá → is_runner + khoá HMAC + số máy dùng chung tài khoản / quota
   (claims_view) gắn vào GuardContext (G03 / G16 / G24), executor._carry giữ chúng; không giữ → chỉ báo cáo, ghi chú
   nêu ai giữ, báo cáo nêu lý do; mất mạng mà khoá đã lưu còn hạn → vẫn giữ + ghi chú; đọc sổ khoá lỗi → không giữ.
M2 install: kế hoạch (không --yes) — task cho NGƯỜI DÙNG HIỆN TẠI (Interactive, không mật khẩu); --yes: machine.json,
   khoá HMAC tự sinh, claim, nhập bản sao sổ, installed.json, khoá LOOP; bị từ chối / nhập REFUSED → dừng TRƯỚC khi
   đăng ký lịch; --takeover thiếu lý do → từ chối.
M3 uninstall: gỡ ĐÚNG task đã ghi, nhả khoá kèm bản sao sổ + lý do, installed.json sạch, nhả LOOP khi hết sản phẩm GG;
   mất mạng → task vẫn gỡ, có lệnh thử lại. heartbeat đầu lượt mang bản sao sổ.
M4 năng lực ghi (D7): WRITE_OK / NO_WRITE_KEY / NO_BOT_IDENTITY / NO_HMAC / NOT_HOLDER → SHADOW + MỘT dòng, không
   ném; live_client thật (writer giả) phân loại đúng; `_dispatch execute` thiếu chìa → mã 0, không dò chìa hằng ngày.
M5 D5: tự kiểm đạt → SELFCHECK_OK; mã engine đổi + tự kiểm trượt → ENGINE_UPDATE + SELFCHECK_FAIL + P1 (ALERT, một thư)
   + gctx.engine_selfcheck = False; trượt gần đây → không chạy lại; POLICY_UPDATE mốc đầu + nới / siết; default_selfcheck
   (runner giả: đạt / trượt / quá giờ).
M6 D6 thư: dòng đầu thư ngày = hộp nhận DUNG; To lùi về always_cc; danh bạ chung config/autopilot_people.json cấp
   email Cc; always_cc thiếu email → [P1] (thư vẫn gửi); token người duyệt trên máy → P2, không KILL.
M7 writer: _RunnerAuthz.holds_claim hỏi config.holds_claim(fetch=False) (NOT_CLAIM_HOLDER — google_ads_update
   --selftest 62/64/82/84 phủ mọi đường ghi kể cả lệnh tay).

Chạy riêng:  python scripts/uac_autopilot/selftest.py --area multimachine
"""
from __future__ import annotations

import contextlib
import dataclasses
import io
import json
import shutil
import subprocess
import sys
from datetime import timedelta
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
OWNER = f"owner@{fakes.FAKE_DOMAIN}"
BOSS = f"boss@{fakes.FAKE_DOMAIN}"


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


def _claim(code: str = CODE, *, host: str = "MAY-NAY", mid: str = "m-0001", status: str = "ACTIVE") -> dict:
    return {"schema": 1, "network": "GG", "product": code, "status": status,
            "holder": {"host": host, "user": "nguoi", "machine_id": mid, "handle": "ZzOwner"},
            "mailbox": {"label": "zz-bot", "address": fakes.FAKE_BOT}, "lease_until": "2026-11-06T03:30:00Z"}


def _holds(ok: bool, reason: str = "", *, offline: bool = False, claim: Optional[dict] = None):
    def fn(net: str, code: str, *, fetch: bool = False, **kw: Any) -> Any:
        fn.calls.append((net, code, fetch))
        return _CL().HoldResult(ok, reason or ("máy này giữ khoá" if ok else "không giữ"), claim or _claim(code),
                                offline)
    fn.calls = []
    return fn


class FakeClaims:
    """Sổ khoá giả (giao diện autopilot_core.claims): ghi lại mọi lời gọi, không git, không mạng."""

    def __init__(self, *, deny: bool = False, release_offline: bool = False, mirror_src: Optional[Path] = None,
                 loop_free: bool = True) -> None:
        self.calls: list[tuple] = []
        self.deny, self.release_offline, self.mirror_src = deny, release_offline, mirror_src
        self.loop_held = not loop_free
        self.loop_other = False

    def status(self, network: Any = None, product: Any = None, fetch: bool = True, **kw: Any) -> Any:
        self.calls.append(("status", network, product, fetch))
        return _CL().StatusResult(True, False, True, "tip", [dict(_claim(), _mine=False, _expired=False)])

    def claim(self, net: str, code: str, *, takeover: bool = False, reason: Any = None, mirror_files: Any = None,
              **kw: Any) -> Any:
        self.calls.append(("claim", net, code, takeover, reason))
        CL = _CL()
        if code == "LOOP":
            self.loop_held = True
            return CL.ClaimResult(True, "acquired", "ĐÃ NHẬN khoá GG LOOP.", claim=_claim("LOOP"), written=True)
        if self.deny:
            return CL.ClaimResult(False, "denied", f"TỪ CHỐI nhận khoá GG {code}: đang ở máy KHAC/khac (ZzLead2)",
                                  claim=_claim(code, host="KHAC", mid="m-9999"))
        return CL.ClaimResult(True, "acquired", f"ĐÃ NHẬN khoá GG {code} — máy này chạy sản phẩm.",
                              claim=_claim(code), written=True, commit="c" * 40)

    def heartbeat(self, net: str, code: str, *, force: bool = False, mirror_files: Any = None, **kw: Any) -> Any:
        self.calls.append(("heartbeat", net, code, sorted(mirror_files or {}), str(kw.get("root") or "")))
        return _CL().ClaimResult(True, "noop", f"{net} {code}: nhịp tim còn mới.", claim=_claim(code))

    def release(self, net: str, code: str, *, reason: str, mirror_files: Any = None, **kw: Any) -> Any:
        self.calls.append(("release", net, code, reason, sorted(mirror_files or {})))
        CL = _CL()
        if code == "LOOP":
            self.loop_held = False
            return CL.ClaimResult(True, "released", "ĐÃ NHẢ khoá GG LOOP.")
        if self.release_offline:
            return CL.ClaimResult(False, "offline", "push lỗi mạng — chưa ghi sổ khoá", offline=True,
                                  retry_cmd=CL.retry_command("release", net, code, reason))
        return CL.ClaimResult(True, "released", f"ĐÃ NHẢ khoá {net} {code} — máy khác giờ nhận được.")

    def holds(self, net: str, code: str, *, fetch: bool = True, **kw: Any) -> Any:
        self.calls.append(("holds", net, code, fetch))
        if code == "LOOP":
            return _CL().HoldResult(self.loop_held, "LOOP", _claim("LOOP") if self.loop_held else None)
        return _CL().HoldResult(not self.deny, "giả", _claim(code))

    def download_mirror(self, net: str, code: str, dest: Any, *, fetch: bool = True, **kw: Any) -> Any:
        self.calls.append(("download", net, code, fetch))
        if self.mirror_src is not None and self.mirror_src.exists():
            shutil.copytree(self.mirror_src, dest, dirs_exist_ok=True)
        return SimpleNamespace(ok=True, message="", source={"host": "MAY-CU", "machine_id": "m-cu"},
                               manifest={"commit": "1" * 40, "files": {}}, commit="2" * 40)

    def ops(self, name: str) -> list[tuple]:
        return [c for c in self.calls if c[0] == name]


# ----------------------------------------------------------------------------- M1
def _t_session(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from uac_autopilot import executor as X
    from uac_autopilot import report as RP
    with fakes.fake_root(tmp / "m1", control_mode="APPROVE"):
        view = [dict(_claim(CODE), _expired=False),
                dict(_claim(fakes.FAKE_OTHER_CODE, host="KHAC", mid="m-0002"), _expired=False)]
        hk = _holds(True, "máy này giữ khoá GG ZZ tới 2026-11-06T03:30:00Z (UTC)")
        s = R.open_session(CODE, now=E.NOW, holds=hk, worktree=(True, E.COMMIT), claims_view=view)
        h.check("M1 giữ khoá (sổ khoá) → is_runner, đủ khoá HMAC, ghi được; đọc sổ khoá không fetch (đầu lượt đã gia hạn)",
                s.run.is_runner and s.can_write and set(s.keys) == set(T.SECRET_KEY_NAMES) and hk.calls == [
                    ("GG", CODE, False)], f"{s.run.is_runner} {sorted(s.keys)} {hk.calls}")
        h.check("M1 D7: số máy giữ khoá cùng tài khoản (ZZ + YY dùng chung) = 2, quota API = 2",
                s.account_holders == {fakes.FAKE_ACCOUNT: 2} and s.api_holders == 2,
                f"{s.account_holders} {s.api_holders}")
        g = R.gctx_for(s, R.Analysis())
        c = X._carry(g, effective_mode=T.Mode.SHADOW)
        h.check("M1 GuardContext mang claim_hold / worktree_dirty / account_holders / api_holders / engine_selfcheck; "
                "executor._carry giữ nguyên",
                all(getattr(c, k, "x") == getattr(g, k, "y") for k in X.GCTX_EXTRAS if k not in ("settings", "tree"))
                and g.claim_hold is s.claim_hold and g.account_holders == {fakes.FAKE_ACCOUNT: 2}
                and g.worktree_dirty == [] and g.engine_selfcheck is None, str({k: getattr(c, k, None)
                                                                              for k in X.GCTX_EXTRAS[2:]}))
        why = "khoá GG ZZ đang ở máy KHAC/khac (ZzLead2), hộp zz-bot, hạn tới 2026-11-06T03:30:00Z (UTC)"
        sn = R.open_session(CODE, now=E.NOW, holds=_holds(False, why, claim=_claim(CODE, host="KHAC")))
        h.check("M1 máy khác giữ khoá → chỉ báo cáo (dry_run, không khoá HMAC, không sổ), ghi chú nêu ai giữ",
                not sn.run.is_runner and sn.run.dry_run and not sn.keys and not sn.can_write
                and sn.mode is T.Mode.SHADOW and any("không giữ khoá (GG, ZZ)" in n and "KHAC" in n for n in sn.notes),
                str(sn.notes)[:300])
        reasons = RP._mode_reasons(mode=sn.mode, control=sn.control, activation=sn.activation, kill=sn.kill,
                                   run=sn.run)
        h.check("M1 báo cáo nêu lý do: máy không giữ khoá sản phẩm + ai đang giữ",
                any("không giữ khoá sản phẩm" in r and "KHAC" in r for r in reasons), str(reasons))
        st = R.status_dict(sn)
        h.check("M1 status: khối claim (không giữ, lý do, người giữ) + hộp thư hiệu lực",
                st["claim"]["holder"] is False and "KHAC" in st["claim"]["reason"] and st["claim"]["held_by"]
                == "KHAC/nguoi" and st["mailbox"]["label"] == fakes.FAKE_MAILBOX, json.dumps(st["claim"]))
        pf = R.preflight(sn)
        h.check("M1 preflight: máy không giữ khoá → chỉ báo cáo + cách cài (install --yes), không còn chữ runner.host",
                any("không giữ khoá (GG, ZZ)" in p and "install --yes" in p for p in pf)
                and not any("runner.host" in p for p in pf), str(pf)[:300])
        so = R.open_session(CODE, now=E.NOW, holds=_holds(True, "máy này giữ khoá — đang offline, dùng bản khoá đã lưu",
                                                          offline=True), worktree=(True, E.COMMIT), claims_view=[])
        h.check("M1 mất mạng, khoá đã lưu còn hạn → vẫn giữ (ghi được) + ghi chú sổ khoá; không đọc được số máy → 1",
                so.run.is_runner and so.can_write and any(n.startswith("Sổ khoá:") for n in so.notes)
                and so.api_holders == 1, str(so.notes)[:200])

        def boom(*a: Any, **k: Any) -> Any:
            raise RuntimeError("git hỏng (giả)")
        sb = R.open_session(CODE, now=E.NOW, holds=boom)
        h.check("M1 đọc sổ khoá lỗi → không giữ khoá (fail-closed), chỉ báo cáo",
                not sb.run.is_runner and not sb.can_write and any("không đọc được sổ khoá" in n for n in sb.notes),
                str(sb.notes)[:200])
        sr = R.open_session(CODE, now=E.NOW)
        h.check("M1 máy chưa cài (gốc giả không có machine.json) → không giữ khoá nào",
                not sr.run.is_runner and any("machine.json" in n for n in sr.notes), str(sr.notes)[:200])


# ----------------------------------------------------------------------------- M2 + M3
def _write_mirror(src: Path, *, bad: bool = False) -> None:
    """Bản sao sổ của 'máy cũ' — dòng hợp lệ ký bằng khoá KHÁC (máy cũ), hoặc dòng hỏng (khác sản phẩm)."""
    from uac_autopilot import ledger as L
    with fakes.fake_root(src.parent / (src.name + "_old")) as fr_old:
        old_key = bytes(reversed(fakes.FAKE_SECRET_KEYS["ledger"]))
        L.append(CODE, {"event": "KILL", "run_id": "r", "actor": "human:ZzLead1", "note": "DUNG qua email",
                        "detail": {"scope": CODE, "source": "email", "by": "ZzLead1"}}, key=old_key,
                 now=_E().NOW - timedelta(days=2))
        for rel, f in L.mirror_files(CODE).items():
            out = src / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            data = f.read_bytes()
            if bad:
                data = data.replace(f'"product": "{CODE}"'.encode(), b'"product": "YY"').replace(
                    f'"product":"{CODE}"'.encode(), b'"product":"YY"')
            out.write_bytes(data)
        assert fr_old


def _t_install(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from autopilot_core import machine as MC
    from autopilot_core import taskreg as TR
    mirror = tmp / "mirror_ok"
    _write_mirror(mirror)
    bad_mirror = tmp / "mirror_bad"
    _write_mirror(bad_mirror, bad=True)
    with fakes.fake_root(tmp / "m2", control_mode="APPROVE", with_secrets=False) as fr:
        root = Path(fr.root)
        s0 = R.open_session(CODE, now=E.NOW, dry_run=True)
        fc = FakeClaims()
        p0 = R.install(s0, yes=False, register_loop=False, claims_mod=fc)
        ps = "\n".join(p0["plan"]["powershell"])
        h.check("M2 kế hoạch (không --yes): task Interactive cho người dùng hiện tại, không mật khẩu; chưa ghi gì",
                "-LogonType Interactive" in ps and "-Password" not in ps and not p0["registered"]
                and not MC.machine_path(root).exists() and not fc.ops("claim") and "KHAC" not in str(p0.get("current"))
                and "MAY-NAY" in str(p0.get("current")), f"{p0.get('current')} {fc.calls}")
        h.raises("M2 --takeover thiếu --reason → ConfigError, không ghi gì", T.ConfigError, R.install, s0, yes=True,
                 takeover=True, register_loop=False, claims_mod=fc)
        h.check("M2 takeover thiếu lý do: chưa tạo machine.json / khoá / gọi sổ khoá",
                not MC.machine_path(root).exists() and not fc.ops("claim"), str(fc.calls))
        h.check("M2 trước --yes: máy chưa có khoá HMAC", not any((fr.secrets_dir() / f"{n}-hmac.key").exists()
                                                                for n in T.SECRET_KEY_NAMES))
        # bị từ chối
        fd, rd = FakeClaims(deny=True), TR.FakeRunner()
        h.raises("M2 máy khác giữ khoá → NotRunnerError nêu máy đang giữ", T.NotRunnerError, R.install, s0, yes=True,
                 register_loop=False, claims_mod=fd, taskreg_runner=rd, platform="win32", git_hooks=False)
        try:
            R.install(s0, yes=True, register_loop=False, claims_mod=fd, taskreg_runner=rd, platform="win32",
                      git_hooks=False)
            msg = ""
        except T.NotRunnerError as exc:
            msg = str(exc)
        h.check("M2 từ chối: thông điệp nêu máy/người đang giữ; KHÔNG gọi PowerShell, không installed.json",
                "KHAC" in msg and "KHÔNG cài lịch" in msg and rd.calls == [] and not TR.installed_path(root).exists(),
                msg[:300])
        h.check("M2 bước (1)(2) chạy trước khi xin khoá (thiết kế D8): machine.json + đủ 4 khoá HMAC đã có (vô hại)",
                MC.machine_path(root).exists() and all((fr.secrets_dir() / f"{n}-hmac.key").exists()
                                                       for n in T.SECRET_KEY_NAMES))
        # nhập bản sao hỏng → dừng trước khi đăng ký lịch
        fb, rb = FakeClaims(mirror_src=bad_mirror), TR.FakeRunner()
        h.raises("M2 bản sao sổ hỏng (REFUSED) → dừng TRƯỚC khi đăng ký lịch", T.ConfigError, R.install, s0, yes=True,
                 register_loop=False, claims_mod=fb, taskreg_runner=rb, platform="win32", git_hooks=False)
        h.check("M2 REFUSED: không PowerShell, không installed.json, sổ máy không có dòng nào",
                rb.calls == [] and not TR.installed_path(root).exists() and not _ledger_lines(), str(rb.calls)[:200])
        shutil.rmtree(root / ".autopilot-runtime" / "mirror", ignore_errors=True)
        # cài thành công: nhập bản sao (KILL của máy cũ được giữ), đăng ký lịch, khoá LOOP
        fok, rok = FakeClaims(mirror_src=mirror), TR.FakeRunner()
        res = R.install(s0, yes=True, register_loop=False, handle="ZzOwner", mailbox="zz-bot", claims_mod=fok,
                        taskreg_runner=rok, platform="win32", git_hooks=False,
                        address_reader=lambda label: fakes.FAKE_BOT)
        mc = MC.machine_config(root) or {}
        h.check("M2 --yes: machine.json (machine_id, handle, hộp + địa chỉ đọc được)",
                res["ok"] and mc.get("handle") == "ZzOwner" and mc.get("mailbox") == "zz-bot"
                and mc.get("mailbox_address") == fakes.FAKE_BOT and len(mc.get("machine_id") or "") == 36, str(mc))
        h.check("M2 --yes: khoá HMAC đã có thì không tạo lại; kết quả không chứa nội dung khoá",
                res["keys_created"] == []
                and not any(fr.secrets_dir().joinpath(f"{n}-hmac.key").read_text() in json.dumps(res, default=str)
                            for n in T.SECRET_KEY_NAMES), str(res["keys_created"]))
        order = [c[0] for c in fok.calls if c[0] in ("claim", "download")]
        h.check("M2 --yes: xin khoá (GG, ZZ) TRƯỚC, rồi tải + nhập bản sao sổ của máy cũ (không fetch lại)",
                order[:2] == ["claim", "download"] and fok.ops("claim")[0][:3] == ("claim", "GG", CODE)
                and fok.ops("download")[0][3] is False and res["import"]["status"] == "IMPORTED",
                f"{fok.calls} {res['import']}")
        from uac_autopilot import config as C
        from uac_autopilot import ledger as L
        st = L.load_state(CODE, key=C.load_secret_key("ledger"), now=E.NOW)
        h.check("M2 nhập: KILL của máy cũ vẫn hiệu lực trên máy mới (KILL thắng), sổ mở đầu bằng IMPORT",
                st.chain_ok and st.kill is not None and st.kill.active and _ledger_lines()[0].get("event") == "IMPORT",
                str([x.get("event") for x in _ledger_lines()]))
        reg = [c for c in rok.calls if "Register-ScheduledTask" in c["script"]]
        inst = TR.load_installed(root)["entries"].get(f"GG:{CODE}") or {}
        h.check("M2 --yes: đăng ký 10 task cho người dùng hiện tại (PowerShell GIẢ) + installed.json ghi tên + dấu vân "
                "tay lịch",
                res["registered"] and len(reg) == 1 and reg[0]["script"].count("Register-ScheduledTask") == 10
                and "-LogonType Interactive" in reg[0]["script"] and len(inst.get("tasks") or []) == 10
                and inst.get("fingerprint") == res["plan"]["fingerprint"], str(inst.get("tasks"))[:200])
        h.check("M2 --yes: xin khoá learning loop (GG, LOOP) còn trống", res["loop_claim"]["ok"]
                and any(c[:3] == ("claim", "GG", "LOOP") for c in fok.calls), str(res["loop_claim"]))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            R._print_install(res, yes=True, as_json=False)
        h.check("M2 in kết quả tiếng Việt (máy, khoá, sổ, task, LOOP), không lộ khoá", "Đã đăng ký 10 task" in out.getvalue()
                and "ĐÃ NHẬN khoá" in out.getvalue(), out.getvalue()[:300])
        # M3 heartbeat + uninstall
        hb = R.claim_heartbeat(CODE, claims_mod=fok)
        hb_call = fok.ops("heartbeat")[-1] if fok.ops("heartbeat") else ()
        h.check("M3 heartbeat đầu lượt: gọi sổ khoá với bản sao sổ (tháng sổ máy) + gốc repo",
                hb is not None and hb.ok and hb_call and any("/uac-autopilot/ledger/" in x for x in hb_call[3])
                and Path(hb_call[4]).resolve() == root.resolve(), str(hb_call)[:300])
        s1 = R.open_session(CODE, now=E.NOW, dry_run=True)
        pv = R.uninstall(s1, yes=False, claims_mod=fok)
        h.check("M3 uninstall (không --yes): chỉ liệt kê đúng 10 task đã ghi, không gỡ / nhả",
                pv["installed"] and len(pv["tasks"]) == 10 and not fok.ops("release"), str(pv)[:200])
        ru = TR.FakeRunner(existing=inst.get("tasks") or [])
        un = R.uninstall(s1, yes=True, reason="chuyển ZZ sang máy khác", claims_mod=fok, taskreg_runner=ru,
                         platform="win32")
        rel = [c for c in fok.ops("release") if c[2] == CODE]
        h.check("M3 uninstall --yes: gỡ ĐÚNG 10 task (Unregister), installed.json không còn mục GG:ZZ",
                un["ok"] and len(un["removed"]) == 10 and not TR.installed_path(root).exists()
                and all("Unregister-ScheduledTask" in c["script"] for c in ru.calls), str(un)[:300])
        h.check("M3 nhả khoá (GG, ZZ) kèm lý do + bản sao sổ cuối; hết sản phẩm GG → nhả khoá LOOP",
                un["released"] and rel and rel[0][3] == "chuyển ZZ sang máy khác"
                and any("/uac-autopilot/ledger/" in x for x in rel[0][4])
                and (un["loop"] or {}).get("released") is True, f"{rel} {un['loop']}")
        # gỡ task LỖI → CHƯA nhả khoá (như ASA mã 5): lịch còn chạy thì máy vẫn phải giữ khoá
        fe = FakeClaims()
        une = R.uninstall(s1, yes=True, claims_mod=fe, taskreg_runner=TR.FakeRunner(fail=True), platform="win32")
        h.check("M3 gỡ task LỖI → KHÔNG nhả khoá (không gọi release), ok=False, lệnh chạy lại uninstall --yes",
                not une["ok"] and une["task_errors"] and not fe.ops("release") and not une["released"]
                and (une["release"] or {}).get("action") == "kept" and "--product ZZ uninstall --yes" in une["retry_cmd"],
                str(une)[:300])
        # mất mạng khi nhả khoá
        fo = FakeClaims(release_offline=True)
        un2 = R.uninstall(s1, yes=True, claims_mod=fo, taskreg_runner=TR.FakeRunner(), platform="win32")
        h.check("M3 nhả khoá lỗi mạng → task vẫn gỡ, có lệnh thử lại (lệnh của engine `uninstall --yes` — đẩy bản sao "
                "+ nhả; hoặc claims.py release … --yes), ok=False",
                not un2["ok"] and ("claims.py release --network GG --product ZZ" in un2["retry_cmd"]
                                   or "--product ZZ uninstall --yes" in un2["retry_cmd"])
                and un2["absent"], str(un2)[:300])


def _ledger_lines() -> list[dict[str, Any]]:
    from uac_autopilot import ledger as L
    try:
        return [dict(x) for x in L.read(CODE)]
    except Exception:  # noqa: BLE001
        return []


# ----------------------------------------------------------------------------- M4
def _t_capability(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from uac_autopilot import config as C
    from uac_autopilot import executor as X
    with fakes.fake_root(tmp / "m4", control_mode="APPROVE") as fr:
        E._scenario(fr, E.AS_OF)
        E._activate(fr, "APPROVE")
        s = E._session(T.RunSlot.MAIN, E.NOW)
        cl = R.open_write_client(s, opener=lambda pol: SimpleNamespace(bot_identity="bot@vi.du"))
        h.check("M4 đủ khoá + chìa + bot_identity → WRITE_OK, giữ chế độ, danh tính bot từ chìa",
                cl is not None and s.write_capability == X.WRITE_OK and s.mode is T.Mode.APPROVE
                and s.bot_identities == ["bot@vi.du"], f"{s.write_capability} {s.mode.value}")

        def raise_(exc: Exception):
            def f(pol: Any) -> Any:
                raise exc
            return f
        for cap in (X.NO_WRITE_KEY, X.NO_BOT_IDENTITY):
            s2 = E._session(T.RunSlot.MAIN, E.NOW)
            c2 = R.open_write_client(s2, opener=raise_(X.WriteKeyMissing(cap, f"giả {cap}")))
            R.reload_ledger(s2)
            h.check(f"M4 {cap} → không client, SHADOW (giữ qua đọc lại sổ), MỘT dòng nêu máy + lý do, không ném",
                    c2 is None and s2.write_capability == cap and s2.mode is T.Mode.SHADOW and s2.force_shadow
                    and sum(f"({cap})" in n for n in s2.notes) == 1 and "FAKE-RUNNER/uacrunner" in str(s2.notes),
                    str(s2.notes)[-1:])
        s3 = E._session(T.RunSlot.MAIN, E.NOW)
        s3.keys.pop("permit")
        h.check("M4 thiếu khoá HMAC permit → NO_HMAC, không mở chìa",
                R.open_write_client(s3, opener=raise_(AssertionError("không được mở"))) is None
                and s3.write_capability == X.NO_HMAC and s3.mode is T.Mode.SHADOW, s3.write_capability)
        s4 = E._session(T.RunSlot.MAIN, E.NOW, is_runner=False)
        h.check("M4 không giữ khoá → NOT_HOLDER (không thêm dòng trùng)",
                R.open_write_client(s4) is None and s4.write_capability == X.NOT_HOLDER
                and not any("NOT_HOLDER" in n for n in s4.notes), str(s4.notes)[:200])

        class _GauNoKey:
            @staticmethod
            def load_creds() -> dict:
                exc = Exception("Thiếu config/google-ads-credentials.json (giả)")
                exc.code = "NO_CREDENTIALS"   # type: ignore[attr-defined]
                raise exc

        class _GauNoBot:
            @staticmethod
            def load_creds() -> dict:
                return {"developer_token": "d", "refresh_token": "r"}
        with _patched(C, is_runner=lambda pol, **k: True):
            with _patched(X, _gau=lambda: _GauNoKey):
                try:
                    X.live_client(s.policy)
                    got = None
                except X.WriteKeyMissing as exc:
                    got = exc
            h.check("M4 live_client: writer báo thiếu chìa → WriteKeyMissing(NO_WRITE_KEY) (không phải Refused chết lượt)",
                    got is not None and got.capability == X.NO_WRITE_KEY and isinstance(got, T.ConfigError)
                    and "NO_CREDENTIALS" in str(got), repr(got))
            with _patched(X, _gau=lambda: _GauNoBot):
                try:
                    X.live_client(s.policy)
                    got = None
                except X.WriteKeyMissing as exc:
                    got = exc
            h.check("M4 live_client: chìa thiếu bot_identity → NO_BOT_IDENTITY, chỉ cách sửa (google_ads_oauth.py)",
                    got is not None and got.capability == X.NO_BOT_IDENTITY and "google_ads_oauth.py" in str(got),
                    repr(got))
        with _patched(C, is_runner=lambda pol, **k: False):
            h.raises("M4 live_client: không giữ khoá → NotRunnerError nêu sổ khoá", T.NotRunnerError, X.live_client,
                     s.policy)
        # _dispatch execute MAIN trên máy giữ khoá nhưng KHÔNG có chìa Google: mã 0, không dò chìa (không P1 hằng ngày)
        from uac_autopilot import token_health as TH
        seen: dict[str, Any] = {"probe": 0}
        fc = FakeClaims()
        real_open = R.open_session

        def opener(*a: Any, **k: Any) -> Any:
            k.setdefault("worktree", (True, E.COMMIT))
            seen["order"] = [c[0] for c in fc.calls]
            seen["sess"] = real_open(*a, **k)
            return seen["sess"]

        def sub_probe(*a: Any, **k: Any) -> Any:
            seen["probe"] += 1
            return lambda acct: {"account": acct, "status": TH.OK, "currency": "", "why": ""}
        hold = _holds(True, "máy này giữ khoá GG ZZ (giả)")
        out = io.StringIO()
        ns = R._sub_parser("execute").parse_args(["--slot", "MAIN", "--no-narrative"])
        with _patched(C, claim_hold=lambda code, **k: hold("GG", code, **k)), \
                _patched(X, live_client=raise_(X.WriteKeyMissing(X.NO_WRITE_KEY, "thiếu chìa (giả)"))), \
                _patched(TH, subprocess_probe=sub_probe), \
                _patched(R, open_session=opener, _claims_mod=lambda: fc, _now=lambda: E.NOW,
                         GmailMailClient=lambda label, always_cc=(): fakes.FakeMailbox(always_cc=always_cc)), \
                contextlib.redirect_stdout(out):
            rc = R._dispatch(CODE, "execute", ns)
        sx = seen.get("sess")
        h.check("M4 _dispatch execute MAIN thiếu chìa ghi → mã 0, SHADOW, một dòng NO_WRITE_KEY, KHÔNG dò chìa",
                rc == 0 and sx is not None and sx.write_capability == X.NO_WRITE_KEY and sx.mode is T.Mode.SHADOW
                and seen["probe"] == 0, f"rc={rc} {getattr(sx, 'write_capability', None)} probe={seen['probe']}")
        h.check("M4 _dispatch execute: gia hạn khoá (heartbeat + bản sao sổ) TRƯỚC khi mở phiên; không tự kiểm lồng "
                "trong selftest (MUST-2: đọc khoá — holds — để biết bản sao của ai rồi mới gia hạn)",
                [x for x in (seen.get("order") or []) if x != "holds"] == ["heartbeat"]
                and "engine_update" not in out.getvalue(),
                str(seen.get("order")))


# ----------------------------------------------------------------------------- M5
def _t_engine_update(h: Harness, tmp: Path) -> None:
    """Bọc: luôn trả lại config.engine_sha thật (phép thử giả lập "pull code mới" bằng cách thay hàm này)."""
    from uac_autopilot import config as C
    orig = C.engine_sha
    try:
        _t_engine_update_body(h, tmp)
    finally:
        C.engine_sha = orig


def _t_engine_update_body(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    from uac_autopilot import executor as X
    from uac_autopilot import ledger as L
    with fakes.fake_root(tmp / "m5", control_mode="APPROVE") as fr:
        E._scenario(fr, E.AS_OF)
        E._activate(fr, "APPROVE")
        calls: list[str] = []

        def ok_check() -> dict:
            calls.append("ok")
            return {"ok": True, "why": "", "summary": "TỔNG: 9/9 phép đạt — XANH", "seconds": 1.0}

        def bad_check() -> dict:
            calls.append("bad")
            return {"ok": False, "why": "nhóm trượt: e2e", "summary": "TỔNG: 8/9 phép đạt — ĐỎ", "seconds": 1.0}
        s1 = E._session(T.RunSlot.MAIN, E.NOW)
        box = fakes.FakeMailbox()
        r1 = R.engine_update_stage(s1, ok_check, mailbox=box)
        ev1 = [x.get("event") for x in s1.lines]
        marks = L.audit_marks(s1.lines)
        h.check("M5 lần đầu: POLICY_UPDATE (mốc đầu, ảnh chụp) + ENGINE_UPDATE + tự kiểm đạt → SELFCHECK_OK, chạy thường",
                r1["selfcheck"] == "ok" and s1.engine_selfcheck is True and calls == ["ok"]
                and {"POLICY_UPDATE", "ENGINE_UPDATE", "SELFCHECK_OK"} <= set(ev1)
                and (marks["POLICY_UPDATE"]["detail"] or {}).get("first") is True
                and marks["SELFCHECK_OK"]["engine_sha"] == s1.hashes["engine_sha"] and not box.sent,
                f"{r1} {ev1[-4:]}")
        h.check("M5 dòng kiểm toán không chứa email, chuỗi sổ còn nguyên",
                L.load_state(CODE, key=fakes.FAKE_SECRET_KEYS["ledger"], now=E.NOW).chain_ok
                and "@" not in json.dumps([x for x in s1.lines if x.get("event") in L.EXTRA_EVENTS])
                if True else False)
        s2 = E._session(T.RunSlot.POLL, E.NOW + timedelta(minutes=30))
        n2 = len(s2.lines)
        r2 = R.engine_update_stage(s2, ok_check, mailbox=box)
        h.check("M5 cùng mã engine + policy → không tự kiểm lại, không ghi thêm dòng",
                r2["selfcheck"] == "already_ok" and calls == ["ok"] and len(s2.lines) == n2 and s2.engine_selfcheck,
                f"{r2} {len(s2.lines)}/{n2}")
        old_e = s2.hashes["engine_sha"]
        from uac_autopilot import config as C
        new_engine = _patched(C, engine_sha=lambda paths=None: "f" * 64)      # pull code mới: mã engine đổi
        new_engine.__enter__()
        s3 = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=1))
        r3 = R.engine_update_stage(s3, bad_check, mailbox=box)
        m3 = L.audit_marks(s3.lines)
        g3 = R.gctx_for(s3, R.Analysis())
        h.check("M5 mã engine đổi + tự kiểm TRƯỢT → ENGINE_UPDATE {cũ → mới} + SELFCHECK_FAIL; engine_selfcheck=False "
                "→ GuardContext (G04: chỉ giảm/phanh/dừng), executor._carry giữ",
                r3["selfcheck"] == "failed" and s3.engine_selfcheck is False and g3.engine_selfcheck is False
                and X._carry(g3).engine_selfcheck is False
                and m3["ENGINE_UPDATE"]["detail"] == {"from": old_e, "to": "f" * 64, "commit": E.COMMIT}
                and m3["SELFCHECK_FAIL"]["engine_sha"] == "f" * 64, str(r3))
        alerts = [a for a in s3.alerts if a.get("code") == "SELFCHECK"]
        h.check("M5 tự kiểm trượt → P1 trong báo cáo + dòng ALERT + MỘT thư cảnh báo (Cc always_cc ở điểm gửi)",
                len(alerts) == 1 and alerts[0]["p"] == "P1" and "e2e" in alerts[0]["text"]
                and any(x.get("event") == "ALERT" and (x.get("detail") or {}).get("code") == "SELFCHECK"
                        for x in s3.lines)
                and len(box.sent) == 1 and "[UAC-CANH-BAO]" in str(box.sent[0]["msg"]["Subject"]),
                f"{alerts} {[s['msg']['Subject'] for s in box.sent]}")
        s4 = E._session(T.RunSlot.POLL, E.NOW + timedelta(hours=2))
        n4 = len(s4.lines)
        r4 = R.engine_update_stage(s4, ok_check, mailbox=box)
        h.check("M5 trượt < 24 giờ trước cho đúng mã này → không chạy lại, vẫn chỉ giảm, P1 trong báo cáo, không thư "
                "thêm", r4["selfcheck"] == "failed_recently" and calls == ["ok", "bad"] and s4.engine_selfcheck is False
                and len(s4.lines) == n4 and len(box.sent) == 1, str(r4))
        s5 = E._session(T.RunSlot.MAIN, E.NOW + timedelta(days=2))
        r5 = R.engine_update_stage(s5, ok_check, mailbox=box)
        h.check("M5 quá 24 giờ → tự kiểm lại; đạt → SELFCHECK_OK, chạy thường (không ghi ENGINE_UPDATE lần hai)",
                r5["selfcheck"] == "ok" and s5.engine_selfcheck is True
                and sum(x.get("event") == "ENGINE_UPDATE" for x in s5.lines) == 2, str(r5))
        # policy đổi
        s6 = E._session(T.RunSlot.MAIN, E.NOW + timedelta(days=2, hours=1))
        snap = R.policy_snapshot(s6.policy)
        num = sorted(k for k, v in snap.items() if k.startswith("params.") and v.replace(".", "", 1).isdigit())
        params = json.loads(json.dumps(s6.policy.params))
        key = num[0].split(".")[1:] if num else []
        cur = params
        for part in key[:-1]:
            cur = cur[part]
        if key:
            cur[key[-1]] = float(cur[key[-1]]) + 1
        s6.policy = dataclasses.replace(s6.policy, params=params)
        s6.activation.computed["policy_sha"] = "9" * 64
        R.engine_update_stage(s6, ok_check, mailbox=box)
        pu = L.audit_marks(s6.lines)["POLICY_UPDATE"]["detail"]
        changed = pu.get("nới", []) + pu.get("siết", []) + pu.get("đổi", [])
        h.check("M5 policy đổi → POLICY_UPDATE {cũ → mới} + liệt kê khoá đổi (nới/siết/đổi) + ghi chú thư ngày, KHÔNG "
                "chặn (engine_selfcheck vẫn đạt)",
                pu.get("to") == "9" * 64 and pu.get("from") and pu.get("first") is False and key
                and any(".".join(key) in x for x in changed) and s6.engine_selfcheck is True
                and any(n.startswith("Policy UAC đổi") for n in s6.notes), f"{key} {changed[:3]} {s6.notes[-2:]}")
        d = R.policy_diff({"params.brake.x_budget": "1.5", "params.brake.restore_ok_days": "3", "global.x": "1"},
                          {"params.brake.x_budget": "2.0", "params.brake.restore_ok_days": "5", "global.x": "2",
                           "global.y": "true"})
        h.check("M5 policy_diff: luật siết của policy xếp nới / siết; khoá không luật / mới → đổi",
                [x.split(":")[0] for x in d["nới"]] == ["params.brake.x_budget"]
                and [x.split(":")[0] for x in d["siết"]] == ["params.brake.restore_ok_days"]
                and [x.split(":")[0] for x in d["đổi"]] == ["global.x", "global.y"], str(d))
        h.check("M5 ảnh chụp policy che địa chỉ email (sổ không chứa email)",
                "@" not in json.dumps(R.policy_snapshot(dataclasses.replace(
                    s6.policy, global_={**s6.policy.global_, "note": "hỏi a.b@vi.du"}))))
        new_engine.__exit__(None, None, None)
    # default_selfcheck với runner giả
    got: dict[str, Any] = {}

    def run_ok(argv: list, **kw: Any) -> Any:
        got.update(argv=argv, env=kw.get("env") or {}, timeout=kw.get("timeout"))
        return subprocess.CompletedProcess(argv, 0, "contract  1/1 ĐẠT\nTỔNG: 3021/3021 phép đạt — XANH\n", "")

    def run_bad(argv: list, **kw: Any) -> Any:
        return subprocess.CompletedProcess(argv, 1, "e2e   1/2  TRƯỢT  (1 s)\nTỔNG: 3020/3021 phép đạt — ĐỎ\n", "")

    def run_slow(argv: list, **kw: Any) -> Any:
        raise subprocess.TimeoutExpired(argv, kw.get("timeout"))
    ok = R.default_selfcheck(runner=run_ok)
    h.check("M5 default_selfcheck: chạy selftest engine trong tiến trình con, đánh dấu chống lồng, trần ~15 phút",
            ok["ok"] and "3021/3021" in ok["summary"] and str(got["argv"][-1]).endswith("selftest.py")
            and got["env"].get(R.SELFCHECK_ENV) == "1" and got["timeout"] == R.SELFCHECK_TIMEOUT_S == 900, str(ok))
    bad = R.default_selfcheck(runner=run_bad)
    slow = R.default_selfcheck(runner=run_slow)
    h.check("M5 default_selfcheck: nhóm trượt → ok=False nêu nhóm; quá giờ → ok=False 'quá 15 phút'",
            not bad["ok"] and "e2e" in bad["why"] and not slow["ok"] and "quá 15 phút" in slow["why"], f"{bad} {slow}")


# ----------------------------------------------------------------------------- M6
def _t_mail(h: Harness, tmp: Path) -> None:
    E, R = _E(), _R()
    approvers = fakes.sample_approvers()
    core = fakes.sample_core_settings(super_approvers=(), always_cc=("ZzBoss",))
    with fakes.fake_root(tmp / "m6", control_mode="APPROVE", approvers=approvers, core_settings=core) as fr:
        s = E._session(T.RunSlot.MAIN, E.NOW)
        h.check("M6 always_cc ZzBoss chưa có email ở danh bạ chung lẫn cục bộ → [P1] 'chưa Cc được', thư vẫn gửi",
                R.missing_cc_problems(s) == ["chưa Cc được ZzBoss — thiếu email trong config/autopilot_people.json"]
                and any(w.startswith("[P1] chưa Cc được ZzBoss") for w in R.preflight_warnings(s)),
                str(R.preflight_warnings(s))[:300])
        (Path(fr.root) / "config" / "autopilot_people.json").write_text(
            json.dumps({"_doc": "giả", "directory": {"ZzBoss": BOSS}}), encoding="utf-8")
        s2 = E._session(T.RunSlot.MAIN, E.NOW)
        h.check("M6 danh bạ chung config/autopilot_people.json cấp email → always_cc Cc được, hết P1",
                R.always_cc_emails(s2) == [BOSS] and R.missing_cc_problems(s2) == [], str(R.always_cc_emails(s2)))
        box = fakes.FakeMailbox(always_cc=R.always_cc_emails(s2))
        built = {"email": ("Synthetic ZZ UAC Autopilot [0411]", "<html><body><p>bảng</p></body></html>", "nội dung"),
                 "hoan_ids": []}
        R.send_daily(s2, built, box)
        m = box.sent[0]["msg"] if box.sent else None
        text = m.get_body(preferencelist=("plain",)).get_content() if m else ""
        html = m.get_body(preferencelist=("html",)).get_content() if m else ""
        h.check("M6 thư ngày: dòng đầu = trả lời DUNG vào ĐÚNG hộp của máy (địa chỉ thật) + chỉ dừng Google",
                text.startswith(f"Muốn dừng: trả lời DUNG {CODE} vào hộp {fakes.FAKE_BOT}") and f"DUNG {CODE} GG" in text
                and "trả lời DUNG" in html.split("<body>")[-1][:400], text[:200])
        h.check("M6 thư ngày: To = recipients.to, Cc = recipients.cc + t3_cc + always_cc (danh bạ hợp nhất)",
                f"lead1@{fakes.FAKE_DOMAIN}" in str(m["To"]) and BOSS in str(m["Cc"]) and OWNER in str(m["Cc"]),
                f"{m['To'] if m else ''} | {m['Cc'] if m else ''}")
        raw = fakes.sample_control(mode="APPROVE")
        raw["recipients"]["to"] = ["ZzKhongCo"]
        fr.write_control(raw)
        s3 = E._session(T.RunSlot.MAIN, E.NOW + timedelta(days=1))
        to, cc = R.daily_recipients(s3)
        h.check("M6 recipients.to không phân giải được ai → thư ngày gửi tới người always_cc (R4)", to == [BOSS],
                f"{to} {cc}")
        s4 = E._session(T.RunSlot.MAIN, E.NOW, is_runner=False)
        b4 = fakes.FakeMailbox()
        h.check("M6 máy không giữ khoá → không gửi thư ngày", R.send_daily(s4, built, b4) is None and not b4.sent)
        # token người duyệt trên máy → P2, không KILL
        (Path(fr.root) / "config" / "gmail-someone-credentials.json").write_text("{}", encoding="utf-8")
        s5 = E._session(T.RunSlot.POLL, E.NOW)
        R.read_inbox(s5, fakes.FakeMailbox())
        h.check("M6 token Gmail lạ trên máy (có thể của người duyệt) → cảnh báo [P2] trong ghi chú, KHÔNG KILL",
                not s5.kill.active and not any(x.get("event") == "KILL" for x in s5.lines)
                and any(n.startswith("[P2]") and "gmail-someone" in n for n in s5.notes), str(s5.notes)[:300])


# ----------------------------------------------------------------------------- M7
def _t_writer(h: Harness, tmp: Path) -> None:
    from uac_autopilot import config as C
    from uac_autopilot import executor as X
    gau = X._gau()
    seen: list = []

    def holds_claim(code: str, **kw: Any) -> bool:
        seen.append((code, kw.get("fetch"), kw.get("max_age_s")))
        return code == CODE
    with _patched(C, holds_claim=holds_claim):
        a, b, c = gau._RunnerAuthz.holds_claim(CODE), gau._RunnerAuthz.is_runner(CODE), gau._RunnerAuthz.holds_claim("YY")
    m = gau.HOLD_MAX_AGE_S
    h.check("M7 writer: nguồn thật hỏi config.holds_claim(fetch=False, max_age_s=15 phút — SAFETY-4: ref cũ thì fetch "
            "lại), tên cũ is_runner = holds_claim",
            a is True and b is True and c is False and m == 900
            and seen == [(CODE, False, m), (CODE, False, m), ("YY", False, m)], str(seen))
    h.check("M7 writer: mã từ chối NOT_CLAIM_HOLDER; nguồn tiêm có holds_claim thắng is_runner cũ",
            gau.NOT_CLAIM_HOLDER == "NOT_CLAIM_HOLDER"
            and gau._claim_holder({"holds_claim": lambda x: False, "is_runner": lambda x: True}, CODE) is False
            and gau._claim_holder({"is_runner": lambda x: True}, CODE) is True
            and gau._claim_holder({}, CODE) is False)
    w = X._writer_authz({}, is_runner=True)
    h.check("M7 executor đưa writer cả holds_claim lẫn is_runner (= máy giữ khoá đã kiểm)",
            w["holds_claim"](CODE) is True and w["is_runner"](CODE) is True)


def run(tmp: Path) -> T.SelftestResult:
    h = Harness("multimachine")
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    sink = io.StringIO()
    with fakes.no_network(), contextlib.redirect_stdout(sink):
        for name, fn in (("M1 phiên + sổ khoá", _t_session), ("M2/M3 install + uninstall", _t_install),
                         ("M4 năng lực ghi", _t_capability), ("M5 cập nhật engine/policy", _t_engine_update),
                         ("M6 thư", _t_mail), ("M7 writer", _t_writer)):
            h.guarded(name, lambda fn=fn: fn(h, tmp))
    return h.result()


if __name__ == "__main__":
    import tempfile
    if sys.platform == "win32":
        sys.stdout.reconfigure(encoding="utf-8")
    r = run(Path(tempfile.mkdtemp(prefix="uac_mm_")))
    for f in r.failures:
        print("  ✗", f)
    print(f"multimachine {r.passed}/{r.total}")
    sys.exit(0 if r.passed == r.total else 1)
