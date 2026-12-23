#!/usr/bin/env python3
"""launch — bộ khởi chạy MỘT lượt lịch Autopilot trên macOS (M-b, 16/11/2026).

launchd không có `-ExecutionTimeLimit` / `-MultipleInstances IgnoreNew` như Task Scheduler, nên plist do taskreg dựng
gọi file này thay vì gọi thẳng engine:
    <python> scripts/autopilot_core/launch.py --label <nhãn> --root <gốc repo> --timeout 7200 -- <python> <script> <đối số…>
- Không chạy chồng: khoá file theo job `.autopilot-runtime/locks/<nhãn>.lock` (runner.exclusive_lock, không chờ) — bận
  → ghi log "bỏ: lượt trước đang chạy", thoát 0 (như IgnoreNew). taskreg cũng nhìn khoá này để KHÔNG bootout job đang
  chạy (H5 — bootout giết job).
- Trần thời gian: tiến trình con chạy trong NHÓM tiến trình riêng (start_new_session); quá --timeout → SIGTERM cả nhóm,
  chờ GRACE_S, rồi SIGKILL (như ExecutionTimeLimit 2h). launchd gửi SIGTERM (bootout / đăng xuất / tắt máy) → chuyển
  xuống cả nhóm con, quá GRACE_S → SIGKILL (plist ExitTimeOut > GRACE_S).
- Máy không ngủ giữa lượt: `/usr/bin/caffeinate -i -w <pid của con>` chạy SONG SONG (nếu có) — không bọc lệnh của con
  nên mã thoát / lỗi "không chạy được" (127 + last.json `error`) là của chính con (MAC-REAL-4).
- Chạy BÙ (MAC-REAL-7, `--slots HH:MM[/thứ launchd],…` — plist có RunAtLoad): đúng giờ lịch (±SLOT_TOL_MIN phút) → chạy
  như cũ; lúc NẠP lịch (đăng nhập sau khi tắt máy, cài, nạp lại) → chỉ chạy khi một mốc HÔM NAY đã qua mà chưa có lượt
  nào bắt đầu / kết thúc từ mốc đó (last.json); chưa từng chạy (lần cài đầu) / chưa tới mốc nào → thoát 0, không chạy.
- Log: `.autopilot-runtime/logs/<nhãn>.log` (xoay vòng LOG_MAX × LOG_KEEP) + `<nhãn>.last.json`
  {label, start, end, seconds, rc, timed_out, terminated, cmd}.
- Lượt xong mà nhãn đang chờ NẠP LẠI (install / autoupdate ghi plist mới trong lúc job chạy — taskreg.pending_reloads)
  → nhả khoá rồi tách tiến trình `launch.py --reload <nhãn>` (phiên riêng — launchd không giết theo nhóm của job) và
  thoát; tiến trình đó chờ lượt này kết thúc hẳn rồi bootout + bootstrap plist mới (taskreg.reload_pending).
Không import engine; không mạng; chỉ ghi trong .autopilot-runtime/. Windows không dùng file này (conhost --headless).

    python3 scripts/autopilot_core/launch.py --reload <nhãn> --root <gốc> [--after-pid PID]
    python3 scripts/autopilot_core/launch.py --selftest
"""
from __future__ import annotations

import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Callable, Optional

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from autopilot_core import runner as _RN  # noqa: E402
    from autopilot_core import taskreg as _TR  # noqa: E402
else:
    from . import runner as _RN
    from . import taskreg as _TR

REPO = Path(__file__).resolve().parents[2]
LOG_MAX = 1_000_000
LOG_KEEP = 3
GRACE_S = 30.0
TIMEOUT_RC = 124
CAFFEINATE = "/usr/bin/caffeinate"
RELOAD_WAIT_S = 120.0
POLL_S = 1.0
SLOT_TOL_MIN = 3             # launchd bắn lệch vài giây → mốc trong ±3 phút = chạy đúng giờ lịch


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def log_path(root: Path, label: str) -> Path:
    return Path(root).joinpath(*_TR.LOGS_REL, f"{label}.log")


def last_path(root: Path, label: str) -> Path:
    return Path(root).joinpath(*_TR.LOGS_REL, f"{label}.last.json")


def rotate(p: Path, *, max_bytes: int = LOG_MAX, keep: int = LOG_KEEP) -> None:
    """<nhãn>.log quá max_bytes → .log.1 (cũ dần tới .log.<keep>, bản cũ hơn bị bỏ)."""
    try:
        if not p.exists() or p.stat().st_size <= max_bytes:
            return
        for i in range(keep - 1, 0, -1):
            src = p.with_name(f"{p.name}.{i}")
            if src.exists():
                os.replace(src, p.with_name(f"{p.name}.{i + 1}"))
        os.replace(p, p.with_name(f"{p.name}.1"))
    except OSError:
        pass


def _log(p: Path, text: str) -> None:
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        with open(p, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(f"[launch {_now()}] {text}\n")
    except OSError:
        pass


def _signal_group(proc: Any, sig: int) -> None:
    """Gửi tín hiệu tới CẢ NHÓM tiến trình của con (git, claude… cháu chắt cũng nhận). Windows (selftest): terminate/kill."""
    try:
        if hasattr(os, "killpg"):
            os.killpg(proc.pid, sig)
        elif sig == getattr(signal, "SIGKILL", None):
            proc.kill()
        else:
            proc.terminate()
    except (ProcessLookupError, PermissionError, OSError):
        pass


def _write_last(root: Path, label: str, data: dict) -> None:
    p = last_path(root, label)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=p.name + ".", suffix=".tmp", dir=str(p.parent))
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        os.replace(tmp, p)
    except OSError:
        pass


def _short_cmd(argv: list[str]) -> list[str]:
    """Lệnh rút gọn cho last.json: tên script + đối số (không đường dẫn tuyệt đối của python)."""
    out = [Path(a).name if i < 2 and ("/" in a or "\\" in a) else a for i, a in enumerate(argv)]
    return out[:12]


def _runnable(argv: list[str], cwd: Path) -> str:
    """"" = chạy được; khác → lý do (file chạy không có / không có quyền chạy). Kiểm TRƯỚC khi chạy để lỗi luôn là mã 127
    + last.json `error` (không phụ thuộc trình bọc — MAC-REAL-4)."""
    if not argv:
        return "lệnh rỗng"
    exe = str(argv[0])
    if os.sep in exe or "/" in exe:
        path = exe if os.path.isabs(exe) else os.path.join(str(cwd), exe)
        if not os.path.isfile(path):
            return f"FileNotFoundError: không có {exe}"
        if os.name == "posix" and not os.access(path, os.X_OK):
            return f"PermissionError: {exe} không có quyền chạy"
        return ""
    return "" if shutil.which(exe) else f"FileNotFoundError: không tìm thấy lệnh {exe} trên PATH"


def _caffeinate(caffeinate: Optional[str], pid: int, popen: Callable[..., Any]) -> Any:
    """`caffeinate -i -w <pid>` SONG SONG với con: giữ máy không ngủ tới khi con thoát (không bọc lệnh của con)."""
    if not caffeinate or not os.path.exists(caffeinate):
        return None
    try:
        return popen([caffeinate, "-i", "-w", str(pid)], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL)
    except OSError:
        return None


def _reap(proc: Any) -> None:
    if proc is None:
        return
    try:
        proc.wait(timeout=5)
    except Exception:  # noqa: BLE001 — caffeinate không tự thoát → dừng nó, không để mồ côi
        try:
            proc.kill()
            proc.wait(timeout=5)
        except Exception:  # noqa: BLE001
            pass


def _run_locked(label: str, argv: list[str], *, root: Path, timeout: float, grace: float,
                caffeinate: Optional[str], popen: Callable[..., Any]) -> int:
    lp = log_path(root, label)
    lp.parent.mkdir(parents=True, exist_ok=True)
    rotate(lp)
    t0 = time.monotonic()
    start = _now()
    cmd = list(argv)
    state: dict[str, Any] = {"term_at": None, "terminated": False}
    with open(lp, "ab") as fh:
        fh.write(f"[launch {start}] BẮT ĐẦU {label}: {' '.join(_short_cmd(list(argv)))}\n".encode("utf-8"))
        fh.flush()
        kw: dict[str, Any] = {"start_new_session": True} if os.name == "posix" else {}
        why = _runnable(cmd, Path(root))
        try:
            if why:
                raise FileNotFoundError(why)
            proc = popen(cmd, cwd=str(root), stdout=fh, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, **kw)
        except OSError as e:
            err = why or f"{type(e).__name__}: {e}"
            fh.write(f"[launch {_now()}] KHÔNG CHẠY ĐƯỢC: {err}\n".encode("utf-8"))
            _write_last(root, label, {"label": label, "start": start, "end": _now(), "seconds": 0, "rc": 127,
                                      "timed_out": False, "terminated": False, "cmd": _short_cmd(list(argv)),
                                      "error": err[:300]})
            return 127
        caf = _caffeinate(caffeinate, int(getattr(proc, "pid", 0) or 0), popen)

        def on_term(signum: int, _frame: Any) -> None:     # launchd: bootout / đăng xuất / tắt máy
            state["terminated"] = True
            if state["term_at"] is None:
                state["term_at"] = time.monotonic()
            _signal_group(proc, signal.SIGTERM)
        old_term = None
        try:
            old_term = signal.signal(signal.SIGTERM, on_term)
        except (ValueError, OSError):           # không ở luồng chính (selftest) — bỏ chuyển tiếp
            old_term = None
        timed_out = False
        rc: Optional[int] = None
        try:
            while rc is None:
                try:
                    rc = proc.wait(timeout=POLL_S)
                except subprocess.TimeoutExpired:
                    now = time.monotonic()
                    if state["term_at"] is not None and now - state["term_at"] > grace:
                        _signal_group(proc, getattr(signal, "SIGKILL", signal.SIGTERM))
                    elif not timed_out and now - t0 >= timeout:
                        timed_out = True
                        state["term_at"] = now
                        fh.write(f"[launch {_now()}] QUÁ TRẦN {timeout:g}s — SIGTERM cả nhóm tiến trình\n"
                                 .encode("utf-8"))
                        fh.flush()
                        _signal_group(proc, signal.SIGTERM)
        finally:
            if old_term is not None:
                try:
                    signal.signal(signal.SIGTERM, old_term)
                except (ValueError, OSError):
                    pass
        _reap(caf)
        secs = round(time.monotonic() - t0, 1)
        out_rc = TIMEOUT_RC if timed_out else int(rc)
        tail = (" (QUÁ TRẦN — đã dừng)" if timed_out else "") + (" (bị dừng từ ngoài)" if state["terminated"] else "")
        fh.write(f"[launch {_now()}] KẾT THÚC {label}: mã {rc} sau {secs}s{tail}\n".encode("utf-8"))
    _write_last(root, label, {"label": label, "start": start, "end": _now(), "seconds": secs, "rc": out_rc,
                              "timed_out": timed_out, "terminated": bool(state["terminated"]),
                              "cmd": _short_cmd(list(argv))})
    return out_rc


def _default_spawn(argv: list[str], log: Path) -> None:
    kw: dict[str, Any] = {"start_new_session": True} if os.name == "posix" else {}
    with open(log, "ab") as fh:
        subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=fh, stderr=subprocess.STDOUT, close_fds=True, **kw)


def run_job(label: str, argv: list[str], *, root: Path, timeout: float = _TR.LAUNCH_TIMEOUT_S, grace: float = GRACE_S,
            caffeinate: Optional[str] = CAFFEINATE, popen: Callable[..., Any] = subprocess.Popen,
            spawn: Callable[[list[str], Path], Any] = _default_spawn, platform: Optional[str] = None) -> int:
    """Chạy một lượt dưới khoá job. → mã thoát của lượt (0 khi bỏ vì đang chạy; TIMEOUT_RC khi quá trần)."""
    root = Path(root)
    lp = log_path(root, label)
    try:
        with _RN.exclusive_lock(_TR.job_lock_path(root, label), timeout=0):
            rc = _run_locked(label, argv, root=root, timeout=float(timeout), grace=float(grace),
                             caffeinate=caffeinate if (platform or sys.platform) == "darwin" else None, popen=popen)
    except _RN.LockTimeout:
        _log(lp, f"bỏ: lượt trước của {label} vẫn đang chạy (không chạy chồng)")
        return 0
    # khoá đã nhả — nhãn chờ nạp lại plist mới (H5) → tách tiến trình nạp lại, lượt này thoát ngay
    if label in _TR.pending_reloads(root):
        cmd = [sys.executable, str(Path(__file__).resolve()), "--reload", label, "--root", str(root),
               "--after-pid", str(os.getpid())]
        try:
            spawn(cmd, lp)
            _log(lp, f"{label}: lịch mới chờ nạp lại — đã tách tiến trình nạp lại (sau khi lượt này thoát)")
        except Exception as e:  # noqa: BLE001
            _log(lp, f"{label}: không tách được tiến trình nạp lại ({type(e).__name__}: {e}) — chạy "
                     f"`{_TR.py_cmd()} scripts/autopilot_core/autoupdate.py --apply`")
    return rc


def _pid_alive(pid: int) -> bool:
    if pid <= 0 or os.name != "posix":       # Windows: os.kill(pid, 0) GIẾT tiến trình — không dùng
        return False
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False
    return True


def reload_after(label: str, *, root: Path, after_pid: int = 0, wait_s: float = RELOAD_WAIT_S,
                 runner: Any = None) -> int:
    """Chờ lượt (pid) kết thúc hẳn rồi nạp lại plist mới của nhãn (taskreg.reload_pending). → 0 ok / 1 lỗi."""
    root = Path(root)
    deadline = time.monotonic() + max(0.0, float(wait_s))
    while after_pid and _pid_alive(int(after_pid)) and time.monotonic() < deadline:
        time.sleep(0.5)
    time.sleep(0.5 if after_pid and os.name == "posix" else 0.0)
    res = _TR.reload_pending(root, runner=runner, labels=[label])
    lp = log_path(root, label)
    if res.done:
        _log(lp, f"{label}: đã nạp lại lịch mới vào launchd")
    elif res.errors:
        _log(lp, f"{label}: nạp lại LỖI: {'; '.join(res.errors)[:300]} — chạy "
                 f"`{_TR.py_cmd()} scripts/autopilot_core/autoupdate.py --apply`")
    return 0 if res.ok else 1


# ============================================================================================ chạy bù (MAC-REAL-7)
def parse_slots(text: str) -> list[tuple[int, int, Optional[int]]]:
    """"10:00,10:20/1" → [(10, 0, None), (10, 20, 1)] — giờ máy; thứ theo launchd (CN=0, T2=1 … T7=6). Sai dạng → bỏ."""
    out = []
    for part in str(text or "").split(","):
        part = part.strip()
        if not part:
            continue
        hm, _, wd = part.partition("/")
        try:
            h, m = (int(x) for x in hm.split(":"))
            w = int(wd) if wd.strip() else None
        except ValueError:
            continue
        if 0 <= h < 24 and 0 <= m < 60 and (w is None or 0 <= w <= 7):
            out.append((h, m, None if w is None else w % 7))
    return out


def _parse_utc(s: Any) -> Optional[datetime]:
    try:
        return datetime.strptime(str(s), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        return None


def catchup_decision(slots: list[tuple[int, int, Optional[int]]], now: datetime,
                     last: Optional[dict]) -> tuple[bool, str]:
    """(chạy?, lý do). `now` có múi giờ (giờ máy). Đúng giờ lịch (±SLOT_TOL_MIN) → chạy. Không thì đây là lúc NẠP lịch
    (RunAtLoad): chạy BÙ chỉ khi một mốc HÔM NAY đã qua mà lượt gần nhất (bắt đầu hay kết thúc) đều trước mốc đó; chưa
    từng chạy (last.json không có — lần cài đầu) / chưa tới mốc nào hôm nay → không chạy."""
    if not slots:
        return True, "không có danh sách mốc — chạy như cũ"
    lwd = (now.isoweekday()) % 7                      # launchd: CN=0, T2=1 … T7=6
    tol = timedelta(minutes=SLOT_TOL_MIN)
    today = [now.replace(hour=h, minute=m, second=0, microsecond=0) for h, m, w in slots if w is None or w == lwd]
    lt = last if isinstance(last, dict) else {}
    start, end = _parse_utc(lt.get("start")), _parse_utc(lt.get("end"))
    near = [t for t in today if abs(now - t) <= tol]
    if near:
        slot = max(near)
        if start is not None and start >= slot - tol:
            # vừa chạy cho chính mốc này (nạp lại lịch ngay sau lượt — --reload / autoupdate sau pull) → không chạy lại
            return False, f"mốc {slot:%H:%M} vừa có lượt chạy — không chạy lại"
        return True, "đúng giờ lịch"
    past = [t for t in today if t < now]
    if not past:
        return False, "nạp lịch: chưa tới mốc nào hôm nay — không chạy bù"
    latest = max(past)
    if not lt:
        return False, "nạp lịch: job chưa từng chạy (lần cài đầu) — không chạy bù, chờ mốc kế"
    seen = [d for d in (start, end) if d is not None]
    if seen and max(seen) >= latest - tol:
        return False, f"nạp lịch: mốc {latest:%H:%M} hôm nay đã có lượt chạy — không chạy bù"
    return True, f"nạp lịch: CHẠY BÙ mốc {latest:%H:%M} hôm nay bị lỡ (máy tắt / đăng xuất lúc đó)"


def _read_last(root: Path, label: str) -> Optional[dict]:
    try:
        d = json.loads(last_path(root, label).read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else None
    except (OSError, ValueError):
        return None


# ============================================================================================ CLI
def _arg(argv: list[str], name: str, default: Optional[str] = None) -> Optional[str]:
    if name in argv:
        i = argv.index(name)
        return argv[i + 1] if i + 1 < len(argv) else default
    return default


def main(argv: Optional[list[str]] = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if "--selftest" in argv[:1] or (argv and "--" not in argv and "--selftest" in argv):
        return selftest()
    head, cmd = (argv[:argv.index("--")], argv[argv.index("--") + 1:]) if "--" in argv else (argv, [])
    root = Path(_arg(head, "--root") or REPO)
    if "--reload" in head:
        return reload_after(str(_arg(head, "--reload") or ""), root=root, after_pid=int(_arg(head, "--after-pid") or 0))
    label = _arg(head, "--label")
    if not label or not cmd:
        print(__doc__)
        return 2
    if "--slots" in head:
        go, why = catchup_decision(parse_slots(_arg(head, "--slots") or ""), datetime.now().astimezone(),
                                   _read_last(root, label))
        if not go:
            _log(log_path(root, label), f"{label}: {why}")
            return 0
        if why != "đúng giờ lịch":
            _log(log_path(root, label), f"{label}: {why}")
    return run_job(label, cmd, root=root, timeout=float(_arg(head, "--timeout") or _TR.LAUNCH_TIMEOUT_S))


# ============================================================================================ selftest
def _logtxt(root: Path, label: str) -> str:
    return log_path(root, label).read_text(encoding="utf-8", errors="replace")


def selftest() -> int:  # noqa: C901
    ok, bad = 0, []

    def check(lab: str, cond: Any, detail: str = "") -> None:
        nonlocal ok
        if cond:
            ok += 1
        else:
            bad.append(lab)
            print(f"  FAIL {lab}" + (f" — {detail}" if detail else ""))

    py = sys.executable
    with tempfile.TemporaryDirectory() as tmp, _TR.darwin_sandbox(Path(tmp) / "LaunchAgents"):
        root = Path(tmp) / "repo"
        root.mkdir()
        lab = f"{_TR.LAUNCHD_PREFIX}.gg.zz.poll"
        mk = root / "ran.txt"
        rc = run_job(lab, [py, "-c", f"import sys; open(r'{mk}', 'a').write('x'); print('xin chao'); sys.exit(0)"],
                     root=root, timeout=60)
        lt = json.loads(last_path(root, lab).read_text(encoding="utf-8"))
        txt = _logtxt(root, lab)
        check("chạy một lượt: mã 0, ghi stdout của con vào .autopilot-runtime/logs/<nhãn>.log + last.json",
              rc == 0 and mk.read_text() == "x" and "xin chao" in txt and "BẮT ĐẦU" in txt and "KẾT THÚC" in txt
              and lt["rc"] == 0 and lt["timed_out"] is False and lt["label"] == lab, txt[-300:])
        rc3 = run_job(lab, [py, "-c", "import sys; sys.exit(3)"], root=root, timeout=60)
        check("mã thoát của lượt giữ nguyên (last.json rc=3)", rc3 == 3
              and json.loads(last_path(root, lab).read_text(encoding="utf-8"))["rc"] == 3)
        t0 = time.monotonic()
        rct = run_job(lab, [py, "-c", "import time; time.sleep(60)"], root=root, timeout=1.5, grace=2)
        el = time.monotonic() - t0
        lt = json.loads(last_path(root, lab).read_text(encoding="utf-8"))
        check("trần thời gian (như ExecutionTimeLimit 2h): quá trần → dừng cả nhóm tiến trình, mã 124, last.json "
              "timed_out", rct == TIMEOUT_RC and lt["timed_out"] is True and el < 20
              and "QUÁ TRẦN" in _logtxt(root, lab), f"{rct} {el:.1f}s {lt}")
        mk2 = root / "chong.txt"
        with _RN.exclusive_lock(_TR.job_lock_path(root, lab), timeout=1):
            rcb = run_job(lab, [py, "-c", f"open(r'{mk2}', 'w').write('x')"], root=root, timeout=60)
        check("không chạy chồng (như IgnoreNew): lượt trước còn giữ khoá job → bỏ, mã 0, con KHÔNG chạy, log ghi 'bỏ'",
              rcb == 0 and not mk2.exists() and "bỏ: lượt trước" in _logtxt(root, lab))
        for plat_ in ("win32", "darwin"):
            rcn = run_job(lab, [str(root / "khong-co.exe")], root=root, timeout=60, caffeinate=py, platform=plat_)
            check(f"lệnh không chạy được → mã 127 + last.json có lỗi (không ném) — {plat_} (Mac: caffeinate KHÔNG che "
                  "lỗi, MAC-REAL-4)", rcn == 127 and "error" in json.loads(last_path(root, lab).read_text(encoding="utf-8")))
        seen: list[list[str]] = []
        pids: list[int] = []

        def popen_rec(cmd: list[str], **kw: Any) -> Any:
            seen.append(list(cmd))
            if cmd[:3] == [py, "-i", "-w"]:              # caffeinate giả: chờ con thoát như caffeinate -w thật
                return subprocess.Popen([py, "-c", "import time; time.sleep(0.2)"], **kw)
            p_ = subprocess.Popen(cmd, **kw)
            pids.append(p_.pid)
            return p_
        rcc = run_job(lab, [py, "-c", "import sys; sys.exit(3)"], root=root, timeout=60, caffeinate=py, popen=popen_rec,
                      platform="darwin")
        check("macOS: `caffeinate -i -w <pid con>` chạy song song (máy không ngủ giữa lượt), lệnh của con KHÔNG bị bọc, "
              "mã thoát của con giữ nguyên (3)", rcc == 3 and len(seen) == 2 and seen[0][:2] == [py, "-c"]
              and seen[1][:3] == [py, "-i", "-w"] and pids and seen[1][3] == str(pids[0])
              and json.loads(last_path(root, lab).read_text(encoding="utf-8"))["rc"] == 3, str(seen))
        # ---- MAC-REAL-7: chạy bù lúc nạp lịch (RunAtLoad)
        tz7 = timezone(timedelta(hours=7))
        sl = parse_slots("10:00,10:20,11:00")
        mon = datetime(2026, 11, 16, 11, 30, tzinfo=tz7)          # thứ Hai
        last_y = {"start": "2026-11-15T04:00:00Z", "end": "2026-11-15T04:10:00Z"}      # hôm qua 11:00 giờ máy
        last_t = {"start": "2026-11-16T04:00:05Z", "end": "2026-11-16T04:05:00Z"}      # hôm nay 11:00:05 giờ máy
        check("chạy bù: mở máy 11:30, mốc 11:00 hôm nay lỡ (lượt gần nhất hôm qua) → CHẠY BÙ",
              catchup_decision(sl, mon, last_y)[0] is True, catchup_decision(sl, mon, last_y)[1])
        check("chạy bù: mốc 11:00 đã có lượt → không chạy lại", catchup_decision(sl, mon, last_t)[0] is False)
        check("chạy bù: lần cài đầu (chưa có last.json) → không chạy", catchup_decision(sl, mon, None)[0] is False)
        check("chạy bù: 09:00 chưa tới mốc nào → không chạy",
              catchup_decision(sl, mon.replace(hour=9, minute=0), last_y)[0] is False)
        last_10 = {"start": "2026-11-16T03:00:01Z", "end": "2026-11-16T03:18:00Z"}     # lượt 10:00 chạy tới 10:18
        check("đúng giờ lịch (launchd bắn sớm vài giây) → chạy dù lượt mốc trước vừa xong",
              catchup_decision(sl, mon.replace(hour=10, minute=19, second=58), last_10)[0] is True)
        check("nạp lại lịch NGAY sau lượt của chính mốc đó (--reload / pull lúc 10:01) → KHÔNG chạy lại",
              catchup_decision(sl, mon.replace(hour=10, minute=1), {"start": "2026-11-16T03:00:02Z",
                                                                   "end": "2026-11-16T03:00:50Z"})[0] is False)
        check("đúng giờ lịch lần đầu sau khi cài (chưa có last.json) → chạy",
              catchup_decision(sl, mon.replace(hour=10, minute=0, second=1), None)[0] is True)
        wk = parse_slots("15:30/4")                                 # thứ Năm (launchd 4)
        check("job tuần: mốc chỉ tính đúng thứ (thứ Hai không chạy bù mốc thứ Năm)",
              catchup_decision(wk, mon.replace(hour=16), last_y)[0] is False
              and catchup_decision(wk, datetime(2026, 11, 19, 16, 0, tzinfo=tz7), last_y)[0] is True)
        mk3 = root / "bu.txt"
        lab2 = lab + ".bu"
        rc_skip = main(["--label", lab2, "--root", str(root), "--slots", "00:00", "--", py, "-c",
                        f"open(r'{mk3}', 'w').write('x')"])
        check("CLI --slots: nạp lịch lần đầu (chưa có last.json) → thoát 0, KHÔNG chạy con, log ghi lý do",
              rc_skip == 0 and not mk3.exists() and "không chạy bù" in _logtxt(root, lab2), _logtxt(root, lab2)[-200:])
        lp = log_path(root, lab)
        lp.write_bytes(b"x" * (LOG_MAX + 10))
        run_job(lab, [py, "-c", "pass"], root=root, timeout=60)
        check("log xoay vòng: quá LOG_MAX → <nhãn>.log.1, log mới nhỏ", lp.with_name(lp.name + ".1").exists()
              and lp.stat().st_size < LOG_MAX)
        # ---- H5: nhãn chờ nạp lại → lượt xong nhả khoá rồi tách tiến trình --reload
        fl = _TR.FakeLaunchctl()
        spec = _TR.TaskSpec(name="UAC Autopilot ZZ POLL", execute=py, arguments=("x.py",), workdir=str(root),
                            times=("10:30",), job="POLL")
        _TR._mark_pending(root, lab, _TR.plist_path(lab))
        _TR._write_plist(_TR.plist_path(lab), __import__("plistlib").dumps(_TR.plist_for(
            spec, env=_TR.launchd_env(py), root=root)))
        spawned: list[list[str]] = []
        lock_free_at_spawn: list[bool] = []

        def spawn_rec(cmd: list[str], _log: Path) -> None:
            spawned.append(cmd)
            lock_free_at_spawn.append(not _TR.job_running(root, lab))
        run_job(lab, [py, "-c", "pass"], root=root, timeout=60, spawn=spawn_rec)
        check("H5: lượt xong + nhãn chờ nạp lại → NHẢ khoá job rồi tách `launch.py --reload <nhãn> --after-pid`",
              len(spawned) == 1 and "--reload" in spawned[0] and lab in spawned[0] and "--after-pid" in spawned[0]
              and lock_free_at_spawn == [True], str(spawned))
        rr = reload_after(lab, root=root, after_pid=0, runner=fl)
        check("--reload: bootout + bootstrap plist mới, xoá khỏi danh sách chờ", rr == 0
              and [c[1] for c in fl.calls] == ["bootout", "bootstrap"] and not _TR.pending_reloads(root)
              and lab in fl.loaded)
        spawned.clear()
        run_job(lab, [py, "-c", "pass"], root=root, timeout=60, spawn=spawn_rec)
        check("không còn chờ nạp lại → không tách tiến trình", spawned == [])
        check("CLI thiếu --label / lệnh → in hướng dẫn, mã 2", main(["--root", str(root)]) == 2)
        if os.name == "posix":
            # SIGTERM từ launchd (bootout) → chuyển xuống cả nhóm con, launch.py thoát ngay
            child_mk = root / "con.txt"
            code = (f"import signal,sys,time\n"
                    f"def h(*a):\n open(r'{child_mk}','w').write('term'); sys.exit(0)\n"
                    f"signal.signal(signal.SIGTERM,h)\ntime.sleep(60)\n")
            p = subprocess.Popen([py, str(Path(__file__).resolve()), "--label", lab + ".t", "--root", str(root),
                                  "--timeout", "60", "--", py, "-c", code])
            time.sleep(2.0)
            p.send_signal(signal.SIGTERM)
            try:
                prc = p.wait(timeout=20)
            except subprocess.TimeoutExpired:
                p.kill()
                prc = None
            check("POSIX: SIGTERM của launchd → chuyển xuống nhóm con (con nhận SIGTERM), launch.py thoát",
                  prc is not None and child_mk.exists() and child_mk.read_text() == "term", str(prc))
    total = ok + len(bad)
    print(f"[launch] selftest: {ok}/{total} " + ("ĐẠT" if not bad else "— ĐỎ"))
    return 0 if not bad else 1


if __name__ == "__main__":
    if sys.platform == "win32":
        for _s in (sys.stdout, sys.stderr):
            try:
                _s.reconfigure(encoding="utf-8")
            except Exception:  # noqa: BLE001
                pass
    sys.exit(main())
