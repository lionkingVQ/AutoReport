#!/usr/bin/env python3
"""Selftest TÍCH HỢP đầu-cuối — MÔ PHỎNG HAI MÁY chạy Autopilot (nhiều máy, 14/11/2026: D1–D8 của thiết kế).

Dựng trong thư mục tạm: một remote BARE + các bản clone (máy A, máy B — machine.json khác nhau, hộp thư khác nhau) +
một clone "dev" để đẩy commit mới lên main. Sổ khoá là nhánh `autopilot-claims` THẬT trên remote tạm (autopilot_core
.claims — git plumbing thật, so-và-đặt thật). Mọi thứ ra ngoài đều GIẢ: client Google Ads giả (uac_autopilot.fakes),
client Apple giả (asa_autopilot.fake_client), hộp thư giả, runner PowerShell giả (taskreg.FakeRunner — không đăng ký
task thật), tự kiểm engine giả (nhanh). Không mạng (socket bị chặn), không push/fetch tới GitHub thật, không gửi thư.

Mã sản phẩm dùng bộ dữ liệu giả ZZ của hai engine (đứng thay một sản phẩm thật — script generic không gõ mã thật). Mỗi
máy giả có HAI bản checkout (UAC, ASA — cùng machine_id, cùng remote) vì bộ gốc giả của hai engine không gộp được một
cây; sổ khoá chung một nhánh.

Kịch bản GG (UAC) — G1…G10:
  G1  A install --yes: machine.json, khoá HMAC, claim (GG, ZZ) ghi lên nhánh khoá, lịch đăng ký qua runner giả cho
      NGƯỜI DÙNG HIỆN TẠI, installed.json, core.hooksPath, khoá (GG, LOOP).
  G2  B install --yes → TỪ CHỐI nêu máy A (người vận hành + hộp thư), 0 task.
  G3  A lượt MAIN (có chìa ghi giả → WRITE_OK): đề xuất + thư ngày TỪ HỘP CỦA A, Cc người always_cc (danh bạ chung),
      dòng "DUNG … vào hộp <địa chỉ A>"; DUYET → lượt POLL ghi qua writer giả (EXECUTED, 1 lệnh ghi).
  G4  B (không giữ khoá) chạy `run.py execute --slot MAIN` → mã 0, không sổ, không thư, không ghi (client giả 0 lời gọi).
  G5  commit mới đổi policy (giờ QUALITY) đẩy lên main, A `git pull`; mã engine đổi (băm engine vá — file mã thật của
      repo không đụng) → lượt kế của A VẪN ghi (APPROVE, không về SHADOW): ENGINE_UPDATE + SELFCHECK_OK + POLICY_UPDATE.
  G6  hook sau pull (autoupdate.run post-merge) → lịch đổi → đăng ký lại qua runner giả; lần hai: không đổi; máy chưa
      cài (B): im lặng.
  G7  A nhận DUNG → KILL; ghi STRUCT_CREATED; A uninstall --yes: gỡ đúng task, đẩy bản sao sổ, nhả khoá (+ LOOP).
  G8  B install --yes: nhận khoá, NHẬP sổ (dòng IMPORT; KILL / kích hoạt / cooldown / STRUCT_CREATED còn nguyên; chuỗi
      ký lại bằng khoá B); B không chìa ghi → NO_WRITE_KEY, chỉ báo cáo.
  G9  A "sống lại": không giữ khoá → chỉ báo cáo (NOT_HOLDER), live_client từ chối, writer --apply → NOT_CLAIM_HOLDER.
  G10 khoá chưa hết hạn → takeover bị từ chối; hết hạn → claim thường bị từ chối, install --takeover thiếu lý do bị từ
      chối, có lý do → nhận (takeover_of = B).
Kịch bản ASA — S1…S8: cùng mạch (install / từ chối / lượt MAIN ghi qua client Apple giả + báo cáo ngày Cc / máy không
giữ khoá chỉ báo cáo / engine + policy đổi vẫn LIVE / autoupdate / KILL + STRUCT_CREATED + uninstall → B install nhập
sổ / A NOT_CLAIM_HOLDER ở writer asa_update / takeover có lý do).
Kịch bản máy MỚI + dữ liệu thật (gate 15/11/2026) — N0…N4, remote tạm riêng: máy P cài, ghi sổ, gỡ (đẩy bản sao sổ);
  máy C KHÔNG có danh bạ cục bộ, danh bạ chung = config/autopilot_people.json THẬT (email đọc lúc chạy, không gõ vào
  code): N1 install nhập sổ của P; người vừa luôn Cc vừa duyệt toàn cục trả lời KICHHOAT từ địa chỉ THỨ HAI → nhận; N2
  thư ngày Cc đủ mọi địa chỉ; N3 `claims.py claim|takeover|release` cho GG / ASA bị từ chối, chỉ lệnh install /
  uninstall của engine; N4 heartbeat / release của lõi không kèm imported_from KHÔNG ghi đè bản sao của máy khác, engine
  (claim_heartbeat) nhập rồi đẩy kèm imported_from. ASA: cùng mạch KICHHOAT / thư ngày trên dữ liệu thật.
Kịch bản MÁY MAC (DESIGN2 M-g, 16/11/2026) — M1…M7, remote tạm riêng: máy M là Mac (nền darwin GIẢ LẬP — LaunchAgents
  tạm + launchctl GIẢ taskreg.FakeLaunchctl, không launchctl / Task Scheduler thật), máy W là Windows (PowerShell giả).
  M1 M install UAC: plist hợp lệ (plistlib) 0644, giờ/thứ đúng, bootout→bootstrap gui/<uid>, installed.json darwin
  (env PATH chốt, nhãn); M2 W install → TỪ CHỐI nêu máy M; M3 M install ASA: plist ASA cạnh plist UAC; M4 pull đổi
  policy khi lượt MAIN đang chạy (launch.py thật, khoá job) → hook (nền đọc từ installed.json) KHÔNG bootout lượt đang
  chạy, đăng ký lại nhãn khác bằng env đã chốt; lượt xong → launch.py nạp lại; M5 health launchd (sạch / bị tắt ở Login
  Items); M6 M gỡ ASA → chỉ plist ASA của mình mất (plist UAC + app khác còn); M gỡ UAC → bootout + xoá plist, nhả khoá,
  đẩy bản sao sổ; M7 W (Windows) install → nhận khoá + NHẬP sổ của máy Mac.
Kịch bản TRẢ LỜI BẰNG CÂU TỰ NHIÊN (DESIGN2 N-g, 16/11/2026) — L0…L12, remote tạm riêng, sổ khoá THẬT, LLM GIẢ đếm lượt
  gọi (mọi câu phải hiểu bằng luật tất định — 0 lần gọi; không bao giờ gọi `claude` thật). UAC (máy X): L1 người vừa luôn
  Cc vừa duyệt toàn cục THẬT (config/autopilot_people.json) trả lời "đồng ý kích hoạt" từ địa chỉ THỨ HAI — trên thư 1/2
  → chỉ dẫn, NGAY TRÊN thư 2/2 → CONTROL_ACTIVATE (via rules, mã ngầm); L2 MAIN gửi thư đề xuất 2 mục; L3 "cái kia chắc
  ổn, xem thêm" → hỏi lại đánh số, chưa làm gì; L4 "bỏ cái 2" → từ chối [2]; L5 "ok chạy đi" → duyệt [1] → ghi qua
  writer giả; L6 "dừng hết" → KILL + thư báo dừng dặn "chạy lại". ASA (máy Q): L7 install + thư cấp mã KICHHOAT; L8
  "đồng ý kích hoạt" từ địa chỉ thứ hai trên thư cấp mã → ACTIVATE; L9 mơ hồ → hỏi lại; L10 "bỏ cái 2" (thư lẫn 3 mục);
  L11 "ok chạy đi" → duyệt; L12 "dừng hết" → KILL.

    python scripts/autopilot_core/_selftests/selftest_two_machines.py [-v]
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import traceback
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterator, Optional

_SCRIPTS = Path(__file__).resolve().parents[2]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))
if sys.platform == "win32":
    for _s in (sys.stdout, sys.stderr):
        try:
            _s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass

from autopilot_core import autoupdate as AU  # noqa: E402
from autopilot_core import claims as CL  # noqa: E402
from autopilot_core import machine as MC  # noqa: E402
from autopilot_core import taskreg as TR  # noqa: E402

VERBOSE = "-v" in sys.argv[1:]
CODE = "ZZ"                                   # bộ dữ liệu giả của cả hai engine
LABEL = {"A": "bot-a", "B": "bot-b"}
ADDR = {"bot-a": "bot.a@example.test", "bot-b": "bot.b@example.test"}
HANDLE = {"A": "ZzOwner", "B": "ZzLead2"}
BOSS = "boss@example.test"                    # người always_cc (đứng thay người nhận Cc mọi thư ngày)
UTC = timezone.utc


class H:
    def __init__(self) -> None:
        self.ok = 0
        self.bad: list[str] = []

    def check(self, label: str, cond: Any, detail: Any = "") -> bool:
        if cond:
            self.ok += 1
            if VERBOSE:
                print(f"  ok   {label}")
            return True
        self.bad.append(label)
        print(f"  FAIL {label}" + (f" — {str(detail)[:900]}" if detail not in ("", None) else ""))
        return False


# ============================================================================================ hạ tầng git / máy giả
def _git(cwd: Path, *args: str, check: bool = True) -> str:
    cp = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, env=CL.git_env(lazy=False), timeout=120)
    txt = ((cp.stdout or b"") + (cp.stderr or b"")).decode("utf-8", "replace").strip()
    if check and cp.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} → {cp.returncode}: {txt[-400:]}")
    return txt


def _rmtree(p: Path) -> None:
    def onerr(func: Any, path: str, _exc: Any) -> None:
        try:
            os.chmod(path, stat.S_IWRITE)
            func(path)
        except Exception:  # noqa: BLE001
            pass
    shutil.rmtree(p, onerror=onerr)


class World:
    """Remote bare tạm + seed main (chỉ policy UAC — file mà commit "pull" sẽ đổi) + clone theo tên."""

    def __init__(self, tmp: Path) -> None:
        from uac_autopilot import fakes as UF
        self.tmp = tmp
        self.gg_roots: dict[str, Path] = {}       # bản checkout UAC của từng máy (ASA chép machine.json từ đây)
        self.remote = tmp / "remote.git"
        self.nohooks = tmp / "nohooks"
        self.nohooks.mkdir()
        seed = tmp / "seed"
        _git(tmp, "init", "-q", "--bare", "-b", "main", str(self.remote))
        _git(tmp, "init", "-q", "-b", "main", str(seed))
        self._cfg(seed, "seed")
        (seed / "config").mkdir()
        # đúng như uac_autopilot.fakes.build_fake_root ghi → cây làm việc của clone UAC khớp HEAD (pull fast-forward)
        (seed / "config" / "uac_autopilot.json").write_text(json.dumps(UF.SAMPLE_POLICY, ensure_ascii=False, indent=1),
                                                             encoding="utf-8")
        (seed / "README.md").write_text("repo giả của selftest hai máy\n", encoding="utf-8")
        _git(seed, "add", "-A")
        _git(seed, "commit", "-q", "-m", "seed")
        _git(seed, "remote", "add", "origin", str(self.remote))
        _git(seed, "push", "-q", "origin", "main")

    def _cfg(self, d: Path, name: str) -> None:
        for k, v in (("user.name", name), ("user.email", f"{name}@example.test"), ("commit.gpgsign", "false"),
                     ("core.hooksPath", str(self.nohooks)), ("core.autocrlf", "false")):
            _git(d, "config", k, v)

    def clone(self, name: str) -> Path:
        d = self.tmp / name
        _git(self.tmp, "clone", "-q", "-b", "main", str(self.remote), str(d))
        self._cfg(d, name)
        return d


class Clock:
    """Đồng hồ giả của sổ khoá (claims._utcnow) — khớp đồng hồ giả của engine trong từng bước."""

    def __init__(self) -> None:
        self.t: Optional[datetime] = None
        self._orig = CL._utcnow

    def set(self, t: datetime) -> None:
        self.t = t

    def __enter__(self) -> "Clock":
        CL._utcnow = lambda: self.t if self.t is not None else self._orig()   # type: ignore[assignment]
        return self

    def __exit__(self, *exc: Any) -> None:
        CL._utcnow = self._orig   # type: ignore[assignment]


@contextlib.contextmanager
def patched(obj: Any, **attrs: Any) -> Iterator[None]:
    saved = {k: getattr(obj, k) for k in attrs}
    for k, v in attrs.items():
        setattr(obj, k, v)
    try:
        yield
    finally:
        for k, v in saved.items():
            setattr(obj, k, v)


@contextlib.contextmanager
def env(**kv: str) -> Iterator[None]:
    saved = {k: os.environ.get(k) for k in kv}
    os.environ.update(kv)
    try:
        yield
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def _selfcheck_ok() -> dict:
    return {"ok": True, "why": "", "summary": "tự kiểm giả: 1/1 đạt", "seconds": 0.01}


def _claim_doc(root: Path, net: str) -> dict:
    st = CL.status(net, CODE, fetch=True, root=root)
    return dict((st.claims or [{}])[0])


def _branch_files(root: Path) -> list[str]:
    _git(root, "fetch", "-q", "origin", "+refs/heads/autopilot-claims:refs/remotes/origin/autopilot-claims")
    return _git(root, "ls-tree", "-r", "--name-only", "origin/autopilot-claims").split()


def _ps_scripts(fake: TR.FakeRunner) -> list[str]:
    return [c["script"] for c in fake.calls]


# ============================================================================================ GG (UAC)
class UacMachine:
    """Một máy giả cho UAC: clone + gốc giả uac_autopilot.fakes (bật bằng activate_root khi dùng)."""

    def __init__(self, world: World, name: str, *, keys: bool, core_settings: Optional[dict] = None,
                 local_approvers: bool = True, people: Optional[dict] = None) -> None:
        from uac_autopilot import fakes as UF
        from uac_autopilot import types as UT
        self.name = name
        self.root = world.clone(f"{name}_gg")
        self.fr = UF.build_fake_root(self.root, control_mode="APPROVE", with_secrets=keys,
                                     core_settings=core_settings or UF.sample_core_settings(super_approvers=(),
                                                                                            always_cc=("ZzBoss",)))
        sd = self.fr.secrets_dir()
        if not keys and local_approvers:   # máy mới: chưa có khoá HMAC (install tự sinh) — danh bạ cục bộ vẫn có
            sd.mkdir(parents=True, exist_ok=True)
            (sd / UT.APPROVERS_FILE).write_text(json.dumps(UF.sample_approvers(), ensure_ascii=False, indent=1),
                                                encoding="utf-8")
        if not local_approvers and (sd / UT.APPROVERS_FILE).exists():
            (sd / UT.APPROVERS_FILE).unlink()      # máy MỚI hẳn: KHÔNG có danh bạ cục bộ (.secrets/…/approvers.json)
        (self.root / "config" / "autopilot_people.json").write_text(
            json.dumps(people or {"_doc": "danh bạ chung GIẢ", "directory": {"ZzBoss": BOSS}}, ensure_ascii=False),
            encoding="utf-8")
        self.runner = TR.FakeRunner()

    @contextlib.contextmanager
    def on(self) -> Iterator["UacMachine"]:
        from uac_autopilot import fakes as UF
        with UF.activate_root(self.fr):
            yield self

    def head(self) -> str:
        return _git(self.root, "rev-parse", "HEAD")


class Boxes:
    """run.GmailMailClient GIẢ theo nhãn hộp: mỗi nhãn một hộp giả (địa chỉ của máy), always_cc như hộp thật."""

    def __init__(self) -> None:
        self.by_label: dict[str, Any] = {}

    def __call__(self, label: str, always_cc: Any = ()) -> Any:
        from uac_autopilot import fakes as UF
        b = self.by_label.get(label)
        if b is None:
            b = self.by_label[label] = UF.FakeMailbox(address=ADDR.get(label, f"{label}@example.test"))
        b.always_cc = [str(x) for x in always_cc or [] if str(x).strip()]
        return b


def _uac_session(m: UacMachine, slot: Any, now: datetime, **kw: Any) -> Any:
    from uac_autopilot import fakes as UF
    from uac_autopilot import run as R
    return R.open_session(CODE, slot=slot, now=now, worktree=(True, m.head()), bot_identities=[UF.FAKE_BOT], **kw)


def _cc_of(rec: dict) -> str:
    return str(rec["msg"].get("Cc", "") or "")


def _body(rec: dict) -> str:
    msg = rec["msg"]
    try:
        part = msg.get_body(preferencelist=("plain",))
        return part.get_content() if part is not None else str(msg)
    except Exception:  # noqa: BLE001
        return str(msg)


def _t_gg(h: H, world: World, clock: Clock) -> None:  # noqa: C901 — một kịch bản dài, đọc từ trên xuống
    from uac_autopilot import config as UC
    from uac_autopilot import executor as UX
    from uac_autopilot import fakes as UF
    from uac_autopilot import ledger as UL
    from uac_autopilot import report as URP
    from uac_autopilot import run as R
    from uac_autopilot import types as UT
    from uac_autopilot._selftests import selftest_e2e as E
    import google_ads_update as GAU
    import registry

    A = UacMachine(world, "A", keys=True)
    B = UacMachine(world, "B", keys=False)
    world.gg_roots.update(A=A.root, B=B.root)
    boxes = Boxes()
    addr_reader = lambda label: ADDR.get(label, "")   # noqa: E731
    with patched(R, GmailMailClient=boxes):
        # ------------------------------------------------------------------ G1 A install
        clock.set(E.NOW - timedelta(hours=2))
        with A.on():
            E._scenario(A.fr, E.AS_OF)
            s = _uac_session(A, UT.RunSlot.ADHOC, E.NOW - timedelta(hours=2))
            h.check("G1 trước khi cài: máy A không giữ khoá → chỉ báo cáo, ghi chú nêu cách cài",
                    not s.run.is_runner and s.run.dry_run and any("install --yes" in n or "machine.json" in n
                                                                  for n in s.notes), s.notes)
            plan = R.install(s, yes=False, register_loop=False, taskreg_runner=A.runner, platform="win32")
            h.check("G1 install không --yes → chỉ kế hoạch: 0 lời gọi PowerShell, chưa machine.json",
                    not A.runner.calls and MC.machine_config(A.root) is None and plan["plan"]["tasks"], plan["plan"])
            res = R.install(s, yes=True, handle=HANDLE["A"], mailbox=LABEL["A"], register_loop=False,
                            taskreg_runner=A.runner, platform="win32", address_reader=addr_reader)
            cfg = MC.machine_config(A.root) or {}
            h.check("G1 A install --yes → ok; machine.json (machine_id, người vận hành, hộp thư + địa chỉ của máy A)",
                    res["ok"] and cfg.get("machine_id") and cfg.get("handle") == HANDLE["A"]
                    and cfg.get("mailbox") == LABEL["A"] and cfg.get("mailbox_address") == ADDR["bot-a"],
                    json.dumps({k: v for k, v in res.items() if k != "plan"}, ensure_ascii=False, default=str))
            doc = _claim_doc(A.root, "GG")
            h.check("G1 khoá (GG, ZZ) ghi lên nhánh autopilot-claims: ACTIVE, holder = máy A, hộp thư A, hạn 48 giờ",
                    doc.get("status") == "ACTIVE" and (doc.get("holder") or {}).get("machine_id") == cfg.get("machine_id")
                    and (doc.get("mailbox") or {}).get("address") == ADDR["bot-a"]
                    and doc.get("lease_until") == CL._iso(E.NOW - timedelta(hours=2) + timedelta(hours=48)),
                    json.dumps(doc, ensure_ascii=False)[:500])
            files = _branch_files(A.root)
            h.check("G1 nhánh khoá chỉ có README + claims/** (+ mirror/**)",
                    "claims/GG/ZZ.json" in files and all(f == "README.md" or f.startswith(("claims/", "mirror/"))
                                                         for f in files), files)
            scr = "\n".join(_ps_scripts(A.runner))
            inst = TR.load_installed(A.root)["entries"].get("GG:ZZ") or {}
            h.check("G1 lịch đăng ký qua runner GIẢ cho NGƯỜI DÙNG HIỆN TẠI (Interactive, Limited, không mật khẩu)",
                    scr.count("Register-ScheduledTask") == len(plan["plan"]["tasks"]) and "-LogonType Interactive" in scr
                    and "-RunLevel Limited" in scr and "-Password" not in scr, scr[:300])
            h.check("G1 installed.json (GG:ZZ: task + dấu vân tay lịch) + core.hooksPath=.githooks",
                    sorted(inst.get("tasks") or []) == sorted(plan["plan"]["tasks"]) and inst.get("fingerprint")
                    and _git(A.root, "config", "--local", "--get", "core.hooksPath") == ".githooks", inst)
            loop = _claim_doc_loop(A.root, "GG")
            h.check("G1 khoá learning loop (GG, LOOP) còn trống → máy A nhận (đúng sổ khoá của checkout này)",
                    (res.get("loop_claim") or {}).get("ok") and loop.get("status") == "ACTIVE"
                    and (loop.get("holder") or {}).get("machine_id") == cfg.get("machine_id"),
                    f"{res.get('loop_claim')} {loop}")
        # ------------------------------------------------------------------ G2 B install bị từ chối
        clock.set(E.NOW - timedelta(hours=1))
        with B.on():
            E._scenario(B.fr, E.AS_OF)
            sb = _uac_session(B, UT.RunSlot.ADHOC, E.NOW - timedelta(hours=1))
            err = ""
            try:
                R.install(sb, yes=True, handle=HANDLE["B"], mailbox=LABEL["B"], register_loop=False,
                          taskreg_runner=B.runner, platform="win32", address_reader=addr_reader)
            except UT.NotRunnerError as exc:
                err = str(exc)
            h.check("G2 B install --yes → TỪ CHỐI, nêu máy đang giữ (người vận hành + hộp thư của A), 0 task",
                    err and HANDLE["A"] in err and ADDR["bot-a"] in err and not B.runner.calls
                    and not TR.installed_path(B.root).exists(), err)
            h.check("G2 B: machine_id khác A", MC.machine_id(B.root) and MC.machine_id(B.root) != MC.machine_id(A.root))
        # ------------------------------------------------------------------ G3 A lượt MAIN + POLL ghi qua writer giả
        clock.set(E.NOW)
        with A.on():
            E._activate(A.fr, "APPROVE")
            client = E._client()
            R.claim_heartbeat(CODE)
            s = _uac_session(A, UT.RunSlot.MAIN, E.NOW)
            h.check("G3 A giữ khoá (sổ khoá thật) + đã kích hoạt (khoá control + người duyệt) → APPROVE",
                    s.run.is_runner and s.can_write and s.activation.status is UT.ActivationStatus.ACTIVE
                    and s.mode is UT.Mode.APPROVE, f"{s.run.is_runner} {s.activation.status} {s.mode} {s.notes}")
            wc = R.open_write_client(s, opener=lambda pol: client)
            h.check("G3 năng lực ghi tính TRƯỚC kế hoạch: chìa ghi giả → WRITE_OK", wc is client
                    and s.write_capability == UX.WRITE_OK, f"{s.write_capability} {s.write_capability_why}")
            box = R.mailbox_for(s)
            h.check("G3 hộp thư của lượt = hộp của MÁY A (machine.json thắng projects.json)",
                    box is boxes.by_label.get(LABEL["A"]) and s.ctx.mailbox_account == LABEL["A"],
                    f"{s.ctx.mailbox_account} {list(boxes.by_label)}")
            out = R.cycle(s, client=client, mailbox=box, selfcheck=_selfcheck_ok)
            act = E._find(out["analysis"].actions, "501", UT.RuleId.R6_PULL_TO_CAP)
            h.check("G3 MAIN: đề xuất giảm tCPA 501 → chờ duyệt (T1), chưa ghi Google",
                    act is not None and act.state is UT.ActionState.PENDING_APPROVAL and not client.real_writes(),
                    [(x.proposal.campaign_id, x.proposal.rule_id.value, x.state.value) for x in out["analysis"].actions])
            daily = [r for r in box.sent if "UAC Autopilot" in str(r["msg"]["Subject"])
                     and not str(r["msg"]["Subject"]).startswith("[")]
            h.check("G3 thư ngày gửi TỪ hộp của A, Cc người always_cc (email từ danh bạ chung config/autopilot_people)",
                    len(daily) == 1 and BOSS in _cc_of(daily[0]).lower(),
                    [(str(r["msg"]["Subject"]), _cc_of(r)) for r in box.sent])
            h.check("G3 thư ngày ghi rõ 'trả lời DUNG vào hộp <địa chỉ của A>'",
                    bool(daily) and ADDR["bot-a"] in _body(daily[0]) and f"DUNG {CODE}" in _body(daily[0]),
                    _body(daily[0])[:400] if daily else "")
            ev = [str(x.get("event")) for x in s.lines]
            h.check("G3 lần đầu trên máy: tự kiểm engine (giả) → SELFCHECK_OK + mốc POLICY_UPDATE",
                    "SELFCHECK_OK" in ev and "POLICY_UPDATE" in ev, ev[-12:])
            if act is not None:
                tok = R.tokens_for(s, [s.ledger.actions[act.action_id]])[act.action_id]
                box.add_reply(from_addr=E.LEAD1, text=f"DUYET {act.action_id} {tok}", thread_id=E._thread(s),
                              received_at=E.NOW + timedelta(minutes=10))
                clock.set(E.NOW + timedelta(minutes=30))
                R.claim_heartbeat(CODE)
                sp = _uac_session(A, UT.RunSlot.POLL, E.NOW + timedelta(minutes=30))
                R.open_write_client(sp, opener=lambda pol: client)
                out2 = R.cycle(sp, client=client, mailbox=R.mailbox_for(sp), selfcheck=_selfcheck_ok)
                r = {x.action_id: x for x in out2.get("results") or []}.get(act.action_id)
                h.check("G3 POLL: DUYET → executor → writer GIẢ → EXECUTED, đúng 1 lệnh ghi (có validateOnly trước)",
                        r is not None and r.state is UT.ActionState.EXECUTED and len(client.real_writes()) == 1
                        and client.validations(), f"{r} {client.kinds()}")
        # ------------------------------------------------------------------ G4 B chạy MAIN: chỉ báo cáo
        clock.set(E.NOW + timedelta(minutes=40))
        with B.on():
            buf = io.StringIO()
            with patched(R, default_token_probes=lambda *a, **k: None), env(**{R.SELFCHECK_ENV: "1"}), \
                    contextlib.redirect_stdout(buf):
                try:
                    rc = R.main(["--product", CODE, "execute", "--slot", "MAIN"])
                except SystemExit as exc:
                    rc = exc.code
            h.check("G4 B (không giữ khoá) `run.py execute --slot MAIN` → mã thoát 0, không sổ, không thư",
                    rc == 0 and UL.read(CODE) == [] and not (boxes.by_label.get(LABEL["B"]) or UF.FakeMailbox()).sent,
                    f"rc={rc} {buf.getvalue()[-400:]}")
            sb = _uac_session(B, UT.RunSlot.MAIN, E.NOW + timedelta(minutes=40))
            cb = E._client()
            R.cycle(sb, client=cb, mailbox=None)
            reasons = URP._mode_reasons(mode=sb.mode, control=sb.control, activation=sb.activation, kill=sb.kill,
                                        run=sb.run)
            h.check("G4 B: chế độ báo cáo (SHADOW, dry), client giả 0 lời gọi; báo cáo nêu máy đang giữ (A)",
                    not sb.run.is_runner and sb.mode is UT.Mode.SHADOW and not cb.real_writes() and not cb.validations()
                    and any(HANDLE["A"] in x for x in reasons), f"{reasons} {cb.kinds()}")
        # ------------------------------------------------------------------ G5 pull: policy + engine đổi
        dev = world.clone("dev")
        p = dev / "config" / "uac_autopilot.json"
        pol = json.loads(p.read_text(encoding="utf-8"))
        old_q = dict(pol["global"]["quality"]["weekly_run"])
        pol["global"]["quality"]["weekly_run"] = {"dow": "THU", "time": "14:05"}
        p.write_text(json.dumps(pol, ensure_ascii=False, indent=1), encoding="utf-8")
        _git(dev, "commit", "-q", "-am", "policy: đổi giờ chấm chất lượng tuần (selftest)")
        _git(dev, "push", "-q", "origin", "main")
        pulled = _git(A.root, "pull", "-q", "--ff-only", "origin", "main", check=False)
        h.check("G5 A `git pull` (fast-forward) nhận commit policy mới",
                json.loads((A.root / "config" / "uac_autopilot.json").read_text(encoding="utf-8"))["global"]["quality"]
                ["weekly_run"] == {"dow": "THU", "time": "14:05"} and _git(A.root, "status", "--porcelain",
                                                                          "--untracked-files=no") == "",
                f"{pulled} {old_q}")
        clock.set(E.NOW2)
        with A.on():
            UF._clear_scope_caches()
            before = _uac_session(A, UT.RunSlot.ADHOC, E.NOW2)
            old_engine = before.hashes.get("engine_sha", "")
            new_engine = "f" * 64 if old_engine != "f" * 64 else "e" * 64
            with patched(UC, engine_sha=lambda paths=None: new_engine):
                E._scenario(A.fr, E.AS_OF2)
                client.clock = lambda: E.NOW2
                R.claim_heartbeat(CODE)
                sd = _uac_session(A, UT.RunSlot.POLL, E.NOW2)
                h.check("G5 code/policy mới: VẪN kích hoạt (khoá = control + người duyệt), chế độ APPROVE — không SHADOW",
                        sd.activation.status is UT.ActivationStatus.ACTIVE and sd.mode is UT.Mode.APPROVE
                        and sd.hashes.get("engine_sha") == new_engine, f"{sd.activation.status} {sd.mode}")
                R.open_write_client(sd, opener=lambda pol: client)
                if act is not None:
                    parent = sd.ledger.actions[act.action_id]
                    htok = R.tokens_for(sd, [parent], UT.ApprovalVerb.HOAN).get(act.action_id, "")
                    box = R.mailbox_for(sd)
                    box.add_reply(from_addr=E.LEAD1, text=f"HOAN {act.action_id} {htok}", thread_id=E._thread(sd),
                                  received_at=E.NOW2 - timedelta(minutes=5))
                out4 = R.cycle(sd, client=client, mailbox=R.mailbox_for(sd), selfcheck=_selfcheck_ok)
                ev = [x for x in sd.lines if x.get("event") in ("ENGINE_UPDATE", "SELFCHECK_OK", "POLICY_UPDATE")]
                eu = [x for x in ev if x["event"] == "ENGINE_UPDATE"]
                ok_ = [x for x in ev if x["event"] == "SELFCHECK_OK"]
                pu = [x for x in ev if x["event"] == "POLICY_UPDATE"]
                h.check("G5 ENGINE_UPDATE {from cũ → to mới} + SELFCHECK_OK cho mã mới (tự kiểm giả), không P1",
                        eu and (eu[-1].get("detail") or {}).get("to") == new_engine
                        and (eu[-1].get("detail") or {}).get("from") == old_engine
                        and ok_ and ok_[-1].get("engine_sha") == new_engine and sd.engine_selfcheck is True,
                        [(x["event"], (x.get("detail") or {}).get("to"), x.get("engine_sha")) for x in ev])
                h.check("G5 POLICY_UPDATE (không phải mốc đầu) — policy mới áp ngay, không cần KICHHOAT",
                        len(pu) >= 2 and not (pu[-1].get("detail") or {}).get("first"), [x.get("detail") for x in pu][-1:])
                writes = [x for x in out4.get("results") or [] if x.state is UT.ActionState.EXECUTED]
                h.check("G5 lượt kế của A VẪN GHI (lệnh HOAN → EXECUTED, lệnh ghi thứ 2 qua writer giả)",
                        writes and len(client.real_writes()) == 2,
                        f"{[(x.action_id, x.state.value, x.writer_outcome) for x in out4.get('results') or []]}")
        # ------------------------------------------------------------------ G6 autoupdate sau pull
        n0 = len(A.runner.calls)
        fp0 = (TR.load_installed(A.root)["entries"].get("GG:ZZ") or {}).get("fingerprint")
        rc, line = AU.run("post-merge", [], root=A.root, runner=A.runner, platform="win32")
        fp1 = (TR.load_installed(A.root)["entries"].get("GG:ZZ") or {}).get("fingerprint")
        new_scr = _ps_scripts(A.runner)[n0:]
        h.check("G6 hook sau pull: lịch đổi (QUALITY thứ Năm 14:05) → ĐĂNG KÝ LẠI qua runner giả, installed.json cập "
                "nhật dấu vân tay", rc == 0 and "GG:ZZ" in line and "đăng ký lại" in line and len(new_scr) == 1
                and "Register-ScheduledTask" in new_scr[0] and "14:05" in new_scr[0] and fp1 and fp1 != fp0,
                f"{rc} {line}")
        rc2, line2 = AU.run("post-merge", [], root=A.root, runner=A.runner, platform="win32")
        h.check("G6 chạy lại hook: lịch không đổi → không đăng ký gì thêm", rc2 == 0 and "không đổi" in line2
                and len(A.runner.calls) == n0 + 1, line2)
        rc3, line3 = AU.run("post-merge", [], root=B.root, runner=B.runner, platform="win32")
        h.check("G6 máy chưa cài (B: không có installed.json) → im lặng, mã 0", rc3 == 0 and line3 == ""
                and not B.runner.calls, line3)
        # ------------------------------------------------------------------ G7 KILL + STRUCT_CREATED + A uninstall
        clock.set(E.NOW2 + timedelta(minutes=30))
        with A.on():
            box = boxes.by_label[LABEL["A"]]
            box.add_reply(from_addr=E.LEAD2, text=f"DUNG {CODE}", thread_id="thread-khac",
                          received_at=E.NOW2 + timedelta(minutes=10))
            ss = _uac_session(A, UT.RunSlot.POLL, E.NOW2 + timedelta(minutes=30))
            R.cycle(ss, client=client, mailbox=R.mailbox_for(ss))
            h.check("G7 DUNG qua thư → KILL trên sổ máy A", ss.kill.active, ss.kill)
            rec = UF.struct_created_record(campaign_id="70002", purpose="thematic")
            UL.append(CODE, {"event": "STRUCT_CREATED", "campaign_id": "70002", "detail": rec},
                      key=UF.FAKE_SECRET_KEYS["ledger"], now=E.NOW2 + timedelta(minutes=35))
            n_lines_a = len(UL.read(CODE))
            clock.set(E.NOW2 + timedelta(hours=1))
            su = _uac_session(A, UT.RunSlot.ADHOC, E.NOW2 + timedelta(hours=1))
            n0 = len(A.runner.calls)
            un = R.uninstall(su, yes=True, reason="chuyển sản phẩm sang máy B", taskreg_runner=A.runner,
                             platform="win32")
            scr = "\n".join(_ps_scripts(A.runner)[n0:])
            h.check("G7 A uninstall --yes: gỡ ĐÚNG các task đã ghi (Unregister — gỡ lịch, không đụng quảng cáo)",
                    un["ok"] and un["released"] and "Unregister-ScheduledTask" in scr
                    and sorted(un["removed"]) == sorted(un["tasks"]) and "GG:ZZ" not in TR.load_installed(A.root)[
                        "entries"], json.dumps({k: v for k, v in un.items()}, ensure_ascii=False, default=str)[:600])
            doc = _claim_doc(A.root, "GG")
            files = _branch_files(A.root)
            mir = [f for f in files if f.startswith("mirror/GG/ZZ/")]
            h.check("G7 nhả khoá: file khoá RELEASED + lý do; bản sao sổ (sổ máy) đẩy lên mirror/GG/ZZ/",
                    doc.get("status") == "RELEASED" and "chuyển sản phẩm" in str(doc.get("released_reason"))
                    and any(f.endswith(".jsonl") and "/ledger/" in f for f in mir), f"{doc.get('status')} {mir}")
            h.check("G7 máy hết sản phẩm GG → nhả khoá LOOP", _claim_doc_loop(A.root, "GG").get("status") == "RELEASED",
                    un.get("loop"))
        # ------------------------------------------------------------------ G8 B install: nhận khoá + nhập sổ
        clock.set(E.NOW2 + timedelta(hours=2))
        with B.on():
            sb = _uac_session(B, UT.RunSlot.ADHOC, E.NOW2 + timedelta(hours=2))
            res = R.install(sb, yes=True, handle=HANDLE["B"], mailbox=LABEL["B"], register_loop=False,
                            taskreg_runner=B.runner, platform="win32", address_reader=addr_reader)
            imp = res.get("import") or {}
            h.check("G8 B install --yes → nhận khoá, NHẬP sổ của A (IMPORTED), KILL + kích hoạt nhận về",
                    res["ok"] and imp.get("status") == "IMPORTED" and imp.get("kill_active") and imp.get("activated")
                    and B.runner.calls, json.dumps({k: v for k, v in res.items() if k != "plan"}, ensure_ascii=False,
                                                   default=str)[:700])
            keys_b, _miss = R._load_keys(create=False)
            lines = UL.read(CODE)
            head = lines[0] if lines else {}
            h.check("G8 sổ B mở đầu bằng dòng IMPORT (nguồn = máy A, sha256 + số dòng từng file), đủ mọi sự kiện của A",
                    head.get("event") == "IMPORT" and ((head.get("detail") or {}).get("source") or {}).get("machine_id")
                    == MC.machine_id(A.root) and (head.get("detail") or {}).get("files")
                    and len(lines) >= n_lines_a + 1, json.dumps(head, ensure_ascii=False)[:400])
            h.check("G8 chuỗi sổ ký lại bằng khoá máy B (khoá B ≠ khoá A)",
                    keys_b.get("ledger") and keys_b["ledger"] != UF.FAKE_SECRET_KEYS["ledger"]
                    and UL.verify_lines(lines, keys_b["ledger"])[0]
                    and not UL.verify_lines(lines, UF.FAKE_SECRET_KEYS["ledger"])[0])
            sb2 = _uac_session(B, UT.RunSlot.MAIN, E.NOW2 + timedelta(hours=2))
            st = sb2.ledger
            h.check("G8 B giữ khoá; KILL còn nguyên (KILL thắng → OFF); kích hoạt còn; cooldown (lịch sử thay đổi camp "
                    "501) còn; STRUCT_CREATED (camp 70002) còn",
                    sb2.run.is_runner and st.kill.active and sb2.mode is UT.Mode.OFF and st.activation
                    and any(str(c.campaign_id) == "501" for c in st.changes)
                    and any(str(x.get("campaign_id")) == "70002" for x in st.struct_created),
                    f"runner={sb2.run.is_runner} kill={st.kill.active} mode={sb2.mode} act={bool(st.activation)} "
                    f"changes={[c.campaign_id for c in st.changes]} struct={[x.get('campaign_id') for x in st.struct_created]}")
            nokey = lambda pol: (_ for _ in ()).throw(UX.WriteKeyMissing(UX.NO_WRITE_KEY, "máy B chưa có chìa"))  # noqa: E731
            h.check("G8 B không có chìa ghi → NO_WRITE_KEY, lượt chỉ báo cáo (không ném)",
                    R.open_write_client(sb2, opener=nokey) is None and sb2.write_capability == UX.NO_WRITE_KEY
                    and sb2.mode in (UT.Mode.OFF, UT.Mode.SHADOW), sb2.write_capability)
            doc = _claim_doc(B.root, "GG")
            h.check("G8 khoá (GG, ZZ) giờ của B (hộp thư B), LOOP còn trống → B nhận",
                    (doc.get("holder") or {}).get("machine_id") == MC.machine_id(B.root)
                    and (doc.get("mailbox") or {}).get("label") == LABEL["B"]
                    and (_claim_doc_loop(B.root, "GG").get("holder") or {}).get("machine_id") == MC.machine_id(B.root),
                    json.dumps(doc, ensure_ascii=False)[:300])
        # ------------------------------------------------------------------ G9 A sống lại: không ghi được
        clock.set(E.NOW2 + timedelta(hours=3))
        with A.on():
            hb = R.claim_heartbeat(CODE)        # đầu lượt (như _dispatch): fetch sổ khoá → thấy khoá đã sang B
            h.check("G9 nhịp tim của A: không còn giữ khoá → không ghi gì lên nhánh khoá (lost)",
                    hb is not None and not hb.ok and hb.action == "lost" and not hb.written, hb)
            sa = _uac_session(A, UT.RunSlot.MAIN, E.NOW2 + timedelta(hours=3))
            h.check("G9 A sống lại: không giữ khoá → chỉ báo cáo, ghi chú nêu máy B đang giữ",
                    not sa.run.is_runner and sa.run.dry_run and any(HANDLE["B"] in n for n in sa.notes), sa.notes)
            h.check("G9 năng lực ghi của A = NOT_HOLDER (không mở chìa)",
                    R.open_write_client(sa, opener=lambda pol: client) is None and sa.write_capability == UX.NOT_HOLDER)
            raised = ""
            try:
                UX.live_client(sa.policy)
            except UT.NotRunnerError as exc:
                raised = str(exc)
            h.check("G9 executor.live_client → từ chối (không giữ khoá), không đọc chìa", "không giữ khoá" in raised,
                    raised)
            c2 = UF.FakeGoogleAdsClient.from_specs(UF.default_campaign_specs(), clock=lambda: E.NOW2)
            argv = ["--product", CODE, "--account", UF.FAKE_ACCOUNT, "--campaign-id", "502", "--daily-budget", "270",
                    "--expect-before", "250", "--apply", "--reason", "lệnh tay thử", "--manual-order", "ZzLead1",
                    "--confirm-code", "123456"]
            code_, rec_ = GAU.execute(GAU.build_parser().parse_args(argv), transport=c2.transport, sleep=c2.sleep,
                                      projects=registry._load("projects.json")["projects"], creds=c2.creds, env={},
                                      now=E.NOW2 + timedelta(hours=3), out=io.StringIO(), err=io.StringIO())
            h.check("G9 writer google_ads_update --apply (lệnh tay) trên A → NOT_CLAIM_HOLDER, 0 lệnh ghi",
                    rec_.get("refusal") == "NOT_CLAIM_HOLDER" and not c2.real_writes(), rec_)
            # ---------------------------------------------------------------- G10 takeover
            r_early = CL.claim("GG", CODE, takeover=True, reason="thử giành", root=A.root)
            h.check("G10 khoá của B CÒN hạn → takeover (dù có lý do) bị TỪ CHỐI",
                    not r_early.ok and r_early.action == "denied", r_early.message)
            later = E.NOW2 + timedelta(days=3)
            clock.set(later)
            r_plain = CL.claim("GG", CODE, root=A.root)
            h.check("G10 khoá của B HẾT hạn → claim thường vẫn bị từ chối (cần --takeover + --reason)",
                    not r_plain.ok and "takeover" in r_plain.message.lower(), r_plain.message)
            st_ = _uac_session(A, UT.RunSlot.ADHOC, later)
            bad = ""
            try:
                R.install(st_, yes=True, takeover=True, reason="", register_loop=False, taskreg_runner=A.runner,
                          platform="win32")
            except UT.ConfigError as exc:
                bad = str(exc)
            h.check("G10 install --takeover thiếu --reason → từ chối", "--reason" in bad, bad)
            res = R.install(st_, yes=True, takeover=True, reason="máy B hỏng ổ cứng — nhận lại", register_loop=False,
                            taskreg_runner=A.runner, platform="win32")
            doc = _claim_doc(A.root, "GG")
            h.check("G10 install --takeover --reason → A nhận lại; file khoá ghi takeover_of = máy B + lý do",
                    res["ok"] and (doc.get("holder") or {}).get("machine_id") == MC.machine_id(A.root)
                    and ((doc.get("takeover_of") or {}).get("holder") or doc.get("takeover_of") or {}).get(
                        "machine_id") == MC.machine_id(B.root) and "hỏng ổ" in json.dumps(doc, ensure_ascii=False),
                    json.dumps(doc, ensure_ascii=False)[:600])


def _claim_doc_loop(root: Path, net: str) -> dict:
    st = CL.status(net, "LOOP", fetch=True, root=root)
    return dict((st.claims or [{}])[0])


# ============================================================================================ ASA
class AsaMachine:
    """Bản checkout ASA của một máy giả: clone + gốc giả asa_autopilot.fakes; machine.json CHÉP từ bản checkout UAC
    của cùng máy (cùng machine_id — một máy, hai checkout)."""

    def __init__(self, world: World, name: str, *, keys: bool, same_machine_as: Optional[Path]) -> None:
        from asa_autopilot import fakes as AF
        from asa_autopilot import model as AM
        from asa_autopilot._selftests import selftest_people as AP_
        self.name = name
        self.root = world.clone(f"{name}_asa")
        self.fr = AF.build_fake_root(self.root, with_secrets=keys, control=AP_._control())
        sd = self.fr.secrets_dir()
        sd.mkdir(parents=True, exist_ok=True)
        self.fr.write_json(sd / AM.APPROVERS_FILE, AP_._approvers())
        self.fr.write_core_settings(AF.sample_core_settings(approval_people=AP_.PEOPLE_ON))
        src = MC.machine_path(same_machine_as) if same_machine_as is not None else None
        if src is not None and src.exists():
            # CÙNG máy giả, checkout thứ hai: machine.json gắn dấu máy theo thư mục (SAFETY-3 — chép nguyên file sang
            # thư mục khác = coi như chưa cài) → mô phỏng bằng cách ghi cùng machine_id + dấu máy của checkout này.
            dst = MC.machine_path(self.root)
            dst.parent.mkdir(parents=True, exist_ok=True)
            raw = json.loads(src.read_text(encoding="utf-8"))
            raw["bind"] = MC.binding(self.root)
            dst.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        self.runner = TR.FakeRunner()

    @contextlib.contextmanager
    def on(self) -> Iterator["AsaMachine"]:
        from asa_autopilot import fakes as AF
        with AF.activate_root(self.fr):
            yield self


def _asa_lines() -> list[dict]:
    from asa_autopilot import paths as AP
    from autopilot_core import ledger as CLG
    d = AP.ledger_dir(CODE)
    return CLG.read(d) if d.exists() else []


def _t_asa(h: H, world: World, clock: Clock) -> None:  # noqa: C901
    import asa_update as W
    from asa_autopilot import config as AC
    from asa_autopilot import fakes as AF
    from asa_autopilot import model as AM
    from asa_autopilot import paths as AP
    from asa_autopilot import run as RUN
    from asa_autopilot._selftests import selftest_e2e as AE
    from asa_autopilot._selftests import selftest_writer as SW
    from asa_autopilot.fake_client import FakeAsaClient
    from autopilot_core import ledger as CLG

    saved_mod = (RUN.CLAIMS_MOD, W.CLAIMS_MOD)
    RUN.CLAIMS_MOD = W.CLAIMS_MOD = None          # sổ khoá THẬT (nhánh trên remote tạm), không sổ giả của selftest ASA
    A = AsaMachine(world, "A", keys=True, same_machine_as=world.gg_roots.get("A"))
    B = AsaMachine(world, "B", keys=False, same_machine_as=world.gg_roots.get("B"))
    addr_of = lambda label: ADDR.get(label, "")   # noqa: E731
    t0 = AE.NOW
    try:
        # ------------------------------------------------------------------ S1 A install
        clock.set(t0 - timedelta(hours=2))
        with A.on():
            AE._prep(A.fr)
            out: list[str] = []
            rc = RUN.cmd_install(CODE, yes=True, mailbox=LABEL["A"], handle=HANDLE["A"], now=t0 - timedelta(hours=2),
                                 runner=A.runner, platform="win32", git_hooks=True, address_of=addr_of,
                                 out=out.append)
            doc = _claim_doc(A.root, "ASA")
            mid_a = MC.machine_id(A.root)
            h.check("S1 A install ASA --yes → mã 0; khoá (ASA, ZZ) của CÙNG máy A (machine_id như checkout UAC), hộp "
                    "thư A", rc == 0 and mid_a and (doc.get("holder") or {}).get("machine_id") == mid_a
                    and (world.gg_roots.get("A") is None or mid_a == MC.machine_id(world.gg_roots["A"]))
                    and (doc.get("mailbox") or {}).get("label") == LABEL["A"], "\n".join(out))
            scr = "\n".join(_ps_scripts(A.runner))
            h.check("S1 lịch ASA đăng ký qua runner giả (Interactive, không mật khẩu) + installed.json ASA:ZZ + LOOP",
                    "Register-ScheduledTask" in scr and "-LogonType Interactive" in scr and "-Password" not in scr
                    and "ASA:ZZ" in TR.load_installed(A.root)["entries"]
                    and (_claim_doc_loop(A.root, "ASA").get("holder") or {}).get("machine_id") == mid_a,
                    "\n".join(out))
            h.check("S1 khoá HMAC có sẵn được GIỮ (không ghi đè)",
                    RUN.load_keys().get("ledger") == AF.FAKE_SECRET_KEYS["ledger"])
        # ------------------------------------------------------------------ S2 B install bị từ chối
        clock.set(t0 - timedelta(hours=1))
        with B.on():
            AE._prep(B.fr)
            out = []
            rc = RUN.cmd_install(CODE, yes=True, mailbox=LABEL["B"], handle=HANDLE["B"], now=t0 - timedelta(hours=1),
                                 runner=B.runner, platform="win32", git_hooks=True, address_of=addr_of,
                                 out=out.append)
            txt = "\n".join(out)
            h.check("S2 B install ASA → TỪ CHỐI (mã 4), nêu máy A đang giữ (người vận hành / hộp thư), 0 task",
                    rc == 4 and HANDLE["A"] in txt and not B.runner.calls, txt)
        # ------------------------------------------------------------------ S3 A lượt MAIN LIVE: ghi qua client giả
        clock.set(t0)
        abox = AF.FakeMailbox()
        with A.on(), patched(RUN, send_mail=abox):
            b = AC.load_bundle(CODE, now=t0)
            CLG.append(AP.ledger_dir(CODE, ensure=True),
                       [CLG.entry(AM.LedgerEvent.ACTIVATE, product=CODE, hashes=dict(b.hashes), handle="ZzOwner",
                                  source="selftest")], key=AF.FAKE_SECRET_KEYS["ledger"], now=t0)
            RUN.quality_weekly(CODE, now=t0, runner=True, keys=dict(AF.FAKE_SECRET_KEYS), pull=False)
            client = FakeAsaClient.from_facts(RUN.build_run(CODE, now=t0).facts)
            res = RUN.cycle(CODE, now=t0, client=client, mails=[], sleep=AE._noop, worktree_ok=True, pull=False,
                            narrate=False)
            run = res["run"]
            done = [a for a in run.actions if a.state in AM.APPLIED_STATES]
            h.check("S3 A giữ khoá + kích hoạt + chìa ghi (client giả) → WRITE_OK, LIVE, có lệnh ĐÃ ÁP qua client giả",
                    (res.get("hold") or {}).get("ok") and (res.get("write_cap") or {}).get("status") == "WRITE_OK"
                    and run.bundle.mode == AM.Mode.LIVE and done and client.write_calls(),
                    f"{res.get('hold')} {res.get('write_cap')} {run.bundle.mode} {len(done)}")
            rep = [m for m in abox.sent if not m["subject"].startswith("[")]
            h.check("S3 báo cáo ngày ASA từ hộp của A: Cc người always_cc, 'DUNG ZZ vào hộp <địa chỉ A>'",
                    len(rep) == 1 and BOSS in rep[0]["cc"].lower() and f"DUNG {CODE} vào hộp {ADDR['bot-a']}"
                    in rep[0]["text"], [(m["subject"], m["cc"], m["text"][:200]) for m in abox.sent])
        # ------------------------------------------------------------------ S4 B chạy: chỉ báo cáo
        clock.set(t0 + timedelta(minutes=30))
        bbox = AF.FakeMailbox()
        with B.on(), patched(RUN, send_mail=bbox):
            cb = FakeAsaClient.from_facts(RUN.build_run(CODE, now=t0).facts)
            n_calls = len(cb.calls)
            res = RUN.cycle(CODE, now=t0 + timedelta(minutes=30), client=cb, mails=[], sleep=AE._noop,
                            worktree_ok=True, pull=False, narrate=False)
            md = Path((res.get("report") or {}).get("md_path") or os.devnull).read_text(encoding="utf-8",
                                                                                      errors="replace")
            h.check("S4 B (không giữ khoá ASA ZZ) → chỉ báo cáo: không sổ, không thư, client giả 0 lời gọi ghi; báo cáo "
                    "nêu máy đang giữ", not (res.get("hold") or {}).get("ok") and not AP.ledger_dir(CODE).exists()
                    and not bbox.sent and len(cb.calls) == n_calls and not cb.write_calls()
                    and "không giữ khoá ASA ZZ" in md and HANDLE["A"] in md,
                    f"{res.get('hold')} {bbox.subjects()} {md[:300]}")
            h.check("S4 báo cáo của máy không giữ khoá không lộ địa chỉ email của máy giữ khoá",
                    ADDR["bot-a"] not in md, md[md.find(ADDR['bot-a']) - 200:md.find(ADDR['bot-a']) + 50]
                    if ADDR["bot-a"] in md else "")
        # ------------------------------------------------------------------ S5 engine + policy đổi → vẫn LIVE
        pol_p = A.root / "config" / "asa_autopilot.json"
        pol = json.loads(pol_p.read_text(encoding="utf-8"))
        pol["_default"]["quality"]["schedule"]["time_local"] = "13:15"
        pol_p.write_text(json.dumps(pol, ensure_ascii=False, indent=1), encoding="utf-8")
        extra = world.tmp / "engine_moi.py"
        extra.write_text("# mã engine mới (giả lập pull)\n", encoding="utf-8")
        orig_paths = AC.engine_paths
        clock.set(t0 + timedelta(hours=1))
        with A.on(), patched(RUN, send_mail=abox), patched(AC, engine_paths=lambda: orig_paths() + [extra]):
            res = RUN.cycle(CODE, now=t0 + timedelta(hours=1), client=client, mails=[], sleep=AE._noop,
                            worktree_ok=True, pull=False, report=False, force=True, slot=AM.Slot.AFTERNOON)
            lines = _asa_lines()
            eu = [x for x in lines if x.get("event") == "ENGINE_UPDATE"]
            pu = [x for x in lines if x.get("event") == "POLICY_UPDATE"]
            new_engine = AC.load_bundle(CODE, now=t0 + timedelta(hours=1)).hashes["engine"]
            h.check("S5 mã engine + policy mới → ENGINE_UPDATE + POLICY_UPDATE, VẪN LIVE (không SHADOW, không KICHHOAT)",
                    eu and eu[-1].get("to") == new_engine and pu and res["run"].bundle.mode == AM.Mode.LIVE
                    and not [m for m in abox.sent if "KICH-HOAT" in m["subject"]],
                    f"{[(x.get('event'), x.get('to')) for x in eu + pu]} {res['run'].bundle.mode}")
        n0 = len(A.runner.calls)
        rc, line = AU.run("post-merge", [], root=A.root, runner=A.runner, platform="win32")
        new_scr = _ps_scripts(A.runner)[n0:]
        h.check("S5 hook sau pull trên checkout ASA: giờ QUALITY_WEEKLY đổi → đăng ký lại qua runner giả",
                rc == 0 and "ASA:ZZ" in line and new_scr and "13:15" in new_scr[0], f"{rc} {line}")
        # ------------------------------------------------------------------ S6 KILL + STRUCT_CREATED + uninstall
        clock.set(t0 + timedelta(hours=2))
        with A.on(), patched(RUN, send_mail=abox):
            res = RUN.cycle(CODE, now=t0 + timedelta(hours=2), slot=AM.Slot.POLL, client=client,
                            mails=[AE._mail(AE.LEAD, f"DUNG {CODE}")], sleep=AE._noop, worktree_ok=True, force=True,
                            report=False)
            st = CLG.derive_state(_asa_lines(), now=t0 + timedelta(hours=2))
            h.check("S6 DUNG qua thư → sổ ASA của A DỪNG", st.killed, [r.get("verb") for r in res.get("commands") or []])
            CLG.append(AP.ledger_dir(CODE), [CLG.entry("STRUCT_CREATED", product=CODE,
                                                       **AF.struct_created(campaign_id="880001"))],
                       key=AF.FAKE_SECRET_KEYS["ledger"], now=t0 + timedelta(hours=2, minutes=5))
            n_lines_a = len(_asa_lines())
            n0 = len(A.runner.calls)
            out = []
            rc = RUN.cmd_uninstall(CODE, yes=True, reason="chuyển ASA sang máy B", now=t0 + timedelta(hours=3),
                                   runner=A.runner, platform="win32", out=out.append)
            doc = _claim_doc(A.root, "ASA")
            mir = [f for f in _branch_files(A.root) if f.startswith("mirror/ASA/ZZ/")]
            h.check("S6 A uninstall ASA → gỡ task (Unregister), đẩy bản sao sổ (sổ + KILL) lên mirror/ASA/ZZ/, nhả khoá",
                    rc == 0 and "Unregister-ScheduledTask" in "\n".join(_ps_scripts(A.runner)[n0:])
                    and doc.get("status") == "RELEASED" and any(f.endswith(".jsonl") for f in mir)
                    and "ASA:ZZ" not in TR.load_installed(A.root)["entries"], "\n".join(out) + f"\n{mir}")
        # ------------------------------------------------------------------ S7 B install: nhập sổ
        clock.set(t0 + timedelta(hours=4))
        with B.on():
            out = []
            rc = RUN.cmd_install(CODE, yes=True, mailbox=LABEL["B"], handle=HANDLE["B"], now=t0 + timedelta(hours=4),
                                 runner=B.runner, platform="win32", git_hooks=True, address_of=addr_of,
                                 out=out.append)
            lines = _asa_lines()
            kb = RUN.load_keys().get("ledger")
            st = CLG.derive_state(lines, now=t0 + timedelta(hours=4))
            imp = [x for x in lines if x.get("event") == "IMPORT"]
            h.check("S7 B install ASA → nhận khoá, NHẬP sổ của A (dòng IMPORT, đủ dòng)",
                    rc == 0 and imp and len(lines) >= n_lines_a and (_claim_doc(B.root, "ASA").get("holder") or {})
                    .get("machine_id") == MC.machine_id(B.root), "\n".join(out))
            h.check("S7 sau nhập: KILL còn (DỪNG), kích hoạt còn, STRUCT_CREATED (880001) còn; chuỗi ký bằng khoá B",
                    st.killed and st.activations and any(x.get("event") == "STRUCT_CREATED"
                                                         and str(x.get("campaign_id")) == "880001" for x in lines)
                    and kb and kb != AF.FAKE_SECRET_KEYS["ledger"] and CLG.verify(lines, kb)[0],
                    f"killed={st.killed} act={len(st.activations)} verify={CLG.verify(lines, kb)[:3] if kb else None}")
        # ------------------------------------------------------------------ S8 A sống lại: writer từ chối
        clock.set(t0 + timedelta(hours=5))
        with A.on():
            hb = RUN.claim_heartbeat(CODE, now=t0 + timedelta(hours=5))
            h.check("S8 A sống lại: không giữ khoá ASA ZZ (is_runner False), không nhịp tim lên sổ khoá",
                    not RUN.is_runner(CODE, fetch=True) and not getattr(hb, "written", False), hb)
            c = SW._client()
            c.is_fake = False
            wres = W.write(SW._req(apply=True, manual_order="ZzLead"), c, now=SW.NOW, log_dir=world.tmp / "asa_wlog",
                           permit_key=SW.PK, sleep=lambda _s: None)
            h.check("S8 writer asa_update --apply (lệnh tay) trên A → NOT_CLAIM_HOLDER, 0 lệnh gửi Apple",
                    wres.refused_reason == "NOT_CLAIM_HOLDER" and c.sends == 0, f"{wres.status} {wres.refused_reason}")
            # takeover
            later = t0 + timedelta(days=3)
            clock.set(later)
            out = []
            rc_plain = RUN.cmd_install(CODE, yes=True, now=later, runner=A.runner, platform="win32", git_hooks=False,
                                       address_of=addr_of, out=out.append)
            h.check("S8 khoá của B HẾT hạn → install thường bị từ chối (cần --takeover --reason)", rc_plain == 4,
                    "\n".join(out))
            out = []
            rc_t = RUN.cmd_install(CODE, yes=True, takeover=True, reason="máy B mất mạng 3 ngày — nhận lại", now=later,
                                   runner=A.runner, platform="win32", git_hooks=False, address_of=addr_of,
                                   out=out.append)
            doc = _claim_doc(A.root, "ASA")
            h.check("S8 install --takeover --reason → A nhận lại khoá ASA ZZ, takeover_of = máy B",
                    rc_t == 0 and (doc.get("holder") or {}).get("machine_id") == MC.machine_id(A.root)
                    and MC.machine_id(B.root) in json.dumps(doc.get("takeover_of") or {}), "\n".join(out))
    finally:
        RUN.CLAIMS_MOD, W.CLAIMS_MOD = saved_mod


# ============================================================================================ máy MỚI + dữ liệu thật
def _real_people() -> tuple[str, list[str], dict, dict]:
    """(handle, [email…], directory, approval_people) THẬT đã commit: người vừa luôn Cc vừa duyệt toàn cục trong
    config/autopilot_core.json, có ≥ 2 địa chỉ trong config/autopilot_people.json (không gõ email vào code). Thiếu →
    ("", [], …)."""
    repo = _SCRIPTS.parent
    try:
        real_dir = json.loads((repo / "config" / "autopilot_people.json").read_text(encoding="utf-8"))
        real_core = json.loads((repo / "config" / "autopilot_core.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return "", [], {}, {}
    ppl = {k: v for k, v in (real_core.get("approval_people") or {}).items() if not str(k).startswith("_")}
    dirx = {k: v for k, v in (real_dir.get("directory") or {}).items() if not str(k).startswith("_")}
    for hd in [x for x in (ppl.get("always_cc") or []) if x in (ppl.get("super_approvers") or [])]:
        v = dirx.get(hd)
        addrs = [str(x).strip().lower() for x in (v if isinstance(v, list) else [v] if v else [])]
        if len(addrs) >= 2:
            return hd, addrs, dirx, ppl
    return "", [], dirx, ppl


def _t_new_machine(h: H, world: World, clock: Clock) -> None:  # noqa: C901 — kịch bản dài, đọc từ trên xuống
    """N1–N4 (gate 15/11/2026) trên remote tạm RIÊNG: máy P cài rồi gỡ (đẩy bản sao sổ); máy MỚI C — KHÔNG có danh bạ
    cục bộ (.secrets/…/approvers.json), danh bạ chung = config/autopilot_people.json THẬT — nhận khoá + nhập sổ;
    N4 heartbeat không ghi đè bản sao của máy khác khi chưa khẳng định đã nhập (lõi) / engine nhập rồi mới đẩy;
    N3 claims.py CLI không nhận / nhả sản phẩm thật (GG / ASA) — chỉ hướng dẫn lệnh engine;
    N1 người duyệt toàn cục (thật) trả lời KICHHOAT từ địa chỉ THỨ HAI → nhận; N2 thư ngày Cc đủ mọi địa chỉ."""
    from uac_autopilot import fakes as UF
    from uac_autopilot import ledger as UL
    from uac_autopilot import run as R
    from uac_autopilot import types as UT
    from uac_autopilot._selftests import selftest_e2e as E
    import re

    handle, addrs, dirx, ppl = _real_people()
    if not h.check("N0 dữ liệu thật: người vừa luôn Cc vừa duyệt toàn cục có ≥ 2 địa chỉ trong config/autopilot_people"
                   ".json (handle trong config/autopilot_core.json)", handle and len(addrs) >= 2,
                   f"{handle!r} {len(addrs)} địa chỉ"):
        return
    tmp2 = world.tmp / "w_new"
    tmp2.mkdir()
    w2 = World(tmp2)
    core_c = UF.sample_core_settings(super_approvers=(handle,), always_cc=(handle,))
    P = UacMachine(w2, "P", keys=True)
    C = UacMachine(w2, "C", keys=False, local_approvers=False, core_settings=core_c,
                   people={"_doc": "bản chép config/autopilot_people.json thật", "directory": dirx})
    boxes = Boxes()
    addr_reader = lambda label: ADDR.get(label, f"{label}@example.test")   # noqa: E731
    t0 = E.NOW - timedelta(hours=6)
    with patched(R, GmailMailClient=boxes):
        # ------------------------------------------------------------------ P cài, ghi sổ, gỡ (đẩy bản sao sổ)
        clock.set(t0)
        with P.on():
            E._scenario(P.fr, E.AS_OF)
            sp = _uac_session(P, UT.RunSlot.ADHOC, t0)
            R.install(sp, yes=True, handle="ZzOwner", mailbox="bot-p", register_loop=False, taskreg_runner=P.runner,
                      platform="win32", address_reader=addr_reader)
            rec = UF.struct_created_record(campaign_id="70009", purpose="thematic")
            UL.append(CODE, {"event": "STRUCT_CREATED", "campaign_id": "70009", "detail": rec},
                      key=UF.FAKE_SECRET_KEYS["ledger"], now=t0 + timedelta(minutes=5))
            clock.set(t0 + timedelta(minutes=10))
            su = _uac_session(P, UT.RunSlot.ADHOC, t0 + timedelta(minutes=10))
            un = R.uninstall(su, yes=True, reason="chuyển sang máy mới", taskreg_runner=P.runner, platform="win32")
        mid_p = MC.machine_id(P.root)
        doc = _claim_doc(P.root, "GG")
        h.check("N0 máy P gỡ: nhả khoá + bản sao sổ của P trên nhánh khoá",
                un.get("released") and ((doc.get("mirror") or {}).get("holder") or {}).get("machine_id") == mid_p,
                json.dumps({"un": {k: un.get(k) for k in ("ok", "released", "retry_cmd")},
                            "mirror": doc.get("mirror")}, ensure_ascii=False, default=str)[:500])
        # ------------------------------------------------------------------ C (máy MỚI, không danh bạ cục bộ) cài
        t1 = t0 + timedelta(hours=1)
        clock.set(t1)
        with C.on():
            E._scenario(C.fr, E.AS_OF)
            sc = _uac_session(C, UT.RunSlot.ADHOC, t1)
            res = R.install(sc, yes=True, handle=handle, mailbox="bot-c", register_loop=False,
                            taskreg_runner=C.runner, platform="win32", address_reader=addr_reader)
            imp = res.get("import") or {}
            h.check("N1 máy MỚI C (không approvers.json) install --yes → nhận khoá, NHẬP sổ của P (IMPORTED)",
                    res.get("ok") and imp.get("status") == "IMPORTED",
                    json.dumps({k: v for k, v in res.items() if k != "plan"}, ensure_ascii=False, default=str)[:600])
            # ---------------------------------------------------------------- N4 bản sao của máy khác
            n_before = _claim_doc(C.root, "GG")
            clock.set(t1 + timedelta(minutes=5))
            r_raw = CL.heartbeat("GG", CODE, force=True, mirror_files=UL.mirror_files(CODE), root=C.root)
            d_raw = _claim_doc(C.root, "GG")
            h.check("N4 lõi: heartbeat KHÔNG kèm imported_from khi bản sao trên nhánh là của máy P → vẫn gia hạn nhưng "
                    "KHÔNG ghi đè bản sao (mirror_refused, holder bản sao = P)",
                    r_raw.ok and r_raw.mirror_refused and ((d_raw.get("mirror") or {}).get("holder") or {}).get(
                        "machine_id") == mid_p and d_raw.get("heartbeat_at") != n_before.get("heartbeat_at"),
                    f"{r_raw.action} {r_raw.mirror_refused!r} {json.dumps(d_raw.get('mirror'), default=str)[:300]}")
            r_rel = CL.release("GG", CODE, reason="thử nhả khi chưa nhập", mirror_files=UL.mirror_files(CODE),
                               root=C.root)
            h.check("N4 lõi: release KHÔNG kèm imported_from khi bản sao là của máy khác → TỪ CHỐI nhả (giữ KILL / "
                    "cooldown của máy trước), khoá vẫn của C",
                    not r_rel.ok and r_rel.action == "denied" and _claim_doc(C.root, "GG").get("status") == "ACTIVE",
                    f"{r_rel.action} {r_rel.message[:200]}")
            hb = R.claim_heartbeat(CODE, force=True)
            d_hb = _claim_doc(C.root, "GG")
            mir = d_hb.get("mirror") or {}
            h.check("N4 engine (claim_heartbeat): nhập trước (đã có — không trùng) rồi đẩy kèm imported_from = P → bản "
                    "sao trên nhánh giờ của C, ghi rõ nhập từ P (tên tham số engine ↔ lõi khớp)",
                    hb is not None and hb.ok and (mir.get("holder") or {}).get("machine_id") == MC.machine_id(C.root)
                    and mir.get("imported_from") == mid_p,
                    f"{getattr(hb, 'action', None)} {getattr(hb, 'mirror_refused', '')!r} "
                    f"{json.dumps(mir, default=str)[:300]}")
            # ---------------------------------------------------------------- N3 CLI claims.py từ chối sản phẩm thật
            for net, eng in (("GG", "uac_autopilot/run.py"), ("ASA", "asa_autopilot/run.py")):
                for op, want in (("claim", "install --yes"), ("takeover", "install --yes --takeover"),
                                 ("release", "uninstall --yes")):
                    err = io.StringIO()
                    argv = [op, "--network", net, "--product", CODE, "--yes", "--root", str(C.root)]
                    if op != "claim":
                        argv += ["--reason", "thử qua CLI"]
                    with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                        rc = CL.main(argv)
                    h.check(f"N3 `claims.py {op} --network {net} --product {CODE} --yes` → TỪ CHỐI (mã 2), chỉ lệnh "
                            f"engine `{eng} … {want}`",
                            rc == 2 and eng in err.getvalue() and want in err.getvalue(), f"rc={rc} {err.getvalue()}")
            d_cli = _claim_doc(C.root, "GG")
            h.check("N3 sau các lệnh CLI bị từ chối: khoá (GG, ZZ) vẫn ACTIVE của C, không có khoá (ASA, ZZ)",
                    d_cli.get("status") == "ACTIVE" and (d_cli.get("holder") or {}).get("machine_id")
                    == MC.machine_id(C.root) and not _claim_doc(C.root, "ASA"), json.dumps(d_cli, default=str)[:300])
            # ---------------------------------------------------------------- N1 KICHHOAT từ địa chỉ thứ hai
            t2 = t1 + timedelta(minutes=30)
            clock.set(t2)
            s0 = _uac_session(C, UT.RunSlot.ADHOC, t2)
            d = s0.directory
            ent = d.approvers.get(handle) if d is not None else None
            h.check("N1 máy MỚI: danh bạ hợp nhất có người duyệt toàn cục (nguồn = file chung) với ĐỦ mọi địa chỉ, bậc "
                    "T3; máy giữ khoá, chưa kích hoạt (NOT_ACTIVATED — tự xin KICHHOAT)",
                    ent is not None and sorted(ent.emails) == sorted(addrs) and ent.max_tier is UT.ActionClass.T3
                    and d.origin.get(handle) == "shared" and s0.run.is_runner
                    and s0.activation.status is UT.ActivationStatus.NOT_ACTIVATED,
                    f"{ent} {s0.run.is_runner} {s0.activation.status}")
            box = UF.FakeMailbox(address=ADDR.get("bot-c", "bot-c@example.test"), always_cc=R.always_cc_emails(s0))
            r0 = R.request_activation(s0, box)
            to2 = {a.strip().lower() for a in str(box.sent[1]["msg"]["To"] if len(box.sent) > 1 else "").split(",")}
            h.check("N1 thư đề nghị KICHHOAT 1/2 + 2/2 tới ĐỦ mọi địa chỉ của người duyệt toàn cục (danh bạ chung)",
                    r0.get("sent") and len(box.sent) == 2 and set(addrs) <= to2, f"{r0} {sorted(to2)}")
            m_tok = re.search(rf"KICHHOAT {CODE} ([A-Z2-7]{{10}})",
                              box.sent[1]["msg"].get_body(preferencelist=("plain",)).get_content()) if len(
                box.sent) > 1 else None
            tok = m_tok.group(1) if m_tok else ""
            box.add_reply(from_addr=addrs[1], text=f"KICHHOAT {CODE} {tok}", thread_id=box.sent[1]["threadId"]
                          if len(box.sent) > 1 else "t", received_at=t2 + timedelta(minutes=5))
            t3 = t2 + timedelta(minutes=10)
            clock.set(t3)
            sp2 = _uac_session(C, UT.RunSlot.POLL, t3)
            R.cycle(sp2, mailbox=box)
            act = [x for x in sp2.lines if x.get("event") == "CONTROL_ACTIVATE"]
            h.check("N1 người duyệt toàn cục trả lời KICHHOAT từ địa chỉ THỨ HAI (ngoài domain công ty, có ghi tên) → "
                    "NHẬN (CONTROL_ACTIVATE) → ACTIVE",
                    bool(tok) and len(act) == 1 and (act[0].get("approval") or {}).get("by") == handle
                    and sp2.activation.status is UT.ActivationStatus.ACTIVE,
                    f"tok={bool(tok)} {json.dumps(act, default=str)[:300]} {sp2.activation.status}")
            # ---------------------------------------------------------------- N2 thư ngày Cc đủ địa chỉ
            box2 = UF.FakeMailbox(address=ADDR.get("bot-c", "bot-c@example.test"), always_cc=R.always_cc_emails(sp2))
            built = {"email": (f"Synthetic {CODE} UAC Autopilot", "<html><body><p>x</p></body></html>", "nội dung"),
                     "hoan_ids": []}
            R.send_daily(sp2, built, box2)
            m = box2.sent[0]["msg"] if box2.sent else None
            got = ({a.strip().lower() for a in str(m["Cc"] or "").split(",")}
                   | {a.strip().lower() for a in str(m["To"] or "").split(",")}) if m is not None else set()
            h.check("N2 thư ngày UAC của máy MỚI Cc ĐỦ mọi địa chỉ của người luôn Cc (R4)", set(addrs) <= got,
                    f"{len(got)} địa chỉ nhận")
    # ---------------------------------------------------------------------- ASA: cùng mạch trên dữ liệu thật
    # (máy mới ASA không approvers.json — sổ khoá GIẢ của bộ selftest ASA như run_area; luồng của nhóm multimachine2)
    from asa_autopilot import _selftests as AST
    from asa_autopilot import run as ARUN
    from asa_autopilot._selftests import selftest_multimachine2 as MM2
    import asa_update as AW
    saved = (ARUN.CLAIMS_MOD, AW.CLAIMS_MOD, ARUN.fetch_mail)
    AST.CLAIMS.reset()
    ARUN.CLAIMS_MOD = AW.CLAIMS_MOD = AST.CLAIMS
    ARUN.fetch_mail = AST.empty_inbox
    try:
        MM2._kichhoat_flow(h, "N1/N2 ASA máy mới, dữ liệu thật",
                           people={"super_approvers": list(ppl.get("super_approvers") or []),
                                   "always_cc": list(ppl.get("always_cc") or [])},
                           directory=dirx, handle=handle, addrs=addrs, sender=addrs[1],
                           stranger="nguoi.la@" + addrs[1].rsplit("@", 1)[-1])
    finally:
        ARUN.CLAIMS_MOD, AW.CLAIMS_MOD, ARUN.fetch_mail = saved
        AST.CLAIMS.reset()


# ============================================================================================ máy MAC (M-g)
def _t_mac(h: H, world: World, clock: Clock) -> None:  # noqa: C901 — kịch bản dài, đọc từ trên xuống
    import plistlib
    import threading
    from asa_autopilot import run as ARUN
    from asa_autopilot._selftests import selftest_e2e as AE
    import asa_update as AW
    from autopilot_core import launch as LA
    from uac_autopilot import ledger as UL
    from uac_autopilot import run as R
    from uac_autopilot import types as UT
    from uac_autopilot._selftests import selftest_e2e as E

    tmp3 = world.tmp / "w_mac"
    tmp3.mkdir()
    w3 = World(tmp3)
    M = UacMachine(w3, "M", keys=True)
    W = UacMachine(w3, "W", keys=False)
    fl = TR.FakeLaunchctl()
    boxes = Boxes()
    addr_reader = lambda label: ADDR.get(label, f"{label}@example.test")   # noqa: E731
    t0 = E.NOW - timedelta(hours=8)
    saved_mod = (ARUN.CLAIMS_MOD, AW.CLAIMS_MOD)
    ARUN.CLAIMS_MOD = AW.CLAIMS_MOD = None        # sổ khoá THẬT (nhánh trên remote tạm)
    try:
        with patched(R, GmailMailClient=boxes), TR.darwin_sandbox(tmp3 / "LaunchAgents") as agents:
            agents.mkdir(parents=True, exist_ok=True)
            foreign = agents / "com.apple.khac.plist"
            foreign.write_bytes(plistlib.dumps({"Label": "com.apple.khac", "ProgramArguments": ["/usr/bin/true"]}))
            # -------------------------------------------------------------- M1 Mac install UAC
            clock.set(t0)
            with M.on():
                E._scenario(M.fr, E.AS_OF)
                s = _uac_session(M, UT.RunSlot.ADHOC, t0)
                plan = R.install(s, yes=False, register_loop=False, taskreg_runner=fl, platform="darwin")
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    R._print_install(plan, yes=False, as_json=False, platform_name="darwin")
                pv = buf.getvalue()
                h.check("M1 xem trước trên Mac: lịch launchd (LaunchAgent), nhắc Terminal + Allow in the Background; "
                        "0 lệnh launchctl, chưa machine.json",
                        not fl.calls and MC.machine_config(M.root) is None and "launchd" in pv
                        and "Allow in the Background" in pv and "KHÔNG HỖ TRỢ" not in pv and "Task Scheduler" not in pv,
                        pv[-500:])
                res = R.install(s, yes=True, handle="ZzMac", mailbox="bot-m", register_loop=False,
                                taskreg_runner=fl, platform="darwin", address_reader=addr_reader)
                labels = [TR.spec_label(x) for x in plan["plan"]["specs"]]
                doc = _claim_doc(M.root, "GG")
                h.check("M1 Mac install --yes → ok; khoá (GG, ZZ) của máy Mac trên nhánh khoá",
                        res["ok"] and (doc.get("holder") or {}).get("machine_id") == MC.machine_id(M.root)
                        and (doc.get("holder") or {}).get("handle") == "ZzMac",
                        json.dumps({k: v for k, v in res.items() if k != "plan"}, ensure_ascii=False, default=str)[:600])
                pls = {x: plistlib.loads(TR.plist_path(x).read_bytes()) for x in labels if TR.plist_path(x).exists()}
                main_ = pls.get(f"{TR.LAUNCHD_PREFIX}.gg.zz.main") or {}
                loop_ = pls.get(f"{TR.LAUNCHD_PREFIX}.gg.zz.loop") or {}
                perms = all((TR.plist_path(x).stat().st_mode & 0o777) == 0o644 for x in pls) if os.name == "posix" \
                    else True
                h.check("M1 mỗi task một plist ~/Library/LaunchAgents/<tiền tố>.gg.zz.<job>.plist hợp lệ (plistlib "
                        "đọc lại), quyền 0644; MAIN 10:00/10:20/11:00, LOOP thứ Hai (Weekday 1) 11:20; chạy qua launch.py",
                        len(pls) == len(labels) == len(plan["plan"]["tasks"]) and perms
                        and main_.get("StartCalendarInterval") == [{"Hour": 10, "Minute": 0}, {"Hour": 10, "Minute": 20},
                                                                   {"Hour": 11, "Minute": 0}]
                        and loop_.get("StartCalendarInterval") == [{"Hour": 11, "Minute": 20, "Weekday": 1}]
                        and str((main_.get("ProgramArguments") or ["", ""])[1]).endswith("launch.py")
                        and Path(str(main_.get("WorkingDirectory"))).resolve() == M.root.resolve(),
                        {"n": (len(pls), len(labels), len(plan["plan"]["tasks"])), "perms": perms,
                         "main": main_.get("StartCalendarInterval"), "loop": loop_.get("StartCalendarInterval"),
                         "prog1": (main_.get("ProgramArguments") or ["", ""])[1],
                         "wd": (main_.get("WorkingDirectory"), str(M.root))})
                seq = [(c[1], c[2]) for c in fl.calls]
                h.check("M1 launchctl GIẢ: mỗi nhãn bootout gui/<uid>/<nhãn>, enable (install = người dùng chủ động — "
                        "MAC-REAL-6) rồi bootstrap gui/<uid> <plist> (không sudo, không Task Scheduler)",
                        seq == [y for x in labels for y in (("bootout", f"gui/501/{x}"), ("enable", f"gui/501/{x}"),
                                                            ("bootstrap", "gui/501"))]
                        and set(labels) <= set(fl.loaded), str(seq[:4]))
                inst = TR.load_installed(M.root)["entries"].get("GG:ZZ") or {}
                h.check("M1 installed.json: nền darwin, env (PATH chốt lúc cài), nhãn + đường dẫn plist; core.hooksPath",
                        inst.get("platform") == "darwin" and (inst.get("env") or {}).get("PATH")
                        and inst.get("labels") == labels and len(inst.get("plists") or []) == len(labels)
                        and _git(M.root, "config", "--local", "--get", "core.hooksPath") == ".githooks", str(inst)[:400])
            # -------------------------------------------------------------- M2 W (Windows) bị từ chối
            clock.set(t0 + timedelta(minutes=10))
            with W.on():
                E._scenario(W.fr, E.AS_OF)
                sw = _uac_session(W, UT.RunSlot.ADHOC, t0 + timedelta(minutes=10))
                err = ""
                try:
                    R.install(sw, yes=True, handle="ZzWin", mailbox="bot-w", register_loop=False,
                              taskreg_runner=W.runner, platform="win32", address_reader=addr_reader)
                except UT.NotRunnerError as exc:
                    err = str(exc)
                h.check("M2 máy Windows install khi Mac đang giữ → TỪ CHỐI nêu máy Mac (người vận hành), 0 task",
                        "ZzMac" in err and not W.runner.calls and not TR.installed_path(W.root).exists(), err)
            # -------------------------------------------------------------- M3 Mac install ASA (cùng máy)
            MA = AsaMachine(w3, "M", keys=True, same_machine_as=M.root)
            clock.set(t0 + timedelta(minutes=20))
            with MA.on():
                AE._prep(MA.fr)
                out: list[str] = []
                rc = ARUN.cmd_install(CODE, yes=True, mailbox="bot-m", handle="ZzMac", now=t0 + timedelta(minutes=20),
                                      runner=fl, platform="darwin", git_hooks=True, address_of=addr_reader,
                                      out=out.append)
                asa_labels = list((TR.load_installed(MA.root)["entries"].get("ASA:ZZ") or {}).get("labels") or [])
                h.check("M3 Mac install ASA → mã 0, khoá (ASA, ZZ) của CÙNG máy Mac; plist ASA (<tiền tố>.asa.zz.*) "
                        "nằm cạnh plist UAC trong LaunchAgents; in 'launchd'",
                        rc == 0 and len(asa_labels) == len(TR.plan(MA.root, "ASA", CODE))
                        and all(x.startswith(f"{TR.LAUNCHD_PREFIX}.asa.zz.") and TR.plist_path(x).exists()
                                for x in asa_labels) and all(TR.plist_path(x).exists() for x in labels)
                        and (_claim_doc(MA.root, "ASA").get("holder") or {}).get("machine_id") == MC.machine_id(M.root)
                        and "launchd" in "\n".join(out), "\n".join(out))
            # -------------------------------------------------------------- M4 pull khi lượt MAIN đang chạy (H5)
            dev = w3.clone("dev")
            pf = dev / "config" / "uac_autopilot.json"
            pol = json.loads(pf.read_text(encoding="utf-8"))
            pol["global"]["quality"]["weekly_run"] = {"dow": "THU", "time": "14:05"}
            pf.write_text(json.dumps(pol, ensure_ascii=False, indent=1), encoding="utf-8")
            _git(dev, "commit", "-q", "-am", "policy: đổi giờ chấm chất lượng tuần (selftest Mac)")
            _git(dev, "push", "-q", "origin", "main")
            _git(M.root, "pull", "-q", "--ff-only", "origin", "main", check=False)
            main_lab = f"{TR.LAUNCHD_PREFIX}.gg.zz.main"
            spawned: list[int] = []

            def spawn_reload(cmd: list[str], _log: Path) -> None:      # tách tiến trình --reload (đồng bộ trong selftest)
                spawned.append(LA.reload_after(main_lab, root=M.root, after_pid=0, runner=fl))
            go = tmp3 / "main-xong.flag"            # lượt MAIN giả chạy tới khi selftest cho xong (không đua thời gian)
            child = ("import os, time\nt = time.time()\n"
                     f"while not os.path.exists(r'{go}') and time.time() - t < 90:\n    time.sleep(0.1)\n")
            th = threading.Thread(target=LA.run_job, args=(main_lab, [sys.executable, "-c", child]),
                                  kwargs={"root": M.root, "timeout": 120, "spawn": spawn_reload})
            th.start()
            deadline = time.monotonic() + 15
            while not TR.job_running(M.root, main_lab) and time.monotonic() < deadline:
                time.sleep(0.05)
            n0 = len(fl.calls)
            saved_path = os.environ.get("PATH", "")
            os.environ["PATH"] = str(tmp3 / "path-toi-thieu")           # app git GUI: PATH tối thiểu
            try:
                rc, line = AU.run("post-merge", [], root=M.root, runner=fl)   # KHÔNG truyền nền: đọc từ installed.json
            finally:
                os.environ["PATH"] = saved_path
            hit_main = [c for c in fl.calls[n0:] if c[1] == "bootout" and c[2].endswith("/" + main_lab)]
            q = plistlib.loads(TR.plist_path(f"{TR.LAUNCHD_PREFIX}.gg.zz.quality").read_bytes())
            inst2 = TR.load_installed(M.root)["entries"]["GG:ZZ"]
            h.check("M4 hook sau pull (nền darwin đọc từ installed.json): lượt MAIN đang chạy (launch.py giữ khoá job) → "
                    "KHÔNG bootout MAIN, chờ nạp lại; QUALITY đăng ký lại thứ Năm 14:05 bằng PATH ĐÃ CHỐT (không lấy "
                    "PATH tối thiểu của hook)",
                    rc == 0 and "GG:ZZ" in line and not hit_main and main_lab in TR.pending_reloads(M.root)
                    and {"Hour": 14, "Minute": 5, "Weekday": 4} in q["StartCalendarInterval"]
                    and q["EnvironmentVariables"]["PATH"] == inst["env"]["PATH"] and inst2["env"] == inst["env"],
                    {"line": line, "hit_main": len(hit_main), "pending": list(TR.pending_reloads(M.root)),
                     "q": q["StartCalendarInterval"], "path_eq": q["EnvironmentVariables"]["PATH"] == inst["env"]["PATH"],
                     "env_eq": inst2["env"] == inst["env"]})
            go.write_text("x", encoding="utf-8")
            th.join(timeout=60)
            try:
                lt = json.loads(LA.last_path(M.root, main_lab).read_text(encoding="utf-8"))
            except (OSError, ValueError) as exc:       # lượt chưa xong / hỏng → phép kiểm dưới ĐỎ kèm chẩn đoán
                lp = LA.log_path(M.root, main_lab)
                lt = {"_err": f"{type(exc).__name__}: {exc}", "thread_alive": th.is_alive(),
                      "log": lp.read_text(encoding="utf-8", errors="replace")[-600:] if lp.exists() else ""}
            h.check("M4 lượt MAIN chạy trọn (không bị cắt), xong thì launch.py nạp lại plist MAIN mới (bootout + bootstrap "
                    "khi đã rảnh), hết danh sách chờ",
                    not th.is_alive() and lt.get("rc") == 0 and not lt.get("terminated") and spawned == [0]
                    and not TR.pending_reloads(M.root) and main_lab in fl.loaded, f"{lt} {spawned}")
            # -------------------------------------------------------------- M5 health launchd
            h0 = AU.health(M.root, runner=fl)
            fl.disabled = {main_lab}
            h1 = AU.health(M.root, runner=fl)
            fl.disabled = set()
            t1 = " | ".join(p_["text"] for p_ in h1["problems"])
            h.check("M5 health (nền từ installed.json): sạch; người dùng tắt ở Login Items → P1 'Allow in the Background' "
                    "kèm lệnh python3 … --apply",
                    h0["ok"] and not h0["problems"] and not h1["ok"] and "Allow in the Background" in t1
                    and "python3" in t1, f"{h0['problems']} | {t1}")
            # -------------------------------------------------------------- M6 Mac gỡ ASA rồi UAC
            clock.set(t0 + timedelta(hours=1))
            with MA.on():
                out = []
                rc = ARUN.cmd_uninstall(CODE, yes=True, reason="chuyển ASA khỏi máy Mac", now=t0 + timedelta(hours=1),
                                        runner=fl, platform="darwin", out=out.append)
                h.check("M6 Mac gỡ ASA → chỉ plist ASA của mình mất; plist UAC + plist app khác còn nguyên; khoá ASA nhả",
                        rc == 0 and not any(TR.plist_path(x).exists() for x in asa_labels)
                        and all(TR.plist_path(x).exists() for x in labels) and foreign.exists()
                        and _claim_doc(MA.root, "ASA").get("status") == "RELEASED", "\n".join(out))
            with M.on():
                UL.append(CODE, {"event": "STRUCT_CREATED", "campaign_id": "70777",
                                 "detail": __import__("uac_autopilot.fakes", fromlist=["x"]).struct_created_record(
                                     campaign_id="70777", purpose="thematic")},
                          key=__import__("uac_autopilot.fakes", fromlist=["x"]).FAKE_SECRET_KEYS["ledger"],
                          now=t0 + timedelta(hours=1, minutes=5))
                clock.set(t0 + timedelta(hours=1, minutes=10))
                su = _uac_session(M, UT.RunSlot.ADHOC, t0 + timedelta(hours=1, minutes=10))
                n1 = len(fl.calls)
                un = R.uninstall(su, yes=True, reason="chuyển UAC sang máy Windows", taskreg_runner=fl,
                                 platform="darwin")
                doc = _claim_doc(M.root, "GG")
                mir = [f for f in _branch_files(M.root) if f.startswith("mirror/GG/ZZ/")]
                h.check("M6 Mac gỡ UAC → bootout từng nhãn + xoá ĐÚNG plist của mình (app khác còn), xoá installed.json; "
                        "nhả khoá + đẩy bản sao sổ",
                        un["ok"] and un["released"] and sorted(un["removed"]) == sorted(un["tasks"])
                        and all(c[1] == "bootout" for c in fl.calls[n1:]) and not any(TR.plist_path(x).exists()
                                                                                      for x in labels)
                        and foreign.exists() and not TR.installed_path(M.root).exists()
                        and doc.get("status") == "RELEASED" and any(f.endswith(".jsonl") for f in mir),
                        json.dumps({k: un.get(k) for k in ("ok", "released", "removed", "task_errors")},
                                   ensure_ascii=False)[:500])
            # -------------------------------------------------------------- M7 Windows nhận lại + nhập sổ của Mac
            clock.set(t0 + timedelta(hours=2))
            with W.on():
                sw = _uac_session(W, UT.RunSlot.ADHOC, t0 + timedelta(hours=2))
                res = R.install(sw, yes=True, handle="ZzWin", mailbox="bot-w", register_loop=False,
                                taskreg_runner=W.runner, platform="win32", address_reader=addr_reader)
                lines = UL.read(CODE)
                h.check("M7 máy Windows install → nhận khoá, NHẬP sổ của máy Mac (IMPORT, STRUCT_CREATED 70777 còn), lịch "
                        "Task Scheduler (PowerShell giả), installed.json nền win32",
                        res["ok"] and (res.get("import") or {}).get("status") == "IMPORTED"
                        and any(str(x.get("campaign_id")) == "70777" for x in lines)
                        and "Register-ScheduledTask" in "\n".join(_ps_scripts(W.runner))
                        and (TR.load_installed(W.root)["entries"].get("GG:ZZ") or {}).get("platform") == "win32",
                        json.dumps({k: v for k, v in res.items() if k != "plan"}, ensure_ascii=False, default=str)[:600])
    finally:
        ARUN.CLAIMS_MOD, AW.CLAIMS_MOD = saved_mod


# ============================================================================================ trả lời bằng câu tự nhiên
class AsaBox:
    """run.send_mail GIẢ cho ASA ở kịch bản câu tự nhiên: ghi lại thư VÀ trả Message-ID + luồng như Gmail (bản giả của
    bộ selftest ASA chỉ trả lỗi|None) — câu trả lời của người mới ràng buộc được đúng thư bot (In-Reply-To)."""

    def __init__(self) -> None:
        self.sent: list[dict] = []

    def __call__(self, code: str, msg: Any, thread_id: Optional[str] = None) -> tuple:
        n = len(self.sent) + 1
        part = msg.get_body(preferencelist=("plain",)) if hasattr(msg, "get_body") else None
        mid = str(msg.get("Message-ID") or "") or f"<asa-nl-{n}@selftest.invalid>"
        tid = thread_id or f"thr-asa-nl-{n}"
        self.sent.append({"code": code, "subject": str(msg.get("Subject", "")), "to": str(msg.get("To", "")),
                          "cc": str(msg.get("Cc", "") or ""), "text": part.get_content() if part is not None else "",
                          "message_id": mid, "thread_id": tid})
        return None, {"id": f"gmail-asa-nl-{n}", "thread_id": tid, "message_id": mid, "source": "readback"}


def _addrs(header: str) -> set:
    from email.utils import getaddresses
    return {a.lower() for _, a in getaddresses([header or ""]) if a}


def _t_nl(h: H, world: World, clock: Clock) -> None:  # noqa: C901 — kịch bản dài, đọc từ trên xuống
    """L0–L12 (DESIGN2 N-g, 16/11/2026) trên remote tạm RIÊNG: máy X (UAC) và Q (ASA) giữ khoá THẬT; người vừa luôn Cc
    vừa duyệt toàn cục THẬT (config/autopilot_people.json, ≥ 2 địa chỉ) KICHHOAT bằng câu "đồng ý kích hoạt" từ địa chỉ
    THỨ HAI ngay trong luồng thư có mã; người duyệt trả lời thư đề xuất bằng câu: mơ hồ → hỏi lại đánh số, "bỏ cái 2",
    "ok chạy đi", "dừng hết". LLM GIẢ đếm lượt gọi (không bao giờ gọi `claude` thật): mọi câu phải hiểu bằng luật tất
    định — 0 lần gọi LLM."""
    import re
    import uuid
    from autopilot_core import nl_intent as NL
    from uac_autopilot import fakes as UF
    from uac_autopilot import run as R
    from uac_autopilot import types as UT
    from uac_autopilot._selftests import selftest_e2e as E

    handle, addrs, dirx, _ppl = _real_people()
    if not h.check("L0 dữ liệu thật: người duyệt toàn cục có ≥ 2 địa chỉ trong config/autopilot_people.json",
                   handle and len(addrs) >= 2, f"{handle!r} {len(addrs)} địa chỉ"):
        return
    tmp4 = world.tmp / "w_nl"
    tmp4.mkdir()
    w4 = World(tmp4)
    X = UacMachine(w4, "X", keys=True,
                   core_settings=UF.sample_core_settings(super_approvers=(handle,), always_cc=(handle,)),
                   people={"_doc": "bản chép config/autopilot_people.json thật", "directory": dirx})
    boxes = Boxes()
    addr_reader = lambda label: ADDR.get(label, f"{label}@example.test")   # noqa: E731
    t0 = E.NOW - timedelta(hours=4)

    def cycle(at: datetime, slot: Any = None, client: Any = None) -> tuple:
        """Một lượt UAC thật (cycle) trên máy X với LLM GIẢ; trả (phiên, kết quả, LLM giả, thư máy gửi trong lượt)."""
        s = _uac_session(X, slot or UT.RunSlot.POLL, at)
        fk = NL.FakeClassifier({})
        s.nl_classifier = fk
        if client is not None:
            R.open_write_client(s, opener=lambda pol: client)
        box = boxes("bot-x", R.always_cc_emails(s))
        n0 = len(box.sent)
        out = R.cycle(s, client=client, mailbox=box, selfcheck=_selfcheck_ok)
        return s, out, fk, box.sent[n0:]

    def text_of(rec: dict) -> str:
        return _body(rec)

    def evs(s: Any, ev: str) -> list[dict]:
        return [x for x in s.lines if x.get("event") == ev]

    with patched(R, GmailMailClient=boxes):
        clock.set(t0)
        with X.on():
            E._scenario(X.fr, E.AS_OF)
            s0 = _uac_session(X, UT.RunSlot.ADHOC, t0)
            res = R.install(s0, yes=True, handle="ZzOwner", mailbox="bot-x", register_loop=False,
                            taskreg_runner=X.runner, platform="win32", address_reader=addr_reader)
            h.check("L0 máy X install UAC --yes → giữ khoá (GG, ZZ)", res.get("ok") and (_claim_doc(X.root, "GG").get(
                "holder") or {}).get("machine_id") == MC.machine_id(X.root),
                json.dumps({k: v for k, v in res.items() if k != "plan"}, ensure_ascii=False, default=str)[:400])
            # ---------------------------------------------------------------- L1 KICHHOAT bằng câu, địa chỉ thứ hai
            t1 = t0 + timedelta(minutes=10)
            clock.set(t1)
            s1 = _uac_session(X, UT.RunSlot.ADHOC, t1)
            box = boxes("bot-x", R.always_cc_emails(s1))
            r0 = R.request_activation(s1, box)
            m1, m2 = (box.sent + [None, None])[:2]
            b2 = text_of(m2) if m2 else ""
            to2 = _addrs(str(m2["msg"]["To"] or "")) | _addrs(str(m2["msg"]["Cc"] or "")) if m2 else set()
            h.check("L1 máy giữ khoá chưa kích hoạt tự gửi thư 1/2 + 2/2; thư 2/2 dặn trả lời 'đồng ý' ngay trên thư, tới "
                    "ĐỦ mọi địa chỉ của người duyệt toàn cục",
                    s1.activation.status is UT.ActivationStatus.NOT_ACTIVATED and r0.get("sent") and m2 is not None
                    and "đồng ý" in b2 and set(addrs) <= to2, f"{s1.activation.status} {r0} {sorted(to2)}")
            if m1 is None or m2 is None:
                return
            box.add_reply(from_addr=addrs[1], text="đồng ý kích hoạt", thread_id=m1["threadId"],
                          in_reply_to=m1["message_id"], subject="Re: " + str(m1["msg"]["Subject"]),
                          received_at=t1 + timedelta(minutes=3))
            clock.set(t1 + timedelta(minutes=8))
            sa, _o, fk, sent = cycle(t1 + timedelta(minutes=8))
            h.check("L1 'đồng ý kích hoạt' trả lời thư 1/2 (thư đọc thay đổi, không có mã) → KHÔNG kích hoạt, máy chỉ dẫn "
                    "trả lời thư 2/2; 0 lần gọi LLM",
                    not evs(sa, "CONTROL_ACTIVATE") and not fk.calls
                    and any("CHƯA KÍCH HOẠT" in text_of(x) for x in sent), [text_of(x)[:160] for x in sent])
            box.add_reply(from_addr=addrs[1], text="đồng ý kích hoạt", thread_id=m2["threadId"],
                          in_reply_to=m2["message_id"], subject="Re: " + str(m2["msg"]["Subject"]),
                          received_at=t1 + timedelta(minutes=12))
            clock.set(t1 + timedelta(minutes=20))
            sk, _o, fk, sent = cycle(t1 + timedelta(minutes=20))
            act = evs(sk, "CONTROL_ACTIVATE")
            ap = (act[0].get("approval") or {}) if act else {}
            h.check("L1 người duyệt toàn cục 'đồng ý kích hoạt' từ địa chỉ THỨ HAI, NGAY TRÊN thư 2/2 → CONTROL_ACTIVATE "
                    "(by = người đó, via rules, mã ngầm), thư 'Đã hiểu … KÍCH HOẠT', 0 lần gọi LLM",
                    len(act) == 1 and ap.get("by") == handle and ap.get("via") == "rules" and ap.get("token_sha256")
                    and not fk.calls and any("KÍCH HOẠT" in text_of(x) for x in sent),
                    f"{json.dumps(act, ensure_ascii=False, default=str)[:300]} calls={fk.calls}")
            # ---------------------------------------------------------------- L2 MAIN: thư đề xuất 2 mục
            clock.set(E.NOW)
            client = E._client()
            R.claim_heartbeat(CODE)
            sm, out, fk, sent = cycle(E.NOW, UT.RunSlot.MAIN, client)
            pend = {x.proposal.campaign_id: x for x in out["analysis"].actions
                    if x.state is UT.ActionState.PENDING_APPROVAL}
            a1, a2 = pend.get("501"), pend.get("503")
            prop = [x for x in sent if str(x["msg"]["Subject"]).startswith("[UAC-DUYET]")]
            pb = text_of(prop[0]) if prop else ""
            h.check("L2 sau KICHHOAT bằng câu: ACTIVE, APPROVE; MAIN gửi thư [UAC-DUYET] 2 mục chờ duyệt ([1] camp 501, "
                    "[2] camp 503), thư dặn trả lời bằng câu tự nhiên",
                    sm.activation.status is UT.ActivationStatus.ACTIVE and sm.mode is UT.Mode.APPROVE and a1 and a2
                    and prop and "[1] " + a1.action_id in pb and "[2] " + a2.action_id in pb and "câu tự nhiên" in pb,
                    f"{sm.activation.status} {sm.mode} {sorted(pend)} {pb[:300]}")
            if not (a1 and a2 and prop):
                return
            pm = prop[0]

            def reply(text: str, at: datetime) -> None:
                boxes.by_label["bot-x"].add_reply(from_addr=E.LEAD2, text=text, thread_id=pm["threadId"],
                                                  in_reply_to=pm["message_id"], subject="Re: " + str(pm["msg"]["Subject"]),
                                                  received_at=at)
            # ---------------------------------------------------------------- L3 câu mơ hồ → hỏi lại
            reply("cái kia chắc ổn, xem thêm", E.NOW + timedelta(minutes=5))
            clock.set(E.NOW + timedelta(minutes=10))
            sq, _o, fk, sent = cycle(E.NOW + timedelta(minutes=10), client=client)
            ask = [x for x in sent if "Trả lời MỘT số" in text_of(x)]
            h.check("L3 'cái kia chắc ổn, xem thêm' → máy HỎI LẠI bằng lựa chọn đánh số (… KHÔNG LÀM GÌ) trong luồng thư "
                    "đề xuất, CHƯA LÀM GÌ, 0 lần gọi LLM",
                    ask and ask[0]["threadId"] == pm["threadId"] and "KHÔNG LÀM GÌ" in text_of(ask[0])
                    and not evs(sq, "APPROVED") and not evs(sq, "REJECTED") and not fk.calls
                    and not client.real_writes(), [text_of(x)[:200] for x in sent])
            # ---------------------------------------------------------------- L4 "bỏ cái 2"
            reply("bỏ cái 2", E.NOW + timedelta(minutes=15))
            clock.set(E.NOW + timedelta(minutes=20))
            sr, _o, fk, sent = cycle(E.NOW + timedelta(minutes=20), client=client)
            rj = [x.get("action_id") for x in evs(sr, "REJECTED")]
            ack = [x for x in sent if text_of(x).startswith("Đã hiểu:")]
            h.check("L4 'bỏ cái 2' → TỪ CHỐI đúng mục [2] (camp 503), không đụng [1]; thư 'Đã hiểu: TỪ CHỐI [2] — đã "
                    "làm: …'; 0 lần gọi LLM",
                    rj == [a2.action_id] and not evs(sr, "APPROVED") and not fk.calls and ack
                    and "TỪ CHỐI [2]" in text_of(ack[0]) and "— đã làm:" in text_of(ack[0]),
                    f"{rj} {[text_of(x)[:200] for x in sent]}")
            # ---------------------------------------------------------------- L5 "ok chạy đi"
            reply("ok chạy đi", E.NOW + timedelta(minutes=25))
            clock.set(E.NOW + timedelta(minutes=30))
            so, out5, fk, sent = cycle(E.NOW + timedelta(minutes=30), client=client)
            apl = [x for x in evs(so, "APPROVED") if x.get("action_id") == a1.action_id]
            r5 = {x.action_id: x for x in out5.get("results") or []}.get(a1.action_id)
            h.check("L5 'ok chạy đi' → DUYỆT mục còn chờ [1] (via rules, mã ngầm) → executor → writer GIẢ → EXECUTED, "
                    "đúng 1 lệnh ghi; [2] đã từ chối không bị duyệt lại; 0 lần gọi LLM",
                    apl and (apl[0].get("approval") or {}).get("via") == "rules" and r5 is not None
                    and r5.state is UT.ActionState.EXECUTED and len(client.real_writes()) == 1
                    and not [x for x in evs(so, "APPROVED") if x.get("action_id") == a2.action_id] and not fk.calls,
                    f"{[x.get('event') for x in so.lines[-10:]]} {r5.state.value if r5 else None} calls={fk.calls}")
            # ---------------------------------------------------------------- L6 "dừng hết"
            reply("dừng hết", E.NOW + timedelta(minutes=35))
            clock.set(E.NOW + timedelta(minutes=40))
            sd, _o, fk, sent = cycle(E.NOW + timedelta(minutes=40), client=client)
            h.check("L6 'dừng hết' → DỪNG sản phẩm (KILL) ngay, thư báo dừng dặn trả lời 'chạy lại' trên thư đó; 0 lần "
                    "gọi LLM", evs(sd, "KILL") and sd.ledger.kill.active and not fk.calls
                    and any("DỪNG" in text_of(x) and "'chạy lại'" in text_of(x) for x in sent),
                    f"{[x.get('event') for x in sd.lines[-6:]]} {[text_of(x)[:200] for x in sent]}")
    # ---------------------------------------------------------------------- ASA (máy Q, sổ khoá THẬT)
    from asa_autopilot import fakes as AF
    from asa_autopilot import model as AM
    from asa_autopilot import nlmail as NM
    from asa_autopilot import paths as AP
    from asa_autopilot import run as ARUN
    from asa_autopilot._selftests import selftest_e2e as AE
    from asa_autopilot.core import commands as AC
    from asa_autopilot.core import ledger as AL
    from asa_autopilot.fake_client import FakeAsaClient
    import asa_update as AW

    saved_mod = (ARUN.CLAIMS_MOD, AW.CLAIMS_MOD)
    ARUN.CLAIMS_MOD = AW.CLAIMS_MOD = None
    Q = AsaMachine(w4, "Q", keys=True, same_machine_as=None)
    Q.fr.write_core_settings(AF.sample_core_settings(approval_people={"super_approvers": [handle],
                                                                        "always_cc": [handle]}))
    Q.fr.write_json(Q.root / "config" / "autopilot_people.json",
                    {"_doc": "bản chép config/autopilot_people.json thật", "directory": dirx})
    qbox = AsaBox()
    ta = AE.NOW - timedelta(hours=3)
    keys = dict(AF.FAKE_SECRET_KEYS)

    def amail(text: str, *, frm: str, irt: Optional[str], thread: str, subject: str) -> Any:
        dom = frm.rsplit("@", 1)[-1]
        m = AC.InboundMail(from_addr=frm, subject=subject, text=text, headers={},
                           message_id=f"<{uuid.uuid4().hex}@t>", auth_results=f"mx.test; dkim=pass header.d={dom}")
        if irt:
            m.in_reply_to, m.references = irt, irt
        m.thread_id = thread
        return m

    def state(at: datetime) -> Any:
        return AL.derive_state(AL.read(AP.ledger_dir(CODE)), now=at)

    def cmds(at: datetime, verb: str) -> list[dict]:
        return [c for c in state(at).commands if c.get("verb") == verb]

    def nl_res(res: list[dict]) -> dict:
        return next((r for r in res if r.get("verb") == "NL"), {})
    try:
        with Q.on(), patched(ARUN, send_mail=qbox):
            AE._prep(Q.fr)
            clock.set(ta)
            out: list[str] = []
            rc = ARUN.cmd_install(CODE, yes=True, mailbox="bot-q", handle="ZzOwner", now=ta, runner=Q.runner,
                                  platform="win32", git_hooks=True, address_of=addr_reader, out=out.append)
            h.check("L7 máy Q install ASA --yes → giữ khoá (ASA, ZZ)",
                    rc == 0 and (_claim_doc(Q.root, "ASA").get("holder") or {}).get("machine_id")
                    == MC.machine_id(Q.root), "\n".join(out))
            ldir = AP.ledger_dir(CODE)
            client = FakeAsaClient.from_facts(ARUN.build_run(CODE, now=ta).facts)
            clock.set(ta + timedelta(minutes=5))
            ARUN.cycle(CODE, now=ta + timedelta(minutes=5), client=client, mails=[], sleep=AE._noop, worktree_ok=True,
                       pull=False, narrate=False)
            kh = [m for m in qbox.sent if re.search(rf"KICHHOAT {CODE} [A-Z2-7]{{10}}", m["text"])]
            km = kh[-1] if kh else None
            h.check("L7 lượt đầu (chưa kích hoạt): thư cấp mã KICHHOAT dặn trả lời 'đồng ý' ngay trên thư, tới ĐỦ mọi địa "
                    "chỉ của người duyệt toàn cục",
                    km is not None and "'đồng ý'" in km["text"] and set(addrs) <= _addrs(km["to"]) | _addrs(km["cc"]),
                    [(m["subject"], m["to"]) for m in qbox.sent])
            if km is None:
                return
            acts0 = len(state(ta + timedelta(minutes=10)).activations)
            fk = NL.FakeClassifier({})
            res = ARUN.process_commands(CODE, [amail("đồng ý kích hoạt", frm=addrs[1], irt=km["message_id"],
                                                     thread=km["thread_id"], subject="Re: " + km["subject"])],
                                        now=ta + timedelta(minutes=20), ledger_dir=ldir, keys=keys, fake=True,
                                        worktree_ok=True, sleep=AE._noop, classifier=fk, mailer=qbox)
            ka = cmds(ta + timedelta(minutes=20), "KICHHOAT")
            h.check("L8 ASA: người duyệt toàn cục 'đồng ý kích hoạt' từ địa chỉ THỨ HAI, NGAY TRÊN thư cấp mã → ACTIVATE "
                    "(mã ngầm của đúng lượt cấp, via rules), thư 'Đã hiểu … KÍCH HOẠT', 0 lần gọi LLM",
                    len(state(ta + timedelta(minutes=20)).activations) == acts0 + 1 and ka and ka[-1].get("ok")
                    and ka[-1].get("via") == "rules" and ka[-1].get("issue_id") and not fk.calls
                    and "KÍCH HOẠT" in (nl_res(res).get("reply_text") or ""), str(res)[:500])
            # ------------------------------------------------------------ thư đề xuất: [1] scale P1, [2] R2, [3] R1
            tb = AE.NOW
            clock.set(tb)
            exp = (tb + timedelta(hours=24)).isoformat(timespec="seconds")
            day = tb.strftime("%Y%m%d")
            p1, r1, r2 = f"AS-{CODE}-{day}-01", f"AS-{CODE}-{day}-9014", f"AS-{CODE}-{day}-9024"
            acts = [p1, f"AS-{CODE}-{day}-02"]
            scope1 = {"verb": "DUYET", "product": CODE, "proposal_id": p1, "actions": acts, "groups": [],
                      "ceiling_pct": 1.35, "tier": "LEADER", "expires_at": exp}

            def rscope(pid: str, mkt: str, idx: int) -> dict:
                return {"verb": "DUYET", "kind": "KPI_REVIEW", "product": CODE, "proposal_id": pid,
                        "review_id": f"AS-{CODE}-{day}-90{idx}", "market": mkt, "direction": "DOWN", "option": "A",
                        "kpi_control": 2.4, "kpi_now": 2.4, "month": tb.strftime("%Y-%m"), "tier": "LEADER",
                        "expires_at": exp, "kpi_new": 2.0}
            ARUN.append(ldir, keys, [AL.entry(AM.LedgerEvent.NOTIFIED, product=CODE, proposal_id=p1, scope=scope1,
                                              usd=120.0),
                                     AL.entry(AM.LedgerEvent.NOTIFIED, product=CODE, proposal_id=r1,
                                              scope=rscope(r1, "M1", 1), usd=0.0),
                                     AL.entry(AM.LedgerEvent.NOTIFIED, product=CODE, proposal_id=r2,
                                              scope=rscope(r2, "M2", 2), usd=0.0)], tb)
            items1 = NM.proposal_display_items({"proposal_id": p1, "ceiling_pct": 1.35, "tier": "LEADER"},
                                               auto_ceiling_pct=1.2)
            rv = [{"market": "M2", "direction": "DOWN", "proposals": [{"proposal_id": r2, "option": "A",
                                                                       "tier": "LEADER", "label_vi": "siết"}]},
                  {"market": "M1", "direction": "DOWN", "proposals": [{"proposal_id": r1, "option": "A",
                                                                       "tier": "LEADER", "label_vi": "siết"}]}]
            mixed = items1 + [dict(d, n=d["n"] + 1) for d in NM.review_display_items(rv)]
            bot1, bot2, thr = "<asa-nl-de-xuat-1@selftest.invalid>", "<asa-nl-de-xuat-2@selftest.invalid>", "thr-asa-dx"
            for mid, its, kind in ((bot1, items1, "PROPOSAL"), (bot2, mixed, "MIXED")):
                ARUN.record_mail(CODE, ledger_dir=ldir, keys=keys, now=tb, mail_kind=kind,
                                 sent={"message_id": mid, "thread_id": thr, "id": "gmail-" + mid[8:20]},
                                 expires_at=exp, display_items=its)
            subj = "Re: [ASA-DUYET] Synthetic ZZ đề xuất scale [0711]"

            def say(text: str, irt: str, at: datetime) -> tuple:
                fk_ = NL.FakeClassifier({})
                r = ARUN.process_commands(CODE, [amail(text, frm=AE.LEAD, irt=irt, thread=thr, subject=subj)], now=at,
                                          ledger_dir=ldir, keys=keys, fake=True, worktree_ok=True, sleep=AE._noop,
                                          classifier=fk_, mailer=qbox)
                return r, fk_

            def approved(pid: str, at: datetime) -> int:
                return len([ln for ln in AL.read(ldir) if ln.get("event") == "APPROVED" and ln.get("proposal_id") == pid])

            def rejected(pid: str, at: datetime) -> bool:
                return any(c.get("verb") == "TUCHOI" and c.get("proposal_id") == pid and c.get("ok")
                           for c in state(at).commands)
            # ------------------------------------------------------------ L9 mơ hồ → hỏi lại
            res, fk = say("cái kia chắc ổn, xem thêm", bot2, tb + timedelta(minutes=5))
            nl = nl_res(res)
            h.check("L9 ASA 'cái kia chắc ổn, xem thêm' → HỎI LẠI 'Trả lời MỘT số … KHÔNG LÀM GÌ', CHƯA LÀM GÌ, 0 lần "
                    "gọi LLM", nl.get("needs_confirm") and "Trả lời MỘT số" in (nl.get("reply_text") or "")
                    and not approved(p1, tb) and not rejected(r2, tb + timedelta(minutes=5)) and not fk.calls,
                    str(nl)[:400])
            # ------------------------------------------------------------ L10 "bỏ cái 2"
            res, fk = say("bỏ cái 2", bot2, tb + timedelta(minutes=10))
            at = tb + timedelta(minutes=10)
            h.check("L10 ASA 'bỏ cái 2' (thư lẫn 3 mục) → TỪ CHỐI đúng mục [2] (phương án M2), không đụng [1] / [3]; "
                    "0 lần gọi LLM", rejected(r2, at) and not rejected(r1, at) and not rejected(p1, at)
                    and not approved(p1, at) and not fk.calls, str(res)[:400])
            # ------------------------------------------------------------ L11 "ok chạy đi"
            res, fk = say("ok chạy đi", bot1, tb + timedelta(minutes=15))
            at = tb + timedelta(minutes=15)
            ap = [c for c in state(at).commands if c.get("verb") == "DUYET" and c.get("proposal_id") == p1]
            h.check("L11 ASA 'ok chạy đi' trên thư đề xuất scale → DUYỆT [1] (mọi lệnh của đề xuất, via rules, mã ngầm); "
                    "0 lần gọi LLM", approved(p1, at) == len(acts) and ap and ap[-1].get("via") == "rules"
                    and not fk.calls, str(res)[:400])
            # ------------------------------------------------------------ L12 "dừng hết"
            res, fk = say("dừng hết", bot1, tb + timedelta(minutes=20))
            h.check("L12 ASA 'dừng hết' → DỪNG sản phẩm ngay (KILL), thư báo lại dặn trả lời 'chạy lại'; 0 lần gọi LLM",
                    state(tb + timedelta(minutes=20)).killed and not fk.calls
                    and "'chạy lại'" in (nl_res(res).get("reply_text") or ""), str(res)[:400])
    finally:
        ARUN.CLAIMS_MOD, AW.CLAIMS_MOD = saved_mod


# ============================================================================================ main
def main() -> int:
    h = H()
    os.environ["AUTOPILOT_NL_NO_CLAUDE"] = "1"     # lưới an toàn: không bao giờ gọi `claude` thật (nl_intent)
    # Giờ task không phụ thuộc múi giờ của máy chạy thử: gốc giả của ASA khai schedule_tz UTC, taskreg đổi giờ lịch sang
    # giờ máy (E2E-REAL-4) — kịch bản này kiểm GIỜ trong lịch nên giữ nguyên giờ như sổ lịch.
    TR.TZ_DELTA_OVERRIDE = 0
    tmp = Path(tempfile.mkdtemp(prefix="ap_two_machines_"))
    try:
        from uac_autopilot import fakes as UF
        world = World(tmp)
        with UF.no_network(), Clock() as clock:
            for name, fn in (("GG (UAC)", _t_gg), ("ASA", _t_asa), ("máy mới + dữ liệu thật", _t_new_machine),
                             ("máy Mac (darwin giả lập)", _t_mac), ("trả lời bằng câu tự nhiên", _t_nl)):
                try:
                    fn(h, world, clock)
                except Exception as exc:  # noqa: BLE001
                    h.check(f"{name}: kịch bản chạy hết", False,
                            f"{type(exc).__name__}: {exc}\n{traceback.format_exc(limit=6)}")
    finally:
        _rmtree(tmp)
    total = h.ok + len(h.bad)
    print(f"[two-machines] selftest: {h.ok}/{total} " + ("ĐẠT" if not h.bad else "— ĐỎ"))
    return 0 if not h.bad and total else 1


if __name__ == "__main__":
    sys.exit(main())
