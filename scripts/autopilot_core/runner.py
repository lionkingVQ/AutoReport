"""runner — quyền chạy của máy, trạng thái git, khoá độc quyền, khoá kéo chung cấp MÁY.

Network-agnostic, không import gì riêng ASA: mọi tên/đường dẫn nhận qua tham số.
- identity()            → {"host", "user"} của tiến trình hiện tại (chỉ để hiển thị / ghi chú). host = host_name():
                          tên máy ỔN ĐỊNH (macOS: LocalHostName, không đổi theo DHCP/VPN/Bonjour — H1).
- holds_claim(root, code, network) → máy này đang GIỮ khoá (network, sản phẩm) còn hạn (claims.holds) — THAY is_runner:
                          mọi máy chạy được hệ thống, quyền chạy/ghi một sản phẩm = giữ khoá trong sổ khoá chung (D3).
- is_runner(policy_g)   → ĐƯỜNG CŨ (so host/user cố định) — giữ để mã chưa chuyển không vỡ; config/autopilot_core.json
                          không còn host/user nên luôn False (fail-closed: không máy nào ghi qua đường cũ).
- git_head / worktree_clean → qua lệnh git; lỗi = "" / False (đọc lỗi = từ chối).
- exclusive_lock(path)  → khoá file độc quyền (msvcrt trên Windows, flock nơi khác); hết giờ → LockTimeout.
- run_lock(directory)   → khoá độc quyền một lượt chạy (file run.lock trong thư mục) — trong MỘT máy.
- pull_lock(root)       → khoá KÉO SỐ chung của mọi engine trên CÙNG một máy (.autopilot-runtime/pull.lock).
Khoá file chỉ chống hai tiến trình CÙNG máy; chống hai MÁY chạy chồng là việc của sổ khoá (claims.py).
"""
from __future__ import annotations

import contextlib
import getpass
import os
import re
import socket
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Callable, Iterator, Optional

RUN_LOCK_NAME = "run.lock"


class LockTimeout(TimeoutError):
    """Không lấy được khoá độc quyền trong thời hạn (một tiến trình khác đang giữ)."""


# ----------------------------------------------------------------------------------------------- danh tính


_HOST_CACHE: dict[str, str] = {}
_MAC_HOST_SUFFIX = re.compile(r"-\d{1,2}\Z")        # Bonjour tự thêm "-2", "-3"… khi thấy trùng tên trên mạng


def _mac_short(name: str) -> str:
    """Tên máy Mac ổn định: bỏ đuôi miền (.local / miền DHCP-VPN) + đuôi xung đột Bonjour (-2…)."""
    h = str(name or "").strip().split(".")[0]
    return _MAC_HOST_SUFFIX.sub("", h) or h


def host_name(platform: Optional[str] = None, *, runner: Optional[Callable[..., Any]] = None) -> str:
    """Tên máy ỔN ĐỊNH của tiến trình hiện tại. Windows/Linux: socket.gethostname(). macOS (H1): gethostname() đổi theo
    DHCP / VPN / xung đột Bonjour → dùng `scutil --get LocalHostName` (tên do người dùng đặt trong Sharing) bỏ đuôi
    `-<số>`; lỗi → gethostname() bỏ miền + đuôi `-<số>`. Có cache trong tiến trình (runner tiêm được thì không cache)."""
    plat = platform or sys.platform
    if plat != "darwin":
        try:
            return socket.gethostname() or ""
        except Exception:  # noqa: BLE001
            return ""
    if runner is None and "darwin" in _HOST_CACHE:
        return _HOST_CACHE["darwin"]
    name = ""
    try:
        run = runner or (lambda argv, timeout: subprocess.run(argv, capture_output=True, timeout=timeout))
        cp = run(["/usr/sbin/scutil", "--get", "LocalHostName"], 10)
        out = getattr(cp, "stdout", b"")
        out = out.decode("utf-8", "replace") if isinstance(out, bytes) else str(out or "")
        if int(getattr(cp, "returncode", 1)) == 0:
            name = _mac_short(out.strip())
    except Exception:  # noqa: BLE001 — không có scutil (selftest trên máy khác) / hết giờ
        name = ""
    if not name:
        try:
            name = _mac_short(socket.gethostname() or "")
        except Exception:  # noqa: BLE001
            name = ""
    if runner is None:
        _HOST_CACHE["darwin"] = name
    return name


def identity() -> dict[str, str]:
    host = host_name()
    try:
        user = getpass.getuser() or ""
    except Exception:  # noqa: BLE001
        user = ""
    return {"host": host, "user": user}


def py_cmd(platform: Optional[str] = None, *, root: Optional[Path] = None) -> str:
    """Lệnh python để IN trong hướng dẫn / thư / báo cáo (người dùng gõ lại ở gốc repo). Windows: `python`. macOS / Linux
    (MAC-REAL-2): python ĐÃ CÀI cho lịch (`.autopilot-runtime/python` — taskreg ghi lúc install), không có thì
    `.venv/bin/python` của repo (setup.py tạo khi Python Homebrew chặn pip — PEP 668); nằm trong repo → in đường dẫn
    tương đối (`.venv/bin/python`); không có gì → `python3`. Lệnh sửa máy in `python3` trơn khi thư viện chỉ có trong
    .venv sẽ ghi python Homebrew trơn vào lịch → mọi lượt hỏng `import requests`, không có thư báo."""
    plat = platform or sys.platform
    if plat == "win32":
        return "python"
    rt = Path(root) if root is not None else Path(__file__).resolve().parents[2]
    cand = ""
    try:
        cand = rt.joinpath(".autopilot-runtime", "python").read_text(encoding="utf-8").strip()
    except OSError:
        cand = ""
    if not cand.startswith("/"):
        cand = ""
        if rt.joinpath(".venv", "bin", "python").exists():
            return ".venv/bin/python"
    if not cand:
        return "python3"
    base = str(rt).replace("\\", "/").rstrip("/") + "/"
    if cand.startswith(base):
        return cand[len(base):]
    return cand if re.fullmatch(r"[A-Za-z0-9_./+@-]+", cand) else "'" + cand.replace("'", "'\\''") + "'"


_OS_JUNK_NAMES = frozenset({".ds_store", ".lsoverride"})


def is_os_junk(path: Any) -> bool:
    """File rác Finder (macOS) tự sinh: `.DS_Store`, `._*` (AppleDouble), thư mục `.AppleDouble/`, `.LSOverride` — không
    bao giờ là code: G05 (file đường ghi sửa dở / chưa track) không tính chúng là "bẩn"."""
    parts = [p for p in str(path or "").replace("\\", "/").strip().strip('"').split("/") if p]
    if not parts:
        return False
    name = parts[-1]
    return name.casefold() in _OS_JUNK_NAMES or name.startswith("._") or any(p == ".AppleDouble" for p in parts)


def _norm(s: Any) -> str:
    return str(s or "").strip().lower()


def is_runner(policy_global: dict | None) -> bool:
    """ĐƯỜNG CŨ (trước 14/11/2026: so policy_global["runner"].host/user với máy hiện tại). Nhiều máy (D3): không còn
    danh tính runner cố định — LUÔN False dù khối `runner` (file cũ / fixture) còn khai host/user, để không đường nào
    cấp quyền ghi theo tên máy. Quyền chạy/ghi = holds_claim() (giữ khoá trong sổ khoá chung)."""
    del policy_global
    return False


def holds_claim(root: Path, code: str, network: str, *, fetch: bool = False) -> bool:
    """Máy này đang GIỮ khoá (network, sản phẩm) còn hạn trong sổ khoá chung (claims.holds) — thay is_runner.
    fetch=False (mặc định): đọc ref đã fetch, không mạng (đầu lượt engine gọi claims.holds(fetch=True) một lần).
    Mọi lỗi → False (fail-closed: không giữ khoá = chế độ báo cáo)."""
    try:
        from . import claims as _CL   # noqa: WPS433 — import lười (claims dùng exclusive_lock của module này)
        return bool(_CL.holds(network, code, fetch=fetch, root=Path(root)).ok)
    except Exception:  # noqa: BLE001
        return False


# ----------------------------------------------------------------------------------------------- git


def _git(repo: Path, *args: str, timeout: float = 30.0) -> subprocess.CompletedProcess | None:
    try:
        return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                              encoding="utf-8", errors="replace", timeout=timeout)
    except Exception:  # noqa: BLE001 — không có git, hết giờ, đường dẫn hỏng → coi như đọc lỗi
        return None


def git_head(repo: Path) -> str:
    cp = _git(Path(repo), "rev-parse", "HEAD")
    if cp is None or cp.returncode != 0:
        return ""
    head = cp.stdout.strip()
    return head if len(head) >= 40 and all(c in "0123456789abcdef" for c in head.lower()) else ""


def dirty_paths(repo: Path) -> list[str] | None:
    """Đường dẫn (tương đối gốc repo, dấu /) bị sửa/thêm/xoá/chưa theo dõi theo `git status`. None = đọc lỗi."""
    cp = _git(Path(repo), "status", "--porcelain", "-z", "--untracked-files=all")
    if cp is None or cp.returncode != 0:
        return None
    out: list[str] = []
    toks = cp.stdout.split("\x00")
    i = 0
    while i < len(toks):
        t = toks[i]
        i += 1
        if len(t) < 4:
            continue
        status, path = t[:2], t[3:]
        out.append(path.replace("\\", "/"))
        if "R" in status or "C" in status:          # đổi tên/chép: token kế là đường dẫn gốc
            if i < len(toks) and toks[i]:
                out.append(toks[i].replace("\\", "/"))
            i += 1
    return out


def worktree_clean(repo: Path, include: Callable[[str], bool] | None = None) -> bool:
    """Sạch = không file nào bị sửa / thêm / chưa theo dõi (file gitignore không tính).

    `include`: chỉ xét các đường dẫn mà include(path) đúng (vd chỉ mã + cấu hình — dữ liệu do máy tự kéo/ghi
    như Raw Data, báo cáo ngày không làm 'bẩn'). Đọc lỗi → False (fail-closed)."""
    paths = dirty_paths(repo)
    if paths is None:
        return False
    if include is not None:
        paths = [p for p in paths if include(p)]
    return not paths


# ----------------------------------------------------------------------------------------------- khoá


def _try_lock(fh) -> bool:
    if sys.platform == "win32":
        import msvcrt
        try:
            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
            return True
        except OSError:
            return False
    import fcntl
    try:
        fcntl.flock(fh.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError:
        return False


def _unlock(fh) -> None:
    try:
        if sys.platform == "win32":
            import msvcrt
            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(fh.fileno(), fcntl.LOCK_UN)
    except OSError:
        pass


@contextlib.contextmanager
def exclusive_lock(path: Path, *, timeout: float = 30.0, poll: float = 0.05) -> Iterator[Path]:
    """Khoá độc quyền trên file `path` (tự tạo). Hệ điều hành tự nhả khi tiến trình chết → không kẹt khoá cũ."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fh = open(path, "a+b")
    deadline = time.monotonic() + max(0.0, float(timeout))
    try:
        while not _try_lock(fh):
            if time.monotonic() >= deadline:
                raise LockTimeout(f"không lấy được khoá {path} sau {timeout:g}s")
            time.sleep(poll)
        try:
            yield path
        finally:
            _unlock(fh)
    finally:
        fh.close()


@contextlib.contextmanager
def run_lock(directory: Path, *, timeout: float = 30.0) -> Iterator[Path]:
    """Một lượt chạy tại một thời điểm cho thư mục này. Ghi kèm pid/host để người đọc biết ai đang giữ."""
    directory = Path(directory)
    lock_path = directory / RUN_LOCK_NAME
    with exclusive_lock(lock_path, timeout=timeout):
        info = directory / (RUN_LOCK_NAME + ".owner")
        try:
            me = identity()
            info.write_text(f"pid={os.getpid()} host={me['host']} user={me['user']} t={time.time():.0f}\n",
                            encoding="utf-8")
        except OSError:
            pass
        yield lock_path


# ----------------------------------------------------------------------------------------------- khoá kéo chung
PULL_LOCK_REL = (".autopilot-runtime", "pull.lock")   # gitignore; cùng một file cho MỌI engine trên một máy
# Lượt kéo dài nhất đo được ~20 phút; quá hạn → LockTimeout → engine CHỜ ghi "kéo hỏng" và lượt đó chạy trên số cũ
# (cổng toàn vẹn chỉ cho cắt/phanh — an toàn, nhưng mất ngày tăng). Đánh đổi CÓ CHỦ Ý: mỗi lệnh kéo của engine có trần
# riêng 1800 s nên một mẻ xấu nhất có thể vượt 45 phút; nâng trần khoá thì engine chờ chạy trễ quá giờ hạn của máy
# canh (11:30). Lượt MAIN có hai lượt chạy lại (+20 / +60 phút, schedule.RETRY_MINUTES) để vớt ngày kéo chậm.
PULL_LOCK_TIMEOUT_S = 45 * 60.0


def pull_lock_path(root: Path) -> Path:
    return Path(root).joinpath(*PULL_LOCK_REL)


@contextlib.contextmanager
def pull_lock(root: Path, *, owner: str = "", timeout: Optional[float] = None) -> Iterator[Path]:
    """Khoá KÉO SỐ chung cấp MÁY (xuyên engine): lượt kéo của engine này CHỜ lượt kéo của engine kia xong.
    Không lấy được trong `timeout` → LockTimeout (bên gọi ghi 'kéo hỏng', cổng toàn vẹn quyết như mọi lần kéo hỏng).
    Khoá sổ của từng engine (run_lock) vẫn giữ nguyên — khoá này chỉ bọc phần kéo."""
    p = pull_lock_path(root)
    with exclusive_lock(p, timeout=PULL_LOCK_TIMEOUT_S if timeout is None else timeout):
        try:
            me = identity()
            (p.parent / (p.name + ".owner")).write_text(
                f"owner={owner} pid={os.getpid()} host={me['host']} user={me['user']} t={time.time():.0f}\n",
                encoding="utf-8")
        except OSError:
            pass
        yield p
