#!/usr/bin/env python3
"""Bộ lập lịch "làn" — chạy NHIỀU lệnh kéo dữ liệu SONG SONG, mỗi làn vẫn tuần tự bên trong.

VÌ SAO CÓ FILE NÀY. Kéo nhiều nguồn một lượt từng bị làm LẦN LƯỢT ở mọi tầng: `refresh_data.py` là một
vòng `for` + `subprocess.run`, main loop nối lệnh bằng `;` / `&&`, hoặc lặp `for` qua sản phẩm. Đo
06/11/2026 trên ba sản phẩm: 70 phút (10:43 → 11:52), trong đó chỉ MỘT bước Meta của một sản phẩm đã
là 1.777 giây — mà TikTok, ASA, Google Ads, ASO, review… đều là nền tảng khác, chờ nhau vô ích.

KHUÔN. Mỗi bước thuộc một LÀN. Quy tắc duy nhất:
  · các bước CÙNG làn chạy lần lượt ĐÚNG thứ tự khai (chúng chung công cụ / chung tệp đầu ra / chung
    giới hạn nền tảng nên không được đè lên nhau — vd spine rồi mới tới extras của cùng một kênh).
    Bước đứng trước còn đợi `after` thì CẢ LÀN đợi theo: bước sau không bao giờ nhảy lên chạy trước;
  · các bước KHÁC làn chạy đồng thời, tối đa `jobs` tiến trình;
  · một bước có thể khai `after` = danh sách bước phải KẾT THÚC trước (kể cả kết thúc lỗi) — dùng cho
    bước GỘP phải chạy SAU mọi bước kéo, đúng một lần.
Một bước lỗi KHÔNG dừng cả mẻ (giữ nguyên hành vi cũ của `refresh_data.py`).
Kế hoạch hỏng (idx trùng, đợi bước không có, vòng phụ thuộc — kể cả vòng do thứ tự trong làn) bị bắt
TRƯỚC khi chạy bước nào.

BỊ NGẮT (Ctrl-C, SIGTERM, SIGHUP, ngoại lệ ở luồng chính) → GIẾT mọi tiến trình con đang chạy rồi mới thoát.
Mỗi con chạy trong NHÓM TIẾN TRÌNH riêng (POSIX: session mới + `killpg`; Windows: `taskkill /T`), nên cháu
chắt (trình duyệt Playwright…) chết theo. Bản trước dùng `subprocess.run` trong `ThreadPoolExecutor`: ngắt giữa
chừng thì bỏ rơi cả chục tiến trình mồ côi vẫn ghi `Raw Data/`, hoặc treo, và lượt chạy sau chồng lên bản mồ
côi làm nổ/hỏng sổ độ phủ. Không cản được SIGKILL (hệ điều hành không cho bắt) — con mồ côi khi đó chỉ dọn
bằng tay.

KHÔNG làm: không biết gì về nguồn nào / sản phẩm nào — làn và `after` do bên gọi khai. Chỉ in từ luồng chính nên
dòng log không xen kẽ.

Dùng chung: `run_capture` / `reap_on_exit` (for_each_product.py), `os_lock` (khoá liên tiến trình của hệ điều hành:
refresh_data.py khoá một-lượt-mỗi-sản-phẩm, paid_coverage.py khoá sổ độ phủ), `pid_alive`.

Tự kiểm (không cần mạng): `python scripts/lane_runner.py --selftest`
"""
from __future__ import annotations

import argparse
import errno
import os
import signal
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterator, Optional, Sequence

if sys.platform == "win32" and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")


@dataclass(frozen=True)
class Step:
    idx: int                      # vị trí trong kế hoạch (0-based) — khoá của `after`
    group: str                    # nhóm nguồn (fx, paid_ads, aso_ios…) — chỉ để in
    label: str                    # nhãn người đọc
    argv: tuple                   # lệnh (argv[0] là trình thông dịch)
    lane: str                     # làn: cùng làn = tuần tự, khác làn = song song
    after: tuple = ()             # idx các bước phải KẾT THÚC trước bước này


@dataclass
class StepResult:
    step: Step
    rc: int
    tail: str                     # dòng cuối stderr/stdout — lý do khi lỗi
    took: float                   # giây
    started: float                # mốc monotonic (giây, tương đối lúc bắt đầu mẻ)
    ended: float


def build_steps(
    plan: Sequence[tuple],
    lane_of: Callable[[str, Sequence[str]], str],
    after_of: Optional[Callable[[int, tuple, Sequence[tuple]], Sequence[int]]] = None,
) -> list:
    """(group, label, argv)* → Step*. `after_of(idx, entry, plan)` trả idx các bước phải xong trước."""
    steps = []
    for i, entry in enumerate(plan):
        group, label, argv = entry
        after = tuple(after_of(i, entry, plan)) if after_of else ()
        steps.append(Step(i, group, label, tuple(argv), lane_of(group, argv), after))
    return steps


def validate(steps: Sequence[Step]) -> None:
    """Phát hiện sớm kế hoạch không chạy được (idx trùng / đợi bước không có / vòng phụ thuộc)."""
    ids = [s.idx for s in steps]
    if len(set(ids)) != len(ids):
        dup = sorted({i for i in ids if ids.count(i) > 1})
        raise ValueError(f"idx trùng nhau trong kế hoạch: {dup} (kết quả của bước lỗi sẽ bị bước trùng đè mất)")
    known = set(ids)
    for s in steps:
        for a in s.after:
            if a not in known:
                raise ValueError(f"bước [{s.idx}] {s.label!r} đợi bước {a} không có trong kế hoạch")
            if a == s.idx:
                raise ValueError(f"bước [{s.idx}] {s.label!r} đợi chính nó")
    # Cạnh NGẦM: bước đứng trước trong CÙNG làn (theo idx) phải xong trước. Thiếu cạnh này thì một bước đợi
    # bước đứng SAU nó trong cùng làn chỉ lộ ra lúc chạy, thành "kế hoạch kẹt" giữa mẻ kéo.
    deps = {s.idx: set(s.after) for s in steps}
    last_in_lane: dict = {}
    for s in sorted(steps, key=lambda x: x.idx):
        prev = last_in_lane.get(s.lane)
        if prev is not None:
            deps[s.idx].add(prev)
        last_in_lane[s.lane] = s.idx
    # vòng: khử dần bước không còn phụ thuộc
    left = deps
    while left:
        free = [i for i, d in left.items() if not d]
        if not free:
            raise ValueError(f"phụ thuộc vòng giữa các bước {sorted(left)} (kể cả thứ tự trong làn)")
        for i in free:
            left.pop(i)
        for d in left.values():
            d.difference_update(free)


def _priority(steps: Sequence[Step]) -> dict:
    """Làn dài (nhiều bước) khởi động trước để không dồn cả làn chậm về cuối mẻ khi `jobs` < số làn."""
    size: dict = {}
    for s in steps:
        size[s.lane] = size.get(s.lane, 0) + 1
    return size


def _lane_heads(pending: Sequence[Step]) -> dict:
    """làn → idx bước ĐẦU TIÊN còn chờ. Chỉ bước này mới được chạy: giữ đúng thứ tự khai trong làn."""
    head: dict = {}
    for s in pending:
        if s.lane not in head or s.idx < head[s.lane]:
            head[s.lane] = s.idx
    return head


# ───────────────────────────────────── tiến trình con + dọn khi bị ngắt ─────────────────────────────────────

#: pid → Popen đang chạy do `run_capture` sinh ra. Dọn khi bị ngắt (xem `kill_all_children`).
_LIVE: dict = {}
_LIVE_LOCK = threading.Lock()
#: Bật khi đang dọn do ngắt: luồng nào chưa kịp sinh con thì KHÔNG được sinh nữa (không để lọt một con mồ côi
#: sinh ra sau lượt dọn). Giữ nguyên cho tới lần vào `reap_on_exit` kế tiếp.
_CLOSING = threading.Event()


def pid_alive(pid: int) -> bool:
    """Tiến trình `pid` còn sống không? (zombie chưa được cha thu dọn vẫn tính là sống.)"""
    if pid <= 0:
        return False
    if sys.platform == "win32":
        # KHÔNG dùng os.kill(pid, 0) trên Windows: ở đó mọi tín hiệu ≠ Ctrl-C/Ctrl-Break là TerminateProcess → GIẾT.
        try:
            import ctypes
            k32 = ctypes.windll.kernel32
            handle = k32.OpenProcess(0x1000, False, pid)   # PROCESS_QUERY_LIMITED_INFORMATION
            if not handle:
                return k32.GetLastError() == 5             # ERROR_ACCESS_DENIED = có tồn tại, không đủ quyền
            try:
                code = ctypes.c_ulong()
                if not k32.GetExitCodeProcess(handle, ctypes.byref(code)):
                    return True
                return code.value == 259                    # STILL_ACTIVE
            finally:
                k32.CloseHandle(handle)
        except Exception:
            return True                                     # không biết → coi là còn sống (không dọn nhầm)
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except OSError:
        return False
    return True


def _popen_group_kwargs() -> dict:
    """Mỗi con một NHÓM tiến trình riêng để giết được cả cháu chắt."""
    if sys.platform == "win32":
        return {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}
    return {"start_new_session": True}


def _kill_group(proc: "subprocess.Popen", hard: bool) -> None:
    """Gửi tín hiệu dừng tới CẢ nhóm của `proc`. Chỉ khi tiến trình chủ chưa được thu dọn (pid chưa thể bị tái dùng)."""
    if proc.poll() is not None:
        return
    if sys.platform == "win32":
        try:
            subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True, timeout=15,
                           stdin=subprocess.DEVNULL)
        except Exception:
            try:
                proc.kill()
            except OSError:
                pass
        return
    try:
        os.killpg(proc.pid, signal.SIGKILL if hard else signal.SIGTERM)
    except (ProcessLookupError, PermissionError):
        pass


def _terminate_all(procs: Sequence["subprocess.Popen"], grace: float = 2.0) -> None:
    """Xin dừng mọi nhóm (SIGTERM) → chờ tối đa `grace` giây → ép (SIGKILL) nhóm nào còn sống."""
    live = [p for p in procs if p.poll() is None]
    for p in live:
        _kill_group(p, hard=False)
    end = time.monotonic() + grace
    while time.monotonic() < end and any(p.poll() is None for p in live):
        time.sleep(0.05)
    for p in live:
        if p.poll() is None:
            _kill_group(p, hard=True)


def kill_all_children(grace: float = 2.0) -> int:
    """Giết mọi tiến trình con do `run_capture` đang giữ; chặn luôn việc sinh thêm. Trả số con đã nhắm tới."""
    _CLOSING.set()
    with _LIVE_LOCK:
        procs = list(_LIVE.values())
    _terminate_all(procs, grace)
    return len(procs)


@contextmanager
def reap_on_exit() -> Iterator[None]:
    """Trong khối: Ctrl-C / SIGTERM / SIGHUP / ngoại lệ → GIẾT mọi tiến trình con rồi mới ném lại.

    SIGTERM/SIGHUP mặc định giết thẳng tiến trình Python không chạy `finally` nào → con mồ côi; ở đây đổi
    chúng thành KeyboardInterrupt để khối này kịp dọn. Tín hiệu đang bị chủ động bỏ qua (`nohup` → SIG_IGN) thì
    giữ nguyên, không ghi đè ý người chạy. Chỉ cài được ở luồng chính."""
    _CLOSING.clear()
    saved: dict = {}

    def _on_signal(signum, _frame):
        raise KeyboardInterrupt(f"nhận tín hiệu {signum}")

    if threading.current_thread() is threading.main_thread():
        for name in ("SIGTERM", "SIGHUP", "SIGBREAK"):
            sig = getattr(signal, name, None)
            if sig is None:
                continue
            try:
                if signal.getsignal(sig) == signal.SIG_IGN:
                    continue
                saved[sig] = signal.signal(sig, _on_signal)
            except (ValueError, OSError):
                pass
    try:
        yield
    except BaseException:
        kill_all_children()
        raise
    finally:
        for sig, old in saved.items():
            try:
                signal.signal(sig, old)
            except (ValueError, OSError, TypeError):
                pass


def run_capture(argv: Sequence[str], cwd: Path, env: dict, merge_stderr: bool = False) -> tuple:
    """Chạy một lệnh, gom đầu ra → (rc, stdout, stderr). stdin đóng: nhiều tiến trình con không được tranh nhau
    một stdin. `merge_stderr=True` trộn stderr vào stdout đúng thứ tự thời gian (stderr trả về rỗng).

    Con được đăng ký để `kill_all_children` giết khi bị ngắt; đang dọn thì KHÔNG sinh con mới (rc 130)."""
    if _CLOSING.is_set():
        return 130, "", "bị huỷ trước khi chạy (đang dọn do ngắt)"
    proc = subprocess.Popen(
        list(argv), cwd=cwd, env=env, stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT if merge_stderr else subprocess.PIPE,
        text=True, encoding="utf-8", errors="replace", **_popen_group_kwargs(),
    )
    with _LIVE_LOCK:
        _LIVE[proc.pid] = proc
        closing = _CLOSING.is_set()
    if closing:                                   # lượt dọn chạy xong giữa lúc Popen vừa sinh con
        _terminate_all([proc], grace=0.5)
    try:
        out, err = proc.communicate()
    finally:
        with _LIVE_LOCK:
            _LIVE.pop(proc.pid, None)
    return proc.returncode, out or "", err or ""


def run_subprocess_step(argv: Sequence[str], cwd: Path, env: dict) -> tuple:
    """Chạy một bước kéo → (rc, dòng cuối của stderr/stdout làm lý do khi lỗi)."""
    rc, out, err = run_capture(argv, cwd, env)
    lines = (err or out or "").strip().splitlines()
    return rc, (lines[-1] if lines else f"exit {rc}")


# ───────────────────────────────────── khoá liên tiến trình của hệ điều hành ─────────────────────────────────────

#: Windows: khoá MỘT byte ở xa đầu tệp, để tiến trình khác vẫn ĐỌC được pid chủ khoá ghi ở đầu tệp.
_WIN_LOCK_OFFSET = 0x40000000


class LockResult:
    """`state`: "held" (đang giữ khoá) · "busy" (hết hạn chờ, tiến trình khác còn giữ) · "unavailable" (không khoá
    được: thư mục chỉ đọc / hệ tệp lạ — bên gọi quyết định cho qua hay dừng)."""
    __slots__ = ("state", "owner_pid")

    def __init__(self, state: str, owner_pid: Optional[int] = None) -> None:
        self.state = state
        self.owner_pid = owner_pid

    @property
    def held(self) -> bool:
        return self.state == "held"

    @property
    def busy(self) -> bool:
        return self.state == "busy"


def _try_lock(fd: int) -> bool:
    """True = lấy được; False = tiến trình khác đang giữ; OSError = hệ thống không hỗ trợ."""
    if sys.platform == "win32":
        import msvcrt
        os.lseek(fd, _WIN_LOCK_OFFSET, os.SEEK_SET)
        try:
            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
            return True
        except OSError as exc:
            if exc.errno in (errno.EACCES, errno.EDEADLK, errno.EAGAIN):
                return False
            raise
        finally:
            os.lseek(fd, 0, os.SEEK_SET)
    import fcntl
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except BlockingIOError:
        return False


def _unlock(fd: int) -> None:
    try:
        if sys.platform == "win32":
            import msvcrt
            os.lseek(fd, _WIN_LOCK_OFFSET, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(fd, fcntl.LOCK_UN)
    except OSError:
        pass


def _read_owner(path: Path) -> Optional[int]:
    try:
        return int(path.read_text(encoding="ascii", errors="replace").split()[0])
    except (OSError, ValueError, IndexError):
        return None


@contextmanager
def os_lock(path: Path, timeout_s: float = 0.0, poll_s: float = 0.05, stamp: bool = True) -> Iterator[LockResult]:
    """Khoá liên tiến trình bằng khoá của HỆ ĐIỀU HÀNH (POSIX `flock`, Windows `msvcrt.locking`) trên tệp BỀN `path`.

    Khác khoá "tạo tệp rồi xoá" (O_EXCL + pid): hệ điều hành TỰ NHẢ khoá khi tiến trình giữ nó chết (kể cả
    SIGKILL), nên không có khoá mồ côi và không cần đoán "khoá cũ bao lâu thì gỡ" — cách đoán đó (kiểm rồi xoá
    không nguyên tử) từng xoá nhầm khoá MỚI của người khác và làm mất mục sổ. Tệp khoá KHÔNG bị xoá sau khi dùng
    (xoá là đua inode: hai người cùng khoá hai tệp trùng tên).

    Chờ tối đa `timeout_s` giây (thăm dò không chặn mỗi `poll_s`); 0 = thử đúng một lần. `stamp` ghi pid + giờ vào
    tệp để người đến sau biết ai đang giữ (`LockResult.owner_pid` khi `busy`)."""
    path = Path(path)
    fd: Optional[int] = None
    state, owner = "unavailable", None
    try:
        fd = os.open(str(path), os.O_RDWR | os.O_CREAT | getattr(os, "O_BINARY", 0), 0o644)
    except OSError:
        fd = None
    if fd is not None:
        deadline = time.monotonic() + max(0.0, timeout_s)
        while True:
            try:
                got = _try_lock(fd)
            except OSError:
                state = "unavailable"
                break
            if got:
                state = "held"
                break
            if time.monotonic() >= deadline:
                state, owner = "busy", _read_owner(path)
                break
            time.sleep(poll_s)
        if state == "held" and stamp:
            try:
                os.ftruncate(fd, 0)
                os.lseek(fd, 0, os.SEEK_SET)
                os.write(fd, f"{os.getpid()}\n{time.strftime('%Y-%m-%dT%H:%M:%S')}\n".encode("ascii"))
            except OSError:
                pass
    try:
        yield LockResult(state, owner)
    finally:
        if fd is not None:
            if state == "held":
                _unlock(fd)
            try:
                os.close(fd)
            except OSError:
                pass


# ───────────────────────────────────────── bộ lập lịch ─────────────────────────────────────────

def schedule(
    steps: Sequence[Step],
    run_step: Callable[[Step], tuple],
    jobs: int,
    on_start: Optional[Callable[[Step], None]] = None,
    on_done: Optional[Callable[[StepResult], None]] = None,
) -> list:
    """Chạy kế hoạch. `run_step(step) -> (rc, tail)`. Trả StepResult theo thứ tự idx.

    `on_start` / `on_done` gọi ở luồng CHÍNH (an toàn để print). Bị ngắt / `on_*` ném ngoại lệ → giết mọi tiến
    trình con (xem `reap_on_exit`) rồi ném lại; không treo chờ luồng con."""
    validate(steps)
    jobs = max(1, int(jobs))
    size = _priority(steps)
    pending = sorted(steps, key=lambda s: (-size[s.lane], s.idx)) if jobs > 1 else sorted(steps, key=lambda s: s.idx)
    results: dict = {}
    done_ids: set = set()
    busy: set = set()
    running: dict = {}
    t_zero = time.monotonic()

    def _work(st: Step) -> StepResult:
        t0 = time.monotonic()
        try:
            rc, tail = run_step(st)
        except Exception as exc:  # noqa: BLE001 — một bước nổ không được kéo cả mẻ chết
            rc, tail = 99, f"{type(exc).__name__}: {exc}"
        t1 = time.monotonic()
        return StepResult(st, rc, tail, t1 - t0, t0 - t_zero, t1 - t_zero)

    pool = ThreadPoolExecutor(max_workers=jobs)
    try:
        with reap_on_exit():
            while pending or running:
                head = _lane_heads(pending)
                for st in list(pending):
                    if len(running) >= jobs:
                        break
                    if st.lane in busy or head[st.lane] != st.idx or not all(a in done_ids for a in st.after):
                        continue
                    pending.remove(st)
                    busy.add(st.lane)
                    if on_start:
                        on_start(st)
                    running[pool.submit(_work, st)] = st
                    if jobs == 1:
                        break
                if not running:
                    raise RuntimeError(f"không còn bước chạy được nhưng còn {len(pending)} bước chờ — kế hoạch kẹt")
                # timeout ngắn: Ctrl-C vẫn vào được khi đang chờ (Windows không ngắt được lần chờ vô hạn)
                finished, _ = wait(running, timeout=0.5, return_when=FIRST_COMPLETED)
                for fut in finished:
                    st = running.pop(fut)
                    busy.discard(st.lane)
                    res = fut.result()
                    results[st.idx] = res
                    done_ids.add(st.idx)
                    if on_done:
                        on_done(res)
    except BaseException:
        # `reap_on_exit` đã giết con → luồng đang chờ chúng sẽ thoát ngay. KHÔNG `with ThreadPoolExecutor`: thoát
        # khối đó là shutdown(wait=True), treo nếu một luồng còn kẹt.
        try:
            pool.shutdown(wait=False, cancel_futures=True)
        except TypeError:                      # Python < 3.9 chưa có cancel_futures
            pool.shutdown(wait=False)
        wait(list(running), timeout=10)
        raise
    pool.shutdown(wait=True)
    return [results[i] for i in sorted(results)]


# ───────────────────────────────────────── tự kiểm ─────────────────────────────────────────

def _sleeper_argv(pidfile: Path, seconds: float) -> list:
    """Lệnh con ghi pid của chính nó ra `pidfile` rồi ngủ — để ca thử biết con nào đã sinh và còn sống không."""
    return [sys.executable, "-c",
            "import os, sys, time; open(sys.argv[1], 'w').write(str(os.getpid())); time.sleep(float(sys.argv[2]))",
            str(pidfile), str(seconds)]


def _read_pids(files: Sequence[Path], wait_s: float = 10.0) -> list:
    """Đợi (tối đa wait_s) các `pidfile` có pid rồi trả danh sách pid; thiếu thì trả những gì đã có."""
    end = time.monotonic() + wait_s
    while time.monotonic() < end:
        if all(p.exists() and p.read_text().strip() for p in files):
            break
        time.sleep(0.05)
    out = []
    for p in files:
        try:
            out.append(int(p.read_text().strip()))
        except (OSError, ValueError):
            pass
    return out


def _all_dead(pids: Sequence[int], wait_s: float = 5.0) -> bool:
    end = time.monotonic() + wait_s
    while time.monotonic() < end:
        if not any(pid_alive(p) for p in pids):
            return True
        time.sleep(0.05)
    return not any(pid_alive(p) for p in pids)


def selftest() -> int:
    ok = 0
    total = 0

    def check(label: str, cond: bool, detail: str = "") -> None:
        nonlocal ok, total
        total += 1
        if cond:
            ok += 1
        else:
            print(f"  ✗ {label} {detail}")

    lock = threading.Lock()

    def make_runner(durations: dict, rcs: Optional[dict] = None):
        """Runner giả: ngủ theo nhãn, ghi mốc + đo số bước chạy chồng nhau."""
        state = {"live": 0, "max_live": 0, "log": {}}

        def run(st: Step) -> tuple:
            with lock:
                state["live"] += 1
                state["max_live"] = max(state["max_live"], state["live"])
                state["log"][st.label] = [time.monotonic(), None]
            time.sleep(durations.get(st.label, 0.2))
            with lock:
                state["live"] -= 1
                state["log"][st.label][1] = time.monotonic()
            return (rcs or {}).get(st.label, 0), "ok"
        return run, state

    def mk(plan_spec: list, after: Optional[dict] = None) -> list:
        """plan_spec = [(group, nhãn, làn)]; after = {nhãn: (idx, …)}."""
        return [Step(i, g, label, ("x",), lane, tuple((after or {}).get(label, ())))
                for i, (g, label, lane) in enumerate(plan_spec)]

    # 1. ba làn độc lập chạy ĐỒNG THỜI: thời gian ≈ một bước, không phải cộng ba
    run, st = make_runner({"a": 0.4, "b": 0.4, "c": 0.4})
    t0 = time.monotonic()
    schedule(mk([("g", "a", "L1"), ("g", "b", "L2"), ("g", "c", "L3")]), run, jobs=3)
    wall = time.monotonic() - t0
    check("3 làn độc lập chạy song song", wall < 0.4 * 3 * 0.75 and st["max_live"] == 3,
          f"(wall={wall:.2f}s, max_live={st['max_live']})")

    # 2. cùng làn → tuần tự đúng thứ tự khai, dù còn slot trống
    run, st = make_runner({"a1": 0.3, "a2": 0.3, "b": 0.3})
    schedule(mk([("g", "a1", "L1"), ("g", "a2", "L1"), ("g", "b", "L2")]), run, jobs=4)
    check("cùng làn: bước sau bắt đầu SAU khi bước trước kết thúc", st["log"]["a2"][0] >= st["log"]["a1"][1] - 1e-3)
    check("khác làn vẫn chạy chồng lên làn kia", st["log"]["b"][0] < st["log"]["a1"][1])

    # 3. bước GỘP đợi mọi bước kéo (kể cả khi một bước lỗi) và chạy đúng một lần
    run, st = make_runner({"p1": 0.2, "p2": 0.5, "p3": 0.3, "merge": 0.1}, rcs={"p3": 1})
    res = schedule(mk([("pa", "p1", "A"), ("pa", "p2", "B"), ("pa", "p3", "C"), ("pa", "merge", "M")],
                      after={"merge": (0, 1, 2)}), run, jobs=8)
    check("GỘP bắt đầu sau bước kéo muộn nhất", st["log"]["merge"][0] >= max(st["log"][k][1] for k in ("p1", "p2", "p3")) - 1e-3)
    check("bước lỗi không dừng cả mẻ (GỘP vẫn chạy)", len(res) == 4 and res[3].rc == 0 and res[2].rc == 1)

    # 4. jobs=1 = chế độ cũ: đúng thứ tự khai, không chồng nhau
    run, st = make_runner({"a": 0.1, "b": 0.1, "c": 0.1})
    schedule(mk([("g", "a", "L1"), ("g", "b", "L2"), ("g", "c", "L3")]), run, jobs=1)
    order = sorted(st["log"], key=lambda k: st["log"][k][0])
    check("jobs=1: tuần tự đúng thứ tự khai", order == ["a", "b", "c"] and st["max_live"] == 1, f"({order}, {st['max_live']})")

    # 5. trần jobs được tôn trọng
    run, st = make_runner({k: 0.25 for k in "abcd"})
    schedule(mk([("g", k, f"L{k}") for k in "abcd"]), run, jobs=2)
    check("jobs=2 không bao giờ quá 2 bước cùng lúc", st["max_live"] == 2, f"(max_live={st['max_live']})")

    # 6. kế hoạch hỏng bị bắt TRƯỚC khi chạy bước nào
    run, st = make_runner({})
    try:
        schedule(mk([("g", "a", "L1"), ("g", "b", "L2")], after={"b": (7,)}), run, jobs=2)
        check("đợi bước không tồn tại phải báo lỗi", False)
    except ValueError:
        check("đợi bước không tồn tại phải báo lỗi", not st["log"])
    try:
        schedule(mk([("g", "a", "L1"), ("g", "b", "L2")], after={"a": (1,), "b": (0,)}), run, jobs=2)
        check("phụ thuộc vòng phải báo lỗi", False)
    except ValueError:
        check("phụ thuộc vòng phải báo lỗi", True)

    # 7. runner ném ngoại lệ → bước đó mã 99, mẻ chạy tiếp
    def boom(st_: Step) -> tuple:
        if st_.label == "bad":
            raise RuntimeError("nổ")
        return 0, "ok"
    res = schedule(mk([("g", "bad", "L1"), ("g", "fine", "L2")]), boom, jobs=2)
    check("ngoại lệ trong một bước không kéo chết cả mẻ", [r.rc for r in res] == [99, 0] and "nổ" in res[0].tail)

    # 8. tiến trình con thật: hai làn × ngủ 0.6s. So với TỔNG thời gian từng bước THẬT (đã gồm chi phí khởi động
    #    Python) chứ không với biên tuyệt đối — máy chậm lúc khởi động không làm ca hỏng oan.
    sleeper = [sys.executable, "-c", "import time; time.sleep(0.6)"]
    steps = [Step(0, "g", "s1", tuple(sleeper), "L1"), Step(1, "g", "s2", tuple(sleeper), "L2")]
    t0 = time.monotonic()
    res = schedule(steps, lambda s: run_subprocess_step(s.argv, Path.cwd(), dict(os.environ)), jobs=2)
    wall = time.monotonic() - t0
    summed = sum(r.took for r in res)
    check("tiến trình con thật chạy song song", all(r.rc == 0 for r in res) and wall < 0.85 * summed,
          f"(wall={wall:.2f}s, Σ từng bước={summed:.2f}s)")

    # 9. thứ tự trong làn giữ cả khi bước đứng trước còn đợi `after`: z KHÔNG được nhảy lên chạy trước x
    for jobs in (4, 1):
        run, st = make_runner({"y": 0.3, "x": 0.1, "z": 0.1})
        schedule(mk([("g", "x", "L1"), ("g", "z", "L1"), ("g", "y", "L2")], after={"x": (2,)}), run, jobs=jobs)
        check(f"cùng làn, bước trước còn đợi after: bước sau KHÔNG chạy trước (jobs={jobs})",
              st["log"]["x"][0] >= st["log"]["y"][1] - 1e-3 and st["log"]["z"][0] >= st["log"]["x"][1] - 1e-3,
              f"(x bắt đầu {st['log']['x'][0]:.2f}, y xong {st['log']['y'][1]:.2f}, z bắt đầu {st['log']['z'][0]:.2f})")

    # 10. idx trùng + vòng do thứ tự trong làn bị bắt TRƯỚC khi chạy
    run, st = make_runner({})
    try:
        schedule([Step(0, "g", "a", ("x",), "L1"), Step(0, "g", "b", ("x",), "L2")], run, jobs=2)
        check("idx trùng phải báo lỗi", False)
    except ValueError as exc:
        check("idx trùng phải báo lỗi", "trùng" in str(exc) and not st["log"])
    try:   # b đứng trước a2 trong làn L nhưng đợi a2 → bế tắc; phải báo ngay thay vì kẹt giữa mẻ
        schedule(mk([("g", "b", "L"), ("g", "a2", "L")], after={"b": (1,)}), run, jobs=2)
        check("vòng do thứ tự trong làn phải báo lỗi ngay", False)
    except ValueError as exc:
        check("vòng do thứ tự trong làn phải báo lỗi ngay", "vòng" in str(exc) and not st["log"])

    with tempfile.TemporaryDirectory() as tmp:
        tmpd = Path(tmp)
        env = dict(os.environ)

        # 11. đang dọn thì KHÔNG sinh con mới (không để lọt một con mồ côi sau lượt dọn)
        pf = tmpd / "late.pid"
        _CLOSING.set()
        rc, _o, _e = run_capture(_sleeper_argv(pf, 30), Path.cwd(), env)
        _CLOSING.clear()
        check("đang dọn: không sinh tiến trình con mới", rc == 130 and not pf.exists() and not _LIVE, f"(rc={rc})")

        # 12. kill_all_children giết con đang chạy (và giải phóng luồng đang chờ nó)
        pf = tmpd / "victim.pid"
        box: dict = {}
        th = threading.Thread(target=lambda: box.update(r=run_capture(_sleeper_argv(pf, 60), Path.cwd(), env)))
        th.start()
        pids = _read_pids([pf])
        t0 = time.monotonic()
        n = kill_all_children()
        th.join(timeout=10)
        _CLOSING.clear()
        check("kill_all_children giết con đang chạy", n == 1 and not th.is_alive() and _all_dead(pids)
              and box.get("r", (0,))[0] != 0 and time.monotonic() - t0 < 8, f"(n={n}, pids={pids})")

        # 13. Ctrl-C giữa lúc chạy: ném lại KeyboardInterrupt, KHÔNG treo, KHÔNG để con mồ côi
        pfs = [tmpd / "a.pid", tmpd / "b.pid"]

        def interrupt_when_children_up(res: StepResult) -> None:
            if res.step.label == "quick":
                _read_pids(pfs)                       # chắc chắn hai con ngủ đã sinh rồi mới "bấm Ctrl-C"
                raise KeyboardInterrupt("giả lập Ctrl-C")

        steps = [Step(0, "g", "sleepA", tuple(_sleeper_argv(pfs[0], 60)), "LA"),
                 Step(1, "g", "sleepB", tuple(_sleeper_argv(pfs[1], 60)), "LB"),
                 Step(2, "g", "quick", (sys.executable, "-c", "import time; time.sleep(0.3)"), "LC")]
        t0 = time.monotonic()
        interrupted = False
        try:
            schedule(steps, lambda s: run_subprocess_step(s.argv, Path.cwd(), env), jobs=3, on_done=interrupt_when_children_up)
        except KeyboardInterrupt:
            interrupted = True
        took = time.monotonic() - t0
        pids = _read_pids(pfs, wait_s=1)
        check("ngắt giữa chừng: ném lại KeyboardInterrupt, không treo", interrupted and took < 20, f"(took={took:.1f}s)")
        check("ngắt giữa chừng: cả hai con bị giết, không mồ côi", len(pids) == 2 and _all_dead(pids) and not _LIVE,
              f"(pids={pids}, live={list(_LIVE)})")

        # 14. SIGTERM giữa lúc chạy (POSIX): bị đổi thành ngắt có dọn, tiến trình KHÔNG chết trơ trọi bỏ con lại
        if hasattr(signal, "SIGTERM") and sys.platform != "win32":
            pfs = [tmpd / "t1.pid", tmpd / "t2.pid"]
            steps = [Step(0, "g", "s1", tuple(_sleeper_argv(pfs[0], 60)), "L1"),
                     Step(1, "g", "s2", tuple(_sleeper_argv(pfs[1], 60)), "L2")]

            def send_term() -> None:
                _read_pids(pfs)
                os.kill(os.getpid(), signal.SIGTERM)

            timer = threading.Thread(target=send_term)
            timer.start()
            got = False
            try:
                schedule(steps, lambda s: run_subprocess_step(s.argv, Path.cwd(), env), jobs=2)
            except KeyboardInterrupt:
                got = True
            timer.join()
            pids = _read_pids(pfs, wait_s=1)
            check("SIGTERM: ngắt có dọn, hai con bị giết", got and len(pids) == 2 and _all_dead(pids) and not _LIVE,
                  f"(got={got}, pids={pids})")

        # 15. khoá hệ điều hành: giữ → người sau thấy bận (kèm pid chủ) → chủ bị SIGKILL → vào được NGAY
        lk = tmpd / "x.lock"
        holder_src = ("import sys, time\nfrom pathlib import Path\nsys.path.insert(0, sys.argv[1])\n"
                      "from lane_runner import os_lock\n"
                      "with os_lock(Path(sys.argv[2])) as r:\n    print(r.state, flush=True)\n    time.sleep(60)\n")
        holder = subprocess.Popen([sys.executable, "-c", holder_src, str(Path(__file__).resolve().parent), str(lk)],
                                  stdout=subprocess.PIPE, text=True)
        try:
            first = (holder.stdout.readline() or "").strip()
            with os_lock(lk, timeout_s=0) as r1:
                busy_state, busy_owner = r1.state, r1.owner_pid
            holder.kill()
            holder.wait(timeout=10)
            t0 = time.monotonic()
            with os_lock(lk, timeout_s=3) as r2:
                after_kill = (r2.state, time.monotonic() - t0)
        finally:
            if holder.poll() is None:
                holder.kill()
                holder.wait(timeout=10)
        check("khoá OS: người sau thấy bận và biết pid chủ khoá", first == "held" and busy_state == "busy" and busy_owner == holder.pid,
              f"(first={first}, state={busy_state}, owner={busy_owner}, holder={holder.pid})")
        check("khoá OS: chủ bị SIGKILL → khoá tự nhả, vào được ngay (không đợi hết hạn)",
              after_kill[0] == "held" and after_kill[1] < 2, f"({after_kill})")
        check("khoá OS: tệp khoá còn lại (bền, không bị xoá)", lk.exists())

    print(f"lane_runner selftest: {ok}/{total} ca đạt")
    return 0 if ok == total else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="Bộ lập lịch làn (thư viện) — chỉ có --selftest.")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return selftest()
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
